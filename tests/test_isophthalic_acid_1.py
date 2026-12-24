"""isophthalic-acid-1 (#733): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (50 kt/a, 4.0 kg acetic acid per kg m-xylene and 600 ppm HBr in
  the reactor feed, 4.0 mol% O2 after the absorber, 30 wt% slurry to the hydrogenation);
- the plant closes in mass, and the oxidiser in carbon, hydrogen and oxygen with its CO, CO2 and
  water; the m-xylene is above the stoichiometric need;
- the plant reproduces the sourced figures it is tuned to (CN 109251139 A), its mother liquors are
  saturated at the sourced solubilities, and the product meets the grade;
- LP steam heats nothing above its own temperature: the residue still's finisher is on hot oil; the
  air compressor's energy balance closes with both intercoolers, and every duty of a utility is in
  the LCI;
- no vapour stream is supersaturated, and the absorber and the caustic scrubber (with its cooler) close
  in energy;
- the off-gas oxygen stays below the limiting oxygen concentration DESIGN.md D-010 states;
- the specific consumptions of process.yaml and README.md and the duty table of DESIGN.md follow
  from the streams;
- the LCI links its producers, keeps m-xylene a gap, and pet-1 links the product.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "isophthalic-acid-1"

HOT_OIL = ("Q9", "Q12", "Q18")
COOLING = ("Q2", "Q3", "Q5", "Q13", "Q16", "Q17", "Q19")
# log10(p/bar) = A - B/(T + C) of the organic condensables (NIST WebBook's constants), within 2 % of
# the thermo package scripts/balance.py uses; water by the IAPWS saturation equation (_psat)
ANTOINE = {"HAC": (4.68206, 1642.54, -39.764), "MX": (4.13607, 1463.218, -57.991), "MA": (4.20364, 1164.426, -52.69)}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict[str, dict]:
    return {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {k: s["state"]["design"] for k, s in sheet.items() if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _mol(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    kmol = {k: v / comps[k]["molar_mass"] for k, v in kg.items()}
    return kmol.get(c, 0.0) / sum(kmol.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _per_kg(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S41"]["flow"]["value"]


def _atoms(state: dict, comps, element: str) -> float:
    """kmol/h of an element in a stream."""
    total = 0.0
    for c, kg in _kg(state, comps).items():
        n = sum(int(k or 1) for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", comps[c]["formula"]) if e == element)
        total += n * kg / comps[c]["molar_mass"]
    return total


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-004, D-005, D-006."""
    assert streams["S41"]["flow"]["value"] * 8000 / 1000 == pytest.approx(50_000, rel=1e-4)
    hac = _kg(streams["S6"], comps)["HAC"]
    assert hac / streams["S1"]["flow"]["value"] == pytest.approx(4.0, rel=1e-4)
    assert _w(streams["S6"], comps, "HBR") == pytest.approx(0.0006, rel=1e-3)
    assert _mol(streams["S20"], comps, "O2") == pytest.approx(0.040, abs=1e-4)
    assert _w(streams["S34"], comps, "IPA") == pytest.approx(0.300, abs=1e-4)


def test_the_plant_and_the_oxidiser_close(sheet, streams, comps):
    """Overall mass balance over the battery limit; C, H and O over R-101 with CO, CO2 and water."""
    flowsheet = _load("process/flowsheet.yaml")
    feeds, products = ({p["id"] for p in flowsheet[k]} for k in ("feeds", "products"))
    flows = {k: s for k, s in streams.items() if "flow" in s}
    into = sum(s["flow"]["value"] for k, s in flows.items() if sheet[k]["from"].split(".")[0] in feeds)
    out = sum(s["flow"]["value"] for k, s in flows.items() if sheet[k]["to"].split(".")[0] in products)
    assert into > 40_000
    assert out == pytest.approx(into, rel=2e-4)
    for element in ("C", "H", "O"):
        fed = _atoms(streams["S5"], comps, element) + _atoms(streams["S6"], comps, element)
        assert _atoms(streams["S7"], comps, element) == pytest.approx(fed, rel=2e-4), element
    assert all(_kg(streams["S7"], comps)[c] > 0 for c in ("CO", "CO2", "H2O"))


