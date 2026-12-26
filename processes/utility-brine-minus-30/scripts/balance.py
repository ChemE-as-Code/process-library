"""Design balance of utility-brine-minus-30: glycol brine at -30 degC from a two-stage ammonia plant, 1000 kW of cold.

Run with `cheme run scripts/balance.py` in the process folder. It prints the design-case balance
and, with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (cheme process propagate): the refrigerant flows of the circuit
downstream of the tear (the intercooler's content), the make-up mixer, the leak split and the
intercooler's vapour/liquid split. This script gives what core has no model for (DESIGN.md L-1,
L-2): the ammonia states of the two-stage cycle with an open flash intercooler (CoolProp 8.0.0,
the reference equation of state of Gao et al.), the compressors' electric power from a corrected
full-load efficiency (D-003), the circulating refrigerant of each stage, the condenser duty, the
brine pump (D-004, the glycol's properties from CoolProp's incompressible-fluid model MEG) and
the refrigerant make-up and leak (D-005). Every input is sourced (SRC-n) or ASSUMED in DESIGN.md;
nothing is read from a licensed source.

The efficiency (D-003) is found as utility-chiller and utility-ice-water find theirs: the ASHRAE
90.1 Path A full-load minimum for a water-cooled positive-displacement chiller of 150 to 300
tons, 0.628 kW/ton at AHRI 550/590 rating conditions (US DOE FEMP's table, SRC-2), applies to a
chiller of any refrigerant; on the ammonia cycle at the rating conditions it gives the
compressor's overall efficiency (isentropic work over electric input). Each stage here works
across a pressure ratio of 3.92. Apply the ASSUMED fixed-volume undercompression correction
from D-003 to the rating efficiency.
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
T_SUPPLY = -30.0      # degC brine supply (the product's level), ASSUMED (D-002)
T_RETURN = -25.0      # degC brine return, ASSUMED (5 K range)
GLYCOL = 0.55       # mass fraction of ethylene glycol in the brine, ASSUMED (D-004: freezes below the evaporating temperature)
T_CWS = 25.0          # degC cooling water supply (utility-cooling-tower's product level)
T_CWR = 35.0          # degC cooling water return (utility-cooling-tower's 25/35 degC)
HOURS = 8000.0        # h/a in operation, ASSUMED (a process-plant refrigeration unit)

# --- cycle (D-003) ----------------------------------------------------------------------------
APPROACH_EVAP = 5.0   # K, evaporating temperature below the leaving brine, ASSUMED (flooded shell-and-tube, viscous brine)
APPROACH_COND = 2.0   # K, condensing temperature above the leaving cooling water, ASSUMED (as utility-chiller)
APPROACH_RATING = 2.0  # K, both approaches at the rating point, as utility-chiller's D-003
# AHRI 550/590 standard rating conditions of a water-cooled chiller: 44 degF leaving chilled
# water, 95 degF leaving condenser water (SRC-7 of utility-chiller)
T_CHWS_AHRI = (44.0 - 32.0) / 1.8  # 6.667 degC
T_CWR_AHRI = (95.0 - 32.0) / 1.8   # 35.0 degC
KW_PER_TON = 0.628    # SRC-2: ASHRAE 90.1 Path A full-load minimum, water-cooled positive displacement >= 150 and < 300 tons

# --- brine pump (D-004) -------------------------------------------------------------------------
DP_PUMP = 300.0       # kPa pump head: evaporator, headers and the consumers' exchangers, ASSUMED (as utility-chiller)
ETA_PUMP = 0.70       # pump and motor, ASSUMED; all its input counted as heat in the brine

# --- refrigerant charge and losses (D-005, SRC-3: IPCC GPG 2000 defaults for industrial
# refrigeration including food processing and cold storage, as tabulated in the GHG Protocol HFC
# tool: charge 10-10 000 kg, lifetime 10-20 a, assembly 0.5-3 % of the initial charge, annual
# leakage 7-25 % of the initial charge per year, recycling 80-90 % of the remainder) ------------
CHARGE_PER_KW = 0.20  # kg ammonia per kW of cold, ASSUMED (200 kg: inside SRC-3's 10-10 000 kg)
LIFE = 20.0           # a, ASSUMED (the top of SRC-3's 10-20 a)
ASSEMBLY = 0.01       # of the charge, lost once at installation, ASSUMED (inside SRC-3's 0.5-3 %)
LEAK = 0.07           # of the charge per year in operation, ASSUMED (the bottom of SRC-3's 7-25 %)
RECOVERY = 0.85       # of the charge recovered at end of life, ASSUMED (inside SRC-3's 80-90 %)


def sat(t: float) -> dict[str, float]:
    """Saturation state of ammonia at t degC: kPa, kJ/kg, J/(kg K)."""
    tk = t + T0
    return {"p": PropsSI("P", "T", tk, "Q", 1, FLUID) / 1e3, "hv": PropsSI("H", "T", tk, "Q", 1, FLUID) / 1e3,
            "hl": PropsSI("H", "T", tk, "Q", 0, FLUID) / 1e3, "s": PropsSI("S", "T", tk, "Q", 1, FLUID)}


def h_isentropic(s: float, p_kpa: float) -> float:
    return PropsSI("H", "P", p_kpa * 1e3, "S", s, FLUID) / 1e3


def efficiency() -> tuple[float, float, float]:
    """The overall compressor efficiency from the rating: a saturated single-stage ammonia cycle
    at the AHRI temperatures with the rating's approaches gives COP = 3.516853 / 0.628."""
    e, c = sat(T_CHWS_AHRI - APPROACH_RATING), sat(T_CWR_AHRI + APPROACH_RATING)
    q, w_is = e["hv"] - c["hl"], h_isentropic(e["s"], c["p"]) - e["hv"]
    cop = TON / KW_PER_TON
    return w_is / (q / cop), cop, c["p"] / e["p"]


