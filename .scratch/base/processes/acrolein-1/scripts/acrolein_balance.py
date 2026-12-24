"""What core does not calculate in the acrolein plant: the acrolein recovery (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml (the
reactor's conversions, the component splits, the splitters, three recycles and five design
specifications); `cheme process simulate --fill` (DWSIM, process/simulation.yaml) gives the
temperatures, pressures and duties of the gas section. The acrolein recovery (REC: desorber
C-401, interchanger E-401, lean water cooler E-402, acrolein column C-402) is excluded from
DWSIM (D-012). This script reads the solved streams and gives its duties on a liquid enthalpy
basis at 298.15 K (constant liquid heat capacities, latent heats at the column temperatures):

- E-401 (Q5): the rich water S14 heated to S15; the lean water's outlet temperature S17 follows;
- E-402 (Q8): the lean water from S17 to S18;
- C-401 (Q6 reboiler, Q7 condenser): the overhead vapour (S21's components) at reflux ratio
  REFLUX_C401 condensed at T_TOP_C401 and cooled to S21; the reboiler closes the column's balance;
- C-402 (Q9 + Q12 reboiler, Q10 condenser): the vapour to the condenser (1 + REFLUX_C402) times
  the side draw S23 condensed at T_TOP_C402 and cooled; the lights S22 leave as vapour; the
  reboiler closes the balance;
- the water-loop pumps (Q11);
- the steam (D-015): the reactor's HP steam (Q3, DWSIM), let down, heats C-401's reboiler (Q6)
  and C-402's as far as it goes (Q9); LP steam from the site makes up the rest (Q12);
- the acid-water incinerator X-502 (D-016): the natural gas (S28) and the combustion air (S29)
  that take the acid water S10 to 850 C with 6 mol% O2 in the wet flue gas, from an adiabatic
  enthalpy balance (thermo's ideal-gas and liquid heat capacities and heats of vaporisation, the
  formation enthalpies of process/materials.yaml).

It also checks that the gases leaving the quench (S9) and the absorber (S11) are saturated with
water at their temperatures (the splits of V201 and C301 in flowsheet.yaml, D-006, D-007).

Property values from thermo 0.6.1 (Caleb Bell, MIT; the version core pins): liquid heat
capacities and heats of vaporisation by thermo's default methods, water's vapour pressure by
IAPWS; single values, facts only (library ADR 0037). Every other factor is ASSUMED (DESIGN.md
D-008).

Run: cheme run scripts/acrolein_balance.py (prints; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from thermo import Chemical

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
KW = 1.0 / 3600.0  # kJ/h -> kW

# --- design choices (DESIGN.md D-008), ASSUMED unless a source is named ------------------------
REFLUX_C401 = 0.5      # desorber reflux ratio on the crude acrolein, ASSUMED
T_TOP_C401 = 335.0     # K, desorber overhead vapour (acrolein-water at about 130 kPa(a)), ASSUMED
REFLUX_C402 = 3.0      # acrolein column reflux ratio on the side draw, ASSUMED (US 9,115,067 B1,
                       # Example 3, a laboratory Oldershaw column: about 6.4 by mass, an upper bound)
T_TOP_C402 = 326.0     # K, acrolein column top, near acrolein's normal boiling point (325.8 K)
PUMP_EFF = 0.65        # ASSUMED
RHO = 1000.0           # kg/m3, the aqueous streams
PUMPS = {              # stream: pressure rise (kPa), ASSUMED (D-008)
    "S18": 350.0,      # lean water pump to the absorber (and the cooler, interchanger)
    "S14": 250.0,      # rich water pump to the desorber
    "S21": 200.0,      # crude acrolein to C-402
}
PUMP_ALLOWANCE = 1.25  # reflux and bottoms pumps, ASSUMED
CAS = {"H2O": "7732-18-5", "ACR": "107-02-8", "ACH": "75-07-0", "AA": "79-10-7", "HAC": "64-19-7",
       "C3H6": "115-07-1", "C3H8": "74-98-6", "O2": "7782-44-7", "N2": "7727-37-9",
       "CO2": "124-38-9", "CO": "630-08-0", "CH4": "74-82-8"}

# --- acid-water incinerator X-502 (DESIGN.md D-016) ----------------------------------------------
T_INC = 1123.15        # K, 850 C: the minimum gas temperature for two seconds after the last
                       # combustion air of the Industrial Emissions Directive 2010/75/EU, Art. 50(2)
                       # (no halogenated organics, so not its 1100 C)
Y_O2_INC = 0.06        # O2 mole fraction of the wet flue gas, ASSUMED (excess air for burnout)
DRE = 0.9999           # destruction of each organic, ASSUMED (40 CFR 264.343(a)(1)); as reactions.yaml
T_AMB = 298.15         # K, the natural gas and the combustion air (the fan's heat neglected, ASSUMED)
AIR = {"O2": 0.21, "N2": 0.79}
# O2 per mol burnt and the products, as process/reactions.yaml INC_*
BURN = {"AA": {"O2": 3.0, "CO2": 3.0, "H2O": 2.0}, "HAC": {"O2": 2.0, "CO2": 2.0, "H2O": 2.0},
        "ACR": {"O2": 3.5, "CO2": 3.0, "H2O": 2.0}, "ACH": {"O2": 2.5, "CO2": 2.0, "H2O": 2.0},
        "CH4": {"O2": 2.0, "CO2": 1.0, "H2O": 2.0}}
LIQUID = ("H2O", "ACR", "ACH", "AA", "HAC")
T_CP = 340.0           # K, where the liquid heat capacities are taken


def load():
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    return streams, mw


def incinerator(acid: dict[str, float], t_acid: float, mw: dict[str, float]) -> dict[str, float]:
    """Natural gas (kmol/h CH4) and combustion air (kmol/h) that take the acid water (kmol/h of
    each component, liquid at t_acid) to T_INC with Y_O2_INC of O2 in the wet flue gas: an
    adiabatic enthalpy balance on the formation basis of process/materials.yaml (ideal-gas heats
    of formation; the liquid less its heat of vaporisation at 298.15 K, heated with its liquid
    heat capacity; the gases heated with thermo's ideal-gas heat capacities). Linear in the two
    unknowns, solved directly."""
    mat = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    hf = {c["id"]: c["ideal_gas"]["dHf_298"] for c in mat["components"]}
    chem = {k: Chemical(CAS[k]) for k in ("H2O", "AA", "HAC", "ACR", "ACH", "CH4", "CO2", "O2", "N2")}

    def h_gas(k: str, t: float) -> float:                      # kJ/kmol
        return hf[k] + chem[k].HeatCapacityGas.T_dependent_property_integral(T0, t)

    def h_liquid(k: str, t: float) -> float:                   # kJ/kmol
        return hf[k] - chem[k].EnthalpyVaporization(T0) + chem[k].HeatCapacityLiquid(T_CP) * (t - T0)

    h_in = sum(n * h_liquid(k, t_acid) for k, n in acid.items())
    # the outlet without fuel and air: what is left of the organics, their products, the water,
    # less the O2 they take (supplied by the air)
    base = dict(acid)
    for k, r in BURN.items():
        burnt = DRE * acid.get(k, 0.0)
        base[k] = acid.get(k, 0.0) - burnt
        for p, nu in r.items():
            base[p] = base.get(p, 0.0) + (-nu if p == "O2" else nu) * burnt
    demand = -base.get("O2", 0.0)
    h0 = sum(n * h_gas(k, T_INC) for k, n in base.items())
    n0 = sum(base.values())
    # per kmol of fuel: (1 - DRE) CH4 + DRE CO2 + 2 DRE H2O - 2 DRE O2; per kmol of air: O2 + N2
    h_m = (1 - DRE) * h_gas("CH4", T_INC) + DRE * (h_gas("CO2", T_INC) + 2 * h_gas("H2O", T_INC)
                                                   - 2 * h_gas("O2", T_INC))
    h_a = sum(x * h_gas(k, T_INC) for k, x in AIR.items())
    # energy: m (h_m - hf_CH4) + a h_a = h_in - h0
    # O2: 0.21 a - demand - 2 DRE m = y (n0 + a + m)  (burning methane keeps the moles), so
    #     a (0.21 - y) - m (2 DRE + y) = y n0 + demand
    a11, a12, b1 = h_m - hf["CH4"], h_a, h_in - h0
    a21, a22, b2 = -(2 * DRE + Y_O2_INC), AIR["O2"] - Y_O2_INC, Y_O2_INC * n0 + demand
    det = a11 * a22 - a12 * a21
    m = (b1 * a22 - a12 * b2) / det
    a = (a11 * b2 - a21 * b1) / det
    if m < 0:
        raise SystemExit(f"the acid water burns without support fuel (m = {m:.2f} kmol/h): revisit D-016")
    # the organics' heat of combustion to gaseous water (lower heating value basis), for the print
    q_org = sum(DRE * acid.get(k, 0.0) * (hf[k] - sum(nu * hf[p] for p, nu in BURN[k].items() if p != "O2"))
                for k in ("AA", "HAC", "ACR", "ACH"))
    return {"ng": m, "air": a, "o2_demand": demand, "q_org_kw": q_org * KW,
            "ng_kg": m * mw["CH4"], "air_kg": a * sum(x * mw[k] for k, x in AIR.items())}


def reactor_duty() -> float:
    """kW the reactor's salt cooling raises as HP steam (energy stream Q3, from DWSIM)."""
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    q3 = next(s for s in fs["streams"] if s["id"] == "Q3")
    return abs(float(q3["state"]["design"]["duty"]["value"]))


def moles(stream, mw):
    """kmol/h of each component of a stream's design state."""
    d = stream["state"]["design"]
    flow = d["flow"]["value"]
    comp = d["composition"]
    vals = comp["values"]
    if comp["basis"] == "mole_fraction":
        mmean = sum(x * mw[k] for k, x in vals.items())
        return {k: flow * x / mmean for k, x in vals.items() if x > 0}
    return {k: flow * x / mw[k] for k, x in vals.items() if x > 0}


def value(stream, key):
    return stream["state"]["design"][key]["value"]


def props():
    cp, hvap = {}, {}
    for k in LIQUID:
        cp[k] = Chemical(CAS[k]).HeatCapacityLiquid(T_CP)      # J/(mol K) equals kJ/(kmol K)
    for k, t in (("H2O", 380.0), ("ACR", 326.0), ("ACH", 303.0)):
        hvap[k] = Chemical(CAS[k]).EnthalpyVaporization(t)     # J/mol equals kJ/kmol
    return cp, hvap


def h_liq(n, t, cp):
    """kJ/h of a liquid at t against the liquid at 298.15 K."""
    return sum(v * cp[k] for k, v in n.items() if k in cp) * (t - T0)


def saturation(n, t, p):
    """Water mole fraction of a gas against its saturation value at t, p (kPa(a))."""
    psat = Chemical(CAS["H2O"]).VaporPressure(t) / 1000.0
    total = sum(n.values())
    return n.get("H2O", 0.0) / total, psat / p


def main() -> None:
    s, mw = load()
    cp, hvap = props()
    n = {k: moles(v, mw) for k, v in s.items()}
    mass = {k: value(v, "flow") for k, v in s.items()}
    t = {k: v["state"]["design"]["temperature"]["value"] for k, v in s.items()
         if "temperature" in v["state"]["design"]}
    out: dict[str, dict] = {}

    # E-401: rich water S14 -> S15; lean water S16 -> S17
    q5 = (h_liq(n["S14"], t["S15"], cp) - h_liq(n["S14"], t["S14"], cp)) * KW
    c16 = sum(v * cp[k] for k, v in n["S16"].items() if k in cp)
    t17 = t["S16"] - q5 / KW / c16
    # E-402: S17 -> S18
    q8 = c16 * (t17 - t["S18"]) * KW

    # C-401: condenser on (1 + R) x the crude's vapour; the reboiler closes the balance
    d = n["S21"]
    lam_d = sum(v * hvap.get(k, hvap["ACR"]) for k, v in d.items())
    q7 = ((1 + REFLUX_C401) * lam_d + h_liq(d, T_TOP_C401, cp) - h_liq(d, t["S21"], cp)) * KW
    q6 = q7 + (h_liq(n["S16"], t["S16"], cp) + h_liq(d, t["S21"], cp)
               - h_liq(n["S15"], t["S15"], cp) - h_liq(n["S24"], t["S24"], cp)) * KW

    # C-402: the side draw's vapour at (1 + R) condensed at the top and cooled; the lights leave
    # as vapour (their latent heat taken by the reboiler); the reboiler closes the balance
    p = n["S23"]
    lam_p = sum(v * hvap.get(k, hvap["ACR"]) for k, v in p.items())
    lights = n["S22"]
    lam_l = sum(v * hvap.get(k, hvap["ACR"]) for k, v in lights.items())
    q10 = ((1 + REFLUX_C402) * lam_p + h_liq(p, T_TOP_C402, cp) - h_liq(p, t["S23"], cp)) * KW
    q9 = q10 + (h_liq(p, t["S23"], cp) + h_liq(lights, t["S22"], cp) + lam_l
                + h_liq(n["S24"], t["S24"], cp) - h_liq(n["S21"], t["S21"], cp)) * KW

    # pumps
    q11 = PUMP_ALLOWANCE * sum(mass[k] / RHO / 3600.0 * dp / PUMP_EFF for k, dp in PUMPS.items())

    # Steam (D-015): the HP steam the reactor raises (Q3, DWSIM) is let down and heats C-401's
    # reboiler and as much of C-402's as it covers, heat for heat (condensate returned to the
    # steam drum, losses neglected, ASSUMED); LP steam from the site makes up the rest (Q12).
    q3 = reactor_duty()
    if q3 < q6:
        raise SystemExit(f"the reactor's steam ({q3:.1f} kW) does not cover C-401's reboiler ({q6:.1f} kW)")
    q9_hp = min(q3 - q6, q9)
    q12 = q9 - q9_hp
    if q3 - q6 > q9:
        print(f"surplus HP steam {q3 - q6 - q9:.1f} kW: not modelled as an export (D-015)")

    # X-502 (D-016): the acid water S10 burnt at 850 C with natural gas
    inc = incinerator({k: v for k, v in n["S10"].items() if v > 0}, t["S10"], mw)

    out["S17"] = {"temperature": round(t17, 2)}
    for key, val in (("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8), ("Q9", q9_hp), ("Q10", q10),
                     ("Q11", q11), ("Q12", q12)):
        out[key] = {"duty": round(float(val), 1)}
    out["S28"] = {"flow": round(inc["ng_kg"], 2)}
    out["S29"] = {"flow": round(inc["air_kg"], 1)}
    for key, val in out.items():
        print(key, val)

    print("liquid heat capacities at 340 K, kJ/(kmol K):", {k: round(v, 1) for k, v in cp.items()})
    print("heats of vaporisation, kJ/kmol:", {k: round(v) for k, v in hvap.items()})
    # the quench gas at the quench overhead; the off-gas at the absorber top, where the lean
    # water enters (DWSIM's S11 is the adiabatic mix of gas and water, a little warmer)
    for sid, tt in (("S9", t["S9"]), ("S11", t["S19"])):
        y, ysat = saturation(n[sid], tt, value(s[sid], "pressure"))
        print(f"{sid}: water mole fraction {y:.5f}, saturation at {tt:.2f} K and "
              f"{value(s[sid], 'pressure'):.0f} kPa(a) {ysat:.5f}")
    prod = mass["S23"]
    print(f"product {prod:.1f} kg/h; per kg: reboiler heat {(q6 + q9) / prod:.4f} kWh "
          f"(C-401 {q6 / prod:.4f}, C-402 {q9 / prod:.4f}), of it the reactor's steam {q3 / prod:.4f} "
          f"and LP steam imported {q12 / prod:.4f} kWh; cooling {(q7 + q8 + q10) / prod:.4f} kWh, "
          f"pumps {q11 / prod:.5f} kWh")
    print(f"X-502: acid water {mass['S10']:.1f} kg/h, organics' heat of combustion (LHV) "
          f"{inc['q_org_kw']:.1f} kW; natural gas {inc['ng_kg']:.2f} kg/h "
          f"({inc['ng'] * 802584.0 * KW:.1f} kW LHV as methane), combustion air {inc['air_kg']:.1f} kg/h; "
          f"per kg of product: natural gas {inc['ng_kg'] / prod:.5f} kg, acid water {mass['S10'] / prod:.4f} kg")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
