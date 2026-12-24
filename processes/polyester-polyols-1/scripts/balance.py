"""What core cannot calculate in the polyester polyol plant (DESIGN.md D-003 to D-008).

Two parts:

1. The recipe balance on the patent's charge (US 4 845 266 A, Comparative Example A, SRC-1: 92.28
   parts of adipic acid, 28.94 of ethylene glycol, 20.99 of 1,4-butanediol; hydroxyl number 55.2
   and acid number 0.8 of the polyol; vacuum from an acid number of 30). The end groups fix the
   two conversions of the acid's carboxyl groups, the glycol left in the chains' ends and, by
   difference, the glycol lost. The glycol that goes up the column with the water follows from a
   Raoult estimate over the molten mass, the reflux from the column's minimum reflux. This part
   prints the numbers that process/flowsheet.yaml takes as its feed ratios, conversions and
   separator fractions.
2. The duties core has no model for, from the flowsheet's own streams (year averages, kg/h):
   Q1 heating and melting the charge, Q3 evaporation in the esterification, Q4 the column's
   reflux condenser, Q5 the distillate condenser, Q6 evaporation under vacuum less
   the heat of reaction there (Q9, core's), Q7 the vacuum
   condenser, Q8 cooling the polyol.

R101's duty (Q2) is core's: the mass and the column's return heated as liquid from the inlet to
483.15 K at the constant heat capacities of process/materials.yaml. Q3 therefore counts, for each
evaporated component, its real enthalpy change from liquid at 413.15 K to vapour at 483.15 K less
that liquid heating, so that Q2 + Q3 carry the real path.

Properties: water by IAPWS-95 (chemicals 1.5.2), the glycols' vapour pressures, heats of
vaporisation and heat capacities from thermo 0.6.1 (methods in process/materials.yaml), queried
as single values (library ADR 0037). Heat losses and the vessel's steel are not in the duties:
part 3 prints their estimates (D-008).

Run: `cheme run scripts/balance.py`, after `cheme process propagate --fill`. With BALANCE_OUTPUT
set it writes the values the flowsheet cites (library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals.iapws import iapws95_properties, iapws95_Psat
from thermo import ChemicalConstantsPackage

ROOT = Path(__file__).resolve().parent.parent
KOH = 56100.0  # mg KOH per mol of end groups, the convention of hydroxyl and acid numbers

# SRC-1, Comparative Example A: parts by weight and the analysis
CHARGE = {"AA": 92.28, "EG": 28.94, "BDO": 20.99}
OH_NUMBER, ACID_NUMBER, ACID_NUMBER_VACUUM = 55.2, 0.8, 30.0
# ASSUMED or from the sources in DESIGN.md
W_WATER_POLYOL = 0.0004  # 0.04 wt% water (SRC-3)
W_WATER_MASS = 0.002  # water left in the mass when the vacuum starts (ASSUMED, D-005)
W_EG_DISTILLATE = 0.0015  # ethylene glycol in the reaction water (SRC-4, Example 3)
REFLUX_FACTOR = 1.5  # R / R_min (ASSUMED, D-006)

P_ATM = 101.325  # kPa
P_VAC = 6.0  # kPa (60 mbar, SRC-1)
T_FEED = 298.15
T_START = 413.15  # water starts to distil at about 140 C (SRC-2)
T_REACT = 483.15  # 210 C (SRC-1)
T_HEAD = 373.15
T_COND = 313.15
T_VCOND = 303.15
T_POLYOL = 358.15  # 85 C, the filling temperature (SRC-1)
CP_AA_SOLID = 208.5  # kJ/(kmol K), mean 298 to 413 K (thermo 0.6.1, LASTOVKA_S)
HFUS_AA = 36300.0  # kJ/kmol (chemicals 1.5.2, CRC)

_, _props = ChemicalConstantsPackage.from_IDs(["ethylene glycol", "1,4-butanediol"])
PV = dict(zip(("EG", "BDO"), _props.VaporPressures))
HV = dict(zip(("EG", "BDO"), _props.EnthalpyVaporizations))


def _load(name: str) -> dict:
    return yaml.safe_load((ROOT / "process" / name).read_text(encoding="utf-8"))


COMP = {c["id"]: c for c in _load("materials.yaml")["components"]}
MW = {c: v["molar_mass"] for c, v in COMP.items()}
CP = {c: v["liquid_heat_capacity"] for c, v in COMP.items()}


def h_water(t: float, p: float) -> float:
    """kJ/kmol of water at t (K), p (kPa): IAPWS-95 on its own reference."""
    return iapws95_properties(t, p * 1000.0)[1 + 2] * MW["H2O"] / 1000.0


def recipe() -> dict[str, float]:
    """The balance of one charge of SRC-1, parts (kg) and kmol."""
    n = {c: m / MW[c] for c, m in CHARGE.items()}
    total = sum(CHARGE.values())
    polyol = total
    for _ in range(200):
        acid_ends = ACID_NUMBER / KOH * polyol
        oh_ends = OH_NUMBER / KOH * polyol
        x = 1.0 - acid_ends / (2.0 * n["AA"])
        # an ester link takes one acid and one hydroxyl group: the glycol that is not in a repeat
        # unit is the chain ends' (two hydroxyl ends count as one glycol)
        glycol_ends = oh_ends / 2.0
        loss = n["EG"] + n["BDO"] - n["AA"] * x - glycol_ends
        water = 2.0 * n["AA"] * x
        polyol = (total - water * MW["H2O"] - loss * MW["EG"]) / (1.0 - W_WATER_POLYOL)
    mass = total
    for _ in range(200):  # the mass when the acid number reaches 30
        x1 = 1.0 - ACID_NUMBER_VACUUM / KOH * mass / (2.0 * n["AA"])
        mass = total - 2.0 * n["AA"] * x1 * MW["H2O"]
    chains = glycol_ends + n["AA"] * (1.0 - x)
    return {
        "polyol": polyol,
        "x": x,
        "x1": x1,
        "x2": 1.0 - (1.0 - x) / (1.0 - x1),
        "loss_eg": loss * MW["EG"],
        "water": water * MW["H2O"],
        "mn": polyol * (1.0 - W_WATER_POLYOL) / chains,
        "nAA": n["AA"],
        "nEG": n["EG"],
        "nBDO": n["BDO"],
        "mass1": mass,
    }


def mean_vapour(r: dict[str, float]) -> dict[str, float]:
    """Mean vapour over the mass in the esterification, mole fractions (Raoult, D-006).

    Free glycol by random esterification of equally reactive hydroxyl groups; the mass is heated
    from 413.15 to 483.15 K in proportion to the conversion (ASSUMED); weighted by the water that
    leaves at each conversion.
    """
    acid, glycol = r["nAA"], r["nEG"] + r["nBDO"]
    steps, ratio = 400, {"EG": 0.0, "BDO": 0.0}
    for k in range(steps):
        x = r["x1"] * (k + 0.5) / steps
        t = T_START + (T_REACT - T_START) * (k + 0.5) / steps
        free = glycol * (1.0 - acid * x / glycol) ** 2
        x_free = free / (acid + glycol - 2.0 * acid * x)
        y = {c: x_free * r["n" + c] / glycol * PV[c](t) / 1000.0 / P_ATM for c in ratio}
        y_w = 1.0 - sum(y.values())
        for c in ratio:
            ratio[c] += y[c] / y_w / steps  # mol per mol of water vapour
    total = 1.0 + sum(ratio.values())
    return {"EG": ratio["EG"] / total, "BDO": ratio["BDO"] / total, "H2O": 1.0 / total}


def bubble(x_water: float) -> tuple[float, float]:
    """Temperature (K) and vapour's water fraction over a water/ethylene glycol liquid, 1 atm."""
    lo, hi = 373.0, 471.0
    for _ in range(80):
        t = 0.5 * (lo + hi)
        p_w = x_water * iapws95_Psat(t) / 1000.0
        if p_w + (1.0 - x_water) * PV["EG"](t) / 1000.0 > P_ATM:
            hi = t
        else:
            lo = t
    return t, p_w / P_ATM


