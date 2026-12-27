"""Mass, energy and column balance of the sodium methoxide plant (DESIGN.md D-004 to D-009).

What core cannot do for this plant, and this script does:

- the reaction column R-101 (caustic soda + methanol -> sodium methoxide + water, the water
  stripped out with methanol vapour) has a salt in water and in methanol. No simulator route of this
  toolchain covers it (an electrolyte, cheme.process-sim-electrolyte), so the column is solved
  here as a specified split: the product's composition (30 wt% sodium methoxide, residual caustic and
  water of a sourced example), the overhead's water content and the stoichiometry fix every flow.
- the methanol/water rectifier C-201 is simulated by DWSIM (simulation.yaml). This script solves
  the same column independently with another property source and another method, so that
  the two can be compared (ADR 0113, DESIGN.md D-009): thermo's ChemSep NRTL activity
  coefficients with thermo's vapour pressures (DWSIM reads its own database), the minimum reflux
  by the McCabe-Thiele pinch on the true equilibrium curve (DWSIM's shortcut column uses Underwood
  with a constant relative volatility) and the stages by stepping on that curve at the design
  reflux (DWSIM's Gilliland correlation).
- the energies: the methanol vaporiser E-101 on an energy balance around R-101 (the share of
  the methanol fed as vapour follows from it), the product cooler E-102.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).

Left out, and ASSUMED zero (D-008): the heat of reaction of caustic soda with methanol, the heats of
mixing and of dilution of the caustic soda and of the methoxide solution (the enthalpy of every
liquid is its components' sensible heat; only the NRTL excess enthalpy of methanol/water is
counted, in C-201). Their sum is not in any open source read; their size is not bounded here, so
this script's duty of E-101 is uncertain by more than the 2 % between its closure and the design.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
CAS = {"MEOH": "67-56-1", "H2O": "7732-18-5"}
MW = {"MEOH": 32.042, "H2O": 18.015, "NAOH": 39.997, "NAOME": 54.024}

# ---- design choices (DESIGN.md), ASSUMED unless a source is named ----------------------------
PRODUCT = 6250.0  # kg/h of the 30 wt% solution: 50 kt/a in 8000 h (D-002)
W_NAOME = 0.300  # wt fraction of sodium methoxide in the product (D-002; US 6,759,560 B2: preferably 30 %)
W_NAOH_PROD = 410e-6  # residual caustic in the product, wt fraction (US 6,759,560 B2 Example 1: 410 ppm)
W_H2O_PROD = 60e-6  # residual water in the product, wt fraction (the same example: about 60 ppm)
W_CAUSTIC = 0.50  # caustic soda feed, wt fraction NaOH (the same example: 50 % strength)
W_H2O_FRESH = 20e-6  # water in the fresh methanol, wt fraction (the same example: about 20 ppm)
W_H2O_OVH = 0.0393  # water in the reaction column's overhead, wt fraction (the same example: 3.93 %)
W_H2O_DIST = 30e-6  # water in the recycled methanol (C-201 distillate), wt fraction (the same example: 30 ppm)
W_MEOH_WW = 0.010  # methanol in C-201's bottoms (waste water), wt fraction (the same example: about 1 %)
P_TOP = 101.325  # kPa(a), R-101 top and C-201 top (the sourced examples run at ambient pressure)
P_RBOT = 125.0  # kPa(a), R-101 bottom and the methanol vapour feed (about 25 stages, ASSUMED 1 kPa per stage)
P_C201_BOT = 120.0  # kPa(a), C-201 bottom (ASSUMED 0.5 kPa per stage)
P_PUMP = 145.0  # kPa(a), recycle pump discharge (ASSUMED: the vaporiser line to the column bottom)
P_VAP = 130.0  # kPa(a), methanol vapour at the outlet of E-101 (ASSUMED: 5 kPa above the column bottom for the line)
T_CAUSTIC = 348.15  # K, the caustic feed (US 6,759,560 B2 Example 1: heated to 75 C)
T_FRESH = 298.15  # K (ASSUMED)
T_PRODUCT_BOT = 344.15  # K, R-101 bottoms (US 6,759,560 B2 Example 3: bottom 71 C at ambient pressure)
T_PRODUCT = 313.15  # K, product to storage (ASSUMED)
REFLUX = 1.3  # C-201 reflux ratio L/D (US 6,759,560 B2 Example 1: 1.3; ASSUMED here as the design value)
CP_CAUSTIC = 3.3  # kJ/(kg K), 50 wt% caustic soda near 350 K (ASSUMED: of the order of 3.3, no source read)
SUPERHEAT = 1.0  # K above its dew point at the outlet of E-101 (ASSUMED)
PUMP_EFF = 0.65  # (ASSUMED)
T_SUBCOOLED = 332.7  # K, the distillate leaving the subcooler E-201 (ASSUMED: the bubble point less 5 K)
LATENT_SCALE = float(os.environ.get("LATENT_SCALE_MEOH", "1.0"))  # cross-check only (DESIGN.md D-009): scales methanol's heat of vaporization


def load():
    mats = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c for c in mats["components"]}


# ---- material balance ---------------------------------------------------------------------
def material() -> dict:
    p = PRODUCT
    naome = W_NAOME * p / MW["NAOME"]  # kmol/h formed
    naoh_res = W_NAOH_PROD * p / MW["NAOH"]
    naoh_fed = naome + naoh_res  # kmol/h; the residue of the product is unconverted caustic
    caustic = naoh_fed * MW["NAOH"] / W_CAUSTIC  # kg/h of 50 wt% solution
    water_caustic = caustic * (1 - W_CAUSTIC)
    water_formed = naome * MW["H2O"]
    # fresh methanol: the methanol in the product, the methanol consumed and the methanol of the waste water
    prod_h2o = W_H2O_PROD * p
    prod_naoh = W_NAOH_PROD * p
    prod_meoh = p * (1 - W_NAOME - W_NAOH_PROD - W_H2O_PROD)
    consumed = naome * MW["MEOH"]
    # waste water B (C-201 bottoms): water of the caustic, formed and of the fresh methanol, less the product's
    # B*(1 - W_MEOH_WW) = water_caustic + water_formed + fresh*W_H2O_FRESH - prod_h2o; fresh = prod_meoh + consumed + B*W_MEOH_WW
    # (the fresh methanol's own water is part of fresh, so: fresh*(1 - W_H2O_FRESH) = meoh balance)
    # unknowns fresh, B: two linear equations
    #   B*(1 - W_MEOH_WW) - fresh*W_H2O_FRESH = water_caustic + water_formed - prod_h2o
    #   fresh*(1 - W_H2O_FRESH) - B*W_MEOH_WW = prod_meoh + consumed
    a11, a12, b1 = (1 - W_MEOH_WW), -W_H2O_FRESH, water_caustic + water_formed - prod_h2o
    a21, a22, b2 = -W_MEOH_WW, (1 - W_H2O_FRESH), prod_meoh + consumed
    det = a11 * a22 - a12 * a21
    b_ww = (b1 * a22 - a12 * b2) / det
    fresh = (a11 * b2 - a21 * b1) / det
    # overhead O: water W_H2O_OVH; its water = distillate's + waste water's
    #   O*W_H2O_OVH = D*W_H2O_DIST + B*(1 - W_MEOH_WW), O = D + B
    d_dist = b_ww * ((1 - W_MEOH_WW) - W_H2O_OVH) / (W_H2O_OVH - W_H2O_DIST)
    ovh = d_dist + b_ww
    s = {"caustic": caustic, "fresh": fresh, "dist": d_dist, "ovh": ovh, "ww": b_ww, "product": p,
         "naome_kmol": naome, "naoh_res_kg": prod_naoh, "prod_meoh": prod_meoh, "consumed": consumed,
         "water_formed": water_formed, "water_caustic": water_caustic, "prod_h2o": prod_h2o}
    s["meoh_feed"] = fresh + d_dist  # the methanol fed to R-101, vapour and liquid together
    return s


# ---- thermodynamics (thermo 0.6.1) ---------------------------------------------------------
_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def _nrtl(x2: list[float], t: float):
    from thermo.interaction_parameters import IPDB
    from thermo.nrtl import NRTL

    ids = [CAS["MEOH"], CAS["H2O"]]
    tau = IPDB.get_ip_asymmetric_matrix("ChemSep NRTL", ids, "bij")
    alpha = IPDB.get_ip_symmetric_matrix("ChemSep NRTL", ids, "alphaij")
    return NRTL(T=t, xs=x2, tau_bs=tau, alpha_cs=alpha)


def gammas(x: float, t: float) -> tuple[float, float]:
    g = _nrtl([x, 1 - x], t).gammas()
    return g[0], g[1]


def psat(c: str, t: float) -> float:
    return chem(c).VaporPressure(t)


def y_eq(x: float, p_kpa: float) -> tuple[float, float]:
    """(y of methanol, T in K) in equilibrium with the liquid x (mole fraction of methanol)."""
    from scipy.optimize import brentq

    def f(t: float) -> float:
        g1, g2 = gammas(x, t)
        return (x * g1 * psat("MEOH", t) + (1 - x) * g2 * psat("H2O", t)) / (p_kpa * 1000.0) - 1.0

    t = brentq(f, 300.0, 400.0)
    g1, _ = gammas(x, t)
    return x * g1 * psat("MEOH", t) / (p_kpa * 1000.0), t


def x_eq(y: float, p_kpa: float) -> tuple[float, float]:
    """(x of methanol, T in K) of the liquid in equilibrium with the vapour y."""
    from scipy.optimize import brentq

    x = brentq(lambda v: y_eq(v, p_kpa)[0] - y, 1e-9, 1 - 1e-12)
    return x, y_eq(x, p_kpa)[1]


def dew(y: float, p_kpa: float) -> tuple[float, float]:
    """(T in K, x of methanol of the first liquid) of a vapour y at p."""
    x, t = x_eq(y, p_kpa)
    return t, x


def h_liq_comp(c: str, t: float) -> float:
    """kJ/kmol of the pure liquid above the liquid at 298.15 K (thermo HeatCapacityLiquid)."""
    return chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t)


def h_liq(n: dict[str, float], t: float, with_excess: bool = True) -> float:
    """kW: a methanol/water liquid (kmol/h), the NRTL excess enthalpy included."""
    tot = sum(n.values())
    h = sum(v * h_liq_comp(c, t) for c, v in n.items() if v > 0)
    if with_excess and n.get("H2O", 0) > 0 and n.get("MEOH", 0) > 0:
        h += tot * _nrtl([n["MEOH"] / tot, n["H2O"] / tot], t).HE()
    return h / 3600.0


def latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of the stream n at t (ideal mixture)."""
    return sum(v * chem(c).EnthalpyVaporization(t) * (LATENT_SCALE if c == "MEOH" else 1.0) for c, v in n.items() if v > 0) / 3600.0


