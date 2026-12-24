# check-script: DESIGN.md D-006 (reflux above the minimum and stage counts of C-101, C-102, C-103)
"""Minimum reflux and stage counts of the three columns of mdea-1 (DESIGN.md D-006).

Independent of scripts/balance.py: that script takes the reflux ratios as given and only
condenses them. Here the splits propagate wrote into process/flowsheet.yaml are asked what they
need, with thermo's own vapour pressure curves (not the Antoine fits of process/materials.yaml):

- the minimum reflux by Underwood (sharp keys, all components), with the relative volatilities
  at the column's top, in its feed zone and at its bottom, and by the McCabe-Thiele pinch of the
  key pair, whose volatility varies along the column; the largest of the four counts;
- the feed's thermal condition q from its enthalpy after the let-down into the column;
- the minimum stages by Fenske and the stages at the design reflux by Gilliland (Molokanov).

It fails when a design reflux ratio is below 1.2 times the largest minimum. Raoult's law: the
mixtures are amines and amino alcohols of one family, but no measured equilibrium backs it
(DESIGN.md L-2). Methylamine is above its critical temperature (430.8 K) in the lower part of
C-101: its vapour pressure there is a log-linear extrapolation in 1/T.

Fills nothing: it prints. Run from the project folder: cheme run scripts/check_columns.py
"""

from __future__ import annotations

import math
import warnings

warnings.filterwarnings("ignore")

import chemicals  # noqa: E402
from thermo import VaporPressure  # noqa: E402

from balance import (  # noqa: E402
    HV, HV_MMA_TOP, P_TOP_C101, P_TOP_C102, P_TOP_C103, REFLUX, kmol, load, root,
)

MARGIN = 1.2
HV_FEED = {"MMA": HV_MMA_TOP, "MMEA": HV["C102"]["MMEA"], "MDEA": HV["C102"]["MDEA"], "HE": HV["C103"]["HE"]}
COLUMNS = {
    # column: feed, distillate, bottoms, top kPa(a) (the distillate streams are after their pumps),
    # light key, heavy key
    "C101": ("S8", "S9", "S10", P_TOP_C101, "MMA", "MMEA"),
    "C102": ("S10", "S11", "S12", P_TOP_C102, "MMEA", "MDEA"),
    "C103": ("S12", "S13", "S14", P_TOP_C103, "MDEA", "HE"),
}


def curves(comps):
    out = {}
    for cid, c in comps.items():
        cas = c["cas"]
        tc = chemicals.Tc(cas)
        vp = VaporPressure(CASRN=cas, Tb=chemicals.Tb(cas), Tc=tc, Pc=chemicals.Pc(cas),
                           omega=chemicals.omega(cas))

        def p(t, vp=vp, tc=tc):
            hi = 0.985 * tc
            if t <= hi:
                return vp(t) / 1000.0
            a, b = math.log(vp(hi)), math.log(vp(hi - 15.0))
            slope = (a - b) / (1 / hi - 1 / (hi - 15.0))
            return math.exp(a + slope * (1 / t - 1 / hi)) / 1000.0

        out[cid] = p
    return out


def fractions(n):
    s = sum(n.values())
    return {c: v / s for c, v in n.items()}


def bubble(x, p, ps):
    return root(lambda t: sum(v * ps[c](t) for c, v in x.items()) - p, 240.0, 640.0)


def underwood(alpha, z, xd, q, lk, hk):
    lo, hi = alpha[hk] * (1 + 1e-9), alpha[lk] * (1 - 1e-9)
    theta = root(lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in z) - (1 - q), lo, hi)
    return sum(alpha[c] * xd.get(c, 0.0) / (alpha[c] - theta) for c in z) - 1


