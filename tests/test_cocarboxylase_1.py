"""cocarboxylase-1 (#1405): the folder's stated numbers against its own files.

Fast, without core: reads the flowsheet propagate wrote, the recipe and reactions, and checks the
statements DESIGN.md, process.yaml and README.md make: the reactions conserve the elements, the
product rate is 2 t/a, the recipe closes it, the plant balances in mass and phosphorus, the per-kg
figures follow the streams, and the entry is public with CC-BY-4.0 and its chemicals registered.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "cocarboxylase-1"
ATOM = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "P": 30.974, "S": 32.06, "Cl": 35.45, "Na": 22.990}


def _yaml(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _formula(f: str) -> dict:
    d: dict = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        d[el] = d.get(el, 0) + (int(n) if n else 1)
    return d


@pytest.fixture(scope="module")
def materials() -> dict:
    return {c["id"]: c for c in _yaml("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict:
    return {s["id"]: s for s in _yaml("process/flowsheet.yaml")["streams"]}


def _mass(stream: dict, materials: dict) -> dict:
    st = stream["state"]["design"]
    flow, comp = st["flow"]["value"], st["composition"]
    if comp["basis"] == "mole_fraction":
        mm = sum(x * materials[k]["molar_mass"] for k, x in comp["values"].items())
        return {k: flow * x * materials[k]["molar_mass"] / mm for k, x in comp["values"].items()}
    return {k: flow * x for k, x in comp["values"].items()}


def test_molar_masses_follow_the_formulas(materials) -> None:
    for cid, c in materials.items():
        m = sum(ATOM[el] * n for el, n in _formula(c["formula"]).items())
        # P2O5 is carried as P2O5 (141.945) while the registry holds P4O10: the component's own formula is used here
        assert c["molar_mass"] == pytest.approx(m, abs=0.01), cid


def test_every_reaction_conserves_the_elements(materials) -> None:
    for r in _yaml("process/reactions.yaml")["reactions"]:
        tot: dict = {}
        for cid, nu in r["stoichiometry"].items():
            for el, n in _formula(materials[cid]["formula"]).items():
                tot[el] = tot.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-6 for v in tot.values()), (r["id"], tot)


def test_the_product_rate_is_two_tonnes_a_and_the_recipe_closes_it(streams, materials) -> None:
    prod = streams["S_PROD"]["state"]["design"]
    crystals = _mass(streams["S_PROD"], materials)["THDP4W"]
    assert crystals * 7920 / 1000 == pytest.approx(2.0, rel=2e-3)
    recipe = _yaml("process/recipe.yaml")
    assert recipe["batch_size"]["value"] * 304.615 / 7920 == pytest.approx(prod["flow"]["value"], rel=5e-3)


def test_the_plant_closes_in_mass_and_phosphorus(streams, materials) -> None:
    flow = _yaml("process/flowsheet.yaml")
    feeds = {f["id"]: f for f in flow["feeds"] if f["category"] != "utility"}
    prods = {p["id"]: p for p in flow["products"] if p["category"] != "utility"}
    mi = mo = pi = po = 0.0
    for s in streams.values():
        if s.get("kind") == "energy":
            continue
        a, b = s["from"].split(".")[0], s["to"].split(".")[0]
        if a in feeds or b in prods:
            m = _mass(s, materials)
            p = sum(v / materials[k]["molar_mass"] * _formula(materials[k]["formula"]).get("P", 0) for k, v in m.items())
            if a in feeds:
                mi, pi = mi + sum(m.values()), pi + p
            else:
                mo, po = mo + sum(m.values()), po + p
    assert mi == pytest.approx(mo, rel=1e-5)
    assert pi == pytest.approx(po, rel=1e-4)


def test_the_per_kg_figures_of_the_readme_follow_the_streams(streams, materials) -> None:
    crystals = _mass(streams["S_PROD"], materials)["THDP4W"]
    per = lambda sid: sum(_mass(streams[sid], materials).values()) / crystals  # noqa: E731
    assert per("S_THIA") == pytest.approx(1.29, abs=0.02)
    assert per("S_H3P") == pytest.approx(4.35, abs=0.02)
    assert per("S_P2O5") == pytest.approx(3.48, abs=0.02)
    assert per("S_HRF") == pytest.approx(2.03, abs=0.02)  # the strip acid is recycled (D-017)
    assert per("S_WW") == pytest.approx(856, abs=5)
    p_ww = sum(v / materials[k]["molar_mass"] * _formula(materials[k]["formula"]).get("P", 0) * ATOM["P"] for k, v in _mass(streams["S_WW"], materials).items())
    assert p_ww / crystals == pytest.approx(2.56, abs=0.02)


def test_the_entry_is_public_with_its_licence_and_registered_chemicals() -> None:
    manifest = _yaml("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    slugs = {c["slug"] for c in registry["chemicals"]}
    slugs = slugs | {"thiamine-chloride-hydrochloride"}  # owned by thiamine-1
    for side in ("inputs", "outputs", "utilities"):
        for flow in manifest["chemistry"][side]:
            assert flow["chemical"].split("/")[0] in slugs, flow


def _climate(rel: str) -> dict:
    import csv

    rows = csv.DictReader((PROCESS / rel).open(encoding="utf-8"))
    return {r["key"]: float(r["impact"]) for r in rows if r["scenario"] == "baseline" and r["category"] == "climate-change" and r["impact"]}


def test_the_library_result_is_the_stated_lower_bound_with_its_three_gaps() -> None:
    res = _climate("lca/results.csv")
    assert res["total"] == pytest.approx(58.2, abs=0.05)
    assert res["consumable:ferric-chloride"] == pytest.approx(18.11 * 0.395, rel=1e-3)
    assert not {"feed:THIAF", "feed:HCLR", "feed:HCLT", "feed:MEOHF"} & set(res)  # gaps here, chained in lca/screening/
    gaps = (PROCESS / "lca" / "gaps.csv").read_text(encoding="utf-8")
    for key in ("feed:THIAF", "feed:HCLR", "feed:HCLT", "feed:MEOHF"):
        assert key in gaps


def test_the_screening_chain_gives_the_stated_best_estimate_and_range() -> None:
    chain = _climate("lca/screening/chain-contributions.csv")
    assert chain["total"] == pytest.approx(92.5, abs=0.05)
    assert chain["feed:THIAF"] == pytest.approx(1.29 * 25.6, rel=5e-3)
    text = (PROCESS / "lca" / "screening" / "chain-range.md").read_text(encoding="utf-8")
    assert "| lower bound | 58.2 |" in text and "| best screening estimate | 92.5 |" in text and "| range | 80.0 to 137.4 |" in text
    for doc in ("README.md", "lca/README.md", "DESIGN.md"):
        body = (PROCESS / doc).read_text(encoding="utf-8")
        assert "58.2" in body and "92.5" in body, doc


def test_the_evaporator_options_keep_the_single_effect_base_and_follow_the_duties() -> None:
    import json

    evap = json.loads((PROCESS / "lca" / "screening" / "evaporator-options.json").read_text(encoding="utf-8"))
    opts = evap["options"]
    base = opts["single effect (base)"]
    assert base["steam_kW"] == pytest.approx(23.6)  # the flowsheet's Q9, unchanged (D-018)
    assert base["kgco2_per_kg"] == pytest.approx((23.6 * 0.2361 + 23.6 * 0.04609 + 0.3 * 0.18436) / evap["product_kg_per_h"], rel=1e-6)
    assert opts["2 effects"]["steam_kW"] < base["steam_kW"] * 0.7 and opts["3 effects"]["steam_kW"] < opts["2 effects"]["steam_kW"]
    assert opts["MVR"]["kgco2_per_kg"] == pytest.approx(5.7, abs=0.05) and opts["MVR"]["power_kW"] > base["power_kW"]
    # below the maximum-boiling azeotrope (20.2 to 23.4 wt% HCl): the azeotrope bounds the HCl split of E-502 (L-11)
    assert 20.2 <= evap["azeotrope_wt_percent"] <= 23.5
    assert evap["hcl_removal_azeotrope"] < evap["hcl_removal_flowsheet"]
