"""What core cannot calculate in the acetone plant (DESIGN.md D-005 to D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
fresh isopropanol, the make-up water and the combustion air (design specifications), the
reactor R101 and the heater H101 (conversion steps), the component separators V101, T101, C201
and C202, the purge split and the two recycles (tears S20, S23). Core also writes the heater's
casing loss (Q5), the residual of H101's energy balance, and compares the reactor duty Q4 given
here with its own conversion-step duty of R101 (ADR 0059). This script reads the propagated
streams and gives what core has no model for:

- the temperatures of the column products (bubble points), of the feed vaporiser's outlet (dew
  point), of the mixers and of the exchangers' outlets;
- the duties of the vaporiser (Q2), the feed / effluent exchanger (Q1), the superheater (Q3), the
  reactor (Q4: the ideal-gas enthalpy of S6 less S5 with the formation enthalpies of
  materials.yaml, which is what core's conversion duty is; the heater's model needs it given),
  the effluent condenser and chiller (Q6, Q7), the columns' condensers and reboilers (Q8, Q9,
  Q11, Q12), the interchanger E-202 (Q13), the coolers (Q10, Q14, Q15) and the pumps (P1 to P5);
- the natural gas S30 that the heater burns: its heat (LHV, from the same formation enthalpies)
  covers Q3, Q4 and the flue gas at the stack, with 1.5 % of it lost from the casing (D-007).
  The stack temperature S32 is the coldest flue-gas heat sink, the convection coil E-103's feed
  inlet S4, plus a 30 K approach (ASSUMED): the heater has no colder coil (no steam raising, no
  air preheat), so it cannot cool its flue gas further. The script also prints the flue gas
  temperature leaving the radiant section, which must stay above the reactor outlet.

It also checks the ASSUMED splits of V101 and T101 against a flash and a Kremser calculation and
prints the reaction equilibrium at the reactor's outlet (both printed only).

Enthalpies: ideal gas from the formation enthalpies and fitted heat capacities of
process/materials.yaml (reference ideal gas at 298.15 K, as the flowsheet's
`enthalpy_reference`); a liquid is the ideal gas less thermo 0.6.1's heat of vaporization at its
temperature (heats of mixing left out). Phase equilibrium: modified UNIFAC (Dortmund) activity
coefficients with thermo's vapour pressures, ideal vapour; hydrogen, propylene and the flue-gas
components are not condensed (an estimate, DESIGN.md SRC-6, L-1). Minimum reflux: the pinch of
the acetone/water binary (C-201, isopropanol counted as water) and of the isopropanol/water
binary (C-202), saturated liquid feeds; reflux 1.3 times the minimum (ASSUMED, D-008).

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
R = 8.314462618
CAS = {"IPA": "67-63-0", "ACE": "67-64-1", "H2O": "7732-18-5"}
CONDENSABLE = ("IPA", "ACE", "H2O")

# design choices (DESIGN.md D-005 to D-009), ASSUMED unless a source is named
VAPORISER_KPA = 330.0  # E-102's outlet
C201_TOP_KPA, C201_BOT_KPA, C201_FEED_KPA = 110.0, 130.0, 120.0
C202_TOP_KPA, C202_BOT_KPA, C202_FEED_KPA = 110.0, 130.0, 120.0
RMIN_FACTOR = 1.3  # reflux over the minimum (D-008)
E202_APPROACH = 10.0  # K, hot inlet to cold outlet (D-008)
CW_RETURN_K = 308.15  # K, cooling-water return (flowsheet CW terminal)
E203_APPROACH = 5.0  # K, E-203 hot inlet to cooling-water return (ASSUMED, D-008)
CASING_LOSS = 0.015  # of the fired heat, LHV (D-007)
STACK_APPROACH = 30.0  # K, stack over E-103's cold inlet S4, the coldest flue-gas sink (D-007)
KREMSER_STAGES = 10  # theoretical stages of T-101 (D-006)
PUMP_EFF = 0.65  # pump and motor
RHO = {"IPA": 770.0, "ACE": 780.0, "H2O": 990.0}  # kg/m3 near 300-330 K, rounded (thermo 0.6.1)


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


COMPS: dict = {}
_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_ig(c: str, t: float, formation: bool = True) -> float:
    """Ideal-gas molar enthalpy, kJ/kmol, from materials.yaml (fitted cp/R polynomial)."""
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    sens = R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a)))
    return sens + (ig["dHf_298"] if formation else 0.0)


def s_ig(c: str, t: float) -> float:
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    return ig["S_298"] + R * (a[0] * math.log(t / T0) + sum(a[i] / i * (t ** i - T0 ** i) for i in range(1, len(a))))


def hvap(c: str, t: float) -> float:
    """Heat of vaporization, kJ/kmol (thermo's EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def enthalpy(vap: dict[str, float], liq: dict[str, float], t: float, formation: bool = False) -> float:
    """Stream enthalpy, kW, of a vapour part and a liquid part at t."""
    h = sum(v * h_ig(c, t, formation) for c, v in vap.items())
    h += sum(v * (h_ig(c, t, formation) - hvap(c, t)) for c, v in liq.items())
    return h / 3600.0


def h_liq(n, t):
    return enthalpy({}, n, t)


def h_vap(n, t):
    return enthalpy(n, {}, t)


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def k_values(x: dict[str, float], t: float, p_kpa: float) -> dict[str, float]:
    ids = [c for c in x if x[c] > 0]
    tot = sum(x[c] for c in ids)
    g = gammas(ids, [x[c] / tot for c in ids], t)
    return {c: gi * chem(c).VaporPressure(t) / (p_kpa * 1000.0) for gi, c in zip(g, ids)}


def bubble(n: dict[str, float], p_kpa: float) -> float:
    from scipy.optimize import brentq

    x = {c: v for c, v in n.items() if c in CONDENSABLE and v > 1e-12}
    tot = sum(x.values())

    def f(t):
        k = k_values(x, t, p_kpa)
        return sum(x[c] / tot * k[c] for c in x) - 1.0

    return brentq(f, 250.0, 480.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    """Dew point of a vapour of condensables: the liquid in equilibrium found by substitution."""
    from scipy.optimize import brentq

    y = {c: v / sum(n.values()) for c, v in n.items() if v > 1e-12}

    def f(t):
        x = dict(y)
        for _ in range(60):
            k = k_values(x, t, p_kpa)
            xn = {c: y[c] / k[c] for c in y}
            s = sum(xn.values())
            xn = {c: v / s for c, v in xn.items()}
            if max(abs(xn[c] - x[c]) for c in y) < 1e-10:
                break
            x = xn
        k = k_values(x, t, p_kpa)
        return sum(y[c] / k[c] for c in y) - 1.0

    return brentq(f, 300.0, 480.0)


def flash(n: dict[str, float], t: float, p_kpa: float) -> tuple[dict[str, float], dict[str, float]]:
    """Isothermal flash; components other than isopropanol, acetone and water stay in the gas."""
    from scipy.optimize import brentq

    cond = [c for c in n if c in CONDENSABLE and n[c] > 0]
    nc = sum(v for c, v in n.items() if c not in CONDENSABLE)
    f_tot = sum(n.values())
    x = {c: n[c] for c in cond}
    for _ in range(100):
        k = k_values(x, t, p_kpa)

        def g(v):
            return nc + sum(n[c] * k[c] * v / (f_tot - v + k[c] * v) for c in cond) - v

        v = brentq(g, max(nc, 1e-12) * (1 + 1e-9), f_tot * (1 - 1e-12))
        xn = {c: n[c] * (f_tot - v) / (f_tot - v + k[c] * v) for c in cond}
        if max(abs(xn[c] - x[c]) for c in cond) < 1e-10:
            x = xn
            break
        x = xn
    liq = x
    vap = {c: n[c] - liq.get(c, 0.0) for c in n}
    return vap, liq


def solve_t(fun, lo: float, hi: float) -> float:
    from scipy.optimize import brentq

    return brentq(fun, lo, hi)


def binary_y(light: str, heavy: str, x: float, p_kpa: float) -> tuple[float, float]:
    n = {light: x, heavy: 1.0 - x}
    t = bubble(n, p_kpa)
    k = k_values(n, t, p_kpa)
    return t, x * k[light]


def rmin_binary(light: str, heavy: str, z: float, xd: float, p_kpa: float) -> tuple[float, float]:
    """Minimum reflux of a saturated-liquid feed (q = 1): the largest (xD - y)/(y - x) on the
    equilibrium curve from the feed's x to the distillate (a tangent pinch shows there).
    Returns (Rmin, the pinch x)."""
    import numpy as np

    best, xp = 0.0, z
    for x in np.linspace(z, xd * 0.9999, 300):
        y = binary_y(light, heavy, x, p_kpa)[1]
        if y > x:
            r = (xd - y) / (y - x)
            if r > best:
                best, xp = r, x
    return best, xp


def lump(n: dict[str, float], light: str) -> tuple[float, float]:
    """Light component and the rest (counted as the heavy key) in kmol/h."""
    a = n.get(light, 0.0)
    return a, sum(v for c, v in n.items() if c in CONDENSABLE) - a


def main() -> None:
    fs, comps = load()
    COMPS.update(comps)
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    def put_t(sid, t):
        out[sid] = {"temperature": round(float(t), 2)}

    def put_q(qid, q):
        out[qid] = {"duty": round(float(q), 1)}

    # ---- feed: C-202 distillate at its bubble point, mixed with the fresh isopropanol, vaporised
    t20 = bubble(n["S20"], C202_TOP_KPA)
    put_t("S20", t20)
    h2 = h_liq(n["S1"], temp["S1"]) + h_liq(n["S20"], t20)
    t2 = solve_t(lambda t: h_liq(n["S2"], t) - h2, 280.0, 400.0)
    put_t("S2", t2)
    t3 = dew(n["S2"], VAPORISER_KPA)
    put_t("S3", t3)
    q2 = h_vap(n["S3"], t3) - h_liq(n["S2"], t2)
    # ---- E-101: the feed vapour to S4 (573.15 K, ASSUMED); the effluent gives that heat
    q1 = h_vap(n["S4"], temp["S4"]) - h_vap(n["S3"], t3)
    h6 = h_vap(n["S6"], temp["S6"])
    t7 = solve_t(lambda t: h_vap(n["S7"], t) - (h6 - q1), 300.0, 640.0)
    put_t("S7", t7)
    # ---- E-103 and R-101 (ideal gas with formation enthalpies: core's basis)
    q3 = h_vap(n["S5"], temp["S5"]) - h_vap(n["S4"], temp["S4"])
    q4 = enthalpy(n["S6"], {}, temp["S6"], True) - enthalpy(n["S5"], {}, temp["S5"], True)
    # ---- H-101: natural gas (as methane) for Q3 + Q4 + the flue gas at its stack temperature
    o2_per_ch4 = None
    y_o2 = 0.03  # flowsheet spec `air`
    a = (2.0 + y_o2) / (1.0 - y_o2 / 0.21)  # kmol O2 in the air per kmol CH4
    o2_per_ch4 = a
    lhv = h_ig("CH4", T0) + 2 * 0.0 - (h_ig("CO2", T0) + 2 * h_ig("H2O", T0))  # kJ/kmol, water as vapour
    t_flue = temp["S4"] + STACK_APPROACH
    put_t("S32", t_flue)
    flue = {"CO2": 1.0, "H2O": 2.0, "O2": a - 2.0, "N2": a * 0.79 / 0.21}
    flue_sens = sum(v * h_ig(c, t_flue, False) for c, v in flue.items())  # per kmol CH4
    air_sens = (a * h_ig("O2", temp["S31"], False) + a * 0.79 / 0.21 * h_ig("N2", temp["S31"], False))
    fuel_sens = h_ig("CH4", temp["S30"], False)
    per_kmol = (1.0 - CASING_LOSS) * lhv - flue_sens + air_sens + fuel_sens  # kJ to the process
    n_ch4 = (q3 + q4) * 3600.0 / per_kmol
    out["S30"] = {"flow": round(n_ch4 * comps["CH4"]["molar_mass"], 2)}
    fired = n_ch4 * lhv / 3600.0
    # flue gas leaving the radiant section (entering E-103): the stack's enthalpy plus Q3
    h_bw = n_ch4 * flue_sens / 3600.0 + q3
    t_bridgewall = solve_t(lambda t: n_ch4 * sum(v * h_ig(c, t, False) for c, v in flue.items()) / 3600.0 - h_bw,
                           t_flue, 2500.0)
    # ---- E-104, E-105: condensation of the effluent
    v8, l8 = flash(n["S8"], temp["S8"], pres["S8"])
    v9, l9 = flash(n["S9"], temp["S9"], pres["S9"])
    q6 = h_vap(n["S7"], t7) - enthalpy(v8, l8, temp["S8"])
    q7 = enthalpy(v8, l8, temp["S8"]) - enthalpy(v9, l9, temp["S9"])
    # V-101 check: the flash's shares to the gas against the flowsheet's recovery
    v101_split = {c: v9[c] / n["S9"][c] for c in CONDENSABLE if n["S9"].get(c)}
    # ---- T-101: Kremser check, rich water's temperature from the adiabatic balance
    g_in = sum(n["S10"].values())
    l_in = sum(n["S26"].values())
    t_abs = temp["S26"]
    kremser = {}
    for c in ("ACE", "IPA"):
        gam_inf = gammas([c, "H2O"], [1e-6, 1 - 1e-6], t_abs)[0]
        m = gam_inf * chem(c).VaporPressure(t_abs) / (pres["S10"] * 1000.0)
        a_f = l_in / (m * g_in)
        kremser[c] = (a_f - 1.0) / (a_f ** (KREMSER_STAGES + 1) - 1.0)
    h_in = h_vap(n["S10"], temp["S10"]) + h_liq(n["S26"], temp["S26"])
    t13_adiabatic = solve_t(lambda t: h_vap(n["S12"], temp["S12"]) + h_liq(n["S13"], t) - h_in, 280.0, 340.0)
    t13 = temp["S13"]  # held by the intercooler (D-006)
    q16 = h_in - h_vap(n["S12"], temp["S12"]) - h_liq(n["S13"], t13)
    h14 = h_liq(n["S11"], temp["S11"]) + h_liq(n["S13"], t13)
    t14 = solve_t(lambda t: h_liq(n["S14"], t) - h14, 270.0, 340.0)
    put_t("S14", t14)
    # ---- C-201, C-202 products at their bubble points
    t15 = bubble(n["S15"], C201_TOP_KPA)
    t17 = bubble(n["S17"], C201_BOT_KPA)
    t18 = bubble(n["S18"], C202_BOT_KPA)
    put_t("S15", t15)
    put_t("S17", t17)
    put_t("S18", t18)
    # ---- E-202: crude acetone heated by C-202's bottoms
    # (to the feed's bubble point at the feed stage, or as far as the approach at either end allows;
    # the water leaves no colder than the cooling-water return plus the trim cooler's approach,
    # so that E-203 keeps a positive cooling-water duty)
    t27_max = min(bubble(n["S27"], C201_FEED_KPA), t18 - E202_APPROACH)
    t21_min = max(t14 + E202_APPROACH, CW_RETURN_K + E203_APPROACH)
    q13 = min(h_liq(n["S27"], t27_max) - h_liq(n["S14"], t14),
              h_liq(n["S18"], t18) - h_liq(n["S21"], t21_min))
    t27 = solve_t(lambda t: h_liq(n["S27"], t) - (h_liq(n["S14"], t14) + q13), t14, t27_max + 1e-6)
    put_t("S27", t27)
    t21 = solve_t(lambda t: h_liq(n["S21"], t) - (h_liq(n["S18"], t18) - q13), 270.0, t18 + 1e-6)
    put_t("S21", t21)
    # ---- C-201: acetone/water pinch (isopropanol counted as water)
    a_f, b_f = lump(n["S27"], "ACE")
    a_d, b_d = lump(n["S15"], "ACE")
    r201min, x201 = rmin_binary("ACE", "H2O", a_f / (a_f + b_f), a_d / (a_d + b_d), C201_FEED_KPA)
    r201 = RMIN_FACTOR * r201min
    lat15 = sum(v * hvap(c, t15) for c, v in n["S15"].items()) / 3600.0
    q9 = (r201 + 1.0) * lat15
    q8 = q9 + h_liq(n["S15"], t15) + h_liq(n["S17"], t17) - h_liq(n["S27"], t27)
    q10 = h_liq(n["S15"], t15) - h_liq(n["S16"], temp["S16"])
    # ---- C-202: isopropanol/water pinch (the acetone trace counted as isopropanol)
    i_f = n["S17"].get("IPA", 0.0) + n["S17"].get("ACE", 0.0)
    w_f = n["S17"].get("H2O", 0.0)
    i_d = n["S20"].get("IPA", 0.0) + n["S20"].get("ACE", 0.0)
    w_d = n["S20"].get("H2O", 0.0)
    r202min, x202 = rmin_binary("IPA", "H2O", i_f / (i_f + w_f), i_d / (i_d + w_d), C202_FEED_KPA)
    r202 = RMIN_FACTOR * r202min
    lat20 = sum(v * hvap(c, t20) for c, v in n["S20"].items()) / 3600.0
    q12 = (r202 + 1.0) * lat20
    q11 = q12 + h_liq(n["S20"], t20) + h_liq(n["S18"], t18) - h_liq(n["S17"], t17)
    # ---- water loop
    q14 = h_liq(n["S21"], t21) - h_liq(n["S22"], temp["S22"])
    h25 = h_liq(n["S23"], temp["S23"]) + h_liq(n["S24"], temp["S24"])
    t25 = solve_t(lambda t: h_liq(n["S25"], t) - h25, 280.0, 340.0)
    put_t("S25", t25)
    q15 = h_liq(n["S25"], t25) - h_liq(n["S26"], temp["S26"])

    # ---- pumps (V dP / efficiency)
    def vol(sid: str) -> float:  # m3/h
        return sum(v * comps[c]["molar_mass"] / RHO[c] for c, v in n[sid].items() if c in CONDENSABLE)

    def pump(v_m3h: float, dp_kpa: float) -> float:
        return v_m3h / 3600.0 * dp_kpa / PUMP_EFF

    p1 = pump(vol("S1"), pres["S2"] - pres["S1"]) + pump(vol("S20"), pres["S2"] - C202_TOP_KPA)
    p2 = pump(vol("S14"), pres["S14"] - pres["S11"])
    p3 = pump(vol("S25"), pres["S25"] - pres["S23"])
    p4 = pump(vol("S15") * r201, 150.0) + pump(vol("S15"), pres["S16"] - C201_TOP_KPA)
    p5 = pump(vol("S20") * r202, 150.0) + pump(vol("S18"), pres["S21"] - C202_BOT_KPA)

    for key, value in (("Q1", q1), ("Q2", q2), ("Q3", q3), ("Q4", q4), ("Q6", q6), ("Q7", q7),
                       ("Q8", q8), ("Q9", q9), ("Q10", q10), ("Q11", q11), ("Q12", q12),
                       ("Q13", q13), ("Q14", q14), ("Q15", q15), ("Q16", q16)):
        put_q(key, value)
    for key, value in (("P1", p1), ("P2", p2), ("P3", p3), ("P4", p4), ("P5", p5)):
        out[key] = {"duty": round(float(value), 2)}

    for k, v in out.items():
        print(k, v)
    product = mass["S16"]
    print(f"V-101 flash at {temp['S9']} K: shares to the gas " + ", ".join(f"{c} {v:.4f}" for c, v in v101_split.items()))
    print(f"T-101: adiabatic, the rich water would leave at {t13_adiabatic:.2f} K; intercooler {q16:.1f} kW")
    print(f"T-101: L/G {l_in / g_in:.3f} mol/mol; Kremser ({KREMSER_STAGES} stages) leaves in the gas: "
          + ", ".join(f"{c} {v:.5f}" for c, v in kremser.items()))
    print(f"C-201: Rmin {r201min:.3f} (pinch x {x201:.4f}), reflux {r201:.3f}; C-202: Rmin {r202min:.3f} "
          f"(pinch x {x202:.4f}), reflux {r202:.3f}")
    print(f"H-101: air O2 {o2_per_ch4:.4f} kmol per kmol CH4, fuel {n_ch4:.3f} kmol/h, fired {fired:.1f} kW (LHV), "
          f"casing loss {CASING_LOSS * fired:.1f} kW, to the process {q3 + q4:.1f} kW; stack {t_flue:.2f} K, "
          f"flue gas leaving the radiant section {t_bridgewall:.1f} K (reactor outlet {temp['S6']} K), "
          f"efficiency {(q3 + q4) / fired:.3f}")
    steam = q2 + q8 + q11
    cw = q6 + q9 + q10 + q12 + q14
    chw = q7 + q15 + q16
    power = p1 + p2 + p3 + p4 + p5
    print(f"per kg of acetone: LP steam {steam / product:.4f} kWh, natural gas {n_ch4 * 16.042 / product:.4f} kg "
          f"({fired / product:.4f} kWh LHV), cooling water {cw / product:.4f} kWh, chilled water {chw / product:.4f} kWh, "
          f"power {power / product:.5f} kWh")
    # Cross-check, not a flowsheet value: the dehydrogenation's equilibrium at the reactor outlet
    tr, pr = temp["S6"], pres["S6"]
    dh = h_ig("ACE", tr) + h_ig("H2", tr) - h_ig("IPA", tr)
    ds = s_ig("ACE", tr) + s_ig("H2", tr) - s_ig("IPA", tr)
    k_eq = math.exp(-(dh - tr * ds) / (R * tr))  # bar
    f5 = n["S5"]
    i0, a0, w0 = f5.get("IPA", 0.0), f5.get("ACE", 0.0), f5.get("H2O", 0.0)
    tot0 = sum(f5.values())

    def eq(x):
        ipa, ace, h2 = i0 * (1 - x), a0 + i0 * x, i0 * x
        tot = tot0 + i0 * x
        return ace * h2 / (ipa * tot) * pr / 100.0 - k_eq

    x_eq = solve_t(eq, 0.01, 0.99999)
    print(f"R-101: K {k_eq:.2f} bar at {tr} K, equilibrium conversion {x_eq:.4f} at {pr} kPa(a) (design 0.90); "
          f"duty Q4 {q4:.1f} kW, of which the heat of reaction at 298 K "
          f"{(n['S6'].get('ACE', 0) - a0) * 56730 / 3600 + (n['S6'].get('C3H6', 0) - f5.get('C3H6', 0)) * 51348 / 3600:.1f} kW")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
