"""Design balance of utility-chiller: a water-cooled R-134a vapour-compression chiller, 1000 kW of cold.

Run with `cheme run scripts/balance.py` in the process folder. It prints the design-case balance
and, with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (cheme process propagate): the refrigerant flows of the circuit
downstream of the tear (the suction gas), the make-up mixer and the leak split. This script
gives what core has no model for (DESIGN.md L-1, L-2): the R-134a states of the cycle
(CoolProp 8.0.0, Tillner-Roth and Baehr 1994 equation of state), the compressor's electric power
from a sourced full-load efficiency (D-003), the circulating refrigerant, the condenser duty,
the chilled-water pump (D-004) and the refrigerant make-up and leak (D-005). Every input is
sourced (SRC-n) or ASSUMED in DESIGN.md; nothing is read from a licensed source.

The COP (D-003). SRC-1 (US DOE FEMP, Table 3.1 of its water-cooled chiller acquisition
guidance) and SRC-2 (FEMP's table of minimum efficiencies, ASHRAE 90.1 Path A) give full-load
kW per ton of refrigeration at AHRI 550/590 rating conditions. The design takes SRC-2's Path A
minimum for a water-cooled positive-displacement chiller of 150 to 300 tons, 0.628 kW/ton
(this chiller: 1000 kW = 284 tons). From it the script finds the compressor's overall
efficiency (isentropic work over electric input) on the R-134a cycle at the rating conditions,
and applies the same efficiency to the cycle at this design's water temperatures.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from CoolProp.CoolProp import PropsSI

FLUID = "R134a"
T0 = 273.15  # K at 0 degC
TON = 3.516853  # kW per ton of refrigeration (12 000 Btu/h; 1 Btu = 1055.056 J, IT)

# --- design basis (D-002) ---------------------------------------------------------------------
Q_COLD = 1000.0       # kW of cold delivered to the consumers (the product), ASSUMED plant size
T_CHWS = 6.0          # degC chilled-water supply (the product's level, the Tier 1 dataset's)
T_CHWR = 12.0         # degC chilled-water return, ASSUMED (6 K range)
T_CWS = 25.0          # degC cooling water supply (utility-cooling-tower's product level)
T_CWR = 35.0          # degC cooling water return (utility-cooling-tower's 25/35 degC)
HOURS = 8000.0        # h/a in operation, ASSUMED (a process-plant chiller)

# --- cycle (D-003) ----------------------------------------------------------------------------
APPROACH_EVAP = 2.0   # K, evaporating temperature below the leaving chilled water, ASSUMED (flooded evaporator)
APPROACH_COND = 2.0   # K, condensing temperature above the leaving cooling water, ASSUMED (shell-and-tube condenser)
# AHRI 550/590 standard rating conditions of a water-cooled chiller: 44 degF leaving chilled
# water, 85 degF entering and 95 degF leaving condenser water (10 degF range at 3.0 gpm/ton)
T_CHWS_AHRI = (44.0 - 32.0) / 1.8  # 6.667 degC
T_CWR_AHRI = (95.0 - 32.0) / 1.8   # 35.0 degC
KW_PER_TON = 0.628    # SRC-2: ASHRAE 90.1 Path A full-load minimum, water-cooled positive displacement >= 150 and < 300 tons

# --- chilled-water pump (D-004) -----------------------------------------------------------------
CP_W = 4.19           # kJ/(kg K), liquid water near 9 degC (IAPWS-95: 4.19 to 4.20)
RHO_W = 999.8         # kg/m3, liquid water near 9 degC (IAPWS-95)
DP_CHW = 300.0        # kPa pump head: evaporator, headers and the consumers' exchangers, ASSUMED
ETA_PUMP = 0.70       # pump and motor, ASSUMED; all its input counted as heat in the chilled water

# --- refrigerant charge and losses (D-005, SRC-3: IPCC GPG 2000 defaults for chillers as
# tabulated in the GHG Protocol HFC tool: charge 10-2000 kg, lifetime 10-30 a, assembly 0.2-1 %
# of the initial charge, annual leakage 2-15 % of the initial charge per year, recycling 80-95 %
# of the remainder) --------------------------------------------------------------------------------
CHARGE_PER_KW = 0.25  # kg R-134a per kW of cold, ASSUMED (250 kg: inside SRC-3's 10-2000 kg)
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


def design() -> dict[str, float]:
    r: dict[str, float] = {}
    # the compressor's overall efficiency from the rating at AHRI conditions
    ahri = cycle(T_CHWS_AHRI - APPROACH_EVAP, T_CWR_AHRI + APPROACH_COND)
    cop_ahri = TON / KW_PER_TON
    eta = ahri["w_is"] / (ahri["q"] / cop_ahri)
    r["cop_ahri"], r["eta_overall"] = cop_ahri, eta
    # the design cycle at this chiller's water temperatures, with that efficiency
    t_evap, t_cond = T_CHWS - APPROACH_EVAP, T_CWR + APPROACH_COND
    c = cycle(t_evap, t_cond)
    w_el_specific = c["w_is"] / eta  # kJ/kg of refrigerant, electric input
    r["cop"] = c["q"] / w_el_specific
    r["carnot"] = (t_evap + T0) / (t_cond - t_evap)
    # chilled-water pump: its input ends as heat in the chilled water, removed in the evaporator
    # (solved together: the flow carries the delivered cold and the pump heat over the 6 K range)
    q_evap = Q_COLD
    for _ in range(50):
        m_chw = q_evap / (CP_W * (T_CHWR - T_CHWS))  # kg/s
        w_pump = m_chw / RHO_W * DP_CHW / ETA_PUMP   # kW
        q_evap = Q_COLD + w_pump
    r["m_chw"], r["w_pump"], r["q_evap"] = m_chw * 3600, w_pump, q_evap
    m_ref = q_evap / c["q"]  # kg/s of R-134a
    r["m_ref"] = m_ref * 3600
    r["w_comp"] = m_ref * w_el_specific
    # semi-hermetic compressor, motor cooled by the suction gas: all its electric input reaches
    # the refrigerant and leaves at the condenser (D-003)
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
    print(f"{'kg R-134a per MWh cold':>30}: {r['makeup'] / Q_COLD * 1000:.6f}")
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
