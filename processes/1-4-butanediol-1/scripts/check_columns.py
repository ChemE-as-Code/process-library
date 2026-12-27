"""Open-data checks of the columns and the evaporator of 1-4-butanediol-1 (DESIGN.md D-011).

Run: uv run --project <core> --extra props cheme run scripts/check_columns.py
(needs `thermo` and `chemicals`; no CI job runs it, library issue #1878).

It supplies no value to the flowsheet and reads only the flowsheet's own streams, the
materials and the packages' pure-component data (single facts as `thermo` 0.6.1 and `chemicals`
1.5.2 package them, library ADR 0037; no coefficient set is copied here). Three things per
column:

1. Underwood minimum reflux on three vapour-pressure bases, against the design's reflux:
   A  thermo's default method per component (what the design used for its bubble points);
   B  the Lee-Kesler corresponding-states correlation (Tc, Pc, omega as thermo has them);
   C  thermo's cubic-equation-of-state vapour pressure (what a Peng-Robinson package like
      DWSIM's sees).
   The root between the light and heavy key is the pinch. "top" is the rectifying-section
   equation with the specified distillate, "bottoms" the stripping-section equation with the
   specified residue converted to the same reflux, "end-to-end" the Fenske minimum number of
   stages of the key pair between the two products (total reflux).
2. Whether each specified split is reachable: the order of the recoveries must follow the order
   of the volatilities (a sharp split cannot send more of a less volatile species overhead).
   Where Raoult's law fails that test, thermo's UNIFAC activity coefficients are tried.
3. An energy balance round each column and the evaporator on an independent basis: temperature
   dependent liquid heat capacities and heats of vaporization from thermo, formation enthalpies
   cancelling (no reaction). The published reboiler (or steam) duty is compared with the one the
   published condenser and the stream temperatures require.

Every figure is arithmetic on open data or thermo's estimates; the acetal, propargyl alcohol and
butynediol are estimated compounds (ASSUMED in the entry), so a margin inside the spread of the
bases is not a finding.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import balance  # noqa: E402  (the entry's own duties, read-only here)

from thermo import Chemical  # noqa: E402
from thermo.unifac import UNIFAC  # noqa: E402

BASES = {"A default": None, "B Lee-Kesler": "LEE_KESLER_PSAT", "C cubic EOS": "EOS"}
SOLUTION_HEAT_HCHO = 62000.0  # J/mol, the entry's own ASSUMED heat of solution (balance.py)

fs, comps, streams = balance.load()
chem = {cid: Chemical(c["cas"]) for cid, c in comps.items()}


def kmol(sid):
    return balance.kmol(streams[sid], comps)


def psat(cid, T, basis):
    c = chem[cid]
    method = BASES[basis]
    if method is None:
        return c.VaporPressure(T)
    return c.VaporPressure.calculate(T, method)


def hvap(cid, T):
    h = chem[cid].EnthalpyVaporization(T)
    if cid == "HCHO":  # monomer vapour from the dissolved liquid: add the heat of solution
        h += SOLUTION_HEAT_HCHO
    return h


def hliq(flows, T):
    """kW above 298.15 K, liquid, temperature-dependent cp (no mixing effects)."""
    return sum(n * chem[c].HeatCapacityLiquid.T_dependent_property_integral(298.15, T)
               for c, n in flows.items()) / 3600.0


def hvap_mix(flows, T):
    n = sum(flows.values())
    return sum(f * hvap(c, T) for c, f in flows.items()) / n  # J/mol


def bubble_T(flows, P_kpa, basis, lo=250.0, hi=650.0):
    x = {c: f / sum(flows.values()) for c, f in flows.items()}
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if sum(x[c] * psat(c, mid, basis) for c in x) / 1000.0 > P_kpa:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def feed_q(flows, T_feed, P_kpa, basis):
    """q of the feed on entering at P_kpa: 1 - vapour fraction of its adiabatic flash (cp, hvap)."""
    Tb = bubble_T(flows, P_kpa, basis)
    if T_feed <= Tb:
        return 1.0, Tb
    cp = sum(n * chem[c].HeatCapacityLiquid(0.5 * (T_feed + Tb)) for c, n in flows.items())
    hv = sum(n * hvap(c, Tb) for c, n in flows.items())
    return 1.0 - cp * (T_feed - Tb) / hv, Tb


def underwood(alpha, F, D, B, q):
    """Roots between neighbouring alphas and Rmin of each, from the top and the bottoms equations."""
    ids = sorted(alpha, key=lambda c: -alpha[c])
    out = []
    Dt = sum(D.values())
    Ft = sum(F.values())
    for hi_c, lo_c in zip(ids[:-1], ids[1:]):
        a_hi, a_lo = alpha[hi_c], alpha[lo_c]
        if a_hi - a_lo < 1e-9:
            continue

        def f(th):
            return sum(alpha[c] * F[c] / Ft / (alpha[c] - th) for c in ids) - (1.0 - q)

        lo, hi = a_lo + 1e-9 * a_lo, a_hi - 1e-9 * a_hi
        flo, fhi = f(lo), f(hi)
        if flo * fhi > 0:
            continue
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if f(mid) * flo > 0:
                lo = mid
            else:
                hi = mid
        th = 0.5 * (lo + hi)
        v_top = sum(alpha[c] * D[c] / (alpha[c] - th) for c in ids)
        v_bot = -sum(alpha[c] * B[c] / (alpha[c] - th) for c in ids)  # stripping side, V' min
        out.append({"pair": f"{hi_c}/{lo_c}", "theta": th, "R_top": v_top / Dt - 1.0,
                    "R_bot": (v_bot + (1.0 - q) * Ft) / Dt - 1.0})
    return out


def order_violations(alpha, F, D):
    rec = {c: D[c] / F[c] for c in F if F[c] > 0}
    ids = sorted(rec, key=lambda c: -alpha[c])
    bad = []
    for i, c1 in enumerate(ids):
        for c2 in ids[i + 1:]:  # c2 less volatile than c1
            if rec[c2] > rec[c1] + 1e-6 and rec[c2] > 0.02:
                bad.append(f"{c2} (alpha {alpha[c2]:.2f}, top recovery {rec[c2]:.3f}) is less volatile than "
                           f"{c1} (alpha {alpha[c1]:.2f}, top recovery {rec[c1]:.3f})")
    return bad


COLUMNS = {
    # id: feed, distillate, residue, feed pressure kPa (column mean), design reflux, key pair
    "C101": dict(F="S10", D="S11", B="S12", P=125.0, T_feed=368.15, R=balance.C101_REFLUX,
                 T_top=balance.C101_T_TOP, keys=("CH3OH", "H2O")),
    "EV301": dict(F="S20", D="S21", B="S22", P=50.0, T_feed=421.15, R=0.0, T_top=balance.EV301_T_VAP,
                  keys=("H2O", "BDO")),
    "C301": dict(F="S22", D="S23", B="S24", P=22.5, T_feed=383.6, R=balance.C301_REFLUX,
                 T_top=balance.C301_T_TOP, keys=("NBUOH", "BDO")),
    "C302": dict(F="S24", D="S25", B="S27", P=6.5, T_feed=460.6, R=balance.C302_REFLUX,
                 T_top=421.3, keys=("BDO", "ACETAL")),
}


def column_flows(spec):
    F, D, B = kmol(spec["F"]), kmol(spec["D"]), kmol(spec["B"])
    ids = [c for c in F if F[c] > 1e-12 and not (spec is COLUMNS["C101"] and c == "HCHO")]
    ids = [c for c in ids if c in D or c in B]
    return ({c: F[c] for c in ids}, {c: D.get(c, 0.0) for c in ids}, {c: B.get(c, 0.0) for c in ids})


def underwood_report():
    print("=" * 100)
    print("1. Underwood minimum reflux (R = L/D) and reachability, per column and vapour-pressure basis")
    print("   HCHO is left out of C101 (monomer Raoult volatility is not the methylene glycol of the liquor).")
    for name, spec in COLUMNS.items():
        F, D, B = column_flows(spec)
        lk, hk = spec["keys"]
        print(f"\n{name}: feed {spec['F']} -> top {spec['D']} / bottoms {spec['B']}, mean pressure "
              f"{spec['P']} kPa(a), design reflux "
              f"{spec['R'] if spec['R'] else 'none stated'}; keys {lk}/{hk}")
        for basis in BASES:
            q, Tb = feed_q(F, spec["T_feed"], spec["P"], basis)
            Tref = 0.5 * (Tb + spec["T_top"])
            ps = {c: psat(c, Tref, basis) for c in F}
            alpha = {c: ps[c] / ps[hk] for c in F}
            bad = order_violations(alpha, F, D)
            roots = underwood(alpha, F, D, B, q)
            ab = ", ".join(f"{c} {alpha[c]:.3g}" for c in sorted(alpha, key=lambda c: -alpha[c]))
            print(f"  basis {basis}: bubble T of the feed {Tb:.1f} K, q {q:.3f}, at {Tref:.1f} K alpha vs {hk}: {ab}")
            if bad:
                for b in bad:
                    print(f"    SPLIT NOT REACHABLE on this basis (order of recoveries): {b}")
            for k, r in enumerate(roots):
                label = ("top pinch" if k == 0 else "bottoms pinch" if k == len(roots) - 1 else "intermediate")
                if r["pair"] == f"{lk}/{hk}":
                    label += " (key pair, end-to-end)"
                # the rectifying and stripping equations give one number at a common root (Underwood)
                top = r["R_top"]
                note = ""
                if spec["R"] and not bad:
                    note = f" -> design R {spec['R']:.2f}, margin {spec['R'] / top - 1.0:+.0%}"
                    if top < 0:
                        note = " (negative: no pinch limits this pair)"
                print(f"    root {r['pair']} [{label}] theta {r['theta']:.3f}: Rmin {top:.3f} "
                      f"(stripping-side form {r['R_bot']:.3f}){note}")
            # Fenske end-to-end, key pair
            if D[lk] > 0 and B[lk] > 0 and D[hk] > 0 and B[hk] > 0:
                nmin = math.log((D[lk] / D[hk]) / (B[lk] / B[hk])) / math.log(alpha[lk])
                print(f"    end-to-end: Fenske Nmin {nmin:.2f} stages for {lk}/{hk} (total reflux, alpha {alpha[lk]:.3g})")


def unifac_c101():
    print("=" * 100)
    print("2. C-101: can PA go overhead (95 %) with 15 % of the water? Raoult says no. UNIFAC (thermo, original")
    print("   groups) on the feed liquor without the formaldehyde, T of the feed bubble point at 130 kPa(a).")
    F = {c: n for c, n in kmol("S10").items() if c != "HCHO" and n > 0}
    tot = sum(F.values())
    x = [F[c] / tot for c in F]
    ids = list(F)
    for T in (370.0, 380.0, 388.0):
        G = UNIFAC.from_subgroups(T=T, xs=x, chemgroups=[chem[c].UNIFAC_groups for c in ids], version=0)
        g = dict(zip(ids, G.gammas()))
        K = {c: g[c] * chem[c].VaporPressure(T) / 130e3 for c in ids}
        print(f"  {T:.0f} K: " + ", ".join(f"{c} gamma {g[c]:.2f} K {K[c]:.3f}" for c in ids)
              + f"; K_PA/K_H2O {K['PA'] / K['H2O']:.2f} (Raoult {chem['PA'].VaporPressure(T) / chem['H2O'].VaporPressure(T):.2f})")
    # infinite dilution of PA in water and of water in PA at 373 K
    T = 373.15
    G = UNIFAC.from_subgroups(T=T, xs=[1e-6, 1 - 1e-6], chemgroups=[chem["PA"].UNIFAC_groups, chem["H2O"].UNIFAC_groups], version=0)
    g_inf = G.gammas()[0]
    print(f"  PA at infinite dilution in water, {T:.0f} K: gamma {g_inf:.1f}; alpha PA/water there "
          f"{g_inf * chem['PA'].VaporPressure(T) / chem['H2O'].VaporPressure(T):.2f}")
    # water-PA azeotrope search at 101.325 kPa by scanning x_PA
    best = None
    for i in range(1, 100):
        xp = i / 100.0
        for T in [x_ / 10.0 for x_ in range(3600, 3900, 2)]:
            G = UNIFAC.from_subgroups(T=T, xs=[xp, 1 - xp], chemgroups=[chem["PA"].UNIFAC_groups, chem["H2O"].UNIFAC_groups], version=0)
            gm = G.gammas()
            p = xp * gm[0] * chem["PA"].VaporPressure(T) + (1 - xp) * gm[1] * chem["H2O"].VaporPressure(T)
            if abs(p - 101325.0) < 1500.0:
                y = xp * gm[0] * chem["PA"].VaporPressure(T) / p
                if best is None or abs(y - xp) < best[0]:
                    best = (abs(y - xp), xp, T, y)
    if best and best[0] < 0.03:
        print(f"  UNIFAC puts a PA-water azeotrope near x_PA {best[1]:.2f}, {best[2]:.1f} K at 101 kPa (an estimate)")
    else:
        print("  UNIFAC finds no PA-water azeotrope at 101 kPa on this scan (an estimate)")


def energy_report():
    print("=" * 100)
    print("3. Energy balance round each column / the evaporator, independent basis (thermo cp(T), hvap(T)),")
    print("   against the published duties of scripts/balance.py. kW.")
    out = {}

    def cond(sid, R, T_top, T_out=None):
        d = kmol(sid)
        q = (1.0 + R) * sum(d.values()) * hvap_mix(d, T_top) / 3600.0
        if T_out is not None:
            q += hliq(d, T_top) - hliq(d, T_out)
        return q

    pub = {"Q3": 2459.4, "Q4": 2253.2, "Q5": 3908.2, "Q8": 5137.8, "Q9": 2267.0, "Q10": 1760.0,
           "Q11": 5045.7, "Q12": 5351.5}
    # C-101
    q4 = cond("S11", balance.C101_REFLUX, balance.C101_T_TOP, 323.15)
    q3 = q4 + hliq(kmol("S11"), 323.15) + hliq(kmol("S12"), 387.8) - hliq(kmol("S10"), 368.15)
    out["C-101"] = (("Q4 condenser", q4, pub["Q4"]), ("Q3 reboiler", q3, pub["Q3"]))
    # EV-301: vapour S21 at the rectifier top, condensed and cooled to 323.15 K (Q8); steam closes it
    d = kmol("S21")
    q8 = sum(d.values()) * hvap_mix(d, balance.EV301_T_VAP) / 3600.0 + hliq(d, balance.EV301_T_VAP) - hliq(d, 323.15)
    q5 = (sum(d.values()) * hvap_mix(d, balance.EV301_T_VAP) / 3600.0 + hliq(d, balance.EV301_T_VAP)
          + hliq(kmol("S22"), 383.6) - hliq(kmol("S20"), 421.15))
    out["EV-301"] = (("Q8 condenser", q8, pub["Q8"]), ("Q5 steam", q5, pub["Q5"]))
    # C-301
    q10 = cond("S23", balance.C301_REFLUX, balance.C301_T_TOP, 323.15)
    q9 = q10 + hliq(kmol("S23"), 323.15) + hliq(kmol("S24"), 460.6) - hliq(kmol("S22"), 383.6)
    out["C-301"] = (("Q10 condenser", q10, pub["Q10"]), ("Q9 reboiler", q9, pub["Q9"]))
    # C-302
    q12 = cond("S25", balance.C302_REFLUX, 421.3)
    q11 = q12 + hliq(kmol("S25"), 421.3) + hliq(kmol("S27"), 435.9) - hliq(kmol("S24"), 460.6)
    out["C-302"] = (("Q12 condenser", q12, pub["Q12"]), ("Q11 reboiler", q11, pub["Q11"]))
    for col, rows in out.items():
        for name, mine, published in rows:
            print(f"  {col} {name}: independent {mine:8.1f}, published {published:8.1f}, residual "
                  f"{published - mine:+8.1f} ({(published - mine) / mine:+.1%})")
    from chemicals.phase_change import Watson
    n_d = sum(kmol("S25").values())
    implied = pub["Q12"] * 3600.0 / ((1.0 + balance.C302_REFLUX) * n_d) / 1000.0
    meas = (balance.HF_GAS["BDO"] + 505300.0)
    print(f"  C-302 condenser: heat of vaporization of BDO at 421.3 K that the published Q12 implies {implied:.1f} kJ/mol; "
          f"thermo {chem['BDO'].EnthalpyVaporization(421.3) / 1000:.1f}; Watson scaling of the measured 298 K pair "
          f"({meas / 1000:.1f}) {Watson(421.3, meas, 298.15, chem['BDO'].Tc) / 1000:.1f}; thermo's liquid cp of BDO at 298 K "
          f"{chem['BDO'].HeatCapacityLiquid(298.15):.0f} (estimate) against the 200.1 J/(mol K) the entry uses (CRC)")
    # the arithmetic bound on the water removed
    water = kmol("S21")["H2O"] + kmol("S23")["H2O"]
    lat = water * chem["H2O"].EnthalpyVaporization(355.0) / 3600.0
    print(f"  water removed overhead of EV-301 and C-301: {water:.1f} kmol/h = {water * 18.015:.0f} kg/h; "
          f"its latent heat at 355 K alone {lat:.0f} kW against the steam to EV-301 and C-301's reboiler "
          f"{pub['Q5'] + pub['Q9']:.0f} kW (ratio {(pub['Q5'] + pub['Q9']) / lat:.2f})")
    # EV-301 has no reflux: what its own bound asks for
    D = kmol("S21")
    y_bdo = D["BDO"] / sum(D.values())
    S22 = kmol("S22")
    x = {c: n / sum(S22.values()) for c, n in S22.items()}
    Tb = balance.state(streams["S22"], "temperature")
    for basis in BASES:
        p_bdo = x["BDO"] * psat("BDO", Tb, basis)
        p_w = x["H2O"] * psat("H2O", Tb, basis)
        print(f"  EV-301 single stage (pot at {Tb} K, basis {basis}): BDO in the vapour {p_bdo / (p_bdo + p_w):.4f} "
              f"mole fraction of BDO+water, specified {y_bdo:.5f}: needs {p_bdo / (p_bdo + p_w) / y_bdo:.0f}-fold rectification")


def saturation_of_s25():
    print("=" * 100)
    print("4. Where the entry puts S25 (the product, 421.3 K at 5 kPa(a)): its bubble point on the three bases")
    F = {c: n for c, n in kmol("S25").items() if n > 1e-12}
    for basis in BASES:
        print(f"   basis {basis}: bubble point at 5 kPa {bubble_T(F, 5.0, basis):.1f} K "
              f"(the entry: 421.3 K, thermo default)")


if __name__ == "__main__":
    underwood_report()
    unifac_c101()
    energy_report()
    saturation_of_s25()
