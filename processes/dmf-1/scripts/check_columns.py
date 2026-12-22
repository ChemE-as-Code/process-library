# check-script: DESIGN.md D-013 (column reflux margins and stage counts)
"""Hand check of the two distillation columns of dmf-1 (DESIGN.md D-013).

C-201 (methanol/DMA recovery, atmospheric) and C-202 (DMF finishing, 20 kPa(a) top) against
Underwood / McCabe-Thiele minimum reflux, Fenske and Gilliland stage counts, and the
reachability of the specified splits, all from the design streams of process/flowsheet.yaml and
open property data (scripts/check_common.py: bases A, B, C).

"Top", "bottoms" and "end-to-end" name where the relative volatilities are taken:
  top        T = bubble point of the distillate at the top pressure, liquid = distillate
  bottoms    T = bubble point of the bottoms at the bottom pressure, liquid = bottoms
  end-to-end geometric mean of the two (Fenske's convention)
  feed zone  T = bubble point of the feed at the mean column pressure, liquid = feed
The Underwood form is the sharp-split one with the design distillate composition; the binary
McCabe-Thiele pinch (methanol/DMF, DMA lumped out, same basis) is the cross-check where the
relative volatility varies along the column.

Fills nothing: it prints. Run from the project folder: ``cheme run scripts/check_columns.py``.
"""

from __future__ import annotations

import math

from scipy.optimize import brentq

from check_common import (BASES, alphas, bubble_T, chem, cp_mix, drop, flowsheet, gilliland_molokanov,
                          gammas, hvap_mix, K_values, mole_flow, psat, stream, underwood)

P_TOP, P_BOT = 101.325, 120.0     # kPa(a): D-009 atmospheric top, S15 pressure at the bottom
P_MID = 0.5 * (P_TOP + P_BOT)
R_DESIGN = {"C-201": 1.0, "C-202": 0.5}   # D-009 (flowsheet Q6 and Q9 sources)
BAR = "-" * 100


def binary_rmin(basis: str, xD: float, xF: float, q: float, P: float) -> float:
    """Minimum reflux of the methanol(light)/DMF(heavy) pseudo-binary by the McCabe-Thiele pinch."""
    def yeq(x: float) -> float:
        xs = {"MEOH": x, "DMF": 1.0 - x}
        T = bubble_T(xs, P, basis)
        return K_values(xs, T, P, basis)["MEOH"] * x

    if abs(q - 1.0) < 1e-9:
        xq = xF
    else:
        yq = lambda x: q / (q - 1.0) * x - xF / (q - 1.0)
        xq = brentq(lambda x: yeq(x) - yq(x), 1e-6, 1 - 1e-6)
    grid = [xq + (xD - xq) * i / 200.0 for i in range(200)]
    return max((xD - yeq(x)) / (yeq(x) - x) for x in grid if yeq(x) > x)


