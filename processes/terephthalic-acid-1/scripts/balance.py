"""What core cannot calculate in the PTA plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
four design specifications (p-xylene for the rate, the acetic acid and hydrobromic acid
make-ups, the air), the two recycles (tears S15, S21), the conversion steps R101, R102, R103 and
R401 and the component separators. It writes R101's duty (Q1, the LP steam exported: core's
conversion-step duty less the plant's own LP users, which this script gives) and R401's hot-oil
duty (Q12). This script reads the propagated streams and gives what core has no model for:

- the temperature of the reactor's liquid feed S6 (adiabatic mixing);
- the air compressor K-101 (three intercooled stages) and its discharge S5, the expander X-101
  (S26 to S27, its outlet's flow and composition, which a turbine step does not pass on in
  core), the motor power P1 (compressor less expander);
- the off-gas preheat E-103 (Q8 on the reactor's LP steam to 413 K, Q9 on hot oil) to the
  temperature S25 at which the adiabatic catalytic oxidiser reaches 673 K at its outlet (S26);
- the trim condensers of the reactor overhead (Q2), the crude acid crystallisers' flash (Q3),
  the crude acid dryer (Q7), the residue still (Q6), the dehydration column's condenser and
  reboiler (Q5, Q4: a heteroazeotropic distillation with n-propyl acetate, its azeotrope from
  thermo's vapour pressures for two immiscible liquids);
- the purification's heat recovery: the mother liquor heating the demineralised water (E-402,
  Q15, S43, S44), the slurry temperature S34, the flash cascade of five crystallisers preheating
  the slurry (E-401, Q11, S45) with the rest to cooling water (Q13), the PTA dryer (Q14);
- the pumps and an allowance for the other drives (P2, P3).

Enthalpy basis, as core's conversion-step duty (ADR 0059): liquids and solids from 298.15 K at
materials.yaml's constant liquid_heat_capacity (the aromatic acids' solid heat capacity), gases
at their ideal-gas cp polynomial, a condensable in a vapour stream with its heat of
vaporization (thermo 0.6.1 EnthalpyVaporization) at the stream's temperature. Heats of solution
and crystallisation of the aromatic acids are left out (L-3).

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
CAS = {"PX": "106-42-3", "HAC": "64-19-7", "H2O": "7732-18-5", "MA": "79-20-9", "NPA": "109-60-4"}
CONDENSABLE = ("PX", "HAC", "H2O", "MA")

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
AIR_STAGES = 3  # K-101 intercooled stages
AIR_INTERCOOL_K = 313.15  # intercooler outlet
AIR_ETA = 0.82  # isentropic efficiency per stage
EXP_ETA = 0.85  # expander isentropic efficiency
CTO_OUT_K = 673.15  # US 5 961 942 A: the oxidiser's outlet about 400 degC or higher
LP_PREHEAT_K = 413.15  # what the reactor's LP steam (425 K) can heat the off-gas to
C301_P_KPA = 101.325  # the dehydration column's top
C301_BOILUP_FACTOR = 1.3  # boil-up over the azeotrope minimum, for the organic reflux the acid
#                            and water separation needs (ASSUMED)
CRY_STAGES = 5  # flash crystallisers of the purification
APPROACH_K = 10.0  # preheat approach to each crystalliser's vapour
E402_COLD_END_K = 15.0  # the mother liquor leaves 15 K above the water's 298.15 K
PUMP_EFF = 0.65
DRIVES_KW = {"oxidation": 1000.0, "purification": 1000.0}  # agitators, filters, dryers, conveying
RHO = 1000.0  # kg/m3, every pumped liquid (ASSUMED; acetic acid 1049, the slurries more)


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
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    from thermo import Chemical

    if c not in _CHEM:
        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def hvap(c: str, t: float) -> float:
    """kJ/kmol at t (thermo 0.6.1 EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(t)


def psat(c: str, t: float) -> float:
    """kPa at t (thermo 0.6.1 VaporPressure)."""
    return chem(c).VaporPressure(t) / 1000.0


def cp_ig(comp: dict, t: float) -> float:
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k * t**i for i, k in enumerate(a))


