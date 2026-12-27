"""What core cannot calculate in the isopropanol plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
C3 cut and the make-up water and cyclohexane (design specifications), the reactor train R101
(conversion step), the component separators V101, C101, C301 and DEC, the entrainer purge X301
(DESIGN.md D-012) and the three recycles (tears S14, S15, S16). R101's heat balance is core's conversion-step duty (ADR 0059), which
vanishes at the assumed inlet S6 (the reactor is adiabatic, D-005). This script reads the
propagated streams and gives what core has no model for:

- the temperatures of the columns' products (S12, S16, S23: bubble points at the column
  pressures), of the mixers (S17, S21, S11) and of the two sides of the feed/effluent
  exchanger E-101 (S18, S10) and the trim heater E-102 (S19);
- the condenser and reboiler duties of the crude column C-101 (Q3, Q2) and of the azeotropic
  column C-301 (Q5, Q4), the trim heater (Q1), the product cooler (Q6) and the pumps (P1 to P3).

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-8, L-2). Enthalpy basis:
liquids from 298.15 K, each component's liquid heat capacity integrated over the stream's own
temperature range (thermo's HeatCapacityLiquid; propylene and propane at the constant of
process/materials.yaml, being above their critical temperature at the reactor's), vapours
through the pure-component heats of vaporization at the condenser's temperature; heats of
mixing left out. C-101's reflux is 1.3 times its minimum, found from the pinch of the
isopropanol/water binary at the feed's flash (the cyclohexane and ether traces left out). C-301
has no reflux beyond the organic phase returned from the decanter (ASSUMED, DESIGN.md D-007).
Both columns are taken at or near their minimum energy (C-101 near its minimum reflux, C-301 with
its top fixed at Chumjam's calculated top product and no reflux beyond the organic phase), so the
reboiler duties are lower bounds (DESIGN.md D-012).
The script also prints R101's heat balance on its own heat capacities, as a cross-check of core.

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
CAS = {"C3H6": "115-07-1", "C3H8": "74-98-6", "H2O": "7732-18-5", "IPA": "67-63-0",
       "DIPE": "108-20-3", "CYH": "110-82-7"}
C3 = ("C3H6", "C3H8")  # constant liquid heat capacity (materials.yaml), supercritical at the reactor

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
C101_TOP_KPA = 150.0  # C-101's top, on cooling water (D-006)
C101_BOT_KPA = 170.0
C101_FEED_KPA = 190.0
C101_RMIN_FACTOR = 1.3  # reflux over the minimum, ASSUMED (D-006)
C301_TOP_KPA = 150.0  # C-301 near atmospheric pressure, on LP steam (D-007)
C301_BOT_KPA = 170.0
E101_APPROACH = 20.0  # K, hot inlet to cold outlet, ASSUMED (D-008)
PUMP_EFF = 0.65  # pump and motor
# liquid densities, kg/m3, for the pumps (ASSUMED, thermo 0.6.1 VolumeLiquid near the pumped
# temperatures, rounded): water at 383 K, isopropanol and cyclohexane at 313 K, the C3 cut at 298 K
RHO = {"C3": 520.0, "H2O": 950.0, "IPA": 760.0, "CYH": 760.0, "DIPE": 710.0}
DP = {  # pressure rises, kPa
    "c3": 8700.0,  # the C3 cut from storage (1500 kPa(a)) to the reactors (10200 kPa(a))
    "water": 10130.0,  # the water from C-101's bottoms (170 kPa(a)) to 10300 kPa(a)
    "c101_reflux": 100.0,
    "aq": 100.0,  # the aqueous phase (150 -> 200 kPa(a))
    "feed301": 100.0,  # C-101's distillate to C-301
    "c301_org": 100.0,
    "prod": 130.0,  # C-301's bottoms (170 kPa(a)) to storage (300 kPa(a))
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


_CHEM: dict = {}
_CP3: dict[str, float] = {}


def chem(c: str):
    """thermo's Chemical for a component id (cached)."""
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_liq(n: dict[str, float], t: float) -> float:
    """Liquid enthalpy above 298.15 K, kW: thermo's liquid heat capacity integrated from T0 to t
    (propylene and propane at their constant heat capacity)."""
    total = 0.0
    for c, v in n.items():
        if c in C3:
            total += v * _CP3[c] * (t - T0)
        else:
            total += v * chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t)
    return total / 3600.0


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def bubble(n: dict[str, float], p_kpa: float) -> tuple[float, dict[str, float]]:
    """Bubble point (K) and vapour mole fractions of a liquid: modified UNIFAC (Dortmund) and
    thermo's vapour pressures, ideal vapour (an estimate, DESIGN.md SRC-8)."""
    from scipy.optimize import brentq

    ids = [c for c, v in n.items() if v > 1e-12]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def k_values(t: float) -> list[float]:
        g = gammas(ids, xs, t)
        return [gi * chem(c).VaporPressure(t) / (p_kpa * 1000.0) for gi, c in zip(g, ids)]

    t = brentq(lambda t: sum(x * k for x, k in zip(xs, k_values(t))) - 1.0, 280.0, 480.0)
    ks = k_values(t)
    return t, {c: x * k for c, x, k in zip(ids, xs, ks)}


