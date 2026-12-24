"""Design balance of utility-cooling-tower: an open recirculating cooling water system with a
mechanical-draught wet cooling tower, 25 degC supply and 35 degC return.

Run with `cheme run scripts/balance.py` in the process folder. It prints the balance of the
design case and, with the environment variable BALANCE_OUTPUT set, writes every value
process/flowsheet.yaml cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (`cheme process propagate --fill`): the circulating pump's and the
users' pass-through flows. This script gives what core has no model for (DESIGN.md L-1): the
water states (IAPWS-95) and the humid air (ASHRAE RP-1485), both through CoolProp 8.0.0; the
tower's heat and water balance with the air flow, evaporation, drift and blowdown (D-003 to
D-005); and the pump and fan powers (D-006). Every input is sourced (SRC-n) or ASSUMED in
DESIGN.md.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from CoolProp.CoolProp import HAPropsSI, PropsSI

# --- design basis (D-002) ------------------------------------------------------------------
Q = 10_000.0          # kW heat taken from the users (the service), ASSUMED size (D-002)
T_SUPPLY = 298.15     # K, 25 degC supply, as the Tier 1 dataset and asu-1 (D-002)
T_RETURN = 308.15     # K, 35 degC return: a 10 K range, the BREF's reference (SRC-1, D-002)
P_RETURN = 250.0      # kPa(a) at the tower inlet header, ASSUMED (D-006)
DP_PUMP = 450.0       # kPa, circulating pump: SRC-1's 4.5 bar of a tower system (D-006)
ETA_PUMP = 0.75       # SRC-1 section 3.2.2: pumping efficiency 75 % (D-006)
FAN = 0.005           # kWe per kWth: SRC-1 Table 3.2, open wet tower fans 5 kWe/MWth a year (15 while running, 4 months a year) (D-006)
T_AMB, RH_AMB = 293.15, 0.60   # ambient design state, ASSUMED (D-003)
T_AIR_OUT = 303.15    # air leaving saturated at 30 degC, ASSUMED, 5 K below the return (D-003)
P_ATM = 101.325       # kPa
CYCLES = 3.0          # cycles of concentration, SRC-1 Table 3.3: 2 to 4 for an open wet tower, mid (D-004)
DRIFT = 0.0001        # of the circulating water: SRC-1 BAT, below 0.01 % with drift eliminators (D-005)
T_MU = 288.15         # K, raw-water make-up, ASSUMED as the Tier 1 dataset (D-004)
P_MU = 300.0          # kPa(a), make-up supply, ASSUMED (D-004)


def h_w(t: float, p: float) -> float:
    """kJ/kg of liquid water, IAPWS-95."""
    return PropsSI("H", "T", t, "P", p * 1000.0, "Water") / 1000.0


def main() -> None:
    p_supply = P_RETURN + DP_PUMP - 100.0  # users' exchangers and piping take 100 kPa, ASSUMED (D-006)
    h_sup = h_w(T_SUPPLY, P_RETURN)        # at the basin (pump suction)
    h_ret = h_w(T_RETURN, P_RETURN)
    h_mu = h_w(T_MU, P_MU)
    m_circ = Q * 3600.0 / (h_ret - h_sup)  # kg/h circulating
    rho = PropsSI("D", "T", T_SUPPLY, "P", P_RETURN * 1000.0, "Water")
    w_pump = m_circ / rho * DP_PUMP / ETA_PUMP / 3600.0  # kW
    w_fan = FAN * Q
    # humid air (ASHRAE RP-1485), per kg dry air
    h_in = HAPropsSI("H", "T", T_AMB, "P", P_ATM * 1000.0, "R", RH_AMB) / 1000.0
    w_in = HAPropsSI("W", "T", T_AMB, "P", P_ATM * 1000.0, "R", RH_AMB)
    v_in = HAPropsSI("V", "T", T_AMB, "P", P_ATM * 1000.0, "R", RH_AMB)
    h_out = HAPropsSI("H", "T", T_AIR_OUT, "P", P_ATM * 1000.0, "R", 1.0) / 1000.0
    w_out = HAPropsSI("W", "T", T_AIR_OUT, "P", P_ATM * 1000.0, "R", 1.0)
    # the tower and basin: heat in with the warm water (the users' Q and the pump's work, which
    # ends up in the water), make-up in; air out, blowdown and drift out at the basin's 25 degC.
    # evaporation E = G (w_out - w_in); blowdown + drift = E / (cycles - 1); make-up = E + B + D
    m_drift = DRIFT * m_circ
    e_per_g = w_out - w_in
    # Q + W_pump + m_mu h_mu = G (h_out - h_in) + (B + D) h_sup
    a = (h_out - h_in) + e_per_g / (CYCLES - 1.0) * h_sup - e_per_g * CYCLES / (CYCLES - 1.0) * h_mu
    g = (Q + w_pump) * 3600.0 / a  # kg/h dry air
    m_evap = g * e_per_g
    m_bd_drift = m_evap / (CYCLES - 1.0)
    m_bd = m_bd_drift - m_drift
    m_mu = m_evap + m_bd_drift
    v_air = g * v_in / 3600.0  # m3/s of ambient air at the fan inlet
    dp_fan_implied = w_fan * 1000.0 * 0.6 / v_air  # Pa at an ASSUMED 0.6 fan efficiency

    per = 1.0 / Q  # per kWh rejected (kg/h / kW = kg/kWh)
    print(f"h: supply {h_sup:.3f}, return {h_ret:.3f}, make-up {h_mu:.3f} kJ/kg; air in {h_in:.4f} out {h_out:.4f} kJ/kg da, w {w_in:.6f} -> {w_out:.6f}")
    print(f"circulating {m_circ:.1f} kg/h ({m_circ / rho:.2f} m3/h, {m_circ / rho / Q * 1000:.2f} m3/h per MWth)")
    print(f"dry air {g:.1f} kg/h ({v_air:.2f} m3/s); evaporation {m_evap:.2f}, drift {m_drift:.3f}, blowdown {m_bd:.2f}, make-up {m_mu:.2f} kg/h")
    print(f"per kWh: evaporation {m_evap * per:.4f}, drift {m_drift * per:.5f}, blowdown {m_bd * per:.4f}, make-up {m_mu * per:.4f} kg")
    print(f"evaporation {m_evap / m_circ * 100:.3f} % of circulation per {T_RETURN - T_SUPPLY:.0f} K (SRC-1: 1.8 %)")
    print(f"make-up {m_mu / 1000 / Q * 1000:.3f} m3/h per MWth (SRC-1 Table 3.3: 2)")
    print(f"pump {w_pump:.2f} kW ({w_pump / Q * 1000:.2f} kWe/MWth; SRC-1 15, 13-17), fan {w_fan:.2f} kW (SRC-1 Table 3.2: 5; 15 running gives {dp_fan_implied * 3:.0f} Pa at 0.6)")
    print(f"electricity {(w_pump + w_fan) * per:.5f} kWh per kWh ({(w_pump + w_fan) * per * 1000:.2f} kWh/MWh)")
    print(f"heat to air {g * (h_out - h_in) / 3600:.1f} kW: latent share {m_evap * 2430.0 / 3600 / (g * (h_out - h_in) / 3600) * 100:.1f} % (at about 2430 kJ/kg)")

    r = lambda v, n=1: round(v, n)  # noqa: E731
    design = {
        "S1": {"flow": r(m_circ), "temperature": T_SUPPLY},
        "S3": {"temperature": T_RETURN},
        "S4": {"flow": r(m_mu, 2)},
        "S5": {"flow": r(m_evap, 2)},
        "S6": {"flow": r(m_drift, 3)},
        "S7": {"flow": r(m_bd, 2)},
        "Q3": {"duty": r(w_pump, 2)},
        "Q4": {"duty": r(w_fan, 2)},
    }
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": design}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    _ = p_supply


if __name__ == "__main__":
    main()
