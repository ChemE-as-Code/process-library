"""What core cannot calculate in the PO/TBA plant (DESIGN.md D-011).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml:
conversions, specified splits, two recycles and three design specifications. This script reads
the propagated streams and gives:

- the temperatures of the column products (bubble and dew points at the column pressures), of
  mixed streams (adiabatic) and of the compressor discharges;
- the duties Q1 to Q18: reactors and condensers from enthalpy balances on formation enthalpies,
  columns with a reflux of REFLUX_FACTOR times Underwood's minimum, never below REFLUX_MIN;
- the powers P1 to P5;
- three splits from vapour-liquid equilibrium: the vent of V-101 (D-003), the vent of E-201 and
  E-202 (D-006) and the hydroperoxide in the evaporator E-402 (D-008). It stops when the split
  fractions in the flowsheet do not meet them.

Enthalpy basis: ideal gas at 298.15 K with formation enthalpies (thermo 0.6.1), so the heats of
reaction are inside the balances; a liquid subtracts its heat of vaporisation at its temperature.
Propylene above 340 K and isobutane above 385 K, dissolved in a liquid, keep their heat of
vaporisation at that temperature (both are close to their critical temperatures, 364 and 408 K).
Phase equilibrium: Raoult's law with thermo's vapour pressures (extrapolated in 1/T for propylene
above 350 K); ideal gases. Oxygen with propylene in E-201 and E-202 is Peng-Robinson instead,
interaction parameter 0 (ASSUMED). Heats of mixing, pressure effects, pump heat and heat losses
left out. The method thermo selects per property and component, and the work behind it, are in
DESIGN.md, property register (SRC-8).

Adapted from processes/propylene-oxide-sm-1/scripts/balance.py.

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
GASES = ("O2", "AR")  # never condensed
HV_CAP = {"C3": 340.0, "IC4": 385.0}  # K: heat of vaporisation held above this temperature

# design choices, ASSUMED unless a source is named (DESIGN.md)
REFLUX_FACTOR = 1.3  # reflux / Underwood minimum, a common design factor
REFLUX_MIN = 0.3  # least reflux of the easy splits
REFLUX_C302 = 5.0  # lumped purification train: no Underwood estimate (D-007)
COLUMNS = {  # pressures kPa(a), keys, feed, distillate and bottoms streams, distillate phase
    "C101": {"top": 600.0, "bot": 620.0, "lk": "IC4", "hk": "ACE", "F": "S7", "D": "S8", "B": "S9", "vap": True},
    "C102": {"top": 150.0, "bot": 170.0, "lk": "IC4", "hk": "ACE", "F": "S9", "D": "S10", "B": "S12", "vap": True},
    "C201": {"top": 400.0, "bot": 420.0, "lk": "C3", "hk": "PO", "F": "S22", "D": "S23", "B": "S24", "vap": True},
    "C301": {"top": 150.0, "bot": 180.0, "lk": "PO", "hk": "ACE", "F": "S24", "D": "S27", "B": "S28", "vap": False},
    "C401": {"top": 150.0, "bot": 180.0, "lk": "MEOH", "hk": "TBA", "F": "S28", "D": "S31", "B": "S32", "vap": False},
}
VENT_GAS = {"IC4": 0.82, "TBA": 0.05}  # mole fractions in R-101's vent, US 5,149,885 A example; its
# 5 mol% of hydroperoxide and tert-butanol taken as tert-butanol; the other 13 % oxygen and inerts
CIRCULATION = 3300.0 / 164.0  # circulating to net oxidate by mass, US 5,149,885 A example
DP_CIRCULATION = 300.0  # kPa
T_CW_OUT = 313.15  # process temperature after cooling water
SPLIT_TOL = 0.01  # relative difference allowed between the flowsheet's split and the equilibrium
PUMP_EFF = 0.65  # pump and motor
COMP_EFF = 0.75  # isentropic
DP_REFLUX = 300.0  # kPa, reflux pumps
T_STEAM = 384.5  # K, saturation at the 150 kPa(a) of E-102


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


def hvap(c: str, t: float) -> float:
    return chem(c).EnthalpyVaporization(min(t, HV_CAP.get(c, t))) or 0.0


def hv(c: str, t: float) -> float:
    """kJ/kmol of the ideal gas, elements at 298.15 K."""
    return chem(c).Hfgm + chem(c).HeatCapacityGas.T_dependent_property_integral(T0, t)


def hl(c: str, t: float) -> float:
    return hv(c, t) if c in GASES else hv(c, t) - hvap(c, t)


def h_liq(n: dict, t: float) -> float:
    """kW of a liquid stream (dissolved gases counted as gas)."""
    return sum(v * hl(c, t) for c, v in n.items()) / 3600.0


def h_vap(n: dict, t: float) -> float:
    return sum(v * hv(c, t) for c, v in n.items()) / 3600.0


def psat(c: str, t: float) -> float:
    """Pa"""
    x = chem(c).VaporPressure
    if c == "C3" and t > 350.0:
        slope = math.log(x(350.0) / x(330.0)) / (1.0 / 350.0 - 1.0 / 330.0)
        return x(350.0) * math.exp(slope * (1.0 / t - 1.0 / 350.0))
    return x(t)


def solve_t(target: float, fn, lo: float = 270.0, hi: float = 480.0) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: fn(t) - target, lo, hi)


def condensable(n: dict) -> dict:
    return {c: v for c, v in n.items() if c not in GASES and v > 0}


def bubble(n: dict, p_kpa: float) -> float:
    n = condensable(n)
    tot = sum(n.values())
    return solve_t(1.0, lambda t: sum(v / tot * psat(c, t) for c, v in n.items()) / (p_kpa * 1000.0), 220.0, 500.0)


def dew(n: dict, p_kpa: float) -> float:
    """Dew point with the gases counted as non-condensable."""
    tot = sum(n.values())
    n = condensable(n)
    return solve_t(-1.0, lambda t: -sum(v / tot / psat(c, t) for c, v in n.items()) * p_kpa * 1000.0, 220.0, 500.0)


def flash(n: dict, t: float, p_kpa: float) -> tuple[dict, dict]:
    from scipy.optimize import brentq

    tot = sum(n.values())
    k = {c: 1.0e4 if c in GASES else psat(c, t) / (p_kpa * 1000.0) for c in n}

    def f(b: float) -> float:
        return sum(v / tot * (k[c] - 1.0) / (1.0 + b * (k[c] - 1.0)) for c, v in n.items())

    beta = 0.0 if f(0.0) <= 0.0 else 1.0 if f(1.0) >= 0.0 else brentq(f, 0.0, 1.0)
    vap = {c: v * beta * k[c] / (1.0 + beta * (k[c] - 1.0)) for c, v in n.items()}
    return vap, {c: v - vap[c] for c, v in n.items()}


def vent_fraction(gas: float, feed: float, p_vap: float, p: float) -> float:
    """Share of a condensable that leaves with `gas` kmol/h of permanent gas saturated with it."""
    y = p_vap / p
    return gas * y / (1.0 - y) / feed


def one_stage_recovery(volatility: float, reference: float) -> float:
    """Share evaporated in one equilibrium stage of a component `volatility` times as volatile as a
    reference component of which the share `reference` evaporates."""
    x = volatility * reference / (1.0 - reference)
    return x / (1.0 + x)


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


def feed_q(n: dict, h_feed: float, p: float) -> float:
    """Liquid fraction of the feed let down to the column pressure at constant enthalpy."""

    def h(t: float) -> float:
        vap, liq = flash(n, t, p)
        return h_vap(vap, t) + h_liq(liq, t)

    vap, _ = flash(n, solve_t(h_feed, h, 230.0, 480.0), p)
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
    low = max(a for c, a in alpha.items() if a < lk * (1 - 1e-9))
    eq = lambda th: sum(alpha[c] * feed[c] / tot / (alpha[c] - th) for c in ids) - (1.0 - q)  # noqa: E731
    theta = brentq(eq, low * (1 + 1e-9), lk * (1 - 1e-9))
    d = sum(dist.get(c, 0.0) for c in ids)
    return sum(alpha[c] * dist.get(c, 0.0) / d / (alpha[c] - theta) for c in ids) - 1.0, lk


def rho(n: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's volumes, additive (ASSUMED)."""
    mass = vol = 0.0
    for c, v in condensable(n).items():
        vm = chem(c).VolumeLiquid(min(t, 0.9 * chem(c).Tc), 5.0e6 if c == "C3" else 3.0e6)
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
    product = {"C": -393510.0, "H": -120913.0}  # J/mol: CO2, half of H2O(g); CODATA key values (SRC-9)
    total = sum(v * (hl(c, T0) - sum(product.get(e, 0.0) * k for e, k in chem(c).atoms.items())) for c, v in n.items() if c not in GASES)
    return total / kg(n)