def column(r: dict[str, float]) -> dict[str, float]:
    """The glycol return column: a rectifier over R-101 on the mean vapour (D-006)."""
    y = mean_vapour(r)
    y_f = y["H2O"]
    x_d = (1.0 - W_EG_DISTILLATE) / MW["H2O"]
    x_d = x_d / (x_d + W_EG_DISTILLATE / MW["EG"])
    lo, hi = 1e-6, 1.0  # the liquid in equilibrium with the entering vapour: the pinch
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if bubble(mid)[1] < y_f else (lo, mid)
    slope = (x_d - y_f) / (x_d - mid)
    r_min = slope / (1.0 - slope)
    reflux = REFLUX_FACTOR * r_min
    # the charge's balance: reaction water of R101 less what stays in the mass, as distillate
    made = 2.0 * r["nAA"] * r["x1"]
    out_eg = {c: r["n" + c] - r["nAA"] * r["x1"] * s for c, s in (("EG", 2 / 3), ("BDO", 1 / 3))}
    stay = W_WATER_MASS * r["mass1"] / MW["H2O"]
    d_w = made - stay
    dist = d_w / x_d
    vap = {c: dist * (1.0 + reflux) * y[c] for c in y}
    d_eg = dist * (1.0 - x_d)
    ret = {"H2O": vap["H2O"] - d_w, "EG": vap["EG"] - d_eg, "BDO": vap["BDO"]}
    x_b = ret["H2O"] / sum(ret.values())
    # X102: what still leaves under vacuum
    w2 = stay + 2.0 * r["nAA"] * (r["x"] - r["x1"])
    left = W_WATER_POLYOL * r["polyol"] / MW["H2O"]
    eg2 = out_eg["EG"] - d_eg - 2 / 3 * r["nAA"] * (r["x"] - r["x1"])
    v_eg = r["loss_eg"] / MW["EG"] - d_eg
    return {
        "y": y,
        "x_d": x_d,
        "r_min": r_min,
        "reflux": reflux,
        "x_b": x_b,
        "t_b": bubble(x_b)[0],
        "return_kg": sum(ret[c] * MW[c] for c in ret),
        "distillate_kg": d_w * MW["H2O"] + d_eg * MW["EG"],
        "X101": {
            "H2O": vap["H2O"] / (made + ret["H2O"]),
            "EG": vap["EG"] / (out_eg["EG"] + ret["EG"]),
            "BDO": vap["BDO"] / (out_eg["BDO"] + ret["BDO"]),
        },
        "C101": {"H2O": d_w / vap["H2O"], "EG": d_eg / vap["EG"]},
        "X102": {"H2O": 1.0 - left / w2, "EG": v_eg / eg2},
        "vacuum_eg_kg": v_eg * MW["EG"],
    }


