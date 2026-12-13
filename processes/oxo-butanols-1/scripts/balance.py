"""What neither propagate nor DWSIM calculates in the butanols plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance of the oxo and hydrogenation
sections from process/flowsheet.yaml (design specifications for the n-butanol rate, the fresh
synthesis gas and the hydrogen, the conversion steps, the component separators and the two
cycle-gas tears), and `cheme process simulate --fill` solves the three alcohol columns and the
two product coolers in DWSIM. This script reads the propagated streams and gives what core has
no model for in the two reaction sections (DESIGN.md L-2), on the basis of
processes/n-butyraldehyde-1's scripts/balance.py (the same enthalpy data, its SRC-6):

- the outlet temperatures of the adiabatic mixers M101 (S4), M102 (S12), M201 (S18) and M501
  (S33), of the adiabatic degasser C101 (S9, S10) and of the three compressors (S11, S3, S17);
- the duties and powers Q1 to Q6 and P1 to P5: R-101's heat and the heavies step's to cooling
  water (Q1, Q2), the product condenser V-101 (Q3), the hydrogenation feed's vaporiser on MP
  steam (Q4), R-201's reaction heat raising LP steam (Q5), the product condenser V-201 (Q6), and
  electricity for the compressors, the crude pump and the other pumps.

One enthalpy basis, kJ/kmol: each component from its standard formation enthalpy at 298.15 K,
liquid for the aldehydes, alcohols and heavies (`chemicals` 1.5.2: CRC, ATcT), ideal gas for
propylene, propane, CO, hydrogen and the inerts; a liquid at a constant heat capacity
(process/materials.yaml), a vapour from the liquid through the heat of vaporization at 298.15 K
and a constant ideal-gas heat capacity. The reactors' duties are then H(out) - H(in) with the
heats of reaction in it (they equal process/reactions.yaml's). In a liquid or two-phase stream
the organics are liquid and the light gases gaseous (their heat of solution left out, L-2); in a
vapour stream everything is gas. Only the liquid propylene feed (S1) holds its propylene and
propane as liquids, the gas less its heat of vaporization at 298.15 K.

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
R = 8.314462618  # kJ/(kmol K)

GASES = ("C3H6", "C3H8", "CO", "H2", "N2")
# formation enthalpies at 298.15 K, kJ/kmol: gases as ideal gases (ATcT), the rest as liquids
# (CRC; butyl butyrate Yaws's gas value less the Pitzer heat of vaporization), as packaged in
# chemicals 1.5.2 (DESIGN.md SRC-6)
HF = {
    "C3H6": 20370.0, "C3H8": -104390.0, "CO": -110525.0, "H2": 0.0, "N2": 0.0,
    "NBAL": -239200.0, "IBAL": -247300.0, "NBOL": -327300.0, "IBOL": -334700.0,
    "BUBU": -573290.0,
}
# heats of vaporization at 298.15 K, kJ/kmol: CRC gas less CRC liquid formation enthalpy (the
# butanals -204.8 and -215.7, the butanols -274.9 and -283.8 kJ/mol gas); the Pitzer
# correlation of chemicals for butyl butyrate; propylene and propane from the HEOS fits of
# thermo 0.6.1 (only for liquid propylene, S1)
HVAP = {
    "NBAL": 34400.0, "IBAL": 31600.0, "NBOL": 52400.0, "IBOL": 50900.0, "BUBU": 48390.0,
    "C3H6": 14090.0, "C3H8": 14800.0,
}
# ideal-gas heat capacities, kJ/(kmol K), means over 298-450 K of thermo 0.6.1 (HEOS fits for the
# gases, TRCIG for n-butanal, Joback for the rest)
CPG = {
    "C3H6": 76.3, "C3H8": 88.4, "CO": 29.3, "H2": 29.1, "N2": 29.2, "NBAL": 119.8,
    "IBAL": 120.1, "NBOL": 130.3, "IBOL": 131.5, "BUBU": 242.7,
}

# design choices (DESIGN.md D-008), ASSUMED unless stated
ETA_COMPRESSOR = 0.75
ETA_DRIVE = 0.95
ETA_PUMP = 0.60
RHO_CRUDE = 790.0  # kg/m3: liquid butanals near 313 K, ASSUMED (CRC gives 0.80 g/cm3 at 293 K)
RHO_PROPYLENE = 506.0  # kg/m3: liquid propylene at 298 K (thermo 0.6.1, HEOS)
PROPYLENE_SUPPLY_KPA = 1000.0  # liquid propylene from the battery limit's storage, ASSUMED
OTHER_PUMPS_KW = 30.0  # reflux, product and effluent pumps together, ASSUMED allowance

# every step of the two reaction sections and the collection, with its energy streams (the
# pumps' and compressors' work is neglected in the streams; the compressors' outlet temperatures
# are their own): step, inlets, outlets, energy in, energy out
CLOSURE = (
    ("M101", ("S1", "S2", "S3"), ("S4",), (), ()),
    ("R101", ("S4",), ("S5",), (), ("Q1",)),
    ("R102", ("S5",), ("S6",), (), ("Q2",)),
    ("V101", ("S6",), ("S7", "S8"), (), ("Q3",)),
    ("C101", ("S8",), ("S9", "S10"), (), ()),
    ("M102", ("S7", "S11"), ("S12",), (), ()),
    ("X101", ("S12",), ("S13", "S14"), (), ()),
    ("M201", ("S15", "S16", "S17"), ("S18",), (), ()),
    ("E201", ("S18",), ("S19",), ("Q4",), ()),
    ("R201", ("S19",), ("S20",), (), ("Q5",)),
    ("V201", ("S20",), ("S21", "S22"), (), ("Q6",)),
    ("X201", ("S21",), ("S23", "S24"), (), ()),
    ("M501", ("S13", "S23"), ("S33",), (), ()),
)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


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


def solve_t(target_kw, h_of_t, lo=200.0, hi=900.0):
    """The temperature at which h_of_t (kW, rising with t) reaches target_kw."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if h_of_t(mid) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    _, comps, streams = load()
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

    def ratio_of(a, b):
        return state(streams[b], "pressure") / state(streams[a], "pressure")

    # --- oxo: degasser (adiabatic), its compressor, the cycle gas mixer, purge, cycle compressor
    adiabatic(("S8",), ("S9", "S10"))
    work, temps["S11"] = isentropic(n("S9"), t_of("S9"), ratio_of("S9", "S11"), ETA_COMPRESSOR)
    out["P2"] = {"duty": round(work / ETA_DRIVE, 1)}
    adiabatic(("S7", "S11"), ("S12",))
    temps["S13"] = temps["S14"] = temps["S12"]  # X101 splits the gas
    work, temps["S3"] = isentropic(n("S14"), t_of("S14"), ratio_of("S14", "S3"), ETA_COMPRESSOR)
    out["P1"] = {"duty": round(work / ETA_DRIVE, 1)}
    adiabatic(("S1", "S2", "S3"), ("S4",))
    out["Q1"] = {"duty": round(h("S4") - h("S5"), 1)}  # hydroformylation, feed warmed to 368 K
    out["Q2"] = {"duty": round(h("S5") - h("S6"), 1)}  # the heavies step
    out["Q3"] = {"duty": round(h("S6") - h("S7") - h("S8"), 1)}  # V-101 to 313 K

    # --- crude pump and hydrogenation
    temps["S15"] = t_of("S10")
    lift = state(streams["S15"], "pressure") - state(streams["S10"], "pressure")
    out["P4"] = {"duty": round(pump_kw(state(streams["S10"], "flow"), RHO_CRUDE, lift), 1)}
    temps["S23"] = temps["S24"] = state(streams["S21"], "temperature")
    work, temps["S17"] = isentropic(n("S24"), t_of("S24"), ratio_of("S24", "S17"), ETA_COMPRESSOR)
    out["P5"] = {"duty": round(work / ETA_DRIVE, 1)}
    adiabatic(("S15", "S16", "S17"), ("S18",))
    out["Q4"] = {"duty": round(h("S19") - h("S18"), 1)}  # vaporiser and superheater
    out["Q5"] = {"duty": round(h("S19") - h("S20"), 1)}  # R-201 (vapour in, vapour out)
    out["Q6"] = {"duty": round(h("S20") - h("S21") - h("S22"), 1)}  # V-201 to 313 K

    # --- pumps: the propylene feed pump from the battery limit, and an allowance for the rest
    p_c3 = pump_kw(state(streams["S1"], "flow"), RHO_PROPYLENE,
                   state(streams["S1"], "pressure") - PROPYLENE_SUPPLY_KPA)
    out["P3"] = {"duty": round(p_c3 + OTHER_PUMPS_KW, 1)}

    # --- collection
    adiabatic(("S13", "S23"), ("S33",))

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}
    print(f"R-101 heat {out['Q1']['duty'] + out['Q2']['duty']:.1f} kW; R-201 heat {out['Q5']['duty']:.1f} kW;"
          f" propylene pump {p_c3:.1f} kW")
    duties = {k: v["duty"] for k, v in out.items() if "duty" in v}
    # each step's energy balance, with its streams at the temperatures above
    for step, ins, outs, q_in, q_out in CLOSURE:
        gap = (sum(h(s) for s in ins) + sum(duties[q] for q in q_in)
               - sum(h(s) for s in outs) - sum(duties[q] for q in q_out))
        print(f"closure {step}: {gap:.1f} kW")
        if abs(gap) > 1.0:
            raise SystemExit(f"{step}: energy balance open by {gap:.1f} kW (D-008)")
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
