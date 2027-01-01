"""The linked network of an Atlas LCI build and the LCIA results table of the open variant (ADR 0066).

The build's activities (the workbook's, allocated and single-output, per 1 unit of their reference
product) are linked here exactly as ``cheme_as_code_lci.install()`` links them with its defaults (no
``location``: the build's links stay, site inputs at the workbook's default site; ``prefer_atlas``: an
input another Atlas activity makes goes to it), so that every format written from the network agrees
with the installed workbook:

- :func:`network`: per activity its technosphere inputs by provider code (an exchange linked inside the
  database, by name, reference product, location and unit, as bw2io's linking does; ``atlas activity``
  first, as ``prefer_atlas``), its elementary exchanges by flow UUID, the inputs that link a background
  by name (the default variant), and what is left out: a mapping gap (``atlas gap``, ADR 0022) and a
  market's route without an Atlas process (ADR 0047), which the installer cuts too;
- :func:`scores`: the open variant's cradle-to-gate results with the library's IPCC AR6 method (ADR
  0060), from one sparse LU factorisation of the technosphere matrix: ``A^T y = B^T c`` gives every
  activity's score at once; each activity's flags come from a walk of the same network (:func:`reaching`). No result enters an
  entry of ``datapackage.json`` (ADR 0015);
- :func:`results_rows` and :func:`write_results`: ``lci/<database>-lcia-results.csv``, one row per
  activity and indicator with the activity's data-quality status, reference year, main sources and
  ``flags``: what the result contains or leaves out anywhere in its supply chain (``RESULT_FLAGS``);
- :func:`own_ratings` and :func:`supply_chain_quality`: every activity's data quality rating over its
  supply chain (ADR 0076), each input's own supply-chain rating weighted by its absolute share of the
  activity's GWP100, in every variant (``datapackage.json`` ``activities[].supply_chain_quality``; in
  the open variant also columns of the results table).

Numbers are computed results of the library's own CC BY 4.0 data and method; no third-party value
is used.
"""

from __future__ import annotations

import csv
import io
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

#: ADR 0066: the results table's columns, in order (the website and docs/using-the-lci-database.md rely on them)
RESULT_COLUMNS = (
    "code", "activity", "reference product", "location", "unit", "indicator", "value", "value unit",
    "data-quality status", "reference year", "main sources", "flags",
    # ADR 0076: appended, so that a reader of the earlier columns is unaffected
    "own-process DQR", "supply-chain TeR", "supply-chain GeR", "supply-chain TiR", "supply-chain DQR", "supply-chain DQR (PEF-style)", "supply-chain DQR basis",
)
RESULTS_FORMAT = "Atlas LCIA results (CSV)"
RESULTS_SCHEMA = "cheme-as-code/lci-lcia-results/v1"
#: ADR 0066: the flags of a result, each true when anywhere in the supply chain (the activity included)
RESULT_FLAGS = {
    "mapping gap": "an exchange has no mapping yet and is exported unlinked (ADR 0022): it counts no burden, so the result may be low",
    "route cut off": "a market's route without an Atlas process is left out of its market (ADR 0047): its share counts no burden",
    "input-output estimate": "an input-output estimate (ADR 0062) stands for a process; the percentage is its direct share of GWP100",
    "estimate proxy": "an estimate proxy (ADR 0039) stands for a substance no library process makes",
    "ASSUMED parts": "an exchange is an ASSUMED value or a screening proxy's assumed amount",
    "site inputs at": "inputs that follow the plant site (grid electricity, steam, ...) are taken at this location, the build's default site",
}

