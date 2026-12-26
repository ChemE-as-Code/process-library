# check-script: DESIGN.md D-009, D-013 (reflux or boil-up above minimum and theoretical stages of C-101, C-201 to C-204; C-204's recycle)
"""Is the reflux behind every column duty above the minimum, and how many stages does it need?

The reflux (or overhead vapour) is worked back from the condenser duties of process/flowsheet.yaml,
not taken from scripts/balance.py's factor. Each column is a pseudo-binary with constant molar
overflow at one pressure, stepped stage by stage (McCabe-Thiele):

- C-101: n-butenes and butanes / 2-butanol, Peng-Robinson (kij 0) at 800 kPa(a), two-phase feed;
- C-201: water / organics, modified UNIFAC (Dortmund) at 400 kPa(a); the reflux is the ketone-rich
  layer of the decanter; the feed's own organics below the feed, butanone above it;
- C-202: butanone (with water) / 2-butanol (with ether and ketones) at 125 kPa(a);
- C-203: 2-butanol / di-sec-butyl ether (with the C8 ketones) at 510 kPa(a);
- C-204: butanone / water at 110 kPa(a), stage by stage with an energy balance on every stage (not
  constant molar overflow: the feed is cold). The column has no reflux of its overhead: its
  liquid is the cold water-rich layer on the top tray. The least external reflux is therefore
  computed, to show that it is zero, and the boil-up is what has to exceed a minimum.

The decanter's vent S37 is checked against the partial pressures over its two layers.
For C-204 the recycle is checked too: the streams S46, S47 and S40 against the equilibrium of the
decanter and the script's stripper, and the pump from the atmospheric drum to the decanter.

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
C204_STAGES = 8  # theoretical, reboiler included, ASSUMED specification (D-013)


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


def report(name: str, r: float, r_min: float, n: int, feed: int, extra: str = "", what: str = "reflux") -> bool:
    ok = r > r_min and n <= MAX_STAGES
    print(f"{name}: {what} {r:.3f}, minimum {r_min:.3f}, ratio {r / r_min:.2f}; {n} theoretical stages, feed on {feed}{extra} -> {'ok' if ok else 'FAILS'}")
    return ok


def strip_steps(w: float, x_b: float, y_d: float, reb: float) -> int:
    """Theoretical stages of C-204 (the reboiler is one) from the bottoms x_b until the vapour
    holds y_d, at the reboiler duty reb in kW: the vapour rising from each stage and the liquid
    falling to it follow from the butanone and energy balances around the section below."""
    y, t_b = b.y_strip(x_b)
    t, xs = t_b, [x_b]
    h_b = b.h_liq(b.mix(w, x_b), t_b)
    lat = b.hvap("H2O", t_b) / 3600.0
    while y < y_d and len(xs) < MAX_STAGES:
        def x_above(v):
            return (v * y + w * x_b) / (v + w)

        def f(v):
            x = x_above(v)
            return b.h_liq(b.mix(v + w, x), b.y_strip(x)[1]) + reb - b.h_vap(b.mix(v, y), t) - h_b

        lo, hi = 0.05 * reb / lat, 3.0 * reb / lat
        if f(lo) * f(hi) > 0:
            raise RuntimeError("C-204: no vapour flow closes the energy balance of a stage")
        x = x_above(b.brentq(f, lo, hi, xtol=1e-10))
        if x <= xs[-1] * (1 + 1e-6):  # pinched
            return MAX_STAGES + 1
        xs.append(x)
        y, t = b.y_strip(x)
    return len(xs) if y >= y_d else MAX_STAGES + 1


def check_stripper(n: dict, temp: dict, pres: dict, duty: dict) -> list[bool]:
    ok = []
    feed, over, water = (sum(n[s].values()) for s in ("S46", "S47", "S40"))
    x_f, y_d, x_b = (n[s]["MEK"] / sum(n[s].values()) for s in ("S46", "S47", "S40"))
    # the least external reflux: below zero when the vapour over the feed is richer than the overhead
    y_f = b.y_strip(x_f)[0]
    r_min = (y_d - y_f) / (y_f - x_f)
    print(f"C-204: vapour over the feed {y_f:.3f}, overhead {y_d:.3f} mol butanone per mol: least external reflux "
          f"{max(r_min, 0.0):.3f}, none is used ({'ok' if r_min <= 0 else 'FAILS'})")
    ok.append(r_min <= 0)
    q_min, pinch, y_max = b.strip_minimum(n["S40"])
    q = duty["Q24"]
    k = strip_steps(water, x_b, y_d, q)
    lat = b.hvap("H2O", b.y_strip(x_b)[1]) / 3600.0
    ok.append(report("C-204 (kmol per kmol of stripped water)", q / lat / water, q_min / lat / water, k, 1,
                     f"; overhead {y_d:.3f} of at most {y_max:.3f} mol butanone per mol, pinch at {pinch / lat / water:.3f}", "boil-up"))
    # the pinch independently: at a duty just under it the stepping must stall below the two-liquid point
    stall = strip_steps(water, x_b, y_max, 0.97 * pinch)
    print(f"C-204 stepped at 0.97 of its pinch boil-up: {'stalls, as it must' if stall > MAX_STAGES else 'does not stall: the pinch is WRONG'}")
    ok.append(stall > MAX_STAGES)
    # purity: this one and a ten times lower one on the same boil-up
    clean = strip_steps(water, x_b / 10, y_d, q)
    wt = 1e6 * x_b * b.COMPS["MEK"]["molar_mass"] / (x_b * b.COMPS["MEK"]["molar_mass"] + (1 - x_b) * b.COMPS["H2O"]["molar_mass"])
    print(f"C-204: {wt:.0f} mg butanone per kg of stripped water takes {k} theoretical stages with the reboiler, {wt / 10:.0f} mg/kg takes {clean}; "
          f"{C204_STAGES} specified -> {'ok' if max(k, clean) <= C204_STAGES else 'FAILS'}")
    ok.append(max(k, clean) <= C204_STAGES)
    x_sba = 1e-6
    kv = b.k_values({"SBA": x_sba, "H2O": 1 - x_sba}, temp["S40"], b.C204_BOT)["SBA"]
    print(f"C-204: traces of 2-butanol would be stripped too (K {kv:.0f} in water, stripping factor {kv * q / lat / (q / lat + water):.1f})")
    # the recycle: layer composition, closure, and the duties against the design's
    x_aq = b.lle(b.DECANTER_K)[1]
    design = b.stripper(n["S40"])
    for name, got, want in (("S46 mol butanone per mol against the water-rich layer", x_f, x_aq),
                            ("S46 kmol/h against the stripper", feed, design["f"]), ("S47 kmol/h against the stripper", over, design["d"]),
                            ("S47 mol butanone per mol against the stripper", y_d, design["y_d"]),
                            ("S46 less S47 kmol/h against S40", feed - over, water)):
        good = abs(got / want - 1) < 2e-3
        print(f"recycle: {name}: {got:.5f} / {want:.5f} -> {'ok' if good else 'FAILS'}")
        ok.append(good)
    # utilities: steam and cooling water levels, and the way back to the decanter
    t_steam = b.chem("H2O").Tsat(450e3)
    t_top = design["t_d"]
    good = t_steam - temp["S40"] > 10 and t_top - 308.15 > 10 and temp["S47"] - 298.15 > 10
    print(f"C-204: reboiler {temp['S40']:.1f} K under LP steam at {t_steam:.1f} K; overhead condensed from {t_top:.1f} to {temp['S47']:.1f} K "
          f"against cooling water at 298 to 308 K -> {'ok' if good else 'FAILS'}")
    ok.append(good)
    layer = {"MEK": x_aq, "H2O": 1 - x_aq}
    p_v = 101.325 * sum(layer[c] * v for c, v in b.k_values(layer, temp["S47"], 101.325).items())
    kg = {c: v * b.COMPS[c]["molar_mass"] for c, v in n["S47"].items() if v > 0}
    rho = sum(kg.values()) / sum(m / b.RHO[c] for c, m in kg.items())
    head = (b.V203_KPA - p_v) * 1000 / (rho * 9.81)
    good = pres["S47"] > pres["S37"] and head > 3.0
    print(f"P-202: {sum(kg.values()):.1f} kg/h from {b.V203_KPA:.1f} kPa(a) to {pres['S47']:.0f}, above the decanter's {pres['S37']:.0f}; "
          f"vapour pressure {p_v:.1f} kPa, NPSH available {head:.1f} m before suction losses and level -> {'ok' if good else 'FAILS'}")
    ok.append(good)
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
    c = b.dewatering(n["S39"], n["S37"], n["S40"], n["S41"])
    v = b.brentq(lambda u: b.condenser_c201(u, c["y_w"], c["t_top"], n["S37"]) - duty["Q18"], 1.0, 1e4)
    x_r, net, net_w = 1 - c["x_org"], c["net"], c["net_w"]
    organics = {k: w for k, w in n["S39"].items() if k not in ("H2O", "BUT", "H2") and w > 1e-9}
    up = curve([(0.0, 0.0)] + [(x, b.y_water(x)) for x in grid(5e-4, 0.40)])[1]
    down = curve([(0.0, 0.0)] + [(x, b.y_water(x, organics)) for x in grid(5e-4, 0.10)])[1]
    bot, x_b = sum(n["S41"].values()), n["S41"]["H2O"] / sum(n["S41"].values())
    y = ((v - net) * x_r + net_w) / v
    stages, feed_stage = MAX_STAGES + 1, 0
    for i in range(1, MAX_STAGES + 1):
        x = down(y) if feed_stage else up(y)
        if x <= c["x_f"] and not feed_stage:
            feed_stage = i
        if feed_stage and x <= x_b:
            stages = i
            break
        y = ((v + bot) * x - bot * x_b) / v if feed_stage else ((v - net) * x + net_w) / v
    print(f"C-201: overhead {1 - c['y_w']:.3f} mol butanone per mol against {c['x_org']:.3f} in the ketone-rich layer: "
          + ("two liquids in the decanter" if c["y_w"] > x_r else "NO phase split"))
    ok.append(c["y_w"] > x_r)
    vent, p_eq = n["S37"], b.decanter_pressures(temp["S37"])
    for k, want in p_eq.items():
        got = pres["S37"] * vent[k] / sum(vent.values())
        good = abs(got / want - 1) < 2e-3
        print(f"V-202 vent: {k} {got:.3f} kPa against {want:.3f} over the two layers -> {'ok' if good else 'FAILS'}")
        ok.append(good)
    ok.append(report("C-201 (kmol overhead vapour per kmol of net distillate)", v / net, c["v_min"] / net, stages, feed_stage))
    ok += check_stripper(n, temp, pres, duty)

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