def test_tuned_to_the_sources(streams, comps):
    """D-002, D-004: CN 109251139 A's 690 kg m-xylene and 55 kg acetic acid per t; about 50 ppm
    methyl bromide in US 5 961 942 A's gas; the crude acid's 3-CBA inside US 5 132 450 A's 500 to
    10 000 ppm; the product inside Flint Hills' limits."""
    assert _per_kg(streams, "S1") == pytest.approx(0.690, abs=5e-4)
    assert _per_kg(streams, "S1") > 106.168 / 166.132
    assert _per_kg(streams, "S2") == pytest.approx(0.055, abs=5e-4)
    assert 40e-6 <= _mol(streams["S20"], comps, "MB") <= 60e-6
    assert 500e-6 <= _w(streams["S13"], comps, "CBA") <= 10_000e-6
    product = streams["S41"]
    assert _w(product, comps, "IPA") > 0.999
    assert _w(product, comps, "CBA") < 25e-6
    assert _w(product, comps, "MT") < 150e-6
    molar_yield = _w(product, comps, "IPA") / _per_kg(streams, "S1") * 106.168 / 166.132
    assert molar_yield == pytest.approx(0.926, abs=5e-4)
    assert "92.6 mol% yield" in _text("process.yaml")


def test_the_mother_liquors_are_saturated(sheet, streams, comps):
    """D-005, D-006: isophthalic acid per 100 kg of solvent, 1.336 against 1.327 interpolated from
    Feng et al. (2008), and 0.320 as the Indorama sheet's solubility in water at 100 degC."""
    def dissolved(source: str) -> float:
        (sid,) = [k for k, s in sheet.items() if s.get("from") == source]
        kg = _kg(streams[sid], comps)
        return 100 * kg["IPA"] / (kg.get("HAC", 0.0) + kg["H2O"])

    assert dissolved("CR201.ml") == pytest.approx(1.336, abs=2e-3)
    assert dissolved("CR401.ml") == pytest.approx(0.320, abs=2e-3)


def test_the_off_gas_stays_below_the_limiting_oxygen_concentration(streams, comps):
    """D-010: at least a factor two below the 9.6 vol% read for acetic acid."""
    assert "9.6 vol%" in _text("DESIGN.md")
    assert _mol(streams["S20"], comps, "O2") < 0.096 / 2


def test_specific_consumptions_as_stated(streams, comps):
    """process.yaml and README.md, per kg of product."""
    p = streams["S41"]["flow"]["value"]
    assert _per_kg(streams, "S2") == pytest.approx(0.0550, abs=5e-5)
    assert _per_kg(streams, "S4") == pytest.approx(3.90, abs=5e-3)
    assert sum(_duty(streams, q) for q in ("P1", "P2", "P3")) / p == pytest.approx(0.219, abs=5e-4)
    assert sum(_duty(streams, q) for q in HOT_OIL) / p == pytest.approx(0.444, abs=5e-4)
    assert sum(_duty(streams, q) for q in COOLING) / p == pytest.approx(1.699, abs=5e-4)
    assert _duty(streams, "Q1") / p == pytest.approx(1.70, abs=5e-3)
    assert _kg(streams["S30"], comps)["CO2"] / p == pytest.approx(0.215, abs=5e-4)
    wastewater = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}
    assert (wastewater["product:WWO"]["amount"] + wastewater["product:WWP"]["amount"]) / p == pytest.approx(2.085, abs=5e-4)
    for text in ("0.690 kg m-xylene", "55.0 g acetic acid", "3.90 kg air", "0.219 kWh", "0.444 kWh", "1.699 kWh",
                 "1.70 kWh", "215 g", "2.085 kg"):
        assert text in _text("process.yaml").replace("of fossil", "fossil"), text
        assert text in _text("README.md"), text


