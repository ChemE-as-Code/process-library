"""What core cannot calculate in the cyclohexanone plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the hydrogen-to-phenol ratio and the
nitrogen held by the purge), the conversion reactors R101 and R301, the component separators,
the splitter and the three recycles (tears S06, S03, S21), and writes the reactors' duties Q1
(R101's heat left after the evaporator's share Q2) and Q13 (R301) on the elements basis from the
ideal-gas data of process/materials.yaml (core ADR 0059). This script reads the streams
propagate wrote and gives what core has no model for (DESIGN.md L-1, L-2, L-3):

- the outlet temperatures of the adiabatic mixers M101 (S04), M102 (S08) and M201 (S16) and of the
  compressors K101 (S06) and K301 (S07);
- every other duty and power (kW), the energy streams Q2 to Q12, Q14 and P1 to P3, on one
  enthalpy basis: liquids from 298.15 K at a constant heat capacity, vapours from the liquid at
  298.15 K through the heat of vaporization at 298.15 K and the ideal-gas heat capacity of
  process/materials.yaml, hydrogen and nitrogen as ideal gases. The two-phase drum inlets S11 and
  S26 are their gas and liquid outlets at the drum's temperature.

The columns are component splits (`recovery:` in the flowsheet); their condensers condense
(R + 1) times the distillate at the top temperature, with the reflux ratios R ASSUMED below,
and each reboiler closes its column's energy balance. R-101 raises LP steam at 650 kPa(a) for
the evaporator V-101 (Q2) and C-202's reboiler (Q1, written by propagate); the rest of C-202's
reboiler is imported (Q6).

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

# Liquid heat capacities, kJ/(kmol K), constant (ASSUMED): the means over 320-440 K of thermo
# 0.6.1's liquid heat capacity, phenol ROWLINSON_POLING (thermo's VDI table for phenol is not
# per mole), cyclohexanone ZABRANSKY_SPLINE, cyclohexanol ZABRANSKY_SPLINE_C, water HEOS_FIT;
# the high boilers twice cyclohexanone's (ASSUMED, no data). Single facts, DESIGN.md SRC-8.
CP_LIQ = {"PHEN": 204.0, "CHN": 210.0, "CHOL": 283.0, "H2O": 76.5, "CHCH": 420.0}
# Heats of vaporization at 298.15 K to the ideal gas, kJ/kmol: cyclohexanone and cyclohexanol
# the differences of the CRC gas and liquid formation enthalpies in chemicals 1.5.2 (-226.1 +
# 271.2, -286.2 + 348.2 kJ/mol), so that the vapour is the ideal gas of process/materials.yaml;
# water ATcT (-241.822 + 285.825); phenol, a solid at 298 K with no liquid formation enthalpy
# packaged, thermo 0.6.1's DIPPR (Perry 8th ed.) correlation extrapolated to 298.15 K; the high
# boilers Joback's estimate at the boiling point (ASSUMED).
HVAP_298 = {"PHEN": 57570.0, "CHN": 45100.0, "CHOL": 62000.0, "H2O": 44003.0, "CHCH": 47411.0}
LIGHT = ("H2", "N2")

# The phase of each stream as the script counts it; S11 and S26 are split into their drum's
# outlets (the module docstring)
VAPOUR = {"S05", "S06", "S07", "S08", "S09", "S10", "S12", "S14", "S15", "S24", "S25", "S27"}

# design choices (DESIGN.md D-009), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-101 and K-301
ETA_DRIVE = 0.95  # motor and gear
REFLUX = {"C201": 2.0, "C202": 2.0, "C203": 3.0, "C204": 1.0}  # reflux per distillate (mol)
T_TOP = {"C201": 350.0, "C202": 357.0, "C203": 372.0, "C204": 387.0}  # top temperatures, K
P_DIS_KW = 150.0  # distillation pumps and the vacuum systems of C-202 to C-204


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


def h_ig(comp, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def enthalpy(flows, t, vapour, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    for c, n in flows.items():
        if c in LIGHT:
            h = h_ig(comps[c], t)
        elif vapour:
            h = HVAP_298[c] + h_ig(comps[c], t)
        else:
            h = CP_LIQ[c] * (t - T0)
        total += n * h
    return total / 3600.0


def solve_t(target_kw, flows, vapour, comps, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, vapour, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    comps, streams, energy = load()
    temps: dict[str, float] = {}

    def t_of(sid):
        if sid in temps:
            return temps[sid]
        return streams[sid]["state"]["design"]["temperature"]["value"]

    def p_of(sid):
        return streams[sid]["state"]["design"]["pressure"]["value"]

    def f(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None, vapour=None):
        v = (sid in VAPOUR) if vapour is None else vapour
        return enthalpy(f(sid), t_of(sid) if t is None else t, v, comps)

    def mix(out_sid, in_sids):
        """An adiabatic mixer's outlet temperature from its inlets' enthalpy."""
        temps[out_sid] = solve_t(sum(h(s) for s in in_sids), f(out_sid), out_sid in VAPOUR,
                                 comps)
        return temps[out_sid]

    def compress(sid_in, sid_out):
        """Isentropic ideal-gas compression with the inlet's mean heat capacity; power, kW."""
        n_in = f(sid_in)
        t1 = t_of(sid_in)
        n = sum(n_in.values())
        cp = sum(k * (h_ig(comps[c], t1 + 1) - h_ig(comps[c], t1)) for c, k in n_in.items()) / n
        t2s = t1 * (p_of(sid_out) / p_of(sid_in)) ** (R / cp)
        w = (enthalpy(n_in, t2s, True, comps) - enthalpy(n_in, t1, True, comps)) / ETA_COMPRESSOR
        temps[sid_out] = solve_t(enthalpy(n_in, t1, True, comps) + w, n_in, True, comps)
        return w / ETA_DRIVE

    def condenser(col, distillate_sid):
        """(R + 1) x the distillate condensed at the top temperature, kW; the distillate then
        cooled from the top temperature to its stream's temperature."""
        d = f(distillate_sid)
        t_top = T_TOP[col]
        v = {c: k * (REFLUX[col] + 1) for c, k in d.items()}
        latent = enthalpy(v, t_top, True, comps) - enthalpy(v, t_top, False, comps)
        return latent + enthalpy(d, t_top, False, comps) - h(distillate_sid)

    out: dict[str, dict] = {}

    # K-101 and K-301, then the hydrogen mixer M102 and the phenol feed vessel M101
    out["P1"] = {"duty": round(compress("S15", "S06"), 1)}
    out["P2"] = {"duty": round(compress("S27", "S07"), 1)}
    mix("S08", ("S05", "S06", "S07"))
    mix("S04", ("S01", "S02", "S03"))

    # V-101: the liquid evaporated into the hydrogen and superheated to S09 (Q2, R-101's steam)
    q2 = h("S09") - h("S04") - h("S08")
    out["Q2"] = {"duty": round(q2, 1)}

    # E-102: the effluent condensed to the drum D-101 (Q3, cooling water)
    q3 = h("S10") - h("S12") - h("S13")
    out["Q3"] = {"duty": round(q3, 1)}

    # C-201: its feed S16 (M201: the two crudes S13 and S28, adiabatic), condenser Q5,
    # reboiler Q4
    mix("S16", ("S13", "S28"))
    q5 = condenser("C201", "S17")
    q4 = q5 + h("S17") + h("S18") - h("S16")
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}

    # C-202: condenser and product cooler Q7 with the pumps' and vacuum systems' power P3;
    # its reboiler takes R-101's remaining steam Q1 (propagate) and imported LP steam Q6
    q7 = condenser("C202", "S19") + P_DIS_KW
    reb202 = q7 + h("S19") + h("S20") - h("S18") - P_DIS_KW
    out["Q7"] = {"duty": round(q7, 1)}
    out["P3"] = {"duty": P_DIS_KW}

    # C-203 and C-204
    q9 = condenser("C203", "S21")
    q8 = q9 + h("S21") + h("S22") - h("S20")
    q11 = condenser("C204", "S03")
    q10 = q11 + h("S03") + h("S23") - h("S22")
    out.update({"Q8": {"duty": round(q8, 1)}, "Q9": {"duty": round(q9, 1)},
                "Q10": {"duty": round(q10, 1)}, "Q11": {"duty": round(q11, 1)}})

    # E-301: the cyclohexanol cut evaporated and superheated (Q12, HP steam); E-302: the
    # dehydrogenation effluent condensed to D-301 (Q14, cooling water)
    out["Q12"] = {"duty": round(h("S24") - h("S21"), 1)}
    out["Q14"] = {"duty": round(h("S25") - h("S27") - h("S28"), 1)}

    # R-101's steam: Q1 (propagate) goes to C-202's reboiler, the rest of it is imported (Q6)
    q1 = energy["Q1"].get("state", {}).get("design", {}).get("duty", {}).get("value")
    q6 = reb202 - (q1 or 0.0)
    out["Q6"] = {"duty": round(q6, 1)}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-101 Q1 (propagate) {q1} kW + Q2 {q2:.1f} kW; C-202 reboiler {reb202:.1f} kW "
          f"-> imported Q6 {q6:.1f} kW")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    if q6 < 0:
        raise SystemExit("R-101's steam exceeds C-202's reboiler: route the excess (D-009)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
