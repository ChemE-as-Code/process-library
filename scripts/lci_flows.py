"""The open elementary flow list of the Atlas LCI build and its impact method (ADR 0060, #1790).

The library names elementary flows by their biosphere3 UUID (ecoinvent's elementary flow list as bw2io
ships it; ADR 0053, ADR 0055). ``lci/flows/fedefl-crosswalk.yaml`` maps every one of them to the US EPA
Federal LCA Commons Elementary Flow List (FEDEFL), an open list, and ``lci/methods/ipcc-ar6-gwp.yaml``
holds the IPCC AR6 global warming potentials keyed by FEDEFL flowables. Every other file of
``lci/methods/`` (particulate matter, #1813) is a further method of the open variant in the same form.
What FEDEFL has no flow for (the transformation of land) has a flow of the library's own in
``lci/flows/library-flows.yaml``, labelled as its own list in every output (ADR 0075).
The cumulative energy demand is read from ``lci/open/sources/category-factors.yaml``, where the energy
content of every resource stands (:func:`load_energy_method`, ADR 0074).

- **Both builds** carry the crosswalk of the flows the library can emit: a workbook sheet ``elementary
  flows`` (skipped by bw2io's importer, A1 = skip) and ``datapackage.json`` ``elementary_flows``.
- **The default build** keeps biosphere3 on every exchange, unchanged.
- **The open variant** (``--background open``, ADR 0052) exports every elementary exchange under its
  FEDEFL identity (:func:`to_open`): name (the flowable), categories (the context split at ``/``), unit,
  ``atlas flow uuid`` (the FEDEFL flow UUID), the amount times the crosswalk's ``factor`` (FEDEFL units
  per biosphere3 unit: water's kg per m3, hydrogen's MJ per kg), its lognormal moved by the same
  factor. ``atlas biosphere3 uuid`` and ``atlas biosphere3 factor`` (biosphere3 units per exported unit)
  keep the way back, so that ``install(..., flows="biosphere3")`` can link the open database to biosphere3
  and an ecoinvent user's methods. It also carries the method (sheet ``method``): factors, not results
  (ADR 0015 holds: the build computes no impact).

The multifunctional file of each build carries the same two tables (``elementary_flows``, ``method``).
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

CROSSWALK_SCHEMA = "cheme-as-code/lci-flow-crosswalk/v1"
METHOD_SCHEMA = "cheme-as-code/lci-method/v1"
#: the method the results table and ``elementary_flows.method`` name; the others follow it
MAIN_METHOD = "ipcc-ar6-gwp.yaml"
#: the library's own flows, where FEDEFL has none (ADR 0075), beside the crosswalk
LIBRARY_FLOWS = "library-flows.yaml"
#: the energy factors, their sources and the definition of the cumulative energy demand (ADR 0074), below lci/
ENERGY_FACTORS = "open/sources/category-factors.yaml"
#: the resource groups of the cumulative energy demand; ``total`` is their sum
ENERGY_GROUPS = ("fossil", "nuclear", "renewable")
#: FEDEFL units -> Brightway unit names (as bw2io and build_lci.BW_UNITS name them)
BW_UNITS = {"kg": "kilogram", "MJ": "megajoule", "m3": "cubic meter", "kBq": "kilo Becquerel", "m2*a": "square meter-year", "m2": "square meter"}
#: the columns of the workbook sheet ``elementary flows``, after the A1 = skip row and a note
FLOW_COLUMNS = (
    "list", "uuid", "name", "categories", "unit", "cas",
    "biosphere3 uuid", "biosphere3 name", "biosphere3 categories", "biosphere3 unit", "factor", "match", "review",
)
#: the columns of the workbook sheet ``method`` (open variant only)
METHOD_COLUMNS = ("method", "indicator", "unit", "flow uuid", "flow name", "flow categories", "factor", "source")
#: the sheets' first rows: bw2io's ExcelImporter skips a sheet whose A1 is "skip"
SKIP = "skip"


class FlowError(Exception):
    """An elementary flow of the open variant without a crosswalk entry, or a broken file."""


def _schema_problems(data: Any, schema: Path) -> list[str]:
    validator = Draft202012Validator(json.loads(schema.read_text(encoding="utf-8")))
    return [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in validator.iter_errors(data)]


def load_crosswalk(path: Path, schema: Path) -> tuple[dict, list[str]]:
    """The crosswalk and its problems: the schema, a FEDEFL flow named twice with another
    identity, a near match without its reason."""
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    problems = [f"{path.name}: {p}" for p in _schema_problems(data, schema)]
    if problems:
        return data, problems
    seen: dict[str, tuple] = {}
    for uuid, entry in data["flows"].items():
        fed = entry["fedefl"]
        identity = (fed["name"], fed["context"], fed["unit"])
        if seen.setdefault(fed["uuid"], identity) != identity:
            problems.append(f"{path.name}: flows.{uuid}: FEDEFL {fed['uuid']} is {seen[fed['uuid']]} in another entry, {identity} here")
        if entry["match"] == "near" and not entry.get("review"):
            problems.append(f"{path.name}: flows.{uuid}: a near match needs its review text")
    problems += _add_library_flows(data, path.with_name(LIBRARY_FLOWS))
    data["_by_name"] = {(e["biosphere3"]["name"], tuple(e["biosphere3"]["categories"])): u for u, e in data["flows"].items()}
    return data, problems


def _add_library_flows(crosswalk: dict, path: Path) -> list[str]:
    """Add the library's own flows to the entries of *crosswalk* (in place), each with its ``list``. The open side
    stays under the key ``fedefl``, which every reader of an entry takes; ``match: none`` and ``list`` say it is not
    FEDEFL's. Returns the problems; a library without the file has no such flow."""
    if not path.is_file():
        return []
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    missing = [k for k in ("list", "version", "title", "source", "licence", "flows") if not data.get(k)]
    if missing:
        return [f"{path.name}: no {', '.join(missing)}"]
    name, problems = f"{data['list']}-{data['version']}", []
    taken = {e["fedefl"]["uuid"] for e in crosswalk["flows"].values()}
    for uuid, entry in data["flows"].items():
        bio, flow = entry.get("biosphere3") or {}, entry.get("flow") or {}
        if not (entry.get("review") and {"name", "categories", "unit"} <= set(bio) and {"uuid", "name", "context", "unit"} <= set(flow)):
            problems.append(f"{path.name}: flows.{uuid}: needs biosphere3 (name, categories, unit), flow (uuid, name, context, unit) and review")
        elif uuid in crosswalk["flows"] or flow["uuid"] in taken:
            problems.append(f"{path.name}: flows.{uuid}: stands in {name} and in the FEDEFL crosswalk, or twice")
        elif BW_UNITS.get(flow["unit"]) != bio["unit"]:
            problems.append(f"{path.name}: flows.{uuid}: unit {flow['unit']} is not {bio['unit']}")
        else:
            taken.add(flow["uuid"])
            crosswalk["flows"][uuid] = {"biosphere3": bio, "fedefl": flow, "match": "none", "by": "library flow", "review": entry["review"], "list": name}
    crosswalk["_library"] = {"file": f"lci/flows/{path.name}", "list": name, "title": data["title"], "source": " ".join(data["source"].split()), "licence": data["licence"], "decision": "docs/adr/0075-open-crops-carry-direct-land-use-change-as-a-component-of-its-own.md"}
    return problems


