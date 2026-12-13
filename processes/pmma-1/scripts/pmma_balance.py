"""Independent heat and material balance of pmma-1 (PMMA moulding compound by continuous bulk
copolymerisation of methyl methacrylate with 5 wt% methyl acrylate, DESIGN.md D-001).

Run it with `cheme run scripts/pmma_balance.py` in the process folder. It

1. solves the plant's mass balance on its own (the same design inputs as process/flowsheet.yaml:
   60 kt/a of pellets in 8000 h, fresh methyl acrylate at 5/95 of the fresh MMA, the reactors'
   conversions, the extruder vents' recoveries, a purge of 2 wt% of the pellets) and prints it
   beside the flows that `cheme process propagate --fill` writes, as a cross-check of the
   flowsheet's specs and tear;
2. gives the values core's models do not calculate (DESIGN.md D-006, D-008, D-009):
   - S3: the reactor feed's temperature after M101 (fresh monomers at 298.15 K and the recycled
     condensate at 313.15 K, constant liquid heat capacities);
   - Q3: the hot oil's heat to E-101 and the extruder barrel: the solution heated from 443.15 to
     523.15 K, the melt from 523.15 to 543.15 K, the monomer of both vents evaporated at the
     vent temperature, less the share of the extruder's shaft work that heats the melt;
   - Q5: the strand bath's cooler: the melt cooled from 543.15 to 323.15 K plus the shaft work
     of the gear pump, the cutter and the bath pump that ends in the bath.
   The reactor duties Q1 and Q2 are core's (conversion-step model, ADR 0059) and Q4 and P3 are
   DWSIM's (process/simulation.yaml): printed here only as cross-checks, never written to the
   balance output;
3. prints the monomers' vapour pressures at the reactors' temperatures (the liquid-full
   pressures of D-005) and the plant's energy balance with its residual.

Data (DESIGN.md SRC-6): materials.yaml (liquid heat capacities and heats of vaporization at the
normal boiling point, `chemicals` 1.5.2 / `thermo` 0.6.1); the critical temperatures of
`chemicals` 1.5.2 (MMA 540.3 K, MA 536.0 K); ideal-gas heat capacities and vapour pressures of
`thermo` 0.6.1 (method JOBACK and DIPPR_PERRY_8E); Watson's correlation (exponent 0.38) for the
heat of vaporization at temperature; the electric powers of process/flowsheet.yaml.

With the environment variable BALANCE_OUTPUT set, it writes the values the flowsheet cites from
it (library ADR 0027, balance-output/1).
"""

from __future__ import annotations

from pathlib import Path

import yaml
from scipy.optimize import fsolve

ROOT = Path(__file__).resolve().parents[1]
MAT = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MAT["components"]}
MW = {k: c["molar_mass"] for k, c in COMP.items()}
CPL = {k: c["liquid_heat_capacity"] / c["molar_mass"] for k, c in COMP.items()}  # kJ/(kg K)
MON = ("MMA", "MA")

# Design inputs (process/flowsheet.yaml, DESIGN.md D-002 to D-009), all ASSUMED.
HOURS = 8000.0
PELLETS_T_PER_A = 60_000.0
MA_PER_MMA = 0.0526316  # fresh methyl acrylate per fresh MMA, mass (5 wt% of the fresh monomer, D-004)
PURGE_PER_PELLETS = 0.02  # kg of purge per kg of pellets (D-007)
X_R101, X_R102 = 0.45, 0.363636  # monomer converted per pass (D-005)
VAP_V101, VAP_V102 = 0.92, 0.93  # share of each monomer to the vapour (D-007)
VENT = 0.0002  # share of the condensate's monomer lost with the vacuum vent (D-007)
T_FRESH, T_COND, T_R101, T_R102, T_V1, T_V2, T_PELLET = (
    298.15, 313.15, 423.15, 443.15, 523.15, 543.15, 323.15)

