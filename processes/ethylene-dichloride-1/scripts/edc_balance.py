"""What core and DWSIM do not calculate in the EDC plant: the incinerator's air and the scrubber's duty
(DESIGN.md D-010).

`cheme process propagate --fill` solves the material balance of the flowsheet (the reactor's conversions, the
incinerator's and the scrubber's reactions, the separator's splits and the caustic specification);
`cheme process simulate --fill` (DWSIM, process/simulation.yaml) gives the temperatures, pressures and duties of
the reaction and purification sections. The vent and residue incineration with its caustic scrubber
(M501, X501, R501, V501) is excluded from DWSIM (hydrogen chloride with water is an electrolyte system
the DWSIM route refuses, D-012). This script reads the solved streams and gives:

- the combustion air S31 (kg/h) at which the incinerator X501 is adiabatic at T_INC with the support fuel S30:
  an enthalpy balance on the formation basis of process/materials.yaml (ideal-gas formation enthalpies and
  heat capacities; the heavy ends and EDC are taken as gases, their latent heat, below 1 % of the heat released,
  is neglected, ASSUMED);
- the duty of the quench and scrubber R501 (Q8, kW): the flue gas S33 (1373 K), the caustic S34 and the
  quench water S38 (298.15 K) to the gas S36 and the brine S37 (343.15 K), on the same formation basis with the
  aqueous formation enthalpies of NaOH, NaCl and liquid water (CRC Handbook values, single facts) and the neutralisation
  HCl + NaOH -> NaCl + H2O in solution (heats of concentration neglected, ASSUMED);
- the check that the stack gas S36 is saturated with water at its temperature and pressure;
- the electricity of the drives that DWSIM does not model (D-016, issue #1899), each from a flow of the
  solved flowsheet and an ASSUMED pressure rise and efficiency: the loop-reactor condensate pump P-101
  (Q9, the EDC vapour that carries R-101's heat to its steam generator, condensed and pumped back to the
  loop's downpipe), the reflux and heavy-ends pumps P-202/P-203 of C-201 (Q10), the vacuum pump K-201 of
  C-201 (Q11), the incinerator's combustion-air fan K-501 (Q12) and the circulation pump P-501 of the
  quench and scrubber (Q13).

Run: cheme run scripts/edc_balance.py (prints; writes the balance-output JSON of the library's ADR 0027 when
BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15
KW = 1.0 / 3600.0  # kJ/h -> kW

T_INC = 1373.15  # K, 1100 C: Directive 2010/75/EU Article 50(2), waste with more than 1 % halogenated organics
AIR = {"O2": 0.21, "N2": 0.79}
# aqueous and liquid formation enthalpies, kJ/kmol (CRC Handbook of Chemistry and Physics, standard values, single facts)
HF_H2O_L = -285830.0
HF_NAOH_AQ = -470114.0
HF_NACL_AQ = -407270.0
CP_H2O_L = 75.4  # kJ/(kmol K)
# water vapour pressure at 343.15 K, kPa (Antoine, constants of NIST WebBook for 1-100 C: log10 P[bar] = 5.20389 - 1733.926/(T - 39.485))
A_W, B_W, C_W = 5.20389, 1733.926, -39.485

# --- drives not in DWSIM (D-016). Liquid properties of EDC from thermo/chemicals (Caleb Bell, MIT), single values.
P_AMB = 101.325  # kPa, ambient air at the fan's suction
HVAP_EDC_386 = 306.9  # kJ/kg, EDC's heat of vaporisation at 386.15 K (thermo 0.6.1, Chemical('107-06-2'))
RHO_EDC_386 = 1108.0  # kg/m3, liquid EDC at 386.15 K (thermo)
RHO_EDC_328 = 1202.0  # kg/m3, liquid EDC at 328 K, the reflux (thermo)
RHO_HEAVIES = 1148.0  # kg/m3, liquid EDC at 362 K for the heavy ends (thermo; TCE is denser, ASSUMED negligible)
RHO_BRINE = 1120.0  # kg/m3, about 17 wt% NaCl at 343 K, ASSUMED
DP_LOOP = 300.0  # kPa, ASSUMED: lift from the steam generator's condensate drum to the downpipe nozzle of the
# natural-circulation loop (about 10 m static and a 200 kPa nozzle drop; the pumped EDC part stream that supports the
# natural circulation of US 7,182,840 B1, whose pressures are not stated)
DP_REFLUX = 300.0  # kPa, ASSUMED: reflux drum at 60 kPa(a) to the top of the 29-stage column (about 20 m) with line and valve losses
REFLUX_RATIO = 0.75  # simulation.yaml C201 reflux_ratio (D-007)
P_BURNER = 600.0  # kPa(a), ASSUMED atomising pressure of the heavy ends at the incinerator's liquid burner
AIR_LEAK = 15.0  # kg/h, ASSUMED air in-leakage of the vacuum column system (no flange count at the concept stage)
VAC_LOAD_FACTOR = 2.0  # ASSUMED: the saturated EDC vapour and dissolved gases that leave with the leaked air double the molar load
P_VAC_OUT = 110.0  # kPa(a), the vacuum pump discharges to the vent line of the incinerator (S31 pressure)
T_VAC = 313.15  # K, ASSUMED suction temperature after the column's vent condenser
DT_SCRUB = 8.0  # K, ASSUMED cooling range of the quench and scrubber liquor in its cooler (343 to 335 K on 298/308 K water)
DP_SCRUB = 250.0  # kPa, ASSUMED: about 10 m of tower, 100 kPa at the spray nozzles, the cooler and lines
ETA_PUMP = 0.70  # ASSUMED centrifugal pump efficiency for the large pumps (P-101)
ETA_PUMP_SMALL = 0.65  # ASSUMED, as P-201 (simulation.yaml)
ETA_PUMP_TINY = 0.40  # ASSUMED, a small metering pump for the heavy ends
ETA_FAN = 0.70  # ASSUMED fan efficiency
ETA_LRVP = 0.30  # ASSUMED isothermal efficiency of a liquid-ring vacuum pump


def load():
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    comp = {c["id"]: c for c in mat["components"]}
    streams = {s["id"]: s["state"]["design"] for s in fs["streams"] if s.get("kind") != "energy"}
    return streams, comp


def h_gas(comp: dict, k: str, t: float) -> float:
    g = comp[k]["ideal_gas"]
    a = g["cp_R"]

    def integral(x: float) -> float:
        return sum(a[i] * x ** (i + 1) / (i + 1) for i in range(5))

    return g["dHf_298"] + R * (integral(t) - integral(T0))


def kmol(state: dict, comp: dict) -> dict[str, float]:
    flow = state["flow"]["value"]
    c = state["composition"]
    if c["basis"] == "mole_fraction":
        mw = sum(v * comp[k]["molar_mass"] for k, v in c["values"].items())
        return {k: flow / mw * v for k, v in c["values"].items() if v > 0}
    return {k: flow * v / comp[k]["molar_mass"] for k, v in c["values"].items() if v > 0}


def flame(streams: dict, comp: dict, air_kg: float) -> tuple[float, float]:
    """Adiabatic outlet temperature (K) and O2 mole fraction of the flue gas for an air flow."""
    feed: dict[str, float] = {}
    h_in = 0.0
    for sid in ("S13", "S16", "S30"):
        t = streams[sid]["temperature"]["value"]
        for k, n in kmol(streams[sid], comp).items():
            feed[k] = feed.get(k, 0.0) + n
            h_in += n * h_gas(comp, k, t)
    mw_air = sum(x * comp[k]["molar_mass"] for k, x in AIR.items())
    for k, x in AIR.items():
        n = air_kg / mw_air * x
        feed[k] = feed.get(k, 0.0) + n
        h_in += n * h_gas(comp, k, T0)
    atoms = {"C": 0.0, "H": 0.0, "Cl": 0.0}
    for k, n in feed.items():
        f = comp[k]["formula"]
        for el, cnt in _formula(f).items():
            if el in atoms:
                atoms[el] += cnt * n
    hcl = atoms["Cl"]
    h2o = (atoms["H"] - hcl) / 2
    co2 = atoms["C"]
    o2 = feed.get("O2", 0.0) - co2 - h2o / 2
    out = {"HCL": hcl, "H2O": h2o, "CO2": co2, "O2": o2, "N2": feed.get("N2", 0.0)}
    lo, hi = 400.0, 3500.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if sum(n * h_gas(comp, k, mid) for k, n in out.items()) < h_in:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi), o2 / sum(out.values())


def _formula(f: str) -> dict[str, float]:
    import re

    return {el: float(n or 1) for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f)}


def air_for_temperature(streams: dict, comp: dict) -> float:
    lo, hi = 1000.0, 20000.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if flame(streams, comp, mid)[0] > T_INC:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def quench_duty(streams: dict, comp: dict) -> float:
    """Heat removed from R501 (kW, positive): in minus out on the formation basis."""
    h_in = 0.0
    for k, n in kmol(streams["S33"], comp).items():
        h_in += n * h_gas(comp, k, streams["S33"]["temperature"]["value"])
    # caustic S34 (298.15 K): NaOH and water in solution, quench water S38
    caustic = streams["S34"]["flow"]["value"]
    w = streams["S34"]["composition"]["values"]
    h_in += caustic * w["NAOH"] / comp["NAOH"]["molar_mass"] * HF_NAOH_AQ
    h_in += caustic * w["H2O"] / comp["H2O"]["molar_mass"] * HF_H2O_L
    h_in += streams["S38"]["flow"]["value"] / comp["H2O"]["molar_mass"] * HF_H2O_L
    t = streams["S36"]["temperature"]["value"]
    h_out = 0.0
    for k, n in kmol(streams["S36"], comp).items():
        h_out += n * h_gas(comp, k, t)
    for k, n in kmol(streams["S37"], comp).items():
        if k == "H2O":
            h_out += n * (HF_H2O_L + CP_H2O_L * (t - T0))
        elif k == "NAOH":
            h_out += n * HF_NAOH_AQ
        elif k == "NACL":
            h_out += n * HF_NACL_AQ
    return (h_in - h_out) * KW


def saturation(streams: dict, comp: dict) -> tuple[float, float]:
    s = streams["S36"]
    y = s["composition"]["values"]["H2O"]
    n = kmol(s, comp)
    yw = n["H2O"] / sum(n.values())
    p = s["pressure"]["value"]
    t = s["temperature"]["value"]
    psat = 100.0 * 10 ** (A_W - B_W / (t + C_W))
    return yw * p, psat


def drives(streams: dict, duties: dict) -> dict[str, float]:
    """Electric power (kW) of the drives DWSIM does not model, D-016."""
    out = {}
    # P-101: the reaction heat leaves the boiling loop as EDC vapour, condenses in the steam generator and is pumped back
    m_loop = duties["Q1"] / HVAP_EDC_386  # kg/s
    out["Q9"] = m_loop / RHO_EDC_386 * DP_LOOP / ETA_PUMP
    # P-202 reflux and P-203 heavy ends of C-201
    m_reflux = REFLUX_RATIO * streams["S17"]["flow"]["value"] / 3600.0
    reflux = m_reflux / RHO_EDC_328 * DP_REFLUX / ETA_PUMP_SMALL
    s16 = streams["S16"]
    heavies = s16["flow"]["value"] / 3600.0 / RHO_HEAVIES * (P_BURNER - s16["pressure"]["value"]) / ETA_PUMP_TINY
    out["Q10"] = reflux + heavies
    # K-201: isothermal compression of the vacuum system's gas load from the condenser pressure to the vent line
    p_cond = streams["S17"]["pressure"]["value"]
    n = VAC_LOAD_FACTOR * AIR_LEAK / 28.96 / 3600.0  # kmol/s
    out["Q11"] = n * R * T_VAC * math.log(P_VAC_OUT / p_cond) / ETA_LRVP
    # K-501: combustion air S31 from ambient to its pressure (incompressible, the pressure ratio is 1.09)
    s31 = streams["S31"]
    rho_air = P_AMB * 28.96 / (R * s31["temperature"]["value"])
    out["Q12"] = s31["flow"]["value"] / 3600.0 / rho_air * (s31["pressure"]["value"] - P_AMB) / ETA_FAN
    # P-501: the liquor that takes the quench duty Q8 through its cooler
    # ASSUMED: the cp of water for the 17 wt% NaCl liquor (whose density RHO_BRINE is used); the liquor's own cp is
    # roughly 3.5 to 3.6 kJ/(kg K), so the flow and Q13 are about 15 to 18 % low (about 2.4 kW), inside the ASSUMED head and efficiency (D-016)
    m_scrub = duties["Q8"] / (CP_H2O_L / 18.015 * DT_SCRUB)
    out["Q13"] = m_scrub / RHO_BRINE * DP_SCRUB / ETA_PUMP_SMALL
    return out


def main() -> None:
    streams, comp = load()
    fs = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    duties = {e["id"]: e["state"]["design"]["duty"]["value"] for e in fs["streams"] if e.get("kind") == "energy"}
    air = air_for_temperature(streams, comp)
    t, y_o2 = flame(streams, comp, streams["S31"]["flow"]["value"])
    q8 = quench_duty(streams, comp)
    pw, psat = saturation(streams, comp)
    print(f"incinerator X501: combustion air {air:.1f} kg/h for {T_INC:.2f} K adiabatic; with the flowsheet's "
          f"S31 {streams['S31']['flow']['value']:.1f} kg/h: {t:.1f} K, O2 {100 * y_o2:.1f} mol% (wet flue gas)")
    print(f"quench and scrubber R501: duty Q8 {q8:.1f} kW to the cooling water")
    print(f"stack gas S36: water partial pressure {pw:.2f} kPa, saturation {psat:.2f} kPa at "
          f"{streams['S36']['temperature']['value']:.2f} K ({100 * pw / psat:.1f} % of saturation)")
    power = drives(streams, duties | {"Q8": q8})
    names = {"Q9": "P-101 loop condensate pump", "Q10": "P-202/P-203 reflux and heavy-ends pumps",
             "Q11": "K-201 vacuum pump", "Q12": "K-501 combustion-air fan", "Q13": "P-501 scrubber circulation pump"}
    for q, kw in power.items():
        print(f"{names[q]} ({q}): {kw:.2f} kW")
    total = sum(power.values()) + duties["Q7"]
    product = streams["S19"]["flow"]["value"]
    print(f"electricity with P-201 (Q7 {duties['Q7']:.2f} kW): {total:.1f} kW, {1000 * total / product:.2f} kWh/t of EDC")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": {"S31": {"flow": round(air, 1)}, "Q8": {"duty": round(q8, 1)},
                                       **{q: {"duty": round(kw, 2)} for q, kw in power.items()}}}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
    if not math.isfinite(q8):
        raise SystemExit("no finite duty")


if __name__ == "__main__":
    main()