#: ADR 0076: the rated indicators, 1 (best) to 5, as core's ``lca.quality`` gives them: technological,
#: geographical and temporal representativeness, and precision (the pedigree's reliability)
QUALITY_INDICATORS = ("TeR", "GeR", "TiR", "P")
#: ADR 0076: the (TeR, P) of an activity that states no rating of its own, by what it is. ASSUMED
#: conventions of this library until #1791 settles the open background's scale, not values of a guideline.
QUALITY_DEFAULTS = {
    "open background, sourced": (2, 3),
    "open background, screening": (4, 4),
    "input-output estimate": (5, 4),  # a sector average, never the process (ADR 0062)
    "estimate proxy": (4, 4),  # TeR as the penalty of ADR 0039
    "screening proxy": (4, 4),
    "market": (3, 3),
    "dataset without a rating": (5, 5),
}
#: ADR 0076: the kinds whose supply-chain rating is never better than their own default: an estimate
#: made only of well-rated inputs is still an estimate
QUALITY_ESTIMATES = frozenset({"open background, screening", "input-output estimate", "estimate proxy", "screening proxy"})
#: ADR 0076: the year an open activity's reference year is aged against; fixed, so that a rebuild of the
#: same data gives the same rating
QUALITY_YEAR = 2026
#: ADR 0076: TiR without a stated year: of a proxy (secondary data, as core scores it), of anything else (core: undeclared)
UNDATED_PROXY, UNDATED = 3, 5
QUALITY_BASIS = "IPCC AR6 GWP100, absolute contributions"
#: ADR 0076: what the weights were solved on, per variant
QUALITY_NETWORKS = {
    "own": "this database",
    "open": "the same foreground linked to the library's open background (ADR 0052), which stands in for the background this database only names",
}


class NetworkError(Exception):
    """A technosphere exchange whose provider is not an activity of the database."""


@dataclass
class Node:
    code: str
    activity: Any
    #: provider code -> net amount per unit of this activity's product (the technosphere matrix)
    inputs: dict[str, float] = field(default_factory=dict)
    #: provider code -> the signed amount of each exchange with it, not netted: a purchase and a credit
    #: of one provider are two contributions to a data quality rating (ADR 0076)
    input_amounts: dict[str, list[float]] = field(default_factory=dict)
    #: elementary flow UUID (``atlas flow uuid``) -> amount per unit
    flows: dict[str, float] = field(default_factory=dict)
    #: background inputs linked by name (the default variant): the exchanges as the workbook has them
    background: list[dict] = field(default_factory=list)
    #: exchanges left out: (kind, exchange); kind ``gap`` (a mapping gap) or ``route`` (a market route without an Atlas process)
    unlinked: list[tuple[str, dict]] = field(default_factory=list)
    #: per exchange of the activity (after the reference product), what it links to: ("activity", code),
    #: ("background", None), ("flow", uuid) or (kind, None) for an unlinked one, in the workbook's order
    links: list[tuple[str, str | None]] = field(default_factory=list)


def identity(entry: dict) -> tuple:
    return (entry.get("name"), entry.get("reference product"), entry.get("location"), entry.get("unit"))


def provider(entry: dict, codes: dict[tuple, str], db_name: str) -> str | None:
    """The code of the activity an exchange links to inside the database, as ``install()`` with
    its defaults links it: ``atlas activity`` (prefer_atlas), else the exchange's own target when it
    names this database; None for a background input linked by name."""
    if entry.get("atlas activity"):
        key = (entry["atlas activity"], entry.get("atlas reference product"), entry.get("atlas location"), entry.get("unit"))
    elif entry.get("database") == db_name:
        key = identity(entry)
    else:
        return None
    code = codes.get(key)
    if code is None:
        raise NetworkError(f"{entry.get('atlas key')}: {key} is not an activity of {db_name}")
    return code


def network(activities: list, db_name: str) -> dict[str, Node]:
    """Every activity (``build_lci.Activity``: row, exchanges with the production first) linked,
    by code; sorted by code."""
    codes = {identity(a.exchanges[0]): a.row["code"] for a in activities}
    nodes: dict[str, Node] = {}
    for activity in sorted(activities, key=lambda a: a.row["code"]):
        code = activity.row["code"]
        node = Node(code, activity)
        production = float(activity.exchanges[0]["amount"])
        for entry in activity.exchanges[1:]:
            amount = float(entry["amount"]) / production
            if entry.get("atlas gap"):
                kind = "route" if str(entry.get("atlas key") or "").startswith("route:") else "gap"
                node.unlinked.append((kind, entry))
                node.links.append((kind, None))
            elif entry["type"] == "biosphere":
                uuid = str(entry.get("atlas flow uuid") or "")
                node.flows[uuid] = node.flows.get(uuid, 0.0) + amount
                node.links.append(("flow", uuid))
            else:
                target = provider(entry, codes, db_name)
                if target is None:
                    node.background.append(entry)
                    node.links.append(("background", None))
                else:
                    node.inputs[target] = node.inputs.get(target, 0.0) + amount
                    node.input_amounts.setdefault(target, []).append(amount)
                    node.links.append(("activity", target))
        nodes[code] = node
    return nodes