# Shaft work (D-009), ASSUMED: of the extruder's 500 kW (P4 less the gear pump's 100 kW) 80 %
# heats the melt and replaces hot oil; 90 % of the gear pump's 100 kW and of the strand
# pelletiser's and bath pump's 70 kW (P5 of 190 kW) ends in the bath.
EXTRUDER_KW, GEAR_PUMP_KW, CUTTER_AND_BATH_KW = 500.0, 100.0, 70.0
SHAFT_TO_MELT, SHAFT_TO_BATH = 0.8, 0.9

# Critical temperatures (chemicals 1.5.2) and the heat of vaporization at the normal boiling point.
TC = {"MMA": 540.3, "MA": 536.0}
TB_HVAP = {"MMA": (373.75, 33740.0), "MA": (353.25, 32150.0)}  # K, kJ/kmol (thermo 0.6.1 DIPPR)
CAS = {"MMA": "80-62-6", "MA": "96-33-3"}


def hvap(comp: str, temperature: float) -> float:
    """Heat of vaporization, kJ/kmol, at temperature, to an ideal-gas vapour (low pressure).

    Kirchhoff's path from the normal boiling point: the heat at Tb plus the ideal-gas heat
    capacity less the liquid's (constant, materials.yaml) from Tb to the temperature. Watson's
    correlation fails above the critical temperature (MMA 540.3 K), which the second vent's
    543 K exceeds; the path holds at the vents' 8 and 21 kPa(a).
    """
    tb, h = TB_HVAP[comp]
    return h + cp_gas_integral(comp, tb, temperature) - COMP[comp]["liquid_heat_capacity"] * (temperature - tb)


def cp_gas_integral(comp: str, t1: float, t2: float) -> float:
    """Ideal-gas enthalpy change from t1 to t2, kJ/kmol (thermo 0.6.1)."""
    from thermo import HeatCapacityGas

    return HeatCapacityGas(CASRN=CAS[comp]).T_dependent_property_integral(t1, t2)  # J/mol


def psat(comp: str, temperature: float) -> float:
    """Vapour pressure, kPa (thermo 0.6.1, its default method)."""
    from thermo import VaporPressure

    return VaporPressure(CASRN=CAS[comp])(temperature) / 1000


def flowsheet_duties() -> dict:
    """The energy streams' duties of process/flowsheet.yaml, kW (those that carry one)."""
    sheet = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    return {e["id"]: e["state"]["design"]["duty"]["value"] for e in sheet["streams"]
            if e.get("kind") == "energy" and "duty" in (e.get("state", {}).get("design") or {})}


def total(stream: dict) -> float:
    return sum(stream.values())


def plant(fresh: float, purge: float) -> dict:
    """The steady state for a fresh MMA flow (kg/h) and a purge fraction of the condensate."""
    rec = {"MMA": 0.0, "MA": 0.0}
    for _ in range(2000):
        s1 = {"MMA": fresh, "MA": 0.0}
        s21 = {"MMA": 0.0, "MA": fresh * MA_PER_MMA}
        s3 = {k: s1[k] + s21[k] + rec[k] for k in MON}
        s3.update(PMMA=0.0, PMA=0.0)

        def react(s, x):
            out = dict(s)
            out["MMA"] = s["MMA"] * (1 - x)
            out["MA"] = s["MA"] * (1 - x)
            out["PMMA"] = s["PMMA"] + s["MMA"] * x
            out["PMA"] = s["PMA"] + s["MA"] * x
            return out

        s4 = react(s3, X_R101)
        s5 = react(s4, X_R102)
        s7 = {k: s5[k] * VAP_V101 for k in MON}
        s8 = {k: s5[k] - s7[k] for k in MON}
        s8.update(PMMA=s5["PMMA"], PMA=s5["PMA"])
        s9 = {k: s8[k] * VAP_V102 for k in MON}
        s11 = {k: s8[k] - s9[k] for k in MON}
        s11.update(PMMA=s8["PMMA"], PMA=s8["PMA"])
        s16 = {k: s7[k] + s9[k] for k in MON}
        s18 = {k: s16[k] * VENT for k in MON}
        s19 = {k: s16[k] - s18[k] for k in MON}
        s20 = {k: s19[k] * purge for k in MON}
        new = {k: s19[k] - s20[k] for k in MON}
        if max(abs(new[k] - rec[k]) for k in MON) < 1e-9:
            rec = new
            break
        rec = new
    return {"S1": s1, "S21": s21, "S2": rec, "S3": s3, "S4": s4, "S5": s5, "S7": s7, "S8": s8,
            "S9": s9, "S11": s11, "S16": s16, "S18": s18, "S19": s19, "S20": s20}


