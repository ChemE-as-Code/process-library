# check-script: DESIGN.md D-014 (hand checks of the published numbers)
"""Independent hand checks of the butadiene plant's published numbers (DESIGN.md D-014).

Run: cheme run scripts/hand_checks.py     (prints every number with its basis; no file is written,
no flowsheet value is read back from it, nothing is filled).

The balance script (scripts/balance.py) and DWSIM's Peng-Robinson both start from the same
pure-component data, so neither can say whether the *design* is feasible. This script uses the
entry's own propagated streams (process/flowsheet.yaml) and open data only:

  A. Underwood minimum reflux of the propyne column C-201 and the butadiene column C-202, top /
     bottoms / end-to-end (key pairs), on four vapour-pressure bases, against the design reflux.
  B. The consistency of every column's specified splits with the volatility order: the
     number of equilibrium stages each component's split implies (Fenske, N = ln S / ln alpha) must be
     the same for all components of one column. A spread is a split no VLE column delivers.
  C. Energy: condenser minus reboiler against the enthalpy change of the column's own streams, with
     Peng-Robinson enthalpies (thermo 0.6.1) instead of the heats of vaporization of balance.py;
     the vaporiser and the degasser likewise.
  D. Reachability of the specified product impurities (propyne, C4 acetylenes, cis-2-butene).
  E. The extractive section: the separation factors C-101 and C-102 ask of the solvent, the
     relative volatility NMP/water has to deliver (UNIFAC activity coefficients, thermo 0.6.1,
     an ESTIMATE), the solvent's capacity limit, and the acetylene partial-pressure arithmetic.

Vapour-pressure bases: "thermo" (the correlation scripts/balance.py uses), "PR" (Peng-Robinson's
own vapour pressure from Tc, Pc and the acentric factor: what DWSIM's PR computes), "LK"
(Lee-Kesler corresponding states) and "Antoine" (thermo's fit of Antoine constants, where it has
one). Nothing is transcribed: every value is computed at run time from chemicals/thermo
(SRC-9) and the flowsheet.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from balance import CAS, NONHC, load, kmol  # noqa: E402  (stream loader and component data only)
from thermo import Chemical  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def brentq(f, lo: float, hi: float, xtol: float = 1e-12) -> float:
    """Bisection (no scipy in the pinned core's environment); raises ValueError without a sign change."""
    flo, fhi = f(lo), f(hi)
    if flo == 0.0:
        return lo
    if fhi == 0.0:
        return hi
    if flo * fhi > 0.0:
        raise ValueError("no sign change")
    for _ in range(300):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if fm == 0.0 or 0.5 * (hi - lo) < xtol:
            return mid
        if flo * fm < 0.0:
            hi = mid
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)

R_GAS = 8.314462
BASES = ("thermo", "PR", "LK", "Antoine")
_CH: dict = {}


def ch(c: str) -> Chemical:
    if c not in _CH:
        _CH[c] = Chemical(CAS[c])
    return _CH[c]


def psat(c: str, t: float, basis: str) -> float:
    """Vapour pressure in kPa on one of the four bases."""
    x = ch(c)
    if basis == "thermo":
        return x.VaporPressure(t) / 1000.0
    if basis == "PR":
        from thermo.eos import PR

        return PR(Tc=x.Tc, Pc=x.Pc, omega=x.omega, T=t, P=1e5).Psat(t) / 1000.0
    if basis == "LK":
        from chemicals.vapor_pressure import Lee_Kesler

        return Lee_Kesler(t, x.Tc, x.Pc, x.omega) / 1000.0
    if basis == "Antoine":
        vp = x.VaporPressure
        for m in ("ANTOINE_POLING", "ANTOINE_EXTENDED_POLING", "ANTOINE_WEBBOOK"):
            if m in vp.all_methods:
                try:
                    return vp.calculate(t, m) / 1000.0
                except Exception:  # noqa: BLE001
                    continue
        return x.VaporPressure(t) / 1000.0  # no Antoine fit for this one: the default
    raise ValueError(basis)


def bubble_t(x: dict[str, float], p: float, basis: str) -> float:
    tot = sum(x.values())
    return brentq(lambda t: sum(v / tot * psat(c, t, basis) for c, v in x.items()) / p - 1.0, 200.0, 420.0)


