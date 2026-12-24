"""Design balance of utility-instrument-air: dry instrument air at 8 bar(a), 1000 Nm3/h.

Run with `cheme run scripts/balance.py` in the process folder. It prints the design-case balance
and, with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (cheme process propagate): the humid intake air for the product
rate (a design specification), the compressor and coolers (pass-through), the aftercooler's
moisture separator and the dryer (component separators with the shares given here). This script
gives what core has no model for (DESIGN.md L-1, L-2): the humid-air states (CoolProp 8.0.0,
ASHRAE RP-1485), the water left in the air after the aftercooler and after the dryer, the
compressor's electric power from a sourced specific power (D-003) and the heat to cooling water
by the package's energy balance (D-004). Every input is sourced (SRC-n) or ASSUMED in DESIGN.md.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

from CoolProp.CoolProp import HAPropsSI, PropsSI

T0 = 273.15
R = 8.314462618        # J/(mol K), CODATA 2018 (exact)
M_H2O = 18.015         # kg/kmol, IUPAC 2021 (as process/materials.yaml)
# dry air (chemicals/chemicals.yaml `air`: U.S. Standard Atmosphere 1976 N2, O2, Ar; NOAA 2023 CO2),
# mol%, normalised to 1 (the published values sum to 100.006 with today's CO2)
DRY = {"N2": 78.084, "O2": 20.9476, "AR": 0.934, "CO2": 0.0419}
M = {"N2": 28.014, "O2": 31.998, "AR": 39.948, "CO2": 44.009, "H2O": M_H2O}

# --- design basis (D-002) ---------------------------------------------------------------------
NM3_H = 1000.0         # Nm3/h of dry instrument air delivered (DIN 1343: 0 degC, 1.01325 bar), ASSUMED size
P_ATM = 101325.0       # Pa, intake
T_AMB = 20.0           # degC intake, ASSUMED (as the Tier 1 dataset and utility-cooling-tower)
RH_AMB = 0.60          # intake relative humidity, ASSUMED
P_DISCH = 8.5e5        # Pa(a) at the compressor package's discharge, ASSUMED: 8.0 bar(a) header + 0.5 bar
P_HEADER = 8.0e5       # Pa(a) at the battery limit (the Tier 1 dataset's 8 bar(a))
T_AC = 30.0            # degC after the aftercooler: 5 K above the 25 degC cooling water, ASSUMED
PDP = -40.0            # degC pressure dew point of the product (SRC-1: desiccant dryers rated at -40 degF = -40 degC)

# --- compressor (D-003, SRC-1: lubricant-free rotary screw, "17 to 22 kW/100 cfm" at 100 psig
# discharge, with a 92 % main-drive motor) --------------------------------------------------------
KW_PER_100CFM = 19.5   # the middle of SRC-1's 17-22 kW/100 cfm
CFM = 0.0283168466 / 60  # m3/s per cfm (1 ft3/min), taken as free air at the intake (D-003)
P_100PSIG = (100.0 + 14.696) * 6894.757  # Pa(a): 100 psig on a 14.696 psia atmosphere
ETA_MOTOR = 0.92       # SRC-1's footnote: main-drive motor efficiency

# --- heatless desiccant dryer (D-005, SRC-1: purge "10 to 18 percent of the dryer's rating") ---
PURGE = 0.15           # of the dry air entering the dryer, ASSUMED inside SRC-1's 10-18 %


def humid(t_c: float, p: float, **kw) -> tuple[float, float]:
    """Humidity ratio (kg/kg dry air) and enthalpy (kJ/kg dry air) of humid air."""
    key, val = next(iter(kw.items()))
    w = HAPropsSI("W", "T", t_c + T0, "P", p, key, val)
    h = HAPropsSI("H", "T", t_c + T0, "P", p, "W", w) / 1e3
    return w, h


def design() -> dict[str, float]:
    r: dict[str, float] = {}
    total = sum(DRY.values())
    y = {k: v / total for k, v in DRY.items()}
    m_dry_mol = sum(y[k] * M[k] for k in y)  # kg/kmol of dry air
    r["M_dry"] = m_dry_mol
    # product: 1000 Nm3/h of dry air (ideal gas at 0 degC, 1.01325 bar, DIN 1343)
    rho_n = P_ATM * (m_dry_mol / 1e3) / (R * T0)  # kg/m3, ideal gas
    r["rho_n"] = rho_n
    product_dry = NM3_H * rho_n  # kg/h of dry air
    # moisture: intake, after the aftercooler (saturated at 30 degC, 8.5 bar(a)), at -40 degC PDP
    w1, h1 = humid(T_AMB, P_ATM, R=RH_AMB)
    w2, h2 = humid(T_AC, P_DISCH, R=1.0)
    w3 = HAPropsSI("W", "T", PDP + T0, "P", P_HEADER, "R", 1.0)  # over ice below 0 degC (CoolProp)
    r.update(w1=w1, h1=h1, w2=w2, h2=h2, w3=w3)
    dry_in = product_dry / (1 - PURGE)  # dry air into the dryer = taken in
    r["product_dry"], r["dry_in"] = product_dry, dry_in
    r["product"] = product_dry * (1 + w3)
    r["intake"] = dry_in * (1 + w1)
    r["condensate"] = dry_in * (w1 - w2)
    water_to_purge = dry_in * w2 - product_dry * w3
    r["purge"] = dry_in * PURGE + water_to_purge
    # component-separator shares (of the inlet's component flow)
    r["sep_vap_h2o"] = w2 / w1               # V-101: water left in the air
    r["dryer_prod_dry"] = 1 - PURGE          # D-101: dry air to the product
    r["dryer_prod_h2o"] = product_dry * w3 / (dry_in * w2)  # D-101: water left in the product
    # compressor power: isothermal efficiency from SRC-1 at 100 psig, applied at 8.5 bar(a)
    v_100 = 100 * CFM
    p_iso_100 = P_ATM * v_100 * math.log(P_100PSIG / P_ATM) / 1e3  # kW
    eta_iso = p_iso_100 / KW_PER_100CFM
    r["eta_iso"] = eta_iso
    n_intake = dry_in / m_dry_mol + dry_in * w1 / M_H2O  # kmol/h
    p_iso = n_intake * R * (T_AMB + T0) * math.log(P_DISCH / P_ATM) / 3600  # kmol/h x J/mol = kJ/h -> kW
    r["p_iso"] = p_iso
    r["power"] = p_iso / eta_iso
    r["intake_m3_min"] = n_intake * 1e3 * R * (T_AMB + T0) / P_ATM / 60  # m3/min of free air at the intake
    r["kw_per_100cfm_design"] = r["power"] / (r["intake_m3_min"] / 60 / v_100)
    # energy: motor loss to the room (ambient); shaft work, cooled to 30 degC, to cooling water
    r["motor_loss"] = r["power"] * (1 - ETA_MOTOR)
    shaft = r["power"] * ETA_MOTOR
    h_cond = PropsSI("H", "T", T_AC + T0, "Q", 0, "Water") / 1e3  # kJ/kg (IAPWS-95)
    r["h_cond"] = h_cond
    q_cw = shaft + (dry_in * h1 - dry_in * h2 - r["condensate"] * h_cond) / 3600
    r["q_cw"] = q_cw
    # per kg and per Nm3 of product
    r["kwh_per_kg"] = r["power"] / r["product"]
    r["kwh_per_nm3"] = r["power"] / NM3_H
    # composition of the humid intake (mole fractions)
    n_dry = dry_in / m_dry_mol
    n_w = dry_in * w1 / M_H2O
    r["y_h2o_in"] = n_w / (n_dry + n_w)
    r["y"] = {k: y[k] * n_dry / (n_dry + n_w) for k in y}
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
        print(f"{k:>22}: {v if isinstance(v, dict) else f'{v:.6g}'}")
    w = lambda x: round(x, 6)  # noqa: E731
    comp = {k: w(v) for k, v in r["y"].items()}
    comp["H2O"] = w(r["y_h2o_in"])
    write_balance_output({"design": {
        "S1": {"composition": comp},
        "E1": {"duty": round(r["power"], 3)},
        "E2": {"duty": round(r["q_cw"], 3)},
        "E3": {"duty": round(r["motor_loss"], 3)},
    }})


if __name__ == "__main__":
    main()