def load_method(path: Path, schema: Path) -> tuple[dict, list[str]]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    problems = [f"{path.name}: {p}" for p in _schema_problems(data, schema)]
    if not problems:
        names = [f["flowable"] for f in data["factors"]]
        problems += [f"{path.name}: factors: {n} twice" for n in sorted({n for n in names if names.count(n) > 1})]
        indicators = set(data["indicators"])
        for factor in data["factors"]:
            missing = indicators - set(factor)
            if missing:
                problems.append(f"{path.name}: factors.{factor['flowable']}: no {', '.join(sorted(missing))}")
    return data, problems


def load_methods(folder: Path, schema: Path) -> tuple[list[dict], list[str]]:
    """Every method of *folder*: :data:`MAIN_METHOD` first, the others by file name. An indicator
    key names one method only, since the rows of the ``method`` table carry nothing else."""
    methods, problems, seen = [], [], {}
    for path in [folder / MAIN_METHOD, *sorted(p for p in folder.glob("*.yaml") if p.name != MAIN_METHOD)]:
        method, found = load_method(path, schema)
        problems += found
        if found:
            continue
        for key in method["indicators"]:
            if key in seen:
                problems.append(f"{path.name}: indicators.{key} is also one of {seen[key]}")
            seen[key] = path.name
        methods.append({**method, "_file": path.name})
    return methods, problems