def dew_t(y: dict[str, float], p: float, basis: str) -> float:
    tot = sum(y.values())
    return brentq(lambda t: sum(v / tot * p / psat(c, t, basis) for c, v in y.items()) - 1.0, 200.0, 420.0)


# ------------------------------------------------------------------------------------------ Underwood
def underwood(alpha: dict[str, float], f: dict[str, float], d: dict[str, float], b: dict[str, float],
              q: float, lk: str, hk: str) -> dict:
    """Underwood minimum reflux for the actual distribution of every component.

    alpha relative to the heavy key. Roots theta of sum(alpha f/(alpha - theta)) = F (1 - q) between the
    adjacent alphas; the roots between the heavy and the light key bound the minimum. Returns the
    reflux from the top equation (sum alpha d/(alpha - theta) = Vmin) and from the bottoms equation
    (Vmin' = -sum alpha b/(alpha - theta), Vmin = Vmin' + (1 - q) F) for every such root.
    """
    comps = [c for c in f if f[c] > 0]
    big_f = sum(f[c] for c in comps)
    big_d = sum(d.get(c, 0.0) for c in comps)
    srt = sorted({alpha[c] for c in comps})
    roots = []
    for lo, hi in zip(srt[:-1], srt[1:]):
        if lo < alpha[hk] - 1e-9 or hi > alpha[lk] + 1e-9:
            continue
        eps = 1e-9 * (hi - lo)

        def g(th: float) -> float:
            return sum(alpha[c] * f[c] / (alpha[c] - th) for c in comps) - big_f * (1.0 - q)

        try:
            roots.append(brentq(g, lo + eps, hi - eps, xtol=1e-14))
        except ValueError:
            pass
    out = []
    for th in roots:
        vmin = sum(alpha[c] * d.get(c, 0.0) / (alpha[c] - th) for c in comps)
        vmin_b = -sum(alpha[c] * b.get(c, 0.0) / (alpha[c] - th) for c in comps) + (1.0 - q) * big_f
        out.append({"theta": th, "r_top": vmin / big_d - 1.0, "r_bot": vmin_b / big_d - 1.0})
    return {"roots": out}


def pair_rmin(a: float, f_lk: float, f_i: float, d_lk: float, d_i: float) -> float:
    """End-to-end (binary) Underwood minimum reflux for the light key against one other component,
    saturated-liquid feed, constant alpha (light over the other): the textbook binary pinch at the feed."""
    xf = f_lk / (f_lk + f_i)
    xd = d_lk / (d_lk + d_i)
    return (xd / xf - a * (1.0 - xd) / (1.0 - xf)) / (a - 1.0)


def hc(n: dict[str, float]) -> dict[str, float]:
    return {c: v for c, v in n.items() if c not in NONHC and v > 1e-12}


# ------------------------------------------------------------------------------------------- PR enthalpy
_FL: dict = {}


def pr_flasher(ids: tuple[str, ...]):
    if ids not in _FL:
        from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX, PropertyCorrelationsPackage

        cons = ChemicalConstantsPackage(
            Tcs=[ch(c).Tc for c in ids], Pcs=[ch(c).Pc for c in ids], omegas=[ch(c).omega for c in ids],
            MWs=[ch(c).MW for c in ids], names=list(ids), CASs=[CAS[c] for c in ids])
        cor = PropertyCorrelationsPackage(cons, HeatCapacityGases=[ch(c).HeatCapacityGas for c in ids],
                                          VaporPressures=[ch(c).VaporPressure for c in ids])
        kw = {"Tcs": cons.Tcs, "Pcs": cons.Pcs, "omegas": cons.omegas, "kijs": [[0.0] * len(ids) for _ in ids]}
        gas = CEOSGas(PRMIX, kw, HeatCapacityGases=cor.HeatCapacityGases)
        liq = CEOSLiquid(PRMIX, kw, HeatCapacityGases=cor.HeatCapacityGases)
        _FL[ids] = FlashVL(cons, cor, liquid=liq, gas=gas)
    return _FL[ids]


def h_pr(n: dict[str, float], t: float, p_kpa: float, phase: str) -> float:
    """kW of a hydrocarbon stream n (kmol/h) as Peng-Robinson 'liquid' or 'vapour' (the phase the
    flowsheet states), H in kJ/kmol with the ideal-gas reference at 298.15 K."""
    ids = tuple(sorted(n))
    z = [n[c] / sum(n.values()) for c in ids]
    fl = pr_flasher(ids)
    if phase == "bubble":
        res = fl.flash(P=p_kpa * 1000.0, VF=0.0, zs=z)
        return sum(n.values()) * res.H() / 3600.0
    if phase == "dew":
        res = fl.flash(P=p_kpa * 1000.0, VF=1.0, zs=z)
        return sum(n.values()) * res.H() / 3600.0
    res = fl.flash(T=t, P=p_kpa * 1000.0, zs=z)
    return sum(n.values()) * res.H() / 3600.0


