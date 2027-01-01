# check-script: DESIGN.md D-004 (reaction equilibrium, resin) and D-005 (column split)
"""Can the reactors and the column do what the flowsheet says? (DESIGN.md D-004, D-005)

Reads the propagated streams of process/flowsheet.yaml and prints

- the isobutene conversion at equilibrium at the two reactor temperatures, from R-101's own feed,
  against the conversion of the flowsheet, with the equilibrium constant of Murat et al. (2003,
  their equations 10 and 11) and modified UNIFAC (Dortmund) activities; and the resin the two
  conversions need by the rate law of the same paper (equations 8 and 9) in plug flow at constant
  temperature, without diffusion limits or ageing;
- the methanol/MTBE azeotrope at 101.325, 700 and 2000 kPa(a);
- the split of C-101 by a stage calculation: equilibrium stages with constant molar overflow, total
  condenser, the flowsheet's feed and distillate rate, bubble-point method; at several reflux
  ratios and stage numbers.

It supplies the flowsheet no value and exits with an error when a reactor is above equilibrium or
the column leaves more methanol or isobutene in the product than the flowsheet does. Water and the
by-products of the reactors take no part in the equilibrium; water is left out of the column.

Run: cheme run scripts/limits_check.py (a few seconds).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from balance import C101_BOT_KPA, C101_REFLUX, C101_TOP_KPA, chem, kmol, load  # noqa: E402

IDS = ["IB", "MEOH", "MTBE", "TBA", "DIB"]
T0 = 298.15
# Murat et al. (2003), IIUM Eng. J. 4(2), equations 8 to 11 (after Rehfinger and Hoffmann 1990)
K_A = (-1.49277e3, -77.4002, 0.507563, -9.12739e-4, 1.10649e-6, -6.27996e-10)
ACID = 4.9  # equiv H+ per kg of resin
STAGES, FEED_STAGE = 30, 12  # ASSUMED (D-005): condenser 0, reboiler 29


def k_eq(t: float) -> float:
    a = K_A
    return 284.0 * math.exp(a[0] * (1 / t - 1 / T0) + a[1] * math.log(t / T0)
                            + sum(a[i + 1] * (t**i - T0**i) for i in range(1, 5)))


def k_rate(t: float) -> float:
    return 3.67e12 * math.exp(-11110.0 / t)  # mol/(s equiv)


class Liquid:
    """Activity coefficients and vapour pressures of the five components."""

    def __init__(self) -> None:
        from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

        self.ge = UNIFAC.from_subgroups(T=350.0, xs=[0.2] * 5, version=1, interaction_data=DOUFIP2016,
                                        subgroups=DOUFSG, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in IDS])

    def gamma(self, t: float, x) -> np.ndarray:
        return np.array(self.ge.to_T_xs(t, [float(v) for v in x]).gammas())

    def pressures(self, t: float, x) -> np.ndarray:
        return x * self.gamma(t, x) * np.array([chem(c).VaporPressure(t) for c in IDS]) / 1000.0

    def bubble(self, x, p_kpa: float, guess: float) -> tuple[float, np.ndarray]:
        from scipy.optimize import brentq

        t = brentq(lambda t: float(self.pressures(t, x).sum()) - p_kpa, guess - 90, min(guess + 90, 480), xtol=1e-3)
        return t, self.pressures(t, x) / p_kpa


def vector(n: dict[str, float]) -> np.ndarray:
    return np.array([n.get(c, 0.0) for c in IDS])


def equilibrium_conversion(liq: Liquid, feed: np.ndarray, t: float) -> float:
    """Isobutene conversion to MTBE at equilibrium from *feed*, all activities in the liquid."""
    from scipy.optimize import brentq

    def gap(conv: float) -> float:
        n = feed + conv * feed[0] * np.array([-1, -1, 1, 0, 0])
        x = n / n.sum()
        a = x * liq.gamma(t, x)
        return math.log(a[2] / (a[0] * a[1])) - math.log(k_eq(t))

    return brentq(gap, 0.1, 0.9999)


def resin(liq: Liquid, feed: np.ndarray, t: float, start: float, end: float, steps: int = 200) -> float:
    """Resin (kg) from conversion *start* to *end*, kmol/h feed, isothermal plug flow."""
    ends = np.linspace(start, end, steps + 1)
    total = 0.0
    for conv, width in zip((ends[1:] + ends[:-1]) / 2, np.diff(ends)):
        n = feed + conv * feed[0] * np.array([-1, -1, 1, 0, 0])
        x = n / n.sum()
        a = x * liq.gamma(t, x)
        rate = ACID * k_rate(t) * (a[0] / a[1] - a[2] / (k_eq(t) * a[1] ** 2))  # mol/(s kg)
        total += feed[0] * width / 3.6 / rate
    return total


def azeotrope(liq: Liquid, p_kpa: float) -> tuple[float, float]:
    """Methanol mole fraction and temperature of the methanol/MTBE azeotrope."""
    from scipy.optimize import brentq

    def gap(z: float) -> float:
        return liq.bubble(np.array([0, z, 1 - z, 0, 0]), p_kpa, 380.0)[1][1] - z

    z = brentq(gap, 0.02, 0.98)
    return z, liq.bubble(np.array([0, z, 1 - z, 0, 0]), p_kpa, 380.0)[0]


def column(liq: Liquid, feed: np.ndarray, distillate: float, reflux: float, stages: int, feed_stage: int):
    """Liquid mole fractions and temperatures per stage (0 the total condenser, last the reboiler).
    Constant molar overflow, feed a boiling liquid, bubble-point method with damping."""
    bottoms = feed.sum() - distillate
    p = np.linspace(C101_TOP_KPA, C101_BOT_KPA, stages)
    flow_l = np.array([reflux * distillate + (feed.sum() if j >= feed_stage else 0.0) for j in range(stages)])
    flow_l[-1] = bottoms
    vapour = (reflux + 1.0) * distillate
    x = np.tile((feed / feed.sum()).clip(1e-9), (stages, 1))
    t = np.linspace(365.0, 404.0, stages)
    change = 1.0
    for _ in range(300):
        k = np.empty_like(x)
        for j in range(stages):
            xj = x[j] / x[j].sum()
            t[j], y = liq.bubble(xj, p[j], t[j])
            k[j] = y / xj
        new = np.empty_like(x)
        for c in range(len(IDS)):
            a = np.zeros((stages, stages))
            b = np.zeros(stages)
            for j in range(stages):
                a[j, j] = -(flow_l[j] + (distillate if j == 0 else vapour * k[j, c]))
                if j > 0:
                    a[j, j - 1] = flow_l[j - 1]
                if j < stages - 1:
                    a[j, j + 1] = vapour * k[j + 1, c]
            b[feed_stage] = -feed[c]
            new[:, c] = np.linalg.solve(a, b)
        new = new.clip(1e-14)
        new /= new.sum(axis=1, keepdims=True)
        change = float(abs(new - x).max())
        x = 0.5 * new + 0.5 * x
        if change < 1e-8:
            return x, t
    raise SystemExit(f"C-101: the stage calculation did not converge (last change {change:.1e})")


def main() -> None:
    fs, comps = load()
    n = {s["id"]: kmol(s, comps) for s in fs["streams"] if s.get("kind") != "energy"}
    steps = {s["id"]: s for s in fs["steps"]}
    liq = Liquid()
    failed = []

    feed = vector(n["S3"])
    done = 0.0
    for rid, sid in (("R101", "S4"), ("R102", "S6")):
        t = next(s for s in fs["streams"] if s["id"] == sid)["state"]["design"]["temperature"]["value"]
        conv = 1.0 - n[sid]["IB"] / n["S3"]["IB"]
        x_eq = equilibrium_conversion(liq, feed, t)
        mass = resin(liq, feed, t, done, conv) if conv < x_eq else float("nan")
        print(f"{rid} at {t:.2f} K: K {k_eq(t):.1f}; isobutene converted so far {conv:.4f} against {x_eq:.4f} at "
              f"equilibrium ({conv / x_eq:.3f} of it); resin by the intrinsic rate law {mass:.0f} kg")
        if conv >= x_eq:
            failed.append(f"{rid} above equilibrium")
        done = conv

    for p in (101.325, 700.0, 2000.0):
        z, t = azeotrope(liq, p)
        print(f"methanol/MTBE azeotrope at {p:.0f} kPa(a): {z:.3f} mol, "
              f"{z * 32.042 / (z * 32.042 + (1 - z) * 88.148):.3f} kg methanol per kg, {t:.1f} K")

    f7, top, bot = vector(n["S7"]), vector(n["S8"]), vector(n["S11"])
    share = steps["C101"]["recovery"]["outlets"]["top"]
    print(f"C-101: feed {f7.sum():.1f}, distillate {top.sum():.1f} kmol/h; flowsheet product "
          f"{bot[1] * 32.042 / sum(b * comps[c]['molar_mass'] for b, c in zip(bot, IDS)) * 1e6:.0f} ppm(wt) methanol")
    for reflux, stages, fst in ((1.0, STAGES, FEED_STAGE), (1.5, STAGES, FEED_STAGE), (C101_REFLUX, STAGES, FEED_STAGE),
                                (3.0, STAGES, FEED_STAGE), (C101_REFLUX, 20, 8)):
        x, t = column(liq, f7, top.sum(), reflux, stages, fst)
        b = x[-1] * (f7.sum() - top.sum())
        kg = sum(v * comps[c]["molar_mass"] for v, c in zip(b, IDS))
        rec = 1.0 - b / f7
        print(f"  reflux {reflux:.1f}, {stages} stages, feed on {fst}: product {b[1] * 32.042 / kg * 1e6:.0f} ppm(wt) "
              f"methanol, {b[0] * 56.106 / kg * 1e6:.1f} ppm(wt) isobutene; overhead shares "
              + ", ".join(f"{c} {r:.5f}" for c, r in zip(IDS, rec)) + f"; top {t[0]:.1f} K, bottom {t[-1]:.1f} K")
        if (reflux, stages) == (C101_REFLUX, STAGES):
            for i, c in ((0, "isobutene"), (1, "methanol")):
                if rec[i] < share[IDS[i]] - 1e-5:
                    failed.append(f"C-101 leaves more {c} in the product than the flowsheet")
    if failed:
        raise SystemExit("; ".join(failed))


if __name__ == "__main__":
    main()
