# check-script: DESIGN.md D-009 (reflux above minimum and theoretical stages of C-101, C-201, C-202, C-203)
"""Is the reflux behind every column duty above the minimum, and how many stages does it need?

The reflux (or overhead vapour) is worked back from the condenser duties of process/flowsheet.yaml,
not taken from scripts/balance.py's factor. Each column is a pseudo-binary with constant molar
overflow at one pressure, stepped stage by stage (McCabe-Thiele):

- C-101: n-butenes and butanes / 2-butanol, Peng-Robinson (kij 0) at 800 kPa(a), two-phase feed;
- C-201: water / organics, modified UNIFAC (Dortmund) at 400 kPa(a); the reflux is the ketone-rich
  layer of the decanter; the feed's own organics below the feed, butanone above it;
- C-202: butanone (with water) / 2-butanol (with ether and ketones) at 125 kPa(a);
- C-203: 2-butanol / di-sec-butyl ether (with the C8 ketones) at 510 kPa(a).

The minimum is the largest of (xD - y*)/(y* - x) between the feed's liquid and the distillate, so
that a tangent pinch counts. The butanone / water and 2-butanol / ether azeotropes the sequence
rests on are printed too. Exit 1 when a reflux is not above its minimum or a column does not reach
its split in 150 stages.

Run: cheme run scripts/check_columns.py
"""

from __future__ import annotations

import math
import sys

import balance as b
import numpy as np

MAX_STAGES = 150


def curve(points: list[tuple[float, float]]):
    """y*(x) and x*(y) by linear interpolation of equilibrium points sorted in x."""
    pts = sorted(points)
    x, y = np.array([p[0] for p in pts]), np.array([p[1] for p in pts])
    ym = np.maximum.accumulate(y)
    return (lambda v: float(np.interp(v, x, y))), (lambda v: float(np.interp(v, ym, x)))


def grid(lo: float, hi: float, n: int = 80) -> list[float]:
    """Points dense near 0 and 1, where the products are."""
    a, c = math.log(lo / (1 - lo)), math.log(hi / (1 - hi))
    return [1 / (1 + math.exp(-(a + (c - a) * i / n))) for i in range(n + 1)]


def rmin(ystar, x_from: float, x_d: float) -> float:
    xs = [x_from + (x_d - x_from) * i / 2000 for i in range(2000)]
    return max((x_d - ystar(x)) / (ystar(x) - x) if ystar(x) > x else math.inf for x in xs)


def steps(xstar, x_d: float, x_b: float, z: float, q: float, r: float) -> tuple[int, int]:
    """Theoretical stages from the top to the bottoms composition, and the feed stage."""
    # crossing of the rectifying line y = (r x + xD)/(r + 1) with the q-line
    x_i = z if abs(q - 1) < 1e-9 else (z / (q - 1) + x_d / (r + 1)) / (q / (q - 1) - r / (r + 1))
    y_i = (r * x_i + x_d) / (r + 1)
    y, feed = x_d, 0
    for n in range(1, MAX_STAGES + 1):
        x = xstar(y)
        if x <= x_b:
            return n, feed or n
        if x <= x_i and not feed:
            feed = n
        y = (r * x + x_d) / (r + 1) if x > x_i else x_b + (y_i - x_b) * (x - x_b) / (x_i - x_b)
    return MAX_STAGES + 1, feed


def report(name: str, r: float, r_min: float, n: int, feed: int, extra: str = "") -> bool:
    ok = r > r_min and n <= MAX_STAGES
    print(f"{name}: reflux {r:.3f}, minimum {r_min:.3f}, ratio {r / r_min:.2f}; {n} theoretical stages, feed on {feed}{extra} -> {'ok' if ok else 'FAILS'}")
    return ok


