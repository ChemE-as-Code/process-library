"""Independent estimates behind the DWSIM cross-check of ethylene-oxide-1 (DESIGN.md D-012).

These are the checks DESIGN.md D-012 uses on DWSIM's verdicts (minimum reflux, a flash that
condenses less than the design says, a chiller duty). They use only the flowsheet's own stream
compositions and the pure-component vapour pressures, heats of vaporization and liquid heat
capacities of the `thermo` package (the same source as the entry's SRC-5; its seven
vapour-pressure methods for ethylene oxide agree within about 1 %), Raoult's law (activity
coefficient 1, stated) and the Underwood and minimum-boil-up relations. It reads no DWSIM result
and writes nothing; every number is an estimate with the assumption named in the printout. Run:
cheme run scripts/dwsim-crosscheck/independent_checks.py
"""

from __future__ import annotations

from pathlib import Path

import yaml
from scipy.optimize import brentq
from thermo import EnthalpyVaporization, HeatCapacityLiquid, VaporPressure

ROOT = Path(__file__).resolve().parents[2]
CAS = {"EO": "75-21-8", "H2O": "7732-18-5", "MEG": "107-21-1"}
vp = {k: VaporPressure(CASRN=v) for k, v in CAS.items()}
streams = {
    s["id"]: s["state"]["design"]
    for s in yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))["streams"]
    if s.get("kind") != "energy"
}


def x(sid):
    return streams[sid]["composition"]["values"]


def psat_kpa(c, t):
    return vp[c](t) / 1e3


def underwood(alpha, zf, xd, q):
    """Minimum reflux ratio by Underwood for a component dict alpha (volatility, H2O = 1)."""
    f = lambda th: sum(alpha[c] * zf.get(c, 0.0) / (alpha[c] - th) for c in alpha) - (1 - q)
    th = brentq(f, 1.0001, alpha["EO"] - 1e-6)
    return sum(alpha[c] * xd.get(c, 0.0) / (alpha[c] - th) for c in alpha) - 1


