"""Design balance of utility-flare: a non-assisted elevated flare for methane-rich waste gas.

Run with `cheme run scripts/balance.py` in the process folder. It prints the design case and,
with the environment variable BALANCE_OUTPUT set, writes every value process/flowsheet.yaml
cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (cheme process propagate): the header mixer, the pass-through of the
knock-out drum and the seal, and the flare tip as a conversion step (reactions COMB, PCO and
NOX of process/reactions.yaml) with its heat release. This script gives what core has no model
for: the flare tip's diameter from the velocity limit, the purge (sweep) gas and the pilot gas
from the EPA Air Pollution Control Cost Manual's design rules (SRC-2), the entrained air, and
the reaction conversions that reproduce the AP-42 emission factors (SRC-1). Every input is
sourced (SRC-n, DESIGN.md) or ASSUMED in DESIGN.md.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

# --- molar masses, kg/kmol (IUPAC 2021 standard atomic weights; as process/materials.yaml) ---
M = {"CH4": 16.043, "O2": 31.998, "N2": 28.014, "AR": 39.948, "CO2": 44.009, "H2O": 18.015, "CO": 28.010, "NO2": 46.005}

# --- unit conversions (exact definitions) ----------------------------------------------------
LB = 0.45359237              # kg per lb
BTU = 1.05505585             # kJ per Btu (International Table)
FT = 0.3048                  # m per ft
INCH = 0.0254                # m per in
CFM = FT**3 / 60.0 * 3600.0  # m3/h per ft3/min
MVC = 385.3                  # scf per lb-mol (SRC-2 eq. 1.10: the molar volume conversion it uses)
R = 8.314462618              # kJ/(kmol K), CODATA 2018

# --- heating values of methane, from CODATA key values (Cox, Wagman and Medvedev 1989) ------
# dHf(298.15 K): CH4(g) -74.87, CO2(g) -393.51, H2O(g) -241.826, H2O(l) -285.830 kJ/mol
LHV = (393.51 + 2 * 241.826 - 74.87) * 1000 / M["CH4"]   # kJ/kg, CH4 + 2 O2 -> CO2 + 2 H2O(g)
HHV = (393.51 + 2 * 285.830 - 74.87) * 1000 / M["CH4"]   # kJ/kg, water liquid

# --- design basis (D-002) ----------------------------------------------------------------
GAS_NORMAL = 500.0           # kg/h routine waste gas, ASSUMED: inside AP-42's 450-900 kg/h of normal
                             # process blowdowns (SRC-1 p. 13.5-3)
GAS_MAX = 2000.0             # kg/h largest routine flow the tip is sized for, ASSUMED (D-002)
T_GAS = 298.15               # K at the tip, ASSUMED (as the flowsheet, D-006)
P_TIP = 101.325              # kPa(a), the tip discharges to the atmosphere
V_MAX = 60.0                 # ft/s: SRC-2 Table 1.1 option 1 (below 60 ft/s whatever the NHV)
SIZING = 0.8                 # SRC-2 eq. 1.5: design velocity 80 % of the allowed
TIP_SIZES = [1.0] + [float(d) for d in range(2, 25, 2)] + [float(d) for d in range(30, 121, 6)]  # in, SRC-2 p. 1-21/22
V_PURGE = 0.04               # ft/s at standard conditions, SRC-2 eq. 1.8 (the conservative end of 0.001-0.04)
Q_PILOT = 70.0               # scf/h per pilot of ~1000 Btu/scf gas, SRC-2 section 1.3.5
PILOTS = [(10.0, 1), (24.0, 2), (60.0, 3), (1e9, 4)]  # tip diameter (in) up to -> pilots, SRC-2 Table 1.3
EXCESS_AIR = 1.0             # entrained air as a multiple of the stoichiometric, ASSUMED (D-004): free,
                             # it changes no LCI amount except the free air and its N2, O2, Ar
AIR = {"O2": 0.20946, "N2": 0.78084, "AR": 0.00934}  # mole fractions of dry air (CO2 left out), ASSUMED

# --- combustion (SRC-1, D-005) -------------------------------------------------------------
DE = 0.98                    # destruction efficiency: "at least 98 percent" for properly operated flares (SRC-1 p. 13.5-3)
EF_CO = 0.31                 # lb/10^6 Btu, LHV basis of the vent gas (SRC-1 Table 13.5-2)
EF_NOX = 0.068               # lb/10^6 Btu, HHV basis of the vent gas, as NO2 (SRC-1 Table 13.5-1)


def kg_per_scf() -> float:
    """kg of methane per standard cubic foot at SRC-2's molar volume (385.3 scf/lb-mol)."""
    return LB / MVC * M["CH4"]


