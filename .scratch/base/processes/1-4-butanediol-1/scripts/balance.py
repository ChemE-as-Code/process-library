"""What core cannot calculate in the 1,4-butanediol plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the acetylene excess and the hydrogen
ratio), the conversion reactors R101 and R201, the component separators, the purges and the
three recycles (tears S8, S11, S19). This script reads the streams propagate wrote and gives
what core has no model for (DESIGN.md L-2, L-3):

- the temperatures of the streams core does not derive: the outlets of the mixers M101 (S3),
  M102 (S5), M201 (S14) and M301 (S28), and K-201's discharge (S15);
- every duty and power (kW), the energy streams Q1 to Q13 and P1 to P5.

One enthalpy basis, the formation enthalpies at 298.15 K (so the heats of reaction are in the
balances of R-101 and R-201): a liquid component at Hf(liquid) + cp_liquid (T - 298.15), a gas
or vapour at Hf(ideal gas) + the integral of its ideal-gas heat capacity. Acetylene, CO2,
hydrogen and nitrogen are gases in every stream (their solution in the liquids is not modelled,
DESIGN.md L-5). Dissolved formaldehyde takes its gas value less its heat of solution in water.
Every number is a single fact as `chemicals` 1.5.2 or `thermo` 0.6.1 package it (DESIGN.md
SRC-7), or ASSUMED where so marked.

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
R = 8.314462618  # kJ/(kmol K)

# Formation enthalpies at 298.15 K, kJ/kmol (chemicals 1.5.2, SRC-7). Gas: ATcT for acetylene,
# CO2, water, methanol and formaldehyde; CRC for the propanol, butanol and 1,4-butanediol; Yaws
# for butynediol and propargyl alcohol and Joback for the acetal (estimates, the only values
# packaged). Liquid: ATcT (water, methanol) and CRC (1,4-butanediol, 1-propanol, 1-butanol);
# butynediol, propargyl alcohol and the acetal as gas less thermo's Morgan-Kobayashi heat of
# vaporization at 298.15 K (100.33, 49.77, 92.50 kJ/mol), ASSUMED; dissolved formaldehyde as gas
# less its heat of solution in water, 62.0 kJ/mol (ASSUMED, as formaldehyde-1's balance).
HF_GAS = {
    "C2H2": 228320.0, "CO2": -393474.0, "H2": 0.0, "N2": 0.0, "H2O": -241822.0,
    "CH3OH": -200700.0, "HCHO": -109160.0, "PA": 42200.0, "BYD": -155000.0,
    "BDO": -428700.0, "NPROH": -255100.0, "NBUOH": -274900.0, "ACETAL": -564420.0,
}
HF_LIQ = {
    "H2O": -285825.0, "CH3OH": -238400.0, "HCHO": -109160.0 - 62000.0,
    "PA": 42200.0 - 49770.0, "BYD": -155000.0 - 100330.0, "BDO": -505300.0,
    "NPROH": -302600.0, "NBUOH": -327300.0, "ACETAL": -564420.0 - 92500.0,
}
GASES = ("C2H2", "CO2", "H2", "N2")
# Ideal-gas heat capacities, cp/R = a0 + a1 T + a2 T^2 + a3 T^3, cubics fitted by us over
# 298-700 K to thermo 0.6.1's default method (HEOS fits for acetylene, CO2, hydrogen, nitrogen,
# water and methanol; TRCIG for formaldehyde, 1-propanol and 1-butanol; Joback for propargyl
# alcohol, butynediol, 1,4-butanediol and the acetal), within 0.4 % (SRC-7)
CP_IG = {
    "C2H2": (2.7574, 0.0091488, -9.9541e-08, 6.2407e-11),
    "CO2": (2.2136, 0.0099356, -9.0251e-06, 3.5471e-09),
    "H2": (3.0215, 0.0027586, -5.1504e-06, 3.2569e-09),
    "N2": (3.6828, -0.001251, 2.4591e-06, -9.1036e-10),
    "H2O": (4.1258, -0.0013917, 4.362e-06, -2.2761e-09),
    "CH3OH": (3.4359, 0.0025135, 1.576e-05, -1.1744e-08),
    "HCHO": (3.6975, -0.0012682, 1.3006e-05, -8.4594e-09),
    "PA": (2.313, 0.02753, -1.9933e-05, 6.3372e-09),
    "BYD": (4.0061, 0.032174, -1.167e-05, -6.6235e-10),
    "BDO": (1.1828, 0.054339, -3.0621e-05, 6.7353e-09),
    "NPROH": (1.2151, 0.03292, -6.7026e-06, -5.0595e-09),
    "NBUOH": (0.38698, 0.047431, -1.6144e-05, -3.0046e-09),
    "ACETAL": (-2.0132, 0.10382, -5.3414e-05, 8.3804e-09),
}
# water's vapour pressure at R-101's 368.15 K, kPa (chemicals 1.5.2, IAPWS-95), for the water
# the reactor's off-gas carries to the condenser E-101 (Raoult's law on the liquid's water)
PSAT_H2O_R101 = 84.61

# design choices (DESIGN.md D-004 to D-008), ASSUMED
ETA_LIQUID_RING = 0.45  # isothermal efficiency of the liquid-ring compressor K-101
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-201
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.70
P2_AGITATION_KW = 300.0  # R-101's agitators and the catalyst filters' slurry pumps
R201_CIRCULATION = 200.0  # liquid circulated per liquid fed (US 6 262 317 B1: preferably 200:1)
R201_CIRC_DP_KPA = 300.0  # its pump's pressure rise (US 6 262 317 B1: about 2-5 bar)
RHO_LIQ = 1050.0  # kg/m3 of the aqueous liquors, ASSUMED
P5_DISTILLATION_KW = 150.0  # vacuum pumps of EV-301, C-301 and C-302 and the column pumps
C101_REFLUX, C101_T_TOP = 0.5, 370.0  # reflux on the stripped overhead; its top at 120 kPa(a),
# near water's boiling point (formaldehyde in water is methylene glycol, far less volatile than
# the monomer Raoult's law would take; L-2)
EV301_T_VAP = 355.0  # the vapour leaving the rectifying section, near its 353.8 K bubble point at 50 kPa(a)
C301_REFLUX, C301_T_TOP = 1.0, 333.2  # the top at 20 kPa(a), water's boiling point there
C302_REFLUX = 1.0  # the top at 5 kPa(a), the distillate at its bubble point (S25)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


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


def h_gas(c, t):
    a = CP_IG[c]
    def integral(tt):
        return sum(a[i] * tt ** (i + 1) / (i + 1) for i in range(len(a)))
    return HF_GAS[c] + R * (integral(t) - integral(T0))


def h_liq(c, t, comps):
    return HF_LIQ[c] + comps[c]["liquid_heat_capacity"] * (t - T0)


def enthalpy(flows, t, phase, comps):
    """kW of component flows (kmol/h) at t: a liquid's condensables liquid, the gases gas."""
    total = 0.0
    for c, n in flows.items():
        if c in GASES or phase == "vapor":
            total += n * h_gas(c, t)
        else:
            total += n * h_liq(c, t, comps)
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, phase, comps, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, phase, comps) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    fs, comps, streams = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def f(sid):
        return kmol(streams[sid], comps)

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def h(sid, t=None, phase=None):
        s = streams[sid]
        return enthalpy(f(sid), t if t is not None else t_of(sid),
                        phase or state(s, "phase", "liquid"), comps)

    def mix(out_sid, in_sids):
        t = solve_t(sum(h(s) for s in in_sids), f(out_sid), state(streams[out_sid], "phase"), comps)
        temps[out_sid] = t
        return t

    def column_condenser(sid, t_top, reflux, t_out=None):
        """Condense (1 + R) x the distillate's vapour at t_top; cool the distillate to t_out."""
        d = f(sid)
        v = enthalpy(d, t_top, "vapor", comps) - enthalpy(d, t_top, "liquid", comps)
        q = (1.0 + reflux) * v
        if t_out is not None:
            q += enthalpy(d, t_top, "liquid", comps) - enthalpy(d, t_out, "liquid", comps)
        return q

    # ---- ethynylation ------------------------------------------------------------------
    mix("S3", ("S1", "S8"))
    mix("S5", ("S2", "S11"))
    # K-101: liquid-ring compressor, isothermal work over its efficiency; the heat of
    # compression goes to the seal water and its cooler (counted with E-101 in Q2)
    n3 = sum(f("S3").values())
    p_ratio = state(streams["S4"], "pressure") / state(streams["S3"], "pressure")
    w_iso = n3 * R * t_of("S3") * math.log(p_ratio) / 3600.0
    p1 = w_iso / ETA_LIQUID_RING / ETA_DRIVE
    q_seal = h("S3") + w_iso / ETA_LIQUID_RING - h("S4")
    out["P1"] = {"duty": round(p1, 1)}
    out["P2"] = {"duty": P2_AGITATION_KW}

    # R-101's effluent S6: the off-gas leaves saturated with water (Raoult on the liquid's
    # water at R-101's temperature), condensed back in E-101 (Q2)
    f6 = f("S6")
    liq = {c: n for c, n in f6.items() if c not in GASES}
    x_w = liq.get("H2O", 0.0) / sum(liq.values())
    p6 = state(streams["S6"], "pressure")
    p_w = x_w * PSAT_H2O_R101
    dry = sum(n for c, n in f6.items() if c in GASES)
    n_w_vap = dry * p_w / (p6 - p_w)
    t6 = t_of("S6")
    h6 = enthalpy(f6, t6, "liquid", comps) + n_w_vap * (h_gas("H2O", t6) - h_liq("H2O", t6, comps)) / 3600.0
    q1 = h("S4") + h("S5") + P2_AGITATION_KW - h6
    out["Q1"] = {"duty": round(q1, 1)}
    q2 = h6 - h("S7", phase="vapor") - h("S10") + q_seal
    out["Q2"] = {"duty": round(q2, 1)}

    # C-101: the condenser on the overhead (Q4), the reboiler on R-201's LP steam (Q3)
    q4 = column_condenser("S11", C101_T_TOP, C101_REFLUX, t_of("S11"))
    q3 = q4 + h("S11") + h("S12") - h("S10")
    out["Q3"] = {"duty": round(q3, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # ---- hydrogenation -----------------------------------------------------------------
    mix("S14", ("S13", "S19"))
    f14 = f("S14")
    t14 = t_of("S14")
    n14 = sum(f14.values())
    cp = sum(n * (h_gas(c, t14 + 1) - h_gas(c, t14)) for c, n in f14.items()) / n14
    ratio = state(streams["S15"], "pressure") / state(streams["S14"], "pressure")
    t15s = t14 * ratio ** (R / cp)
    w_s = enthalpy(f14, t15s, "vapor", comps) - enthalpy(f14, t14, "vapor", comps)
    w = w_s / ETA_COMPRESSOR
    temps["S15"] = solve_t(enthalpy(f14, t14, "vapor", comps) + w, f14, "vapor", comps)
    out["P3"] = {"duty": round(w / ETA_DRIVE, 1)}

    # R-201's pumps: the liquid circulation through the steam-raising cooler and the feed pump
    # P-201 (C-101's bottoms from 130 to 3100 kPa(a)); their work ends as heat in R-201
    m12 = streams["S12"]["state"]["design"]["flow"]["value"]
    v12 = m12 / RHO_LIQ / 3600.0  # m3/s
    w_circ = R201_CIRCULATION * v12 * R201_CIRC_DP_KPA / ETA_PUMP
    w_feed = v12 * (state(streams["S12"], "pressure") - 130.0) / ETA_PUMP
    p4 = (w_circ + w_feed) / ETA_DRIVE
    out["P4"] = {"duty": round(p4, 1)}

    # R-201: its heat (with the pumps' work) raises LP steam for C-101 (Q3) and EV-301 (Q5);
    # the rest to the trim cooler (Q6)
    q_r201 = h("S12") + h("S15") + w_circ + w_feed - h("S16")

    # V-201: the effluent's gas cooled to 313 K (the water it carries condensed back), Q7
    q7 = h("S16") - h("S17", phase="vapor") - h("S20")
    out["Q7"] = {"duty": round(q7, 1)}

    # ---- evaporation and distillation --------------------------------------------------
    # EV-301: S20 flashes into the evaporator at 50 kPa(a); the vapour leaves the rectifying
    # section at EV301_T_VAP and is condensed and cooled to S21 (Q8); LP steam closes it (Q5)
    q8 = enthalpy(f("S21"), EV301_T_VAP, "vapor", comps) - h("S21")
    q5 = h("S21") + h("S22") + q8 - h("S20")
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q8"] = {"duty": round(q8, 1)}
    q6 = q_r201 - q3 - q5
    out["Q6"] = {"duty": round(q6, 1)}

    # C-301 (Q9 reboiler on MP steam, Q10 condenser)
    q10 = column_condenser("S23", C301_T_TOP, C301_REFLUX, t_of("S23"))
    q9 = q10 + h("S23") + h("S24") - h("S22")
    out["Q9"] = {"duty": round(q9, 1)}
    out["Q10"] = {"duty": round(q10, 1)}

    # C-302 (Q11 reboiler on MP steam, Q12 condenser); the distillate S25 at its bubble point
    q12 = column_condenser("S25", t_of("S25"), C302_REFLUX)
    q11 = q12 + h("S25") + h("S27") - h("S24")
    out["Q11"] = {"duty": round(q11, 1)}
    out["Q12"] = {"duty": round(q12, 1)}

    # E-302: the product cooled to storage (Q13); M301: the two condensates
    out["Q13"] = {"duty": round(h("S25") - h("S26"), 1)}
    mix("S28", ("S21", "S23"))
    out["P5"] = {"duty": P5_DISTILLATION_KW}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    # the plant's overall energy balance: feeds + steam + power = products + cooling water
    feeds = h("S1") + h("S2") + h("S13")
    prods = (h("S9", phase="vapor") + h("S18", phase="vapor") + h("S26") + h("S27")
             + h("S28"))
    heat_in = q9 + q11 + p1 + P2_AGITATION_KW + w / ETA_DRIVE + p4 + P5_DISTILLATION_KW
    cw = sum(out[q]["duty"] for q in ("Q1", "Q2", "Q4", "Q6", "Q7", "Q8", "Q10", "Q12", "Q13"))
    # the drives' losses (1 - ETA_DRIVE) and the P5 allowance end outside the streams
    losses = (p1 + w / ETA_DRIVE + p4) * (1 - ETA_DRIVE) + P5_DISTILLATION_KW
    imbalance = feeds + heat_in - prods - cw - losses
    product = streams["S26"]["state"]["design"]["flow"]["value"]
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-101: off-gas water {n_w_vap:.1f} kmol/h (x_w {x_w:.3f}); heat to CW {q1:.1f} kW")
    print(f"R-201 heat {q_r201:.1f} kW: C-101 {q3:.1f}, EV-301 {q5:.1f}, trim {q6:.1f}")
    print(f"overall energy balance closes within {imbalance:.2f} kW")
    print(f"per kg: MP steam {(q9 + q11) / product:.4f} kWh, cooling water {cw / product:.4f} kWh,"
          f" electricity {(p1 + P2_AGITATION_KW + w / ETA_DRIVE + p4 + P5_DISTILLATION_KW) / product:.4f} kWh")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    if q6 < 0:
        raise SystemExit("R-201's heat does not cover C-101 and EV-301: import steam (D-008)")
    if abs(imbalance) > 1.0:
        raise SystemExit(f"energy balance open by {imbalance:.1f} kW")
    write_balance_output({"design": out})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
