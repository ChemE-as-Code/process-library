"""The open elementary flow list (ADR 0060, #1790): the crosswalk from biosphere3 to FEDEFL covers every
flow the library can emit, its biosphere3 side is what bw2io ships, the IPCC AR6 method decides every
greenhouse or halogenated species of it, and the builds export what the ADR says.

    uv run --python 3.12 --with pytest --with pyyaml --with jsonschema --with openpyxl --with bw2io \
        pytest tests/test_flow_crosswalk.py
"""

from __future__ import annotations

import csv
import importlib.util
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import check_mappings  # noqa: E402
import lci_flows  # noqa: E402

CROSSWALK = KIT / "lci" / "flows" / "fedefl-crosswalk.yaml"
METHOD = KIT / "lci" / "methods" / "ipcc-ar6-gwp.yaml"


def _crosswalk() -> dict:
    data, problems = lci_flows.load_crosswalk(CROSSWALK, KIT / "schemas" / "lci-flow-crosswalk.schema.json")
    assert problems == []
    return data


def _method() -> dict:
    data, problems = lci_flows.load_method(METHOD, KIT / "schemas" / "lci-method.schema.json")
    assert problems == []
    return data


def _methods() -> list[dict]:
    methods, problems = lci_flows.load_methods(METHOD.parent, KIT / "schemas" / "lci-method.schema.json")
    assert problems == []
    energy, problems = lci_flows.load_energy_method(KIT / "lci" / lci_flows.ENERGY_FACTORS, _crosswalk())
    assert problems == []
    return [*methods, energy]


def _library_flows() -> dict[tuple, set[str]]:
    """Every elementary flow the build can export, as (uuid or None, name, categories) -> where: the
    lci/mappings.yaml biosphere entries with every split flow and sub-compartment variant, the
    emission proxies, the open background activities and the flow identities and links of every
    process dataset."""
    found: dict[tuple, set[str]] = {}

    def add(uuid, name, categories, where):
        found.setdefault((uuid, name, tuple(categories or ())), set()).add(where)

    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    for target in check_mappings.targets(mappings):
        if target["kind"] == "biosphere":
            add(target.get("uuid"), target["name"], target["categories"], target["entry"])
    for pid, proxy in (mappings.get("proxies") or {}).items():
        for kind in ("emissions", "resources"):
            for item in proxy.get(kind) or []:
                add(item["flow"]["uuid"], item["flow"]["name"], item["flow"]["categories"], f"proxies.{pid}")
    for path in sorted((KIT / "lci" / "open").glob("*.yaml")):
        for act in yaml.safe_load(path.read_text(encoding="utf-8"))["activities"]:
            for kind in ("emissions", "resources"):
                for item in act.get(kind) or []:
                    add(item["flow"]["uuid"], item["flow"]["name"], item["flow"]["categories"], f"lci/open/{path.name} {act['id']}")
    datasets = sorted(KIT.glob("processes/*/lca/dataset.yaml")) + sorted(KIT.glob("processes/*/lca/datasets/*.yaml"))
    for path in datasets:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for exchange in data.get("exchanges") or []:
            if exchange.get("type") not in ("emission", "resource"):
                continue
            for flow in build_lci._flow_identities(exchange):
                if flow.get("list") == "biosphere3" and flow.get("uuid"):
                    entry = (mappings.get("biosphere") or {}).get(flow["uuid"])  # corrects name and categories
                    named = (entry or {}).get("flow") or flow
                    add(flow["uuid"], named.get("name"), named.get("categories"), str(path.relative_to(KIT)))
            link = (exchange.get("link") or {}).get("biosphere")
            if link:
                add(None, link["name"], link.get("categories"), str(path.relative_to(KIT)))
    return found


def test_every_flow_the_library_can_emit_has_a_crosswalk_entry() -> None:
    """The CI check of #1790: a flow without an entry would fail the open build; this names it first."""
    crosswalk = _crosswalk()
    missing = []
    for (uuid, name, categories), where in sorted(_library_flows().items(), key=lambda kv: str(kv[0])):
        known = crosswalk["flows"].get(uuid) if uuid else crosswalk["flows"].get(crosswalk["_by_name"].get((name, categories), ""))
        if known is None:
            missing.append(f"{uuid or 'no UUID'} {name} {categories}: {', '.join(sorted(where))}")
    assert missing == [], "add these to lci/flows/fedefl-crosswalk.yaml (ADR 0060):\n" + "\n".join(missing)