def streams() -> dict[str, dict]:
    out = {}
    for s in _load("flowsheet.yaml")["streams"]:
        state = s.get("state", {}).get("design", {})
        if "flow" not in state or "value" not in state["flow"] or "composition" not in state:
            continue
        flow, comp = state["flow"]["value"], state["composition"]
        x = comp["values"]
        if comp["basis"] == "mole_fraction":
            mean = sum(v * MW[c] for c, v in x.items())
            n = {c: flow * v / mean for c, v in x.items()}
        else:
            n = {c: flow * v / MW[c] for c, v in x.items()}
        out[s["id"]] = {"n": n, "T": state["temperature"]["value"], "flow": flow}
    return out


def sensible(n: dict[str, float], t0: float, t1: float) -> float:
    return sum(v * CP[c] for c, v in n.items()) * (t1 - t0) / 3600.0


def reaction_heat(inlet: str, outlet: str, s: dict[str, dict]) -> float:
    """kW released by the esterification between two streams of the mass at one temperature."""
    heat = next(r for r in _load("reactions.yaml")["reactions"] if r["id"] == "EST")["heat_of_reaction"]["value"]
    return -heat * (s[outlet]["n"]["EBA"] - s[inlet]["n"]["EBA"]) / 3600.0


def duties(s: dict[str, dict]) -> dict[str, float]:
    s1, s4, s8, s9 = s["S1"]["n"], s["S4"]["n"], s["S8"]["n"], s["S9"]["n"]
    s11, s14, s15 = s["S11"]["n"], s["S14"]["n"], s["S15"]["n"]
    h_l413 = h_water(T_START, 1000.0)
    glycols = ("EG", "BDO")

    q1 = (
        s1["AA"] * (CP_AA_SOLID * (T_START - T_FEED) + HFUS_AA) / 3600.0
        + sensible({c: s4[c] for c in glycols}, T_FEED, T_START)
    )
    w_net = h_water(T_REACT, P_ATM) - h_l413 - CP["H2O"] * (T_REACT - T_START)
    q3 = (s8["H2O"] * w_net + sum(s8[c] * HV[c](T_REACT) for c in glycols)) / 3600.0
    # the column: vapour S8 in; return S9 (liquid at its bubble point) and vapour S11 out
    t_b = s["S9"]["T"]
    q4_w = (
        s8["H2O"] * h_water(T_REACT, P_ATM)
        - s9["H2O"] * h_water(t_b, 1000.0)
        - s11["H2O"] * h_water(T_HEAD, P_ATM - 0.1)
    )
    q4_g = sum(s8[c] * HV[c](T_REACT) + s9[c] * CP[c] * (T_REACT - t_b) for c in glycols)
    q4_g -= s11["EG"] * (HV["EG"](T_HEAD) - CP["EG"] * (T_REACT - T_HEAD))
    q4 = (q4_w + q4_g) / 3600.0
    q5 = (
        s11["H2O"] * (h_water(T_HEAD, P_ATM - 0.1) - h_water(T_COND, P_ATM))
        + s11["EG"] * (HV["EG"](T_HEAD) + CP["EG"] * (T_HEAD - T_COND))
    ) / 3600.0
    w_net_vac = h_water(T_REACT, P_VAC) - h_l413 - CP["H2O"] * (T_REACT - T_START)
    q6 = (s14["H2O"] * w_net_vac + s14["EG"] * HV["EG"](T_REACT)) / 3600.0
    q6 -= reaction_heat("S10", "S13", s)  # Q9: core's duty of R102, released in the same mass
    q7 = (
        s14["H2O"] * (h_water(T_REACT, P_VAC) - h_water(T_VCOND, P_VAC))
        + s14["EG"] * (HV["EG"](T_REACT) + CP["EG"] * (T_REACT - T_VCOND))
    ) / 3600.0
    q8 = sensible(s15, T_POLYOL, T_REACT)
    return {"Q1": q1, "Q3": q3, "Q4": q4, "Q5": q5, "Q6": q6, "Q7": q7, "Q8": q8}