def binary_pinch(ps, p, xd, zf, q, lk, hk):
    """McCabe-Thiele minimum reflux of the key pair, the volatility varying with temperature."""

    def y(x):
        t = bubble({lk: x, hk: 1 - x}, p, ps)
        return x * ps[lk](t) / p

    if abs(q - 1) < 1e-6:
        xq = zf
    else:
        xq = root(lambda x: y(x) - (q / (q - 1) * x - zf / (q - 1)), 1e-9, zf if q < 1 else 1 - 1e-9)
    worst = 0.0
    for i in range(400):
        x = xq + (xd - xq) * i / 400.0
        yy = y(x)
        if yy > x:
            worst = max(worst, (xd - yy) / (yy - x))
    return worst


def gilliland(r, rmin, nmin):
    if r <= rmin:
        return math.inf
    x = (r - rmin) / (r + 1)
    yy = 1 - math.exp((1 + 54.4 * x) / (11 + 117.2 * x) * (x - 1) / math.sqrt(x))
    return (yy + nmin) / (1 - yy)


def main():
    comps, _, streams, _ = load()
    ps = curves(comps)
    failed = []
    print("| column | alpha LK/HK top, feed zone, bottom | q | Rmin Underwood top, feed, bottom | Rmin pinch "
          "| design R | R / largest Rmin | Nmin Fenske | N Gilliland |")
    print("|---|---|---|---|---|---|---|---|---|")
    for col, (f, d, b, p_top, lk, hk) in COLUMNS.items():
        n = {s: kmol(streams[s], comps) for s in (f, d, b)}
        n = {k: {c: v for c, v in m.items() if v > 1e-6} for k, m in n.items()}  # no solver residue
        cid = list(n[f])
        z, xd, xb = fractions(n[f]), fractions(n[d]), fractions(n[b])
        value = lambda s, k: streams[s]["state"]["design"][k]["value"]  # noqa: E731, B023
        top = p_top
        bottom = value(b, "pressure")
        mid = 0.5 * (top + bottom)
        t = {"top": bubble(xd, top, ps), "feed": bubble(z, mid, ps), "bottom": bubble(xb, bottom, ps)}
        alpha = {k: {c: ps[c](tt) / ps[hk](tt) for c in cid} for k, tt in t.items()}
        # q = 1 - (feed enthalpy over its bubble point) / (heat to vaporise the whole feed): the
        # latent heats of its components alone, without the sensible heat up to its dew point,
        # so q comes out slightly low, on the safe side
        cp = sum(z[c] * comps[c]["liquid_heat_capacity"] for c in cid)
        hv = sum(z[c] * HV_FEED[c] for c in cid)
        q = 1 - cp * (value(f, "temperature") - t["feed"]) / hv
        ru = [underwood(alpha[k], z, xd, q, lk, hk) for k in ("top", "feed", "bottom")]
        zk = z[lk] / (z[lk] + z[hk])
        xk = xd[lk] / (xd[lk] + xd[hk])
        rp = binary_pinch(ps, mid, xk, zk, q, lk, hk)
        rmin = max(*ru, rp)
        r = REFLUX[col]
        mean = math.sqrt(alpha["top"][lk] * alpha["bottom"][lk])
        nmin = math.log(n[d][lk] / n[d][hk] * n[b][hk] / n[b][lk]) / math.log(mean)
        stages = gilliland(r, rmin, nmin)
        ratio = r / rmin
        ok = ratio >= MARGIN
        if not ok:
            failed.append(col)
        print(f"| {col} ({t['top']:.0f} / {t['feed']:.0f} / {t['bottom']:.0f} K) "
              f"| {alpha['top'][lk]:.0f}, {alpha['feed'][lk]:.0f}, {alpha['bottom'][lk]:.0f} | {q:.2f} "
              f"| {ru[0]:.3f}, {ru[1]:.3f}, {ru[2]:.3f} | {rp:.3f} | {r} | {ratio:.2f} | {nmin:.1f} "
              f"| {stages:.1f} |")
    if failed:
        raise SystemExit(f"design reflux below {MARGIN} times the minimum: {', '.join(failed)}")
    print(f"\nEvery design reflux is at least {MARGIN} times the largest minimum.")


if __name__ == "__main__":
    main()
