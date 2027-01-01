"""``install()``: the Atlas LCI workbook into the current Brightway project, linked to your
background.

The workbook (``cheme-as-code-atlas-<version>.xlsx``, bw2io ExcelImporter format) references
background activities by name, reference product, unit and location only, and biosphere flows by
name, categories and unit. ``install`` reads it with ``bw2io.ExcelImporter``, applies the
importer's standard strategies, links the rest against *background* and *biosphere* with
``match_database``, and writes the database only when every exchange is linked; otherwise it
returns the unlinked exchanges (nothing is dropped, nothing is written). The one exception is a
market's route without an Atlas process (``atlas key: route:<technology>`` with ``atlas gap``,
ADR 0047): it links to the background stand-in the build names (``atlas stand-in activity`` /
``... reference product`` / ``... location``, the default variant), reported as an estimate;
without one (the open variant, or no entry for the product) it is left out of the market, a
cut-off the report lists with its share, never renormalised over the other routes.

Atlas fields in the workbook steer it:

- ``atlas location rule: site``: the exchange's location is the plant's site, replaced by
  *location* (default: the workbook's ``atlas default site location``);
- ``atlas activity`` / ``atlas reference product`` / ``atlas location``: another Atlas
  activity makes this input, the market of its grade when the library has one (``atlas link:
  market``), else a plant; with ``prefer_atlas`` the exchange links to it instead of the
  background. ``atlas plant activity`` / ``... reference product`` / ``... location`` name the
  plant beside a market: ``prefer_atlas="plant"``, or *pin* for single activities, link to it;
- ``atlas code`` / ``atlas link`` / ``atlas check``: every Atlas-to-Atlas link (also a market's
  suppliers and an explicit ``link.dataset``) with the build's compatibility check (grade, unit,
  system model, allocation, boundary); the report lists them all, and the supply chains;
- a technosphere amount is the quantity of the linked reference product (as in plantcode's
  study), so an exchange linked to a treatment activity (production -1) gets its sign flipped;
- ``atlas flow uuid``: the UUID of an elementary flow (biosphere3's, or in the open variant the
  open flow list's, FEDEFL). The flow whose code is that UUID in *biosphere* is taken first (when
  its unit agrees); name, categories and unit are the fallback for a biosphere database with other
  codes; ``atlas biosphere3 uuid`` and ``atlas biosphere3 factor``: in the open variant, the
  biosphere3 flow an exchange stands for, and its units per unit (``flows="biosphere3"``);
- ``atlas pedigree``: the five pedigree scores of the exchange, written as Brightway's
  ``pedigree`` (reliability, completeness, temporal, geographical and further technological
  correlation); the lognormal itself is in the standard uncertainty columns;
- ``atlas superseded by``: the activity is deprecated; it is installed and stays linkable, and
  the report names its successor.

The report also names the database's system model (``atlas system model``) and the version
of the methodology it was built under.

Regional supply chains (process-library ADR 0059): the workbook carries the region hierarchy
(``atlas regions``: country -> region -> GLO) and, per Atlas input, the regional markets of its
product (``atlas markets``, and ``atlas market fallback``, the market any location may take).
*location* installs the whole database for one region: every site input takes that location,
and every Atlas input the market of that location, else of the first region up the hierarchy
that has one (then RER, as the build does), else the plant gate. The plants in the database are
installed with the same site inputs, so the chain stays in the region all the way down; a
fallback changes only the route mix and the delivery of that one input. Without *location* the
build's links stay: each activity's inputs take the markets of its own location. The report
lists, for every link, the region requested and the region used, flags every fallback with its
reason, and gives the chain-level share of regional inputs (``InstallReport.regional``). A
pinned input (``link.dataset``) yields to the market of its product on the install region's
chain, unless the build marked the pin fixed (``atlas pin fixed``); without *location* every
pin stays, and the report says when a market on its chain is bypassed.

The open background variant (``cheme-as-code-atlas-<version>-open``, the database metadata
``atlas background profile: open``, process-library ADR 0052) links every input inside itself:
it is installed with no background database, against the biosphere only. An exchange to an open
background activity that follows the site (``atlas open fallback``) takes the activity's version
at *location*, else the stated fallback location, with a warning in the report. Its elementary
flows are the US EPA's open FEDEFL list (ADR 0060): ``install`` creates them in their own biosphere
database (``fedefl-<version>``) and writes the methods the workbook carries (IPCC AR6 GWP, TRACI 2.2, cumulative energy demand), so no
biosphere3 is needed; ``flows="biosphere3"`` links biosphere3 instead (``flows.py``).
"""

from __future__ import annotations

import functools
import hashlib
import itertools
import json
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path

from cheme_as_code_lci import flows as fl

DEFAULT_BACKGROUND = "ecoinvent-3.11-cutoff"
#: ``InstallReport.chains()``'s default bound, and the most paths ``summary()`` lists before it
#: summarises per activity instead (the paths of a whole library do not fit in memory)
CHAIN_LIMIT = 1000
CHAIN_LINES = 200
TECHNOSPHERE_FIELDS = ("name", "reference product", "unit", "location")
BIOSPHERE_FIELDS = ("name", "categories", "unit")
#: The order of the scores in ``atlas pedigree``, as Brightway names them.
PEDIGREE_KEYS = ("reliability", "completeness", "temporal correlation", "geographical correlation", "further technological correlation")
#: The system models the Atlas builds (build_lci.py SYSTEM_MODELS), for the report.
SYSTEM_MODELS = {
    "cutoff": "attributional, cut-off",
    "substitution": "attributional, substitution variant (avoided-burden credits for recovered materials, energy and exported co-products)",
}


#: Metadata keys of ``bd.databases[name]`` that identify a background database (as core's
#: ``brightway.expect``).
IDENTITY = ("provider", "version", "system_model")
PREFER = ("market", "plant")
#: process-library ADR 0059: the top of the region hierarchy, and the region a market link tries
#: after the chain (as the build's ``regions.LAST_REGION``)
TOP = "GLO"
LAST_REGION = "RER"