def _assumed(activity: Any) -> bool:
    if activity.row["code"].startswith("proxy:") and not activity.metadata.get("atlas estimate"):
        return True  # a screening proxy: its amounts are assumptions (build_lci.CAVEATS)
    return any("ASSUMED" in str(e.get("comment") or "") for e in activity.exchanges[1:])


def reaching(nodes: dict[str, Node], marked: set[str]) -> set[str]:
    """The activities whose supply chain holds one of *marked*, themselves included: a walk from
    *marked* to their consumers over every exchange with a nonzero amount, each activity visited once
    (so loops are safe). Not a solve: signed, netted amounts would lose what lies behind a credit, or
    behind a purchase and a credit that cancel, though each counts in a data quality rating (ADR 0076)."""
    consumers: dict[str, list[str]] = {}
    for code, node in nodes.items():
        for target, amounts in node.input_amounts.items():
            if any(amounts):
                consumers.setdefault(target, []).append(code)
    found, stack = set(marked), list(marked)
    while stack:
        for code in consumers.get(stack.pop(), ()):
            if code not in found:
                found.add(code)
                stack.append(code)
    return found


@dataclass
class Scores:
    codes: list[str]
    #: indicator -> score per code
    values: dict[str, dict[str, float]]
    #: code -> its flags (``RESULT_FLAGS`` names; ``input-output estimate`` with its share)
    flags: dict[str, list[str]]
    #: indicator -> the score of the activity's own elementary exchanges per code
    direct: dict[str, dict[str, float]] = field(default_factory=dict)


def scores(nodes: dict[str, Node], method_rows: list[dict], site: str | None = None) -> Scores:
    """Cradle-to-gate scores of every activity for every indicator of the method table
    (``lci_flows.method_table``: indicator, flow uuid, factor), from one sparse LU factorisation of
    the technosphere matrix; and each activity's flags. *site*: the build's default site location
    (the flag ``site inputs at <site>`` where the chain reaches a site input)."""
    import numpy as np
    from scipy.sparse import csc_matrix
    from scipy.sparse.linalg import splu

    codes = sorted(nodes)
    index = {c: i for i, c in enumerate(codes)}
    rows, cols, data = list(range(len(codes))), list(range(len(codes))), [1.0] * len(codes)
    for code, node in nodes.items():
        if node.background:
            raise NetworkError(f"{code}: {len(node.background)} input(s) link a background by name: results need the open variant")
        for target, amount in node.inputs.items():
            rows.append(index[target])
            cols.append(index[code])
            data.append(-amount)
    technosphere = csc_matrix((data, (rows, cols)), shape=(len(codes), len(codes)))
    try:
        lu = splu(technosphere.T.tocsc())  # A^T y = r: y_j sums r over activity j's supply chain
    except RuntimeError as error:  # scipy: "Factor is exactly singular" (a loop of activities that feed each other)
        raise NetworkError(f"the technosphere matrix is singular (a loop of activities that feed each other, or an activity that needs more than it makes): {error}") from error

    def through_chain(direct: np.ndarray) -> np.ndarray:
        return lu.solve(direct.astype(float))

    indicators = sorted({r["indicator"] for r in method_rows})
    values: dict[str, dict[str, float]] = {}
    direct_by: dict[str, np.ndarray] = {}
    for indicator in indicators:
        factors: dict[str, float] = {}
        for row in method_rows:
            if row["indicator"] == indicator:
                factors[str(row["flow uuid"])] = float(row["factor"])
        direct = np.array([sum(factors.get(u, 0.0) * a for u, a in nodes[c].flows.items()) for c in codes])
        direct_by[indicator] = direct
        found = through_chain(direct)
        values[indicator] = {c: float(found[i]) for c, i in index.items()}

    def reached(marked: list[bool]) -> list[bool]:
        found = reaching(nodes, {c for c, m in zip(codes, marked, strict=True) if m})
        return [c in found for c in codes]

    gap = reached([any(k == "gap" for k, _ in nodes[c].unlinked) for c in codes])
    route = reached([any(k == "route" for k, _ in nodes[c].unlinked) for c in codes])
    io_direct = [bool(nodes[c].activity.row.get("input_output")) for c in codes]
    io = reached(io_direct)
    estimate = reached([c.startswith("proxy:") and bool(nodes[c].activity.metadata.get("atlas estimate")) for c in codes])
    assumed = reached([_assumed(nodes[c].activity) for c in codes])
    sited = reached([any(e.get("atlas location rule") == "site" for e in nodes[c].activity.exchanges[1:]) for c in codes])
    io_share = None
    if any(io_direct) and "gwp100" in direct_by:
        io_share = through_chain(direct_by["gwp100"] * np.array(io_direct, dtype=float))
    flags: dict[str, list[str]] = {}
    for c, i in index.items():
        found = []
        if gap[i]:
            found.append("mapping gap")
        if route[i]:
            found.append("route cut off")
        if io[i]:
            total = values.get("gwp100", {}).get(c, 0.0)
            share = f" {100 * io_share[i] / total:.0f}%" if io_share is not None and total > 0 else ""
            found.append(f"input-output estimate{share}")
        if estimate[i]:
            found.append("estimate proxy")
        if assumed[i]:
            found.append("ASSUMED parts")
        if sited[i] and site:
            found.append(f"site inputs at {site}")
        flags[c] = found
    return Scores(codes, values, flags, {k: {c: float(found[i]) for c, i in index.items()} for k, found in direct_by.items()})


