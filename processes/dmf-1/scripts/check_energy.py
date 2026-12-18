# check-script: DESIGN.md D-013 (duty residuals, condensers, reactor cooler)
"""Hand check of the dmf-1 duties and a few published figures against open data (DESIGN.md D-013).

For each unit with a duty in process/flowsheet.yaml (Q1 ... Q11): does the published
reboiler-minus-condenser equal the enthalpy change its own stream temperatures require; is the
condenser what (R+1) x D x latent heat gives; does the reactor cooler follow from the heats of
formation of the phases the streams are actually in. Also the vent organics (D-008), the
methanol balance (purge fraction, D-009) and a bound on water in the closed methanol recycle
(a question the dry model cannot answer; the numbers use the entry's own water limits).

Open data only (scripts/check_common.py): chemicals/thermo correlations for vapour pressure,
liquid and ideal-gas heat capacity, latent heat, liquid density, and heats of formation
(chemicals Hfg/Hfl). Liquid enthalpies are ideal mixtures (no heat of mixing); stated residuals
are therefore of the order of the neglected heat of mixing and cp uncertainty.

Fills nothing. Run from the project folder: ``cheme run scripts/check_energy.py``.
"""

from __future__ import annotations

import math

from chemicals import Hfg, Hfl

from check_common import (BASES, bubble_T, chem, cp_mix, drop, flowsheet, gammas, h_liq, hvap_mix,
                          K_values, materials, mole_flow, mw_mix, psat, R_GAS, stream)

BAR = "-" * 100


def duty(fs: dict, qid: str) -> float:
    return next(s for s in fs["streams"] if s["id"] == qid)["state"]["design"]["duty"]["value"]


def verdict(res_kw: float, ref_kw: float, tol: float = 0.05) -> str:
    f = abs(res_kw) / abs(ref_kw)
    return "within 5 %" if f <= tol else f"NOT within 5 % ({f:.0%})"


