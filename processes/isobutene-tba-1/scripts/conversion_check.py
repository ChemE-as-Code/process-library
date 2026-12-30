# check-script: DESIGN.md D-013 (per-pass conversion against equilibrium and US 4,423,271 A)
"""Is R-101's 26.8 % conversion per pass plausible (DESIGN.md D-004, D-013, I-07)?

The design takes the conversion from one example that US 7,235,704 B2 (SRC-1) labels prophetic.
This script compares it with two things that do not rest on that patent:

1. The conversion that US 4,423,271 A's (SRC-2) experiments and flow-sheet examples imply. The
   patent reports an isobutene space-time yield per litre of swollen resin, not a conversion:
   conversion = yield * M(TBA)/M(IB) / (mass of tert-butanol fed per litre of resin and hour).
   Where the feed is given only as a liquid space velocity, its mass takes the liquid density at
   298.15 K (ideal mixing, ASSUMED; the patent states no temperature for the volume, and at
   393 K the density would be lower and the conversion higher, so both are printed).
2. The equilibrium of (CH3)3COH <=> C4H8 + H2O at the reactor's outlet temperature: K from the
   ideal-gas data of process/materials.yaml, liquid fugacities by modified UNIFAC (Dortmund) with
   thermo's vapour pressures as in scripts/balance.py (I-02), C8 formation and Poynting
   corrections left out. Beside it, the activity-based constant Honkela (2005, SRC-6, eq. 4.11)
   fitted to batch experiments at 60 to 90 degC on the same activity model, EXTRAPOLATED to the
   reactor's temperature.

Exits non-zero when the design conversion exceeds the equilibrium by more than an error of
2 kJ/mol in the Gibbs energy of reaction explains (the band is ASSUMED). Supplies the flowsheet
no value (library ADR 0069). Run: cheme run scripts/conversion_check.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from balance import chem, gammas, kmol, load  # noqa: E402

R = 8.314462618
T0 = 298.15
IDS = ["TBA", "H2O", "IB"]
NU = {"TBA": -1.0, "H2O": 1.0, "IB": 1.0}


def ln_k(comps: dict, t: float) -> float:
    """ln K of the dehydration, ideal gas at 1 bar, from materials.yaml (cp as a polynomial / R)."""
    dh = ds = 0.0
    for c, nu in NU.items():
        ig = comps[c]["ideal_gas"]
        cp = ig["cp_R"]
        dh += nu * (ig["dHf_298"] + R * sum(a * (t ** (i + 1) - T0 ** (i + 1)) / (i + 1) for i, a in enumerate(cp)))
        ds += nu * (ig["S_298"] + R * (cp[0] * math.log(t / T0)
                    + sum(a * (t**i - T0**i) / i for i, a in enumerate(cp) if i)))
    return -(dh - t * ds) / (R * t)


def ln_k_honkela(t: float) -> float:
    """ln K of SRC-6 eq. 4.11 (activities, pure-liquid standard states) on ln_k's basis (fugacities, bar)."""
    return 7.6391 - 3111.9 / t + sum(nu * math.log(chem(c).VaporPressure(t) / 1e5) for c, nu in NU.items())


def equilibrium(comps: dict, n_tba: float, n_h2o: float, t: float, shift: float = 0.0) -> float:
    """Equilibrium conversion of the tert-butanol of a liquid feed at t; shift is added to ln K."""
    from scipy.optimize import brentq

    target = ln_k(comps, t) + shift

    def gap(x: float) -> float:
        n = [n_tba * (1 - x), n_h2o + n_tba * x, n_tba * x]
        xs = [v / sum(n) for v in n]
        g = gammas(IDS, xs, t)
        fug = [xi * gi * chem(c).VaporPressure(t) / 1e5 for xi, gi, c in zip(xs, g, IDS)]
        return sum(NU[c] * math.log(f) for c, f in zip(IDS, fug)) - target

    return brentq(gap, 1e-6, 1 - 1e-6)


def rho(w_tba: float, t: float) -> float:
    """Liquid density of tert-butanol/water, kg/l, ideal mixing of the pure liquids."""
    v = sum(w / (chem(c).MW / 1000.0 / chem(c).VolumeLiquid.T_dependent_property(t)) for c, w in (("TBA", w_tba), ("H2O", 1 - w_tba)))
    return 1.0 / v / 1000.0