def test_the_reactor_heat_nets_the_plants_lp_users(streams):
    """D-009: R101's conversion duty (Q1 plus the LP users) is about 16.1 MW, 9.28 GJ/t."""
    users = sum(_duty(streams, q) for q in ("Q4", "Q6", "Q7", "Q8", "Q14"))
    gross = _duty(streams, "Q1") + users
    assert gross == pytest.approx(16_107, rel=1e-3)
    assert gross * 3.6 / streams["S41"]["flow"]["value"] == pytest.approx(9.28, abs=0.01)


def _utility(terminal: str) -> dict:
    flowsheet = _load("process/flowsheet.yaml")
    return next(t["utility"] for t in flowsheet["feeds"] + flowsheet["products"] if t["id"] == terminal)


def _temperature(streams, sid: str) -> float:
    return streams[sid]["temperature"]["value"]


def test_lp_steam_heats_nothing_above_its_own_temperature(sheet, streams):
    """D-005, D-009: a step whose product streams are hotter than the LP steam less 10 K takes hot
    oil too. The residue still's residue (453 K) is such a stream: its finisher is on hot oil (Q18),
    its LP steam evaporator (Q6) stops at 415 K, so its overhead leaves no colder than that."""
    lp = _utility("LPX")["supply_temperature"]["value"]
    assert lp == pytest.approx(424.98, abs=0.01)
    lp_steps = {sheet[q]["to"].split(".")[0] for q in ("Q4", "Q6", "Q7", "Q8", "Q14")}
    hot_steps = {sheet[q]["to"].split(".")[0] for q in HOT_OIL}
    assert all(sheet[q]["from"].startswith("HOT.") for q in HOT_OIL)
    for step in lp_steps - hot_steps:
        outlets = [k for k, s in sheet.items() if s["from"].split(".")[0] == step and "temperature" in streams[k]]
        assert outlets, step
        assert max(_temperature(streams, k) for k in outlets) <= lp - 10.0, step
    assert _temperature(streams, "S18") > lp
    assert "E202" in hot_steps
    assert _duty(streams, "Q18") > 0
    assert lp - 10.0 <= _temperature(streams, "S17") <= _temperature(streams, "S18")
    assert _utility("HOT")["return_temperature"]["value"] > _temperature(streams, "S18")


def test_the_residue_still_closes(streams, comps):
    """D-005: LP steam and hot oil together give the enthalpy rise of the purge, liquids at the
    constant heat capacities of materials.yaml, the vapour's heat of vaporisation within the
    literature's rounding (acetic acid about 22 kJ/mol, water about 38 kJ/mol at 415 K). The trace of
    HBr has no liquid heat capacity in the file and is left out."""
    def sensible(sid: str) -> float:
        kg = _kg(streams[sid], comps)
        rise = _temperature(streams, sid) - 298.15
        return sum(v / comps[c]["molar_mass"] * comps[c].get("liquid_heat_capacity", 0.0) * rise for c, v in kg.items()) / 3600

    top = {c: v / comps[c]["molar_mass"] for c, v in _kg(streams["S17"], comps).items()}
    latent = (_duty(streams, "Q6") + _duty(streams, "Q18") - sensible("S17") - sensible("S18") + sensible("S16")) * 3600
    hac = (latent - top["H2O"] * 38_500) / top["HAC"]  # kJ/kmol
    assert 20_000 < hac < 25_000


def test_the_air_compressor_closes_with_both_intercoolers(sheet, streams, comps):
    """D-009: the shaft power (expander and motor) is the air's enthalpy rise from S4 to S5 plus the
    heat of the two intercoolers, both to cooling water."""
    air = {c: v / comps[c]["molar_mass"] for c, v in _kg(streams["S4"], comps).items()}

    def enthalpy(t: float) -> float:
        return sum(n * 8.314462618 * sum(a / (i + 1) * t ** (i + 1) for i, a in enumerate(comps[c]["ideal_gas"]["cp_R"]))
                   for c, n in air.items()) / 3600

    rise = enthalpy(_temperature(streams, "S5")) - enthalpy(_temperature(streams, "S4"))
    intercoolers = [k for k, s in sheet.items() if s["from"].startswith("K101.") and s["to"].startswith("CW.")]
    assert sorted(intercoolers) == ["Q16", "Q17"]
    heat = sum(_duty(streams, q) for q in intercoolers)
    assert _duty(streams, "W1") + _duty(streams, "P1") == pytest.approx(rise + heat, abs=1.0)
    # equal pressure ratios: a stage's work goes with its suction temperature, and the second and
    # third stage both start at 313 K; the second's work is all removed in E-105
    third = enthalpy(_temperature(streams, "S5")) - enthalpy(313.15)
    assert _duty(streams, "Q17") == pytest.approx(third, abs=1.0)