def load_energy_method(path: Path, crosswalk: dict) -> tuple[dict | None, list[str]]:
    """The cumulative energy demand (ADR 0074) in the form of a method: an indicator per resource
    group and their total, a factor in MJ per unit of the FEDEFL flow. Refused: an energy resource in
    no group or in two, one without a crosswalk entry, a FEDEFL unit other than MJ without its stated
    and sourced energy, and a factor that does not give the energy per biosphere3 unit back."""
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    spec = data.get("cumulative_energy_demand")
    if not spec:
        return None, [f"{path.name}: no cumulative_energy_demand"]
    problems = [f"{path.name}: cumulative_energy_demand: no {k}" for k in ("id", "version", "title", "name", "unit", "licence", "source", "convention") if not spec.get(k)]
    if set(spec.get("groups") or {}) != set(ENERGY_GROUPS):
        problems.append(f"{path.name}: cumulative_energy_demand.groups: not {', '.join(ENERGY_GROUPS)}")
    if problems:
        return None, problems
    groups: dict[str, list[str]] = {}
    for group in ENERGY_GROUPS:
        for key in spec["groups"][group]:
            groups.setdefault(key, []).append(group)
    energy = {k: f for k, f in data["flows"].items() if "mj" in f}
    stated, factors = spec.get("mj_per_fedefl_unit") or {}, []
    for key in sorted({*groups, *energy}):
        where = f"{path.name}: cumulative_energy_demand: {key}"
        if key not in energy:
            problems.append(f"{where}: no energy resource of flows")
            continue
        if len(groups.get(key, [])) != 1:
            problems.append(f"{where}: in {len(groups.get(key, []))} groups, not one")
            continue
        flow, entry = energy[key], crosswalk["flows"].get(energy[key]["uuid"])
        if entry is None:
            problems.append(f"{where}: no entry in the crosswalk")
            continue
        fed, given = entry["fedefl"], stated.get(key)
        if (fed["unit"] == "MJ") == bool(given) or (given and not given.get("source")):
            problems.append(f"{where}: FEDEFL counts it in {fed['unit']}: mj_per_fedefl_unit, with its source, is for every unit but MJ")
            continue
        value = float(given["value"]) if given else 1.0
        if not math.isclose(value * float(entry.get("factor", 1.0)), float(flow["mj"]), rel_tol=1e-5):
            problems.append(f"{where}: {value} MJ per {fed['unit']} times the crosswalk's factor {entry.get('factor', 1.0)} is not {flow['mj']} MJ per {flow['unit']}")
            continue
        source = given["source"] if given else "FEDEFL counts this resource in MJ: one MJ is one MJ"
        content = f"; energy content {flow['mj']} MJ per {flow['unit']} ({flow['source']})" if flow.get("source") else ""
        factors.append({
            "flowable": fed["name"], "flow": {k: fed[k] for k in ("uuid", "context", "unit")}, "source": f"{source}{content}.",
            f"ced{groups[key][0]}": value, "cedtotal": value,
        })
    if problems:
        return None, problems
    indicators = {
        f"ced{group}": {"name": [*spec["name"], group], "unit": spec["unit"], "description": f"Energy resources, {group}, net calorific value."}
        for group in (*ENERGY_GROUPS, "total")
    }
    return {**{k: spec[k] for k in ("id", "version", "title", "licence", "source", "convention")}, "indicators": indicators, "factors": factors, "_path": f"lci/{ENERGY_FACTORS}"}, []


def entry_of(exchange: dict, crosswalk: dict) -> tuple[str | None, dict | None]:
    """The crosswalk entry of a biosphere3 exchange: by ``atlas flow uuid``, else by its name and
    categories (an entry or a dataset link without a UUID)."""
    uuid = exchange.get("atlas flow uuid")
    if not uuid:
        categories = tuple(c for c in str(exchange.get("categories") or "").split("::") if c)
        uuid = crosswalk["_by_name"].get((exchange.get("name"), categories))
    return (uuid, crosswalk["flows"].get(uuid)) if uuid else (None, None)