# --- the region hierarchy (process-library scripts/regions.py holds the same rules; its tests
# check that the two agree) ------------------------------------------------------------------


def _parents(meta: dict) -> dict[str, str]:
    """The region hierarchy (code -> parent) the build wrote into the workbook; empty for a
    workbook built before it (every chain is then the location, GLO)."""
    text = meta.get("atlas regions")
    return json.loads(str(text)) if text else {}


def region_chain(location: str | None, parents: dict[str, str]) -> list[str]:
    """The location, its parents up the hierarchy, and GLO: ``FR -> EU -> RER -> GLO``. A
    subdivision (``CA-BC``) takes its country; an unknown code goes straight to GLO."""
    found: list[str] = []
    code = location
    while code and code not in found:
        found.append(code)
        code = parents.get(code) or (code.split("-", 1)[0] if "-" in code else None)
    if TOP not in found:
        found.append(TOP)
    return found


def resolve_region(available, location: str | None, parents: dict[str, str], anywhere: str | None = None, last: str | None = LAST_REGION) -> tuple[str | None, str | None]:
    """The region a link at *location* takes among *available*: the first of its chain, else
    *last*, else *anywhere*; with the reason when it is not *location* itself."""
    available = set(available)
    path = region_chain(location, parents)
    for number, region in enumerate((*path, *([last] if last else []))):
        if region not in available:
            continue
        if region == location:
            return region, None
        if not location:
            return region, f"no region asked for: {region}"
        if number >= len(path):
            return region, f"none for {' -> '.join(path)}: {region}, the last fallback outside the hierarchy (as before #1752)"
        missing = " -> ".join(path[:number])
        return region, f"none for {missing}: the world (GLO)" if region == TOP else f"none for {missing}: its region {region}"
    tried = " -> ".join(path) if location else TOP
    tried = tried if not last or last in path else f"{tried} or {last}"
    if anywhere and anywhere in available:
        return anywhere, f"none for {tried}: the stated fallback {anywhere}" if not last else (
            f"none for {tried}: the only one, of {anywhere}, which weights the Atlas's own producers and stands for no region's production")
    return None, f"none for {tried}"


def _region_of(code: str) -> str:
    return code.rsplit(":", 1)[1]


def _relocate(exc: dict, requested: str | None, parents: dict[str, str], rows: dict[str, dict], key: str) -> tuple[str, str, tuple[str, ...]]:
    """Point an input's Atlas alternative (``atlas activity``, its code under *key*) at the market
    of *requested* along the hierarchy, among the regional markets the build named (``atlas
    markets``), else at the plant gate. Returns the region used ("" for the plant), the reason of
    a fallback and the markets. An input the build named no markets for is left as it is."""
    markets = tuple(str(exc.get("atlas markets") or "").split())
    if not markets:
        return "", "", ()
    anywhere = str(exc.get("atlas market fallback") or "")
    by_region = {_region_of(code): code for code in markets}
    region, reason = resolve_region(by_region, requested, parents, _region_of(anywhere) if anywhere else None)
    want = by_region.get(region) if region else None
    built, market = str(exc.get(key) or ""), exc.get("atlas link") == "market"
    if want is None and market and exc.get("atlas plant activity"):
        # the build's market is off this chain: the plant gate, as the build links an input without one
        check = str(exc.get("atlas plant check") or "").rpartition("; boundary ")[0]
        exc.update({
            "atlas activity": exc.pop("atlas plant activity"), "atlas reference product": exc.pop("atlas plant reference product"),
            "atlas location": exc.pop("atlas plant location"), key: exc.pop("atlas plant code"), "atlas link": "plant",
            "atlas check": f"{check}; boundary plant gate: no market on the chain of {requested}, so no distribution or losses" if check else "",
        })
        exc.pop("atlas plant check", None)
    elif want is not None and want != built:
        row = rows[want]
        base = str(exc.get("atlas check") or "")
        if not market:  # the build linked the plant gate: the plant stays beside the market, for pinning
            exc.update({
                "atlas plant activity": exc["atlas activity"], "atlas plant reference product": exc["atlas reference product"],
                "atlas plant location": exc["atlas location"], "atlas plant code": built, "atlas plant check": base,
            })
        head = base.rpartition("; boundary ")[0] or base
        exc.update({
            "atlas activity": row["name"], "atlas reference product": row["reference product"], "atlas location": row["location"], key: want,
            "atlas link": "market",
            "atlas check": f"{head}; boundary delivered (market of {row['location']}, chosen at install for {requested}: transport and losses included)" if head else "",
        })
    return (region or "") if want else "", reason or "", markets


@dataclass
class AtlasLink:
    """One exchange linked inside the Atlas database, with the build's compatibility check."""

    consumer: str  # "<name> | <reference product>" of the activity that takes the input
    consumer_code: str
    key: str  # the exchange's atlas key
    provider: str
    provider_code: str
    #: market | plant (no market of the grade) | pinned (a plant chosen by pin, prefer_atlas="plant"
    #: or link.dataset) | supply (a market's producer) | import (a consumption mix's other market)
    kind: str
    check: str
    #: ADR 0059, for an input: the region asked for (the install location, else the consumer's
    #: own), the region of the market used ("" for a plant), why it fell back ("" when it did
    #: not), and the regional markets of the product (codes)
    requested: str = ""
    used: str = ""
    fallback: str = ""
    markets: tuple[str, ...] = ()
    #: "pin yielded to market (pinned to <plant>)", or why a pin is fixed in every region
    note: str = ""

    @property
    def compatible(self) -> bool:
        return self.check.startswith("compatible")

    @property
    def regional(self) -> str:
        """How an input resolved in the region hierarchy: ``regional`` (the market of the region
        asked for), ``fallback`` (a market up the hierarchy, or a plant gate although the product
        has markets elsewhere), ``plant`` (the plant gate or a pinned plant, installed with the
        region's site inputs), or "" for a link that is not an input (a market's supplier)."""
        if not self.requested:
            return ""
        if self.fallback:
            return "fallback"
        return "regional" if self.used else "plant"

    def bypassed(self, parents: dict[str, str]) -> list[str]:
        """The market a pinned input would take for the region asked for, were it not pinned."""
        if self.kind != "pinned" or not self.requested:
            return []
        by_region = {_region_of(code): code for code in self.markets}
        region, _ = resolve_region(by_region, self.requested, parents, last=None)
        return [by_region[region]] if region else []

    def __str__(self) -> str:
        text = f"{self.consumer} <- {self.provider} [{self.kind}]: {self.check or 'no check recorded'}"
        if self.requested:
            text += f" (region {self.requested} -> {self.used or 'plant'}" + (f"; FALLBACK: {self.fallback}" if self.fallback else "") + ")"
        return text + (f" [{self.note}]" if self.note else "")


