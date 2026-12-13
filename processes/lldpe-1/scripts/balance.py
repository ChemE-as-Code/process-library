"""What neither propagate nor DWSIM calculates in the LLDPE gas-phase plant (DESIGN.md D-005, D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml (six
design specifications, the cycle gas recycle torn at S14, the bed R101 and the flare R401 as
conversion steps, the separators with their splits); `cheme process simulate --fill` solves the
cycle gas loop, the recovery and the vent recovery in DWSIM with Peng-Robinson. This script
reads those streams and gives:

- the bed's heat balance on Peng-Robinson enthalpies (thermo): the reactor feed S14 (gas and
  condensed liquid at the temperature DWSIM gives) against the bed outlet gas at 358.15 K and the
  polymer, plus the polymerisation heat at 298.15 K. The bed is adiabatic (the cycle gas takes
  the heat), so the residual is the check of the conversion per pass in
  process/reactions.yaml (D-004). It is printed, not written to the flowsheet;
- the chiller's compressor power P6 from the chilled glycol duty Q4 of DWSIM over an ASSUMED
  coefficient of performance;
- the extruder's motor energy P8 from the polymer's enthalpy rise to the die (solid heat
  capacity, heat of fusion, melt heat capacity), the pellet water cooler Q5 and the silos' P9;
- the flare gas's temperature S44 and the flue gas's adiabatic flame temperature S45 on the
  ideal-gas data of materials.yaml;
- the number-average degree of polymerisation and molar mass (units and mass over chain-end
  hydrogen), a check of the conversions in process/reactions.yaml (D-005).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618
CAS = {"C2H4": "74-85-1", "C2H6": "74-84-0", "H2": "1333-74-0", "N2": "7727-37-9",
       "C6H12": "592-41-6", "IC5": "78-78-4"}
POLYMER = ("PEU", "PHU", "HEND")

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
COP_CHILLER = 3.0  # coefficient of performance of the glycol chiller, ASSUMED
CP_SOLID = 2.3  # kJ/(kg K), polyethylene powder and pellets, ASSUMED (Wikipedia, polyethylene: 1.331-2.4)
CP_MELT = 2.6  # kJ/(kg K), melt, ASSUMED
H_FUSION = 117.0  # kJ/kg, ASSUMED: 40 % crystallinity (eco-profile: 30-45 %) of 293 kJ/kg for the crystal
T_MELT = 395.0  # K, ASSUMED inside the eco-profile's 45-125 degC melting range of LLDPE
T_DIE = 473.15  # K, melt at the die, 200 degC, ASSUMED
ETA_DRIVE = 0.93  # extruder motor and gearbox, ASSUMED
PELLETISER_KW = 300.0  # cutter, pellet water pumps, centrifugal dryer, melt pump allowance, ASSUMED
CP_WATER = 4.18  # kJ/(kg K)
CONVEYING_KWH_T = 10.0  # pneumatic pellet conveying and blending per t, ASSUMED
SILO_DP_KPA = 10.0
AIR_RHO = 1.15
BLOWER_EFF = 0.70
DH_POL = -107600.0  # kJ/kmol of double bond polymerised at 298.15 K (Ostrovskii 1969), taken for hexene too (ASSUMED)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def cp_ig(comp: dict, t: float) -> float:
    return R * sum(k * t**i for i, k in enumerate(comp["ideal_gas"]["cp_R"]))


def h_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def h_form(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: ideal-gas enthalpy with formation, for the flare."""
    return sum(v * (comps[c]["ideal_gas"]["dHf_298"] + h_ig(comps[c], t)) for c, v in n.items()) / 3600.0