def columns(fs: dict) -> None:
    print("\n1. Column and condenser energy balances (liquid streams at their own flowsheet temperatures)")
    Q6, Q7, Q9, Q10 = (duty(fs, q) for q in ("Q6", "Q7", "Q9", "Q10"))
    # C-201
    F, D, B = stream(fs, "S11"), stream(fs, "S12"), stream(fs, "S15")
    xF, xD, xB = drop(F["x"], "NAFORM"), drop(D["x"], "NAFORM"), drop(B["x"], "NAFORM")
    nF, nD, nB = mole_flow(F), mole_flow(D), mole_flow(B)
    hF, hD, hB = (h_liq(x, s["T"]) for x, s in ((xF, F), (xD, D), (xB, B)))
    need = (nD * hD + nB * hB - nF * hF) / 3600.0
    pub = Q6 - Q7
    print(f"  C-201: published Q6 - Q7 = {Q6:.0f} - {Q7:.0f} = {pub:.0f} kW; the streams (F {F['T']} K, D {D['T']} K, B {B['T']} K) require "
          f"{need:.0f} kW; residual {pub - need:+.0f} kW = {(pub - need) / Q6:.1%} of the reboiler ({verdict(pub - need, Q6)}).")
    Ttop = bubble_T(xD, 101.325, "A")
    lam = hvap_mix(xD, Ttop)
    V = 2.0 * nD
    qcond_lat = V * lam / 3600.0
    qcond = qcond_lat + nD * (h_liq(xD, Ttop) - hD) / 3600.0
    print(f"  C-201 condenser from first principles: V = (R+1) D = {V:.1f} kmol/h at the top bubble point {Ttop:.1f} K, "
          f"latent {lam / 1000:.1f} kJ/mol (open Hvap): {qcond_lat:.0f} kW latent + subcooling to 313 K = {qcond:.0f} kW "
          f"against published Q7 {Q7:.0f} kW ({(Q7 - qcond) / qcond:+.1%}).")
    print(f"     => reboiler required from the condenser and the streams: {qcond + need:.0f} kW against published Q6 {Q6:.0f} kW ({(Q6 - qcond - need) / Q6:+.1%})")
    Tb120 = bubble_T(dict(xB, DMA=1e-9), 120.0, "A")
    print(f"     S15 leaves at 426.0 K (DMF's normal boiling point); the bottoms bubble point at the 120 kPa of S15 is {Tb120:.1f} K "
          f"(open Psat), so the stream is {Tb120 - 426.0:.1f} K subcooled and the reboiler outlet 5 K hotter than the design (about "
          f"{nB * cp_mix(xB, 428.0) * (Tb120 - 426.0) / 3600.0:.0f} kW more).")
    # C-202
    F, D, B = stream(fs, "S15"), stream(fs, "S16"), stream(fs, "S17")
    xF, xD, xB = drop(F["x"], "NAFORM"), drop(D["x"], "NAFORM"), drop(B["x"], "NAFORM")
    nF, nD, nB = mole_flow(F), mole_flow(D), mole_flow(B)
    hF, hD, hB = (h_liq(x, s["T"]) for x, s in ((xF, F), (xD, D), (xB, B)))
    need = (nD * hD + nB * hB - nF * hF) / 3600.0
    pub = Q9 - Q10
    print(f"  C-202: published Q9 - Q10 = {Q9:.0f} - {Q10:.0f} = {pub:.0f} kW; the streams (F 426 K, D 313.15 K, B 390 K) require "
          f"{need:.0f} kW; residual {pub - need:+.0f} kW = {(pub - need) / Q9:.1%} of the reboiler ({verdict(pub - need, Q9)}).")
    for b in "AB":
        Ttop = bubble_T({"DMF": 1.0}, 20.0, b)
        lam = chem("DMF").EnthalpyVaporization(Ttop)
        V = 1.5 * nD
        qc = V * lam / 3600.0 + nD * (h_liq(xD, Ttop) - hD) / 3600.0
        print(f"  C-202 condenser from first principles, basis {BASES[b][:1]} (top {Ttop:.1f} K at 20 kPa): V = 1.5 D = {V:.1f} kmol/h, "
              f"latent {lam / 1000:.1f} kJ/mol (the design script uses 43), condenser + product cooler {qc:.0f} kW against "
              f"published Q10 {Q10:.0f} kW ({(Q10 - qc) / qc:+.1%}); reboiler required {qc + need:.0f} kW against Q9 {Q9:.0f} kW ({(Q9 - qc - need) / Q9:+.1%})")
    print(f"  Whole purification: published steam {Q6 + Q9:.0f} kW for {stream(fs, 'S16')['flow']:.0f} kg/h DMF = {(Q6 + Q9) * 3.6 / stream(fs, 'S16')['flow']:.2f} MJ/kg DMF.")


