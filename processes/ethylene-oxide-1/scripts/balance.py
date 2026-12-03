"""What core cannot calculate in the ethylene oxide plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate and the reactor feed of US 7 193 094 B2
Example 1), the conversion steps R101 and R201, the component separators, the splitters and the
three recycles (tears S3, S21, S23), and writes R101's duty Q1 on the elements basis from the
ideal-gas data of process/materials.yaml and R201's duty Q8 on Hess's path for a liquid step
(core ADR 0059). This script reads the streams propagate wrote and gives what core has no model
for:

- the temperatures of the streams core does not derive (DESIGN.md L-4): the outlets of the
  adiabatic mixers M101 (S4), M102 (S6), M103 (S3), M104 (S15) and M201 (S24), the cycle gas
  at K-101's discharge (S16, S17, S18) and the rich absorbent leaving the adiabatic absorber
  (S22);
- every other duty and power (kW), the energy streams Q2 to Q7, Q9 to Q15 and P1 to P6, on one
  enthalpy basis: liquids from 298.15 K at a constant heat capacity, vapours from the liquid at
  298.15 K through the heat of vaporization at 298.15 K and the ideal-gas heat capacity of
  process/materials.yaml; the permanent gases (also where the absorbent carries them dissolved)
  as ideal gases. The heats of vaporization are the differences of the liquid and ideal-gas
  formation enthalpies, so the vapour is the ideal gas that R-101's duty uses and the dissolved
  ethylene oxide is the liquid that R201's heat of hydrolysis uses. No property package of core
  covers these mixtures (DESIGN.md L-2): heats of mixing (ethylene oxide in water, glycol in
  water) are left out, and the heat of absorption of ethylene oxide is taken as its heat of
  condensation.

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

# liquid heat capacities, kJ/(kmol K): process/materials.yaml (thermo 0.6.1, mean over 313-410 K)
CONDENSABLE = ("H2O", "EO", "MEG")
# heats of vaporization at 298.15 K from the liquid to the ideal gas, kJ/kmol: the difference of
# the gas and liquid standard formation enthalpies of chemicals 1.5.2 (DESIGN.md SRC-5):
# water ATcT -241.822 - (-285.825); ethylene oxide ATcT gas -52.68, CRC liquid -78.0; ethylene
# glycol ATcT gas -389.42, CRC liquid -460.0 kJ/mol
HVAP_298 = {"H2O": 44003.0, "EO": 25320.0, "MEG": 70580.0}

# design choices (DESIGN.md D-008), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-101 and of each stage of K-102
ETA_DRIVE = 0.95  # motor and gear
REGEN_KJ_PER_KG_CO2 = 3000.0  # hot carbonate regenerator steam per kg CO2 stripped
C104_REFLUX = 1.0  # reflux ratio of the EO column (mol reflux per mol distillate)
C104_TOP_T = 314.0  # condensing temperature of ethylene oxide at 300 kPa(a) (thermo)
C105_TOP_T = 373.15  # the bleed concentrator's vapour, atmospheric
CHILLER_COP = 3.0  # refrigeration unit of the EO product chiller (evaporating near 278 K)
PUMP_EFF = 0.65  # lean absorbent pumps, hydraulic efficiency
LEAN_DENSITY = 1000.0  # kg/m3, the lean absorbent (water with about 9 wt% glycol)
CARBONATE_PUMPS_KW = 300.0  # solution pumps of A-101
AUX_KW = 150.0  # EO column reflux and bottoms pumps, condensate, bleed and product pumps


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


def cp_ig(comp, t):
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(a[i] * t ** i for i in range(len(a)))


def enthalpy(flows, t, phase, comps):
    """kW of a stream on the basis of the module docstring."""
    total = 0.0
    for c, n in flows.items():
        if phase == "liquid" and c in CONDENSABLE:
            h = comps[c]["liquid_heat_capacity"] * (t - T0)
        elif c in CONDENSABLE:
            h = HVAP_298[c] + h_ig(comps[c], t)
        else:  # permanent gases, also where a liquid carries them
            h = h_ig(comps[c], t)
        total += n * h
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=250.0, hi=800.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def compress(flows, t_in, ratio, comps):
    """Isentropic ideal-gas compression with the mean cp at the inlet: (work kW, outlet K)."""
    n = sum(flows.values())
    cp = sum(f * cp_ig(comps[c], t_in) for c, f in flows.items()) / n
    t_s = t_in * ratio ** (R / cp)
    w_s = enthalpy(flows, t_s, "vapor", comps) - enthalpy(flows, t_in, "vapor", comps)
    w = w_s / ETA_COMPRESSOR
    t_out = solve_t(enthalpy(flows, t_in, "vapor", comps) + w, flows, "vapor", comps)
    return w, t_out


def main() -> None:
    comps, streams, energy = load()
    temps: dict[str, float] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(kmol(s, comps), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "vapor"), comps)

    def mix(out_sid, in_sids):
        """An adiabatic mixer's outlet temperature from its inlets' enthalpy."""
        t = solve_t(sum(h(s) for s in in_sids), kmol(streams[out_sid], comps),
                    state(streams[out_sid], "phase"), comps)
        temps[out_sid] = t
        return t

    def duty(eid):
        return energy[eid]["state"]["design"]["duty"]["value"]

    out: dict[str, dict] = {}

    # ---- cycle gas: K-102 (light ends, two stages, intercooled), M104, K-101, M103
    f13 = kmol(streams["S13"], comps)
    ratio = state(streams["S14"], "pressure") / state(streams["S13"], "pressure")
    stage = ratio ** 0.5
    w102 = 0.0
    q15 = 0.0
    t_in = t_of("S13")
    for _ in range(2):
        w, t_out = compress(f13, t_in, stage, comps)
        w102 += w
        q15 += enthalpy(f13, t_out, "vapor", comps) - enthalpy(f13, t_of("S14"), "vapor", comps)
        t_in = t_of("S14")
    out["P2"] = {"duty": round(w102 / ETA_DRIVE, 1)}
    out["Q15"] = {"duty": round(q15, 1)}

    mix("S15", ("S12", "S14"))
    f15 = kmol(streams["S15"], comps)
    w101, t16 = compress(f15, temps["S15"],
                         state(streams["S16"], "pressure") / state(streams["S15"], "pressure"), comps)
    out["P1"] = {"duty": round(w101 / ETA_DRIVE, 1)}
    for sid in ("S16", "S17", "S18"):
        temps[sid] = t16

    # ---- A-101: regenerator steam per kg of CO2 stripped (Q2, raised in R-101), rejected with
    # the gas's sensible change to cooling water (Q12); solution pumps (P4)
    co2_kg = kmol(streams["S19"], comps).get("CO2", 0.0) * comps["CO2"]["molar_mass"]
    q2 = co2_kg * REGEN_KJ_PER_KG_CO2 / 3600.0
    q12 = q2 + h("S17") - h("S19") - h("S20")
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q12"] = {"duty": round(q12, 1)}
    out["P4"] = {"duty": CARBONATE_PUMPS_KW}

    mix("S3", ("S18", "S20"))
    mix("S4", ("S1", "S2", "S3"))
    mix("S6", ("S4", "S5"))

    # ---- E-101/E-102: the feed S6 heated to S7 by the effluent S8 (Q6), the rest of the
    # effluent's cooling to S9 on cooling water (Q7)
    q6 = h("S7") - h("S6")
    q7 = h("S8") - h("S9") - q6
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q7"] = {"duty": round(q7, 1)}

    # ---- C-101: adiabatic absorber; the rich absorbent's temperature from its balance
    t22 = solve_t(h("S9") + h("S21") - h("S10"), kmol(streams["S22"], comps), "liquid", comps)
    temps["S22"] = t22

    # ---- M201 and the stripper C-102: its reboiler closes the balance (Q1 R-101's steam,
    # Q5 imported MP steam)
    mix("S24", ("S22", "S23"))
    q_reb102 = h("S26") + h("S27") - h("S25")

    # ---- E-103: lean absorbent from S29 to S21, the heat to the rich side (Q8, propagate) and
    # to cooling water (Q9); the pumps' work (P3) ends up in the absorbent
    dp = state(streams["S21"], "pressure") - state(streams["S29"], "pressure")
    m29 = streams["S29"]["state"]["design"]["flow"]["value"]
    p3 = m29 / 3600.0 / LEAN_DENSITY * dp / PUMP_EFF
    q8 = duty("Q8")
    q9 = h("S29") + p3 - h("S21") - q8
    out["P3"] = {"duty": round(p3 / ETA_DRIVE, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # ---- C-103: the stripper overhead condensed to 313 K (Q10)
    q10 = h("S26") - h("S13") - h("S30")
    out["Q10"] = {"duty": round(q10, 1)}

    # ---- C-104: condenser at the reflux ratio (Q11); the reboiler (Q3, R-101's steam) closes
    # the balance
    f31 = kmol(streams["S31"], comps)
    v = {c: n * (C104_REFLUX + 1) for c, n in f31.items()}
    q11 = enthalpy(v, C104_TOP_T, "vapor", comps) - enthalpy(v, t_of("S31"), "liquid", comps)
    q3 = q11 + h("S31") + h("S23") - h("S30")
    out["Q11"] = {"duty": round(q11, 1)}
    out["Q3"] = {"duty": round(q3, 1)}
    out["P6"] = {"duty": AUX_KW}

    # ---- E-104: the product chilled from S31 to S32 by a refrigeration unit (P5), its heat and
    # work rejected to cooling water (Q14)
    q_chill = h("S31") - h("S32")
    p5 = q_chill / CHILLER_COP
    out["P5"] = {"duty": round(p5, 1)}
    out["Q14"] = {"duty": round(q_chill + p5, 1)}

    # ---- C-105: the bleed's water evaporated (Q4, R-101's steam) and condensed (Q13)
    f33 = kmol(streams["S33"], comps)
    q13 = enthalpy(f33, C105_TOP_T, "vapor", comps) - h("S33")
    q4 = q13 + h("S33") + h("S34") - h("S28")
    out["Q13"] = {"duty": round(q13, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # ---- R-101: its heat raises steam for Q2, Q3 and Q4; propagate writes what is left (Q1) to
    # the stripper's reboiler, whose rest is imported (Q5)
    q1 = duty("Q1")
    q5 = q_reb102 - q1
    out["Q5"] = {"duty": round(q5, 1)}
    # cross-check of R-101 (printed only, propagate owns Q1): the gas-phase heat released at
    # 298.15 K less the gas's sensible heating from S7 to S8 (ideal gas, no latent heats)
    f7, f8 = kmol(streams["S7"], comps), kmol(streams["S8"], comps)
    ext = f8["EO"] - f7.get("EO", 0.0)
    comb = f7["C2H4"] - f8["C2H4"] - ext
    q_rxn = (ext * 105240.0 + comb * 1323150.0) / 3600.0
    sensible = (sum(n * h_ig(comps[c], t_of("S8")) for c, n in f8.items())
                - sum(n * h_ig(comps[c], t_of("S7")) for c, n in f7.items())) / 3600.0
    shell = q_rxn - sensible

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-101: {ext:.1f} kmol/h EO, {comb:.1f} kmol/h C2H4 burnt; reaction heat {q_rxn:.1f} kW, "
          f"gas heating {sensible:.1f} kW, to the shell {shell:.1f} kW (cross-check); "
          f"Q1 (propagate) {q1} + Q2 {q2:.1f} + Q3 {q3:.1f} + Q4 {q4:.1f} = {q1 + q2 + q3 + q4:.1f} kW")
    print(f"C-102 reboiler {q_reb102:.1f} kW = Q1 {q1} + imported Q5 {q5:.1f}")
    print(f"E-103: lean side {h('S29') + p3 - h('S21'):.1f} kW: Q8 {q8} to the rich side, Q9 {q9:.1f} to cooling water")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    if q5 < 0:
        raise SystemExit("R-101's steam exceeds the stripper's reboiler: route the excess (D-008)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