# --- data quality over the supply chain (ADR 0076) -----------------------------------------------


def geographical_score(location: str) -> int:
    """GeR of data declared for *location*, as core's ``lca.quality.geographical``: 1 for a country
    or a part of one, 3 for a region, 5 undeclared."""
    if not location:
        return 5
    return 3 if location == "EU" or len(location.split("-")[0]) > 2 else 1


def temporal_score(year: int | None) -> int:
    """TiR by the age of the data against ``QUALITY_YEAR``: the ecoinvent pedigree's temporal steps
    (less than 3, 6, 10 and 15 years; Weidema et al. 2013)."""
    if not year:
        return UNDATED
    age = abs(QUALITY_YEAR - int(year))
    return next((score for score, limit in ((1, 3), (2, 6), (3, 10), (4, 15)) if age < limit), 5)


@dataclass
class Own:
    """The rating of an activity's own process."""

    #: by ``QUALITY_INDICATORS``
    scores: tuple[float, float, float, float]
    source: str
    #: an estimate (``QUALITY_ESTIMATES``): its supply-chain rating is never better than this
    estimate: bool = False


def aggregate(values: Any) -> dict:
    """The TfS DQR (mean of TeR, GeR and TiR), the PEF-style DQR (with P) and the weakest of the
    TfS indicators, of one value per ``QUALITY_INDICATORS``."""
    found = dict(zip(QUALITY_INDICATORS, (float(v) for v in values), strict=True))
    named = ("TeR", "GeR", "TiR")
    return {
        **{k: round(v, 4) for k, v in found.items()},
        "dqr": round(sum(found[k] for k in named) / 3, 4),
        "dqr_pef": round(sum(found.values()) / 4, 4),
        "weakest": max(named, key=lambda k: round(found[k], 4)),  # the first of equals, as core
    }