def main() -> int:
    fs = b.load()
    n, temp, pres, _ = b.read_streams(fs)
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s.get("kind") == "energy"}
    ok = []

    # C-101
    c4 = ("BUT", "C4A")
    pts = [(0.0, 0.0), (1.0, 1.0)]
    for i in range(45):
        t = 337.0 + (443.0 - 337.0) * i / 44
        vap, liq = b.pr_flash({"BUT": 0.5, "SBA": 0.5}, t, pres["S16"])
        if vap and liq:
            pts.append((b.share(liq, c4), b.share(vap, c4)))
    ystar, xstar = curve(pts)
    feed = {c: v for c, v in n["S15"].items() if c != "H2O"}
    vap, liq = b.pr_flash(feed, temp["S15"], pres["S15"])
    q = sum(liq.values()) / sum(feed.values())
    top = {c: v for c, v in n["S16"].items() if c != "H2O"}
    x_d, x_b = b.share(top, c4), 1e-4  # no C4 is booked in the crude alcohol; 0.01 mol% taken here
    gas = n["S16"]
    t_bub = b.pr_bubble_or_dew(gas, pres["S16"], False, 290.0, temp["S16"])
    latent = b.h_pr(gas, temp["S16"], pres["S16"]) - b.h_pr(gas, t_bub, pres["S16"], flash=True)
    r = duty["Q5"] / latent
    k, f = steps(xstar, x_d, x_b, b.share(feed, c4), q, r)
    ok.append(report("C-101", r, max(rmin(ystar, b.share(liq, c4), x_d), 1e-6), k, f, f", feed {100 * (1 - q):.0f} % vapour"))

    # C-201
    c = b.dewatering(n["S39"], n["S41"])
    unit = {"MEK": 1 - c["y_w"], "H2O": c["y_w"]}
    v204 = 1.5 * c["aq"] * c["x_aq"] / 0.65
    strip = {"MEK": 0.65 * v204, "H2O": 0.35 * v204}
    per = b.h_vap(unit, c["t_top"]) - b.h_liq(unit, b.DECANTER_K)
    v = (duty["Q18"] - b.h_vap(strip, c["t_top"]) + b.h_liq(strip, b.DECANTER_K)) / per
    x_r, x_aq = 1 - c["x_org"], 1 - c["x_aq"]
    organics = {k: w for k, w in n["S39"].items() if k not in ("H2O", "BUT", "H2") and w > 1e-9}
    up = curve([(0.0, 0.0)] + [(x, b.y_water(x)) for x in grid(5e-4, 0.40)])[1]
    down = curve([(0.0, 0.0)] + [(x, b.y_water(x, organics)) for x in grid(5e-4, 0.10)])[1]
    bot, x_b = sum(n["S41"].values()), n["S41"]["H2O"] / sum(n["S41"].values())
    y = ((v - c["aq"]) * x_r + c["aq"] * x_aq) / v
    stages, feed_stage = MAX_STAGES + 1, 0
    for i in range(1, MAX_STAGES + 1):
        x = down(y) if feed_stage else up(y)
        if x <= c["x_f"] and not feed_stage:
            feed_stage = i
        if feed_stage and x <= x_b:
            stages = i
            break
        y = ((v + bot) * x - bot * x_b) / v if feed_stage else ((v - c["aq"]) * x + c["aq"] * x_aq) / v
    print(f"C-201: overhead {1 - c['y_w']:.3f} mol butanone per mol against {c['x_org']:.3f} in the ketone-rich layer: "
          + ("two liquids in the decanter" if c["y_w"] > x_r else "NO phase split"))
    ok.append(c["y_w"] > x_r)
    ok.append(report("C-201 (kmol vapour per kmol of water-rich layer)", v / c["aq"], c["v_min"] / c["aq"], stages, feed_stage))

    # C-202, C-203
    for name, light, heavy, p, feed_s, top_s, bot_s, q_c, keys in (
            ("C-202", "MEK", "SBA", b.C202_FEED, "S42", "S43", "S45", "Q20", ("MEK", "H2O")),
            ("C-203", "SBA", "DBE", b.C203_FEED, "S45", "S50", "S51", "Q23", ("SBA", "MEK", "H2O"))):
        x_d, x_b, z = b.share(n[top_s], keys), b.share(n[bot_s], keys), b.share(n[feed_s], keys)
        ystar, xstar = curve([(0.0, 0.0), (1.0, 1.0)] + [(x, b.binary_y(light, heavy, x, p)) for x in grid(5e-3, 0.9995)])
        latent = sum(w * b.hvap(k, temp[top_s]) for k, w in n[top_s].items()) / 3600.0
        r = duty[q_c] / latent - 1.0
        k, f = steps(xstar, x_d, x_b, z, 1.0, r)
        ok.append(report(name, r, rmin(ystar, z, x_d), k, f, f" (light key {x_b:.4f} / {z:.4f} / {x_d:.4f})"))

    # azeotropes
    def azeo(light, heavy, p, lo, hi):
        xs = [lo + (hi - lo) * i / 120 for i in range(121)]
        d = [b.binary_y(light, heavy, x, p) - x for x in xs]
        return next((xs[i] - d[i] * (xs[i + 1] - xs[i]) / (d[i + 1] - d[i]) for i in range(120) if d[i] * d[i + 1] < 0), None)

    for p in (101.325, 400.0):
        x = azeo("MEK", "H2O", p, 0.4, 0.9)
        w = (1 - x) * 18.015 / ((1 - x) * 18.015 + x * 72.106)
        print(f"butanone / water azeotrope at {p:.0f} kPa(a): {100 * w:.1f} wt% water, {b.bubble({'MEK': x, 'H2O': 1 - x}, p) - 273.15:.1f} degC")
    for p in (101.325, 250.0, 510.0):
        x = azeo("SBA", "DBE", p, 0.5, 0.999)
        print(f"2-butanol / di-sec-butyl ether at {p:.0f} kPa(a): " + (f"azeotrope at {x:.3f} mol 2-butanol per mol" if x else "no azeotrope"))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
