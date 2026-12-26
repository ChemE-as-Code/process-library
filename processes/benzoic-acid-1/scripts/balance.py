"""What core cannot calculate in the benzoic acid plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml (two
design specifications, the recycle S2, the conversion steps R101 and R102 and the component
separators) and writes the oxidiser's heat to cooling water (Q1: core's conversion-step duty less
Q2 and Q3). This script reads the propagated streams and gives what core has no model for:

- the temperatures of the adiabatic mixers (S2, S5);
- the two-stage air compressor K-101: S4, its motor P1 and its intercooler Q12;
- the overhead of the oxidiser: the toluene and water its gas evaporates at 433 K, the heat they
  carry to the condensers (Q3), the condensers' duties (Q4 cooling water to 313 K, Q5 ice water to
  278 K);
- the vent treatment: the adiabatic outlet S11 of the catalytic oxidiser, the duty of the
  feed/effluent exchanger E-103 (Q13) and the stack gas S12 after it;
- the vacuum flash D-201 (Q2, Q6), the columns C-201 and C-202 (Fenske-Underwood-Gilliland on
  Raoult's law: Q7 to Q10, S16, S17, S18), the flaker (Q11) and the pumps and drives (P2).

It also prints the recoveries of the flowsheet's V101 and D201 next to the values its phase
equilibria give, and stops with an error when they differ by more than the tolerance: the
recoveries are typed into the flowsheet by hand and must follow the balance.

Enthalpy basis, as core's conversion-step duty (ADR 0059): liquids from 298.15 K at materials.yaml's
constant liquid_heat_capacity, gases at their ideal-gas cp polynomial, a condensable in a vapour
with its heat of vaporization at the stream's temperature (thermo 0.6.1). Vapour pressures: thermo
0.6.1, liquids ideal. Dissolution heats and the dimers of benzoic acid in the vapour are left out
(L-2).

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
GASES = ("O2", "N2", "CO2", "CO")

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
AIR_ETA = 0.80  # isentropic efficiency per stage of K-101
DRIVE_ETA = 0.95  # motor and gear
AIR_INTERCOOL_K = 313.15
T_CW_CONDENSER = 313.15  # K, outlet of E-101
FLASH_K, FLASH_KPA = 400.0, 40.0  # D-201
C201_TOP_KPA, C201_BOT_KPA = 20.0, 27.0
C202_TOP_KPA, C202_BOT_KPA = 10.0, 15.0
REFLUX_FACTOR = 1.2  # reflux over the minimum
REFLUX_FLOOR = 0.3  # least reflux that wets a packing
PUMP_ETA = 0.65
RHO = 870.0  # kg/m3, the pumped liquids (toluene-rich)
DRIVES_KW = 150.0  # vacuum system, flaker, small pumps (no open source, order of magnitude)
HFUS_BA = 18020.0  # kJ/kmol at 395.55 K (chemicals 1.5.2)
TM_BA = 395.55
CP_SOLID_BA = 146.8  # kJ/(kmol K) (chemicals 1.5.2, CRC, 298 K)
COBALT_PPM = 80.0  # wt-ppm Co in the oxidiser's liquid feed (US 4,339,599 A)
CO_IN_ACETATE = 58.933 / 249.08  # Co in cobalt(II) acetate tetrahydrate
RECOVERY_TOLERANCE = 0.03  # relative, flowsheet recovery against the phase equilibrium

_CHEM: dict = {}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return flowsheet, {c["id"]: c for c in materials["components"]}


def chem(c: str, comps: dict):
    from thermo import Chemical

    if c not in _CHEM:
        _CHEM[c] = Chemical(comps[c]["cas"])
    return _CHEM[c]


def psat(c: str, t: float, comps: dict) -> float:
    """kPa at t."""
    return chem(c, comps).VaporPressure(t) / 1000.0


def hvap(c: str, t: float, comps: dict) -> float:
    """kJ/kmol at t."""
    return chem(c, comps).EnthalpyVaporization(t)


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def h_ig(comp: dict, t: float) -> float:
    a = comp["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def s_ig(comp: dict, t: float) -> float:
    a = comp["ideal_gas"]["cp_R"]
    return R * (a[0] * math.log(t / T0) + sum(k / i * (t**i - T0**i) for i, k in enumerate(a) if i))


def h(n: dict[str, float], t: float, comps: dict, vapour: bool = False) -> float:
    """kW on the condensed basis; vapour: a condensable with its heat of vaporization at t."""
    total = 0.0
    for c, v in n.items():
        if c in GASES:
            total += v * h_ig(comps[c], t)
        else:
            total += v * comps[c]["liquid_heat_capacity"] * (t - T0)
            if vapour:
                total += v * hvap(c, t, comps)
    return total / 3600.0


def h_form(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: ideal gas with the formation enthalpies."""
    return sum(v * (comps[c]["ideal_gas"]["dHf_298"] + h_ig(comps[c], t)) for c, v in n.items()) / 3600.0


