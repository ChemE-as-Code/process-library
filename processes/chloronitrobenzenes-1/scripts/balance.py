"""Temperatures, duties and powers core does not calculate for chloronitrobenzenes-1 (DESIGN.md D-009).

Run with `cheme run scripts/balance.py` from the process folder, after `cheme process propagate
--fill`, which solves the material balance (feeds, conversion reactor, component separators and
five recycles). This script reads the streams and gives:

- the temperatures of the adiabatic mixers, of the nitrator's outlet, of the washes and of the
  columns' ends;
- the duties Q1 to Q21 and the powers P1 to P3 (kW).

Enthalpy basis: liquids from 298.15 K. The acid phase takes the heat capacity of Zeleznik (1991),
Table 7, linear in composition and temperature between 298.15 and 350 K and constant above;
nitric acid and the organics have constant mass heat capacities. The heat of nitration is
calibrated on Example 1 of US 6,586,645 B2 with these same heat capacities. Water leaving the acid takes its heat of
vaporisation and its heat of desorption (Zeleznik, Table 7, 350 K); the nitric acid's water gives
the latter back at the mixed-acid tee. The isomer columns: Underwood's minimum reflux on ideal
relative volatilities times REFLUX_FACTOR.

Printed only: the heat of nitration against two independent values, the crystallisers' mother
liquors against the eutectic, the columns' stages, and the steam with a smaller volatility.

With BALANCE_OUTPUT set, writes the values the flowsheet cites from this script (balance-output
contract, library ADR 0027). `--check-thermo` prints the property values from thermo.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15
ISOMERS = ("PCN", "OCN", "MCN")

# --- sourced data (source register, DESIGN.md)
# liquid heat capacities, kJ/(kmol K): thermo 0.6.1 (SRC-6), chlorobenzene at 343 K, the isomers
# at 400 K; the dinitro compound's is an estimate of the package (420 K); nitric acid, water: CRC
CP_MOL = {"CB": 161.8, "PCN": 228.1, "OCN": 229.9, "MCN": 235.1, "DNCB": 261.6, "CDNP": 261.6,
          "HNO3": 109.9, "H2O": 75.3, "NAOH": 75.3, "NOX": 29.9}
# aqueous sulfuric acid, Zeleznik 1991 Table 7 (SRC-5): x(H2SO4) -> Cp/R per mole of solution
CP_ACID = {298.15: ((0.40, 11.5030), (0.46, 12.3688)), 350.0: ((0.40, 12.9045), (0.46, 13.9097))}
HDES = 17700.0  # kJ/kmol water: mean of 16.6 (x 0.397) and 18.9 (x 0.456) at 350 K, SRC-5
HV_W = 38200.0  # kJ/kmol, water at 421 K, thermo 0.6.1
HV_W_TOP, HV_CB_TOP, HV_HNO3 = 43260.0, 40317.0, 38770.0  # kJ/kmol at C-101's top; nitric acid
HV_CN = 57500.0  # kJ/kmol, the chloronitrobenzenes at about 410 K (thermo 0.6.1, an estimate)
# vapour pressure, Pa, at 400 and 460 K (thermo 0.6.1, method LANDOLT), ln P linear in 1/T
PSAT = {"PCN": (3364.1, 27339.3), "OCN": (2830.4, 22202.9), "MCN": (3743.9, 28245.1)}
HFUS = {"PCN": 14100.0, "OCN": 17900.0}  # kJ/kmol (CRC in chemicals 1.5.2)
TMELT = {"PCN": 356.7, "OCN": 305.9}  # K (chemicals 1.5.2)
EUTECTIC_P = 0.335  # para in para + ortho at 14 C, US 3,368,365 A (SRC-3)
# US 6,586,645 B2 Example 1 (SRC-1): kg/h of 81 % sulfuric acid, 70.6 % nitric acid,
# chlorobenzene with 7-8 % chloronitrobenzene; 40 C to 92-94 C
EX1 = {"acid": 186.0, "w_acid": 0.81, "nitric": 13.3, "w_nitric": 0.706, "org": 19.7, "t": (313.15, 366.15)}

# --- ASSUMED design figures (DESIGN.md D-005 to D-009)
CONVERSION = 0.996  # of the nitric acid (process/reactions.yaml)
ETA_PUMP = 0.70
RHO_ACID = 1730.0  # kg/m3, 82 wt% sulfuric acid, warm
P2_KW = 30.0  # vacuum pump of the acid evaporator
P3_KW = 60.0  # wash, column and melt pumps, column vacuum
REFLUX_CB = 1.0  # C-101
REFLUX_FACTOR = 1.3  # C-201 and C-202, on the minimum
REFLUX_DN = 0.5  # C-203
CRYSTALS = 2.0  # kg crystals grown per kg product (partial melting and reflux in the purifier)


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    return {s["id"]: s["state"]["design"] for s in fs["streams"]}, mw


def kmol(state, mw):
    """kmol/h per component."""
    comp, flow = state["composition"], state["flow"]["value"]
    x = {k: v for k, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v / mw[k] for k, v in x.items()}
    mean = sum(v * mw[k] for k, v in x.items())
    return {k: flow * v / mean for k, v in x.items()}


def acid_heat(n_acid, n_water, t):
    """Enthalpy of sulfuric acid and water from 298.15 K, kJ/h."""
    x, total = n_acid / (n_acid + n_water), n_acid + n_water

    def cp(table):
        (x1, c1), (x2, c2) = table
        return R * (c1 + (c2 - c1) * (x - x1) / (x2 - x1))

    lo, hi = cp(CP_ACID[298.15]), cp(CP_ACID[350.0])
    slope = (hi - lo) / (350.0 - T0)
    warm = min(t, 350.0) - T0
    return total * (lo * warm + 0.5 * slope * warm**2 + hi * (t - T0 - warm))


def heat(n, t):
    """Enthalpy of a liquid stream from 298.15 K, kW."""
    n = dict(n)
    q = 0.0
    if n.get("H2SO4", 0.0) > 0.2 * n.get("H2O", 0.0):  # the acid phase, strong acid
        q += acid_heat(n.pop("H2SO4"), n.pop("H2O"), t)
    n.setdefault("H2O", 0.0)
    n["H2O"] += n.pop("H2SO4", 0.0) * 98.07 / 18.015 * 0.4  # traces of acid, at about 1.7 kJ/(kg K)
    return (q + sum(v * CP_MOL[k] for k, v in n.items()) * (t - T0)) / 3600.0


def temperature(flows, q, lo=250.0, hi=600.0):
    """Temperature at which *flows* (list of kmol/h) hold q kW."""
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if sum(heat(n, mid) for n in flows) < q else (lo, mid)
    return 0.5 * (lo + hi)


def psat(c, t):
    p1, p2 = PSAT[c]
    return math.exp(math.log(p1) + math.log(p2 / p1) * (1 / 400.0 - 1 / t) / (1 / 400.0 - 1 / 460.0))


def bubble(n, kpa):
    """Boiling point of a chloronitrobenzene mixture, K (ideal; the dinitro compound does not boil,
    the traces of chlorobenzene are left out)."""
    total = sum(v for k, v in n.items() if k != "CB")
    lo, hi = 350.0, 520.0
    for _ in range(80):
        t = 0.5 * (lo + hi)
        lo, hi = (t, hi) if sum(n.get(c, 0.0) * psat(c, t) for c in ISOMERS) / total < 1000 * kpa else (lo, t)
    return 0.5 * (lo + hi)


def column(feed, dist, t_feed, t_boil, alpha, keys):
    """(minimum reflux ratio, minimum stages) by Underwood and Fenske; a cold feed has q > 1."""
    f = {c: feed.get(c, 0.0) for c in ISOMERS}
    total = sum(feed.values())
    cp = sum(v * CP_MOL[k] for k, v in feed.items()) / total
    q = 1.0 + cp * (t_boil - t_feed) / HV_CN
    light, heavy = keys
    lo, hi = alpha[heavy] + 1e-9, alpha[light] - 1e-9
    for _ in range(200):
        th = 0.5 * (lo + hi)
        lo, hi = (lo, th) if sum(alpha[c] * f[c] / (alpha[c] - th) for c in f) / total > 1 - q else (th, hi)
    d = {c: dist.get(c, 0.0) for c in ISOMERS}
    v_min = sum(alpha[c] * d[c] / (alpha[c] - th) for c in d)
    bottom = {c: feed.get(c, 0.0) - dist.get(c, 0.0) for c in ISOMERS}
    n_min = math.log(d[light] / d[heavy] * bottom[heavy] / bottom[light]) / math.log(alpha[light] / alpha[heavy])
    return v_min / sum(d.values()) - 1.0, n_min


def nitration_heat(mw, mixture=None):
    """kJ per kmol of nitric acid converted, from US 6,586,645 B2 Example 1."""
    e = mixture or EX1
    nitric = e["nitric"] * e["w_nitric"] / mw["HNO3"]
    water = (e["nitric"] * (1 - e["w_nitric"]) + e["acid"] * (1 - e["w_acid"])) / mw["H2O"]
    n = {"H2SO4": e["acid"] * e["w_acid"] / mw["H2SO4"], "H2O": water, "HNO3": nitric, "CB": e["org"] / mw["CB"]}
    return (heat(n, e["t"][1]) - heat(n, e["t"][0])) * 3600.0 / (nitric * CONVERSION)


def calculate(alpha_po=None):
    st, mw = load()
    n = {k: kmol(v, mw) for k, v in st.items() if "flow" in v}
    t = {k: v["temperature"]["value"] for k, v in st.items() if "temperature" in v}
    kg = {k: st[k]["flow"]["value"] for k in n}
    p = {k: v["pressure"]["value"] for k, v in st.items() if "pressure" in v}
    duty, info, new = {}, {}, {}

    def h(s):
        return heat(n[s], t[s])

    def put(streams, q):
        value = temperature([n[s] for s in streams], q)
        for s in streams:
            t[s] = new[s] = value

    # --- columns' ends first: their products return to the front of the plant (D-007, D-008)
    for s, kpa in (("S30", 15.0), ("S42", 15.0), ("S41", 12.0)):
        t[s] = new[s] = bubble(n[s], kpa)
    for s in ("S39", "S40", "S45"):
        t[s] = new[s] = bubble(n[s], p[s])
    for s in ("S43", "S44"):
        t[s] = new[s] = t["S42"]

    # --- nitration loop (D-004, D-005)
    put(["S6"], h("S1") + h("S31"))
    dilution = n["S2"]["H2O"] * HDES / 3600.0
    put(["S4"], h("S2") + h("S3") + h("S16") + dilution)
    duty["Q1"] = h("S4") - h("S5")
    dh = nitration_heat(mw)
    converted = n["S5"]["HNO3"] - n["S7"]["HNO3"]
    q_rx = converted * dh / 3600.0
    put(["S7"], h("S5") + h("S6") + q_rx)
    duty["Q2"] = h("S8") - h("S7")
    vapour = n["S12"]
    q_vap = (vapour["H2O"] * (HV_W + HDES) + vapour["HNO3"] * HV_HNO3) / 3600.0
    duty["Q3"] = h("S13") + heat(vapour, t["S12"]) + q_vap - h("S11")
    t["S14"] = new["S14"] = t["S13"]
    put(["S15"], h("S14") - duty["Q2"])
    duty["Q4"] = h("S15") - h("S16")
    duty["Q5"] = q_vap - vapour["H2O"] * HDES / 3600.0 + heat(vapour, t["S12"]) - h("S17")
    power = kg["S13"] / RHO_ACID / 3600.0 * (p["S14"] - p["S13"]) / ETA_PUMP

    # --- washes (D-006)
    duty["Q6"] = h("S10") - h("S18")
    duty["Q7"] = h("S22") - h("S21")
    put(["S19", "S20"], h("S18") + h("S17"))
    # W-102, W-103 and M-103 exchange streams: solve the neutral wash water's temperature by iteration
    for _ in range(60):
        put(["S25"], h("S23") + h("S24"))
        put(["S26", "S27"], h("S19") + h("S25"))
        put(["S28", "S24"], h("S26") + h("S22"))

    # --- chlorobenzene column (D-007)
    top = n["S29"]
    latent = (top["CB"] * HV_CB_TOP + top["H2O"] * HV_W_TOP) / 3600.0
    duty["Q9"] = (1 + REFLUX_CB) * latent
    duty["Q8"] = duty["Q9"] + h("S29") + h("S30") - h("S28")
    put(["S33"], h("S20") + h("S32"))

    # --- isomer separation (D-008)
    put(["S34"], h("S30") + h("S41"))
    duty["Q10"] = h("S34") - h("S35")

    def crystalliser(feed, product, liquor, comp, melt, chill):
        grown = CRYSTALS * n[product][comp]
        duty[melt] = grown * HFUS[comp] / 3600.0 + heat(n[product], t[product]) - heat(n[product], t[liquor])
        duty[chill] = duty[melt] + h(feed) - h(product) - h(liquor)

    crystalliser("S35", "S36", "S37", "PCN", "Q12", "Q11")
    put(["S38"], h("S37") + h("S50"))
    mid = 0.5 * (t["S39"] + t["S42"])
    alpha = {c: psat(c, mid) / psat("OCN", mid) for c in ISOMERS}
    if alpha_po:
        alpha = {"OCN": 1.0, "PCN": alpha_po, "MCN": alpha_po * alpha["MCN"] / alpha["PCN"]}
    r1, n1 = column(n["S38"], n["S39"], t["S38"], t["S42"], alpha, ("PCN", "OCN"))
    r2, n2 = column(n["S39"], n["S40"], t["S39"], t["S41"], alpha, ("MCN", "PCN"))

    def boil(q_cond, q_reb, top_s, bottom_s, feed_s, reflux):
        """Condenser at the top's boiling point (liquid distillate), reboiler by balance."""
        duty[q_cond] = (1 + reflux) * sum(n[top_s].values()) * HV_CN / 3600.0
        duty[q_reb] = duty[q_cond] + h(top_s) + h(bottom_s) - h(feed_s)

    boil("Q14", "Q13", "S39", "S42", "S38", REFLUX_FACTOR * r1)
    boil("Q16", "Q15", "S40", "S41", "S39", REFLUX_FACTOR * r2)
    boil("Q18", "Q17", "S45", "S46", "S43", REFLUX_DN)
    put(["S47"], h("S44") + h("S45"))
    duty["Q19"] = h("S47") - h("S48")
    crystalliser("S48", "S49", "S50", "OCN", "Q21", "Q20")

    out = {s: {"temperature": round(v, 2)} for s, v in new.items()}
    out.update({q: {"duty": round(v, 2)} for q, v in duty.items()})
    out["P1"], out["P2"], out["P3"] = {"duty": round(power, 2)}, {"duty": P2_KW}, {"duty": P3_KW}

    # --- printed checks
    main = kg["S36"] + kg["S49"]
    ex3 = {"acid": 646.2, "w_acid": 0.81, "nitric": 53.8, "w_nitric": 0.65, "org": 68.7, "t": (313.15, 367.15)}
    info["nitration heat, kJ/mol (US 6,586,645 B2 Ex. 1; used)"] = dh / 1000
    info["  the same from US 6,794,549 B2 Ex. 3"] = nitration_heat(mw, ex3) / 1000
    share = {"PCN": 0.6146, "OCN": 0.3758, "MCN": 0.0096}
    formed = {"PCN": -48.7 + 14.1, "OCN": -32.9 + 17.9, "MCN": -58.99 + 19.4}
    info["  the same from pure-liquid formation enthalpies"] = -(sum(share[c] * formed[c] for c in share) - 285.825 - 11.1 + 174.1)
    info["nitration heat, kW"] = q_rx
    info["mixed acid, wt% H2SO4"] = 100 * n["S5"]["H2SO4"] * mw["H2SO4"] / kg["S5"]
    info["mixed acid, wt% HNO3"] = 100 * n["S5"]["HNO3"] * mw["HNO3"] / kg["S5"]
    for s, name in (("S11", "spent"), ("S13", "concentrated")):
        info[f"{name} acid, wt% H2SO4"] = 100 * n[s]["H2SO4"] * mw["H2SO4"] / kg[s]
    crude = n["S10"]
    organic = sum(v * mw[k] for k, v in crude.items() if k in CP_MOL and k not in ("HNO3", "H2O"))
    for c in ("CB", "OCN", "MCN", "PCN", "DNCB"):
        info[f"crude organic phase, wt% {c}"] = 100 * crude[c] * mw[c] / organic
    for feed, liquor, comp, other, limit in (("S35", "S37", "PCN", "OCN", EUTECTIC_P / (1 - EUTECTIC_P)),
                                             ("S48", "S50", "OCN", "PCN", (1 - EUTECTIC_P) / EUTECTIC_P)):
        x = n[liquor][comp] / sum(n[liquor].values())
        info[f"{comp}: share of para in para + ortho of the mother liquor"] = n[liquor]["PCN"] / (n[liquor]["PCN"] + n[liquor]["OCN"])
        info[f"{comp}: recovery per pass, %"] = 100 * (1 - n[liquor][comp] / n[feed][comp])
        info[f"{comp}: most the eutectic allows, %"] = 100 * (1 - limit * n[liquor][other] / n[feed][comp])
        info[f"{comp}: ideal saturation temperature of the mother liquor, K"] = 1 / (1 / TMELT[comp] - R * math.log(x) / HFUS[comp])
    crude_x = {"crude (S10)": ("S10", "PCN"), "para crystalliser feed (S35)": ("S35", "PCN"), "ortho crystalliser feed (S48)": ("S48", "OCN")}
    for name, (s, c) in crude_x.items():
        x = n[s][c] / sum(n[s].get(k, 0.0) for k in ("CB", "PCN", "OCN", "MCN", "DNCB"))
        info[f"ideal saturation temperature of the {name}, K"] = 1 / (1 / TMELT[c] - R * math.log(x) / HFUS[c])
    ideal = [1 / (1 / TMELT[c] - R * math.log(x) / HFUS[c]) for c, x in (("PCN", EUTECTIC_P), ("OCN", 1 - EUTECTIC_P))]
    info["ideal liquidus of para and of ortho at the patent's eutectic (287.15 K), K"] = ideal
    info["volatility para/ortho, meta/ortho"] = [alpha["PCN"], alpha["MCN"]]
    info["C-201 minimum reflux, reflux, minimum stages"] = [r1, REFLUX_FACTOR * r1, n1]
    info["C-202 minimum reflux, reflux, minimum stages"] = [r2, REFLUX_FACTOR * r2, n2]
    info["column ends S39, S42, S41, K"] = [t["S39"], t["S42"], t["S41"]]
    mps = sum(duty[q] for q in ("Q3", "Q8", "Q13", "Q15", "Q17"))
    lps = sum(duty[q] for q in ("Q7", "Q12", "Q21"))
    cw = sum(duty[q] for q in ("Q1", "Q4", "Q5", "Q6", "Q9", "Q10", "Q14", "Q16", "Q18", "Q19"))
    chw = duty["Q11"] + duty["Q20"]
    el = power + P2_KW + P3_KW
    for name, v in (("MP steam", mps), ("LP steam", lps), ("cooling water", cw), ("chilled water", chw), ("electricity", el)):
        info[f"{name}, kW and kWh per kg of both products"] = [v, v / main]
    info["_mps"] = mps
    # the plant's energy balance: feeds, reaction, dilution at the tee and steam in; products,
    # desorption of the evaporated water, cooling water and chilled water out (pump work left out)
    info["plant energy balance residual, kW"] = (
        sum(h(s) for s in ("S1", "S2", "S3", "S21", "S23")) + q_rx + dilution + mps + lps - cw - chw
        - sum(h(s) for s in ("S36", "S49", "S40", "S46", "S27", "S33")) - vapour["H2O"] * HDES / 3600.0)
    return out, info


