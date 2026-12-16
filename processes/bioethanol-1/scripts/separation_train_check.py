"""Independent check of the distillation train of bioethanol-1 (DESIGN.md D-013 to D-020).

Run: cheme run scripts/separation_train_check.py

This script fills no value of process/flowsheet.yaml and is not cited by it (ADR 0027 does not
apply: it is a cross-check, ADR 0110). It reads the stream flows and compositions of the beer
column, the rectifier and the sieve regenerate from the flowsheet and calculates, with thermo
(open source; NRTL liquid with the ChemSep parameters read at run time from thermo's own
database, ideal gas; no coefficient is kept in this repository):

1. the ethanol-water azeotrope of that model at the two pressures in question;
2. the minimum reflux of the rectifier, by McCabe-Thiele stage stepping with constant molar
   overflow (two feeds), and the stages needed above it;
3. the reboiler duty of the rectifier at a given reflux ratio and of the beer column at a given
   feed temperature, from the enthalpy balance alone (no column model): with the product streams
   fixed, the enthalpy balance gives the duty whatever the column's trays do.

It is a second, independent estimate for the DWSIM run in process/simulation.yaml: it shares
neither the column model nor the property code with DWSIM. It is a binary model: ethanol and
water only. The beer's solids are counted as water by mass (the sensible heat of 7 wt% solids at
a lower heat capacity is thereby overstated by about 2 % of the beer column's duty).
"""

from pathlib import Path

import numpy as np
import yaml
from thermo import ChemicalConstantsPackage, FlashVL, GibbsExcessLiquid, IdealGas
from thermo.interaction_parameters import IPDB
from thermo.nrtl import NRTL

HERE = Path(__file__).resolve().parent.parent
FLOWSHEET = HERE / "process" / "flowsheet.yaml"

# Operating pressures of the DWSIM run (process/simulation.yaml, ASSUMED, DESIGN.md D-015)
P_RECT_TOP, P_RECT_BOTTOM = 200e3, 220e3
P_RECT_FEED = 210e3
P_BEER = 205e3  # beer column mean pressure (ASSUMED, D-015)
T_REGEN = 313.15  # condensed sieve regenerate (ASSUMED, D-015)
STAGES_AT_RMIN_MAX = 400

cs, cor = ChemicalConstantsPackage.from_IDs(["water", "ethanol"])
MW = cs.MWs
bij = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", cs.CASs, "bij")
alpha = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", cs.CASs, "alphaij")
gas = IdealGas(HeatCapacityGases=cor.HeatCapacityGases)
liq = GibbsExcessLiquid(
    VaporPressures=cor.VaporPressures,
    HeatCapacityGases=cor.HeatCapacityGases,
    VolumeLiquids=cor.VolumeLiquids,
    EnthalpyVaporizations=cor.EnthalpyVaporizations,
    GibbsExcessModel=NRTL(T=350.0, xs=[0.5, 0.5], tau_bs=bij, alpha_cs=alpha),
    equilibrium_basis="Psat",
    caloric_basis="Psat",
)
FL = FlashVL(cs, cor, liquid=liq, gas=gas)


def stream(sid):
    fs = yaml.safe_load(FLOWSHEET.read_text(encoding="utf-8"))
    st = next(s for s in fs["streams"] if s["id"] == sid)["state"]["design"]
    return st["flow"]["value"], st["composition"]["values"]


def binary(mass, comp):
    """kmol/h of the ethanol-water part and its ethanol mole fraction (other components, the
    solids, counted as water by mass)."""
    mm = {"H2O": 18.015, "ETOH": 46.069, "STARCH": 162.141, "NFS": 162.141, "NFD": 162.141,
          "GLC": 180.156, "GLY": 92.094, "HAC": 60.052, "CO2B": 44.009}
    mean = sum(x * mm[c] for c, x in comp.items())
    n_total = mass / mean
    n_e = n_total * comp.get("ETOH", 0.0)
    m_other = mass - n_e * mm["ETOH"]
    n_w = m_other / mm["H2O"]
    return n_e + n_w, n_e / (n_e + n_w)


def eq_curve(p, n=401):
    xs = np.concatenate([np.linspace(0, 0.02, 41), np.linspace(0.02, 1.0, n)])
    ys = []
    for x in xs:
        r = FL.flash(zs=[1 - x, x], P=p, VF=0)
        ys.append(r.gas.zs[1] if r.gas else x)
    return xs, np.array(ys)


def azeotrope(p):
    xs, ys = eq_curve(p)
    d = ys - xs
    for i in range(len(xs) - 1):
        if xs[i] > 0.5 and d[i] > 0 >= d[i + 1]:
            t = d[i] / (d[i] - d[i + 1])
            x = xs[i] + t * (xs[i + 1] - xs[i])
            return x, FL.flash(zs=[1 - x, x], P=p, VF=0).T
    return None, None


def x_of_y(y, xs, ys):
    return float(np.interp(y, ys, xs))


def y_of_x(x, xs, ys):
    return float(np.interp(x, xs, ys))


