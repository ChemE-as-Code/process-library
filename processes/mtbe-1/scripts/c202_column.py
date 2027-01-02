# check-script: DESIGN.md D-014 (methanol recovery)
"""Binary equilibrium stages by successive balances around the top (cheme run scripts/c202_column.py)."""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

sys.path.insert(0, str(Path(__file__).resolve().parent))
import balance

fs, comps = balance.load()
streams = {s["id"]: s for s in fs["streams"]}
feed = balance.kmol(streams["S15"], comps)
ids = ["MEOH", "H2O"]
props = [balance.chem(i) for i in ids]
z = feed["MEOH"] / sum(feed[i] for i in ids)
tf = streams["S15"]["state"]["design"]["temperature"]["value"]
xd = 1 / (1 + comps["MEOH"]["molar_mass"] / (999 * comps["H2O"]["molar_mass"]))
d = 0.999 * z / xd  # per mole binary feed
xb = (z - d * xd) / (1 - d)
ge = UNIFAC.from_subgroups(T=350, xs=[z, 1-z], chemgroups=[p.UNIFAC_Dortmund_groups for p in props],
                           version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)


def liquid(x, t):
    return balance.h_liq({"MEOH": x, "H2O": 1-x}, t) * 3600  # J/mol


def equilibrium(x, pressure):
    xs = [x, 1-x]

    def partial(t):
        return [a*g*p.VaporPressure(t) for a, g, p in zip(xs, ge.to_T_xs(t, xs).gammas(), props)]

    t = brentq(lambda t: sum(partial(t)) - pressure, 330, 395)
    y = partial(t)[0] / pressure
    vapor = liquid(y, t) + sum(a*p.EnthalpyVaporization(t) for a, p in zip([y, 1-y], props))
    return y, liquid(x, t), vapor, t


hf = liquid(z, tf)


def check(pressure):
    grid = np.linspace(1e-10, 1-1e-10, 501)
    ys, hs, vs, _ = np.array([equilibrium(x, pressure) for x in grid]).T
    # Invert VLE to step from incoming composition specification down the tower.
    stage = PchipInterpolator(ys, np.column_stack((grid, hs, vs)))
    td = streams["S16"]["state"]["design"]["temperature"]["value"]
    _, hl, _, tb = equilibrium(z, pressure)
    hv = float(stage(z)[2])
    print(pressure, "bubble K", tb, "q", (hv-hf)/(hv-hl))

    def walk(r, feed_stage=None, top=xd):
        fixed = feed_stage is not None
        hd = liquid(top, td)
        latent = float(stage(top)[2]) - hd
        qc = (r+1)*d*latent
        y = top
        for j in range(1, 301):
            x, h, _ = stage(y)
            if (fixed and j == 26) or (not fixed and x <= xb):
                return j, feed_stage, x
            # Eliminate vapor flow between component and enthalpy balances.
            # V-L = D-F, where F switches from 0 to 1 at the feed.
            def below(f):
                energy = qc + d*(hd-h) + f*(h-hf)
                slope = (d*(top-x) + f*(x-z)) / energy
                residual = lambda u: u-x-slope*(stage(u)[2]-h)
                if residual(0) >= 0:
                    return 0.0
                if residual(1) <= 0:
                    return 1.0
                return brentq(residual, 0, 1)

            if feed_stage is None and below(1) <= below(0):
                feed_stage = j
            new = below(int(feed_stage is not None and j >= feed_stage))
            if new >= y-1e-11:
                break
            y = new
        return None

    lo, hi = 0., 10.
    for _ in range(24):
        mid = (lo+hi)/2
        result = walk(mid)
        if result and result[2] <= xb:
            hi = mid
        else:
            lo = mid
    # At the limiting feed pinch both sections meet the equilibrium curve.
    # Subtract their balances to locate it independently of tray placement.
    def feed_residual(x):
        y, h, v, _ = equilibrium(x, pressure)
        return (x-z)*(v-h) - (y-x)*(h-hf)

    pinch = brentq(feed_residual, z, xd)
    y, h, v, _ = equilibrium(pinch, pressure)
    hd = liquid(xd, td)
    qc_per_d = (xd-pinch)*(v-h)/(y-pinch) + h-hd
    pinch_r = qc_per_d / (float(stage(xd)[2])-hd) - 1
    print("feed pinch x", pinch, "limiting reflux", pinch_r)
    assert pinch > z and abs(hi-pinch_r) < 1e-4

    r = balance.C202_REFLUX
    assert walk(1.5) is None and 1.1 < r/hi < 1.3
    expected = {136000: (25, 13), 148000: (26, 13), 160000: (26, 14)}
    assert walk(r)[:2] == expected[pressure]

    def closure(top):
        result = walk(r, 13, top)
        if result is None:  # pinch before reaching the required bottoms
            return 1.
        return (1-d)*result[2] + d*top - z

    top = brentq(closure, xd, 1-1e-8, xtol=1e-14)
    recovery = d*top/z
    purity = top / (top + (1-top)*comps["H2O"]["molar_mass"]/comps["MEOH"]["molar_mass"])
    assert abs(closure(top)) < 1e-9 and min(recovery, purity) >= 0.999
    print("minimum", hi, "R", r, "recovery", recovery, "mass fraction", purity)


if __name__ == "__main__":
    for pressure in (136000, 148000, 160000):
        check(pressure)
