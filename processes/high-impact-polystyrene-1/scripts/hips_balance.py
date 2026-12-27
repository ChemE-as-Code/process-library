"""Independent heat and material balance of high-impact-polystyrene-1 (high-impact polystyrene by
continuous bulk polymerisation of styrene with dissolved polybutadiene, DESIGN.md D-001).

Run it with `cheme run scripts/hips_balance.py` in the process folder. It

1. solves the plant's mass balance on its own (the design inputs of process/flowsheet.yaml:
   60 kt/a of pellets in 8000 h with 7 wt% rubber, 2 wt% mineral oil and 0.3 wt% antioxidant,
   7 wt% ethylbenzene in the reactor feed, the conversions and recoveries) and prints it as a
   cross-check of what `cheme process propagate --fill` writes, with the C, H and O balance;
2. gives the values core's models do not calculate (D-004, D-008, D-009):
   - S7: the rubber solution's temperature (the feeds and the recycle mixed, plus the
     dissolvers' shaft work);
   - Q3: E-101's heat from hot oil (heat-up of the solution, evaporation of the volatiles);
   - Q4: E-103's heat to cooling water (the vapours cooled as ideal gas and condensed);
   - Q5: the pelletiser's water-loop cooler;
   core writes the reactor duties Q1 and Q2 (ADR 0059): a printed cross-check here;
3. prints, not written: the heat balance per section and of the plant (D-008), R-101's bubble
   pressure (D-005), the equilibrium volatiles of the devolatilisers (D-007), the adiabatic
   temperature rises (D-010), the losses of styrene and rubber (D-012).

The method and the vapour data are those of processes/polystyrene-1/scripts/ps_balance.py (its
SRC-4): critical temperatures of `chemicals` 1.5.2, ideal-gas heat capacities and vapour
pressures of `thermo` 0.6.1, Watson's correlation (exponent 0.38).

With the environment variable BALANCE_OUTPUT set, it writes the values the flowsheet cites from
it (library ADR 0027, balance-output/1).
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MAT = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MAT["components"]}
MW = {k: c["molar_mass"] for k, c in COMP.items()}
CPL = {k: c["liquid_heat_capacity"] / c["molar_mass"] for k, c in COMP.items()}  # kJ/(kg K)
VOLATILE = ("STY", "EB")
HEAVY = ("PS", "PBD", "MO", "AO")

# Design inputs (process/flowsheet.yaml, DESIGN.md D-002 to D-009), ASSUMED.
HOURS = 8000.0
PELLETS_T_PER_A = 60_000.0
IN_PELLETS = {"PBD": 0.07, "MO": 0.02, "AO": 0.003}  # mass fractions (D-002, D-003)
EB_IN_FEED = 0.07  # mass fraction of ethylbenzene in the reactor feed S7 (D-004)
FRESH = {"STY": 0.9985, "EB": 0.0015}  # styrene-1's product (D-003)
WATER_PER_FRESH = 0.5675  # kg process water per kg fresh styrene (D-009)
X_R101, X_R102 = 0.34, 0.64  # styrene converted per pass (D-005)
VAP_V101, VAP_V102 = 0.97, 0.95  # share of each volatile to the vapour (D-007)
VENT = 0.0002  # share of the condensed volatiles lost with the vacuum vent (D-007)
OFFSPEC = 0.003  # share of the polymer leaving as off-spec scrap (D-009)
T_FEED, T_COND, T_R101, T_R102, T_DEVOL, T_PELLET = (298.15, 313.15, 400.15, 433.15, 503.15, 323.15)
P_R101, P_V101, P_V102 = 101.325, 4.0, 1.0  # kPa(a)
DHR = -73948.0  # kJ/kmol of repeat units at 298.15 K (process/reactions.yaml)

# Shaft work that ends in a process stream or in the pelletiser's water, ASSUMED 90 % of the
# electric power: the dissolvers' agitators and the feed pump (P2) and, for Q5, the melt gear
# pump (P6), the cutter (40 kW) and the water-loop pump (20 kW) of P7. The rest goes to the air.
SHAFT = 0.9
CUTTER_AND_WATER_PUMP = 60.0

# 298 K densities, kg/m3, ASSUMED to hold in the solution (styrene and ethylbenzene CRC tables
# through polystyrene-1; the polymer the POL BREF's 1045, used for rubber and oil too).
RHO = {"STY": 901.6, "EB": 862.6, "HEAVY": 1045.0}
TC = {"STY": 635.0, "EB": 617.12}
TB_HVAP = {"STY": (418.15, 38700.0), "EB": (409.31, 35570.0)}  # K, kJ/kmol
CAS = {"STY": "100-42-5", "EB": "100-41-4"}


def hvap(comp: str, temperature: float) -> float:
    """Heat of vaporization, kJ/kmol (Watson from the normal boiling point)."""
    tb, h = TB_HVAP[comp]
    return h * ((1 - temperature / TC[comp]) / (1 - tb / TC[comp])) ** 0.38


def cp_gas_integral(comp: str, t1: float, t2: float) -> float:
    """Ideal-gas enthalpy change from t1 to t2, kJ/kmol (thermo)."""
    from thermo import HeatCapacityGas

    return HeatCapacityGas(CASRN=CAS[comp]).T_dependent_property_integral(t1, t2)


def psat(comp: str, temperature: float) -> float:
    """Vapour pressure, kPa (thermo, its default method)."""
    from thermo import VaporPressure

    return VaporPressure(CASRN=CAS[comp])(temperature) / 1000


def flowsheet_duties() -> dict:
    """The energy streams' duties of process/flowsheet.yaml, kW."""
    sheet = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    return {e["id"]: e["state"]["design"]["duty"]["value"] for e in sheet["streams"]
            if e.get("kind") == "energy" and "duty" in e["state"]["design"]}