def design() -> dict:
    r: dict[str, float] = {"lhv": LHV, "hhv": HHV}
    # tip diameter (SRC-2 eq. 1.5): D_min = 1.95 sqrt(Q_tot / V_max), Q in acfm, V in ft/s, D in in
    q_act = GAS_MAX / M["CH4"] * R * T_GAS / P_TIP                   # m3/h at the tip
    r["q_max_acfm"] = q_act / CFM
    r["d_min_in"] = 1.95 * math.sqrt(r["q_max_acfm"] / V_MAX)
    r["d_tip_in"] = next(d for d in TIP_SIZES if d >= r["d_min_in"])
    r["pilots"] = next(n for top, n in PILOTS if r["d_tip_in"] <= top)
    r["v_max_check_fts"] = r["q_max_acfm"] / 60 / (math.pi / 4 * (r["d_tip_in"] / 12) ** 2)
    # purge gas (SRC-2 eq. 1.8): 0.04 ft/s over the tip's area at standard conditions
    purge_scfh = V_PURGE * math.pi / 4 * (r["d_tip_in"] / 12) ** 2 * 3600
    r["purge_scfh"] = purge_scfh
    r["purge"] = purge_scfh * kg_per_scf()
    r["pilot_scfh"] = Q_PILOT * r["pilots"]
    r["pilot"] = r["pilot_scfh"] * kg_per_scf()
    ch4 = GAS_NORMAL + r["purge"] + r["pilot"]                       # all methane burnt at the tip and pilots
    r["ch4_total"] = ch4
    r["support_per_kg"] = (r["purge"] + r["pilot"]) / GAS_NORMAL
    # air: stoichiometric O2 for complete combustion of all methane, times (1 + excess)
    o2_kmol = 2 * ch4 / M["CH4"] * (1 + EXCESS_AIR)
    air_kmol = o2_kmol / AIR["O2"]
    air_mass = {c: air_kmol * x * M[c] for c, x in AIR.items()}
    r["air"] = sum(air_mass.values())
    r["air_frac"] = {c: m / r["air"] for c, m in air_mass.items()}
    # conversions that reproduce SRC-1's factors on the heat input of the gas fed to the tip
    co_kg = EF_CO * LB / (1e6 * BTU) * LHV                          # kg CO per kg CH4 fed (LHV basis)
    nox_kg = EF_NOX * LB / (1e6 * BTU) * HHV                        # kg NO2 per kg CH4 fed (HHV basis)
    r["co_per_kg"], r["nox_per_kg"] = co_kg, nox_kg
    r["x_pco"] = co_kg / M["CO"] * M["CH4"]                          # share of the CH4 to CO
    r["x_comb"] = DE - r["x_pco"]                                    # share of the CH4 to CO2
    n2_kmol = air_mass["N2"] / M["N2"]
    r["x_nox"] = nox_kg * ch4 / M["NO2"] / 2 / n2_kmol              # share of the air's N2 to NO2
    r["heat_kw"] = ch4 / M["CH4"] * (r["x_comb"] * 802.29e3 + r["x_pco"] * (802.29e3 - 282.98e3)) / 3600  # cross-check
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
        print(f"{k:>18}: {v if isinstance(v, dict) else f'{v:.6g}'}")
    w = lambda x: round(x, 6)  # noqa: E731
    write_balance_output({"design": {
        "S2": {"flow": round(r["purge"], 4)},
        "S5": {"flow": round(r["pilot"], 4)},
        "S6": {"flow": round(r["air"], 1), "composition": {c: w(x) for c, x in r["air_frac"].items()}},
    }})


if __name__ == "__main__":
    main()
