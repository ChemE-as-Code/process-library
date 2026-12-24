"""What core cannot calculate in the oxalic acid plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the nitric acid to glycol ratio of the reactor
feed, the sulfuric acid of the mother liquor and the oxygen excess), the conversion steps R101,
R102 and R201, the component separators, the purge splitter and the recycle (tear S05), and
writes the duties of the conversion steps Q1, Q2 and Q3 (liquid basis, core ADR 0059). This
script reads the streams propagate wrote and gives what core has no model for:

- the outlet temperatures of the adiabatic cake wash W301 (S16, S17) and of the mixer M101 (S05);
- every other duty and power (kW): the energy streams Q4 to Q7 and P1 to P4.

Enthalpy basis: liquids (and the wet crystals, counted as oxalic acid plus water on the liquid
basis) from 298.15 K at the constant liquid heat capacities of process/materials.yaml; vapours
from the liquid at 298.15 K through the heat of vaporization at 298.15 K and the ideal-gas heat
capacity of process/materials.yaml; the permanent gases (NO, N2O, CO2, O2, Ar) as ideal gases.
Crystallising oxalic acid dihydrate releases its heat of fusion (21.2 kJ/mol for the anhydrous
acid, chemicals 1.5.2), a stand-in for the heat of crystallisation and hydration, for which no
open value was read (ASSUMED, D-009). Heats of solution and of dilution of the acids are not
counted.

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
R = 8.314462618  # kJ/(kmol K)

# Heats of vaporization at 298.15 K, kJ/kmol (thermo 0.6.1: water HEOS_FIT, nitric acid
# CRC_HVAP_298), DESIGN.md SRC-6
HVAP_298 = {"H2O": 43987.0, "HNO3": 39100.0}
GASES = ("NO", "N2O", "CO2", "O2", "AR")
H_CRYST_OXA = 21222.0  # kJ/kmol, heat of fusion of oxalic acid (chemicals 1.5.2), ASSUMED proxy

# design choices (DESIGN.md D-009), ASSUMED
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.70  # liquor pumps
RHO_LIQUOR = 1400.0  # kg/m3, the sulfuric / nitric acid liquor (ASSUMED)
DP_LOOP_KPA = 400.0  # pressure the liquor pumps raise around the loop (ASSUMED)
RESIDENCE_H = 3.1  # h, reactor liquid residence (US 3,691,232 A Example 2, continuous)
AGITATION_KW_M3 = 1.0  # kW per m3 of reactor liquid for gas dispersion (ASSUMED)
P_CENTRIFUGE_KW = 30.0  # K-301's centrifuge and crystalliser circulation (ASSUMED, no open source)
P_VACUUM_KW = 15.0  # E-301's vacuum pump (ASSUMED)
P_DRYER_KW = 15.0  # dryer fan and solids handling (ASSUMED)
REFLUX_C301 = 1.0  # reflux per distillate of the concentrator's rectifying section (mol), ASSUMED
T_TOP_C301 = 327.15  # K, water's saturation at the concentrator's 15 kPa(a)
T_VAP_D401 = 323.15  # K, the dryer's vapour
DRYER_EFFICIENCY = 0.65  # heat to the evaporated water and product per heat supplied, ASSUMED
ADHERING = 0.008  # K301: share of the liquor that leaves with the cake (flowsheet, D-006)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return comps, streams, energy


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_ig(comp, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]

    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))

    return R * (integral(t) - integral(T0))


def enthalpy(flows, t, vapour, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    for c, n in flows.items():
        if c in GASES:
            h = h_ig(comps[c], t)
        elif vapour:
            h = HVAP_298[c] + h_ig(comps[c], t)
        else:
            h = comps[c]["liquid_heat_capacity"] * (t - T0)
        total += n * h
    return total / 3600.0


def solve_t(target_kw, flows, vapour, comps, lo=250.0, hi=600.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, vapour, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    comps, streams, energy = load()
    temps: dict[str, float] = {}

    def t_of(sid):
        if sid in temps:
            return temps[sid]
        return streams[sid]["state"]["design"]["temperature"]["value"]

    def is_vapour(sid):
        return streams[sid]["state"]["design"].get("phase", {}).get("value") == "vapor"

    def f(sid):
        return kmol(streams[sid], comps)

    def mass(sid):
        return streams[sid]["state"]["design"]["flow"]["value"]

    def h(sid, t=None, vapour=None):
        v = is_vapour(sid) if vapour is None else vapour
        return enthalpy(f(sid), t_of(sid) if t is None else t, v, comps)

    def duty_of(qid):
        return energy[qid].get("state", {}).get("design", {}).get("duty", {}).get("value")

    out: dict[str, dict] = {}

    # W301: the cake washed with cold water, adiabatic; cake and filtrate leave at one temperature
    hin = h("S13") + h("S15")
    both = dict(f("S16"))
    for c, n in f("S17").items():
        both[c] = both.get(c, 0.0) + n
    t_w = solve_t(hin, both, False, comps)
    temps["S16"] = temps["S17"] = t_w

    # M101: adiabatic mixing of the glycol, the acid make-ups, the regenerated liquor and the
    # filtrate (heat of dilution of the sulfuric acid make-up not counted)
    temps["S05"] = solve_t(sum(h(s) for s in ("S01", "S02", "S03", "S11", "S17")), f("S05"),
                           False, comps)

    # K-301: cooling crystallisation of the reactor liquor (S09 to S13 and S14), with the heat of
    # crystallisation of the acid that crystallises (the cake's acid less the adhering liquor's)
    ox_adh = f("S14").get("OXA", 0.0) * ADHERING / (1.0 - ADHERING)
    ox_cryst = f("S13").get("OXA", 0.0) - ox_adh
    q4 = h("S09") - h("S13") - h("S14") + ox_cryst * H_CRYST_OXA / 3600.0
    out["Q4"] = {"duty": round(q4, 1)}

    # E-301: vacuum concentrator with a rectifying section. Condenser: (R + 1) x the distillate
    # condensed at the top temperature, the distillate then cooled to its stream's temperature;
    # the evaporator closes the balance (bottoms heated to S21's temperature)
    d = f("S20")
    v = {c: k * (REFLUX_C301 + 1) for c, k in d.items()}
    q6 = (enthalpy(v, T_TOP_C301, True, comps) - enthalpy(v, T_TOP_C301, False, comps)
          + enthalpy(d, T_TOP_C301, False, comps) - h("S20"))
    q5 = q6 + h("S20") + h("S21") - h("S19")
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q6"] = {"duty": round(q6, 1)}

    # D-401: the free water and the nitric acid evaporated and the crystals heated to the dryer's
    # outlet, at the dryer's efficiency
    q7 = (enthalpy(f("S23"), T_VAP_D401, True, comps) + h("S22") - h("S16")) / DRYER_EFFICIENCY
    out["Q7"] = {"duty": round(q7, 1)}

    # power: the reactor's agitation (liquid volume = residence time x liquor flow) and the
    # liquor pumps (P1), the centrifuge (P2), the vacuum pump (P3), the dryer (P4)
    vol_m3 = mass("S05") / RHO_LIQUOR * RESIDENCE_H
    p_pumps = (mass("S05") + mass("S21")) / RHO_LIQUOR / 3600.0 * DP_LOOP_KPA / ETA_PUMP
    out["P1"] = {"duty": round((vol_m3 * AGITATION_KW_M3 + p_pumps) / ETA_DRIVE, 1)}
    out["P2"] = {"duty": round(P_CENTRIFUGE_KW / ETA_DRIVE, 1)}
    out["P3"] = {"duty": round(P_VACUUM_KW / ETA_DRIVE, 1)}
    out["P4"] = {"duty": round(P_DRYER_KW / ETA_DRIVE, 1)}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    q1, q2, q3 = duty_of("Q1"), duty_of("Q2"), duty_of("Q3")
    product = mass("S22") / 1000.0  # t/h
    x_prod = f("S22")
    oxa_kg = x_prod["OXA"] * comps["OXA"]["molar_mass"]
    n2o_kg = f("S12").get("N2O", 0.0) * comps["N2O"]["molar_mass"]
    no_kg = f("S12").get("NO", 0.0) * comps["NO"]["molar_mass"]
    ml = f("S14")
    ml_mass = {c: n * comps[c]["molar_mass"] for c, n in ml.items()}
    ml_total = sum(ml_mass.values())
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"conversion duties (propagate): Q1 {q1} kW, Q2 {q2} kW, Q3 {q3} kW")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    print("mother liquor S14, wt%: " + ", ".join(
        f"{c} {100 * m / ml_total:.2f}" for c, m in ml_mass.items()))
    print(f"product: {oxa_kg / mass('S22'):.5f} kg oxalic acid (anhydrous) per kg, "
          f"H2O/OXA {x_prod['H2O'] / x_prod['OXA']:.4f} mol/mol")
    print(f"N2O {1000 * n2o_kg / oxa_kg:.2f} kg per t anhydrous acid; NO {no_kg:.3f} kg/h")
    steam = out["Q5"]["duty"] + out["Q7"]["duty"]
    power = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4"))
    cooling = out["Q4"]["duty"] + out["Q6"]["duty"] + (q1 or 0.0) + (q2 or 0.0) + (q3 or 0.0)
    print(f"per t of product: LP steam {steam / product:.1f} kWh, power {power / product:.1f} kWh,"
          f" cooling water {cooling / product:.1f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
