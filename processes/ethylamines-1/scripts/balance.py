"""What core cannot calculate in the ethylamines plant (DESIGN.md D-004, D-008).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh ammonia and the fresh hydrogen (design specifications for the reactor feed 4/1/1 of
US 4,314,084 A), the conversion step R101 with its selectivities, the component separators,
the purge splitter and the three recycles (tears S3, S4, S8), and writes R101's heat Q1 on the
ideal-gas basis. This script reads the streams propagate wrote and gives what core has no
model for:

- the temperatures of the streams core does not derive: the liquid feed after the pumps (S5),
  the mixed reactor feed (S9), the recycle gas after K-101 (S8) and the effluent after E-102's
  hot side (S12);
- every other duty and power (kW): Q2 to Q14 and P1 to P3, on one enthalpy basis, the ideal gas
  at 298.15 K (the flowsheet's enthalpy reference): a gas by the Poling heat capacities of
  process/materials.yaml; a liquid as the gas at 298.15 K less thermo's heat of vaporization
  there, plus the constant liquid heat capacity of process/materials.yaml. Hydrogen and methane
  are always gas (their solution heat is neglected). Column condensers are the reflux plus
  distillate condensed at the top temperature (thermo's heat of vaporization there); the
  reboilers close each column's balance. No mixing heat: no property package of core covers
  ammonia, hydrogen, the ethylamines, ethanol and water (DESIGN.md L-2) and core has no column
  model (L-1).

It also prints checks that are not flowsheet values:
- the arithmetic from US 4,314,084 A's Table I row to R101's selectivities (D-004);
- the bubble and dew points (Raoult's law, thermo's vapour pressures) of the streams whose
  temperatures the flowsheet gives as such, against the values typed there;
- a Raoult flash of V-101 against its ASSUMED split (D-005);
- R101's heat on the same basis as core's Q1, and the plant's energy closure.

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
GASES = ("H2", "CH4")  # supercritical: always counted as gas
THERMO_NAME = {"ETOH": "ethanol", "NH3": "ammonia", "MEA": "ethylamine", "DEA": "diethylamine",
               "TEA": "triethylamine", "H2O": "water"}

# design choices (DESIGN.md D-005 to D-008), ASSUMED
REFLUX = {"C101": 0.5, "C102": 2.5, "C103": 1.5, "C105": 2.0}  # C-102, C-103: US 4,152,219 A
TOP_P = {"C101": 1700.0, "C102": 200.0, "C103": 300.0, "C105": 110.0}  # kPa(a)
C104_BOILUP = 1.5  # kmol of TEA-water azeotrope boiled up per kmol of TEA product, ASSUMED
ETA_PUMP = 0.65
ETA_COMPRESSOR = 0.75  # K-101, isentropic
ETA_DRIVE = 0.95
RHO_FEED = 680.0  # kg/m3, the liquid ammonia/ethanol feed near 310 K, ASSUMED
P_DRUM = 1650.0  # kPa(a), the feed drum V-102 (above the feed's bubble point)
OTHER_PUMPS_KW = 30.0  # fresh-feed, reflux, bottoms and product pumps, ASSUMED

# US 4,314,084 A, Example 1, Table I, row N/R/H 4/1/1, GHSV 1000 h-1 (SRC-1)
TABLE_I = {"conversion": 95.98, "MEA": 52.43, "DEA": 40.47, "TEA": 6.86, "ACN": 0.03,
           "MNBA": 0.21, "HC": 2.67}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    return flowsheet, comps, streams, energy


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        total = flow / mw
        return {c: total * x[c] for c in x if x[c] > 1e-12}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 1e-12}


def value(stream, key):
    return stream["state"]["design"][key]["value"]


@lru_cache(maxsize=None)
def chem(c):
    from thermo import Chemical
    return Chemical(THERMO_NAME[c])


@lru_cache(maxsize=None)
def psat(c, t):
    return chem(c).VaporPressure(t) / 1000.0  # kPa


@lru_cache(maxsize=None)
def hvap(c, t):
    return chem(c).EnthalpyVaporization(t)  # J/mol = kJ/kmol


def h_ig(c, t, comps):
    """kJ/kmol of the ideal gas from 298.15 K (Poling polynomial of process/materials.yaml)."""
    a = comps[c]["ideal_gas"]["cp_R"]
    return R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(5))


def h_gas(flows, t, comps):
    return sum(n * h_ig(c, t, comps) for c, n in flows.items()) / 3600.0


def h_liq(flows, t, comps):
    """kW of a liquid at t on the ideal-gas reference; hydrogen and methane as gas."""
    total = 0.0
    for c, n in flows.items():
        if c in GASES:
            total += n * h_ig(c, t, comps)
        else:
            total += n * (-hvap(c, T0) + comps[c]["liquid_heat_capacity"] * (t - T0))
    return total / 3600.0


def latent(flows, t):
    return sum(n * hvap(c, t) for c, n in flows.items() if c not in GASES) / 3600.0


def condensables(flows):
    tot = sum(n for c, n in flows.items() if c not in GASES)
    return {c: n / tot for c, n in flows.items() if c not in GASES}


def bubble_t(flows, p, lo=200.0, hi=520.0):
    x = condensables(flows)
    for _ in range(100):
        mid = (lo + hi) / 2
        if sum(x[c] * psat(c, mid) for c in x) > p:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def dew_t(flows, p, lo=250.0, hi=520.0):
    y = condensables(flows)
    tot = sum(flows.values())
    frac = sum(n for c, n in flows.items() if c not in GASES) / tot  # partial pressure share
    for _ in range(100):
        mid = (lo + hi) / 2
        if sum(y[c] * frac * p / psat(c, mid) for c in y) > 1.0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def solve_t(target_kw, fn, lo=250.0, hi=700.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(mid) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def selectivities():
    amines = {c: TABLE_I[c] for c in ("MEA", "DEA", "TEA")}
    tot = sum(amines.values())
    frac = {c: v / tot for c, v in amines.items()}
    etoh_per_amine = frac["MEA"] + 2 * frac["DEA"] + 3 * frac["TEA"]
    hc = TABLE_I["HC"] / 100.0
    sel = {c: (1 - hc) * f / etoh_per_amine for c, f in frac.items()}
    sel["CH4"] = 2 * hc
    return sel


def raoult_flash(flows, t, p):
    """V-101: hydrogen and methane all gas; the condensables by Raoult's law (Rachford-Rice)."""
    z_tot = sum(flows.values())
    z = {c: n / z_tot for c, n in flows.items()}
    k = {c: (1e6 if c in GASES else psat(c, t) / p) for c in z}
    lo, hi = 1e-9, 1 - 1e-9
    for _ in range(200):
        v = (lo + hi) / 2
        f = sum(z[c] * (k[c] - 1) / (1 + v * (k[c] - 1)) for c in z)
        if f > 0:
            lo = v
        else:
            hi = v
    v = (lo + hi) / 2
    return {c: v * k[c] / (1 + v * (k[c] - 1)) for c in z}  # fraction of each to the gas


