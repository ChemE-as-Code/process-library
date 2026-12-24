"""What core cannot calculate in the isophthalic acid plant (DESIGN.md D-005 to D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
five design specifications, the three recycles (tears S15, S21, S47), the conversion steps and the
component separators. It also writes R101's duty (Q1, the LP steam exported: core's
conversion-step duty less the plant's own LP users, which this script gives). This script reads
the propagated streams and gives what core has no model for:

- the temperature of the reactor's liquid feed S6 (adiabatic mixing);
- the air compressor K-101 and its discharge S5, the expander X-101 (S26 to S27, whose flow and
  composition core does not pass through a turbine step), the motor power P1, and the heat its two
  intercoolers give to cooling water (Q16, Q17);
- the temperature S20 of the gas leaving the adiabatic absorber A-101;
- the cooler E-106 of the caustic scrubber R103 (Q19), with the heat of neutralisation;
- the off-gas preheat E-103 (Q8, Q9) to the temperature S25 at which the adiabatic catalytic
  oxidiser leaves at 673 K (S26);
- the trim condensers (Q2), the crude acid crystallisers' flash (Q3), the crude acid dryer (Q7),
  the residue still (Q6 on LP steam as far as LP steam can boil the liquor, Q18 on hot oil for the
  rest, the overhead's temperature S17), the dehydration column's condenser and reboiler (Q5, Q4:
  a heteroazeotropic distillation with n-propyl acetate);
- the purification: the treated mother liquor heating the fresh water (E-402, Q15, S43, S44), the
  slurry temperature S34, the flash cascade of three crystallisers preheating the slurry (E-401,
  Q11, S45) with the rest to cooling water (Q13), the final heater E-403 (Q12) and the product
  dryer (Q14). The heat of solution of isophthalic acid in water is counted here: about a
  third of the slurry is acid, and all of it dissolves on the way to the reactor;
- the pumps and an allowance for the other drives (P2, P3).

It also checks the two cake recoveries of the flowsheet against the solubilities they stand for
(D-005, D-006), the off-gas's water and acetic acid against what the gas can hold as vapour at the
trim condensers and the absorber (D-005), and prints the off-gas's oxygen against the limiting oxygen
concentration (D-010).

Enthalpy basis, as core's conversion-step duty (core ADR 0059): liquids and solids from 298.15 K
at materials.yaml's constant liquid_heat_capacity (the aromatic acids' solid heat capacity),
gases at their ideal-gas cp polynomial, a condensable in a vapour stream with its heat of
vaporization (thermo 0.6.1) at the stream's temperature.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618
CAS = {"MX": "108-38-3", "HAC": "64-19-7", "H2O": "7732-18-5", "MA": "79-20-9", "NPA": "109-60-4"}
CONDENSABLE = ("MX", "HAC", "H2O", "MA")

# design choices (DESIGN.md D-005 to D-009), ASSUMED unless a source is named
AIR_STAGES = 3  # K-101 intercooled stages
AIR_INTERCOOL_K = 313.15  # intercooler outlet
AIR_ETA = 0.80  # isentropic efficiency per stage
EXP_ETA = 0.82  # expander isentropic efficiency
CTO_OUT_K = 673.15  # US 5 961 942 A: the oxidiser's outlet about 400 degC or higher
LP_PREHEAT_K = 413.15  # what the reactor's LP steam (425 K) can heat the off-gas to
LP_APPROACH_K = 10.0  # the residue still's liquor on LP steam stays this far below its saturation
C301_P_KPA = 101.325  # the dehydration column's top
C301_BOILUP_FACTOR = 1.3  # boil-up over the azeotrope minimum (ASSUMED)
CRY_STAGES = 3  # flash crystallisers of the purification
APPROACH_K = 10.0  # preheat approach to each crystalliser's vapour
E402_COLD_END_K = 15.0  # the treated mother liquor leaves 15 K above the water's 298.15 K
PUMP_EFF = 0.65
# agitators, filters, vacuum system, dryers, conveying: kW (kWh per t of product times t/h).
# 40 kWh/t in the oxidation section, of which 20 kWh/t for the vacuum filtration (CN 109251139 A);
# 30 kWh/t in the purification; both ASSUMED
DRIVES_KW = {"oxidation": 250.0, "purification": 187.5}
RHO = 1000.0  # kg/m3, every pumped liquid (ASSUMED)

# isophthalic acid in water, kg/kg water, at 373.15 and 473.15 K (vendor data sheet, SRC-11);
# van 't Hoff between and beyond them
SOL_W = ((373.15, 0.0032), (473.15, 0.25))
DH_SOL = R * math.log(SOL_W[1][1] / SOL_W[0][1]) / (1 / SOL_W[0][0] - 1 / SOL_W[1][0])  # kJ/kmol
# isophthalic acid in acetic acid and water at 363.2 K, kg/kg solvent, at the mole fraction of
# acetic acid in the solvent (Feng, Wang, Li 2008, SRC-10)
SOL_HAC_363 = ((0.544, 0.0150), (0.727, 0.0135), (1.0, 0.0117))
# HBr(g) + OH-(aq) -> Br-(aq) + H2O(l) at 298.15 K, kJ/kmol: the ions from thermo 0.6.1's CRC table of
# aqueous species (-121.6 and -230.0 kJ/mol), the water and HBr(g) as in reactions.yaml
DH_NEUTRAL = (-121.6 - 285.825 + 230.0 + 35.85) * 1000.0
LOC_HAC = 0.096 # acetic acid at 200 degC and 20 bara (Osterberg et al. 2015, SRC-12)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    from thermo import Chemical

    if c not in _CHEM:
        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def hvap(c: str, t: float) -> float:
    """kJ/kmol at t (thermo 0.6.1 EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def psat(c: str, t: float) -> float:
    """kPa at t (thermo 0.6.1 VaporPressure)."""
    return chem(c).VaporPressure(t) / 1000.0


def h_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def s_ig(comp: dict, t: float) -> float:
    a = comp["ideal_gas"]["cp_R"]
    return R * (a[0] * math.log(t / T0) + sum(k / i * (t**i - T0**i) for i, k in enumerate(a) if i))


def h(n: dict[str, float], t: float, comps: dict, vapour: bool = False) -> float:
    """kW: the stream's sensible enthalpy on the condensed basis (vapour: a condensable with its
    heat of vaporization at t)."""
    total = 0.0
    for c, v in n.items():
        cl = comps[c].get("liquid_heat_capacity")
        if cl is not None:
            total += v * cl * (t - T0)
            if vapour and c in CONDENSABLE:
                total += v * hvap(c, t)
        else:
            total += v * h_ig(comps[c], t)
    return total / 3600.0


def h_form(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: ideal-gas enthalpy with the formation enthalpies (elements basis)."""
    return sum(v * (comps[c]["ideal_gas"]["dHf_298"] + h_ig(comps[c], t)) for c, v in n.items()) / 3600.0


def sol_water(t: float) -> float:
    """kg isophthalic acid per kg water at t (van 't Hoff through the vendor's two points)."""
    t1, s1 = SOL_W[0]
    return s1 * math.exp(DH_SOL / R * (1 / t1 - 1 / t))


def dissolved(n: dict[str, float], t: float, comps: dict) -> float:
    """kmol/h of isophthalic acid in solution in an aqueous stream at t."""
    water = n["H2O"] * comps["H2O"]["molar_mass"]
    return min(n["IPA"], sol_water(t) * water / comps["IPA"]["molar_mass"])


def h_aq(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: an aqueous slurry or solution, with the heat of solution of what is dissolved at t."""
    return h(n, t, comps) + DH_SOL * dissolved(n, t, comps) / 3600.0


def solve(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def fs_utility(fs: dict, terminal: str) -> dict:
    """The utility record of a feed or product terminal of the flowsheet."""
    return next(t["utility"] for t in fs["feeds"] + fs["products"] if t["id"] == terminal)


def saturation(n: dict[str, float], t: float, p: float) -> float:
    """Raoult's dew point sum of a vapour, the partial pressures of its condensables over their
    vapour pressures at t: 1 at the dew point, above 1 supersaturated."""
    total = sum(n.values())
    return sum(v / total * p / psat(c, t) for c, v in n.items() if c in CONDENSABLE and v > 0)


def vapour_left(gas: dict[str, float], liquid: dict[str, float], t: float, p: float) -> dict[str, float]:
    """kmol/h of each component of `liquid` (mole ratios) that saturates the rest of `gas` at t and
    p: ideal liquid of that composition, less the share of the dew point sum the other condensables
    of the gas (m-xylene, methyl acetate) already take."""
    rest = {c: v for c, v in gas.items() if c not in liquid}
    x = {c: v / sum(liquid.values()) for c, v in liquid.items()}
    total = sum(rest.values())
    for _ in range(100):
        room = 1.0 - sum(rest.get(c, 0.0) / total * p / psat(c, t) for c in CONDENSABLE if c in rest)
        y = {c: room * x[c] * psat(c, t) / p for c in x}
        total = sum(rest.values()) / (1.0 - sum(y.values()))
    return {c: v * total for c, v in y.items()}


def sol_hac_363(x_hac: float) -> float:
    """kg isophthalic acid per kg solvent at 363.2 K, linear between the measured mixtures."""
    pts = SOL_HAC_363
    for (x1, s1), (x2, s2) in zip(pts, pts[1:]):
        if x1 <= x_hac <= x2:
            return s1 + (s2 - s1) * (x_hac - x1) / (x2 - x1)
    raise ValueError(f"solvent mole fraction of acetic acid {x_hac:.3f} outside the measured range")


def main() -> None:
    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"]}
    n = {sid: kmol(s, comps) for sid, s in streams.items()
         if s.get("kind") != "energy" and "composition" in s["state"]["design"] and "flow" in s["state"]["design"]}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()
            if s.get("kind") != "energy"}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items() if sid in n}
    pressure = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()
                if s.get("kind") != "energy"}
    out: dict[str, dict] = {}

    # --- S6: the reactor's liquid feed mixed adiabatically
    h_in = sum(h(n[p], temp[p], comps) for p in ("S1", "S2", "S3", "S15", "S21"))
    t6 = solve(lambda t: h(n["S6"], t, comps) - h_in, 290.0, 480.0)
    out["S6"] = {"temperature": round(t6, 2)}

    # --- K-101: three intercooled stages
    air = n["S4"]
    dn = sum(air.values())
    ratio = (pressure["S5"] / pressure["S4"]) ** (1.0 / AIR_STAGES)
    w_comp = 0.0
    t_in = temp["S4"]
    t_out = t_in
    q_ic = []  # kW per intercooler: the stage's discharge cooled to AIR_INTERCOOL_K (dry air)
    for stage in range(AIR_STAGES):
        if stage:
            t_in = AIR_INTERCOOL_K
            q_ic.append(sum(v * (h_ig(comps[c], t_out) - h_ig(comps[c], t_in)) for c, v in air.items()) / 3600.0)
        s_in = sum(v * s_ig(comps[c], t_in) for c, v in air.items())
        t_is = solve(lambda t: sum(v * s_ig(comps[c], t) for c, v in air.items()) - dn * R * math.log(ratio) - s_in,
                     t_in, t_in + 400.0)
        dh = sum(v * (h_ig(comps[c], t_is) - h_ig(comps[c], t_in)) for c, v in air.items()) / AIR_ETA
        w_comp += dh / 3600.0
        t_out = solve(lambda t: sum(v * (h_ig(comps[c], t) - h_ig(comps[c], t_in)) for c, v in air.items()) - dh,
                      t_in, t_in + 500.0)
    out["S5"] = {"temperature": round(t_out, 2)}
    q16, q17 = q_ic
    out["Q16"] = {"duty": round(q16, 1)}
    out["Q17"] = {"duty": round(q17, 1)}

    # --- A-101: adiabatic; the gas leaves at the temperature that closes the energy balance (the
    # colder scrub water and the water it evaporates cool it, the acetic acid absorbed heats it)
    h_abs = (h(n["S8"], temp["S8"], comps, vapour=True) + h(n["S19"], temp["S19"], comps)
             - h(n["S22"], temp["S22"], comps))
    t20 = solve(lambda t: h(n["S20"], t, comps, vapour=True) - h_abs, 290.0, 330.0)
    out["S20"] = {"temperature": round(t20, 2)}

    # --- E-103 and the catalytic oxidiser: S25 such that the adiabatic outlet S26 is 673 K
    h26 = h_form(n["S26"], CTO_OUT_K, comps)
    t25 = solve(lambda t: h_form(n["S20"], t, comps) - h26, 300.0, 700.0)
    q8 = sum(v * (h_ig(comps[c], LP_PREHEAT_K) - h_ig(comps[c], t20)) for c, v in n["S20"].items()) / 3600.0
    q9 = sum(v * (h_ig(comps[c], t25) - h_ig(comps[c], LP_PREHEAT_K)) for c, v in n["S20"].items()) / 3600.0
    out["S25"] = {"temperature": round(t25, 2)}
    out["S26"] = {"temperature": CTO_OUT_K}
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # --- X-101: S26 expanded to S27's pressure
    g = n["S26"]
    dn = sum(g.values())
    s26 = sum(v * s_ig(comps[c], CTO_OUT_K) for c, v in g.items())
    t_is = solve(lambda t: sum(v * s_ig(comps[c], t) for c, v in g.items())
                 + dn * R * math.log(pressure["S26"] / pressure["S27"]) - s26, 250.0, CTO_OUT_K)
    dh = EXP_ETA * sum(v * (h_ig(comps[c], CTO_OUT_K) - h_ig(comps[c], t_is)) for c, v in g.items())
    t27 = solve(lambda t: sum(v * (h_ig(comps[c], CTO_OUT_K) - h_ig(comps[c], t)) for c, v in g.items()) - dh,
                250.0, CTO_OUT_K)
    w1 = dh / 3600.0
    out["S27"] = {"temperature": round(t27, 2), "flow": mass["S26"],
                  "composition": dict(streams["S26"]["state"]["design"]["composition"]["values"])}
    out["W1"] = {"duty": round(w1, 1)}
    out["P1"] = {"duty": round(w_comp - w1, 1)}

    # --- R103: E-106 cools the expanded gas and the caustic to S29's temperature. The gases on the
    # ideal-gas basis, the water that leaves in the blowdown condensed, HBr neutralised in solution;
    # the caustic's heat of dilution and the salts' sensible heat left out (both below 1 kW)
    t29 = temp["S29"]
    q19_gas = sum(v * h_ig(comps[c], t27) for c, v in g.items()) - sum(v * h_ig(comps[c], t29) for c, v in n["S30"].items())
    q19_water = ((g["H2O"] - n["S30"]["H2O"]) * hvap("H2O", T0)
                 - n["S31"]["H2O"] * comps["H2O"]["liquid_heat_capacity"] * (t29 - T0))
    q19_neutral = -DH_NEUTRAL * n["S31"]["NABR"]
    q19 = (q19_gas + q19_water + q19_neutral) / 3600.0
    out["Q19"] = {"duty": round(q19, 1)}

    # --- V101: the trim condensers; the off-gas keeps its acetic acid and water as vapour
    q2 = (h(n["S7"], temp["S7"], comps) - h(n["S8"], temp["S8"], comps, vapour=True)
          - h(n["S9"], temp["S9"], comps) - h(n["S10"], temp["S10"], comps))
    out["Q2"] = {"duty": round(q2, 1)}

    # --- CR201: the slurry flashed to the filter's temperature, the vapour condensed and returned
    q3 = h(n["S10"], temp["S10"], comps) - h(n["S11"], temp["S11"], comps) - h(n["S12"], temp["S12"], comps)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- D201: the cake's liquor evaporated (the vapour goes to C-301 as vapour)
    q7 = h(n["S13"], temp["S13"], comps) + h(n["S14"], temp["S14"], comps, vapour=True) - h(n["S11"], temp["S11"], comps)
    out["Q7"] = {"duty": round(q7, 1)}

    # --- E202: the residue leaves at S18's temperature, above the LP steam's, so the still has two
    # bodies. E-202 on LP steam boils the liquor up to LP_APPROACH_K below the steam's saturation.
    # The acetic acid the liquor then still holds follows from Raoult with every heavy component
    # dissolved (the highest boiling point, so the least for the LP steam). E-203 on hot oil boils
    # the rest off and brings the residue to S18's temperature. Each vapour leaves at its body's
    # temperature.
    t_lp = fs_utility(fs, "LPX")["supply_temperature"]["value"]
    t_e202 = t_lp - LP_APPROACH_K
    heavy = {c: v for c, v in n["S18"].items() if c != "HAC"}
    x_e202 = pressure["S17"] / psat("HAC", t_e202)
    hac_e202 = sum(heavy.values()) * x_e202 / (1.0 - x_e202)  # kmol/h left in the liquor of E-202
    liquor = {**heavy, "HAC": hac_e202}
    vap_e203 = {"HAC": hac_e202 - n["S18"]["HAC"]}
    vap_e202 = {**n["S17"], "HAC": n["S17"]["HAC"] - vap_e203["HAC"]}
    h_v202 = h(vap_e202, t_e202, comps, vapour=True)
    h_v203 = h(vap_e203, temp["S18"], comps, vapour=True)
    q6 = h_v202 + h(liquor, t_e202, comps) - h(n["S16"], temp["S16"], comps)
    q18 = h_v203 + h(n["S18"], temp["S18"], comps) - h(liquor, t_e202, comps)
    t17 = solve(lambda t: h(n["S17"], t, comps, vapour=True) - h_v202 - h_v203, t_e202 - 5.0, temp["S18"])
    x_res = n["S18"]["HAC"] / sum(n["S18"].values())
    t_res = solve(lambda t: x_res * psat("HAC", t) - pressure["S18"], 391.0, 500.0)
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q18"] = {"duty": round(q18, 1)}
    out["S17"] = {"temperature": round(t17, 2)}

    # --- C-301: heteroazeotropic dehydration with n-propyl acetate. The vapour of two
    # immiscible liquids boils where their vapour pressures add up to the column's pressure.
    t_az = solve(lambda t: psat("H2O", t) + psat("NPA", t) - C301_P_KPA, 330.0, 373.0)
    y_w = psat("H2O", t_az) / C301_P_KPA
    v_az = C301_BOILUP_FACTOR * n["S24"]["H2O"] / y_w  # kmol/h of vapour
    v_npa = v_az * (1.0 - y_w)  # n-propyl acetate in it
    cl_npa = chem("NPA").HeatCapacityLiquid(t_az)  # J/(mol K) = kJ/(kmol K)
    cl_w = comps["H2O"]["liquid_heat_capacity"]
    q5 = (v_az * y_w * hvap("H2O", t_az) + v_npa * hvap("NPA", t_az)
          + (v_az * y_w * cl_w + v_npa * cl_npa) * (t_az - temp["S24"])) / 3600.0
    feeds = (h(n["S9"], temp["S9"], comps) + h(n["S14"], temp["S14"], comps, vapour=True)
             + h(n["S17"], t17, comps, vapour=True) + h(n["S22"], temp["S22"], comps))
    q4 = q5 + h(n["S24"], temp["S24"], comps) + h(n["S21"], temp["S21"], comps) - feeds
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # --- E-402: the mother liquor that leaves heats the fresh water
    t43 = temp["S33"] + E402_COLD_END_K
    q15 = h(n["S48"], temp["S48"], comps) - h(n["S48"], t43, comps)
    t44 = temp["S33"] + q15 * 3600.0 / sum(v * comps[c]["liquid_heat_capacity"] for c, v in n["S33"].items())
    out["S43"] = {"temperature": round(t43, 2)}
    out["S44"] = {"temperature": round(t44, 2)}
    out["Q15"] = {"duty": round(q15, 1)}

    # --- M401: the slurry from the crude acid, the heated water and the recycled mother liquor
    # (its dissolved acid counted on both sides)
    h34 = h_aq(n["S47"], temp["S47"], comps) + h(n["S13"], temp["S13"], comps) + h(n["S44"], t44, comps)
    t34 = solve(lambda t: h_aq(n["S34"], t, comps) - h34, 290.0, 500.0)
    out["S34"] = {"temperature": round(t34, 2)}

    # --- CR401 and E401: three flash crystallisers in equal steps down to the filter; each
    # stage's vapour (sensible heat and heat of crystallisation) preheats the slurry up to 10 K
    # below the stage, lowest stage first
    t_top, t_end = temp["S38"], temp["S39"]
    stages = [t_top - (t_top - t_end) * (k + 1) / CRY_STAGES for k in range(CRY_STAGES)]
    released = []
    t_prev = t_top
    for t_k in stages:
        released.append((t_k, h_aq(n["S38"], t_prev, comps) - h_aq(n["S38"], t_k, comps)))
        t_prev = t_k
    t_feed, q11, q13 = t34, 0.0, 0.0
    for t_k, q_k in sorted(released):
        room = max(0.0, h_aq(n["S34"], t_k - APPROACH_K, comps) - h_aq(n["S34"], t_feed, comps))
        used = min(q_k, room)
        start = h_aq(n["S34"], t_feed, comps)
        t_feed = solve(lambda t: h_aq(n["S34"], t, comps) - start - used, t_feed - 1.0, t_top)
        q11 += used
        q13 += q_k - used
    out["S45"] = {"temperature": round(t_feed, 2)}
    out["Q11"] = {"duty": round(q11, 1)}
    out["Q13"] = {"duty": round(q13, 1)}

    # --- E-403: the rest of the acid dissolved and the solution brought to the reactor's inlet
    q12 = h_aq(n["S34"], temp["S46"], comps) - h_aq(n["S34"], t_feed, comps)
    out["Q12"] = {"duty": round(q12, 1)}

    # --- D401: the cake's water evaporated, the product cooled to the silos
    q14 = (h(n["S41"], temp["S41"], comps) + h(n["S42"], temp["S42"], comps, vapour=True)
           - h(n["S39"], temp["S39"], comps))
    out["Q14"] = {"duty": round(q14, 1)}

    # --- drives
    def pump(kg_h: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / RHO * dp_kpa / PUMP_EFF

    p2 = (pump(mass["S15"] + mass["S21"], 2100.0) + pump(mass["S1"] + mass["S2"], 2100.0)
          + DRIVES_KW["oxidation"])
    p3 = pump(mass["S34"], pressure["S34"] - 101.325) + DRIVES_KW["purification"]
    out["P2"] = {"duty": round(p2, 1)}
    out["P3"] = {"duty": round(p3, 1)}

    for k, v in out.items():
        print(k, {q: x for q, x in v.items() if q != "composition"})

    # --- printed checks and figures for DESIGN.md
    m_ipa = comps["IPA"]["molar_mass"]
    ml = n["S12"]
    solvent = ml["HAC"] * comps["HAC"]["molar_mass"] + ml["H2O"] * comps["H2O"]["molar_mass"]
    x_hac = ml["HAC"] / (ml["HAC"] + ml["H2O"])
    held = ml["IPA"] * m_ipa / solvent
    print(f"crude filter: mother liquor {100 * held:.3f} kg/100 kg solvent, solubility at 363.2 K and "
          f"x(HAc) {x_hac:.3f} {100 * sol_hac_363(x_hac):.3f} (SRC-10)")
    w40 = n["S40"]["H2O"] * comps["H2O"]["molar_mass"]
    print(f"purification filter: mother liquor {100 * n['S40']['IPA'] * m_ipa / w40:.3f} kg/100 kg water, "
          f"solubility at 373.15 K {100 * sol_water(temp['S39']):.3f} (SRC-11)")
    w34 = n["S34"]["H2O"] * comps["H2O"]["molar_mass"]
    print(f"slurry S34 {100 * n['S34']['IPA'] * m_ipa / w34:.1f} kg/100 kg water, solubility at "
          f"{temp['S46']:.2f} K {100 * sol_water(temp['S46']):.1f} (van 't Hoff, "
          f"{DH_SOL / 1000:.1f} kJ/mol); water boils there at {psat('H2O', temp['S46']):.0f} kPa(a)")
    y_o2 = n["S20"]["O2"] / sum(n["S20"].values())
    print(f"O2 after the absorber {100 * y_o2:.2f} mol%, limiting oxygen concentration of acetic acid "
          f"{100 * LOC_HAC:.1f} vol% at 200 degC and 20 bara (SRC-12): margin {LOC_HAC / y_o2:.1f} times")
    eq8 = vapour_left(n["S8"], {c: n["S9"][c] for c in ("HAC", "H2O")}, temp["S8"], pressure["S8"])
    print(f"V101: the gas at {temp['S8']:.2f} K and {pressure['S8']:.0f} kPa(a) can hold "
          + ", ".join(f"{100 * v / n['S7'][c]:.3f} % of S7's {c}" for c, v in eq8.items()) + "; S8 holds "
          + ", ".join(f"{100 * n['S8'][c] / n['S7'][c]:.3f} % of its {c}" for c in eq8))
    fed_w = n["S8"]["H2O"] + n["S19"]["H2O"]
    eq20 = vapour_left(n["S20"], {"H2O": 1.0}, t20, pressure["S20"])["H2O"]
    print(f"A101: the gas at {t20:.2f} K and {pressure['S20']:.0f} kPa(a) can hold {100 * eq20 / fed_w:.2f} % of the "
          f"water fed; S20 holds {100 * n['S20']['H2O'] / fed_w:.2f} %")
    hot = {"S17": t17, "S20": t20, "S25": t25, "S27": t27}
    vapours = [sid for sid in n if streams[sid]["state"]["design"]["phase"]["value"] == "vapor"]
    print("dew point sum of the vapour streams (above 1 is supersaturated): " + ", ".join(
        f"{sid} {saturation(n[sid], hot.get(sid, temp[sid]), pressure[sid]):.3f}"
        for sid in vapours if any(n[sid].get(c) for c in CONDENSABLE)))
    # an aqueous liquor saturates a gas it only just wets: the evaporation left out of R103 (L-5)
    dry = {c: v for c, v in n["S30"].items() if c != "H2O"}

    def humid(t: float) -> float:  # kmol/h of water in the gas saturated at t and S30's pressure
        y = psat("H2O", t) / pressure["S30"]
        return sum(dry.values()) * y / (1.0 - y)

    def quench(t_gas: float) -> tuple[float, float]:  # adiabatic saturation from t_gas: K, kg/h evaporated
        def close(t: float) -> float:
            return (sum(v * (h_ig(comps[c], t_gas) - h_ig(comps[c], t)) for c, v in n["S30"].items())
                    - (humid(t) - n["S30"]["H2O"]) * hvap("H2O", t))
        t = solve(close, 280.0, t_gas)
        return t, (humid(t) - n["S30"]["H2O"]) * comps["H2O"]["molar_mass"]

    (t_a, w_a), (t_b, w_b) = quench(t29), quench(t27)
    print(f"R103: E-106 takes {q19:.1f} kW: gas {q19_gas / 3600:.1f}, water {q19_water / 3600:.1f}, neutralisation "
          f"{q19_neutral / 3600:.1f}. Not modelled: the gas at {t29:.0f} K saturated by the liquor would take up to "
          f"{w_a:.0f} kg/h of water and leave at {t_a:.0f} K; without E-106, {w_b:.0f} kg/h and {t_b:.0f} K")
    product = mass["S41"] / 1000.0  # t/h
    q1 = streams["Q1"]["state"]["design"].get("duty", {}).get("value", float("nan"))
    lp_users = q4 + q6 + q7 + q8 + q14
    print(f"azeotrope n-propyl acetate/water at {C301_P_KPA} kPa(a): {t_az:.2f} K, y(H2O) {y_w:.3f}")
    print(f"residue still: E-202 on LP steam boils at {t_e202:.2f} K, x(HAc) {x_e202:.3f}, {hac_e202 * comps['HAC']['molar_mass']:.1f} kg/h "
          f"acetic acid left; the residue (x(HAc) {x_res:.3f}) boils at {t_res:.1f} K and leaves at {temp['S18']:.2f} K")
    print(f"air compressor {w_comp:.0f} kW, expander {w1:.0f} kW, motor {w_comp - w1:.0f} kW; "
          f"intercoolers {q16:.1f} and {q17:.1f} kW")
    print(f"per t of product: LP steam raised {(q1 + lp_users) * 3.6 / product:.0f} MJ, used in the plant "
          f"{lp_users * 3.6 / product:.0f} MJ, exported {q1 * 3.6 / product:.0f} MJ (Q1); hot oil "
          f"{(q9 + q12 + q18) * 3.6 / product:.0f} MJ; cooling water "
          f"{(q2 + q3 + q5 + q13 + q16 + q17 + q19) * 3.6 / product:.0f} MJ; "
          f"electricity {(w_comp - w1 + p2 + p3) / product:.1f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
