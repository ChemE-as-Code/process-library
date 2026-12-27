"""What core cannot calculate in the pyrolysis gasoline hydrotreater (DESIGN.md D-007, D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
predistillation columns, the cold separator and the depentaniser as specified splits, the two
reactors as conversion steps. Both reactors are adiabatic steps without an energy stream, so
core writes no duty. This script reads the propagated streams and gives:

- the temperatures of the column products (bubble points at the column pressures), of the
  mixed streams (adiabatic mixing), of the compressed make-up hydrogen (K-101 discharge), of
  the first-stage feed after its preheater (the preheat that brings the adiabatic first stage
  to its outlet S13), of the second-stage feed after the feed/effluent exchanger, and of the
  adiabatic second-stage reactor outlet S17;
- the reboiler and condenser duties of C-101, C-102 and C-401 (reflux REFLUX_FACTOR times
  Underwood's minimum, the condenser from the distillate's heat of vaporization, the reboiler
  from the column's energy balance, product coolers added to the condenser duty);
- the first-stage preheater E-201 (Q5), the feed/effluent exchanger (Q6), the fired heater
  H-301 (Q7) and the trim cooler E-303 (Q8), with the recycle gas of the second stage (not a
  flowsheet stream, D-007): 1500 scf of gas per barrel of second-stage liquid feed (US
  4,098,683 A's second zone), of the purge's composition;
- the pumps (P1, P2, P5) and the two compressors (P3 make-up, P4 recycle).

Enthalpy basis: ideal gas at 298.15 K with the elements' formation enthalpies (thermo 0.6.1's
Hfgm, HeatCapacityGas), so that the heats of reaction are inside the balances; a liquid
component subtracts its heat of vaporization at its temperature (EnthalpyVaporization), zero
above its critical temperature; hydrogen and nitrogen are always gas. Phase split of a
two-phase stream: Rachford-Rice with Raoult K-values (thermo's VaporPressure over the
pressure), hydrogen and nitrogen as non-condensable, an ideal-solution estimate (DESIGN.md
L-2); heats of mixing and of solution are left out, pressure effects on the enthalpy too.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
GASES = ("H2", "N2")  # never condensed
LIGHT = ("H2", "N2", "H2S")  # left out of bubble points and Underwood

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
REFLUX_FACTOR = 1.3  # reflux / Underwood minimum, a common design factor
COLUMNS = {  # top and bottom pressure (kPa(a)), light and heavy key, feed, distillate, bottoms
    "C101": {"top": 150.0, "bot": 180.0, "lk": "OX", "hk": "TMB", "F": ["S1"], "D": ["S2"], "B": "S3"},
    "C102": {"top": 30.0, "bot": 45.0, "lk": "OX", "hk": "TMB", "F": ["S3"], "D": ["S4"], "B": "S5"},
    "C401": {"top": 350.0, "bot": 400.0, "lk": "NC5", "hk": "MCP", "F": ["S21"], "D": ["S24", "S22"], "B": "S25"},
}
T_COOLED = 313.15  # product coolers, ASSUMED
PUMP_EFF = 0.65  # pump and motor
COMP_EFF = 0.75  # isentropic, compressors
RECYCLE_RATIO = 2.5  # first-stage product recycle / fresh feed (BREF 4.2.2.1.2: 2:1 to 3:1)
RECYCLE_DP = 300.0  # kPa, first-stage recycle loop
GAS_PER_BBL = 1500.0  # scf of recycle gas per barrel of liquid feed (US 4,098,683 A, second zone)
SCF_KMOL = 101.325 * 0.0283168 / (8.314462 * 288.71)  # kmol per scf at 60 degF, 1 atm
BBL_M3 = 0.158987
LOOP_DP = 500.0  # kPa, recycle-gas loop pressure drop, ASSUMED
P_SEP = 5450.0  # kPa(a), cold separator (S19)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}
CAS: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def add(*ns: dict) -> dict:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def scale(n: dict, f: float) -> dict:
    return {c: v * f for c, v in n.items()}


def hv(c: str, t: float) -> float:
    """kJ/kmol: ideal gas with the formation enthalpy."""
    ch = chem(c)
    return ch.Hfgm + ch.HeatCapacityGas.T_dependent_property_integral(T0, t)


def hl(c: str, t: float) -> float:
    if c in GASES or t >= chem(c).Tc:
        return hv(c, t)
    return hv(c, t) - (chem(c).EnthalpyVaporization(t) or 0.0)


def k_value(c: str, t: float, p_kpa: float) -> float:
    if c in GASES or t >= 0.98 * chem(c).Tc:
        return 1.0e4
    return chem(c).VaporPressure(t) / (p_kpa * 1000.0)


def flash(n: dict, t: float, p_kpa: float) -> tuple[dict, dict]:
    """Vapour and liquid kmol/h at t and p (Rachford-Rice, Raoult K-values)."""
    from scipy.optimize import brentq

    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}
    k = {c: k_value(c, t, p_kpa) for c in n}
    f = lambda b: sum(z[c] * (k[c] - 1.0) / (1.0 + b * (k[c] - 1.0)) for c in z)  # noqa: E731
    if f(0.0) <= 0.0:
        beta = 0.0
    elif f(1.0) >= 0.0:
        beta = 1.0
    else:
        beta = brentq(f, 0.0, 1.0)
    vap, liq = {}, {}
    for c, v in n.items():
        frac = beta * k[c] / (1.0 + beta * (k[c] - 1.0))
        vap[c], liq[c] = v * frac, v * (1.0 - frac)
    return vap, liq


def h_liq(n: dict, t: float) -> float:
    """kW of a liquid stream (gases dissolved counted as gas)."""
    return sum(v * hl(c, t) for c, v in n.items()) / 3600.0


def h_vap(n: dict, t: float) -> float:
    return sum(v * hv(c, t) for c, v in n.items()) / 3600.0


def h_flash(n: dict, t: float, p: float) -> float:
    vap, liq = flash(n, t, p)
    return h_vap(vap, t) + h_liq(liq, t)


def solve_t(target: float, fn, lo: float = 250.0, hi: float = 900.0) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: fn(t) - target, lo, hi)


def bubble(n: dict, p_kpa: float) -> float:
    """Bubble point (K) by Raoult's law over the hydrocarbons (light gases left out)."""
    from scipy.optimize import brentq

    ids = [c for c, v in n.items() if v > 0 and c not in LIGHT]
    total = sum(n[c] for c in ids)
    return brentq(lambda t: sum(n[c] / total * chem(c).VaporPressure(t) for c in ids) / (p_kpa * 1000.0) - 1.0,
                  150.0, 700.0)