def solve_t(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


_FLASHER: dict = {}


def pr_enthalpy_kw(n: dict[str, float], t: float, p_kpa: float) -> float:
    """kW: Peng-Robinson enthalpy of a mixture (gas and liquid as the flash gives them) on the
    ideal-gas reference of 298.15 K per component, thermo 0.6.1, every kij zero."""
    import numpy as np
    from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX

    names = [c for c in n if n[c] > 0]
    key = tuple(names)
    if key not in _FLASHER:
        const, cor = ChemicalConstantsPackage.from_IDs([CAS[c] for c in names])
        kw = {"Tcs": const.Tcs, "Pcs": const.Pcs, "omegas": const.omegas,
              "kijs": np.zeros((len(names), len(names))).tolist()}
        gas = CEOSGas(PRMIX, eos_kwargs=kw, HeatCapacityGases=cor.HeatCapacityGases)
        liq = CEOSLiquid(PRMIX, eos_kwargs=kw, HeatCapacityGases=cor.HeatCapacityGases)
        _FLASHER[key] = FlashVL(const, cor, liquid=liq, gas=gas)
    fl = _FLASHER[key]
    total = sum(n[c] for c in names)
    z = [n[c] / total for c in names]
    state = fl.flash(T=t, P=p_kpa * 1000.0, zs=z)
    ref = fl.flash(T=T0, P=10.0, zs=z)
    return total * (state.H() - ref.H()) / 3600.0  # mol/h * J/mol -> kW (kmol/h * kJ/kmol / 3600)


def dp_mn(n: dict[str, float], comps: dict) -> tuple[float, float]:
    units = n.get("PEU", 0.0) + n.get("PHU", 0.0)
    mass = sum(n.get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)
    return units / n["HEND"], mass / n["HEND"]


def main() -> None:
    fs, comps = load()
    st = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in st.items() if "flow" in s["state"]["design"]}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in st.items() if "flow" in s["state"]["design"]}
    temp = {k: s["state"]["design"]["temperature"]["value"] for k, s in st.items()
            if "temperature" in s["state"]["design"]}
    press = {k: s["state"]["design"]["pressure"]["value"] for k, s in st.items()}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}
    out: dict[str, dict] = {}
    product = mass["S40"] / 1000.0  # t/h

    # --- R101: the bed's heat balance (adiabatic). Heat released at 298.15 K by the double bonds
    # polymerised, the polymer heated to the bed, the gas heated and the liquid evaporated.
    gas_in = {c: v for c, v in n["S14"].items() if c not in POLYMER}
    gas_out = {c: v for c, v in n["S15"].items() if c not in POLYMER}
    extent = n["S15"].get("PEU", 0.0) + n["S15"].get("PHU", 0.0)  # kmol/h of double bonds
    q_rxn = extent * -DH_POL / 3600.0  # kW released
    poly_kg = sum(n["S15"].get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)
    q_poly = poly_kg * CP_SOLID * (temp["S15"] - T0) / 3600.0
    h_in = pr_enthalpy_kw(gas_in, temp["S14"], press["S14"])
    h_out = pr_enthalpy_kw(gas_out, temp["S15"], press["S15"])
    resid = h_out + q_poly - h_in - q_rxn  # kW; 0 for an adiabatic bed
    print("bed heat balance: released %.0f kW, gas takes %.0f kW, polymer %.0f kW, residual %.0f kW (%.1f %% of the heat)"
          % (q_rxn, h_out - h_in, q_poly, resid, 100.0 * resid / q_rxn))

    # --- P6: the chiller's compressor on the chilled glycol duty of E203 (DWSIM)
    out["P6"] = {"duty": round(abs(duty.get("Q4", 0.0)) / COP_CHILLER, 2)}

    # --- X301: the extruder's motor energy from the polymer's enthalpy rise to the die
    poly24 = sum(n["S24"].get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)  # kg/h
    dh_extr = CP_SOLID * (T_MELT - temp["S24"]) + H_FUSION + CP_MELT * (T_DIE - T_MELT)  # kJ/kg
    out["P8"] = {"duty": round(poly24 * dh_extr / 3600.0 / ETA_DRIVE + PELLETISER_KW, 1)}
    dh_pellet = CP_MELT * (T_DIE - T_MELT) + H_FUSION + CP_SOLID * (T_MELT - temp["S36"])
    q5 = (poly24 * dh_pellet - mass["S35"] * CP_WATER * (temp["S38"] - temp["S35"])) / 3600.0
    out["Q5"] = {"duty": round(q5, 1)}

    # --- T401: silo air blowers and pneumatic conveying
    out["P9"] = {"duty": round(mass["S39"] / 3600.0 / AIR_RHO * SILO_DP_KPA / BLOWER_EFF + CONVEYING_KWH_T * product, 1)}

    # --- flare: the header gas with its air, and the adiabatic flame temperature
    fl_in = ("S42", "S43")
    tin = {"S42": temp["S42"], "S43": temp["S43"]}
    hsum = sum(sum(v * h_ig(comps[c], tin[s]) for c, v in n[s].items()) for s in fl_in) / 3600.0
    mix: dict[str, float] = {}
    for s in fl_in:
        for c, v in n[s].items():
            mix[c] = mix.get(c, 0.0) + v
    t44 = solve_t(lambda t: sum(v * h_ig(comps[c], t) for c, v in mix.items()) / 3600.0 - hsum, 200.0, 400.0)
    out["S44"] = {"temperature": round(t44, 2)}
    h44 = h_form(n["S44"], t44, comps)
    t45 = solve_t(lambda t: h_form(n["S45"], t, comps) - h44, 298.15, 2000.0)
    out["S45"] = {"temperature": round(t45, 1)}

    for k, v in out.items():
        print(k, v)
    dp, mn = dp_mn(n["S40"], comps)
    print("polymer S40: DP (units / chain ends) %.0f, Mn %.0f g/mol; hexene units %.2f wt%%; H2/C2H4 in the cycle gas %.4f mol/mol"
          % (dp, mn, 100 * n["S40"]["PHU"] * comps["PHU"]["molar_mass"] / sum(n["S40"].get(c, 0) * comps[c]["molar_mass"] for c in POLYMER),
             n["S16"]["H2"] / n["S16"]["C2H4"]))
    elec = sum(duty.get(k, 0.0) for k in ("P1", "P2", "P3", "P4", "P5", "P7")) + sum(out[k]["duty"] for k in ("P6", "P8", "P9"))
    cw = sum(abs(duty.get(k, 0.0)) for k in ("Q1", "Q2", "Q3")) + out["Q5"]["duty"]
    print("per t of pellets: electricity %.1f kWh (cycle gas compressor %.1f, extruder line %.1f); cooling water %.1f kWh (cycle gas cooler %.1f)"
          % (elec / product, duty.get("P2", 0.0) / product, out["P8"]["duty"] / product, cw / product, abs(duty.get("Q1", 0.0)) / product))
    print("extruder: enthalpy rise %.0f kJ/kg, specific energy of the main drive %.1f kWh/t"
          % (dh_extr, dh_extr / 3.6 / ETA_DRIVE))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