def total(stream: dict) -> float:
    return sum(stream.values())


def plant(fresh: float, purge: float) -> dict:
    """The steady state (kg/h by component) for a fresh styrene flow and a purge fraction."""
    pellets = PELLETS_T_PER_A * 1000 / HOURS
    feed = {k: v * pellets / (1 - OFFSPEC) for k, v in IN_PELLETS.items()}
    s1 = {k: fresh * v for k, v in FRESH.items()}
    rec = dict.fromkeys(VOLATILE, 0.0)
    for _ in range(5000):
        s7 = {"STY": s1["STY"] + rec["STY"], "EB": s1["EB"] + rec["EB"], "PS": 0.0, **feed}
        s8 = dict(s7, STY=s7["STY"] * (1 - X_R101), PS=s7["STY"] * X_R101)
        s9 = dict(s8, STY=s8["STY"] * (1 - X_R102), PS=s8["PS"] + s8["STY"] * X_R102)
        s11 = {k: s9[k] * VAP_V101 for k in VOLATILE}
        s12 = {k: v - s11.get(k, 0.0) for k, v in s9.items()}
        s13 = {k: s12[k] * VAP_V102 for k in VOLATILE}
        s15 = {k: v - s13.get(k, 0.0) for k, v in s12.items()}
        s21 = {k: s11[k] + s13[k] for k in VOLATILE}
        s23 = {k: v * VENT for k, v in s21.items()}
        s24 = {k: s21[k] - s23[k] for k in VOLATILE}
        s25 = {k: v * purge for k, v in s24.items()}
        new = {k: s24[k] - s25[k] for k in VOLATILE}
        done = max(abs(new[k] - rec[k]) for k in VOLATILE) < 1e-9
        rec = new
        if done:
            break
    return {"S1": s1, "S2": rec, "S3": {"PBD": feed["PBD"]}, "S5": {"MO": feed["MO"]},
            "S6": {"AO": feed["AO"]}, "S7": s7, "S8": s8, "S9": s9, "S11": s11, "S12": s12,
            "S13": s13, "S15": s15, "S17": {"H2O": fresh * WATER_PER_FRESH},
            "S18": {k: v * (1 - OFFSPEC) for k, v in s15.items()},
            "S19": {k: v * OFFSPEC for k, v in s15.items()},
            "S21": s21, "S23": s23, "S24": s24, "S25": s25}