def kmol(mass_meoh: float, mass_h2o: float) -> dict[str, float]:
    return {"MEOH": mass_meoh / MW["MEOH"], "H2O": mass_h2o / MW["H2O"]}


# ---- C-201 --------------------------------------------------------------------------------
def column(s: dict) -> dict:
    """The methanol/water rectifier C-201 by McCabe-Thiele on the NRTL curve."""
    ovh_w = s["ovh"] * W_H2O_OVH
    ovh_m = s["ovh"] - ovh_w
    d_w = s["dist"] * W_H2O_DIST
    d_m = s["dist"] - d_w
    b_w = s["ww"] * (1 - W_MEOH_WW)
    b_m = s["ww"] * W_MEOH_WW
    f = kmol(ovh_m, ovh_w)
    d = kmol(d_m, d_w)
    b = kmol(b_m, b_w)
    zf = f["MEOH"] / sum(f.values())
    xd = d["MEOH"] / sum(d.values())
    xb = b["MEOH"] / sum(b.values())
    t_dew, x_dew = dew(zf, P_TOP)  # the feed is a saturated vapour at the top pressure (q = 0)
    # minimum reflux: the line from (xd, xd) that just touches the equilibrium curve between the feed's
    # dew point liquid (the pinch of a saturated-vapour feed) and the top; its slope is Rmin/(Rmin+1)
    best, x_pinch = 0.0, x_dew
    for k in range(400):
        x = x_dew + (xd - x_dew) * k / 400.0
        sl = (xd - y_eq(x, P_TOP)[0]) / (xd - x)
        if sl > best:
            best, x_pinch = sl, x
    rmin = best / (1 - best)
    worst = x_pinch - x_dew  # 0: the pinch is at the feed (no tangent pinch above it)
    # stages at the design reflux, stepping from the top (total condenser), q = 0 feed
    r = REFLUX
    xi, yi = x_dew, zf  # intersection of the operating lines at the feed line
    y_int = zf
    x_int = (y_int - xd / (r + 1)) / (r / (r + 1))  # on the rectifying line
    slope_s = (y_int - xb) / (x_int - xb)
    n = 0
    y = xd
    feed_stage = None
    while n < 400:
        n += 1
        x, _ = x_eq(y, P_TOP)
        if feed_stage is None and x <= x_int:
            feed_stage = n
        if x <= xb:
            break
        if feed_stage is None:
            y = r / (r + 1) * x + xd / (r + 1)
        else:
            y = xb + slope_s * (x - xb)
    # fractional last stage
    t_top = y_eq(xd, P_TOP)[1]  # bubble point of the distillate at the top pressure
    t_bot = y_eq(xb, P_C201_BOT)[1]
    v_top = (r + 1) * sum(d.values())  # kmol/h of vapour from the top tray
    l_top = r * sum(d.values())
    # condenser: the vapour (xd) condensed and cooled to the bubble point: latent heat of the vapour at t_top
    q_cond = (r + 1) * latent(d, t_top)
    # reboiler from the energy balance of the column: feed vapour (dew point) + reboiler = condenser + D + B
    h_f = h_liq(f, t_dew) + latent(f, t_dew)
    h_d = h_liq(d, t_top)
    h_b = h_liq(b, t_bot)
    q_reb = q_cond + h_d + h_b - h_f
    return {"zf": zf, "xd": xd, "xb": xb, "t_dew": t_dew, "x_dew": x_dew, "t_top": t_top, "t_bot": t_bot,
            "rmin": rmin, "pinch_offset": worst, "n_stages": n, "feed_stage": feed_stage,
            "q_cond": q_cond, "q_reb": q_reb, "d": d, "b": b, "f": f, "ovh_m": ovh_m, "ovh_w": ovh_w}


