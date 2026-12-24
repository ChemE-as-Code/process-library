"""dmapa-1 (#1439): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the other duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
process.yaml and lca/ are checked against them:

- the streams repeat the rates of US 9,079,823 B2's examples and the reactor feeds meet the two
  design specifications;
- the feeds are at or above the stoichiometric minimum, and the plant closes its mass and its C, H
  and N balances with every loss in a named stream;
- the reaction heats follow from the formation enthalpies, and both reactors have a duty;
- the gas leaving C-101's partial condenser is saturated and its reflux is the liquid in equilibrium
  with it; the crude vapour S19 is all vapour at its temperature and pressure (vapour pressures of
  process/materials.yaml); the duties Q3, Q2 and Q7 follow from both;
- the hydrogen vent leaves V-201 and its condenser E-202 in equilibrium with their liquids, and the
  boiling liquids, C-301's side draw among them, do not exceed their pressure;
- the refluxes of C-101 and C-301 are above the Underwood minimum of a binary estimate;
- the LCI links the feeds to their library producers and states the catalyst as a gap;
- the process is public with CC-BY-4.0, concept and unreviewed.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "dmapa-1"
MW = {"DMA": 45.085, "AN": 53.064, "DMAPN": 98.149, "H2": 2.016, "DMAPA": 102.181, "BIS": 187.331,
      "NH3": 17.031, "NPA": 59.112, "H2O": 18.015, "NAOH": 39.997}
ATOMS = {"DMA": {"C": 2, "H": 7, "N": 1}, "AN": {"C": 3, "H": 3, "N": 1},
         "DMAPN": {"C": 5, "H": 10, "N": 2}, "H2": {"H": 2}, "DMAPA": {"C": 5, "H": 14, "N": 2},
         "BIS": {"C": 10, "H": 25, "N": 3}, "NH3": {"N": 1, "H": 3}, "NPA": {"C": 3, "H": 9, "N": 1},
         "H2O": {"H": 2, "O": 1}, "NAOH": {"H": 1, "O": 1, "Na": 1}}
FEEDS = ("S1", "S2", "S12", "S13", "S14", "S21")
OUTS = ("S17", "S23", "S24", "S26", "S27")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict:
    return {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}


def _kg(streams: dict, sid: str) -> float:
    return streams[sid]["state"]["design"]["flow"]["value"]


def _duty(streams: dict, sid: str) -> float:
    return streams[sid]["state"]["design"]["duty"]["value"]


def _kmol(streams: dict, sid: str) -> dict[str, float]:
    comp = streams[sid]["state"]["design"]["composition"]
    x, flow = comp["values"], _kg(streams, sid)
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * MW[c] for c in x)
        return {c: total * x[c] for c in x}
    return {c: flow * x[c] / MW[c] for c in x}


def _wt(streams: dict, sid: str, comp: str) -> float:
    return 100 * _kmol(streams, sid).get(comp, 0.0) * MW[comp] / _kg(streams, sid)


@pytest.mark.parametrize("sid, patent, rel", [
    ("S2", 578, 0.005), ("S3", 1397, 0.005), ("S10", 1258, 0.005),
    ("S20", 7.8, 0.07), ("S24", 56, 0.02), ("S26", 1300, 0.005), ("S27", 6, 0.03)])
def test_streams_repeat_the_patent_examples(streams: dict, sid: str, patent: float, rel: float) -> None:
    assert _kg(streams, sid) == pytest.approx(patent, rel=rel)


def test_crude_repeats_the_patent_example(streams: dict) -> None:
    """Example 2's crude is the let-down liquid with the vent condensate."""
    assert _kg(streams, "S18") + _kg(streams, "S29") == pytest.approx(1362, rel=0.005)


def test_design_specifications_and_purity(streams: dict) -> None:
    feed = _kmol(streams, "S4")
    assert feed["DMA"] / feed["AN"] == pytest.approx(1.199, rel=1e-4)
    assert _kmol(streams, "S14")["H2"] / _kmol(streams, "S15")["DMAPN"] == pytest.approx(2.06, rel=1e-4)
    assert _wt(streams, "S26", "DMAPA") >= 99.8
    assert _wt(streams, "S10", "DMAPN") >= 99.6
    assert _wt(streams, "S10", "AN") < 0.06


