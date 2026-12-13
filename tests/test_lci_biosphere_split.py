"""ADR 0055: a `biosphere:` entry may count an emission as several flows (a dust split into particle
size classes, a species as the products it forms in air) or as one flow at a factor (a species as its
element), and may name the flow of each sub-compartment the exchange can state."""

from __future__ import annotations

import copy
import importlib.util
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
sys.path.insert(0, str(KIT / "tests"))

import build_lci  # noqa: E402
import check_mappings  # noqa: E402
from test_build_lci import DB, NH3, _activities, _biosphere, _build, _overrides, _xenon, library  # noqa: E402,F401

PM25 = {"name": "Particulate Matter, < 2.5 um", "categories": ["air"], "uuid": "21e46cb8-6233-4c99-bac3-c41d2ab99498"}
PM10 = {"name": "Particulate Matter, > 2.5 um and < 10um", "categories": ["air"], "uuid": "b967e1bf-f09b-4c89-8740-ace21db47bba"}
PMXL = {"name": "Particulate Matter, > 10 um", "categories": ["air"], "uuid": "66020d27-7ae4-4e59-83a3-89214b72c40a"}
HIGH = {
    "PM25": "66f50b33-fd62-4fdd-a373-c5b0de7de00d",
    "PM10": "295c9740-6fdb-4676-9eb8-15e3786f713d",
    "PMXL": "7678cec7-b8e1-439d-8242-99cd452834b1",
}
DUST = {
    "flow": PM25,
    "factor": 0.5,
    "subcompartments": {"non-urban-high-stack": HIGH["PM25"]},
    "with": [
        {"flow": PM10, "factor": 0.3, "subcompartments": {"non-urban-high-stack": HIGH["PM10"]}},
        {"flow": PMXL, "factor": 0.2, "subcompartments": {"non-urban-high-stack": HIGH["PMXL"]}},
    ],
    "basis": "size",
    "source": "test: a size split",
}
XENON_AIR = {"flow": {"name": "Xenon", "categories": ["air"]}, "source": "test"}


def _xe_rows(library: Path, tmp_path: Path, name: str = "out") -> tuple[build_lci.Report, list[dict]]:
    report = _build(library, tmp_path / name)
    if report.errors:
        return report, []
    activity = _activities(tmp_path / name / "lci" / f"{DB}.xlsx")[NH3]
    return report, [e for e in activity["exchanges"] if e.get("atlas key") == "emission:XE"]


def test_a_size_split_exports_one_exchange_per_class(library: Path, tmp_path: Path) -> None:
    _xenon(library)  # no stated compartment: the override names the dust entry
    _biosphere(library, dust=DUST, xenon=XENON_AIR)
    _overrides(library, {"emission:XE": {"biosphere": "xenon", "source": "test"}})
    _, [whole] = _xe_rows(library, tmp_path, "whole")
    _overrides(library, {"emission:XE": {"biosphere": "dust", "source": "test: the vent's dust"}})
    report, rows = _xe_rows(library, tmp_path)
    assert report.errors == [] and [g["key"] for g in report.gaps] == ["feed:CATALYST"]
    assert [(r["name"], r["categories"], r["atlas flow uuid"]) for r in rows] == [
        (PM25["name"], "air", PM25["uuid"]),
        (PM10["name"], "air", PM10["uuid"]),
        (PMXL["name"], "air", PMXL["uuid"]),
    ]
    assert [r["amount"] / whole["amount"] for r in rows] == pytest.approx([0.5, 0.3, 0.2])
    assert sum(r["amount"] for r in rows) == pytest.approx(whole["amount"])
    assert rows[1]["atlas split"].startswith("0.3 kg per kg of XE (biosphere.dust, particle size split")
    # each part keeps its own lognormal around its own amount
    assert {r.get("scale") for r in rows} == {whole.get("scale")}


def test_the_stated_subcompartment_takes_its_flow(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {"subcompartment": "non-urban-high-stack"}})
    _biosphere(library, dust=DUST)
    _overrides(library, {"emission:XE": {"biosphere": "dust", "source": "test"}})
    report, rows = _xe_rows(library, tmp_path)
    assert report.errors == []
    assert [(r["categories"], r["atlas flow uuid"]) for r in rows] == [
        ("air::non-urban air or from high stacks", HIGH["PM25"]),
        ("air::non-urban air or from high stacks", HIGH["PM10"]),
        ("air::non-urban air or from high stacks", HIGH["PMXL"]),
    ]