def own_ratings(nodes: dict[str, Node], ratings: dict[str, dict | None]) -> dict[str, Own]:
    """Each activity's own-process rating: a dataset's from *ratings* (code -> its ``data_quality``,
    ``lca/manifest.json``), else the mean of its exported exchanges' pedigrees; an open activity's from
    its ``data_quality`` block (status, reference year) and location; a proxy's and a market's, and
    what states nothing, the default of ``QUALITY_DEFAULTS``."""
    out: dict[str, Own] = {}
    for code, node in nodes.items():
        row = node.activity.row
        place = geographical_score(row.get("location") or "")
        kind = code.split(":", 1)[0]
        if kind == "open":
            quality = row.get("data_quality") or {}
            default = "input-output estimate" if row.get("input_output") else f"open background, {quality.get('status', 'screening')}"
            year = temporal_score(quality.get("reference_year"))
        elif kind == "proxy":
            default = "estimate proxy" if node.activity.metadata.get("atlas estimate") else "screening proxy"
            year = UNDATED_PROXY
        elif kind == "market":
            default, year = "market", UNDATED
        else:
            rating = ratings.get(code) or {}
            if all(rating.get(k) is not None for k in QUALITY_INDICATORS):
                out[code] = Own(tuple(float(rating[k]) for k in QUALITY_INDICATORS), "lca/manifest.json data_quality")
                continue
            pedigrees = [[int(x) for x in str(e["atlas pedigree"]).split(",")] for e in node.activity.exchanges[1:] if e.get("atlas pedigree")]
            if pedigrees:
                reliability, _, temporal, geographical, technological = (sum(p[i] for p in pedigrees) / len(pedigrees) for i in range(5))
                out[code] = Own((technological, geographical, temporal, reliability), "mean of its exchanges' pedigrees (no rating in lca/manifest.json)")
                continue
            default, year = "dataset without a rating", UNDATED
        technological, reliability = QUALITY_DEFAULTS[default]
        out[code] = Own((technological, place, year, reliability), f"default: {default} (ADR 0076)", default in QUALITY_ESTIMATES)
    return out


def supply_chain_quality(nodes: dict[str, Node], result: Scores, own: dict[str, Own], network_of: str = "own") -> dict[str, dict]:
    """ADR 0076: per activity its data quality rating over the supply chain. With ``d`` the GWP100 of
    the activity's own elementary exchanges and ``c_i`` = amount x GWP100 of each technosphere exchange
    (both of *result*), per indicator

        Q = (|d| own + sum |c_i| Q_i) / (|d| + sum |c_i|)

    where ``Q_i`` is the input's own supply-chain rating; an estimate takes at least its own rating.
    Absolute values per exchange, so a credit counts as what it is, a contribution, also beside a
    purchase from the same provider (the solve itself nets the two).

    Loops are safe: it is a fixed point, not a walk. Each row of weights sums to 1 and a set of
    activities that feed only each other without a burden of their own has GWP100 0 (the technosphere
    matrix is regular), so it gets no weights: every weighted chain ends in own ratings, the iteration
    contracts, and its solution is unique. Started at 1 (the best score) it rises to it."""
    import numpy as np
    from scipy.sparse import csr_matrix

    codes = result.codes
    index = {c: i for i, c in enumerate(codes)}
    values, direct = result.values["gwp100"], result.direct["gwp100"]
    base = np.array([own[c].scores for c in codes], dtype=float)
    floor = np.array([own[c].scores if own[c].estimate else (1.0,) * len(QUALITY_INDICATORS) for c in codes], dtype=float)
    #: per activity and provider: the absolute share, and the part of it that is negative contributions
    parts: dict[str, dict[str, tuple[float, float]]] = {}
    own_share = np.ones(len(codes))
    unweighted: set[str] = set()
    rows, cols, data = [], [], []
    for c, i in index.items():
        found = {}
        for t, amounts in nodes[c].input_amounts.items():
            contributions = [a * values[t] for a in amounts]
            found[t] = (sum(abs(v) for v in contributions), sum(-v for v in contributions if v < 0))
        total = abs(direct[c]) + sum(gross for gross, _ in found.values())
        if total <= 1e-15:  # no GWP100 (or rounding of the solve): nothing to weight by
            parts[c] = {}
            unweighted.add(c)
            continue
        parts[c] = {t: (gross / total, credit / total) for t, (gross, credit) in found.items() if gross}
        own_share[i] = abs(direct[c]) / total
        for t, (share, _) in parts[c].items():
            rows.append(i)
            cols.append(index[t])
            data.append(share)
    weights = csr_matrix((data, (rows, cols)), shape=(len(codes), len(codes)))
    constant = own_share[:, None] * base
    rating = np.ones_like(base)
    for _ in range(100_000):
        new = np.maximum(constant + weights @ rating, floor)
        moved = float(np.abs(new - rating).max(initial=0.0))
        rating = new
        if moved < 1e-12:
            break
    else:
        raise NetworkError("the supply-chain data quality rating does not converge (ADR 0076)")
    mean = constant + weights @ rating
    out: dict[str, dict] = {}
    for c, i in index.items():
        weighted = c not in unweighted
        out[c] = {
            **aggregate(rating[i]),
            "weighted": weighted,
            "basis": f"{QUALITY_BASIS}; {QUALITY_NETWORKS[network_of]}" if weighted else "own process (no GWP100 in the supply chain to weight by)",
            "own_process": {**aggregate(own[c].scores), "source": own[c].source, "share": round(float(own_share[i]), 4)},
            # dimensionless shares, no impact value (ADR 0015); one that rounds to 0 is left out
            "inputs": [
                {"code": t, "share": round(share, 4), **({"credit_share": round(credit, 4)} if round(credit, 4) > 0 else {})}
                for t, (share, credit) in sorted(parts[c].items(), key=lambda p: (-round(p[1][0], 4), p[0])) if round(share, 4) > 0
            ],
            # an estimate better on paper than itself: the indicators its own rating holds up
            "raised_to_own": [k for k, before, after in zip(QUALITY_INDICATORS, mean[i], rating[i], strict=True) if after - before > 1e-9],
            # a gap's burden is unknown, so it has no weight: the rating leaves it out and says so
            "incomplete": [f for f in result.flags[c] if f in ("mapping gap", "route cut off")],
        }
    return out


