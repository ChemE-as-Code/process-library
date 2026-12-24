"""What core cannot calculate in the benzyl alcohol plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
benzyl chloride feed for the product rate and the toluene make-up for the solvent ratio (design
specifications), the conversion reactor R101, the component separators, the mixers and the
toluene recycle (tear S19), and writes R101's duty Q2, the reactor column's steam, from the heats
of reaction and the liquids' heat capacities (core ADR 0059). This script reads the streams
propagate wrote and gives what core has no model for:

- the temperatures core does not derive (DESIGN.md L-4): the soda solution after dissolving
  (S6, with the heat of solution), the wash water leaving the washing zone (S12, the zone
  adiabatic), the spent brine mixed with it (S13), the soda solution heated by the brine in the
  extraction zone's tubes (S7, an ASSUMED approach) and the brine after it (S14), the toluene to
  the column (S20) and the effluent (S25);
- every other duty and power (kW): the brine-to-soda heat Q1, the vent condenser Q3, the
  columns' reboilers and condensers Q4 to Q7 (L-1: no continuous column model; ASSUMED reflux
  ratios), the product cooler Q8 and the drives P1 to P4.

Enthalpy basis (as propagate's): liquids at the constant heat capacities of
process/materials.yaml from 298.15 K, the dissolved salts with almost none; the columns'
reboilers close each column's balance with its condenser, so the latent heats cancel over the
column. Heats of vaporization at the condensing temperatures from thermo 0.6.1 (SRC-6).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# heats of vaporization, kJ/kmol, thermo 0.6.1 (methods HEOS_FIT for toluene and water,
# VDI_PPDS for benzyl chloride, DIPPR_PERRY_8E for benzyl alcohol, MORGAN_KOBAYASHI for dibenzyl
# ether), at the solvent column's top (335 K, toluene's boiling point at 20 kPa(a)), the product
# column's top (390.2 K, benzyl alcohol's at 5 kPa(a)) and the vent (300 K); single values,
# library ADR 0037, DESIGN.md SRC-6
HVAP_335 = {"TOL": 36030.0, "H2O": 42390.0, "BCL": 47310.0, "BNOH": 62340.0, "DBE": 74000.0, "CO2": 0.0}
HVAP_390 = {"TOL": 32730.0, "H2O": 39730.0, "BCL": 44540.0, "BNOH": 57150.0, "DBE": 67950.0, "CO2": 0.0}
HVAP_300 = {"TOL": 37940.0, "H2O": 43910.0}
# ideal-gas heat capacities near 300 K, kJ/(kmol K), thermo 0.6.1 (SRC-6)
CP_IG = {"CO2": 37.23, "TOL": 104.46, "H2O": 33.60}
# vapour pressures, kPa, thermo 0.6.1 (HEOS_FIT, IAPWS): at the degassing (323.15 K) and the vent
# condenser's outlet (278.15 K)
PSAT_323 = {"TOL": 12.288, "H2O": 12.352}
# heat of solution of anhydrous sodium carbonate in water, kJ/kmol: CRC aqueous ions
# (2 x -240.1 - 677.1) less the CRC solid (-1130.7), chemicals 1.5.2 (SRC-6)
DH_SOLN_NA2CO3 = -26600.0
# liquid densities at 298 K, kg/m3, thermo 0.6.1, for the pumps; the soda solution's, ASSUMED
RHO = {"S1": 1097.0, "S4": 997.0, "S6": 1110.0, "S20": 862.0}

# design choices (DESIGN.md D-009), ASSUMED
T_ORG_WASHED = 323.15      # the washed organic phase S11 (also the flowsheet's given value)
APPROACH_SODA = 10.0       # K, the soda solution leaves the extraction zone's tubes 10 K below the brine
REFLUX_C201 = 1.0          # solvent column, mol reflux per mol distillate
REFLUX_C202 = 1.0          # product column
P_DISCHARGE = 2000.0       # kPa(a), the pumps into the reactor column
P_SUCTION = 200.0          # kPa(a)
ETA_PUMP = 0.60
ETA_DRIVE = 0.95
POWER_KW = {
    "P2": 4.0,   # soda ash conveying and the dissolving tank's agitator
    "P3": 9.5,   # C-201: liquid-ring vacuum pump 7.5 kW, reflux, bottoms and toluene pumps 2 kW
    "P4": 7.5,   # C-202: liquid-ring vacuum pump 5.5 kW, reflux, product and residue pumps 2 kW
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return comps, streams, energy


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def cp_flow(flows, comps):
    """kW/K of a liquid stream."""
    return sum(n * comps[c]["liquid_heat_capacity"] for c, n in flows.items()) / 3600.0


def h_liq(flows, t, comps):
    """kW of a liquid stream from 298.15 K."""
    return cp_flow(flows, comps) * (t - T0)


def main() -> None:
    comps, streams, energy = load()

    def f(sid):
        return kmol(streams[sid], comps)

    def t_given(sid):
        return streams[sid]["state"]["design"]["temperature"]["value"]

    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    # M101: soda ash dissolved in the process water, adiabatic, with its heat of solution
    n_soda = f("S2").get("NA2CO3", 0.0)
    q_soln = -n_soda * DH_SOLN_NA2CO3 / 3600.0
    temps["S6"] = T0 + q_soln / cp_flow(f("S6"), comps)

    # W101: the washing zone adiabatic; the organic phase S9 (418.15 K) leaves as S11 at
    # T_ORG_WASHED, the cold wash water S4 takes its heat and leaves as S12
    q_wash = h_liq(f("S9"), t_given("S9"), comps) + h_liq(f("S4"), t_given("S4"), comps) \
        - h_liq(f("S11"), T_ORG_WASHED, comps)
    temps["S12"] = T0 + q_wash / cp_flow(f("S12"), comps)

    # M102: the spent brine S10 with the warm wash water S12
    h13 = h_liq(f("S10"), t_given("S10"), comps) + h_liq(f("S12"), temps["S12"], comps)
    temps["S13"] = T0 + h13 / cp_flow(f("S13"), comps)

    # E101/E102: the soda solution leaves the extraction zone's tubes APPROACH_SODA below the
    # brine entering them; the brine gives that heat (Q1) and leaves as S14
    temps["S7"] = temps["S13"] - APPROACH_SODA
    q1 = cp_flow(f("S6"), comps) * (temps["S7"] - temps["S6"])
    temps["S14"] = temps["S13"] - q1 / cp_flow(f("S13"), comps)
    out["Q1"] = {"duty": round(q1, 1)}

    # M201: recycled toluene S19 with the make-up S5
    h20 = h_liq(f("S19"), t_given("S19"), comps) + h_liq(f("S5"), t_given("S5"), comps)
    temps["S20"] = T0 + h20 / cp_flow(f("S20"), comps)

    # M202: the brine S14 with the decanter water S21
    h25 = h_liq(f("S14"), temps["S14"], comps) + h_liq(f("S21"), t_given("S21"), comps)
    temps["S25"] = T0 + h25 / cp_flow(f("S25"), comps)

    # V101 with E-103: the vapour of the flash at 323.15 K and 110 kPa(a) (CO2 with toluene and
    # water at their partial pressures over the crude: toluene at its mole fraction, water at
    # saturation, the crude being saturated with water) cooled to 278.15 K; what condenses above
    # the vent S15 returns to the crude (in S16)
    p_flash = streams["S16"]["state"]["design"]["pressure"]["value"]
    crude = f("S16")
    x_tol = crude.get("TOL", 0.0) / sum(crude.values())
    y_tol = x_tol * PSAT_323["TOL"] / p_flash
    y_w = PSAT_323["H2O"] / p_flash
    vent = f("S15")
    n_vap = vent["CO2"] / (1.0 - y_tol - y_w)
    cond_tol = n_vap * y_tol - vent.get("TOL", 0.0)
    cond_w = n_vap * y_w - vent.get("H2O", 0.0)
    q3 = (cond_tol * HVAP_300["TOL"] + cond_w * HVAP_300["H2O"]
          + (vent["CO2"] * CP_IG["CO2"] + n_vap * y_tol * CP_IG["TOL"] + n_vap * y_w * CP_IG["H2O"])
          * (323.15 - 278.15)) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}

    # C-201: the condenser condenses (R + 1) times the distillate at 335 K and subcools the
    # distillate S17 to its given temperature; the reboiler closes the column's balance
    d17 = f("S17")
    q5 = ((REFLUX_C201 + 1.0) * sum(n * HVAP_335[c] for c, n in d17.items()) / 3600.0
          + cp_flow(d17, comps) * (335.0 - t_given("S17")))
    q4 = q5 + h_liq(d17, t_given("S17"), comps) + h_liq(f("S18"), t_given("S18"), comps) \
        - h_liq(f("S16"), t_given("S16"), comps)
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}

    # C-202: the condenser condenses (R + 1) times the distillate S22 at its bubble point
    d22 = f("S22")
    q7 = (REFLUX_C202 + 1.0) * sum(n * HVAP_390[c] for c, n in d22.items()) / 3600.0
    q6 = q7 + h_liq(d22, t_given("S22"), comps) + h_liq(f("S24"), t_given("S24"), comps) \
        - h_liq(f("S18"), t_given("S18"), comps)
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q7"] = {"duty": round(q7, 1)}

    # E201: the product cooled to storage
    q8 = h_liq(d22, t_given("S22"), comps) - h_liq(f("S23"), t_given("S23"), comps)
    out["Q8"] = {"duty": round(q8, 1)}

    # P1: the pumps into the reactor column (benzyl chloride, wash water, soda solution, toluene)
    vol = sum(streams[s]["state"]["design"]["flow"]["value"] / RHO[s] for s in RHO) / 3600.0  # m3/s
    p1 = vol * (P_DISCHARGE - P_SUCTION) / (ETA_PUMP * ETA_DRIVE)
    out["P1"] = {"duty": round(p1, 1)}
    for k, v in POWER_KW.items():
        out[k] = {"duty": v}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    product = streams["S23"]["state"]["design"]["flow"]["value"]
    q2 = energy["Q2"]["state"]["design"].get("duty", {}).get("value")
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"heat of solution of the soda {q_soln:.1f} kW; washing zone heat to the wash water {q_wash:.1f} kW")
    print(f"vent: {n_vap:.3f} kmol/h at 323 K, condensed {cond_tol:.4f} kmol/h toluene, {cond_w:.4f} kmol/h water")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    steam = (q2 or 0.0) + q4 + q6
    cw = q5 + q7 + q8
    power = p1 + sum(POWER_KW.values())
    print(f"R101 Q2 (propagate) {q2} kW; steam {steam:.1f} kW = {steam / product:.4f} kWh/kg "
          f"(reactor column {(q2 or 0.0) / product:.4f}, columns {(q4 + q6) / product:.4f}); "
          f"cooling water {cw / product:.4f} kWh/kg; chilled water {q3 / product:.5f} kWh/kg; "
          f"power {power / product:.4f} kWh/kg")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