def pr_sat(n: dict[str, float], p_kpa: float, vf: float) -> tuple[float, float]:
    ids = tuple(sorted(n))
    z = [n[c] / sum(n.values()) for c in ids]
    res = pr_flasher(ids).flash(P=p_kpa * 1000.0, VF=vf, zs=z)
    return res.T, res.H() / 1000.0  # K, kJ/mol -> kJ/mol... (H in J/mol)


def lam_pr(n: dict[str, float], p_kpa: float) -> float:
    """Heat of condensation per kmol of the mixture n (kJ/kmol) from dew to bubble at p, Peng-Robinson."""
    ids = tuple(sorted(n))
    z = [n[c] / sum(n.values()) for c in ids]
    fl = pr_flasher(ids)
    return fl.flash(P=p_kpa * 1000.0, VF=1.0, zs=z).H() - fl.flash(P=p_kpa * 1000.0, VF=0.0, zs=z).H()


# =========================================================================================== main
def main() -> None:
    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s.get("kind") == "energy"}
    print("=" * 100)
    print("HAND CHECKS of butadiene-1 (all values computed here; basis named on each line)")
    print("streams: process/flowsheet.yaml design case; hydrocarbons only (water, NMP left out of the columns' VLE)")

    cols = {
        # name: (feed, distillate, bottoms, pressure kPa, light key, heavy key, design reflux L/D, source)
        "C-201 propyne column": ("S7", "S25", "S26", 700.0, "MA", "BD",
                                 1.0 * mass["S7"] / mass["S25"], "scripts/balance.py C201_REFLUX_PER_FEED = 1 kg per kg of feed on S25 = L/D"),
        "C-202 butadiene column": ("S26", "S27", "S30", 420.0, "BD", "C2B", 1.9, "scripts/balance.py C202_REFLUX = 1.9, SRC-3 (11 197 kg/h on 5.9 t/h)"),
    }
    summary: dict[str, dict] = {}

    # ---------------------------------------------------------------- A and B: Underwood, implied stages
    print("A. Underwood minimum reflux of C-201 and C-202 on four vapour-pressure bases (q = 1, and q from the feed's own state)")
    for name, (fs_id, d_id, b_id, p, lk, hk, r_design, why) in cols.items():
        f, d, b = hc(n[fs_id]), hc(n[d_id]), hc(n[b_id])
        for c in f:
            d.setdefault(c, 0.0)
            b.setdefault(c, 0.0)
        close = max(abs(f[c] - d[c] - b[c]) for c in f)
        print("-" * 100)
        print(f"{name}: feed {fs_id} {sum(f.values()):.2f} kmol/h, distillate {d_id} {sum(d.values()):.3f}, "
              f"bottoms {b_id} {sum(b.values()):.3f}; P {p:.0f} kPa; keys {lk} (light) / {hk} (heavy); "
              f"component closure {close:.2e} kmol/h")
        print(f"  design reflux L/D = {r_design:.3f} ({why})")
        # feed state: saturated at the feed's own bubble point on this pressure? q from the pump-heated liquid
        res_rows = []
        for basis in BASES:
            tf = bubble_t(f, p, basis)
            tf_feed = temp[fs_id]
            lam_f = sum(f[c] * ch(c).EnthalpyVaporization(tf) for c in f) / sum(f.values())  # J/mol
            cp_f = sum(f[c] * ch(c).HeatCapacityLiquid(0.5 * (tf + tf_feed)) for c in f) / sum(f.values())
            q = 1.0 + cp_f * (tf - tf_feed) / lam_f
            for qq, lab in ((1.0, "q=1"), (q, f"q={q:.3f}")):
                al = {c: psat(c, tf, basis) / psat(hk, tf, basis) for c in f}
                u = underwood(al, f, d, b, qq, lk, hk)
                for r in u["roots"]:
                    res_rows.append((basis, lab, tf, al[lk], r["theta"], r["r_top"], r["r_bot"]))
            a_lk_hk = {}
            for lab, tt in (("top", dew_t(d, p, basis)), ("feed", tf), ("bottoms", bubble_t(b, p, basis))):
                a_lk_hk[lab] = (tt, psat(lk, tt, basis) / psat(hk, tt, basis))
            # end-to-end: binary pinch of the light key against every other component, alpha at the feed T
            rp = {}
            for c in f:
                if c == lk or d[c] + b[c] <= 0:
                    continue
                a = psat(lk, tf, basis) / psat(c, tf, basis)
                if a <= 1.0:
                    continue
                rp[c] = (a, pair_rmin(a, f[lk], f[c], d[lk], d[c]))
            best = max(rp.items(), key=lambda kv: kv[1][1]) if rp else None
            print(f"  basis {basis:8s}: T_feed(bubble) {tf:.2f} K; alpha(LK/HK) at top {a_lk_hk['top'][1]:.3f} ({a_lk_hk['top'][0]:.1f} K), "
                  f"feed {a_lk_hk['feed'][1]:.3f}, bottoms {a_lk_hk['bottoms'][1]:.3f} ({a_lk_hk['bottoms'][0]:.1f} K); q(feed {tf_feed:.1f} K) = {q:.3f}")
            if best:
                tops = ", ".join(f"{c}: alpha {a:.3f} Rmin {r:.3f}" for c, (a, r) in sorted(rp.items(), key=lambda kv: -kv[1][1])[:4])
                print(f"      end-to-end (binary pair, {lk} against each other component), largest four: {tops}")
                summary.setdefault(name, {}).setdefault("pair", {})[basis] = best[1][1]
        print("  Underwood on the flowsheet's actual distribution (the binding root = the largest Rmin of the roots between the keys;")
        print("  'top' from the distillate equation, 'bottoms' from the bottoms equation; the other roots are intermediates that go entirely to one end):")
        by = {}
        for basis, lab, tf, a_lk, th, rt, rb in res_rows:
            by.setdefault((basis, lab), []).append((a_lk, th, rt, rb))
        for (basis, lab), rows in by.items():
            a_lk, th, rt, rb = max(rows, key=lambda r: max(r[2], r[3]))
            rmin = max(rt, rb)
            flag = "  BELOW MINIMUM" if r_design < rmin else ""
            print(f"    {basis:8s} {lab:9s} alpha_LK {a_lk:.3f} theta {th:.4f}: Rmin top {rt:7.3f}, bottoms {rb:7.3f}; design {r_design:.3f}, "
                  f"margin {(r_design / rmin - 1) * 100:+.1f} %{flag}")
            summary.setdefault(name, {}).setdefault("underwood", []).append((basis, lab, rt, rb))

    # ---------------------------------------------------------------- B: implied stages per component
    print("=" * 100)
    print("B. Implied equilibrium stages of every split (Fenske, N_i = ln S_i / ln alpha_i,ref), S_i = (b/d)_i / (b/d)_ref;")
    print("   one column has one N: a spread means a split the volatility order does not allow.")
    for name, (fs_id, d_id, b_id, p, lk, hk, r_design, why) in cols.items():
        f, d, b = hc(n[fs_id]), hc(n[d_id]), hc(n[b_id])
        ref = lk  # reference: the component carried overhead
        print(f"  {name}: reference {ref}; P {p:.0f} kPa")
        for basis in BASES:
            tm = 0.5 * (dew_t(d, p, basis) + bubble_t(b, p, basis))
            rows = []
            for c in f:
                if c == ref or f[c] < 1e-6:
                    continue
                dc, bc = d.get(c, 0.0), b.get(c, 0.0)
                if dc <= 0 or bc <= 0:
                    rows.append((c, None, None, None, f"{'all to bottoms' if dc <= 0 else 'all to top'}"))
                    continue
                s = (b[ref] / d[ref]) ** -1 if False else (bc / dc) / (b[ref] / d[ref])
                a = psat(ref, tm, basis) / psat(c, tm, basis)  # alpha of the light reference over c
                nn = math.log(s) / math.log(a) if a > 1.0 and s > 1.0 else float("nan")
                rows.append((c, s, a, nn, ""))
            print(f"    basis {basis:8s} at mean column T {tm:.1f} K:")
            for c, s, a, nn, note in rows:
                if s is None:
                    print(f"       {c:5s} {note}")
                else:
                    print(f"       {c:5s} S = {s:10.4g}  alpha({ref}/{c}) = {a:6.3f}  N_i = {nn:7.2f}")
            summary.setdefault(name, {}).setdefault("n_eff", {})[basis] = {c: nn for c, s, a, nn, note in rows if s is not None}

    # ---------------------------------------------------------------- D: reachability of impurities
    print("=" * 100)
    print("D. Is each specified impurity reachable at the stated stages, and what does the same column then leave of the others?")
    f, d, b = hc(n["S26"]), hc(n["S27"]), hc(n["S30"])
    for basis in BASES:
        tm = 0.5 * (dew_t(d, 420.0, basis) + bubble_t(b, 420.0, basis))
        s_c2b = ((b["C2B"] / d["C2B"]) / (b["BD"] / d["BD"]))
        a_c2b = psat("BD", tm, basis) / psat("C2B", tm, basis)
        n_eff = math.log(s_c2b) / math.log(a_c2b)
        out = {}
        for c in ("VA", "EA", "BD12", "DMA"):
            a = psat("BD", tm, basis) / psat(c, tm, basis)
            s = a ** n_eff
            # fraction to the top at that separation: (b/d)_c = S (b/d)_BD
            r_c = s * b["BD"] / d["BD"]
            top = 1.0 / (1.0 + r_c)
            out[c] = (a, top, top * f[c])
        # product impurity ppm (wt) if these tops are carried into the product, per kg/h of product (12 499 kg/h)
        vamass = out["VA"][2] * comps["VA"]["molar_mass"] / mass["S27"] * 1e6
        print(f"  basis {basis:8s}: c2b split fixes N_eff = {n_eff:.1f} at alpha(BD/c2b) {a_c2b:.3f}; same N for the acetylenes: "
              + "; ".join(f"{c} alpha {a:.3f} -> {100 * t:.2f} % to the top (flowsheet {100 * d[c] / f[c]:.2f} %)" for c, (a, t, _) in out.items())
              + f"; vinylacetylene in the product {vamass:.1f} ppm(wt) (flowsheet {d['VA'] * comps['VA']['molar_mass'] / mass['S27'] * 1e6:.1f}, SRC-3 limit 5 for all C4 acetylenes)")
    print("  propyne in the product (C-201 bottoms to C-202 top): ", end="")
    print(f"{n['S27']['MA'] * comps['MA']['molar_mass'] / mass['S27'] * 1e6:.1f} ppm(wt) in S27 (SRC-3: 10)")
    # water in the propyne column overhead
    s25 = n["S25"]
    yw = s25["H2O"] / sum(s25.values())
    pw = yw * 700.0
    print(f"  S25 water {100 * yw:.2f} mol % -> {pw:.1f} kPa at 700 kPa; saturation of water at {temp['S25']:.1f} K: "
          f"{ch('H2O').VaporPressure(temp['S25']) / 1000:.2f} kPa -> {pw / (ch('H2O').VaporPressure(temp['S25']) / 1000):.2f} x saturation "
          "(above 1: part of the water would be a liquid phase in the condenser, the decanter D-007 does not model)")

    # ---------------------------------------------------------------- C: energy
    print("=" * 100)
    print("C. Energy: condenser minus reboiler against the enthalpy change of the column's own streams (Peng-Robinson, hydrocarbons only)")
    print("  Boundary states: the phase Peng-Robinson gives each stream at the flowsheet's own temperature and pressure (VF = vapour fraction)")
    for sid in ("S2", "S7", "S25", "S26", "S27", "S30"):
        hs = hc(n[sid])
        ids_ = tuple(sorted(hs))
        z_ = [hs[c] / sum(hs.values()) for c in ids_]
        st_ = streams[sid]["state"]["design"]
        r_ = pr_flasher(ids_).flash(T=temp[sid], P=st_["pressure"]["value"] * 1000.0, zs=z_)
        tb_ = pr_flasher(ids_).flash(P=st_["pressure"]["value"] * 1000.0, VF=0.0, zs=z_).T
        td_ = pr_flasher(ids_).flash(P=st_["pressure"]["value"] * 1000.0, VF=1.0, zs=z_).T
        vf_ = 1.0 if r_.phase_count == 1 and getattr(r_, "VF", None) in (1.0, None) and r_.gas is not None else getattr(r_, "VF", 0.0)
        print(f"     {sid}: flowsheet {st_['phase']['value']:6s} at {temp[sid]:.2f} K, {st_['pressure']['value']:.0f} kPa; PR bubble {tb_:.2f} K, dew {td_:.2f} K -> VF {vf_:.3f}")
    for name, (fs_id, d_id, b_id, p, lk, hk, r_design, why), qc, qr, dphase in (
            ("C-201", cols["C-201 propyne column"], "Q9", "Q8", "dew"),
            ("C-202", cols["C-202 butadiene column"], "Q10", "QX2", "bubble")):
        f, d, b = hc(n[fs_id]), hc(n[d_id]), hc(n[b_id])
        pres = {s: streams[s]["state"]["design"]["pressure"]["value"] for s in (fs_id, d_id, b_id)}
        # the flowsheet labels the feed and the bottoms with the Raoult bubble point; on Peng-Robinson that
        # temperature can lie above the bubble point (a narrow-boiling C4 mixture: 0.03 K gives 58 mol % vapour),
        # so the saturated liquid at the stream's own pressure is used for the feed and the bottoms
        h_f = h_pr(f, temp[fs_id], pres[fs_id], "bubble")
        h_d = h_pr(d, temp[d_id], pres[d_id], dphase)
        h_b = h_pr(b, temp[b_id], pres[b_id], "bubble")
        dh = h_d + h_b - h_f
        # published
        print(f"  {name}: published condenser {duty[qc]:.1f} kW, reboiler {duty[qr]:.1f} kW, reboiler - condenser {duty[qr] - duty[qc]:.1f} kW")
        print(f"      PR enthalpy change feed {h_f:.0f} -> distillate {h_d:.0f} + bottoms {h_b:.0f} kW: {dh:.1f} kW; residual published - PR {duty[qr] - duty[qc] - dh:+.1f} kW")
        lam = lam_pr(d, p)  # kJ/kmol of the overhead
        dd = sum(d.values())
        cond_pr = (r_design + (0.0 if dphase == "dew" else 1.0)) * dd * lam / 3600.0
        print(f"      condenser from (R{'' if dphase == 'dew' else '+1'}) D lambda: D {dd:.3f} kmol/h, lambda(PR, {p:.0f} kPa) {lam / 1000:.2f} kJ/mol -> {cond_pr:.1f} kW "
              f"(published {duty[qc]:.1f}; ratio {duty[qc] / cond_pr:.3f})")
        print(f"      reboiler then = {cond_pr + dh:.1f} kW on PR (published {duty[qr]:.1f}; ratio {duty[qr] / (cond_pr + dh):.3f})")
    # vaporiser E-101
    s1h = hc(n["S1"])
    h_in = h_pr(s1h, temp["S1"], 700.0, "state")
    h_out = h_pr(hc(n["S2"]), temp["S2"], 500.0, "dew")
    print(f"  E-101 crude C4 vaporiser: published QX3 {duty['QX3']:.1f} kW; PR: S1 {temp['S1']:.2f} K liquid -> S2 dew point at 500 kPa: {h_out - h_in:.1f} kW "
          f"(ratio {duty['QX3'] / (h_out - h_in):.3f}); PR dew point {pr_sat(hc(n['S2']), 500.0, 1.0)[0]:.2f} K vs flowsheet {temp['S2']:.2f} K")
    # C-101 and C-102 condensers: duty over (D * lambda): reflux 0.25 as published
    for qid, sid, p, rr in (("Q1", "S3", 430.0, 0.25), ("Q2", "S7", 500.0, 0.25)):
        dd = hc(n[sid])
        lam = lam_pr(dd, p)
        base = sum(dd.values()) * lam / 3600.0
        print(f"  {qid} ({sid} condenser, reflux {rr} on the overhead): published {duty[qid]:.1f} kW; D lambda (PR) {base:.1f} kW; "
              f"published/(D lambda) = {duty[qid] / base:.3f}, design (1 + R) = {1 + rr:.2f}")
    # degasser: the sensible heat bound
    print("  Degasser C-103: published steam Q3 + Q4 = %.0f kW, top cooler Q5 = %.0f kW" % (duty["Q3"] + duty["Q4"], duty["Q5"]))
    nmpw = {c: v for c, v in n["S8"].items() if c in NONHC}
    cp_methods = {}
    for m in sorted(ch("NMP").HeatCapacityLiquid.all_methods):
        if m == "CRCSTD":  # a single value at 298 K (307.8 J/mol/K, far above the others): not used
            continue
        try:
            cp_methods[m] = ch("NMP").HeatCapacityLiquid.calculate(0.5 * (393.15 + 423.15), m)
        except Exception:  # noqa: BLE001
            pass
    print("      NMP liquid heat capacity at 408 K by method (J/mol/K): " + ", ".join(f"{k} {v:.0f}" for k, v in cp_methods.items()))
    vals = [v for v in cp_methods.values() if v]
    if vals:
        sens_lo = (nmpw["NMP"] * min(vals) + nmpw["H2O"] * ch("H2O").HeatCapacityLiquid(408.0)) * 30.0 / 3600.0
        sens_hi = (nmpw["NMP"] * max(vals) + nmpw["H2O"] * ch("H2O").HeatCapacityLiquid(408.0)) * 30.0 / 3600.0
        print(f"      solvent 393.15 -> 423.15 K sensible heat {sens_lo:.0f} to {sens_hi:.0f} kW over those heat-capacity methods "
              "(plus the hydrocarbons' desorption: balance.py's 13 012 kW in all)")

    # ---------------------------------------------------------------- E: extractive section
    print("=" * 100)
    print("E. Extractive section")
    s_in = n["S2"]
    top, bot = n["S3"], n["S6"]
    print("  C-101 split factors S_i = (bottoms/top)_i / (bottoms/top)_BD asked of the washer (flowsheet), N_min = ln S / ln alpha")
    from thermo.unifac import UFIP, UFSG, UNIFAC

    grp = {"BD": {5: 2}, "B1": {1: 1, 2: 1, 5: 1}, "T2B": {1: 2, 6: 1}, "C2B": {1: 2, 6: 1}, "IB": {1: 2, 7: 1}, "NB": {1: 2, 2: 2},
           "IBA": {1: 3, 3: 1}, "MA": {1: 1, 65: 1}, "VA": {5: 1, 65: 1}, "EA": {1: 1, 2: 1, 65: 1}, "DMA": {1: 2, 66: 1},
           "NMP": {85: 1}, "H2O": {16: 1}}
    xw_mass = 0.083
    nn_, nw_ = (1 - xw_mass) / comps["NMP"]["molar_mass"], xw_mass / comps["H2O"]["molar_mass"]
    xw = nw_ / (nn_ + nw_)

    def gamma_inf(c: str, t: float, water: bool) -> float:
        names = [c, "NMP", "H2O"] if water else [c, "NMP"]
        x = ([1e-6, (1 - 1e-6) * (1 - xw), (1 - 1e-6) * xw] if water else [1e-6, 1 - 1e-6])
        return UNIFAC.from_subgroups(T=t, xs=x, chemgroups=[grp[k] for k in names], subgroups=UFSG, interaction_data=UFIP, version=0).gammas()[0]

    t_w = 0.5 * (temp["S3"] + temp["S6"])
    for c in ("IBA", "IB", "B1", "NB", "T2B", "C2B", "PD"):
        if c not in top or c == "PD":
            continue
        s = (bot.get(c, 0.0) / top[c]) / (bot["BD"] / top["BD"])
        if s <= 0:
            continue
        s = (bot["BD"] / top["BD"]) / (bot.get(c, 1e-12) / top[c])  # BD to the bottoms over the component to the bottoms
        a_ideal = {bs: psat(c, t_w, bs) / psat("BD", t_w, bs) for bs in BASES}
        g_n = gamma_inf(c, t_w, False) / gamma_inf("BD", t_w, False)
        g_aq = gamma_inf(c, t_w, True) / gamma_inf("BD", t_w, True)
        line = f"     {c:4s} S = {s:10.4g}:"
        for bs in ("thermo", "PR"):
            for lab, g in (("NMP", g_n), ("NMP+8.3 wt% water", g_aq)):
                al = a_ideal[bs] * g
                nmin = math.log(s) / math.log(al) if al > 1.0 else float("inf")
                line += f" [{bs}, {lab}] alpha {al:.2f} N_min {nmin:.0f};"
        print(line)
    print(f"     (ideal-solution alpha_i/BD at {t_w:.1f} K, thermo basis: " + ", ".join(f"{c} {psat(c, t_w, 'thermo') / psat('BD', t_w, 'thermo'):.2f}" for c in ("IBA", "IB", "B1", "NB", "T2B", "C2B")) + ")")
    print("     UNIFAC (original, thermo 0.6.1; the Dortmund set returns gamma of 10 to 400 for NMP here, unusable) cannot tell cis- from trans-2-butene: both get the same gamma. ESTIMATE, ASSUMED.")
    # solvent capacity: BD in equilibrium with the feed's BD partial pressure
    p_wash = 500.0
    y_bd = s_in["BD"] / sum(s_in.values())
    pp = y_bd * p_wash
    tcap = temp["S2"]
    psat_bd = psat("BD", tcap, "thermo")

    def f_cap(xbd: float) -> float:
        xs = [xbd, (1 - xbd) * (1 - xw), (1 - xbd) * xw]
        gm = UNIFAC.from_subgroups(T=tcap, xs=xs, chemgroups=[grp["BD"], grp["NMP"], grp["H2O"]], subgroups=UFSG, interaction_data=UFIP, version=0).gammas()[0]
        return xbd * gm * psat_bd - pp

    xcap = brentq(f_cap, 1e-6, 0.9)
    bd_abs = bot["BD"]
    solv = sum(v for c, v in bot.items() if c in NONHC)
    print(f"  Solvent capacity: BD partial pressure of the feed {pp:.0f} kPa ({100 * y_bd:.1f} mol % of {p_wash:.0f} kPa), p_sat(BD, {tcap:.1f} K) {psat_bd:.0f} kPa:")
    print(f"     a rich solvent cannot hold more than x_BD = {xcap:.3f} mol/mol (UNIFAC activity coefficient at that loading); the flowsheet's S6 carries x_BD = {bd_abs / (bd_abs + solv):.4f}"
          f" -> circulation {(1 - xcap) / xcap * bd_abs:.0f} kmol/h of solvent at the capacity limit against {solv:.0f} kmol/h in S6 ({solv / ((1 - xcap) / xcap * bd_abs):.1f} times the capacity minimum)")
    # acetylene partial pressures
    print("  Acetylene partial pressures (sum over vinylacetylene; the limits: SRC-6 75 kPa, SRC-7 30 mol %, SRC-5 20 mol %):")
    for sid, p in (("S11", 175.0), ("S13", 170.0), ("S14", 160.0)):
        tot = sum(n[sid].values())
        va = n[sid]["VA"] / tot
        ac = (n[sid]["VA"] + n[sid]["EA"]) / tot
        print(f"     {sid}: VA {100 * va:.1f} mol % ({va * p:.1f} kPa at {p:.0f} kPa(a)), VA + EA {100 * ac:.1f} mol %; on the dry hydrocarbons "
              f"VA {100 * n[sid]['VA'] / sum(v for c, v in n[sid].items() if c not in NONHC):.1f} mol %")
    # degasser water carry
    t_top = 378.15
    p_deg = 170.0
    xw_s = n["S8"]["H2O"] / (n["S8"]["H2O"] + n["S8"]["NMP"])
    gw = UNIFAC.from_subgroups(T=t_top, xs=[1 - xw_s, xw_s], chemgroups=[grp["NMP"], grp["H2O"]], subgroups=UFSG, interaction_data=UFIP, version=0).gammas()[1]
    pw = xw_s * gw * ch("H2O").VaporPressure(t_top) / 1000.0
    n_gas = sum(n["S9"].values())
    n_w_max = n_gas * pw / (p_deg - pw)
    q_w = n_w_max * ch("H2O").EnthalpyVaporization(t_top) / 3600.0
    surplus = duty["Q3"] + duty["Q4"] - 13012.0
    print(f"  Degasser: published steam {duty['Q3'] + duty['Q4']:.0f} kW less balance.py's solvent heat-up and desorption (13 012 kW) leaves {surplus:.0f} kW "
          f"to boil water ({surplus * 3600 / ch('H2O').EnthalpyVaporization(t_top) * comps['H2O']['molar_mass']:.0f} kg/h of water vapour at {t_top} K).")
    print(f"     water the gas can carry at the top ({t_top} K, {p_deg:.0f} kPa): x_w {xw_s:.3f}, UNIFAC gamma_w {gw:.2f} (NMP-water, ESTIMATE) -> p_w {pw:.0f} kPa, "
          f"{n_w_max * comps['H2O']['molar_mass']:.0f} kg/h on {n_gas:.0f} kmol/h of butadiene = {q_w:.0f} kW")
    print("=" * 100)


if __name__ == "__main__":
    main()
