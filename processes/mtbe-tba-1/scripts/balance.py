"""What core cannot calculate in the MTBE plant (DESIGN.md D-007).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the two
feeds (design specifications), the conversion steps R101 and R102, the component split of C101, the
purge and the recycle (tear S10). It also writes the duties of R101 and R102 (Q1, Q3). This script
reads the propagated streams and gives what core has no model for:

- the temperatures of the adiabatic mixer M101 (S3), of the preheated column feed (S7) and of the
  column's products (S8 with S9 and S10, S11: bubble points at the column's pressures);
- the duties of E-101 (Q2), E-102 (Q4), E-103 (Q7) and of the column C-101 (Q5, Q6), and the
  pumps (P1, P2).

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-7); the group parameters are read
from thermo at run time. Enthalpy basis: liquids from 298.15 K, each component's liquid heat
capacity integrated over the stream's own temperature range, vapours through the pure-component
heats of vaporization at the condenser's temperature; heats of mixing, pump heat and heat losses
left out.

The script also prints checks: the temperature approaches of E-102 and of the reboiler, and the
bubble pressures of the reactor streams against the reactor pressures.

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
CAS = {"IB": "115-11-7", "MEOH": "67-56-1", "MTBE": "1634-04-4", "TBA": "75-65-0", "DIB": "107-39-1",
       "H2O": "7732-18-5"}

# design choices (DESIGN.md D-005, D-007), ASSUMED
C101_TOP_KPA, C101_BOT_KPA = 700.0, 720.0
C101_REFLUX = 2.0  # reflux ratio on the distillate, checked by scripts/limits_check.py
PUMP_EFF = 0.65  # pump and motor
DP_REFLUX = 200.0  # kPa

_CHEM: dict = {}


def chem(c: str):
    """thermo's Chemical for a component id (cached)."""
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return flowsheet, {c["id"]: c for c in materials["components"]}


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h, mole fractions)."""
    st = stream["state"]["design"]
    x = {c: v for c, v in st["composition"]["values"].items() if v > 0}
    total = st["flow"]["value"] / sum(v * comps[c]["molar_mass"] for c, v in x.items())
    return {c: total * v for c, v in x.items()}


def h_liq(n: dict[str, float], t: float) -> float:
    """Liquid enthalpy above 298.15 K, kW."""
    return sum(v * chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float) -> float:
    """Heat to vaporize a liquid at t, kW (pure-component heats of vaporization)."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in n.items()) / 3600.0


def partial_pressures(n: dict[str, float], t: float) -> dict[str, float]:
    """Equilibrium partial pressures over a liquid at t, kPa."""
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ids = [c for c, v in n.items() if v > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]
    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return {c: x * g * chem(c).VaporPressure(t) / 1000.0 for c, x, g in zip(ids, xs, ge.gammas())}


def bubble_t(n: dict[str, float], p_kpa: float) -> float:
    from scipy.optimize import brentq

    return brentq(lambda t: sum(partial_pressures(n, t).values()) - p_kpa, 280.0, 415.0)


def main() -> None:
    from scipy.optimize import brentq

    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}

    # C-101's products at their bubble points (total condenser, boiling bottoms)
    t8 = bubble_t(n["S8"], C101_TOP_KPA)
    t11 = bubble_t(n["S11"], C101_BOT_KPA)
    # M101: the three feeds mixed adiabatically, the recycle at C-101's condensate temperature
    h3 = h_liq(n["S1"], temp["S1"]) + h_liq(n["S2"], temp["S2"]) + h_liq(n["S10"], t8)
    t3 = brentq(lambda t: h_liq(n["S3"], t) - h3, 280.0, 400.0)
    # E-101, and E-102: the product's heat above S12 goes into the column feed
    q2 = h_liq(n["S4"], temp["S4"]) - h_liq(n["S5"], temp["S5"])
    q4 = h_liq(n["S11"], t11) - h_liq(n["S12"], temp["S12"])
    h7 = h_liq(n["S6"], temp["S6"]) + q4
    t7 = brentq(lambda t: h_liq(n["S7"], t) - h7, 300.0, 410.0)
    # C-101: total condenser at the distillate's bubble point; the reboiler from the balance
    q6 = (C101_REFLUX + 1.0) * h_vap(n["S8"], t8)
    q5 = q6 + h_liq(n["S8"], t8) + h_liq(n["S11"], t11) - h7
    q7 = h_liq(n["S12"], temp["S12"]) - h_liq(n["S13"], temp["S13"])

    def pump(sid: str, t: float, dp_kpa: float, times: float = 1.0) -> float:
        """Pump power, kW: volume flow (saturated pure-component volumes at t) x dP / efficiency."""
        vol = sum(v * 1000.0 * chem(c).VolumeLiquid.T_dependent_property(t) for c, v in n[sid].items())  # m3/h
        return times * vol / 3600.0 * dp_kpa / PUMP_EFF

    p1 = (pump("S1", temp["S1"], pres["S3"] - pres["S1"]) + pump("S2", temp["S2"], pres["S3"] - pres["S2"])
          + pump("S10", t8, pres["S10"] - C101_TOP_KPA))
    p2 = pump("S8", t8, DP_REFLUX, C101_REFLUX)

    out: dict[str, dict] = {"S3": {"temperature": round(t3, 2)}, "S7": {"temperature": round(t7, 2)},
                            "S8": {"temperature": round(t8, 2)}, "S9": {"temperature": round(t8, 2)},
                            "S10": {"temperature": round(t8, 2)}, "S11": {"temperature": round(t11, 2)}}
    for key, value in (("Q2", q2), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("P1", p1), ("P2", p2)):
        out[key] = {"duty": round(float(value), 1)}
    for k, v in out.items():
        print(k, v)

    # Checks, not flowsheet values
    duty = {s["id"]: s["state"]["design"].get("duty", {}).get("value", 0.0) for s in fs["streams"]
            if s.get("kind") == "energy"}
    t_product = mass["S13"] / 1000.0
    cw = duty["Q1"] + q2 + duty["Q3"] + q6 + q7
    print(f"per t of product: LP steam {q5 / t_product:.1f} kWh ({q5 * 3.6e-3 / t_product:.3f} GJ), cooling water "
          f"{cw / t_product:.1f} kWh, power {(p1 + p2) / t_product:.2f} kWh, E-102 {q4 / t_product:.1f} kWh")
    steam_t = next(f for f in fs["feeds"] if f["id"] == "LPS")["utility"]["supply_temperature"]["value"]
    print(f"approaches: E-102 hot end {t11 - t7:.1f} K, cold end {temp['S12'] - temp['S6']:.1f} K; "
          f"C-101 reboiler {steam_t - t11:.1f} K below LP steam")
    for sid in ("S3", "S4", "S7"):
        t = {"S3": t3, "S4": temp["S4"], "S7": t7}[sid]
        p = sum(partial_pressures(n[sid], t).values())
        print(f"{sid}: bubble pressure {p:.0f} kPa(a) at {t:.1f} K against {pres[sid]:.0f} kPa(a) "
              f"({'liquid' if p < pres[sid] else 'would boil'})")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