def unrated_quality(own: Own) -> dict:
    """The entry of an activity the network that gives the weights does not hold: its own rating, said so."""
    return {
        **aggregate(own.scores), "weighted": False, "basis": "own process (the activity is not in the open background network that gives the weights)",
        "own_process": {**aggregate(own.scores), "source": own.source, "share": 1.0}, "inputs": [], "raised_to_own": [], "incomplete": [],
    }


def _number(value: float) -> str:
    text = f"{value:.8g}"
    return "0" if text in ("-0", "0") else text


def results_rows(result: Scores, nodes: dict[str, Node], facts: dict[str, dict], method: dict, quality: dict[str, dict]) -> list[dict]:
    """The rows of the results table: per activity (sorted by code) and indicator (the method's
    order), its score with the activity's facts (``facts``: per code its ``status``, ``year`` and
    ``sources``) and its data quality ratings (*quality*, :func:`supply_chain_quality`)."""
    out = []
    for code in result.codes:
        row = nodes[code].activity.row
        fact = facts.get(code, {})
        rated = quality[code]
        for key, indicator in method["indicators"].items():
            out.append({
                "code": code, "activity": row["name"], "reference product": row["reference product"], "location": row["location"], "unit": row["unit"],
                "indicator": f"IPCC AR6 {indicator['name'][-1]}", "value": _number(result.values[key][code]), "value unit": f"{indicator['unit']} per {row['unit']}",
                "data-quality status": fact.get("status", ""), "reference year": str(fact.get("year") or ""), "main sources": fact.get("sources", ""),
                "flags": "; ".join(result.flags[code]),
                "own-process DQR": _number(rated["own_process"]["dqr"]),
                **{f"supply-chain {k}": _number(rated[k]) for k in ("TeR", "GeR", "TiR")},
                "supply-chain DQR": _number(rated["dqr"]), "supply-chain DQR (PEF-style)": _number(rated["dqr_pef"]), "supply-chain DQR basis": rated["basis"],
            })
    return out