@dataclass
class InstallReport:
    """What ``install`` did. ``unlinked`` is empty and ``written`` true on success."""

    database: str
    source: str
    #: "" for the open background variant, which links no background (ADR 0052)
    background: str
    biosphere: str
    location: str
    location_is_default: bool
    prefer_atlas: bool | str
    #: Whether the background's provider, version and system model were checked (``expect``)
    #: against its metadata, not only its name.
    verified: bool = False
    activities: int = 0
    exchanges: int = 0
    #: every exchange linked inside the Atlas: inputs (prefer_atlas), markets' suppliers, link.dataset
    atlas_links: list[AtlasLink] = field(default_factory=list)
    #: incompatible Atlas links, unused pins, a background of another system model
    warnings: list[str] = field(default_factory=list)
    #: exchanges linked to a treatment activity, whose sign was flipped
    sign_flipped: list[str] = field(default_factory=list)
    #: every exchange that found no partner: activity, name, type, unit, location, ...
    unlinked: list[dict] = field(default_factory=list)
    written: bool = False
    #: the database's system model id (cutoff, substitution) and methodology version; "" when the
    #: workbook records none (built before the system model was declared)
    system_model: str = ""
    methodology_version: str = ""
    #: "<activity> -> <successor>" of every deprecated activity (installed, with a pointer)
    superseded: list[str] = field(default_factory=list)
    #: elementary flows linked by their biosphere3 UUID, and by name, categories and unit
    biosphere_by_uuid: int = 0
    biosphere_by_name: int = 0
    #: ADR 0060: what the elementary exchanges link to ("open": the FEDEFL flows; "biosphere3"), the
    #: flows added to the open flow list's database, and the methods written
    flow_list: str = "biosphere3"
    flows_added: int = 0
    methods: list[str] = field(default_factory=list)
    #: ADR 0059: the region hierarchy of the workbook (code -> parent), and whether *location*
    #: relocated the Atlas inputs (False: the build's links, each activity at its own location)
    parents: dict[str, str] = field(default_factory=dict)
    relocated: bool = False
    #: ADR 0047, ADR 0059: market routes without an Atlas process, linked to the build's background
    #: stand-in (an estimate), and those left out (a cut-off: the market is short by their share)
    route_stand_ins: list[str] = field(default_factory=list)
    route_gaps: list[str] = field(default_factory=list)
    #: ``leave_out_gaps=True``: the mapping gaps left out of the database (process-library ADR 0065)
    gaps_left_out: list[str] = field(default_factory=list)

    #: ADR 0076: fraction of direct nonzero technosphere keys targeting proxies or screening open activities
    screening_shares: dict[tuple[str, str], float] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.written and not self.unlinked

    def _graph(self) -> tuple[dict[str, list[AtlasLink]], list[AtlasLink]]:
        """The Atlas links by consumer, and the links of the activities nothing in the Atlas takes."""
        by_consumer: dict[str, list[AtlasLink]] = {}
        for link in self.atlas_links:
            by_consumer.setdefault(link.consumer_code, []).append(link)
        providers = {link.provider_code for link in self.atlas_links}
        return by_consumer, [link for link in self.atlas_links if link.consumer_code not in providers]

    def _paths(self) -> Iterator[str]:
        by_consumer, tops = self._graph()

        def down(link: AtlasLink, seen: tuple[str, ...]) -> Iterator[str]:
            below = [x for x in by_consumer.get(link.provider_code, []) if x.provider_code not in seen]
            if not below:
                yield link.provider
            for x in below:
                for tail in down(x, (*seen, x.provider_code)):
                    yield f"{link.provider} <- {tail}"

        for link in tops:
            for tail in down(link, (link.consumer_code, link.provider_code)):
                yield f"{link.consumer} <- {tail}"

    def chains(self, limit: int | None = CHAIN_LIMIT) -> list[str]:
        """The supply chains of the inputs linked inside the Atlas: ``consumer <- market <- plant``,
        from the activities nothing in the Atlas takes, the first *limit* of them (None: all; a
        whole library has far more paths than fit in memory, so prefer ``chain_summary``)."""
        return list(itertools.islice(self._paths(), limit))

    def chain_summary(self) -> list[dict]:
        """Per activity nothing in the Atlas takes, its supply chain in bounded form: its Atlas
        inputs, the Atlas activities its chain reaches (markets, plants, proxies; each once) and
        the number of levels down to the deepest of them (the shortest way to each)."""
        by_consumer, tops = self._graph()
        labels = {link.consumer_code: link.consumer for link in tops}
        rows = []
        for code in dict.fromkeys(link.consumer_code for link in tops):
            seen, level, depth = {code}, [code], 0
            while level:
                below = [x.provider_code for c in level for x in by_consumer.get(c, []) if x.provider_code and x.provider_code not in seen]
                below = list(dict.fromkeys(below))
                seen.update(below)
                depth += bool(below)
                level = below
            rows.append({"activity": labels[code], "code": code, "inputs": len(by_consumer[code]), "reached": len(seen) - 1, "levels": depth})
        return rows

    def regional(self, code: str | None = None) -> dict:
        """The chain-level check (ADR 0059): of the Atlas inputs of activity *code* and of
        everything it takes from the Atlas, down the chain (through markets to their suppliers
        and their inputs), how many took the market of the region asked for (``regional``), fell
        back (``fallback``: a market up the hierarchy, or the plant gate where the product has
        markets of other regions), or are plants (``plant``: no market of the product, or pinned;
        the plant is installed with the region's site inputs). Shares of the inputs, every
        fallback with its reason, and the pinned inputs that bypass a market of their chain.
        Without *code*: every input of the database."""
        if code is None:
            inputs = [link for link in self.atlas_links if link.regional]
        else:
            by_consumer: dict[str, list[AtlasLink]] = {}
            for link in self.atlas_links:
                by_consumer.setdefault(link.consumer_code, []).append(link)
            inputs, seen, todo = [], {code}, [code]
            while todo:
                for link in by_consumer.get(todo.pop(), []):
                    if link.regional:
                        inputs.append(link)
                    if link.provider_code and link.provider_code not in seen:
                        seen.add(link.provider_code)
                        todo.append(link.provider_code)
        counts = {kind: sum(1 for link in inputs if link.regional == kind) for kind in ("regional", "fallback", "plant")}
        total = len(inputs)
        return {
            "activity": code, "location": self.location if self.relocated else None, "inputs": total, **counts,
            "share_regional": counts["regional"] / total if total else None, "share_fallback": counts["fallback"] / total if total else None,
            "fallbacks": [f"{link.consumer} <- {link.provider} ({link.key}): {link.requested} -> {link.used or 'plant'}: {link.fallback}" for link in inputs if link.fallback],
            "bypassed": [f"{link.consumer} ({link.key}) pinned to {link.provider}; not taken: {', '.join(link.bypassed(self.parents))}" + (f" ({link.note})" if link.note else "")
                         for link in inputs if link.bypassed(self.parents)],
            "yielded": [f"{link.consumer} ({link.key}): {link.note}, now {link.provider_code}" for link in inputs if link.note.startswith("pin yielded")],
        }

    def summary(self) -> str:
        kinds: dict[str, int] = {}
        for link in self.atlas_links:
            kinds[link.kind] = kinds.get(link.kind, 0) + 1
        lines = [
            f"{self.database}: {self.activities} activities, {self.exchanges} exchanges from {self.source}",
            (f"background {self.background!r}" if self.background else "no background (the open background variant, ADR 0052)")
            + f", biosphere {self.biosphere!r}, site location {self.location}"
            + (" (the workbook's default: pass location=...)" if self.location_is_default else ""),
            f"system model: {SYSTEM_MODELS.get(self.system_model, self.system_model or 'not recorded')}"
            + (f" ({self.system_model})" if self.system_model in SYSTEM_MODELS else "")
            + (f"; methodology {self.methodology_version}" if self.methodology_version else ""),
            f"linked inside the Atlas: {len(self.atlas_links)}"
            + (f" ({', '.join(f'{k} {v}' for k, v in sorted(kinds.items()))})" if kinds else "")
            + f"; treatment links with flipped sign: {len(self.sign_flipped)}",
            f"elementary flows ({'the open list, FEDEFL' if self.flow_list == 'open' else 'biosphere3'}) linked by UUID: {self.biosphere_by_uuid}; "
            f"by name and categories: {self.biosphere_by_name}" + (f"; flows added to {self.biosphere!r}: {self.flows_added}" if self.flows_added else ""),
        ]
        if self.screening_shares and not self.background:
            lines.append("Screening results: see report.screening_shares[(process_id, dataset_id)] for the direct input fraction.")
        if self.methods:
            lines.append(f"methods written: {', '.join(self.methods)}")
        chain = self.regional()
        if chain["inputs"]:
            lines.append(
                f"regional supply chains (ADR 0059): {'every Atlas input installed for ' + self.location if self.relocated else 'the build links, each activity at its own location (pass location=... to install the chain for one region)'}; "
                f"{chain['inputs']} Atlas inputs: {chain['regional']} regional, {chain['fallback']} fallback, {chain['plant']} plant or pinned"
                + (f" ({len(chain['bypassed'])} pinned past a market of their region)" if chain["bypassed"] else "")
            )
        if self.superseded:
            lines.append(f"deprecated activities (installed, superseded): {len(self.superseded)}")
            lines += [f"  - {text}" for text in self.superseded]
        lines += [f"  - {link}" for link in self.atlas_links]
        chains = self.chains(limit=CHAIN_LINES + 1)
        if len(chains) <= CHAIN_LINES:
            if chains:
                lines.append("supply chains inside the Atlas:")
                lines += [f"  - {chain}" for chain in chains]
        else:  # bounded: one line per activity, never every path (a library has millions)
            lines.append(f"supply chains inside the Atlas (more than {CHAIN_LINES} paths: per activity nothing in the Atlas takes, its Atlas inputs, the Atlas activities its chain reaches and its levels; report.chains(limit=...) lists paths):")
            lines += [f"  - {row['activity']}: {row['inputs']} inputs, reaches {row['reached']}, {row['levels']} levels" for row in self.chain_summary()]
        if self.route_stand_ins or self.route_gaps:
            lines.append(
                f"market routes without an Atlas process (ADR 0047): {len(self.route_stand_ins)} linked to the build's background stand-in (an estimate), "
                f"{len(self.route_gaps)} left out (a cut-off: the market is short by their share, not renormalised)"
            )
            lines += [f"  - stand-in: {text}" for text in self.route_stand_ins]
            lines += [f"  - left out: {text}" for text in self.route_gaps]
        if self.gaps_left_out:
            lines.append(f"mapping gaps left out (leave_out_gaps=True; they count as nothing, the results are low): {len(self.gaps_left_out)}")
            lines += [f"  - left out: {text}" for text in self.gaps_left_out]
        lines += [f"warning: {w}" for w in self.warnings]
        if self.unlinked:
            lines.append(f"NOT WRITTEN: {len(self.unlinked)} unlinked exchange(s):")
            lines += [f"  - {u['activity']}: {u['type']} {u['name']!r} [{u.get('location') or u.get('categories') or ''}] ({u['unit']})" for u in self.unlinked]
        else:
            lines.append("written" if self.written else "not written")
        return "\n".join(lines)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve(path_or_version: str | Path) -> Path:
    """The workbook: a path to it, a directory holding the Atlas ``index.json`` (or ``lci/``
    with one), or a version whose ``cheme-as-code-atlas-<version>.xlsx`` is in the current
    directory. A workbook listed in an ``index.json`` beside it must match its sha256."""
    path = Path(path_or_version)
    if path.is_dir():
        index = path / "index.json" if (path / "index.json").is_file() else path / "lci" / "index.json"
        if not index.is_file():
            raise FileNotFoundError(f"{path}: no index.json (the Atlas LCI download folder)")
        files = [f for f in json.loads(index.read_text(encoding="utf-8"))["files"] if f["name"].endswith(".xlsx")]
        if len(files) != 1:
            raise FileNotFoundError(f"{index}: expected one workbook, found {len(files)}")
        path = index.parent / files[0]["name"]
    elif not path.is_file() and path.suffix != ".xlsx":
        path = Path(f"cheme-as-code-atlas-{path_or_version}.xlsx")
    if not path.is_file():
        raise FileNotFoundError(f"{path}: not found (download it from the Process Atlas, Download LCI)")
    index = path.parent / "index.json"
    if index.is_file():
        listed = {f["name"]: f["sha256"] for f in json.loads(index.read_text(encoding="utf-8")).get("files", [])}
        if path.name in listed and listed[path.name] != _sha256(path):
            raise ValueError(f"{path}: sha256 differs from {index}; the download is incomplete or modified")
    return path