def main() -> None:
    r = recipe()
    c = column(r)
    print("Recipe balance on SRC-1's charge")
    print(f"  polyol {r['polyol']:.3f} of {sum(CHARGE.values()):.2f} parts, reaction water {r['water']:.3f}")
    print(f"  Mn {r['mn']:.1f} g/mol; 2 x 56100 / (OH + acid number) = {2 * KOH / (OH_NUMBER + ACID_NUMBER):.1f}")
    print(f"  glycol lost {r['loss_eg']:.4f} parts as ethylene glycol, {1000 * r['loss_eg'] / r['polyol']:.2f} g/kg polyol")
    print(f"  conversion: R101 {r['x1']:.6f}, R102 {r['x2']:.6f} of its inlet, overall {r['x']:.6f}")
    print(f"  per kg adipic acid: ethylene glycol {CHARGE['EG'] / CHARGE['AA']:.6f}, butanediol {CHARGE['BDO'] / CHARGE['AA']:.6f} kg")
    print("Glycol return column")
    print("  mean vapour from the mass, mol fraction: " + ", ".join(f"{k} {v:.4f}" for k, v in c["y"].items()))
    print(f"  R_min {c['r_min']:.4f}, R {c['reflux']:.4f}; return {c['return_kg'] / r['polyol']:.4f} kg/kg polyol, water {c['x_b']:.3f} mol/mol, bubble point {c['t_b']:.1f} K")
    for step in ("X101", "C101", "X102"):
        print(f"  {step}: " + ", ".join(f"{k} {v:.6f}" for k, v in c[step].items()))
    print(f"  glycol lost: {1000 * (r['loss_eg'] - c['vacuum_eg_kg']) / r['polyol']:.3f} g/kg in the distillate, {1000 * c['vacuum_eg_kg'] / r['polyol']:.2f} g/kg under vacuum")

    s = streams()
    if "S15" not in s:
        print("process/flowsheet.yaml has no propagated streams yet: no duties")
        return
    q = duties(s)
    names = {
        "Q1": "charge heated and melted",
        "Q3": "evaporation, esterification",
        "Q4": "column reflux condenser",
        "Q5": "distillate condenser",
        "Q6": "evaporation under vacuum",
        "Q7": "vacuum condenser",
        "Q8": "polyol cooling",
    }
    for k, v in q.items():
        print(f"{k} {names[k]:<30} {v:.5g} kW")

    # What the duties leave out (D-008), year averages per kg of polyol
    polyol = s["S15"]["flow"]
    batches = 7920.0 / 30.0
    batch = polyol * 7920.0 / batches
    steel = 12000.0 * 0.5 * (T_REACT - T_POLYOL) / 3600.0 / batch
    loss = 5.5 * 25.5 / batch
    leak = 5.0 / 28.97 * 8.314 * T_VCOND * math.log(P_ATM / P_VAC) / 3600.0
    print(f"Not counted: vessel steel {steel:.4f} kWh/kg, heat loss {loss:.4f} kWh/kg")
    print(f"Vacuum pump, ideal isothermal power for 5 kg/h of air: {leak:.2f} kW")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        values = {k: {"duty": round(v, 4)} for k, v in q.items()}
        Path(target).write_text(
            json.dumps(
                {
                    "contract": "balance-output/1",
                    "script": "scripts/balance.py",
                    "cases": {"design": values},
                },
                indent=2,
            ),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
