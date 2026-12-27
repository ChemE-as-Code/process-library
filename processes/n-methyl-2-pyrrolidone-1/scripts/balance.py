"""Mass and energy balance of the NMP plant (DESIGN.md D-004 to D-010).

N-methyl-2-pyrrolidone from gamma-butyrolactone (GBL) and anhydrous monomethylamine (MMA) in three
adiabatic liquid-phase tube reactors without catalyst and without added water, then a pressure
let-down, an MMA column (anhydrous MMA recycled), a water column and an NMP column (the scheme of
US 6,248,902 B1). Why a script and not DWSIM (D-009): the open ChemSep NRTL set that thermo carries
holds no parameter for any of the six binary pairs of MMA, water, GBL and NMP (checked at run
time below), and the reactors carry the intermediate N-methyl-4-hydroxybutyramide (NMH), which no
database of this toolchain holds; so every value here is a concept estimate on ideal-solution
vapour-liquid equilibrium (Raoult's law with thermo's vapour pressures), not a simulation.

What it does:
- material balance: product 3750 kg/h (30 kt/a in 8000 h), the reaction extents, the MMA recycle
  at a reactor-inlet ratio MMA:GBL of 1.2 (US 6,248,902 B1), the column splits (ASSUMED specs);
- reaction heats: the overall heat of GBL(l) + MMA(l) -> NMP(l) + H2O(l) from NIST formation
  enthalpies of the liquids; the share released in stage I from the patent's stage I outlet
  temperature (about 190 C); the rest in the cyclisation of stages II and III (D-006);
- temperatures of the reactors and the duty of the interchanger E-101 (the stage II effluent heats
  the stage I effluent to the patent's 250 C), the adiabatic let-down V-201, the three columns
  (Underwood minimum reflux on ideal relative volatilities; C-201 without a reboiler, its reflux
  from its energy balance; C-202 at 1.3 times the minimum with an ASSUMED floor of 0.5, which
  applies; C-203 at an ASSUMED reflux of 1.0; condensers on the latent heat,
  reboilers on the column's energy balance) and the product cooler E-301; the two feed pumps;
- a phase check of every reactor inlet and outlet (D-006): the Raoult bubble pressure of the
  components below their critical temperature (water, NMP, GBL) must stay below the stage
  pressure, else the script stops; dissolved MMA above its Tc (430.8 K) is reported with its
  extrapolated vapour pressure as an indication only (the patent's own stage II inlet would fail
  a check that counted it);
- for comparison, the patent's arrangement (hot oil heats the stage I effluent to 250 C and the
  stage II effluent to 280 C, no interchange) at a low stage II conversion: its stage III outlet
  and bubble pressure (D-006).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file). Interaction parameters and property
coefficients are read from the packages at run time and never written into a file.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

T0 = 298.15
COMPS = ["GBL", "MMA", "NMH", "NMP", "H2O"]
CAS = {"GBL": "96-48-0", "MMA": "74-89-5", "NMP": "872-50-4", "H2O": "7732-18-5"}
# kg/kmol, IUPAC 2021 abridged standard atomic weights applied to the formulas
MW = {"GBL": 86.090, "MMA": 31.058, "NMH": 117.148, "NMP": 99.133, "H2O": 18.015}
# Standard enthalpies of formation of the liquids at 298.15 K, kJ/kmol (NIST Chemistry WebBook,
# SRD 69): GBL -420.9 (Leitao, Pilcher et al. 1990), MMA -47.3 (Cox and Pilcher 1970), NMP -265.73
# (Steele, Chirico et al. 1990), water -285.83 (CODATA 1989). NMH has none: its value follows from
# the stage I heat (D-006).
DHF_L = {"GBL": -420900.0, "MMA": -47300.0, "NMP": -265730.0, "H2O": -285830.0}

# ---- design choices (DESIGN.md), ASSUMED unless a source is named ---------------------------
PRODUCT = 3750.0  # kg/h: 30 kt/a in 8000 h (D-002, ASSUMED capacity)
W_PROD = {"NMP": 0.9995, "H2O": 0.0003, "GBL": 0.0002}  # product spec (D-002): >= 99.5 wt% NMP and < 0.05 wt% water (US 6,248,902 B1); GBL 0.02 wt% (US 7,227,029 B2 preferred limit), ASSUMED composition
RATIO_IN = 1.2  # MMA:GBL molar at the reactor inlet (US 6,248,902 B1, example and preferred 1.1 to 1.2)
SELECT = 43.7 / (43.7 + 0.7 + 1.0)  # NMP per GBL converted: the patent's effluent, 43.7 mol% NMP against 0.7 light and 1.0 heavy by-products, one GBL per by-product molecule (ASSUMED reading: the patent names neither the by-products nor a selectivity, D-004)
CONV_II = 0.55  # share of the NMH cyclised in stage II (ASSUMED: the patent gives residence times, not conversions); chosen so that the stage II outlet stays at or below 310 C, the highest temperature the patent names, and the stage III inlet after E-101 inside its 250 to 310 C (window 0.52 to 0.59, D-005, D-006)
W_MMA_RECYCLE = 0.995  # MMA in the C-201 distillate, wt (ASSUMED; the patent recycles MMA as anhydrous)
W_MMA_B1 = 0.0005  # MMA left in the C-201 bottoms, wt (ASSUMED); it leaves with the waste water
W_NMP_WW = 0.0005  # NMP in the C-202 distillate (waste water), wt (ASSUMED)
W_NMP_RES = 0.30  # NMP in the C-203 residue, wt (ASSUMED; the rest is the by-product surrogate NMH)
T_GBL = 298.15  # K, GBL feed (ASSUMED)
P_GBL = 101.325  # kPa(a)
T_MMA = 315.0  # K, fresh MMA as methylamines-1 delivers its MMA product (stream at 314.97 K, 600 kPa(a))
P_MMA = 600.0  # kPa(a)
P_RX = 5100.0  # kPa(a), reactor inlet (US 6,248,902 B1: 40 to 60 ATE preferred; ASSUMED 50 bar(a))
DP_RX = 50.0  # kPa per reactor and per heater (ASSUMED)
T_I_OUT = 463.15  # K, stage I outlet (US 6,248,902 B1 example: about 190 C)
T_II_IN = 523.15  # K, stage II inlet (the same example: 250 C)
T_III_IN_PATENT = 553.15  # K, stage III inlet of the patent's example (280 C after its hot-oil heater); used only in the comparison case
P_C201_TOP, P_C201_BOT = 600.0, 620.0  # kPa(a) (ASSUMED: MMA condensing on cooling water)
P_C202_TOP, P_C202_BOT = 30.0, 40.0  # kPa(a) (ASSUMED: vacuum so that MP steam serves the reboiler)
P_C203_TOP, P_C203_BOT = 5.0, 8.0  # kPa(a) (ASSUMED; US 7,227,029 B2 runs its NMP column bottom at 1 to 2 kPa)
BPE_RES = 10.0  # K, boiling-point elevation of the C-203 residue over NMP (ASSUMED: no vapour pressure of the heavies)
REFLUX_FACTOR = 1.3  # design reflux / Underwood minimum (ASSUMED rule of thumb)
R_C203 = 1.0  # C-203 reflux ratio (ASSUMED: no VLE data for the heavies)
R_FLOOR = 0.5  # smallest reflux ratio of C-202 where Underwood asks for less (ASSUMED)
T_PRODUCT = 313.15  # K, product to storage (ASSUMED)
PUMP_EFF, DRIVE_EFF = 0.65, 0.95  # (ASSUMED)
CP_CAP_MMA = 400.0  # K: MMA's liquid heat capacity is taken constant above this temperature (its Tc is 430.8 K) (ASSUMED)

_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def ip_pairs_found() -> int:
    """How many of the six binary pairs have ChemSep NRTL parameters in thermo (D-009)."""
    from thermo.interaction_parameters import IPDB

    ids = [CAS[c] for c in ("GBL", "MMA", "NMP", "H2O")]
    n = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if IPDB.has_ip_specific("ChemSep NRTL", [ids[i], ids[j]], "bij") or IPDB.has_ip_specific("ChemSep NRTL", [ids[j], ids[i]], "bij"):
                n += 1
    return n


def cp_int(c: str, t: float) -> float:
    """kJ/kmol: sensible heat of the liquid from 298.15 K to t (thermo's liquid heat capacity).
    NMH takes NMP's heat capacity per kg (ASSUMED, no data); MMA is capped at CP_CAP_MMA."""
    if c == "NMH":
        return cp_int("NMP", t) * MW["NMH"] / MW["NMP"]
    hc = chem(c).HeatCapacityLiquid
    if c == "MMA" and t > CP_CAP_MMA:
        return hc.T_dependent_property_integral(T0, CP_CAP_MMA) + hc(CP_CAP_MMA) * (t - CP_CAP_MMA)
    return hc.T_dependent_property_integral(T0, t)


def hvap(c: str, t: float) -> float:
    """kJ/kmol; NMH is not vaporised anywhere in this model."""
    ch = chem(c)
    return ch.EnthalpyVaporization(min(t, 0.98 * ch.Tc))


def psat(c: str, t: float) -> float:
    """Pa; NMH non-volatile (ASSUMED)."""
    if c == "NMH":
        return 0.0
    return chem(c).VaporPressure(t)


def h_liq(n: dict, t: float, dhf: dict) -> float:
    """kW: liquid stream enthalpy on the formation basis."""
    return sum(v * (dhf[c] + cp_int(c, t)) for c, v in n.items() if v > 0) / 3600.0


def h_vap(n: dict, t: float, dhf: dict) -> float:
    return h_liq(n, t, dhf) + sum(v * hvap(c, t) for c, v in n.items() if v > 0) / 3600.0


def bubble_p(n: dict, t: float) -> tuple[float, float]:
    """kPa: Raoult bubble pressure at t of (a) the components below their critical temperature
    and (b) all volatile components, with MMA's vapour pressure extrapolated above its Tc
    (indicative only). NMH non-volatile (ASSUMED)."""
    tot = sum(n.values())
    sub = sum(v / tot * psat(c, t) for c, v in n.items() if v > 0 and c != "NMH" and t < chem(c).Tc) / 1000.0
    allv = sum(v / tot * psat(c, t) for c, v in n.items() if v > 0 and c != "NMH") / 1000.0
    return sub, allv


def phase_check(name: str, n: dict, t: float, p_kpa: float) -> dict:
    """Refuse an all-liquid reactor state whose subcritical components alone boil at p (D-006)."""
    sub, allv = bubble_p(n, t)
    if sub >= p_kpa:
        raise SystemExit(f"{name}: subcritical bubble pressure {sub:.0f} kPa at {t:.1f} K is above the stage pressure {p_kpa:.0f} kPa; the all-liquid model does not hold (D-006)")
    return {"stream": name, "T": t, "p": p_kpa, "p_bub_sub": sub, "p_bub_all": allv}


def bubble_t(n: dict, p_kpa: float) -> float:
    from scipy.optimize import brentq

    tot = sum(n.values())
    return brentq(lambda t: sum(v / tot * psat(c, t) for c, v in n.items() if v > 0) - p_kpa * 1000.0, 150.0, 700.0)


def dew_t(n: dict, p_kpa: float) -> float:
    from scipy.optimize import brentq

    tot = sum(v for c, v in n.items() if c != "NMH")
    return brentq(lambda t: sum(v / tot / psat(c, t) for c, v in n.items() if v > 0 and c != "NMH") * p_kpa * 1000.0 - 1.0, 150.0, 700.0)


def flash(n: dict, p_kpa: float, h_target: float, dhf: dict) -> tuple[float, float, dict, dict]:
    """Adiabatic flash (Raoult): (T, vapour fraction, vapour, liquid) at p with enthalpy h_target (kW)."""
    from scipy.optimize import brentq

    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}

    def split(t: float):
        k = {c: psat(c, t) / (p_kpa * 1000.0) for c in z}
        f = lambda b: sum(z[c] * (k[c] - 1) / (1 + b * (k[c] - 1)) for c in z)  # noqa: E731
        b_hi = 1.0 - 1e-9  # NMH is non-volatile, so the vapour fraction stays below 1
        if f(0.0) <= 0:
            b = 0.0
        elif f(b_hi) >= 0:
            b = b_hi
        else:
            b = brentq(f, 0.0, b_hi)
        x = {c: z[c] / (1 + b * (k[c] - 1)) for c in z}
        y = {c: k[c] * x[c] for c in z}
        liq = {c: tot * (1 - b) * x[c] for c in z}
        vap = {c: tot * b * y[c] for c in z}
        return b, vap, liq

    def resid(t: float) -> float:
        b, vap, liq = split(t)
        return h_liq(liq, t, dhf) + h_vap(vap, t, dhf) - h_target

    t = brentq(resid, 250.0, 700.0)
    b, vap, liq = split(t)
    return t, b, vap, liq