def hvap(c: str, t: float) -> float:
    """Heat of vaporization, kJ/kmol (thermo's EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def binary_y(x_ipa: float, p_kpa: float) -> tuple[float, float]:
    """Isopropanol/water: the bubble point and the vapour's isopropanol mole fraction at x_ipa."""
    t, y = bubble({"IPA": x_ipa, "H2O": 1.0 - x_ipa}, p_kpa)
    return t, y["IPA"]


def mix_temperature(inlets: list[tuple[dict[str, float], float]], n_out: dict[str, float],
                    lo: float = 280.0, hi: float = 440.0) -> float:
    """Adiabatic mixing: the outlet temperature that holds the inlets' enthalpy."""
    from scipy.optimize import brentq

    h_in = sum(h_liq(n, t) for n, t in inlets)
    return brentq(lambda t: h_liq(n_out, t) - h_in, lo, hi)


def c101_reflux(n_feed: dict[str, float], t_feed: float, n_top: dict[str, float]) -> tuple[float, float, float]:
    """C-101's minimum reflux: the feed S11 flashed adiabatically to the feed stage's pressure
    gives its vapour fraction (the q-line); Rmin is the largest (xD - y)/(y - x) on the
    equilibrium curve from the q-line's intersection to the distillate (a tangent pinch near the
    azeotrope shows there). Binary isopropanol/water: the cyclohexane and ether traces are left
    out. Returns (Rmin, the feed's vapour fraction, the pinch x)."""
    import numpy as np
    from scipy.optimize import brentq

    tw = n_feed["IPA"] + n_feed["H2O"]
    z = n_feed["IPA"] / tw
    xd = n_top["IPA"] / (n_top["IPA"] + n_top["H2O"])
    h_feed = h_liq({"IPA": n_feed["IPA"], "H2O": n_feed["H2O"]}, t_feed)

    def x_at(vf: float) -> float:
        return brentq(lambda x: x * (1 - vf) + binary_y(x, C101_FEED_KPA)[1] * vf - z, 1e-7, z)

    def flash(vf: float) -> float:
        x = x_at(vf)
        t, y = binary_y(x, C101_FEED_KPA)
        liq = {"IPA": tw * (1 - vf) * x, "H2O": tw * (1 - vf) * (1 - x)}
        vap = {"IPA": tw * vf * y, "H2O": tw * vf * (1 - y)}
        h = h_liq(liq, t) + h_liq(vap, t) + sum(v * hvap(c, t) for c, v in vap.items()) / 3600.0
        return h - h_feed

    vf = brentq(flash, 1e-6, 0.5)
    x_star = x_at(vf)
    rmin = 0.0
    for x in np.linspace(x_star, xd * 0.9995, 200):
        y = binary_y(x, C101_FEED_KPA)[1]
        if y > x:
            rmin = max(rmin, (xd - y) / (y - x))
    return rmin, vf, x_star