def _biosphere(bd, given: str | None) -> str:
    if given:
        if given not in bd.databases:
            raise ValueError(f"no biosphere database {given!r} in project {bd.projects.current!r}")
        return given
    if bd.config.biosphere in bd.databases:
        return bd.config.biosphere
    found = sorted(d for d in bd.databases if d.endswith("biosphere") or d.startswith("biosphere"))
    if len(found) != 1:
        raise ValueError(f"cannot tell the biosphere database ({', '.join(found) or 'none found'}): pass biosphere=...")
    return found[0]


def _plain(text: str) -> str:
    return "".join(c for c in text.lower() if c.isalnum())


def _link_by_uuid(bd, importer, bio: str, report: InstallReport) -> None:
    """Link every biosphere exchange that names a biosphere3 UUID (``atlas flow uuid``) to the
    flow of that code in *bio*, if there is one and its unit is the exchange's. The rest is left
    to the name, categories and unit match."""
    for ds in importer.data:
        for exc in ds["exchanges"]:
            uuid = exc.get("atlas flow uuid")
            if exc.get("type") != "biosphere" or exc.get("input") or not uuid:
                continue
            try:
                node = bd.get_node(database=bio, code=uuid)
            except Exception:  # bw2data raises its own lookup errors (UnknownObject, DoesNotExist)
                continue
            if node.get("unit") in (None, exc.get("unit")):
                exc["input"] = node.key
                report.biosphere_by_uuid += 1


