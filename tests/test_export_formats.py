"""The exchange formats beyond the workbook (process-library#51): the openLCA JSON-LD package and
the Brightway multifunctional file. Structural round trip without openLCA: every entity loads
with olca-schema and writes back unchanged, every reference resolves (in the package, or in
openLCA's reference units of ``olca_schema.units``), and openLCA's allocation of each
multi-output process gives the workbook's amounts per unit of each product. The import into
openLCA itself (olca-ipc against a running openLCA) is not run here.
"""

from __future__ import annotations

import csv
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")
o = pytest.importorskip("olca_schema")
from olca_schema import zipio  # noqa: E402

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import export_formats  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
ASU = FIXTURES / "asu-lca"
CLASSES = {
    "processes": o.Process, "flows": o.Flow, "locations": o.Location, "unit_groups": o.UnitGroup, "flow_properties": o.FlowProperty,
    "lcia_methods": o.ImpactMethod, "lcia_categories": o.ImpactCategory, "flow_mappings": o.FlowMap,
}
ALLOCATION_KEY = re.compile(r"^Atlas key (\S+?)[.;]")


def _asu_library(tmp: Path) -> Path:
    library = tmp / "library"
    (library / "processes" / "asu-1" / "lca").mkdir(parents=True)
    (library / "chemicals").mkdir()
    shutil.copy(KIT / "processes" / "asu-1" / "process.yaml", library / "processes" / "asu-1")
    shutil.copy(KIT / "processes" / "asu-1" / "lca" / "mappings.yaml", library / "processes" / "asu-1" / "lca")  # its own overrides
    shutil.copy(KIT / "chemicals" / "chemicals.yaml", library / "chemicals")
    for name in ("dataset.yaml", "lca.yaml", "factors.yaml", "results.csv"):
        shutil.copy(ASU / name, library / "processes" / "asu-1" / "lca")
    return library


def _entities(path: Path) -> dict[str, dict]:
    with zipfile.ZipFile(path) as package:
        return {name: json.loads(package.read(name)) for name in package.namelist()}


def _reference_units() -> dict[str, set[str]]:
    """openLCA's reference unit, unit group and flow property ids (olca_schema.units) -> their
    names (a unit's synonyms, m3 and m\u00b3, share its id)."""
    from olca_schema import units

    known: dict[str, set[str]] = {}
    with (Path(units.__file__).parent / "units.csv").open(encoding="utf-8") as f:
        for row in list(csv.reader(f))[1:]:
            for eid, name in ((row[1], row[0]), (row[3], row[2]), (row[5], row[4])):
                known.setdefault(eid, set()).add(name)
    return known


