"""What core cannot calculate in the HDPE slurry loop plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
four design specifications (ethylene for the rate, 1-butene for the polymer's butene units, the
isobutane make-up for the discharge's solids, the flare air), the recycle (tear S7), the
conversion steps R101 (loop reactor) and R401 (flare), the component separators and the purge
split. It writes the loop reactor's conversion-step duty Q1 on the liquid basis (net of the loop
pump's power P2). This script reads the propagated streams and gives what core has no model for:

- the compressors (K101 ethylene feed, K201 recycle gas in two stages with an intercooler, K301
  lights, the vent recovery's compressor): ideal-gas compression on the ideal-gas heat
  capacities, isentropic efficiency ASSUMED, and the discharge temperatures S34, S16 and S6;
- the reactor feed's temperature S7 (adiabatic mixing on materials.yaml's constant heat
  capacities, core's basis), the recycled diluent's S22 = S5, and the lights column's bottoms
  S21 (bubble point by Raoult's law);
- the flash-line heaters Q2, the recycle condenser Q3 (with K201's intercooler), the lights
  column's reboiler Q4 and its refrigerated condenser's power P4, the vent recovery's condenser
  Q5 and chiller;
- the extruder's motor energy P8 from the polymer's enthalpy rise to the die (solid heat
  capacity, heat of fusion, melt heat capacity) and the pellet water cooler Q6;
- the pump, blower and conveying drives P6, P9;
- the flare gas's temperature S32 and the flue gas's adiabatic flame temperature S33;
- the number-average degree of polymerisation and molar mass (units and mass over chain-end
  hydrogen), as a check of the conversions in flowsheet.yaml (printed, D-005).

Enthalpy basis, as core's conversion-step duty (ADR 0059): every component from 298.15 K at
materials.yaml's constant liquid_heat_capacity (ethylene, ethane and hydrogen dissolved in the
diluent at their ideal-gas heat capacity, L-3), a condensable (isobutane, 1-butene) in a vapour
stream with its heat of vaporization at the stream's temperature (thermo 0.6.1); gases of the
compressors and the flare on their ideal-gas cp polynomials (materials.yaml).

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
R = 8.314462618
CAS = {"IC4": "75-28-5", "C4H8": "106-98-9", "C2H4": "74-85-1", "C2H6": "74-84-0", "H2": "1333-74-0"}
CONDENSABLE = ("IC4", "C4H8")
POLYMER = ("PEU", "PBU", "HEND")

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
ETA_COMP = 0.75  # isentropic efficiency of every compressor stage, ASSUMED
INTERCOOL_K = 313.15  # K201's intercooler outlet, cooling water
REFLUX = 1.0  # C301: kmol of reflux per kmol of overhead vapour, ASSUMED
COP_C301 = 2.0  # refrigeration of C301's condenser at about 238 K, ASSUMED
VR_P_KPA = 1500.0  # vent recovery compressor discharge, ASSUMED
VR_CW_K = 313.15  # vent recovery: cooling water down to 313 K, then the chiller to S15's 288 K
COP_CHILL = 4.0
PUMP_EFF = 0.65
RHO_DIL = 540.0  # kg/m3, the recycled diluent at 313 K (thermo 0.6.1: isobutane 540 kg/m3)
CP_SOLID = 2.3  # kJ/(kg K), HDPE powder and pellets, ASSUMED (Wikipedia, HDPE: 1.331-2.4)
CP_MELT = 2.6  # kJ/(kg K), HDPE melt, ASSUMED
H_FUSION = 188.6  # kJ/kg, Wikipedia (High-density polyethylene, latent heat of fusion)
T_MELT = 405.0  # K, 131.8 degC, Wikipedia (High-density polyethylene)
T_DIE = 493.15  # K, melt at the die, 220 degC, ASSUMED
ETA_DRIVE = 0.93  # extruder motor and gearbox, ASSUMED
PELLETISER_KW = 300.0  # cutter, pellet water pumps, centrifugal dryer, melt pump allowance, ASSUMED
CP_WATER = 4.18  # kJ/(kg K)
CONVEYING_KWH_T = 10.0  # pneumatic pellet conveying and blending per t, ASSUMED
SILO_DP_KPA = 10.0
AIR_RHO = 1.15
BLOWER_EFF = 0.70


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


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def hvap(c: str, t: float) -> float:
    """kJ/kmol at t (thermo 0.6.1 EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def psat(c: str, t: float) -> float:
    """kPa at t (thermo 0.6.1 VaporPressure; above the critical temperature thermo extrapolates,
    used for the dissolved ethylene and ethane only, a rough Raoult term)."""
    return chem(c).VaporPressure(t) / 1000.0


def cp_ig(comp: dict, t: float) -> float:
    return R * sum(k * t**i for i, k in enumerate(comp["ideal_gas"]["cp_R"]))


def h_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def h(n: dict[str, float], t: float, comps: dict, vapour: bool = False) -> float:
    """kW: sensible enthalpy on core's condensed basis (vapour: a condensable with its heat of
    vaporization at t)."""
    total = 0.0
    for c, v in n.items():
        total += v * comps[c]["liquid_heat_capacity"] * (t - T0)
        if vapour and c in CONDENSABLE:
            total += v * hvap(c, t)
    return total / 3600.0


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


def compress(n: dict[str, float], t_in: float, p_in: float, p_out: float, comps: dict) -> tuple[float, float]:
    """One ideal-gas stage: (power kW, discharge K) at ETA_COMP, on the mixture's ideal-gas cp."""
    ntot = sum(n.values())

    def s(t: float, p: float) -> float:  # molar entropy change from (t_in, p_in), kJ/(kmol K)
        cp = lambda tt: sum(v * cp_ig(comps[c], tt) for c, v in n.items()) / ntot  # noqa: E731
        steps = 200
        dt = (t - t_in) / steps
        integ = sum(cp(t_in + (i + 0.5) * dt) / (t_in + (i + 0.5) * dt) * dt for i in range(steps))
        return integ - R * __import__("math").log(p / p_in)

    t_s = solve_t(lambda t: s(t, p_out), t_in, t_in * 3.0)
    hmol = lambda t: sum(v * h_ig(comps[c], t) for c, v in n.items()) / ntot  # noqa: E731
    w = (hmol(t_s) - hmol(t_in)) / ETA_COMP  # kJ/kmol
    t_out = solve_t(lambda t: hmol(t) - hmol(t_in) - w, t_in, t_in * 3.0)
    return ntot * w / 3600.0, t_out


def dp_mn(n: dict[str, float], comps: dict) -> tuple[float, float]:
    units = n.get("PEU", 0.0) + n.get("PBU", 0.0)
    mass = sum(n.get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)
    return units / n["HEND"], mass / n["HEND"]


def main() -> None:
    fs, comps = load()
    st = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in st.items() if "flow" in s["state"]["design"]}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in st.items() if "flow" in s["state"]["design"]}
    press = {k: s["state"]["design"]["pressure"]["value"] for k, s in st.items()}
    temp = {k: s["state"]["design"]["temperature"]["value"] for k, s in st.items()
            if "temperature" in s["state"]["design"]}
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in fs["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}
    out: dict[str, dict] = {}
    product = mass["S29"] / 1000.0  # t/h

    # --- K101: ethylene from 1900 to 4400 kPa(a) in one stage, no aftercooler (its heat goes
    # into the loop and out through the jackets, Q1)
    p1, t34 = compress(n["S1"], temp["S1"], press["S1"], press["S34"], comps)
    out["P1"] = {"duty": round(p1, 1)}
    out["S34"] = {"temperature": round(t34, 2)}

    # --- K201: flash gas from 150 to 1450 kPa(a), two stages with an intercooler to 313 K
    p_mid = (press["S9"] * press["S16"]) ** 0.5
    w1, t_mid = compress(n["S9"], temp["S9"], press["S9"], p_mid, comps)
    w2, t16 = compress(n["S9"], INTERCOOL_K, p_mid, press["S16"], comps)
    q_inter = sum(v * (h_ig(comps[c], t_mid) - h_ig(comps[c], INTERCOOL_K)) for c, v in n["S9"].items()) / 3600.0
    out["P3"] = {"duty": round(w1 + w2, 1)}
    out["S16"] = {"temperature": round(t16, 2)}

    # --- V202: condenser, the compressed gas at T16 to the condensate and gas at 313 K, with the
    # intercooler on the same cooling water
    q3 = (h(n["S16"], t16, comps, vapour=True) - h(n["S18"], temp["S18"], comps)
          - h(n["S19"], temp["S19"], comps, vapour=True) + q_inter)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- C301: bottoms at their bubble point, refrigerated partial condenser, reboiler by balance
    x21 = {c: v / sum(n["S21"].values()) for c, v in n["S21"].items()}
    t21 = solve_t(lambda t: sum(x * psat(c, t) for c, x in x21.items()) - press["S21"], 250.0, 400.0)
    out["S21"] = {"temperature": round(t21, 2)}
    n_top = sum(n["S20"].values())
    q_cond = (REFLUX * n_top * hvap("C2H4", temp["S20"]) / 3600.0
              + h(n["S20"], temp["S19"], comps) - h(n["S20"], temp["S20"], comps))
    q4 = q_cond + h(n["S20"], temp["S20"], comps) + h(n["S21"], t21, comps) - h(n["S19"], temp["S19"], comps, vapour=True)
    out["Q4"] = {"duty": round(q4, 1)}
    out["P4"] = {"duty": round(q_cond / COP_C301, 1)}

    # --- K301: lights from 1400 to 4400 kPa(a), one stage
    p5, t6 = compress(n["S24"], temp["S24"], press["S24"], press["S6"], comps)
    out["P5"] = {"duty": round(p5, 1)}
    out["S6"] = {"temperature": round(t6, 2)}

    # --- M202 and P201: the recycled diluent mixed adiabatically, then pumped (its heat ignored)
    feeds = ("S18", "S21", "S14")
    tt = {"S18": temp["S18"], "S21": t21, "S14": temp["S14"]}
    h_in = sum(h(n[s], tt[s], comps) for s in feeds)
    mix: dict[str, float] = {}
    for s in feeds:
        for c, v in n[s].items():
            mix[c] = mix.get(c, 0.0) + v
    t22 = solve_t(lambda t: h(mix, t, comps) - h_in, 250.0, 400.0)
    out["S22"] = {"temperature": round(t22, 2)}
    out["S5"] = {"temperature": round(t22, 2)}
    p6 = mass["S22"] / 3600.0 / RHO_DIL * (press["S5"] - press["S22"]) / PUMP_EFF
    out["P6"] = {"duty": round(p6, 1)}

    # --- S7: the reactor feed, mixed adiabatically on the constant heat capacities
    tf = {"S34": t34, "S2": temp["S2"], "S3": temp["S3"], "S4": temp["S4"], "S5": t22, "S6": t6}
    h_in = sum(h(n[s], tf[s], comps) for s in tf)
    mix = {}
    for s in tf:
        for c, v in n[s].items():
            mix[c] = mix.get(c, 0.0) + v
    t7 = solve_t(lambda t: h(mix, t, comps) - h_in, 250.0, 450.0)
    out["S7"] = {"temperature": round(t7, 2)}

    # --- V201: the flash line heated so that gas and powder leave at 343 K
    q2 = (h(n["S9"], temp["S9"], comps, vapour=True) + h(n["S10"], temp["S10"], comps)
          - h(n["S8"], temp["S8"], comps))
    out["Q2"] = {"duty": round(q2, 1)}

    # --- V203: vent recovery, the purge-column gas compressed (two stages), cooled on cooling
    # water to 313 K, the hydrocarbons condensed, the off-gas chilled to 288 K
    gas13 = n["S13"]
    pm = (press["S13"] * VR_P_KPA) ** 0.5
    wa, ta = compress(gas13, temp["S13"], press["S13"], pm, comps)
    wb, tb = compress(gas13, INTERCOOL_K, pm, VR_P_KPA, comps)
    qa = sum(v * (h_ig(comps[c], ta) - h_ig(comps[c], INTERCOOL_K)) for c, v in gas13.items()) / 3600.0
    gas15 = n["S15"]
    hg15 = lambda t: sum(v * h_ig(comps[c], t) for c, v in gas15.items()) / 3600.0  # noqa: E731
    q_chill = hg15(VR_CW_K) - hg15(temp["S15"])
    # nitrogen has no liquid heat capacity: every component on its ideal-gas enthalpy, and the
    # condensables' heat of vaporization at 313 K for the part that condenses
    hin = sum(v * h_ig(comps[c], tb) for c, v in gas13.items()) / 3600.0
    hout_gas = hg15(VR_CW_K)
    hout_liq = (sum(v * h_ig(comps[c], VR_CW_K) for c, v in n["S14"].items())
                - sum(v * hvap(c, VR_CW_K) for c, v in n["S14"].items() if c in CONDENSABLE)) / 3600.0
    q5 = qa + hin - hout_gas - hout_liq
    out["Q5"] = {"duty": round(q5, 1)}
    out["P7"] = {"duty": round(wa + wb + q_chill / COP_CHILL, 1)}

    # --- X301: the extruder's motor energy from the polymer's enthalpy rise to the die
    poly12 = sum(n["S12"].get(c, 0.0) * comps[c]["molar_mass"] for c in POLYMER)  # kg/h
    dh_extr = (CP_SOLID * (T_MELT - temp["S12"]) + H_FUSION + CP_MELT * (T_DIE - T_MELT))  # kJ/kg
    p8 = poly12 * dh_extr / 3600.0 / ETA_DRIVE + PELLETISER_KW
    out["P8"] = {"duty": round(p8, 1)}
    dh_pellet = (CP_MELT * (T_DIE - T_MELT) + H_FUSION + CP_SOLID * (T_MELT - temp["S26"]))
    q6 = (poly12 * dh_pellet - mass["S25"] * CP_WATER * (temp["S27"] - temp["S25"])) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # --- D401: silo air blowers and pneumatic conveying
    p9 = mass["S28"] / 3600.0 / AIR_RHO * SILO_DP_KPA / BLOWER_EFF + CONVEYING_KWH_T * product
    out["P9"] = {"duty": round(p9, 1)}

    # --- flare: the header gas with its air, and the adiabatic flame temperature
    fl_in = ("S15", "S23", "S31")
    tin = {"S15": temp["S15"], "S23": temp["S23"], "S31": temp["S31"]}
    hsum = sum(sum(v * h_ig(comps[c], tin[s]) for c, v in n[s].items()) for s in fl_in) / 3600.0
    mix = {}
    for s in fl_in:
        for c, v in n[s].items():
            mix[c] = mix.get(c, 0.0) + v
    t32 = solve_t(lambda t: sum(v * h_ig(comps[c], t) for c, v in mix.items()) / 3600.0 - hsum, 200.0, 400.0)
    out["S32"] = {"temperature": round(t32, 2)}
    h32 = h_form(n["S32"], t32, comps)
    t33 = solve_t(lambda t: h_form(n["S33"], t, comps) - h32, 298.15, 2000.0)
    out["S33"] = {"temperature": round(t33, 1)}

    for k, v in out.items():
        print(k, v)
    dp12, mn12 = dp_mn(n["S29"], comps)
    feed7 = n["S7"]
    print("polymer S29: DP (units / chain ends) %.0f, Mn %.0f g/mol; H2/C2H4 in the reactor feed %.4f mol/mol, "
          "in the discharge %.4f" % (dp12, mn12, feed7.get("H2", 0) / feed7["C2H4"], n["S8"].get("H2", 0) / n["S8"]["C2H4"]))
    elec = sum(out[k]["duty"] for k in ("P1", "P3", "P4", "P5", "P6", "P7", "P8", "P9")) + duty.get("P2", 0.0)
    steam = out["Q2"]["duty"] + out["Q4"]["duty"]
    cw = duty.get("Q1", 0.0) + out["Q3"]["duty"] + out["Q5"]["duty"] + out["Q6"]["duty"]
    print("per t of pellets: electricity %.1f kWh (feed compressor %.1f, loop pump %.1f, recycle compressor %.1f, "
          "C301 refrigeration %.1f, lights compressor %.1f, diluent pump %.1f, vent recovery %.1f, extruder line %.1f, "
          "silos %.1f); LP steam %.1f kWh (flash %.1f, reboiler %.1f); cooling water %.1f kWh (loop Q1 %.1f)"
          % (elec / product, out["P1"]["duty"] / product, duty.get("P2", 0) / product, out["P3"]["duty"] / product,
             out["P4"]["duty"] / product, out["P5"]["duty"] / product, out["P6"]["duty"] / product,
             out["P7"]["duty"] / product, out["P8"]["duty"] / product, out["P9"]["duty"] / product,
             steam / product, out["Q2"]["duty"] / product, out["Q4"]["duty"] / product, cw / product,
             duty.get("Q1", 0.0) / product))
    print("extruder: enthalpy rise %.0f kJ/kg, specific energy of the main drive %.1f kWh/t"
          % (dh_extr, dh_extr / 3.6 / ETA_DRIVE))

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
