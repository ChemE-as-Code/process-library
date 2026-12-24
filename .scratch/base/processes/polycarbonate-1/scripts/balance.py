"""What core cannot calculate in the polycarbonate plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
three design specifications (bisphenol A for the rate, the second caustic for the brine's free
NaOH, the solvent make-up for the polymer content of the organic phase), the two recycles (the
recovered solvent S9 and the stripper overhead S40, both tears), the conversion steps R101, R102,
R201 and R401 and the component separators. It writes the conversion-step duties of the reactors
(Q1, net of the loop pump and agitators P2 that this script gives, and Q2) on the liquid basis.
This script reads the propagated streams and gives what core has no model for:

- the reactor feed's temperature S10 and the brine tank's S36 (adiabatic mixing on the constant
  heat capacities);
- the pre-evaporator Q3 (LP steam), the strand evaporator Q4 (heat-transfer medium), the solvent
  condensers Q5, the pelletiser and extruder barrel cooling Q6, the stripper's reboiler Q7 and its
  bottoms cooler Q8 (cooling water);
- the drives P1 to P6;
- the polymer's number-average degree of polymerisation and molar mass, its end groups, the
  brine's salt and phenolics, as checks of the conversions in flowsheet.yaml (printed, D-005).

Enthalpy basis, as core's conversion-step duty (ADR 0059): liquids from 298.15 K at
materials.yaml's constant liquid_heat_capacity; a vapour of dichloromethane or water as the liquid
to its normal boiling point, its heat of vaporization there (thermo 0.6.1) and the ideal gas
(thermo 0.6.1 HeatCapacityGas) above it, so that a vapour above the solvent's critical
temperature (508 K) is counted too; CO2 as an ideal gas at 37.1 kJ/(kmol K). The polymer above
373 K (strand evaporator, extruder, pelletiser): the glass at a mean 1.40 kJ/(kg K) from 298.15 K
to Tg = 418 K (ASSUMED: Wikipedia gives 1.2 to 1.3 at room temperature, rising to the glass
transition) and the melt above Tg by Gaur, Lau and Wunderlich (1983), Cp = 0.579 T + 237.08
J/(mol K) per repeat unit; the chain ends counted with the units by mass. Heats of mixing,
dilution and solution are left out (L-2, L-3).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
CAS = {"DCM": "75-09-2", "H2O": "7732-18-5"}
POLYMER = ("PCU", "PCE", "PHOE")
CP_CO2_GAS = 37.1  # kJ/(kmol K), ideal gas at 298 K (thermo 0.6.1, HEOS_FIT)

# design choices (DESIGN.md D-007, D-008), ASSUMED unless a source is named
TG = 418.0  # K, glass transition (Gaur, Lau and Wunderlich 1983: 418 K; Wikipedia: 147 degC)
CP_GLASS = 1.40  # kJ/(kg K), mean of the glass from 298 K to Tg, ASSUMED
MW_UNIT = 254.285
CP_WATER = 4.18  # kJ/(kg K), the water bath
BATH_OUT_K = 323.15  # the water bath's blowdown (S32)
BOT_K = 374.15  # the stripper's bottoms at about 1 atm (boiling-point rise of the 7 wt% brine ~1 K)
FB_APPROACH_K = 10.0  # feed/bottoms exchanger: the bottoms leave 10 K above the feed's inlet
PUMP_EFF = 0.60
RHO_AQ = 1050.0  # kg/m3, brine and wash waters, ASSUMED
RHO_ORG = 1250.0  # kg/m3, the polymer solution in dichloromethane, ASSUMED
DISSOLVER_KW = 50.0  # dissolver agitator, ASSUMED
LOOP_M3_PER_T_PC = 65.0  # m3/h of loop circulation per t/h of polymer: US 8 106 144 B2's example 1a
#                          circulates 260 m3/h for about 4.0 t/h of polymer [derived]
LOOP_DP_KPA = 300.0  # loop pump head, ASSUMED
RESIDENCE_AGITATORS_KW = 150.0  # residence reactors' agitators, ASSUMED
CENTRIFUGE_KWH_M3 = 1.5  # per m3 through a disc-stack separator, ASSUMED
CENTRIFUGE_PASSES = 5  # one acid wash and four water washes
EXTRUDER_KWH_KG = 0.10  # devolatilising extruder's specific energy, ASSUMED
PELLETISER_KW = 150.0  # strand pelletiser, bath pumps, pellet dryer, ASSUMED
CONVEYING_KWH_T = 5.0  # pneumatic pellet conveying per t, ASSUMED
VACUUM_KW = 100.0  # the extruder's vacuum pumps, ASSUMED
VENT_REFRIGERATION_KW = 50.0  # the vent condenser's refrigeration unit, ASSUMED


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
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_vapour(c: str, t: float, comps: dict) -> float:
    """kJ/kmol of a condensable as vapour at t: liquid to its normal boiling point, the heat of
    vaporization there, the ideal gas above (thermo 0.6.1)."""
    ch = chem(c)
    tb = comps[c]["normal_boiling_point"]
    cp_gas = ch.HeatCapacityGas.T_dependent_property_integral(tb, t)  # J/mol = kJ/kmol
    return comps[c]["liquid_heat_capacity"] * (tb - T0) + ch.EnthalpyVaporization(tb) + cp_gas


def h_liquid(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: sensible enthalpy on the condensed basis (constant heat capacities)."""
    return sum(v * comps[c]["liquid_heat_capacity"] * (t - T0) for c, v in n.items()) / 3600.0