def to_open(exchanges: list[dict], crosswalk: dict, where: str) -> None:
    """Rewrite the biosphere exchanges of one activity (in place) to their FEDEFL identity. An
    unlinked gap stays as it is; an exchange without a crosswalk entry raises FlowError."""
    for exchange in exchanges:
        if exchange.get("type") != "biosphere" or exchange.get("atlas gap"):
            continue
        uuid, entry = entry_of(exchange, crosswalk)
        if entry is None:
            raise FlowError(
                f"{where}: elementary flow {exchange.get('name')!r} [{exchange.get('categories')}] ({exchange.get('atlas flow uuid') or 'no UUID'}) "
                "has no entry in lci/flows/fedefl-crosswalk.yaml: add one (ADR 0060)"
            )
        if exchange.get("unit") != entry["biosphere3"]["unit"]:
            raise FlowError(f"{where}: elementary flow {exchange.get('name')!r} is in {exchange.get('unit')}, its crosswalk entry in {entry['biosphere3']['unit']} (ADR 0060)")
        fed = entry["fedefl"]
        factor = float(entry.get("factor", 1.0))
        exchange["name"] = fed["name"]
        exchange["categories"] = "::".join(fed["context"].split("/"))
        exchange["unit"] = BW_UNITS[fed["unit"]]
        exchange["atlas flow uuid"] = fed["uuid"]
        exchange["atlas biosphere3 uuid"] = uuid
        if entry.get("list"):
            exchange["atlas flow list"] = entry["list"]  # the library's own flow, not FEDEFL's (ADR 0075)
        if factor != 1.0:
            exchange["atlas biosphere3 factor"] = _number(1.0 / factor)
            exchange["amount"] = _number(float(exchange["amount"]) * factor)
            if "_unallocated" in exchange:
                exchange["_unallocated"] = _number(float(exchange["_unallocated"]) * factor)
            if exchange.get("uncertainty type") == 2 and exchange.get("loc") is not None:
                exchange["loc"] = _number(float(exchange["loc"]) + math.log(factor))


def _number(value: float) -> float:
    rounded = float(f"{value:.12g}")
    return 0.0 if rounded == 0 else rounded


def open_flows(crosswalk: dict, *methods: dict) -> list[dict]:
    """The open flow list of the library: every FEDEFL flow of the crosswalk and the flow of
    every factor of the methods, once each, sorted by name and context."""
    found: dict[str, dict] = {}
    for entry in crosswalk["flows"].values():
        fed = entry["fedefl"]
        found.setdefault(fed["uuid"], {"uuid": fed["uuid"], "name": fed["name"], "context": fed["context"], "unit": fed["unit"], **({"cas": fed["cas"]} if fed.get("cas") else {})})
    for factor in (f for method in methods for f in method["factors"]):
        flow = factor["flow"]
        found.setdefault(flow["uuid"], {"uuid": flow["uuid"], "name": factor["flowable"], "context": flow["context"], "unit": flow["unit"], **({"cas": factor["cas"]} if factor.get("cas") else {})})
    return sorted(found.values(), key=lambda f: (f["name"].lower(), f["context"]))


def flow_table(crosswalk: dict, *methods: dict) -> list[dict]:
    """The rows of the ``elementary flows`` table: each crosswalk entry (the FEDEFL flow with its
    biosphere3 flow), then each flow of the methods no entry names (no biosphere3 side)."""
    rows = []
    for uuid, entry in sorted(crosswalk["flows"].items(), key=lambda kv: (kv[1]["fedefl"]["name"].lower(), kv[1]["fedefl"]["context"], kv[0])):
        fed, bio = entry["fedefl"], entry["biosphere3"]
        rows.append({
            "list": entry.get("list") or f"fedefl-{crosswalk['to']['version']}", "uuid": fed["uuid"], "name": fed["name"], "categories": "::".join(fed["context"].split("/")),
            "unit": BW_UNITS[fed["unit"]], "cas": fed.get("cas", ""), "biosphere3 uuid": uuid, "biosphere3 name": bio["name"],
            "biosphere3 categories": "::".join(bio["categories"]), "biosphere3 unit": bio["unit"], "factor": float(entry.get("factor", 1.0)),
            "match": entry["match"], "review": entry.get("review", ""),
        })
    named = {r["uuid"] for r in rows}
    for flow in open_flows(crosswalk, *methods):
        if flow["uuid"] not in named:
            rows.append({
                "list": f"fedefl-{crosswalk['to']['version']}", "uuid": flow["uuid"], "name": flow["name"], "categories": "::".join(flow["context"].split("/")),
                "unit": BW_UNITS[flow["unit"]], "cas": flow.get("cas", ""), "biosphere3 uuid": "", "biosphere3 name": "", "biosphere3 categories": "",
                "biosphere3 unit": "", "factor": None, "match": "", "review": "a flow of the method (to air, unspecified), not used by the library",
            })
    return rows


