"""What core cannot calculate in the MDEA plant (DESIGN.md D-004 to D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh methylamine (a design specification for 1.7 mol methylamine per mol of ethylene oxide at
the reactor), the stirred tank R101 from its rate laws, the ripening step R102, the component
separators, the vent splitter and the three recycles. This script

1. derives the reaction model from Example 8 of RU 2 380 354 C1 (SRC-1) alone, without reading
   a stream: the extents of the three reactions in the mixing reactor and in the desorber, the
   MMEA recycle that closes the loop, the rate constants of process/reactions.yaml and the
   selectivities of R102; and checks the ethylene oxide use it implies against the use that
   example's own productivity implies;
2. reads the streams propagate wrote and gives what core has no model for: the temperatures of
   the adiabatic mixer and of the adiabatic ripening, the bubble points of the columns, the
   methylamine flash of the desorber (its `recovery:` split), and every duty and power; it stops
   when the amine in the feed drum V-101 would boil at P-101's suction (D-005);
3. prints cross-checks: the energy balance over the plant, the temperature rise
   and pressure of a cooling failure (D-009).

Enthalpies: liquids from 298.15 K at the constant heat capacities of process/materials.yaml;
methylamine vapour as vaporised at 298.15 K and heated as an ideal gas; the amine columns'
overheads as liquid at the condensing temperature plus the heat of vaporization there. Vapour
pressures: the Antoine constants of process/materials.yaml, Raoult's law. No property package of
core covers these mixtures (DESIGN.md L-2), so all of it is a concept-stage estimate.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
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
ATM = 101.325  # kPa

# The design facts taken from RU 2 380 354 C1 (SRC-1), all from its Example 8, the one run this
# design follows (D-004); the patent's other runs are not reproduced here.
EO_LOAD = 1.7  # kg ethylene oxide per hour and litre of mixing reactor (SRC-1, Example 8)
MMA_PER_EO = 1.7  # mol/mol fed, the recycled MMEA besides (SRC-1, Example 8)
CONVERSION = 0.83  # of the ethylene oxide in the mixing reactor (SRC-1, Example 8)
WT_REACTOR = {"MMEA": 63.0, "MDEA": 35.0, "HE": 1.3}  # hydroxyethylated products there (SRC-1, Example 8)
WT_FINAL = {"MDEA": 94.6, "HE": 5.4}  # after synthesis, recycled products removed (SRC-1, Example 8)
PRODUCTIVITY = 1.08  # kg/(h L) on two equal vessels; a cross-check only (SRC-1, Example 8)
T_DESORBER = 413.15  # K, 140 C (SRC-1, Example 8)
P_SYNTHESIS = 10 * ATM  # kPa, 10 atm, both vessels (SRC-1, Example 8)

# Heats of vaporization, kJ/kmol (DESIGN.md SRC-7, D-007): methylamine at 298.15 K and near
# 302 K, MMEA at 298.15 K and near 360 K and 413 K from thermo 0.6.1; MDEA near 422 K from the
# NIST WebBook (SRC-8); the heavy ethoxylate taken as MDEA's plus 10 %, ASSUMED (a trace)
HV_MMA_298 = 23930.0
HV_MMA_TOP = 23600.0
CP_GAS_MMA = 56.0  # kJ/(kmol K), ideal gas, mean 298 to 413 K
HV = {"C102": {"MMA": 19000.0, "MMEA": 51600.0, "MDEA": 76000.0},
      "C103": {"MMEA": 46000.0, "MDEA": 71500.0, "HE": 78600.0}}
HV_MMEA_413 = 46840.0

# design choices, ASSUMED (DESIGN.md D-006 to D-008)
REFLUX = {"C101": 0.7, "C102": 0.5, "C103": 0.5}
ETA_PUMP = 0.60
ETA_DRIVE = 0.93
RHO_AMINE = 760.0  # kg/m3, the mixed amine feed
RHO_EO = 890.0  # kg/m3, ethylene oxide at 283 K
RHO_LOOP = 800.0  # kg/m3, reactor content
CP_LOOP = 2.7  # kJ/(kg K), reactor content
LOOP_DT = 10.0  # K, cooling of the reactor content over E-101
LOOP_DP = 250.0  # kPa, the cooling loop
P_AMINE_SUCTION = 500.0  # kPa(a), V-101 under nitrogen, P-101's suction without static head
SUCTION_MARGIN = 1.2  # V-101's pressure over the bubble pressure of its content, at least
P_TOP_C101 = 400.0  # kPa(a), SRC-3: 4 bar; P-104 raises the distillate to V-101
P_TOP_C102 = 5.3  # kPa(a), SRC-2: 40 mmHg; P-105 raises the distillate to V-101
P_TOP_C103 = 4.0  # kPa(a), the product leaves the condenser at this pressure
VACUUM_KW = 12.0  # liquid ring pumps of C-102 and C-103
OTHER_PUMPS_KW = 8.0  # reflux, bottoms and rundown pumps, without P-104's and P-105's transfer to V-101


def load():
    docs = [yaml.safe_load((ROOT / "process" / f"{n}.yaml").read_text(encoding="utf-8"))
            for n in ("flowsheet", "materials", "reactions")]
    comps = {c["id"]: c for c in docs[1]["components"]}
    streams = {s["id"]: s for s in docs[0]["streams"]}
    steps = {s["id"]: s for s in docs[0]["steps"]}
    return comps, docs[2], streams, steps


def psat(c, t, comps):
    v = comps[c]["vapour_pressure"]
    return 10 ** (v["a"] - v["b"] / (t + v["c"]))


def root(f, lo, hi, n=200):
    """Bisection of f on [lo, hi]; the signs at the ends must differ."""
    flo = f(lo)
    if flo * f(hi) > 0:
        raise ValueError(f"no sign change on [{lo}, {hi}]")
    for _ in range(n):
        mid = (lo + hi) / 2
        if f(mid) * flo > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bubble_p(n, t, comps):
    return sum(v * psat(c, t, comps) for c, v in n.items()) / sum(n.values())


def bubble_t(n, p, comps):
    return root(lambda t: bubble_p(n, t, comps) - p, 230.0, 650.0)


def flash(n, t, p, comps):
    """Vapour and liquid (kmol/h) of the feed n at t and p, Raoult's law."""
    total = sum(n.values())
    k = {c: psat(c, t, comps) / p for c in n}
    beta = root(lambda b: sum(v * (k[c] - 1) / (1 + b * (k[c] - 1)) for c, v in n.items()) / total,
                1e-9, 1 - 1e-9)
    liq = {c: v / (1 + beta * (k[c] - 1)) * (1 - beta) for c, v in n.items()}
    return {c: n[c] - liq[c] for c in n}, liq