def test_feeds_against_the_stoichiometric_minimum(streams: dict) -> None:
    product = _kg(streams, "S26")
    for sid, minimum, stated in (("S1", MW["AN"] / MW["DMAPA"], 0.522), ("S2", MW["DMA"] / MW["DMAPA"], 0.445),
                                 ("S14", 2 * MW["H2"] / MW["DMAPA"], 0.0409)):
        use = _kg(streams, sid) / product
        assert minimum <= use <= 1.05 * minimum, sid
        assert use == pytest.approx(stated, rel=2e-3), sid


def test_plant_mass_and_element_balance(streams: dict) -> None:
    assert sum(_kg(streams, s) for s in FEEDS) == pytest.approx(sum(_kg(streams, s) for s in OUTS), rel=1e-5)
    for element in ("C", "H", "N"):
        inflow = sum(v * ATOMS[c].get(element, 0) for s in FEEDS for c, v in _kmol(streams, s).items())
        outflow = sum(v * ATOMS[c].get(element, 0) for s in OUTS for c, v in _kmol(streams, s).items())
        assert inflow == pytest.approx(outflow, rel=1e-5), element


def test_reactions_and_heats(streams: dict) -> None:
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    for r in reactions.values():
        for element in ("C", "H", "N"):
            assert sum(n * ATOMS[c].get(element, 0) for c, n in r["stoichiometry"].items()) == 0, r["id"]
        assert r["sources"] and r["heat_of_reaction"]["value"] < 0
    # liquid formation enthalpies, kJ/mol (reactions.yaml, header)
    assert reactions["ADD"]["heat_of_reaction"]["value"] == pytest.approx(1000 * (43.6 - 147.1 + 41.1))
    assert reactions["HYD"]["heat_of_reaction"]["value"] == pytest.approx(1000 * (-77.05 - 43.6))
    assert _duty(streams, "Q1") == pytest.approx(167, abs=1)
    assert _duty(streams, "Q5") == pytest.approx(407, abs=1)


def test_addition_pressure_provenance(streams: dict) -> None:
    """US 9,126,901 B2 gives 5 bar; the 50 kPa above it at R-101's inlet are our allowance (D-004)."""
    inlet, outlet = (streams[s]["state"]["design"]["pressure"] for s in ("S4", "S5"))
    assert (inlet["value"], outlet["value"]) == (550, 500)
    assert inlet["provenance"] == outlet["provenance"] == "assumed"
    drop = _load("process/simulation.yaml")["specs"]["R101"]["pressure_drop"]
    assert drop["provenance"] == "assumed"
    assert drop["value"] == inlet["value"] - outlet["value"]


def _binary_minimum_reflux(z: float, xd: float, alpha: float, q: float) -> float:
    """Minimum reflux of a binary at a pinch on the equilibrium line at the feed."""
    lo, hi = 0.0, 1.0
    for _ in range(100):  # the feed line against y = alpha x / (1 + (alpha - 1) x)
        x = (lo + hi) / 2
        y = alpha * x / (1 + (alpha - 1) * x)
        lo, hi = (lo, x) if q * x + (1 - q) * y > z else (x, hi)
    return (xd - y) / (y - x)


def _condensate(streams: dict, sid: str, psat_kpa: dict[str, float]) -> dict[str, float]:
    """Raoult: mole fractions x = y P / psat of the liquid in equilibrium with a stream's vapour, with
    the fits of materials.yaml and the pressures given here; their sum is 1 at the dew point."""
    state = streams[sid]["state"]["design"]
    t, p = state["temperature"]["value"], state["pressure"]["value"]
    fits = {c["id"]: c["vapour_pressure"] for c in _load("process/materials.yaml")["components"]
            if "vapour_pressure" in c}
    psat = psat_kpa | {c: 100 * 10 ** (f["a"] - f["b"] / (t + f["c"])) for c, f in fits.items()}
    vapour = {c: n for c, n in _kmol(streams, sid).items() if n > 0}
    return {c: n / sum(vapour.values()) * p / psat[c] for c, n in vapour.items()}


