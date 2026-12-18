"""Energy balance of the ferric chloride plant, and an independent check of its mass balance.

The material balance of the flowsheet is calculated by core (`cheme process propagate --fill`:
two conversion reactors, three specified separators, one splitter, two recycles and two design
specifications). Core does not calculate the energies of this plant: its components are ions in
water (iron(II) and iron(III) chloride, hydrochloric acid), for which no property package of the
toolchain has enthalpies. This script gives, on stated simplifications (DESIGN.md D-007):

- the shares the specified separators need that follow from an energy or phase balance: the water
  that leaves with the digester's hydrogen (saturation at the digester's temperature) and the water
  the vacuum flash V-301 evaporates (the chlorination heat, D-006);
- every duty and power of the flowsheet (Q1 to Q4, W1 to W5);
- the temperature at the outlet of the chlorination column, a check against the sourced example.

It also solves the whole mass balance in closed form, the same algebra core's propagate solves by
iteration, and prints both so that a reader can compare them.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).

Simplifications (all ASSUMED, DESIGN.md D-007):
- heats of reaction at infinite dilution and 298.15 K from the ions' standard enthalpies of
  formation (Parker and Khodakovskii 1995 for Fe2+ and Fe3+; CODATA 1989 for Cl-), taken for the
  concentrated solutions and the process temperatures; heats of dilution and of mixing left out;
- liquid heat capacity by an additive rule: water at 4.18 kJ/(kg K), every solute at a round
  0.6 kJ/(kg K) (the order of the solid chlorides'), hydrogen chloride at 0.8 kJ/(kg K);
- water's properties from thermo 0.6.1 / chemicals 1.5.2 (IAPWS-95), gases' heat capacities from
  thermo 0.6.1.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from chemicals.iapws import iapws95_Psat, iapws95_Tsat
from thermo import Chemical

T0 = 298.15

# ---- molar masses, kg/kmol (IUPAC 2021 abridged standard atomic weights) -----------------------
A = {"Fe": 55.845, "Cl": 35.45, "H": 1.008, "O": 15.999}
MW = {
    "Fe": A["Fe"],
    "HCl": A["H"] + A["Cl"],
    "H2O": 2 * A["H"] + A["O"],
    "FeCl2": A["Fe"] + 2 * A["Cl"],
    "FeCl3": A["Fe"] + 3 * A["Cl"],
    "Cl2": 2 * A["Cl"],
    "H2": 2 * A["H"],
    "O2": 2 * A["O"],
}

# ---- design basis and design choices (DESIGN.md) ----------------------------------------------
PRODUCT = 6250.0      # kg/h of 40 wt% solution: 50 kt/a in 8000 h (D-002)
W_FECL3 = 0.40        # FeCl3 in the product, mass fraction (D-002)
X_FECL2 = 0.995       # share of the FeCl2 chlorinated in C-201 (D-005; the specification allows 0.1-1 wt% FeCl2)
W_HCL_ACID = 0.33     # hydrochloric acid feed, mass fraction HCl (hydrogen-chloride-1's product)
CHLORINE = {"Cl2": 0.991881465, "O2": 0.008118535}   # chlor-alkali-1's product:CL2, mass fractions
R_RECYCLE = 0.857     # share of the flash liquor recycled to C-201 (US 5,547,637 A Ex. 1: 5541 of 6465 kg/h, D-006)

T_DIG = 313.15        # K, digester R-101 (US 5,547,637 A: 35-45 C preferred)
P_DIG = 101.325       # kPa(a), digester (the same patent: atmospheric pressure)
T_FEED_C201 = 343.15  # K, FeCl2 liquor to C-201 (the same patent, Example 1: 70 C)
T_FLASH = 343.15      # K, flash V-301 (Example 1: 70 C after the expansion to 0.2 bar)
T_AMB = 298.15        # K, the hydrochloric acid, process water, scrap and chlorine at the battery limit (ASSUMED)
T_COND = 318.15       # K, condensate leaving E-301 (ASSUMED 15 K subcooling below the 60 C saturation at 20 kPa)
T_PRODUCT = 313.15    # K, product to storage after E-302 (ASSUMED 40 C)
P_FLASH = 20.0        # kPa(a) (Example 1: 0.2 bar)

# heats of reaction, kJ/kmol, from standard enthalpies of formation of the aqueous ions at 298.15 K
DHF_FE2 = -90.0e3     # Fe2+(ao), Parker & Khodakovskii (1995), J. Phys. Chem. Ref. Data 24, 1699, abstract
DHF_FE3 = -49.0e3     # Fe3+(ao), the same
DHF_CL = -167.080e3   # Cl-(ao), CODATA Key Values for Thermodynamics (Cox, Wagman, Medvedev 1989)
DH_DIG = DHF_FE2                       # Fe(s) + 2 H+(aq) -> Fe2+(aq) + H2(g), per kmol Fe
DH_CHL = DHF_FE3 + DHF_CL - DHF_FE2    # Fe2+(aq) + 1/2 Cl2(g) -> Fe3+(aq) + Cl-(aq), per kmol FeCl3

# liquid heat capacity, kJ/(kg K): additive rule (ASSUMED, D-007)
CP_PART = {"H2O": 4.18, "FeCl2": 0.6, "FeCl3": 0.6, "HCl": 0.8}

# pumps (ASSUMED, D-008): differential pressure kPa, density kg/m3, efficiency
PUMPS = {
    "W1": ("P-101 dilute acid to the digester", 200.0, 1100.0),
    "W2": ("P-201 FeCl2 liquor to the top of C-201", 300.0, 1300.0),
    "W3": ("P-301 flash liquor (recycle and product), 20 kPa(a) to C-201's top", 400.0, 1420.0),
    "W4": ("P-302 condensate to the acid dilution", 200.0, 990.0),
}
ETA_PUMP = 0.5
W_VACUUM = 7.5        # kW, liquid-ring vacuum pump K-301 on the non-condensables (ASSUMED, D-008)


def cp_liq(comp: dict[str, float]) -> float:
    """kJ/(kg K) of a liquid of the given mass fractions (additive rule)."""
    return sum(CP_PART.get(k, 0.6) * w for k, w in comp.items())


def frac(flows: dict[str, float]) -> dict[str, float]:
    tot = sum(flows.values())
    return {k: v / tot for k, v in flows.items() if v > 0}


def main():
    # ---- mass balance, closed form ------------------------------------------------------------
    n_fecl3 = PRODUCT * W_FECL3 / MW["FeCl3"]          # kmol/h
    n_fecl2 = n_fecl3 / X_FECL2                        # FeCl2 made in the digester
    n_fecl2_res = n_fecl2 - n_fecl3
    n_hcl = 2 * n_fecl2
    n_fe = n_fecl2
    n_h2 = n_fecl2
    m_hcl = n_hcl * MW["HCl"]
    acid = m_hcl / W_HCL_ACID
    acid_water = acid - m_hcl
    m_cl2 = 0.5 * n_fecl3 * MW["Cl2"]
    chlorine = m_cl2 / CHLORINE["Cl2"]
    m_o2 = chlorine * CHLORINE["O2"]
    m_fe = n_fe * MW["Fe"]

    # digester off-gas: hydrogen saturated with water at the digester's temperature and pressure
    y_w = iapws95_Psat(T_DIG) / (P_DIG * 1000.0)
    m_vent_w = n_h2 * y_w / (1 - y_w) * MW["H2O"]

    # chlorination heat -> flash evaporation (C-201 adiabatic, V-301 adiabatic; liquids in and out
    # at 70 C, so only the gases' sensible heat and the evaporation take up the heat)
    q_chl = -DH_CHL * n_fecl3 / 3600.0                 # kW released
    cl2 = Chemical("chlorine", T=0.5 * (T_AMB + T_FEED_C201))
    o2 = Chemical("oxygen", T=0.5 * (T_AMB + T_FEED_C201))
    q_gas = (m_cl2 * cl2.Cpg + m_o2 * o2.Cpg) / 1000.0 * (T_FEED_C201 - T_AMB) / 3600.0   # kW; the vent leaves at 70 C
    hvap_flash = Chemical("water", T=T_FLASH).Hvap / 1000.0          # kJ/kg
    m_evap = (q_chl - q_gas) * 3600.0 / hvap_flash                   # kg/h

    m_fecl3 = n_fecl3 * MW["FeCl3"]
    m_fecl2_res = n_fecl2_res * MW["FeCl2"]
    prod_water = PRODUCT - m_fecl3 - m_fecl2_res
    prod = {"FeCl3": m_fecl3, "FeCl2": m_fecl2_res, "H2O": prod_water}
    # water balance: acid water + process water + condensate = product water + evaporated + vent;
    # the condensate is all the evaporated water (D-006)
    pw = prod_water + m_vent_w - acid_water
    cond = m_evap
    dil_acid = {"HCl": m_hcl, "H2O": acid_water + pw + cond}

    liquor = {"FeCl2": n_fecl2 * MW["FeCl2"], "H2O": dil_acid["H2O"] - m_vent_w}
    flash_liq = PRODUCT / (1 - R_RECYCLE)
    recycle = flash_liq - PRODUCT
    flash_in_water = flash_liq * prod_water / PRODUCT + m_evap
    share_flash = m_evap / flash_in_water
    share_vent_w = m_vent_w / dil_acid["H2O"]

    # column outlet temperature (before the flash): the heat left after the gases warms the liquid
    col_out = {k: v / (1 - R_RECYCLE) for k, v in prod.items()}
    col_out["H2O"] += m_evap
    m_col_out = sum(col_out.values())
    t_col_out = T_FLASH + (q_chl - q_gas) * 3600.0 / (m_col_out * cp_liq(frac(col_out)))

    # ---- duties -------------------------------------------------------------------------------
    # Q1 digester cooling: reaction heat less the warming of the feeds to 40 C and the vent's water
    q_dig = -DH_DIG * n_fe / 3600.0
    cp_acid = cp_liq(frac({"HCl": m_hcl, "H2O": acid_water}))
    warm = (
        acid * cp_acid * (T_DIG - T_AMB)
        + pw * 4.18 * (T_DIG - T_AMB)
        + cond * 4.18 * (T_DIG - T_COND)
        + m_fe * 0.45 * (T_DIG - T_AMB)                 # steel, about 0.45 kJ/(kg K) (ASSUMED)
        + n_h2 * MW["H2"] * 14.3 * (T_DIG - T_AMB)      # hydrogen gas, about 14.3 kJ/(kg K)
    ) / 3600.0
    q_vent_latent = m_vent_w * Chemical("water", T=T_DIG).Hvap / 1000.0 / 3600.0
    q1 = q_dig - warm - q_vent_latent
    # Q2 LP steam: FeCl2 liquor from 40 to 70 C
    m_liquor = sum(liquor.values())
    q2 = m_liquor * cp_liq(frac(liquor)) * (T_FEED_C201 - T_DIG) / 3600.0
    # Q3 condenser E-301: vapour at 70 C and 20 kPa to condensate at 45 C
    t_sat = iapws95_Tsat(P_FLASH * 1000.0)
    wv = Chemical("water", T=0.5 * (T_FLASH + t_sat), P=P_FLASH * 1000.0)
    q3 = m_evap * (
        wv.Cpg / 1000.0 * (T_FLASH - t_sat)
        + Chemical("water", T=t_sat).Hvap / 1000.0
        + 4.18 * (t_sat - T_COND)
    ) / 3600.0
    # Q4 product cooler E-302: 70 to 40 C
    q4 = PRODUCT * cp_liq(frac(prod)) * (T_FLASH - T_PRODUCT) / 3600.0
    pump_flow = {"W1": sum(dil_acid.values()), "W2": m_liquor, "W3": flash_liq, "W4": cond}
    powers = {k: pump_flow[k] / rho / 3600.0 * dp / ETA_PUMP for k, (_, dp, rho) in PUMPS.items()}
    powers["W5"] = W_VACUUM

    # ---- report -------------------------------------------------------------------------------
    print("Mass balance (closed form), kg/h")
    rows = {
        # stream ids as in process/flowsheet.yaml
        "S1 iron (scrap as Fe)": m_fe, "S2 hydrochloric acid 33 wt%": acid, "S3 process water": pw,
        "S22 condensate to the acid dilution": cond, "S4/S5 dilute acid": sum(dil_acid.values()),
        "S7 digester vent (H2 + water)": n_h2 * MW["H2"] + m_vent_w, "S8 FeCl2 liquor": m_liquor,
        "S11 chlorine (99.19 wt% Cl2)": chlorine, "S13 column vent (O2)": m_o2,
        "S15 flash vapour": m_evap, "S16 flash liquor": flash_liq, "S18 recycle": recycle,
        "S20 product to storage": PRODUCT,
    }
    for k, v in rows.items():
        print(f"  {k:36s} {v:12.3f}")
    print(f"  dilute acid strength          {m_hcl / sum(dil_acid.values()):.4f} wt HCl (US 5,547,637 A: 15-25 %, Ex. 1 20 %)")
    print(f"  FeCl2 in the liquor           {liquor['FeCl2'] / m_liquor:.4f}")
    print(f"  FeCl2 in the product          {m_fecl2_res / PRODUCT:.5f} (specification 0.001-0.01)")
    print(f"  share of digester water to vent   {share_vent_w:.6f}")
    print(f"  share of flash inlet water evaporated {share_flash:.6f}")
    tot_in = m_fe + acid + pw + chlorine
    tot_out = PRODUCT + n_h2 * MW["H2"] + m_vent_w + m_o2
    print(f"  plant: in {tot_in:.3f}, out {tot_out:.3f}")
    print("Per kg of product: iron %.4f, acid 33 %% %.4f, chlorine %.4f, process water %.4f"
          % (m_fe / PRODUCT, acid / PRODUCT, chlorine / PRODUCT, pw / PRODUCT))
    print("Energy, kW")
    print(f"  chlorination heat {q_chl:.1f}, gases {q_gas:.2f}, evaporated {m_evap:.2f} kg/h")
    print(f"  C-201 outlet {t_col_out:.2f} K ({t_col_out - 273.15:.1f} C; US 5,547,637 A Ex. 1: 82 C)")
    print(f"  Q1 digester cooling {q1:.2f} (reaction {q_dig:.1f}, feeds warmed {warm:.1f}, vent water {q_vent_latent:.1f})")
    print(f"  Q2 LP steam E-201 {q2:.2f}")
    print(f"  Q3 condenser E-301 {q3:.2f}")
    print(f"  Q4 product cooler E-302 {q4:.2f}")
    for k, v in powers.items():
        print(f"  {k} {v:.3f}")
    print("Per kg of product: steam %.5f kWh, cooling water %.5f kWh, electricity %.5f kWh"
          % (q2 / PRODUCT, (q1 + q3 + q4) / PRODUCT, sum(powers.values()) / PRODUCT))
    # the sourced example scaled: US 5,547,637 A Ex. 1 feeds 680 kg/h of water with the acid and
    # its product holds 545 kg/h, so 135 kg/h of water leaves between the digester feed and the
    # product per 379 kg/h FeCl3 (the patent states no evaporation figure; this is a difference of
    # its flows). That removal includes the water carried off with the digester's hydrogen, so the
    # like-for-like figure here is the flash plus the vent water (S15 + the water of S7).
    print(f"  check: water removed (flash + digester vent) per kg FeCl3 {(m_evap + m_vent_w) / m_fecl3:.4f}"
          f" (the example's water balance: {135 / 379:.4f}); the flash alone {m_evap / m_fecl3:.4f}")

    design = {
        "Q1": {"duty": round(q1, 3)},
        "Q2": {"duty": round(q2, 3)},
        "Q3": {"duty": round(q3, 3)},
        "Q4": {"duty": round(q4, 3)},
        "S12": {"temperature": round(t_col_out, 2)},
        "S14": {"temperature": round(t_col_out, 2)},
    }
    for k, v in powers.items():
        design[k] = {"duty": round(v, 3)}
    write_balance_output({"design": design})
    return {"share_flash": share_flash, "share_vent_w": share_vent_w}


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