# ------------------------------------------------------------ 1. the reaction model (D-004)
def example(comps):
    """Example 8 of SRC-1: extents per kmol of ethylene oxide fed, MMEA made = MMEA consumed over the whole loop.

    Unknown: s, the kg of hydroxyethylated products leaving the mixing reactor per kmol of
    ethylene oxide. Their composition gives MDEA and heavies formed there; the conversion gives
    the rest; the desorber finishes the loop. s follows from asking that the ratio of the first
    two reactions in the desorber follow the rate-constant ratio of the mixing reactor, with the
    methylamine the desorber's liquid holds at its own temperature and pressure (Raoult)."""
    ratio, conv = MMA_PER_EO, CONVERSION
    mw = {c: comps[c]["molar_mass"] for c in comps}
    na, nb, nh = (WT_REACTOR[c] / mw[c] for c in ("MMEA", "MDEA", "HE"))
    w = (WT_FINAL["HE"] / mw["HE"]) / (WT_FINAL["MDEA"] / mw["MDEA"])
    y = 1.0 / (2.0 + 3.0 * w)  # MDEA per ethylene oxide
    x = (y * (1 + w), y * (1 + w), y * w)
    eo_composition = mw["EO"] / (y * mw["MDEA"])
    eo_productivity = EO_LOAD / (2.0 * PRODUCTIVITY)

    def reactor(s):
        x3 = nh * s
        x2 = (nb + nh) * s
        x1 = conv - x2 - x3
        return x1, x2, x3, na * s - x1 + x2  # and the MMEA recycle

    def liquid_mma(r):
        rest = {"MMEA": r, "MDEA": y, "HE": y * w}
        return root(lambda m: bubble_p({**rest, "MMA": m}, T_DESORBER, comps) - P_SYNTHESIS, 1e-9, 100.0)

    def g(s):
        x1, x2, x3, r = reactor(s)
        k21 = x2 / x1 * (ratio - x1) / (na * s)
        m = min(liquid_mma(r), ratio - x[0])
        return (x[0] - x1) / (x[1] - x2) - m / (k21 * r)

    hi = min(x[1] / (nb + nh), x[2] / nh) * 0.999
    s = root(g, (conv - x[0]) / (2 * nh + nb) + 1e-9, hi)
    x1, x2, x3, r = reactor(s)
    return {"x": x, "xr": (x1, x2, x3), "recycle": r, "na_s": na * s, "nb_s": nb * s, "nh_s": nh * s,
            "k21": x2 / x1 * (ratio - x1) / (na * s), "k32": x3 / x2 * na / nb,
            "eo_composition": eo_composition, "eo_productivity": eo_productivity}


