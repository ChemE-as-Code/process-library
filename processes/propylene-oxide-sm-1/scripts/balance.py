"""What core cannot calculate in the PO/SM plant (DESIGN.md D-012).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml:
conversions, specified splits, three recycles and six design specifications. This script reads
the propagated streams and gives:

- the temperatures of the column products (bubble and dew points at the column pressures), of
  mixed streams (adiabatic), of the compressor discharges and of the cooled reactor effluent;
- the duties Q1 to Q32: reactors and condensers from enthalpy balances on formation enthalpies,
  columns with a reflux of REFLUX_FACTOR times Underwood's minimum, never below REFLUX_MIN;
- the powers P1 to P5;
- the split of E-301 and its vent condenser E-302 from vapour-liquid equilibrium (D-006). It stops
  when the split fractions in the flowsheet do not meet it.

Enthalpy basis: ideal gas at 298.15 K with formation enthalpies (thermo 0.6.1), so the heats of
reaction are inside the balances; a liquid subtracts its heat of vaporisation at its temperature.
Propylene dissolved above 340 K keeps its heat of vaporisation at 340 K (it is close to its
critical temperature, 364 K). Three values are not from the package:
- the hydroperoxide's formation enthalpy is set so that C8H10 + O2 -> C8H10O2 releases 101 kJ/mol
  in the liquid, the value of MIDDEN (Yong and Keys 2021);
- the heavies lump ADD (C3H6O + C8H10O) takes the ether ETH's heat capacity and heat of
  vaporisation per kg and its vapour pressure; its liquid formation enthalpy is that of its two
  parts less 90 kJ/mol (all ASSUMED);
- sodium hydroxide and benzoate are aqueous ions with the formation enthalpies of the package's CRC
  table; the benzoate ion takes the liquid acid's (heat of solution and ionisation left out,
  ASSUMED). The neutralisation then releases what H+ + OH- -> H2O does, 55.8 kJ/mol. Their
  sensible heat is left out (0.4 % of the wash by mass).
Phase equilibrium: Raoult's law with thermo's vapour pressures (extrapolated in 1/T for
propylene above 350 K); ideal gases. Oxygen with propylene in E-301 and E-302 is
Peng-Robinson instead, interaction parameter 0 (ASSUMED). Heats of mixing, pressure effects and heat losses left out.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462
GASES = ("H2", "N2", "O2", "CO2")  # never condensed
SALTS = ("NAOH", "NABZ")  # aqueous ions: formation enthalpy only, no vapour pressure
LIGHT = GASES + SALTS

# design choices, ASSUMED unless a source is named (DESIGN.md)
REFLUX_FACTOR = 1.3  # reflux / Underwood minimum, a common design factor
REFLUX_MIN = 0.3  # least reflux of the easy splits; a column's own "floor" below goes before it (D-007, D-008)
REFLUX_C304 = 5.0  # lumped extractive train: no Underwood estimate (D-007)
COLUMNS = {  # pressures kPa(a), keys, feed, distillate and bottoms streams, distillate phase
    "C201": {"top": 17.0, "bot": 20.0, "lk": "EB", "hk": "EBHP", "F": "S9", "D": "S10", "B": "S11", "vap": False},
    "C301": {"top": 1800.0, "bot": 1820.0, "lk": "C3", "hk": "PO", "F": "S20", "D": "S21", "B": "S22", "vap": True},
    "C302": {"top": 400.0, "bot": 420.0, "lk": "C3", "hk": "PO", "F": "S22", "D": "S23", "B": "S26", "vap": True},
    "C303": {"top": 150.0, "bot": 180.0, "lk": "PO", "hk": "EB", "F": "S26", "D": "S27", "B": "S28", "vap": False, "floor": 0.8},
    "C401": {"top": 10.0, "bot": 15.0, "lk": "EB", "hk": "ACP", "F": "S31", "D": "S32", "B": "S33", "vap": False},
    "C402": {"top": 5.0, "bot": 8.0, "lk": "MBA", "hk": "ADD", "F": "S33", "D": "S34", "B": "S35", "vap": False},
    "C501": {"top": 10.0, "bot": 16.0, "lk": "STY", "hk": "ACP", "F": "S40", "D": "S42", "B": "S43", "vap": False, "floor": 0.5},
    "C502": {"top": 5.0, "bot": 8.0, "lk": "MBA", "hk": "ETH", "F": "S43", "D": "S44", "B": "S45", "vap": False},
}
OXIDISER_HEAT = 75.3  # kJ per mol hydroperoxide made: 18,000 cal, US 4,066,706 A example 3
OXIDATION_ENTHALPY = -101.0e3  # kJ/kmol, EB(l) + O2 -> EBHP(l), MIDDEN (Yong and Keys 2021)
ADDUCT_ENTHALPY = -90.0e3  # kJ/kmol, PO(l) + MBA(l) -> ADD(l), ASSUMED
# kJ/kmol, aqueous ions at 298.15 K with H+ = 0: chemicals 1.5.2, "CRC Thermodynamic Properties of Aqueous Ions"
HF_NA_ION = -240.1e3
HF_OH_ION = -230.0e3
T_CW_OUT = 313.15  # process temperature after cooling water
SPLIT_TOL = 0.005  # E-301: relative difference allowed between the flowsheet's split and the equilibrium
PUMP_EFF = 0.65  # pump and motor
COMP_EFF = 0.75  # isentropic
VACUUM_KW = 25.0  # per vacuum column
N_VACUUM = 5
DP_REFLUX = 300.0  # kPa, reflux pumps


_CHEM: dict = {}
CAS: dict = {}
MW: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def load() -> dict:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    for c in mat["components"]:
        MW[c["id"]] = c["molar_mass"]
        if "cas" in c:
            CAS[c["id"]] = str(c["cas"])
    return fs


def kmol(stream: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    x = {c: v for c, v in st["composition"]["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if st["composition"]["basis"] == "mole_fraction":
        total = flow / sum(v * MW[c] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / MW[c] for c, v in x.items()}


def kg(n: dict) -> float:
    return sum(v * MW[c] for c, v in n.items())


def add(*ns: dict) -> dict:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def hvap(c: str, t: float) -> float:
    if c == "ADD":
        return hvap("ETH", t) * MW["ADD"] / MW["ETH"]
    if c == "C3":
        t = min(t, 340.0)
    return chem(c).EnthalpyVaporization(t) or 0.0


def hf_liquid(c: str) -> float:
    if c == "EBHP":
        return hf_liquid("EB") + OXIDATION_ENTHALPY
    if c == "ADD":
        return hf_liquid("PO") + hf_liquid("MBA") + ADDUCT_ENTHALPY
    return chem(c).Hfgm - hvap(c, T0)


def cp_int(c: str, t: float) -> float:
    if c == "ADD":
        return cp_int("ETH", t) * MW["ADD"] / MW["ETH"]
    return chem(c).HeatCapacityGas.T_dependent_property_integral(T0, t)


def hv(c: str, t: float) -> float:
    """kJ/kmol of the ideal gas, elements at 298.15 K."""
    if c in SALTS:
        return HF_NA_ION + (HF_OH_ION if c == "NAOH" else hf_liquid("BZA"))
    hf = hf_liquid(c) + hvap(c, T0) if c in ("EBHP", "ADD") else chem(c).Hfgm
    return hf + cp_int(c, t)


def hl(c: str, t: float) -> float:
    if c in LIGHT:
        return hv(c, t)
    return hv(c, t) - hvap(c, t)


def h_liq(n: dict, t: float) -> float:
    """kW of a liquid stream (dissolved gases counted as gas)."""
    return sum(v * hl(c, t) for c, v in n.items()) / 3600.0


def h_vap(n: dict, t: float) -> float:
    return sum(v * hv(c, t) for c, v in n.items()) / 3600.0


def psat(c: str, t: float) -> float:
    """Pa"""
    if c == "ADD":
        return psat("ETH", t)
    x = chem(c).VaporPressure
    if c == "C3" and t > 350.0:
        slope = math.log(x(350.0) / x(330.0)) / (1.0 / 350.0 - 1.0 / 330.0)
        return x(350.0) * math.exp(slope * (1.0 / t - 1.0 / 350.0))
    return x(t)


def solve_t(target: float, fn, lo: float = 270.0, hi: float = 700.0) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: fn(t) - target, lo, hi)


def condensable(n: dict) -> dict:
    return {c: v for c, v in n.items() if c not in LIGHT and v > 0}


def bubble(n: dict, p_kpa: float) -> float:
    n = condensable(n)
    tot = sum(n.values())
    return solve_t(1.0, lambda t: sum(v / tot * psat(c, t) for c, v in n.items()) / (p_kpa * 1000.0), 220.0, 640.0)


def dew(n: dict, p_kpa: float) -> float:
    """Dew point with the gases counted as non-condensable."""
    tot = sum(n.values())
    n = condensable(n)
    return solve_t(-1.0, lambda t: -sum(v / tot / psat(c, t) for c, v in n.items()) * p_kpa * 1000.0, 220.0, 640.0)


def flash(n: dict, t: float, p_kpa: float) -> tuple[dict, dict]:
    from scipy.optimize import brentq

    tot = sum(n.values())
    k = {c: 0.0 if c in SALTS else 1.0e4 if c in GASES else psat(c, t) / (p_kpa * 1000.0) for c in n}

    def f(b: float) -> float:
        return sum(v / tot * (k[c] - 1.0) / (1.0 + b * (k[c] - 1.0)) for c, v in n.items())

    beta = 0.0 if f(0.0) <= 0.0 else 1.0 if f(1.0) >= 0.0 else brentq(f, 0.0, 1.0)
    vap = {c: v * beta * k[c] / (1.0 + beta * (k[c] - 1.0)) for c, v in n.items()}
    return vap, {c: v - vap[c] for c, v in n.items()}


def vapour_load(dry: float, k: dict[str, float], available: dict[str, float]) -> dict[str, float]:
    """kmol/h of each condensable in a gas with `dry` kmol/h of permanent gas: saturated, each over
    its own pure liquid, but never more than is there. k is vapour pressure over total pressure."""
    load: dict[str, float] = {}
    free = dict(k)
    while free:
        rest = 1.0 - sum(free.values())
        total = (dry + sum(load.values())) / rest if rest > 0.0 else math.inf
        # the component that runs out first as the gas grows; if it does not, none does
        first = min(free, key=lambda c: available[c] / free[c])
        if total * free[first] <= available[first]:
            return load | {c: total * v for c, v in free.items()}
        load[first] = available[first]
        del free[first]
    return load


def oxygen_propylene(t: float, p_kpa: float, kij: float = 0.0) -> tuple[float, float]:
    """Mole fraction of oxygen in the vapour and in the liquid at equilibrium: Peng-Robinson."""
    from scipy.optimize import fsolve
    from thermo import PRMIX

    c3, o2 = chem("C3"), chem("O2")
    pc, tc, om = [c3.Pc, o2.Pc], [c3.Tc, o2.Tc], [c3.omega, o2.omega]

    def eos(x: float):
        return PRMIX(T=t, P=p_kpa * 1000.0, Tcs=tc, Pcs=pc, omegas=om, zs=[1.0 - x, x], kijs=[[0.0, kij], [kij, 0.0]])

    def f(v):
        gas, liquid = eos(v[0]).lnphis_g, eos(v[1]).lnphis_l
        return [math.log((1.0 - v[0]) / (1.0 - v[1])) + gas[0] - liquid[0], math.log(v[0] / v[1]) + gas[1] - liquid[1]]

    y0 = max(1.0 - psat("C3", t) / (p_kpa * 1000.0), 0.01)
    y, x = fsolve(f, [y0, y0 / 12.0])
    if max(abs(e) for e in f([y, x])) > 1e-6 or not 0.0 < x < y < 1.0:
        raise SystemExit(f"no oxygen-propylene equilibrium at {t} K and {p_kpa} kPa(a)")
    return float(y), float(x)


def h_flash(n: dict, t: float, p: float) -> float:
    vap, liq = flash(n, t, p)
    return h_vap(vap, t) + h_liq(liq, t)


def feed_q(n: dict, h_feed: float, p: float) -> float:
    """Liquid fraction of the feed let down to the column pressure at constant enthalpy."""
    t = solve_t(h_feed, lambda x: h_flash(n, x, p), 230.0, 600.0)
    vap, _ = flash(n, t, p)
    return 1.0 - sum(vap.values()) / sum(n.values())


def underwood(col: dict, feed: dict, dist: dict, t_mean: float, q: float) -> tuple[float, float]:
    """Minimum reflux (Underwood) and the key volatility; feed components below 0.1 mol% left out."""
    from scipy.optimize import brentq

    ids = list(condensable(feed))
    tot = sum(feed[c] for c in ids)
    ids = [c for c in ids if feed[c] / tot >= 0.001 or c in (col["lk"], col["hk"])]
    tot = sum(feed[c] for c in ids)
    alpha = {c: psat(c, t_mean) / psat(col["hk"], t_mean) for c in ids}
    lk = alpha[col["lk"]]
    # the largest volatility below the light key bounds the root (a middle component counts)
    low = max(a for c, a in alpha.items() if a < lk * (1 - 1e-9))
    eq = lambda th: sum(alpha[c] * feed[c] / tot / (alpha[c] - th) for c in ids) - (1.0 - q)  # noqa: E731
    theta = brentq(eq, low * (1 + 1e-9), lk * (1 - 1e-9))
    d = sum(dist.get(c, 0.0) for c in ids)
    rmin = sum(alpha[c] * dist.get(c, 0.0) / d / (alpha[c] - theta) for c in ids) - 1.0
    return rmin, lk


def rho(n: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's volumes, additive (ASSUMED)."""
    mass = vol = 0.0
    for c, v in condensable(n).items():
        if c == "ADD":
            mass += v * MW[c]
            vol += v * MW[c] / 1000.0  # 1000 kg/m3, ASSUMED
            continue
        vm = chem(c).VolumeLiquid(min(t, 0.9 * chem(c).Tc), 5.0e6 if c == "C3" else 1.0e6)
        mass += v * MW[c]
        vol += v * 1000.0 * vm
    return mass / vol