def _psat(c: str, t: float) -> float:
    """kPa: vapour pressure of a condensable component."""
    if c != "H2O":
        a, b, d = ANTOINE[c]
        return 100 * 10 ** (a - b / (t + d))
    tc, pc = 647.096, 22_064.0
    if t >= tc:
        return math.inf  # above the critical temperature no pressure condenses it
    tau = 1 - t / tc
    terms = ((-7.85951783, 1), (1.84408259, 1.5), (-11.7866497, 3), (22.6807411, 3.5), (-15.9618719, 4), (1.80122502, 7.5))
    return pc * math.exp(tc / t * sum(k * tau**e for k, e in terms))


def _dew_point_sum(state: dict, comps) -> float:
    """Raoult: partial over vapour pressure, summed over the condensables; above 1 supersaturated."""
    t, p = state["temperature"]["value"], state["pressure"]["value"]
    return sum(_mol(state, comps, c) * p / _psat(c, t) for c in ("H2O", *ANTOINE))


def test_no_vapour_stream_is_supersaturated(streams, comps):
    """D-005, D-007: no stream declared a vapour holds more water, acetic acid, m-xylene and methyl
    acetate than it can at its temperature and pressure. The off-gas after the trim condensers (S8)
    and after the absorber (S20) are at saturation, not below it: they leave wet surfaces."""
    assert _psat("H2O", 373.124) == pytest.approx(101.325, rel=1e-3)
    assert _psat("HAC", 391.05) == pytest.approx(101.325, rel=1e-2)
    vapours = [k for k, v in streams.items() if v.get("phase", {}).get("value") == "vapor"]
    assert {"S8", "S14", "S17", "S20", "S25", "S26", "S27", "S30", "S37", "S42"} <= set(vapours)
    sums = {k: _dew_point_sum(streams[k], comps) for k in vapours}
    assert {k: v for k, v in sums.items() if v > 1.005} == {}
    for sid in ("S8", "S20"):
        assert sums[sid] > 0.98, sid
    # the liquid the trim condensers' gas is in equilibrium with is the condensate drawn, S9
    wet = {c: _mol(streams["S8"], comps, c) * streams["S8"]["pressure"]["value"] / _psat(c, 313.15) for c in ("H2O", "HAC")}
    ratio = _mol(streams["S9"], comps, "H2O") / _mol(streams["S9"], comps, "HAC")
    assert wet["H2O"] / wet["HAC"] == pytest.approx(ratio, rel=0.03)


def _ideal_gas(state: dict, comps, t: float) -> float:
    """kW: ideal-gas enthalpy (without formation) of a stream's gases at t."""
    kmol = {c: v / comps[c]["molar_mass"] for c, v in _kg(state, comps).items()}
    return sum(n * 8.314462618 * sum(a / (i + 1) * t ** (i + 1) for i, a in enumerate(comps[c]["ideal_gas"]["cp_R"]))
               for c, n in kmol.items() if "ideal_gas" in comps[c]) / 3600


