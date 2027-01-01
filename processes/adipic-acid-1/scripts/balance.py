"""What core cannot calculate in the adipic acid plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the nitric acid to cyclohexanone ratio of
the reactor feed and the mother liquor purge), the conversion steps R101, R102 and R301, the
component separators, the splitters and the two recycles (tears S05 and S29), and writes the
duties of the conversion steps: Q1 (R101, liquid basis), Q2 (R102) and Q3 (R301, ideal-gas
elements basis) (core ADR 0059). This script reads the streams propagate wrote and gives what
core has no model for (DESIGN.md L-2, L-3):

- the outlet temperatures of the adiabatic mixers M101 (S05) and M301 (S17) and of the air
  compressor K101 (S04);
- every other duty and power (kW): the energy streams Q4 to Q11 and P1 to P3.

Enthalpy basis: liquids (and the wet crystals, counted as liquid) from 298.15 K at the constant
liquid heat capacities of process/materials.yaml; vapours from the liquid at 298.15 K through the
heat of vaporization at 298.15 K and the ideal-gas heat capacity of process/materials.yaml;
the permanent gases (N2O, NO, CO2, N2, O2) as ideal gases. Crystallising adipic acid releases,
and dissolving it takes up, its heat of fusion (36.3 kJ/mol, chemicals 1.5.2), a stand-in for
the heat of solution (ASSUMED, D-009). The heats of solution of the other acids and of dilution
of nitric acid are not counted.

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
# CRC_HVAP_298; cyclohexanone and cyclohexanol DIPPR, Perry 8th ed.), DESIGN.md SRC-8
HVAP_298 = {"H2O": 43987.0, "HNO3": 39100.0, "CHN": 45185.0, "CHOL": 62047.0}
GASES = ("N2O", "NO", "CO2", "N2", "O2")
H_CRYST_AA = 36300.0  # kJ/kmol, heat of fusion of adipic acid (chemicals 1.5.2), ASSUMED proxy

# design choices (DESIGN.md D-009), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-101
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.70  # liquor pumps
RHO_LIQUOR = 1300.0  # kg/m3, the circulating liquor (ASSUMED)
DP_LOOP_KPA = 400.0  # pressure the liquor pumps raise around the loop (ASSUMED)
P_CENTRIFUGES_KW = 150.0  # K-201's and K-401's centrifuges (ASSUMED, no open source)
P_DRYER_KW = 60.0  # dryer fans and solids handling (ASSUMED)
REFLUX_C201 = 0.5  # reflux per distillate of the water column (mol), ASSUMED
T_TOP_C201 = 318.15  # K, the water column's top at 10 kPa(a), ASSUMED
T_VAP_C202 = 373.15  # K, the purge evaporator's vapour, ASSUMED
T_VAP_D401 = 353.15  # K, the dryer's vapour
DRYER_EFFICIENCY = 0.65  # heat to the evaporated water and product per heat supplied, ASSUMED


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return comps, streams, energy


def kmol(stream, comps, case):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"][case]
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


def solve_t(target_kw, flows, vapour, comps, lo=250.0, hi=900.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, vapour, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def balance(case, comps, streams, energy):
    temps: dict[str, float] = {}

    def t_of(sid):
        if sid in temps:
            return temps[sid]
        return streams[sid]["state"][case]["temperature"]["value"]

    def p_of(sid):
        return streams[sid]["state"][case]["pressure"]["value"]

    def is_vapour(sid):
        return streams[sid]["state"][case].get("phase", {}).get("value") == "vapor"

    def f(sid):
        return kmol(streams[sid], comps, case)

    def mass(sid):
        return streams[sid]["state"][case]["flow"]["value"]

    def h(sid, t=None, vapour=None):
        v = is_vapour(sid) if vapour is None else vapour
        return enthalpy(f(sid), t_of(sid) if t is None else t, v, comps)

    def mix(out_sid, in_sids):
        temps[out_sid] = solve_t(sum(h(s) for s in in_sids), f(out_sid), is_vapour(out_sid),
                                 comps)
        return temps[out_sid]

    def duty_of(qid):
        return energy[qid].get("state", {}).get(case, {}).get("duty", {}).get("value")

    out: dict[str, dict] = {}

    # K-101: isentropic ideal-gas compression of the process air (S03 to S04)
    n_air = f("S03")
    t1 = t_of("S03")
    n = sum(n_air.values())
    cp = sum(k * (h_ig(comps[c], t1 + 1) - h_ig(comps[c], t1)) for c, k in n_air.items()) / n
    t2s = t1 * (p_of("S04") / p_of("S03")) ** (R / cp)
    w = (enthalpy(n_air, t2s, True, comps) - enthalpy(n_air, t1, True, comps)) / ETA_COMPRESSOR
    temps["S04"] = solve_t(enthalpy(n_air, t1, True, comps) + w, n_air, True, comps)
    out["P1"] = {"duty": round(w / ETA_DRIVE, 1)}

    # M101 and M301: adiabatic mixing
    mix("S05", ("S01", "S02", "S12", "S23", "S26", "S34"))
    mix("S17", ("S14", "S16"))

    # C-201: water column. Condenser: (R + 1) x the distillate condensed at the top temperature,
    # the distillate then cooled to its stream's temperature; the reboiler closes the column's
    # balance and takes R-301's heat Q3 (propagate) first, the rest LP steam (Q4)
    d = f("S20")
    v = {c: k * (REFLUX_C201 + 1) for c, k in d.items()}
    q5 = (enthalpy(v, T_TOP_C201, True, comps) - enthalpy(v, T_TOP_C201, False, comps)
          + enthalpy(d, T_TOP_C201, False, comps) - h("S20"))
    reb201 = q5 + h("S20") + h("S21") - h("S08")
    q3 = duty_of("Q3") or 0.0
    q4 = reb201 - q3
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}

    # K-201: cooling crystallisation of the concentrated liquor (S21 to S22 and S25), with the
    # heat of crystallisation of the adipic acid that crystallises (in the cake, less what the
    # cake's adhering liquor holds dissolved: the liquor's adipic acid share of the cake's)
    aa_ml = f("S25").get("AA", 0.0)
    liq_ml = sum(f("S25").values())
    cake = f("S22")
    adhering = sum(k for c, k in cake.items() if c != "AA")
    aa_cryst = cake.get("AA", 0.0) - adhering * aa_ml / (liq_ml - aa_ml)
    q6 = h("S21") - h("S22") - h("S25") + aa_cryst * H_CRYST_AA / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # liquor pumps around the oxidation loop and the centrifuges (P2)
    p_pumps = mass("S05") / RHO_LIQUOR / 3600.0 * DP_LOOP_KPA / ETA_PUMP
    out["P2"] = {"duty": round((p_pumps + P_CENTRIFUGES_KW) / ETA_DRIVE, 1)}

    # C-202: purge evaporator (US 5,210,297 step a): the overhead evaporated (Q7 with the melt
    # heated to 403 K), condensed and cooled (Q8)
    vap = f("S26")
    q7 = enthalpy(vap, T_VAP_C202, True, comps) + h("S27") - h("S24")
    q8 = enthalpy(vap, T_VAP_C202, True, comps) - h("S26")
    out["Q7"] = {"duty": round(q7, 1)}
    out["Q8"] = {"duty": round(q8, 1)}

    # M-401 dissolver: the crude crystals dissolved in hot water (heat of solution taken as the
    # heat of fusion), heated to S30's temperature (Q9)
    aa_dis = aa_cryst
    q9 = h("S30") - h("S22") - h("S28") - h("S29") + aa_dis * H_CRYST_AA / 3600.0
    out["Q9"] = {"duty": round(q9, 1)}

    # K-401: recrystallisation by cooling (Q10), with the heat of crystallisation
    aa_cryst2 = f("S31").get("AA", 0.0) - sum(k for c, k in f("S31").items() if c != "AA") * (
        f("S32").get("AA", 0.0) / (sum(f("S32").values()) - f("S32").get("AA", 0.0)))
    q10 = h("S30") - h("S31") - h("S32") + aa_cryst2 * H_CRYST_AA / 3600.0
    out["Q10"] = {"duty": round(q10, 1)}

    # D-401: the cake's water and acid evaporated and the product heated (Q11), at the dryer's
    # efficiency; its fans and solids handling (P3)
    q11 = (enthalpy(f("S35"), T_VAP_D401, True, comps) + h("S33") - h("S31")) / DRYER_EFFICIENCY
    out["Q11"] = {"duty": round(q11, 1)}
    out["P3"] = {"duty": round(P_DRYER_KW / ETA_DRIVE, 1)}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    q1 = duty_of("Q1")
    q2 = duty_of("Q2")
    product = mass("S33") / 1000.0  # t/h
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-101 Q1 (propagate) {q1} kW; R-102 Q2 {q2} kW; R-301 Q3 {q3} kW to C-201, whose "
          f"reboiler needs {reb201:.1f} kW -> LP steam Q4 {q4:.1f} kW")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    steam = sum(out[k]["duty"] for k in ("Q4", "Q7", "Q9", "Q11"))
    power = sum(out[k]["duty"] for k in ("P1", "P2", "P3"))
    cooling = sum(out[k]["duty"] for k in ("Q5", "Q6", "Q8", "Q10")) + (q1 or 0.0) + (q2 or 0.0)
    print(f"per t of product: LP steam {steam / product:.1f} kWh, power {power / product:.1f} kWh,"
          f" cooling water {cooling / product:.1f} kWh")
    if q4 < 0:
        raise SystemExit("R-301's heat exceeds C-201's reboiler: route the excess (D-009)")

    return out


def main() -> None:
    data = load()
    cases = {case: balance(case, *data) for case in data[1]["S13"]["state"]}
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
