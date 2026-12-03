"""What core cannot calculate in the aqueous ammonia plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
ammonia feed for 20 kt/a, the water for 25.0 wt% NH3 and the tank's breathing air (design
specifications), the cooled circulation of the absorber (split X101), the storage tank T101 and
the vent scrubber C101 (component separators) and the two recycles (tears S10 and S14). This
script gives what core has no model for:

1. the shares of the two component separators and the breathing air, from the phase
   equilibrium (printed; the flowsheet takes them as assumed values citing this script):
   - T-101 breathes out, when it fills, its own volume of vapour in equilibrium with the
     25 wt% product at 303.15 K and the tank's pressure, and breathes in air when it is
     emptied: the air drawn in is the vapour's non-condensable part less the feed's inerts;
   - C-101 is two theoretical stages of the whole make-up water against that vapour, on
     Henry's law for the dilute liquor (Sander 2023);
2. the temperatures of the absorber's outlet (adiabatic mixing with the heat of solution), of
   the pumps' outlets, of the scrubber liquor and of the tank's liquid;
3. the duty of the absorber cooler E-101 (Q1) and the pumps' power (W1 to W4).

Phase equilibrium (constants from scripts/vle_basis.py, teqp 0.23.2): Tillner-Roth and Friend
(1998), IAPWS G4-01 (2001). Heat of solution: the NBS tables (Wagman et al. 1982, Table 18:N),
the enthalpy of formation of NH3 in n H2O through its rows at n = 1, 2 and 5 by
c + a / (n + b) (DESIGN.md D-006). Liquid ammonia: Gao et al. (2020) in CoolProp 8.0.0;
the solution's heat capacity and density: CoolProp's INCOMP::MAM (Melinder 2010). Reference
state: NH3 ideal gas and liquid water at 298.15 K.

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
R = 8.314462618  # J/(mol K)
M = {"NH3": 17.031, "H2O": 18.015, "CH4": 16.043, "AR": 39.948, "N2": 28.014, "O2": 31.998}

# NBS tables (Wagman et al. 1982), Table 18:N p. 2-64: enthalpy of formation at 298.15 K, kJ/mol
H_F_GAS = -46.11  # NH3, ideal gas
H_F_ROWS = {1.0: -75.358, 2.0: -77.655, 5.0: -79.266}  # NH3 in n H2O (rows read by the Tier 0 entry)

# Tillner-Roth and Friend (IAPWS G4-01) in teqp 0.23.2, scripts/vle_basis.py: 25 wt% at 303.15 K
T_TANK = 303.15  # K, the product into storage (D-002)
P_BUBBLE_TANK = 75.90  # kPa(a), the product's bubble pressure at T_TANK
Y_NH3_TANK = 0.96419  # the bubble vapour's NH3 mole fraction
RHO_PRODUCT = 903.9  # kg/m3, liquid at T_TANK

# Henry's law for NH3 in water: Sander (2023), first entry (Burkholder et al. 2019)
H_CP_298 = 0.59  # mol/(m3 Pa) at 298.15 K
H_CP_DLN = 4200.0  # K, d ln Hcp / d(1/T)

# design choices (DESIGN.md), ASSUMED unless a source is named
P_TANK = 102.3  # kPa(a): T-101 about 1 kPa above the atmosphere, the scrubber's pressure drop (D-007)
P_ATM = 101.325
T_SCRUB_WATER = 298.15  # K, the demineralised water to C-101's top (D-003)
SCRUBBER_STAGES = 2  # theoretical stages of C-101 (D-007)
PUMP_EFF = 0.5  # small centrifugal pumps, wire to fluid (D-008; the Tier 0 entry's value)
X_INERT = 9.38756e-05 + 9.40e-05  # CH4 + AR (with H2 and N2) per mol of feed, ammonia-1 S60 (D-003)
AIR = {"N2": 0.78084, "O2": 0.20946, "AR": 0.0097}  # dry air, mole fractions (D-007)
DP = {"P101": 340.0, "P102": 100.0, "P103": 346.7, "P104": 297.7}  # pressure rises, kPa (D-008)


def h_f_solution(n: float) -> float:
    """Enthalpy of formation of NH3 in n mol H2O, kJ/mol NH3: c + a / (n + b) through the three
    NBS rows (exact at n = 1, 2, 5; c is the infinite-dilution limit)."""
    (n1, h1), (n2, h2), (n3, h3) = sorted(H_F_ROWS.items())
    # solve h_i = c + a / (n_i + b) for a, b, c (closed form through the differences)
    d12, d23 = h1 - h2, h2 - h3
    # d12 / d23 = [(n2 - n1) / ((n1 + b)(n2 + b))] / [(n3 - n2) / ((n2 + b)(n3 + b))]
    k = d12 / d23 * (n3 - n2) / (n2 - n1)  # = (n3 + b) / (n1 + b)
    b = (n3 - k * n1) / (k - 1.0)
    a = d12 * (n1 + b) * (n2 + b) / (n2 - n1)
    c = h1 - a / (n1 + b)
    return c + a / (n + b)


def dh_solution(n: float) -> float:
    """Heat of solution of NH3 (ideal gas, 298.15 K) to n mol H2O, kJ/mol (negative: released)."""
    return h_f_solution(n) - H_F_GAS


def cp_solution(w: float, t: float) -> float:
    """Specific heat capacity of aqueous ammonia, kJ/(kg K): CoolProp INCOMP::MAM (0 to 30 wt%,
    to 303.15 K; held at 303.15 K above)."""
    import CoolProp.CoolProp as CP

    return CP.PropsSI("C", "T", min(t, 303.15), "P", 3e5, f"INCOMP::MAM[{max(w, 0.0):.6f}]") / 1000.0


def h_nh3_liquid(t: float, p_kpa: float) -> float:
    """Liquid ammonia at t, p less the ideal gas at 298.15 K, kJ/mol (CoolProp 8.0.0, Gao et al. 2020)."""
    import CoolProp.CoolProp as CP

    h_ig = CP.PropsSI("Hmolar", "T", T0, "P", 1e-3, "Ammonia")
    return (CP.PropsSI("Hmolar", "T", t, "P", p_kpa * 1000.0, "Ammonia") - h_ig) / 1000.0


def p_water(t: float) -> float:
    """Vapour pressure of water, kPa (IAPWS-95 in CoolProp)."""
    import CoolProp.CoolProp as CP

    return CP.PropsSI("P", "T", t, "Q", 0, "Water") / 1000.0


def henry_m(t: float, p_kpa: float) -> float:
    """Slope m = y / x of NH3 over dilute aqueous solution (Henry's law, activity coefficient 1)."""
    h = H_CP_298 * math.exp(H_CP_DLN * (1.0 / t - 1.0 / T0))  # mol/(m3 Pa)
    c_water = 997.0 / M["H2O"] * 1000.0  # mol/m3
    return c_water / (h * p_kpa * 1000.0)


def shares() -> dict[str, float]:
    """The separators' shares and the breathing air per kg of product (scale-free)."""
    # per tonne of product (25.0 wt% NH3), mol
    nh3_p = 250.0e3 / M["NH3"]
    w_p = 750.0e3 / M["H2O"]
    gas = P_TANK * 1000.0 * (1000.0 / RHO_PRODUCT) / (R * T_TANK)  # mol displaced per t
    p_nh3 = P_BUBBLE_TANK * Y_NH3_TANK
    p_h2o = P_BUBBLE_TANK * (1.0 - Y_NH3_TANK)
    v_nh3 = gas * p_nh3 / P_TANK
    v_h2o = gas * p_h2o / P_TANK
    noncond = gas - v_nh3 - v_h2o
    inerts = nh3_p * X_INERT / (1.0 - X_INERT)
    air = noncond - inerts
    m_air = sum(x * M[c] for c, x in AIR.items())
    # T-101: shares of its inlet (product plus what it breathes out) that leave as vapour
    r_nh3 = v_nh3 / (nh3_p + v_nh3)
    r_h2o = v_h2o / (w_p + v_h2o)
    # C-101: the vent leaves saturated with water at the water's temperature; two stages
    y_w = p_water(T_SCRUB_WATER) / P_ATM
    vent_h2o = noncond * y_w / (1.0 - y_w)
    water_in = w_p + vent_h2o  # the make-up water: the product's water and the vent's
    liq_h2o = water_in + v_h2o - vent_h2o
    t_liquor = T_SCRUB_WATER  # the liquor warms by a few tenths of a kelvin (printed in main)
    m_slope = henry_m(t_liquor, P_ATM)
    # bottom stage: its liquid carries (almost) all the NH3; the gas leaving it is in equilibrium
    x1 = v_nh3 / (liq_h2o + v_nh3)
    y1 = m_slope * x1
    ratio1 = y1 / (1.0 - y1)  # mol NH3 per mol of carrier gas
    a_factor = (water_in / 1.0) / (m_slope * noncond)  # L / (m G) on the carrier
    ratio = ratio1
    for _ in range(SCRUBBER_STAGES - 1):
        ratio = ratio / (1.0 + a_factor)
    vent_nh3 = ratio * noncond
    return {
        "air_kg_per_kg": air * m_air / 1e6,
        "t101_vap_NH3": r_nh3,
        "t101_vap_H2O": r_h2o,
        "c101_top_NH3": vent_nh3 / v_nh3,
        "c101_top_H2O": vent_h2o / (water_in + v_h2o),
        "gas_mol_per_t": gas,
        "v_nh3_mol_per_t": v_nh3,
        "noncond_mol_per_t": noncond,
        "inerts_mol_per_t": inerts,
        "air_mol_per_t": air,
        "vent_nh3_mol_per_t": vent_nh3,
        "absorption_factor": a_factor,
        "y_bottom_stage": y1,
    }


# ---------------------------------------------------------------- the flowsheet's streams
def load():
    return yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))