def phase(x: float) -> str:
    """The flowsheet's phase word for a vapour quality after a throttling valve."""
    return "two-phase" if 0.0 < x < 1.0 else ("liquid" if x <= 0.0 else "vapor")


def brine(t: float) -> tuple[float, float, float]:
    """The glycol brine's heat capacity (kJ/(kg K)), density (kg/m3) and freezing point (degC) at t degC, 3 bar."""
    fluid = f"INCOMP::MEG[{GLYCOL}]"
    return (PropsSI("C", "T", t + T0, "P", 3e5, fluid) / 1e3, PropsSI("D", "T", t + T0, "P", 3e5, fluid),
            PropsSI("T_freeze", "T", t + T0, "P", 3e5, fluid) - T0)


def design() -> dict[str, float]:
    r: dict[str, float] = {}
    eta, cop_rating, ratio_rating = efficiency()
    t_evap, t_cond = T_SUPPLY - APPROACH_EVAP, T_CWR + APPROACH_COND
    e, c = sat(t_evap), sat(t_cond)
    # intermediate pressure at the geometric mean: equal pressure ratios of the two stages
    p_i = (e["p"] * c["p"]) ** 0.5
    # Ideal gas, fixed port opening at the rating ratio (D-003).
    k = 1.30  # ASSUMED effective isentropic exponent
    a = (k - 1) / k
    ratio = p_i / e["p"]
    matched = (ratio**a - 1) / a
    fixed = (ratio_rating**a - 1) / a + (ratio - ratio_rating) / ratio_rating**(1 / k)
    eta *= matched / fixed
    r["eta_overall"], r["cop_rating"], r["ratio_rating"] = eta, cop_rating, ratio_rating
    t_i = PropsSI("T", "P", p_i * 1e3, "Q", 1, FLUID) - T0
    i = sat(t_i)
    r.update({"t_evap": t_evap, "t_cond": t_cond, "t_int": t_i, "p_e": e["p"], "p_i": p_i, "p_c": c["p"],
              "ratio_low": p_i / e["p"], "ratio_high": c["p"] / p_i})
    # brine pump: its input ends as heat in the brine, removed in the evaporator
    cp, rho, t_freeze = brine((T_SUPPLY + T_RETURN) / 2)
    r["cp_brine"], r["rho_brine"], r["t_freeze"] = cp, rho, t_freeze
    q_evap = Q_COLD
    for _ in range(50):
        m_b = q_evap / (cp * (T_RETURN - T_SUPPLY))  # kg/s
        w_pump = m_b / rho * DP_PUMP / ETA_PUMP      # kW
        q_evap = Q_COLD + w_pump
    r["m_brine"], r["v_brine"], r["w_pump"], r["q_evap"] = m_b * 3600, m_b / rho * 3600, w_pump, q_evap
    # low stage: saturated liquid from the intercooler expanded to the evaporator, saturated vapour at suction
    m_low = q_evap / (e["hv"] - i["hl"])  # kg/s
    w_low = (h_isentropic(e["s"], p_i) - e["hv"]) / eta  # kJ/kg, electric input
    h_low_out = e["hv"] + w_low  # the whole input in the gas (oil cooling lumped with the intercooler, D-003)
    # open flash intercooler: the low-stage gas is desuperheated and the condensate flashed to p_i
    m_high = m_low * (h_low_out - i["hl"]) / (i["hv"] - c["hl"])
    w_high = (h_isentropic(i["s"], c["p"]) - i["hv"]) / eta
    h_high_out = i["hv"] + w_high
    r["m_low"], r["m_high"] = m_low * 3600, m_high * 3600
    r["w_low"], r["w_high"] = m_low * w_low, m_high * w_high
    r["w_comp"] = r["w_low"] + r["w_high"]
    r["q_cond"] = m_high * (h_high_out - c["hl"])
    r["cop"] = q_evap / r["w_comp"]
    r["carnot"] = (t_evap + T0) / (t_cond - t_evap)
    r["t_low_out"] = PropsSI("T", "P", p_i * 1e3, "H", h_low_out * 1e3, FLUID) - T0
    r["t_high_out"] = PropsSI("T", "P", c["p"] * 1e3, "H", h_high_out * 1e3, FLUID) - T0
    r["x_flash_int"] = PropsSI("Q", "P", p_i * 1e3, "H", c["hl"] * 1e3, FLUID)
    r["x_evap_in"] = PropsSI("Q", "P", e["p"] * 1e3, "H", i["hl"] * 1e3, FLUID)
    r["vapour_split"] = m_high / (m_low + m_high)
    # refrigerant losses, all replaced by make-up (D-005), per hour of operation
    charge = CHARGE_PER_KW * Q_COLD
    per_year = charge * (LEAK + ASSEMBLY / LIFE + (1 - RECOVERY) / LIFE)
    r["charge"], r["loss_per_year"] = charge, per_year
    r["makeup"] = per_year / HOURS  # kg/h
    r["leak_split"] = r["makeup"] / (r["m_high"] + r["makeup"])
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
    print(f"{'kWh el/kWh cold (compressors)':>31}: {r['w_comp'] / Q_COLD:.5f}")
    print(f"{'kWh el/kWh cold (with pump)':>31}: {(r['w_comp'] + r['w_pump']) / Q_COLD:.5f}")
    print(f"{'kg NH3 per MWh cold':>31}: {r['makeup'] / Q_COLD * 1000:.6f}")
    write_balance_output({"design": {
        "S1": {"pressure": round(r["p_e"], 3)},
        "S2": {"temperature": round(r["t_low_out"] + T0, 3), "pressure": round(r["p_i"], 3)},
        "S3": {"flow": round(r["m_low"] + r["m_high"], 1), "temperature": round(r["t_int"] + T0, 2),
               "pressure": round(r["p_i"], 3)},
        "S4": {"pressure": round(r["p_i"], 3)},
        "S5": {"temperature": round(r["t_high_out"] + T0, 3), "pressure": round(r["p_c"], 3)},
        "S6": {"pressure": round(r["p_c"], 3)},
        "S7": {"flow": round(r["makeup"], 7)},
        "S11": {"pressure": round(r["p_i"], 3), "phase": phase(r["x_flash_int"])},
        "S12": {"pressure": round(r["p_i"], 3)},
        "S13": {"pressure": round(r["p_e"], 3), "phase": phase(r["x_evap_in"])},
        "E1": {"duty": round(r["w_low"], 3)},
        "E5": {"duty": round(r["w_high"], 3)},
        "E2": {"duty": round(r["w_pump"], 3)},
        "E4": {"duty": round(r["q_cond"], 3)},
    }})


if __name__ == "__main__":
    main()