def test_a_subcompartment_the_entry_does_not_list_takes_its_own_flow(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {"subcompartment": "urban-close-to-ground"}})
    _biosphere(library, **{"air:7440-63-3": {**XENON_AIR, "subcompartments": {"non-urban-high-stack": HIGH["PM25"]}}})
    report, [row] = _xe_rows(library, tmp_path)
    assert report.errors == [] and (row["name"], row["categories"]) == ("Xenon", "air") and "atlas flow uuid" not in row


def test_a_reaction_and_an_element_scale_the_exchange(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {}})
    _biosphere(library, xenon=XENON_AIR)
    _overrides(library, {"emission:XE": {"biosphere": "xenon", "source": "test"}})
    _, [whole] = _xe_rows(library, tmp_path, "whole")
    _overrides(library, {})
    _biosphere(library, **{"air:7440-63-3": {
        "flow": {"name": "Hydrochloric acid", "categories": ["air"]}, "factor": 0.6, "basis": "reaction", "reaction": "XeCl2 + H2O -> Xe + 2 HCl",
        "with": [{"flow": {"name": "Sulfur dioxide", "categories": ["air"]}, "factor": 0.7}], "source": "test",
    }})
    report, rows = _xe_rows(library, tmp_path)
    assert report.errors == []
    assert [(r["name"], r["amount"] / whole["amount"]) for r in rows] == [("Hydrochloric acid", pytest.approx(0.6)), ("Sulfur dioxide", pytest.approx(0.7))]
    assert "as the products it forms in air: XeCl2 + H2O -> Xe + 2 HCl" in rows[0]["atlas split"]
    _biosphere(library, **{"air:7440-63-3": {"flow": {"name": "Bromine", "categories": ["air"]}, "factor": 0.98754, "basis": "element", "source": "test"}})
    report, [row] = _xe_rows(library, tmp_path, "element")
    assert report.errors == [] and row["amount"] / whole["amount"] == pytest.approx(0.98754)
    assert "by the mass of the element or ion" in row["atlas split"]
    # basis volume: water vapour in kg is counted in m3, biosphere3's unit of Water to air (0.001 m3 per kg)
    _biosphere(library, **{"air:7440-63-3": {"flow": {"name": "Water", "categories": ["air"]}, "factor": 0.001, "basis": "volume", "source": "test"}})
    report, [row] = _xe_rows(library, tmp_path, "volume")
    assert report.errors == [] and row["amount"] / whole["amount"] == pytest.approx(0.001)
    assert row["unit"] == "cubic meter" and "volume of liquid water" in row["atlas split"]


