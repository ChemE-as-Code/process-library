"""isophorone-diamine-1 (#1440): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md and process.yaml are checked against them:

- the reactions balance their elements, and the plant's elements close over its boundary;
- the two yields and the feed ratios are the patents' (US 5 254 711 A, US 8 884 063 B2);
- every feed is above its stoichiometric minimum, and the recycles and the purge are there;
- the specific consumptions and the energy totals per kg are the stated ones;
- ammonia above its critical temperature follows Henry's law, and the bottoms of C-201 and C-202
  hold what scripts/balance.py calculates; C-203's reflux and its minimum are both molar;
- C-203's overhead condenses only partly at 313 K and 11 kPa(a), and V-204 holds that equilibrium;
- C-101 runs above its minimum reflux;
- the vacuum columns' bottoms boil at their stated pressure, below the steam temperature;
- the residual cyanide of the waste water is counted, not zero;
- the feeds link to the library's producers, and both catalysts stay gaps.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "isophorone-diamine-1"
ATOMS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999, "Na": 22.990, "P": 30.974}
FEEDS = ("S1", "S3", "S4", "S6", "S14", "S21", "S22", "S36")
OUTLETS = ("S8", "S12", "S50", "S51", "S54", "S55", "S56")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def balance():
    spec = importlib.util.spec_from_file_location("isophorone_diamine_1_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _flow(streams: dict, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    comp = streams[sid]["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mole_fraction":
        mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
        total = sum(mass.values())
        x = {k: v / total for k, v in mass.items()}
    return {k: _flow(streams, sid) * v for k, v in x.items()}


def _kmol(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    return {k: v / materials[k]["molar_mass"] for k, v in _kg(streams, materials, sid).items()}


def _duty(streams: dict, *sids: str) -> float:
    return sum(float(streams[s]["duty"]["value"]) for s in sids)


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def test_reactions_balance_their_elements(materials):
    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in _atoms(materials[comp]["formula"]).items():
                total[el] = total.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), r["id"]


def test_molar_masses_follow_the_formulas(materials):
    for c in materials.values():
        mw = sum(ATOMS[el] * n for el, n in _atoms(c["formula"]).items())
        assert c["molar_mass"] == pytest.approx(mw, abs=0.02), c["id"]


def test_mass_and_elements_close_over_the_plant(streams, materials):
    def elements(sids) -> dict[str, float]:
        out: dict[str, float] = {}
        for sid in sids:
            for comp, n in _kmol(streams, materials, sid).items():
                for el, k in _atoms(materials[comp]["formula"]).items():
                    out[el] = out.get(el, 0.0) + n * k
        return out

    assert sum(_flow(streams, s) for s in FEEDS) == pytest.approx(sum(_flow(streams, s) for s in OUTLETS), rel=1e-4)
    fed, left = elements(FEEDS), elements(OUTLETS)
    for el in ("C", "H", "N", "O"):
        assert left[el] == pytest.approx(fed[el], rel=1e-3), el


def test_stage_1_follows_us5254711(streams, materials):
    fresh = _kmol(streams, materials, "S1")["IPH"]
    feed = _kmol(streams, materials, "S2")  # fresh and recycled isophorone
    hcn = _kmol(streams, materials, "S3")["HCN"]
    assert fresh < feed["IPH"]
    assert feed["IPH"] / hcn == pytest.approx(2.0, rel=2e-3)
    formed = _kmol(streams, materials, "S5")["IPN"] - feed["IPN"]
    assert formed / hcn == pytest.approx(0.965, rel=2e-3)
    effluent = _kg(streams, materials, "S5")
    assert 0 < effluent["HCN"] / sum(effluent.values()) * 1e6 < 50


def test_stage_2_follows_us8884063(streams, materials):
    ipn = _kmol(streams, materials, "S13")["IPN"]
    assert _kmol(streams, materials, "S17")["NH3"] / ipn == pytest.approx(30.5, rel=2e-3)
    assert _kmol(streams, materials, "S23")["H2"] / ipn == pytest.approx(17.7, rel=2e-3)
    assert _kmol(streams, materials, "S25")["IPDA"] / ipn == pytest.approx(0.980, rel=2e-3)


def test_recycles_and_purge_are_explicit(streams, materials):
    assert _kg(streams, materials, "S15")["NH3"] > 20 * _kg(streams, materials, "S14")["NH3"]
    assert _kg(streams, materials, "S32")["H2"] > 4 * _kg(streams, materials, "S36")["H2"]
    assert _kg(streams, materials, "S30")["N2"] > 0
    nitrogen = _kmol(streams, materials, "S36")["N2"]
    left = _kmol(streams, materials, "S30")["N2"] + _kmol(streams, materials, "S44")["N2"]
    assert left == pytest.approx(nitrogen, rel=5e-3)


def test_product_purity(streams, materials):
    kg = _kg(streams, materials, "S54")
    total = sum(kg.values())
    assert kg["IPDA"] / total == pytest.approx(0.9985, abs=1e-4)
    assert kg["IPAN"] / total * 1e6 < 500  # US 12 829 525 B2's limit on the aminonitrile


def test_feeds_per_kg_are_above_the_stoichiometric_minimum(streams, materials):
    product = _flow(streams, "S54")
    m = {k: v["molar_mass"] for k, v in materials.items()}
    minimum = {"IPH": 1, "HCN": 1, "NH3": 1, "H2": 3}
    stated = {"IPH": ("S1", 0.841), "HCN": ("S3", 0.1690), "NH3": ("S14", 0.108), "H2": ("S36", 0.0376)}
    for comp, (sid, value) in stated.items():
        use = _kg(streams, materials, sid)[comp] / product
        assert use > minimum[comp] * m[comp] / m["IPDA"], comp
        assert use == pytest.approx(value, rel=5e-3), comp


def test_energy_per_kg(streams):
    product = _flow(streams, "S54")
    steam = _duty(streams, "Q2", "Q4", "Q6", "Q13", "Q16", "Q18", "Q20")
    assert steam / product == pytest.approx(1.68, abs=0.005)
    assert _duty(streams, "Q18", "Q20") / product == pytest.approx(0.477, abs=0.005)
    power = _duty(streams, *(s for s in streams if re.fullmatch(r"P\d+", s)))
    assert power / product == pytest.approx(0.161, abs=0.001)


def test_ammonia_has_no_saturation_pressure_above_its_critical_temperature(balance):
    assert balance.psat_nh3(313.15) == pytest.approx(1554.5, rel=1e-6)
    for temperature in (405.56, 453.15):
        with pytest.raises(ValueError, match="no saturation pressure"):
            balance.psat_nh3(temperature)


def test_henrys_constant_of_ammonia(balance):
    # water at 298.15 K: Sander (2023), 0.59 mol/(m3 Pa), over 55 345 mol/m3 of water
    assert balance.henry_nh3(1.0, 298.15, 3.17) == pytest.approx(55345 / 0.59 / 1000, rel=0.2)
    water, diamine = (balance.henry_nh3(x, 453.15, 1002.8) for x in (1.0, 0.0))
    assert water == pytest.approx(6610, rel=0.01)
    assert diamine == pytest.approx(10090, rel=0.01)


@pytest.mark.parametrize("sid, stated", [("S45", 6.97), ("S48", 0.81)])
def test_bottoms_hold_the_dissolved_ammonia(balance, streams, materials, sid, stated):
    flows = _kmol(streams, materials, sid)
    state = streams[sid]
    t, p = float(state["temperature"]["value"]), float(state["pressure"]["value"])
    assert t > balance.TC[2]
    held, henry = balance.ammonia_held(flows, t, p, balance.P_SAT_WATER_453)
    assert held == pytest.approx(stated, abs=0.01)
    assert flows["NH3"] == pytest.approx(held, rel=0.03)
    # the result closes the pressure: water by Raoult's law, ammonia by Henry's law
    total = sum(n for c, n in flows.items() if c != "NH3") + held
    assert (flows["H2O"] * balance.P_SAT_WATER_453 + held * henry) / total == pytest.approx(p, rel=1e-6)


def test_c203_reflux_is_compared_in_moles(balance, streams, materials):
    feed, overhead, organic = (_kmol(streams, materials, s) for s in ("S48", "S49", "S50"))
    mass = balance.REFLUX_FEED_C203 * _flow(streams, "S48")
    molar = balance.molar_reflux(mass, organic, overhead, materials)
    boil = {c: materials[c]["normal_boiling_point"] for c in ("TMCA", "IPDA")}
    alpha = balance.math.exp(balance.HVAP["IPDA"] / balance.R * (1 / boil["TMCA"] - 1 / boil["IPDA"]))
    minimum = balance.rmin(feed, overhead, "TMCA", "IPDA", alpha)
    assert molar == pytest.approx(1.17, abs=0.01)
    assert minimum == pytest.approx(0.33, abs=0.01)
    assert mass / _flow(streams, "S49") == pytest.approx(9.04, abs=0.02)  # the mass ratio: another basis


def test_c203_overhead_condenses_only_partly(balance, streams, materials):
    overhead = {c: n for c, n in _kmol(streams, materials, "S49").items() if n > 0}
    t, p = (float(streams["S49"][k]["value"]) for k in ("temperature", "pressure"))
    assert (t, p) == (313.15, 11)
    assert streams["S49"]["phase"]["value"] == "two-phase"
    vapour, bubble = balance.condense(overhead, materials, t, p)
    assert bubble == pytest.approx(15.8, abs=0.1) and bubble > p
    # the flowsheet's vapour is the calculated one, and its partial pressures add up to the 11 kPa
    s57 = _kmol(streams, materials, "S57")
    for c, n in vapour.items():
        assert s57[c] == pytest.approx(n, abs=0.002), c
    k = balance.overhead_pressures(materials, t)
    liquid = _kmol(streams, materials, "S59")
    phase = {a: sum(n for c, n in liquid.items() if c in k and k[c][0] == a) for a in ("aq", "org")}
    assert sum(liquid[c] / phase[k[c][0]] * k[c][1] for c in overhead) == pytest.approx(p, rel=2e-3)
    assert s57["H2O"] / sum(s57.values()) * p == pytest.approx(liquid["H2O"] / phase["aq"] * k["H2O"][1], rel=5e-3)
    assert s57["NH3"] / overhead["NH3"] == pytest.approx(0.62, abs=0.01)
    # without ammonia and the other gases the water alone would condense
    assert balance.condense({"H2O": 1.0}, materials, t, p) == ({"H2O": 0.0}, pytest.approx(7.385))


def test_c203_vapour_is_absorbed_at_the_decanters_pressure(balance, streams, materials):
    overhead = {c: n for c, n in _kmol(streams, materials, "S49").items() if n > 0}
    assert float(streams["S58"]["pressure"]["value"]) == balance.P_K206
    vapour, _ = balance.condense(overhead, materials, 313.15, balance.P_K206)
    assert sum(vapour.values()) == 0.0
    out = {s: _kg(streams, materials, s) for s in ("S50", "S51")}
    for c, kg in _kg(streams, materials, "S49").items():
        assert out["S50"].get(c, 0.0) + out["S51"].get(c, 0.0) == pytest.approx(kg, abs=1e-2), c


def test_c101_reflux_is_above_its_minimum(balance, streams, materials):
    feed, top = _kmol(streams, materials, "S7"), _kmol(streams, materials, "S8")
    t = float(streams["S7"]["temperature"]["value"])
    alpha = balance.psat_table(balance.WATER_PSAT, t) / balance.psat_isophorone(t)
    minimum = balance.rmin(feed, top, "H2O", "IPH", alpha)
    assert minimum == pytest.approx(1.89, abs=0.01)
    assert balance.R_C101 >= balance.REFLUX_MARGIN * minimum
    assert minimum > 1.0  # the first version's reflux could not make the split


@pytest.mark.parametrize("sid", ["S9", "S11", "S12", "S52"])
def test_vacuum_bottoms_boil_at_their_pressure_below_the_steam(balance, streams, materials, sid):
    flows = {c: n for c, n in _kmol(streams, materials, sid).items() if n > 0}
    t, p = (float(streams[sid][k]["value"]) for k in ("temperature", "pressure"))
    assert balance.bubble_pressure(flows, materials, t) == pytest.approx(p, rel=2e-3)
    assert balance.STEAM_T - t >= balance.STEAM_APPROACH


def test_steam_temperature_is_the_design_basis_level(balance):
    # saturated steam at 2000 kPa(a): 485.5 K, the only heating utility of the reboilers
    supply = [u for u in _load("process/flowsheet.yaml")["feeds"] if u["id"] == "HPS"]
    assert supply and "2000 kPa(a)" in supply[0]["title"]
    assert balance.STEAM_T == 485.5


def test_c103_residue(balance, streams, materials):
    residue = {c: n for c, n in _kmol(streams, materials, "S12").items() if n > 0}
    fed = _kmol(streams, materials, "S11")["IPN"]
    assert residue["IPN"] / fed == pytest.approx(0.0046, abs=1e-5)
    assert float(streams["S12"]["pressure"]["value"]) == 0.8
    assert float(streams["S12"]["temperature"]["value"]) < 473.15  # the sump of US 7 652 165 B2
    # the first version: 0.2 % of the nitrile left, 463.15 K and 3 kPa(a), which cannot boil
    first = {**residue, "IPN": 0.002 * fed}
    assert balance.bubble_pressure(first, materials, 463.15) == pytest.approx(0.40, abs=0.01)
    assert balance.boiling_point(first, materials, 3.0) == pytest.approx(529, abs=1)
    assert balance.boiling_point(first, materials, 3.0) > balance.STEAM_T
    # the nitrile condenses above its melting point at the column's top pressure
    assert balance.psat(materials["IPN"], balance.T_TOP["C103"]) == pytest.approx(0.5, abs=0.005)
    assert balance.T_TOP["C103"] > materials["IPN"]["melting_point"]


def test_residual_cyanide_is_counted(streams, materials):
    water = _kg(streams, materials, "S51")
    assert water["HCN"] / sum(water.values()) * 1e6 == pytest.approx(303, abs=5)


def test_lci_links_the_library_producers_and_leaves_the_catalysts_as_gaps():
    exchanges = _load("lca/mappings.yaml")["exchanges"]
    linked = {k: v["dataset"]["path"].split("/")[1] for k, v in exchanges.items() if "dataset" in v}
    assert linked["feed:IPPF"] == "isophorone-1"
    assert linked["feed:HCNF"] == "hydrogen-cyanide-1"
    assert linked["feed:NH3F"] == "ammonia-1"
    assert linked["feed:H2F"] == "hydrogen-1"
    assert not {"consumable:cobalt-catalyst", "consumable:titania-catalyst"} & set(exchanges)


def test_claims_stay_honest():
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
