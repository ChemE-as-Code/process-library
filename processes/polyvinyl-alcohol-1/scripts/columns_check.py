# check-script: DESIGN.md D-008 (column splits, stages and minimum reflux)
"""Stage-by-stage check of the paste stripper C-101 and the columns C-201, C-301 and C-302.

Run it with `cheme run scripts/columns_check.py`. scripts/balance.py assumes the splits and the
reflux ratios; this script takes its streams and shows that a column with constant molar overflow,
equilibrium stages at 101.325 kPa and the same NRTL model (bubble-point method) can make each
split, and at which reflux it stops doing so. It writes no flowsheet value. Polymer and salt are
left out of the phase equilibrium. C-301 is repeated with UNIFAC activity coefficients, since the
NRTL fit of methyl acetate/water is a least-squares compromise.
"""

from __future__ import annotations

import balance as b
import numpy as np

N = len(b.VOL)
MA, ME, W, VA, AC = range(N)
MW = np.array([b.MW[b.IX[c]] for c in b.VOL])
GROUPS = [{1: 1, 21: 1}, {15: 1}, {16: 1}, {5: 1, 21: 1}, {1: 1, 20: 1}]  # original UNIFAC


WEIGHT = 0.7  # damping of the bubble-point iteration, on the logarithm of the composition


def k_nrtl(x, t):
    return b.kvalues(x, t)


def k_unifac(x, t):
    from thermo.unifac import UNIFAC

    out = np.empty_like(x)
    for j, (xj, tj) in enumerate(zip(x, t)):
        g = UNIFAC.from_subgroups(T=float(tj), xs=[float(v) for v in xj], chemgroups=GROUPS, version=0).gammas()
        out[j] = [g[c] * b.psat(b.VOL[c], tj) / b.P for c in range(N)]
    return out


def column(n, feeds, dist, reflux, kfun=k_nrtl, start=None, iters=200):
    """Liquid compositions (stage 0 the total condenser, n-1 the reboiler) and temperatures.

    feeds: [(stage, component flows of a boiling liquid, kmol/h)]; dist: distillate, kmol/h.
    """
    f = np.zeros((n, N))
    for k, v in feeds:
        f[k] += v
    vap = np.full(n, (reflux + 1) * dist)
    vap[0] = 0.0
    liq = reflux * dist + np.cumsum(f.sum(axis=1))
    liq[-1] = f.sum() - dist
    x, t, ok = bubble_point(n, f, liq, vap, dist, kfun, start, iters)
    # a sharp front (C-302) creeps along the stages long after the ends are settled: accept a
    # profile whose ends close every component to 0.02 % of the feed
    ends = dist * x[0] + (f.sum() - dist) * x[-1] - f.sum(axis=0)
    return x, t, ok or bool(np.max(abs(ends)) < 2e-4 * f.sum())


def bubble_point(n, f, liq, vap, dist, kfun, start, iters):
    x = start[0].copy() if start else np.tile(f.sum(axis=0) / f.sum(), (n, 1))
    t = start[1].copy() if start else np.full(n, 338.0)
    x = np.clip(x, 1e-12, 1)
    for it in range(iters):
        x_n = x / x.sum(axis=1, keepdims=True)
        for _ in range(12):
            dt = np.log(np.sum(x_n * kfun(x_n, t), axis=1)) / 0.037
            t = np.clip(t - np.clip(dt, -8, 8), 290.0, 390.0)
            if np.max(abs(dt)) < 1e-6:
                break
        k = kfun(x_n, t)
        new = np.empty_like(x)
        for c in range(N):
            main = liq + vap * k[:, c]
            main[0] += dist
            a = np.diag(main) - np.diag(liq[:-1], -1) - np.diag(vap[1:] * k[1:, c], 1)
            new[:, c] = np.linalg.solve(a, f[:, c])
        new = np.clip(new, 1e-14, None)
        new /= new.sum(axis=1, keepdims=True)
        step = np.max(abs(new - x))
        x = np.exp((1 - WEIGHT) * np.log(np.clip(x, 1e-14, None)) + WEIGHT * np.log(new))
        if step < 1e-7:
            return x / x.sum(axis=1, keepdims=True), t, True
    return x / x.sum(axis=1, keepdims=True), t, step < 1e-4


def wt(x):
    return x * MW / np.sum(x * MW)


def lowest_reflux(make, ok, lo, hi, steps=9):
    """Bisection for the lowest reflux at which `ok` holds with the stages of `make`."""
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        x, t, conv = make(mid)
        lo, hi = (lo, mid) if conv and ok(x) else (mid, hi)
    return hi