def reactor(fs: dict) -> None:
    print("\n2. Reactor R-101 cooler Q5 against the heats of formation of the phases the streams are in")
    Q5 = duty(fs, "Q5")
    liq, gas, eff = stream(fs, "S6"), stream(fs, "S4"), stream(fs, "S7")
    nl, ng, ne = mole_flow(liq), mole_flow(gas), mole_flow(eff)
    xl = {k: v * nl for k, v in drop(liq["x"], "NAOME").items()}
    # NaOMe is a small solute (0.39 mol%) that CAT_DEACT turns into formate: left out of both sides, as D-007 does
    xg = {k: v * ng for k, v in gas["x"].items()}
    xi = ne * eff["x"]["DMF"] - nl * liq["x"].get("DMF", 0.0)
    print(f"  DMF_SYN extent from S7 - S6: {xi:.3f} kmol/h (design script 85.2-86.5)")

    def hf_liq(c: str) -> float:
        return Hfl(chem(c).CAS)

    def hf_gas(c: str) -> float:
        return Hfg(chem(c).CAS)

    def cpl_int(c: str, T1: float, T2: float) -> float:
        return chem(c).HeatCapacityLiquid.T_dependent_property_integral(T1, T2)

    def cpg_int(c: str, T1: float, T2: float) -> float:
        return chem(c).HeatCapacityGas.T_dependent_property_integral(T1, T2)

    dHr_l = hf_liq("DMF") - hf_liq("DMA") - hf_gas("CO")
    dHr_g = hf_liq("DMF") - hf_gas("DMA") - hf_gas("CO")
    print(f"  Reaction enthalpy at 298 K from chemicals' heats of formation: DMA(l) + CO(g) -> DMF(l) {dHr_l / 1000:.1f} kJ/mol; "
          f"DMA(g) + CO(g) -> DMF(l) {dHr_g / 1000:.1f} kJ/mol (D-005 uses -109.9 from NIST's gas-phase DMA, patent text ~113)")
    print(f"  Latent heat of DMA at 298 K from the same set: {(hf_gas('DMA') - hf_liq('DMA')) / 1000:.1f} kJ/mol "
          f"(the design cites NIST 26.0 for it in C-201)")

    def balance(dma_gas: bool) -> float:
        Tin_l, Tin_g, Tout = liq["T"], gas["T"], eff["T"]
        Hin = 0.0
        for c, n in xl.items():
            if c == "DMA" and dma_gas:
                Hin += n * (hf_gas(c) + cpg_int(c, 298.15, Tin_l))
            else:
                Hin += n * (hf_liq(c) + cpl_int(c, 298.15, Tin_l))
        for c, n in xg.items():
            Hin += n * (hf_gas(c) + cpg_int(c, 298.15, Tin_g))
        # out: the same species plus the extent, CO/N2/H2 as gas, the others as liquid at 363.15 K
        Hout = 0.0
        for c, n in xl.items():
            n2 = n + (-xi if c == "DMA" else xi if c == "DMF" else 0.0)
            if c == "DMA" and dma_gas:
                Hout += n2 * (hf_gas(c) + cpg_int(c, 298.15, Tout))
            else:
                Hout += n2 * (hf_liq(c) + cpl_int(c, 298.15, Tout))
        for c, n in xg.items():
            n2 = n - (xi if c == "CO" else 0.0)
            Hout += n2 * (hf_gas(c) + cpg_int(c, 298.15, Tout))
        return (Hin - Hout) / 3600.0   # kW removed to keep the outlet at 363.15 K

    q_l, q_g = balance(False), balance(True)
    print(f"  Heat to remove (outlet {eff['T']} K, liquid feed {liq['T']} K, CO {gas['T']} K, CAT_DEACT neglected as D-007):")
    print(f"     DMA as the liquid it is in S6 (a liquid feed at {liq['P']:.0f} kPa): {q_l:.0f} kW")
    print(f"     DMA treated as a gas (the basis of -109.9 kJ/mol):                    {q_g:.0f} kW")
    print(f"     published Q5 = {Q5:.0f} kW ({'matches the gas-DMA basis' if abs(Q5 - q_g) < abs(Q5 - q_l) else 'matches the liquid-DMA basis'}); "
          f"liquid-DMA basis is {(q_l - Q5):+.0f} kW = {(q_l - Q5) / Q5:+.1%} of Q5")
    print("     (the design script heats the liquid feed with a liquid cp AND takes the reaction heat of a gaseous DMA: the latent heat of the DMA is counted once too often)")
    print(f"     CAT_DEACT: 0.55 kmol/h; even 200 kJ/mol would be {0.55 * 200.0 / 3.6:.0f} kW ({0.55 * 200.0 / 3.6 / Q5:.1%} of Q5), ASSUMED bound.")


