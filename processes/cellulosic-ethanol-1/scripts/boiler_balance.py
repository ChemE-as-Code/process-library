"""Steam cycle of the residue boiler and turbogenerator of cellulosic-ethanol-1 (DESIGN.md D-012).

Balance script under the library's balance-output contract (ADR 0027): the flowsheet takes three
duties from it - the boiler's heat Q21, the condensing turbine's cooling duty Q20 and the net
electricity Q9. Run it with `cheme run scripts/boiler_balance.py` (chemicals, its IAPWS-95 water
properties and its TRC heat capacities are in cheme's interpreter); `BALANCE_OUTPUT=<file>`
writes the same numbers as JSON for the library's scripts/check_balance_scripts.py.

The plant has no fuel import and no electricity import: whatever the lignin cake and the biogas
carry has to raise the steam the process takes and drive the turbine that powers it. This script
closes that loop from the flowsheet's own streams instead of restating SRC-1's figures, and
fails (exit 1) when the fuel cannot do it:

  1. the fuel S49 gives a heating value;
  2. a flue-gas energy balance over the combustor and boiler gives the heat into the steam;
  3. that heat raises steam at 900 psig and 454 C from feed water at the deaerator;
  4. the turbine's two extractions are sized by what the plant actually takes: the pretreatment
     injection S5 at 13 atm, and at 9.5 atm the three reboilers Q10..Q12 plus the deaerator;
  5. what is left expands to the condenser and makes the power. The plant's own demand
     (Q1..Q8) comes off it; the rest is Q9, the net electricity.

Method and its assumptions (a concept check, not a boiler design):
- the fuel's elemental composition follows from the lumped formulas of process/materials.yaml
  and the composition of S49 that cheme process propagate calculated; the biogas CO2 and the
  moisture are inert, the ash is carried as ash;
- higher heating value of the dry, CO2-free fuel from the unified correlation of Channiwala and
  Parikh (2002), HHV/(MJ/kg) = 0.3491 C + 1.1783 H + 0.1005 S - 0.1034 O - 0.0151 N - 0.0211 A
  with the elements in mass % (SRC-5). It is a correlation over 225 fuels with an average
  absolute error of 1.45 %, used here because no standard enthalpy of formation is available
  for the lumped biomass components; it is NOT a measured heating value of this fuel;
- the boiler duty is HHV less the latent heat of every kilogram of water that leaves as vapour
  (the fuel's moisture and the water its hydrogen forms, 2.442 MJ/kg at 25 C, SRC-3), less the
  sensible heat of the flue gas S52 from 25 C to the stack temperature the flowsheet gives it
  (an ASSUMED 180 C; ideal-gas heat capacities of chemicals' TRC data, integrated), less an
  ASSUMED 2 % of the
  higher heating value for radiation, unburnt carbon and blowdown. No boiler efficiency is
  assumed: the efficiency this gives is printed and compared with SRC-1's 80 %, whose basis
  (higher or lower heating value) the report does not state;
- steam and water enthalpies from IAPWS-95 (`chemicals.iapws`, SRC-3). The boiler feed water is
  saturated liquid at the 9.5 atm header, the deaerator SRC-1 runs at its low-pressure level:
  SRC-1's own pair of figures (234 784 kg/h of steam for QBOILER = 144.629 Gcal/h) implies
  2.579 MJ/kg and so feed water near 172 C, which is that deaerator;
- the turbine: isentropic efficiency 0.80 per stage (ASSUMED) and the generator 85 % (SRC-1
  Section 3.8.2); the condenser at 0.1 atm (ASSUMED). Make-up water for the injected steam
  enters at an ASSUMED 25 C. Blowdown and the feed pump are not deducted.

What the result is NOT: SRC-1 states 41 324 kW generated and 12 797 kW exported from
234 784 kg/h of steam. This flowsheet's fuel is smaller than SRC-1's (SRC-1 also burns the
sludge of its wastewater plant, which this model does not produce: every digested organic is
oxidised), and the turbine efficiency here is an assumption, so the generation and the export
come out lower. The figures the flowsheet declares are the ones below, not SRC-1's; the
difference is DESIGN.md D-012 and L-7.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import yaml
from chemicals.heat_capacity import TRC_gas_data, TRCCp
from chemicals.iapws import iapws95_properties, iapws95_Tsat

ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Ca": 40.078}
INERT = {"CO2B", "N2", "O2", "H2O"}          # not fuel in the correlation's basis
LATENT_25C = 2.442                            # MJ per kg of water, 25 C (SRC-3)

P_STEAM = 900 * 6894.757 + 101325.0           # 900 psig, Pa(a) (SRC-1 Section 3.8.2)
T_STEAM = 454 + 273.15                        # SRC-1 Section 3.8.2
P_HP = 13 * 101325.0                          # first extraction, 175 psig (SRC-1)
P_LP = 9.5 * 101325.0                         # second extraction, 125 psig (SRC-1)
P_COND = 0.1 * 101325.0                       # ASSUMED condenser pressure
ETA_TURBINE = 0.80                            # isentropic efficiency per stage, ASSUMED
ETA_GENERATOR = 0.85                          # SRC-1 Section 3.8.2
LOSS_FRACTION = 0.02                          # ASSUMED radiation, unburnt and blowdown losses
T_MAKEUP = 298.15                             # ASSUMED make-up water temperature

#: CAS of the flue-gas components, for the TRC ideal-gas heat capacities
FLUE_CAS = {"N2": "7727-37-9", "O2": "7782-44-7", "CO2B": "124-38-9", "H2O": "7732-18-5"}

#: SRC-1's stated figures (NREL/TP-5100-47764, Section 3.8.2, Appendix C), for the comparison
SRC1 = {
    "boiler_heat_MW": 144.629 * 1.163,        # QBOILER, Gcal/h -> MW
    "efficiency": 0.80,                       # basis not stated in the report
    "steam_kg_h": 234784.0,                   # 454 C, 900 psig
    "generated_kW": 41324.0,
    "used_kW": 28527.0,
    "export_kW": 12797.0,
    "extract_hp_fraction": 0.12,              # at 175 psig (13 atm)
    "extract_lp_fraction": 0.35,              # at 125 psig (9.5 atm)
}

POWER_STREAMS = ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8")
REBOILER_STREAMS = ("Q10", "Q11", "Q12")


# --- the flowsheet ---------------------------------------------------------------------------

def elements(formula: str) -> dict[str, float]:
    """Atom counts of a formula such as C6H10O5 or CaO."""
    out: dict[str, float] = {}
    for symbol, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        if symbol:
            out[symbol] = out.get(symbol, 0.0) + (float(count) if count else 1.0)
    return out


def stream(flowsheet: dict, sid: str) -> dict:
    for s in flowsheet["streams"]:
        if s["id"] == sid:
            return s
    raise SystemExit(f"stream {sid} not in process/flowsheet.yaml")


def mass_flows(flowsheet: dict, molar_mass: dict[str, float], sid: str) -> dict[str, float]:
    """Component mass flows (kg/h) of a stream from its flow and composition."""
    state = stream(flowsheet, sid)["state"]["design"]
    total = float(state["flow"]["value"])
    comp = state["composition"]
    basis, values = comp["basis"], comp["values"]
    if basis == "mass_fraction":
        return {k: total * float(v) for k, v in values.items() if float(v) > 0}
    if basis != "mole_fraction":
        raise SystemExit(f"{sid}: composition basis {basis} not handled")
    masses = {k: float(v) * molar_mass[k] for k, v in values.items() if float(v) > 0}
    scale = total / sum(masses.values())
    return {k: v * scale for k, v in masses.items()}


def duty(flowsheet: dict, qid: str) -> float:
    """Duty of an energy stream, kW."""
    return float(stream(flowsheet, qid)["state"]["design"]["duty"]["value"])


# --- water and steam -------------------------------------------------------------------------

def h_water(T: float, P: float) -> float:
    """Specific enthalpy of water, J/kg (IAPWS-95)."""
    return iapws95_properties(T, P)[3]


def s_water(T: float, P: float) -> float:
    """Specific entropy of water, J/(kg K) (IAPWS-95)."""
    return iapws95_properties(T, P)[2]


def saturation(P: float) -> tuple[float, float, float, float, float]:
    """Saturation temperature and the liquid and vapour enthalpy and entropy at a pressure."""
    T = iapws95_Tsat(P)
    liquid = iapws95_properties(T - 0.01, P)
    vapour = iapws95_properties(T + 0.01, P)
    return T, liquid[3], vapour[3], liquid[2], vapour[2]


def h_at_entropy(P: float, s: float) -> float:
    """Enthalpy of water at a pressure and an entropy, J/kg: the isentropic end point,
    two-phase where the entropy falls inside the saturation envelope."""
    Tsat, hf, hg, sf, sg = saturation(P)
    if s <= sf:
        return hf
    if s < sg:
        return hf + (s - sf) / (sg - sf) * (hg - hf)
    lo, hi = Tsat + 0.01, 1200.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if s_water(mid, P) < s:
            lo = mid
        else:
            hi = mid
    return h_water(0.5 * (lo + hi), P)


def T_at_enthalpy(P: float, h: float) -> float:
    """Temperature of superheated steam at a pressure and an enthalpy, K."""
    lo, hi = iapws95_Tsat(P) + 0.01, 1200.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if h_water(mid, P) < h:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# --- the flue gas ----------------------------------------------------------------------------

def stack_temperature(flowsheet: dict) -> float:
    """The temperature the flue gas S52 leaves at, K (the flowsheet's ASSUMED value)."""
    return float(stream(flowsheet, "S52")["state"]["design"]["temperature"]["value"])


def mean_cp(cas: str, T_from: float, T_to: float, steps: int = 40) -> float:
    """Mean ideal-gas heat capacity between two temperatures, J/(mol K) (TRC data)."""
    row = TRC_gas_data.loc[cas]
    coeffs = tuple(row[c] for c in ("a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7"))
    width = (T_to - T_from) / steps
    total = 0.0
    for i in range(steps):                                   # midpoint rule
        total += TRCCp(T_from + (i + 0.5) * width, *coeffs) * width
    return total / (T_to - T_from)


def flue_sensible_heat(flue: dict[str, float], molar_mass: dict[str, float],
                       T_stack: float) -> float:
    """Sensible heat the flue gas carries from 25 C to the stack temperature, MW."""
    total = 0.0
    for comp, kg_h in flue.items():
        cas = FLUE_CAS.get(comp)
        if cas is None:                                      # ash and trace solids: negligible
            continue
        cp = mean_cp(cas, 298.15, T_stack)                   # J/(mol K)
        kmol_h = kg_h / molar_mass[comp]                     # molar masses are g/mol
        total += kmol_h * cp * (T_stack - 298.15)            # kJ/h
    return total / 3.6e6


# --- the cycle -------------------------------------------------------------------------------

def solve(here: Path) -> dict:
    """The fuel, the boiler and the turbine of the design case. Every number this script
    publishes is in the dict it returns."""
    flowsheet = yaml.safe_load((here / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((here / "process" / "materials.yaml").read_text(encoding="utf-8"))
    formula = {c["id"]: c["formula"] for c in materials["components"]}
    molar_mass = {c["id"]: float(c["molar_mass"]) for c in materials["components"]}

    # 1. the fuel
    fuel = mass_flows(flowsheet, molar_mass, "S49")
    fuel_total = sum(fuel.values())
    moisture = fuel.get("H2O", 0.0)
    inert_co2 = fuel.get("CO2B", 0.0)
    burnable = {k: v for k, v in fuel.items() if k not in INERT}
    m_dry = sum(burnable.values())
    el: dict[str, float] = {}
    for comp, kg in burnable.items():
        for symbol, n in elements(formula[comp]).items():
            el[symbol] = el.get(symbol, 0.0) + kg * n * ATOMIC[symbol] / molar_mass[comp]
    ash = burnable.get("ASH", 0.0)
    pct = {s: 100.0 * v / m_dry for s, v in el.items()}
    ash_pct = 100.0 * ash / m_dry
    pct.pop("Ca", None)                                      # the ash is carried as ash
    pct["O"] -= 100.0 * ash * ATOMIC["O"] / molar_mass["ASH"] / m_dry
    hhv_dry = (0.3491 * pct.get("C", 0.0) + 1.1783 * pct.get("H", 0.0)
               + 0.1005 * pct.get("S", 0.0) - 0.1034 * pct.get("O", 0.0)
               - 0.0151 * pct.get("N", 0.0) - 0.0211 * ash_pct)        # MJ/kg of dry fuel
    water_formed = el.get("H", 0.0) * molar_mass["H2O"] / (2 * ATOMIC["H"])
    q_hhv = hhv_dry * m_dry / 3600.0                                   # MW
    q_latent = LATENT_25C * (water_formed + moisture) / 3600.0         # MW
    q_lhv = q_hhv - q_latent

    # 2. the boiler, from the flue gas it sends up the stack
    flue = mass_flows(flowsheet, molar_mass, "S52")
    T_stack = stack_temperature(flowsheet)
    q_stack = flue_sensible_heat(flue, molar_mass, T_stack)
    q_losses = LOSS_FRACTION * q_hhv
    q_boiler = q_lhv - q_stack - q_losses

    # 3. the steam it raises, from feed water at the deaerator (saturated at the LP header)
    h_steam = h_water(T_STEAM, P_STEAM)
    T_lp, hf_lp, _, _, _ = saturation(P_LP)
    T_cond, hf_cond, _, _, _ = saturation(P_COND)
    steam = q_boiler * 3.6e9 / (h_steam - hf_lp)                       # kg/h

    # 4. the two extractions, sized by what the plant takes
    s0 = s_water(T_STEAM, P_STEAM)
    h_hp = h_steam - ETA_TURBINE * (h_steam - h_at_entropy(P_HP, s0))
    T_hp = T_at_enthalpy(P_HP, h_hp)
    h_lp = h_hp - ETA_TURBINE * (h_hp - h_at_entropy(P_LP, s_water(T_hp, P_HP)))
    T_lp_steam = T_at_enthalpy(P_LP, h_lp)
    h_exhaust = h_lp - ETA_TURBINE * (h_lp - h_at_entropy(P_COND, s_water(T_lp_steam, P_LP)))

    m_hp = float(stream(flowsheet, "S5")["state"]["design"]["flow"]["value"])
    q_reboilers = sum(duty(flowsheet, q) for q in REBOILER_STREAMS)
    m_reboilers = q_reboilers * 3.6e6 / (h_lp - hf_lp)                 # kg/h
    # the deaerator lifts the returning condensate and the make-up to saturation at 9.5 atm
    h_makeup = h_water(T_MAKEUP, P_LP)
    m_condensing = (steam - m_hp - m_reboilers
                    - (m_hp * (hf_lp - h_makeup)) / (h_lp - hf_lp)) \
        / (1.0 + (hf_lp - hf_cond) / (h_lp - hf_lp))
    m_deaerator = steam - m_hp - m_reboilers - m_condensing

    # 5. the power
    shaft = (steam * (h_steam - h_hp)
             + (steam - m_hp) * (h_hp - h_lp)
             + m_condensing * (h_lp - h_exhaust)) / 3.6e6              # kW
    generated = ETA_GENERATOR * shaft
    used = sum(duty(flowsheet, q) for q in POWER_STREAMS)
    net = generated - used
    condenser = m_condensing * (h_exhaust - hf_cond) / 3.6e6           # kW

    return {
        "fuel_kg_h": fuel_total, "moisture_kg_h": moisture, "inert_co2_kg_h": inert_co2,
        "dry_kg_h": m_dry, "ash_pct": ash_pct, "elements_pct": pct,
        "hhv_dry_MJ_kg": hhv_dry, "lhv_as_fired_MJ_kg": q_lhv * 3600.0 / fuel_total,
        "q_hhv_MW": q_hhv, "q_lhv_MW": q_lhv, "q_stack_MW": q_stack, "q_losses_MW": q_losses,
        "T_stack_C": T_stack - 273.15,
        "q_boiler_MW": q_boiler, "efficiency_hhv": q_boiler / q_hhv,
        "efficiency_lhv": q_boiler / q_lhv,
        "flue_kg_h": sum(flue.values()),
        "steam_kg_h": steam, "hf_lp_kJ_kg": hf_lp / 1e3, "T_deaerator_C": T_lp - 273.15,
        "T_hp_C": T_hp - 273.15, "T_lp_C": T_lp_steam - 273.15, "T_cond_C": T_cond - 273.15,
        "m_hp_kg_h": m_hp, "m_reboilers_kg_h": m_reboilers,
        "m_deaerator_kg_h": m_deaerator, "m_condensing_kg_h": m_condensing,
        "q_reboilers_kW": q_reboilers,
        "extract_hp_fraction": m_hp / steam,
        "extract_lp_fraction": (m_reboilers + m_deaerator) / steam,
        "shaft_kW": shaft, "generated_kW": generated, "used_kW": used, "net_kW": net,
        "condenser_kW": condenser,
        "declared_net_kW": duty(flowsheet, "Q9"),
        "declared_condenser_kW": duty(flowsheet, "Q20"),
        "declared_boiler_kW": duty(flowsheet, "Q21"),
    }


def failures(r: dict) -> list[str]:
    """Why this steam cycle does not stand up, empty when it does: the fuel must cover the
    process steam and the plant's own power, and the flowsheet must declare what the cycle
    gives it."""
    out = []
    if r["m_condensing_kg_h"] <= 0.0:
        out.append(
            f"the boiler raises {r['steam_kg_h']:.0f} kg/h, less than the "
            f"{r['m_hp_kg_h'] + r['m_reboilers_kg_h'] + r['m_deaerator_kg_h']:.0f} kg/h the "
            "pretreatment injection, the reboilers and the deaerator take: the process steam is "
            "not covered")
    if r["net_kW"] < 0.0:
        out.append(
            f"the turbogenerator makes {r['generated_kW']:.0f} kW, less than the "
            f"{r['used_kW']:.0f} kW the plant uses: it would have to import "
            f"{-r['net_kW']:.0f} kW, which this flowsheet has no feed for")
    for q, modelled, declared in (("Q9", r["net_kW"], r["declared_net_kW"]),
                                  ("Q20", r["condenser_kW"], r["declared_condenser_kW"]),
                                  ("Q21", 1e3 * r["q_boiler_MW"], r["declared_boiler_kW"])):
        if abs(declared - modelled) > 1.0 + 0.005 * abs(modelled):
            out.append(f"{q}: the flowsheet declares {declared:.0f} kW, this script gives "
                       f"{modelled:.0f} kW")
    return out


def write_balance_output(cases: dict) -> None:
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (its ADR 0027): case -> stream id -> quantity,
    in the flowsheet's units. The library's scripts/check_balance_scripts.py re-runs this script
    and compares them with process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1",
               "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> int:
    r = solve(Path(__file__).resolve().parent.parent)
    write_balance_output({"design": {"Q9": {"duty": r["net_kW"]},
                                     "Q20": {"duty": r["condenser_kW"]},
                                     "Q21": {"duty": 1e3 * r["q_boiler_MW"]}}})

    print("Fuel to the combustor (stream S49)")
    print(f"  as fired                     {r['fuel_kg_h']:12.0f} kg/h")
    print(f"  moisture                     {r['moisture_kg_h']:12.0f} kg/h "
          f"({100 * r['moisture_kg_h'] / r['fuel_kg_h']:.1f} wt%)")
    print(f"  inert CO2 of the biogas      {r['inert_co2_kg_h']:12.0f} kg/h")
    print(f"  dry combustible with ash     {r['dry_kg_h']:12.0f} kg/h, ash {r['ash_pct']:.1f} wt%")
    print("  elements of the dry fuel, wt%: "
          + ", ".join(f"{s} {v:.2f}" for s, v in sorted(r["elements_pct"].items()) if v > 0.005))
    print(f"  HHV (Channiwala-Parikh)      {r['hhv_dry_MJ_kg']:12.2f} MJ/kg dry")
    print(f"  LHV as fired                 {r['lhv_as_fired_MJ_kg']:12.2f} MJ/kg")

    print(f"\n1. Combustor and boiler (flue-gas balance, stack at the flowsheet's ASSUMED "
          f"{r['T_stack_C']:.0f} C)")
    print(f"  higher heating value in      {r['q_hhv_MW']:12.1f} MW")
    print(f"  water vapour up the stack   -{r['q_hhv_MW'] - r['q_lhv_MW']:12.1f} MW")
    print(f"  flue gas sensible heat      -{r['q_stack_MW']:12.1f} MW "
          f"({r['flue_kg_h']:.0f} kg/h to {r['T_stack_C']:.0f} C)")
    print(f"  radiation, unburnt, blowdown-{r['q_losses_MW']:12.1f} MW (ASSUMED 2 % of the HHV)")
    print(f"  heat into the steam          {r['q_boiler_MW']:12.1f} MW "
          f"= {r['q_boiler_MW'] / 1.163:.1f} Gcal/h")
    print(f"  efficiency                   {100 * r['efficiency_hhv']:12.1f} % of the HHV, "
          f"{100 * r['efficiency_lhv']:.1f} % of the LHV (SRC-1 states 80 %, basis not given)")
    print(f"  SRC-1 QBOILER                {SRC1['boiler_heat_MW']:12.1f} MW "
          f"({100 * (r['q_boiler_MW'] / SRC1['boiler_heat_MW'] - 1):+.1f} %)")

    print(f"\n2. Steam raised (454 C, 900 psig, feed water saturated at the "
          f"{r['T_deaerator_C']:.0f} C deaerator, {r['hf_lp_kJ_kg']:.0f} kJ/kg)")
    print(f"  model                        {r['steam_kg_h']:12.0f} kg/h")
    print(f"  SRC-1                        {SRC1['steam_kg_h']:12.0f} kg/h "
          f"({100 * (r['steam_kg_h'] / SRC1['steam_kg_h'] - 1):+.1f} %)")

    print("\n3. What the plant takes from the turbine")
    print(f"  13 atm, {r['T_hp_C']:.0f} C, to pretreatment (S5) "
          f"{r['m_hp_kg_h']:12.0f} kg/h = {100 * r['extract_hp_fraction']:.1f} % of the steam "
          f"(SRC-1 designs for {100 * SRC1['extract_hp_fraction']:.0f} %)")
    print(f"  9.5 atm, {r['T_lp_C']:.0f} C, three reboilers ({r['q_reboilers_kW']:.0f} kW) "
          f"{r['m_reboilers_kg_h']:12.0f} kg/h")
    print(f"  9.5 atm, the deaerator                        {r['m_deaerator_kg_h']:12.0f} kg/h")
    print(f"  the two together             {100 * r['extract_lp_fraction']:12.1f} % of the steam "
          f"(SRC-1 designs for {100 * SRC1['extract_lp_fraction']:.0f} %)")
    print(f"  left to the condenser        {r['m_condensing_kg_h']:12.0f} kg/h "
          f"-> {r['condenser_kW']:.0f} kW to cooling water (Q20)")

    print("\n4. Power")
    print(f"  shaft work                   {r['shaft_kW']:12.0f} kW")
    print(f"  at 85 % generator efficiency {r['generated_kW']:12.0f} kW "
          f"(SRC-1 {SRC1['generated_kW']:.0f} kW, "
          f"{100 * (r['generated_kW'] / SRC1['generated_kW'] - 1):+.1f} %)")
    print(f"  used by the areas (Q1..Q8)   {r['used_kW']:12.0f} kW "
          f"(SRC-1 {SRC1['used_kW']:.0f} kW)")
    print(f"  net to the grid (Q9)         {r['net_kW']:12.0f} kW "
          f"(SRC-1 {SRC1['export_kW']:.0f} kW, "
          f"{100 * (r['net_kW'] / SRC1['export_kW'] - 1):+.1f} %)")
    print(f"  the flowsheet declares       {r['declared_net_kW']:12.0f} kW for Q9, "
          f"{r['declared_condenser_kW']:.0f} kW for Q20 and "
          f"{r['declared_boiler_kW']:.0f} kW for Q21")

    problems = failures(r)
    if problems:
        print("\nFAIL")
        for text in problems:
            print(f"  - {text}")
        return 1
    print("\nOK: the fuel covers the process steam and the plant's own power, and the flowsheet "
          "declares what is left.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