def _open_profile(meta: dict, background: str | None, expect: dict[str, str] | None) -> str | None:
    """The background database to link: *background*, or None for the open background variant
    (``atlas background profile: open``, ADR 0052), which links no background. An open database
    refuses another background than the untouched default, and *expect*; a database linked by
    name refuses None."""
    if str(meta.get("atlas background profile") or "") == "open":
        if background not in (None, DEFAULT_BACKGROUND, "open") or any((expect or {}).values()):
            raise ValueError(
                "this is the open background variant of the Atlas database (ADR 0052): it links no background database, "
                "only the biosphere; call install() without background and expect"
            )
        return None
    if background is None or background == "open":
        raise ValueError("this database links its background by name: pass background=<your background database> (or install the -open variant)")
    return background


def _flow_biosphere(bd, meta: dict, flows: str, biosphere: str | None, background: str | None, expect: dict[str, str] | None) -> str:
    """The biosphere database to link (ADR 0060): the open flow list's own (``fedefl-<version>``,
    created or completed later) for ``flows="open"``, else biosphere3 as before."""
    if flows == "open":
        return biosphere or str(meta.get("atlas flow list"))
    return _check_background(bd, background, biosphere, expect) if background is not None else _biosphere(bd, biosphere)


def _prepare_flows(bd, importer_data: list[dict], flows: str, bio: str, tables: dict[str, list[dict]], report: InstallReport) -> None:
    """Before linking: complete the open flow list's database, or turn the open variant's flows
    back into biosphere3 ones (``flows.py``)."""
    report.flow_list = flows
    rows = tables.get("elementary_flows") or []
    if flows == "open":
        report.flows_added = fl.ensure_open_flows(bd, bio, rows)
    else:
        for ds in importer_data:
            fl.to_biosphere3(ds["exchanges"], rows)


def _site_version(exc: dict, location: str, codes: set[str], report: InstallReport) -> None:
    """An exchange to an open background activity that follows the site (ADR 0052): the
    activity's version at the install *location* (code ``open:<id>:<location>`` among *codes*),
    else at the first region up the hierarchy that has one (ADR 0059), else its stated fallback
    (``atlas open fallback``), with a warning in the report."""
    fallback = exc.get("atlas open fallback")
    code = str(exc.get("atlas code") or "")
    if not fallback or not code.startswith("open:"):
        return
    base = code.rsplit(":", 1)[0]
    versions = {c.rsplit(":", 1)[1] for c in codes if c.rsplit(":", 1)[0] == base}
    chosen, reason = resolve_region(versions, location, report.parents, str(fallback), last=None)
    chosen = chosen or str(fallback)
    if reason:
        warning = f"{base} has no version for the site location {location}: {chosen} is used ({reason}; open background ADR 0052, region hierarchy ADR 0059)"
        if warning not in report.warnings:
            report.warnings.append(warning)
    exc["location"] = chosen
    exc["atlas code"] = f"{base}:{chosen}"


