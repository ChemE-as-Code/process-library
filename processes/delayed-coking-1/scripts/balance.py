"""Energy balance, heater fuel and decoking water of delayed-coking-1 (DESIGN.md D-006 to D-008).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance (the lumped coking step R101, the
component splits, the air specification). Core has no coke drum model and no enthalpies for the
heavy surrogates as liquids (L-2, L-4), so this script gives, from the propagated streams of
process/flowsheet.yaml, all as year averages of the drum cycle (D-006):

- the heater duty (Q2): the residue and the velocity steam brought from the preheat (S3, S4) to the
  drum outlet temperature, the measured enthalpies of reaction and of vaporisation of residue
  pyrolysis (SRC-9), the heat the drum steel takes up and gives to the quench each cycle (Q14) and
  the drums' heat loss (Q3); all of it is put in by the heater, since the drums are not heated. The heater fuel (S28) follows from it, the flue gas temperature and the
  casing loss (Q4);
- the quench water evaporated by the hot coke and the drum steel until they reach the saturation
  temperature at the pressure of the quench steam S12, the water left in the drained coke and so the
  make-up water (S10) and the split of X102;
- the temperatures after the charge pump (S2) and the gas oil rundown pumps (S32, S33) and of the drum
  vapours with the steam-out steam (S8);
- every other duty and power (Q1, Q5 to Q13, Q15, P1 to P6).

Thermodynamics (D-007): the residue as a liquid by the Dadgostar-Shaw heat capacity correlation
(chemicals 1.5.2, from the elemental composition); the products as ideal gases (thermo 0.6.1) less
the heat of vaporisation where liquid (thermo's correlation inside its range, else Riedel at the
normal boiling point carried by Watson); two-phase streams by an ideal (Raoult) flash; water and
steam by IAPWS-97. A screening method for surrogates of petroleum cuts, not a design.

When BALANCE_OUTPUT names a file, the values the flowsheet cites are written there as JSON
(balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
import re
from pathlib import Path

import yaml
from chemicals.heat_capacity import Dadgostar_Shaw_integral
from chemicals.iapws import iapws95_Tsat
from chemicals.phase_change import Riedel, Watson
from scipy.optimize import brentq
from thermo import ChemicalConstantsPackage, EnthalpyVaporization, HeatCapacityGas, VaporPressure
from thermo.phases import IAPWS97

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
STREAMS = {s["id"]: s for s in FS["streams"]}
MW = {c: COMP[c]["molar_mass"] for c in COMP}
R = 8.314462618

# ------------------------------------------------------------------ assumptions
DH_REACTION = 441.0      # kJ/kg of residue, SRC-9: mean of 489 and 393 J/g (D-007)
DH_VAPORISATION = 144.5  # kJ/kg of residue, SRC-9: mean of 161 and 128 J/g, the same two residues
DRUM_LOSS = 0.02         # drum and transfer line heat loss, share of the heater duty, ASSUMED
CASING_LOSS = 0.02       # heater casing loss, share of the fuel's LHV, ASSUMED (as refinery-distillation-1)
CYCLE_H = 18.0           # h to fill one drum (SRC-3 slide 24), two drums (D-006)
STEEL = 0.15             # heat of the drum steel cooled with the coke, share of the coke's, ASSUMED
MOISTURE = 0.10          # wt% water in the drained coke, midpoint of 6 to 14 % (SRC-3 slide 30)
CUT_FLOW, CUT_P, CUT_H = 250.0, 27.6e3, 2.5   # m3/h ASSUMED, kPa (4000 psig, SRC-3), h per cycle (SRC-3)
ETA_PUMP, ETA_COMP, ETA_MOTOR = 0.70, 0.80, 0.95   # ASSUMED
FAN = 0.01               # air cooler fan power per kW of duty, ASSUMED (as fcc-1)
OTHER_PUMPS_KWH_T = 1.5  # pumparound, reflux, product and water pumps, kWh/t of feed, ASSUMED (as fcc-1);
                         # it includes P-201 and P-202, which are taken out of it (P5, P6)
RHO_GO = 750.0           # kg/m3 of both gas oils at their draw temperatures (934 at 15 degC, SRC-4), ASSUMED
RHO_FEED = 930.0         # kg/m3 of the residue at 180 degC (1033 at 15 degC, SRC-6), ASSUMED
REFLUX = 1.0             # gas plant: C3/C4 vaporised (1 + R) times in one column, R ASSUMED (D-007)
BFW_T, STEAM_T, STEAM_P = 378.15, 523.15, 1.0e6    # exported MP steam, ASSUMED

# ------------------------------------------------------------------ pure-component data
SOLID = {c for c in COMP if "ideal_gas" in COMP[c]}
_ids = [c for c in COMP if c not in SOLID]
_c, _ = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in _ids])
HF, TC, PC = dict(zip(_ids, _c.Hfgs)), dict(zip(_ids, _c.Tcs)), dict(zip(_ids, _c.Pcs))
CPG = {c: HeatCapacityGas(CASRN=COMP[c]["cas"]) for c in _ids}
HVAP = {c: EnthalpyVaporization(CASRN=COMP[c]["cas"]) for c in _ids}
PSAT = {c: VaporPressure(CASRN=COMP[c]["cas"]) for c in _ids}
LHV_CH4 = -(HF["CO2"] + 2 * HF["H2O"] - HF["CH4"]) / MW["CH4"]      # kJ/kg


def h_water(t: float, p_kpa: float) -> float:
    """kJ/kg, IAPWS-97 at t and p (its reference, liquid at the triple point, throughout)."""
    return IAPWS97(T=t, P=p_kpa * 1e3, zs=[1.0]).H() / 1000.0


def t_sat(p_kpa: float) -> float:
    """K, saturation temperature of water (IAPWS-95; within a few mK of IAPWS-97 here)."""
    return iapws95_Tsat(p_kpa * 1e3)


def h_ig(c: str, t: float) -> float:
    """kJ/kmol above 298.15 K, ideal gas; solids by their heat capacity in materials.yaml."""
    if c in SOLID:
        a = COMP[c]["ideal_gas"]["cp_R"]
        return R * sum(a[k] / (k + 1) * (t ** (k + 1) - 298.15 ** (k + 1)) for k in range(len(a)))
    return CPG[c].T_dependent_property_integral(298.15, t)


def hvap(c: str, t: float) -> float:
    if t >= TC[c]:
        return 0.0
    v = HVAP[c].T_dependent_property(t)
    if not v:
        tb = COMP[c]["normal_boiling_point"]
        v = Watson(t, Riedel(tb, TC[c], PC[c]), tb, TC[c])
    return v


def atoms(c: str) -> dict[str, int]:
    return {e: int(k or 1) for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", COMP[c]["formula"])}


def design(sid: str) -> dict:
    return STREAMS[sid]["state"]["design"]


def T(sid: str) -> float:
    return design(sid)["temperature"]["value"]


def P(sid: str) -> float:
    return design(sid)["pressure"]["value"]


def kmolh(sid: str) -> dict[str, float]:
    flow, comp = design(sid)["flow"]["value"], design(sid)["composition"]
    vals = {c: x for c, x in comp["values"].items() if x > 0}
    if comp["basis"] == "mass_fraction":
        return {c: flow * x / MW[c] for c, x in vals.items()}
    mw = sum(x * MW[c] for c, x in vals.items())
    return {c: flow / mw * x for c, x in vals.items()}


def mass(n: dict[str, float]) -> float:
    return sum(v * MW[c] for c, v in n.items())


def residue_h(t1: float, t2: float) -> float:
    """kJ/kg to heat the liquid residue from t1 to t2 (Dadgostar-Shaw, atoms per g)."""
    n = kmolh("S1")
    alpha = sum(v * sum(atoms(c).values()) for c, v in n.items()) / mass(n)
    return (Dadgostar_Shaw_integral(t2, alpha) - Dadgostar_Shaw_integral(t1, alpha)) / 1000.0


def raoult(n: dict[str, float], t: float, p_kpa: float) -> tuple[dict[str, float], dict[str, float]]:
    """Ideal flash of the hydrocarbons: vapour and liquid, kmol/h."""
    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}
    k = {c: 1e4 if t >= TC[c] else PSAT[c].T_dependent_property(t) / (p_kpa * 1e3) for c in z}
    if sum(z[c] * k[c] for c in z) <= 1.0:
        return {}, dict(n)
    if sum(z[c] / k[c] for c in z) <= 1.0:
        return dict(n), {}
    v = brentq(lambda f: sum(z[c] * (k[c] - 1) / (1 + f * (k[c] - 1)) for c in z), 1e-12, 1 - 1e-12)
    vap = {c: tot * v * z[c] * k[c] / (1 + v * (k[c] - 1)) for c in z}
    return vap, {c: n[c] - vap[c] for c in n}


def H(n: dict[str, float], t: float, p: float, phase: str = "vapor") -> float:
    """kW of a stream (no formation enthalpies): vapour, liquid or two-phase (ideal flash)."""
    if phase == "two-phase":
        vap, liq = raoult(n, t, p)
        return H(vap, t, p) + H(liq, t, p, "liquid")
    h = 0.0
    for c, v in n.items():
        if c == "H2O":
            tt = t
            if phase == "liquid":
                h += v * MW[c] * h_water(tt, max(p, 200.0))
            else:                                   # steam at its low partial pressure
                h += v * MW[c] * h_water(tt, 1.0)
        else:
            h += v * (h_ig(c, t) - (hvap(c, t) if phase == "liquid" and c not in SOLID else 0.0))
    return h / 3600.0


def dew_point(n: dict[str, float], p_kpa: float) -> float:
    tot = sum(n.values())
    return brentq(lambda t: sum(v / tot / (1e4 if t >= TC[c] else PSAT[c].T_dependent_property(t) / (p_kpa * 1e3))
                                for c, v in n.items()) - 1.0, 290.0, 600.0)


def compress(n: dict[str, float], t1: float, p1: float, p2: float) -> float:
    """Shaft power, kW, of one ideal-gas stage."""
    tot = sum(n.values())
    ts = brentq(lambda t: sum(v / tot * CPG[c].T_dependent_property_integral_over_T(t1, t) for c, v in n.items())
                - R * math.log(p2 / p1), t1, t1 + 500)
    return sum(v * (h_ig(c, ts) - h_ig(c, t1)) for c, v in n.items()) / 3600.0 / ETA_COMP


def main() -> None:
    out: dict[str, dict] = {}
    n = {sid: kmolh(sid) for sid in STREAMS if STREAMS[sid].get("kind") != "energy"}
    m = {sid: mass(v) for sid, v in n.items()}
    feed = m["S1"]
    feed_t = feed / 1000.0

    # ------------------------------------------------ charge pump P-101
    w1 = feed / RHO_FEED * (P("S2") - P("S1")) / 3600.0 / ETA_PUMP
    t2 = brentq(lambda t: feed * residue_h(T("S1"), t) / 3600.0 - w1, T("S1"), T("S1") + 30)
    out["S2"], out["P1"] = {"temperature": round(t2, 2)}, {"duty": round(w1 / ETA_MOTOR, 1)}
    q1 = feed * residue_h(t2, T("S3")) / 3600.0                       # E-101
    out["Q1"] = {"duty": round(q1, 1)}

    # ------------------------------------------------ heater and drums (D-007)
    t_drum = T("S6")
    q_feed = feed * residue_h(T("S3"), t_drum) / 3600.0
    q_rx, q_vap = feed * DH_REACTION / 3600.0, feed * DH_VAPORISATION / 3600.0
    q_steam = m["S4"] * (h_water(t_drum, P("S6")) - h_water(T("S4"), P("S4"))) / 3600.0
    t_evap = t_sat(P("S12"))      # below it the quench evaporates no more water at the drum's pressure (D-006)
    if T("S12") < t_evap:
        raise SystemExit(f"S12 is steam at {T('S12')} K, below saturation at {P('S12')} kPa(a), {t_evap:.2f} K")
    h_coke = lambda t: sum(v * h_ig(c, t) for c, v in n["S9"].items()) / 3600.0
    q14 = STEEL * (h_coke(T("S9")) - h_coke(t_evap))     # stored in the drum steel, given to the quench
    q2 = (q_feed + q_rx + q_vap + q_steam + q14) / (1 - DRUM_LOSS)
    q3 = DRUM_LOSS * q2
    out["Q2"], out["Q3"], out["Q14"] = ({"duty": round(q2, 1)}, {"duty": round(q3, 1)}, {"duty": round(q14, 1)})
    # what the coil does beyond heating the liquid residue and steam to the heater outlet
    sensible = (feed * residue_h(T("S3"), T("S5"))
                + m["S4"] * (h_water(T("S5"), P("S5")) - h_water(T("S4"), P("S4")))) / 3600.0
    coil = q2 - sensible

    # ------------------------------------------------ heater fuel, per kg of methane with the spec's air
    air = {c: v / n["S28"]["CH4"] for c, v in n["S29"].items()}      # kmol per kmol of CH4
    flue = {"CO2": 1.0, "H2O": 2.0, "O2": air["O2"] - 2.0, "N2": air["N2"], "AR": air["AR"]}
    t_st = T("S30")
    h_flue = sum(v * CPG[c].T_dependent_property_integral(298.15, t_st) for c, v in flue.items()) / MW["CH4"]
    useful = LHV_CH4 * (1 - CASING_LOSS) - h_flue                    # kJ per kg of fuel
    fuel = q2 * 3600.0 / useful
    q4 = CASING_LOSS * fuel * LHV_CH4 / 3600.0
    out["S28"], out["Q4"] = {"flow": round(fuel, 2)}, {"duty": round(q4, 1)}

    # ------------------------------------------------ steam-out: vapours and steam mixed, coke stays hot
    vap_hc = {c: v for c, v in n["S8"].items() if c != "H2O"}
    m_steam = {"H2O": n["S4"]["H2O"]}
    h_in = H(vap_hc, t_drum, P("S6")) + H(m_steam, t_drum, P("S6")) + m["S7"] * h_water(T("S7"), P("S7")) / 3600.0
    t8 = brentq(lambda t: H(n["S8"], t, P("S8")) - h_in, 550.0, t_drum + 1)
    out["S8"] = {"temperature": round(t8, 2)}

    # ------------------------------------------------ quench and decoking (D-006), year averages
    coke = m["S9"]
    q_hot = h_coke(T("S9")) - h_coke(t_evap) + q14
    evaporated = q_hot * 3600.0 / (h_water(T("S12"), P("S12")) - h_water(T("S10"), P("S10")))
    retained = coke * MOISTURE / (1 - MOISTURE)
    makeup = evaporated + retained
    out["S10"] = {"flow": round(makeup, 1)}
    share = evaporated / makeup
    # the rest of the coke's and the steel's heat and the jet pump's work go to the cutting water and its pit
    w3 = CUT_FLOW * CUT_P / 3600.0 / ETA_PUMP * CUT_H / CYCLE_H
    out["P3"] = {"duty": round(w3 / ETA_MOTOR, 1)}
    q5 = h_coke(T("S9")) + q14 + w3 - h_coke(T("S11")) - (
        n["S12"]["H2O"] * MW["H2O"] * (h_water(T("S12"), P("S12")) - h_water(T("S10"), P("S10")))
        + n["S13"]["H2O"] * MW["H2O"] * (h_water(T("S13"), 101.325) - h_water(T("S10"), P("S10")))) / 3600.0
    out["Q5"] = {"duty": round(q5, 1)}
    q6 = m["S12"] * (h_water(T("S12"), P("S12")) - h_water(T("S14"), P("S14"))) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # ------------------------------------------------ gas plant reboiler by rule, main fractionator
    c34 = {c: n["S26"].get(c, 0.0) for c in ("C3H6", "C3H8", "C4H8", "IC4", "NC4")}
    q7 = (1 + REFLUX) * sum(v * hvap(c, 333.15) for c, v in c34.items()) / 3600.0
    out["Q7"] = {"duty": round(q7, 1)}
    hc = {c: v for c, v in n["S8"].items() if c in n["S24"]}
    lc = {c: v for c, v in n["S8"].items() if c in n["S22"]}
    rest = {c: v for c, v in n["S8"].items() if c not in hc and c not in lc}
    # vapours cooled to the LCGO draw with both gas oils condensed: the HCGO and LCGO pumparounds
    q_pa = (H(n["S8"], t8, P("S8")) - H(rest, T("S22"), P("S22")) - H(lc, T("S22"), P("S22"), "liquid")
            - H(hc, T("S24"), P("S24"), "liquid"))
    q8 = q_pa - q1 - q7
    if q8 < 0:
        raise SystemExit(f"gas oil pumparounds short of heat: {q8:.0f} kW")
    out["Q8"] = {"duty": round(q8, 1)}
    q9 = (H(n["S8"], t8, P("S8")) + m["S15"] * h_water(T("S15"), P("S15")) / 3600.0
          - H(n["S16"], T("S16"), P("S16")) - H(n["S22"], T("S22"), P("S22"), "liquid")
          - H(n["S24"], T("S24"), P("S24"), "liquid") - q1 - q7 - q8)
    if q9 < 0:
        raise SystemExit(f"fractionator short of heat: {q9:.0f} kW")
    out["Q9"] = {"duty": round(q9, 1)}
    h17 = (H(n["S18"], T("S18"), P("S18")) + H(n["S20"], T("S20"), P("S20"), "liquid")
           + H(n["S21"], T("S21"), P("S21"), "liquid"))
    q10 = H(n["S16"], T("S16"), P("S16")) - h17
    out["Q10"] = {"duty": round(q10, 1)}

    # ------------------------------------------------ gas oil rundown: pumps P-201, P-202, then the coolers
    def rundown(draw: str, pumped: str, cooled: str) -> tuple[float, float, float]:
        """Shaft power, kW, discharge temperature, K, and cooler duty, kW, which takes the shaft work too."""
        w = m[draw] / RHO_GO * (P(pumped) - P(draw)) / 3600.0 / ETA_PUMP
        h = H(n[draw], T(draw), P(draw), "liquid") + w
        t = brentq(lambda x: H(n[draw], x, P(pumped), "liquid") - h, T(draw) - 1, T(draw) + 30)
        return w, t, h - H(n[cooled], T(cooled), P(cooled), "liquid")

    w5, t32, q11 = rundown("S22", "S32", "S23")
    w6, t33, q12 = rundown("S24", "S33", "S25")
    out["S32"], out["S33"] = {"temperature": round(t32, 2)}, {"temperature": round(t33, 2)}
    out["P5"], out["P6"] = {"duty": round(w5 / ETA_MOTOR, 1)}, {"duty": round(w6 / ETA_MOTOR, 1)}
    out["Q11"], out["Q12"] = {"duty": round(q11, 1)}, {"duty": round(q12, 1)}

    # ------------------------------------------------ wet gas compressor, gas plant
    pm = (P("S18") * P("S19")) ** 0.5
    w2 = compress(n["S18"], T("S18"), P("S18"), pm) + compress(n["S18"], T("S19"), pm, P("S19"))
    h19 = H(n["S19"], T("S19"), P("S19"), "two-phase")
    q13 = H(n["S18"], T("S18"), P("S18")) + w2 - h19
    q15 = (h19 + H(n["S20"], T("S20"), P("S20"), "liquid") + q7 - H(n["S26"], T("S26"), P("S26"))
           - H(n["S27"], T("S27"), P("S27"), "liquid"))
    out["P2"], out["Q13"], out["Q15"] = {"duty": round(w2 / ETA_MOTOR, 1)}, {"duty": round(q13, 1)}, {"duty": round(q15, 1)}

    # ------------------------------------------------ fans and other pumps
    out["P4"] = {"duty": round((q6 + q9 + q10) * FAN + OTHER_PUMPS_KWH_T * feed_t - (w5 + w6) / ETA_MOTOR, 1)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ------------------------------------------------ checks (printed only)
    for k, v in out.items():
        print(f"{k}: {v}")
    per_t = lambda kw: kw / feed_t
    print(f"\nHeater: {per_t(q2) * 3.6:.0f} MJ/t absorbed (residue to {t_drum:.0f} K {per_t(q_feed) * 3.6:.0f}, reaction "
          f"{DH_REACTION:.0f}, vaporisation {DH_VAPORISATION:.0f}, steam {per_t(q_steam) * 3.6:.0f}, drum loss {per_t(q3) * 3.6:.0f}); "
          f"efficiency {useful / LHV_CH4:.3f}; fuel {fuel * LHV_CH4 / feed / 1000 * 1000:.0f} MJ/t, {fuel / feed_t:.2f} kg/t; "
          f"CO2 {fuel / MW['CH4'] * MW['CO2'] / feed_t:.1f} kg/t")
    print(f"Of the reaction and vaporisation heat, {coil / (q_rx + q_vap):.2f} is taken up in the coil if the heater "
          f"outlet is at {T('S5'):.0f} K, the rest by cooling to {t_drum:.0f} K in the drums")
    print(f"Coke drum: {coke * CYCLE_H / 1000:.0f} t of coke per drum and {CYCLE_H:.0f} h fill, {8000 / CYCLE_H:.0f} drums a year; "
          f"quench down to {t_evap:.2f} K (saturation at {P('S12'):.0f} kPa(a)), "
          f"water evaporated {evaporated / feed_t:.1f} kg/t, kept in the coke {retained / feed_t:.1f} kg/t; "
          f"X102 steam share {share:.4f}; quench steam in the 5 h quench {evaporated * CYCLE_H / 5 / 1000:.0f} t/h")
    hc18 = {c: n["S18"].get(c, 0) + n["S20"].get(c, 0) for c in set(n["S18"]) | set(n["S20"])}
    vap, _ = raoult(hc18, T("S17"), P("S17"))
    print("Receiver ideal flash, vapour share:", ", ".join(f"{c} {vap.get(c, 0) / hc18[c]:.3f}" for c in COMP if c in hc18))
    hc16 = {c: v for c, v in n["S16"].items() if c != "H2O"}
    y_hc = sum(hc16.values()) / sum(n["S16"].values())
    print(f"Fractionator top: hydrocarbon dew point {dew_point(hc16, P('S16') * y_hc):.1f} K, water partial pressure "
          f"{P('S16') * (1 - y_hc):.0f} kPa (saturation {IAPWS97(T=T('S16'), P=1e5, zs=[1.0]) and PSAT['H2O'].T_dependent_property(T('S16')) / 1000:.0f} kPa)")
    steam = q8 * 3600.0 / (h_water(STEAM_T, STEAM_P / 1e3) - h_water(BFW_T, STEAM_P / 1e3))
    drives = ("P1", "P2", "P3", "P4", "P5", "P6")
    elec = sum(out[k]["duty"] for k in drives)
    cw = q11 + q12 + q13 + q15
    print(f"Per t of feed: electricity {per_t(elec):.1f} kWh ({', '.join(f'{k} {per_t(out[k]['duty']):.2f}' for k in drives)}); "
          f"steam used {(m['S4'] + m['S7'] + m['S15']) / feed_t:.1f} kg; steam raised {steam / feed_t:.0f} kg, {per_t(q8):.1f} kWh; "
          f"cooling water {per_t(cw):.1f} kWh ({cw * 3600 / (4.18 * 17) / 1000 / feed_t:.1f} m3 at 17 K); "
          f"sour water and condensate {(m['S21'] + m['S14']) / feed_t:.0f} kg; make-up water {makeup / feed_t:.0f} kg")
    hf = dict(HF, SCK=0.0, NCK=0.0, COKE=COMP["COKE"]["ideal_gas"]["dHf_298"], SO2=-296800.0)
    for sid, name in (("S26", "gas"), ("S27", "naphtha"), ("S23", "LCGO"), ("S25", "HCGO"), ("S11", "coke")):
        q = 0.0
        for c, v in n[sid].items():
            if c != "H2O":
                a = atoms(c)
                q += v * (hf[c] - a.get("C", 0) * hf["CO2"] - a.get("H", 0) / 2 * hf["H2O"] - a.get("S", 0) * hf["SO2"])
        print(f"LHV {name}: {q / m[sid]:.0f} kJ/kg")
    # process energy closure: heat and shaft work in = enthalpy rise + reaction and vaporisation + heat out
    q_in = q2 + q7 + q1 + w1 + w2 + w5 + w6
    rise = feed * residue_h(T("S1"), t_drum) / 3600.0 + q_rx + q_vap + q_steam - (H(n["S6"], t_drum, P("S6")))
    prods = (H(n["S26"], T("S26"), P("S26")) + H(n["S27"], T("S27"), P("S27"), "liquid")
             + H(n["S23"], T("S23"), P("S23"), "liquid") + H(n["S25"], T("S25"), P("S25"), "liquid")
             + H(n["S21"], T("S21"), P("S21"), "liquid"))
    steam_h = (m["S7"] * h_water(T("S7"), P("S7")) + m["S15"] * h_water(T("S15"), P("S15"))) / 3600.0
    heat_out = q3 + q14 + q1 + q7 + q8 + q9 + q10 + q11 + q12 + q13 + q15
    diff = q_in + steam_h - rise - prods - h_coke(T("S9")) - heat_out
    print(f"Energy closure, feed to products without the decoking: {diff:.1f} kW of {q_in:.0f} kW")


if __name__ == "__main__":
    main()