def underwood(feed: dict, q: float, d: dict, t_top: float, t_bot: float, hk: str) -> float:
    """Minimum reflux (Underwood) with constant ideal relative volatilities relative to hk, each the
    geometric mean of its values at the top and the bottom temperature."""
    from scipy.optimize import brentq

    tot = sum(feed.values())
    alpha = {c: (psat(c, t_top) / psat(hk, t_top) * psat(c, t_bot) / psat(hk, t_bot)) ** 0.5 for c in feed if c != "NMH"}
    alpha["NMH"] = 1e-6
    # the light key: the distillate component next above the heavy key in volatility (not the
    # most volatile one, whose bracket would straddle the others' alphas)
    lk = min((c for c in d if d[c] > 0 and c != hk and alpha[c] > alpha[hk]), key=lambda c: alpha[c])
    f = lambda th: sum(alpha[c] * feed[c] / tot / (alpha[c] - th) for c in feed) - (1 - q)  # noqa: E731
    theta = brentq(f, 1.0 + 1e-9, alpha[lk] - 1e-9)
    dtot = sum(d.values())
    vmin = sum(alpha[c] * d.get(c, 0.0) / (alpha[c] - theta) for c in feed)
    return vmin / dtot - 1.0


def kg(n: dict) -> float:
    return sum(v * MW[c] for c, v in n.items())


