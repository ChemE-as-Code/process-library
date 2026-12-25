"""What core cannot calculate in the monochloroacetic acid plant (DESIGN.md D-010).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications), the reactors with their conversions, the component separators and
the two recycles, and writes the chlorinator's duty Q1 from the heats of reaction and the recycle
compressor's power P1. This script reads the streams propagate wrote and gives what core has no
model for (DESIGN.md L-1 to L-4):

- bubble points (Raoult's law) and the adiabatic temperatures of the mixers, the hydrolyser and
  the hydrodechlorination reactor, the last with the acids that evaporate into the hydrogen;
- the duties of the exchangers, the scrubber and the HCl absorber;
- the columns' reboilers and condensers from the minimum reflux (Underwood, all components, the
  feed's flash counted) and the energy balance of each column;
- the vacuum and liquid pumps, and the caustic of the vent scrubber for lca/lca.yaml;
- checks of the separator splits that follow from a vapour pressure or a patent's gas analysis.

Enthalpy basis: liquids from 298.15 K at the constant heat capacities of process/materials.yaml,
vapours of the acids and the acid chloride as liquid plus heat of vaporization, HCl, Cl2, O2 and
H2 as ideal gases (also where dissolved: the heat of solution of HCl in the organic acids is left
out). In the hot effluent of R-201 (S20, S21) all HCl counts as gas; the energy balances from R-201 to
E-202 do not depend on that but for S20's and S21's temperatures. No property package of core covers these mixtures.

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

# --- data (DESIGN.md SRC-9, SRC-10) ---------------------------------------------------------
# vapour pressures, ln(P/kPa) = A - B/(T/K + C): fitted here to thermo 0.6.1's correlations over
# 290-440 K (acetic acid, acetyl chloride, water) and 330-460 K (the chloroacetic acids), within
# 0.9 %; the heavy ester is taken as non-volatile
PSAT = {"HAC": (15.4045, 3780.93, -40.394), "ACCL": (15.1832, 3206.04, -20.437),
        "MCA": (15.2827, 3896.20, -96.557), "DCA": (14.7523, 3660.88, -105.608),
        "H2O": (16.3872, 3883.19, -43.215)}
# integral heats of solution of HCl gas, kJ/kmol, from the NBS tables (Wagman et al. 1982, J. Phys.
# Chem. Ref. Data 11 Suppl. 2): to 32 wt% acid (4.30 mol of water per mol, interpolated, as in
# benzyl-chloride-1) and to infinite dilution, taken for the 2 wt% acid of A-201
H_ABS_32 = -61563.0
H_ABS_DILUTE = -74850.0
CP_ACID = 2.5  # kJ/(kg K) of 32 wt% hydrochloric acid, ASSUMED (D-008)
CP_WEAK = 4.0  # kJ/(kg K) of 2 wt% hydrochloric acid, ASSUMED (D-008)
REFLUX_FACTOR = 1.3  # R = 1.3 Rmin, ASSUMED (D-009)
REFLUX_FLOOR = 0.3  # smallest reflux ratio, ASSUMED, where the minimum is near zero (D-009)
VACUUM_PUMPS_KW = 3 * 15.0  # one for each vacuum column, ASSUMED (D-010)
PUMP_EFFICIENCY = 0.5  # liquid pumps, wire to water, ASSUMED
PUMP_DP_KPA = 300.0  # every pumped liquid lifted by 300 kPa, ASSUMED
RHO_LIQ = 1100.0  # kg/m3 for the pump power, ASSUMED (acetic acid 1040, molten acid 1350)
MIN_APPROACH = 10.0  # K, of the feed/effluent exchanger, ASSUMED
# gas after the reflux condenser at 35 degC, mol per mol of HCl: US 4,281,184 A (SRC-6)
GAS_ACCL, GAS_HAC = 0.0448, 0.0170
CRUDE_HCL = 0.004  # mass fraction of HCl left in the crude: US 10,494,325 B2 (SRC-1)
SPLIT_TOLERANCE = 0.05  # relative, of the checks
FLASH_TOLERANCE = 0.01  # relative, of V-201's vapour, which also sets E-202's duty

GASES = ("HCL", "CL2", "O2", "H2")
MM = {"NAOH": 39.997}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s["state"]["design"] for s in flowsheet["streams"] if s.get("state")}
    heats = {r["id"]: r["heat_of_reaction"]["value"] for r in reactions["reactions"]}
    return comps, streams, heats


COMPS, STREAMS, HEATS = load()


def val(sid, key):
    return STREAMS[sid][key]["value"]


def kmol(sid):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    comp = STREAMS[sid]["composition"]
    x, flow = comp["values"], val(sid, "flow")
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * COMPS[c]["molar_mass"] for c in x)
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / COMPS[c]["molar_mass"] for c in x if x[c] > 0}


def psat(c, t):
    a, b, cc = PSAT[c]
    return math.exp(a - b / (t + cc))


def h_ig(c, t):
    """Ideal-gas sensible enthalpy from 298.15 K, kJ/kmol."""
    a = COMPS[c]["ideal_gas"]["cp_R"]
    return R * sum(a[i] * (t ** (i + 1) - T0 ** (i + 1)) / (i + 1) for i in range(len(a)))


def cp_liquid(c):
    return COMPS[c]["liquid_heat_capacity"]


def h_vap(c):
    return COMPS[c].get("heat_of_vaporization", 0.0)  # none for the non-volatile ester


def enthalpy(flows, t, vapour=False):
    """kJ/h from 298.15 K: gases ideal, the others liquid, or liquid plus vaporization."""
    total = 0.0
    for c, n in flows.items():
        if c in GASES:
            total += n * h_ig(c, t)
        else:
            total += n * (cp_liquid(c) * (t - T0) + (h_vap(c) if vapour else 0.0))
    return total


def solve(f, lo, hi):
    """Root of an increasing function by bisection."""
    if f(lo) > 0 or f(hi) < 0:
        raise SystemExit(f"no root between {lo} and {hi} K")
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def bubble(flows, p):
    """Bubble point, K, of the condensable liquid (Raoult's law), dissolved gases left out."""
    liq = {c: n for c, n in flows.items() if c not in GASES}
    total = sum(liq.values())
    return solve(lambda t: sum(n / total * psat(c, t) for c, n in liq.items() if c in PSAT) - p, 250, 520)


def evaporated(flows, t, p, dissolved=None):
    """Vapour flows, kmol/h, of the condensables in equilibrium with the gases of a stream.
    ``dissolved``: kmol/h of each gas that stays in the liquid (none unless given); it leaves the
    gas and dilutes the liquid."""
    held = sum((dissolved or {}).values())
    gas = sum(n for c, n in flows.items() if c in GASES) - held
    liq = {c: n for c, n in flows.items() if c not in GASES}
    vap = dict.fromkeys(liq, 0.0)
    for _ in range(200):
        left = {c: liq[c] - vap[c] for c in liq}
        total = sum(left.values()) + held
        y = {c: left[c] / total * psat(c, t) / p if c in PSAT else 0.0 for c in liq}
        s = sum(y.values())
        if s >= 0.98:
            raise SystemExit(f"the liquid boils at {t:.1f} K and {p} kPa(a)")
        new = {c: gas * y[c] / (1 - s) for c in liq}
        vap = {c: 0.5 * vap[c] + 0.5 * new[c] for c in liq}
    return vap


def two_phase_enthalpy(flows, t, p):
    vap = evaporated(flows, t, p)
    return enthalpy(flows, t) + sum(n * h_vap(c) for c, n in vap.items() if n)


def minimum_reflux(feed, dist, t_mean, q):
    """Underwood for all condensable components with given distillate flows: the largest of the
    vapour flows that each root between two neighbouring volatilities asks for."""
    f = {c: n for c, n in feed.items() if c in PSAT}
    ref = psat("MCA", t_mean)
    alpha = {c: psat(c, t_mean) / ref for c in f}
    heavy = sum(n for c, n in feed.items() if c not in PSAT and c not in GASES)
    if heavy:  # the non-volatile ester, given a vanishing volatility
        f["heavy"], alpha["heavy"] = heavy, 1e-6
    d = {c: dist.get(c, 0.0) for c in f}
    total = sum(f.values())
    levels = sorted(set(alpha.values()))
    best = 0.0
    for lo, hi in zip(levels[:-1], levels[1:]):
        width = hi - lo
        theta = solve(lambda th: sum(alpha[c] * f[c] / total / (alpha[c] - th) for c in f) - (1 - q),
                      lo + 1e-9 * width, hi - 1e-9 * width)
        best = max(best, sum(alpha[c] * d[c] / (alpha[c] - theta) for c in f))
    return best / sum(d.values()) - 1, alpha


def column(name, feed, top, bottom, p_top, p_bottom):
    """Reboiler and condenser, kW: R = 1.3 Rmin (floor 0.3), the vapour (R + 1) D condensed at its
    bubble point and the distillate cooled to its stream's temperature; the reboiler closes the
    energy balance, so that the feed's flash into the vacuum is counted."""
    f, d, b = kmol(feed), kmol(top), kmol(bottom)
    t_top, t_bot = bubble(d, p_top), bubble(b, p_bottom)
    t_feed = bubble(f, (p_top + p_bottom) / 2)
    cond = {c: n for c, n in f.items() if c not in GASES}
    cp_f = sum(n * cp_liquid(c) for c, n in cond.items())
    # the first vapour of the feed is what its flash makes: heat of vaporization at its composition
    y = {c: n * psat(c, t_feed) for c, n in cond.items() if c in PSAT}
    hv_f = sum(v * h_vap(c) for c, v in y.items()) / sum(y.values())
    q = 1 + cp_f * (t_feed - val(feed, "temperature")) / (hv_f * sum(cond.values()))
    rmin, alpha = minimum_reflux(f, d, (t_top + t_bot) / 2, q)
    reflux = max(REFLUX_FACTOR * rmin, REFLUX_FLOOR)
    dc = {c: n for c, n in d.items() if c not in GASES}
    t_dist = val(top, "temperature")
    q_cond = ((reflux + 1) * sum(n * h_vap(c) for c, n in dc.items())
              + enthalpy(d, t_top) - enthalpy(d, t_dist)) / 3600.0
    q_reb = q_cond + (enthalpy(d, t_dist) + enthalpy(b, t_bot)
                      - enthalpy(f, val(feed, "temperature"))) / 3600.0
    vols = ", ".join(f"{c} {a:.1f}" for c, a in sorted(alpha.items(), key=lambda i: -i[1])
                     if c != "heavy")
    print(f"{name}: top {t_top:.1f} K, bottom {t_bot:.1f} K, feed q {q:.3f}, Rmin {rmin:.3f}, R "
          f"{reflux:.3f}; volatility to MCA: {vols}; reboiler {q_reb:.1f} kW, condenser {q_cond:.1f} kW")
    return q_reb, q_cond, t_bot


def check(what, stated, wanted, tolerance=SPLIT_TOLERANCE):
    ok = abs(stated - wanted) <= tolerance * wanted
    print(f"check {what}: flowsheet {stated:.5f}, wanted {wanted:.5f} {'ok' if ok else 'DIFFERS'}")
    return ok


def main() -> None:
    out: dict[str, dict] = {}
    ok = []

    # --- chlorination (D-004, D-005)
    s6, s7, s10 = kmol("S6"), kmol("S7"), kmol("S10")
    ok.append(check("V-101 acid chloride per HCl in the gas", s6["ACCL"] / s6["HCL"], GAS_ACCL))
    ok.append(check("V-101 acetic acid per HCl in the gas", s6["HAC"] / s6["HCL"], GAS_HAC))
    ok.append(check("V-101 HCl left in the crude, mass fraction",
                    s7["HCL"] * COMPS["HCL"]["molar_mass"] / val("S7", "flow"), CRUDE_HCL))
    gas10 = sum(n for c, n in s10.items() if c in GASES)
    p10, ps = val("S10", "pressure"), psat("HAC", val("S10", "temperature"))
    ok.append(check("C-101 acetic acid in the leaving gas, kmol/h", s10["HAC"], gas10 * ps / (p10 - ps)))
    # Q1 (propagate) counts S5 as liquid with its gases at the chlorinator's temperature
    organics6 = {c: n for c, n in s6.items() if c not in GASES}
    q2 = (enthalpy(s6, val("S5", "temperature")) - enthalpy(s6, val("S6", "temperature"))
          - sum(n * h_vap(c) for c, n in organics6.items())) / 3600.0
    out["Q2"] = {"duty": round(q2, 1)}
    s3 = kmol("S3")
    q3 = (enthalpy(s3, val("S3", "temperature")) + enthalpy(s6, val("S6", "temperature"), vapour=True)
          - HEATS["ACY"] * s3["AAN"] - enthalpy(kmol("S9"), val("S9", "temperature"))
          - enthalpy(s10, val("S10", "temperature"), vapour=True)) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}

    # --- catalyst column and hydrolyser (D-006)
    q4, q5, t12 = column("C-102", "S7", "S11", "S12", 50.0, 55.0)
    out["Q4"], out["Q5"] = {"duty": round(q4, 1)}, {"duty": round(q5, 1)}
    out["S12"] = {"temperature": round(t12, 2)}
    s12, s14, s15 = kmol("S12"), kmol("S14"), kmol("S15")
    h15 = enthalpy(s12, t12) + enthalpy(s14, val("S14", "temperature")) - HEATS["HYD"] * s12["ACCL"]
    t15 = solve(lambda t: enthalpy(s15, t) - h15, 280, 480)
    out["S15"] = {"temperature": round(t15, 2)}

    # S13: the scrub liquor and the two recycles mixed, with the heat of the hydrolysis
    s9, s11, s32, s13 = kmol("S9"), kmol("S11"), kmol("S32"), kmol("S13")
    h13 = (sum(enthalpy(s, val(i, "temperature")) for i, s in (("S9", s9), ("S11", s11), ("S32", s32)))
           - HEATS["HYD"] * (s9["H2O"] + s32["H2O"]))
    out["S13"] = {"temperature": round(solve(lambda t: enthalpy(s13, t) - h13, 270, 400), 2)}

    # --- hydrodechlorination (D-007)
    s16, s17, s18, s19, s20 = (kmol(s) for s in ("S16", "S17", "S18", "S19", "S20"))
    h19 = enthalpy(s17, val("S17", "temperature")) + enthalpy(s18, val("S18", "temperature"))
    t19 = solve(lambda t: enthalpy(s19, t) - h19, 280, 450)
    out["S19"] = {"temperature": round(t19, 2)}
    t16 = val("S16", "temperature")
    heavies = s20["GAMA"]
    reversion = s20["HAC"] - s16["HAC"]
    converted = s16["DCA"] - s20["DCA"]
    heat = -(HEATS["HDC"] * converted + HEATS["ORD"] * reversion + HEATS["HVY"] * heavies)
    h20 = enthalpy(s16, t16) + h19 + heat
    t20 = solve(lambda t: two_phase_enthalpy(s20, t, val("S20", "pressure")) - h20, 380, 455)
    vap = sum(evaporated(s20, t20, val("S20", "pressure")).values())
    dry = solve(lambda t: enthalpy(s20, t) - h20, 380, 520)
    out["S20"] = {"temperature": round(t20, 2)}
    q6 = (enthalpy(s16, t16) - enthalpy(s15, t15)) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}
    h21 = h20 - q6 * 3600.0
    t21 = solve(lambda t: two_phase_enthalpy(s20, t, val("S21", "pressure")) - h21, 330, 455)
    out["S21"] = {"temperature": round(t21, 2)}
    # E-202 and V-201 are one flash: the duty takes the gas and the liquid V-201 sends out, and the
    # condensables of that gas are checked against Raoult's law with the HCl partition of V-201's
    # recovery (the undissolved HCl alone carries vapour, the dissolved HCl dilutes the liquid)
    s22, s23, s24 = kmol("S22"), kmol("S23"), kmol("S24")
    t22, p22 = val("S22", "temperature"), val("S22", "pressure")
    if {val(s, "temperature") for s in ("S23", "S24")} != {t22} or {val(s, "pressure") for s in ("S23", "S24")} != {p22}:
        raise SystemExit("V-201's outlets are not at the state of S22 (D-007)")
    flashed = evaporated(s22, t22, p22, dissolved={c: n for c, n in s24.items() if c in GASES})
    for c, n in flashed.items():
        if c in PSAT and n:
            ok.append(check(f"V-201 {c} in the gas, kmol/h", s23.get(c, 0.0), n, FLASH_TOLERANCE))
    q7 = (h21 - enthalpy(s23, t22, vapour=True) - enthalpy(s24, t22)) / 3600.0
    out["Q7"] = {"duty": round(q7, 1)}
    print(f"R-201: heat of reaction {heat / 3600:.1f} kW, outlet {t20:.1f} K with {vap:.2f} kmol/h of acids "
          f"evaporated into the hydrogen ({dry:.1f} K without); E-201 approach {t20 - t16:.1f} K hot end, "
          f"{t21 - t15:.1f} K cold end")
    if min(t20 - t16, t21 - t15) < MIN_APPROACH:
        raise SystemExit("E-201's approach is below its minimum (D-007)")
    print(f"V-201: {s23['HCL'] / s22['HCL']:.3f} of the HCl in the gas; vapour to flowsheet split: "
          + ", ".join(f"{c} {n / s22[c]:.4g}" for c, n in flashed.items() if n))

    # A-201: HCl and the acids' vapour absorbed into all the water, adiabatic
    s25, s26, s27 = kmol("S25"), kmol("S26"), kmol("S27")
    h26 = (enthalpy(s23, val("S23", "temperature"), vapour=True) + enthalpy(s25, val("S25", "temperature"))
           - enthalpy(s27, val("S27", "temperature")) - H_ABS_DILUTE * s26["HCL"])
    t26 = T0 + h26 / (val("S26", "flow") * CP_WEAK)
    out["S26"] = {"temperature": round(t26, 2)}

    # --- hydrochloric acid (D-008)
    s30, s31 = kmol("S30"), kmol("S31")
    q8 = (enthalpy(s10, val("S10", "temperature"), vapour=True) + h26
          - H_ABS_32 * s30["HCL"] + H_ABS_DILUTE * s26["HCL"]
          - enthalpy(s31, val("S31", "temperature"))
          - val("S30", "flow") * CP_ACID * (val("S30", "temperature") - T0)) / 3600.0
    out["Q8"] = {"duty": round(q8, 1)}

    # --- distillation (D-009)
    q9, q10, t33 = column("C-301", "S24", "S32", "S33", 10.0, 13.0)
    out["Q9"], out["Q10"] = {"duty": round(q9, 1)}, {"duty": round(q10, 1)}
    out["S33"] = {"temperature": round(t33, 2)}
    q11, q12, t35 = column("C-302", "S33", "S34", "S35", 6.0, 8.0)
    out["Q11"], out["Q12"] = {"duty": round(q11, 1)}, {"duty": round(q12, 1)}
    out["S35"] = {"temperature": round(t35, 2)}
    s34, s36, s37 = kmol("S34"), kmol("S36"), kmol("S37")
    h37 = enthalpy(s34, val("S34", "temperature")) + enthalpy(s36, val("S36", "temperature"))
    t37 = solve(lambda t: enthalpy(s37, t) - h37, 290, 360)
    out["S37"] = {"temperature": round(t37, 2)}
    out["Q13"] = {"duty": round((h37 - enthalpy(s37, val("S38", "temperature"))) / 3600.0, 1)}

    # --- P2: the vacuum pumps and the liquid pumps
    pumped = ("S9", "S11", "S12", "S13", "S15", "S25", "S30", "S32", "S33", "S34", "S35", "S38")
    m3h = sum(val(s, "flow") for s in pumped) / RHO_LIQ
    out["P2"] = {"duty": round(VACUUM_PUMPS_KW + m3h * PUMP_DP_KPA / 3600.0 / PUMP_EFFICIENCY, 1)}

    # --- figures for DESIGN.md and lca/lca.yaml
    mca = val("S37", "flow") * 0.75
    naoh = (s31["HCL"] + 2 * s31["CL2"]) * MM["NAOH"] * 1.1  # 10 % excess, ASSUMED (D-008)
    for k, v in out.items():
        if "duty" in v:
            print(f"{k} {v['duty']:8.1f} kW  {v['duty'] / mca:.4f} kWh/kg MCA")
        else:
            print(f"{k} {v['temperature']:8.2f} K")
    steam = q4 + q9 + q11
    print(f"steam {steam:.0f} kW, {steam / mca:.3f} kWh/kg MCA; vent scrubber caustic {naoh:.2f} kg/h NaOH")
    if not all(ok):
        raise SystemExit("a split of the flowsheet differs from its check: update process/flowsheet.yaml")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