def main() -> None:
    fs, comps, reactions = load()
    for c in C3:
        _CP3[c] = comps[c]["liquid_heat_capacity"]
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}
    t_s6 = temp["S6"]  # the reactor inlet, ASSUMED in flowsheet.yaml (D-005)

    # column products at their bubble points (total condensers, boiling bottoms)
    t12, _ = bubble(n["S12"], C101_TOP_KPA)
    t16, _ = bubble(n["S16"], C101_BOT_KPA)
    t23, _ = bubble(n["S23"], C301_BOT_KPA)
    ttop301, _ = bubble(n["S22"], C301_TOP_KPA)
    out["S12"] = {"temperature": round(t12, 2)}
    out["S16"] = {"temperature": round(t16, 2)}
    out["S23"] = {"temperature": round(t23, 2)}

    # S17: make-up water S5 and the hot bottoms S16 mixed (the pump's heat is neglected)
    t17 = mix_temperature([(n["S5"], temp["S5"]), (n["S16"], t16)], n["S17"])
    out["S17"] = {"temperature": round(t17, 2)}

    # S19: the water's temperature at which S4 (cold, 298 K) and S19 mix adiabatically to S6
    from scipy.optimize import brentq

    h6 = h_liq(n["S6"], t_s6)
    t19_needed = brentq(lambda t: h_liq(n["S19"], t) + h_liq(n["S4"], temp["S4"]) - h6, 300.0, 440.0)
    # E-101: the hot crude S9 (423 K) heats the water up to the temperature S6 needs, or as far
    # as the approach allows; the trim heater E-102 supplies the rest
    t9 = temp["S9"]
    t18 = min(t19_needed, t9 - E101_APPROACH)
    q_e101 = h_liq(n["S18"], t18) - h_liq(n["S17"], t17)
    t10 = brentq(lambda t: h_liq(n["S10"], t) - (h_liq(n["S9"], t9) - q_e101), 300.0, 430.0)
    q2 = h_liq(n["S19"], t19_needed) - h_liq(n["S18"], t18)
    out["S18"] = {"temperature": round(t18, 2)}
    out["S19"] = {"temperature": round(t19_needed, 2)}
    out["S10"] = {"temperature": round(t10, 2)}
    out["Q1"] = {"duty": round(float(max(q2, 0.0)), 1)}
    out["Q8"] = {"duty": round(float(q_e101), 1)}

    # S11: the cooled crude S10 and the decanter's aqueous phase S15 mixed adiabatically
    t11 = mix_temperature([(n["S10"], t10), (n["S15"], temp["S15"])], n["S11"])
    out["S11"] = {"temperature": round(t11, 2)}

    # C-101: total condenser at 1.3 x Rmin; the light ends S13 drawn as vapour at the top and
    # condensed and cooled to their temperature in the same condenser
    rmin, vf, x_pinch = c101_reflux(n["S11"], t11, n["S12"])
    r101 = C101_RMIN_FACTOR * rmin
    lat12 = sum(v * hvap(c, t12) for c, v in n["S12"].items()) / 3600.0
    lat13 = sum(v * hvap(c, t12) for c, v in n["S13"].items()) / 3600.0
    q4 = (r101 + 1.0) * lat12 + lat13 + (h_liq(n["S13"], t12) - h_liq(n["S13"], temp["S13"]))
    q3 = q4 + h_liq(n["S12"], t12) + h_liq(n["S13"], temp["S13"]) + h_liq(n["S16"], t16) - h_liq(n["S11"], t11)

    # S21: C-101's distillate S12, the organic phase S26 (S14 less the entrainer purge S27, D-012)
    # and the make-up S25 mixed adiabatically
    t21 = mix_temperature([(n["S12"], t12), (n["S26"], temp["S26"]), (n["S25"], temp["S25"])], n["S21"])
    out["S21"] = {"temperature": round(t21, 2)}

    # C-301: the vapour S22 condensed at its bubble point and cooled to the decanter's temperature
    # (no reflux beyond the organic phase returned in S21); the reboiler closes the column's balance
    q6 = sum(v * hvap(c, ttop301) for c, v in n["S22"].items()) / 3600.0 \
        + h_liq(n["S22"], ttop301) - h_liq(n["S22"], temp["S22"])
    q5 = q6 + h_liq(n["S23"], t23) + h_liq(n["S22"], temp["S22"]) - h_liq(n["S21"], t21)

    # E-301: the product cooled to storage
    q7 = h_liq(n["S23"], t23) - h_liq(n["S24"], temp["S24"])

    def rho(sid: str) -> float:
        kg = {c: v * comps[c]["molar_mass"] for c, v in n[sid].items()}
        tot = sum(kg.values())
        vol = sum(m / RHO["C3" if c in C3 else c] for c, m in kg.items())
        return tot / vol

    def pump(kg_h: float, dens: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / dens * dp_kpa / PUMP_EFF  # kW

    p1 = pump(mass["S4"], RHO["C3"], DP["c3"]) + pump(mass["S17"], RHO["H2O"], DP["water"])
    p2 = (pump(r101 * mass["S12"], rho("S12"), DP["c101_reflux"]) + pump(mass["S15"], rho("S15"), DP["aq"])
          + pump(mass["S12"], rho("S12"), DP["feed301"]))
    p3 = (pump(mass["S14"], rho("S14"), DP["c301_org"]) + pump(mass["S24"], rho("S24"), DP["prod"]))  # S14 with its purge

    for key, value in (("Q2", q3), ("Q3", q4), ("Q4", q5), ("Q5", q6), ("Q6", q7),
                       ("P1", p1), ("P2", p2), ("P3", p3)):
        out[key] = {"duty": round(float(value), 1)}

    for k, v in out.items():
        print(k, v)
    product = mass["S24"]
    print(f"C-101: feed vapour fraction {vf:.4f} at {C101_FEED_KPA} kPa(a), pinch x(IPA) {x_pinch:.4f}, "
          f"Rmin {rmin:.3f}, reflux {r101:.3f}; C-301 top bubble point {ttop301:.2f} K")
    print(f"E-101 duty {q_e101:.1f} kW (water to {t18:.1f} K, crude to {t10:.1f} K), S6 needs the water at "
          f"{t19_needed:.1f} K")
    q_steam = q3 + q5
    print(f"per kg of product: LP steam {q_steam / product:.4f} kWh, MP steam {max(q2, 0) / product:.4f} kWh, "
          f"cooling water {(q4 + q6 + q7) / product:.4f} kWh, power {(p1 + p2 + p3) / product:.5f} kWh")

    # Cross-check, not a flowsheet value: R101's duty with thermo's temperature-dependent liquid
    # heat capacities instead of materials.yaml's constants at 410 K (core's Q1)
    ext = {r["id"]: (n["S7"].get(next(c for c, v in r["stoichiometry"].items() if v > 0), 0.0)
                     - n["S6"].get(next(c for c, v in r["stoichiometry"].items() if v > 0), 0.0))
           for r in reactions["reactions"]}
    heat = -sum(ext[r["id"]] * r["heat_of_reaction"]["value"] for r in reactions["reactions"]) / 3600.0
    q1_script = heat - (h_liq(n["S7"], temp["S7"]) - h_liq(n["S6"], t_s6))
    print(f"R101 cross-check: heat removed {q1_script:.1f} kW on constant heat capacities and no "
          f"Kirchhoff correction of the heats of reaction; core's conversion-step duty is about 0 at "
          f"S6 = {t_s6} K (cheme process propagate)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
