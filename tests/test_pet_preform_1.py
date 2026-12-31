"""pet-preform-1 (#1825): the folder's stated numbers against its own flowsheet and dataset.

Fast and without core: the flowsheet's streams (propagated by core, energy streams given by
scripts/balance.py) are read as YAML and checked against figures worked out here by hand:

- PET and water balances close over the plant, and the reject recycle has its closed solution;
- new dry PET is preforms plus waste plus fines, 1.0052 kg per kg;
- electricity, gas and water are the audited year of SRC-1 per preform, at the ASSUMED 23.5 g;
- the least heat of drying and melting stays below the audited electricity;
- the chips link to pet-1, the colourant is cut off, the gaps are listed;
- the registry entries, benchmarks and issue forms name the process.
"""

from __future__ import annotations

import csv
import importlib.util
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
NAME = "pet-preform-1"
PROCESS = KIT / "processes" / NAME

FEEDS = ("S1", "S14", "S17", "S18")
OUTLETS = ("S2", "S5", "S11", "S13", "S15", "S16", "S19")

# SRC-1, US DOE assessment MU0063: one year of a plant making 2.5 billion preforms
UNITS, KWH, MMBTU, KILOGALLONS = 2.5e9, 52_245_830, 15_526, 23_368
WEIGHT = 0.0235  # kg, ASSUMED to fit that plant (DESIGN.md D-005)


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def kg(sheet) -> dict[str, dict[str, float]]:
    """kg/h of each component in each material stream."""
    mw = {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}
    out = {}
    for stream in sheet["streams"]:
        if stream.get("kind") == "energy":
            continue
        state = stream["state"]["design"]
        comp = state["composition"]
        mass = {
            k: float(v) * (mw[k] if comp["basis"] == "mole_fraction" else 1.0)
            for k, v in comp["values"].items()
        }
        total = sum(mass.values())
        out[stream["id"]] = {k: float(state["flow"]["value"]) * v / total for k, v in mass.items()}
    return out


@pytest.fixture(scope="module")
def per_kg() -> dict[str, float]:
    """The dataset's exchanges per kg of preforms."""
    amounts = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]}
    return {k: v / amounts["product:PREF"] for k, v in amounts.items()}


