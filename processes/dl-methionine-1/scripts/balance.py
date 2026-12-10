"""What core cannot calculate in the DL-methionine plant (DESIGN.md D-006 to D-012).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (seven design specifications), the conversion reactors R101, R201, R301 and R401, the
component separators, the purge splitter and the two recycles (tears S24 and S51). It also
writes the duties of the four conversion reactors from the reactions' heats and the liquid heat
capacities of process/materials.yaml. This script reads the propagated streams and gives what
core has no model for, on the same constant heat capacities (materials.yaml) and an enthalpy
basis of liquids at 298.15 K:

- the temperatures of the four mixers M101, M201, M301 and M401 (adiabatic mixing; the heats of
  mixing and of the NH3/CO2 dissolution are left out) and of the interchanger's hot outlet S34B;
- the duties: the interchanger E-301 (QX), the MMP column C-101 (Q2, Q3), the NH3/CO2 stripper
  T-301 (Q6) and its overhead condenser-absorber V-302 (Q7), the mother-liquor evaporator
  EV-401 (Q9, Q10), the dryer DR-501 (Q11) and the drives (P1, P2).

Every factor below is ASSUMED unless a source is named (DESIGN.md D-012); the heats of
vaporisation of water and MMP are thermo 0.6.1 values (EnthalpyVaporization), the desorption
heats of NH3 and CO2 are ASSUMED round figures (open item I-03).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# --- design choices (DESIGN.md), ASSUMED unless a source is named -------------------------------
CP_GAS = {"CO2": 37.3, "NH3": 35.6, "H2O": 33.6, "MMP": 110.0, "ACR": 66.0, "MESH": 50.0, "HCN": 35.9}
# kJ/(kmol K), ideal gas near 298-420 K: materials.yaml's cp_R at 298.15 K (CO2, NH3, H2O, HCN,
# ACR, MESH); MMP ASSUMED (not in the chemicals package).
HVAP_H2O_418 = 38_400.0   # kJ/kmol, thermo 0.6.1, water at 418 K (stripper top)
HVAP_H2O_373 = 40_650.0   # kJ/kmol, thermo 0.6.1, water at 373 K (V-302)
HVAP_H2O_343 = 42_030.0   # kJ/kmol, thermo 0.6.1, water at 343 K (evaporator)
HVAP_H2O_353 = 41_600.0   # kJ/kmol, thermo 0.6.1, water at 353 K (dryer)
HVAP_MMP = 47_430.0       # kJ/kmol, thermo 0.6.1, MMP at 340 K (C-101 top under vacuum)
DH_NH3 = 30_000.0         # kJ/kmol NH3 released from / absorbed into the liquor, ASSUMED (I-03)
DH_CO2 = 65_000.0         # kJ/kmol CO2 released from / absorbed into the liquor, ASSUMED (I-03)
REFLUX_C101 = 0.5         # C-101 reflux ratio, ASSUMED (D-004)
ECONOMY = 1.6             # kg water per kg steam, two effects at 0.8 each (as propylene-glycol-1 D-005, after the EU FDM BREF 2019)
DRYER_EFF = 0.65          # useful heat over steam heat of the dryer, ASSUMED (D-008)
T_APPROACH_E301 = 15.0    # K, E-301 cold outlet below the hot inlet (D-006)
PUMP_EFF = 0.65           # ASSUMED
RHO = 1100.0              # kg/m3, the liquors, ASSUMED
P_SOLIDS = 30.0           # kWh per t of product: centrifuges, crystalliser agitators, dryer fans, conveying, ASSUMED (D-012)


def load():
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    cp = {c["id"]: c["liquid_heat_capacity"] for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    return streams, mw, cp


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


def temp(stream):
    return stream["state"]["design"]["temperature"]["value"]


def cpflow(n, cp, gas=False):
    """kJ/(K h) of a stream."""
    table = CP_GAS if gas else cp
    return sum(v * (table.get(k) or cp[k]) for k, v in n.items())


def mix(parts):
    """Adiabatic mixing temperature of (cpflow, T) parts."""
    total = sum(c for c, _ in parts)
    return sum(c * t for c, t in parts) / total


def main() -> None:
    s, mw, cp = load()
    n = {k: moles(v, mw) for k, v in s.items()}
    mass = {k: v["state"]["design"]["flow"]["value"] for k, v in s.items()}
    kw = 1.0 / 3600.0  # kJ/h -> kW
    out: dict[str, dict] = {}

    # mixers (adiabatic, constant heat capacities)
    t3 = mix([(cpflow(n[k], cp), temp(s[k])) for k in ("S1", "S2", "S3R")])
    t12 = mix([(cpflow(n[k], cp), temp(s[k])) for k in ("S7", "S10", "S11", "S24")])
    t31 = mix([(cpflow(n[k], cp), temp(s[k])) for k in ("S13", "S51", "S30", "S30W")])
    # interchanger E-301: the cold side to 15 K below the stripper bottoms
    c31 = cpflow(n["S31"], cp)
    t31b = temp(s["S34"]) - T_APPROACH_E301
    qx = c31 * (t31b - t31) * kw
    c34 = cpflow(n["S34"], cp)
    t34b = temp(s["S34"]) - qx / kw / c34
    t42 = mix([(c34, t34b), (cpflow(n["S35"], cp, gas=True), temp(s["S35"])),
               (cpflow(n["S40"], cp, gas=True), temp(s["S40"]))])

    # C-101: MMP overhead at reflux 0.5, condensed and cooled to S7; bottoms to S8
    d_mmp = n["S7"].get("MMP", 0.0)
    q3 = ((1 + REFLUX_C101) * d_mmp * HVAP_MMP + cpflow(n["S7"], cp) * (350.0 - temp(s["S7"]))) * kw
    q2 = q3 + (cpflow(n["S8"], cp) * (temp(s["S8"]) - temp(s["S6"]))
               + cpflow(n["S7"], cp) * (temp(s["S7"]) - temp(s["S6"]))) * kw

    # T-301: water evaporated, NH3 and CO2 desorbed, less the sensible heat the liquor gives up
    top = n["S33"]
    q6 = (top.get("H2O", 0) * HVAP_H2O_418 + top.get("NH3", 0) * DH_NH3 + top.get("CO2", 0) * DH_CO2
          + cpflow(top, cp) * (temp(s["S33"]) - temp(s["S32"]))
          + cpflow(n["S34"], cp) * (temp(s["S34"]) - temp(s["S32"]))) * kw

    # V-302: the water condensed, NH3 and the liquor's CO2 absorbed, the vapour cooled to 373 K
    liq = n["S24"]
    q7 = (liq.get("H2O", 0) * HVAP_H2O_373 + liq.get("NH3", 0) * DH_NH3 + liq.get("CO2", 0) * DH_CO2
          + cpflow(top, cp, gas=True) * (temp(s["S33"]) - temp(s["S24"]))) * kw

    # EV-401: two effects; steam = water evaporated x latent / economy + feed heated to 343 K;
    # condenser closes the evaporator's balance (condensate at S50, concentrate at S51)
    evap = n["S50"].get("H2O", 0)
    c49 = cpflow(n["S49"], cp)
    q9 = (evap * HVAP_H2O_343 / ECONOMY + c49 * (temp(s["S51"]) - temp(s["S49"]))) * kw
    q10 = q9 - (cpflow(n["S51"], cp) * (temp(s["S51"]) - temp(s["S49"]))
                + cpflow(n["S50"], cp) * (temp(s["S50"]) - temp(s["S49"]))) * kw

    # DR-501: the cake's water evaporated at 353 K and the solids warmed, over the dryer efficiency
    w_dry = n["S52"].get("H2O", 0)
    q11 = ((w_dry * HVAP_H2O_353 + cpflow(n["S52"], cp, gas=True) * (temp(s["S52"]) - temp(s["S46"]))
            + cpflow(n["S53"], cp) * (temp(s["S53"]) - temp(s["S46"]))) / DRYER_EFF) * kw

    # drives: V dP / efficiency for the main pumps, times 1.25 for the small ones (ASSUMED)
    pumps = {  # stream: dP kPa
        "S24": 1300.0, "S7": 1600.0, "S10": 1600.0, "S51": 800.0, "S13": 0.0, "S34B": 0.0, "S49": 200.0,
    }
    p1 = 1.25 * sum(mass[k] / RHO / 3600.0 * dp / PUMP_EFF for k, dp in pumps.items())
    p2 = P_SOLIDS * mass["S53"] / 1000.0

    for sid, t in (("S3", t3), ("S12", t12), ("S31", t31), ("S34B", t34b), ("S42", t42)):
        out[sid] = {"temperature": round(t, 2)}
    energy = {"QX": qx, "Q2": q2, "Q3": q3, "Q6": q6, "Q7": q7, "Q9": q9, "Q10": q10, "Q11": q11,
              "P1": p1, "P2": p2}
    for key, value in energy.items():
        out[key] = {"duty": round(float(value), 1)}
    for key, value in out.items():
        print(key, value)

    product = mass["S53"]
    steam_mp = q6
    steam_lp = q2 + q9 + q11
    print(f"product {product:.1f} kg/h; per kg: LP steam {steam_lp / product:.4f} kWh, MP steam (T-301 only; "
          f"R-301 from core) {steam_mp / product:.4f} kWh, power {(p1 + p2) / product:.4f} kWh")
    print(f"evaporator: {evap * 18.015:.0f} kg/h water ({evap * 18.015 / product:.3f} kg/kg product)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