# ---- energies and temperatures of the reaction section -----------------------------------------
def reaction_section(s: dict, col: dict) -> dict:
    """Energy balance around R-101 with the vaporiser E-101 (D-008)."""
    t_dew_ovh = col["t_dew"]
    ovh = kmol(col["ovh_m"], col["ovh_w"])
    # outlet liquid product at T_PRODUCT_BOT: sensible heat of the methanol part, NaOMe with the methanol's
    # heat capacity per kg (ASSUMED), no mixing heat
    cp_meoh = h_liq_comp("MEOH", T_PRODUCT_BOT) / MW["MEOH"] / (T_PRODUCT_BOT - T0)  # kJ/(kg K) mean
    h_prod = PRODUCT * cp_meoh * (T_PRODUCT_BOT - T0) / 3600.0
    h_ovh = h_liq(ovh, t_dew_ovh) + latent(ovh, t_dew_ovh)
    h_caus = s["caustic"] * CP_CAUSTIC * (T_CAUSTIC - T0) / 3600.0
    # methanol feed: mixture of distillate (bubble point at the top pressure) and fresh methanol (298 K),
    # pumped (the pump's work is added to the liquid)
    n_dist = kmol(s["dist"] * (1 - W_H2O_DIST), s["dist"] * W_H2O_DIST)
    n_fresh = kmol(s["fresh"] * (1 - W_H2O_FRESH), s["fresh"] * W_H2O_FRESH)
    t_dist = T_SUBCOOLED
    h_feed_liq = h_liq(n_dist, t_dist) + h_liq(n_fresh, T_FRESH)
    # the feed after the pump, before E-101: pump work (incompressible) added at the end
    n_feed = {c: n_dist[c] + n_fresh[c] for c in n_dist}
    vol = (s["meoh_feed"] / 792.0)  # m3/h, methanol density about 792 kg/m3 (thermo's liquid at 298 K; about 765 at the 329 K of the feed, 3 % more power, below the threshold)
    w_pump = vol * (P_PUMP - P_TOP) / 3600.0 / PUMP_EFF  # kW at the shaft: m3/h*kPa/3600 = kW, divided by the pump efficiency
    h_in_feed = h_feed_liq + vol * (P_PUMP - P_TOP) / 3600.0  # the fluid's share of the work
    # E-101 duty from the closure: everything leaving as overhead vapour and product liquid
    q_needed = h_ovh + h_prod - h_caus - h_in_feed
    # E-101: the share phi of the methanol feed is heated to the dew point of the vapour at P_RBOT (+ SUPERHEAT)
    from scipy.optimize import brentq

    t_sat_meoh = brentq(lambda t: psat("MEOH", t) - P_VAP * 1000.0, 300.0, 400.0)
    t_out = t_sat_meoh + SUPERHEAT
    # per kmol of the feed mixture: vapour enthalpy relative to the mixed liquid at its inlet condition
    n_tot = sum(n_feed.values())
    frac = {c: v / n_tot for c, v in n_feed.items()}
    h_vap_out = sum(frac[c] * (h_liq_comp(c, t_out) + chem(c).EnthalpyVaporization(min(t_out, 0.99 * chem(c).Tc)) * (LATENT_SCALE if c == "MEOH" else 1.0)) for c in frac)
    # (vapour enthalpy above the liquid at T0: sensible to t_out plus the latent heat at t_out)
    h_liq_in_per_kmol = h_in_feed * 3600.0 / n_tot
    dh = h_vap_out - h_liq_in_per_kmol  # kJ/kmol
    phi = q_needed * 3600.0 / (n_tot * dh)
    q_all = n_tot * dh / 3600.0  # kW: all of the methanol feed to the vapour at t_out (the design, D-006)
    return {"q_e101": q_needed, "q_all": q_all, "phi": phi, "t_vap_out": t_out, "w_pump": w_pump, "t_sat_meoh": t_sat_meoh,
            "q_e201": sum(v * (h_liq_comp(c, col["t_top"]) - h_liq_comp(c, T_SUBCOOLED)) for c, v in n_dist.items()) / 3600.0 + 0.0,
            "cp_meoh": cp_meoh, "q_e102": PRODUCT * cp_meoh * (T_PRODUCT_BOT - T_PRODUCT) / 3600.0,
            "h_ovh": h_ovh, "h_prod": h_prod, "h_caus": h_caus, "h_in_feed": h_in_feed,
            "h_in_feed_liq": h_feed_liq}