def h_gas(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a vapour stream (dichloromethane and water as vapour, CO2 as gas)."""
    total = 0.0
    for c, v in n.items():
        if c in CAS:
            total += v * h_vapour(c, t, comps)
        elif c == "CO2":
            total += v * CP_CO2_GAS * (t - T0)
        else:
            total += v * comps[c]["liquid_heat_capacity"] * (t - T0)
    return total / 3600.0


def h_polymer_kg(t: float) -> float:
    """kJ/kg of polycarbonate from 298.15 K: the glass to Tg, the melt above (Gaur et al. 1983)."""
    if t <= TG:
        return CP_GLASS * (t - T0)
    melt = (0.579 / 2.0 * (t * t - TG * TG) + 237.08 * (t - TG)) / MW_UNIT  # J/g = kJ/kg
    return CP_GLASS * (TG - T0) + melt


def h_melt(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: the polymer (units and ends, by mass) on the glass/melt curve, a dissolved solvent as
    liquid."""
    poly_kg = sum(n.get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)
    rest = {c: v for c, v in n.items() if c not in POLYMER}
    return (poly_kg * h_polymer_kg(t)) / 3600.0 + h_liquid(rest, t, comps)


def solve_t(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def merge(*ns: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def main() -> None:
    fs, comps = load()
    st = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in st.items() if "flow" in s["state"]["design"]}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in st.items() if "flow" in s["state"]["design"]}
    temp = {k: s["state"]["design"]["temperature"]["value"] for k, s in st.items()}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}
    out: dict[str, dict] = {}

    # --- adiabatic mixing: the reactor feed S10 and the brine tank S36
    def mix_t(inlets: tuple[str, ...]) -> float:
        h_in = sum(h_liquid(n[s], temp[s], comps) for s in inlets)
        mixed = merge(*(n[s] for s in inlets))
        return solve_t(lambda t: h_liquid(mixed, t, comps) - h_in, 250.0, 400.0)

    t10 = mix_t(("S4", "S5", "S6", "S7", "S8", "S9"))
    t36 = mix_t(("S19", "S20", "S23", "S34"))
    out["S10"] = {"temperature": round(t10, 2)}
    out["S36"] = {"temperature": round(t36, 2)}

    # --- E301 pre-evaporator: the washed solution heated, the solvent and water evaporated
    q3 = h_gas(n["S24"], temp["S24"], comps) + h_liquid(n["S25"], temp["S25"], comps) - h_liquid(n["S22"], temp["S22"], comps)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- E302 strand evaporator: the concentrate (polymer from the solution's basis to the glass
    # and melt curve at 383 K is a few kW; the melt curve is used from here on)
    q4 = h_gas(n["S26"], temp["S26"], comps) + h_melt(n["S27"], temp["S27"], comps) - h_melt(n["S25"], temp["S25"], comps)
    out["Q4"] = {"duty": round(q4, 1)}

    # --- X301 extruder and P301 pelletiser: the drive's energy heats the melt to 573 K and
    # evaporates the last solvent; the rest leaves through the barrel cooling, which this script
    # books with the water bath's cooling in Q6
    product_kg_h = mass["S31"]
    p4 = EXTRUDER_KWH_KG * product_kg_h
    x301_heat = h_gas(n["S28"], temp["S28"], comps) + h_melt(n["S29"], temp["S29"], comps) - h_melt(n["S27"], temp["S27"], comps)
    barrel = p4 - x301_heat
    q6 = (h_melt(n["S29"], temp["S29"], comps) - h_melt(n["S31"], temp["S31"], comps)
          - mass["S30"] * CP_WATER * (BATH_OUT_K - temp["S30"]) / 3600.0 + barrel)
    out["Q6"] = {"duty": round(q6, 1)}

    # --- V301 condensers: the vapours, each at its own temperature, to the recovered solvent, the
    # decanter water and the vent
    q5 = (sum(h_gas(n[s], temp[s], comps) for s in ("S24", "S26", "S28", "S40"))
          - h_liquid(n["S9"], temp["S9"], comps) - h_liquid(n["S34"], temp["S34"], comps)
          - h_gas(n["S35"], temp["S35"], comps))
    out["Q5"] = {"duty": round(q5, 1)}

    # --- C401 stripper: feed/bottoms exchanger, reboiler, bottoms cooler
    bot = n["S38"]
    bot_out_k = temp["S37"] + FB_APPROACH_K
    exch = h_liquid(bot, BOT_K, comps) - h_liquid(bot, bot_out_k, comps)
    h_feed_pre = h_liquid(n["S37"], temp["S37"], comps) + exch
    q7 = h_gas(n["S40"], temp["S40"], comps) + h_liquid(bot, BOT_K, comps) - h_feed_pre
    q8 = h_liquid(bot, bot_out_k, comps) - h_liquid(bot, temp["S38"], comps)
    out["Q7"] = {"duty": round(q7, 1)}
    out["Q8"] = {"duty": round(q8, 1)}
    t_pre = solve_t(lambda t: h_liquid(n["S37"], t, comps) - h_feed_pre, 280.0, 400.0)

    # --- drives
    def pump(kg_h: float, dp_kpa: float, rho: float) -> float:
        return kg_h / 3600.0 / rho * dp_kpa / PUMP_EFF

    p1 = DISSOLVER_KW + pump(mass["S4"], 300.0, RHO_AQ)
    loop_m3_h = LOOP_M3_PER_T_PC * product_kg_h / 1000.0
    p2 = (loop_m3_h / 3600.0 * LOOP_DP_KPA / PUMP_EFF + RESIDENCE_AGITATORS_KW
          + pump(mass["S5"], 300.0, 1340.0) + pump(mass["S9"], 300.0, RHO_ORG))
    centrifuge_m3_h = (mass["S16"] / RHO_ORG + (CENTRIFUGE_PASSES - 1) * (mass["S18"] / RHO_ORG
                       + mass["S21"] / (CENTRIFUGE_PASSES - 1) / RHO_AQ))
    p3 = CENTRIFUGE_KWH_M3 * centrifuge_m3_h
    p5 = PELLETISER_KW + CONVEYING_KWH_T * product_kg_h / 1000.0
    p6 = (VACUUM_KW + VENT_REFRIGERATION_KW + pump(mass["S22"], 400.0, RHO_ORG)
          + pump(mass["S37"], 300.0, RHO_AQ) + pump(mass["S38"], 300.0, RHO_AQ))
    for k, v in {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5, "P6": p6}.items():
        out[k] = {"duty": round(v, 1)}

    for k, v in out.items():
        print(k, v)

    # --- checks of the conversions and splits (D-005, D-006)
    pel = n["S31"]
    chains = pel["PCE"] + pel.get("PHOE", 0.0)
    poly_kg = sum(pel[c] * comps[c]["molar_mass"] for c in POLYMER)
    dp = pel["PCU"] / chains
    mn = poly_kg / chains
    oh_mmol = pel.get("PHOE", 0.0) / product_kg_h * 1e6
    phenyl_mmol = (2 * pel["PCE"] + pel.get("PHOE", 0.0)) / product_kg_h * 1e6
    print("pellets: DP %.1f bisphenol A units per chain (every chain end counted), Mn %.0f g/mol, "
          "phenyl carbonate ends %.0f and hydroxyl ends %.1f mmol/kg (%.0f ppm OH), dichloromethane %.2f ppm"
          % (dp, mn, phenyl_mmol, oh_mmol, oh_mmol * 17.007,
             1e6 * pel.get("DCM", 0.0) * comps["DCM"]["molar_mass"] / product_kg_h))
    org = n["S13"]
    org_poly = sum(org[c] * comps[c]["molar_mass"] for c in POLYMER)
    conc_poly = sum(n["S25"][c] * comps[c]["molar_mass"] for c in POLYMER)
    print("organic phase S13: %.2f wt%% polymer, %.2f wt%% water; concentrate S25: %.1f wt%% polymer; "
          "melt S27: %.2f wt%% dichloromethane"
          % (100 * org_poly / mass["S13"], 100 * org.get("H2O", 0) * 18.015 / mass["S13"],
             100 * conc_poly / mass["S25"], 100 * n["S27"]["DCM"] * comps["DCM"]["molar_mass"] / mass["S27"]))

    def wt(s: str, c: str) -> float:
        return 100 * n[s].get(c, 0.0) * comps[c]["molar_mass"] / mass[s]

    phen = 1e6 * (n["S20"].get("BPA", 0) * 228.291 + n["S20"].get("PHOH", 0) * 94.113) / mass["S20"]
    print("brine S20: NaCl %.2f wt%%, Na2CO3 %.2f wt%%, free NaOH %.3f wt%%, dichloromethane %.2f wt%%, "
          "bisphenol A and phenol %.1f ppm" % (wt("S20", "NACL"), wt("S20", "NA2CO3"), wt("S20", "NAOH"),
                                               wt("S20", "DCM"), phen))
    print("stripped brine S38: NaCl %.2f wt%%, dichloromethane %.2f ppm, acid left after R401 %.2f %% of its inlet"
          % (wt("S38", "NACL"), 1e4 * wt("S38", "DCM"), 100 * n["S37"].get("HCL", 0) / n["S36"]["HCL"]))
    print("wash waters: acid wash S19 %.2f wt%% HCl, %.2f wt%% dichloromethane; water wash S23 %.2f wt%%; "
          "decanter S34 %.2f wt%% dichloromethane" % (wt("S19", "HCL"), wt("S19", "DCM"), wt("S23", "DCM"), wt("S34", "DCM")))
    bpa = n["S1"]["BPA"]
    print("ratios per mol of bisphenol A: phosgene %.3f, NaOH %.3f, phenol %.4f"
          % (n["S5"]["COCL2"] / bpa, (n["S2"]["NAOH"] + n["S7"]["NAOH"]) / bpa, n["S6"]["PHOH"] / bpa))
    r201 = (n["S16"].get("NAOH", 0) * 55825 + n["S16"].get("NA2CO3", 0) * 2139) / 3600.0
    r401 = (n["S36"].get("NAOH", 0) * 55825 + (n["S37"].get("NAHCO3", 0)) * 14840) / 3600.0
    print("neutralisation heats (no cooler, D-006): R201 %.2f kW, R401 %.1f kW (about %.2f K on the brine)"
          % (r201, r401, r401 / (mass["S37"] * 3.9 / 3600.0)))
    t = product_kg_h / 1000.0
    lps = q3 + q7
    cw = duty.get("Q1", 0.0) + duty.get("Q2", 0.0) + q5 + q6 + q8
    power = p1 + p2 + p3 + p4 + p5 + p6
    print("reactor feed %.2f K, brine tank %.2f K, stripper feed preheated to %.2f K, extruder barrel cooling %.1f kW"
          % (t10, t36, t_pre, barrel))
    print("per t of pellets: LP steam %.0f MJ (pre-evaporator %.0f, stripper %.0f), HTM %.0f MJ, "
          "cooling water %.0f MJ (reactors Q1 %.0f, Q2 %.0f), electricity %.1f kWh"
          % (lps * 3.6 / t, q3 * 3.6 / t, q7 * 3.6 / t, q4 * 3.6 / t, cw * 3.6 / t,
             duty.get("Q1", 0.0) * 3.6 / t, duty.get("Q2", 0.0) * 3.6 / t, power / t))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