def rate_constants(e, comps):
    """k1, k2, k3 in m3/(kmol s) of Example 8's mixing reactor, on concentrations."""
    x1, x2, x3 = e["xr"]
    out = {"EO": 1 - CONVERSION, "MMA": MMA_PER_EO - x1, "MMEA": e["na_s"], "MDEA": e["nb_s"], "HE": e["nh_s"]}
    v = sum(n * comps[c]["liquid_molar_volume"] for c, n in out.items())  # m3 per kmol EO fed
    c = {k: n / v for k, n in out.items()}
    feed = EO_LOAD * 1000.0 / comps["EO"]["molar_mass"] / 3600.0  # kmol EO/(m3 s)
    k = [x1 * feed / (c["EO"] * c["MMA"]), x2 * feed / (c["EO"] * c["MMEA"]),
         x3 * feed / (c["EO"] * c["MDEA"])]
    return k, c, v


# ------------------------------------------------------------------ 2. streams and enthalpies
def kmol(stream, comps):
    st = stream["state"]["design"]
    flow, comp = st["flow"]["value"], st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def h_liq(n, t, comps):
    """kW of a liquid at t from the liquids at 298.15 K."""
    return sum(v * comps[c]["liquid_heat_capacity"] * (t - T0) for c, v in n.items()) / 3600.0


def h_desorber_vapour(n, t, comps):
    """kW of the desorber's vapour: methylamine as an ideal gas, MMEA vaporised at t."""
    h = n.get("MMA", 0.0) * (HV_MMA_298 + CP_GAS_MMA * (t - T0))
    for c in ("MMEA", "MDEA", "HE", "EO"):
        v = n.get(c, 0.0)
        h += v * (comps[c]["liquid_heat_capacity"] * (t - T0) + (HV_MMEA_413 if c == "MMEA" else 70000.0))
    return h / 3600.0


