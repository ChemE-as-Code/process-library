"""What core cannot calculate in the hydrogen iodide plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the HI rate, the H2/I2 ratio at the reactor, the nitrogen of the
recycle gas and the caustic of the scrubber), the equilibrium reactor R101 on the NIST-JANAF
constant, the component separators, the splitter and the recycles (tear S6). This script reads the
streams propagate wrote and gives what core has no model for:

- every duty and power (kW), the energy streams Q1 to Q13 and P1 to P4, R-101's Q4 included
  (core 1.13 writes no duty for an equilibrium step, DESIGN.md L-1), on one enthalpy basis: ideal
  gases from the formation enthalpies and heat capacities of process/materials.yaml (the basis of
  core's reactor model); liquid iodine from the gas through its heat of vaporization at the
  melting point and its liquid heat capacity, solid iodine through its heat of fusion and solid
  heat capacity; liquid HI and liquid water from the gas through their heats of vaporization at
  the stream's temperature; dissolved hydrogen and nitrogen as ideal gases (no heat of solution);
- the temperatures core does not derive (DESIGN.md L-3): E-101's effluent outlet S9, K-101's
  discharge S13 and the recycle gas S22 (with S23 and S24 at its temperature);
- the shares of the three separators that are set by a vapour pressure (X-101, V-102, C-101),
  printed as a check of the `recovery:` values (tests/test_hydrogen_iodide_1.py).

No property package of core covers HI, I2 or their liquids (DESIGN.md L-2). The property values
below are single values of thermo 0.6.1 / chemicals 1.5.2 (library ADR 0037; DESIGN.md SRC-5),
with the method named.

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

# iodine (thermo 0.6.1 / chemicals 1.5.2): melting point 386.7 K; heat of vaporization at it,
# VDI_PPDS, 45 050 kJ/kmol; heat of fusion, CRC, 15 520 kJ/kmol; liquid heat capacity,
# WEBBOOK_SHOMATE, 80.67 kJ/(kmol K) (constant over the liquid range); the solid heat capacity
# (WEBBOOK_SHOMATE) integrated from 313.15 and from 273.15 K to the melting point
I2_TM = 386.7
I2_HVAP_TM = 45050.0
I2_HFUS = 15520.0
I2_CPL = 80.67
I2_SOLID_INT = {313.15: 4330.2, 273.15: 6503.4}
# HI heat of vaporization, VDI_PPDS, kJ/kmol, interpolated linearly
HI_HVAP = [(238.15, 20239.6), (273.15, 18718.2), (298.15, 17494.2), (313.15, 16687.5),
           (318.15, 16404.0), (323.15, 16112.3)]
# water heat of vaporization, HEOS_FIT, kJ/kmol
H2O_HVAP = {313.15: 43344.3, 393.15: 39671.7}
# vapour and sublimation pressures that set the separators' shares (kPa)
PSUB_I2_273 = 0.0040043  # iodine at 273.15 K, LANDOLT
PSAT_HI_238 = 103.135  # HI at 238.15 K, VDI_PPDS
PSAT_HI_313 = 1157.383  # HI at 313.15 K, VDI_PPDS
# liquid densities, VDI_PPDS, kg/m3
RHO_I2_LIQ = 3959.0  # 393.15 K
RHO_HI_LIQ = 2798.0  # 238.15 K

# design choices (DESIGN.md D-007, D-009), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of each stage of K-101
ETA_DRIVE = 0.95  # motor and gear
T_INTERCOOL = 308.15  # K-101's intercooler outlet, cooling water
ETA_PUMP = 0.5
C101_REFLUX = 0.5  # reflux ratio of the HI column (iodine is far less volatile)
C101_TOP = 318.06  # HI's boiling point at 1300 kPa(a), VDI_PPDS
ETA_CARNOT = 0.5  # second-law efficiency of the refrigeration package
T_COND_REFRIG = 313.15  # refrigerant condensing on cooling water
T_EVAP_TRAPS = 263.15  # brine for the iodine traps
T_EVAP_HI = 228.15  # refrigerant for the HI condenser, 10 K below the flash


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
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_ig(comp, t):
    """Ideal-gas enthalpy on the formation basis at 298.15 K, kJ/kmol."""
    a = [float(v) for v in comp["ideal_gas"]["cp_R"]]  # YAML 1.1 reads 7e-08 as a string

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return comp["ideal_gas"]["dHf_298"] + R * (integral(t) - integral(T0))


def interp(table, t):
    for (t1, v1), (t2, v2) in zip(table, table[1:]):
        if t1 <= t <= t2:
            return v1 + (v2 - v1) * (t - t1) / (t2 - t1)
    raise ValueError(f"{t} K outside the table {table[0][0]}-{table[-1][0]} K")


def h_i2_liquid(comps, t):
    """Liquid iodine (also subcooled, as the iodine dissolved in liquid HI), kJ/kmol."""
    return h_ig(comps["I2"], I2_TM) - I2_HVAP_TM + I2_CPL * (t - I2_TM)


def h_i2_solid(comps, t):
    return h_i2_liquid(comps, I2_TM) - I2_HFUS - I2_SOLID_INT[t]


def h_comp(comps, c, t, phase):
    if phase == "vapor" or c in ("H2", "N2"):
        return h_ig(comps[c], t)
    if c == "I2":
        return h_i2_solid(comps, t) if phase == "solid" else h_i2_liquid(comps, t)
    if c == "HI":
        return h_ig(comps["HI"], t) - interp(HI_HVAP, t)
    if c == "H2O":
        return h_ig(comps["H2O"], t) - H2O_HVAP[t]
    raise ValueError(f"no liquid enthalpy for {c}")


def enthalpy(flows, t, phase, comps):
    """kW of a set of component flows (kmol/h) at t in one phase."""
    return sum(n * h_comp(comps, c, t, phase) for c, n in flows.items()) / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=200.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def cp_mix(flows, comps, t):
    n = sum(flows.values())
    return sum(f * (h_ig(comps[c], t + 0.5) - h_ig(comps[c], t - 0.5)) for c, f in flows.items()) / n


def compress(flows, comps, t_in, ratio):
    """One adiabatic stage of an ideal-gas mixture: (outlet temperature, shaft power kW)."""
    t_s = t_in
    for _ in range(50):  # isentropic outlet with the mean cp over the stage
        cp = cp_mix(flows, comps, (t_in + t_s) / 2)
        t_s = t_in * ratio ** (R / cp)
    w_s = enthalpy(flows, t_s, "vapor", comps) - enthalpy(flows, t_in, "vapor", comps)
    w = w_s / ETA_COMPRESSOR
    t_out = solve_t(enthalpy(flows, t_in, "vapor", comps) + w, flows, "vapor", comps)
    return t_out, w


def main() -> None:
    fs, comps, streams = load()
    temps: dict[str, float] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def f(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(f(sid), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "vapor"), comps)

    out: dict[str, dict] = {}

    # M-101: the flakes S1 (solid iodine with liquid water at 313.15 K) and the traps' molten
    # iodine S11 melted to S2 at 393.15 K; the water boils off at 393.15 K (Q1, LP steam) and
    # condenses to S4 in the vent condenser (Q2, cooling water)
    s1 = f("S1")
    h_s1 = (s1.get("I2", 0.0) * h_comp(comps, "I2", 313.15, "solid")
            + s1.get("H2O", 0.0) * h_comp(comps, "H2O", 313.15, "liquid")) / 3600.0
    w_vap = f("S4")
    q2 = enthalpy(w_vap, 393.15, "vapor", comps) - h("S4")
    q1 = h("S2") + h("S4") + q2 - h_s1 - h("S11")
    out["Q1"] = {"duty": round(q1, 3)}
    out["Q2"] = {"duty": round(q2, 3)}

    # pumps: hydraulic power over the efficiency
    def pump(sid_in, sid_out, rho):
        m = streams[sid_in]["state"]["design"]["flow"]["value"] / 3600.0
        dp = state(streams[sid_out], "pressure") - state(streams[sid_in], "pressure")
        return m / rho * dp / ETA_PUMP

    out["P3"] = {"duty": round(pump("S2", "S3", RHO_I2_LIQ), 3)}

    # R-101: its heat to the hot-oil loop (Q4) from the feed S7 at 593.15 K to the equilibrium
    # outlet S8 at 623.15 K (core's equilibrium model gives the same, `cheme process reactors`)
    q4 = h("S7") - h("S8")
    out["Q4"] = {"duty": round(q4, 3)}

    # E-101: the feed S6 heated to S7 by the effluent S8, which leaves at S9's temperature
    q5 = h("S7") - h("S6")
    out["Q5"] = {"duty": round(q5, 3)}
    temps["S9"] = solve_t(h("S8") - q5, f("S9"), "vapor", comps)

    # E-102: S9 cooled to S10 on cooling water
    out["Q6"] = {"duty": round(h("S9") - h("S10"), 3)}

    # X-101: the gas cooled to 273.15 K, the iodine desublimed as solid at 273.15 K (Q7, brine of
    # U-101); melted out to S11 at 393.15 K with LP steam (Q8)
    solid = enthalpy(f("S11"), 273.15, "solid", comps)
    q7 = h("S10") - h("S12") - solid
    q8 = h("S11") - solid
    out["Q7"] = {"duty": round(q7, 3)}
    out["Q8"] = {"duty": round(q8, 3)}

    # K-101: two stages at equal pressure ratio, intercooled to 308.15 K on cooling water (in Q9)
    g = f("S12")
    ratio = (state(streams["S13"], "pressure") / state(streams["S12"], "pressure")) ** 0.5
    t1, w1 = compress(g, comps, t_of("S12"), ratio)
    t2, w2 = compress(g, comps, T_INTERCOOL, ratio)
    temps["S13"] = t2
    q_ic = enthalpy(g, t1, "vapor", comps) - enthalpy(g, T_INTERCOOL, "vapor", comps)
    out["P1"] = {"duty": round((w1 + w2) / ETA_DRIVE, 3)}
    out["Q9"] = {"duty": round(q_ic + h("S13") - h("S14"), 3)}

    # E-104: S14 cooled to 238.15 K and partly condensed: the flash gas S16 and the liquid S17
    q10 = h("S14") - h("S16") - h("S17")
    out["Q10"] = {"duty": round(q10, 3)}
    out["P2"] = {"duty": round(pump("S17", "S18", RHO_HI_LIQ), 3)}

    # C-101: the overhead vapour, (R + 1) times the distillate S20, condensed from HI's boiling
    # point at the top to 313.15 K (Q12, cooling water); the vent S19 leaves the condenser; the
    # reboiler (Q11, LP steam) closes the balance with the subcooled feed S18 and the bottoms S21
    d = f("S20")
    v_top = {c: n * (C101_REFLUX + 1.0) for c, n in d.items()}
    q12 = (enthalpy(v_top, C101_TOP, "vapor", comps) - enthalpy(v_top, t_of("S20"), "liquid", comps)
           + enthalpy(f("S19"), C101_TOP, "vapor", comps) - h("S19"))
    q11 = h("S19") + h("S20") + h("S21") + q12 - h("S18")
    out["Q11"] = {"duty": round(q11, 3)}
    out["Q12"] = {"duty": round(q12, 3)}

    # M201: the flash gas S16 and the column vent S19 mixed adiabatically (S22; S23 and S24 the
    # same gas after the purge split)
    t22 = solve_t(h("S16") + h("S19"), f("S22"), "vapor", comps)
    for sid in ("S22", "S23", "S24"):
        temps[sid] = t22

    # V-101: the molten iodine S3, the column bottoms S21, the fresh hydrogen S5 and the recycle
    # gas S23 to the reactor feed S6; R-101's heat (Q4) covers part, MP steam the rest (Q3)
    q_v101 = h("S6") - h("S3") - h("S5") - h("S21") - h("S23")
    q3 = q_v101 - q4
    out["Q3"] = {"duty": round(q3, 3)}

    # U-101: the cold of the traps (Q7) and of the HI condenser (Q10) at a second-law efficiency
    # of 0.5 against cooling water (P4 power, Q13 rejected)
    cop_traps = ETA_CARNOT * T_EVAP_TRAPS / (T_COND_REFRIG - T_EVAP_TRAPS)
    cop_hi = ETA_CARNOT * T_EVAP_HI / (T_COND_REFRIG - T_EVAP_HI)
    p4 = q7 / cop_traps + q10 / cop_hi
    out["P4"] = {"duty": round(p4, 3)}
    out["Q13"] = {"duty": round(q7 + q10 + p4, 3)}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    # the separators' shares that a vapour pressure sets (DESIGN.md D-006, D-007)
    def share(sid_in, sid_gas, comp, y):
        gas = f(sid_gas)
        others = sum(n for c, n in gas.items() if c != comp)
        return y / (1.0 - y) * others / f(sid_in)[comp]

    checks = {
        "X101 gas I2": (share("S10", "S12", "I2", PSUB_I2_273 / state(streams["S12"], "pressure")),
                        f("S12").get("I2", 0.0) / f("S10")["I2"]),
        "V102 gas HI": (share("S15", "S16", "HI", PSAT_HI_238 / state(streams["S16"], "pressure")),
                        f("S16")["HI"] / f("S15")["HI"]),
        "C101 vent HI": (share("S18", "S19", "HI", PSAT_HI_313 / state(streams["S19"], "pressure")),
                         f("S19")["HI"] / f("S18")["HI"]),
    }

    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    for k, (want, have) in checks.items():
        print(f"share {k}: vapour pressure gives {want:.5g}, flowsheet {have:.5g}")
    print(f"K-101 stage outlets {t1:.1f} K and {t2:.1f} K; intercooler {q_ic:.3f} kW")
    print(f"V-101 needs {q_v101:.3f} kW: R-101's hot oil {q4:.3f} kW, MP steam {q3:.3f} kW")
    print(f"COP traps {cop_traps:.2f}, HI condenser {cop_hi:.2f}")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}, "checks": {k: {"vapour_pressure": w, "flowsheet": v}
                                                    for k, (w, v) in checks.items()}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