def solve(f, lo: float, hi: float) -> float:
    if f(lo) * f(hi) > 0:
        raise SystemExit(f"no root between {lo} and {hi}")
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def bubble(n: dict[str, float], p: float, comps: dict) -> float:
    tot = sum(n.values())
    return solve(lambda t: sum(v / tot * psat(c, t, comps) for c, v in n.items()) - p, 290.0, 560.0)


def dew(n: dict[str, float], p: float, comps: dict) -> float:
    tot = sum(n.values())
    return solve(lambda t: sum(v / tot * p / psat(c, t, comps) for c, v in n.items()) - 1.0, 290.0, 560.0)


def shortcut(feed, top, bot, lk, hk, p_top, p_bot, comps) -> dict:
    """Fenske, Underwood (saturated liquid feed) and Gilliland (Eduljee) on Raoult's law."""
    t_top, t_bot = dew(top, p_top, comps), bubble(bot, p_bot, comps)
    alpha = {}
    for c in feed:
        a = psat(c, t_top, comps) / psat(hk, t_top, comps)
        b = psat(c, t_bot, comps) / psat(hk, t_bot, comps)
        alpha[c] = math.sqrt(a * b)
    n_min = math.log((top[lk] / top[hk]) * (bot[hk] / bot[lk])) / math.log(alpha[lk])
    f_tot, d_tot = sum(feed.values()), sum(top.values())
    theta = solve(lambda th: sum(alpha[c] * v / f_tot / (alpha[c] - th) for c, v in feed.items()),
                  1.0 + 1e-6, alpha[lk] - 1e-6)
    r_min = max(0.0, sum(alpha[c] * v / d_tot / (alpha[c] - theta) for c, v in top.items()) - 1.0)
    reflux = max(REFLUX_FACTOR * r_min, REFLUX_FLOOR)
    x = (reflux - r_min) / (reflux + 1.0)
    y = 0.75 * (1.0 - x**0.5668)
    return {"t_top": t_top, "t_bot": t_bot, "alpha": alpha[lk], "n_min": n_min, "r_min": r_min,
            "reflux": reflux, "stages": (n_min + y) / (1.0 - y)}


def flash(n: dict[str, float], t: float, p: float, comps: dict) -> dict[str, float]:
    """Vapour share of each component; water goes overhead whole and only dilutes the vapour."""
    w = n.get("H2O", 0.0)
    org = {c: v for c, v in n.items() if c != "H2O"}
    k = {c: psat(c, t, comps) / p for c in org}

    def vapour(ratio: float) -> dict[str, float]:  # ratio = total vapour / liquid
        return {c: v * k[c] * ratio / (1.0 + k[c] * ratio) for c, v in org.items()}

    def residual(ratio: float) -> float:
        vap = vapour(ratio)
        return (sum(vap.values()) + w) - ratio * (sum(org.values()) - sum(vap.values()))

    ratio = solve(residual, 1e-2, 1e3)
    return {c: v / org[c] for c, v in vapour(ratio).items()} | ({"H2O": 1.0} if w else {})