def main() -> int:
    flowsheet, comps, _ = load()
    s = {x["id"]: x for x in flowsheet["streams"]}
    feed, out = kmol(s["S3"], comps), kmol(s["S4"], comps)
    m_ratio = comps["TBA"]["molar_mass"] / comps["IB"]["molar_mass"]
    m = {c: comps[c]["molar_mass"] for c in IDS}

    def eq_wt(w: float, t: float, shift: float = 0.0) -> float:
        return equilibrium(comps, w / m["TBA"], (1 - w) / m["H2O"], t, shift)

    x_design = 1 - out["TBA"] / feed["TBA"]
    t = s["S4"]["state"]["design"]["temperature"]["value"]
    w_feed = feed["TBA"] * m["TBA"] / (feed["TBA"] * m["TBA"] + feed["H2O"] * m["H2O"])
    x_eq = eq_wt(w_feed, t)
    print(f"design: {100 * x_design:.1f} % per pass at {t:.2f} K, feed {100 * w_feed:.1f} wt% tert-butanol")
    print(f"equilibrium at that feed and temperature: {100 * x_eq:.1f} % (ln K {ln_k(comps, t):.2f}); "
          f"with the Gibbs energy of reaction 2 kJ/mol higher / lower: {100 * eq_wt(w_feed, t, -2000 / R / t):.1f} / "
          f"{100 * eq_wt(w_feed, t, 2000 / R / t):.1f} %; the design is at {100 * x_design / x_eq:.0f} % of equilibrium")
    print(f"equilibrium with Honkela's (2005) constant extrapolated from 60-90 degC: "
          f"{100 * eq_wt(w_feed, t, ln_k_honkela(t) - ln_k(comps, t)):.1f} % (ln K {ln_k_honkela(t):.2f})")

    print("\nUS 4,423,271 A at 120 degC, conversion per pass implied (calculated here):")
    # flow-sheet examples: tert-butanol into the reactor and isobutene made, kg/h
    for name, tba, ib, w in (("Example 1", 623 + 6480 + 497, 470, 0.647), ("Example 2", 4161, 510, 0.80)):
        print(f"  {name}: feed {100 * w:.0f} wt%, {100 * ib * m_ratio / tba:.1f} % (equilibrium {100 * eq_wt(w, 393.15):.1f} %)")
    # Examples 5 to 8, 100 ml resin: fresh feed kg/h, mass ratios of the recycles, wt%, yield kg/(l h)
    for name, fresh, ratios, w, sty in (("Example 5", 0.44, 6.5 + 0.9, 0.70, 2.9), ("Example 6", 1.02, 8.2 + 1.3, 0.70, 6.8),
                                        ("Example 7", 0.48, 12.6 + 0.6, 0.60, 3.2), ("Example 8", 1.0, 16.0 + 0.6, 0.60, 6.5)):
        x = sty * 0.1 * m_ratio / (fresh * (1 + ratios) * w)
        print(f"  {name}: feed {100 * w:.0f} wt%, {100 * x:.1f} % (equilibrium {100 * eq_wt(w, 393.15):.1f} %)")
    # Example 9 (Table 2), 120 l/(l h): wt% in the reactor feed, yield kg/(l h)
    for w, sty in ((0.90, 15.1), (0.80, 12.0), (0.70, 9.8)):
        lo, hi = (sty * m_ratio / (120 * rho(w, tt) * w) for tt in (298.15, 393.15))
        print(f"  Example 9: feed {100 * w:.0f} wt%, {100 * lo:.1f} % ({100 * hi:.1f} % if the volume is at 393 K; "
              f"equilibrium {100 * eq_wt(w, 393.15):.1f} %)")

    if x_design > eq_wt(w_feed, t, 2000 / R / t):
        print("\nFAIL: the design conversion is above the calculated equilibrium and its error band")
        return 1
    if x_design > x_eq:
        print("\nThe design conversion is above the calculated equilibrium, inside its error band: probably optimistic (D-013)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
