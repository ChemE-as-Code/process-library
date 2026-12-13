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
- the check that the stack gas S36 is saturated with water at its temperature and pressure.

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


def main() -> None:
    streams, comp = load()
    air = air_for_temperature(streams, comp)
    t, y_o2 = flame(streams, comp, streams["S31"]["flow"]["value"])
    q8 = quench_duty(streams, comp)
    pw, psat = saturation(streams, comp)
    print(f"incinerator X501: combustion air {air:.1f} kg/h for {T_INC:.2f} K adiabatic; with the flowsheet's "
          f"S31 {streams['S31']['flow']['value']:.1f} kg/h: {t:.1f} K, O2 {100 * y_o2:.1f} mol% (wet flue gas)")
    print(f"quench and scrubber R501: duty Q8 {q8:.1f} kW to the cooling water")
    print(f"stack gas S36: water partial pressure {pw:.2f} kPa, saturation {psat:.2f} kPa at "
          f"{streams['S36']['temperature']['value']:.2f} K ({100 * pw / psat:.1f} % of saturation)")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": {"S31": {"flow": round(air, 1)}, "Q8": {"duty": round(q8, 1)}}}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
    if not math.isfinite(q8):
        raise SystemExit("no finite duty")


if __name__ == "__main__":
    main()
