"""ortho-phenylphenol-1 (#1502): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes in
process.yaml, README.md, DESIGN.md and lca/ are checked against them:

- the two reactions balance (2 C6H10O -> C12H18O + H2O, C12H18O -> C12H10O + 4 H2) and every
  reaction of process/reactions.yaml closes on the atoms and on the formation enthalpies of
  process/materials.yaml;
- the whole plant closes on mass and on C, H and O to better than 0.1 %;
- the cyclohexanone use is above the stoichiometric 1.1532 kg/kg and equals the quoted figure,
  and the net hydrogen is reported against the stoichiometric 0.0474 kg/kg;
- the product is 99.9 wt% and leaves above the melting point of 2-phenylphenol until the flaker;
- the dimer is pumped from the vacuum column C-202 to the vaporiser, and the vaporised dimer S13
  and the reactor feed S15 are entirely vapour at their stated temperature and pressure;
- the flash drum V-301, its condenser and the crude line stay above the ideal-solution freezing
  point of the 90 mol% 2-phenylphenol crude, so the separator runs on a liquid;
- the melt crystalliser carries its crystallisation cooling and its remelting heat as two duties
  on two utilities, each at least the heat of fusion of the drawn product, never netted;
- every component separator closes per component;
- each vacuum column's reboiler and condenser close its energy balance on the enthalpies of the
  streams the flowsheet connects to it, the feed at its own temperature;
- the vacuum columns' bottoms stay below the HP steam's saturation temperature, and the
  dehydration loop carries both its duties (the take-off's steam and E-102's cooling water);
- no column sends a smaller share of a component overhead than of a less volatile one, and in
  C-402 dibenzofuran -- the more volatile of the two at that column's temperatures, although it
  boils higher at 1 atm -- goes overhead at least as completely as the product;
- the coverage entry, the benchmarks, docs/coverage.md and REFERENCE.md name the entry, the
  cyclohexanone is linked to cyclohexanone-1, the hydrogen grade is in the registry and the
  process is public with CC-BY-4.0.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ortho-phenylphenol-1"

# atoms per molecule, read from the formula of each component
ATOMS = re.compile(r"([A-Z][a-z]?)(\d*)")


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _atoms(formula: str) -> dict[str, int]:
    return {el: int(n or 1) for el, n in ATOMS.findall(formula) if el}


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in _kmol(state, comps).items()}


def test_the_two_main_reactions_are_the_ones_the_issue_asks_for(comps):
    rxns = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    assert rxns["CON"]["stoichiometry"] == {"CHN": -2.0, "DIM": 1.0, "H2O": 1.0}
    assert rxns["DHY"]["stoichiometry"] == {"DIM": -1.0, "OPP": 1.0, "H2": 4.0}
    assert comps["CHN"]["formula"] == "C6H10O"
    assert comps["DIM"]["formula"] == "C12H18O"
    assert comps["OPP"]["formula"] == "C12H10O"


def test_every_reaction_balances_on_atoms_and_enthalpy(comps):
    hf = {c: v["ideal_gas"]["dHf_298"] for c, v in comps.items()}
    for r in _load("process/reactions.yaml")["reactions"]:
        balance: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(comps[c]["formula"]).items():
                balance[el] = balance.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in balance.values()), (r["id"], balance)
        dh = sum(nu * hf[c] for c, nu in r["stoichiometry"].items())
        assert r["heat_of_reaction"]["value"] == pytest.approx(dh, abs=100), r["id"]


def test_the_plant_closes_on_mass_and_elements(sheet, streams, comps):
    terminals = {t["id"]: t for t in sheet["feeds"] + sheet["products"]}
    inlet, outlet = [], []
    for s in sheet["streams"]:
        if s.get("kind") == "energy" or "state" not in s:
            continue
        source = str(s["from"]).split(".")[0]
        sink = str(s["to"]).split(".")[0]
        if source in terminals and terminals[source] in sheet["feeds"]:
            inlet.append(s["id"])
        if sink in terminals and terminals[sink] in sheet["products"]:
            outlet.append(s["id"])
    assert inlet and outlet
    m_in = sum(streams[s]["flow"]["value"] for s in inlet)
    m_out = sum(streams[s]["flow"]["value"] for s in outlet)
    assert m_out == pytest.approx(m_in, rel=1e-3)

    def elements(ids):
        out: dict[str, float] = {}
        for sid in ids:
            for c, n in _kmol(streams[sid], comps).items():
                for el, k in _atoms(comps[c]["formula"]).items():
                    out[el] = out.get(el, 0.0) + n * k
        return out

    ein, eout = elements(inlet), elements(outlet)
    for el in ("C", "H", "O"):
        assert eout[el] == pytest.approx(ein[el], rel=1e-3), el


def test_cyclohexanone_use_and_net_hydrogen(streams, comps):
    prod = streams["S32"]["flow"]["value"]
    chn_per_kg = streams["S1"]["flow"]["value"] / prod
    stoichiometric = 2 * comps["CHN"]["molar_mass"] / comps["OPP"]["molar_mass"]
    assert stoichiometric == pytest.approx(1.1532, abs=1e-4)
    assert chn_per_kg > stoichiometric
    assert chn_per_kg == pytest.approx(1.4235, abs=2e-3)       # process.yaml, README.md

    h2_stoichiometric = 4 * comps["H2"]["molar_mass"] / comps["OPP"]["molar_mass"]
    assert h2_stoichiometric == pytest.approx(0.0474, abs=1e-4)
    net = _kg(streams["S23"], comps)["H2"] / prod
    assert net == pytest.approx(0.0291, abs=5e-4)              # README.md
    made = _kg(streams["S21"], comps)["H2"] / prod
    assert h2_stoichiometric < made                            # the by-products release more
    assert net < made                                          # the rest fires H-301


def test_the_dehydration_loop_has_both_of_its_duties(streams, comps):
    """The vapour that leaves R-101 costs steam in the take-off and cooling water in E-102."""
    q = {k: v["duty"]["value"] for k, v in streams.items() if "duty" in v}
    # E-102 rejects the latent heat the take-off put in, plus the sensible heat of the
    # overhead cooling from the reactor's 453 K to the decanter's 313 K
    assert q["Q18"] > q["Q17"] > 0
    assert q["Q18"] - q["Q17"] == pytest.approx(32.2, abs=2.0)
    # the take-off is a much larger duty than the condensation's own heat of reaction
    assert q["Q17"] > 5 * q["Q2"]
    # the condensate is the vapour, and the vapour is carried by water
    vapour = _kmol(streams["S34"], comps)
    assert vapour["H2O"] / sum(vapour.values()) == pytest.approx(0.692, abs=0.01)
    assert _kmol(streams["S36"], comps) == pytest.approx(vapour, rel=1e-6)
    # the junction M-102 brings the organic phase back at a lower temperature
    assert streams["S8"]["temperature"]["value"] < streams["S35"]["temperature"]["value"]


def _vapour_fraction(n: dict[str, float], t: float, p: float, comps) -> float:
    """Vapour fraction of an isothermal Raoult flash (Rachford-Rice) at t K and p kPa(a).

    The model of scripts/balance.py without its thermo package: the vapour pressures are
    chemicals' Ambrose-Walton correlation on the critical constants of process/materials.yaml,
    the method thermo itself takes for the dimer.
    """
    from chemicals.vapor_pressure import Ambrose_Walton
    tot = sum(n.values())
    z, k = {}, {}
    for c, v in n.items():
        if v <= 0:
            continue
        crit = comps[c]["critical"]
        z[c] = v / tot
        k[c] = (1.0e9 if t >= crit["Tc"] else
                Ambrose_Walton(t, crit["Tc"], crit["Pc"] * 1000.0, crit["omega"]) / 1000.0) / p
    if sum(z[c] * k[c] for c in z) <= 1.0:
        return 0.0                                             # below the bubble point
    if sum(z[c] / k[c] for c in z) <= 1.0:
        return 1.0                                             # above the dew point
    lo, hi = 0.0, 1.0
    for _ in range(100):
        v = 0.5 * (lo + hi)
        if sum(z[c] * (k[c] - 1.0) / (1.0 + v * (k[c] - 1.0)) for c in z) > 0:
            lo = v
        else:
            hi = v
    return 0.5 * (lo + hi)


def test_the_vapour_fraction_model_refuses_the_former_conditions(streams, comps):
    """At the conditions the entry formerly had, S13 was liquid and S15 three quarters vapour."""
    s13, s15 = _kmol(streams["S13"], comps), _kmol(streams["S15"], comps)
    assert _vapour_fraction(s13, 513.15, 150.0, comps) == 0.0
    assert _vapour_fraction(s15, 505.19, 140.0, comps) == pytest.approx(0.766, abs=0.02)


@pytest.mark.parametrize("sid", ["S13", "S15"])
def test_the_dimer_is_all_vapour_on_its_way_to_the_reactor(sid, streams, comps):
    """scripts/balance.py takes S13 and S15 as gases, so both must be above their dew point."""
    state = streams[sid]
    n = _kmol(state, comps)
    t, p = state["temperature"]["value"], state["pressure"]["value"]
    assert _vapour_fraction(n, t, p, comps) == 1.0
    assert _vapour_fraction(n, t - 10.0, p, comps) == 1.0      # with a margin of superheat


def test_the_dimer_is_pumped_from_the_vacuum_column_to_the_vaporiser(sheet, streams, comps):
    """C-202 runs at 2.5 kPa(a), the reactor loop at 140 to 160: P-301 lifts the liquid (D-006)."""
    by_id = {s["id"]: s for s in sheet["streams"]}
    assert by_id["S11"]["to"].startswith("P301.") and by_id["S38"]["from"].startswith("P301.")
    assert by_id["S38"]["to"].startswith("E301.")
    p = {k: streams[k]["pressure"]["value"] for k in ("S11", "S38", "S13", "S15", "S16")}
    assert p["S11"] < p["S13"] < p["S38"]
    assert p["S13"] > p["S15"] > p["S16"]                      # downhill from the pump on
    # the pump handles a liquid, and its power is on the electricity terminal
    s38 = streams["S38"]
    assert _vapour_fraction(_kmol(s38, comps), s38["temperature"]["value"], p["S38"], comps) == 0.0
    assert by_id["P4"]["from"].startswith("POWER.") and by_id["P4"]["to"].startswith("P301.")
    assert streams["P4"]["duty"]["value"] > 0
    tags = {e["TagName"] for e in _load("equipment/equipment-list.yaml")["equipment"]}
    assert "P-301" in tags


def test_the_vaporiser_and_the_reactor_share_the_heater_s_duty(streams):
    """Superheating the feed moves duty from the tubes to the coil; their sum stays."""
    q = {k: v["duty"]["value"] for k, v in streams.items() if "duty" in v}
    assert q["Q7"] == pytest.approx(132.1, abs=1.0)
    assert q["Q8"] == pytest.approx(334.1, abs=1.0)
    assert q["Q7"] + q["Q8"] == pytest.approx(466.1, abs=1.0)


def test_the_flash_and_the_crude_line_stay_above_the_crude_s_freezing_point(streams, comps):
    """V-301 drops out a crude that is nearly all 2-phenylphenol: it must not freeze there.

    The ideal-solution freezing point of the crude (ln x = -dHfus/R (1/T - 1/Tm) on the heat of
    fusion of the chemicals package, 20.7 kJ/mol) is about 327 K, so every stream from the
    effluent condenser E-302 to the feed of C-401 is held above it with a margin (D-006, O-11).
    """
    hfus_opp = 20_700.0       # J/mol, chemicals 1.5.2 (lca/lca.yaml quotes the same value)
    r = 8.314462618
    crude = _kmol(streams["S19"], comps)
    x = crude["OPP"] / sum(crude.values())
    assert x == pytest.approx(0.907, abs=0.02)                 # DESIGN.md D-006, about 90 mol%
    melting = {c["id"]: c.get("melting_point")
               for c in _load("process/materials.yaml")["components"]}
    freezing = 1.0 / (1.0 / melting["OPP"] - r * math.log(x) / hfus_opp)
    assert freezing == pytest.approx(326.9, abs=1.5)
    # E-302 outlet, the drum and both of its products, and the gas loop behind them
    for sid in ("S17", "S18", "S19", "S20", "S21", "S22", "S23"):
        assert streams[sid]["temperature"]["value"] > freezing + 15.0, sid
    assert streams["S19"]["temperature"]["value"] == pytest.approx(353.15, abs=0.5)
    # and the crude still arrives liquid at the first column
    assert streams["S19"]["temperature"]["value"] > melting["OPP"]


def test_the_crystalliser_counts_its_cooling_and_its_remelt_separately(streams, comps):
    """X-401 freezes the product and melts it again: two duties on two utilities (D-007, O-10)."""
    sheet = _load("process/flowsheet.yaml")
    energy = {s["id"]: s for s in sheet["streams"] if s.get("kind") == "energy"}
    # Q14 goes to the cooling-water terminal, Q19 comes from the HP steam terminal
    assert energy["Q14"]["from"].startswith("X401") and energy["Q14"]["to"].startswith("CW.")
    assert energy["Q19"]["from"].startswith("HPS.") and energy["Q19"]["to"].startswith("X401")
    q = {k: v["duty"]["value"] for k, v in streams.items() if "duty" in v}
    assert q["Q14"] > 0 and q["Q19"] > 0

    # the heat of fusion of the drawn product, which the cooling side must take out and the
    # remelt must put back
    from chemicals.phase_change import Hfus
    cas = {"OPP": "90-43-7", "DBF": "132-64-9", "CHP": "119-42-6"}
    melt = _kmol(streams["S30"], comps)
    fusion = sum(melt[c] * (Hfus(CASRN=cas[c]) or 0.0) for c in melt if c in cas) / 3600.0
    assert fusion == pytest.approx(21.1, abs=2.0)              # kW, about 21 kW
    # the remelt is that heat of fusion plus the sensible heat from 318 K to 343 K
    assert q["Q19"] > fusion
    assert q["Q19"] == pytest.approx(27.9, abs=1.5)
    # the cooling side carries it too, on top of cooling the feed: the two are not netted
    assert q["Q14"] > fusion
    assert q["Q14"] == pytest.approx(66.1, abs=2.0)
    assert q["Q14"] - q["Q19"] == pytest.approx(38.3, abs=2.0)  # what a netted duty would be
    # the flaker takes the same heat of fusion out again
    assert q["Q15"] > fusion
    # no heat recovery is claimed: the cooling side leaves below the melting point
    melting = {c["id"]: c.get("melting_point")
               for c in _load("process/materials.yaml")["components"]}
    assert streams["S31"]["temperature"]["value"] < melting["OPP"]
    assert streams["S30"]["temperature"]["value"] > melting["OPP"]


def test_the_product_grade_and_that_it_stays_molten_until_the_flaker(streams, comps):
    prod = _kg(streams["S32"], comps)
    total = sum(prod.values())
    assert total == pytest.approx(625.0, abs=1.0)              # 5 kt/a in 8000 h
    assert prod["OPP"] / total == pytest.approx(0.999, abs=5e-4)
    melting = {c["id"]: c.get("melting_point") for c in _load("process/materials.yaml")["components"]}
    assert melting["OPP"] == pytest.approx(331.15, abs=0.5)
    # C-402 distillate -> crystalliser melt -> flaker feed: all above the melting point
    for sid in ("S28", "S30"):
        assert streams[sid]["temperature"]["value"] > melting["OPP"]


def test_separators_close_per_component(streams, comps):
    for step, inlet, outlets in (
        ("D102", ["S6"], ["S34", "S35"]),
        ("V102", ["S36"], ["S7", "S37"]),
        ("M102", ["S35", "S37"], ["S8"]),
        ("C201", ["S8"], ["S9", "S10"]),
        ("C202", ["S10"], ["S11", "S12"]),
        ("V301", ["S17"], ["S18", "S19"]),
        ("C401", ["S19"], ["S26", "S27"]),
        ("C402", ["S27"], ["S28", "S29"]),
        ("X401", ["S28"], ["S30", "S31"]),
    ):
        fin: dict[str, float] = {}
        for s in inlet:
            for c, m in _kg(streams[s], comps).items():
                fin[c] = fin.get(c, 0.0) + m
        fout: dict[str, float] = {}
        for s in outlets:
            for c, m in _kg(streams[s], comps).items():
                fout[c] = fout.get(c, 0.0) + m
        for c in fin:
            assert fout.get(c, 0.0) == pytest.approx(fin[c], abs=0.05), (step, c)


COLUMNS = {  # feed, distillate, bottoms, reboiler, condenser, (the duties on bubble-point feeds)
    "C201": ("S8", "S9", "S10", "Q3", "Q4", (97.4345, 65.297)),
    "C202": ("S10", "S11", "S12", "Q5", "Q6", (92.4596, 94.8826)),
    "C401": ("S19", "S26", "S27", "Q10", "Q11", (24.3045, 12.019)),
    "C402": ("S27", "S28", "S29", "Q12", "Q13", (234.7594, 237.5933)),
}


def _liquid_kw(state: dict, comps) -> float:
    """Enthalpy flow of a liquid stream at its stated temperature, kW (ideal gas at 298.15 K = 0).

    The ideal-gas heat capacities of process/materials.yaml less a heat of vaporisation from
    chemicals' Morgan-Kobayashi correlation, so without scripts/balance.py and its thermo package.
    """
    from chemicals.phase_change import MK
    r, t0, t = 8.314462618, 298.15, state["temperature"]["value"]
    total = 0.0
    for c, n in _kmol(state, comps).items():
        if n <= 0:
            continue
        cp, crit = comps[c]["ideal_gas"]["cp_R"], comps[c]["critical"]
        sensible = r * sum(a / (i + 1) * (t ** (i + 1) - t0 ** (i + 1)) for i, a in enumerate(cp))
        total += n * (sensible - MK(t, crit["Tc"], crit["omega"]))
    return total / 3600.0


@pytest.mark.parametrize("name", COLUMNS)
def test_each_column_closes_on_the_enthalpy_its_feed_stream_brings(name, sheet, streams, comps):
    """No heater or cooler stands on a column feed, so the reboiler pays for a cold one (D-009)."""
    feed, top, bottom, reb, cond, former = COLUMNS[name]
    by_id = {s["id"]: s for s in sheet["streams"]}
    assert by_id[feed]["to"] == f"{name}.feed"
    assert by_id[top]["from"] == f"{name}.top" and by_id[bottom]["from"] == f"{name}.bot"
    assert by_id[reb]["to"] == f"{name}.reb" and by_id[cond]["from"] == f"{name}.cond"
    needed = (_liquid_kw(streams[top], comps) + _liquid_kw(streams[bottom], comps)
              - _liquid_kw(streams[feed], comps))
    q_reb, q_cond = streams[reb]["duty"]["value"], streams[cond]["duty"]["value"]
    assert q_reb - q_cond == pytest.approx(needed, abs=2.0)
    # the duties the entry had with every feed set to its bubble point do not close
    assert abs(former[0] - former[1] - needed) > 5.0


def _psat_kpa(c: str, t: float, comps) -> float:
    """Vapour pressure, kPa, from the boiling point and critical constants of materials.yaml.

    Clausius-Clapeyron from the normal boiling point with chemicals' Morgan-Kobayashi heat of
    vaporisation there: neither scripts/balance.py's thermo correlations nor the critical-constant
    Ambrose-Walton of the flash above, so the volatility order it gives is an independent check.
    """
    from chemicals.phase_change import MK
    crit = comps[c]["critical"]
    tb = comps[c]["normal_boiling_point"]
    h = MK(tb, crit["Tc"], crit["omega"])
    return 101.325 * math.exp(-h / 8.314462618 * (1.0 / t - 1.0 / tb))


@pytest.mark.parametrize("name", COLUMNS)
def test_no_column_split_reverses_the_volatility_order(name, sheet, streams, comps):
    """A component more volatile than another everywhere in a column cannot leave less overhead."""
    feed, top, bottom, _, _, _ = COLUMNS[name]
    t_top, t_bot = streams[top]["temperature"]["value"], streams[bottom]["temperature"]["value"]
    f, d, b = (_kmol(streams[s], comps) for s in (feed, top, bottom))
    share = {c: d.get(c, 0.0) / (d.get(c, 0.0) + b.get(c, 0.0)) for c in f if f[c] > 0}
    for light in share:
        for heavy in share:
            alpha = min(_psat_kpa(light, t, comps) / _psat_kpa(heavy, t, comps)
                        for t in (t_top, 0.5 * (t_top + t_bot), t_bot))
            if alpha > 1.0:
                assert share[light] >= share[heavy] - 1e-4, (name, light, heavy, alpha)


def test_dibenzofuran_leaves_c402_with_the_product(streams, comps):
    """It boils 4 K higher at 1 atm but is the more volatile of the two in the column (D-007)."""
    assert comps["DBF"]["normal_boiling_point"] > comps["OPP"]["normal_boiling_point"]
    t_top = streams["S28"]["temperature"]["value"]
    t_bot = streams["S29"]["temperature"]["value"]
    for t in (t_top, t_bot):
        assert _psat_kpa("DBF", t, comps) > _psat_kpa("OPP", t, comps)
    feed, top = _kmol(streams["S27"], comps), _kmol(streams["S28"], comps)
    assert top["DBF"] / feed["DBF"] >= top["OPP"] / feed["OPP"]
    assert top["DBF"] / feed["DBF"] == pytest.approx(0.9995, abs=5e-4)
    # so the crystalliser, not the column, is what takes the dibenzofuran out
    melt = _kmol(streams["S30"], comps)
    assert melt["DBF"] / top["DBF"] < 0.05


def test_the_hp_steam_can_reach_every_reboiler(streams):
    saturation = 523.5          # 4000 kPa(a), design-basis.yaml
    for bottoms in ("S10", "S12", "S27", "S29"):
        assert streams[bottoms]["temperature"]["value"] < saturation - 20.0, bottoms


def test_quoted_utilities_follow_from_the_duties(streams):
    q = {k: v["duty"]["value"] for k, v in streams.items() if "duty" in v}
    prod = streams["S32"]["flow"]["value"]
    steam = (q["Q1"] + q["Q17"] + q["Q3"] + q["Q5"] + q["Q10"] + q["Q12"] + q["Q19"]) / prod
    assert steam == pytest.approx(0.987, abs=2e-3)             # process.yaml, README.md
    power = (q["P1"] + q["P2"] + q["P3"] + q["P4"]) / prod
    assert power == pytest.approx(0.0034, abs=5e-5)
    cooling = sum(q[k] for k in ("Q2", "Q18", "Q4", "Q6", "Q9", "Q11",
                                 "Q13", "Q14", "Q15")) / prod
    assert cooling == pytest.approx(1.361, abs=2e-3)


def test_registry_coverage_benchmarks_and_docs_name_the_entry():
    chemicals = {c["slug"]: c for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert chemicals["2-phenylphenol"]["cas"] == "90-43-7"
    grades = {g["slug"] for g in chemicals["hydrogen"]["grades"]}
    assert "phenylphenol-dehydrogenation-gas" in grades

    coverage = _load("coverage.yaml", KIT)["entries"]
    entry = next(e for e in coverage if e["id"] == "2-phenylphenol")
    assert entry["family"] == "oxygenates"
    assert [c["process"] for c in entry["covered_by"]] == ["ortho-phenylphenol-1"]
    assert "rank" not in entry  # a new entry is not ranked yet (ADR 0073)

    bench = _load("benchmarks/oxygenates.yaml", KIT)
    kpis = next(d for d in bench["datasets"] if d["process"] == "ortho-phenylphenol-1")["kpis"]
    assert len(kpis) >= 2
    for name in kpis:
        assert "no_open_reference" in bench["kpis"][name] or "references" in bench["kpis"][name]

    assert "ortho-phenylphenol-1" in (KIT / "docs" / "coverage.md").read_text(encoding="utf-8")
    assert "[`ortho-phenylphenol-1`](processes/ortho-phenylphenol-1/)" in \
        (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_links_allocation_and_publication():
    own = _load("lca/mappings.yaml")["exchanges"]
    assert own["feed:CHNF"]["dataset"] == {"path": "processes/cyclohexanone-1/lca/dataset.yaml",
                                           "product": "product:PROD"}
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "energy"
    assert lca["allocation"]["coproducts"] == ["PROD", "H2P"]
    shared = _load("lci/mappings.yaml", KIT)["allocation"]["ortho-phenylphenol-1"]
    assert shared["method"] == "energy" and shared["rule"] == "physical-energy"
    note = (PROCESS / "lca" / "README.md").read_text(encoding="utf-8")
    assert "<!-- allocation-note: begin -->" in note

    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["families"] == ["oxygenates"]