def machines(fs: dict) -> None:
    print("\n3. K-101 and P-101")
    Q1 = duty(fs, "Q1")
    co = stream(fs, "S2")
    n = mole_flow(co)
    P1, P2, eta = 300.0, 2300.0, 0.75
    r = math.sqrt(P2 / P1)
    W = 0.0
    for Tin in (co["T"], 313.15):   # stage 1 draws at 303.15 K, stage 2 after the intercooler at 313.15 K
        cp = sum(co["x"][c] * chem(c).HeatCapacityGas(Tin) for c in co["x"])
        k = cp / (cp - R_GAS)
        W += n * 1000.0 * cp * Tin * (r ** ((k - 1) / k) - 1) / eta / 3600.0 / 1000.0
    print(f"  K-101: two equal stages (r = {r:.3f}), inlet 303.15 K and 313.15 K, open ideal-gas cp (k = {k:.3f}), eta {eta}: {W:.0f} kW "
          f"against published Q1 {Q1:.0f} kW ({(Q1 - W) / W:+.1%}); the script draws both stages at 313.15 K. Q2 published {duty(fs, 'Q2'):.0f} kW "
          f"(= Q1: the 10 K of sensible heat the CO leaves with, {n * 29.1 * 10.0 / 3600:.1f} kW, is not subtracted).")
    f_, l_ = stream(fs, "S5"), stream(fs, "S6")
    x = drop(l_["x"], "NAOME")
    mw = mw_mix(x)
    # liquid molar volume (m3/mol) from the open correlation, ideal mixing
    vm = sum(x[c] * chem(c).VolumeLiquid(l_["T"], 1.0e5) for c in x)   # m3/mol
    rho = mw / 1000.0 / vm
    dP = l_["P"] - f_["P"]
    qp = l_["flow"] / rho * dP / 0.6 / 3600.0
    print(f"  P-101: {l_['flow']:.0f} kg/h, ideal-mixture density {rho:.0f} kg/m3 (open VolumeLiquid), dP = {l_['P']:.0f} - {f_['P']:.0f} = {dP:.0f} kPa, "
          f"eta 0.6: {qp:.1f} kW against published Q3 {duty(fs, 'Q3'):.1f} kW (the script integrates 150 -> 2300 kPa, density 750).")


def vent(fs: dict) -> None:
    print("\n4. Reactor vent organics (D-008 ASSUMED 3 mol% methanol, 0.2 mol% DMA, 0.2 mol% DMF) at 363.15 K and 2200 kPa(a)")
    S9, S8 = stream(fs, "S9"), stream(fs, "S8")
    x = drop(S9["x"], "NAFORM")
    for b in "AC":
        K = K_values(x, 363.15, 2200.0, b)
        y = {c: K[c] * x[c] for c in x}
        print(f"  basis {BASES[b]}: y(methanol) {y['MEOH']:.2%}, y(DMA) {y['DMA']:.2%}, y(DMF) {y['DMF']:.2%} "
              f"(liquid x: {', '.join(f'{c} {x[c]:.3f}' for c in x)}; ideal vapour, no fugacity correction)")
    print(f"  design vent S8: {', '.join(f'{c} {v:.1%}' for c, v in S8['x'].items() if c in ('MEOH', 'DMA', 'DMF'))}")
    print("  Dissolved CO is not in this check: the design assumes none and flags the let-down flash as open (D-008).")


def methanol_balance(fs: dict) -> None:
    print("\n5. Methanol balance behind the 2.615 % purge (D-009)")
    mats = materials()

    def meoh(sid: str) -> float:
        s = stream(fs, sid)
        x = s["x"].get("MEOH", 0.0)
        return mole_flow(s) * x * mats["MEOH"]["molar_mass"]

    inn = meoh("S3")
    xi2 = mole_flow(stream(fs, "S7")) * stream(fs, "S7")["x"]["DME"] * mats["MEOH"]["molar_mass"]
    out = {sid: meoh(sid) for sid in ("S8", "S10", "S13", "S16", "S17")}
    print(f"  in: catalyst solution S3 {inn:.2f} kg/h; out: vent {out['S8']:.2f}, cake {out['S10']:.2f}, purge {out['S13']:.2f}, "
          f"product {out['S16']:.2f}, residue {out['S17']:.2f}; consumed by CAT_DEACT {xi2:.2f}; "
          f"difference {inn - sum(out.values()) - xi2:+.3f} kg/h")