def test_partial_condenser_of_c101(streams: dict) -> None:
    state = streams["S6"]["state"]["design"]
    assert state["temperature"]["value"] == 313.15
    liquid = _condensate(streams, "S6", {"DMA": 339.6, "AN": 27.2})  # thermo 0.6.1 at 313.15 K
    assert sum(liquid.values()) == pytest.approx(1.0, abs=0.01)  # saturated gas
    assert liquid["DMAPN"] == pytest.approx(0.847, abs=0.005)  # the gas itself holds 0.012
    # latent heat alone of 0.5 mol of condensate per mol of gas (heats of D-008), then its cooling
    reflux = 0.5 * sum(_kmol(streams, "S6").values()) / sum(liquid.values())
    latent = reflux * (liquid["DMAPN"] * 48100 + liquid["DMA"] * 25280 + liquid["AN"] * 33250) / 3600
    assert latent == pytest.approx(15.9, abs=0.3)
    assert latent < _duty(streams, "Q3") < 1.6 * latent
    assert _duty(streams, "Q3") == pytest.approx(23.3, abs=0.2)
    assert _duty(streams, "Q2") == pytest.approx(156.6, abs=0.5)


def test_crude_vapour_is_at_its_dew_point(streams: dict) -> None:
    for sid in ("S19", "S20"):  # vapour and liquid leave the evaporator together
        assert streams[sid]["state"]["design"]["temperature"]["value"] == 403.0
    assert streams["S19"]["state"]["design"]["phase"]["value"] == "vapor"
    # thermo 0.6.1 at 403 K; ammonia and the light amines hardly count
    liquid = _condensate(streams, "S19", PSAT_KPA[403.0])
    assert sum(liquid.values()) == pytest.approx(1.0, abs=0.005)
    assert _duty(streams, "Q7") == pytest.approx(210.2, abs=0.3)


# thermo 0.6.1, kPa, at V-201's, E-202's, E-301's and the side draw's temperatures
PSAT_KPA = {351.58: {"H2O": 44.48, "DMA": 979.7, "NH3": 4001.9, "NPA": 276.7},
            288.15: {"H2O": 1.706, "DMA": 140.7, "NH3": 728.2, "NPA": 26.82},
            403.0: {"H2O": 269.1, "NH3": 10859.0, "DMA": 2868.0, "NPA": 976.0},
            405.12: {"H2O": 286.6}}


def _fractions(streams: dict, sid: str) -> dict[str, float]:
    """Mole fractions without the caustic soda, which the model leaves out."""
    flows = {c: n for c, n in _kmol(streams, sid).items() if n > 0 and c != "NAOH"}
    return {c: n / sum(flows.values()) for c, n in flows.items()}


def _psat(streams: dict, sid: str) -> dict[str, float]:
    t = streams[sid]["state"]["design"]["temperature"]["value"]
    fits = {c["id"]: c["vapour_pressure"] for c in _load("process/materials.yaml")["components"]
            if "vapour_pressure" in c}
    return PSAT_KPA[t] | {c: 100 * 10 ** (f["a"] - f["b"] / (t + f["c"])) for c, f in fits.items()}


@pytest.mark.parametrize("gas, liquid", [("S28", "S18"), ("S17", "S29")])
def test_hydrogen_vent_is_in_equilibrium_with_its_liquid(streams: dict, gas: str, liquid: str) -> None:
    """V-201 and E-202 (D-006): y P = x psat for every component but hydrogen, so neither gas can
    carry less amine than the liquid it leaves."""
    a, b = (streams[s]["state"]["design"] for s in (gas, liquid))
    assert a["temperature"]["value"] == b["temperature"]["value"]
    assert (a["phase"]["value"], b["phase"]["value"]) == ("vapor", "liquid")
    y, x, psat = _fractions(streams, gas), _fractions(streams, liquid), _psat(streams, gas)
    assert set(x) == set(y) - {"H2"}
    for c in x:
        assert y[c] * a["pressure"]["value"] == pytest.approx(x[c] * psat[c], rel=0.01), c