def main() -> None:
    fs = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s) for sid, s in streams.items()}
    state = {sid: s["state"]["design"] for sid, s in streams.items()}
    t = {sid: x["temperature"]["value"] for sid, x in state.items() if "scripts/balance.py" not in x["temperature"]["source"]}
    p = {sid: x["pressure"]["value"] for sid, x in state.items()}
    q: dict[str, float] = {}
    report: list[str] = []

    def liq(sid: str) -> float:
        return h_liq(n[sid], t[sid])

    # --- column product temperatures
    for c in COLUMNS.values():
        c["t_top"] = dew(n[c["D"]], c["top"]) if c["vap"] else bubble(n[c["D"]], c["top"])
        c["t_bot"] = bubble(n[c["B"]], c["bot"])
        t[c["D"]], t[c["B"]] = c["t_top"], c["t_bot"]

    # --- epoxidation feed and light oxygenates mixed
    h21 = liq("S12") + liq("S19") + liq("S20")
    t["S21"] = solve_t(h21, lambda x: h_liq(n["S21"], x))
    t["S35"] = solve_t(liq("S30") + liq("S31"), lambda x: h_liq(n["S35"], x))

    # --- oxidation: R-101, E-102 and V-101 as one envelope
    permanent = {c: n["S6"][c] for c in GASES}
    up = permanent | {c: sum(permanent.values()) / (1.0 - sum(VENT_GAS.values())) * y for c, y in VENT_GAS.items()}
    back = {c: up[c] - n["S6"].get(c, 0.0) for c in VENT_GAS}
    q["Q3"] = h_vap(up, t["S5"]) - h_vap(n["S6"], t["S6"]) - h_liq(back, t["S6"])
    raised = liq("S4") + h_vap(n["S2"], t["S2"]) - liq("S7") - h_vap(n["S6"], t["S6"]) - q["Q3"]
    made = {"OXP": hl("TBHP", T0) - hl("IC4", T0), "OXA": hl("TBA", T0) - hl("IC4", T0),
            "OXC": hl("ACE", T0) + hl("MEOH", T0) - hl("IC4", T0),
            "EPO": hl("PO", T0) + hl("TBA", T0) - hl("C3", T0) - hl("TBHP", T0)}
    report.append("heats of reaction at 298 K, liquid, kJ/mol: " + ", ".join(f"{k} {v / 1000.0:.1f}" for k, v in made.items()))

    # --- epoxidation: isothermal outlet
    q["Q7"] = h21 - liq("S22")

    # --- column duties
    for cid, c in COLUMNS.items():
        feed, dist, bot = n[c["F"]], n[c["D"]], n[c["B"]]
        h_feed = liq(c["F"])
        fq = feed_q(feed, h_feed, 0.5 * (c["top"] + c["bot"]))
        rmin, alpha = underwood(c, feed, dist, math.sqrt(c["t_top"] * c["t_bot"]), fq)
        r = max(REFLUX_FACTOR * rmin, REFLUX_MIN)
        latent = sum(v * hvap(k, c["t_top"]) for k, v in condensable(dist).items()) / 3600.0
        c["r"] = r
        c["cond"] = r * latent if c["vap"] else (r + 1.0) * latent
        h_dist = h_vap(dist, c["t_top"]) if c["vap"] else h_liq(dist, c["t_top"])
        c["reb"] = c["cond"] + h_dist + h_liq(bot, c["t_bot"]) - h_feed
        report.append(f"{cid}: {c['top']:.0f}/{c['bot']:.0f} kPa(a), top {c['t_top']:.1f} K, bottom {c['t_bot']:.1f} K, feed q {fq:.3f}, "
                      f"alpha {c['lk']}/{c['hk']} {alpha:.2f}, Rmin {rmin:.3f}, reflux ratio {r:.3f}; reboiler {c['reb']:.0f} kW, condenser {c['cond']:.0f} kW")
    q["Q4"], q["Q5"], q["Q8"] = (COLUMNS[c]["reb"] for c in ("C101", "C102", "C201"))
    q["Q12"] = COLUMNS["C301"]["cond"]
    q["Q15"], q["Q16"] = COLUMNS["C401"]["reb"], COLUMNS["C401"]["cond"]
    # C-302: reflux on the propylene oxide, products cooled to 313 K on cooling water; the propylene
    # oxide then goes to storage temperature on chilled water (E-302)
    latent = n["S29"]["PO"] * hvap("PO", t["S27"]) / 3600.0
    q["Q13"] = (REFLUX_C302 + 1.0) * latent + h_liq(n["S29"], t["S27"]) - h_liq(n["S29"], T_CW_OUT)
    q["Q14"] = h_liq(n["S29"], T_CW_OUT) - liq("S29")
    q["Q1"] = q["Q13"] + q["Q14"] + liq("S29") + liq("S30") - liq("S27")
    # the steam raised by R-101 serves C-302 and C-301, the rest goes to C-401 before LP steam
    q["Q2"] = COLUMNS["C301"]["reb"]
    q["Q11"] = raised - q["Q1"] - q["Q2"]
    q["Q15"] -= q["Q11"]
    report.append(f"E-102 raises {raised:.0f} kW of steam at {T_STEAM} K, {raised / kg(n['S29']):.3f} kWh/kg PO; C-302 {q['Q1']:.0f}, C-301 {q['Q2']:.0f}, C-401 {q['Q11']:.0f} of "
                  f"{COLUMNS['C401']['reb']:.0f} kW; approach {T_STEAM - t['S32']:.1f} K to C-401's bottom, {398.15 - T_STEAM:.1f} K from the 125 degC circulation")
    # E-402: one equilibrium stage
    t["S34"] = bubble(n["S34"], p["S34"])
    q["Q17"] = h_vap(n["S33"], t["S34"]) + liq("S34") - liq("S32")
    q["Q18"] = h_vap(n["S33"], t["S34"]) - liq("S33")

    # --- compressors. C-102's and C-201's tops are too cold for cooling water: their reflux is
    # condensate at 313 K let down, so the compressor and the condenser also carry that loop
    def overhead(cid: str, suction: str, discharge: str) -> tuple[float, float, float]:
        cond = COLUMNS[cid]["cond"]
        ret = cond / (h_vap(n[suction], t[suction]) - h_liq(n[suction], T_CW_OUT))
        w, t[discharge] = compress(n[suction], t[suction], p[suction], p[discharge])
        report.append(f"{cid}: {ret:.3f} mol of condensate returned as reflux per mol of overhead")
        return w * (1.0 + ret), ret, ret * (h_vap(n[discharge], t[discharge]) - h_liq(n[discharge], T_CW_OUT))

    q["P2"], _, loop_ic4 = overhead("C102", "S10", "S11")
    q["Q6"] = h_vap(n["S8"], t["S8"]) + h_vap(n["S11"], t["S11"]) - liq("S3") + COLUMNS["C101"]["cond"] + loop_ic4
    report.append(f"E-101: isobutane bubble point at {p['S3']:.0f} kPa(a) {bubble(n['S3'], p['S3']):.1f} K")
    q["P4"], _, loop_c3 = overhead("C201", "S23", "S25")

    # vent condenser E-202: a reflux condenser on the drum. Drum vapour in equilibrium with the
    # condensate rises, its condensate runs back in equilibrium with it, the vent leaves at S26
    y_drum, x_drum = oxygen_propylene(t["S19"], p["S19"])
    y_vent, _ = oxygen_propylene(t["S26"], p["S26"])
    o2 = n["S26"]["O2"]  # what the reactor makes: at steady state all of it leaves here
    vent_c3 = o2 * (1.0 - y_vent) / y_vent
    dissolved = (n["S25"]["C3"] - vent_c3) * x_drum / (1.0 - x_drum)
    rise = o2 * (1.0 - x_drum / y_vent) / (y_drum - x_drum)  # kmol/h of drum vapour, oxygen balance
    down = rise - o2 / y_vent
    q["Q10"] = (h_vap({"O2": rise * y_drum, "C3": rise * (1.0 - y_drum)}, t["S19"])
                - h_liq({"O2": down * x_drum, "C3": down * (1.0 - x_drum)}, t["S19"]) - h_vap(n["S26"], t["S26"]))
    q["Q9"] = h_vap(n["S25"], t["S25"]) - h_vap(n["S26"], t["S26"]) - liq("S19") + loop_c3 - q["Q10"]
    report.append(f"E-201 drum: oxygen {y_drum * 100:.2f} mol% in the vapour, {x_drum * 100:.3f} in the condensate; E-202 vent {y_vent * 100:.2f} mol%; "
                  f"drum vapour {rise:.0f} kmol/h, condensate back {down:.0f} kmol/h")

    splits = {  # equilibrium, flowsheet
        "V-101 isobutane to the vent": (vent_fraction(sum(permanent.values()), n["S5"]["IC4"], psat("IC4", t["S6"]) / 1000.0, p["S6"]), n["S6"]["IC4"] / n["S5"]["IC4"]),
        "E-201 oxygen to the vent": (o2 / (o2 + dissolved), o2 / n["S25"]["O2"]),
        "E-201 propylene to the vent": (vent_c3 / n["S25"]["C3"], n["S26"]["C3"] / n["S25"]["C3"]),
        "E-402 hydroperoxide evaporated": (one_stage_recovery(psat("TBHP", t["S34"]) / psat("TBA", t["S34"]), n["S33"]["TBA"] / n["S32"]["TBA"]), n["S33"]["TBHP"] / n["S32"]["TBHP"]),
    }
    for name, (equilibrium, used) in splits.items():
        report.append(f"{name}: equilibrium {equilibrium:.6f}, flowsheet {used:.6f}")

    # --- pumps
    feed_pump = pump(n["S4"], t["S4"], p["S4"] - p["S3"])
    circulation = CIRCULATION * pump(n["S7"], t["S7"], DP_CIRCULATION)
    report.append(f"P1: feed pump {feed_pump:.0f} kW, circulation {circulation:.0f} kW ({CIRCULATION * kg(n['S7']) / 1000.0:.0f} t/h)")
    q["P1"] = feed_pump + circulation
    q["P3"] = sum(pump(n[s], t[s], p["S21"] - p[s]) for s in ("S12", "S19", "S20"))
    q["P5"] = (sum(pump({k: v * c["r"] for k, v in n[c["D"]].items()}, c["t_top"], DP_REFLUX) for c in COLUMNS.values())
               + sum(pump(n[s], t[s], DP_REFLUX) for s in ("S28", "S32", "S33"))
               + pump({k: v * REFLUX_C302 for k, v in n["S29"].items()}, t["S27"], DP_REFLUX))

    out_doc: dict[str, dict] = {}
    for sid, x in state.items():
        if "scripts/balance.py" in x["temperature"]["source"]:
            out_doc[sid] = {"temperature": round(t[sid], 1)}
    for key in sorted(q, key=lambda k: (k[0], int(k[1:]))):
        out_doc[key] = {"duty": round(float(q[key]), 0)}
    for key, value in out_doc.items():
        print(key, value)
    for line in report:
        print(line)
    for key, value in q.items():
        if value < 0:
            raise SystemExit(f"{key} is negative: {value:.0f} kW")

    # --- totals and cross-checks, not flowsheet values
    names = {"LPS": "LP steam", "POWER": "power", "CW": "cooling water", "CHW": "chilled water"}
    total = dict.fromkeys(names.values(), 0.0)
    for s in fs["streams"]:
        if s.get("kind") == "energy":
            for end in (s["from"].split(".")[0], s["to"].split(".")[0]):
                if end in names:
                    total[names[end]] += q[s["id"]]
    po, tba = kg(n["S29"]), kg(n["S33"])
    print(f"propylene oxide {po:.0f} kg/h, {n['S29']['PO'] * MW['PO'] / po * 100:.3f} wt%; tert-butanol {tba:.0f} kg/h, "
          f"{n['S33']['TBA'] * MW['TBA'] / tba * 100:.2f} wt% with {n['S33']['TBHP'] * MW['TBHP'] / tba * 100:.2f} wt% hydroperoxide; ratio {tba / po:.3f}")
    print(f"steam used with the steam raised on site: {total['LP steam'] + raised:.0f} kW, {(total['LP steam'] + raised) / po * 3.6:.2f} GJ/t PO")
    for k, v in total.items():
        print(f"{k}: {v:.0f} kW, {v / po:.4f} kWh/kg PO, {v / po * 3.6:.2f} GJ/t PO")
    for label, sid in (("isobutane", "S1"), ("oxygen", "S2"), ("propylene", "S20"), ("light oxygenates", "S35"), ("residue", "S34"), ("oxidation vent", "S6"), ("propylene vent", "S26")):
        print(f"{label}: {kg(n[sid]):.1f} kg/h, {kg(n[sid]) / po:.5f} kg/kg PO; " + ", ".join(f"{c} {v * MW[c] / kg(n[sid]) * 100:.2f} wt%" for c, v in n[sid].items()))
    print("crude propylene oxide, ppm wt: " + ", ".join(f"{c} {v * MW[c] / kg(n['S27']) * 1e6:.0f}" for c, v in n["S27"].items()))
    print(f"hydroperoxide solution: {n['S12']['TBHP'] * MW['TBHP'] / kg(n['S12']) * 100:.1f} wt% TBHP")
    print(f"LHV kJ/kg: PO {lhv(n['S29']):.0f}, tert-butanol {lhv(n['S33']):.0f}, light oxygenates {lhv(n['S35']):.0f} ({kg(n['S35']) * lhv(n['S35']) / 3600:.0f} kW)")
    co2 = {s: sum(v * chem(c).atoms.get("C", 0) for c, v in n[s].items()) * 44.009 / po for s in ("S35", "S26", "S6", "S34")}
    print("CO2 if burnt, kg/kg PO: " + ", ".join(f"{s} {v:.4f}" for s, v in co2.items()))
    h_in = liq("S1") + h_vap(n["S2"], t["S2"]) + liq("S20") + total["LP steam"] + q["P2"] + q["P4"]
    h_out = h_vap(n["S6"], t["S6"]) + h_vap(n["S26"], t["S26"]) + sum(liq(s) for s in ("S29", "S33", "S34", "S35")) + total["cooling water"] + total["chilled water"]
    print(f"energy closure (formation basis; pump work left out): in {h_in:.0f} kW, out {h_out:.0f} kW, difference {h_in - h_out:.0f} kW")

    for name, (equilibrium, used) in splits.items():
        if abs(used / equilibrium - 1.0) > SPLIT_TOL:
            raise SystemExit(f"{name} is {used:.6f} in process/flowsheet.yaml, {equilibrium:.6f} at equilibrium")
    if max(t["S28"], t["S32"]) > T_STEAM - 8.0:
        raise SystemExit(f"the bottoms of C-301 ({t['S28']:.1f} K) or C-401 ({t['S32']:.1f} K) are too hot for the steam of E-102 at {T_STEAM} K")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out_doc}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