def residuals(x):
    s = plant(*x)
    return [total(s["S18"]) - PELLETS_T_PER_A * 1000 / HOURS, s["S7"]["EB"] / total(s["S7"]) - EB_IN_FEED]


def solve() -> tuple[float, float]:
    from scipy.optimize import fsolve

    fresh, purge = fsolve(residuals, [6900.0, 0.014], xtol=1e-12)
    return float(fresh), float(purge)


def cp(stream: dict) -> float:
    """Heat capacity flow, kJ/(h K), of a stream in kg/h."""
    return sum(m * CPL[k] for k, m in stream.items())


def sensible(stream: dict, t1: float, t2: float) -> float:
    """kW to take a liquid stream from t1 to t2 (constant liquid heat capacities)."""
    return cp(stream) * (t2 - t1) / 3600


def solution_temperature(s: dict, p2: float) -> float:
    """The rubber solution's temperature: feeds at 298.15 K, the recycle at 313.15 K, shaft work."""
    return T_FEED + (cp(s["S2"]) * (T_COND - T_FEED) + SHAFT * p2 * 3600) / cp(s["S7"])


def reactor_heat(sin: dict, sout: dict, tin: float, tout: float) -> tuple[float, float]:
    """(heat of polymerisation, sensible heat taken up by the stream), kW."""
    made = (sout["PS"] - sin["PS"]) / MW["PS"]
    return -made * DHR / 3600, sensible(sout, T_FEED, tout) - sensible(sin, T_FEED, tin)


def q5_duty(s: dict, duty: dict) -> float:
    shaft = SHAFT * (duty["P6"] + CUTTER_AND_WATER_PUMP)
    return sensible(s["S15"], T_PELLET, T_DEVOL) - sensible(s["S17"], T_FEED, T_PELLET) + shaft


def q3_duty(s: dict) -> float:
    return sensible(s["S9"], T_R102, T_DEVOL) + sum(
        s["S21"][k] / MW[k] * hvap(k, T_DEVOL) for k in VOLATILE) / 3600


def adiabatic_rise(stream: dict) -> float:
    """K, if the styrene left in the stream polymerised without cooling."""
    return -stream["STY"] / MW["STY"] * DHR / cp(stream)


def elements(stream: dict) -> dict[str, float]:
    """kg/h of C, H and O in a stream (kg/h by component)."""
    weight = {"C": 12.011, "H": 1.008, "O": 15.999}
    out = dict.fromkeys(weight, 0.0)
    for k, m in stream.items():
        for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", COMP[k]["formula"]):
            out[el] += m / MW[k] * int(n or 1) * weight[el]
    return out


def closure(s: dict) -> dict[str, tuple[float, float]]:
    """(in, out) kg/h of the plant without its water, for C, H, O and the mass."""
    ins, outs = ("S1", "S3", "S5", "S6"), ("S18", "S19", "S23", "S25")
    table = {el: (sum(elements(s[i])[el] for i in ins), sum(elements(s[o])[el] for o in outs))
             for el in ("C", "H", "O")}
    table["mass"] = (sum(total(s[i]) for i in ins), sum(total(s[o]) for o in outs))
    return table


