"""The gas fractions of the flash drums D101 and D301 (DESIGN.md D-005, D-007).

The drums are component separators in process/flowsheet.yaml (`recovery:`). Their fractions to
the gas come from an ideal (Raoult) isothermal flash of the inlet that `cheme process propagate`
wrote (S11 into D101, S26 into D301) at the drum's stated temperature and pressure:

- hydrogen and nitrogen are taken as insoluble: all to the gas (ASSUMED; their solubility in the
  organic liquid is not modelled);
- the condensables' K = Psat(T) / P, with Psat from thermo 0.6.1 / chemicals 1.5.2 (Wagner and
  IAPWS vapour-pressure equations as packaged; DESIGN.md SRC-8); the high boilers (CHCH) stay
  in the liquid (ASSUMED);
- water is taken as dissolved in the organic phase (one liquid, ideal), ASSUMED.

The fractions depend on the inlet composition, which depends on them through the recycles, so
the flowsheet takes them as ASSUMED values (DESIGN.md L-4): rerun this script after a change of
the flowsheet and copy what it prints into the drums' `recovery:` when they drift.

Run: cheme run scripts/flash_splits.py (prints; writes nothing).
"""

from __future__ import annotations

from pathlib import Path

import yaml
from thermo import Chemical

ROOT = Path(__file__).resolve().parent.parent
NONCONDENSABLE = ("H2", "N2")
NONVOLATILE = ("CHCH",)
NAMES = {"PHEN": "phenol", "H2O": "water", "CHN": "cyclohexanone", "CHOL": "cyclohexanol"}
DRUMS = {"D101": "S11", "D301": "S26"}


def kmol(stream, mw):
    st = stream["state"]["design"]
    flow, comp = st["flow"]["value"], st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * mw[c] for c in x)
        return {c: total * x[c] for c in x}
    return {c: flow * x[c] / mw[c] for c in x}


def flash(n, t, p_kpa):
    """Gas fraction of each component for an ideal flash with insoluble light gases."""
    k = {c: Chemical(NAMES[c]).VaporPressure(t) / (p_kpa * 1000.0) for c in NAMES if c in n}
    v = sum(n.get(c, 0.0) for c in NONCONDENSABLE)
    for _ in range(200):  # successive substitution on the vapour flow
        liquid = sum(n.values()) - v
        vap = {c: n[c] * k[c] * v / (liquid + k[c] * v) for c in k}
        v_new = sum(n.get(c, 0.0) for c in NONCONDENSABLE) + sum(vap.values())
        if abs(v_new - v) < 1e-12:
            break
        v = v_new
    frac = {c: 1.0 for c in NONCONDENSABLE}
    frac.update({c: 0.0 for c in NONVOLATILE})
    frac.update({c: vap[c] / n[c] if n[c] > 0 else k[c] * v / (liquid + k[c] * v) for c in k})
    return frac, k


def main() -> None:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"]}
    for drum, sid in DRUMS.items():
        st = streams[sid]["state"]["design"]
        t, p = st["temperature"]["value"], st["pressure"]["value"]
        frac, k = flash(kmol(streams[sid], mw), t, p)
        print(f"{drum} ({sid} at {t} K, {p} kPa(a)): K " +
              ", ".join(f"{c} {v:.5f}" for c, v in k.items()))
        print(f"  gas: {{" + ", ".join(f"{c}: {v:.5f}" if v not in (0.0, 1.0) else f"{c}: {v:.1f}"
                                     for c, v in frac.items()) + "}")


if __name__ == "__main__":
    main()
