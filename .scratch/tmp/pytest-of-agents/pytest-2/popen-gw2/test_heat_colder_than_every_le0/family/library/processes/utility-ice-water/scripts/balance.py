"""Design balance of utility-ice-water: ice water at 1 degC from a water-cooled ammonia chiller, 1000 kW of cold.

Run with `cheme run scripts/balance.py` in the process folder. It prints the design-case balance
and, with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (cheme process propagate): the refrigerant flows of the circuit
downstream of the tear (the suction gas), the make-up mixer and the leak split. This script
gives what core has no model for (DESIGN.md L-1, L-2): the ammonia states of the cycle (CoolProp
8.0.0, the Gao et al. 2020 equation of state), the compressor's electric power from a sourced
full-load efficiency (D-003), the circulating refrigerant, the condenser duty, the ice-water pump
(D-004) and the refrigerant make-up and leak (D-005). Every input is sourced (SRC-n) or ASSUMED
in DESIGN.md; nothing is read from a licensed source.

The efficiency (D-003) is found as utility-chiller finds its own: the ASHRAE 90.1 Path A
full-load minimum for a water-cooled positive-displacement chiller of 150 to 300 tons, 0.628
kW/ton at AHRI 550/590 rating conditions (US DOE FEMP's table, SRC-2), applies to a chiller of
any refrigerant. On the ammonia cycle at the rating conditions it gives the compressor's overall
efficiency (isentropic work over electric input), which the script applies to the cycle at this
design's temperatures.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from CoolProp.CoolProp import PropsSI

FLUID = "Ammonia"
T0 = 273.15  # K at 0 degC
TON = 3.516853  # kW per ton of refrigeration (12 000 Btu/h; 1 Btu = 1055.056 J, IT)

# --- design basis (D-002) ---------------------------------------------------------------------
Q_COLD = 1000.0       # kW of cold delivered to the consumers (the product), ASSUMED plant size
T_SUPPLY = 1.0        # degC ice-water supply (the product's level), ASSUMED (D-002)
T_RETURN = 6.0        # degC ice-water return, ASSUMED (5 K range)
T_CWS = 25.0          # degC cooling water supply (utility-cooling-tower's product level)
T_CWR = 35.0          # degC cooling water return (utility-cooling-tower's 25/35 degC)
HOURS = 8000.0        # h/a in operation, ASSUMED (a process-plant chiller)

# --- cycle (D-003) ----------------------------------------------------------------------------
APPROACH_EVAP = 3.0   # K, evaporating temperature below the leaving ice water, ASSUMED (plate evaporator)
APPROACH_COND = 2.0   # K, condensing temperature above the leaving cooling water, ASSUMED (as utility-chiller)
APPROACH_RATING = 2.0  # K, both approaches at the rating point, as utility-chiller's D-003
# AHRI 550/590 standard rating conditions of a water-cooled chiller: 44 degF leaving chilled
# water, 95 degF leaving condenser water (SRC-7 of utility-chiller)
T_CHWS_AHRI = (44.0 - 32.0) / 1.8  # 6.667 degC
T_CWR_AHRI = (95.0 - 32.0) / 1.8   # 35.0 degC
KW_PER_TON = 0.628    # SRC-2: ASHRAE 90.1 Path A full-load minimum, water-cooled positive displacement >= 150 and < 300 tons

# --- ice-water pump (D-004) -----------------------------------------------------------------------
DP_PUMP = 300.0       # kPa pump head: evaporator, headers and the consumers' exchangers, ASSUMED (as utility-chiller)
ETA_PUMP = 0.70       # pump and motor, ASSUMED; all its input counted as heat in the ice water

# --- refrigerant charge and losses (D-005, SRC-3: IPCC GPG 2000 defaults for chillers as
# tabulated in the GHG Protocol HFC tool: charge 10-2000 kg, lifetime 10-30 a, assembly 0.2-1 %
# of the initial charge, annual leakage 2-15 % of the initial charge per year, recycling 80-95 %
# of the remainder) --------------------------------------------------------------------------------
CHARGE_PER_KW = 0.10  # kg ammonia per kW of cold, ASSUMED (100 kg: inside SRC-3's 10-2000 kg)
LIFE = 20.0           # a, ASSUMED (inside SRC-3's 10-30 a)
ASSEMBLY = 0.005      # of the charge, lost once at installation, ASSUMED (inside SRC-3's 0.2-1 %)
LEAK = 0.05           # of the charge per year in operation, ASSUMED (lower half of SRC-3's 2-15 %)
RECOVERY = 0.90       # of the charge recovered at end of life, ASSUMED (inside SRC-3's 80-95 %)


def cycle(t_evap: float, t_cond: float) -> dict[str, float]:
    """A saturated single-stage cycle: saturated vapour at suction, saturated liquid leaving
    the condenser, isenthalpic expansion; kJ/kg and kPa."""
    te, tc = t_evap + T0, t_cond + T0
    p_e = PropsSI("P", "T", te, "Q", 1, FLUID)
    p_c = PropsSI("P", "T", tc, "Q", 0, FLUID)
    h1 = PropsSI("H", "T", te, "Q", 1, FLUID)
    s1 = PropsSI("S", "T", te, "Q", 1, FLUID)
    h2s = PropsSI("H", "P", p_c, "S", s1, FLUID)
    h3 = PropsSI("H", "T", tc, "Q", 0, FLUID)
    return {"p_e": p_e / 1e3, "p_c": p_c / 1e3, "h1": h1 / 1e3, "h2s": h2s / 1e3, "h3": h3 / 1e3,
            "q": (h1 - h3) / 1e3, "w_is": (h2s - h1) / 1e3}


def water(t: float) -> tuple[float, float]:
    """Liquid water's heat capacity (kJ/(kg K)) and density (kg/m3) at t degC and 3 bar, IAPWS-95 by CoolProp."""
    return PropsSI("C", "T", t + T0, "P", 3e5, "Water") / 1e3, PropsSI("D", "T", t + T0, "P", 3e5, "Water")