def test_crosswalk_entries_are_decided_and_near_matches_say_why() -> None:
    crosswalk = _crosswalk()
    counts = {"exact": 0, "near": 0, "none": 0}
    for uuid, entry in crosswalk["flows"].items():
        counts[entry["match"]] += 1
        fed = entry["fedefl"]
        assert fed["context"].split("/")[0] == ("resource" if entry["biosphere3"]["categories"][0] == "natural resource" else "emission"), uuid
        if entry["biosphere3"]["unit"] == lci_flows.BW_UNITS[fed["unit"]]:
            assert "factor" not in entry, uuid
        else:
            assert entry.get("factor"), f"{uuid}: {entry['biosphere3']['unit']} -> {fed['unit']} needs a factor"
    assert counts["exact"] > 0 and counts["near"] > 0


def test_library_flows_are_labelled_as_their_own_list_and_keep_their_identifiers() -> None:
    """ADR 0075: what FEDEFL has no flow for. Never under FEDEFL's name, in no output."""
    from export_formats import atlas_uuid

    crosswalk = _crosswalk()
    raw = yaml.safe_load(CROSSWALK.read_text(encoding="utf-8"))["flows"]
    own = {u: e for u, e in crosswalk["flows"].items() if e.get("list")}
    assert len(own) == 4 and not set(own) & set(raw) and {e["match"] for e in own.values()} == {"none"}
    rows = {r["biosphere3 uuid"]: r for r in lci_flows.flow_table(crosswalk, *_methods())}
    for uuid, entry in own.items():
        flow = entry["fedefl"]
        assert flow["unit"] == "m2" and flow["uuid"] == atlas_uuid("flow", "elementary", flow["name"], "::".join(flow["context"].split("/")), "square meter")
        assert rows[uuid]["list"] == entry["list"] == "atlas-1.0.0" and rows[uuid]["match"] == "none"
        exchange = {"type": "biosphere", "name": entry["biosphere3"]["name"], "categories": "natural resource::land", "unit": "square meter", "amount": 0.03, "atlas flow uuid": uuid}
        lci_flows.to_open([exchange], crosswalk, "here")
        assert (exchange["atlas flow uuid"], exchange["unit"], exchange["amount"], exchange["atlas flow list"]) == (flow["uuid"], "square meter", 0.03, "atlas-1.0.0")
        used = lci_flows.used_flows([exchange], crosswalk, True)[0]
        assert used["library"]["list"] == "atlas-1.0.0" and "fedefl" not in used
    assert {r["list"] for u, r in rows.items() if u not in own} == {"fedefl-1.4.0"}
    assert lci_flows.crosswalk_meta(crosswalk)["library_flows"]["file"] == "lci/flows/library-flows.yaml"


def test_a_library_flow_that_fedefl_covers_or_that_is_incomplete_is_refused(tmp_path: Path) -> None:
    shutil.copy(CROSSWALK, tmp_path / CROSSWALK.name)
    text = (CROSSWALK.parent / lci_flows.LIBRARY_FLOWS).read_text(encoding="utf-8")
    schema = KIT / "schemas" / "lci-flow-crosswalk.schema.json"
    for old, new, message in (
        ("0930b6b8-d9c6-4462-966f-ac7495b63bed:", "c5aafa60-495c-461c-a1d4-b262a34c45b9:", "in the FEDEFL crosswalk"),
        ("unit: m2}", "unit: m2*a}", "is not square meter"), ("licence: CC-BY-4.0\n", "", "no licence"), ("    review:", "    remark:", "and review"),
    ):
        assert old in text
        (tmp_path / lci_flows.LIBRARY_FLOWS).write_text(text.replace(old, new), encoding="utf-8")
        assert any(message in p for p in lci_flows.load_crosswalk(tmp_path / CROSSWALK.name, schema)[1]), message


def _biosphere3() -> dict[str, tuple[str, tuple[str, ...], str]]:
    spec = importlib.util.find_spec("bw2io")
    if spec is None or not spec.origin:
        pytest.skip("bw2io is not installed")
    path = Path(spec.origin).parent / "data" / "lci" / "ecoinvent elementary flows 3.9.xml"
    ns = {"e": "http://www.EcoInvent.org/EcoSpold02"}
    found = {}
    for flow in ET.parse(path).getroot().findall("e:elementaryExchange", ns):
        compartment = flow.find("e:compartment", ns)
        sub = compartment.find("e:subcompartment", ns).text
        categories = (compartment.find("e:compartment", ns).text,) + (() if sub == "unspecified" else (sub,))
        found[flow.get("id")] = (flow.find("e:name", ns).text, categories, flow.find("e:unitName", ns).text)
    return found


def test_the_biosphere3_side_is_the_flow_bw2io_ships() -> None:
    known = _biosphere3()
    units = {"kg": "kilogram", "m3": "cubic meter", "MJ": "megajoule", "Sm3": "standard cubic meter", "m2*year": "square meter-year", "m2": "square meter"}
    for uuid, entry in _crosswalk()["flows"].items():
        name, categories, unit = known[uuid]
        bio = entry["biosphere3"]
        assert (bio["name"], tuple(bio["categories"]), bio["unit"]) == (name, categories, units[unit]), uuid