def test_vent_condenser_recovers_the_amine(streams: dict) -> None:
    lost, offered = (_kmol(streams, s)["DMAPA"] * MW["DMAPA"] for s in ("S17", "S28"))
    assert offered == pytest.approx(7.0, abs=0.1)  # kg/h, 0.5 % of the product without E-202
    assert lost == pytest.approx(0.17, abs=0.02)
    assert _kg(streams, "S28") == pytest.approx(_kg(streams, "S17") + _kg(streams, "S29"), rel=1e-4)
    assert _duty(streams, "Q11") == pytest.approx(2.0, abs=0.1)


@pytest.mark.parametrize("sid", ["S18", "S20", "S25", "S29"])
def test_boiling_liquids_are_feasible(streams: dict, sid: str) -> None:
    """The bubble pressure of a liquid does not exceed its pressure (0.3 % for rounding)."""
    psat = _psat(streams, sid)
    bubble = sum(x * psat[c] for c, x in _fractions(streams, sid).items())
    pressure = streams[sid]["state"]["design"]["pressure"]["value"]
    assert bubble <= 1.003 * pressure
    if sid in ("S20", "S25"):  # drawn boiling, C-301's side draw (D-007) and the evaporator bottoms
        assert bubble == pytest.approx(pressure, rel=0.003)


def test_reflux_above_the_minimum(streams: dict) -> None:
    script = (PROCESS / "scripts/balance.py").read_text(encoding="utf-8")
    design = {c: float(re.search(rf"^REFLUX_{c} = ([0-9.]+)", script, re.M)[1]) for c in ("C101", "C301")}
    feed, top = _kmol(streams, "S19"), _kmol(streams, "S24")
    minimum = _binary_minimum_reflux(feed["H2O"] / (feed["H2O"] + feed["DMAPA"]),
                                     top["H2O"] / (top["H2O"] + top["DMAPA"]), 2.974, -0.0063)
    # volatility and q at S19's dew point at the column's 97 kPa(a), 401.6 K (scripts/balance.py)
    assert minimum == pytest.approx(6.94, abs=0.03)
    assert design["C301"] > 1.2 * minimum
    feed, top = _kmol(streams, "S5"), _kmol(streams, "S6")
    # DMA over the aminonitrile: 88 at the bottoms temperature of 419 K, the lowest in the column
    # (vapour pressures: DMA from thermo, DMAPN as in the balance script)
    assert design["C101"] > 3 * _binary_minimum_reflux(
        feed["DMA"] / (feed["DMA"] + feed["DMAPN"]), top["DMA"] / (top["DMA"] + top["DMAPN"]), 87.8, 1.0)


def test_stated_utilities(streams: dict) -> None:
    product = _kg(streams, "S26")
    total = lambda *ids: sum(_duty(streams, i) for i in ids) / product
    assert total("Q2", "Q8") == pytest.approx(0.270, abs=0.001)
    assert total("Q7") == pytest.approx(0.161, abs=0.001)
    assert total("Q1", "Q3", "Q4", "Q5", "Q9", "Q10") == pytest.approx(0.924, abs=0.001)
    assert total("Q6", "Q11") == pytest.approx(0.0178, abs=0.0005)
    assert total("P1", "P2", "P3", "P4") == pytest.approx(0.0213, abs=0.0002)


def test_lci_links_and_catalyst_gap() -> None:
    links = _load("lca/mappings.yaml")["exchanges"]
    for key, process in (("feed:ANF", "acrylonitrile-1"), ("feed:DMAF", "methylamines-1"),
                         ("feed:H2F", "hydrogen-1"), ("feed:NAOH50", "chlor-alkali-1")):
        dataset = links[key]["dataset"]
        assert dataset["path"] == f"processes/{process}/lca/dataset.yaml"
        produced = yaml.safe_load((KIT / dataset["path"]).read_text(encoding="utf-8"))
        assert dataset["product"] in {e["key"] for e in produced["exchanges"]}
    exclusions = {e["id"]: e["reason"] for e in _load("lca/lca.yaml")["emission_exclusions"]}
    assert exclusions["raney-nickel-make-up"].startswith("GAP")


def test_public_concept_and_core_pin() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.17"
