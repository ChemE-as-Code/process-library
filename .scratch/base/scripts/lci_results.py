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
  activity's score at once (the same factorisation answers the flags, below). No result enters an
  entry of ``datapackage.json`` (ADR 0015);
- :func:`results_rows` and :func:`write_results`: ``lci/<database>-lcia-results.csv``, one row per
  activity and indicator with the activity's data-quality status, reference year, main sources and
  ``flags``: what the result contains or leaves out anywhere in its supply chain (``RESULT_FLAGS``).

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


class NetworkError(Exception):
    """A technosphere exchange whose provider is not an activity of the database."""


@dataclass
class Node:
    code: str
    activity: Any
    #: provider code -> amount per unit of this activity's product
    inputs: dict[str, float] = field(default_factory=dict)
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
                    node.links.append(("activity", target))
        nodes[code] = node
    return nodes


def _assumed(activity: Any) -> bool:
    if activity.row["code"].startswith("proxy:") and not activity.metadata.get("atlas estimate"):
        return True  # a screening proxy: its amounts are assumptions (build_lci.CAVEATS)
    return any("ASSUMED" in str(e.get("comment") or "") for e in activity.exchanges[1:])


@dataclass
class Scores:
    codes: list[str]
    #: indicator -> score per code
    values: dict[str, dict[str, float]]
    #: code -> its flags (``RESULT_FLAGS`` names; ``input-output estimate`` with its share)
    flags: dict[str, list[str]]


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

    def reached(marked: list[bool]) -> np.ndarray:
        return through_chain(np.array(marked, dtype=float)) > 1e-12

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
    return Scores(codes, values, flags)


def _number(value: float) -> str:
    text = f"{value:.8g}"
    return "0" if text in ("-0", "0") else text


def results_rows(result: Scores, nodes: dict[str, Node], facts: dict[str, dict], method: dict) -> list[dict]:
    """The rows of the results table: per activity (sorted by code) and indicator (the method's
    order), its score with the activity's facts (``facts``: per code its ``status``, ``year`` and
    ``sources``)."""
    out = []
    for code in result.codes:
        row = nodes[code].activity.row
        fact = facts.get(code, {})
        for key, indicator in method["indicators"].items():
            out.append({
                "code": code, "activity": row["name"], "reference product": row["reference product"], "location": row["location"], "unit": row["unit"],
                "indicator": f"IPCC AR6 {indicator['name'][-1]}", "value": _number(result.values[key][code]), "value unit": f"{indicator['unit']} per {row['unit']}",
                "data-quality status": fact.get("status", ""), "reference year": str(fact.get("year") or ""), "main sources": fact.get("sources", ""),
                "flags": "; ".join(result.flags[code]),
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