#: what makes a species a candidate for a GWP: the gases of the method's scope and any halogenated compound
GHG = re.compile(r"(?i)carbon dioxide|methane|nitrous oxide|fluor|chlor|brom|iod|halon|hfc|pfc|hexafluoride|trifluoride|phosgene")


def test_the_method_decides_every_greenhouse_or_halogenated_species_of_the_crosswalk() -> None:
    """A species with no factor must be listed under not_characterised, with the reason (a GWP
    silently 0 would understate a footprint)."""
    method = _method()
    decided = {f["flowable"] for f in method["factors"]} | {k.split(" (")[0] for k in method["not_characterised"]}
    names = {e["fedefl"]["name"] for e in _crosswalk()["flows"].values() if e["fedefl"]["context"].startswith("emission/air")}
    assert sorted(n for n in names if GHG.search(n) and n not in decided) == []
    # every factor's flowable is a FEDEFL flowable the open flow list holds, and every factor has its source
    rows = lci_flows.method_table(_crosswalk(), method)
    assert {r["flow name"] for r in rows} == {f["flowable"] for f in method["factors"]}
    assert all(r["source"] for r in rows)


def test_the_method_agrees_with_cores_packaged_ar6_factors() -> None:
    """An independent reading of the same tables: core's ipcc2021 method (by CAS number and origin)."""
    try:
        from chemeascode.domains.assessment.lca import methods
    except ImportError:
        pytest.skip("core (cheme-as-code) is not installed")
    origin = {"Carbon dioxide": "fossil", "Carbon dioxide, biogenic": "biogenic", "Methane": "fossil", "Methane, biogenic": "biogenic"}
    compared = 0
    for factor in _method()["factors"]:
        for key in ("gwp100", "gwp20"):
            theirs = methods.factor(f"ipcc2021-{key}", factor["cas"], "air", origin.get(factor["flowable"], "unspecified"))
            if theirs is not None:
                assert factor[key] == pytest.approx(theirs), (factor["flowable"], key)
                compared += 1
    assert compared >= 16  # CO2, biogenic CO2, both methanes, N2O, SF6, CF4, C2F6, HFC-134a at two horizons (less any core lacks)


# --- the builds ---------------------------------------------------------------------------------


FIXTURE_LIBRARY = KIT / "tests" / "fixtures" / "library"


def _sheet(xlsx: Path, title: str) -> list[dict]:
    import openpyxl

    book = openpyxl.load_workbook(xlsx, read_only=True)
    rows = list(book[title].iter_rows(values_only=True))
    assert rows[0][0] == "skip"  # bw2io's importer skips it
    return [dict(zip(rows[2], row, strict=False)) for row in rows[3:]]


def test_the_default_build_keeps_biosphere3_and_carries_the_crosswalk(tmp_path: Path) -> None:
    pytest.importorskip("openpyxl")
    library = tmp_path / "library"
    shutil.copytree(FIXTURE_LIBRARY, library)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture").errors == []
    lci = tmp_path / "out" / "lci"
    import json

    package = json.loads((lci / "datapackage.json").read_text(encoding="utf-8"))
    flows = package["elementary_flows"]
    assert flows["list"] == "biosphere3" and package["brightway"]["default_biosphere"] == "biosphere3" and "method" not in flows
    assert flows["crosswalk"]["to"] == "fedefl-1.4.0" and flows["flows"]
    assert all(f["biosphere3"]["uuid"] in _crosswalk()["flows"] for f in flows["flows"])
    rows = _sheet(lci / "cheme-as-code-atlas-0.1.0.xlsx", "elementary flows")
    assert len({r["uuid"] for r in rows}) == len(lci_flows.open_flows(_crosswalk(), *_methods()))
    import openpyxl

    assert "method" not in openpyxl.load_workbook(lci / "cheme-as-code-atlas-0.1.0.xlsx", read_only=True).sheetnames
    for activity in package["activities"]:
        for exchange in activity.get("exchanges") or []:
            if exchange["type"] == "biosphere" and "flow" in exchange:
                assert "biosphere3" not in exchange["flow"]  # the flow is biosphere3's own