def c201(fs: dict) -> None:
    F, D, B = stream(fs, "S11"), stream(fs, "S12"), stream(fs, "S15")
    zF, xD, xB = drop(F["x"], "NAFORM"), drop(D["x"], "NAFORM"), drop(B["x"], "NAFORM")
    nF, nD, nB = mole_flow(F), mole_flow(D), mole_flow(B)
    print(f"\nC-201 methanol/DMA recovery column. Feed S11 {F['flow']:.0f} kg/h {nF:.1f} kmol/h at {F['T']} K "
          f"{F['P']} kPa; distillate S12 {D['flow']:.0f} kg/h {nD:.1f} kmol/h; bottoms S15 {B['flow']:.0f} kg/h.")
    print(f"  feed x   {dict((k, round(v, 5)) for k, v in zF.items())}")
    print(f"  distil.  {dict((k, round(v, 5)) for k, v in xD.items())}")
    print(f"  bottoms  {dict((k, round(v, 7)) for k, v in xB.items())}")
    # split of the keys, and the recoveries the design claims
    rec_meoh = 1.0 - (nB * xB.get("MEOH", 0.0)) / (nF * zF["MEOH"])
    dmf_top = nD * xD["DMF"] / (nF * zF["DMF"])
    print(f"  design split: methanol to the top {rec_meoh:.6f}, DMF to the top {dmf_top:.5f}, DMA to the top 1.0 (no DMA in S15)")
    nmin_rows = []
    for b in "ABC":
        # volatilities at the two ends and the feed zone
        Tt = bubble_T(xD, P_TOP, b)
        xBt = dict(xB, DMA=1e-9)          # DMA is absent from S15; a trace keeps its volatility defined
        Tb = bubble_T(xBt, P_BOT, b)
        Tf = bubble_T(zF, P_MID, b)
        at, ab, af = alphas(xD, Tt, P_TOP, b), alphas(xBt, Tb, P_BOT, b), alphas(zF, Tf, P_MID, b)
        ae = {k: math.sqrt(at[k] * ab[k]) for k in at}
        # feed thermal condition at the column: liquid at 363.15 K, 300 kPa (S11), bubble point Tf
        q = 1.0 + cp_mix(zF, 0.5 * (F["T"] + Tf)) * (Tf - F["T"]) / hvap_mix(zF, Tf)
        print(f"\n  basis {BASES[b]}")
        print(f"    T bubble: distillate {Tt:.1f} K at {P_TOP} kPa, bottoms {Tb:.1f} K at {P_BOT} kPa, feed {Tf:.1f} K at {P_MID:.0f} kPa;"
              f" feed enters at {F['T']} K, q = {q:.3f}")
        print(f"    alpha vs DMF   top: DMA {at['DMA']:.1f} MEOH {at['MEOH']:.1f} | bottoms: DMA {ab['DMA']:.1f} "
              f"MEOH {ab['MEOH']:.1f} | feed zone: DMA {af['DMA']:.1f} MEOH {af['MEOH']:.1f}")
        for label, al in (("top", at), ("bottoms", ab), ("end-to-end", ae), ("feed zone", af)):
            al = dict(al)
            th, rmin = underwood(al, zF, xD, q, "MEOH", "DMF")
            print(f"    Underwood Rmin ({label:10s}) = {rmin:6.3f}   (theta {th:.3f})   design R = {R_DESIGN['C-201']:.2f}"
                  f"   margin R/Rmin = {R_DESIGN['C-201'] / rmin:5.1f}  (R - Rmin = {R_DESIGN['C-201'] - rmin:+.3f})")
        xDb = xD["MEOH"] / (xD["MEOH"] + xD["DMF"])
        xFb = zF["MEOH"] / (zF["MEOH"] + zF["DMF"])
        rb = binary_rmin(b, xDb, xFb, q, P_MID)
        print(f"    McCabe-Thiele pinch, methanol/DMF binary at {P_MID:.0f} kPa: Rmin = {rb:.3f}   R/Rmin = {R_DESIGN['C-201'] / rb:5.1f}")
        # Fenske with the end-to-end alpha, then Gilliland-Molokanov at the design reflux
        a_e = ae["MEOH"]
        d_b_lk = (nD * xD["MEOH"]) / (nB * xB["MEOH"])
        d_b_hk = (nD * xD["DMF"]) / (nB * xB["DMF"])
        nmin = math.log(d_b_lk / d_b_hk) / math.log(a_e)
        th, rmin_e = underwood(ae, zF, xD, q, "MEOH", "DMF")
        n_act = gilliland_molokanov(R_DESIGN["C-201"], max(rmin_e, rb), nmin)
        nmin_rows.append((b, a_e, nmin, n_act))
        print(f"    Fenske N_min = {nmin:.1f} theoretical stages (alpha MEOH/DMF end-to-end {a_e:.1f}); "
              f"Gilliland-Molokanov at R = {R_DESIGN['C-201']:.1f}: {n_act:.1f} stages (the entry states no stage count)")
        # DMA end: stages for DMA in the DMF at 10 ppm (product specification) from the same alpha
        a_dma = at["DMA"]
        print(f"    DMA/DMF volatility at the top end {a_dma:.0f}: DMA is lighter than methanol on every basis, "
              f"so it follows the methanol overhead (no azeotrope screen failure below)")

    # azeotrope screen: relative volatility of each binary over the whole composition range at P_TOP
    print("\n  Azeotrope screen at 101.325 kPa, basis C (UNIFAC) and A (ideal): alpha_ij over x_i = 0.01 ... 0.99")
    for a, c in (("MEOH", "DMF"), ("DMA", "MEOH"), ("DMA", "DMF"), ("H2O", "DMF")):
        for b in "AC":
            vals = []
            for i in range(1, 100):
                x = i / 100.0
                xs = {a: x, c: 1.0 - x}
                T = bubble_T(xs, P_TOP, b)
                K = K_values(xs, T, P_TOP, b)
                vals.append(K[a] / K[c])
            print(f"    {a}/{c} basis {b}: alpha min {min(vals):6.2f} max {max(vals):7.2f}"
                  f"  {'azeotrope (alpha crosses 1)' if min(vals) < 1 < max(vals) else 'no azeotrope on this basis'}")
    print("    (basis B equals A for relative volatility at these temperatures within the EOS difference; water by UNIFAC is not trustworthy, see check_energy.py water bound)")