def wfrac(n: dict) -> dict:
    m = kg(n)
    return {c: round(v * MW[c] / m, 6) for c, v in n.items() if v * MW[c] / m > 5e-7}


def solve() -> dict:
    """Scale the plant to PRODUCT kg/h of product with the specs above."""
    from scipy.optimize import brentq

    prod = {c: PRODUCT * w / MW[c] for c, w in W_PROD.items()}  # kmol/h in the product
    gbl_left = prod["GBL"]  # the product carries all unconverted GBL (it boils with NMP, D-007)

    def run(g: float) -> dict:
        conv = (g - gbl_left) / g  # GBL converted to NMH in stage I
        nmh1 = g * conv
        nmp_made = nmh1 * SELECT
        nmh_left = nmh1 - nmp_made  # the by-product surrogate (D-005)
        water_made = nmp_made
        mma_in = RATIO_IN * g
        mma_left = mma_in - nmh1
        # C-203 residue: all the NMH and NMP at W_NMP_RES
        res = {"NMH": nmh_left, "NMP": nmh_left * MW["NMH"] * W_NMP_RES / (1 - W_NMP_RES) / MW["NMP"]}
        # the recycle carries water; iterate on the water and MMA of the recycle
        rec = {"MMA": 0.0, "H2O": 0.0}
        for _ in range(200):
            eff = {"GBL": gbl_left, "MMA": mma_left, "NMH": nmh_left, "NMP": nmp_made, "H2O": water_made + rec["H2O"]}
            # C-201: distillate = recycle (MMA W_MMA_RECYCLE), bottoms MMA at W_MMA_B1
            # bottoms mass B1 (without MMA) and its MMA: m_mma_b = W*(B_rest + m_mma_b)
            d_h2o_per_mma = (1 - W_MMA_RECYCLE) / W_MMA_RECYCLE * MW["MMA"] / MW["H2O"]
            # unknown mma in distillate dm: water in distillate = dm*d_h2o_per_mma
            def b_mma(dm: float) -> float:
                rest = (eff["H2O"] - dm * d_h2o_per_mma) * MW["H2O"] + eff["GBL"] * MW["GBL"] + eff["NMH"] * MW["NMH"] + eff["NMP"] * MW["NMP"]
                return W_MMA_B1 * rest / (1 - W_MMA_B1) / MW["MMA"]
            dm = brentq(lambda v: v + b_mma(v) - eff["MMA"], 0.0, eff["MMA"])
            new = {"MMA": dm, "H2O": dm * d_h2o_per_mma}
            if abs(new["MMA"] - rec["MMA"]) < 1e-12 and abs(new["H2O"] - rec["H2O"]) < 1e-12:
                break
            rec = new
        fresh_mma = mma_in - rec["MMA"]
        b1 = {"GBL": eff["GBL"], "MMA": eff["MMA"] - rec["MMA"], "NMH": eff["NMH"], "NMP": eff["NMP"], "H2O": eff["H2O"] - rec["H2O"]}
        # C-202: distillate water + all MMA + NMP at W_NMP_WW; bottoms water = the product's water
        ww_h2o = b1["H2O"] - prod["H2O"]
        ww_rest = ww_h2o * MW["H2O"] + b1["MMA"] * MW["MMA"]
        ww_nmp = W_NMP_WW * ww_rest / (1 - W_NMP_WW) / MW["NMP"]
        ww = {"H2O": ww_h2o, "MMA": b1["MMA"], "NMP": ww_nmp}
        b2 = {"GBL": b1["GBL"], "NMH": b1["NMH"], "NMP": b1["NMP"] - ww_nmp, "H2O": prod["H2O"]}
        nmp_prod = b2["NMP"] - res["NMP"]
        return {"g": g, "conv": conv, "nmh1": nmh1, "nmp_made": nmp_made, "nmh_left": nmh_left, "mma_in": mma_in,
                "fresh_mma": fresh_mma, "rec": rec, "eff": eff, "b1": b1, "ww": ww, "b2": b2, "res": res,
                "prod": {"NMP": nmp_prod, "H2O": prod["H2O"], "GBL": prod["GBL"]}, "nmp_prod": nmp_prod}

    g = brentq(lambda v: run(v)["nmp_prod"] - prod["NMP"], prod["NMP"], 2 * prod["NMP"])
    s = run(g)
    s["fresh_mma_kg"] = s["fresh_mma"] * MW["MMA"]
    return s


