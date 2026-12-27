"""acetylacetone-1 (#1492): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams are read as YAML and the folder's statements checked:

- every reaction and the plant close mass and elements;
- the rearrangement keeps carbon and acetyl groups, and its streams give the conversion and
  selectivity of US 6,310,258 B1, Example 1;
- the ketene and enolisation conversions follow their patents, the acetone ratio its specification;
- product purity, cut points and the headline figures of README.md, DESIGN.md and process.yaml are
  the flowsheet's; the LCI amounts are too, and the feeds are linked;
- the process is public, concept, unreviewed.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "acetylacetone-1"
MATERIALS = yaml.safe_load((PROCESS / "process/materials.yaml").read_text(encoding="utf-8"))["components"]
MW = {c["id"]: c["molar_mass"] for c in MATERIALS}
ATOMS = {c["id"]: {e: int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", c["formula"])} for c in MATERIALS}
FEEDS = ("S1", "S2", "S7", "S14", "S16", "S40", "S41")
OUTS = ("S12", "S36", "S38", "S43")
STEAM = ("Q1", "Q4", "Q9", "Q10", "Q12", "Q17", "Q18", "Q20")
# acetyl groups (CH3-CO- or its ketene equivalent) of the rearrangement's C, H, O components;
# isophorone is three acetones less two waters, which the anhydride has taken up
ACETYL = {"IPAC": 1, "KET": 1, "AC2O": 2, "ACOH": 1}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def n(streams: dict) -> dict:
    """kmol/h by stream and component."""
    out = {}
    for sid, st in streams.items():
        if "composition" not in st:
            continue
        x, flow = st["composition"]["values"], st["flow"]["value"]
        if st["composition"]["basis"] == "mole_fraction":
            total = flow / sum(v * MW[c] for c, v in x.items())
            out[sid] = {c: total * x.get(c, 0.0) for c in MW}
        else:
            out[sid] = {c: flow * x.get(c, 0.0) / MW[c] for c in MW}
    return out


def _kg(streams: dict, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def _elements(flow: dict) -> dict[str, float]:
    out: dict[str, float] = {}
    for c, v in flow.items():
        for e, k in ATOMS[c].items():
            out[e] = out.get(e, 0.0) + k * v
    return out


def _conversions() -> dict[str, float]:
    return {r["id"]: r["conversion"]["value"] for r in _load("process/reactions.yaml")["reactions"] if "conversion" in r}


def test_every_reaction_balances() -> None:
    for r in _load("process/reactions.yaml")["reactions"]:
        for e, v in _elements(r["stoichiometry"]).items():
            assert v == 0, (r["id"], e)


def test_plant_mass_and_element_balance(streams: dict, n: dict) -> None:
    assert sum(_kg(streams, s) for s in FEEDS) == pytest.approx(sum(_kg(streams, s) for s in OUTS), rel=1e-4)
    sides = []
    for side in (FEEDS, OUTS):
        total: dict[str, float] = {}
        for s in side:
            for e, v in _elements(n[s]).items():
                total[e] = total.get(e, 0.0) + v
        sides.append(total)
    for e in sides[0].keys() | sides[1].keys():
        assert sides[0][e] == pytest.approx(sides[1][e], rel=2e-4), e


def test_rearrangement_carbon_acetyl_conversion_selectivity(streams: dict, n: dict) -> None:
    feed, out = n["S24"], n["S26"]
    assert _kg(streams, "S24") == pytest.approx(_kg(streams, "S26"), rel=1e-6)
    assert _elements(feed)["C"] == pytest.approx(_elements(out)["C"], rel=1e-5)
    converted = feed["IPAC"] - out["IPAC"]
    made = out["ACAC"] - feed["ACAC"]
    assert converted / feed["IPAC"] == pytest.approx(0.654 / 0.852, abs=2e-4)
    assert made / converted == pytest.approx(0.852, abs=5e-4)
    assert made / feed["IPAC"] == pytest.approx(0.654, abs=5e-4)
    # the acetyl group of the ester: in the diketone, or in ketene, anhydride and acid; what is
    # missing is the methane and carbon dioxide made from one acetic acid per GASES event
    acetyl = {c: out[c] - feed[c] for c in ACETYL if c != "IPAC"}
    found = made + sum(ACETYL[c] * v for c, v in acetyl.items()) + (out["CH4"] - feed["CH4"])
    assert found == pytest.approx(converted, rel=1e-4)
    gas = sum(out[c] * MW[c] for c in ("KET", "CH4", "CO2")) / _kg(streams, "S24")
    assert gas == pytest.approx(0.024, abs=0.0005)


def test_ketene_and_enolisation_follow_the_patents(n: dict) -> None:
    ket = n["S10"]["KET"]
    reacted = n["S5"]["ACOH"] - n["S6"]["ACOH"]
    assert reacted / n["S5"]["ACOH"] == pytest.approx(0.84, abs=1e-4)
    assert ket / reacted == pytest.approx(0.92, abs=1e-4)
    assert n["S17"]["ACE"] / n["S17"]["KET"] == pytest.approx(1.17, abs=1e-3)
    used = n["S17"]["KET"] - n["S18"]["KET"]
    assert used / n["S17"]["KET"] == pytest.approx(0.969, abs=1e-4)
    # both patent figures are per mole of ketene fed (D-006): the yield is not multiplied with the conversion
    made = n["S18"]["IPAC"] - n["S17"]["IPAC"]
    assert made / n["S17"]["KET"] == pytest.approx(0.71, abs=1e-4)
    assert made / used == pytest.approx(0.71 / 0.969, abs=1e-4)
    x = _conversions()
    assert x["ENOL"] == 0.71 and x["ENOL"] + x["OLIGO"] + x["COND"] == pytest.approx(0.969, abs=1e-9)
    # the liquor DESIGN.md D-006 holds against the ranges of US 3,142,700
    total = sum(v * MW[c] for c, v in n["S20"].items())
    ester, acetone = (100 * n["S20"][c] * MW[c] / total for c in ("IPAC", "ACE"))
    design = " ".join((PROCESS / "DESIGN.md").read_text(encoding="utf-8").split())
    assert f"{ester:.1f} wt% ester, {acetone:.1f} wt% acetone and {100 - ester - acetone:.1f} wt% rest" in design


def test_moist_acetylacetone_touches_no_bare_metal() -> None:
    """Storage, vacuum columns and residue drum lined or non-metallic, stainless steel only dry (D-010)."""
    material = {e["TagName"]: e.get("MaterialOfConstructionCode", "") for e in _load("equipment/equipment-list.yaml")["equipment"]}
    for tag in ("T-401", "C-302", "C-303", "V-401"):
        assert "lined" in material[tag] and "stainless" not in material[tag], tag
    for tag in ("R-301", "Z-301", "E-301", "C-301", "C-201", "C-202"):
        assert "dry service only" in material[tag], tag
    lines = {x["LineNumber"]: x for x in _load("piping/line-list.yaml")["lines"]}
    for number in ("AA-302", "AA-303", "AA-401", "RS-401"):
        assert "lined" in lines[number]["note"], number
    assert lines["AA-303"]["to"] == "eq_t401"


def test_purity_and_cut_points(streams: dict, n: dict) -> None:
    product = _kg(streams, "S36")
    wt = {c: 100 * v * MW[c] / product for c, v in n["S36"].items()}
    assert product == pytest.approx(625.0, abs=0.05)
    assert wt["ACAC"] == pytest.approx(99.86, abs=0.005) and wt["ACAC"] >= 99.5
    assert wt["AC2O"] == pytest.approx(0.12, abs=0.005) and wt["ACOH"] == pytest.approx(0.02, abs=0.005)
    assert n["S34"]["ACOH"] / n["S33"]["ACOH"] == pytest.approx(0.98, abs=1e-3)
    assert n["S34"]["ACAC"] / n["S33"]["ACAC"] == pytest.approx(0.02, abs=1e-4)
    assert n["S36"]["ACAC"] / n["S35"]["ACAC"] == pytest.approx(0.97, abs=1e-4)
    assert n["S36"]["AC2O"] / n["S35"]["AC2O"] == pytest.approx(0.03, abs=1e-4)
    assert _kg(streams, "S27") / _kg(streams, "S26") == pytest.approx(3.0, abs=1e-3)


def test_stated_figures_are_the_flowsheets(streams: dict) -> None:
    product = _kg(streams, "S36")
    per = {s: _kg(streams, s) / product for s in ("S1", "S14", "S38", "S12", "S40")}
    steam = sum(streams[q]["duty"]["value"] for q in STEAM) / product
    power = sum(streams[p]["duty"]["value"] for p in ("P1", "P2", "P3")) / product
    readme = (PROCESS / "README.md").read_text(encoding="utf-8")
    for row in (f"| Acetic acid | {per['S1']:.3f} kg |", f"| Acetone | {per['S14']:.3f} kg |",
                f"| Steam | {steam:.2f} kWh |", f"| Electricity | {power:.3f} kWh |",
                f"| Organic residue | {per['S38']:.3f} kg |", f"| Wastewater | {per['S12']:.3f} kg |",
                f"| Product | {product:.1f} kg/h", "99.86 wt% acetylacetone"):
        assert row in readme, row
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    assert (f"| base, 0.71 ester on ketene fed | {per['S1']:.3f} | {per['S14']:.3f} | {per['S38']:.3f} | {steam:.2f} |"
            in design)
    assert "99.86 wt% acetylacetone, 0.12 wt% acetic" in design
    chem = _load("process.yaml")["chemistry"]
    notes = {f["inventory_key"]: f["note"] for g in chem.values() for f in g}
    assert f"{per['S1']:.3f} kg per kg" in notes["feed:AA"]
    assert f"{per['S14']:.3f} kg per kg" in notes["feed:ACEF"]
    assert f"{per['S40']:.3f} kg per kg" in notes["feed:NG"]


def test_lci_amounts_and_links(streams: dict) -> None:
    with (PROCESS / "lca/inventory.csv").open(encoding="utf-8") as f:
        rows = {r["key"]: r for r in csv.DictReader(f)}
    product = _kg(streams, "S36")
    for key, sid in (("feed:AA", "S1"), ("feed:ACEF", "S14"), ("product:RES", "S38"), ("product:WW", "S12")):
        assert float(rows[key]["quantity"]) == pytest.approx(_kg(streams, sid) / product, rel=1e-4)
    links = {k: v["dataset"]["path"] for k, v in _load("lca/mappings.yaml")["exchanges"].items() if "dataset" in v}
    assert links["feed:ACEF"] == "processes/acetone-1/lca/dataset.yaml"
    assert links["feed:AA"] == "processes/acetic-acid-1/lca/dataset.yaml"


def test_public_concept_unreviewed() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [("acetylacetone", "product:ACACP")]
    assert _conversions()["REARR"] == pytest.approx(0.654, abs=5e-4)