def main() -> None:
    fs, comps, streams, energy = load()
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    t = {sid: value(s, "temperature") for sid, s in streams.items()}
    p = {sid: value(s, "pressure") for sid, s in streams.items()}
    mass = {sid: value(s, "flow") for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # ---- the selectivities (D-004)
    sel = selectivities()
    closure = sel["MEA"] + 2 * sel["DEA"] + 3 * sel["TEA"] + sel["CH4"] / 2
    print("R101 selectivities from US 4,314,084 A, Table I, N/R/H 4/1/1, GHSV 1000 "
          "(kmol per kmol ethanol converted): "
          + ", ".join(f"{c} {v:.7f}" for c, v in sel.items()) + f"; ethanol closes to {closure:.6f}")
    wt = {c: sel[c] * comps[c]["molar_mass"] for c in ("MEA", "DEA", "TEA")}
    print("  per-pass amine split, wt%: " + ", ".join(
        f"{c} {100 * v / sum(wt.values()):.1f}" for c, v in wt.items()))

    # ---- typed temperatures against bubble and dew points (D-005 to D-007)
    checks = [
        ("S3", "bubble", n["S3"], TOP_P["C101"]),
        ("S18", "bubble", n["S18"], p["S18"]),
        ("S19", "bubble", n["S19"], TOP_P["C102"]),
        ("S20", "bubble", n["S20"], TOP_P["C103"]),
        ("S22", "bubble", n["S22"], p["S22"]),
        ("S4", "bubble", n["S4"], TOP_P["C105"]),
    ]
    print("\nTemperatures typed in the flowsheet against Raoult's law (thermo vapour pressures):")
    for sid, kind, flows, pp in checks:
        calc = bubble_t(flows, pp)
        flag = "" if abs(calc - t[sid]) <= 3.0 else "  <-- differs by more than 3 K"
        print(f"  {sid} {kind} point at {pp:.0f} kPa(a): {calc:.1f} K, typed {t[sid]:.1f} K{flag}")
    t_dew6 = dew_t(n["S6"], p["S6"])
    print(f"  S6 dew point at {p['S6']:.0f} kPa(a): {t_dew6:.1f} K, typed {t['S6']:.1f} K "
          f"(superheat {t['S6'] - t_dew6:.1f} K)")
    t_dew11 = dew_t(n["S11"], p["S11"])
    t_bub_c105 = bubble_t(n["S25"], TOP_P["C105"] + 10.0)
    t_bub_c103 = bubble_t(n["S21"], TOP_P["C103"] + 10.0)
    print(f"  S11/S12 effluent dew point at {p['S12']:.0f} kPa(a): {dew_t(n['S12'], p['S12']):.1f} K"
          f" (S11 at {p['S11']:.0f}: {t_dew11:.1f} K)")
    print(f"  C-103 bottoms (DEA) bubble point at {TOP_P['C103'] + 10:.0f} kPa(a): {t_bub_c103:.1f} K;"
          f" C-105 bottoms (water) at {TOP_P['C105'] + 10:.0f} kPa(a): {t_bub_c105:.1f} K")

    # ---- V-101 flash check (D-005)
    split = raoult_flash(n["S13"], t["S13"], p["S13"])
    model = {c: n["S14"].get(c, 0.0) / n["S13"][c] for c in n["S13"]}
    print("\nV-101 fraction of each component to the gas: Raoult flash vs the ASSUMED split")
    for c in n["S13"]:
        print(f"  {c}: flash {split[c]:.3f}, flowsheet {model[c]:.3f}")

    # ---- feed pumps and the liquid junction M101 (D-008)
    v_feed = mass["S5"] / RHO_FEED / 3600.0  # m3/s
    p1_shaft = v_feed * (p["S5"] - P_DRUM) / ETA_PUMP
    out["P1"] = {"duty": round(p1_shaft / ETA_DRIVE, 1)}
    h_in = sum(h_liq(n[s], t[s], comps) for s in ("S1", "S2", "S3", "S4")) + p1_shaft
    t["S5"] = round(solve_t(h_in, lambda x: h_liq(n["S5"], x, comps)), 2)
    out["S5"] = {"temperature": t["S5"]}

    # ---- E-101: vaporise and superheat the feed; R-101's heat Q1 first, MP steam for the rest
    q1 = energy["Q1"]["state"]["design"]["duty"]["value"]
    q_e101 = h_gas(n["S6"], t["S6"], comps) - h_liq(n["S5"], t["S5"], comps)
    out["Q2"] = {"duty": round(q_e101 - q1, 1)}

    # ---- K-101 (D-005): ideal gas, mean heat capacity at suction, isentropic efficiency
    gas = n["S16"]
    ntot = sum(gas.values())
    cp = sum(v * (h_ig(c, t["S16"] + 0.5, comps) - h_ig(c, t["S16"] - 0.5, comps))
             for c, v in gas.items()) / ntot
    gamma = cp / (cp - R)
    t2s = t["S16"] * (p["S8"] / p["S16"]) ** ((gamma - 1) / gamma)
    w_shaft = (h_gas(gas, t2s, comps) - h_gas(gas, t["S16"], comps)) / ETA_COMPRESSOR
    t["S8"] = round(solve_t(h_gas(gas, t["S16"], comps) + w_shaft,
                            lambda x: h_gas(gas, x, comps)), 1)
    out["S8"] = {"temperature": t["S8"]}
    out["P2"] = {"duty": round(w_shaft / ETA_DRIVE, 1)}

    # ---- M102: vapour feed, recycle gas and fresh hydrogen mixed adiabatically
    h_in = sum(h_gas(n[s], t[s], comps) for s in ("S6", "S7", "S8"))
    t["S9"] = round(solve_t(h_in, lambda x: h_gas(n["S9"], x, comps)), 2)
    out["S9"] = {"temperature": t["S9"]}

    # ---- E-102: the feed to R-101's inlet temperature; the effluent gives that heat
    q14 = h_gas(n["S10"], t["S10"], comps) - h_gas(n["S9"], t["S9"], comps)
    out["Q14"] = {"duty": round(q14, 1)}
    h12 = h_gas(n["S11"], t["S11"], comps) - q14
    t["S12"] = round(solve_t(h12, lambda x: h_gas(n["S12"], x, comps)), 2)
    out["S12"] = {"temperature": t["S12"]}
    if t["S12"] < dew_t(n["S12"], p["S12"]) + 5.0:
        print("warning: E-102's hot outlet is within 5 K of the effluent's dew point")

    # ---- R-101 cross-check of core's Q1 (not in the output: propagate writes it)
    q_r101 = h_gas(n["S10"], t["S10"], comps) - h_gas(n["S11"], t["S11"], comps)
    heats = {"R1": -9194.0, "R2": -31952.0, "R3": -27752.0, "R4": -156320.0}
    d = {c: n["S11"].get(c, 0.0) - n["S10"].get(c, 0.0) for c in comps}
    xi = {"R3": d["TEA"], "R4": d["CH4"] / 2}
    xi["R2"] = d["DEA"] + xi["R3"]
    xi["R1"] = d["MEA"] + xi["R2"]
    q_rx = -sum(xi[r] * heats[r] for r in heats) / 3600.0
    print(f"\nR101: extents " + ", ".join(f"{r} {v:.2f}" for r, v in xi.items())
          + f" kmol/h; reaction heat at 298 K {q_rx:.1f} kW, less the gas heated from {t['S10']} to "
          f"{t['S11']} K ({-q_r101:.1f} kW): {q_rx + q_r101:.1f} kW removed; core's Q1 {q1:.1f} kW")

    # ---- E-103: effluent condensed to 313 K; the V-101 gas leaves as gas, the rest liquid
    q3 = h_gas(n["S12"], t["S12"], comps) - h_gas(n["S14"], t["S13"], comps) \
        - h_liq(n["S17"], t["S13"], comps)
    out["Q3"] = {"duty": round(q3, 1)}

    # ---- A-101 (D-005): adiabatic; the gas cooled and the ammonia condensed warm the liquor S28
    h_in = h_gas(n["S15"], t["S15"], comps) + h_liq(n["S26"], t["S26"], comps) \
        - h_gas(n["S27"], t["S27"], comps)
    t["S28"] = round(solve_t(h_in, lambda x: h_liq(n["S28"], x, comps)), 1)
    out["S28"] = {"temperature": t["S28"]}

    # ---- C-101 (D-005): liquid ammonia overhead, total condenser at 1700 kPa(a)
    t_top = bubble_t(n["S3"], TOP_P["C101"])
    q5 = (1 + REFLUX["C101"]) * latent(n["S3"], t_top)
    q4 = q5 + h_liq(n["S3"], t["S3"], comps) + h_liq(n["S18"], t["S18"], comps) \
        - h_liq(n["S17"], t["S17"], comps) - h_liq(n["S28"], t["S28"], comps)
    out["Q4"] = {"duty": round(q4, 1)}
    out["Q5"] = {"duty": round(q5, 1)}

    # ---- C-102 (D-006): MEA and DEA overhead at 150 kPa(a), US 4,152,219 A's reflux 2.5
    t_top = bubble_t(n["S19"], TOP_P["C102"])
    q7 = (1 + REFLUX["C102"]) * latent(n["S19"], t_top)
    q6 = q7 + h_liq(n["S19"], t["S19"], comps) + h_liq(n["S22"], t["S22"], comps) \
        - h_liq(n["S18"], t["S18"], comps)
    out["Q6"] = {"duty": round(q6, 1)}
    out["Q7"] = {"duty": round(q7, 1)}

    # ---- C-103 (D-006): MEA overhead at 3 bar, reflux 1.5; DEA bottoms cooled to storage
    t_top = bubble_t(n["S20"], TOP_P["C103"])
    q9 = (1 + REFLUX["C103"]) * latent(n["S20"], t_top) \
        + h_liq(n["S21"], t_bub_c103, comps) - h_liq(n["S21"], t["S21"], comps)
    q8 = q9 + h_liq(n["S20"], t["S20"], comps) + h_liq(n["S21"], t["S21"], comps) \
        - h_liq(n["S19"], t["S19"], comps)
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # ---- C-104 (D-006): TEA column boil-up of the TEA-water azeotrope, ASSUMED 1.5 kmol per
    # kmol of TEA product (equimolar TEA and water); the condenser, decanter and the coolers of
    # the TEA product and the water-rich layer close the balance
    t_az = 349.0  # K, ASSUMED: the TEA-water heteroazeotrope boils near 75 C (US 4,152,219 A)
    v_az = C104_BOILUP * n["S23"]["TEA"]
    q10 = v_az * 0.5 * (hvap("TEA", t_az) + hvap("H2O", t_az)) / 3600.0
    q11 = q10 + h_liq(n["S22"], t["S22"], comps) - h_liq(n["S23"], t["S23"], comps) \
        - h_liq(n["S24"], t["S24"], comps)
    out["Q10"] = {"duty": round(q10, 1)}
    out["Q11"] = {"duty": round(q11, 1)}

    # ---- C-105 (D-007): aqueous ethanol overhead at 110 kPa(a), reflux 2; water cooled to 313 K
    t_top = bubble_t(n["S4"], TOP_P["C105"])
    q13 = (1 + REFLUX["C105"]) * latent(n["S4"], t_top) \
        + h_liq(n["S25"], t_bub_c105, comps) - h_liq(n["S25"], t["S25"], comps)
    q12 = q13 + h_liq(n["S4"], t["S4"], comps) + h_liq(n["S25"], t["S25"], comps) \
        - h_liq(n["S24"], t["S24"], comps)
    out["Q12"] = {"duty": round(q12, 1)}
    out["Q13"] = {"duty": round(q13, 1)}

    out["P3"] = {"duty": OTHER_PUMPS_KW}

    # ---- summary per kg of ethylamines and the plant's energy closure
    product = mass["S20"] + mass["S21"] + mass["S23"]
    mps = out["Q2"]["duty"] + out["Q4"]["duty"]
    lps = sum(out[q]["duty"] for q in ("Q6", "Q8", "Q10", "Q12"))
    cw = sum(out[q]["duty"] for q in ("Q3", "Q5", "Q7", "Q9", "Q11", "Q13"))
    power = sum(out[q]["duty"] for q in ("P1", "P2", "P3"))
    h_feeds = sum(h_liq(n[s], t[s], comps) for s in ("S1", "S2", "S26")) \
        + h_gas(n["S7"], t["S7"], comps)
    h_prods = sum(h_liq(n[s], t[s], comps) for s in ("S20", "S21", "S23", "S25")) \
        + h_gas(n["S27"], t["S27"], comps)
    closure = h_feeds + mps + lps + out["P1"]["duty"] + out["P2"]["duty"] + q_rx - cw - h_prods
    print("\n| item | value | unit |\n|---|---|---|")
    for k, v in out.items():
        q = "temperature" if "temperature" in v else "duty"
        print(f"| {k} | {v[q]} | {'K' if q == 'temperature' else 'kW'} |")
    print(f"\nproducts {product:.1f} kg/h: MP steam {mps:.0f} kW ({mps / product:.3f} kWh/kg), "
          f"LP steam {lps:.0f} kW ({lps / product:.3f} kWh/kg), cooling water {cw:.0f} kW "
          f"({cw / product:.3f} kWh/kg), power {power:.0f} kW ({power / product:.4f} kWh/kg)")
    print(f"energy closure of the plant (feeds + steam + shaft work + reaction heat - cooling water - products, "
          f"enthalpies on the ideal-gas basis at 298.15 K): {closure:.1f} kW "
          f"(should be ~0 but for the pumps' heat in P3, not counted in the streams)")
    if any(out[q]["duty"] < 0 for q in out if q.startswith(("Q", "P"))):
        raise SystemExit("a duty came out negative: check the temperatures and the splits")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