def main() -> None:
    comps, reactions, streams, steps = load()
    out: dict[str, dict] = {}

    # ---- 1. the reaction model
    e = example(comps)
    print(f"Example 8 of SRC-1 (D-004): ethylene oxide per kg of MDEA {e['eo_composition']:.3f} from the "
          f"composition, {e['eo_productivity']:.3f} from the productivity; MMEA recycle {e['recycle']:.3f} "
          f"mol/mol EO; k2/k1 {e['k21']:.2f}, k3/k2 {e['k32']:.3f}")
    k, conc, vol = rate_constants(e, comps)
    x, xr = e["x"], e["xr"]
    left = 1 - CONVERSION
    sel = {"MDEA": ((x[1] - xr[1]) - (x[2] - xr[2])) / left, "HE": (x[2] - xr[2]) / left}
    print(f"  extents over the loop {x[0]:.5f}, {x[1]:.5f}, {x[2]:.5f} kmol/kmol EO; in the "
          f"mixing reactor {xr[0]:.5f}, {xr[1]:.5f}, {xr[2]:.5f}")
    print("  concentrations kmol/m3: " + ", ".join(f"{c} {v:.3f}" for c, v in conc.items()))
    print(f"  k1, k2, k3 = {k[0]:.4e}, {k[1]:.4e}, {k[2]:.4e} m3/(kmol s) at 358.15 K; "
          f"liquid leaving {vol:.4f} m3/kmol EO")
    print(f"  R102 per kmol of EO converted: MDEA {sel['MDEA']:.6f}, HE {sel['HE']:.6f} "
          f"(net MMEA {((x[0] - xr[0]) - (x[1] - xr[1])) / left:.6f})")
    for r, kk in zip(reactions["reactions"], k):
        if abs(r["rate"]["k"]["A"] / kk - 1) > 0.002:
            raise SystemExit(f"{r['id']}: process/reactions.yaml has k {r['rate']['k']['A']}, the fit {kk:.4e}")
    for c, v in sel.items():
        if abs(steps["R102"]["selectivity"]["products"][c] - v) > 1e-4:
            raise SystemExit(f"R102's selectivity to {c} differs from the fit {v:.6f}")

    # ---- 2. streams
    n = {}
    for sid, s in streams.items():
        if s.get("kind") != "energy":
            if "flow" not in s["state"]["design"] or "composition" not in s["state"]["design"]:
                print(f"\n{sid} has no flow or composition yet: run cheme process propagate --fill")
                return
            n[sid] = kmol(s, comps)
    val = lambda sid, key: streams[sid]["state"]["design"][key]["value"]  # noqa: E731
    mass = {sid: val(sid, "flow") for sid in n}
    t = {sid: val(sid, "temperature") for sid in n}
    p = {sid: val(sid, "pressure") for sid in n}

    # the desorber's flash (D-005)
    vap, liq = flash({c: v for c, v in n["S5"].items() if c != "EO"}, t["S8"], p["S8"], comps)
    print("\nV-102 flash, share to the vapour: " + ", ".join(
        f"{c} {vap[c] / n['S5'][c]:.5f}" for c in vap))
    mma_wt = 100 * n["S8"]["MMA"] * comps["MMA"]["molar_mass"] / mass["S8"]
    print(f"  methylamine left in the liquid {mma_wt:.1f} wt% (SRC-2: not above 10-12 %)")
    for c, share in steps["D102"]["recovery"]["outlets"]["vap"].items():
        if c in vap and abs(share - vap[c] / n["S5"][c]) > 0.002:
            raise SystemExit(f"D102's split of {c} differs from the flash {vap[c] / n['S5'][c]:.5f}")

    # bubble points (D-005, D-006)
    for sid, pb in (("S9", P_TOP_C101), ("S10", p["S10"]), ("S12", p["S12"]), ("S14", p["S14"])):
        t[sid] = round(bubble_t(n[sid], pb, comps), 2)
        out[sid] = {"temperature": t[sid]}
    top12 = bubble_t(n["S11"], P_TOP_C102, comps)
    cond_t = bubble_t(n["S7"], p["S7"], comps)
    top13 = bubble_t(n["S13"], P_TOP_C103, comps)
    print(f"  condensate of V-102 boils at {cond_t:.1f} K; C-102's top condenses at {top12:.1f} K at "
          f"{P_TOP_C102:g} kPa(a), C-103's at {top13:.1f} K at {P_TOP_C103:g} kPa(a)")
    print(f"  R-101's content boils at {bubble_p(n['S4'], t['S4'], comps):.0f} kPa(a) at {t['S4']} K "
          f"against {p['S4']} kPa(a)")

    # M101, adiabatic, with P-101's work
    p1 = mass["S3"] / RHO_AMINE / 3600.0 * (p["S3"] - P_AMINE_SUCTION) / ETA_PUMP
    h_in = sum(h_liq(n[s], t[s], comps) for s in ("S1", "S7", "S9", "S11")) + p1
    t["S3"] = round(root(lambda tt: h_liq(n["S3"], tt, comps) - h_in, 200.0, 500.0), 2)
    out["S3"] = {"temperature": t["S3"]}

    # V-101 and P-101's suction: the drum's content must be liquid, each inlet able to enter (D-005)
    t_drum = root(lambda tt: h_liq(n["S3"], tt, comps) - (h_in - p1), 200.0, 500.0)
    p_drum = bubble_p(n["S3"], t_drum, comps)
    npsh = (P_AMINE_SUCTION - p_drum) * 1000.0 / (RHO_AMINE * 9.81)
    print(f"  V-101 at {t_drum:.1f} K and {P_AMINE_SUCTION:g} kPa(a): its content boils at {p_drum:.0f} kPa(a), or at "
          f"{bubble_t(n['S3'], P_AMINE_SUCTION, comps):.1f} K; {npsh:.0f} m of suction head at P-101 above boiling, "
          "before static head and line losses")
    warm = {**t, "S7": cond_t, "S11": top12}
    h_warm = sum(h_liq(n[s], warm[s], comps) for s in ("S1", "S7", "S9", "S11"))
    t_warm = root(lambda tt: h_liq(n["S3"], tt, comps) - h_warm, 200.0, 500.0)
    print(f"  without the cooling of S7 and S11 below their condensing temperatures: {t_warm:.1f} K, boiling at "
          f"{bubble_p(n['S3'], t_warm, comps):.0f} kPa(a)")
    if P_AMINE_SUCTION < SUCTION_MARGIN * p_drum:
        raise SystemExit(f"V-101's content boils at {p_drum:.0f} kPa(a): less than {SUCTION_MARGIN} times below "
                         f"P-101's suction pressure {P_AMINE_SUCTION:g} kPa(a)")
    for sid in ("S1", "S7", "S9", "S11"):
        if p[sid] <= P_AMINE_SUCTION:
            raise SystemExit(f"{sid} at {p[sid]} kPa(a) cannot enter V-101 at {P_AMINE_SUCTION:g} kPa(a)")

    # R102, adiabatic: the rest of the ethylene oxide converted (D-005)
    heats = [r["heat_of_reaction"]["value"] for r in reactions["reactions"]]

    def extents(a, b):
        x3 = n[b].get("HE", 0.0) - n[a].get("HE", 0.0)
        x2 = n[b].get("MDEA", 0.0) - n[a].get("MDEA", 0.0) + x3
        x1 = n[b].get("MMEA", 0.0) - n[a].get("MMEA", 0.0) + x2
        return x1, x2, x3

    xi = extents("S4", "S5")
    q_ripe = -sum(a * b for a, b in zip(xi, heats)) / 3600.0
    h5 = h_liq(n["S4"], t["S4"], comps) + q_ripe
    t["S5"] = round(root(lambda tt: h_liq(n["S5"], tt, comps) - h5, 200.0, 700.0), 2)
    out["S5"] = {"temperature": t["S5"]}

    # R101 (core writes no duty for a cstr; `cheme process reactors` prints its own, D-007)
    h_in = h_liq(n["S2"], t["S2"], comps) + h_liq(n["S3"], t["S3"], comps)
    t["S16"] = round(root(lambda tt: h_liq(n["S16"], tt, comps) - h_in, 200.0, 500.0), 2)
    out["S16"] = {"temperature": t["S16"]}
    xi1 = extents("S16", "S4")
    q_rx = -sum(a * b for a, b in zip(xi1, heats)) / 3600.0
    q1 = q_rx + h_in - h_liq(n["S4"], t["S4"], comps)
    print(f"\nR101: extents {xi1[0]:.3f}, {xi1[1]:.3f}, {xi1[2]:.3f} kmol/h; heat released {q_rx:.1f} kW, "
          f"to cooling water {q1:.1f} kW")
    out["Q1"] = {"duty": round(q1, 1)}
    print(f"R102: extents {xi[0]:.3f}, {xi[1]:.3f}, {xi[2]:.3f} kmol/h; heat released {q_ripe:.1f} kW, "
          f"adiabatic to {t['S5']} K")

    # V-102 and its condenser
    h6 = h_desorber_vapour(n["S6"], t["S6"], comps)
    out["Q2"] = {"duty": round(h6 + h_liq(n["S8"], t["S8"], comps) - h5, 1)}
    out["Q3"] = {"duty": round(h6 - h_liq(n["S6"], t["S7"], comps), 1)}

    # C-101
    q5 = (1 + REFLUX["C101"]) * n["S9"]["MMA"] * HV_MMA_TOP / 3600.0
    q4 = q5 + h_liq(n["S9"], t["S9"], comps) + h_liq(n["S10"], t["S10"], comps) - h_liq(n["S8"], t["S8"], comps)
    # C-102; Q7 is its condenser and the cooling of the MMEA recycle in E-105
    top2 = (1 + REFLUX["C102"]) * sum(v * HV["C102"][c] for c, v in n["S11"].items()) / 3600.0
    q6 = top2 + h_liq(n["S11"], top12, comps) + h_liq(n["S12"], t["S12"], comps) - h_liq(n["S10"], t["S10"], comps)
    q_e105 = h_liq(n["S11"], top12, comps) - h_liq(n["S11"], t["S11"], comps)
    q7 = top2 + q_e105
    print(f"  Q7: C-102's condenser {top2:.1f} kW, the recycle cooler E-105 {q_e105:.1f} kW")
    # C-103, its condenser also cools the product to storage
    top = (1 + REFLUX["C103"]) * sum(v * HV["C103"][c] for c, v in n["S13"].items()) / 3600.0
    q8 = top + h_liq(n["S13"], top13, comps) + h_liq(n["S14"], t["S14"], comps) - h_liq(n["S12"], t["S12"], comps)
    q9 = top + h_liq(n["S13"], top13, comps) - h_liq(n["S13"], t["S13"], comps)
    for name, q in (("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8), ("Q9", q9)):
        out[name] = {"duty": round(q, 1)}

    # power
    p2 = mass["S2"] / RHO_EO / 3600.0 * (p["S4"] + 200.0 - p["S2"]) / ETA_PUMP
    loop = q1 / (CP_LOOP * LOOP_DT) / RHO_LOOP * LOOP_DP / ETA_PUMP
    out["P1"] = {"duty": round(p1 / ETA_DRIVE, 2)}
    out["P2"] = {"duty": round((p2 + loop) / ETA_DRIVE, 2)}
    recycle = sum(mass[s] / RHO_AMINE / 3600.0 * (p[s] - top) / ETA_PUMP
                  for s, top in (("S9", P_TOP_C101), ("S11", P_TOP_C102)))
    print(f"  P-104 and P-105 raising S9 and S11 to V-101: {recycle / ETA_DRIVE:.2f} kW, in P3")
    out["P3"] = {"duty": round(VACUUM_KW + OTHER_PUMPS_KW + recycle / ETA_DRIVE, 1)}

    # ---- 3. checks
    product = mass["S13"]
    pure = n["S13"]["MDEA"] * comps["MDEA"]["molar_mass"]
    print("\n| item | value | unit |\n|---|---|---|")
    for kk, v in out.items():
        q = "temperature" if "temperature" in v else "duty"
        print(f"| {kk} | {v[q]} | {'K' if q == 'temperature' else 'kW'} |")
    mps, hps = out["Q2"]["duty"] + out["Q6"]["duty"], out["Q4"]["duty"] + out["Q8"]["duty"]
    cw = q1 + out["Q3"]["duty"] + out["Q7"]["duty"] + out["Q9"]["duty"]
    power = sum(out[i]["duty"] for i in ("P1", "P2", "P3"))
    print(f"\nproduct {product:.1f} kg/h with {100 * pure / product:.2f} wt% MDEA; per kg: ethylene oxide "
          f"{mass['S2'] / product:.4f}, methylamine {mass['S1'] / product:.4f} kg; per kg of pure MDEA "
          f"{mass['S2'] / pure:.4f} and {mass['S1'] / pure:.4f} (stoichiometric "
          f"{2 * comps['EO']['molar_mass'] / comps['MDEA']['molar_mass']:.4f} and "
          f"{comps['MMA']['molar_mass'] / comps['MDEA']['molar_mass']:.4f})")
    print(f"  yield of MDEA on ethylene oxide {100 * 2 * n['S13']['MDEA'] / n['S2']['EO']:.1f} %, on methylamine "
          f"{100 * n['S13']['MDEA'] / n['S1']['MMA']:.1f} %")
    print("  where the feeds' excess goes, kmol/h: "
          + "; ".join(f"{sid} " + ", ".join(f"{c} {v:.4f}" for c, v in n[sid].items() if v > 1e-6)
                      for sid in ("S15", "S14")) + f"; MMEA in the product {n['S13'].get('MMEA', 0):.4f}, HE "
          f"{n['S13'].get('HE', 0):.4f}")
    print(f"  MP steam {mps:.0f} kW ({mps / product:.3f} kWh/kg), HP steam {hps:.0f} kW ({hps / product:.3f}), "
          f"together {(mps + hps) / product:.3f} kWh/kg; cooling water {cw:.0f} kW ({cw / product:.3f}), chilled "
          f"water {q5:.0f} kW ({q5 / product:.4f}), power {power:.1f} kW ({power / product:.4f})")
    heat_in = q_rx + q_ripe + mps + hps + p1 + sum(h_liq(n[s], t[s], comps) for s in ("S1", "S2"))
    heat_out = cw + q5 + sum(h_liq(n[s], t[s], comps) for s in ("S13", "S14", "S15"))
    print(f"  energy balance over the plant: in {heat_in:.1f} kW, out {heat_out:.1f} kW")

    # a cooling failure of R-101 (D-009)
    volume = steps["R101"]["tank"]["volume"]
    v4 = sum(v * comps[c]["liquid_molar_volume"] for c, v in n["S4"].items())
    cp4 = sum(v * comps[c]["liquid_heat_capacity"] for c, v in n["S4"].items())
    mean = q_rx * 3600.0 / sum(xi1)
    rise = n["S4"]["EO"] * mean / cp4
    print(f"\nR-101: {volume} m3, residence time {60 * volume / v4:.1f} min, cooling {q1 / volume:.0f} kW/m3")
    print(f"  accumulated ethylene oxide {100 * n['S4']['EO'] / n['S2']['EO']:.0f} % of the feed, "
          f"{100 * n['S4']['EO'] * comps['EO']['molar_mass'] / mass['S4']:.1f} wt% of the content; cooling "
          f"failure with the feeds stopped: +{rise:.0f} K to {t['S4'] + rise:.0f} K")
    hot = {c: v for c, v in n["S5"].items() if c != "EO"}
    print(f"  the reacted content boils at {bubble_p(hot, t['S4'] + rise, comps):.0f} kPa(a) at that temperature")
    th = root(lambda tt: h_liq(n["S5"], tt, comps) - q_rx - q_ripe - h_in, 250.0, 900.0)
    print(f"  the feeds reacting completely without cooling: about {th:.0f} K")

    if any(v["duty"] < 0 for v in out.values() if "duty" in v):
        raise SystemExit("a duty came out negative: check the temperatures and the splits")
    if abs(heat_in - heat_out) > 0.02 * heat_out:
        raise SystemExit("the plant's energy balance does not close within 2 %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
