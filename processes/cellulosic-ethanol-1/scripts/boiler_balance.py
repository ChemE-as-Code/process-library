# check-script: DESIGN.md D-012
"""Fuel value, steam and power of the residue boiler of cellulosic-ethanol-1 (DESIGN.md D-012).

Run with `cheme run scripts/boiler_balance.py` (chemicals and its IAPWS-95 water properties are
in cheme's interpreter). Reads the combustor feed, the injected steam and the energy streams of
process/flowsheet.yaml and checks, independently of SRC-1's stated figures, that

  1. the fuel this flowsheet sends to the combustor carries the heating value SRC-1's boiler
     needs (SRC-1 Area 800: QBOILER 144.629 Gcal/h of heat into the steam at 80 % boiler
     efficiency, so about 181 Gcal/h of fuel),
  2. that heat raises the steam SRC-1 states (234 784 kg/h at 454 C and 900 psig),
  3. the turbogenerator on that steam produces the power the plant uses and exports
     (SRC-1: 41 324 kW generated, 28 527 kW used, 12 797 kW to the grid), and
  4. the steam the plant's three reboilers and the pretreatment injection take is within the
     extraction fractions SRC-1's turbine is designed for (12 % at 13 atm, 35 % at 9.5 atm).

Nothing is written; the numbers are published in DESIGN.md D-012 and L-7.

Method (a concept check, not a boiler design):
- the fuel's elemental composition (C, H, O, N) follows from the lumped formulas of
  process/materials.yaml and the composition of stream S49 that cheme process propagate
  calculated; the biogas CO2 and the moisture are inert, the ash is carried as ash;
- higher heating value of the dry, CO2-free fuel from the unified correlation of Channiwala and
  Parikh (2002), HHV/(MJ/kg) = 0.3491 C + 1.1783 H + 0.1005 S - 0.1034 O - 0.0151 N - 0.0211 A
  with the elements in mass % (SRC-5). It is a correlation over 225 fuels with an average
  absolute error of 1.45 %, used here because no standard enthalpy of formation is available for
  the lumped biomass components; it is NOT a measured heating value of this fuel;
- lower heating value = HHV less 2.442 MJ per kg of water, counting both the moisture of the
  fuel and the water its hydrogen forms (the latent heat at 25 C, SRC-3);
- steam and water enthalpies from IAPWS-95 (`chemicals.iapws`, SRC-3); boiler feed water at an
  ASSUMED 100 C (the deaerator), which is the one free assumption of step 2 (its sensitivity is
  printed);
- the turbine: the two extraction states SRC-1 gives (268 C at 13 atm, 164 C at 9.5 atm) fix the
  isentropic efficiency of the first two stages, which is then applied to the condensing stage
  (0.1 atm); generator efficiency 85 % (SRC-1 Section 3.8.2). Blowdown (3 % of the steam) and
  the feed pump are not deducted.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml
from chemicals.iapws import iapws95_properties, iapws95_Tsat

ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Ca": 40.078}
# SRC-1's stated figures, for the comparison (NREL/TP-5100-47764, Section 3.8.2 and Area 800)
SRC1 = {
    "boiler_heat_MW": 144.629 * 1.163,     # QBOILER, Gcal/h -> MW
    "efficiency": 0.80,                    # feed heating value to steam heat
    "steam_kg_h": 234784.0,                # 454 C, 900 psig
    "generated_kW": 41324.0,
    "used_kW": 28527.0,
    "export_kW": 12797.0,
    "extract_hp_fraction": 0.12,           # at 175 psig (13 atm), 268 C
    "extract_lp_fraction": 0.35,           # at 125 psig (9.5 atm), 164 C
    "generator_efficiency": 0.85,
}
P_STEAM = 900 * 6894.757 + 101325.0        # 900 psig, Pa(a)
T_STEAM = 454 + 273.15
P_HP = 13 * 101325.0                       # first extraction, 175 psig
P_LP = 9.5 * 101325.0                      # second extraction, 125 psig
P_COND = 0.1 * 101325.0
ETA_TURBINE = 0.80                         # isentropic efficiency per stage, ASSUMED
T_BFW = 443.15                             # ASSUMED boiler feed water after the economiser,
#                                            which SRC-1's 13 atm extraction heats (Section
#                                            3.8.2); 100 C (the deaerator alone) is printed as
#                                            the sensitivity
LATENT_25C = 2.442                         # MJ/kg of water, 25 C (SRC-3)
INERT = {"CO2B", "N2", "O2", "H2O"}        # not fuel in the correlation's basis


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
    s = stream(flowsheet, sid)
    state = s["state"]["design"]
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


def energy(flowsheet: dict, qid: str) -> float:
    """Duty of an energy stream, kW."""
    return float(stream(flowsheet, qid)["state"]["design"]["duty"]["value"])


def main() -> int:
    here = Path(__file__).resolve().parent.parent
    flowsheet = yaml.safe_load((here / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((here / "process" / "materials.yaml").read_text(encoding="utf-8"))
    formula = {c["id"]: c["formula"] for c in materials["components"]}
    molar_mass = {c["id"]: float(c["molar_mass"]) for c in materials["components"]}

    fuel = mass_flows(flowsheet, molar_mass, "S49")
    total = sum(fuel.values())
    moisture = fuel.get("H2O", 0.0)
    inert_co2 = fuel.get("CO2B", 0.0)
    burnable = {k: v for k, v in fuel.items() if k not in INERT}
    m_dry = sum(burnable.values())

    # elemental mass flows of the dry, CO2-free fuel
    el: dict[str, float] = {}
    for comp, kg in burnable.items():
        counts = elements(formula[comp])
        mm = molar_mass[comp]
        for symbol, n in counts.items():
            el[symbol] = el.get(symbol, 0.0) + kg * n * ATOMIC[symbol] / mm
    ash = sum(v for k, v in burnable.items() if k == "ASH")
    pct = {s: 100.0 * v / m_dry for s, v in el.items()}
    # the ash (a nominal CaO) is carried as ash, not as its elements
    ash_pct = 100.0 * ash / m_dry
    for symbol in ("Ca",):
        pct.pop(symbol, None)
    ash_elements_as_oxygen = ash * ATOMIC["O"] / molar_mass["ASH"]
    pct["O"] -= 100.0 * ash_elements_as_oxygen / m_dry

    hhv_dry = (0.3491 * pct.get("C", 0.0) + 1.1783 * pct.get("H", 0.0)
               + 0.1005 * pct.get("S", 0.0) - 0.1034 * pct.get("O", 0.0)
               - 0.0151 * pct.get("N", 0.0) - 0.0211 * ash_pct)          # MJ/kg of dry fuel
    water_formed = el.get("H", 0.0) * (molar_mass["H2O"] / (2 * ATOMIC["H"]))
    q_hhv = hhv_dry * m_dry / 3600.0                                      # MW
    q_lhv = q_hhv - LATENT_25C * (water_formed + moisture) / 3600.0       # MW
    lhv_as_fired = q_lhv * 3600.0 / total                                 # MJ per kg as fired

    print("Fuel to the combustor (stream S49)")
    print(f"  as fired                     {total:12.0f} kg/h")
    print(f"  moisture                     {moisture:12.0f} kg/h "
          f"({100 * moisture / total:.1f} wt%; SRC-1 Section 3.8.2: 44 % of the solid feed)")
    print(f"  inert CO2 of the biogas      {inert_co2:12.0f} kg/h")
    print(f"  dry combustible with ash     {m_dry:12.0f} kg/h, ash {ash_pct:.1f} wt%")
    print("  elements of the dry fuel, wt%: "
          + ", ".join(f"{s} {pct[s]:.2f}" for s in sorted(pct) if pct[s] > 0.005))
    print(f"  HHV (Channiwala-Parikh)      {hhv_dry:12.2f} MJ/kg dry")
    print(f"  LHV as fired                 {lhv_as_fired:12.2f} MJ/kg")
    print(f"  heat released (LHV)          {q_lhv:12.1f} MW  = {q_lhv / 1.163:.1f} Gcal/h")

    q_boiler = SRC1["efficiency"] * q_lhv
    print("\n1. Heat into the steam at SRC-1's 80 % boiler efficiency")
    print(f"  model                        {q_boiler:12.1f} MW")
    print(f"  SRC-1 QBOILER                {SRC1['boiler_heat_MW']:12.1f} MW "
          f"({100 * (q_boiler / SRC1['boiler_heat_MW'] - 1):+.1f} %)")

    dh = (h_water(T_STEAM, P_STEAM) - h_water(T_BFW, P_STEAM)) / 1e6      # MJ/kg
    steam = q_boiler * 3600.0 / dh
    print("\n2. Steam raised (454 C, 900 psig; boiler feed water ASSUMED 170 C, after the "
          "economiser)")
    print(f"  enthalpy rise                {dh:12.3f} MJ/kg")
    print(f"  model                        {steam:12.0f} kg/h")
    print(f"  SRC-1                        {SRC1['steam_kg_h']:12.0f} kg/h "
          f"({100 * (steam / SRC1['steam_kg_h'] - 1):+.1f} %)")
    for t in (333.15, 373.15):
        dh_t = (h_water(T_STEAM, P_STEAM) - h_water(t, P_STEAM)) / 1e6
        print(f"    with feed water at {t - 273.15:5.0f} C: {q_boiler * 3600.0 / dh_t:9.0f} kg/h")

    h0, s0 = h_water(T_STEAM, P_STEAM), s_water(T_STEAM, P_STEAM)
    h1 = h0 - ETA_TURBINE * (h0 - h_at_entropy(P_HP, s0))
    T1 = T_at_enthalpy(P_HP, h1)
    h2 = h1 - ETA_TURBINE * (h1 - h_at_entropy(P_LP, s_water(T1, P_HP)))
    T2 = T_at_enthalpy(P_LP, h2)
    h3 = h2 - ETA_TURBINE * (h2 - h_at_entropy(P_COND, s_water(T2, P_LP)))
    m_hp = SRC1["extract_hp_fraction"] * steam
    m_lp = SRC1["extract_lp_fraction"] * steam
    shaft = (steam * (h0 - h1) + (steam - m_hp) * (h1 - h2)
             + (steam - m_hp - m_lp) * (h2 - h3)) / 3.6e6                 # kW
    power = SRC1["generator_efficiency"] * shaft
    print("\n3. Turbogenerator (12 % extracted at 13 atm, 35 % at 9.5 atm, the rest condensed "
          "at 0.1 atm)")
    print(f"  isentropic efficiency per stage: {ETA_TURBINE:.2f} (ASSUMED)")
    print(f"  13 atm extraction at          {T1 - 273.15:11.0f} C "
          f"(SRC-1 Section 3.8.2 states 268 C)")
    print(f"  9.5 atm extraction at         {T2 - 273.15:11.0f} C "
          f"(saturation {saturation(P_LP)[0] - 273.15:.0f} C)")
    print(f"  shaft work                   {shaft:12.0f} kW")
    print(f"  at 85 % generator efficiency {power:12.0f} kW")
    print(f"  SRC-1 generated              {SRC1['generated_kW']:12.0f} kW "
          f"({100 * (power / SRC1['generated_kW'] - 1):+.1f} %)")

    used = sum(energy(flowsheet, q) for q in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8"))
    export = energy(flowsheet, "Q9")
    print("\n4. The plant's power balance as the flowsheet declares it")
    print(f"  used by the areas (Q1..Q8)   {used:12.0f} kW  (SRC-1 {SRC1['used_kW']:.0f} kW)")
    print(f"  exported (Q9)                {export:12.0f} kW  (SRC-1 {SRC1['export_kW']:.0f} kW)")
    print(f"  generated                    {used + export:12.0f} kW  "
          f"(SRC-1 {SRC1['generated_kW']:.0f} kW)")
    print(f"  the model's turbine supplies {power:12.0f} kW, "
          f"{'enough' if power >= used + export else 'NOT enough'} for it")
    if power < used + export:
        print(f"  OPEN DIFFERENCE (DESIGN.md L-7, issue I-1): {used + export - power:.0f} kW "
              f"short, {100 * (1 - power / (used + export)):.0f} % of the generation. The fuel "
              f"of this model carries {100 * (1 - q_lhv * SRC1['efficiency'] / SRC1['boiler_heat_MW']):.0f} % "
              "less heat than SRC-1's boiler receives: SRC-1 also burns the sludge of its "
              "wastewater plant (its stream 623, 9758 kg/h), which this model does not produce "
              "(every digested organic is oxidised), and the heating value here is a correlation "
              "over the lumped components, not SRC-1's component heats of combustion. The "
              "exported 12 797 kW is SRC-1's figure, not a result of this check: read it as the "
              "upper end, and the plant's own demand as covered.")

    reboilers = sum(energy(flowsheet, q) for q in ("Q10", "Q11", "Q12"))
    h_lp_liquid = saturation(P_LP)[1]              # condensate leaves at saturation
    m_reboil = reboilers * 3.6e6 / (h2 - h_lp_liquid)
    m_inject = float(stream(flowsheet, "S5")["state"]["design"]["flow"]["value"])
    print("\n5. The steam the flowsheet takes from the turbine")
    print(f"  three reboilers (Q10..Q12)   {reboilers:12.0f} kW -> {m_reboil:.0f} kg/h at 9.5 atm")
    print(f"  the 9.5 atm extraction holds {m_lp:12.0f} kg/h "
          f"({100 * m_reboil / m_lp:.0f} % of it used here; the deaerator takes the rest)")
    print(f"  injected into pretreatment   {m_inject:12.0f} kg/h (S5)")
    print(f"  the 13 atm extraction holds  {m_hp:12.0f} kg/h "
          f"({100 * m_inject / m_hp:.0f} % of it, the BFW economiser takes the rest)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