def test_the_datapackage_and_the_unallocated_form_carry_every_part(library: Path, tmp_path: Path) -> None:
    import json

    _xenon(library)
    _biosphere(library, dust=DUST)
    _overrides(library, {"emission:XE": {"biosphere": "dust", "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert report.errors == []
    data = json.loads((tmp_path / "out" / "lci" / "datapackage.json").read_text())
    activity = next(a for a in data["activities"] if a.get("code") == NH3)
    parts = [e for e in activity["exchanges"] if e.get("key") == "emission:XE"]
    assert [p["flow"]["name"] for p in parts] == [PM25["name"], PM10["name"], PMXL["name"]]
    assert all("particle size split" in p["flow"]["split"] for p in parts)
    multi = json.loads(next((tmp_path / "out" / "lci").glob("*-multifunctional.json")).read_text())
    assert sum(1 for e in json.dumps(multi).split('"atlas key": "emission:XE"')[1:]) == 3


@pytest.mark.parametrize(
    ("entry", "message"),
    [
        ({**DUST, "factor": 0.6}, "a size split whose factors sum to 1.1, not 1"),
        ({**DUST, "with": [{"flow": {"name": "Zinc", "categories": ["water"]}, "factor": 0.5}]}, "its flows are to air, water"),
        ({"flow": PM25, "basis": "size", "source": "test"}, "basis size on one flow at factor 1"),
        ({"flow": PM25, "factor": 0.5, "basis": "element", "with": [{"flow": PM10, "factor": 0.5}], "source": "test"}, "basis element counts one element or ion"),
        ({"flow": PM25, "factor": 1.2, "basis": "element", "source": "test"}, "basis element counts one element or ion"),
        ({"flow": PM25, "factor": 0.001, "basis": "volume", "with": [{"flow": PM10, "factor": 0.5}], "source": "test"}, "basis volume counts a mass as a volume"),
        ({"flow": {**PM25, "categories": ["air", "urban air close to ground"]}, "subcompartments": {"non-urban-high-stack": HIGH["PM25"]}, "source": "test"}, "is not the unspecified flow"),
        ({"flow": PM25, "subcompartments": {"sea": HIGH["PM25"]}, "source": "test"}, "sea is not a sub-compartment of air"),
        ({"flow": PM25, "factor": 0.5, "source": "test"}, "'basis' is a dependency of 'factor'"),
        ({"flow": PM25, "factor": 0.5, "basis": "reaction", "source": "test"}, "'reaction' is a required property"),
    ],
    ids=["sum", "compartments", "basis-without-split", "element-two-flows", "element-above-one", "volume-two-flows", "variant-of-a-subcompartment", "foreign-subcompartment", "factor-without-basis", "reaction-without-text"],
)
def test_a_split_entry_is_checked(library: Path, entry: dict, message: str) -> None:
    _biosphere(library, dust=entry)
    with pytest.raises(build_lci.BuildError, match=re.escape(message)):
        build_lci.load_mappings(library / "lci" / "mappings.yaml")


def test_a_split_needs_an_exchange_in_kg(library: Path, tmp_path: Path) -> None:
    _xenon(library, unit="m3")
    _biosphere(library, dust=DUST)
    _overrides(library, {"emission:XE": {"biosphere": "dust", "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert any("scales or splits the exchange by mass (basis size), but the exchange is in m3" in e for e in report.errors), report.errors


def test_the_mapping_check_covers_every_part_and_variant() -> None:
    found = check_mappings.targets({"biosphere": {"dust": copy.deepcopy(DUST)}})
    assert [(t["name"], tuple(t["categories"]), t.get("uuid")) for t in found] == [
        (PM25["name"], ("air",), PM25["uuid"]),
        (PM25["name"], ("air", "non-urban air or from high stacks"), HIGH["PM25"]),
        (PM10["name"], ("air",), PM10["uuid"]),
        (PM10["name"], ("air", "non-urban air or from high stacks"), HIGH["PM10"]),
        (PMXL["name"], ("air",), PMXL["uuid"]),
        (PMXL["name"], ("air", "non-urban air or from high stacks"), HIGH["PMXL"]),
    ]
    assert {t["entry"] for t in found} == {"biosphere.dust"}


def _biosphere3() -> dict[str, tuple[str, tuple[str, ...], str]]:
    """bw2io's bundled ecoinvent elementary flows 3.9: UUID -> (name, categories, unit)."""
    spec = importlib.util.find_spec("bw2io")
    if spec is None or not spec.origin:
        pytest.skip("bw2io is not installed")
    path = Path(spec.origin).parent / "data" / "lci" / "ecoinvent elementary flows 3.9.xml"
    if not path.is_file():
        pytest.skip("bw2io has no ecoinvent elementary flows 3.9.xml")
    ns = {"e": "http://www.EcoInvent.org/EcoSpold02"}
    found = {}
    for flow in ET.parse(path).getroot().findall("e:elementaryExchange", ns):
        compartment = flow.find("e:compartment", ns)
        sub = compartment.find("e:subcompartment", ns).text
        categories = (compartment.find("e:compartment", ns).text,) + (() if sub == "unspecified" else (sub,))
        found[flow.get("id")] = (flow.find("e:name", ns).text, categories, flow.find("e:unitName", ns).text)
    return found


def test_the_library_split_entries_name_biosphere3_flows() -> None:
    """Every flow of the library's ADR 0055 entries (scaled, split or with sub-compartment variants),
    variants included, is the biosphere3 flow its UUID names, in kg; a size split sums to 1."""
    known = _biosphere3()
    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    entries = {k: e for k, e in mappings["biosphere"].items() if "basis" in e or "subcompartments" in e}
    assert entries
    for fid, entry in entries.items():
        unit = "m3" if entry.get("basis") == "volume" else "kg"  # biosphere3's Water to air is in m3
        for flow, _, variants in build_lci._entry_flows(entry):
            assert known[flow["uuid"]] == (flow["name"], tuple(flow["categories"]), unit), fid
            for sub, uuid in variants.items():
                category = build_lci.SUBCOMPARTMENT_CATEGORY[("air", sub)]
                assert known[uuid] == (flow["name"], (flow["categories"][0], category), unit), (fid, sub)