def method_table(crosswalk: dict, method: dict) -> list[dict]:
    """The rows of the ``method`` table: per indicator, the factor of every flow of the open flow
    list whose flowable the method characterises and whose context is the factor's own or below it
    (``emission/air`` for a file of ``lci/methods/``). A factor without a value for the indicator has no
    row (a fossil resource in the nuclear group of the cumulative energy demand)."""
    by_name = {f["flowable"]: f for f in method["factors"]}
    rows = []
    for key, indicator in method["indicators"].items():
        for flow in open_flows(crosswalk, method):
            factor = by_name.get(flow["name"])
            if factor is None or key not in factor or not f"{flow['context']}/".startswith(f"{factor['flow']['context']}/"):
                continue
            rows.append({
                "method": "::".join(indicator["name"]), "indicator": key, "unit": indicator["unit"], "flow uuid": flow["uuid"], "flow name": flow["name"],
                "flow categories": "::".join(flow["context"].split("/")), "factor": float(factor[key]), "source": " ".join(factor["source"].split()),
            })
    return rows


def method_meta(method: dict) -> dict:
    """What the datapackage and the files say about the method (no factor)."""
    return {
        "id": method["id"], **({"version": method["version"]} if method.get("version") else {}), "title": method["title"], "indicators": {k: {"name": v["name"], "unit": v["unit"]} for k, v in method["indicators"].items()},
        "source": " ".join(method["source"].split()), "convention": " ".join(method["convention"].split()), "licence": method["licence"],
        "file": method.get("_path") or f"lci/methods/{method.get('_file', MAIN_METHOD)}",
    }


def crosswalk_meta(crosswalk: dict) -> dict:
    to = crosswalk["to"]
    return {
        "file": "lci/flows/fedefl-crosswalk.yaml", "from": crosswalk["from"]["list"], "to": f"{to['list']}-{to['version']}", "title": to["title"],
        "source": " ".join(to["source"].split()), "licence": to["licence"], "notice": "lci/flows/NOTICE.md",
        **({"library_flows": crosswalk["_library"]} if crosswalk.get("_library") else {}),
    }


def sheet_rows(columns: tuple[str, ...], rows: list[dict], note: str) -> list[list[Any]]:
    """A skipped workbook sheet: A1 = skip, a note, the header, the rows."""
    return [[SKIP], [note], list(columns), *([r.get(c) for c in columns] for r in rows)]


def used_flows(exchanges: list[dict], crosswalk: dict, open_list: bool) -> list[dict]:
    """``datapackage.json`` ``elementary_flows.flows``: every elementary flow the build exports,
    once, with its other identity (FEDEFL in the default build, biosphere3 in the open one)."""
    found: dict[str, dict] = {}
    for exchange in exchanges:
        if exchange.get("type") != "biosphere" or exchange.get("atlas gap"):
            continue
        if open_list:
            uuid = exchange.get("atlas biosphere3 uuid")
            entry = crosswalk["flows"].get(uuid)
        else:
            uuid, entry = entry_of(exchange, crosswalk)
        if entry is None:
            continue
        fed, bio = entry["fedefl"], entry["biosphere3"]
        found.setdefault(uuid, {
            "biosphere3": {"uuid": uuid, "name": bio["name"], "categories": list(bio["categories"]), "unit": bio["unit"]},
            # a flow of the library's own stands under "library", never under "fedefl" (ADR 0075)
            "library" if entry.get("list") else "fedefl": {"uuid": fed["uuid"], "name": fed["name"], "context": fed["context"], "unit": BW_UNITS[fed["unit"]], **({"list": entry["list"]} if entry.get("list") else {})},
            "factor": float(entry.get("factor", 1.0)), "match": entry["match"], **({"review": entry["review"]} if entry.get("review") else {}),
        })
    return sorted(found.values(), key=lambda f: (f["biosphere3"]["name"].lower(), f["biosphere3"]["categories"]))