@pytest.fixture(scope="module")
def fixture_build(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("formats")
    assert build_lci.build(FIXTURES / "library", out, "0.1.0", commit="fixture").errors == []
    return out / "lci"


def test_index_lists_every_format_with_checksum_and_version(fixture_build: Path) -> None:
    index = json.loads((fixture_build / "index.json").read_text())
    names = [f["name"] for f in index["files"]]
    db = "cheme-as-code-atlas-0.1.0"
    assert names == [f"{db}.xlsx", f"{db}-olca-jsonld.zip", f"{db}-multifunctional.json", f"{db}-ecospold2.zip", "datapackage.json", "benchmarks.json", "gaps.json"]
    for entry in index["files"]:
        assert entry["format"] and entry["format_version"] and len(entry["sha256"]) == 64
        assert entry["bytes"] == (fixture_build / entry["name"]).stat().st_size
    by_name = {f["name"]: f for f in index["files"]}
    assert by_name[f"{db}-olca-jsonld.zip"]["format_version"] == "2"
    assert by_name[f"{db}-multifunctional.json"]["format_version"] == export_formats.MULTIFUNCTIONAL_SCHEMA
    # ADR 0065: the website's contract (file name and format string)
    assert by_name[f"{db}-ecospold2.zip"]["format"] == "EcoSpold 2 (ecoSpold02)"
    resources = json.loads((fixture_build / "datapackage.json").read_text())["resources"]
    assert [r["path"] for r in resources] == names[:4]


def _refs(value):
    if isinstance(value, dict):
        if "@type" in value and "@id" in value:
            yield value
        for v in value.values():
            yield from _refs(v)
    elif isinstance(value, list):
        for v in value:
            yield from _refs(v)


def _check_package(path: Path) -> dict[str, dict]:
    """Every entity loads with olca-schema and writes back unchanged, and every reference resolves
    inside the package (ADR 0064: it imports into an empty openLCA database): a root entity by its
    file, a unit among the package's unit groups. Unit groups, units and flow properties carry
    openLCA's reference-data identifiers and names (olca_schema.units). Returns the entities."""
    entities = _entities(path)
    assert entities.pop("olca-schema.json") == {"version": 2}
    reference = _reference_units()
    for name, data in entities.items():
        folder, eid = name.split("/")
        assert data["@id"] == eid.removesuffix(".json")
        assert CLASSES[folder].from_dict(data).to_dict() == data, name  # nothing the schema does not know
        assert "lastChange" not in data  # reproducible: no time stamps
    ids = {(data["@type"], data["@id"]) for data in entities.values()}
    units = {}
    for name, data in entities.items():
        if name.startswith("unit_groups/"):
            assert data["name"] in reference[data["@id"]]
            assert sum(1 for u in data["units"] if u.get("isRefUnit")) == 1, name
            assert ("FlowProperty", data["defaultFlowProperty"]["@id"]) in ids
            for unit in data["units"]:
                assert unit["name"] in reference[unit["@id"]], (name, unit)
                units[unit["@id"]] = unit["name"]
        if name.startswith("flow_properties/"):
            assert data["name"] in reference[data["@id"]] and ("UnitGroup", data["unitGroup"]["@id"]) in ids
    for name, data in entities.items():
        for ref in _refs({k: v for k, v in data.items() if k not in ("@id", "@type")}):
            if ref["@type"] == "Unit":
                assert units.get(ref["@id"]) == ref["name"], (name, ref)
            else:
                assert (ref["@type"], ref["@id"]) in ids, (name, ref)
    return entities


def test_jsonld_entities_load_with_olca_schema_and_references_resolve(fixture_build: Path) -> None:
    path = fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip"
    entities = _check_package(path)
    folders = {name.split("/")[0] for name in entities}
    # ADR 0064: units and flow properties travel with the package; the default variant carries no method
    assert folders == {"processes", "flows", "locations", "unit_groups", "flow_properties", "flow_mappings"}
    groups = {d["name"]: d for n, d in entities.items() if n.startswith("unit_groups/")}
    assert {u["name"]: u["conversionFactor"] for u in groups["Units of energy"]["units"]} == {"MJ": 1.0, "kWh": 3.6}
    with zipio.ZipReader(path) as reader:
        # the electrolyser (H2 and O2, one multi-output process), ammonia and the hydrogen market
        assert len(reader.ids_of(o.Process)) == 3
        assert all(reader.read_process(pid).exchanges for pid in reader.ids_of(o.Process))


def _canonical(library: Path) -> dict[str, dict]:
    """The dataset files of a library, read here and not by the build: {"<process>:<dataset id>": data}."""
    paths = [*library.glob("processes/*/lca/dataset.yaml"), *library.glob("processes/*/lca/datasets/*.yaml")]
    found = {}
    for path in paths:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        found[f"{path.relative_to(library).parts[1]}:{data['id']}"] = data
    return found


def test_jsonld_matches_the_canonical_datasets(fixture_build: Path) -> None:
    """process-library#51: the written zip, read back with olca-schema, against the dataset files
    themselves (not the workbook, which the same build writes): the process count, every reference
    product with its amount, and the electrolyser's full exchange list."""
    library = FIXTURES / "library"
    datasets = _canonical(library)
    markets = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in library.glob("markets/*.yaml")]
    assert len(datasets) == 2 and len(markets) == 1
    with zipio.ZipReader(fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip") as reader:
        processes = [reader.read_process(pid) for pid in reader.ids_of(o.Process)]
    assert len(processes) == len(datasets) + len(markets)

    def key(exchange: o.Exchange) -> str:
        return re.match(r"Atlas key ([^\s;]+?)[.;]", exchange.description).group(1)

    by_category = {p.category: p for p in processes}
    for code, data in datasets.items():
        process = by_category[f"ChemE-as-Code Atlas/{code.split(':')[0]}"]
        products = {e["key"]: (e["amount"], e["unit"]) for e in data["exchanges"] if e["type"] == "product"}
        ids = {export_formats.atlas_uuid("flow", f"{code}:{k}"): k for k in products}
        found = {ids[e.flow.id]: (e.amount, e.unit.name) for e in process.exchanges if e.flow.id in ids}
        assert found == products, code
        assert [ids[e.flow.id] for e in process.exchanges if e.is_quantitative_reference] == [next(iter(products))]

    # every exchange of the electrolyser: amount and unit per basis, direction, flow
    code = "fixture-electrolysis:fixture-electrolysis"
    mappings = yaml.safe_load((library / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    expected = {}
    for e in datasets[code]["exchanges"]:
        amount, unit, name = e["amount"], e["unit"], None
        if e["type"] in ("input", "output"):
            factor = (e.get("link") or {}).get("factor") or {"feed:WATER": "water"}[e["key"]]
            name = mappings["technosphere"][factor]["activity"]["reference_product"]
        elif e["type"] in ("emission", "resource"):
            short = e["key"].split(":")[1]
            if e["type"] == "emission" and short in mappings["pass_through"]:
                continue  # feed water evaporated: a recorded decision not to export it
            flow = next((f for f in e.get("flow", []) if f["list"] == "biosphere3"), None) or mappings["biosphere"][short]["flow"]
            name, unit, amount = flow["name"], flow.get("unit", unit), amount * flow.get("per_unit", 1)
        expected[e["key"]] = (pytest.approx(amount), unit, e["type"] in ("input", "output", "resource"), name)
    process = by_category["ChemE-as-Code Atlas/fixture-electrolysis"]
    found = {key(e): (e.amount, e.unit.name, bool(e.is_input), None if key(e).startswith("product:") else e.flow.name) for e in process.exchanges}
    assert len(found) == len(process.exchanges) == 8
    assert found == expected


def test_flow_mapping_names_every_flow_the_user_must_map(fixture_build: Path) -> None:
    """ADR 0079: the package's FlowMap has one entry, without a target, for exactly the flows
    that nothing in the package provides and no published flow list identifies."""
    entities = _entities(fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip")
    (name, data), = ((n, d) for n, d in entities.items() if n.startswith("flow_mappings/"))
    assert name == f"flow_mappings/{export_formats.atlas_uuid('flow mapping', 'default')}.json"
    entries = o.FlowMap.from_dict(data).mappings
    assert all(e.to is None and e.conversion_factor == 1.0 for e in entries)
    flows = {d["@id"]: d for n, d in entities.items() if n.startswith("flows/")}
    exchanges = [e for n, d in entities.items() if n.startswith("processes/") for e in d["exchanges"]]
    provided = {e["flow"]["@id"] for e in exchanges if not e.get("isInput") and flows[e["flow"]["@id"]]["flowType"] == "PRODUCT_FLOW"}
    unprovided = {e["flow"]["@id"] for e in exchanges if flows[e["flow"]["@id"]]["flowType"] == "PRODUCT_FLOW"} - provided
    hydrogen = export_formats.atlas_uuid("flow", "elementary", "Hydrogen", "air", "kilogram")  # no biosphere3 UUID
    mapped = [e.from_.flow.id for e in entries]
    assert len(mapped) == len(set(mapped)) and set(mapped) == unprovided | {hydrogen}
    units = {e["flow"]["@id"]: e["unit"]["name"] for e in exchanges}
    for e in entries:
        flow = flows[e.from_.flow.id]
        assert (e.from_.flow.name, e.from_.flow.category, e.from_.flow.flow_type.value) == (flow["name"], flow["category"], flow["flowType"])
        assert e.from_.unit.name == units[flow["@id"]]
    # the providers the exchanges name, collected in the flow (electricity: both plants')
    electricity = next(d for d in flows.values() if d["name"] == "electricity, medium voltage")
    assert "market for electricity, medium voltage | electricity, medium voltage | DE (the plant site: replace it with yours) (2 exchanges)" in electricity["description"]
    assert "SEVERAL" not in electricity["description"]


def test_a_background_flow_with_several_providers_says_so() -> None:
    builder = export_formats._Olca("db", "cutoff", True, "DE")
    for place in ("RER", "GLO", "GLO"):
        builder.exchange_flow({"type": "technosphere", "name": "market for x", "reference product": "x", "unit": "kilogram", "location": place, "database": "bg"}, "here")
    builder.flow_mapping()
    flow, = (e for (folder, _), e in builder.entities.items() if folder == "flows")
    assert "market for x | x | GLO (2 exchanges); market for x | x | RER (1 exchange). The exchanges name SEVERAL providers" in flow.description


def test_a_package_with_nothing_to_map_has_no_flow_mapping() -> None:
    builder = export_formats._Olca("db", "cutoff", True, "DE")
    builder.flow_mapping()
    assert builder.entities == {}


def test_open_jsonld_carries_the_ar6_method_keyed_by_its_own_flows(tmp_path: Path) -> None:
    """ADR 0064: the open variant's package holds the IPCC AR6 method (GWP100, GWP20) of ADR 0060,
    every factor on a FEDEFL flow of the package, so that it calculates in an empty database."""
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", background="open").errors == []
    entities = _check_package(tmp_path / "out" / "lci" / "cheme-as-code-atlas-0.1.0-open-olca-jsonld.zip")
    methods = [d for n, d in entities.items() if n.startswith("lcia_methods/")]
    categories = {d["name"]: d for n, d in entities.items() if n.startswith("lcia_categories/")}
    by_id = {m["@id"]: {c["@id"] for c in m["impactCategories"]} for m in methods}
    assert sorted(categories) == sorted(["climate change - GWP100 (IPCC AR6)", "climate change - GWP20 (IPCC AR6)", *(f"cumulative energy demand - {g} (CED 1.0)" for g in ("fossil", "nuclear", "renewable", "total")), "acidification air - SO2-Eq (TRACI 2.2)", "human health particulate air - PM2.5-eq (TRACI 2.2)", "ozone depletion air - CFC-11-Eq (TRACI 2.2)", "photochemical ozone formation air - O3-Eq (TRACI 2.2)"])
    assert by_id == {
        export_formats.atlas_uuid("impact method", "ipcc-ar6-gwp"): {d["@id"] for n, d in categories.items() if "IPCC AR6" in n},
        export_formats.atlas_uuid("impact method", "traci-2-2-particulate"): {d["@id"] for n, d in categories.items() if "particulate" in n},
        export_formats.atlas_uuid("impact method", "traci-2-2-acidification"): {d["@id"] for n, d in categories.items() if "acidification" in n},
        export_formats.atlas_uuid("impact method", "traci-2-2-ozone-depletion"): {d["@id"] for n, d in categories.items() if "ozone depletion" in n},
        export_formats.atlas_uuid("impact method", "traci-2-2-ozone-formation"): {d["@id"] for n, d in categories.items() if "ozone formation" in n},
        export_formats.atlas_uuid("impact method", "cumulative-energy-demand"): {d["@id"] for n, d in categories.items() if "CED" in n},
    }
    gwp100 = categories["climate change - GWP100 (IPCC AR6)"]
    assert gwp100["refUnit"] == "kg CO2-Eq"
    flows = {d["@id"]: d for n, d in entities.items() if n.startswith("flows/")}
    by_name = {}
    for factor in gwp100["impactFactors"]:
        flow = flows[factor["flow"]["@id"]]
        assert flow["flowType"] == "ELEMENTARY_FLOW" and flow["category"].startswith("Elementary flows/emission/air")
        by_name.setdefault(flow["name"], set()).add(factor["value"])
    method = yaml.safe_load((KIT / "lci" / "methods" / "ipcc-ar6-gwp.yaml").read_text(encoding="utf-8"))
    for factor in method["factors"]:
        assert by_name[factor["flowable"]] == {float(factor["gwp100"])}, factor["flowable"]
    # the CO2 of the fixture's processes is the method's flow (FEDEFL), not a copy of it
    used = {e["flow"]["@id"] for n, d in entities.items() if n.startswith("processes/") for e in d["exchanges"]}
    assert used & {f["flow"]["@id"] for f in gwp100["impactFactors"]}


def test_jsonld_allocation_gives_the_workbook_amounts_per_unit_of_each_product(fixture_build: Path) -> None:
    entities = _entities(fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip")
    workbook = build_lci.read_workbook(fixture_build / "cheme-as-code-atlas-0.1.0.xlsx")
    checked = 0
    for name, data in entities.items():
        if not name.startswith("processes/") or data["category"] in ("ChemE-as-Code Atlas/proxies", "ChemE-as-Code Atlas/markets"):
            continue
        outputs = [e for e in data["exchanges"] if e["description"].startswith("Atlas key product:") and "; activity " in e["description"]]
        others = [e for e in data["exchanges"] if e not in outputs]
        factors = {f["product"]["@id"]: f["value"] for f in data.get("allocationFactors", []) if f["allocationType"] == data.get("defaultAllocationMethod")}
        assert (len(outputs) > 1) == bool(factors)
        for product in outputs:
            code = product["description"].split("; activity ")[1].split(";")[0]
            factor = factors.get(product["flow"]["@id"], 1.0)
            expected = {e["atlas key"]: e["amount"] for e in workbook[code]["exchanges"] if e["type"] != "production"}
            found = {ALLOCATION_KEY.match(e["description"]).group(1): e["amount"] * factor / product["amount"] for e in others}
            assert found.keys() == expected.keys(), code
            for key, amount in expected.items():
                assert found[key] == pytest.approx(amount, rel=1e-9), (code, key)
                checked += 1
    assert checked > 10


def test_a_market_is_exported_and_inputs_linked_to_it_resolve(fixture_build: Path) -> None:
    """markets/hydrogen.yaml of the fixture library: the market is a single-output process in
    the JSON-LD package and in the multifunctional file; the ammonia's hydrogen input (linked to
    the market) has the market's process as its default provider, and the market's supplier
    exchange the electrolyser's multi-output process."""
    entities = _entities(fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip")
    processes = {d["@id"]: d for n, d in entities.items() if n.startswith("processes/")}
    market_id = export_formats.atlas_uuid("process", "market:hydrogen:GLO")
    market = processes[market_id]
    assert market["category"] == "ChemE-as-Code Atlas/markets"
    reference = next(e for e in market["exchanges"] if e.get("isQuantitativeReference"))
    assert reference["flow"]["@id"] == export_formats.atlas_uuid("flow", "market:hydrogen:GLO") and reference["amount"] == 1.0
    workbook = build_lci.read_workbook(fixture_build / "cheme-as-code-atlas-0.1.0.xlsx")
    expected = {e["atlas key"]: e["amount"] for e in workbook["market:hydrogen:GLO"]["exchanges"] if e["type"] != "production"}
    found = {ALLOCATION_KEY.match(e["description"]).group(1): e for e in market["exchanges"] if e is not reference}
    assert {k: e["amount"] for k, e in found.items()} == pytest.approx(expected)
    electrolyser = next(pid for pid, d in processes.items() if d["category"] == "ChemE-as-Code Atlas/fixture-electrolysis")
    supply = [e for k, e in found.items() if k.startswith("supplier:")]
    assert supply and all(e["defaultProvider"]["@id"] == electrolyser for e in supply)

    ammonia = next(d for d in processes.values() if d["category"] == "ChemE-as-Code Atlas/fixture-ammonia")
    hydrogen = [e for e in ammonia["exchanges"] if e.get("defaultProvider", {}).get("@id") == market_id]
    assert len(hydrogen) == 1 and hydrogen[0]["isInput"] and hydrogen[0]["flow"]["@id"] == reference["flow"]["@id"]

    data = json.loads((fixture_build / "cheme-as-code-atlas-0.1.0-multifunctional.json").read_text())
    by_code = {p["code"]: p for p in data["processes"]}
    mf_market = by_code["market:hydrogen:GLO"]
    assert mf_market["type"] == "process" and mf_market["atlas market"] == "market:hydrogen:GLO"
    suppliers = [e for e in mf_market["exchanges"] if str(e.get("atlas key", "")).startswith("supplier:")]
    assert [e["atlas code"] for e in suppliers] == ["fixture-electrolysis:fixture-electrolysis:product:H2"]
    taken = [e for e in by_code["fixture-ammonia:fixture-ammonia-hb:product:ammonia"]["exchanges"] if e.get("atlas activity code")]
    assert [e["atlas activity code"] for e in taken] == ["market:hydrogen:GLO"] and "atlas code" not in taken[0]
    every = {e[k] for p in data["processes"] for e in p["exchanges"] for k in ("atlas code", "atlas activity code", "atlas plant code") if e.get(k)}
    assert every <= set(by_code) | {e["desired_code"] for p in data["processes"] for e in p["exchanges"] if e.get("desired_code")}


def test_jsonld_identifiers(fixture_build: Path, tmp_path: Path) -> None:
    entities = _entities(fixture_build / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip")
    flows = {d["name"]: d for n, d in entities.items() if n.startswith("flows/")}
    # an elementary flow with a biosphere3 identity keeps its UUID; one without gets an Atlas id, said so
    assert flows["Water, river"]["@id"] == "8c75e7ab-8ab8-41e4-b394-c166ff5b050d"
    hydrogen = next(d for d in flows.values() if d["flowType"] == "ELEMENTARY_FLOW" and d["name"] == "Hydrogen")
    assert hydrogen["@id"] == export_formats.atlas_uuid("flow", "elementary", "Hydrogen", "air", "kilogram")
    assert "NOT an EF 3.1 or ecoinvent UUID" in hydrogen["description"]
    # an Atlas product flow by its activity code, stable across versions
    product = next(d for d in flows.values() if d["category"] == "ChemE-as-Code Atlas/fixture-electrolysis" and "ydrogen" in d["name"])
    assert product["@id"] == export_formats.atlas_uuid("flow", "fixture-electrolysis:fixture-electrolysis:product:H2")

    # ASU-1 of this library: the process is the dataset's own UUID (core: uuid5 of plant and
    # dataset id); the substitution variant gets its own; the v1 fixture, without a uuid, an Atlas one
    code = "asu-1:asu-1-500-t-d-gox"
    cases = (
        (KIT, "cutoff", "62b30292-ab30-52de-8732-1ab497ca8477"),
        (KIT, "substitution", export_formats.atlas_uuid("process", "substitution", code)),
        (_asu_library(tmp_path), "cutoff", export_formats.atlas_uuid("process", code)),
    )
    for number, (library, model, expected) in enumerate(cases):
        # openLCA's version form of the dataset's own semantic version (0.1.1 -> 00.01.001)
        semantic = yaml.safe_load((library / "processes" / "asu-1" / "lca" / "dataset.yaml").read_text(encoding="utf-8")).get("version") or "0.1.0"
        major, minor, patch = (int(part) for part in str(semantic).split("."))
        out = tmp_path / str(number)
        assert build_lci.build(library, out, "0.1.0", system_model=model).errors == []
        db = "cheme-as-code-atlas-0.1.0" + ("" if model == "cutoff" else "-substitution")
        processes = {d["name"]: d for n, d in _entities(out / "lci" / f"{db}-olca-jsonld.zip").items() if n.startswith("processes/")}
        asu = processes["Cryogenic air separation unit (500 t/d GOX)"]
        assert asu["@id"] == expected
        assert asu["defaultAllocationMethod"] == "PHYSICAL_ALLOCATION" and len(asu["allocationFactors"]) == 4 + 0  # exergy; no prices
        assert asu["version"] == f"{major:02d}.{minor:02d}.{patch:03d}"


def test_multifunctional_file_carries_only_sourced_allocation_properties(tmp_path: Path) -> None:
    library = _asu_library(tmp_path)
    assert build_lci.build(library, tmp_path / "out", "0.1.0").errors == []
    data = json.loads((tmp_path / "out" / "lci" / "cheme-as-code-atlas-0.1.0-multifunctional.json").read_text())
    assert data["schema"] == export_formats.MULTIFUNCTIONAL_SCHEMA and data["database"] == "cheme-as-code-atlas-0.1.0-multifunctional"
    asu = next(p for p in data["processes"] if p["code"] == "asu-1:asu-1-500-t-d-gox")
    assert asu["type"] == "multifunctional" and asu["default_allocation"] == "exergy"
    functional = [e for e in asu["exchanges"] if e.get("functional")]
    dataset = yaml.safe_load((ASU / "dataset.yaml").read_text())
    products = {e["key"]: e for e in dataset["exchanges"] if e["type"] == "product"}
    assert [e["atlas key"] for e in functional] == list(products)
    for edge in functional:
        given = products[edge["atlas key"]]
        assert edge["amount"] == given["amount"] and edge["desired_code"] == f"asu-1:asu-1-500-t-d-gox:{edge['atlas key']}"
        # mass (products in kg), the flowsheet's exergy and the build's share; no price or LHV is stated
        assert set(edge["properties"]) == {"mass", "exergy", "share"}
        assert edge["properties"]["exergy"] == given["properties"]["exergy"]
    assert sum(e["properties"]["share"] for e in functional) == pytest.approx(1.0)
    # the other exchanges are per basis (1 h): the power input is the dataset's
    power = next(e for e in asu["exchanges"] if e.get("atlas key") == "feed:POWER")
    assert power["amount"] == pytest.approx(next(e["amount"] for e in dataset["exchanges"] if e["key"] == "feed:POWER"))


def test_a_unit_openlca_has_no_reference_for_fails_the_build(tmp_path: Path) -> None:
    with pytest.raises(export_formats.FormatError, match="no openLCA reference unit"):
        export_formats._Olca("db", "cutoff", True, "DE").units("standard cubic meter", "here")


def test_utility_links_resolve_in_both_formats(tmp_path: Path) -> None:
    """The library utilities (#45): a utility output on an Atlas proxy that names an Atlas
    utility (the cooling tower's blowdown to the WWTP) has that utility's process as its default
    provider in the JSON-LD package, and in the multifunctional file its ``atlas activity code``
    (taken with prefer_atlas) beside the proxy's ``atlas code`` (the fallback)."""
    library = tmp_path / "library"
    for folder in ("chemicals", "lci"):
        shutil.copytree(KIT / folder, library / folder)
    for manifest in sorted((KIT / "processes").glob("utility-*/process.yaml")):
        shutil.copytree(manifest.parent, library / "processes" / manifest.parent.name)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="test").errors == []
    lci = tmp_path / "out" / "lci"
    tower, wwtp = "utility-cooling-tower:cooling-tower-evaporative-25-35:product:heat-rejected", "utility-wwtp:wwtp-activated-sludge-per-m3:product:wastewater"

    processes = {d["@id"]: d for n, d in _entities(lci / "cheme-as-code-atlas-0.1.0-olca-jsonld.zip").items() if n.startswith("processes/")}
    by_category = {d["category"]: pid for pid, d in processes.items()}
    blowdown = next(e for e in processes[by_category["ChemE-as-Code Atlas/utility-cooling-tower"]]["exchanges"] if ALLOCATION_KEY.match(e.get("description") or "") and ALLOCATION_KEY.match(e["description"]).group(1) == "product:BD")
    assert blowdown["defaultProvider"]["@id"] == by_category["ChemE-as-Code Atlas/utility-wwtp"]
    assert all(e["defaultProvider"]["@id"] in processes for d in processes.values() for e in d["exchanges"] if e.get("defaultProvider"))

    data = json.loads((lci / "cheme-as-code-atlas-0.1.0-multifunctional.json").read_text())
    by_code = {p["code"]: p for p in data["processes"]}
    codes = set(by_code) | {e["desired_code"] for p in data["processes"] for e in p["exchanges"] if e.get("desired_code")}
    taken = next(e for p in data["processes"] for e in p["exchanges"] if e.get("atlas key") == "product:BD" and p["code"].startswith("utility-cooling-tower"))
    assert taken["atlas activity code"] == wwtp and taken["atlas code"].startswith("proxy:")
    assert tower in codes
    every = {e[k] for p in data["processes"] for e in p["exchanges"] for k in ("atlas code", "atlas activity code", "atlas plant code") if e.get(k)}
    assert every <= codes