def check_thermo():
    from thermo import Chemical  # noqa: PLC0415

    for cas, c in (("100-00-5", "PCN"), ("88-73-3", "OCN"), ("121-73-3", "MCN")):
        x = Chemical(cas)
        print(c, "psat", [round(x.VaporPressure(v), 1) for v in (400.0, 460.0)], PSAT[c],
              "cp", round(x.HeatCapacityLiquid(400.0), 1), "hvap 410 K", round(x.EnthalpyVaporization(410.0)))
    w, cb = Chemical("water"), Chemical("chlorobenzene")
    lo, hi = 290.0, 370.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if w.VaporPressure(mid) + cb.VaporPressure(mid) < 12000 else (lo, mid)
    print("C-101 top (chlorobenzene and water as two liquids at 12 kPa)", round(lo, 2), "K",
          "hvap", round(w.EnthalpyVaporization(lo)), round(cb.EnthalpyVaporization(lo)))
    print("water hvap 421 K", round(w.EnthalpyVaporization(421.0)), "saturation at 318 K, kPa",
          round(w.VaporPressure(318.0) / 1000, 2), "chlorobenzene cp 343 K", round(cb.HeatCapacityLiquid(343.15), 1))
    a = math.exp(-(5.00 - 0.11) + 18900.0 / R * (1 / 350.0 - 1 / 421.0))
    print("water over 82 wt% acid at 421 K, kPa", round(a * w.VaporPressure(421.0) / 1000, 2))


def main():
    out, info = calculate()
    steam = info.pop("_mps")
    low = calculate(alpha_po=1.10)[1]
    for s, v in out.items():
        print(s, v)
    for k, v in info.items():
        print(f"{k}: " + (", ".join(f"{i:.4g}" for i in v) if isinstance(v, list) else f"{v:.4g}"))
    print(f"MP steam with a para/ortho volatility of 1.10: {low['_mps']:.0f} kW ({low['_mps'] / steam:.2f} times)")
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if "--check-thermo" in sys.argv:
        check_thermo()
    else:
        main()
