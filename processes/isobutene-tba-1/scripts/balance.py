"""What core cannot calculate in the isobutene plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feed (design specification), the reactor R101 (conversion step with its C8 selectivity), the
component separators C401, V131, C1601, C601 and C901 and the two recycles (tears S14 and S8).
It also writes the duty of R101 (Q2, core's conversion-step duty on the liquid basis). This
script reads the propagated streams and gives what core has no model for:

- the temperatures of the columns' products (bubble points at the column pressures: S5, S8, S9,
  S11, S12, S13, S14, S15) and of the adiabatic mixers M101 (S2), M131 (S6, and with it the
  decanter's outlets S7 and S10) and M901 (S16);
- the duties of the preheater E-101 (Q1), the columns C-401 (Q3, Q4), C-601 (Q5, Q6), C-901
  (Q7, Q8) and C-1601 (Q9, Q10), the wastewater cooler E-901 (Q11) and the pumps (P1 to P3).

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-5, I-02); the group
parameters are read from thermo at run time, never written here. Enthalpy basis: liquids from
298.15 K, each component's liquid heat capacity integrated over the stream's own temperature
range (thermo's HeatCapacityLiquid), vapours through the pure-component heats of vaporization
at the condenser's temperature; heats of mixing left out.

Reflux: C-401's overhead vapour per kg of product is that of US 7,235,704 B2 Example 2's column
4 (SRC-1); C-601's reflux 10 and C-1601's none are ASSUMED; C-901's boil-up is 1.3 times its
minimum, from the pinches of the tert-butanol/water binary in both sections at the feed's
flash (DESIGN.md D-007). The script also prints R101's duty on its own heat capacities as a
cross-check of core's Q2, the reactor effluent's bubble pressure against R-101's pressure, and
C-1601's overhead water against the water/isobutene hetero-azeotrope bound (D-006).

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
CAS = {"IB": "115-11-7", "H2O": "7732-18-5", "TBA": "75-65-0", "DIB": "107-39-1"}

# design choices (DESIGN.md D-004 to D-008), ASSUMED unless a source is named
T_REACTOR = 393.15  # R-101 (SRC-1 Example 2: 120 degC)
P_REACTOR = 1900.0  # kPa(a), R-101's outlet
C401_TOP_KPA, C401_BOT_KPA = 600.0, 620.0  # SRC-1's column 4 at about 6 bar(a)
C401_VAPOUR_PER_PRODUCT = (5.1 + 2.568) / 1.688  # SRC-1 Example 2: column 4's runback and distillate per kg of product
C601_TOP_KPA, C601_BOT_KPA = 590.0, 610.0
C601_REFLUX = 10.0  # ASSUMED (D-007): a small C8 draw
C901_TOP_KPA, C901_FEED_KPA, C901_BOT_KPA = 120.0, 128.0, 135.0
C901_BOILUP_FACTOR = 1.3  # over the minimum, ASSUMED (D-007)
C1601_TOP_KPA, C1601_BOT_KPA = 600.0, 620.0
PUMP_EFF = 0.65  # pump and motor, ASSUMED
DP = {  # pressure rises, kPa
    "fresh": 1700.0,  # S1 (300 kPa(a)) to the reactor feed (2000 kPa(a))
    "rec": 1880.0,  # C-901's top (120 kPa(a)) to the reactor feed
    "c401_reflux": 200.0,
    "dec_org": 100.0,  # decanter phase into C-1601
    "prod": 180.0,  # C-1601's bottoms (620 kPa(a)) to the battery limit (800 kPa(a))
    "c601_reflux": 200.0,
    "c901_reflux": 200.0,
    "ww": 165.0,  # C-901's bottoms (135 kPa(a)) to the treatment (300 kPa(a))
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


def chem(c: str):
    """thermo's Chemical for a component id (cached)."""
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_liq(n: dict[str, float], t: float) -> float:
    """Liquid enthalpy above 298.15 K, kW: thermo's liquid heat capacity integrated from T0 to t."""
    return sum(v * chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float) -> float:
    """Heat to vaporize a liquid at t, kW (pure-component heats of vaporization)."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items()) / 3600.0


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def bubble(n: dict[str, float], p_kpa: float) -> tuple[float, dict[str, float]]:
    """Bubble point (K) and vapour mole fractions of a liquid: modified UNIFAC (Dortmund) and
    thermo's vapour pressures, ideal vapour (an estimate, DESIGN.md SRC-5)."""
    from scipy.optimize import brentq

    ids = [c for c, v in n.items() if v > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def k_values(t: float) -> list[float]:
        g = gammas(ids, xs, t)
        return [gi * chem(c).VaporPressure(t) / (p_kpa * 1000.0) for gi, c in zip(g, ids)]

    t = brentq(lambda t: sum(x * k for x, k in zip(xs, k_values(t))) - 1.0, 200.0, 520.0)
    ks = k_values(t)
    return t, {c: x * k for c, x, k in zip(ids, xs, ks)}


def bubble_pressure(n: dict[str, float], t: float) -> float:
    """Bubble pressure (kPa) of a liquid at t."""
    ids = [c for c, v in n.items() if v > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]
    g = gammas(ids, xs, t)
    return sum(x * gi * chem(c).VaporPressure(t) for x, gi, c in zip(xs, g, ids)) / 1000.0


def y_tba(x_t: float, p_kpa: float) -> tuple[float, float]:
    """tert-Butanol/water: bubble point and the vapour's tert-butanol mole fraction at x_t."""
    t, y = bubble({"TBA": x_t, "H2O": 1.0 - x_t}, p_kpa)
    return t, y["TBA"]


def c901_min_boilup(n_feed: dict[str, float], t_feed: float, n_top: dict[str, float],
                    n_bot: dict[str, float]) -> tuple[float, float, float, float, float]:
    """C-901's minimum boil-up (kmol/h of vapour from the reboiler). On the water side of the
    azeotrope tert-butanol is the light component: the distillate (the recycle) is the
    tert-butanol-rich end, the bottoms water. The feed S13 flashed adiabatically to the feed
    stage's pressure gives its vapour fraction and liquid x* (the q-line's intersection). The
    rectifying section needs Rmin = max (xD - y)/(y - x) over x from x* to xD; the stripping
    section needs V' >= B * max (x - xB)/(y - x) over x from xB to x*. The boil-up is the larger
    of the stripping value and (Rmin + 1) D less the feed's vapour. Binary tert-butanol/water:
    the C4 and C8 traces are left out. Returns (minimum boil-up, Rmin, feed vapour fraction,
    x*, the stripping ratio)."""
    import numpy as np
    from scipy.optimize import brentq

    tw = n_feed["TBA"] + n_feed["H2O"]
    z = n_feed["TBA"] / tw
    xd = n_top["TBA"] / (n_top["TBA"] + n_top["H2O"])
    xb = n_bot.get("TBA", 0.0) / (n_bot.get("TBA", 0.0) + n_bot["H2O"])
    d = n_top["TBA"] + n_top["H2O"]
    b = n_bot.get("TBA", 0.0) + n_bot["H2O"]
    h_feed = h_liq({"TBA": n_feed["TBA"], "H2O": n_feed["H2O"]}, t_feed)

    def liquid_x(vf: float) -> float:
        return brentq(lambda x: x * (1 - vf) + y_tba(x, C901_FEED_KPA)[1] * vf - z, 1e-6, z)

    def flash(vf: float) -> float:
        x = liquid_x(vf)
        t, y = y_tba(x, C901_FEED_KPA)
        liq = {"TBA": tw * (1 - vf) * x, "H2O": tw * (1 - vf) * (1 - x)}
        vap = {"TBA": tw * vf * y, "H2O": tw * vf * (1 - y)}
        return h_liq(liq, t) + h_liq(vap, t) + h_vap(vap, t) - h_feed

    vf = brentq(flash, 1e-6, 0.9)
    x_star = liquid_x(vf)
    rmin = 0.0
    for x in np.linspace(x_star, xd * 0.999, 30):
        y = y_tba(x, C901_FEED_KPA)[1]
        rmin = max(rmin, (xd - y) / (y - x))
    strip = 0.0
    for x in np.linspace(max(xb, 1e-5), x_star, 30):
        y = y_tba(x, C901_FEED_KPA)[1]
        strip = max(strip, (x - xb) / (y - x))
    v_min = max(b * strip, (rmin + 1.0) * d - vf * tw)
    return v_min, rmin, vf, x_star, strip


def main() -> None:
    from scipy.optimize import brentq

    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # column products at their bubble points (total condensers, boiling bottoms)
    t5, _ = bubble(n["S5"], C401_TOP_KPA)
    t11, _ = bubble(n["S11"], C401_BOT_KPA)
    t12, _ = bubble(n["S12"], C601_TOP_KPA)
    t13, _ = bubble(n["S13"], C601_BOT_KPA)
    t14, _ = bubble(n["S14"], C901_TOP_KPA)
    t15, _ = bubble(n["S15"], C901_BOT_KPA)
    t8, _ = bubble(n["S8"], C1601_TOP_KPA)
    t9, _ = bubble(n["S9"], C1601_BOT_KPA)

    def mix(parts: list[tuple[str, float]], sid: str) -> float:
        h_in = sum(h_liq(n[p], t) for p, t in parts)
        return brentq(lambda t: h_liq(n[sid], t) - h_in, 250.0, 450.0)

    t2 = mix([("S1", temp["S1"]), ("S14", t14)], "S2")  # M101, the recycle pumped at t14
    t6 = mix([("S5", t5), ("S8", t8)], "S6")  # M131: the decanter
    t16 = mix([("S15", t15), ("S10", t6)], "S16")  # M901
    for sid, t in (("S2", t2), ("S5", t5), ("S6", t6), ("S7", t6), ("S8", t8), ("S9", t9), ("S10", t6),
                   ("S11", t11), ("S12", t12), ("S13", t13), ("S14", t14), ("S15", t15), ("S16", t16)):
        out[sid] = {"temperature": round(t, 2)}

    # E-101: the reactor feed heated to R-101's temperature
    q1 = h_liq(n["S3"], temp["S3"]) - h_liq(n["S2"], t2)

    # C-401: overhead vapour per kg of product as SRC-1 Example 2's column 4, condensed at t5;
    # the reboiler from the column's balance with the reactor effluent fed at its own enthalpy
    v401 = C401_VAPOUR_PER_PRODUCT * mass["S9"] / mass["S5"]  # (reflux + 1) on C-401's distillate
    q4 = v401 * h_vap(n["S5"], t5)
    q3 = q4 + h_liq(n["S5"], t5) + h_liq(n["S11"], t11) - h_liq(n["S4"], temp["S4"])

    # C-601: reflux C601_REFLUX on its small C8 distillate
    q6 = (C601_REFLUX + 1.0) * h_vap(n["S12"], t12)
    q5 = q6 + h_liq(n["S12"], t12) + h_liq(n["S13"], t13) - h_liq(n["S11"], t11)

    # C-901: boil-up 1.3 x its minimum; the condenser takes the top vapour (the boil-up and the
    # feed's flashed vapour) at the distillate's bubble point; the reboiler from the balance
    v_min, rmin, vf, x_star, strip = c901_min_boilup(n["S13"], t13, n["S14"], n["S15"])
    tw13 = n["S13"]["TBA"] + n["S13"]["H2O"]
    d901 = n["S14"]["TBA"] + n["S14"]["H2O"]
    v_top = C901_BOILUP_FACTOR * v_min + vf * tw13
    r901 = v_top / d901 - 1.0
    q8 = (r901 + 1.0) * h_vap(n["S14"], t14)
    q7 = q8 + h_liq(n["S14"], t14) + h_liq(n["S15"], t15) - h_liq(n["S13"], t13)

    # C-1601: no reflux, its overhead condensed to the decanter
    q10 = h_vap(n["S8"], t8)
    q9 = q10 + h_liq(n["S8"], t8) + h_liq(n["S9"], t9) - h_liq(n["S7"], t6)

    # E-901: the wastewater cooled for the treatment
    q11 = h_liq(n["S16"], t16) - h_liq(n["S17"], temp["S17"])

    def rho(sid: str, t: float) -> float:
        """Liquid density, kg/m3: thermo's saturated pure-component liquid volumes at t, mixed by
        volume."""
        kg = {c: v * comps[c]["molar_mass"] for c, v in n[sid].items()}
        vol = sum(v * 1000.0 * chem(c).VolumeLiquid.T_dependent_property(t) for c, v in n[sid].items())  # m3/h
        return sum(kg.values()) / vol

    def pump(kg_h: float, dens: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / dens * dp_kpa / PUMP_EFF  # kW

    r401 = v401 - 1.0
    p1 = pump(mass["S1"], rho("S1", temp["S1"]), DP["fresh"]) + pump(mass["S14"], rho("S14", t14), DP["rec"])
    p2 = (pump(r401 * mass["S5"], rho("S5", t5), DP["c401_reflux"]) + pump(mass["S7"], rho("S7", t6), DP["dec_org"])
          + pump(mass["S9"], rho("S9", t9), DP["prod"]))
    p3 = (pump(C601_REFLUX * mass["S12"], rho("S12", t12), DP["c601_reflux"])
          + pump(r901 * mass["S14"], rho("S14", t14), DP["c901_reflux"])
          + pump(mass["S17"], rho("S17", temp["S17"]), DP["ww"]))

    for key, value in (("Q1", q1), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8),
                       ("Q9", q9), ("Q10", q10), ("Q11", q11), ("P1", p1), ("P2", p2), ("P3", p3)):
        out[key] = {"duty": round(float(value), 1)}

    for k, v in out.items():
        print(k, v)
    q2 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q2")
    product = mass["S9"]
    lps = q1 + q2 + q7 + q9
    mps = q3 + q5
    cw = q4 + q6 + q8 + q10 + q11
    power = p1 + p2 + p3
    print(f"C-401: reflux {r401:.3f} on its distillate; C-901: feed vapour fraction {vf:.3f} at {C901_FEED_KPA} kPa(a), "
          f"x*(TBA) {x_star:.3f}, Rmin {rmin:.3f}, stripping V'/B {strip:.3f}, minimum boil-up {v_min:.1f} kmol/h, "
          f"reflux {r901:.3f}")
    print(f"per t of product: LP steam {lps / product:.4f} MWh ({lps * 3.6 / product:.3f} GJ), MP steam "
          f"{mps / product:.4f} MWh ({mps * 3.6 / product:.3f} GJ), cooling water {cw / product:.4f} MWh, "
          f"power {power / product * 1000:.2f} kWh")

    # Cross-checks, not flowsheet values
    rxn = reactions["reactions"][0]
    dim = reactions["reactions"][1]
    ext_dim = n["S4"].get("DIB", 0.0)
    ext_deh = n["S3"]["TBA"] - n["S4"]["TBA"]
    q2_script = (ext_deh * rxn["heat_of_reaction"]["value"] + ext_dim * dim["heat_of_reaction"]["value"]) / 3600.0 \
        + h_liq(n["S4"], temp["S4"]) - h_liq(n["S3"], temp["S3"])
    print(f"R101 cross-check: extents DEH {ext_deh:.2f}, DIM {ext_dim:.4f} kmol/h; heat supplied {q2_script:.1f} kW here, "
          f"{q2:.1f} kW core (Q2)")
    # C-1601 is a stripper without reflux fed with water-saturated isobutene: its overhead vapour
    # can hold at most the water of the water/isobutene hetero-azeotrope, y(H2O) <= Psat(H2O, T top)
    # / P top (the top pinch), so its isobutene share overhead must be large enough to carry the
    # water split (DESIGN.md D-006)
    y_w8 = n["S8"]["H2O"] / sum(n["S8"].values())
    y_az = chem("H2O").VaporPressure(t8) / (C1601_TOP_KPA * 1000.0)
    f_w = n["S8"]["H2O"] / n["S7"]["H2O"]
    # the smallest isobutene share overhead that carries this water at the bound, with the
    # product's isobutene fixed: f/(1 - f) = water overhead (1 - y_az) / (y_az isobutene product)
    r_min = n["S8"]["H2O"] * (1.0 - y_az) / (y_az * n["S9"]["IB"])
    f_ib_min = r_min / (1.0 + r_min)
    print(f"C-1601 check: overhead y(H2O) {y_w8:.4f} against the hetero-azeotrope bound Psat(H2O)/P {y_az:.4f} "
          f"at {t8:.2f} K ({y_w8 / y_az:.2f} of it; {'feasible' if y_w8 < y_az else 'infeasible'}); "
          f"isobutene overhead {n['S8']['IB'] / n['S7']['IB']:.3f} of the feed against a minimum of {f_ib_min:.3f} "
          f"for {f_w:.3f} of the water; product water {n['S9']['H2O'] * 18.015 / mass['S9'] * 1e6:.1f} ppm(wt)")
    pb = bubble_pressure(n["S4"], T_REACTOR)
    print(f"R-101 effluent bubble pressure at {T_REACTOR} K: {pb:.0f} kPa(a) against {P_REACTOR:.0f} kPa(a) "
          f"({'liquid' if pb < P_REACTOR else 'would boil'})")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
