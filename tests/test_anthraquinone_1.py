"""anthraquinone-1 (#1465): the folder's stated numbers against its own flowsheet and inventory.

Fast and without core: elements close over the battery limit, the charge ratios are the sourced ones,
the consumptions agree with the step yields and stay above stoichiometry, and the LCI links and gaps
are what README.md and DESIGN.md state.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "anthraquinone-1"
FEEDS = ("S1", "S2", "S5", "S8", "S11", "S12", "S17", "S22", "S24", "S26", "S29", "S30", "S33", "S40", "S41", "S42")
OUTS = ("S9", "S19", "S28", "S36", "S38", "S39", "S43")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def components() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def kmol(components) -> dict[str, dict[str, float]]:
    """kmol/h of every component in every material stream."""
    out = {}
    for s in _load("process/flowsheet.yaml")["streams"]:
        state = s["state"]["design"]
        if "composition" not in state:
            continue
        x, flow = state["composition"], state["flow"]["value"]
        mw = {k: components[k]["molar_mass"] for k in x["values"]}
        if x["basis"] == "mass_fraction":
            out[s["id"]] = {k: flow * v / mw[k] for k, v in x["values"].items()}
        else:
            mean = sum(v * mw[k] for k, v in x["values"].items())
            out[s["id"]] = {k: flow * v / mean for k, v in x["values"].items()}
    return out


@pytest.fixture(scope="module")
def per_kg() -> dict[str, float]:
    amounts = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]}
    return {k: v / amounts["product:AQ"] for k, v in amounts.items()}


@pytest.mark.parametrize("element", ["C", "H", "O", "N", "Al", "Cl", "S", "Na"])
def test_elements_close_over_the_battery_limit(kmol, components, element):
    def total(streams) -> float:
        n = 0.0
        for sid in streams:
            for k, v in kmol[sid].items():
                counts = re.findall(r"([A-Z][a-z]?)(\d*)", components[k]["formula"])
                n += v * sum(int(d or 1) for e, d in counts if e == element)
        return n

    assert total(FEEDS) > 0
    assert total(OUTS) == pytest.approx(total(FEEDS), rel=1e-4)


def test_charge_ratios_are_the_sourced_ones(kmol):
    pa = kmol["S2"]["PA"]
    assert kmol["S5"]["ALCL3"] / pa == pytest.approx(2.15, rel=1e-4)
    assert (kmol["S1"]["BZ"] + kmol["S3"]["BZ"]) / pa == pytest.approx(3.5, rel=1e-3)
    assert kmol["S22"]["H2SO4"] / pa == pytest.approx(0.80, rel=1e-3)
    assert (kmol["S11"]["H2SO4"] + kmol["S22"]["H2SO4"]) / pa == pytest.approx(1.51, rel=1e-3)


def test_consumption_agrees_with_the_step_yields(kmol, per_kg):
    pa, aq = kmol["S2"]["PA"], kmol["S36"]["AQ"]
    # acylation, F-101 recovery, ring closure, F-102 and F-103 recoveries
    assert aq / pa == pytest.approx(0.9635 * 0.995 * 0.975 * 0.9975**2, rel=1e-4)
    assert aq / pa == pytest.approx(0.93, abs=5e-4)
    assert per_kg["feed:PAN"] > 0.711
    assert per_kg["feed:BENZ"] > 0.375
    assert kmol["S9"]["HCL"] / pa == pytest.approx(0.9635, rel=1e-4)


def test_inventory_per_kg_is_what_the_readme_states(per_kg):
    stated = {"feed:PAN": 0.764, "feed:BENZ": 0.445, "feed:ALCL": 1.478, "feed:ACID": 0.775, "product:HCLAQ": 0.604, "feed:POWER": 0.114,
              "feed:N2": 0.038, "product:VENT": 0.057, "product:BZW": 0.028}
    for key, value in stated.items():
        assert per_kg[key] == pytest.approx(value, abs=6e-4), key
    for key, value in {"feed:MPS": 1.48, "product:ALIQ": 9.34, "product:SPACID": 5.35}.items():
        assert per_kg[key] == pytest.approx(value, abs=6e-3), key
    readme = _text("README.md")
    for text in ("0.764 / 0.445 kg", "| 1.478 kg |", "| 0.775 kg |", "1.48 / 0.114 kWh", "| 0.604 kg |", "| 9.34 kg |", "| 5.35 kg |"):
        assert text in readme


def test_recipe_gives_the_flowsheet_rate():
    recipe = _load("process/recipe.yaml")
    flow = {s["id"]: s["state"]["design"].get("flow") for s in _load("process/flowsheet.yaml")["streams"]}
    assert recipe["batch_size"]["value"] / flow["S36"]["value"] == pytest.approx(8.236, abs=2e-3)
    assert flow["S36"]["value"] * recipe["hours_per_year"]["value"] == pytest.approx(2.5e6, rel=1e-4)
    nitrogen = sum(flow[s]["value"] for s in ("S40", "S41", "S42"))
    assert nitrogen * recipe["batch_size"]["value"] / flow["S36"]["value"] == pytest.approx(100, rel=1e-3)


def test_vents_carry_no_more_benzene_than_their_gas_can(kmol, components):
    """Each vent leaves saturated at its own temperature, never above it (D-007)."""
    a, b, c = (components["BZ"]["vapour_pressure"][k] for k in "abc")
    state = {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}
    for sid in ("S6", "S10", "S14"):
        t, p = state[sid]["temperature"]["value"], state[sid]["pressure"]["value"]
        y = kmol[sid]["BZ"] / sum(kmol[sid].values())
        assert y == pytest.approx(100 * 10 ** (a - b / (t + c)) / p, rel=1e-3), sid
    assert kmol["S39"]["N2"] == pytest.approx(sum(kmol[s]["N2"] for s in ("S40", "S41", "S42")), rel=1e-4)
    assert kmol["S6"]["BZ"] == pytest.approx(kmol["S10"]["BZ"] + kmol["S43"]["BZ"], rel=1e-4)


def test_thermal_treatment_levels_fit_the_carbon(kmol, components):
    links = _load("lca/mappings.yaml")["exchanges"]
    for sid, key in (("S39", "product:VENT"), ("S43", "product:BZW")):
        mass = sum(v * components[k]["molar_mass"] for k, v in kmol[sid].items())
        carbon = 100 * 6 * 12.011 * kmol[sid]["BZ"] / mass
        assert int(links[key]["use"].rsplit("-c", 1)[1]) == pytest.approx(carbon, abs=7.5), key


def test_ring_closure_and_drowning_keep_the_heat_of_dilution(kmol):
    """What steam brings and reaction and dilution release leaves in X-201 or in its slurry (D-008).

    The heat of dilution is D-008's stated correlation, from 98.5 wt% acid (n 0.083) to the drowned
    slurry (n 44.86), in one step and not in scripts/balance.py's two.
    """
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in _load("process/flowsheet.yaml")["streams"] if s.get("kind") == "energy"}
    acid = kmol["S22"]["H2SO4"]
    assert kmol["S22"]["H2O"] / acid == pytest.approx(0.083, abs=1e-3)
    assert kmol["S25"]["H2O"] / kmol["S25"]["H2SO4"] == pytest.approx(45, abs=0.5)
    dilution = acid * 78.41 * (44.86 / (44.86 + 1.807) - 0.083 / (0.083 + 1.807)) * 1000 / 3600
    reaction = kmol["S23"]["AQ"] * 9.78 * 1000 / 3600
    s23 = {"AQ": 1.25 * 208.216, "OBB": 1.25 * 226.231, "H2SO4": 1.88 * 98.072, "H2O": 1.88 * 18.015}
    slurry = 5 * (sum(kmol["S23"][k] * cp for k, cp in s23.items()) + kmol["S24"]["H2O"] * 18.015 * 4.19) / 3600
    assert 0.9 * duty["Q10"] + reaction + dilution == pytest.approx(duty["Q11"] + slurry, abs=0.1)


def test_heat_of_dilution_correlation_meets_its_inputs_and_limits():
    """D-008's stated correlation against the heats of mixing from the JANAF formation enthalpies
    (298.15 K, liquid), and its extrapolation against the CODATA limits of complete dilution."""
    def q(n: float) -> float:
        return 78.41 * n / (n + 1.807)

    acid, water = -813.989, -285.83
    for n, solution in ((1, -1127.621), (2, -1427.100), (3, -1720.402), (4, -2011.199), (6.5, -2733.261)):
        assert q(n) == pytest.approx(acid + n * water - solution, rel=7e-3), n
    bisulfate, sulfate = acid + 886.9, acid + 909.34
    for n in (45, 70):  # the drowned slurry, the hydrolysis
        assert bisulfate < q(n) < bisulfate + 0.25 * (sulfate - bisulfate), n
    spec = importlib.util.spec_from_file_location("anthraquinone_1_balance", PROCESS / "scripts" / "balance.py")
    balance = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(balance)
    assert (balance.Q_MIX, balance.B_MIX) == (pytest.approx(78.41, abs=0.01), pytest.approx(1.807, abs=1e-3))
    assert balance.dilution(0, 45) == pytest.approx(q(45), rel=1e-3)


def test_links_and_the_acidic_liquors_stay_gaps(per_kg):
    links = _load("lca/mappings.yaml")["exchanges"]
    producers = {"feed:PAN": "phthalic-anhydride-1", "feed:BENZ": "btx-1", "feed:ALCL": "aluminium-chloride-anhydrous-1", "feed:ACID": "sulfuric-acid-1", "feed:N2": "asu-1"}
    for key, process in producers.items():
        assert links[key]["dataset"]["path"] == f"processes/{process}/lca/dataset.yaml"
    for key in ("product:ALIQ", "product:SPACID"):
        assert key in per_kg
        assert key not in links
    assert "product:HCLAQ" not in links  # no credit for the by-product acid


def test_entry_is_public_and_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
