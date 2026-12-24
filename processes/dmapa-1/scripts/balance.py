"""What core cannot calculate in the DMAPA plant (DESIGN.md D-005 to D-008).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml (the
dimethylamine recycle, the fresh dimethylamine and hydrogen by design specifications, the two
conversion steps, the separators' splits) and writes the heats of R-101 (Q1) and R-201 (Q5).
This script reads the streams propagate wrote and gives what core has no model for:

- the temperatures of the mixed feeds S4 and S15, of the aminonitrile bottoms S7 (bubble point), of
  the vacuum pump's discharge S11, of V-201's adiabatic flash (S18 and S28), of the evaporator E-301
  (S19 and S20: the vapour's dew point) and of C-301's side draw S25 (bubble point);
- the other duties and powers: Q2 to Q4, Q6 to Q11 and P1 to P4, on one enthalpy basis, the
  liquid at 298.15 K: a liquid by the constant liquid heat capacity of process/materials.yaml, a
  vapour by the heat of vaporization at 298.15 K plus the ideal-gas heat capacity. Hydrogen and
  ammonia are always gas. Vapour pressures by Raoult's law; no mixing heat (no property package of
  core covers these amines with water and caustic soda).

It also prints the splits of V-201, E-202 and E-301 that Raoult's law gives (`recovery:` in the
flowsheet repeats them) and stops if a split there differs, or if any stream stated as liquid would
boil, or as vapour would condense, at its temperature and pressure.

Further checks that are not flowsheet values: the streams against the examples of
US 9,079,823 B2, the saturation of the gas that leaves C-101's partial condenser and the liquid in
equilibrium with it (the reflux), the minimum reflux of C-101 and C-301 (Underwood) against the
design reflux, the bubble point of the absorber's liquor and of the tails, the adiabatic temperature rise of the
addition, the heats Q1 and Q5 by hand, and the plant's energy closure.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)
GASES = ("H2", "NH3")
# heat of vaporization at 298.15 K, kJ/kmol (D-008): DMAPA the calorimetric value of the NIST
# WebBook (Lebedeva 1984); DMAPN 45.9 kJ/mol at 345 K (WebBook) brought to 298 K with the heat
# capacities of process/materials.yaml; the others thermo 0.6.1 (BIS an estimate)
HVAP298 = {"DMA": 25280.0, "AN": 33250.0, "DMAPN": 48100.0, "DMAPA": 42240.0, "BIS": 71090.0,
           "NPA": 30980.0, "H2O": 43990.0}
THERMO_NAME = {"DMA": "dimethylamine", "AN": "acrylonitrile", "NPA": "propylamine", "H2O": "water",
               "NH3": "ammonia"}
HEATS = {"ADD": -62400.0, "HYD": -120650.0, "SEC": -265000.0, "LITE": -248600.0}

# design choices, ASSUMED
REFLUX_C101 = 0.5  # mol of condensate per mol of overhead gas (D-005)
REFLUX_C301 = 9.5  # mol per mol of distillate (D-007)
ETA_VACUUM = 0.6  # K-101, isentropic
ETA_DRIVE = 0.95
ADD_PUMPS_KW, HYD_POWER_KW, PUR_PUMPS_KW = 2.0, 20.0, 3.0  # D-008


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
    flow, comp = st["flow"]["value"], st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * x[c] for c in x if x[c] > 1e-12}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 1e-12}


def value(stream, key):
    return stream["state"]["design"][key]["value"]


@lru_cache(maxsize=None)
def chem(c):
    from thermo import Chemical
    return Chemical(THERMO_NAME[c])


def psat(c, t, comps):
    """kPa: the fits of process/materials.yaml for DMAPN, DMAPA and BIS, thermo for the rest."""
    fit = comps[c].get("vapour_pressure")
    if fit:
        return 100.0 * 10 ** (fit["a"] - fit["b"] / (t + fit["c"]))
    return chem(c).VaporPressure(t) / 1000.0


def h_ig(c, t, comps):
    a = comps[c]["ideal_gas"]["cp_R"]
    return R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a)))


def h_liq(flows, t, comps):
    """kW of a liquid at t; hydrogen and ammonia as gas."""
    return sum(n * (h_ig(c, t, comps) if c in GASES
                    else comps[c]["liquid_heat_capacity"] * (t - T0)) for c, n in flows.items()) / 3600.0


def h_vap(flows, t, comps):
    return sum(n * (HVAP298.get(c, 0.0) + h_ig(c, t, comps)) for c, n in flows.items()) / 3600.0


def latent(flows, t, comps):
    cond = {c: n for c, n in flows.items() if c not in GASES}
    return h_vap(cond, t, comps) - h_liq(cond, t, comps)


def bisect(fn, target, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if fn(mid) > target else (mid, hi)
    return (lo + hi) / 2


def bubble_p(flows, t, comps):
    volatile = {c: n for c, n in flows.items() if c not in ("H2", "NAOH")}
    total = sum(volatile.values())
    return sum(n / total * psat(c, t, comps) for c, n in volatile.items())


def bubble_t(flows, p, comps):
    return bisect(lambda t: bubble_p(flows, t, comps), p, 250.0, 520.0)


def equilibrium_liquid(flows, t, p, comps):
    """Mole fractions of the liquid in equilibrium with a vapour, x = y P / psat (Raoult). They add
    up to 1 at the vapour's dew point, to less where it is superheated, to more where part of it
    would condense."""
    total = sum(flows.values())
    return {c: n / total * p / psat(c, t, comps) for c, n in flows.items() if c not in ("H2", "NAOH")}


def flash(flows, t, p, comps):
    """Vapour and liquid, kmol/h, of an equilibrium flash (Raoult); hydrogen stays gas, NaOH liquid."""
    k = {c: math.inf if c == "H2" else 0.0 if c == "NAOH" else psat(c, t, comps) / p for c in flows}
    total = sum(flows.values())

    def split(beta):  # beta: vapour fraction
        return {c: n if math.isinf(k[c]) else n * k[c] * beta / (1 - beta + k[c] * beta)
                for c, n in flows.items() if k[c] > 0.0}

    # the vapour fraction assumed less the one found is negative below the solution, positive above
    beta = bisect(lambda b: b * total - sum(split(b).values()), 0.0, 1e-9, 1.0 - 1e-9)
    gas = split(beta)
    return gas, {c: v - gas.get(c, 0.0) for c, v in flows.items()}


def dew_t(flows, p, comps):
    return bisect(lambda t: -sum(equilibrium_liquid(flows, t, p, comps).values()), -1.0, 250.0, 520.0)


def underwood(feed, dist, alpha, q):
    """Minimum reflux ratio: the largest over the roots between neighbouring volatilities."""
    total, d_tot = sum(feed.values()), sum(dist.values())
    z = {c: n / total for c, n in feed.items()}
    levels = sorted({alpha[c] for c in z})
    best = 0.0
    for lo, hi in zip(levels, levels[1:]):
        f = lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in z) - (1.0 - q)
        a, b = lo + 1e-9 * (hi - lo), hi - 1e-9 * (hi - lo)
        for _ in range(200):
            mid = (a + b) / 2
            a, b = (a, mid) if f(mid) > 0 else (mid, b)
        th = (a + b) / 2
        best = max(best, sum(alpha[c] * n / d_tot / (alpha[c] - th) for c, n in dist.items()) - 1.0)
    return best


def main() -> None:
    comps, streams, energy = load()
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: value(s, "temperature") for sid, s in streams.items()}
    p = {sid: value(s, "pressure") for sid, s in streams.items()}
    kg = {sid: value(s, "flow") for sid, s in streams.items()}
    mw = {c: comps[c]["molar_mass"] for c in comps}
    wt = {sid: {c: 100 * v * mw[c] / kg[sid] for c, v in f.items()} for sid, f in n.items()}
    out: dict[str, dict] = {}

    # ---- temperatures
    h = h_liq(n["S1"], t["S1"], comps) + h_liq(n["S2"], t["S2"], comps) + h_liq(n["S3"], t["S3"], comps)
    t["S4"] = round(bisect(lambda x: h_liq(n["S4"], x, comps), h + ADD_PUMPS_KW * ETA_DRIVE, 280, 340), 2)
    h = sum(h_liq(n[s], t[s], comps) for s in ("S10", "S12", "S13"))
    t["S15"] = round(bisect(lambda x: h_liq(n["S15"], x, comps), h, 280, 340), 2)
    t["S7"] = round(bubble_t(n["S7"], p["S7"], comps), 1)
    # V-201 (D-006): the reactor's effluent let down adiabatically, gas and liquid in equilibrium;
    # E-202: the gas cooled to S17's temperature, condensate and vent in equilibrium
    h = h_liq(n["S16"], t["S16"], comps)

    def h_flash(x):
        gas, liq = flash(n["S16"], x, p["S28"], comps)
        return h_vap(gas, x, comps) + h_liq(liq, x, comps)

    t["S18"] = t["S28"] = round(bisect(h_flash, h, 300.0, t["S16"]), 2)
    # C-301's side draw is a boiling liquid of the column (D-007)
    t["S25"] = round(bubble_t(n["S25"], p["S25"], comps), 2)
    # E-301 (D-007): S19 is all vapour, so the evaporator boils at the vapour's dew point
    t["S19"] = t["S20"] = round(dew_t(n["S19"], p["S19"], comps), 2)

    # ---- K-101 (D-005): ideal gas, isentropic efficiency 0.6
    gas = n["S6"]
    cp = 3600.0 * (h_vap(gas, t["S6"] + 0.5, comps) - h_vap(gas, t["S6"] - 0.5, comps)) / sum(gas.values())
    t2s = t["S6"] * (p["S11"] / p["S6"]) ** (R / cp)
    w_shaft = (h_vap(gas, t2s, comps) - h_vap(gas, t["S6"], comps)) / ETA_VACUUM
    t["S11"] = round(bisect(lambda x: h_vap(gas, x, comps), h_vap(gas, t["S6"], comps) + w_shaft, 300, 600), 1)
    for sid in ("S4", "S7", "S11", "S15", "S18", "S19", "S20", "S25", "S28"):
        out[sid] = {"temperature": t[sid]}

    # ---- C-101, E-102 and A-101 (D-005)
    # partial condenser: the gas S6 leaves saturated and the reflux is the liquid in equilibrium
    # with it, so mostly aminonitrile; the vapour from the top stage is both together, at its dew point
    x_refl = equilibrium_liquid(n["S6"], t["S6"], p["S6"], comps)
    x_sum = sum(x_refl.values())
    refl = {c: REFLUX_C101 * sum(n["S6"].values()) * x / x_sum for c, x in x_refl.items()}
    top = {c: n["S6"][c] + refl[c] for c in n["S6"]}
    t_c101 = dew_t(top, p["S6"], comps)
    q3 = h_vap(top, t_c101, comps) - h_vap(n["S6"], t["S6"], comps) - h_liq(refl, t["S6"], comps)
    q2 = q3 + h_vap(n["S6"], t["S6"], comps) + h_liq(n["S7"], t["S7"], comps) - h_liq(n["S5"], t["S5"], comps)
    q4 = h_liq(n["S7"], t["S7"], comps) - h_liq(n["S8"], t["S8"], comps)
    q6 = h_vap(n["S11"], t["S11"], comps) + h_liq(n["S9"], t["S9"], comps) - h_liq(n["S3"], t["S3"], comps)

    # ---- E-202 (D-006)
    q11 = h_vap(n["S28"], t["S28"], comps) - h_vap(n["S17"], t["S17"], comps) - h_liq(n["S29"], t["S29"], comps)

    # ---- E-301, C-301 and E-303 (D-007)
    q7 = h_vap(n["S19"], t["S19"], comps) + h_liq(n["S20"], t["S20"], comps) - h_liq(n["S18"], t["S18"], comps) \
        - h_liq(n["S29"], t["S29"], comps)
    t_top = bubble_t({c: v for c, v in n["S24"].items() if c in ("H2O", "DMAPA")}, p["S24"], comps)
    lat = (1 + REFLUX_C301) * latent(n["S24"], t_top, comps) * sum(n["S24"].values()) \
        / sum(v for c, v in n["S24"].items() if c not in GASES)
    q9 = lat + h_liq(n["S24"], t_top, comps) - h_liq(n["S24"], t["S24"], comps)
    q8 = q9 + h_liq(n["S24"], t["S24"], comps) + h_liq(n["S25"], t["S25"], comps) \
        + h_liq(n["S27"], t["S27"], comps) - h_vap(n["S19"], t["S19"], comps) - h_liq(n["S22"], t["S22"], comps)
    q10 = h_liq(n["S25"], t["S25"], comps) - h_liq(n["S26"], t["S26"], comps)
    for k, v in {"Q2": q2, "Q3": q3, "Q4": q4, "Q6": q6, "Q7": q7, "Q8": q8, "Q9": q9, "Q10": q10, "Q11": q11,
                 "P1": w_shaft / ETA_DRIVE, "P2": ADD_PUMPS_KW, "P3": HYD_POWER_KW, "P4": PUR_PUMPS_KW}.items():
        out[k] = {"duty": round(v, 1)}

    # ---- the streams against the patent's examples
    print("Against US 9,079,823 B2 (SRC-1):\n| quantity | flowsheet | patent |\n|---|---|---|")
    light = sum(wt["S24"].get(c, 0.0) for c in ("NH3", "DMA", "NPA", "DMAPA"))
    for name, mine, theirs in (
            ("Ex. 1 fresh dimethylamine, kg/h", kg["S2"], "578"),
            ("Ex. 1 recycled solution, kg/h", kg["S3"], "1397"),
            ("Ex. 1 its dimethylamine, wt%", wt["S3"]["DMA"], "8.2"),
            ("Ex. 1 aminonitrile, kg/h", kg["S10"], "1258"),
            ("Ex. 1 its purity, wt%", wt["S10"]["DMAPN"], "at least 99.6"),
            ("Ex. 2 crude with the vent condensate, kg/h", kg["S18"] + kg["S29"], "1362 (2 x 681)"),
            ("Ex. 3 evaporator bottoms, kg/h", kg["S20"], "7.8"),
            ("Ex. 3 column water, kg/h", kg["S24"], "56"),
            ("Ex. 3 its light amines, wt%", light, "about 3"),
            ("Ex. 3 product, kg/h", kg["S26"], "1300"),
            ("Ex. 3 its purity, wt%", wt["S26"]["DMAPA"], "at least 99.8"),
            ("Ex. 3 tails, kg/h", kg["S27"], "6")):
        print(f"| {name} | {mine:.2f} | {theirs} |")

    # ---- the splits by equilibrium (Raoult) against the flowsheet's `recovery:`
    gas201, _ = flash(n["S16"], t["S28"], p["S28"], comps)
    gas202, _ = flash(n["S28"], t["S17"], p["S17"], comps)
    feed301 = {c: n["S18"].get(c, 0.0) + n["S29"].get(c, 0.0) for c in n["S18"]}
    x20 = equilibrium_liquid(n["S19"], t["S19"], p["S19"], comps)
    bot301 = {c: x20[c] / x20["DMAPA"] * n["S20"]["DMAPA"] for c in ("H2O", "BIS", "DMAPN")}
    split = {"V201": {c: gas201[c] / v for c, v in n["S16"].items() if c != "NAOH"},
             "E202": {c: gas202[c] / v for c, v in n["S28"].items()},
             "E301": {c: v / feed301[c] for c, v in bot301.items()}}
    real = {"V201": {c: n["S28"].get(c, 0.0) / n["S16"][c] for c in split["V201"]},
            "E202": {c: n["S17"].get(c, 0.0) / n["S28"][c] for c in split["E202"]},
            "E301": {c: n["S20"].get(c, 0.0) / feed301[c] for c in split["E301"]}}
    print("\nsplits by equilibrium (to S28, S17 and S20):")
    for unit, values in split.items():
        print(f"  {unit}: " + ", ".join(f"{c} {v:.6g}" for c, v in values.items()))
    iterating = bool(os.environ.get("BALANCE_SPLITS"))  # writes them to repeat them in the flowsheet
    if iterating:
        Path(os.environ["BALANCE_SPLITS"]).write_text(json.dumps(split), encoding="utf-8")
    elif any(abs(real[u][c] - v) > 0.002 * v + 1e-6 for u in split for c, v in split[u].items()):
        raise SystemExit("a split of V-201, E-202 or E-301 is not the equilibrium one")
    print(f"V-201: {t['S28']} K after the let-down, gas "
          + ", ".join(f"{c} {100 * v / sum(n['S28'].values()):.2f}" for c, v in n["S28"].items())
          + f" mol%; vent S17 at {t['S17']} K "
          + ", ".join(f"{c} {100 * v / sum(n['S17'].values()):.2f}" for c, v in n["S17"].items()) + " mol%")

    # ---- the phase of every stream (Raoult): a liquid at or below its bubble pressure, a vapour with
    # no liquid in equilibrium (0.3 % for the rounding of temperatures and splits)
    for sid, f in n.items():
        phase = value(streams[sid], "phase")
        volatile = {c: v for c, v in f.items() if c not in ("H2", "NAOH")}
        if not volatile or iterating:
            continue
        if phase == "liquid" and bubble_p(f, t[sid], comps) > 1.003 * p[sid]:
            raise SystemExit(f"{sid} is stated as liquid but boils at {t[sid]} K and {p[sid]} kPa(a)")
        if phase == "vapor" and sum(equilibrium_liquid(f, t[sid], p[sid], comps).values()) > 1.003:
            raise SystemExit(f"{sid} is stated as vapour but condenses at {t[sid]} K and {p[sid]} kPa(a)")
    if not iterating:
        print("every stream is in its stated phase")
    print(f"\nabsorber liquor S3: bubble pressure at {t['S3']} K {bubble_p(n['S3'], t['S3'], comps):.0f} kPa "
          f"against {p['S11']:.0f} kPa(a) in A-101; reactor effluent S5 at {t['S5']} K "
          f"{bubble_p(n['S5'], t['S5'], comps):.0f} kPa against {p['S5']:.0f}")
    print(f"tails S27: bubble point at {p['S27']:.0f} kPa(a) {bubble_t(n['S27'], p['S27'], comps):.1f} K, "
          f"patent 418.2 K; side draw S25 at {p['S25']:.0f}: {t['S25']:.1f} K, patent 406.2 K; "
          f"C-301 top {t_top:.1f} K")

    dew6 = dew_t(n["S6"], p["S6"], comps)
    print(f"C-101 partial condenser: gas S6 at {t['S6']} K, dew point {dew6:.2f} K; reflux "
          + ", ".join(f"{c} {100 * x / x_sum:.1f}" for c, x in x_refl.items())
          + f" mol%, {sum(refl.values()):.3f} kmol/h; vapour from the top stage "
          + f"{100 * top['DMAPN'] / sum(top.values()):.1f} mol% DMAPN at {t_c101:.1f} K")
    if abs(dew6 - t["S6"]) > 0.1:
        raise SystemExit("S6 is not saturated at the condenser's temperature: correct C101's DMAPN split")
    p19 = p["S19"] / sum(equilibrium_liquid(n["S19"], 400.15, p["S19"], comps).values())
    print(f"E-301: S19 is all vapour at {p['S19']} kPa(a) from {dew_t(n['S19'], p['S19'], comps):.2f} K; at the "
          f"patent's 400.15 K only below about {p19:.1f} kPa(a); bubble point of S20 {bubble_t(n['S20'], p['S20'], comps):.1f} K")

    # ---- minimum reflux (Underwood, Raoult): C-101 liquid feed taken as q = 1, volatilities at the
    # mean column temperature; C-301 the vapour feed S19 let down to the column's 97 kPa(a), slightly
    # superheated (q just below 0), volatility at its dew point there, where the pinch lies; the side
    # draw is counted with the bottoms
    t1 = (bubble_t(n["S7"], 52.0, comps) + 313.15) / 2
    a1 = {c: psat(c, t1, comps) / psat("DMAPN", t1, comps) for c in n["S5"]}
    r1 = underwood(n["S5"], n["S6"], a1, 1.0)
    t3 = dew_t(n["S19"], p["S25"], comps)
    q301 = (h_vap(n["S19"], t3, comps) - h_vap(n["S19"], t["S19"], comps)) / latent(n["S19"], t3, comps)
    feed3 = {c: v for c, v in n["S19"].items() if c in ("H2O", "DMAPN", "DMAPA", "BIS", "DMA", "NPA", "NH3")}
    a3 = {c: psat(c, t3, comps) / psat("DMAPA", t3, comps) for c in feed3}
    key3 = {c: v for c, v in feed3.items() if c in ("H2O", "DMAPA")}
    dist3 = {c: v for c, v in n["S24"].items() if c in key3}
    r3 = underwood(key3, dist3, a3, q301)
    print(f"minimum reflux: C-101 {r1:.3f}, design {REFLUX_C101} ({REFLUX_C101 / r1:.0f} times); C-301 {r3:.2f} "
          f"(water/DMAPA relative volatility {a3['H2O']:.3f} at {t3:.1f} K, q {q301:.4f}), design {REFLUX_C301} ({REFLUX_C301 / r3:.2f} times)")
    v_top = (1 + REFLUX_C301) * sum(n["S24"].values())
    print(f"C-301: overhead vapour {v_top:.1f} kmol/h, of which the feed vapour {sum(n['S19'].values()):.1f}")
    if REFLUX_C101 <= r1 or REFLUX_C301 <= r3:
        raise SystemExit("a design reflux is not above its calculated minimum")

    # ---- reaction heats by hand; R-201's agitator and filter loop end as heat in the slurry (P3)
    d = {c: n["S16"].get(c, 0) - n["S15"].get(c, 0) - n["S14"].get(c, 0) for c in comps}
    xi = {"ADD": n["S4"]["AN"] - n["S5"]["AN"], "SEC": d["BIS"], "HYD": d["DMAPA"], "LITE": d["NPA"]}
    q_rx = {r: -xi[r] * HEATS[r] / 3600.0 for r in xi}
    q1 = q_rx["ADD"] + h_liq(n["S4"], t["S4"], comps) - h_liq(n["S5"], t["S5"], comps)
    q5 = HYD_POWER_KW + q_rx["HYD"] + q_rx["SEC"] + q_rx["LITE"] + h_liq(n["S15"], t["S15"], comps) \
        + h_liq(n["S14"], t["S14"], comps) - h_liq(n["S16"], t["S16"], comps)
    core = [energy[q]["state"]["design"]["duty"]["value"] for q in ("Q1", "Q5")]
    print(f"R-101: reaction heat {q_rx['ADD']:.1f} kW, removed {q1:.1f} kW (core's Q1 {core[0]:.1f}); "
          f"R-201: {q_rx['HYD'] + q_rx['SEC'] + q_rx['LITE']:.1f} kW and {HYD_POWER_KW:.0f} kW of agitation, removed {q5:.1f} kW (core's Q5 {core[1]:.1f})")
    t_ad = bisect(lambda x: h_liq(n["S5"], x, comps), h_liq(n["S4"], t["S4"], comps) + q_rx["ADD"], 290, 700)
    print(f"R-101 without cooling: {t_ad:.0f} K, {t_ad - t['S4']:.0f} K above its feed")

    # ---- summary and energy closure
    prod = kg["S26"]
    duty = {k: v["duty"] for k, v in out.items() if "duty" in v} | {"Q1": core[0], "Q5": core[1]}
    mps, lps = duty["Q2"] + duty["Q8"], duty["Q7"]
    cw = sum(duty[q] for q in ("Q1", "Q3", "Q4", "Q5", "Q9", "Q10"))
    chw = duty["Q6"] + duty["Q11"]
    power = sum(duty[q] for q in ("P1", "P2", "P3", "P4"))
    h_in = sum(h_liq(n[s], t[s], comps) for s in ("S1", "S2", "S12", "S13", "S14", "S21"))
    h_out = sum(h_liq(n[s], t[s], comps) for s in ("S23", "S24", "S26", "S27")) + h_vap(n["S17"], t["S17"], comps)
    v302 = h_liq(n["S20"], t["S20"], comps) + h_liq(n["S21"], t["S21"], comps) \
        - h_liq(n["S22"], t["S22"], comps) - h_liq(n["S23"], t["S23"], comps)
    closure = h_in + sum(q_rx.values()) + mps + lps + w_shaft + ADD_PUMPS_KW * ETA_DRIVE + HYD_POWER_KW - cw - chw - h_out
    print("\n| item | value | unit |\n|---|---|---|")
    for k, v in out.items():
        print(f"| {k} | {v.get('temperature', v.get('duty'))} | {'K' if 'temperature' in v else 'kW'} |")
    print(f"\nproduct {prod:.1f} kg/h; per kg: acrylonitrile {kg['S1'] / prod:.4f}, dimethylamine {kg['S2'] / prod:.4f}, "
          f"hydrogen {kg['S14'] / prod:.4f}, water {(kg['S12'] + kg['S21']) / prod:.4f} kg; MP steam {mps / prod:.3f}, "
          f"LP steam {lps / prod:.3f}, cooling water {cw / prod:.3f}, chilled water {chw / prod:.4f}, power {power / prod:.4f} kWh")
    print(f"energy closure of the plant {closure:.2f} kW: V-302's cooling to the surroundings, {v302:.2f} kW, is "
          "not charged to a duty")
    if any(v < 0 for v in duty.values()):
        raise SystemExit("a duty came out negative: check the temperatures and the splits")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