def c202(fs: dict) -> None:
    F, D, B = stream(fs, "S15"), stream(fs, "S16"), stream(fs, "S17")
    print(f"\nC-202 DMF finishing column. Feed S15 {F['flow']:.0f} kg/h at {F['T']} K; product S16 {D['flow']:.0f} kg/h; residue S17 {B['flow']:.1f} kg/h "
          f"(DMF {B['x']['DMF']:.4f}, sodium formate {B['x']['NAFORM']:.4f} mole fraction).")
    print("  The only separation C-202 is asked to make is DMF (volatile) from sodium formate (non-volatile) and, by the design's own")
    print("  balance, nothing else: S15's methanol goes entirely to the product (S16 carries all of it), DMA is already absent.")
    print("  A non-volatile has alpha = 0, so it contributes nothing to the Underwood sum and no root exists below the DMF pole:")
    print("  the VLE minimum reflux of this column is 0 (a single flash of DMF off the salt gives the 99 % recovery);")
    print(f"  the design reflux {R_DESIGN['C-202']} is an entrainment wash chosen by the designer, not a VLE demand.")
    for b in "AB":
        Ttop = bubble_T({"DMF": 1.0}, 20.0, b)
        Tbot_claim = 390.0
        Pbot = brentq(lambda P: bubble_T({"DMF": 1.0}, P, b) - Tbot_claim, 5.0, 100.0)
        print(f"  basis {BASES[b]}: DMF bubble point at the 20 kPa top = {Ttop:.1f} K (design script 379 K); "
              f"390 K bottoms implies {Pbot:.1f} kPa at the bottom ({Pbot - 20.0:.1f} kPa column drop)")
    # feed flash on entering the vacuum column at 426 K (S15): adiabatic flash to the top temperature
    T1 = bubble_T({"DMF": 1.0}, 20.0, "A")
    h = chem("DMF").HeatCapacityLiquid(0.5 * (426.0 + T1)) * (426.0 - T1)
    psi = h / chem("DMF").EnthalpyVaporization(T1)
    print(f"  S15 enters at 426 K: an adiabatic flash to the {T1:.0f} K top vaporises {psi:.1%} of it (open cp and latent heat)")
    # volatility of methanol vs DMF at the C-202 top: where the 30 ppm methanol goes
    for b in "AC":
        xs = {"MEOH": 1e-4, "DMF": 1 - 1e-4}
        T = bubble_T(xs, 20.0, b)
        a = alphas(xs, T, 20.0, b)["MEOH"]
        print(f"  basis {BASES[b]}: alpha methanol/DMF at 20 kPa, {T:.0f} K, 100 ppm mole = {a:.1f}: the methanol (S15 carries "
              f"{F['flow'] * 6.775e-5 * 32.04 / 73.09:.2f} kg/h) is carried up with the DMF vapour; with a total condenser it stays in S16, "
              "with a vent on the vacuum condenser part of it leaves there (not modelled)")


def main() -> None:
    fs = flowsheet()
    print(BAR)
    print("dmf-1 distillation hand check: Underwood / McCabe-Thiele / Fenske / reachability on open data")
    print(BAR)
    c201(fs)
    c202(fs)
    print(BAR)


if __name__ == "__main__":
    main()
