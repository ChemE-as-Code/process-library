"""sodium-bicarbonate-1 (issue #1531): the facts its files must keep.

- sodium, carbon, chlorine and total mass close over the plant on the flowsheet's own streams;
- soda ash and carbon dioxide are above the stoichiometric floor, and purge, vent and dryer explain
  the excess;
- the recycle is the filtrate less the purge, and the purge holds the liquor's chloride limit;
- the product meets the assay and loss on drying of E 500(ii) (DESIGN.md D-002);
- soda ash links its library producer at the strength of that product, and the vented CO2 is booked
  as fossil;
- the numbers README.md states are the flowsheet's.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "sodium-bicarbonate-1"
IN, OUT = ("S1", "S2", "S5", "S9", "S14"), ("S8", "S12", "S17", "S18")


def _load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


FLOW = _load(PROC / "process" / "flowsheet.yaml")
COMPONENTS = {c["id"]: c for c in _load(PROC / "process" / "materials.yaml")["components"]}


def _mass(sid: str) -> dict[str, float]:
    s = next(s for s in FLOW["streams"] if s["id"] == sid)["state"]["design"]
    return {c: f * s["flow"]["value"] for c, f in s["composition"]["values"].items()}


def _atoms(*sids: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for sid in sids:
        for c, m in _mass(sid).items():
            for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", COMPONENTS[c]["formula"]):
                out[el] = out.get(el, 0.0) + int(n or 1) * m / COMPONENTS[c]["molar_mass"]
    return out


def _total(sid: str) -> float:
    return sum(_mass(sid).values())


def test_plant_closes_by_element_and_mass():
    fed, left = _atoms(*IN), _atoms(*OUT)
    assert {"Na", "C", "Cl"} <= set(fed) == set(left)
    for el in fed:
        assert left[el] == pytest.approx(fed[el], rel=1e-5), el
    assert sum(map(_total, OUT)) == pytest.approx(sum(map(_total, IN)), rel=1e-6)


def test_feeds_are_above_stoichiometry_and_the_losses_explain_it():
    mw = {c: v["molar_mass"] for c, v in COMPONENTS.items()}
    product = _mass("S18")["NaHCO3"]
    assert _mass("S1")["Na2CO3"] / product > mw["Na2CO3"] / 2 / mw["NaHCO3"] == pytest.approx(0.631, abs=5e-4)
    assert _mass("S5")["CO2"] / product > mw["CO2"] / 2 / mw["NaHCO3"] == pytest.approx(0.262, abs=5e-4)
    # carbonate sodium that is not in the product is in the purge
    carbonate = {s: _atoms(s)["Na"] - _atoms(s)["Cl"] for s in ("S1", "S12", "S18")}
    assert carbonate["S12"] / carbonate["S1"] == pytest.approx(0.037, abs=5e-4)
    # CO2 that no solid or liquid holds leaves with the vent and the dryer
    assert _mass("S8")["CO2"] / _mass("S5")["CO2"] == pytest.approx(0.05, abs=1e-6)
    decomposed = _mass("S10")["NaHCO3"] - _mass("S16")["NaHCO3"]
    assert _mass("S17")["CO2"] == pytest.approx(decomposed * mw["CO2"] / 2 / mw["NaHCO3"], rel=1e-3)


def test_recycle_and_purge_are_converged():
    filtrate, purge, recycle = _mass("S11"), _mass("S12"), _mass("S13")
    feed, ash, water, slurry = _mass("S3"), _mass("S1"), _mass("S2"), _mass("S7")
    for c in filtrate:
        assert purge[c] + recycle[c] == pytest.approx(filtrate[c], rel=1e-6)
        assert feed[c] == pytest.approx(recycle[c] + ash.get(c, 0.0) + water.get(c, 0.0), rel=1e-6)
    # chloride: what the ash brings leaves with purge and product, at 2 wt% NaCl in the mother liquor
    assert purge["NaCl"] + _mass("S18")["NaCl"] == pytest.approx(ash["NaCl"], rel=1e-4)
    crystals = _mass("S10")["NaHCO3"] - _mass("S10")["NaCl"] * 0.12 / 0.02  # cake less its liquid
    assert slurry["NaCl"] / (sum(slurry.values()) - crystals) == pytest.approx(0.02, rel=1e-4)


def test_product_meets_the_food_grade_assay():
    p = _mass("S18")
    assert p["NaHCO3"] / (sum(p.values()) - p["H2O"]) >= 0.99
    assert p["H2O"] / sum(p.values()) <= 0.0025
    dryer = next(s for s in FLOW["streams"] if s["id"] == "S16")["state"]["design"]
    assert dryer["temperature"]["value"] <= 333.15


def test_links_and_origin_of_the_carbon_dioxide():
    link = _load(PROC / "lca" / "mappings.yaml")["exchanges"]
    dataset = link["feed:ASH"]["dataset"]
    assert dataset == {"path": "processes/soda-ash-1/lca/dataset.yaml", "product": "product:SODA"}
    made = next(e for e in _load(KIT / dataset["path"])["exchanges"] if e["key"] == dataset["product"])["composition"]["fractions"]
    ash = _mass("S1")
    assert ash["Na2CO3"] / sum(ash.values()) == pytest.approx(made["Na2CO3"], abs=1e-6)
    assert link["feed:CO2F"]["use"] == "carbon-dioxide" and link["feed:CO2F"]["atlas"] is False
    lca = {f["key"]: f for f in _load(PROC / "lca" / "lca.yaml")["flows"]}
    assert lca["emission:CO2"]["elementary"] == {"compartment": "air", "origin": "fossil"}
    booked = next(e for e in _load(PROC / "lca" / "dataset.yaml")["exchanges"] if e["key"] == "emission:CO2")["amount"]
    assert booked == pytest.approx(_mass("S8")["CO2"] + _mass("S17")["CO2"], rel=1e-4)


def test_readme_states_the_flowsheet_numbers():
    text, made = (PROC / "README.md").read_text(encoding="utf-8"), _total("S18")
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in FLOW["streams"] if s.get("kind") == "energy"}
    for row, value in (("Soda ash", _total("S1")), ("Carbon dioxide", _mass("S5")["CO2"]),
                       ("Steam heat", duty["Q1"] + duty["Q2"]),
                       ("Electricity", sum(v for k, v in duty.items() if k.startswith("P"))),
                       ("Carbon dioxide vented", _mass("S8")["CO2"] + _mass("S17")["CO2"])):
        stated = float(re.search(rf"^\| {row} \| ([\d.]+) k", text, re.M).group(1))
        assert stated == pytest.approx(value / made, abs=5.1e-4), row