def _background_sites(bd, background: str, data: list[dict], name: str, report: InstallReport) -> None:
    """A background input that follows the site (``atlas location rule: site``; grid
    electricity, natural gas) whose activity *background* does not hold at the site location
    takes the first region up the hierarchy at which it does (ADR 0059), with a warning; where
    none has it, the exchange stays at the site and is reported unlinked, as before."""
    wanted = {
        (exc.get("name"), exc.get("reference product"))
        for ds in data for exc in ds["exchanges"]
        if exc.get("atlas location rule") == "site" and exc.get("type") == "technosphere" and exc.get("database") != name and not exc.get("input") and not exc.get("atlas open fallback")
    }
    if not wanted:
        return
    try:
        from bw2data.backends import ActivityDataset as AD
    except ImportError:  # another bw2data layout: leave the site exchanges to the matching
        return
    names = sorted({n for n, _ in wanted if n})
    locations: dict[tuple, set[str]] = {}
    for row in AD.select(AD.name, AD.product, AD.location).where((AD.database == background) & (AD.name.in_(names))):
        locations.setdefault((row.name, row.product), set()).add(row.location)
    for ds in data:
        for exc in ds["exchanges"]:
            if exc.get("atlas location rule") != "site" or exc.get("type") != "technosphere" or exc.get("database") == name or exc.get("input") or exc.get("atlas open fallback"):
                continue
            found = locations.get((exc.get("name"), exc.get("reference product")), set())
            site = str(exc.get("location") or "")
            if site in found:
                continue
            chosen, reason = resolve_region(found, site, report.parents, last=None)
            if chosen is None:
                continue  # unlinked, and reported so
            exc["location"] = chosen
            warning = f"{background}: {exc.get('name')} has no activity for the site location {site}: {chosen} is used ({reason}; region hierarchy, ADR 0059)"
            if warning not in report.warnings:
                report.warnings.append(warning)


def _check_background(bd, background: str, biosphere: str | None, expect: dict[str, str] | None) -> str:
    """Check *background* against *expect*; return the biosphere database's name."""
    if background not in bd.databases:
        raise ValueError(f"no background database {background!r} in project {bd.projects.current!r}")
    bio = _biosphere(bd, biosphere)
    meta = bd.databases[background]
    for key, want in (expect or {}).items():
        if key not in IDENTITY:
            raise ValueError(f"expect: unknown key {key!r} (one of {', '.join(IDENTITY)})")
        found = str(meta.get(key) or "")
        if want and found != want:
            raise ValueError(
                f"background {background!r} records {key} {found or '(none)'!r}, expected {want!r}; "
                f"import that database, or, when it is that one, record it: "
                f"bd.databases[{background!r}][{key!r}] = {want!r}; bd.databases.flush()"
            )
    return bio


def _link_external(bd, importer, background: str | None, bio: str, report: InstallReport) -> None:
    """Link the biosphere (UUID first, then name, categories, unit) and the background (name,
    reference product, unit, location; none for the open variant); flip the sign of a link to a
    treatment activity; count and list what stays unlinked."""
    _link_by_uuid(bd, importer, bio, report)
    importer.match_database(bio, fields=BIOSPHERE_FIELDS, edge_kinds=["biosphere"])
    if background is not None:
        importer.match_database(background, fields=TECHNOSPHERE_FIELDS, edge_kinds=["technosphere"])

    for ds in importer.data:
        report.activities += 1
        for exc in ds["exchanges"]:
            report.exchanges += 1
            if exc.get("type") == "biosphere" and exc.get("input"):
                report.biosphere_by_name += 1
            if not exc.get("input"):
                report.unlinked.append(
                    {k: exc.get(k) for k in ("name", "type", "unit", "location", "reference product", "categories", "atlas key")}
                    | {"activity": _label(ds)}
                )
            elif exc["type"] == "technosphere" and exc["input"][0] == background:
                node = bd.get_node(database=exc["input"][0], code=exc["input"][1])
                if sum(e["amount"] for e in node.production()) < 0:
                    exc["amount"] = -exc["amount"]
                    if exc.get("uncertainty type") == 2:
                        exc["negative"] = exc["amount"] < 0
                    report.sign_flipped.append(f"{_label(ds)}: {exc['name']}")
    report.biosphere_by_name -= report.biosphere_by_uuid  # counted above: every linked biosphere exchange


def _check_system_model(bd, background: str | None, report: InstallReport) -> None:
    """Warn when the background records another system model than the Atlas database's."""
    if background is None:
        return
    theirs = str(bd.databases[background].get("system_model") or "")
    if theirs and report.system_model and _plain(report.system_model) not in _plain(theirs):
        report.warnings.append(f"background {background!r} records system model {theirs!r}; the Atlas database is {report.system_model!r}: do not mix them in one study")


def _fixed_region(exc: dict, kind: str, requested: str) -> tuple:
    """The region fields of a fixed Atlas link: a pinned input (``link.dataset``) asked for
    *requested*, keeps its plant, and names the markets of its product; other links (a market's
    suppliers, a proxy) are not inputs of a region."""
    if kind != "pinned":
        return ()
    return (requested, "", "", tuple(str(exc.get("atlas markets") or "").split()), _pin_note(exc))


def _pin_note(exc: dict) -> str:
    fixed = exc.get("atlas pin fixed")
    return f"pin fixed in every region: {fixed}" if fixed else ""


def _yield_pin(exc: dict, requested: str, parents: dict[str, str], rows: dict[str, dict]) -> tuple | None:
    """ADR 0059: in an install for a region, a pinned input (``atlas link: pinned``) whose
    product has a market on the consumer's region chain (the chain only: no RER step, no market
    of another region) takes that market instead of its plant, unless the build marked the pin
    fixed (``atlas pin fixed``). Rewrites the exchange's target and returns the region fields of
    its link (requested, used, fallback, markets, note), else None."""
    markets = tuple(str(exc.get("atlas markets") or "").split())
    if exc.get("atlas link") != "pinned" or exc.get("atlas pin fixed") or not markets:
        return None
    by_region = {_region_of(code): code for code in markets}
    region, reason = resolve_region(by_region, requested, parents, last=None)
    if region is None:
        return None
    code, row, plant = by_region[region], rows[by_region[region]], str(exc.get("atlas code") or "")
    head = str(exc.get("atlas check") or "").rpartition("; boundary ")[0]
    exc.update({
        "name": row["name"], "reference product": row["reference product"], "location": row["location"], "atlas code": code, "atlas link": "market",
        "atlas check": f"{head}; boundary delivered (market of {region}, chosen at install for {requested}: transport and losses included)" if head else "",
    })
    return (requested, region, reason or "", markets, f"pin yielded to market (pinned to {plant})")


