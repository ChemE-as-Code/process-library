"""What core cannot calculate in the HPPO propylene oxide plant (DESIGN.md D-008, D-011).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
H2O2 feed, the fresh propylene, the methanol make-up and the extraction water (design
specifications), the epoxidation reactor R101 and the peroxide decomposer R301 (conversion
steps), the component separators C101, D102, C102, V301 and C301 and the two recycles (tears S4
and S5). It also writes the duties of R101 (Q1) and R301 (Q8), core's conversion-step duties on
the liquid basis. This script reads the propagated streams and gives what core has no model for:

- the temperatures of the reactor feed (S6, adiabatic mixing), of the column products (S11,
  S13, S15: bubble points at the column pressures), of the joined bottoms (S16, S17, adiabatic
  mixing; R-301 is held at that temperature), of the degassed bottoms (S19, from V301's energy
  balance), of the methanol recycle and the effluent leaving the two-pressure methanol column
  (S20, S21), of K-101's discharge (S9) and of the joined vents (S23, adiabatic mixing);
- the reboiler and condenser duties of the pre-evaporator C-101 (Q2, Q3), the extractive
  distillation C-102 (Q5, Q6) and the methanol column pair C-301A/C-301B (Q9, Q10); the
  propylene cooler and absorber D-102 (Q4); the coolers E-201, E-301 and E-302 (Q7, Q11,
  Q12); V-301's vent condenser (Q17); the compressor K-101 (P1), the pumps (P2) and R-101's
  coolant circulation (P3);
- the heat integration of D-011: the methanol column split into two columns at two pressures
  (C-301A at 600 kPa(a), C-301B at 1200 kPa(a), after US 8,134,018 B2), C-301B's condenser
  reboiling C-301A (E-303) and C-301B's bottoms preheating C-301A's bottoms on their way to
  C-301B (E-304); C-301A's top vapour reboiling C-101 (E-103, Q2) and C-102 (E-104, Q5), the
  rest of it to cooling water (Q10); the split between the two columns is solved so that
  C-301B's condenser duty equals C-301A's reboiler duty;
- the brine duties of the two vent chillers (Q15 on D-102's vent, Q16 on V-301's vent) that
  return the methanol vapour the vents carry. The vents carry no methanol in the material
  balance, so the steps D102 and V301 are closed on their own streams: the methanol the vent
  takes up is evaporated in the step and the chiller returns it, so Q4 is D102's balance less
  Q15, and S19's temperature is V301's balance with Q16 and Q17.

Checks printed, not flowsheet values: every heat-integration match keeps DT_MIN (E-303, E-103,
E-104 and the MP steam on C-301B); D-102 recovers the propylene by absorption in the methanol
recycle at 313 K (an equilibrium-stage absorber, since with the dilution nitrogen the
propylene's dew point at 1.8 MPa is below cooling water); the vent chillers' methanol in and
out; R-101's coolant circulation; R101's duty on the script's heat capacities against core's
Q1; the energy balances of the steps D102 and V301; the plant's energy closure.

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-7, L-2). Hydrogen peroxide
(no UNIFAC groups) and oxygen are left out of the bubble and dew points. Enthalpy basis: each
component as a liquid at 298.15 K. A liquid's enthalpy is its liquid heat capacity integrated
from 298.15 K (thermo's HeatCapacityLiquid); a condensable vapour adds its heat of vaporization
at its temperature (thermo's EnthalpyVaporization). Propylene in a gas, and oxygen and nitrogen
everywhere, take the gas path: the heat of vaporization at 298.15 K (0 for oxygen) and the
ideal-gas heat capacity (HeatCapacityGas). Heats of mixing are left out. Column refluxes are
ASSUMED (D-006, D-011); C-101 runs without reflux, as US 7,141,683 B2 allows.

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
CAS = {"C3": "115-07-1", "PO": "75-56-9", "MEOH": "67-56-1", "H2O": "7732-18-5",
       "H2O2": "7722-84-1", "O2": "7782-44-7", "MP": "107-98-2", "PG": "57-55-6",
       "N2": "7727-37-9"}
VOLATILE = ("C3", "PO", "MEOH", "H2O", "MP", "PG")  # with UNIFAC groups; H2O2, O2, N2 left out
GAS = ("O2", "N2")  # always on the gas path

# design choices (DESIGN.md D-006 to D-008, D-011), ASSUMED unless a source is named
C101_TOP_KPA, C101_BOT_KPA = 300.0, 320.0  # US 7,141,683 B2: 1.5 to 8 bar
C101_COND_K = 313.15  # partial condenser outlet on cooling water
C102_TOP_KPA, C102_BOT_KPA = 180.0, 200.0
C102_REFLUX = 2.0  # US 7,141,683 B2: reflux 1 to 4
# D-011: the methanol column as two columns at two pressures (US 8,134,018 B2: K1 at 2 to 8,
# preferably 2.5 to 6 bar, example 3.9; K2 at 8 to 14, preferably 9 to 13 bar, example 10.8, run
# with 16 bar steam). K1 at 6 bar so that its top vapour can reboil C-101 (bottoms 378 K)
C301A_TOP_KPA, C301A_BOT_KPA = 600.0, 620.0
C301B_TOP_KPA, C301B_BOT_KPA = 1200.0, 1220.0
C301A_REFLUX = 2.0  # US 7,141,683 B2's example methanol column: reflux 2
C301B_REFLUX = 2.0  # US 8,134,018 B2: K2 reflux 1 to 5, preferably 2 to 4; the low end
MPS_K = 474.5  # saturation of 1600 kPa(a) steam (thermo, IAPWS)
DT_MIN = 10.0  # K, every process-to-process match and steam on a reboiler
ABS_K = 313.15  # D-102: the absorber on the methanol recycle at the cooling-water temperature
ABS_STAGES = 8  # theoretical stages of D-102's absorber, checked below
VENT_CHILL_K = 268.15  # both vent chillers' gas outlet, on brine at 258.15 K
V301_VENT_COND_K = 313.15  # V-301's vent condenser on cooling water (D-007), before its chiller
TW_DT, TW_DP = 5.0, 250.0  # R-101's tempered-water loop: rise across the shell (K), pump head (kPa)
K101_EFF = 0.75  # isentropic efficiency of K-101
N2_NETWORK_KPA = 900.0  # asu-1 delivers gaseous nitrogen at 9 bar(a)
PUMP_EFF = 0.65  # pump and motor
DP = {  # pressure rises, kPa
    "S1": 1100.0,  # propylene from pressurised storage (about 1500 kPa(a)) to 2600
    "S2": 2500.0, "S3": 2500.0,
    "S4": 800.0,  # D-102 (1800) to the reactor (2600)
    "S5": 1400.0,  # the joined distillates (1220) to the reactor (2600), through D-102's absorber
    "S12": 200.0,
    "S14": 320.0,  # C-102's top to storage
    "S19": 420.0,  # V-301 (230) to C-301A (620)
    "B1": 650.0,  # C-301A's bottoms (620) to C-301B's feed
    "D1": 650.0,  # C-301A's distillate (600) to the joined distillates (1220)
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps, reactions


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


def scale(n: dict[str, float], f: float) -> dict[str, float]:
    return {c: v * f for c, v in n.items()}


def minus(a: dict[str, float], b: dict[str, float]) -> dict[str, float]:
    return {c: a.get(c, 0.0) - b.get(c, 0.0) for c in a if a.get(c, 0.0) - b.get(c, 0.0) > 1e-12}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_comp(c: str, t: float, vapour: bool) -> float:
    """kJ/kmol above the liquid at 298.15 K."""
    ch = chem(c)
    if c in GAS:
        return ch.HeatCapacityGas.T_dependent_property_integral(T0, t)
    if c == "C3" and vapour:
        return ch.EnthalpyVaporization(T0) + ch.HeatCapacityGas.T_dependent_property_integral(T0, t)
    h = ch.HeatCapacityLiquid.T_dependent_property_integral(T0, t)
    if vapour:
        h += ch.EnthalpyVaporization(t)
    return h


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream (its oxygen as a gas)."""
    return sum(v * h_comp(c, t, False) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float) -> float:
    """kW: a vapour stream."""
    return sum(v * h_comp(c, t, True) for c, v in n.items()) / 3600.0