def energy(s: dict) -> dict:
    g = s["g"]
    # ---- feeds and pumps
    gbl = {"GBL": g}
    mma_fresh = {"MMA": s["fresh_mma"]}
    rec = dict(s["rec"])
    mma_mix = {"MMA": s["fresh_mma"] + rec["MMA"], "H2O": rec["H2O"]}
    # stage I heat from the patent's outlet temperature: the inlet liquids (GBL at T_GBL, the MMA
    # mixture at its drum temperature) to T_I_OUT, NMH formed
    t_rec = bubble_t(rec, P_C201_TOP)  # the recycle leaves the condenser at its bubble point
    dhf0 = dict(DHF_L, NMH=0.0)
    h_mma_mix_fresh = h_liq(mma_fresh, T_MMA, dhf0)
    h_rec = h_liq(rec, t_rec, dhf0)
    from scipy.optimize import brentq

    t_drum = brentq(lambda t: h_liq(mma_mix, t, dhf0) - h_mma_mix_fresh - h_rec, 250.0, 400.0)
    rho_gbl = chem("GBL").VolumeLiquid(T_GBL, P_GBL * 1000.0)  # m3/mol
    rho_mma = chem("MMA").VolumeLiquid(t_drum, P_MMA * 1000.0)
    vol_gbl = g * 1000.0 * rho_gbl  # m3/h
    vol_mma = sum(mma_mix.values()) * 1000.0 * rho_mma
    w_p101 = vol_gbl * (P_RX - P_GBL) / 3600.0 / PUMP_EFF  # kW shaft
    w_p102 = vol_mma * (P_RX - P_MMA) / 3600.0 / PUMP_EFF
    # the fluid's share of the pump work warms the liquid (small); added to the stage I inlet enthalpy
    h_in_I = h_liq(gbl, T_GBL, dhf0) + h_liq(mma_mix, t_drum, dhf0) + (w_p101 + w_p102) * PUMP_EFF
    out_I = {"GBL": s["eff"]["GBL"], "MMA": s["mma_in"] - s["nmh1"], "NMH": s["nmh1"], "H2O": rec["H2O"], "NMP": 0.0}
    # h_out_I (with NMH's formation enthalpy unknown) = h_in_I  ->  dHf(NMH) from the balance
    h_out_known = h_liq({c: v for c, v in out_I.items() if c != "NMH"}, T_I_OUT, dhf0) + out_I["NMH"] * cp_int("NMH", T_I_OUT) / 3600.0
    dhf_nmh = (h_in_I - h_out_known) * 3600.0 / out_I["NMH"]
    dhf = dict(DHF_L, NMH=dhf_nmh)
    dh_amid = dhf_nmh - DHF_L["GBL"] - DHF_L["MMA"]  # kJ/kmol, GBL + MMA -> NMH (liquid, 298 K)
    dh_all = DHF_L["NMP"] + DHF_L["H2O"] - DHF_L["GBL"] - DHF_L["MMA"]
    dh_cyc = dh_all - dh_amid
    # ---- E-101 interchanger (cold: stage I effluent to the stage II inlet; hot: stage II effluent), stage II, stage III
    q_e101 = h_liq(out_I, T_II_IN, dhf) - h_liq(out_I, T_I_OUT, dhf)
    ext2 = CONV_II * s["nmh1"]
    out_II = dict(out_I, NMH=out_I["NMH"] - ext2, NMP=ext2, H2O=out_I["H2O"] + ext2)
    h_in_II = h_liq(out_I, T_II_IN, dhf)
    t_II_out = brentq(lambda t: h_liq(out_II, t, dhf) - h_in_II, 300.0, 900.0)
    t_III_in = brentq(lambda t: h_liq(out_II, t, dhf) - (h_in_II - q_e101), 300.0, 900.0)
    out_III = dict(s["eff"])
    t_III_out = brentq(lambda t: h_liq(out_III, t, dhf) - h_liq(out_II, t_III_in, dhf), 300.0, 900.0)
    conv_III = (s["nmp_made"] - ext2) / (s["nmh1"] - ext2)
    # ---- phase check of the reactor states (D-006)
    phase = [phase_check("S7 stage I out", out_I, T_I_OUT, P_RX - DP_RX),
             phase_check("S8 stage II in", out_I, T_II_IN, P_RX - 2 * DP_RX),
             phase_check("S9 stage II out", out_II, t_II_out, P_RX - 3 * DP_RX),
             phase_check("S10 stage III in", out_II, t_III_in, P_RX - 4 * DP_RX),
             phase_check("S11 stage III out", out_III, t_III_out, P_RX - 5 * DP_RX)]
    # ---- comparison (not the design): the patent's hot-oil heaters instead of E-101, at a stage II
    # conversion low enough that stage II leaves below the patent's 280 C reheat target
    conv_oil = 0.30
    out_II_oil = dict(out_I, NMH=out_I["NMH"] - conv_oil * s["nmh1"], NMP=conv_oil * s["nmh1"], H2O=out_I["H2O"] + conv_oil * s["nmh1"])
    t_II_oil = brentq(lambda t: h_liq(out_II_oil, t, dhf) - h_in_II, 300.0, 900.0)
    t_III_in_oil = max(t_II_oil, T_III_IN_PATENT)
    h_III_oil = h_liq(out_II_oil, t_III_in_oil, dhf)
    t_III_oil = brentq(lambda t: h_liq(out_III, t, dhf) - h_III_oil, 300.0, 900.0)
    q_oil = q_e101 + h_III_oil - h_liq(out_II_oil, t_II_oil, dhf)
    oil_cmp = {"conv_II": conv_oil, "t_II_out": t_II_oil, "t_III_in": t_III_in_oil, "t_III_out": t_III_oil, "q_oil": q_oil,
               "p_bub_sub": bubble_p(out_III, t_III_oil)[0], "p": P_RX - 5 * DP_RX}
    # ---- V-201 let-down (adiabatic) to the C-201 feed
    h_eff = h_liq(out_III, t_III_out, dhf)
    t_f1, vf1, v1, l1 = flash(out_III, P_C201_BOT, h_eff, dhf)
    # ---- C-201 (MMA column): no reboiler, the hot flashed feed boils it up (D-008); the condenser
    # takes what the products do not carry, and the reflux follows
    d1 = rec
    b1 = s["b1"]
    t1_top = t_rec
    t1_bot = bubble_t(b1, P_C201_BOT)
    rmin1 = underwood(out_III, 1 - vf1, d1, t1_top, t1_bot, "H2O")
    q_c1 = h_eff - h_liq(d1, t1_top, dhf) - h_liq(b1, t1_bot, dhf)
    r1 = q_c1 * 3600.0 / sum(v * hvap(c, t1_top) for c, v in d1.items()) - 1.0
    # ---- C-202 (water column): the C-201 bottoms let down to the C-202 feed pressure
    h_b1 = h_liq(b1, t1_bot, dhf)
    t_f2, vf2, _, _ = flash(b1, P_C202_BOT, h_b1, dhf)
    ww = s["ww"]
    b2 = s["b2"]
    t2_top = bubble_t(ww, P_C202_TOP)
    t2_bot = bubble_t({c: v for c, v in b2.items()}, P_C202_BOT)
    rmin2 = underwood(b1, 1 - vf2, ww, t2_top, t2_bot, "NMP")
    r2 = max(REFLUX_FACTOR * rmin2, R_FLOOR)
    q_c2 = (r2 + 1) * sum(v * hvap(c, t2_top) for c, v in ww.items()) / 3600.0
    q_r2 = q_c2 + h_liq(ww, t2_top, dhf) + h_liq(b2, t2_bot, dhf) - h_b1
    # ---- C-203 (NMP column)
    prod = s["prod"]
    res = s["res"]
    h_b2 = h_liq(b2, t2_bot, dhf)
    t3_top = bubble_t(prod, P_C203_TOP)
    t3_bot = bubble_t({"NMP": 1.0}, P_C203_BOT) + BPE_RES
    q_c3 = (R_C203 + 1) * sum(v * hvap(c, t3_top) for c, v in prod.items()) / 3600.0
    q_r3 = q_c3 + h_liq(prod, t3_top, dhf) + h_liq(res, t3_bot, dhf) - h_b2
    # ---- E-301 product cooler
    q_e301 = h_liq(prod, t3_top, dhf) - h_liq(prod, T_PRODUCT, dhf)
    # ---- plant energy closure (liquid formation basis): in = out
    h_in = h_liq(gbl, T_GBL, dhf) + h_liq(mma_fresh, T_MMA, dhf) + (w_p101 + w_p102) * PUMP_EFF + q_r2 + q_r3
    h_out = h_liq(ww, t2_top, dhf) + h_liq(res, t3_bot, dhf) + h_liq(prod, T_PRODUCT, dhf) + q_c1 + q_c2 + q_c3 + q_e301
    return {"t_rec": t_rec, "t_drum": t_drum, "w_p101": w_p101, "w_p102": w_p102, "dhf_nmh": dhf_nmh, "dh_amid": dh_amid,
            "dh_all": dh_all, "dh_cyc": dh_cyc, "q_e101": q_e101, "t_II_out": t_II_out,
            "t_III_in": t_III_in, "t_III_out": t_III_out, "conv_III": conv_III, "phase": phase, "oil_cmp": oil_cmp, "out_I": out_I, "out_II": out_II,
            "t_f1": t_f1, "vf1": vf1, "t1_top": t1_top, "t1_bot": t1_bot, "rmin1": rmin1, "r1": r1, "q_c1": q_c1,
            "t_f2": t_f2, "vf2": vf2, "t2_top": t2_top, "t2_bot": t2_bot, "rmin2": rmin2, "r2": r2, "q_c2": q_c2, "q_r2": q_r2,
            "t3_top": t3_top, "t3_bot": t3_bot, "q_c3": q_c3, "q_r3": q_r3, "q_e301": q_e301, "closure": h_in - h_out,
            "mma_mix": mma_mix}


