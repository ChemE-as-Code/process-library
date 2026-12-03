"""Crude feed, steam rates and energy balance of refinery-distillation-1 (DESIGN.md D-003, D-010).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance: the component splits of the
desalter, the columns, the reflux drum and the stabiliser, and the design specifications for the
combustion air. Core has no petroleum enthalpies and no column energy balance (L-1, L-4), so this
script gives:

- the crude feed S1 on its 32 surrogate lumps, from the facts of the Johan Sverdrup assay (SRC-2)
  and the type splits of D-003; the wash water S3 and the steam S11, S27 and S29 (D-005, D-006,
  D-008);
- from the propagated streams of process/flowsheet.yaml: the temperatures after the pumps and
  mixers and the preheat temperature S9; every duty and power (Q1 to Q14, P1 to P8) and the two
  heater fuels S35 and S38.

Thermodynamics (D-010): hydrocarbons by Peng-Robinson with all binary interaction parameters zero
and the ideal-gas heat capacities, formation enthalpies and critical constants of thermo 0.6.1
(chemicals 1.5.2) for the defined surrogates of process/materials.yaml, each phase given (vapour or
liquid), not flashed: the surrogates' volatility is not that of the cuts they stand for, so the
vaporised share at each heater outlet is set by design (the distillates plus overflash), not by a
flash. Water and steam by IAPWS-97 (thermo), as a phase of their own. The salt is left out of the
enthalpies (1.5 kg/h). This is a screening method: its numbers are concept-stage values, not a
design.

Heat recovery (D-010): the column heat balances give the heat each column must reject (overhead
condensers, pumparounds, product coolers), split into sources with assumed temperature ranges. The
cold crude (with the wash water) takes heat from the hottest sources first with at least 30 K
approach; the preheat temperature S9 is the highest that this matching reaches, rounded down to
5 K. What the crude does not take goes to air above 55 degC and to cooling water below.

It prints checks that are not flowsheet values: the cuts' yields, hydrogen, sulfur and nitrogen,
the desalter's water split, the Peng-Robinson flashes behind the reflux drum and stabiliser vent
splits, the stabiliser temperatures, the heat recovery by source, per-tonne utilities and the
energy closure.

When BALANCE_OUTPUT names a file, the values the flowsheet cites are written there as JSON
(balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals.acentric import LK_omega
from chemicals.elements import simple_formula_parser
from scipy.optimize import brentq
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX
from thermo.phases import IAPWS97

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
STREAMS = {s["id"]: s for s in FS["streams"]}

# ------------------------------------------------------------------ the assay (SRC-2), facts
# TotalEnergies crude oil data sheet Johan Sverdrup (assay 01-Apr-2021): mass distilled on the
# TBP curve (wt-%, light ends included), light ends, and properties of the cuts used below.
TBP = {80: 0.055, 180: 0.165, 240: 0.247, 300: 0.355, 360: 0.474, 560: 0.791}
LIGHT_ENDS = {"C2H6": 0.001, "C3H8": 0.006, "IC4": 0.004, "NC4": 0.010}
LN_SHARE_BELOW_65 = 2.4 / 3.5   # 15-65 degC cut 2.4 wt-% of the 15-80 degC cut's 3.5 wt-%
LN_NAPHTHENES_VOL = 0.106       # 15-80 degC cut: naphthenes 10.6 vol-%, aromatics 0.0
HN_NAPHTHENES_VOL = 0.361       # 80-175 degC cut: naphthenes 36.1 vol-%
HN_AROMATICS_VOL = 0.169        # 80-175 degC cut: aromatics 16.9 vol-%
KER_AROMATICS_VOL = 0.228       # 175-230 degC cut: aromatics 22.8 vol-%
KER_S = 0.0005                  # 175-230 degC cut: 0.05 wt-% S
VGO_S, VGO_N = 0.0100, 0.0017   # 375-565 degC cut: 1.00 wt-% S, total nitrogen 0.17 wt-%
VR_S, VR_N = 0.0184, 0.0058     # residue above 565 degC: 1.84 wt-% S, total nitrogen 0.58 wt-%
RHO = {"crude": 882.8, "naphtha_light": 661.0, "naphtha_heavy": 761.0, "kerosene": 819.0,
       "gas_oil": 877.0, "residue_375": 969.0, "vgo": 931.0, "residue_565": 1033.0}  # kg/m3 at 15 degC

# ------------------------------------------------------------------ choices of this design (DESIGN.md)
KER_NAPHTHENES_VOL = 0.35       # ASSUMED (D-003)
H_VGO, H_VR = 0.120, 0.105      # hydrogen mass fractions, ASSUMED inside PRELIM's ranges (D-003)
# The gas oil lumps of hydrotreating-1's feed (its D-003, fitted to the 230-375 degC cut), unchanged
GO_LUMPS = {"C16": 0.330817, "BCH": 0.330816, "DB": 0.206019, "MN": 0.10301, "PBT": 0.017961,
            "DBT": 0.006514, "DMDBT": 0.003311, "CBZ": 0.001552}
WATER_IN_CRUDE, SALT_IN_CRUDE = 0.002, 30e-6   # as received, ASSUMED (D-005)
WASH_VOL = 0.085                # wash water, v/v on crude (SRC-1 Table 3.52: 7 to 10 % above 875 kg/m3)
WATER_DESALTED = 0.003          # wt-% water left in the desalted crude (SRC-1 section 2.9)
SALT_REMOVAL = 0.95             # ASSUMED (D-005)
LB_PER_BBL = 0.45359237 / 0.158987295   # kg/m3 per lb/bbl
STEAM_LB_BBL = {"kerosene": 6.0, "diesel": 4.0, "ago": 2.0, "ar": 10.0, "vr": 15.0}  # SRC-4 Table 4 note d
EJECTOR_RATIO = 1.2             # kg motive steam per kg of vacuum column overhead, ASSUMED (D-008)
OVERFLASH = 0.03                # vaporised beyond the distillates, share of the crude, ASSUMED (D-006)
REFLUX_ATM = 0.5                # top reflux per kg of unstabilised naphtha, ASSUMED (D-006)
REFLUX_STAB = 2.0               # stabiliser reflux per kg of LPG, ASSUMED (D-007)
T_STAB_FEED = 393.15            # stabiliser feed after E-107, ASSUMED (D-007)
P_TOP_ATM, P_TOP_STAB, P_BOT_STAB = 150.0, 1050.0, 1100.0   # kPa(a), ASSUMED (D-006, D-007)
T_DRAW = {"kero": 463.15, "go": 563.15, "lvgo": 433.15, "hvgo": 573.15, "vr": 628.15}  # K (D-006, D-008)
LVGO_SHARE = 0.40               # of the vacuum gas oil drawn as LVGO, ASSUMED (D-008)
# pumparounds: share of the column's pumparound heat, draw and return temperature (K), ASSUMED (D-006, D-008)
PA_ATM = {"TPA": (0.20, 443.15, 383.15), "MPA": (0.30, 513.15, 453.15), "BPA": (0.50, 593.15, 523.15)}
PA_VAC = {"HVGO PA": (0.70, 573.15, 503.15), "LVGO PA": (0.30, 433.15, 333.15)}
DT_MIN = 30.0                   # K, heat recovery approach, ASSUMED (D-010)
T_AIR_CW = 328.15               # K: rejected heat above to air coolers, below to cooling water (D-010)
ETA_PUMP, ETA_COMP, ETA_MOTOR = 0.70, 0.75, 0.95   # ASSUMED (D-010), as hydrotreating-1
FAN_KW_PER_KW = 0.01            # air cooler fan power per kW of duty, ASSUMED (D-010), as hydrotreating-1
DP = {"reflux": 500.0, "pa": 700.0, "product": 800.0, "vac_product": 1000.0}   # kPa, ASSUMED (D-010)
CASING_LOSS = 0.02              # fired heater wall losses, share of the fuel's LHV, ASSUMED (D-009)
LHV_CH4 = 50.01e3               # kJ/kg, chemicals/chemicals.yaml methane (D-009)

LE = list(LIGHT_ENDS)
NAP = ["NC5", "NC6", "MCP", "NC8", "ECH", "MXY"]
KER = ["NC12", "DEC", "TET", "BT"]
GO = list(GO_LUMPS)
VGO = ["C28", "C18CH", "PHC20", "CHR", "BNT", "BCZ"]
VR = ["C44", "BGP", "DNT", "DBA"]
HC = LE + NAP + KER + GO + VGO + VR

# ------------------------------------------------------------------ property package (D-010)
IDS = [c for c in COMP if c not in ("H2O", "NACL")]
consts, props = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in IDS])
consts = consts.with_new_constants(
    omegas=[o if o is not None else LK_omega(tb, tc, pc) for o, tb, tc, pc in
            zip(consts.omegas, consts.Tbs, consts.Tcs, consts.Pcs)],
    MWs=[COMP[c]["molar_mass"] for c in IDS])
EOS = dict(Tcs=consts.Tcs, Pcs=consts.Pcs, omegas=consts.omegas)
KW = dict(HeatCapacityGases=props.HeatCapacityGases, Hfs=consts.Hfgs, Sfs=[s or 0.0 for s in consts.Sfgs],
          Gfs=[g or 0.0 for g in consts.Gfgs])
LIQ, GAS = CEOSLiquid(PRMIX, EOS, **KW), CEOSGas(PRMIX, EOS, **KW)
FLASH = FlashVL(consts, props, liquid=LIQ, gas=GAS)
MW = {c: COMP[c]["molar_mass"] for c in COMP}
WATER = IAPWS97(T=298.15, P=101325.0)
HF_H2O_G = -241822.0           # J/mol, ideal gas at 298.15 K (thermo 0.6.1 / chemicals 1.5.2)
H_REF_H2O = WATER.to(T=298.15, P=100.0, zs=[1.0]).H()   # J/kg, near-ideal vapour at 298.15 K


def wfrac(el: str, c: str) -> float:
    w = {"H": 1.008, "C": 12.011, "S": 32.06, "N": 14.007}[el]
    return simple_formula_parser(COMP[c]["formula"]).get(el, 0) * w / MW[c]


def kmolh(sid: str) -> dict[str, float]:
    """Component flows of a propagated stream, kmol/h."""
    d = STREAMS[sid]["state"]["design"]
    flow, comp = d["flow"]["value"], d["composition"]
    vals = comp["values"]
    if comp["basis"] == "mass_fraction":
        return {c: flow * x / MW[c] for c, x in vals.items() if x > 0}
    mw = sum(x * MW[c] for c, x in vals.items())
    return {c: flow / mw * x for c, x in vals.items() if x > 0}


def T(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["temperature"]["value"]


def P(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["pressure"]["value"]


def mass(n: dict[str, float]) -> float:
    return sum(v * MW[c] for c, v in n.items())


def part(n: dict[str, float], ids, share: float = 1.0) -> dict[str, float]:
    return {c: n[c] * share for c in ids if n.get(c, 0.0) > 0}


def add(*ns: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def h_water(kmol: float, t: float, p_kpa: float) -> float:
    """kJ/h of water or steam (IAPWS-97), on the ideal-gas formation enthalpy basis."""
    if kmol <= 0:
        return 0.0
    h = WATER.to(T=t, P=p_kpa * 1e3, zs=[1.0]).H()
    return kmol * (HF_H2O_G + MW["H2O"] / 1000.0 * (h - H_REF_H2O))


def H(n: dict[str, float], t: float, p_kpa: float, phase: str) -> float:
    """kJ/h with formation enthalpies: hydrocarbons in the given phase ('l' or 'g') by
    Peng-Robinson, water by IAPWS-97 at (t, p), the salt left out."""
    hc = {c: v for c, v in n.items() if c in IDS and v > 0}
    out = h_water(n.get("H2O", 0.0), t, p_kpa)
    if hc:
        tot = sum(hc.values())
        zs = [hc.get(c, 0.0) / tot for c in IDS]
        ph = (LIQ if phase == "l" else GAS).to(T=t, P=p_kpa * 1e3, zs=zs)
        out += ph.H_reactive() * tot
    return out


def H_flash(n: dict[str, float], t: float, p_kpa: float) -> float:
    """kJ/h of the hydrocarbons at equilibrium (light streams only), water apart."""
    hc = {c: v for c, v in n.items() if c in IDS and v > 0}
    tot = sum(hc.values())
    zs = [hc.get(c, 0.0) / tot for c in IDS]
    return FLASH.flash(T=t, P=p_kpa * 1e3, zs=zs).H_reactive() * tot + h_water(n.get("H2O", 0.0), t, p_kpa)


def T_of_H(f, h: float, lo: float, hi: float) -> float:
    return brentq(lambda t: f(t) - h, lo, hi, xtol=1e-4)


def vol(n: dict[str, float], rho: float) -> float:
    """m3/h of a liquid at its assay density (kg/m3 at 15 degC)."""
    return mass(n) / rho


def pump(n: dict[str, float], rho: float, dp_kpa: float) -> float:
    """Electric power, kW, of a pump: volume x pressure rise over pump and motor efficiency."""
    return vol(n, rho) * dp_kpa / 3600.0 / ETA_PUMP / ETA_MOTOR


# ------------------------------------------------------------------ crude, wash water and steam (D-003, D-005)
def crude_lumps() -> dict[str, float]:
    """Mass fractions of the dry crude on its 32 lumps (D-003)."""
    from thermo import Chemical
    rho = {c: Chemical(COMP[c]["cas"], T=288.15).rhol for c in NAP + KER}  # for the PNA vol-% only
    x = dict(LIGHT_ENDS)
    ln = TBP[80] - sum(LIGHT_ENDS.values())
    hn = TBP[180] - TBP[80]
    rho_p = 0.5 * (rho["NC5"] + rho["NC6"])
    w_n = LN_NAPHTHENES_VOL * rho["MCP"] / (LN_NAPHTHENES_VOL * rho["MCP"] + (1 - LN_NAPHTHENES_VOL) * rho_p)
    x["MCP"] = ln * w_n
    x["NC5"] = ln * (1 - w_n) * LN_SHARE_BELOW_65
    x["NC6"] = ln * (1 - w_n) * (1 - LN_SHARE_BELOW_65)
    vols = {"NC8": 1 - HN_NAPHTHENES_VOL - HN_AROMATICS_VOL, "ECH": HN_NAPHTHENES_VOL, "MXY": HN_AROMATICS_VOL}
    m = {c: v * rho[c] for c, v in vols.items()}
    for c, v in m.items():
        x[c] = hn * v / sum(m.values())
    ker = TBP[240] - TBP[180]
    s_bt = KER_S / wfrac("S", "BT")
    vols = {"NC12": 1 - KER_AROMATICS_VOL - KER_NAPHTHENES_VOL, "DEC": KER_NAPHTHENES_VOL, "TET": KER_AROMATICS_VOL}
    m = {c: v * rho[c] for c, v in vols.items()}
    for c, v in m.items():
        x[c] = ker * (1 - s_bt) * v / sum(m.values())
    x["BT"] = ker * s_bt
    for c, v in GO_LUMPS.items():
        x[c] = (TBP[360] - TBP[240]) * v
    # vacuum gas oil: sulfur and nitrogen lumps from the assay; paraffins = naphthenes and
    # monoaromatics = 2 x polyaromatics (as the gas oil), the polyaromatics fitted to H_VGO
    s, nn = VGO_S / wfrac("S", "BNT"), VGO_N / wfrac("N", "BCZ")
    r = 1 - s - nn
    h_sn = s * wfrac("H", "BNT") + nn * wfrac("H", "BCZ")
    a = wfrac("H", "C28") + wfrac("H", "C18CH")
    b = 2 * wfrac("H", "PHC20") + wfrac("H", "CHR")
    y = (H_VGO - h_sn - r / 2 * a) / (b - 1.5 * a)
    q = (r - 3 * y) / 2
    vgo = TBP[560] - TBP[360]
    for c, v in {"BNT": s, "BCZ": nn, "C28": q, "C18CH": q, "PHC20": 2 * y, "CHR": y}.items():
        x[c] = vgo * v
    # vacuum residue: sulfur and nitrogen lumps from the assay, the paraffin lump fitted to H_VR
    s, nn = VR_S / wfrac("S", "DNT"), VR_N / wfrac("N", "DBA")
    r = 1 - s - nn
    h_sn = s * wfrac("H", "DNT") + nn * wfrac("H", "DBA")
    q = (H_VR - h_sn - r * wfrac("H", "BGP")) / (wfrac("H", "C44") - wfrac("H", "BGP"))
    vr = 1 - TBP[560]
    for c, v in {"DNT": s, "DBA": nn, "C44": q, "BGP": r - q}.items():
        x[c] = vr * v
    return x


def main() -> None:
    out: dict[str, dict] = {}
    x = crude_lumps()
    f_hc = 1 - WATER_IN_CRUDE - SALT_IN_CRUDE
    s1 = {c: round(v * f_hc, 7) for c, v in x.items()}
    s1["H2O"], s1["NACL"] = WATER_IN_CRUDE, SALT_IN_CRUDE
    crude = STREAMS["S1"]["state"]["design"]["flow"]["value"]
    crude_t = crude / 1000.0
    dry = crude * f_hc
    out["S1"] = {"composition": {"basis": "mass_fraction", "values": s1}}
    wash = round(WASH_VOL * crude / RHO["crude"] * 1000.0, 0)
    out["S3"] = {"flow": wash}

    # steam (SRC-4 Table 4 note d, per barrel of each fraction at the assay's densities)
    bbl = lambda kg, rho: kg / rho / 0.158987295
    kg = lambda share: dry * share
    st_atm = LB_PER_BBL * 0.158987295 * (
        STEAM_LB_BBL["kerosene"] * bbl(kg(TBP[240] - TBP[180]), RHO["kerosene"])
        + STEAM_LB_BBL["diesel"] * bbl(kg(TBP[300] - TBP[240]), RHO["gas_oil"])
        + STEAM_LB_BBL["ago"] * bbl(kg(TBP[360] - TBP[300]), RHO["gas_oil"])
        + STEAM_LB_BBL["ar"] * bbl(kg(1 - TBP[360]), RHO["residue_375"]))
    st_vac = LB_PER_BBL * 0.158987295 * STEAM_LB_BBL["vr"] * bbl(kg(1 - TBP[560]), RHO["residue_565"])
    out["S11"] = {"flow": round(st_atm, 1)}
    out["S27"] = {"flow": round(st_vac, 1)}
    out["S29"] = {"flow": round(EJECTOR_RATIO * st_vac, 1)}

    n = {sid: kmolh(sid) for sid in STREAMS if STREAMS[sid].get("kind") != "energy"
         and "flow" in STREAMS[sid]["state"]["design"]}

    # ---------------------------------------------------------- pumps P-101, P-102, P-103, P-104
    def pump_out(sid_in: str, sid_out: str, rho: float) -> tuple[float, float]:
        kw = pump(n[sid_in], rho, P(sid_out) - P(sid_in))
        h = H(n[sid_in], T(sid_in), P(sid_in), "l") + kw * ETA_MOTOR * 3600.0
        t = T_of_H(lambda tt: H(n[sid_in], tt, P(sid_out), "l"), h, T(sid_in), T(sid_in) + 20)
        return t, kw

    t2, p1 = pump_out("S1", "S2", RHO["crude"])
    t8, p3 = pump_out("S7", "S8", RHO["crude"])
    t25, p7 = pump_out("S15", "S25", RHO["residue_375"])
    rho_nap = 1.0 / ((TBP[80] - 0.021) / (TBP[180] - 0.021) / RHO["naphtha_light"]
                     + (TBP[180] - TBP[80]) / (TBP[180] - 0.021) / RHO["naphtha_heavy"])
    t20, p6 = pump_out("S17", "S20", rho_nap)
    out["S2"], out["S8"], out["S25"], out["S20"] = ({"temperature": round(t, 2)} for t in (t2, t8, t25, t20))
    out["P1"], out["P3"], out["P7"], out["P6"] = ({"duty": round(p, 1)} for p in (p1, p3, p7, p6))
    p2 = 0.1125 * crude_t                       # desalter grids (SRC-1 section 3.9)
    out["P2"] = {"duty": round(p2, 1)}

    # ---------------------------------------------------------- wash water mixing, desalter
    h4 = H(n["S1"], t2, P("S4"), "l") + H(n["S3"], T("S3"), P("S4"), "l")
    n4 = add(n["S2"], n["S3"])
    t4 = T_of_H(lambda tt: H(n4, tt, P("S4"), "l"), h4, 290, 320)
    out["S4"] = {"temperature": round(t4, 2)}
    w_in = n4["H2O"] * MW["H2O"]
    hc_salt = mass({c: v for c, v in n4.items() if c != "H2O"}) - n4.get("NACL", 0) * MW["NACL"] * SALT_REMOVAL
    w_left = WATER_DESALTED / (1 - WATER_DESALTED) * hc_salt
    print(f"Desalter: water in {w_in:.0f} kg/h, left in the crude {w_left:.0f} kg/h: "
          f"H2O to brine {1 - w_left / w_in:.5f} (V101 recovery)")

    # ---------------------------------------------------------- atmospheric column C-101 (D-006)
    s10 = n["S10"]
    vap = add(part(s10, LE + NAP + KER + GO + ["H2O"]))
    m_vgo = mass(part(s10, VGO))
    of = OVERFLASH * mass(part(s10, HC)) / m_vgo
    vap = add(vap, part(s10, VGO, of))
    liq = add(part(s10, VGO, 1 - of), part(s10, VR))
    h10 = H(vap, T("S10"), P("S10"), "g") + H(liq, T("S10"), P("S10"), "l")
    print(f"Flash zone: {100 * mass(part(vap, HC)) / mass(part(s10, HC)):.1f} wt-% of the crude vaporised "
          f"(distillates {100 * (TBP[360]):.1f} wt-% plus overflash {100 * OVERFLASH:.0f})")

    # overhead: top temperature = dew point of the net overhead's hydrocarbons at their partial pressure
    ov = n["S12"]
    ov_hc = part(ov, LE + NAP)
    y_hc = sum(ov_hc.values()) / (sum(ov_hc.values()) + ov["H2O"])
    zs = [ov_hc.get(c, 0.0) / sum(ov_hc.values()) for c in IDS]
    t_top = FLASH.flash(VF=1.0, P=P_TOP_ATM * 1e3 * y_hc, zs=zs).T
    p_w = P_TOP_ATM * (1 - y_hc)
    print(f"C-101 top: {t_top:.1f} K, dew point of the naphtha at {P_TOP_ATM * y_hc:.0f} kPa partial pressure; "
          f"steam partial pressure {p_w:.0f} kPa")

    # drum S12 at 313.15 K: hydrocarbons in the drum's split (V102), water liquid
    s16, s17, s18 = n["S16"], n["S17"], n["S18"]
    h12 = H(s16, T("S12"), P("S12"), "g") + H(s17, T("S12"), P("S12"), "l") + H(s18, T("S12"), P("S12"), "l")
    reflux = {c: v * REFLUX_ATM for c, v in s17.items()}
    q_cond = (H(ov, t_top, P_TOP_ATM, "g") - h12
              + H(reflux, t_top, P_TOP_ATM, "g") - H(reflux, T("S12"), P("S12"), "l")) / 3600.0
    h_in = h10 + H(n["S11"], T("S11"), P("S11"), "g")
    h_ar = H(n["S15"], T("S15"), P("S15"), "l")
    h_kero_d = H(n["S13"], T_DRAW["kero"], P("S15"), "l")
    h_go_d = H(n["S14"], T_DRAW["go"], P("S15"), "l")
    q_kero = (h_kero_d - H(n["S13"], T("S13"), P("S13"), "l")) / 3600.0
    q_go = (h_go_d - H(n["S14"], T("S14"), P("S14"), "l")) / 3600.0
    q_c101 = (h_in - h12 - H(n["S13"], T("S13"), P("S13"), "l") - H(n["S14"], T("S14"), P("S14"), "l") - h_ar) / 3600.0
    q_pa = q_c101 - q_cond - q_kero - q_go
    if q_pa <= 0:
        raise SystemExit(f"C-101: no heat left for pumparounds ({q_pa:.0f} kW)")
    sources = [("C101", "overhead condenser", t_top, T("S12"), q_cond),
               ("C101", "kerosene rundown", T_DRAW["kero"], T("S13"), q_kero),
               ("C101", "gas oil rundown", T_DRAW["go"], T("S14"), q_go)]
    sources += [("C101", k, t1, t2_, sh * q_pa) for k, (sh, t1, t2_) in PA_ATM.items()]

    # ---------------------------------------------------------- stabiliser C-104 (D-007)
    s21, s23, s24 = n["S21"], n["S23"], n["S24"]
    zs = [s23.get(c, 0.0) / sum(s23.values()) for c in IDS]
    t_top_s = FLASH.flash(VF=1.0, P=P_TOP_STAB * 1e3, zs=zs).T
    p_bub_lpg = FLASH.flash(VF=0.0, T=T("S23"), zs=zs).P / 1e3
    zs = [s24.get(c, 0.0) / sum(s24.values()) for c in IDS]
    t_bot_s = FLASH.flash(VF=0.0, P=P_BOT_STAB * 1e3, zs=zs).T
    refl_s = {c: v * REFLUX_STAB for c, v in s23.items()}
    ovs = add(s23, refl_s)
    q_cond_s = (H(ovs, t_top_s, P_TOP_STAB, "g") - H(ovs, T("S23"), P("S23"), "l")) / 3600.0
    h21 = H_flash(n["S19"], T("S19"), P("S19")) + H(n["S20"], t20, P("S21"), "l")
    t21 = T_of_H(lambda tt: H_flash(s21, tt, P("S21")), h21, 290, 340)
    out["S21"] = {"temperature": round(t21, 2)}
    zs = [s21.get(c, 0.0) / sum(s21.values()) for c in IDS]
    p_bub = FLASH.flash(VF=0.0, T=t21, zs=zs).P / 1e3
    h_feed = H_flash(s21, T_STAB_FEED, P("S21"))
    q_e107 = (h_feed - h21) / 3600.0
    h_bot = H(s24, t_bot_s, P_BOT_STAB, "l")
    q_reb = (H(s23, T("S23"), P("S23"), "l") + h_bot) / 3600.0 + q_cond_s - h_feed / 3600.0
    t_bot_after = T_of_H(lambda tt: H(s24, tt, P_BOT_STAB, "l"), h_bot - q_e107 * 3600.0, 300, t_bot_s)
    q_nap = (h_bot - q_e107 * 3600.0 - H(s24, T("S24"), P("S24"), "l")) / 3600.0
    out["Q7"] = {"duty": round(q_reb, 1)}
    out["Q10"] = {"duty": round(q_cond_s + q_nap, 1)}
    print(f"C-104: top {t_top_s:.1f} K, bottom {t_bot_s:.1f} K at {P_BOT_STAB:.0f} kPa(a); LPG bubble point "
          f"{p_bub_lpg:.0f} kPa(a) at {T('S23'):.2f} K (total condenser at {P('S23'):.0f}); feed bubble point {p_bub:.0f} "
          f"kPa(a) at {t21:.1f} K (fed at {P('S21'):.0f}); condenser {q_cond_s:.0f} kW, reboiler {q_reb:.0f} kW, "
          f"E-107 {q_e107:.0f} kW (bottoms leave it at {t_bot_after:.1f} K), naphtha cooler {q_nap:.0f} kW")
    print(f"LPG: {100 * s23.get('C2H6', 0) / sum(s23.values()):.1f} mol-% ethane, "
          f"{100 * s23.get('NC5', 0) * MW['NC5'] / mass(s23):.1f} wt-% pentanes")

    # ---------------------------------------------------------- off-gas compressor K-101 (D-007)
    g = n["S16"]
    zs_g = [g.get(c, 0.0) / sum(g.values()) for c in IDS]
    tot_g = sum(g.values())

    def stage(t1: float, p1: float, p2: float) -> tuple[float, float]:
        s1_ = FLASH.flash(T=t1, P=p1 * 1e3, zs=zs_g).S()
        t_s = brentq(lambda t: FLASH.flash(T=t, P=p2 * 1e3, zs=zs_g).S() - s1_, t1, t1 + 300, xtol=1e-4)
        h1 = FLASH.flash(T=t1, P=p1 * 1e3, zs=zs_g).H_reactive() * tot_g
        dh = (FLASH.flash(T=t_s, P=p2 * 1e3, zs=zs_g).H_reactive() * tot_g - h1) / ETA_COMP
        t2_ = brentq(lambda t: FLASH.flash(T=t, P=p2 * 1e3, zs=zs_g).H_reactive() * tot_g - (h1 + dh), t1, t1 + 400, xtol=1e-4)
        return t2_, dh / 3600.0

    p_mid = math.sqrt(P("S16") * P("S19"))
    ta, wa = stage(T("S16"), P("S16"), p_mid)
    tb, wb = stage(T("S19"), p_mid, P("S19"))
    hc = lambda t, p: FLASH.flash(T=t, P=p * 1e3, zs=zs_g).H_reactive() * tot_g / 3600.0
    q_k = hc(ta, p_mid) - hc(T("S19"), p_mid) + hc(tb, P("S19")) - hc(T("S19"), P("S19"))
    out["P5"] = {"duty": round((wa + wb) / ETA_MOTOR, 1)}
    out["Q11"] = {"duty": round(q_k, 1)}

    # ---------------------------------------------------------- vacuum column C-105 (D-008)
    s26 = n["S26"]
    vap_v, liq_v = part(s26, VGO), part(s26, VR)
    h26 = H(vap_v, T("S26"), P("S26"), "g") + H(liq_v, T("S26"), P("S26"), "l")
    s28 = n["S28"]
    h28 = H(s28, T("S28"), P("S28"), "g")
    h_in_v = h26 + H(n["S27"], T("S27"), P("S27"), "g")
    h32 = H(n["S32"], T("S32"), P("S32"), "l")
    h33 = H(n["S33"], T("S33"), P("S33"), "l")
    q_c105 = (h_in_v - h28 - h32 - h33) / 3600.0
    lv, hv = {c: v * LVGO_SHARE for c, v in n["S32"].items()}, {c: v * (1 - LVGO_SHARE) for c, v in n["S32"].items()}
    q_lv = (H(lv, T_DRAW["lvgo"], P("S32"), "l") - H(lv, T("S32"), P("S32"), "l")) / 3600.0
    q_hv = (H(hv, T_DRAW["hvgo"], P("S32"), "l") - H(hv, T("S32"), P("S32"), "l")) / 3600.0
    q_vr = (H(n["S33"], T_DRAW["vr"], P("S33"), "l") - h33) / 3600.0
    q_pav = q_c105 - q_lv - q_hv - q_vr
    if q_pav <= 0:
        raise SystemExit(f"C-105: no heat left for pumparounds ({q_pav:.0f} kW)")
    sources += [("C105", "LVGO rundown", T_DRAW["lvgo"], T("S32"), q_lv),
                ("C105", "HVGO rundown", T_DRAW["hvgo"], T("S32"), q_hv),
                ("C105", "vacuum residue rundown", T_DRAW["vr"], T("S33"), q_vr)]
    sources += [("C105", k, t1, t2_, sh * q_pav) for k, (sh, t1, t2_) in PA_VAC.items()]
    print(f"Vacuum flash zone: {100 * mass(vap_v) / mass(s26):.1f} wt-% of the residue vaporised")

    # ejectors and condensers (D-008)
    h30 = h28 + H(n["S29"], T("S29"), P("S29"), "g")
    t30 = T_of_H(lambda tt: H(n["S30"], tt, P("S30"), "g"), h30, 380, 600)
    out["S30"] = {"temperature": round(t30, 2)}
    q14 = (h30 - H(n["S31"], T("S31"), P("S31"), "l")) / 3600.0
    out["Q14"] = {"duty": round(q14, 1)}
    h34 = H(n["S18"], T("S18"), P("S34"), "l") + H(n["S31"], T("S31"), P("S34"), "l")
    t34 = T_of_H(lambda tt: H(n["S34"], tt, P("S34"), "l"), h34, 300, 360)
    out["S34"] = {"temperature": round(t34, 2)}

    # ---------------------------------------------------------- heat recovery and preheat (D-010)
    # the stabiliser reboiler takes its duty from the bottom pumparound first
    bpa = next(i for i, s in enumerate(sources) if s[1] == "BPA")
    blk, name, t1, t2_, qq = sources[bpa]
    if t1 - DT_MIN < t_bot_s:
        raise SystemExit(f"BPA ({t1:.0f} K) cannot reboil the stabiliser at {t_bot_s:.0f} K")
    t_split = t1 - (t1 - t2_) * q_reb / qq
    sources[bpa] = (blk, name, t_split, t2_, qq - q_reb)

    n7, n4h = n["S7"], n4
    h_s4 = H(n4h, t4, P("S4"), "l")
    cold_e101 = lambda tt: H(n4h, tt, P("S5"), "l") / 3600.0
    cold_e102 = lambda tt: H(n7, tt, P("S9"), "l") / 3600.0
    h_s8 = H(n7, t8, P("S8"), "l") / 3600.0

    def match(t_ph: float, record: bool = False):
        """Hottest-first matching of the hot sources to the crude, 1 K slices; None if infeasible."""
        left = [[s[0], s[1], s[2], s[3], s[4], 0.0] for s in sources]   # remaining hot top T, used heat
        used = {("C101", "E102"): 0.0, ("C101", "E101"): 0.0, ("C105", "E102"): 0.0, ("C105", "E101"): 0.0}
        slices = []
        tt = t_ph
        while tt > T("S5") + 1e-9:
            lo = max(T("S5"), tt - 1.0)
            slices.append(("E102", tt, cold_e102(tt) - cold_e102(lo) if lo > t8 else cold_e102(tt) - h_s8))
            tt = lo
        tt = T("S5")
        while tt > t4 + 1e-9:
            lo = max(t4, tt - 1.0)
            slices.append(("E101", tt, cold_e101(tt) - cold_e101(lo)))
            tt = lo
        for unit, t_c, dq in slices:
            need = dq
            # take from the source with the highest remaining temperature that is hot enough
            while need > 1e-9:
                cand = [s for s in left if s[4] - s[5] > 1e-9 and s[2] - DT_MIN >= t_c - 1e-9]
                if not cand:
                    return None
                s = max(cand, key=lambda s: s[2])
                take = min(need, s[4] - s[5])
                q_total = s[4]
                s[5] += take
                s[2] = s[2] - (s[2] - s[3]) * take / max(q_total - (s[5] - take), 1e-12)
                used[(s[0], unit)] += take
                need -= take
        return used, left

    lo_t, hi_t = 500.0, T("S10") - 10.0
    if match(lo_t) is None:
        raise SystemExit("preheat infeasible even at 500 K")
    t_max = brentq(lambda tt: 1.0 if match(tt) is not None else -1.0, lo_t, hi_t, xtol=0.05) if match(hi_t) is None else hi_t
    t9 = math.floor((t_max - 273.15) / 5.0) * 5.0 + 273.15
    out["S9"] = {"temperature": round(t9, 2)}
    used, left = match(t9)
    out["Q3"] = {"duty": round(used[("C101", "E102")], 1)}
    out["Q4"] = {"duty": round(used[("C105", "E102")], 1)}
    out["Q5"] = {"duty": round(used[("C101", "E101")], 1)}
    out["Q6"] = {"duty": round(used[("C105", "E101")], 1)}
    rej = {("C101", "air"): 0.0, ("C101", "cw"): 0.0, ("C105", "air"): 0.0, ("C105", "cw"): 0.0}
    for blk, name, t_hot, t_cold, qq, u in left:
        rest = qq - u
        if rest <= 1e-9:
            continue
        if t_hot <= T_AIR_CW:
            rej[(blk, "cw")] += rest
        elif t_cold >= T_AIR_CW:
            rej[(blk, "air")] += rest
        else:
            f_air = (t_hot - T_AIR_CW) / (t_hot - t_cold)
            rej[(blk, "air")] += rest * f_air
            rej[(blk, "cw")] += rest * (1 - f_air)
    out["Q8"] = {"duty": round(rej[("C101", "air")], 1)}
    out["Q9"] = {"duty": round(rej[("C101", "cw")], 1)}
    if rej[("C105", "cw")] > 1.0:   # the vacuum products leave above 55 degC: no cooling water there
        raise SystemExit(f"C-105 rejects {rej[('C105', 'cw')]:.0f} kW below {T_AIR_CW} K: add its cooling water stream")
    out["Q12"] = {"duty": round(rej[("C105", "air")] + rej[("C105", "cw")], 1)}

    # ---------------------------------------------------------- fired heaters (D-009)
    q1 = (h10 - H(n7, t9, P("S9"), "l")) / 3600.0
    q2 = (h26 - H(n["S25"], t25, P("S25"), "l")) / 3600.0
    out["Q1"] = {"duty": round(q1, 1)}
    out["Q2"] = {"duty": round(q2, 1)}

    def fuel_for(q: float, fuel_sid: str, air_sid: str, flue_sid: str) -> float:
        air_per_fuel = STREAMS[air_sid]["state"]["design"]["flow"]["value"] / STREAMS[fuel_sid]["state"]["design"]["flow"]["value"]
        n_air = {c: v / STREAMS[air_sid]["state"]["design"]["flow"]["value"] for c, v in n[air_sid].items()}

        def heat_kw(fuel_kg_h: float) -> float:
            air = {c: v * fuel_kg_h * air_per_fuel for c, v in n_air.items()}
            ch4 = fuel_kg_h / MW["CH4"]
            flue = add(air, {"O2": -2 * ch4, "CO2": ch4})
            h_in_ = H({"CH4": ch4}, 298.15, 101.325, "g") + H(air, 298.15, 101.325, "g")
            h_out = H(flue, T(flue_sid), P(flue_sid), "g") + h_water(2 * ch4, T(flue_sid), P(flue_sid))
            return (h_in_ - h_out) / 3600.0 - CASING_LOSS * fuel_kg_h * LHV_CH4 / 3600.0

        return brentq(lambda f: heat_kw(f) - q, 1.0, 100000.0)

    f1 = fuel_for(q1, "S35", "S36", "S37")
    f2 = fuel_for(q2, "S38", "S39", "S40")
    out["S35"] = {"flow": round(f1, 2)}
    out["S38"] = {"flow": round(f2, 2)}

    # ---------------------------------------------------------- column pumps and fans (D-010)
    def pa_flow(qq: float, comp: dict[str, float], t_in: float, t_out: float) -> dict[str, float]:
        unit = {c: v / mass(comp) for c, v in comp.items()}            # kmol per kg
        dh = (H(unit, t_in, 500, "l") - H(unit, t_out, 500, "l"))      # kJ per kg
        return {c: v * qq * 3600.0 / dh for c, v in unit.items()}       # kmol/h circulating

    p_c101 = pump(reflux, rho_nap, DP["reflux"])
    p_c101 += pump(pa_flow(PA_ATM["TPA"][0] * q_pa, n["S13"], *PA_ATM["TPA"][1:]), RHO["kerosene"], DP["pa"])
    p_c101 += pump(pa_flow(PA_ATM["MPA"][0] * q_pa, n["S13"], *PA_ATM["MPA"][1:]), RHO["kerosene"], DP["pa"])
    p_c101 += pump(pa_flow(PA_ATM["BPA"][0] * q_pa, n["S14"], *PA_ATM["BPA"][1:]), RHO["gas_oil"], DP["pa"])
    p_c101 += pump(n["S13"], RHO["kerosene"], DP["product"]) + pump(n["S14"], RHO["gas_oil"], DP["product"])
    p_c101 += FAN_KW_PER_KW * rej[("C101", "air")]
    p_c105 = pump(pa_flow(PA_VAC["HVGO PA"][0] * q_pav, n["S32"], *PA_VAC["HVGO PA"][1:]), RHO["vgo"], DP["pa"])
    p_c105 += pump(pa_flow(PA_VAC["LVGO PA"][0] * q_pav, n["S32"], *PA_VAC["LVGO PA"][1:]), RHO["vgo"], DP["pa"])
    p_c105 += pump(n["S32"], RHO["vgo"], DP["vac_product"]) + pump(n["S33"], RHO["residue_565"], DP["vac_product"])
    p_c105 += FAN_KW_PER_KW * rej[("C105", "air")]
    out["P4"] = {"duty": round(p_c101, 1)}
    out["P8"] = {"duty": round(p_c105, 1)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ---------------------------------------------------------- checks (printed only)
    print("Cuts per t of dry crude (kg), hydrogen, sulfur and nitrogen of the lumps:")
    for name, ids in (("refinery gas+LPG", LE), ("naphtha", NAP), ("kerosene", KER), ("gas oil", GO),
                      ("vacuum gas oil", VGO), ("vacuum residue", VR)):
        m = sum(x[c] for c in ids)
        print(f"  {name:16s} {1000 * m:6.1f}  H {100 * sum(x[c] * wfrac('H', c) for c in ids) / m:5.2f} %  "
              f"S {100 * sum(x[c] * wfrac('S', c) for c in ids) / m:5.3f} %  N {1e6 * sum(x[c] * wfrac('N', c) for c in ids) / m:6.0f} mg/kg")
    print(f"  crude: H {100 * sum(x[c] * wfrac('H', c) for c in HC):.2f} %, S {100 * sum(x[c] * wfrac('S', c) for c in HC):.3f} % "
          f"(assay 0.81), N {100 * sum(x[c] * wfrac('N', c) for c in HC):.3f} % (assay 0.17)")
    m12 = {c: v * MW[c] for c, v in n["S12"].items()}
    tot_hc = sum(v for c, v in m12.items() if c != "H2O")
    zs12 = [n["S12"].get(c, 0.0) / sum(part(n["S12"], LE + NAP).values()) for c in IDS]
    r = FLASH.flash(T=T("S12"), P=P("S12") * 1e3, zs=zs12)
    print(f"PR flash of the condensed overhead (no water) at {T('S12'):.2f} K, {P('S12'):.0f} kPa(a): vapour share of",
          ", ".join(f"{c} {r.VF * r.gas.zs[IDS.index(c)] / zs12[IDS.index(c)]:.3f}" for c in LE + NAP))
    print(f"Steam: atmospheric {st_atm / crude_t:.1f} kg/t crude, vacuum stripping {st_vac / crude_t:.1f}, ejectors "
          f"{EJECTOR_RATIO * st_vac / crude_t:.1f} kg/t crude; vacuum total {(1 + EJECTOR_RATIO) * st_vac / mass(n['S15']) * 1000:.1f} kg/t residue")
    print(f"C-101 heat to reject {q_c101:.0f} kW: condenser {q_cond:.0f} (top {t_top:.1f} K), kerosene {q_kero:.0f}, "
          f"gas oil {q_go:.0f}, pumparounds {q_pa:.0f}; C-105 {q_c105:.0f} kW: pumparounds {q_pav:.0f}, products {q_lv + q_hv + q_vr:.0f}")
    print(f"Preheat: the matching reaches {t_max:.1f} K; design S9 {t9:.2f} K ({t9 - 273.15:.0f} degC); "
          f"E-101 {cold_e101(T('S5')) - h_s4 / 3600.0:.0f} kW, E-102 {cold_e102(t9) - h_s8:.0f} kW")
    for blk, name, t_hot, t_cold, qq, u in left:
        print(f"  {blk} {name:24s} {qq:9.0f} kW, recovered {u:9.0f} kW")
    ar_t = mass(n["S15"]) / 1000.0
    elec = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"))
    elec_v = out["P7"]["duty"] + out["P8"]["duty"]
    cw = sum(out[k]["duty"] for k in ("Q9", "Q10", "Q11", "Q14"))
    cw_v = out["Q14"]["duty"]
    print(f"Per t of crude: crude heater {q1 * 3.6 / crude_t:.0f} MJ absorbed, fuel {f1 * LHV_CH4 / 1000 / crude_t:.0f} MJ LHV; "
          f"vacuum heater {q2 * 3.6 / crude_t:.0f} MJ absorbed, fuel {f2 * LHV_CH4 / 1000 / crude_t:.0f} MJ LHV "
          f"({f2 * LHV_CH4 / 1000 / ar_t:.0f} MJ per t of residue); total fuel {(f1 + f2) * LHV_CH4 / 1000 / crude_t:.0f} MJ, "
          f"{(f1 + f2) / crude_t:.2f} kg CH4, CO2 {(f1 + f2) / MW['CH4'] * MW['CO2'] / crude_t:.1f} kg")
    print(f"Per t of crude: electricity {elec / crude_t:.2f} kWh (vacuum part {elec_v / ar_t:.2f} kWh per t residue); "
          f"cooling water {cw / crude_t:.1f} kWh (vacuum part {cw_v / ar_t:.1f} per t residue), air {(rej[('C101', 'air')] + rej[('C105', 'air')]) / crude_t:.1f} kWh; "
          f"steam {(st_atm + (1 + EJECTOR_RATIO) * st_vac) / crude_t:.1f} kg")
    print("Powers kW: " + ", ".join(f"{k} {out[k]['duty']:.0f}" for k in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8")))

    # energy closure: feeds + heater duties + pump work = products + rejected heat
    feeds_h = (H(n["S1"], T("S1"), P("S1"), "l") + H(n["S3"], T("S3"), P("S3"), "l")
               + H(n["S11"], T("S11"), P("S11"), "g") + H(n["S27"], T("S27"), P("S27"), "g")
               + H(n["S29"], T("S29"), P("S29"), "g")) / 3600.0
    prods_h = (H(n["S6"], T("S6"), P("S6"), "l") + H(n["S13"], T("S13"), P("S13"), "l") + H(n["S14"], T("S14"), P("S14"), "l")
               + H(n["S23"], T("S23"), P("S23"), "l") + H(n["S24"], T("S24"), P("S24"), "l")
               + h32 + h33 + H(n["S34"], t34, P("S34"), "l")) / 3600.0
    work = (p1 + p3 + p6 + p7) * ETA_MOTOR + (wa + wb)
    rejected = sum(out[k]["duty"] for k in ("Q8", "Q9", "Q10", "Q11", "Q12", "Q14"))
    print(f"Energy closure: in {feeds_h + q1 + q2 + work:.0f} kW, out {prods_h + rejected:.0f} kW, "
          f"difference {feeds_h + q1 + q2 + work - prods_h - rejected:.1f} kW")


if __name__ == "__main__":
    main()