def latent(n: dict[str, float], t: float) -> float:
    """kW: the heat of vaporization of a liquid stream at t."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items()) / 3600.0


def t_of(n: dict[str, float], h: float) -> float:
    """Temperature (K) of a liquid stream with the enthalpy h (kW)."""
    from scipy.optimize import brentq

    return brentq(lambda t: h_liq(n, t) - h, 250.0, 520.0)


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def psat(c: str, t: float) -> float:
    return chem(c).VaporPressure(t)


def k_value(c: str, n: dict[str, float], t: float, p_kpa: float) -> float:
    """K of the component c over the liquid n at t and p (modified Raoult)."""
    ids = [i for i in VOLATILE if n.get(i, 0) > 0 or i == c]
    total = sum(n.get(i, 0.0) for i in ids)
    xs = [max(n.get(i, 0.0), 1e-12) / total for i in ids]
    g = gammas(ids, xs, t)
    return g[ids.index(c)] * psat(c, t) / (p_kpa * 1000.0)


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) of a liquid: modified UNIFAC (Dortmund), ideal vapour (SRC-7)."""
    from scipy.optimize import brentq

    ids = [c for c in VOLATILE if n.get(c, 0) > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def f(t: float) -> float:
        g = gammas(ids, xs, t)
        return sum(x * gi * psat(c, t) for x, gi, c in zip(xs, g, ids)) / (p_kpa * 1000.0) - 1.0

    return brentq(f, 200.0, 520.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    """Dew point (K) of a vapour: the liquid in equilibrium iterated with its own activity
    coefficients (SRC-7)."""
    from scipy.optimize import brentq

    ids = [c for c in VOLATILE if n.get(c, 0) > 0]
    total = sum(n[c] for c in ids)
    ys = [n[c] / total for c in ids]
    p = p_kpa * 1000.0
    xs = list(ys)

    def f(t: float) -> float:
        nonlocal xs
        for _ in range(50):
            g = gammas(ids, xs, t)
            raw = [y * p / (gi * psat(c, t)) for y, gi, c in zip(ys, g, ids)]
            s = sum(raw)
            new = [r / s for r in raw]
            if max(abs(a - b) for a, b in zip(new, xs)) < 1e-9:
                break
            xs = new
        return s - 1.0

    return brentq(f, 200.0, 520.0)


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float]) -> float:
    h_in = sum(h_liq(n, t) for n, t in parts)
    return t_of(n_out, h_in)


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 2 MPa, volumes additive (ASSUMED)."""
    kg = vol = 0.0
    for c, v in n.items():
        if c in GAS:
            continue
        kg += v * comps[c]["molar_mass"]
        vol += v * 1000.0 * chem(c).VolumeLiquid(t, 2.0e6)  # m3/mol -> m3/kmol
    return kg / vol


def vent_chiller(n_gas: dict[str, float], p_kpa: float, t_in: float, t_out: float) -> tuple[float, float, float]:
    """Brine duty (kW) of a vent chiller: the gas from t_in to t_out with the methanol vapour it
    carries, saturated over (nearly pure) methanol at both temperatures (ASSUMED, an upper
    bound for a methanol-water condensate); returns the duty and the methanol in and out, kmol/h."""
    inert = sum(n_gas.values())
    y_in, y_out = psat("MEOH", t_in) / (p_kpa * 1000.0), psat("MEOH", t_out) / (p_kpa * 1000.0)
    m_in, m_out = inert * y_in / (1.0 - y_in), inert * y_out / (1.0 - y_out)
    q = (h_vap(n_gas, t_in) - h_vap(n_gas, t_out)
         + (m_in * h_comp("MEOH", t_in, True) - m_out * h_comp("MEOH", t_out, True)
            - (m_in - m_out) * h_comp("MEOH", t_out, False)) / 3600.0)
    return q, m_in, m_out


def absorber(n_gas: dict[str, float], solvent: dict[str, float], t: float, p_kpa: float, stages: int) -> float:
    """Propylene left in the gas (kmol/h) of an isothermal (intercooled) equilibrium-stage
    absorber: the gas n_gas fed at the bottom, the propylene-free solvent at the top; propylene's
    K from modified UNIFAC over the loaded solvent, the inerts insoluble, the solvent not
    volatile (a check of D-102's lumped split, not a flowsheet value)."""
    inert = sum(v for c, v in n_gas.items() if c != "C3")
    feed = n_gas["C3"]
    liq = [0.0] * stages  # propylene in the liquid leaving each stage, top first
    for _ in range(3000):
        vap = []
        for i in range(stages):
            k = k_value("C3", {**solvent, "C3": max(liq[i], 1e-9)}, t, p_kpa)
            x = liq[i] / (liq[i] + sum(solvent.values()))
            y = min(k * x, 0.999)
            vap.append(inert * y / (1.0 - y))
        vap.append(feed)
        new = []
        for i in range(stages):
            above = new[i - 1] if i else 0.0
            new.append(max(above + vap[i + 1] - vap[i], 0.0))
        if max(abs(a - b) for a, b in zip(new, liq)) < 1e-8:
            break
        liq = [0.5 * a + 0.5 * b for a, b in zip(liq, new)]
    return vap[0]


def main() -> None:
    from scipy.optimize import brentq

    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # bubble points of the column products of C-101 and C-102
    t11 = bubble(n["S11"], C101_BOT_KPA)
    t13 = bubble(n["S13"], C102_TOP_KPA)
    t15 = bubble(n["S15"], C102_BOT_KPA)
    # M101: the feeds and recycles mixed adiabatically; M301: the two bottoms
    t6 = mix_t([(n[s], temp[s]) for s in ("S1", "S2", "S3", "S4", "S5")], n["S6"])
    t16 = mix_t([(n["S11"], t11), (n["S15"], t15)], n["S16"])

    # ---- V-301: degassing drum, its vent condenser (Q17) and vent chiller E-306 (Q16) ------
    # The vent leaves the drum at t16 and is cooled on cooling water to V301_VENT_COND_K (Q17),
    # saturated with methanol there; E-306 chills it on brine to VENT_CHILL_K (Q16), the
    # condensate back to the drum. Q17 counts the inerts and that saturation methanol only: what
    # the vent condenser itself condenses depends on the drum's flash (DESIGN.md open inputs). The
    # methanol the vent takes up is evaporated from the drum's liquid, so S19 leaves colder than
    # S17: its temperature closes V301 (in S17, S26; out S18, S19, Q16, Q17)
    p18 = streams["S18"]["state"]["design"]["pressure"]["value"]
    q16, m18_in, m18_out = vent_chiller(n["S18"], p18, V301_VENT_COND_K, VENT_CHILL_K)
    q17 = (h_vap(n["S18"], t16) - h_vap(n["S18"], V301_VENT_COND_K)
           + m18_in * (h_comp("MEOH", t16, True) - h_comp("MEOH", V301_VENT_COND_K, True)) / 3600.0)
    t19 = t_of(n["S19"], h_liq(n["S17"], t16) + h_vap(n["S26"], temp["S26"]) - h_vap(n["S18"], VENT_CHILL_K) - q16 - q17)

    # ---- C-301A/C-301B, the two-pressure methanol column (D-011, US 8,134,018 B2) ----------
    # C-301A takes the degassed bottoms S19 and gives part of the methanol overhead (D1); its
    # bottoms B1 go to C-301B, which gives the rest (D2) and the effluent S21 (B). C-301B's
    # condenser is C-301A's reboiler (E-303): the share f of the distillate made in C-301A is
    # solved for equal duties. Both distillates have S20's composition (the overall split).
    feed, dist, eff = n["S19"], n["S20"], n["S21"]
    td_a, td_b = bubble(dist, C301A_TOP_KPA), bubble(dist, C301B_TOP_KPA)
    tb_b = bubble(eff, C301B_BOT_KPA)

    def column_a(f: float):
        d1 = scale(dist, f)
        b1 = minus(feed, d1)
        tb1 = bubble(b1, C301A_BOT_KPA)
        qc_a = (C301A_REFLUX + 1.0) * latent(d1, td_a)
        qr_a = qc_a + h_liq(d1, td_a) + h_liq(b1, tb1) - h_liq(feed, t19)
        return d1, b1, tb1, qc_a, qr_a

    def qc_b(f: float) -> float:
        return (C301B_REFLUX + 1.0) * latent(scale(dist, 1.0 - f), td_b)

    f_a = brentq(lambda f: qc_b(f) - column_a(f)[4], 0.2, 0.8, xtol=1e-6)
    d1, b1, tb1, qc_a, qr_a = column_a(f_a)
    d2 = scale(dist, 1.0 - f_a)
    q303 = qc_b(f_a)
    # E-304: C-301B's bottoms preheat B1 (pumped to C-301B) up to its bubble point at C-301B's
    # pressure, keeping DT_MIN at both ends
    t_b1_max = min(bubble(b1, C301B_BOT_KPA), tb_b - DT_MIN)
    q304 = min(h_liq(b1, t_b1_max) - h_liq(b1, tb1), h_liq(eff, tb_b) - h_liq(eff, tb1 + DT_MIN))
    t_b1_in = t_of(b1, h_liq(b1, tb1) + q304)
    t21 = t_of(eff, h_liq(eff, tb_b) - q304)
    q9 = q303 + h_liq(d2, td_b) + h_liq(eff, tb_b) - h_liq(b1, t_b1_in)  # C-301B's reboiler, MP steam
    # the distillates joined at C-301B's pressure (D1 pumped up), liquid below their bubble point
    t20 = mix_t([(d1, td_a), (d2, td_b)], dist)
    assert t20 < bubble(dist, C301B_BOT_KPA), "joined distillate would flash"

    # ---- C-102 (Q6 condenser; Q5 reboiler) and C-101 (Q3 partial condenser; Q2 reboiler) ----
    q6 = (C102_REFLUX + 1.0) * latent(n["S13"], t13)
    q5 = q6 + h_liq(n["S13"], t13) + h_liq(n["S15"], t15) - h_liq(n["S10"], temp["S10"]) - h_liq(n["S12"], temp["S12"])
    q7 = h_liq(n["S13"], t13) - h_liq(n["S14"], temp["S14"])
    n_top = {c: n["S8"].get(c, 0.0) + n["S10"].get(c, 0.0) for c in set(n["S8"]) | set(n["S10"])}
    t_top = dew(n_top, C101_TOP_KPA)
    q3 = h_vap(n_top, t_top) - h_vap(n["S8"], C101_COND_K) - h_liq(n["S10"], C101_COND_K)
    q2 = h_vap(n_top, t_top) + h_liq(n["S11"], t11) - h_liq(n["S7"], temp["S7"])
    # C-301A's top vapour reboils C-101 (E-103, Q2) and C-102 (E-104, Q5); the rest goes to
    # cooling water (Q10)
    assert qc_a > q2 + q5, "C-301A's top vapour cannot carry the reboilers of C-101 and C-102"
    q10 = qc_a - q2 - q5
    q11 = h_liq(dist, t20) - h_liq(n["S5"], temp["S5"])
    q12 = h_liq(eff, t21) - h_liq(n["S24"], temp["S24"])

    for sid, t in (("S6", t6), ("S11", t11), ("S13", t13), ("S15", t15), ("S16", t16), ("S17", t16),
                   ("S19", t19), ("S20", t20), ("S21", t21)):
        out[sid] = {"temperature": round(t, 2)}

    # ---- K-101 and D-102 ------------------------------------------------------------------
    n8 = n["S8"]
    tot8 = sum(n8.values())
    cp = sum(v * chem(c).HeatCapacityGas(temp["S8"]) for c, v in n8.items()) / tot8  # kJ/(kmol K)
    k = cp / (cp - 8.314462)
    ratio = streams["S9"]["state"]["design"]["pressure"]["value"] / streams["S8"]["state"]["design"]["pressure"]["value"]
    t9 = temp["S8"] * (1.0 + (ratio ** ((k - 1.0) / k) - 1.0) / K101_EFF)
    p1 = h_vap(n8, t9) - h_vap(n8, temp["S8"])
    out["S9"] = {"temperature": round(t9, 2)}
    # nitrogen booster for D-102's dilution nitrogen, from the site network (N2_NETWORK_KPA) to
    # S25's pressure, one ideal-gas stage at the same efficiency, counted in P1 (D-007)
    n25 = n["S25"]["N2"]
    k25 = 1.4
    r25 = streams["S25"]["state"]["design"]["pressure"]["value"] / N2_NETWORK_KPA
    p1 += n25 * chem("N2").HeatCapacityGas(temp["S25"]) * temp["S25"] * (r25 ** ((k25 - 1.0) / k25) - 1.0) / K101_EFF / 3600.0
    # D-102: S9 cooled and its propylene absorbed in the methanol recycle at ABS_K (no heat of
    # mixing: its condensation), the vent leaving the absorber at ABS_K with the dilution
    # nitrogen, saturated with methanol from the solvent; the vent chiller E-105 (Q15) takes it
    # on to VENT_CHILL_K and returns that methanol. The methanol's evaporation in the absorber
    # takes the heat Q15 removes on condensing it, so Q4 is D102's balance less Q15 (the step
    # closes on its streams: in S9, S25; out S4, S22, Q4, Q15)
    p22 = streams["S22"]["state"]["design"]["pressure"]["value"]
    q15, m22_in, m22_out = vent_chiller(n["S22"], p22, ABS_K, VENT_CHILL_K)
    q4_gas = h_vap(n8, t9) + h_vap(n["S25"], temp["S25"]) - h_liq(n["S4"], temp["S4"]) - h_vap(n["S22"], ABS_K)
    q4 = (h_vap(n8, t9) + h_vap(n["S25"], temp["S25"]) - h_liq(n["S4"], temp["S4"])
          - h_vap(n["S22"], VENT_CHILL_K) - q15)
    # M102: the two chilled vents mixed adiabatically as gases -> S23
    h_vents = h_vap(n["S22"], temp["S22"]) + h_vap(n["S18"], temp["S18"])
    t23 = brentq(lambda t: h_vap(n["S23"], t) - h_vents, 200.0, 450.0)
    out["S23"] = {"temperature": round(t23, 2)}

    # ---- pumps and R-101's coolant circulation --------------------------------------------
    def pump(nn: dict[str, float], kg_h: float, t: float, dp: float) -> float:
        return kg_h / 3600.0 / rho(nn, comps, t) * dp / PUMP_EFF

    def kg(nn: dict[str, float]) -> float:
        return sum(v * comps[c]["molar_mass"] for c, v in nn.items())

    p2 = (sum(pump(n[s], mass[s], temp[s], DP[s]) for s in ("S1", "S2", "S3", "S4", "S5", "S12", "S14"))
          + pump(feed, mass["S19"], t19, DP["S19"])
          + pump(b1, kg(b1), tb1, DP["B1"]) + pump(d1, kg(d1), td_a, DP["D1"])
          + pump(n["S13"], C102_REFLUX * mass["S13"], t13, 200.0)
          + pump(d1, C301A_REFLUX * kg(d1), td_a, 200.0) + pump(d2, C301B_REFLUX * kg(d2), td_b, 200.0))
    q1 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q1")
    # R-101's tempered water carries Q1 with a TW_DT rise across the shell (water at 318 K).
    # Core's Q1 holds the pump's own heat P3 (an energy stream into R101), so P3 and Q1 are a
    # fixed point: rerun after `cheme process propagate --fill` until both stay (two passes)
    tw = chem("H2O")
    tw_m3s = q1 / (tw.HeatCapacityLiquid(318.15) * TW_DT) * 1000.0 * tw.VolumeLiquid(318.15, 5.0e5)
    p3 = tw_m3s * TW_DP / PUMP_EFF

    for key, value in (("Q2", q2), ("Q3", q3), ("P1", p1), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7),
                       ("Q9", q9), ("Q10", q10), ("Q11", q11), ("Q12", q12), ("P2", p2), ("P3", p3),
                       ("Q15", q15), ("Q16", q16), ("Q17", q17)):
        out[key] = {"duty": round(float(value), 1)}

    for key, value in out.items():
        print(key, value)
    product = mass["S14"]
    mps = q9
    cooling = q3 + q4 + q6 + q7 + q10 + q11 + q12 + q17
    power = p1 + p2 + p3
    print(f"C-101 top vapour dew point {t_top:.2f} K at {C101_TOP_KPA} kPa(a); K-101 k {k:.3f}, ratio {ratio:.1f}")
    print(f"C-301A/B: {f_a:.4f} of the distillate in C-301A; D1 at {td_a:.2f} K, B1 at {tb1:.2f} K "
          f"({kg({'MEOH': b1['MEOH']}) / kg(b1):.3f} mass fraction methanol), D2 at {td_b:.2f} K, effluent at {tb_b:.2f} K")
    print(f"  E-303 (C-301B condenser = C-301A reboiler) {q303:.1f} kW, C-301A reboiler balance {qr_a:.1f} kW; "
          f"E-304 {q304:.1f} kW (B1 {tb1:.2f} -> {t_b1_in:.2f} K, effluent {tb_b:.2f} -> {t21:.2f} K)")
    print(f"  C-301A top vapour {qc_a:.1f} kW: {q2:.1f} kW to C-101's reboiler (E-103), {q5:.1f} kW to "
          f"C-102's reboiler (E-104), {q10:.1f} kW to cooling water")
    print(f"  approaches: E-303 {td_b - tb1:.1f} K, E-103 {td_a - t11:.1f} K, E-104 {td_a - t15:.1f} K, "
          f"MP steam on C-301B {MPS_K - tb_b:.1f} K")
    for approach in (td_b - tb1, td_a - t11, td_a - t15, MPS_K - tb_b):
        assert approach >= DT_MIN, approach
    # D-102: the propylene's dew point with the dilution nitrogen, and the absorber's recovery
    gas = {c: n["S9"].get(c, 0.0) + n["S25"].get(c, 0.0) for c in ("C3", "O2", "N2")}
    p_c3 = p22 * 1000.0 * gas["C3"] / sum(gas.values())
    t_dew_c3 = brentq(lambda t: psat("C3", t) - p_c3, 200.0, 360.0)
    solvent = {c: v for c, v in n["S5"].items() if c in ("MEOH", "H2O")}
    left_c3 = absorber(gas, solvent, ABS_K, p22, ABS_STAGES)
    print(f"D-102: propylene dew point of the diluted gas at {p22:.0f} kPa(a) {t_dew_c3:.1f} K (below cooling water); "
          f"absorber on S5's methanol at {ABS_K} K with {ABS_STAGES} stages leaves {left_c3:.2f} kmol/h "
          f"({left_c3 / gas['C3'] * 100:.2f} % of the propylene; the split allows 0.5 %)")
    assert left_c3 <= 0.005 * gas["C3"]
    print(f"vent chillers: D-102 {q15:.1f} kW (methanol {m22_in:.2f} -> {m22_out:.3f} kmol/h), "
          f"V-301 {q16:.1f} kW (methanol {m18_in:.2f} -> {m18_out:.3f} kmol/h), to brine at 258 K; "
          f"methanol to the flare {(m22_out + m18_out) * comps['MEOH']['molar_mass']:.1f} kg/h")
    print(f"D-102: gas to {ABS_K} K {q4_gas:.1f} kW, less the methanol evaporated into the vent: Q4 {q4:.1f} kW; "
          f"V-301: vent condenser {q17:.1f} kW, S19 {t16:.2f} -> {t19:.2f} K")
    # the step balances of D102 and V301 on the flowsheet's streams and these duties
    d102 = (h_vap(n["S9"], t9) + h_vap(n["S25"], temp["S25"]) - h_liq(n["S4"], temp["S4"])
            - h_vap(n["S22"], VENT_CHILL_K) - q4 - q15)
    v301 = (h_liq(n["S17"], t16) + h_vap(n["S26"], temp["S26"]) - h_liq(n["S19"], t19)
            - h_vap(n["S18"], VENT_CHILL_K) - q16 - q17)
    print(f"step balances: D102 {d102:.2f} kW, V301 {v301:.2f} kW")
    assert abs(d102) < 0.5 and abs(v301) < 0.5
    print(f"R-101 coolant circulation: {tw_m3s:.3f} m3/s at {TW_DT} K rise, {TW_DP} kPa head -> {p3:.1f} kW")
    print(f"per kg of product: MP steam to C-301B {mps / product:.4f} kWh, cooling water without the reactors {cooling / product:.4f} kWh, "
          f"brine {(q15 + q16) / product:.5f} kWh, power {power / product:.5f} kWh "
          f"(K-101 and booster {p1 / product:.5f}, pumps {p2 / product:.5f}, R-101 coolant {p3 / product:.5f})")

    # cross-check, not a flowsheet value: R101's duty with thermo's temperature-dependent heat
    # capacities instead of materials.yaml's constants at 320 K (core's Q1)
    rx = {r["id"]: r for r in reactions["reactions"]}
    h2o2_in = n["S6"]["H2O2"]
    released = sum(r["conversion"]["value"] * h2o2_in / -r["stoichiometry"]["H2O2"] * -r["heat_of_reaction"]["value"]
                   for r in rx.values()) / 3600.0
    q1_script = released - (h_liq(n["S7"], temp["S7"]) - h_liq(n["S6"], t6)) + p3
    print(f"R101 cross-check: heat released {released:.1f} kW, removed {q1_script:.1f} kW here "
          f"(with the coolant pump's {p3:.1f} kW), {q1:.1f} kW core (Q1)")

    # cross-check, not a flowsheet value: the plant's energy closure with this script's duties,
    # core's Q1 and Q8 and the heats of reaction (feeds and products on the same enthalpy basis).
    # P3 enters as power and leaves in Q1; the vent chillers' and V-301's vent condenser's duties
    # as written (D102 and V301 close on their streams, above)
    q8 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q8")
    decomposed = n["S16"].get("H2O2", 0.0) / 2.0 * -rx["DEC"]["heat_of_reaction"]["value"] / 3600.0
    h_feeds = (sum(h_liq(n[s], temp[s]) for s in ("S1", "S2", "S3", "S12"))
               + sum(h_vap(n[s], temp[s]) for s in ("S25", "S26")))
    h_products = h_liq(n["S14"], temp["S14"]) + h_liq(n["S24"], temp["S24"]) + h_vap(n["S23"], t23)
    e_in = mps + p1 + p2 + p3 + released + decomposed + h_feeds
    e_out = q1 + q3 + q4 + q6 + q7 + q8 + q10 + q11 + q12 + q15 + q16 + q17 + h_products
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.2f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