def test_the_open_build_exports_fedefl_flows_and_the_method(tmp_path: Path) -> None:
    pytest.importorskip("openpyxl")
    from test_build_lci import OPEN_FIXTURE, _open_library  # noqa: F401

    library = tmp_path / "library"
    shutil.copytree(FIXTURE_LIBRARY, library)
    _open_library(library)
    assert build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", background="open").errors == []
    lci = tmp_path / "out" / "lci"
    import json

    package = json.loads((lci / "datapackage.json").read_text(encoding="utf-8"))
    assert package["elementary_flows"]["list"] == "fedefl-1.4.0" and package["brightway"]["default_biosphere"] == "fedefl-1.4.0"
    assert package["elementary_flows"]["method"]["id"] == "ipcc-ar6-gwp"
    assert [(m["id"], m["file"]) for m in package["elementary_flows"]["methods"]] == [
        ("ipcc-ar6-gwp", "lci/methods/ipcc-ar6-gwp.yaml"), ("traci-2-2-acidification", "lci/methods/traci-2.2-acidification.yaml"),
        ("traci-2-2-ozone-depletion", "lci/methods/traci-2.2-ozone-depletion.yaml"), ("traci-2-2-ozone-formation", "lci/methods/traci-2.2-ozone-formation.yaml"),
        ("traci-2-2-particulate", "lci/methods/traci-2.2-particulate.yaml"),
        ("cumulative-energy-demand", "lci/open/sources/category-factors.yaml"),
    ]
    assert package["elementary_flows"]["methods"][-1]["version"] == "1.0.0"
    fedefl = {f["uuid"] for f in lci_flows.open_flows(_crosswalk(), *_methods())}
    seen = 0
    for activity in package["activities"]:
        for exchange in activity.get("exchanges") or []:
            if exchange["type"] == "biosphere" and "flow" in exchange:
                assert exchange["flow"]["uuid"] in fedefl and exchange["flow"]["biosphere3"]["uuid"] in _crosswalk()["flows"]
                assert exchange["flow"]["compartment"][0] in ("emission", "resource")
                seen += 1
    assert seen
    xlsx = lci / "cheme-as-code-atlas-0.1.0-open.xlsx"
    method = _sheet(xlsx, "method")
    assert {r["indicator"] for r in method} == {"gwp100", "gwp20", "so2eq", "cfc11eq", "o3eq", "pm25eq", "cedfossil", "cednuclear", "cedrenewable", "cedtotal"}
    co2 = next(r for r in method if r["flow name"] == "Carbon dioxide" and r["flow categories"] == "emission::air" and r["indicator"] == "gwp100")
    assert co2["factor"] == 1.0 and "Table 7.SM.7" in co2["source"]
    with (lci / "cheme-as-code-atlas-0.1.0-open-lcia-results.csv").open(encoding="utf-8-sig") as handle:  # ADR 0066: climate change only
        assert {row["indicator"] for row in csv.DictReader(handle)} == {"IPCC AR6 GWP100", "IPCC AR6 GWP20"}
    multifunctional = json.loads((lci / "cheme-as-code-atlas-0.1.0-open-multifunctional.json").read_text(encoding="utf-8"))
    assert multifunctional["metadata"]["atlas flow list"] == "fedefl-1.4.0"
    assert len(multifunctional["method"]) == len(method) and multifunctional["elementary_flows"]


def test_a_flow_without_a_crosswalk_entry_fails_the_open_build(tmp_path: Path) -> None:
    crosswalk = _crosswalk()
    exchanges = [{"type": "biosphere", "name": "Unobtainium", "categories": "air", "unit": "kilogram", "amount": 1.0, "atlas flow uuid": "00000000-0000-0000-0000-000000000000"}]
    with pytest.raises(lci_flows.FlowError, match="has no entry in lci/flows/fedefl-crosswalk.yaml"):
        lci_flows.to_open(exchanges, crosswalk, "here")


def test_to_open_converts_units_and_moves_the_lognormal() -> None:
    """Water to air in m3 (biosphere3) is kg in FEDEFL: the amount and the lognormal's location move
    by ln(1000), the spread stays; the way back is atlas biosphere3 factor."""
    import math

    crosswalk = _crosswalk()
    water = "075e433b-4be4-448e-9510-9a5029c1ce94"  # Water, air, m3
    exchange = {"type": "biosphere", "name": "Water", "categories": "air", "unit": "cubic meter", "amount": 0.002, "_unallocated": 0.02,
                "atlas flow uuid": water, "uncertainty type": 2, "loc": math.log(0.002), "scale": 0.1}
    lci_flows.to_open([exchange], crosswalk, "here")
    assert (exchange["name"], exchange["categories"], exchange["unit"]) == ("Water", "emission::air", "kilogram")
    assert exchange["amount"] == pytest.approx(2.0) and exchange["_unallocated"] == pytest.approx(20.0)
    assert exchange["loc"] == pytest.approx(math.log(2.0)) and exchange["scale"] == 0.1
    assert exchange["atlas biosphere3 uuid"] == water and exchange["atlas biosphere3 factor"] == pytest.approx(0.001)