def main() -> None:
    s, _, _ = b.solve()
    v = {k: b.volx(n) for k, n in s.items()}

    # model against the cited azeotropes
    for (i, j), (w, t, _) in b.AZEOTROPES.items():
        p, q = b.VOL.index(i), b.VOL.index(j)
        xs = np.linspace(0.02, 0.98, 97)
        d = []
        for xi in xs:
            x = np.zeros(N)
            x[p], x[q] = xi, 1 - xi
            tb, y = b.bubble(x)
            d.append((y[p] - xi, tb))
        k = next(k for k in range(len(xs) - 1) if d[k][0] > 0 >= d[k + 1][0])
        xi = xs[k] + (xs[k + 1] - xs[k]) * d[k][0] / (d[k][0] - d[k + 1][0])
        m = xi * MW[p] / (xi * MW[p] + (1 - xi) * MW[q])
        print(f"azeotrope {i}/{j}: model {100 * m:.1f} wt% {i} at {d[k][1]:.2f} K, cited {100 * w:.1f} wt% at {t:.2f} K")

    # C-101: no condenser, no reboiler; the vapour S06 enters at the bottom, the paste at the top.
    # The vapour flow is S06 as the balance has it, not the larger molar flow of the overhead S08.
    f, vap = v["S05"], v["S06"].sum()
    target = s["S11"][0]
    for n in range(4, 41):
        k_v, k_l = np.full(n, vap), np.full(n, f.sum())
        fe = np.zeros((n, N))
        fe[0] = f
        fe[-1] += v["S06"]
        x, t, ok = bubble_point(n, fe, k_l, k_v, 0.0, k_nrtl, None, 400)
        left = x[-1, VA] * f.sum()
        if ok and left <= target:
            break
    else:
        raise SystemExit(f"C-101: no converged stage count up to {n} reaches the residual monomer target of "
                         f"{target * b.MW[0]:.1f} kg/h with {vap:.0f} kmol/h of vapour (S06)")
    print(f"C-101: {n} equilibrium stages leave {left * b.MW[0]:.1f} kg/h of vinyl acetate in the paste "
          f"(design {target * b.MW[0]:.1f}); vapour S06 {vap:.0f} kmol/h")
    xf = f / f.sum()
    _, yf = b.bubble(xf)
    vmin = (f[VA] - target) / yf[VA]
    print(f"C-101: least vapour (equilibrium with the paste feed) {vmin:.0f} kmol/h, design/least {vap / vmin:.3f}")

    # C-201: methyl acetate/methanol to near the azeotrope
    d201 = v["S28"].sum()

    def c201(r, n=36, feed=14):
        return column(n, [(feed, v["S27"])], d201, r)

    def good201(x):
        return x[-1, MA] * MW[MA] / np.sum(x[-1] * MW) <= b.B201_MEOAC

    report("C-201", c201, good201, b.R201, (0.2, 3.0), [(n, int(n * 0.4)) for n in range(16, 44, 2)])

    # C-301: water to the second stage below the condenser, extractive section, feed below
    d301 = v["S34"].sum()

    def make301(kfun):
        def c301(r, n=30, feed=18):
            return column(n, [(4, v["S33"]), (feed, v["S28"])], d301, r, kfun)
        return c301

    def good301(x):
        return (wt(x[0])[ME] <= b.D301_MEOH
                and x[-1, MA] * v["S35"].sum() <= b.C301_LOSS * v["S28"][MA])

    nrtl301 = make301(k_nrtl)
    report("C-301", nrtl301, good301, b.R301, (0.1, b.R301), [(n, int(n * 0.6)) for n in range(12, 34, 2)], 1.0)
    # extractive distillation has a highest reflux too: the reflux dilutes the water
    lo, hi = b.R301, 3.0
    for _ in range(8):
        mid = 0.5 * (lo + hi)
        x, t, conv = nrtl301(mid)
        lo, hi = (mid, hi) if conv and good301(x) else (lo, mid)
    print(f"C-301: highest reflux that still holds the methanol specification {lo:.2f}")
    x, t, ok = nrtl301(b.R301)
    ext = np.array([wt(row)[W] for row in x[4:18]])
    print(f"C-301: water in the liquid of the extractive section {100 * ext.min():.0f} to {100 * ext.max():.0f} wt%; "
          f"distillate {', '.join(f'{c} {100 * a:.2f}' for c, a in zip(b.VOL, wt(x[0])))} wt%")
    xu, tu, oku = make301(k_unifac)(b.R301, 24, 14)
    print(f"C-301 with UNIFAC (24 stages, converged {oku}): distillate "
          f"{', '.join(f'{c} {100 * a:.2f}' for c, a in zip(b.VOL, wt(xu[0])))} wt%, methyl acetate in the bottoms "
          f"{100 * xu[-1, MA] * v['S35'].sum() / v['S28'][MA]:.3f} % of the feed's")

    # C-302: methanol from water
    d302 = v["S36"].sum()

    def c302(r, n=36, feed=24):
        return column(n, [(feed, v["S35"]), (feed, v["S31"])], d302, r)

    def good302(x):
        return wt(x[0])[W] <= b.D302_H2O and x[-1, ME] * v["S37"].sum() <= b.C302_LOSS * v["S35"][ME]

    report("C-302", c302, good302, b.R302, (0.2, 3.0), [(n, int(n * 0.67)) for n in range(16, 38, 2)])


def report(name, make, ok, design, span, grid, margin=1.1):
    rmin = lowest_reflux(make, ok, *span)
    stages = None
    for n, feed in grid:
        x, t, conv = make(design, n, feed)
        if conv and ok(x):
            stages = n, feed, t
            break
    if stages is None:
        raise SystemExit(f"{name}: the split is not reached at the design reflux {design}")
    n, feed, t = stages
    print(f"{name}: lowest reflux at many stages {rmin:.2f}, design {design} = {design / rmin:.2f} x; "
          f"{n} stages (condenser and reboiler included, feed on {feed}) reach the split at the design "
          f"reflux; top {t[0]:.1f} K, bottom {t[-1]:.1f} K")
    if design < margin * rmin:
        raise SystemExit(f"{name}: design reflux too close to the lowest")


if __name__ == "__main__":
    main()
