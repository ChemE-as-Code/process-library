"""Temperatures of the mixed streams, duties and power of glycine-1 (DESIGN.md D-009).

core solves the material balance (cheme process propagate: the reactor, the crystallizers,
centrifuges, dryers, the methanol column as a component separator, six design specifications
and two tears) and writes it into process/flowsheet.yaml. This script reads those flows and
compositions and gives what core does not derive:

- the temperatures of the mixed streams S05 (reactor feed), S09 (crystallizer feed), S17
  (column feed) and S28 (vapours to the condenser), on the liquid basis of
  process/materials.yaml (constant liquid_heat_capacity per component, the basis of core's
  conversion-step duty, ADR 0059);
- the duties of the ammonia vaporiser (Q01), the dryer vapour condenser (Q05), the methanol
  column (Q06 reboiler, Q07 condenser) and the evaporator condenser (Q10);
- the electric power (P1 to P3), as allowances.

Core's own models give the reactor's duty Q02 (conversion step), the crystallizers' Q03 and Q08
and the dryers' Q04 and Q09 (`cheme process crystallizers`); this script prints the reactor's as
a cross-check only and never writes it.

Property constants are single values from thermo 0.6.1 / chemicals 1.5.2, named where used
(library ADR 0037). Every design value below is ASSUMED unless a source is named.

Run: cheme run scripts/glycine_balance.py (prints the table; writes the balance-output JSON of
the library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# --- property constants (thermo 0.6.1) -------------------------------------------------------
NH3_TSAT = 291.01  # K, saturation of ammonia at 800 kPa(a)
NH3_HVAP = 20349.0  # kJ/kmol at 291 K
NH3_CPL = 77.81  # kJ/(kmol K), liquid at 265 K
NH3_CPG = 35.51  # kJ/(kmol K), ideal gas at 297 K
HVAP = {"MEOH": 35248.0, "H2O": 42253.0}  # kJ/kmol at 338.15 K (column top, condensers)
HVAP_323 = {"MEOH": 36140.0, "H2O": 42911.0}  # kJ/kmol at 323.15 K (evaporator vapour)
CPG = {"MEOH": 46.8, "H2O": 33.8}  # kJ/(kmol K), ideal gas at about 340 K
T_COND = 338.15  # K, condensing temperature of the column top and the dryer vapour (methanol-rich)

# --- design choices (DESIGN.md D-006, D-009), ASSUMED ----------------------------------------
REFLUX = 1.0  # methanol column reflux ratio (distillate about 98 wt% methanol; not checked against a VLE model)
RES_TIME_H = 0.5  # reactor residence time (US 3,215,736: 8 to 20 min at 75 degC continuous)
LIQ_DENSITY = 1150.0  # kg/m3, reactor liquor
AGITATION_KW_M3 = 1.0  # stirred reactor and crystallizer, kW per m3
CRYST_RES_H = 1.0  # glycine crystallizer residence time
CRYST_DENSITY = 900.0  # kg/m3, methanol-water slurry
PUMP_DP_KPA = 300.0  # pumps: head of every transfer pump
PUMP_EFF = 0.65
CENTRIFUGE_KWH_T = 3.0  # kWh per t of wet cake
DRYER_FAN_KWH_T = 15.0  # kWh per t of dried product (fan, conveyors, packing)
EVAP_CIRC_KW = 30.0  # forced-circulation pump of CR-401
VACUUM_KW = 15.0  # liquid-ring vacuum pump of E-401


def load():
    mats = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    flow = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mats["components"]}
    streams = {s["id"]: s for s in flow["streams"] if s.get("kind") != "energy"}
    return comps, streams


def kmol(stream, comps):
    """Component -> kmol/h of a stream (from its flow and composition)."""
    st = stream["state"]["design"]
    f = st["flow"]["value"]
    comp = st["composition"]
    vals = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x * comps[c]["molar_mass"] for c, x in vals.items())
        n = f / mw
        return {c: x * n for c, x in vals.items()}
    return {c: x * f / comps[c]["molar_mass"] for c, x in vals.items()}


def temp(stream):
    return stream["state"]["design"]["temperature"]["value"]


def cp_flow(n, comps):
    """kW/K of a stream on the liquid basis."""
    return sum(v * comps[c]["liquid_heat_capacity"] for c, v in n.items()) / 3600.0


def mix(inlets, comps):
    """Adiabatic mixing on the liquid basis: the outlet temperature."""
    num = sum(cp_flow(n, comps) * t for n, t in inlets)
    den = sum(cp_flow(n, comps) for n, _ in inlets)
    return num / den


def mass(n, comps):
    return sum(v * comps[c]["molar_mass"] for c, v in n.items())


def main():
    comps, s = load()
    n = {k: kmol(v, comps) for k, v in s.items() if "composition" in v["state"]["design"]}
    out = {}

    # mixed-stream temperatures (liquid basis; the ammonia gas enters with its gas constant)
    t05 = mix([(n["S01"], temp(s["S01"])), (n["S03"], temp(s["S03"])), (n["S04"], temp(s["S04"])),
               (n["S24"], temp(s["S24"])), (n["S30"], temp(s["S30"]))], comps)
    t09 = mix([(n["S06"], temp(s["S06"])), (n["S07"], temp(s["S07"])), (n["S08"], temp(s["S08"]))], comps)
    t17 = mix([(n["S13"], temp(s["S13"])), (n["S16"], temp(s["S16"]))], comps)
    # vapours: the crystallizer's water vapour and the salt dryer's vapour, gas constants
    v21 = n["S21"]
    v27 = n["S27"]
    cpg21 = sum(x * CPG.get(c, 33.8) for c, x in v21.items())
    cpg27 = sum(x * CPG.get(c, 33.8) for c, x in v27.items())
    t28 = (cpg21 * temp(s["S21"]) + cpg27 * temp(s["S27"])) / (cpg21 + cpg27)
    for sid, t in (("S05", t05), ("S09", t09), ("S17", t17), ("S28", t28)):
        out[sid] = {"temperature": round(t, 2)}

    # Q01 ammonia vaporiser: liquid 240.15 K -> saturation at 800 kPa(a) -> gas at S03
    nn = n["S02"]["NH3"]
    q01 = nn * (NH3_CPL * (NH3_TSAT - temp(s["S02"])) + NH3_HVAP
                + NH3_CPG * (temp(s["S03"]) - NH3_TSAT)) / 3600.0

    # Q05 dryer vapour condenser: S15 vapour -> condensed at T_COND -> liquid S16
    v15 = n["S15"]
    q05 = (sum(x * CPG.get(c, 33.8) for c, x in v15.items()) * (temp(s["S15"]) - T_COND)
           + sum(x * HVAP.get(c, 0.0) for c, x in v15.items())) / 3600.0 \
        + cp_flow(v15, comps) * (T_COND - temp(s["S16"]))

    # methanol column: total condenser at T_COND, distillate subcooled to S18; reboiler closes
    # the column's balance (feed S17 at t17, bottoms S19, distillate S18, liquid basis)
    d = n["S18"]
    hv_d = sum(x * HVAP.get(c, 0.0) for c, x in d.items())  # kJ/h per (kmol/h) of distillate
    q07 = ((REFLUX + 1.0) * hv_d) / 3600.0 + cp_flow(d, comps) * (T_COND - temp(s["S18"]))
    h_in = cp_flow(n["S17"], comps) * (t17 - T0)
    h_out = cp_flow(n["S18"], comps) * (temp(s["S18"]) - T0) + cp_flow(n["S19"], comps) * (temp(s["S19"]) - T0)
    q06 = q07 + h_out - h_in

    # Q10 evaporator condenser: S28 vapour (water, a trace of methanol) condensed to S29
    v28 = n["S28"]
    q10 = (sum(x * CPG.get(c, 33.8) for c, x in v28.items()) * (t28 - 323.15)
           + sum(x * HVAP_323.get(c, 0.0) for c, x in v28.items())) / 3600.0 \
        + cp_flow(v28, comps) * (323.15 - temp(s["S29"]))

    # power, allowances
    m05 = s["S05"]["state"]["design"]["flow"]["value"]
    m09 = s["S09"]["state"]["design"]["flow"]["value"]
    pump = lambda m, rho=1000.0: m / 3600.0 / rho * PUMP_DP_KPA / PUMP_EFF  # kW
    p1 = AGITATION_KW_M3 * m05 * RES_TIME_H / LIQ_DENSITY + pump(m05, LIQ_DENSITY) \
        + pump(s["S01"]["state"]["design"]["flow"]["value"], 1300.0)
    cake = s["S12"]["state"]["design"]["flow"]["value"]
    prod = s["S14"]["state"]["design"]["flow"]["value"]
    p2 = AGITATION_KW_M3 * m09 * CRYST_RES_H / CRYST_DENSITY + CENTRIFUGE_KWH_T * cake / 1000.0 \
        + DRYER_FAN_KWH_T * prod / 1000.0 + pump(m09, CRYST_DENSITY) \
        + pump(s["S17"]["state"]["design"]["flow"]["value"], 900.0) \
        + pump((REFLUX + 1.0) * s["S18"]["state"]["design"]["flow"]["value"], 790.0)
    salt_cake = s["S22"]["state"]["design"]["flow"]["value"]
    salt = s["S26"]["state"]["design"]["flow"]["value"]
    p3 = EVAP_CIRC_KW + VACUUM_KW + CENTRIFUGE_KWH_T * salt_cake / 1000.0 + DRYER_FAN_KWH_T * salt / 1000.0 \
        + pump(s["S23"]["state"]["design"]["flow"]["value"], 1200.0) + pump(s["S29"]["state"]["design"]["flow"]["value"])

    for sid, q in (("Q01", q01), ("Q05", q05), ("Q06", q06), ("Q07", q07), ("Q10", q10),
                   ("P1", p1), ("P2", p2), ("P3", p3)):
        out[sid] = {"duty": round(q, 1)}

    # cross-check of core's conversion-step duty of R101 (never written by this script)
    rx = yaml.safe_load((ROOT / "process" / "reactions.yaml").read_text(encoding="utf-8"))
    dh = {r["id"]: r["heat_of_reaction"]["value"] for r in rx["reactions"]}
    mca = n["S05"]["MCA"]
    xi_amm = 0.95 * mca
    xi_ida = 0.05 * mca / 2.0
    q_rx = -(xi_amm * dh["AMM"] + xi_ida * dh["IDAF"]) / 3600.0
    q02 = q_rx + cp_flow(n["S05"], comps) * (t05 - T0) - cp_flow(n["S06"], comps) * (temp(s["S06"]) - T0)

    print("glycine-1 balance script (liquid basis of process/materials.yaml)")
    for sid in ("S05", "S09", "S17", "S28"):
        print(f"  {sid} temperature {out[sid]['temperature']:.2f} K")
    print(f"  heat of reaction released {q_rx:.1f} kW; R101 duty cross-check {q02:.1f} kW (core writes Q02)")
    for sid in ("Q01", "Q05", "Q06", "Q07", "Q10", "P1", "P2", "P3"):
        print(f"  {sid} {out[sid]['duty']:.1f} kW")
    prodkg = prod
    print(f"  per kg of glycine: reboiler {q06 * 3.6 / prodkg:.2f} MJ, NH3 vaporiser {q01 * 3.6 / prodkg:.3f} MJ, "
          f"power {(p1 + p2 + p3) / prodkg:.3f} kWh")
    print(f"  liquor heat capacity of S09: {cp_flow(n['S09'], comps) * 3600 / mass(n['S09'], comps):.2f} kJ/(kg K); "
          f"of S19: {cp_flow(n['S19'], comps) * 3600 / mass(n['S19'], comps):.2f} kJ/(kg K)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