def kmol(state: dict) -> dict[str, float]:
    """Component flows, kmol/h, of a propagated stream (flow in kg/h)."""
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * M[c] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / M[c] for c, v in x.items()}


def h_liquid(n: dict[str, float], t: float) -> float:
    """Enthalpy of an aqueous ammonia stream, kW, relative to NH3 ideal gas and liquid water at
    298.15 K: the heat of solution of its NH3 at its dilution and its sensible heat. Dissolved
    inerts (ppm) are left out."""
    a, w = n.get("NH3", 0.0), n.get("H2O", 0.0)
    mass = a * M["NH3"] + w * M["H2O"]  # kg/h
    wf = a * M["NH3"] / mass
    h_sol = a * 1000.0 * dh_solution(w / a) if a > 0 else 0.0  # kJ/h
    return (h_sol + mass * cp_solution(wf, 0.5 * (t + T0)) * (t - T0)) / 3600.0


def main() -> None:
    from scipy.optimize import brentq

    sh = shares()
    print("shares and breathing (per t of product):")
    for k, v in sh.items():
        print(f"  {k}: {v:.6g}")

    fs = load()
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s) for sid, s in st.items()}
    mass = {sid: s["flow"]["value"] for sid, s in st.items()}
    temp = {sid: s["temperature"]["value"] for sid, s in st.items()}
    out: dict[str, dict] = {}

    def rho_of(sid: str) -> float:
        import CoolProp.CoolProp as CP

        if sid in ("S1",):
            return CP.PropsSI("D", "T", temp[sid], "P", 110e3, "Ammonia")
        a, w = n[sid].get("NH3", 0.0), n[sid].get("H2O", 0.0)
        wf = a * M["NH3"] / (a * M["NH3"] + w * M["H2O"])
        return CP.PropsSI("D", "T", min(temp[sid], 303.15), "P", 3e5, f"INCOMP::MAM[{wf:.6f}]")

    def pump(sid: str, tag: str) -> float:
        return mass[sid] / 3600.0 / rho_of(sid) * DP[tag] / PUMP_EFF  # kW

    w1, w2, w3 = pump("S1", "P101"), pump("S9", "P102"), pump("S5", "P103")

    # P-101: liquid ammonia, its work heats the liquid (all of it, conservative)
    import CoolProp.CoolProp as CP

    nh3 = n["S1"]["NH3"] * 1000.0 / 3600.0  # mol/s
    h1 = h_nh3_liquid(temp["S1"], 110.0)
    cp_l = CP.PropsSI("Cpmolar", "T", temp["S1"], "P", 110e3, "Ammonia") / 1000.0  # kJ/(mol K)
    t2 = temp["S1"] + w1 / (nh3 * cp_l)
    out["S2"] = {"temperature": round(t2, 2)}

    # C-101: the liquor (make-up water S3 with the tank vapour's NH3 and water); the vapour's NH3
    # dissolves at infinite dilution (c of the fit), its water condenses; the vent leaves at the
    # water's temperature. Its temperature rise is small; it is solved here.
    v_nh3 = n["S14"].get("NH3", 0.0) - n["S15"].get("NH3", 0.0)  # kmol/h absorbed
    v_h2o = n["S14"].get("H2O", 0.0) - n["S15"].get("H2O", 0.0)  # kmol/h condensed (net)
    q_abs = -v_nh3 * 1000.0 * dh_solution(1e6) / 3600.0  # kW released
    hvap_w = 43.99  # kJ/mol at 298.15 K (IAPWS-95)
    q_cond = v_h2o * 1000.0 * hvap_w / 3600.0
    # the gas enters at the tank's temperature and leaves at the water's: small, counted
    cp_gas = 0.035  # kJ/(mol K), mostly NH3 vapour, ASSUMED
    q_gas = sum(n["S14"].values()) * 1000.0 * cp_gas * (temp["S14"] - T_SCRUB_WATER) / 3600.0
    cp_w = cp_solution(0.0, T0)
    t5 = T_SCRUB_WATER + (q_abs + q_cond + q_gas) / (mass["S5"] / 3600.0 * cp_w)
    out["S5"] = {"temperature": round(t5, 2)}
    t6 = t5 + w3 / (mass["S5"] / 3600.0 * cp_w)
    out["S6"] = {"temperature": round(t6, 2)}

    # P-102: the circulated liquor
    cp_p = cp_solution(0.25, temp["S9"])
    t10 = temp["S9"] + w2 / (mass["S9"] / 3600.0 * cp_p)
    out["S10"] = {"temperature": round(t10, 2)}

    # A-101 (M101): adiabatic; the outlet's enthalpy is the inlets'
    h_in = nh3 * (h1 * 1.0) + w1 + h_liquid(n["S6"], t6) + h_liquid(n["S10"], t10)
    t7 = brentq(lambda t: h_liquid(n["S7"], t) - h_in, 280.0, 380.0)
    out["S7"] = {"temperature": round(t7, 2)}

    # E-101: S7 cooled to S8
    q1 = h_liquid(n["S7"], t7) - h_liquid(n["S8"], temp["S8"])
    out["Q1"] = {"duty": round(q1, 2)}

    # T-101: its vapour (NH3 desorbed, water evaporated) cools the liquid; adiabatic, ASSUMED
    d_nh3 = n["S14"].get("NH3", 0.0)
    d_h2o = n["S14"].get("H2O", 0.0)
    q_evap = (d_nh3 * 1000.0 * -dh_solution(n["S11"]["H2O"] / n["S11"]["NH3"]) + d_h2o * 1000.0 * hvap_w) / 3600.0
    t12 = temp["S11"] - q_evap / (mass["S12"] / 3600.0 * cp_solution(0.25, temp["S11"]))
    out["S12"] = {"temperature": round(t12, 2)}
    w4 = pump("S12", "P104")
    t13 = t12 + w4 / (mass["S12"] / 3600.0 * cp_solution(0.25, t12))
    out["S13"] = {"temperature": round(t13, 2)}

    for key, value in (("W1", w1), ("W2", w2), ("W3", w3), ("W4", w4)):
        out[key] = {"duty": round(value, 3)}

    for k, v in out.items():
        print(k, v)

    product = mass["S13"]
    a13 = n["S13"]["NH3"]
    n_w = n["S13"]["H2O"] / a13
    print(f"heat of solution at the product's {n_w:.4f} mol H2O/mol NH3: {dh_solution(n_w):.3f} kJ/mol "
          f"(fit's infinite-dilution limit {h_f_solution(1e9):.2f} kJ/mol; NBS ao -80.29)")
    print(f"liquid NH3 feed relative to the ideal gas at 298.15 K: {h1:.3f} kJ/mol")
    print(f"per t of product: E-101 {q1 / product * 1000.0:.2f} kWh, electricity "
          f"{(w1 + w2 + w3 + w4) / product * 1000.0:.3f} kWh, NH3 {mass['S1'] / product:.5f} t, "
          f"water {mass['S3'] / product:.5f} t")
    # the whole plant's energy balance as a check: feeds + work = products + Q1
    vent = st["S15"]
    print(f"vent: {mass['S15'] / product * 1000.0:.2f} kg/t; " + ", ".join(
        f"{c} {v * M[c] / mass['S13'] * 1e6:.4g} g/t" for c, v in n["S15"].items()))
    h_feeds = nh3 * h1 + 0.0  # water and air at 298.15 K
    h_prod = h_liquid(n["S13"], t13)
    resid = h_feeds + (w1 + w2 + w3 + w4) - h_prod - q1
    print(f"plant energy balance residual (feeds + work - product - Q1): {resid:.3f} kW "
          f"(the vent's water vapour and the inerts' sensible heat are left out)")
    _ = vent

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    import sys

    if "--shares" in sys.argv:
        for k, v in shares().items():
            print(f"{k}: {v:.8g}")
    else:
        main()