@pytest.fixture(scope="module")
def script():
    path = PROCESS / "scripts" / "balance.py"
    spec = importlib.util.spec_from_file_location("pet_preform_1_balance", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _total(stream: dict[str, float]) -> float:
    return sum(stream.values())


def test_rate_and_boundary_streams(sheet, kg):
    assert _total(kg["S11"]) == pytest.approx(8000, rel=1e-5)
    assert _total(kg["S11"]) / WEIGHT == pytest.approx(340_426, rel=1e-5)
    outside = {f["id"] for f in sheet["feeds"]} | {p["id"] for p in sheet["products"]}
    material = [s for s in sheet["streams"] if s.get("kind") != "energy"]
    assert {s["id"] for s in material if s["from"].split(".")[0] in outside} == set(FEEDS)
    assert {s["id"] for s in material if s["to"].split(".")[0] in outside} == set(OUTLETS)


def test_total_and_pet_balances_close(kg):
    fed, left = (sum(_total(kg[s]) for s in ids) for ids in (FEEDS, OUTLETS))
    assert left == pytest.approx(fed, rel=1e-5)
    pet_out = {s: kg[s].get("PET", 0.0) for s in OUTLETS}
    assert sum(pet_out.values()) == pytest.approx(kg["S1"]["PET"], rel=1e-5)
    assert {s for s, v in pet_out.items() if v > 0} == {"S2", "S11", "S13"}


def test_moisture_is_neither_product_nor_loss(kg):
    chips = kg["S1"]
    assert chips["H2O"] / _total(chips) == pytest.approx(0.0025, rel=1e-6)
    assert kg["S6"]["H2O"] / _total(kg["S6"]) == pytest.approx(20e-6, rel=1e-2)
    water_out = sum(kg[s]["H2O"] for s in ("S2", "S5", "S11", "S13"))
    assert water_out == pytest.approx(chips["H2O"], rel=1e-4)
    assert _total(kg["S5"]) / 8000 == pytest.approx(0.0025, abs=1e-5)


def test_reject_recycle_by_hand(kg, script):
    # 1 kg good = 96 % of the melt; a tenth of the 4 % leaves, the rest is reground
    good = _total(kg["S11"])
    assert _total(kg["S7"]) / good == pytest.approx(1 / 0.96, rel=1e-5)
    assert _total(kg["S13"]) / good == pytest.approx(0.004 / 0.96, rel=1e-4)
    assert _total(kg["S9"]) / good == pytest.approx(0.036 / 0.96, rel=1e-4)
    assert _total(kg["S2"]) == pytest.approx(0.001 * _total(kg["S1"]), rel=1e-5)
    new_pet = (1 + 0.004 / 0.96) * (1 - 20e-6) / (1 - 0.001)
    assert kg["S1"]["PET"] / good == pytest.approx(new_pet, rel=1e-5)
    assert new_pet == pytest.approx(1.0052, abs=5e-5)
    # nothing reground: the plant buys all it melts, plus the fines
    assert script.solve(purge=1.0)["new_pet"] == pytest.approx((1 - 20e-6) / 0.96 / 0.999)


def test_energy_and_water_are_the_audit_per_preform(sheet, kg, per_kg):
    duty = sum(
        float(s["state"]["design"]["duty"]["value"])
        for s in sheet["streams"]
        if s.get("kind") == "energy"
    )
    good = _total(kg["S11"])
    per_1000 = duty / good * WEIGHT * 1000
    assert per_1000 == pytest.approx(KWH / UNITS * 1000, rel=1e-4)
    assert per_1000 == pytest.approx(20.90, abs=0.005)
    assert per_kg["feed:POWER"] == pytest.approx(0.8893, abs=1e-4)
    gas_mj = MMBTU * 1055.056 / UNITS / WEIGHT
    assert gas_mj == pytest.approx(0.2788, abs=1e-4)
    assert per_kg["feed:NG"] * 55.49 == pytest.approx(gas_mj, rel=1e-4)
    litres = KILOGALLONS * 1000 * 3.785411784 / UNITS / WEIGHT
    assert per_kg["feed:MW"] == pytest.approx(litres, rel=1e-4)
    assert per_kg["emission:CO2"] == pytest.approx(per_kg["feed:NG"] * 44.009 / 16.043, rel=1e-3)


def test_weight_sensitivity_and_heat_bound(script):
    assert script.site(0.0112)["kwh"] == pytest.approx(1.866, abs=1e-3)
    assert script.site(0.0441)["kwh"] == pytest.approx(0.474, abs=1e-3)
    parts = script.heat()
    # by hand: 1.04167 kg of melt, 0.40 x 26.9 kJ/mol / 192.17 g/mol of fusion
    assert parts["melt crystals"] == pytest.approx(0.4 * 26900 / 192.17 / 0.96, rel=1e-6)
    least = sum(parts.values()) / 3600
    assert least == pytest.approx(0.1413, abs=2e-4)
    assert least < 0.2 * script.site()["kwh"]


def test_links_cutoffs_and_gaps():
    links = _load("lca/mappings.yaml")["exchanges"]
    chips = links["feed:CHIPS"]["dataset"]
    assert chips == {"path": "processes/pet-1/lca/dataset.yaml", "product": "product:PET"}
    pet1 = _load("processes/pet-1/lca/dataset.yaml", KIT)
    assert "product:PET" in {e["key"] for e in pet1["exchanges"]}
    assert links["consumable:returnable-packaging"]["use"] == "steel-wire-drawn"
    assert {links[k]["use"] for k in ("product:WASTE", "product:FINES")} == {"material-recovery"}
    study = _load("lca/lca.yaml")
    assert "ASSUMED" in next(c for c in study["cutoff"] if c["id"] == "colourant")["reason"]
    with (PROCESS / "lca" / "gaps.csv").open(encoding="utf-8") as fh:
        gaps = {row["key"] for row in csv.DictReader(fh)}
    assert {"feed:CHIPS", "feed:POWER", "consumable:returnable-packaging"} <= gaps


def test_registration_and_limits():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    main = [o for o in manifest["chemistry"]["outputs"] if o["role"] == "main-product"]
    assert [(o["chemical"], o["inventory_key"]) for o in main] == [
        ("pet-bottle-preform", "product:PREF")
    ]
    readme = " ".join((PROCESS / "README.md").read_text(encoding="utf-8").split())
    assert "blowing the bottle, filling it, distribution and end of life" in readme
    assert "Nothing here says that the preforms are fit for food contact" in readme
    entry = next(e for e in _load("coverage.yaml", KIT)["entries"] if e["id"] == "pet-preform")
    assert "rank" not in entry
    assert [c["process"] for c in entry["covered_by"]] == [NAME]
    for form in sorted((KIT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml")):
        assert f'- "{NAME}"' in form.read_text(encoding="utf-8")


def test_benchmarks(per_kg):
    data = _load("benchmarks/polymers.yaml", KIT)
    bound = [d for d in data["datasets"] if d["process"] == NAME]
    assert len(bound) == 1
    assert bound[0]["dataset"] == _load("lca/dataset.yaml")["id"]
    assert set(bound[0]["kpis"]) == {"pet-preform-specific-electricity", "pet-preform-specific-pet"}
    assert data["kpis"]["pet-preform-specific-pet"]["no_open_reference"]
    low, high = data["kpis"]["pet-preform-specific-electricity"]["references"][0]["range"]
    assert per_kg["feed:POWER"] * 1000 > high > low
    assert "ASSUMED" in bound[0]["kpis"]["pet-preform-specific-electricity"]["out_of_range_reason"]
