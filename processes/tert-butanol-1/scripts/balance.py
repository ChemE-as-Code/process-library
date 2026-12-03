"""What core cannot calculate in the tert-butanol plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
raffinate, the crude recycle's split and the make-up water (design specifications), the
reactor train R101 (conversion step), the component separators C101 and C201 and the two
recycles (tears S10 and S13). It also writes the duty of R101 (Q1, core's conversion-step duty
on the liquid basis). This script reads the propagated streams and gives what core has no
model for:

- the temperatures of the columns' products (S8, S9 with its parts S13 and S14, S10, S11:
  bubble points at the column pressures) and of the adiabatic feed mixer M101 (S6);
- the condenser and reboiler duties of the C4 column C-101 (Q3, Q2) and of the tert-butanol
  column C-201 (Q5, Q4), the crude recycle cooler E-101 (Q7), the product cooler E-201 (Q6)
  and the pumps (P1, P2).

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-6, L-2). Enthalpy basis:
liquids from 298.15 K, each component's liquid heat capacity integrated over the stream's own
temperature range (thermo's HeatCapacityLiquid), vapours through the pure-component heats of
vaporization at the condenser's temperature; heats of mixing left out. C-201's reflux is 1.3
times its minimum, found from the pinch of the tert-butanol/water binary at the feed's flash
(DESIGN.md D-007). The script also prints R101's duty on its own heat capacities, as a
cross-check of core's Q1.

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
CAS = {"IB": "115-11-7", "B1": "106-98-9", "H2O": "7732-18-5", "TBA": "75-65-0"}

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
C101_TOP_KPA = 600.0  # C-101's top: the C4 condense on cooling water (D-006)
C101_BOT_KPA = 620.0
C101_REFLUX = 1.0  # C-101's reflux ratio, ASSUMED (D-006)
C201_TOP_KPA = 120.0  # C-201 near atmospheric pressure, on LP steam (D-007)
C201_BOT_KPA = 135.0
C201_FEED_KPA = 128.0  # the feed stage, where S14 flashes
C201_RMIN_FACTOR = 1.3  # reflux over the minimum, ASSUMED (D-007)
PUMP_EFF = 0.65  # pump and motor
# liquid densities, kg/m3, for the pumps: thermo 0.6.1's VolumeLiquid at 313 K (C4: 1-butene,
# HEOS_FIT; water HEOS_FIT; tert-butanol DIPPR_PERRY_8E); a mixture's is mass-weighted (ASSUMED)
RHO = {"C4": 576.0, "H2O": 992.2, "TBA": 769.0}
DP = {  # pressure rises, kPa
    "raf": 1300.0,  # raffinate from storage (about 100 kPa above its vapour pressure) to the reactors
    "water": 1300.0,
    "c101_reflux": 200.0,
    "crude_rec": 780.0,  # C-101's bottoms (620 kPa(a)) to the reactors (1400 kPa(a))
    "rec": 1280.0,  # C-201's top (120 kPa(a)) to the reactors (1400 kPa(a))
    "c201_reflux": 200.0,
    "prod": 265.0,  # C-201's bottoms (135 kPa(a)) to storage (300 kPa(a)) through E-201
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


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def bubble(n: dict[str, float], p_kpa: float) -> tuple[float, dict[str, float]]:
    """Bubble point (K) and vapour mole fractions of a liquid: modified UNIFAC (Dortmund) and
    thermo's vapour pressures, ideal vapour (an estimate, DESIGN.md SRC-6)."""
    from scipy.optimize import brentq

    ids = [c for c, v in n.items() if v > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def k_values(t: float) -> list[float]:
        g = gammas(ids, xs, t)
        return [gi * chem(c).VaporPressure(t) / (p_kpa * 1000.0) for gi, c in zip(g, ids)]

    t = brentq(lambda t: sum(x * k for x, k in zip(xs, k_values(t))) - 1.0, 250.0, 480.0)
    ks = k_values(t)
    return t, {c: x * k for c, x, k in zip(ids, xs, ks)}


def hvap(c: str, t: float) -> float:
    """Heat of vaporization, kJ/kmol (thermo's EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def binary_y(x_w: float, p_kpa: float) -> tuple[float, float]:
    """tert-Butanol/water: the bubble point and the vapour's water mole fraction at x_w."""
    t, y = bubble({"TBA": 1.0 - x_w, "H2O": x_w}, p_kpa)
    return t, y["H2O"]


def c201_reflux(n_feed: dict[str, float], t_feed: float, n_top: dict[str, float]) -> tuple[float, float, float]:
    """C-201's minimum reflux: the feed S14 flashed adiabatically to the feed stage's pressure
    gives its vapour fraction (the q-line); Rmin is the largest (xD - y)/(y - x) on the
    equilibrium curve from the q-line's intersection to the distillate (a tangent pinch would show
    there). Binary tert-butanol/water: the C4 traces are left out. Returns (Rmin, the feed's
    vapour fraction, the pinch x)."""
    import numpy as np
    from scipy.optimize import brentq

    tw = n_feed["TBA"] + n_feed["H2O"]
    z = n_feed["H2O"] / tw
    xd = n_top["H2O"] / (n_top["TBA"] + n_top["H2O"])
    h_feed = h_liq({"TBA": n_feed["TBA"], "H2O": n_feed["H2O"]}, t_feed)

    def flash(vf: float) -> float:
        # liquid x and vapour y in equilibrium at the stage pressure with vapour fraction vf
        x = brentq(lambda x: x * (1 - vf) + binary_y(x, C201_FEED_KPA)[1] * vf - z, 1e-6, z)
        t, y = binary_y(x, C201_FEED_KPA)
        liq = {"TBA": tw * (1 - vf) * (1 - x), "H2O": tw * (1 - vf) * x}
        vap = {"TBA": tw * vf * (1 - y), "H2O": tw * vf * y}
        h = h_liq(liq, t) + h_liq(vap, t) + sum(v * hvap(c, t) for c, v in vap.items()) / 3600.0
        return h - h_feed

    vf = brentq(flash, 1e-6, 0.9)
    x_star = brentq(lambda x: x * (1 - vf) + binary_y(x, C201_FEED_KPA)[1] * vf - z, 1e-6, z)
    rmin = 0.0
    for x in np.linspace(x_star, xd * 0.999, 40):
        y = binary_y(x, C201_FEED_KPA)[1]
        rmin = max(rmin, (xd - y) / (y - x))
    return rmin, vf, x_star


def main() -> None:
    from scipy.optimize import brentq

    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # column products at their bubble points (total condensers, boiling bottoms)
    t8, y8 = bubble(n["S8"], C101_TOP_KPA)
    t9, _ = bubble(n["S9"], C101_BOT_KPA)
    t10, _ = bubble(n["S10"], C201_TOP_KPA)
    t11, _ = bubble(n["S11"], C201_BOT_KPA)
    for sid, t in (("S8", t8), ("S9", t9), ("S13", t9), ("S14", t9), ("S10", t10), ("S11", t11)):
        out[sid] = {"temperature": round(t, 2)}

    # M101: raffinate S4, water S5, the azeotrope recycle S10 (pumped, at t10) and the cooled
    # crude recycle S15 mixed adiabatically -> S6
    n6 = n["S6"]
    h_in = (h_liq(n["S4"], temp["S4"]) + h_liq(n["S5"], temp["S5"]) + h_liq(n["S10"], t10)
            + h_liq(n["S15"], temp["S15"]))
    t6 = brentq(lambda t: h_liq(n6, t) - h_in, 280.0, 400.0)
    out["S6"] = {"temperature": round(t6, 2)}

    # C-101: total condenser at reflux C101_REFLUX, the vapour condensed at its dew ~ bubble
    # point t8 (a C4 distillate, narrow boiling); reboiler from the column's balance
    q3 = (C101_REFLUX + 1.0) * sum(v * hvap(c, t8) for c, v in n["S8"].items()) / 3600.0
    q2 = q3 + h_liq(n["S8"], t8) + h_liq(n["S9"], t9) - h_liq(n["S7"], temp["S7"])

    # C-201: reflux 1.3 x Rmin; condenser at the distillate's bubble point; reboiler from the
    # column's balance with the feed S14 entering at its own enthalpy (liquid at t9)
    rmin, vf, x_pinch = c201_reflux(n["S14"], t9, n["S10"])
    r201 = C201_RMIN_FACTOR * rmin
    q5 = (r201 + 1.0) * sum(v * hvap(c, t10) for c, v in n["S10"].items()) / 3600.0
    q4 = q5 + h_liq(n["S10"], t10) + h_liq(n["S11"], t11) - h_liq(n["S14"], t9)

    # E-201: the product cooled to storage; E-101: the crude recycle cooled to S15
    q6 = h_liq(n["S11"], t11) - h_liq(n["S12"], temp["S12"])
    q7 = h_liq(n["S13"], t9) - h_liq(n["S15"], temp["S15"])

    def rho(sid: str) -> float:
        st = streams[sid]["state"]["design"]
        kg = {c: v * comps[c]["molar_mass"] for c, v in n[sid].items()}
        tot = sum(kg.values())
        vol = sum(m / RHO["C4" if c in ("IB", "B1") else c] for c, m in kg.items())
        return tot / vol if st else 0.0

    def pump(kg_h: float, dens: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / dens * dp_kpa / PUMP_EFF  # kW

    p1 = (pump(mass["S4"], rho("S4"), DP["raf"]) + pump(mass["S5"], RHO["H2O"], DP["water"])
          + pump(C101_REFLUX * mass["S8"], rho("S8"), DP["c101_reflux"])
          + pump(mass["S13"], rho("S13"), DP["crude_rec"]))
    p2 = (pump(mass["S10"], rho("S10"), DP["rec"]) + pump(r201 * mass["S10"], rho("S10"), DP["c201_reflux"])
          + pump(mass["S11"], RHO["TBA"], DP["prod"]))

    for key, value in (("Q2", q2), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7),
                       ("P1", p1), ("P2", p2)):
        out[key] = {"duty": round(float(value), 1)}

    for k, v in out.items():
        print(k, v)
    product = mass["S12"]
    print(f"C-201: feed vapour fraction {vf:.3f} at {C201_FEED_KPA} kPa(a), pinch x(H2O) {x_pinch:.3f}, "
          f"Rmin {rmin:.3f}, reflux {r201:.3f}")
    print(f"C-101 distillate vapour at its bubble point: " + ", ".join(f"{c} {v:.4f}" for c, v in y8.items()))
    print(f"per kg of product: LP steam {(q2 + q4) / product:.4f} kWh, cooling water (columns and cooler) "
          f"{(q3 + q5 + q6 + q7) / product:.4f} kWh, power {(p1 + p2) / product:.5f} kWh")

    # Cross-check, not a flowsheet value: R101's duty with thermo's temperature-dependent liquid
    # heat capacities instead of materials.yaml's constants at 320 K (core's Q1)
    rxn = reactions["reactions"][0]
    extent = n["S7"]["TBA"] - n["S6"].get("TBA", 0.0)
    q1_script = -(extent * rxn["heat_of_reaction"]["value"] / 3600.0) - (h_liq(n["S7"], temp["S7"]) - h_liq(n["S6"], t6))
    q1 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q1")
    print(f"R101 cross-check: extent {extent:.2f} kmol/h, heat removed {q1_script:.1f} kW here, {q1:.1f} kW core (Q1)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