def test_the_absorber_is_adiabatic(sheet, streams, comps):
    """D-005: S20's temperature closes A-101's energy balance: the gas cools by what the scrub water
    takes up and what evaporates, less the acetic acid absorbed. Heats of vaporisation at 312 K about
    43.3 (water) and 23 kJ/mol (acetic acid as thermo gives it)."""
    assert not [k for k, s in sheet.items() if s.get("kind") == "energy" and "A101" in (s["from"] + s["to"])]
    n = {k: {c: v / comps[c]["molar_mass"] for c, v in _kg(streams[k], comps).items()} for k in ("S8", "S19", "S20", "S22")}
    cooled = _ideal_gas(streams["S20"], comps, 313.15) - _ideal_gas(streams["S20"], comps, _temperature(streams, "S20"))
    heated = n["S19"]["H2O"] * comps["H2O"]["liquid_heat_capacity"] * (_temperature(streams, "S22") - 303.15) / 3600
    evaporated = (n["S20"]["H2O"] - n["S8"]["H2O"]) * 43_300 / 3600
    absorbed = (n["S8"]["HAC"] - n["S20"]["HAC"]) * 23_000 / 3600
    assert cooled + absorbed == pytest.approx(heated + evaporated, abs=1.0)


def test_the_caustic_scrubber_closes_with_its_cooler(sheet, streams, comps):
    """D-007: R103 takes the expanded gas from 385 to 323 K; that heat goes to cooling water (Q19), with
    a few kW for the neutralisation and the water condensed. It is not an adiabatic step."""
    assert (sheet["Q19"]["from"], sheet["Q19"]["to"]) == ("R103.cw", "CW.e106")
    gas = _ideal_gas(streams["S27"], comps, _temperature(streams, "S27")) - _ideal_gas(streams["S27"], comps, _temperature(streams, "S29"))
    assert gas > 300
    assert _duty(streams, "Q19") == pytest.approx(gas, abs=5.0)
    neutralised = _kg(streams["S31"], comps)["NABR"] / comps["NABR"]["molar_mass"] * 141_600 / 3600
    assert 0 < neutralised < 2
    assert "R103" not in _load("process/simulation.yaml")["specs"]
    tags = {e["TagName"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    assert "E-106" in tags


def test_the_lci_counts_every_utility_duty(sheet, streams):
    """D-009, D-011: the dataset's hot oil, cooling water, power and exported steam are the sums of
    the flowsheet's energy streams at those terminals."""
    exchanges = {e["key"]: e["amount"] for e in _load("lca/dataset.yaml")["exchanges"]}
    energy = [k for k, v in streams.items() if "duty" in v]
    for key, side, terminal in (("feed:HOT", "from", "HOT"), ("feed:POWER", "from", "POWER"),
                                ("product:CW", "to", "CW"), ("product:LPX", "to", "LPX")):
        ids = [k for k in energy if sheet[k][side].split(".")[0] == terminal]
        assert exchanges[key] == pytest.approx(sum(_duty(streams, k) for k in ids), rel=1e-6), key
        if terminal in ("HOT", "CW"):
            assert set(ids) == set(HOT_OIL if terminal == "HOT" else COOLING)


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-009's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QPW]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_links_its_producers():
    """D-011: acetic acid, HBr, hydrogen and caustic linked; m-xylene a gap, not a guess; the
    exported steam allocated by exergy (ADR 0056)."""
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:HAC"]["dataset"]["path"] == "processes/acetic-acid-1/lca/dataset.yaml"
    assert ex["feed:HBRA"]["dataset"]["path"] == "processes/hydrogen-bromide-1/lca/dataset.yaml"
    assert ex["feed:H2"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    assert ex["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert ex["feed:MX"]["atlas"] is False
    assert _load("lca/lca.yaml")["allocation"]["method"] == "exergy"
    products = [e["key"] for e in _load("lca/dataset.yaml")["exchanges"] if e.get("type") == "product"]
    assert products == ["product:PIA", "product:LPX"]


def test_the_consumer_links_this_product():
    """pet-1's comonomer links this dataset kg for kg."""
    pet = yaml.safe_load((KIT / "processes" / "pet-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert pet["exchanges"]["feed:IPA"]["dataset"] == {
        "path": "processes/isophthalic-acid-1/lca/dataset.yaml", "product": "product:PIA"}


def test_requires_core_1_17_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert "Needs cheme-as-code 1.17" in _text("README.md")