def h_ig(comp: dict, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def s_ig(comp: dict, t: float) -> float:
    a = comp["ideal_gas"]["cp_R"]
    return R * (a[0] * math.log(t / T0) + sum(k / i * (t**i - T0**i) for i, k in enumerate(a) if i))


def h(n: dict[str, float], t: float, comps: dict, vapour: bool = False) -> float:
    """kW: the stream's sensible enthalpy on the condensed basis (vapour: a condensable with its
    heat of vaporization at t)."""
    total = 0.0
    for c, v in n.items():
        cl = comps[c].get("liquid_heat_capacity")
        if cl is not None:
            total += v * cl * (t - T0)
            if vapour and c in CONDENSABLE:
                total += v * hvap(c, t)
        else:
            total += v * h_ig(comps[c], t)
    return total / 3600.0


def h_form(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: ideal-gas enthalpy with the formation enthalpies (elements basis)."""
    return sum(v * (comps[c]["ideal_gas"]["dHf_298"] + h_ig(comps[c], t)) for c, v in n.items()) / 3600.0


def solve(f, lo: float, hi: float) -> float:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def main() -> None:
    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"]}
    n = {sid: kmol(s, comps) for sid, s in streams.items()
         if s.get("kind") != "energy" and "composition" in s["state"]["design"] and "flow" in s["state"]["design"]}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()
            if s.get("kind") != "energy"}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items() if sid in n}
    out: dict[str, dict] = {}

    # --- S6: the reactor's liquid feed mixed adiabatically
    parts = ("S1", "S2", "S3", "S15", "S21")
    h_in = sum(h(n[p], temp[p], comps) for p in parts)
    t6 = solve(lambda t: h(n["S6"], t, comps) - h_in, 290.0, 480.0)
    out["S6"] = {"temperature": round(t6, 2)}

    # --- K-101: three intercooled stages from 101.325 to 2200 kPa(a)
    air = n["S4"]
    ratio = (streams["S5"]["state"]["design"]["pressure"]["value"]
             / streams["S4"]["state"]["design"]["pressure"]["value"]) ** (1.0 / AIR_STAGES)
    w_comp = 0.0
    t_in = temp["S4"]
    for _ in range(AIR_STAGES):
        s_in = sum(v * s_ig(comps[c], t_in) for c, v in air.items())
        dn = sum(air.values())
        t_is = solve(lambda t: sum(v * s_ig(comps[c], t) for c, v in air.items()) - dn * R * math.log(ratio) - s_in,
                     t_in, t_in + 400.0)
        dh_is = sum(v * (h_ig(comps[c], t_is) - h_ig(comps[c], t_in)) for c, v in air.items())
        dh = dh_is / AIR_ETA
        w_comp += dh / 3600.0
        t_out = solve(lambda t: sum(v * (h_ig(comps[c], t) - h_ig(comps[c], t_in)) for c, v in air.items()) - dh,
                      t_in, t_in + 500.0)
        t_in = AIR_INTERCOOL_K
    out["S5"] = {"temperature": round(t_out, 2)}

    # --- E-103 and the catalytic oxidiser: S25 such that the adiabatic outlet S26 is 673 K
    h26 = h_form(n["S26"], CTO_OUT_K, comps)
    t25 = solve(lambda t: h_form(n["S20"], t, comps) - h26, 300.0, 700.0)
    q8 = sum(v * (h_ig(comps[c], LP_PREHEAT_K) - h_ig(comps[c], temp["S20"])) for c, v in n["S20"].items()) / 3600.0
    q9 = sum(v * (h_ig(comps[c], t25) - h_ig(comps[c], LP_PREHEAT_K)) for c, v in n["S20"].items()) / 3600.0
    out["S25"] = {"temperature": round(t25, 2)}
    out["S26"] = {"temperature": CTO_OUT_K}
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # --- X-101: S26 expanded to 120 kPa(a)
    g = n["S26"]
    p26 = streams["S26"]["state"]["design"]["pressure"]["value"]
    p27 = streams["S27"]["state"]["design"]["pressure"]["value"]
    dn = sum(g.values())
    s26 = sum(v * s_ig(comps[c], CTO_OUT_K) for c, v in g.items())
    t_is = solve(lambda t: sum(v * s_ig(comps[c], t) for c, v in g.items()) + dn * R * math.log(p26 / p27) - s26,
                 250.0, CTO_OUT_K)
    dh_is = sum(v * (h_ig(comps[c], CTO_OUT_K) - h_ig(comps[c], t_is)) for c, v in g.items())
    dh = EXP_ETA * dh_is
    t27 = solve(lambda t: sum(v * (h_ig(comps[c], CTO_OUT_K) - h_ig(comps[c], t)) for c, v in g.items()) - dh,
                250.0, CTO_OUT_K)
    w1 = dh / 3600.0
    out["S27"] = {"temperature": round(t27, 2), "flow": mass["S26"],
                  "composition": dict(streams["S26"]["state"]["design"]["composition"]["values"])}
    out["W1"] = {"duty": round(w1, 1)}
    out["P1"] = {"duty": round(w_comp - w1, 1)}

    # --- V101: the trim condensers; the off-gas keeps its acetic acid and water as vapour
    q2 = (h(n["S7"], temp["S7"], comps) - h(n["S8"], temp["S8"], comps, vapour=True)
          - h(n["S9"], temp["S9"], comps) - h(n["S10"], temp["S10"], comps))
    out["Q2"] = {"duty": round(q2, 1)}

    # --- CR201: the slurry flashed to the filter's temperature (the flash vapour condensed and
    # returned on cooling water)
    q3 = h(n["S10"], temp["S10"], comps) - h(n["S11"], temp["S11"], comps) - h(n["S12"], temp["S12"], comps)
    out["Q3"] = {"duty": round(q3, 1)}

    # --- D201 and E202: liquor evaporated (the vapours go to C-301 as vapour)
    q7 = h(n["S13"], temp["S13"], comps) + h(n["S14"], temp["S14"], comps, vapour=True) - h(n["S11"], temp["S11"], comps)
    q6 = (h(n["S17"], temp["S17"], comps, vapour=True) + h(n["S18"], temp["S18"], comps)
          - h(n["S16"], temp["S16"], comps))
    out["Q7"] = {"duty": round(q7, 1)}
    out["Q6"] = {"duty": round(q6, 1)}

    # --- C-301: heteroazeotropic dehydration with n-propyl acetate. The vapour of two
    # immiscible liquids boils where their vapour pressures add up to the column's pressure.
    t_az = solve(lambda t: psat("H2O", t) + psat("NPA", t) - C301_P_KPA, 330.0, 373.0)
    y_w = psat("H2O", t_az) / C301_P_KPA
    water_top = n["S24"]["H2O"]
    v_az = C301_BOILUP_FACTOR * water_top / y_w  # kmol/h of vapour
    v_npa = v_az * (1.0 - y_w)  # n-propyl acetate in it
    cl_npa = chem("NPA").HeatCapacityLiquid(t_az)  # J/(mol K) = kJ/(kmol K)
    cl_w = comps["H2O"]["liquid_heat_capacity"]
    q5 = (v_az * y_w * hvap("H2O", t_az) + v_npa * hvap("NPA", t_az)
          + (v_az * y_w * cl_w + v_npa * cl_npa) * (t_az - temp["S24"])) / 3600.0
    feeds = (h(n["S9"], temp["S9"], comps) + h(n["S14"], temp["S14"], comps, vapour=True)
             + h(n["S17"], temp["S17"], comps, vapour=True) + h(n["S22"], temp["S22"], comps))
    q4 = q5 + h(n["S24"], temp["S24"], comps) + h(n["S21"], temp["S21"], comps) - feeds
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # --- E-402: the mother liquor heats the demineralised water
    t43 = temp["S33"] + E402_COLD_END_K
    q15 = h(n["S40"], temp["S40"], comps) - h(n["S40"], t43, comps)
    t44 = temp["S33"] + q15 * 3600.0 / sum(v * comps[c]["liquid_heat_capacity"] for c, v in n["S33"].items())
    out["S43"] = {"temperature": round(t43, 2)}
    out["S44"] = {"temperature": round(t44, 2)}
    out["Q15"] = {"duty": round(q15, 1)}

    # --- M401: the slurry
    t34 = solve(lambda t: h(n["S34"], t, comps) - h(n["S13"], temp["S13"], comps) - h(n["S44"], t44, comps),
                290.0, 500.0)
    out["S34"] = {"temperature": round(t34, 2)}

    # --- CR401 and E401: five flash crystallisers from 558 K to the filter's 423 K; each
    # stage's vapour preheats the slurry up to 10 K below the stage, lowest stage first
    t_top = temp["S38"]
    t_end = temp["S39"]
    stages = [t_top - (t_top - t_end) * (k + 1) / CRY_STAGES for k in range(CRY_STAGES)]
    liq = {c: v for c, v in n["S38"].items()}
    cp_liq = sum(v * comps[c]["liquid_heat_capacity"] for c, v in liq.items() if comps[c].get("liquid_heat_capacity"))
    cp_feed = sum(v * comps[c]["liquid_heat_capacity"] for c, v in n["S34"].items())
    t_feed = t34
    q11 = 0.0
    q13 = 0.0
    t_prev = t_top
    released = []
    for t_k in stages:
        released.append((t_k, cp_liq * (t_prev - t_k) / 3600.0))
        t_prev = t_k
    for t_k, q_k in sorted(released):  # lowest stage first
        room = max(0.0, (t_k - APPROACH_K - t_feed) * cp_feed / 3600.0)
        used = min(q_k, room)
        t_feed += used * 3600.0 / cp_feed
        q11 += used
        q13 += q_k - used
    out["S45"] = {"temperature": round(t_feed, 2)}
    out["Q11"] = {"duty": round(q11, 1)}
    out["Q13"] = {"duty": round(q13, 1)}

    # --- D401: the cake's water evaporated, the PTA cooled to the silos
    q14 = (h(n["S41"], temp["S41"], comps) + h(n["S42"], temp["S42"], comps, vapour=True)
           - h(n["S39"], temp["S39"], comps))
    out["Q14"] = {"duty": round(q14, 1)}

    # --- drives
    def pump(kg_h: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / RHO * dp_kpa / PUMP_EFF

    p2 = (pump(mass["S15"] + mass["S21"], 2100.0) + pump(mass["S1"] + mass["S2"], 2100.0)
          + DRIVES_KW["oxidation"])
    p3 = pump(mass["S34"], 8400.0) + DRIVES_KW["purification"]
    out["P2"] = {"duty": round(p2, 1)}
    out["P3"] = {"duty": round(p3, 1)}

    for k, v in out.items():
        print(k, {q: x for q, x in v.items() if q != "composition"})
    product = mass["S41"] / 1000.0  # t/h
    q1 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q1")
    lp_users = q4 + q6 + q7 + q8 + q14
    print(f"azeotrope n-propyl acetate/water at {C301_P_KPA} kPa(a): {t_az:.2f} K, y(H2O) {y_w:.3f}, "
          f"{100 * y_w * 18.015 / (y_w * 18.015 + (1 - y_w) * 102.13):.1f} wt% water")
    print(f"air compressor {w_comp:.0f} kW, expander {w1:.0f} kW, motor {w_comp - w1:.0f} kW")
    print(f"per t of PTA: LP steam raised {(q1 + lp_users) * 3.6 / product:.0f} MJ, used in the plant "
          f"{lp_users * 3.6 / product:.0f} MJ, exported {q1 * 3.6 / product:.0f} MJ (Q1); hot oil "
          f"{(q9 + next(s['state']['design']['duty']['value'] for s in fs['streams'] if s['id'] == 'Q12')) * 3.6 / product:.0f} MJ; "
          f"cooling water {(q2 + q3 + q5 + q13) * 3.6 / product:.0f} MJ; electricity {(w_comp - w1 + p2 + p3) / product:.1f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