def stages_needed(R, d_kmol, xd, xb, feeds, b_kmol, xs, ys):
    """Stage stepping from the top. feeds: [(F, z, q)] from the top down. Returns the number of
    stages to xb, or None when the stepping pinches."""
    L, V = R * d_kmol, (R + 1) * d_kmol
    sections = [(L, V)]
    for f, _, q in feeds:
        L, V = L + q * f, V - (1 - q) * f
        sections.append((L, V))
    y = xd
    n, k = 0, 0
    last = None
    while n < STAGES_AT_RMIN_MAX:
        x = x_of_y(y, xs, ys)
        n += 1
        if x <= xb:
            return n
        if last is not None and abs(last - x) < 1e-7:
            return None
        last = x
        while k < len(feeds) and x <= feeds[k][1]:
            k += 1
        Ls, Vs = sections[k]
        # operating line of the section: V y = L x + D xd - sum of the feeds above it (z F)
        net = d_kmol * xd - sum(f * z for f, z, _ in feeds[:k])
        y = (Ls * x + net) / Vs
    return None


def main():
    print("1. Azeotrope of the thermo NRTL (ChemSep) model")
    for p in (101.325e3, P_RECT_TOP):
        x, t = azeotrope(p)
        w = x * 46.069 / (x * 46.069 + (1 - x) * 18.015)
        print(f"   {p / 1e3:7.1f} kPa: x(ETOH) {x:.4f} ({w * 100:.1f} wt%), T {t:.2f} K")

    m16, c16 = stream("S16")
    m18, c18 = stream("S18")
    m19, c19 = stream("S19")
    m20, c20 = stream("S20")
    f1, z1 = binary(m16, c16)
    f2, z2 = binary(m18, c18)
    d, xd = binary(m19, c19)
    b, xb = binary(m20, c20)
    print(f"\n   rectifier flows kmol/h: feed S16 {f1:.1f} (x {z1:.4f}), regenerate S18 {f2:.1f} "
          f"(x {z2:.4f}), top S19 {d:.1f} (x {xd:.4f}), bottoms S20 {b:.1f} (x {xb:.5f})")

    xs, ys = eq_curve(P_RECT_FEED)
    sat_v = FL.flash(zs=[1 - z1, z1], P=P_RECT_FEED, VF=1)
    h1 = sat_v.H()
    hl2 = FL.flash(zs=[1 - z2, z2], T=T_REGEN, P=P_RECT_FEED).H()
    hv2 = FL.flash(zs=[1 - z2, z2], P=P_RECT_FEED, VF=1).H()
    hs2 = FL.flash(zs=[1 - z2, z2], P=P_RECT_FEED, VF=0).H()
    q2 = (hv2 - hl2) / (hv2 - hs2)
    print(f"   S16 as saturated vapour at {P_RECT_FEED / 1e3:.0f} kPa: dew point {sat_v.T:.2f} K; "
          f"S18 at {T_REGEN} K: q = {q2:.3f}")

    print("\n2. Rectifier: minimum reflux (CMO, McCabe-Thiele, S18 above S16) and stages")
    feeds = [(f2, z2, q2), (f1, z1, 0.0)]
    lo, hi = 0.05, 30.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if stages_needed(mid, d, xd, xb, feeds, b, xs, ys) is None:
            lo = mid
        else:
            hi = mid
    rmin = hi
    print(f"   minimum reflux ratio L/D (molar) about {rmin:.3f}")
    for k in (1.05, 1.1, 1.3, 1.5, 2.0):
        n = stages_needed(k * rmin, d, xd, xb, feeds, b, xs, ys)
        print(f"   R = {k:.2f} x Rmin = {k * rmin:.3f}: {n} theoretical stages (incl. reboiler)")

    print("\n3. Rectifier reboiler duty from the enthalpy balance (total condenser, liquid product)")
    rd = FL.flash(zs=[1 - xd, xd], P=P_RECT_TOP, VF=0)
    rdv = FL.flash(zs=[1 - xd, xd], P=P_RECT_TOP, VF=1)
    rb = FL.flash(zs=[1 - xb, xb], P=P_RECT_BOTTOM, VF=0)
    lam = rdv.H() - rd.H()
    for r_ in (rmin, 1.3 * rmin, 2.0, 3.5):
        qc = (r_ + 1) * d * lam / 3600.0
        qr = qc + (d * rd.H() + b * rb.H() - f1 * h1 - f2 * hl2) / 3600.0
        print(f"   R {r_:.3f}: condenser {qc:7.0f} kW, reboiler {qr:7.0f} kW")

    print("\n4. Beer column reboiler duty from the enthalpy balance vs feed temperature "
          f"({P_BEER / 1e3:.0f} kPa, stripped from the top, no reflux)")
    m15, c15 = stream("S15")
    m17, c17 = stream("S17")
    n15, z15 = binary(m15, c15)
    n17, z17 = binary(m17, c17)
    ov = FL.flash(zs=[1 - z1, z1], P=P_BEER, VF=1)
    bt = FL.flash(zs=[1 - z17, z17], P=P_BEER, VF=0)
    for tf in (305.0, 340.0, 355.0, 363.0, 370.0):
        feed = FL.flash(zs=[1 - z15, z15], T=tf, P=P_BEER)
        q = (f1 * ov.H() + n17 * bt.H() - n15 * feed.H()) / 3600.0
        print(f"   feed {tf:5.1f} K: {q:7.0f} kW")
    feed = FL.flash(zs=[1 - z15, z15], P=P_BEER, VF=0)
    q = (f1 * ov.H() + n17 * bt.H() - n15 * feed.H()) / 3600.0
    print(f"   feed at its bubble point {feed.T:.1f} K: {q:7.0f} kW "
          "(the least duty any feed preheat can leave)")


if __name__ == "__main__":
    main()