def main() -> None:
    s = solve()
    e = energy(s)
    P = PRODUCT

    def st(n, t, p):
        return {"flow": round(kg(n), 3), "temperature": round(t, 2), "pressure": p, "composition": wfrac(n)}

    q = {
        "S1": st({"GBL": s["g"]}, T_GBL, P_GBL),
        "S2": st({"MMA": s["fresh_mma"]}, T_MMA, P_MMA),
        "S3": st(e["mma_mix"], e["t_drum"], P_MMA),
        "S7": st(e["out_I"], T_I_OUT, P_RX - DP_RX),
        "S8": st(e["out_I"], T_II_IN, P_RX - 2 * DP_RX),
        "S9": st(e["out_II"], e["t_II_out"], P_RX - 3 * DP_RX),
        "S10": st(e["out_II"], e["t_III_in"], P_RX - 4 * DP_RX),
        "S11": st(s["eff"], e["t_III_out"], P_RX - 5 * DP_RX),
        "S12": st(s["eff"], e["t_f1"], P_C201_BOT),
        "S13": st(s["rec"], e["t1_top"], P_C201_TOP),
        "S14": st(s["b1"], e["t1_bot"], P_C201_BOT),
        "S15": st(s["ww"], e["t2_top"], P_C202_TOP),
        "S16": st(s["b2"], e["t2_bot"], P_C202_BOT),
        "S17": st(s["prod"], e["t3_top"], P_C203_TOP),
        "S18": st(s["prod"], T_PRODUCT, 300.0),
        "S19": st(s["res"], e["t3_bot"], P_C203_BOT),
        "Q1": {"duty": round(e["q_c1"], 3)},
        "Q2": {"duty": round(e["q_r2"], 3)},
        "Q3": {"duty": round(e["q_c2"], 3)},
        "Q4": {"duty": round(e["q_r3"], 3)},
        "Q5": {"duty": round(e["q_c3"], 3)},
        "Q6": {"duty": round(e["q_e301"], 3)},
        "W1": {"duty": round(e["w_p101"] / DRIVE_EFF, 4)},
        "W2": {"duty": round(e["w_p102"] / DRIVE_EFF, 4)},
    }
    # S4, S5 (pumped feeds) and S6 (stage I inlet) share the compositions of S1 and S3
    q["S4"] = dict(q["S3"], pressure=P_RX)
    q["S5"] = dict(q["S1"], pressure=P_RX)

    print("NMP from GBL and MMA, design case (DESIGN.md D-004 to D-010)")
    print(f"ChemSep NRTL pairs found in thermo for GBL/MMA/NMP/water: {ip_pairs_found()} of 6 (D-009)")
    print(f"product {P:.0f} kg/h = {P * 8000 / 1e6:.0f} kt/a; GBL fed {s['g']:.4f} kmol/h = {kg({'GBL': s['g']}):.2f} kg/h; GBL conversion {s['conv']:.8f}")
    print(f"selectivity to NMP {SELECT:.5f}; NMH (by-product surrogate) {s['nmh_left']:.4f} kmol/h")
    print(f"fresh MMA {s['fresh_mma_kg']:.2f} kg/h; recycle {kg(s['rec']):.2f} kg/h; MMA:GBL at the inlet {RATIO_IN}")
    print(f"per kg product: GBL {kg({'GBL': s['g']}) / P:.5f}, MMA {s['fresh_mma_kg'] / P:.5f}, waste water {kg(s['ww']) / P:.5f}, residue {kg(s['res']) / P:.5f}")
    tot_in = kg({"GBL": s["g"]}) + s["fresh_mma_kg"]
    tot_out = kg(s["prod"]) + kg(s["ww"]) + kg(s["res"])
    print(f"plant mass in {tot_in:.3f}, out {tot_out:.3f} kg/h")
    print("reaction heats (liquids, 298 K, kJ/mol):")
    print(f"  overall GBL + MMA -> NMP + H2O {e['dh_all'] / 1000:.2f} (NIST formation enthalpies)")
    print(f"  stage I (amide, from the 190 C outlet) {e['dh_amid'] / 1000:.2f}; cyclisation (the rest) {e['dh_cyc'] / 1000:.2f}")
    print(f"MMA drum {e['t_drum']:.2f} K; recycle at its bubble point {e['t_rec']:.2f} K")
    print(f"E-101 interchanger {e['q_e101']:.1f} kW (cold 463 -> 523 K); stage II out {e['t_II_out']:.2f} K; stage III in {e['t_III_in']:.2f}, out {e['t_III_out']:.2f} K; stage III conversion of NMH {e['conv_III']:.8f}")
    print("phase check (Raoult bubble pressure, kPa(a)): subcritical components / with MMA extrapolated above its Tc (indicative) / stage pressure")
    for ph in e["phase"]:
        print(f"  {ph['stream']}: {ph['T']:.2f} K, {ph['p_bub_sub']:.0f} / {ph['p_bub_all']:.0f} / {ph['p']:.0f}")
    oc = e["oil_cmp"]
    print(f"comparison, the patent's hot-oil heaters at stage II conversion {oc['conv_II']}: stage II out {oc['t_II_out']:.2f} K, stage III in {oc['t_III_in']:.2f} K, out {oc['t_III_out']:.2f} K; hot oil {oc['q_oil']:.1f} kW; subcritical bubble pressure at the outlet {oc['p_bub_sub']:.0f} kPa against {oc['p']:.0f} (refused by the phase check)")
    print(f"V-201 to {P_C201_BOT} kPa: {e['t_f1']:.2f} K, vapour fraction {e['vf1']:.4f}")
    print(f"C-201: top {e['t1_top']:.2f} K, bottom {e['t1_bot']:.2f} K, Rmin {e['rmin1']:.3f}, R {e['r1']:.3f}, R/Rmin {e['r1'] / e['rmin1']:.2f}, condenser {e['q_c1']:.1f} kW, no reboiler")
    print(f"C-202: feed {e['t_f2']:.2f} K vf {e['vf2']:.4f}, top {e['t2_top']:.2f} K, bottom {e['t2_bot']:.2f} K, Rmin {e['rmin2']:.3f}, R {e['r2']:.3f} (R/Rmin {e['r2'] / e['rmin2']:.1f}), condenser {e['q_c2']:.1f} kW, reboiler {e['q_r2']:.1f} kW")
    print(f"C-203: top {e['t3_top']:.2f} K, bottom {e['t3_bot']:.2f} K, R {R_C203}, condenser {e['q_c3']:.1f} kW, reboiler {e['q_r3']:.1f} kW")
    print(f"E-301 {e['q_e301']:.1f} kW; pumps P-101 {e['w_p101']:.2f} kW, P-102 {e['w_p102']:.2f} kW shaft")
    steam = e["q_r2"] + e["q_r3"]
    oil = 0.0
    cw = e["q_c1"] + e["q_c2"] + e["q_c3"] + e["q_e301"]
    print(f"steam {steam:.1f} kW = {steam / P:.4f} kWh/kg; hot oil {oil:.1f} kW = {oil / P:.4f} kWh/kg; cooling {cw:.1f} kW = {cw / P:.4f} kWh/kg")
    print(f"energy closure of the plant {e['closure']:.4f} kW")
    for k in ("S1", "S2", "S3", "S7", "S9", "S11", "S12", "S13", "S14", "S15", "S16", "S17", "S19"):
        print(k, q[k])

    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": q}}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