def comp_mass(**kw: float) -> dict[str, float]:
    tot = sum(kw.values())
    return {k.upper(): v / tot for k, v in kw.items() if v > 0}


def main() -> None:
    s = material()
    col = column(s)
    rs = reaction_section(s, col)

    caustic = s["caustic"]
    ovh_comp = comp_mass(meoh=col["ovh_m"], h2o=col["ovh_w"])
    prod_h2o, prod_naoh, prod_naome = s["prod_h2o"], s["naoh_res_kg"], W_NAOME * PRODUCT
    prod_comp = comp_mass(meoh=s["prod_meoh"], h2o=prod_h2o, naoh=prod_naoh, naome=prod_naome)
    s2_comp = {"MEOH": 1 - W_H2O_FRESH, "H2O": W_H2O_FRESH}
    q = {
        "S1": {"flow": caustic, "temperature": T_CAUSTIC, "pressure": 250.0,
               "composition": {"NAOH": W_CAUSTIC, "H2O": 1 - W_CAUSTIC}},
        "S2": {"flow": s["fresh"], "temperature": T_FRESH, "pressure": P_TOP, "composition": s2_comp},
        "S7": {"flow": s["ovh"], "temperature": col["t_dew"], "pressure": P_TOP, "composition": ovh_comp},
        "S8": {"flow": PRODUCT, "temperature": T_PRODUCT_BOT, "pressure": P_RBOT, "composition": prod_comp},
        "S9": {"flow": PRODUCT, "temperature": T_PRODUCT, "pressure": 120.0, "composition": prod_comp},
        "Q4": {"duty": rs["q_e102"]},
        # duties on the tabulated methanol data (D-009), for the LCI case; DWSIM's are higher
        "Q1": {"duty": rs["q_all"]},
        "Q2": {"duty": col["q_reb"]},
        "Q3": {"duty": col["q_cond"]},
        "Q5": {"duty": rs["q_e201"]},
    }

    print("Sodium methoxide plant, design case (D-004 to D-009)")
    print(f"product {PRODUCT:.1f} kg/h = {PRODUCT * 8000 / 1e6:.1f} kt/a at 8000 h; NaOMe {W_NAOME * PRODUCT:.1f} kg/h")
    print(f"caustic 50 wt% {caustic:.1f} kg/h; fresh methanol {s['fresh']:.1f}; waste water {s['ww']:.1f}")
    print(f"overhead {s['ovh']:.0f}; distillate (recycle) {s['dist']:.0f}; methanol fed to R-101 {s['meoh_feed']:.0f}")
    print(f"per kg product: caustic {caustic / PRODUCT:.4f}, methanol {s['fresh'] / PRODUCT:.4f}, waste water {s['ww'] / PRODUCT:.4f}")
    print("C-201 (McCabe-Thiele on ChemSep NRTL, saturated vapour feed):")
    print(f"  feed y(MeOH) {col['zf']:.4f}, distillate {col['xd']:.6f}, bottoms {col['xb']:.5f} (mole fractions)")
    print(f"  feed dew point {col['t_dew']:.2f} K (the patent's overhead 75 C = 348.15 K is inconsistent with 3.93 wt% water at this pressure; it fits about 138 kPa(a), D-006)")
    print(f"  top bubble point {col['t_top']:.2f} K, bottom {col['t_bot']:.2f} K at {P_C201_BOT:.0f} kPa(a)")
    print(f"  minimum reflux {col['rmin']:.3f} (pinch at x = {col['x_dew'] + col['pinch_offset']:.4f}, the feed's dew-point liquid {col['x_dew']:.4f}), design reflux {REFLUX} = {REFLUX / col['rmin']:.2f} x Rmin")
    print(f"  theoretical stages at R = {REFLUX}: {col['n_stages']} (feed stage {col['feed_stage']}); the patent's lab column: 29")
    print(f"  condenser {col['q_cond'] / 1000:.2f} MW, reboiler {col['q_reb'] / 1000:.2f} MW")
    print("R-101 and E-101:")
    print(f"  energy balance of R-101 asks {rs['q_e101'] / 1000:.2f} MW of E-101: {rs['phi']:.3f} of the methanol feed as vapour")
    print(f"  design (D-006): all of it vaporised, E-101 {rs['q_all'] / 1000:.2f} MW ({(rs['q_all'] / rs['q_e101'] - 1) * 100:.1f} % above the closure)")
    print(f"  E-101 outlet {rs['t_vap_out']:.2f} K (saturation {rs['t_sat_meoh']:.2f} K at {P_VAP:.0f} kPa(a) + {SUPERHEAT} K)")
    print(f"  distillate subcooler E-201 {rs['q_e201']:.1f} kW (bubble point {col['t_top']:.2f} K to {T_SUBCOOLED} K)")
    print(f"  recycle pump shaft {rs['w_pump']:.2f} kW; product cooler E-102 {rs['q_e102']:.1f} kW")
    print("  heat of reaction and of mixing left out (ASSUMED zero), D-008")
    # sensitivity of Rmin: not printed to the output file

    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        cases = {"design": {k: v for k, v in q.items() if k in ("S1", "S2", "S7", "S8", "S9", "Q4")},
                 "lci": {k: v for k, v in q.items() if k in ("S1", "S2", "S7", "S8", "S9", "Q4", "Q1", "Q2", "Q3", "Q5")}}
        # composition keys of the flowsheet are mass fractions
        Path(out).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": cases}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