def write_results(path: Path, rows: list[dict]) -> None:
    """The CSV, UTF-8 with a byte-order mark (so that a spreadsheet opens it as UTF-8), comma
    separated, every field quoted where needed, LF line ends: byte-identical for the same rows."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=RESULT_COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path.write_bytes(buffer.getvalue().encode("utf-8-sig"))


def _short(text: str, limit: int = 120) -> str:
    """A source as one line, cut at a word boundary after *limit* characters."""
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:") + " ..."


def facts(entries: list[dict], manifests: dict[str, dict], market_entries: list[dict], io_codes: frozenset[str] | set[str] = frozenset()) -> dict[str, dict]:
    """Per activity code what the results table and the EcoSpold2 datasets say about its data:
    ``kind``, ``status`` (data quality in words), ``year`` (reference year), ``period`` (first and
    last year), ``sources`` (the main ones, shortened), ``technology``, ``technology_level``,
    ``isic`` and ``cpc`` codes, ``geography`` (text), ``volume`` (annual production with its
    unit) and ``io`` (an input-output estimate, *io_codes*). From ``datapackage.json`` ``activities`` (*entries*),
    the processes' manifests and the markets."""
    markets = {m["code"]: m for m in market_entries}
    out: dict[str, dict] = {}
    for entry in entries:
        code, kind, header = entry["code"], entry["kind"], entry.get("header") or {}
        fact: dict[str, Any] = {"kind": kind}
        if kind == "dataset":
            manifest = manifests.get(entry["process"]) or {}
            review = (manifest.get("validation") or {}).get("status") or "unreviewed"
            fact["status"] = f"plant design, {manifest.get('maturity') or 'unknown'} maturity, {review}"
            time = header.get("time") or {}
            start = time.get("start") if isinstance(time, dict) else None
            end = (time.get("end") if isinstance(time, dict) else None) or start
            fact["year"] = start
            fact["period"] = (start, end) if start else None
            references = [r.get("title", "") for r in manifest.get("references") or [] if isinstance(r, dict)]
            fact["sources"] = "; ".join([f"Atlas process design {entry['process']} (CC BY 4.0)", *(_short(t) for t in references[:2])])
            fact["technology"] = header.get("technology")
            fact["technology_level"] = header.get("technology_level")
            classification = header.get("classification") or {}
            own = classification.get("dataset") or {}
            fact["isic"] = list((classification.get("isic") or {}).get("codes") or ([str(own["isic"])] if own.get("isic") else []))
            cpc = (classification.get("product") or {}).get("cpc") or own.get("cpc")
            fact["cpc"] = [str(c) for c in (cpc if isinstance(cpc, list) else [cpc])] if cpc else []
            geography = (header.get("geography") or {}).get("dataset")
            fact["geography"] = geography.get("description") if isinstance(geography, dict) else geography
            volume = header.get("production_volume")
            fact["volume"] = volume if isinstance(volume, dict) and volume.get("amount") else None
            fact["boundary"] = header.get("boundary")
        elif kind == "open":
            quality = entry.get("data_quality") or {}
            fact["io"] = code in io_codes
            fact["status"] = f"open background, {quality.get('status', 'screening')}" + (", input-output estimate (ADR 0062)" if fact["io"] else "")
            fact["year"] = quality.get("reference_year")
            fact["period"] = (quality["reference_year"],) * 2 if quality.get("reference_year") else None
            fact["sources"] = "; ".join(_short(s.get("citation", "")) for s in (quality.get("sources") or [])[:3])
            fact["geography"] = quality.get("geography")
        elif kind == "market":
            market = markets.get(code) or {}
            statistic = (market.get("coverage") or {}).get("statistic") or {}
            fact["status"] = f"market, {'production mix from a statistic' if statistic else 'Atlas producers'} ({market.get('layer') or 'market'})"
            fact["year"] = statistic.get("year")
            fact["period"] = (statistic["year"],) * 2 if statistic.get("year") else None
            cited = []
            for item in market.get("facts") or []:
                source = _short(item.get("source", ""))
                if source and source not in cited:
                    cited.append(source)
            fact["sources"] = "; ".join([f"Atlas market {market.get('path', 'markets/')}", *cited[:2]])
            fact["geography"] = market.get("region")
        else:  # proxy
            estimate = entry.get("estimate")
            fact["status"] = "estimate proxy (ADR 0039)" if estimate else "screening proxy"
            fact["year"] = None
            fact["period"] = None
            fact["sources"] = "lci/mappings.yaml proxies (ASSUMED amounts)" if not estimate else "lci/mappings.yaml proxies (estimate from library products)"
        out[code] = fact
    return out
