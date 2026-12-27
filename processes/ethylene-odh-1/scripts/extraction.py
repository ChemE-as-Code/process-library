# check-script: DESIGN.md D-006 (extraction recoveries, decanter split)
"""Acetic acid extraction with ethyl acetate: the split of T301 and V303 (DESIGN.md D-006).

Run with `cheme run scripts/extraction.py` from the process folder (about 20 s; `--quick` takes 5
stages instead of 10). It reads the extraction feed S41 and the lean solvent S54 of
process/flowsheet.yaml and solves a countercurrent cascade of equilibrium stages with the
UNIFAC-LLE activity model of `thermo` 0.6.1 (Magnussen, Rasmussen and Fredenslund's parameters as
the package carries them). It prints the recoveries the flowsheet states, rounded, as ASSUMED:
the fraction of the acid, of the water and of the ethyl acetate (feed and solvent together) that
leaves with the extract, and the split of the solvent decanter V303 at 313 K.

A predictive model, not a fit to tie lines: it puts less ethyl acetate into the water (about 3 wt%)
than handbooks give (7 to 8 wt%, recalled, not read), so the solvent load of the raffinate
stripper T303 is a lower estimate (D-006). The values are recoveries, not stream values, so this
script writes no balance output (library ADR 0027).
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import yaml
from thermo.unifac import LLEUFIP, LLEUFSG, UNIFAC

ROOT = Path(__file__).resolve().parents[1]
IDS = ("H2O", "ACOH", "ETAC")
MW = np.array([18.015, 60.052, 88.106])
# UNIFAC-LLE subgroups: water 17; acetic acid CH3 1, COOH 23; ethyl acetate CH3 1, CH2 2, CH3COO 25
GROUPS = [{17: 1}, {1: 1, 23: 1}, {1: 1, 2: 1, 25: 1}]


def gammas(x, t):
    return np.array(UNIFAC.from_subgroups(T=t, xs=list(x), chemgroups=GROUPS, subgroups=LLEUFSG,
                                          interaction_data=LLEUFIP).gammas())


def split(n, t):
    """(aqueous, organic) kmol/h of the two liquid phases of *n* at *t*, by successive substitution."""
    total = n.sum()
    z = n / total
    xa = np.array([0.97, 0.6 * z[1] + 1e-9, 0.02])
    xo = np.array([0.15, z[1] + 1e-9, 0.80])
    xa, xo = xa / xa.sum(), xo / xo.sum()
    beta = 0.5
    for _ in range(500):
        k = gammas(xa, t) / gammas(xo, t)
        lo, hi = 0.0, 1.0
        if (z * (k - 1)).sum() <= 0 or (z * (k - 1) / k).sum() >= 0:
            raise SystemExit("extraction.py: one liquid phase only")
        for _ in range(60):
            beta = 0.5 * (lo + hi)
            if (z * (k - 1) / (1 + beta * (k - 1))).sum() > 0:
                lo = beta
            else:
                hi = beta
        na = z / (1 + beta * (k - 1))
        no = k * na
        change = abs(na - xa).max() + abs(no - xo).max()
        xa, xo = na / na.sum(), no / no.sum()
        if change < 1e-8:
            break
    return (1 - beta) * total * xa, beta * total * xo


def cascade(feed, solvent, stages, t):
    raff = [feed.copy() for _ in range(stages)]
    extr = [solvent.copy() for _ in range(stages)]
    for _ in range(200):
        last = raff[-1].copy()
        for i in range(stages):
            into = (feed if i == 0 else raff[i - 1]) + (solvent if i == stages - 1 else extr[i + 1])
            raff[i], extr[i] = split(into, t)
        if abs(raff[-1] - last).max() < 1e-4 * feed.max() / 100:
            break
    return raff[-1], extr[0]


def stream(streams, sid):
    st = streams[sid]["state"]["design"]
    x = np.array([st["composition"]["values"].get(c, 0.0) for c in IDS])
    return x * st["flow"]["value"] / (x * MW).sum()


def main():
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text())
    streams = {s["id"]: s for s in fs["streams"]}
    feed, solvent = stream(streams, "S41"), stream(streams, "S54")
    stages = 5 if "--quick" in sys.argv else 10
    raff, extr = cascade(feed, solvent, stages, 308.15)
    print(f"feed {(feed * MW).sum():.0f} kg/h with {100 * feed[1] * MW[1] / (feed * MW).sum():.1f} wt% acid,",
          f"solvent ratio {(solvent * MW).sum() / (feed * MW).sum():.3f} kg/kg, {stages} stages, 308.15 K")
    print("acid recovery from the feed:", round(float(1 - raff[1] / feed[1]), 5))
    print("to the extract (feed and solvent):", {c: round(float(v), 4) for c, v in zip(IDS, extr / (feed + solvent))})
    decant = stream(streams, "S44") + stream(streams, "S49")
    aq, org = split(decant, 313.15)
    print("V303, to the organic phase:", {c: round(float(v), 4) for c, v in zip(IDS, org / decant)})
    print("V303 organic phase, wt%:", {c: round(float(v), 2) for c, v in zip(IDS, 100 * org * MW / (org * MW).sum())})


if __name__ == "__main__":
    main()