def residuals(x):
    fresh, purge = x
    s = plant(fresh, purge)
    return [total(s["S11"]) - PELLETS_T_PER_A * 1000 / HOURS,
            total(s["S20"]) - PURGE_PER_PELLETS * total(s["S11"])]


def sensible(stream: dict, t1: float, t2: float) -> float:
    """kW to take a liquid stream (kg/h by component) from t1 to t2."""
    return sum(m * CPL[k] for k, m in stream.items()) * (t2 - t1) / 3600


def main() -> None:
    fresh, purge = fsolve(residuals, [7300.0, 0.037], xtol=1e-12)
    s = plant(fresh, purge)
    tot = {k: total(v) for k, v in s.items()}

    # M101: the reactor feed's temperature (constant liquid heat capacities).
    fresh_streams = {k: {c: s["S1"][c] + s["S21"][c] for c in MON} for k in ("F",)}["F"]
    c1 = sum(m * CPL[k] for k, m in fresh_streams.items())
    c2 = sum(m * CPL[k] for k, m in s["S2"].items())
    t3 = (c1 * T_FRESH + c2 * T_COND) / (c1 + c2)

    # Reactors (cross-check of core's conversion duty; heats of reaction at 298.15 K).
    dhr = {"MMA": 57800.0 / MW["MMA"], "MA": 78200.0 / MW["MA"]}  # kJ/kg converted, released
    def reactor(sin, sout, tin, tout):
        released = sum((sin[k] - sout[k]) * dhr[k] for k in MON) / 3600
        return released - sensible(sin, tin, 298.15) - sensible(sout, 298.15, tout)

    q1 = reactor(s["S3"], s["S4"], t3, T_R101)
    q2 = reactor(s["S4"], s["S5"], T_R101, T_R102)

    # Hot oil: the solution to the first vent's temperature, the melt on to the second's, the
    # monomer of each vent evaporated at its vent temperature, less the extruder work in the melt.
    heat_demand = (sensible(s["S5"], T_R102, T_V1) + sensible(s["S8"], T_V1, T_V2)
                   + sum(s["S7"][k] / MW[k] * hvap(k, T_V1) for k in MON) / 3600
                   + sum(s["S9"][k] / MW[k] * hvap(k, T_V2) for k in MON) / 3600)
    work_in_melt = SHAFT_TO_MELT * EXTRUDER_KW
    q3 = heat_demand - work_in_melt
    # E-103 (cross-check of DWSIM's): vapour (ideal gas) cooled to 313.15 K and condensed there.
    q4 = (sum(s["S7"][k] / MW[k] * (cp_gas_integral(k, T_COND, T_V1) + hvap(k, T_COND)) for k in MON)
          + sum(s["S9"][k] / MW[k] * (cp_gas_integral(k, T_COND, T_V2) + hvap(k, T_COND)) for k in MON)) / 3600
    # Strand bath: melt 543.15 -> 323.15 K plus the shaft work that ends in the bath.
    shaft = SHAFT_TO_BATH * (GEAR_PUMP_KW + CUTTER_AND_BATH_KW)
    q5 = sensible(s["S11"], T_PELLET, T_V2) + shaft

    print(f"fresh MMA S1 {fresh:.2f} kg/h, purge fraction {purge:.5f}")
    for k in ("S1", "S21", "S2", "S3", "S5", "S11", "S16", "S18", "S20"):
        comp = ", ".join(f"{c} {m:.3f}" for c, m in s[k].items())
        print(f"  {k}: {tot[k]:.2f} kg/h ({comp})")
    fresh_total = tot["S1"] + tot["S21"]
    print(f"fresh monomer per kg of pellets {fresh_total / tot['S11']:.4f} kg/kg "
          f"(MMA {tot['S1'] / tot['S11']:.4f}, MA {tot['S21'] / tot['S11']:.4f}); "
          f"residual monomer {1e6 * (s['S11']['MMA'] + s['S11']['MA']) / tot['S11']:.0f} ppm; "
          f"MA units in the polymer {100 * s['S11']['PMA'] / (s['S11']['PMA'] + s['S11']['PMMA']):.2f} wt%")
    print(f"T(S3) {t3:.2f} K")
    print(f"Q1 R101 {q1:.1f} kW, Q2 R102 {q2:.1f} kW (cross-check of core's conversion duty, not written)")
    print(f"Q3 E101 {q3:.1f} kW (demand {heat_demand:.1f} less {work_in_melt:.1f} kW of extruder work), "
          f"Q4 E103 {q4:.1f} kW (cross-check of DWSIM's), Q5 X301 {q5:.1f} kW (with {shaft:.1f} kW of shaft work)")
    print("vapour pressures, kPa: " + ", ".join(
        f"{k} {psat(k, t):.0f} at {t} K" for k in MON for t in (T_R101, T_R102)))
    adiabatic_rises(s)
    energy_closure(s, q1, q2, q3, q4, q5, work_in_melt, shaft)

    write_balance_output({"design": {
        "S3": {"temperature": round(t3, 2)},
        "Q3": {"duty": round(q3, 1)},
        "Q5": {"duty": round(q5, 1)},
    }})


