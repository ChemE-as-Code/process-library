# check-script: DESIGN.md D-013 and O-8 (minimum reflux of C-202, C-203, C-204)
"""Minimum reflux and the reflux margin of the columns C-202, C-203 and C-204 (DESIGN.md D-013).

An independent Underwood calculation for the split the flowsheet states (propagate's feed,
distillate and bottoms of each column), written as a script so that the number can be rebuilt.
It is the counter-check of the DWSIM shortcut columns (core ADR 0113): DWSIM's minimum refluxes
(C-202 probe 8.83, C-203 1.128, C-204 1.669) are compared with it. Method: Underwood with a
saturated-liquid feed (q = 1), constant relative volatilities against the heavy key, every
component of the feed distributed as the flowsheet's split puts it; the temperature of the
volatilities is the top's bubble point, the bottoms' bubble point, and the geometric mean of the
two relative volatilities ("end-to-end").

The vapour pressure is the load-bearing choice, so it is reported on BOTH bases, never one:

- "PR": Peng-Robinson Psat from the critical constants of thermo 0.6.1 / chemicals 1.5.2 (the
  equation of state DWSIM runs, kij = 0, so the same pure-component vapour pressures);
- "measured": thermo's own vapour-pressure correlations (Wagner, Antoine, IAPWS; for CHCH the
  Ambrose-Walton estimate, the only one there is, so that component is not measured).

Run: cheme run scripts/column_shortcut.py (needs the `props` extra). It only prints.

It is a declared check script (the `# check-script:` line above, library ADR 0069): the
balance-scripts job of library CI runs it when this entry changes and fails if it no longer
runs; its printed numbers are not compared with D-013 by any job. It writes no balance-output
JSON (library ADR 0027) and the flowsheet cites no value of it, because it gives the flowsheet
nothing: it is a printed cross-check of the design's reflux ratios, not a source of plant
values. Do not add one.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from scipy.optimize import brentq
from thermo import Chemical
from thermo.eos import PR

ROOT = Path(__file__).resolve().parent.parent
CAS = {"PHEN": "108-95-2", "CHN": "108-94-1", "CHOL": "108-93-0", "H2O": "7732-18-5",
       "CHCH": "90-42-6"}
# columns: feed, distillate, bottoms streams; light key, heavy key; top and bottom pressures
# (kPa(a), process/flowsheet.yaml), the design's reflux ratio (scripts/balance.py REFLUX) and
# DWSIM's minimum reflux from the cross-check (process/simulation-run.json; C-202 is the probe
# of D-013, not part of the committed model)
COLUMNS = {
    "C202": dict(feed="S18", top="S19", bot="S20", lk="CHN", hk="CHOL", p_top=10.0, p_bot=20.0,
                 reflux=2.0, dwsim_min=8.83),
    "C203": dict(feed="S20", top="S21", bot="S22", lk="CHOL", hk="PHEN", p_top=10.0, p_bot=20.0,
                 reflux=3.0, dwsim_min=1.128),
    "C204": dict(feed="S22", top="S03", bot="S23", lk="PHEN", hk="CHCH", p_top=10.0, p_bot=15.0,
                 reflux=1.0, dwsim_min=1.669),
}
_cache: dict = {}


def psat(c: str, t: float, basis: str) -> float:
    """Vapour pressure, Pa, of component c at t (K) on basis 'PR' or 'measured'."""
    chem = _cache.setdefault(c, Chemical(CAS[c]))
    if basis == "measured":
        return chem.VaporPressure(t)
    return PR(Tc=chem.Tc, Pc=chem.Pc, omega=chem.omega, T=t, P=1e5).Psat(t)


def bubble_t(x: dict, p_kpa: float, basis: str) -> float:
    """Bubble point (K) of the liquid x (mole fractions) at p_kpa, Raoult's law."""
    return brentq(lambda t: sum(x[c] * psat(c, t, basis) for c in x) / (p_kpa * 1000.0) - 1.0,
                  300.0, 560.0)


def moles(stream: dict, mw: dict) -> dict:
    d = stream["state"]["design"]
    flow, x = d["flow"]["value"], d["composition"]["values"]
    total = flow / sum(x[c] * mw[c] for c in x)
    return {c: total * x[c] for c in x if c in CAS and x[c] > 0}


def alphas(comps, hk: str, t: float, basis: str) -> dict:
    ph = psat(hk, t, basis)
    return {c: psat(c, t, basis) / ph for c in comps}


def underwood(alpha: dict, f: dict, d: dict, lk: str, hk: str) -> float:
    """Minimum reflux ratio L/D for a saturated-liquid feed (q = 1)."""
    ftot, dtot = sum(f.values()), sum(d.values())
    z = {c: f[c] / ftot for c in f}
    lo, hi = alpha[hk] + 1e-9, alpha[lk] - 1e-9
    theta = brentq(lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in z) - 0.0, lo, hi)
    xd = {c: d.get(c, 0.0) / dtot for c in f}
    return sum(alpha[c] * xd[c] / (alpha[c] - theta) for c in f) - 1.0


def main() -> None:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"]}
    for col, s in COLUMNS.items():
        f, d, b = (moles(streams[s[k]], mw) for k in ("feed", "top", "bot"))
        xd = {c: v / sum(d.values()) for c, v in d.items()}
        xb = {c: v / sum(b.values()) for c, v in b.items()}
        print(f"\n{col}: keys {s['lk']} / {s['hk']}, design reflux {s['reflux']}, "
              f"DWSIM minimum {s['dwsim_min']}")
        for basis in ("PR", "measured"):
            t_top, t_bot = bubble_t(xd, s["p_top"], basis), bubble_t(xb, s["p_bot"], basis)
            a_top, a_bot = (alphas(f, s["hk"], t, basis) for t in (t_top, t_bot))
            a_gm = {c: (a_top[c] * a_bot[c]) ** 0.5 for c in f}
            line = {"top": underwood(a_top, f, d, s["lk"], s["hk"]),
                    "bottoms": underwood(a_bot, f, d, s["lk"], s["hk"]),
                    "end-to-end": underwood(a_gm, f, d, s["lk"], s["hk"])}
            print(f"  [{basis}] bubble points {t_top:.1f} K top ({s['p_top']:g} kPa), "
                  f"{t_bot:.1f} K bottoms ({s['p_bot']:g} kPa); alpha {s['lk']}/{s['hk']} "
                  f"{a_top[s['lk']]:.3f} top, {a_bot[s['lk']]:.3f} bottoms, "
                  f"{a_gm[s['lk']]:.3f} geometric mean")
            print("    R_min " + ", ".join(f"{k} {v:.3f}" for k, v in line.items()) +
                  f"; design R / R_min end-to-end {s['reflux'] / line['end-to-end']:.2f}, "
                  f"R_min / design R at the bottoms {line['bottoms'] / s['reflux']:.2f}")

if __name__ == "__main__":
    main()
