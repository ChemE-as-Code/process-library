"""What core cannot calculate in the neopentyl glycol plant (DESIGN.md D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the isobutyraldehyde excess, the amine, the
hydrogen ratio and the caustic), the conversion steps, the component separators, the purge and
the three recycles (tears S7, S23, S10). This script reads the streams propagate wrote and gives
what core has no model for (DESIGN.md L-2):

- the temperatures of the streams core does not derive: the outlets of the mixers M101 (S4),
  M201 (S11) and M301 (S19), the pump P-201's (S8A), the adiabatic first step of R-201 (S12)
  and K-201's discharge (S10);
- every duty and power (kW), the energy streams Q1 to Q15 and P1 to P3.

One enthalpy basis, the formation enthalpies at 298.15 K (so the heats of reaction are in the
balances of the reactors): a liquid component at Hf(liquid) + cp_liquid (T - 298.15), its
vapour at that plus a constant heat of vaporization; hydrogen and nitrogen are gases in every
stream (their solution in the liquids is not modelled, DESIGN.md L-2) at a constant ideal-gas
heat capacity. Every number is a single fact as `chemicals` 1.5.2 or `thermo` 0.6.1 package it
(DESIGN.md SRC-12), the NIST WebBook (SRC-10), or ASSUMED where so marked.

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

# Liquid formation enthalpies at 298.15 K, kJ/kmol (process/reactions.yaml header, SRC-12):
# CRC for isobutyraldehyde, isobutanol, formic acid and triethylamine; ATcT for water and
# methanol; NaOH the package's liquid value; dissolved formaldehyde its ATcT gas value less a
# heat of solution of 62.0 kJ/mol (ASSUMED, as formaldehyde-1); hydroxypivaldehyde, neopentyl
# glycol and the ester their packaged gas values (Joback, Yaws, Joback) less thermo's
# Morgan-Kobayashi heats of vaporization at 298.15 K (estimates). The two salts are defined from
# an ASSUMED heat of neutralisation of -56 kJ/mol (NEUT and SAP, D-006).
Q_NEUT = -56000.0
HF_LIQ = {
    "IBAL": -247300.0, "HCHO": -109160.0 - 62000.0, "H2O": -285825.0, "MEOH": -238400.0,
    "TEA": -127700.0, "HPA": -393090.0 - 62630.0, "NPG": -447000.0 - 86840.0,
    "HPHP": -888970.0 - 153860.0, "IBOL": -334700.0, "FA": -425000.0, "NAOH": -416880.0,
}
HF_LIQ["NAFO"] = HF_LIQ["FA"] + HF_LIQ["NAOH"] - HF_LIQ["H2O"] + Q_NEUT
HF_LIQ["NAHPV"] = HF_LIQ["HPHP"] + HF_LIQ["NAOH"] - HF_LIQ["NPG"] + Q_NEUT
GASES = {"H2": 28.84, "N2": 29.12}  # constant ideal-gas cp, kJ/(kmol K), near 300-450 K (thermo HEOS fits)
# Heats of vaporization: heat_of_vaporization of process/materials.yaml (its header names the
# sources); the salts do not evaporate.

# design choices (DESIGN.md D-004 to D-009), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-201
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.65
RHO_LIQ = 1000.0  # kg/m3 of the aqueous crude, ASSUMED
P3_ALLOWANCE_KW = 120.0  # R-101's and R-201's circulation pumps (9:1 product recycle of SRC-1), the column pumps and the vacuum pumps of C-101, C-301, C-303 and C-304
C101 = {"reflux": 0.5, "t_top": 318.0}  # IBAL-water overhead at 40 kPa(a)
C301 = {"reflux": 0.3, "t_top": 343.0}  # water's boiling point at 30 kPa(a)
C302 = {"reflux": 2.0, "t_top": 349.0, "t_bot": 376.0}  # amine overhead near its azeotrope with water at 110 kPa(a); water bottoms
C303 = {"t_vap": 423.0}  # the glycol evaporated at 10 kPa(a)
C304 = {"reflux": 1.0, "t_top": 420.0}  # the glycol's top at 12 kPa(a) (US 4 250 337 A: 146-148 C at 124 mbar)
T_CW_OUT = 313.0  # streams cooled on cooling water to 313 K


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


def h_comp(c, t, vapor, comps):
    if c in GASES:
        return GASES[c] * (t - T0)
    h = HF_LIQ[c] + comps[c]["liquid_heat_capacity"] * (t - T0)
    if vapor:
        h += comps[c]["heat_of_vaporization"]
    return h


def enthalpy(flows, t, comps, vapor=False):
    """kW of component flows (kmol/h) at t: condensables liquid (or vapour), the gases gas."""
    return sum(n * h_comp(c, t, vapor, comps) for c, n in flows.items()) / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, flows, comps, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if enthalpy(flows, mid, comps) > target_kw:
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

    def h(sid, t=None):
        return enthalpy(f(sid), t if t is not None else t_of(sid), comps)

    def mix(out_sid, in_sids):
        t = solve_t(sum(h(s) for s in in_sids), f(out_sid), comps)
        temps[out_sid] = t
        return t

    def condenser(flows, t_top, reflux):
        """Condense (1 + R) x the distillate's vapour at t_top."""
        return (1.0 + reflux) * (enthalpy(flows, t_top, comps, vapor=True)
                                 - enthalpy(flows, t_top, comps))

    def add(a, b):
        r = dict(a)
        for c, n in b.items():
            r[c] = r.get(c, 0.0) + n
        return r

    # ---- aldol --------------------------------------------------------------------------
    mix("S4", ("S1", "S2", "S3", "S7", "S23"))
    q1 = h("S4") - h("S5")  # R-101: the aldol heat and the feed warmed to 363 K, to cooling water
    q2 = h("S5") - h("S6")  # the side reactions in the same vessels
    out["Q1"] = {"duty": round(q1, 1)}
    out["Q2"] = {"duty": round(q2, 1)}
    # C-101: condenser at reflux on the overhead, distillate cooled to S7 (Q4); the reboiler
    # (Q3) closes it, on LP steam raised in R-201
    q4 = condenser(f("S7"), C101["t_top"], C101["reflux"]) + h("S7", C101["t_top"]) - h("S7")
    q3 = q4 + h("S7") + h("S8") - h("S6")
    out["Q3"] = {"duty": round(q3, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # ---- hydrogenation ------------------------------------------------------------------
    m8 = streams["S8"]["state"]["design"]["flow"]["value"]
    dp = state(streams["S8A"], "pressure") - state(streams["S8"], "pressure")
    w_pump = m8 / RHO_LIQ / 3600.0 * dp / ETA_PUMP
    out["P1"] = {"duty": round(w_pump / ETA_DRIVE, 1)}
    temps["S8A"] = solve_t(h("S8") + w_pump, f("S8A"), comps)
    # K-201: hydrogen and nitrogen, ideal gas, isentropic over its efficiency
    f16 = f("S16")
    n16 = sum(f16.values())
    cp = sum(n * GASES[c] for c, n in f16.items()) / n16
    ratio = state(streams["S10"], "pressure") / state(streams["S16"], "pressure")
    t16 = t_of("S16")
    w = n16 * cp * t16 * (ratio ** (R / cp) - 1.0) / ETA_COMPRESSOR / 3600.0
    temps["S10"] = t16 + w * 3600.0 / (n16 * cp)
    out["P2"] = {"duty": round(w / ETA_DRIVE, 2)}
    mix("S11", ("S8A", "S9", "S10"))
    # R-201: the first conversion step (R201, the side reactions) adiabatic; the second (R202,
    # the main hydrogenation) brings the bed to 438 K, its heat raising LP steam 300 kPa(a)
    # for C-101's reboiler (Q3) and C-302's (Q5), the rest to a trim cooler (Q6). The feed is
    # heated in the bed by the product recycled around it (9:1 in SRC-1), inside R-201.
    mix("S12", ("S11",))
    q_r201 = h("S12") - h("S13")

    # ---- purification ------------------------------------------------------------------
    mix("S19", ("S17", "S18"))
    # R301 (the base of C-301): the caustic's reactions and the crude heated to 378 K, on
    # imported LP steam (Q8)
    q8 = h("S20") - h("S19")
    # C-301 (Q9 reboiler on MP steam, Q10 condenser and the distillate cooled to S21)
    q10 = condenser(f("S21"), C301["t_top"], C301["reflux"]) + h("S21", C301["t_top"]) - h("S21")
    q9 = q10 + h("S21") + h("S22") - h("S20")
    # C-302 (Q5 reboiler on R-201's LP steam; Q11 condenser at reflux on the amine and the
    # methanol-isobutanol cut, both cooled, and the water bottoms cooled to 313 K)
    tops = add(f("S23"), f("S24"))
    q11 = (condenser(tops, C302["t_top"], C302["reflux"])
           + enthalpy(tops, C302["t_top"], comps) - h("S23") - h("S24")
           + h("S25", C302["t_bot"]) - h("S25"))
    q5 = q11 + h("S23") + h("S24") + h("S25") - h("S21")
    q6 = q_r201 - q3 - q5
    # V-201: the effluent cooled from 438 to 323 K before the separator (Q7)
    q7 = h("S13") - h("S14") - h("S17")
    # C-303 (Q12 evaporator on MP steam; Q13 the vapour condensed to S26)
    q13 = enthalpy(f("S26"), C303["t_vap"], comps, vapor=True) - h("S26")
    q12 = q13 + h("S26") + h("S27") - h("S22")
    # C-304 (Q14 reboiler on MP steam; Q15 condenser, the product leaving molten at 413 K)
    q15 = condenser(f("S28"), C304["t_top"], C304["reflux"]) + h("S28", C304["t_top"]) - h("S28")
    q14 = q15 + h("S28") + h("S29") - h("S26")
    for k, v in (("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8), ("Q9", q9), ("Q10", q10),
                 ("Q11", q11), ("Q12", q12), ("Q13", q13), ("Q14", q14), ("Q15", q15)):
        out[k] = {"duty": round(v, 1)}
    out["P3"] = {"duty": P3_ALLOWANCE_KW}

    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    # the plant's overall energy balance: feeds + heat + power = products + heat removed
    feeds = sum(h(s) for s in ("S1", "S2", "S3", "S9", "S18"))
    prods = sum(h(s) for s in ("S15", "S24", "S25", "S27", "S28", "S29"))
    heat_in = q8 + q9 + q12 + q14 + w_pump + w
    heat_out = q1 + q2 + q4 + q6 + q7 + q10 + q11 + q13 + q15
    imbalance = feeds + heat_in - prods - heat_out
    product = streams["S28"]["state"]["design"]["flow"]["value"]
    mp = q9 + q12 + q14
    cw = q1 + q2 + q4 + q6 + q7 + q10 + q11 + q13 + q15
    power = w_pump / ETA_DRIVE + w / ETA_DRIVE + P3_ALLOWANCE_KW
    print("temperatures: " + ", ".join(f"{s} {t:.2f} K" for s, t in temps.items()))
    print(f"R-201 heat {q_r201:.1f} kW: C-101 {q3:.1f}, C-302 {q5:.1f}, trim cooler {q6:.1f}")
    print(f"overall energy balance closes within {imbalance:.3f} kW")
    print(f"per kg: LP steam {q8 / product:.4f} kWh, MP steam {mp / product:.4f} kWh, "
          f"cooling water {cw / product:.4f} kWh, electricity {power / product:.4f} kWh")
    for k in sorted(out, key=lambda s: (s[0], int("".join(ch for ch in s[1:] if ch.isdigit())), s)):
        print(k, out[k])
    if q6 < 0:
        raise SystemExit("R-201's heat does not cover C-101 and C-302: import steam (D-009)")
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
