"""What neither propagate nor DWSIM calculates in the n-butanal plant (DESIGN.md D-007).

`cheme process propagate --fill` solves the material balance of the oxo section from
process/flowsheet.yaml (design specifications for the n-butanal rate, the reactor feed's CO and
the crude's water; the conversion steps; the component separators; the two recycles), and
`cheme process simulate --fill` solves the two columns and the three coolers in DWSIM, among
them C-102's reboiler duty Q1. This script reads those streams and gives what core has no model
for in the oxo section (DESIGN.md L-2), on the basis of processes/2-ethylhexanol-1's
scripts/balance.py (the same enthalpy data, its SRC-6):

- the outlet temperatures of the adiabatic mixers M101 (S5) and M501 (S22), of the adiabatic
  separator V101 (S8 to S10, S12, and S13 after the pump), of the adiabatic stripper C101 (S3,
  S14; the column feed S17 leaves C102V at S14's temperature) and of the compressor K101 (S11);
- the duties and powers Q4, Q17, Q18, P1, P3 and P6: R-101's heat covers C-102's whole
  reboiler (Q1, DWSIM's value, read from the flowsheet) and its surplus goes to cooling water
  (Q18 from the hydroformylation step R101, Q17 from the heavies step R102); C-102's vent and
  decanted water are cooled to 313 K in its overhead (Q4); electricity drives the compressor
  (P1), the crude pump (P6) and the other pumps (P3).

One enthalpy basis, kJ/kmol: each component from its standard formation enthalpy at
298.15 K, liquid for the aldehydes, the heavies and water (`chemicals` 1.5.2: CRC, ATcT), ideal
gas for propylene, propane, CO, hydrogen and the inerts; a liquid at a constant heat capacity
(process/materials.yaml), a vapour from the liquid through the heat of vaporization at 298.15 K
and a constant ideal-gas heat capacity. The reactor's duties are then H(out) - H(in) with the
heats of reaction in it (they equal process/reactions.yaml's). In a two-phase or liquid stream
the aldehydes and water are liquid and the light gases gaseous (their heat of solution left
out, L-2). Only the liquid propylene feed (S1) holds its propylene and propane as liquids, the
gas less its heat of vaporization at 298.15 K; that heat is taken up where S1 joins the gas in
M101.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). Run it after `cheme process simulate
--fill`: Q18 is R-101's heat less DWSIM's Q1.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)

GASES = ("C3H6", "C3H8", "CO", "H2", "N2")
# formation enthalpies at 298.15 K, kJ/kmol: gases as ideal gases (ATcT), the rest as liquids
# (CRC; butyl butyrate Yaws's gas value less the Pitzer heat of vaporization), as packaged in
# chemicals 1.5.2 (DESIGN.md SRC-6, the values of 2-ethylhexanol-1's scripts/balance.py)
HF = {
    "C3H6": 20370.0, "C3H8": -104390.0, "CO": -110525.0, "H2": 0.0, "N2": 0.0,
    "NBAL": -239200.0, "IBAL": -247300.0, "H2O": -285825.0, "BUBU": -573290.0,
}
# heats of vaporization at 298.15 K, kJ/kmol: CRC gas less CRC liquid formation enthalpy (the
# butanals; water ATcT); the Pitzer correlation of chemicals for butyl butyrate (Tc, omega
# packaged); propylene and propane from the HEOS fits of thermo 0.6.1 (only for liquid
# propylene, S1)
HVAP = {
    "NBAL": 34400.0, "IBAL": 31600.0, "H2O": 44003.0, "BUBU": 48390.0, "C3H6": 14090.0,
    "C3H8": 14800.0,
}
# ideal-gas heat capacities, kJ/(kmol K), means over 298-450 K of thermo 0.6.1 (HEOS fits for the
# gases and water, TRCIG for n-butanal, Joback for the rest)
CPG = {
    "C3H6": 76.3, "C3H8": 88.4, "CO": 29.3, "H2": 29.1, "N2": 29.2, "NBAL": 119.8,
    "IBAL": 120.1, "H2O": 34.1, "BUBU": 242.7,
}

# design choices (DESIGN.md D-007), ASSUMED unless stated
ETA_COMPRESSOR = 0.75
ETA_DRIVE = 0.95
ETA_PUMP = 0.60
RHO_CRUDE = 703.0  # kg/m3: n-butanal at 391 K and 5 MPa (thermo 0.6.1, DIPPR Perry 8E, COSTALD)
RHO_PROPYLENE = 506.0  # kg/m3: liquid propylene at 298 K (thermo 0.6.1, HEOS)
PROPYLENE_SUPPLY_KPA = 1800.0  # liquid propylene from the battery limit's storage, ASSUMED
OTHER_PUMPS_KW = 25.0  # reflux, product and effluent pumps together, ASSUMED allowance

# every step of the oxo section and the collection, with its energy streams (the pumps' and
# the compressor's work is neglected in the streams; the compressor's outlet temperature is its
# own): step, inlets, outlets, energy in, energy out
CLOSURE = (
    ("M101", ("S1", "S3", "S11", "S4"), ("S5",), (), ()),
    ("R101", ("S5",), ("S6",), (), ("Q1", "Q18")),
    ("R102", ("S6",), ("S7",), (), ("Q17",)),
    ("V101", ("S7",), ("S8", "S12"), (), ()),
    ("X101", ("S8",), ("S9", "S10"), (), ()),
    ("C101", ("S13", "S2"), ("S3", "S14"), (), ()),
    ("C102V", ("S14",), ("S15", "S16", "S17"), (), ("Q4",)),
    ("M501", ("S9", "S15"), ("S22",), (), ()),
)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return flowsheet, comps, streams, energy


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


LIQUID_GASES = ("S1",)  # the only stream whose propylene and propane are liquid


def h_comp(c, t, phase, comps, liquid_gases=False):
    """kJ/kmol of one component on the basis of the module docstring."""
    if c in GASES:
        h = HF[c] + CPG[c] * (t - T0)
        return h - HVAP[c] if liquid_gases and c in HVAP else h
    if phase == "vapor":
        return HF[c] + HVAP[c] + CPG[c] * (t - T0)
    return HF[c] + comps[c]["liquid_heat_capacity"] * (t - T0)


def enthalpy(flows, t, phase, comps, liquid_gases=False):
    return sum(n * h_comp(c, t, phase, comps, liquid_gases) for c, n in flows.items()) / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, h_of_t, lo=250.0, hi=700.0):
    """The temperature at which h_of_t (kW, rising with t) reaches target_kw."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if h_of_t(mid) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    _, comps, streams, energy = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def ph(sid):
        p = state(streams[sid], "phase", "liquid")
        return "liquid" if p == "two-phase" else p

    def n(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None, phase=None):
        return enthalpy(n(sid), t if t is not None else t_of(sid), phase or ph(sid), comps,
                        sid in LIQUID_GASES)

    def adiabatic(in_sids, out_sids):
        """The outlets of an adiabatic step at one temperature: enthalpy in = enthalpy out."""
        t = solve_t(sum(h(s) for s in in_sids), lambda x: sum(h(s, x) for s in out_sids))
        for s in out_sids:
            temps[s] = t
        return t

    def isentropic(flows, t1, ratio, eta):
        """Ideal-gas compression at the mixture's constant cp: (kW of shaft work, outlet K)."""
        total = sum(flows.values())
        cp = sum(f * CPG[c] for c, f in flows.items()) / total
        k = cp / (cp - R)
        dt_s = t1 * (ratio ** ((k - 1) / k) - 1)
        return total * cp * dt_s / eta / 3600.0, t1 + dt_s / eta

    def pump_kw(flow_kg_h, rho, lift_kpa):
        return flow_kg_h / rho * lift_kpa / 3600.0 / ETA_PUMP / ETA_DRIVE

    # --- oxo: separator, compressor, crude pump, stripper, mixer, reactor (R101 + R102 are one
    # vessel, R-101). V-101 and C-101 have no duty: their outlets take the temperature that
    # closes their balance (the aldehydes and water they evaporate into the gas cool them).
    adiabatic(("S7",), ("S8", "S12"))
    temps["S9"] = temps["S10"] = temps["S8"]  # X101 splits the gas
    temps["S13"] = temps["S12"]  # P-101's work neglected in the stream
    lift = state(streams["S13"], "pressure") - state(streams["S12"], "pressure")  # kPa
    out["P6"] = {"duty": round(pump_kw(state(streams["S12"], "flow"), RHO_CRUDE, lift), 1)}
    ratio = state(streams["S11"], "pressure") / state(streams["S10"], "pressure")
    work, temps["S11"] = isentropic(n("S10"), t_of("S10"), ratio, ETA_COMPRESSOR)
    out["P1"] = {"duty": round(work / ETA_DRIVE, 1)}
    adiabatic(("S13", "S2"), ("S3", "S14"))
    adiabatic(("S1", "S3", "S11", "S4"), ("S5",))
    q_r101 = h("S5") - h("S6")  # heat of the hydroformylation step (reactions, feed warmed)
    q17 = h("S6") - h("S7")  # heat of the heavies step
    out["Q17"] = {"duty": round(q17, 1)}
    q1 = energy["Q1"]["state"]["design"]["duty"]["value"] if energy["Q1"].get("state") else None
    if q1 is None:
        # the first pass, before DWSIM has run: the temperatures C-102's feed needs, no Q18
        print("Q1 (C-102's reboiler) has no duty yet: run cheme process simulate --fill, then "
              "this script again for Q18")
    elif q_r101 < q1:
        raise SystemExit("C-102's reboiler exceeds R-101's heat: add steam to it (D-007)")
    else:
        out["Q18"] = {"duty": round(q_r101 - q1, 1)}

    # --- C-102's vent and decanter: the vent and the water cooled to 313 K by the overhead
    # condenser; the organic goes on to the column at the stripper's temperature
    temps["S17"] = t_of("S14")
    out["Q4"] = {"duty": round(h("S14") - h("S15") - h("S16") - h("S17"), 1)}

    # --- pumps: the propylene feed pump from the battery limit, and an allowance for the rest
    p_c3 = pump_kw(state(streams["S1"], "flow"), RHO_PROPYLENE,
                   state(streams["S1"], "pressure") - PROPYLENE_SUPPLY_KPA)
    out["P3"] = {"duty": round(p_c3 + OTHER_PUMPS_KW, 1)}

    # --- collection
    adiabatic(("S9", "S15"), ("S22",))

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}
    print(f"R-101 heat {q_r101 + q17:.1f} kW (hydroformylation {q_r101:.1f}, heavies {q17:.1f});"
          f" C-102 reboiler (DWSIM) {q1} kW; propylene pump {p_c3:.1f} kW")
    duties = {k: v["duty"] for k, v in out.items() if "duty" in v}
    duties["Q1"] = q1
    for step, ins, outs, q_in, q_out in CLOSURE:
        if q1 is None and step == "R101":
            continue
        gap = (sum(h(s) for s in ins) + sum(duties[q] for q in q_in)
               - sum(h(s) for s in outs) - sum(duties[q] for q in q_out))
        print(f"closure {step}: {gap:.1f} kW")
        if abs(gap) > 1.0:
            raise SystemExit(f"{step}: energy balance open by {gap:.1f} kW (D-007)")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    for k, v in out.items():
        if "duty" in v and v["duty"] < 0:
            raise SystemExit(f"{k}: negative duty {v['duty']} kW: the energy stream's direction is wrong")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