def main() -> None:
    print("== 1. ethylene oxide vapour pressure, seven methods of thermo (kPa)")
    for t in (283.66, 313.15, 314.31):
        vals = [vp["EO"].calculate(t, m) / 1e3 for m in vp["EO"].all_methods]
        print(f"   {t} K: min {min(vals):.1f}  max {max(vals):.1f}  spread {100 * (max(vals) / min(vals) - 1):.1f} %")

    print("== 2. C103 (stripper condenser) at 313.15 K, 240 kPa(a): Raoult (gamma = 1) bound")
    xl = x("S30")
    p_eo = xl["EO"] * psat_kpa("EO", 313.15)
    p_w = xl["H2O"] * psat_kpa("H2O", 313.15)
    print(f"   design liquid S30: x(EO) {xl['EO']:.4f}; partial pressures EO {p_eo:.0f} + water {p_w:.1f} kPa"
          f" = {p_eo + p_w:.0f} kPa before any dissolved gas, against 240 kPa total")
    print(f"   the vapour in equilibrium holds at least y(EO) = {p_eo / 240:.2f}; the design's lights S13 has"
          f" y(EO) = {x('S13')['EO']:.3f}")

    print("== 3. EO stripper C102: what a reboiled stripper with no reflux can do (Raoult, gamma = 1)")
    feed = x("S25")
    t_feed, p_col = 388.15, 300.0
    k_eo = psat_kpa("EO", t_feed) / p_col
    y_eq = k_eo * feed["EO"] / (1 + (k_eo - 1) * feed["EO"])
    print(f"   K(EO) at the feed 388 K / 300 kPa = {k_eo:.1f}; vapour in equilibrium with the feed liquid:"
          f" y(EO) = {y_eq:.3f} (gas-free basis); the design's overhead S26 has x(EO) = {x('S26')['EO']:.3f}")
    # minimum boil-up of a stripper: V/L = (x_F - x_B)/(y*(x_F)) ~ 1/K when the bottoms is EO-free
    l_kmol = streams["S25"]["flow"]["value"] / sum(
        feed[c] * m for c, m in (("H2O", 18.015), ("EO", 44.053), ("MEG", 62.068), ("C2H4", 28.054), ("CH4", 16.043), ("CO2", 44.009), ("O2", 31.998), ("AR", 39.95), ("C2H6", 30.07))
    )
    hv = EnthalpyVaporization(CASRN=CAS["H2O"])(403.15)  # J/mol
    v_min = l_kmol / k_eo
    print(f"   minimum boil-up V/L = 1/K = {1 / k_eo:.3f}: V = {v_min:.0f} kmol/h, water latent heat at 403 K"
          f" {hv / 1e3:.1f} MJ/kmol -> {v_min * hv / 3.6e6:.1f} MW of vapour generated"
          f" (published reboiler 15.4 MW, of which feed heating from 388 to 403 K is about 12 MW)")
    for g in (2.0, 3.0, 4.0):
        print(f"      with an activity coefficient of EO in water of {g:.0f}: {v_min / g * hv / 3.6e6:.1f} MW")
    print("   Underwood minimum reflux of the same split as a column with a condenser (alpha EO/H2O, q):")
    zf = {c: feed.get(c, 0.0) for c in feed}
    xd = x("S26")
    for t in (388.15, 395.0, 403.15):
        a = {"EO": psat_kpa("EO", t) / psat_kpa("H2O", t), "H2O": 1.0, "MEG": psat_kpa("MEG", t) / psat_kpa("H2O", t)}
        for g in ("C2H4", "C2H6", "CH4", "O2", "AR", "CO2"):
            a[g] = a["EO"] * 5.0  # lighter than EO; their exact values do not move the minimum
        for q in (1.0, 1.04):
            print(f"      T {t:.0f} K alpha(EO/H2O) {a['EO']:.1f} q {q:.2f}: Rmin {underwood(a, zf, xd, q):.2f}")

    print("== 4. EO column C104: Underwood minimum reflux, feed S30, distillate S31")
    zf4, xd4 = x("S30"), x("S31")
    for t in (313.15, 320.0):
        a = {"EO": psat_kpa("EO", t) / psat_kpa("H2O", t), "H2O": 1.0}
        print(f"   alpha(EO/H2O) {a['EO']:.1f} at {t} K: Rmin {underwood(a, zf4, xd4, 1.0):.3f} (design reflux 1.0)")

    print("== 5. E104: sensible heat of the product, S31 313 K -> S32 283 K")
    cp = HeatCapacityLiquid(CASRN=CAS["EO"])
    m = streams["S31"]["flow"]["value"]
    for t_in in (313.15, 314.31):
        t_mean = (t_in + 283.15) / 2
        q = m * cp(t_mean) / 44.053 * (t_in - 283.15) / 3600
        print(f"   inlet {t_in} K: liquid cp {cp(t_mean):.1f} J/(mol K) at {t_mean:.0f} K -> {q:.0f} kW"
              f" (published Q14 - P5 = 390 kW)")

    print("== 6. C105 concentrator: latent heat of the condensate S33 (water at 373 K)")
    hvw = EnthalpyVaporization(CASRN=CAS["H2O"])(373.15)  # J/mol
    n = streams["S33"]["flow"]["value"] / 18.015
    print(f"   {streams['S33']['flow']['value']:.0f} kg/h x {hvw / 18.015:.0f} kJ/kg = {n * hvw / 3.6e3:.0f} kW of latent heat"
          f" (published Q13 1886 kW incl. subcooling to 318 K, Q4 1616 kW)")

    print("== 7. E-201 (Q8): sensible heat of the rich absorbent S24 -> S25 (liquid heat capacities of thermo)")
    comp = x("S24")
    mw = {"H2O": 18.015, "EO": 44.053, "MEG": 62.068}
    tot = streams["S24"]["flow"]["value"]
    q8 = 0.0
    t1, t2 = 316.96, 388.15
    for c in ("H2O", "EO", "MEG"):
        kmol = tot * comp[c] * mw[c] / sum(comp[k] * mw[k] for k in mw) / mw[c]
        cpm = HeatCapacityLiquid(CASRN=CAS[c])
        n_steps = 50
        h = sum(cpm(t1 + (i + 0.5) * (t2 - t1) / n_steps) for i in range(n_steps)) / n_steps * (t2 - t1)
        q8 += kmol * h / 3.6e3
    print(f"   {q8:.0f} kW of sensible heat for the three condensables (the dissolved gases are below 0.1 mol%);"
          " published Q8 53694 kW")

if __name__ == "__main__":
    main()