def main() -> None:
    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"]}
    steps = {s["id"]: s for s in fs["steps"]}
    mat = {i: s for i, s in streams.items() if s.get("kind") != "energy"}
    n = {i: kmol(s, comps) for i, s in mat.items()}
    temp = {i: s["state"]["design"]["temperature"]["value"] for i, s in mat.items()}
    pres = {i: s["state"]["design"]["pressure"]["value"] for i, s in mat.items()}
    mass = {i: s["state"]["design"]["flow"]["value"] for i, s in mat.items()}
    out: dict[str, dict] = {}

    # --- mixers: S2 (recycle), S5 (oxidiser feed)
    t2 = solve(lambda t: h(n["S2"], t, comps) - h(n["S13"], temp["S13"], comps) - h(n["S15"], temp["S15"], comps),
               290.0, 480.0)
    t5 = solve(lambda t: h(n["S5"], t, comps) - h(n["S1"], temp["S1"], comps) - h(n["S2"], t2, comps), 290.0, 480.0)
    out["S2"] = {"temperature": round(t2, 2)}
    out["S5"] = {"temperature": round(t5, 2)}

    # --- K-101: two stages with an intercooler
    air, dn = n["S3"], sum(n["S3"].values())
    ratio = math.sqrt(pres["S4"] / pres["S3"])
    work = 0.0
    t_in, t_out1 = temp["S3"], 0.0
    for stage in range(2):
        s_in = sum(v * s_ig(comps[c], t_in) for c, v in air.items())
        t_is = solve(lambda t: sum(v * s_ig(comps[c], t) for c, v in air.items()) - dn * R * math.log(ratio) - s_in,
                     t_in, t_in + 400.0)
        dh = (h(air, t_is, comps) - h(air, t_in, comps)) / AIR_ETA
        work += dh
        h_out = h(air, t_in, comps) + dh
        t_out = solve(lambda t: h(air, t, comps) - h_out, t_in, t_in + 500.0)
        if stage == 0:
            t_out1 = t_out
            out["Q12"] = {"duty": round(h(air, t_out1, comps) - h(air, AIR_INTERCOOL_K, comps), 1)}
            t_in = AIR_INTERCOOL_K
    out["S4"] = {"temperature": round(t_out, 2)}
    out["P1"] = {"duty": round(work / DRIVE_ETA, 1)}

    # --- oxidiser overhead: the gas leaves saturated with the liquid S9 at 433 K; the water that
    # is not in the crude leaves with it
    p, t_r = pres["S6"], temp["S6"]
    dry = {c: n["S6"].get(c, 0.0) for c in GASES}
    water = n["S7"].get("H2O", 0.0) + n["S8"].get("H2O", 0.0)
    liq_tot = sum(n["S9"].values())
    yy = {c: v / liq_tot * psat(c, t_r, comps) / p for c, v in n["S9"].items() if c != "H2O"}
    v_tot = (sum(dry.values()) + water) / (1.0 - sum(yy.values()))
    vap = {c: y * v_tot for c, y in yy.items()}
    leaves = {c: n["S7"].get(c, 0.0) + n["S8"].get(c, 0.0) for c in vap}
    q3 = water * hvap("H2O", t_r, comps) / 3600.0
    for c, v in vap.items():
        back = max(0.0, v - leaves[c])
        q3 += v * hvap(c, t_r, comps) / 3600.0 + back * comps[c]["liquid_heat_capacity"] * (t_r - T_CW_CONDENSER) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}

    # --- condensers: toluene and water condense as two immiscible liquids
    def saturated(t: float, p_gas: float) -> dict[str, float]:
        y_t, y_w = psat("TOL", t, comps) / p_gas, psat("H2O", t, comps) / p_gas
        total = sum(dry.values()) / (1.0 - y_t - y_w)
        return {"TOL": y_t * total, "H2O": y_w * total}

    warm, cold = saturated(T_CW_CONDENSER, pres["S7"]), saturated(temp["S7"], pres["S7"])
    cond = {c: warm[c] - cold[c] for c in warm}
    q5 = (h({**dry, **warm}, T_CW_CONDENSER, comps, True) - h({**dry, **cold}, temp["S7"], comps, True)
          - h(cond, temp["S7"], comps))
    q_v101 = (h(n["S6"], t_r, comps) + q3 - h(n["S7"], temp["S7"], comps, True)
              - h(n["S8"], temp["S8"], comps) - h(n["S9"], temp["S9"], comps))
    out["Q5"] = {"duty": round(q5, 1)}
    out["Q4"] = {"duty": round(q_v101 - q5, 1)}

    # --- vent treatment
    vent = {c: v for c, v in n["S10"].items() if "ideal_gas" in comps[c]}
    done = {c: v for c, v in n["S11"].items() if "ideal_gas" in comps[c]}
    t11 = solve(lambda t: h_form(done, t, comps) - h_form(vent, temp["S10"], comps), temp["S10"], 1400.0)
    q_e103 = h_form(vent, temp["S10"], comps) - h_form(vent, temp["S7"], comps)
    t12 = solve(lambda t: h_form(done, t11, comps) - q_e103 - h_form(done, t, comps), 280.0, t11)
    out["S11"] = {"temperature": round(t11, 1)}
    out["S12"] = {"temperature": round(t12, 1)}
    out["Q13"] = {"duty": round(q_e103, 1)}

    # --- D-201
    q2 = h(n["S14"], FLASH_K, comps) + h(n["S13"], FLASH_K, comps, True) - h(n["S9"], temp["S9"], comps)
    q6 = h(n["S13"], FLASH_K, comps, True) - h(n["S13"], temp["S13"], comps)
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q6"] = {"duty": round(q6, 1)}

    # --- C-201 and C-202
    def column(f, d, b, lk, hk, p_top, p_bot, t_dist):
        s = shortcut({c: v for c, v in n[f].items()}, n[d], n[b], lk, hk, p_top, p_bot, comps)
        vapour = {c: v * (s["reflux"] + 1.0) for c, v in n[d].items()}
        reflux = {c: v * s["reflux"] for c, v in n[d].items()}
        t_d = s["t_top"] if t_dist is None else t_dist
        qc = h(vapour, s["t_top"], comps, True) - h(reflux, t_d, comps) - h(n[d], t_d, comps)
        qr = qc + h(n[d], t_d, comps) + h(n[b], s["t_bot"], comps)
        return s, qc, qr

    s201, q8, qr201 = column("S14", "S15", "S16", "BZOH", "BA", C201_TOP_KPA, C201_BOT_KPA, temp["S15"])
    q7 = qr201 - h(n["S14"], temp["S14"], comps)
    out["S16"] = {"temperature": round(s201["t_bot"], 1)}
    out["Q7"] = {"duty": round(q7, 1)}
    out["Q8"] = {"duty": round(q8, 1)}
    s202, q10, qr202 = column("S16", "S17", "S18", "BA", "BB", C202_TOP_KPA, C202_BOT_KPA, None)
    q9 = qr202 - h(n["S16"], s201["t_bot"], comps)
    out["S17"] = {"temperature": round(s202["t_top"], 1)}
    out["S18"] = {"temperature": round(s202["t_bot"], 1)}
    out["Q9"] = {"duty": round(q9, 1)}
    out["Q10"] = {"duty": round(q10, 1)}

    # --- P2, then the flaker: melt cooled, the acid solidified, the flakes cooled (P2's heat is
    # not in Q11: most of it is not spent in the flaker)
    recycle_kw = mass["S2"] / RHO / 3600.0 * 600.0 / PUMP_ETA
    feed_kw = mass["S1"] / RHO / 3600.0 * 500.0 / PUMP_ETA
    out["P2"] = {"duty": round(recycle_kw + feed_kw + DRIVES_KW, 1)}
    rest = {c: v for c, v in n["S17"].items() if c != "BA"}
    ba = n["S17"]["BA"]
    q11 = (ba * (comps["BA"]["liquid_heat_capacity"] * (s202["t_top"] - TM_BA) + HFUS_BA
                 + CP_SOLID_BA * (TM_BA - temp["S19"])) / 3600.0
           + h(rest, s202["t_top"], comps) - h(rest, temp["S19"], comps))
    out["Q11"] = {"duty": round(q11, 1)}

    for k, v in out.items():
        print(k, v)

    # --- the recoveries typed into the flowsheet against the phase equilibria
    gas = steps["V101"]["recovery"]["outlets"]["gas"]
    d201 = steps["D201"]["recovery"]["outlets"]["vap"]
    want = {("V101", "TOL"): (gas["TOL"], cold["TOL"] / n["S6"]["TOL"]),
            ("V101", "H2O"): (gas["H2O"], cold["H2O"] / n["S6"]["H2O"])}
    share = flash(n["S9"], FLASH_K, FLASH_KPA, comps)
    want |= {("D201", c): (d201[c], share[c]) for c in ("TOL", "BAL", "BZOH", "BA", "BB")}
    bad = []
    for key, (typed, calc) in want.items():
        print(f"recovery {key[0]} {key[1]}: flowsheet {typed:.5f}, equilibrium {calc:.5f}")
        if abs(typed / calc - 1.0) > RECOVERY_TOLERANCE:
            bad.append(key)

    # --- figures DESIGN.md quotes
    ba_kg = mass["S19"]
    q1 = streams["Q1"].get("state", {}).get("design", {}).get("duty", {}).get("value", 0.0)
    total_heat = q1 + q2 + q3
    w9 = {c: v * comps[c]["molar_mass"] / mass["S9"] for c, v in n["S9"].items()}
    dry_nm3 = (sum(n["S12"].values()) - n["S12"]["H2O"]) * 22.414
    toc = 7 * 12.011 * (n["S12"].get("TOL", 0.0) + n["S12"].get("BAL", 0.0)) * 1e6 / dry_nm3
    lel = n["S7"]["TOL"] / sum(n["S7"].values())
    print("crude S9, wt%:", {c: round(100 * v, 2) for c, v in w9.items()})
    print("product S19, wt%:", {c: round(100 * v * comps[c]["molar_mass"] / ba_kg, 3) for c, v in n["S19"].items()})
    print(f"benzoic acid recovered per 1000 mol of toluene fed: {1000 * n['S19']['BA'] / n['S1']['TOL']:.1f} mol")
    print(f"toluene {mass['S1'] / ba_kg:.4f} kg/kg, air {mass['S3'] / ba_kg:.3f} kg/kg, tar {mass['S18'] / ba_kg:.4f} kg/kg "
          f"({100 * n['S18']['BA'] * comps['BA']['molar_mass'] / mass['S18']:.0f} wt% acid), water {mass['S8'] / ba_kg:.3f} kg/kg")
    print(f"vent: toluene {100 * lel:.2f} mol% before the oxidiser, organic carbon after it {toc:.1f} mg/Nm3 dry, "
          f"CO {n['S12']['CO'] * 28.01e6 / dry_nm3:.0f} mg/Nm3, CO2 {n['S12']['CO2'] * 44.01 / ba_kg:.4f} kg/kg, "
          f"toluene in S7 {n['S7']['TOL'] * 92.138 / ba_kg:.4f} kg/kg")
    print(f"oxidiser heat {total_heat:.0f} kW = {total_heat / ba_kg:.3f} kWh/kg: overhead {q3:.0f}, LP steam {q2:.0f}, "
          f"cooling water {q1:.0f}; toluene evaporated {vap['TOL']:.1f} kmol/h")
    print(f"HP steam {(q7 + q9) / ba_kg:.4f} kWh/kg, electricity {(out['P1']['duty'] + out['P2']['duty']) / ba_kg:.4f} kWh/kg, "
          f"ice water {q5 / ba_kg:.4f}, cooling water "
          f"{(q1 + sum(out[k]['duty'] for k in ('Q4', 'Q6', 'Q8', 'Q10', 'Q11', 'Q12'))) / ba_kg:.3f} kWh/kg")
    for name, s in (("C-201", s201), ("C-202", s202)):
        print(name, {k: round(v, 2) for k, v in s.items()})
    acetate = mass["S5"] * COBALT_PPM * 1e-6 / CO_IN_ACETATE
    print(f"cobalt acetate tetrahydrate {acetate:.2f} kg/h = {acetate * 8.0:.1f} t/a = {1000 * acetate / ba_kg:.2f} g/kg")

    if bad:
        raise SystemExit(f"recoveries off the phase equilibrium by more than {RECOVERY_TOLERANCE:.0%}: {bad}")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
