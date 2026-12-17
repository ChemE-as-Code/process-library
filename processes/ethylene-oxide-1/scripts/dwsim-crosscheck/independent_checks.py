# check-script: DESIGN.md D-012 and D-013 (estimates behind the DWSIM verdicts)
"""Independent estimates behind the DWSIM cross-check of ethylene-oxide-1 (DESIGN.md D-012).

These are the checks DESIGN.md D-012 uses on DWSIM's verdicts (minimum reflux, a flash that
condenses less than the design says, a chiller duty). They use only the flowsheet's own stream
compositions and the pure-component vapour pressures, heats of vaporization and liquid heat
capacities of the `thermo` package (the same source as the entry's SRC-5; its seven
vapour-pressure methods for ethylene oxide agree within about 1 %), Raoult's law (activity
coefficient 1, stated, as a lower bound, and the measured infinite-dilution value of about 6 to 7
for the stripper's minimum duty) and the Underwood and minimum-boil-up relations. It reads no
DWSIM result and writes nothing, and it holds no fitted coefficient set (no NRTL, UNIQUAC or DIPPR
parameters, ADR 0037); every number is an estimate with the assumption named in the printout. Run
(needs pyyaml, scipy and thermo, which `cheme run` does not carry):
    VIRTUAL_ENV= uv run --no-project --with pyyaml --with scipy --with thermo python scripts/dwsim-crosscheck/independent_checks.py

Note for item 7: Q8 in the flowsheet is `calculated` by `cheme process propagate` from the same
`thermo` liquid heat capacities by the same formula, so item 7 verifies propagate's arithmetic,
not the duty.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from scipy.optimize import brentq
from thermo import EnthalpyVaporization, HeatCapacityLiquid, VaporPressure

ROOT = Path(__file__).resolve().parents[2]
# EO stripper (step C102, equipment C-201): 250 kPa(a) top, 270 kPa(a) bottoms (D-006, eq_c201).
# S25's own pressure (300 kPa(a)) is the FEED's, not the column's; both are printed, the column's governs.
P_BOTTOM, P_FEED = 270.0, 300.0
# Activity coefficient of EO in water at the stripper's conditions, 6 to 7: R. Sander, Atmos. Chem. Phys.
# 23 (2023) 10901, doi:10.5194/acp-23-10901-2023 (compiling Conway et al., Environ. Sci. Technol. 17 (1983)
# 107, doi:10.1021/es00108a009: 5.5 at 298 K, 5.9 at 388 K); Huang et al., Ind. Eng. Chem. Res. 51 (2012)
# 7428, doi:10.1021/ie300248z (about 6.8 at 388 K); Gestrich and Kraus, Ber. Bunsenges. Phys. Chem. 78
# (1974) 1334, via Ullmann's, doi:10.1002/14356007.a10_117 (6.8 at 313 K, 7.5 at 333 K); and a 1957 Shell
# isobaric point at 390.85 K, x(EO) 0.020, 4.43 bar that closes at about 6.7.
GAMMAS = (6.0, 6.5, 7.0)
MW = {"H2O": 18.015, "EO": 44.053, "MEG": 62.068, "C2H4": 28.054, "CH4": 16.043, "CO2": 44.009,
      "O2": 31.998, "AR": 39.95, "C2H6": 30.07}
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


def mean_mw(comp):
    return sum(comp.get(c, 0.0) * MW[c] for c in comp)


def sensible_kw(comp, kmol_h, t1, t2):
    """Sensible heat (kW) of kmol/h of a H2O/EO/MEG liquid between t1 and t2 (liquid cp of thermo, midpoint rule)."""
    q = 0.0
    for c in ("H2O", "EO", "MEG"):
        cpm = HeatCapacityLiquid(CASRN=CAS[c])
        n = 100
        h = sum(cpm(t1 + (i + 0.5) * (t2 - t1) / n) for i in range(n)) / n * (t2 - t1)  # J/mol
        q += kmol_h * comp.get(c, 0.0) * h / 3.6e3
    return q


def main() -> None:
    print("== 1. ethylene oxide vapour pressure, seven methods of thermo (kPa)")
    for t in (283.66, 313.15, 314.31):
        vals = [vp["EO"].calculate(t, m) / 1e3 for m in vp["EO"].all_methods]
        print(f"   {t} K: min {min(vals):.1f}  max {max(vals):.1f}  spread {100 * (max(vals) / min(vals) - 1):.1f} %")

    print("== 2. C103 (stripper condenser, equipment E-203/V-201) at 313.15 K, 240 kPa(a)")
    xl = x("S30")
    p_eo = xl["EO"] * psat_kpa("EO", 313.15)
    p_w = xl["H2O"] * psat_kpa("H2O", 313.15)
    print(f"   Raoult (gamma 1) is a LOWER bound: gamma(EO) >= 1 in this positive-deviation pair, so the real partial"
          f" pressure can only be higher.\n   design liquid S30: x(EO) {xl['EO']:.4f}; partial pressures EO {p_eo:.0f} +"
          f" water {p_w:.1f} kPa = {p_eo + p_w:.0f} kPa before any dissolved gas, against 240 kPa total")
    y_eo, y_w = p_eo / 240, p_w / 240
    print(f"   the vapour in equilibrium holds at least y(EO) = {y_eo:.3f}; the design's lights S13 has"
          f" y(EO) = {x('S13')['EO']:.3f}")
    g_break = (240 - p_w) / p_eo
    print(f"   S30 stays a liquid at 313 K / 240 kPa(a) only while gamma(EO) < {g_break:.2f} at x(EO) {xl['EO']:.2f}"
          f" (no room left for gas); bubble pressure at gamma(EO) 1.2 (ILLUSTRATIVE, ASSUMED, not measured):"
          f" {1.2 * p_eo + p_w:.0f} kPa")
    lights = x("S13")
    gas = sum(v for k, v in lights.items() if k not in ("EO", "H2O"))
    n13 = streams["S13"]["flow"]["value"] / mean_mw(lights)
    n_min = n13 * gas / (1 - y_eo - y_w)
    m_min = n_min * (y_eo * MW["EO"] + y_w * MW["H2O"]
                     + (1 - y_eo - y_w) * sum(lights[k] * MW[k] for k in lights if k not in ("EO", "H2O")) / gas)
    print(f"   Raoult-bound lights flow if the design's gases ({n13 * gas:.1f} kmol/h) all stay in the vapour:"
          f" at least {n_min:.0f} kmol/h = {m_min / 1e3:.1f} t/h with {n_min * y_eo:.0f} kmol/h of EO"
          f" (design S13: {n13:.1f} kmol/h, {streams['S13']['flow']['value'] / 1e3:.2f} t/h)")

    print("== 3. EO stripper C102 (equipment C-201): what a reboiled stripper with no reflux can do")
    feed = x("S25")
    t_feed, t_bot = 388.15, 403.15
    l_kmol = streams["S25"]["flow"]["value"] / mean_mw(feed)
    hv = EnthalpyVaporization(CASRN=CAS["H2O"])(t_bot)  # J/mol
    q_feed = sensible_kw(feed, l_kmol, t_feed, t_bot)
    print(f"   feed S25: {l_kmol:.0f} kmol/h; heating it from {t_feed:.0f} to {t_bot:.0f} K takes {q_feed / 1e3:.1f} MW"
          " (thermo liquid cp of water, EO, glycol) - this is part of the reboiler duty and the boil-up below is not")
    y_s26, x_s25 = x("S26")["EO"], feed["EO"]
    k_req = y_s26 * (1 - x_s25) / (x_s25 * (1 - y_s26))
    for p_col in (P_FEED, P_BOTTOM):
        k_eo = psat_kpa("EO", t_feed) / p_col
        y_eq = k_eo * x_s25 / (1 + (k_eo - 1) * x_s25)
        print(f"   at {p_col:.0f} kPa(a): K(EO) at 388 K, gamma 1 = {k_eo:.2f}; single contact with the feed, gas-free:"
              f" y(EO) = {y_eq:.3f}")
        print(f"      the design's overhead S26 (y(EO) {y_s26:.3f}) needs K = y(1-x)/(x(1-y)) = {k_req:.0f},"
              f" i.e. gamma = {k_req / k_eo:.1f} against a measured 6 to 7")
        for g in (1.0,) + GAMMAS:
            f = lambda t: (g * x_s25 * vp["EO"](t) + feed["H2O"] * vp["H2O"](t)) / 1e3 - p_col
            tb = brentq(f, 330.0, 420.0)
            ye = g * x_s25 * vp["EO"](tb) / 1e3 / p_col
            yw = feed["H2O"] * vp["H2O"](tb) / 1e3 / p_col
            if g in (1.0, 6.5):
                print(f"      gamma {g}: bubble point of the feed {tb:.1f} K, vapour y(EO)/(y(EO)+y(H2O)) = {ye / (ye + yw):.2f}")
        v_l = {}
        for g in GAMMAS:
            k = g * k_eo
            v_min = l_kmol / k  # minimum boil-up V/L = 1/K for an EO-free bottoms
            q_boil = v_min * hv / 3.6e6
            v_l[g] = q_boil
            print(f"      gamma {g}: minimum boil-up {v_min:.0f} kmol/h = {q_boil:.1f} MW (water's latent heat at 403 K,"
                  f" a slight overestimate for a vapour that is half EO) + feed heating {q_feed / 1e3:.1f} MW"
                  f" = {q_boil + q_feed / 1e3:.1f} MW total reboiler minimum (published 15.4 MW:"
                  f" x{(q_boil + q_feed / 1e3) / 15.416:.2f})")
        print(f"      (gamma 1, for the record: boil-up {l_kmol * hv / k_eo / 3.6e6:.1f} MW - that is the latent heat of the"
              " boil-up ONLY, not a reboiler duty to set beside the published total)")
    print("   Underwood minimum reflux of the same split as a column with a condenser (alpha EO/H2O, saturated feed q 1;"
          " constant alpha, ASSUMED):")
    zf = {c: feed.get(c, 0.0) for c in feed}
    xd = x("S26")
    for g in (1.0, 6.5):
        for t in (388.15, 403.15):
            a = {"EO": g * psat_kpa("EO", t) / psat_kpa("H2O", t), "H2O": 1.0,
                 "MEG": psat_kpa("MEG", t) / psat_kpa("H2O", t)}
            for gg in ("C2H4", "C2H6", "CH4", "O2", "AR", "CO2"):
                a[gg] = a["EO"] * 5.0  # lighter than EO; their exact values do not move the minimum
            for q in (1.0, 1.04):
                print(f"      gamma {g} T {t:.0f} K alpha(EO/H2O) {a['EO']:.1f} q {q:.2f}: Rmin {underwood(a, zf, xd, q):.2f}")

    print("== 4. EO column C104 (equipment C-202): Underwood minimum reflux, feed S30, distillate S31")
    zf4, xd4 = x("S30"), x("S31")
    for t in (313.15, 320.0):
        a = {"EO": psat_kpa("EO", t) / psat_kpa("H2O", t), "H2O": 1.0}
        print(f"   alpha(EO/H2O) {a['EO']:.1f} at {t} K: Rmin {underwood(a, zf4, xd4, 1.0):.3f} (design reflux 1.0)")

    print("== 5. E104 (equipment E-204): sensible heat of the product, S31 313 K -> S32 283 K")
    cp = HeatCapacityLiquid(CASRN=CAS["EO"])
    m = streams["S31"]["flow"]["value"]
    for t_in in (313.15, 314.31):
        t_mean = (t_in + 283.15) / 2
        q = m * cp(t_mean) / 44.053 * (t_in - 283.15) / 3600
        print(f"   inlet {t_in} K: liquid cp {cp(t_mean):.1f} J/(mol K) at {t_mean:.0f} K -> {q:.0f} kW"
              f" (published Q14 - P5 = 390 kW)")
    cp_th = cp(298.15) / 44.053
    for label, kw in (("published 389.7 kW", 389.7), ("DWSIM 1125.31 kW", 1125.31)):
        cp_impl = kw / (m / 3600 * 30.0)
        print(f"   {label} over {m:.1f} kg/h and 30 K implies cp {cp_impl:.3f} kJ/(kg K) (thermo {cp_th:.3f}):"
              f" x{cp_impl / cp_th:.2f}")
    hv_eo = EnthalpyVaporization(CASRN=CAS["EO"])(313.15)
    print(f"   full condensation of the same flow at 313 K would be {m / 44.053 * 1e3 * hv_eo / 3.6e6:.0f} kW"
          " - DWSIM's figure is not condensation either")

    print("== 6. C105 concentrator (equipment C-203): latent heat of the condensate S33 (water at 373 K)")
    hvw = EnthalpyVaporization(CASRN=CAS["H2O"])(373.15)  # J/mol
    n = streams["S33"]["flow"]["value"] / 18.015
    print(f"   {streams['S33']['flow']['value']:.0f} kg/h x {hvw / 18.015:.0f} kJ/kg = {n * hvw / 3.6e3:.0f} kW of latent heat"
          f" (published Q13 1886 kW incl. subcooling to 318 K, Q4 1616 kW)")
    q_pub = 1615.6 - 1885.9
    c_s33 = x("S33")
    print(f"   published energy balance: Q4 - Q13 = {q_pub:.1f} kW; cooling {n:.1f} kmol/h of condensate from 403 to 318 K"
          f" = {-sensible_kw(c_s33, n, 318.15, 403.15):.1f} kW (they close)")
    # DWSIM's own product temperatures from the plant's `process simulate --check` of 2026-12-16
    s34 = x("S34")
    n34 = streams["S34"]["flow"]["value"] / mean_mw(s34)
    need = -(sensible_kw(c_s33, n, 373.13, 403.15) + sensible_kw(s34, n34, 392.00, 403.15))
    print(f"   DWSIM's product temperatures (S33 373.13 K, S34 392.00 K from a 403.15 K feed) require"
          f" Q_reb - Q_cond = {need:.0f} kW; DWSIM reports 2198.28 - 1873.89 = +324.4 kW: an inconsistency of"
          f" {324.4 - need:.0f} kW")

    print("== 7. E-201 (Q8): sensible heat of the rich absorbent S24 -> S25 (liquid heat capacities of thermo)")
    print("   NOT an independent check of the duty: Q8 is `calculated` by propagate from the same thermo liquid"
          " heat capacities by the same formula; this verifies propagate's arithmetic.")
    comp = x("S24")
    tot = streams["S24"]["flow"]["value"]
    q8 = sensible_kw(comp, tot / mean_mw(comp), 316.96, 388.15)
    print(f"   {q8:.0f} kW of sensible heat for the three condensables (the dissolved gases are below 0.1 mol%);"
          " published Q8 53694 kW")


if __name__ == "__main__":
    main()