def underwood_rmin(col: dict, feed: dict, dist: dict, t_mean: float) -> tuple[float, dict]:
    """Minimum reflux by Underwood for a saturated-liquid feed (q = 1); components below 0.5 mol%
    of the feed left out; volatilities relative to the heavy key at the column's mean
    temperature."""
    from scipy.optimize import brentq

    ids = [c for c, v in feed.items() if v > 0 and c not in LIGHT]
    tf = sum(feed[c] for c in ids)
    ids = [c for c in ids if feed[c] / tf >= 0.005 or c in (col["lk"], col["hk"])]
    tf = sum(feed[c] for c in ids)
    psat = {c: chem(c).VaporPressure(t_mean) for c in ids}
    alpha = {c: psat[c] / psat[col["hk"]] for c in ids}
    z = {c: feed[c] / tf for c in ids}
    lo, hi = alpha[col["hk"]], alpha[col["lk"]]
    theta = brentq(lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in ids), lo + 1e-9, hi - 1e-9)
    dtot = sum(dist.get(c, 0.0) for c in ids)
    rmin = sum(alpha[c] * dist.get(c, 0.0) / dtot / (alpha[c] - theta) for c in ids) - 1.0
    return rmin, alpha


def rho(n: dict, comps: dict, t: float, p_pa: float = 1.0e6) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid, volumes additive (ASSUMED); light gases left out."""
    kg = vol = 0.0
    for c, v in n.items():
        if c in LIGHT or v <= 0:
            continue
        kg += v * comps[c]["molar_mass"]
        vm = chem(c).VolumeLiquid(t, p_pa)
        if vm is None:  # a light component near its critical point: compressed liquid below it
            vm = chem(c).VolumeLiquid(min(t, 0.95 * chem(c).Tc), 6.0e6)
        vol += v * 1000.0 * vm
    return kg / vol


def compressor(n: dict, t1: float, p1: float, p2: float) -> tuple[float, float]:
    """Power (kW) and discharge temperature (K): ideal gas, one stage, COMP_EFF."""
    ntot = sum(n.values())
    cp = sum(v * chem(c).HeatCapacityGas(t1) for c, v in n.items()) / ntot  # J/mol/K
    w_s = cp * t1 * ((p2 / p1) ** (8.314462 / cp) - 1.0)  # J/mol, isentropic
    w = w_s / COMP_EFF
    return ntot * w / 3600.0, t1 + w / cp


def lhv(n: dict, comps: dict) -> float:
    """Lower heating value, kJ/kg, at 298.15 K from the ideal-gas formation enthalpies (thermo's Hfgm):
    to CO2, water vapour and SO2; hydrogen sulfide not counted, nitrogen inert."""
    products = {"C": -393510.0, "H": -241826.0 / 2.0, "S": -296840.0}  # kJ per atom (CO2, H2O(g), SO2), CODATA
    kg = sum(v * comps[c]["molar_mass"] for c, v in n.items())
    total = 0.0
    for c, v in n.items():
        if c in ("H2S", "N2"):
            continue
        atoms = chem(c).atoms
        total += v * (chem(c).Hfgm - sum(products[a] * k for a, k in atoms.items() if a in products))
    return total / kg


def main() -> None:
    fs, comps = load()
    CAS.update({c: m["cas"] for c, m in comps.items()})
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    st = {sid: s["state"]["design"] for sid, s in streams.items()}
    temp = {sid: x["temperature"]["value"] for sid, x in st.items()}
    pres = {sid: x["pressure"]["value"] for sid, x in st.items()}
    mass = {sid: x["flow"]["value"] for sid, x in st.items()}
    out: dict[str, dict] = {}
    report: list[str] = []

    # --- columns: bubble points, Underwood, duties
    t = {}
    duty = {}
    for cid, col in COLUMNS.items():
        feed = add(*(n[s] for s in col["F"]))
        dist = add(*(n[s] for s in col["D"]))
        dist_liq = n[col["D"][0]]
        t_top = bubble(dist_liq, col["top"])
        t_bot = bubble(n[col["B"]], col["bot"])
        t[cid] = (t_top, t_bot)
        rmin, alpha = underwood_rmin(col, feed, dist, 0.5 * (t_top + t_bot))
        r = REFLUX_FACTOR * rmin
        cond_dist = {c: v for c, v in dist.items() if c not in LIGHT}
        q_cond = (r + 1.0) * sum(v * (chem(c).EnthalpyVaporization(t_top) or 0.0) for c, v in cond_dist.items()) / 3600.0
        duty[cid] = {"r": r, "rmin": rmin, "q_cond": q_cond, "t_top": t_top, "t_bot": t_bot, "alpha": alpha}
        report.append(f"{cid}: top {t_top:.1f} K at {col['top']} kPa(a), bottom {t_bot:.1f} K at {col['bot']}; "
                      f"alpha LK/HK {alpha[col['lk']]:.3f}; Rmin {rmin:.3f}, R {r:.3f}; condenser {q_cond:.0f} kW")

    # C-101: feed S1 at 298 K; distillate S2 at its bubble point; bottoms S3 at its bubble point
    c1 = duty["C101"]
    q2 = c1["q_cond"]
    q1 = q2 + h_liq(n["S2"], c1["t_top"]) + h_liq(n["S3"], c1["t_bot"]) - h_liq(n["S1"], temp["S1"])
    out["S2"] = {"temperature": round(c1["t_top"], 2)}
    out["S3"] = {"temperature": round(c1["t_bot"], 2)}
    # C-102: feed S3; distillate S4; bottoms S5 cooled to 40 degC in the same duty Q4
    c2 = duty["C102"]
    q4 = c2["q_cond"] + h_liq(n["S5"], c2["t_bot"]) - h_liq(n["S5"], temp["S5"])
    q3 = c2["q_cond"] + h_liq(n["S4"], c2["t_top"]) + h_liq(n["S5"], c2["t_bot"]) - h_liq(n["S3"], c1["t_bot"])
    out["S4"] = {"temperature": round(c2["t_top"], 2)}
    # feed drum
    h6 = h_liq(n["S2"], c1["t_top"]) + h_liq(n["S4"], c2["t_top"])
    t6 = solve_t(h6, lambda x: h_liq(n["S6"], x))
    out["S6"] = {"temperature": round(t6, 2)}

    # --- make-up hydrogen compressor K-101
    p3, t8 = compressor(n["S7"], temp["S7"], pres["S7"], pres["S8"])
    for sid in ("S8", "S9", "S10"):
        out[sid] = {"temperature": round(t8, 2)}

    # --- first stage: mixing, preheat to make the adiabatic reactor end at S13's temperature
    h11 = h_liq(n["S6"], t6) + h_vap(n["S9"], t8)
    t11 = solve_t(h11, lambda x: h_flash(n["S11"], x, pres["S11"]))
    h13 = h_flash(n["S13"], temp["S13"], pres["S13"])  # = H(S12): adiabatic, formation basis
    t12 = solve_t(h13, lambda x: h_flash(n["S12"], x, pres["S12"]))
    q5 = h13 - h11
    out["S11"] = {"temperature": round(t11, 2)}
    out["S12"] = {"temperature": round(t12, 2)}
    rise = (temp["S13"] - t12) / (1.0 + RECYCLE_RATIO)
    report.append(f"R-201: feed {t12:.1f} K, outlet {temp['S13']:.1f} K; with the {RECYCLE_RATIO}:1 product recycle "
                  f"the bed rises about {rise:.1f} K (the recycle dilutes the heat)")

    # --- second stage with the recycle gas (not a flowsheet stream)
    h14 = h_flash(n["S13"], temp["S13"], pres["S13"]) + h_vap(n["S10"], t8)
    t14 = solve_t(h14, lambda x: h_flash(n["S14"], x, pres["S14"]))
    out["S14"] = {"temperature": round(t14, 2)}
    # barrels of the liquid feed at 60 degF (compressed liquid at 1 MPa so that the C4s stay liquid)
    liq13 = {c: v for c, v in n["S13"].items() if c not in LIGHT}
    vol_m3 = sum(v * 1000.0 * chem(c).VolumeLiquid(288.71, 1.0e6) for c, v in liq13.items())
    rg_kmol = GAS_PER_BBL * SCF_KMOL * vol_m3 / BBL_M3
    purge = n["S20"]
    rg = scale(purge, rg_kmol / sum(purge.values()))
    p4, t_rg = compressor(rg, temp["S19"], P_SEP, P_SEP + LOOP_DP)
    loop = lambda sid: add(n[sid], rg)  # noqa: E731
    h_in301 = h14 + h_vap(rg, t_rg)
    h16 = h_flash(loop("S16"), temp["S16"], pres["S16"])
    t17 = solve_t(h16, lambda x: h_flash(loop("S17"), x, pres["S17"]), 400.0, 900.0)
    h17 = h_flash(loop("S17"), t17, pres["S17"])
    # E-301 heats the feed to S15's ASSUMED outlet temperature (D-008); H-301 does the rest
    t15 = temp["S15"]
    h15 = h_flash(loop("S15"), t15, pres["S15"])
    q6 = h15 - h_in301
    h18 = h17 - q6
    t18 = solve_t(h18, lambda x: h_flash(loop("S18"), x, pres["S18"]), 300.0, 800.0)
    out["S18"] = {"temperature": round(t18, 2)}
    q7 = h16 - h15
    q8 = h18 - h_flash(loop("S19"), temp["S19"], pres["S19"])
    vap15, _ = flash(loop("S15"), t15, pres["S15"])
    vf15 = sum(vap15.values()) / sum(loop("S15").values())
    vap16, _ = flash(loop("S16"), temp["S16"], pres["S16"])
    vf16 = sum(vap16.values()) / sum(loop("S16").values())
    out["S17"] = {"temperature": round(t17, 2)}
    t_mix_rg = solve_t(h_in301, lambda x: h_flash(add(n["S14"], rg), x, pres["S14"]))
    report.append(f"recycle gas {rg_kmol:.0f} kmol/h ({rg_kmol / sum(n['S13'].values()):.2f} mol/mol of the liquid feed), "
                  f"{sum(rg.get(c, 0) for c in ('H2',)) / rg_kmol * 100:.1f} mol% H2, K-301 discharge {t_rg:.1f} K")
    report.append(f"E-301: cold side {t_mix_rg:.1f} -> {t15:.1f} K (vapour fraction {vf15:.3f}), hot side {t17:.1f} -> "
                  f"{t18:.1f} K; approaches: hot end {t17 - t15:.1f} K, cold end {t18 - t_mix_rg:.1f} K")
    report.append(f"H-301: {t15:.1f} -> {temp['S16']:.1f} K, vapour fraction at the outlet {vf16:.3f}; R-301 adiabatic rise "
                  f"{t17 - temp['S16']:.1f} K (US 4,098,683 A: about 545 to 620 degF, 42 K)")

    # --- cold separator outlets and the depentaniser
    c4 = duty["C401"]
    t_drum = c4["t_top"]
    out["S22"] = {"temperature": round(t_drum, 2)}
    h_f401 = h_flash(n["S21"], temp["S21"], pres["S21"])  # let down isenthalpically into C-401
    q10 = (c4["q_cond"] + h_liq(n["S24"], t_drum) - h_liq(n["S24"], temp["S24"])
           + h_liq(n["S25"], c4["t_bot"]) - h_liq(n["S25"], temp["S25"]))
    q9 = c4["q_cond"] + h_vap(n["S22"], t_drum) + h_liq(n["S24"], t_drum) + h_liq(n["S25"], c4["t_bot"]) - h_f401
    h23 = h_vap(n["S20"], temp["S20"]) + h_vap(n["S22"], t_drum)
    t23 = solve_t(h23, lambda x: h_vap(n["S23"], x))
    out["S23"] = {"temperature": round(t23, 2)}

    # --- pumps
    def pump(nn: dict, kg_h: float, tt: float, dp: float) -> float:
        return kg_h / 3600.0 / rho(nn, comps, tt) * dp / PUMP_EFF

    p1 = (pump(n["S1"], mass["S1"], temp["S1"], 300.0)
          + pump(n["S2"], mass["S2"] * (1 + c1["r"]), c1["t_top"], 300.0)
          + pump(n["S2"], mass["S2"], c1["t_top"], pres["S2"] - COLUMNS["C101"]["top"])
          + pump(n["S4"], mass["S4"] * (1 + c2["r"]), c2["t_top"], 300.0)
          + pump(n["S4"], mass["S4"], c2["t_top"], pres["S4"] - COLUMNS["C102"]["top"])
          + pump(n["S5"], mass["S5"], c2["t_bot"], pres["S5"] - COLUMNS["C102"]["bot"]))
    liq_mass13 = sum(v * comps[c]["molar_mass"] for c, v in n["S13"].items() if c not in LIGHT)
    p2 = (pump(n["S6"], mass["S6"], t6, pres["S11"] - pres["S6"])
          + pump(n["S13"], RECYCLE_RATIO * liq_mass13, temp["S13"], RECYCLE_DP))
    p5 = (pump(n["S24"], mass["S24"] * c4["r"], t_drum, 300.0)
          + pump(n["S24"], mass["S24"], t_drum, pres["S24"] - COLUMNS["C401"]["top"])
          + pump(n["S25"], mass["S25"], c4["t_bot"], pres["S25"] - COLUMNS["C401"]["bot"]))

    values = {"Q1": q1, "Q2": q2, "Q3": q3, "Q4": q4, "Q5": q5, "Q6": q6, "Q7": q7, "Q8": q8, "Q9": q9, "Q10": q10,
              "P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5}
    for key, value in values.items():
        out[key] = {"duty": round(float(value), 1)}

    for key, value in out.items():
        print(key, value)
    for line in report:
        print(line)

    # --- cross-checks, not flowsheet values
    prod = mass["S25"]
    steam = q1 + q3 + q5 + q9
    fired = q7
    power = p1 + p2 + p3 + p4 + p5
    cooling = q2 + q4 + q8 + q10
    print(f"heart cut S25 {prod:.1f} kg/h; per t of it: MP steam {steam / prod * 1000:.1f} kWh, fired heat "
          f"{fired / prod * 1000:.1f} kWh, power {power / prod * 1000:.1f} kWh, total {(steam + fired + power) / prod * 1000:.1f} kWh "
          f"(LVOC BREF 2017 Table 4.3, BB1 units: total 418-462, steam 182-363, electricity 15-54, fuel 40-226 kWh/t); "
          f"cooling water {cooling / prod * 1000:.1f} kWh")
    h2_in = n["S7"].get("H2", 0.0)
    h2_out = n["S23"].get("H2", 0.0)
    print(f"hydrogen: make-up {h2_in * 2.01588:.1f} kg/h, to fuel gas {h2_out * 2.01588:.1f} kg/h, consumed "
          f"{(h2_in - h2_out) * 2.01588:.1f} kg/h = {(h2_in - h2_out) * 2.01588 / mass['S1'] * 100:.3f} wt% of the raw pygas "
          f"(utilisation {(h2_in - h2_out) / h2_in * 100:.1f} %)")
    s_ppm = n["S25"].get("THIO", 0.0) * 32.06 / prod * 1e6
    print(f"heart cut sulfur {s_ppm:.2f} ppm(wt); benzene in the C4/C5 cut "
          f"{n['S24'].get('BZ', 0) * 78.11 / mass['S24'] * 100:.3f} wt%")
    for sid, name in (("S25", "heart cut"), ("S24", "C4/C5 cut"), ("S5", "C9+ cut"), ("S23", "off-gas")):
        print(f"LHV {name} ({sid}): {lhv(n[sid], comps):.0f} kJ/kg")
    h_in = h_liq(n["S1"], temp["S1"]) + h_vap(n["S7"], temp["S7"])
    h_out = (h_liq(n["S5"], temp["S5"]) + h_liq(n["S24"], temp["S24"]) + h_liq(n["S25"], temp["S25"])
             + h_vap(n["S23"], t23))
    e_in = h_in + steam + fired + power
    e_out = h_out + cooling
    print(f"energy closure (formation basis, compressor and pump work to the fluid, coolers to CW): in {e_in:.1f} kW, "
          f"out {e_out:.1f} kW, difference {e_in - e_out:.1f} kW")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