def equilibrium_ppm(vapour: dict, pressure: float, chi: float) -> float:
    """Volatiles left in the melt (mg/kg) in equilibrium with a vapour, Flory-Huggins at high
    dilution: p_i = psat_i x phi_i x exp(1 + chi)."""
    moles = {k: vapour[k] / MW[k] for k in VOLATILE}
    return 1e6 * sum(moles[k] / sum(moles.values()) * pressure / psat(k, T_DEVOL)
                     / math.exp(1 + chi) * RHO[k] / RHO["HEAVY"] for k in VOLATILE)


def bubble_pressure(stream: dict, temperature: float, chi: float | None = None) -> float:
    """kPa: Raoult over the volatiles, with the Flory-Huggins solvent activity if chi is given."""
    moles = {k: stream[k] / MW[k] for k in VOLATILE}
    ideal = sum(v / sum(moles.values()) * psat(k, temperature) for k, v in moles.items())
    if chi is None:
        return ideal
    heavy = sum(stream[k] for k in HEAVY) / RHO["HEAVY"]
    phi = heavy / (heavy + sum(stream[k] / RHO[k] for k in VOLATILE))
    return ideal * math.exp(math.log(1 - phi) + phi + chi * phi**2)


def main() -> None:
    fresh, purge = solve()
    s = plant(fresh, purge)
    duty = flowsheet_duties()
    pellets = total(s["S18"])

    t7 = solution_temperature(s, duty["P2"])
    q3 = q3_duty(s)
    q4 = sum(s["S21"][k] / MW[k] * (cp_gas_integral(k, T_COND, T_DEVOL) + hvap(k, T_COND))
             for k in VOLATILE) / 3600
    q5 = q5_duty(s, duty)

    print(f"fresh styrene S1 {fresh:.2f} kg/h, purge fraction {purge:.5f}")
    for k, v in s.items():
        print(f"  {k}: {total(v):.2f} kg/h (" + ", ".join(f"{c} {m:.3f}" for c, m in v.items()) + ")")
    print("plant balance without water (in, out, kg/h):")
    for k, (a, b) in closure(s).items():
        print(f"  {k}: {a:.3f} {b:.3f} ({100 * (b - a) / a:+.5f} %)")
    print(f"per kg of pellets: styrene feed {fresh / pellets:.4f}, rubber {total(s['S3']) / pellets:.4f}, "
          f"oil {total(s['S5']) / pellets:.4f}, antioxidant {total(s['S6']) / pellets:.5f}, "
          f"purge {total(s['S25']) / pellets:.5f}, vent {1e6 * total(s['S23']) / pellets:.1f} mg, "
          f"off-spec {total(s['S19']) / pellets:.5f}, water {total(s['S17']) / pellets:.4f} kg")
    print(f"pellets: PS {100 * s['S18']['PS'] / pellets:.2f} %, residual volatiles "
          f"{1e6 * sum(s['S18'][k] for k in VOLATILE) / pellets:.0f} ppm "
          f"(styrene {1e6 * s['S18']['STY'] / pellets:.0f})")
    for sid in ("S7", "S8", "S9"):
        solids = sum(s[sid][k] for k in ("PS", "PBD")) / total(s[sid])
        print(f"{sid}: polymer and rubber {100 * solids:.1f} wt%, rubber {100 * s[sid]['PBD'] / total(s[sid]):.2f} wt%, "
              f"styrene {100 * s[sid]['STY'] / total(s[sid]):.1f} wt%, adiabatic rise {adiabatic_rise(s[sid]):.0f} K")
    lost = {"purge": s["S25"]["STY"], "vent": s["S23"]["STY"], "off-spec": s["S19"]["STY"] + s["S19"]["PS"],
            "residual in pellets": s["S18"]["STY"]}
    print("styrene not sold as polymer, kg per t of pellets: "
          + ", ".join(f"{k} {1000 * v / pellets:.3f}" for k, v in lost.items()))

    print(f"T(S7) {t7:.2f} K; Q3 {q3:.1f} kW, Q4 {q4:.1f} kW, Q5 {q5:.1f} kW")
    r1 = reactor_heat(s["S7"], s["S8"], t7, T_R101)
    r2 = reactor_heat(s["S8"], s["S9"], T_R101, T_R102)
    for name, (heat, warm), power, q in (("R101", r1, duty["P3"], "Q1"), ("R102", r2, duty["P4"], "Q2")):
        print(f"{name}: polymerisation {heat:.1f} + agitation {power:.1f} - warming {warm:.1f} = "
              f"{heat + power - warm:.1f} kW to cooling (core's {q}: {duty.get(q, float('nan')):.1f})")
    if "Q1" in duty and "Q2" in duty:
        energy_closure(s, duty, r1[0] + r2[0], q3, q4, q5, t7)
    print(f"R-101 bubble pressure at {T_R101} K: {bubble_pressure(s['S8'], T_R101):.1f} kPa (Raoult), "
          f"{bubble_pressure(s['S8'], T_R101, 0.0):.1f} to {bubble_pressure(s['S8'], T_R101, 0.5):.1f} with chi 0 to 0.5; "
          f"R-102 outlet at {T_R102} K {bubble_pressure(s['S9'], T_R102):.1f} kPa (Raoult)")
    for name, sid, p in (("V-101", "S11", P_V101), ("V-102", "S13", P_V102)):
        print(f"{name}: equilibrium volatiles at {T_DEVOL} K and {p} kPa(a) "
              f"{equilibrium_ppm(s[sid], p, 0.5):.0f} to {equilibrium_ppm(s[sid], p, 0.0):.0f} ppm (chi 0.5 to 0); "
              f"specified {1e6 * sum(s['S12' if name == 'V-101' else 'S15'][k] for k in VOLATILE) / total(s['S12' if name == 'V-101' else 'S15']):.0f} ppm")

    write_balance_output({"design": {
        "S7": {"temperature": round(t7, 2)},
        "Q3": {"duty": round(q3, 1)},
        "Q4": {"duty": round(q4, 1)},
        "Q5": {"duty": round(q5, 1)},
    }})