def water(fs: dict) -> None:
    print("\n6. Water in the closed methanol recycle (not in the dry model; the entry's own water limits as the ingress)")
    dma, co, rec = stream(fs, "S1"), stream(fs, "S2"), stream(fs, "S14")
    liq = stream(fs, "S6")
    ingress = dma["flow"] * 100e-6 + co["flow"] * 5e-6
    allowance = liq["flow"] * 100e-6
    purge = stream(fs, "S13")["flow"] / stream(fs, "S12")["flow"]
    print(f"  ingress at the design-basis limits (DMA 100 ppm wt, CO 5 ppm wt): {ingress:.2f} kg/h; the reactor liquid feed S6 at the same 100 ppm "
          f"as a limit would carry {allowance:.2f} kg/h (ASSUMED criterion, the amine limit of US 4,098,820 applied to the whole feed)")
    print(f"  methanol-recycle purge fraction {purge:.2%}: the loop returns (1 - purge) of whatever water the overhead takes")
    xF = drop(stream(fs, "S11")["x"], "NAFORM")
    xD = drop(stream(fs, "S12")["x"], "NAFORM")
    xB = drop(stream(fs, "S15")["x"], "NAFORM")
    nD, nB = mole_flow(stream(fs, "S12")), mole_flow(stream(fs, "S15"))
    d_b_dmf = nD * xD["DMF"] / (nB * xB["DMF"])
    for b in "AC":
        Tt, Tb = bubble_T(xD, 101.325, b), bubble_T(dict(xB, DMA=1e-9), 120.0, b)
        def a_w(x, T, P):
            xx = dict(x, H2O=1e-6)
            K = K_values(xx, T, P, b)
            return K["H2O"] / K["DMF"], K["H2O"] / K["MEOH"], K["MEOH"] / K["DMF"]
        wt, mt, at = a_w(xD, Tt, 101.325)
        wb, mb, ab = a_w(dict(xB, DMA=1e-9), Tb, 120.0)
        ae = math.sqrt(wt * wb)
        # Fenske minimum stages of the methanol/DMF split of C-201 (end-to-end alpha), as in check_columns.py
        d_b_lk = nD * xD["MEOH"] / (nB * xB["MEOH"])
        nmin = math.log(d_b_lk / d_b_dmf) / math.log(math.sqrt(at * ab))
        w_top = d_b_dmf * ae ** nmin
        w = w_top / (1.0 + w_top)
        amp = 1.0 / (1.0 - (1.0 - purge) * w)
        print(f"  basis {BASES[b][:1]}: alpha water/DMF top {wt:.2f}, bottoms {wb:.2f}; water/methanol at the top {mt:.2f} (water is an intermediate boiler: lighter than DMF, heavier than methanol). "
              f"Fenske (total-reflux) distribution at N_min = {nmin:.1f}: {w:.0%} of the water to the overhead, loop amplification {amp:.1f}x, "
              f"water in S6 {ingress * amp:.1f} kg/h = {ingress * amp / liq['flow'] * 1e6:.0f} ppm wt")
    wreq = (1.0 - ingress / allowance) / (1.0 - purge)
    print(f"  For S6 to stay at {allowance / liq['flow'] * 1e6:.0f} ppm with this ingress the overhead may take at most {wreq:.0%} of the water (the product may carry up to 300 ppm wt = "
          f"{stream(fs, 'S16')['flow'] * 3e-4:.1f} kg/h, so there is room). UNIFAC's water/DMF activity coefficients are not validated here "
          "(basis C and A differ by a factor of 3 in the water/DMF volatility at the top), no measured water/DMF/methanol VLE was available to this check, and the model carries no water: "
          "this is a bound that asks for such data, not a result.")


def main() -> None:
    fs = flowsheet()
    print(BAR)
    print("dmf-1 energy and published-figure hand check on open data")
    print(BAR)
    columns(fs)
    reactor(fs)
    machines(fs)
    vent(fs)
    methanol_balance(fs)
    water(fs)
    print(BAR)


if __name__ == "__main__":
    main()