def design() -> dict[str, float]:
    r: dict[str, float] = {}
    # the compressor's overall efficiency from the rating at AHRI conditions, on the ammonia cycle
    rating = cycle(T_CHWS_AHRI - APPROACH_RATING, T_CWR_AHRI + APPROACH_RATING)
    cop_rating = TON / KW_PER_TON
    eta = rating["w_is"] / (rating["q"] / cop_rating)
    r["cop_rating"], r["eta_overall"], r["ratio_rating"] = cop_rating, eta, rating["p_c"] / rating["p_e"]
    # the design cycle at this plant's temperatures, with that efficiency
    t_evap, t_cond = T_SUPPLY - APPROACH_EVAP, T_CWR + APPROACH_COND
    c = cycle(t_evap, t_cond)
    w_el_specific = c["w_is"] / eta  # kJ/kg of refrigerant, electric input
    r["cop"] = c["q"] / w_el_specific
    r["carnot"] = (t_evap + T0) / (t_cond - t_evap)
    r["ratio"] = c["p_c"] / c["p_e"]
    # ice-water pump: its input ends as heat in the ice water, removed in the evaporator
    cp, rho = water((T_SUPPLY + T_RETURN) / 2)
    r["cp_water"], r["rho_water"] = cp, rho
    q_evap = Q_COLD
    for _ in range(50):
        m_w = q_evap / (cp * (T_RETURN - T_SUPPLY))  # kg/s
        w_pump = m_w / rho * DP_PUMP / ETA_PUMP      # kW
        q_evap = Q_COLD + w_pump
    r["m_water"], r["v_water"], r["w_pump"], r["q_evap"] = m_w * 3600, m_w / rho * 3600, w_pump, q_evap
    m_ref = q_evap / c["q"]  # kg/s of ammonia
    r["m_ref"] = m_ref * 3600
    r["w_comp"] = m_ref * w_el_specific
    # the whole electric input reaches the refrigerant or the screw's injected oil and leaves to the
    # cooling water at the condenser and the oil cooler, lumped (D-003)
    r["q_cond"] = q_evap + r["w_comp"]
    r["h2"] = c["h1"] + w_el_specific
    r["t2"] = PropsSI("T", "P", c["p_c"] * 1e3, "H", r["h2"] * 1e3, FLUID) - T0
    r["x4"] = PropsSI("Q", "P", c["p_e"] * 1e3, "H", c["h3"] * 1e3, FLUID)
    r.update({k: c[k] for k in ("p_e", "p_c", "h1", "h3")})
    r["t_evap"], r["t_cond"] = t_evap, t_cond
    # refrigerant losses, all replaced by make-up (D-005), per hour of operation
    charge = CHARGE_PER_KW * Q_COLD
    per_year = charge * (LEAK + ASSEMBLY / LIFE + (1 - RECOVERY) / LIFE)
    r["charge"], r["loss_per_year"] = charge, per_year
    r["makeup"] = per_year / HOURS  # kg/h
    r["leak_split"] = r["makeup"] / (r["m_ref"] + r["makeup"])
    # first law of the plant: power in = cold out + condenser heat out (with signs: cold is heat in)
    r["first_law"] = r["q_cond"] - (Q_COLD + r["w_pump"] + r["w_comp"])
    return r


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (the library's balance-output contract, ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    r = design()
    for k, v in r.items():
        print(f"{k:>14}: {v:.6g}")
    print(f"{'kWh el/kWh cold (compressor)':>30}: {r['w_comp'] / Q_COLD:.5f}")
    print(f"{'kWh el/kWh cold (with pump)':>30}: {(r['w_comp'] + r['w_pump']) / Q_COLD:.5f}")
    print(f"{'kg NH3 per MWh cold':>30}: {r['makeup'] / Q_COLD * 1000:.6f}")
    write_balance_output({"design": {
        "S1": {"flow": round(r["m_ref"], 1), "pressure": round(r["p_e"], 3)},
        "S2": {"temperature": round(r["t2"] + T0, 3), "pressure": round(r["p_c"], 3)},
        "S3": {"pressure": round(r["p_c"], 3)},
        "S6": {"pressure": round(r["p_e"], 3), "phase": "two-phase"},
        "S7": {"flow": round(r["makeup"], 7)},
        "E1": {"duty": round(r["w_comp"], 3)},
        "E2": {"duty": round(r["w_pump"], 3)},
        "E4": {"duty": round(r["q_cond"], 3)},
    }})


if __name__ == "__main__":
    main()