def _route_gap(exc: dict) -> bool:
    """A market's route without an Atlas process, exported unlinked by the build (ADR 0047)."""
    return exc.get("type") == "technosphere" and bool(exc.get("atlas gap")) and str(exc.get("atlas key") or "").startswith("route:")


def _route_stand_ins(data: list[dict]) -> None:
    """ADR 0059: with a background, a market's route without an Atlas process takes the stand-in
    the build names (the product's background activity), to be linked like any background input."""
    for ds in data:
        for exc in ds["exchanges"]:
            if _route_gap(exc) and exc.get("atlas stand-in activity"):
                exc.update({"name": exc["atlas stand-in activity"], "reference product": exc["atlas stand-in reference product"], "location": exc["atlas stand-in location"]})


def _route_gaps(data: list[dict], report: InstallReport) -> None:
    """After linking (ADR 0047, ADR 0059): a market's route linked to its stand-in is reported as
    an estimate; one left without a partner is taken out of its market (a cut-off, reported with
    its amount and reason, never renormalised) instead of blocking the write."""
    cut: set[tuple[str, str]] = set()
    for ds in data:
        kept = []
        for exc in ds["exchanges"]:
            if _route_gap(exc):
                route = f"{_label(ds)}: {exc['atlas key']} ({exc['amount']:.4g} {exc.get('unit', '')})"
                if not exc.get("input"):
                    report.route_gaps.append(f"{route}: {exc['atlas gap']}")
                    cut.add((_label(ds), str(exc["atlas key"])))
                    continue
                report.route_stand_ins.append(f"{route} <- {exc['name']} | {exc.get('reference product', '')} [{exc.get('location', '')}]")
            kept.append(exc)
        ds["exchanges"] = kept
    report.unlinked = [u for u in report.unlinked if (u["activity"], str(u.get("atlas key") or "")) not in cut]


def _leave_out_gaps(data: list[dict], report: InstallReport) -> None:
    """``leave_out_gaps=True`` (process-library ADR 0065): a mapping gap (``atlas gap``, not a
    market's route) is left out of its activity and listed, as the EcoSpold2 archive and the
    results table leave it out, instead of blocking the write."""
    for ds in data:
        kept = []
        for exc in ds["exchanges"]:
            if exc.get("atlas gap") and not _route_gap(exc):
                report.gaps_left_out.append(f"{_label(ds)}: {exc.get('atlas key')} ({exc['amount']:.4g} {exc.get('unit', '')}): {exc['atlas gap']}")
                continue
            kept.append(exc)
        ds["exchanges"] = kept


def _label(ds: dict) -> str:
    return f"{ds.get('name')} | {ds.get('reference product', '')}"


def _screening_shares(data: list[dict], rows: dict) -> dict[tuple[str, str], float]:
    """ADR 0076. Multifunctional exchanges already carry the selected input tuple."""
    inputs = {}
    for ds in data:
        if ds.get("atlas dataset"):
            keys = inputs.setdefault((ds["atlas process"], ds["atlas dataset"]), {})
            for exc in ds["exchanges"]:
                if exc["type"] == "technosphere" and exc["amount"]:
                    code = exc["input"][1] if exc.get("input") else exc.get("atlas code")
                    target = rows.get(code, {})
                    keys[exc["atlas key"]] = (
                        bool(target.get("atlas proxy") or exc.get("atlas proxy"))
                        or (bool(target.get("atlas open")) and target.get("atlas data quality") == "screening")
                    )
    return {dataset: sum(keys.values()) / len(keys) if keys else 0.0 for dataset, keys in inputs.items()}