def pump(n: dict, t: float, dp: float) -> float:
    return kg(n) / 3600.0 / rho(n, t) * dp / PUMP_EFF


def compress(n: dict, t1: float, p1: float, p2: float) -> tuple[float, float]:
    """Power (kW) and discharge temperature (K): ideal gas, one stage."""
    tot = sum(n.values())
    cp = sum(v * chem(c).HeatCapacityGas(t1 + 30.0) for c, v in n.items()) / tot
    w = cp * t1 * ((p2 / p1) ** (R / cp) - 1.0) / COMP_EFF
    return tot * w / 3600.0, t1 + w / cp


def lhv(n: dict) -> float:
    """Lower heating value, kJ/kg of the liquid stream at 298.15 K (CO2 and water vapour)."""
    atoms = {"ADD": {"C": 11, "H": 16, "O": 2}}
    product = {"C": -393510.0, "H": -120913.0}
    total = 0.0
    for c, v in condensable(n).items():
        a = atoms.get(c) or chem(c).atoms
        total += v * (hl(c, T0) - sum(product.get(e, 0.0) * k for e, k in a.items()))
    return total / kg(n)


def main() -> None:
    fs = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s) for sid, s in streams.items()}
    state = {sid: s["state"]["design"] for sid, s in streams.items()}
    t = {sid: x["temperature"]["value"] for sid, x in state.items() if "scripts/balance.py" not in x["temperature"]["source"]}
    p = {sid: x["pressure"]["value"] for sid, x in state.items()}
    q: dict[str, float] = {}
    h: dict[str, float] = {}
    report: list[str] = []

    def liq(sid: str) -> float:
        return h_liq(n[sid], t[sid])

    # --- air compressor, two equal stages with an intercooler
    ratio = math.sqrt(p["S5"] / p["S2"])
    w1, t_i = compress(n["S2"], t["S2"], p["S2"], p["S2"] * ratio)
    w2, t["S5"] = compress(n["S2"], T_CW_OUT, p["S2"] * ratio, p["S5"])
    q["P1"] = w1 + w2
    q["Q30"] = h_vap(n["S2"], t_i) - h_vap(n["S2"], T_CW_OUT)

    # --- columns: product temperatures first
    for cid, c in COLUMNS.items():
        c["t_top"] = dew(n[c["D"]], c["top"]) if c["vap"] else bubble(n[c["D"]], c["top"])
        c["t_bot"] = bubble(n[c["B"]], c["bot"])
        for key, tt in ((c["D"], c["t_top"]), (c["B"], c["t_bot"])):
            t.setdefault(key, tt)

    # --- mixed streams and recycle
    h["S3"] = liq("S10") + liq("S32")
    t["S3"] = solve_t(h["S3"], lambda x: h_liq(n["S3"], x))
    h["S4"] = h["S3"] + liq("S1")
    t["S4"] = solve_t(h["S4"], lambda x: h_liq(n["S4"], x))
    h["S19"] = liq("S15") + liq("S17") + liq("S18")
    t["S19"] = solve_t(h["S19"], lambda x: h_liq(n["S19"], x))
    h["S31"] = liq("S28") + liq("S49")
    t["S31"] = solve_t(h["S31"], lambda x: h_liq(n["S31"], x))
    h["S50"] = liq("S35") + liq("S45")
    t["S50"] = solve_t(h["S50"], lambda x: h_liq(n["S50"], x))

    # --- oxidation: R-101 and V-101 as one envelope (the off-gas is condensed against the feed)
    ebhp = n["S6"]["EBHP"]
    q["Q1"] = ebhp * OXIDISER_HEAT * 1000.0 / 3600.0
    out = h_vap(n["S7"], t["S7"]) + liq("S8") + liq("S9")
    cooling = h["S4"] + h_vap(n["S5"], t["S5"]) + q["Q1"] - out
    dry = {c: v for c, v in n["S7"].items() if c in GASES}
    tot_dry = sum(dry.values())

    # the gas cannot carry more water than reaches V-101 and leaves the peroxidate: S7 and S8
    available = {"EB": n["S6"]["EB"], "H2O": n["S7"]["H2O"] + n["S8"]["H2O"]}

    def load_at(tt: float) -> dict[str, float]:
        return vapour_load(tot_dry, {c: psat(c, tt) / (p["S7"] * 1000.0) for c in available}, available)

    warm, cold = load_at(T_CW_OUT), load_at(t["S7"])
    q["Q3"] = (h_vap(dry, T_CW_OUT) - h_vap(dry, t["S7"])) + sum(
        warm[c] * hv(c, T_CW_OUT) - cold[c] * hv(c, t["S7"]) - (warm[c] - cold[c]) * hl(c, t["S7"]) for c in available) / 3600.0
    q["Q2"] = cooling - q["Q3"]
    y_warm = warm["H2O"] / (tot_dry + sum(warm.values()))
    report.append(f"V-101 gas at {T_CW_OUT:.0f} K: water {warm['H2O']:.1f} kmol/h of {available['H2O']:.1f} available, "
                  f"{y_warm * p['S7'] * 1000.0 / psat('H2O', T_CW_OUT) * 100:.0f} % of saturation; ethylbenzene {warm['EB']:.1f} kmol/h")
    report.append(f"V-101 vent at {t['S7']:.0f} K: water {cold['H2O']:.1f} kmol/h (flowsheet {n['S7']['H2O']:.1f}); "
                  f"ethylbenzene to the adsorber {cold['EB'] * MW['EB']:.0f} kg/h (flowsheet's loss {n['S7']['EB'] * MW['EB']:.0f})")
    q["Q28"] = h_vap(n["S51"], t["S51"]) - h_vap(n["S7"], t["S7"])

    # --- caustic wash: the concentrate cooled so that the settler runs at S14's temperature
    q["Q6"] = liq("S11") + liq("S12") + liq("S13") - liq("S14")
    neutral = hl("BZA", T0) + hl("NAOH", T0) - hl("NABZ", T0) - hl("H2O", T0)
    report.append(f"R-201: neutralisation releases {neutral / 1000.0:.1f} kJ/mol, {neutral * n['S14']['NABZ'] / 3600.0:.0f} kW of Q6")

    # --- epoxidation and dehydration, hydrogenation: isothermal outlets
    q["Q7"] = h["S19"] - liq("S20")
    h["S37"] = h_vap(n["S37"], t["S37"])
    h["S38"] = h_vap(n["S38"], t["S38"])
    q["Q19"] = liq("S36") - liq("S34")
    t["S39"] = solve_t(h["S38"] - q["Q19"], lambda x: h_vap(n["S39"], x))
    q["Q20"] = h["S37"] - liq("S36")
    q["Q21"] = h["S38"] - h["S37"]
    q["Q22"] = h["S38"] - q["Q19"] - liq("S40") - liq("S41")
    report.append(f"E-501: effluent {t['S38']:.1f} -> {t['S39']:.1f} K, dew point {dew(n['S39'], p['S39']):.1f} K; feed {t['S34']:.1f} -> {t['S36']:.1f} K")
    q["Q27"] = liq("S44") + h_vap(n["S46"], t["S46"]) - h_vap(n["S48"], t["S48"]) - liq("S49")

    # --- column duties
    feeds = {"C201": liq("S9"), "C301": liq("S20"), "C302": liq("S22"), "C303": liq("S26"), "C401": h["S31"],
             "C402": liq("S33"), "C501": liq("S40"), "C502": liq("S43")}
    for cid, c in COLUMNS.items():
        feed, dist, bot = n[c["F"]], n[c["D"]], n[c["B"]]
        fq = feed_q(feed, feeds[cid], 0.5 * (c["top"] + c["bot"]))
        rmin, alpha = underwood(c, feed, dist, math.sqrt(c["t_top"] * c["t_bot"]), fq)
        r = max(REFLUX_FACTOR * rmin, c.get("floor", REFLUX_MIN))
        latent = sum(v * hvap(k, c["t_top"]) for k, v in condensable(dist).items()) / 3600.0
        c["r"] = r
        c["cond"] = r * latent if c["vap"] else (r + 1.0) * latent
        h_dist = h_vap(dist, c["t_top"]) if c["vap"] else h_liq(dist, c["t_top"])
        c["reb"] = c["cond"] + h_dist + h_liq(bot, c["t_bot"]) - feeds[cid]
        report.append(f"{cid}: {c['top']:.0f}/{c['bot']:.0f} kPa(a), top {c['t_top']:.1f} K, bottom {c['t_bot']:.1f} K, feed q {fq:.3f}, "
                      f"alpha {c['lk']}/{c['hk']} {alpha:.2f}, Rmin {rmin:.3f}, reflux ratio {r:.3f}; reboiler {c['reb']:.0f} kW, condenser {c['cond']:.0f} kW")
    for cid, reb, cond in (("C201", "Q4", "Q5"), ("C303", "Q11", "Q12"), ("C401", "Q15", "Q16"), ("C402", "Q17", "Q18"),
                           ("C501", "Q23", "Q24"), ("C502", "Q25", "Q26")):
        q[reb], q[cond] = COLUMNS[cid]["reb"], COLUMNS[cid]["cond"]
    q["Q8"], q["Q9"] = COLUMNS["C301"]["reb"], COLUMNS["C302"]["reb"]
    # C-501: the product cooled to 313 K on cooling water, then to storage on chilled water
    q["Q24"] += h_liq(n["S42"], COLUMNS["C501"]["t_top"]) - h_liq(n["S42"], T_CW_OUT)
    q["Q29"] = h_liq(n["S42"], T_CW_OUT) - liq("S42")
    # C-304: reflux on the propylene oxide, products cooled to 313 K on cooling water; the propylene
    # oxide then goes to storage temperature on chilled water (E-303)
    latent = n["S29"]["PO"] * hvap("PO", t["S27"]) / 3600.0
    q["Q14"] = (REFLUX_C304 + 1.0) * latent + (h_liq(n["S29"], t["S27"]) - h_liq(n["S29"], T_CW_OUT))
    q["Q32"] = h_liq(n["S29"], T_CW_OUT) - liq("S29")
    q["Q13"] = q["Q14"] + q["Q32"] + liq("S29") + liq("S30") - liq("S27")

    # --- propylene compressor and condenser. C-302's top is at 278 K, too cold for cooling water: its
    # reflux is condensate of E-301 (313 K) let down, so K-301 and E-301 also carry that loop
    # (flow D x loop). C-301's reflux is condensed on cooling water, counted in E-301 too.
    low = COLUMNS["C302"]
    loop = low["cond"] / (h_vap(n["S23"], t["S23"]) - h_liq(n["S23"], T_CW_OUT))
    p2, t["S24"] = compress(n["S23"], t["S23"], p["S23"], p["S24"])
    q["P2"] = p2 * (1.0 + loop)
    # vent condenser E-302: a reflux condenser on the drum. Drum vapour in equilibrium with the
    # condensate rises, its condensate runs back in equilibrium with it, the vent leaves at S25
    y_drum, x_drum = oxygen_propylene(t["S18"], p["S18"])
    y_vent, _ = oxygen_propylene(t["S25"], p["S25"])
    made = n["S25"]["O2"]  # what the reactor makes: at steady state all of it leaves here
    vent_c3 = made * (1.0 - y_vent) / y_vent
    inlet_c3 = n["S21"]["C3"] + n["S23"]["C3"]
    dissolved = (inlet_c3 - vent_c3) * x_drum / (1.0 - x_drum)
    split = {"O2": made / (made + dissolved), "C3": vent_c3 / inlet_c3}
    used = {"O2": made / (n["S21"]["O2"] + n["S23"].get("O2", 0.0)), "C3": n["S25"]["C3"] / inlet_c3}
    rise = made * (1.0 - x_drum / y_vent) / (y_drum - x_drum)  # kmol/h of drum vapour, oxygen balance
    back = rise - made / y_vent
    up, down = {"O2": rise * y_drum, "C3": rise * (1.0 - y_drum)}, {"O2": back * x_drum, "C3": back * (1.0 - x_drum)}
    q["Q31"] = h_vap(up, t["S18"]) - h_liq(down, t["S18"]) - h_vap(n["S25"], t["S25"])
    report.append(f"E-301 drum at {t['S18']:.2f} K, {p['S18']:.0f} kPa(a): oxygen {y_drum * 100:.2f} mol% in the vapour, {x_drum * 100:.3f} mol% in the "
                  f"condensate; propylene vapour pressure {psat('C3', t['S18']) / 1000:.0f} kPa")
    report.append(f"E-302 vent at {t['S25']:.2f} K, {p['S25']:.0f} kPa(a): oxygen {y_vent * 100:.2f} mol%; drum vapour {rise:.0f} kmol/h, condensate back {back:.0f} kmol/h")
    report.append(f"without E-302 the vent at the drum's equilibrium would take {made * (1 - y_drum) / y_drum * MW['C3']:.0f} kg/h of propylene, not {vent_c3 * MW['C3']:.0f}")
    for k in (0.05, 0.1):
        report.append(f"  interaction parameter {k}: vent {oxygen_propylene(t['S25'], p['S25'], k)[0] * 100:.2f}, drum vapour "
                      f"{oxygen_propylene(t['S18'], p['S18'], k)[0] * 100:.2f}, condensate {oxygen_propylene(t['S18'], p['S18'], k)[1] * 100:.3f} mol% oxygen")
    report.append("E-301 split to the vent, equilibrium against flowsheet: " + ", ".join(f"{c} {split[c]:.6f} / {used[c]:.6f}" for c in split))
    q["Q10"] = (h_vap(n["S21"], t["S21"]) + h_vap(n["S24"], t["S24"]) - h_vap(n["S25"], t["S25"]) - liq("S18")
                + COLUMNS["C301"]["cond"] + loop * (h_vap(n["S24"], t["S24"]) - h_liq(n["S24"], T_CW_OUT)) - q["Q31"])
    report.append(f"C-302: {loop:.2f} mol of E-301 condensate returned as reflux per mol of overhead")
    report.append(f"E-301: propylene bubble point at {p['S18']:.0f} kPa(a) {bubble(n['S18'], p['S18']):.1f} K")

    # --- pumps and vacuum
    q["P3"] = (pump(n["S15"], t["S15"], p["S19"] - p["S15"]) + pump(n["S17"], t["S17"], p["S19"] - p["S17"])
               + pump(n["S18"], t["S18"], p["S19"] - p["S18"]))
    to_r601 = pump(n["S44"], t["S44"], p["S47"] - p["S44"])  # C-502's vacuum to the hydrogenation pressure
    report.append(f"S44 pumped from {p['S44']:.0f} to {p['S47']:.0f} kPa(a) into R-601: {to_r601:.1f} kW of P4")
    q["P4"] = to_r601 + pump(n["S3"], t["S3"], 500.0) + pump(n["S36"], t["S34"], 300.0) + sum(
        pump({k: v * c["r"] for k, v in n[c["D"]].items()}, c["t_top"], DP_REFLUX) + pump(n[c["B"]], c["t_bot"], DP_REFLUX)
        for c in COLUMNS.values()) + pump({k: v * REFLUX_C304 for k, v in n["S29"].items()}, t["S27"], DP_REFLUX)
    q["P5"] = VACUUM_KW * N_VACUUM

    out_doc: dict[str, dict] = {}
    for sid, x in state.items():
        if "scripts/balance.py" in x["temperature"]["source"]:
            out_doc[sid] = {"temperature": round(t[sid], 1)}
    for key in sorted(q, key=lambda k: (k[0], int(k[1:]))):
        if q[key] < 0:
            raise SystemExit(f"{key} is negative: {q[key]:.0f} kW")
        out_doc[key] = {"duty": round(float(q[key]), 0)}
    for key, value in out_doc.items():
        print(key, value)
    for line in report:
        print(line)

    # --- totals and cross-checks, not flowsheet values
    kinds = {"MP steam": [], "LP steam": [], "fired heat": [], "power": [], "cooling water": [], "chilled water": []}
    names = {"MPS": "MP steam", "LPS": "LP steam", "FH": "fired heat", "POWER": "power", "CW": "cooling water", "CHW": "chilled water"}
    for s in fs["streams"]:
        if s.get("kind") == "energy":
            for end in (s["from"].split(".")[0], s["to"].split(".")[0]):
                if end in names:
                    kinds[names[end]].append(q[s["id"]])
    total = {k: sum(v) for k, v in kinds.items()}
    po, sm = kg(n["S29"]), kg(n["S42"])
    print(f"propylene oxide {po:.0f} kg/h, {n['S29']['PO'] * MW['PO'] / po * 100:.3f} wt%; styrene {sm:.0f} kg/h, "
          f"{n['S42']['STY'] * MW['STY'] / sm * 100:.3f} wt%; styrene/propylene oxide {sm / po:.3f}")
    for k, v in total.items():
        print(f"{k}: {v:.0f} kW, {v / po:.4f} kWh/kg PO, {v / sm * 1000:.0f} kWh/t styrene, {v / (sm + po) * 1000:.0f} kWh/t (PO + styrene)")
    print(f"ethylbenzene {kg(n['S1']) / po:.4f} kg/kg PO, {kg(n['S1']) / sm:.4f} kg/kg styrene; propylene {kg(n['S17']) / po:.4f} kg/kg PO; "
          f"hydrogen {kg(n['S46']) / sm * 1000:.2f} kg/t styrene; acetophenone to R-601 {n['S44']['ACP'] * MW['ACP'] / (sm + po) * 1000:.1f} kg/t (PO + styrene); "
          f"residue {kg(n['S50']) / (sm + po) * 1000:.1f} kg/t (PO + styrene)")
    waste = kg(n["S50"])
    print(f"LHV kJ/kg: PO {lhv(n['S29']):.0f}, styrene {lhv(n['S42']):.0f}, residue {lhv(n['S50']):.0f} ({waste * lhv(n['S50']) / 3600:.0f} kW)")
    h_in = liq("S1") + h_vap(n["S2"], t["S2"]) + liq("S12") + liq("S13") + liq("S17") + h_vap(n["S46"], t["S46"])
    h_out = (h_vap(n["S51"], t["S51"]) + h_vap(n["S25"], t["S25"]) + h_vap(n["S48"], t["S48"])
             + sum(liq(s) for s in ("S8", "S16", "S29", "S30", "S41", "S42", "S50")))
    e_in = h_in + total["MP steam"] + total["LP steam"] + total["fired heat"] + q["P1"] + q["P2"]
    e_out = h_out + total["cooling water"] + total["chilled water"]
    print(f"energy closure (formation basis; pump work left out): in {e_in:.0f} kW, out {e_out:.0f} kW, difference {e_in - e_out:.0f} kW")
    atoms = {"ADD": {"C": 11, "H": 16, "O": 2}, "NAOH": {"Na": 1, "O": 1, "H": 1}, "NABZ": {"C": 7, "H": 5, "Na": 1, "O": 2}}

    def elements(sids: list[str]) -> dict[str, float]:
        res = dict.fromkeys("CHO", 0.0)
        for s in sids:
            for c, v in n[s].items():
                a = atoms.get(c) or chem(c).atoms
                for e in res:
                    res[e] += v * a.get(e, 0)
        return res

    for name, i, o in (("R-101", ["S4", "S5"], ["S6"]), ("R-201", ["S11", "S12", "S13"], ["S14"]), ("R-301", ["S19"], ["S20"]),
                       ("R-501", ["S37"], ["S38"]), ("R-601", ["S44", "S46"], ["S47"]), ("X-101", ["S7"], ["S51"]),
                       ("plant", ["S1", "S2", "S12", "S13", "S17", "S46"],
                        ["S8", "S16", "S25", "S29", "S30", "S41", "S42", "S48", "S50", "S51"])):
        a, b = elements(i), elements(o)
        print(f"{name} elements in/out, kmol/h: " + ", ".join(f"{e} {a[e]:.2f}/{b[e]:.2f} ({(b[e] - a[e]) / a[e] * 100:+.4f} %)" for e in a if a[e] > 0))

    for c in split:
        if abs(used[c] / split[c] - 1.0) > SPLIT_TOL:
            raise SystemExit(f"E-301: {c} to the vent is {used[c]:.6f} in process/flowsheet.yaml, {split[c]:.6f} at equilibrium")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out_doc}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