def adiabatic_rises(s: dict) -> None:
    """Print the adiabatic temperature rises of D-010: the monomer left in S3, S4 and S5
    polymerising in the reactor's contents, with the polymer's heat capacity (D-006)."""
    for sid in ("S4", "S5"):
        st = s[sid]
        heat = sum(st[k] * (57800.0 / MW["MMA"] if k == "MMA" else 78200.0 / MW["MA"]) for k in MON)
        cp = sum(st[k] * CPL[k] for k in st)
        print(f"adiabatic rise if the monomer of {sid} polymerised: {heat / cp:.0f} K")


def energy_closure(s: dict, q1: float, q2: float, q3: float, q4: float, q5: float,
                   work_in_melt: float, shaft: float) -> None:
    """Print the plant's energy balance (liquids at 298.15 K the reference) and its residual."""
    duty = flowsheet_duties()
    power = sum(duty.get(p, 0.0) for p in ("P1", "P2", "P3", "P4", "P5")) or float("nan")
    reaction = sum((s["S3"][k] - s["S5"][k]) * (57800.0 / MW["MMA"] if k == "MMA" else 78200.0 / MW["MA"])
                   for k in MON) / 3600
    cooling = duty["Q1"] + duty["Q2"] + q4 + q5
    products = sensible(s["S11"], 298.15, T_PELLET) + sensible(s["S18"], 298.15, T_COND) \
        + sensible(s["S20"], 298.15, T_COND)
    inflow = power + q3 + reaction
    residual = inflow - cooling - products
    # P1 and P2 are inside core's Q1 and Q2; the rest of the power is a sink only where it was
    # credited to the melt (work_in_melt, in Q3) or the bath (shaft, in Q5).
    to_air = sum(duty.get(p, 0.0) for p in ("P3", "P4", "P5")) - work_in_melt - shaft
    print(f"energy balance: in {inflow:.1f} kW (power {power:.1f}, hot oil {q3:.1f}, "
          f"polymerisation {reaction:.1f}); out {cooling + products:.1f} kW (cooling water "
          f"{cooling:.1f}, products above 298.15 K {products:.1f}); residual {residual:.1f} kW = "
          f"power that ends in no modelled sink {to_air:.1f} kW (the extruder's remaining work, "
          f"drive losses, vacuum pumps, conveying); unexplained {residual - to_air:.1f} kW")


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