def install(
    path_or_version: str | Path,
    background: str | None = DEFAULT_BACKGROUND,
    biosphere: str | None = None,
    location: str | None = None,
    prefer_atlas: bool | str = True,
    overwrite: bool = False,
    expect: dict[str, str] | None = None,
    pin: Iterable[str] = (),
    flows: str | None = None,
    methods: bool = True,
    leave_out_gaps: bool = False,
) -> InstallReport:
    """Import the Atlas workbook into the current project, linked to *background* (e.g. your
    ecoinvent database) and *biosphere* (default ``biosphere3``, else the one ``*biosphere``
    database). *location* is the plant site for site-specific inputs such as grid electricity.
    Refuses to replace an existing database of the same name unless *overwrite*. Writes only
    when every exchange is linked; the report lists any that are not.

    *expect* (``{"provider": "ecoinvent", "version": "3.10", "system_model": "cutoff"}``, any
    of them) is checked against the background's metadata (``bd.databases[background]``): a
    local database name alone does not identify a database, and the mappings are written for
    one provider, version and system model. A mismatch refuses; without *expect* the report
    says the background was matched by name only (``verified`` false).

    *prefer_atlas*: ``True`` or ``"market"`` links an input another Atlas process makes to the
    Atlas activity the build chose, the market of its grade where one exists; ``"plant"`` links
    it to the plant beside the market instead (at the plant gate: no distribution or losses);
    ``False`` keeps the background. *pin* names single inputs that go to the plant while the
    rest go to the market: a consuming activity's code, or ``"<code>/<atlas key>"`` for one of
    its inputs. The report lists every Atlas-to-Atlas link with the build's compatibility check
    and the supply chains (``report.chains()``).

    The open background variant (``-open``, ADR 0052) is installed with no background: leave
    *background* and *expect* out (or pass ``background="open"``); it links inside itself and to the
    biosphere only. Its elementary flows (ADR 0060): *flows* ``"open"`` (its default) creates the
    FEDEFL flows it names in the biosphere database ``fedefl-<version>`` (or *biosphere*) and, with
    *methods*, the methods it carries (IPCC AR6 GWP100 and GWP20, TRACI 2.2, cumulative energy demand); ``"biosphere3"`` links the same
    exchanges to biosphere3 (*biosphere*, default as above) through its crosswalk, so that your
    ecoinvent methods apply, and writes its methods for those flows too.

    *leave_out_gaps*: a database with mapping gaps (``atlas gap``, ``lci/gaps.json``) is refused
    by default; ``True`` leaves those exchanges out (they count as nothing, so the results of the
    activities that reach them are low) and lists them in ``report.gaps_left_out``, as the
    EcoSpold2 archive and the open variant's results table do (process-library ADR 0065)."""
    import bw2data as bd
    import bw2io as bi
    from bw2io.strategies import link_iterable_by_fields

    mode = "market" if prefer_atlas is True else prefer_atlas or None
    if mode not in (None, *PREFER):
        raise ValueError(f"prefer_atlas: {prefer_atlas!r} is not True, False, 'market' or 'plant'")
    path = resolve(path_or_version)
    importer = bi.ExcelImporter(str(path))
    background = _open_profile(importer.metadata, background, expect)
    flow_list = fl.flow_list_of(importer.metadata, flows)
    tables = fl.read_workbook_tables(path)
    bio = _flow_biosphere(bd, importer.metadata, flow_list, biosphere, background, expect)
    name = importer.db_name
    if name in bd.databases and not overwrite:
        raise ValueError(f"database {name!r} exists in project {bd.projects.current!r}; pass overwrite=True to replace it")
    default_site = str(importer.metadata.get("atlas default site location") or "GLO")
    report = InstallReport(
        name, str(path), background or "", bio, location or default_site, location is None, prefer_atlas, verified=any((expect or {}).values()),
        system_model=str(importer.metadata.get("atlas system model") or ""), methodology_version=str(importer.metadata.get("atlas methodology version") or ""),
    )
    _check_system_model(bd, background, report)
    report.parents, report.relocated = _parents(importer.metadata), location is not None
    codes = {str(ds.get("code") or "") for ds in importer.data}
    rows = {str(ds.get("code") or ""): ds for ds in importer.data}

    pins, used = set(pin), set()
    for ds in importer.data:
        code = str(ds.get("code") or "")
        if ds.get("atlas superseded by"):
            report.superseded.append(f"{_label(ds)} -> {ds['atlas superseded by']}")
        for exc in ds["exchanges"]:
            if exc.get("atlas pedigree"):
                scores = [int(x) for x in str(exc["atlas pedigree"]).split(",")]
                exc["pedigree"] = dict(zip(PEDIGREE_KEYS, scores, strict=True))
            if exc.get("atlas location rule") == "site":
                exc["location"] = report.location
                _site_version(exc, report.location, codes, report)
            if exc.get("type") == "production":
                continue
            # a market's supplier, link.dataset (an exchange on an Atlas proxy that names an Atlas
            # activity, such as wastewater to the utility's treatment, is an alternative below)
            requested = location or str(ds.get("location") or "")
            if exc.get("database") == name and exc.get("atlas code") and not exc.get("atlas activity"):
                keys = {code, f"{code}/{exc.get('atlas key')}"} & pins
                used |= keys
                # ADR 0059: in an install for a region a pin yields to the region's market (unless fixed, or pinned by pin=)
                region = _yield_pin(exc, requested, report.parents, rows) if mode == "market" and report.relocated and not keys else None
                kind = exc.get("atlas link") or "fixed"
                region = region or _fixed_region(exc, kind, requested)
                provider = f"{exc.get('name')} | {exc.get('reference product', '')}"
                report.atlas_links.append(AtlasLink(_label(ds), code, str(exc.get("atlas key") or ""), provider, exc["atlas code"], kind, exc.get("atlas check") or "", *region))
            elif mode and exc.get("atlas activity"):
                keys = {code, f"{code}/{exc.get('atlas key')}"} & pins
                used |= keys
                region = ("", "", tuple(str(exc.get("atlas markets") or "").split()))
                if mode == "market" and not keys:  # ADR 0059: the market of the region asked for
                    region = _relocate(exc, requested, report.parents, rows, "atlas code")
                plant = (mode == "plant" or keys) and exc.get("atlas plant activity")
                prefix, kind, check = ("atlas plant ", "pinned", exc.get("atlas plant check")) if plant else ("atlas ", exc.get("atlas link") or "plant", exc.get("atlas check"))
                exc.update({"name": exc[f"{prefix}activity"], "reference product": exc[f"{prefix}reference product"], "location": exc[f"{prefix}location"], "database": name})
                exc.pop("atlas proxy", None)
                provider = f"{exc['name']} | {exc['reference product']}"
                report.atlas_links.append(AtlasLink(_label(ds), code, str(exc.get("atlas key") or ""), provider, str(exc.get(f"{prefix}code") or ""), kind, check or "", requested, *region))
    # Count the selected providers after relocation, before dropping any gaps.
    report.screening_shares = _screening_shares(importer.data, rows)

    for unused in sorted(pins - used):
        report.warnings.append(f"pin {unused!r} matched no input linked inside the Atlas")
    for link in report.atlas_links:
        if link.check and not link.compatible:
            report.warnings.append(f"incompatible Atlas link: {link}")

    if background is not None:
        _background_sites(bd, background, importer.data, name, report)
        _route_stand_ins(importer.data)

    # The importer's own biosphere step links against config.biosphere; link against *bio* instead.
    importer.strategies = [
        s for s in importer.strategies if not (isinstance(s, functools.partial) and s.func is link_iterable_by_fields)
    ]
    importer.apply_strategies()
    if leave_out_gaps:
        _leave_out_gaps(importer.data, report)
    _prepare_flows(bd, importer.data, flow_list, bio, tables, report)
    _link_external(bd, importer, background, bio, report)
    _route_gaps(importer.data, report)
    if report.unlinked:
        return report

    if name in bd.databases:
        del bd.databases[name]
    importer.metadata.update({"atlas background": background or "", "atlas biosphere": bio, "atlas site location": report.location, "atlas prefer_atlas": prefer_atlas, "atlas flows": flow_list})
    importer.write_database(activate_parameters=False)
    report.written = True
    if methods:
        report.methods = fl.write_methods(bd, bio, flow_list, tables)
    return report