def energy_closure(s: dict, duty: dict, reaction: float, q3: float, q4: float, q5: float, t7: float) -> None:
    """Print the plant's energy balance (liquids at 298.15 K the reference) and what is left.

    The residual is the electricity no modelled sink takes (the grinder, the vacuum system, the
    dryer, conveying and packing, the drives' losses) less the difference between E-103's path
    (ideal gas) and E-101's (constant liquid heat capacity) for the same vapour.
    """
    power = sum(duty[f"P{i}"] for i in range(1, 8))
    cooling = duty["Q1"] + duty["Q2"] + q4 + q5
    products = (sum(sensible(s[k], T_FEED, T_PELLET) for k in ("S18", "S19", "S17"))
                + sum(sensible(s[k], T_FEED, T_COND) for k in ("S23", "S25")))
    residual = power + q3 + reaction - cooling - products
    used = duty["P3"] + duty["P4"] + SHAFT * (duty["P2"] + duty["P6"] + CUTTER_AND_WATER_PUMP)
    liquid_path = sensible(s["S21"], T_COND, T_DEVOL) + sum(
        s["S21"][k] / MW[k] * hvap(k, T_DEVOL) for k in VOLATILE) / 3600
    print(f"energy balance: in {power + q3 + reaction:.1f} kW (power {power:.1f}, hot oil {q3:.1f}, "
          f"polymerisation {reaction:.1f}); out {cooling + products:.1f} kW (cooling water {cooling:.1f}, "
          f"products {products:.1f}); residual {residual:.1f} kW = power to the air {power - used:.1f} less "
          f"the Q4/Q3 path difference {q4 - liquid_path:.1f}; unexplained "
          f"{residual - (power - used) + (q4 - liquid_path):.1f} kW")


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {
            "contract": "balance-output/1",
            "script": f"scripts/{Path(__file__).name}",
            "cases": cases,
        }
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
