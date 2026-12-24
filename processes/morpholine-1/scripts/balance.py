"""What core cannot calculate in the morpholine plant (DESIGN.md D-004 to D-009).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
fresh ammonia and hydrogen (two design specifications on the reactor feed), the conversions of
R-101, the component separators, the two purges and the two recycles (tears S2 and S6). This
script reads the streams propagate wrote and gives what core has no model for:

- the temperatures of the mixed, compressed and exchanged streams, of the reactor inlet (R-101 is
  adiabatic and its outlet is the source's 210 C) and of the columns' bottoms;
- every duty and power (kW), Q1 to Q10 and P1 to P3, on one enthalpy basis: the ideal gas at
  298.15 K with the formation enthalpies and heat capacities of process/materials.yaml; a liquid
  is the gas at 298.15 K less its heat of vaporization there (thermo) plus the constant liquid
  heat capacity of process/materials.yaml. Hydrogen and methane are always gas. No mixing heat
  (DESIGN.md L-2). Condensers are the reflux plus the distillate condensed at the top
  temperature; the reboilers close each column's balance.

It also prints checks that are not flowsheet values: the arithmetic behind the ASSUMED gas ratio
(US 4,739,051 A, Example 1, read as 4 m3 of gas per hour: the source gives no time unit), and the product split of its conversions against the reported one; a flash of V-101
against the ASSUMED split; the dew points of the gas streams; the atom economy; the plant's energy
closure; and the figures per kg of morpholine.

Run: cheme run scripts/balance.py (writes the balance-output JSON of the library's ADR 0027 when
BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
import sys
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import numpy as np  # noqa: E402
from columns import CAS, IDS, bubble, gamma, psat, set_parameters  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

T0 = 298.15
R = 8.314462618  # kJ/(kmol K)
GASES = ("H2", "CH4")
MOLAR_VOLUME = 22.414  # m3(S.T.P.) per kmol

# design choices, ASSUMED (DESIGN.md D-006 to D-009)
REFLUX = {"C101": 0.2, "C102": 4.0, "C103": 0.5}  # kmol per kmol of distillate
REFLUX_NH3 = 0.57  # mol/mol ammonia in C-101's reflux at 318 K (scripts/columns.py), rest water
P_TOP = {"C102": 101.325, "C103": 10.0}  # kPa(a)
P_C103_BOTTOM = 13.0  # kPa(a)
HVAP_MDEG = 85000.0  # kJ/kmol at 298 K, ASSUMED (no open data)
ETA_PUMP, ETA_COMPRESSOR, ETA_DRIVE = 0.65, 0.75, 0.95
RHO_GLYCOL = 1090.0  # kg/m3, ASSUMED
OTHER_POWER_KW = 15.0  # column pumps and the vacuum pump, ASSUMED


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return fs, {c["id"]: c for c in mat["components"]}


def kmol(stream, comps):
    """Component flows, kmol/h, as propagate wrote them."""
    st = stream["state"]["design"]
    flow, x = st["flow"]["value"], st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items() if v > 1e-12}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items() if v > 1e-12}


@lru_cache(maxsize=None)
def chem(c):
    from thermo import Chemical
    return Chemical({"NH3": "7664-41-7", **CAS}[c])


@lru_cache(maxsize=None)
def hvap(c, t):
    """kJ/kmol; the heavy intermediate's value is ASSUMED constant."""
    return HVAP_MDEG if c == "MDEG" else chem(c).EnthalpyVaporization(t)


def p_sat(c, t):
    """kPa; the heavy intermediate by Clausius-Clapeyron from its estimated boiling point."""
    if c == "MDEG":
        return 101.325 * math.exp(-70000.0 / R * (1 / t - 1 / 556.6))
    if c == "NH3":
        return chem(c).VaporPressure(t) / 1000.0
    return float(psat(t)[0][IDS.index(c)]) / 1000.0


def h_ig(c, t, comps):
    a = comps[c]["ideal_gas"]["cp_R"]
    return R * sum(v / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, v in enumerate(a))


def main() -> None:
    fs, comps = load()
    raw = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in raw.items()}
    t = {k: s["state"]["design"]["temperature"]["value"] for k, s in raw.items()}
    p = {k: s["state"]["design"]["pressure"]["value"] for k, s in raw.items()}
    mass = {k: s["state"]["design"]["flow"]["value"] for k, s in raw.items()}
    out: dict[str, dict] = {}
    set_parameters()

    def gas(f, tt):  # kW, ideal gas from 298.15 K
        return sum(v * h_ig(c, tt, comps) for c, v in f.items()) / 3600.0

    def liq(f, tt):  # kW, liquid on the same reference (hydrogen and methane as gas)
        return sum(v * (h_ig(c, tt, comps) if c in GASES else
                        -hvap(c, T0) + comps[c]["liquid_heat_capacity"] * (tt - T0))
                   for c, v in f.items()) / 3600.0

    def formation(f):
        return sum(v * comps[c]["ideal_gas"]["dHf_298"] for c, v in f.items()) / 3600.0

    def latent(f, tt):
        return sum(v * hvap(c, tt) for c, v in f.items() if c not in GASES) / 3600.0

    def solve(fn, target, lo=270.0, hi=560.0):
        return brentq(lambda x: fn(x) - target, lo, hi, xtol=1e-6)

    def put(sid, value):
        t[sid] = round(value, 2)
        out[sid] = {"temperature": t[sid]}

    def nrtl_bubble(f, p_kpa):
        """K; water, 2-methoxyethanol, morpholine by NRTL, the heavies ideal (columns.py)."""
        z = np.array([f.get("H2O", 0), f.get("MOE", 0), f.get("MOR", 0), f.get("ADG", 0),
                      f.get("DEG", 0) + f.get("MDEG", 0)])
        return float(bubble(z[None] / z.sum(), np.array([p_kpa * 1e3]), np.array([400.0]))[0])

    def dew(f, p_kpa):
        """K, Raoult's law; the non-condensables dilute the vapour."""
        tot = sum(f.values())
        cond = {c: v / tot for c, v in f.items() if c not in GASES + ("NH3",)}
        return brentq(lambda x: sum(v * p_kpa / p_sat(c, x) for c, v in cond.items()) - 1.0,
                      285.0, 515.0)

    # ---- the reactor feed (ASSUMED) and the source's product split (D-004, D-005)
    deg = 0.2 * 1118.0 / 106.121 / 1000.0  # kmol/h in 0.2 l/h of glycol (1118 kg/m3)
    each = 4.0 / 2 / MOLAR_VOLUME  # the source's 4 m3 of 50/50 gas, ASSUMED per hour
    print(f"ASSUMED feed ratio, US 4,739,051 A, Example 1 read as 4 m3 of gas per hour: "
          f"{each / deg:.2f} mol of ammonia and of hydrogen per mol of glycol; reactor feed here {n['S10']['NH3'] / n['S10']['DEG']:.2f} and "
          f"{n['S10']['H2'] / n['S10']['DEG']:.2f}")
    rx = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))["reactions"]
    make = {c: 0.0 for c in ("MOR", "MOE", "ADG", "MDEG")}  # kg per kmol of fresh glycol
    for q in rx:
        nu, key = q["stoichiometry"], q["conversion"]["key"]
        if key == "DEG":
            for c in make:
                make[c] += q["conversion"]["value"] * nu.get(c, 0.0) / -nu["DEG"] \
                    * comps[c]["molar_mass"]
    tot = sum(make.values())
    print("  organics made from the fresh glycol in one pass, wt% (glycol left out): "
          + ", ".join(f"{c} {100 * v / tot:.1f}" for c, v in make.items())
          + " (reported: morpholine 93, methylglycol 3, intermediates 4)")

    # ---- V-101: flash at 313 K against the ASSUMED split (D-006)
    split = v101_flash(n["S13"], t["S13"], p["S14"], comps)
    print("\nV-101, fraction to the gas: calculated / flowsheet")
    for c, v in split.items():
        print(f"  {c}: {v:.4f} / {n['S14'].get(c, 0.0) / n['S13'][c]:.4f}")

    # ---- bottoms temperatures (bubble points)
    put("S23", nrtl_bubble(n["S23"], p["S23"]))
    put("S25", nrtl_bubble(n["S25"], p["S25"]))
    f27 = n["S27"]
    tot27 = sum(f27.values())
    t27 = brentq(lambda x: sum(v / tot27 * p_sat(c, x) for c, v in f27.items()) - P_C103_BOTTOM,
                 330.0, 515.0)
    for sid in ("S2", "S27", "S28"):
        put(sid, t27)

    # ---- P-101 and the glycol drum M101
    p1 = mass["S3"] / RHO_GLYCOL / 3600.0 * (p["S3"] - p["S1"]) / ETA_PUMP
    put("S3", solve(lambda x: liq(n["S3"], x), liq(n["S1"], t["S1"]) + liq(n["S2"], t["S2"]) + p1))
    out["P1"] = {"duty": round(p1 / ETA_DRIVE, 2)}

    # ---- M104, K-101 (ideal gas, isentropic efficiency) and M102
    put("S18", solve(lambda x: gas(n["S18"], x), gas(n["S16"], t["S16"]) + gas(n["S17"], t["S17"])))
    f18 = n["S18"]

    def entropy(x):  # kJ/(kmol K) times kmol/h, relative to 298.15 K
        total = 0.0
        for c, v in f18.items():
            a = comps[c]["ideal_gas"]["cp_R"]
            total += v * R * (a[0] * math.log(x / T0)
                              + sum(k / i * (x**i - T0**i) for i, k in enumerate(a) if i))
        return total

    ds = sum(f18.values()) * R * math.log(p["S6"] / p["S18"])
    t2s = brentq(lambda x: entropy(x) - entropy(t["S18"]) - ds, t["S18"], 450.0)
    work = (gas(f18, t2s) - gas(f18, t["S18"])) / ETA_COMPRESSOR
    put("S6", solve(lambda x: gas(n["S6"], x), gas(f18, t["S18"]) + work))
    out["P2"] = {"duty": round(work / ETA_DRIVE, 1)}
    put("S7", solve(lambda x: gas(n["S7"], x),
                    liq(n["S4"], t["S4"]) + gas(n["S5"], t["S5"]) + gas(n["S6"], t["S6"])))

    # ---- E-102, the glycol spray, the adiabatic reactor and E-101
    q9 = gas(n["S8"], t["S8"]) - gas(n["S7"], t["S7"])
    out["Q9"] = {"duty": round(q9, 1)}
    release = formation(n["S10"]) - formation(n["S11"])
    put("S10", solve(lambda x: gas(n["S10"], x), gas(n["S11"], t["S11"]) - release))
    put("S9", solve(lambda x: gas(n["S9"], x), gas(n["S10"], t["S10"]) - liq(n["S3"], t["S3"])))
    q1 = gas(n["S9"], t["S9"]) - gas(n["S8"], t["S8"])
    out["Q1"] = {"duty": round(q1, 1)}

    def two_phase(x):  # kW of the effluent at x K, its heavy ends partly condensed
        lq = condensed(n["S12"], x, p["S12"])
        vapour = {c: v - lq.get(c, 0.0) for c, v in n["S12"].items()}
        return gas(vapour, x) + liq(lq, x)

    put("S12", solve(two_phase, gas(n["S11"], t["S11"]) - q9, 325.0, 470.0))
    h12 = two_phase(t["S12"])
    print(f"\nR-101 releases {release:.1f} kW at 298 K: adiabatic rise {t['S11'] - t['S10']:.1f} K")
    for sid in ("S10", "S11"):
        d = dew(n[sid], p[sid])
        print(f"  {sid}: {t[sid]:.1f} K, dew point {d:.1f} K")
        if t[sid] < d + 5.0:
            print("warning: within 5 K of the dew point")
    lq = condensed(n["S12"], t["S12"], p["S12"])
    print(f"  S12: {t['S12']:.1f} K, dew point {dew(n['S12'], p['S12']):.1f} K, condensed, kmol/h: "
          + ", ".join(f"{c} {v:.3f}" for c, v in lq.items()))

    # ---- E-103, A-101
    q2 = h12 - gas(n["S14"], t["S14"]) - liq(n["S19"], t["S13"])
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q10"] = {"duty": round(gas(n["S15"], t["S15"]) + liq(n["S20"], t["S20"])
                                - gas(n["S21"], t["S21"]) - liq(n["S22"], t["S22"]), 1)}

    # ---- C-101: partial condenser, the reflux condensed at 318 K
    r = REFLUX["C101"] * sum(n["S17"].values())
    q4 = latent({"NH3": r * REFLUX_NH3, "H2O": r * (1 - REFLUX_NH3)}, t["S17"])
    q3 = q4 + gas(n["S17"], t["S17"]) + liq(n["S23"], t["S23"]) \
        - liq(n["S19"], t["S19"]) - liq(n["S22"], t["S22"])
    # ---- C-102: total condenser, distillate cooled
    t_top = nrtl_bubble(n["S24"], P_TOP["C102"])
    q6 = (1 + REFLUX["C102"]) * latent(n["S24"], t_top) + liq(n["S24"], t_top) \
        - liq(n["S24"], t["S24"])
    q5 = q6 + liq(n["S24"], t["S24"]) + liq(n["S25"], t["S25"]) - liq(n["S23"], t["S23"])
    # ---- C-103: total condenser at 10 kPa(a), distillate cooled
    t_top3 = nrtl_bubble(n["S26"], P_TOP["C103"])
    q8 = (1 + REFLUX["C103"]) * latent(n["S26"], t_top3) + liq(n["S26"], t_top3) \
        - liq(n["S26"], t["S26"])
    q7 = q8 + liq(n["S26"], t["S26"]) + liq(n["S27"], t["S27"]) - liq(n["S25"], t["S25"])
    for k, v in (("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8)):
        out[k] = {"duty": round(v, 1)}
    out["P3"] = {"duty": OTHER_POWER_KW}
    print(f"\nTop temperatures: C-102 {t_top:.1f} K, C-103 {t_top3:.1f} K")

    # ---- balances
    print("\n| item | value | unit |\n|---|---|---|")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        q = "temperature" if "temperature" in out[k] else "duty"
        print(f"| {k} | {out[k][q]} | {'K' if q == 'temperature' else 'kW'} |")
    make = n["S26"]["MOR"] * comps["MOR"]["molar_mass"]
    prod = mass["S26"]
    print(f"\nproduct {prod:.1f} kg/h at {100 * make / prod:.2f} wt% morpholine, "
          f"{100 * n['S26']['MOE'] * comps['MOE']['molar_mass'] / prod:.2f} wt% 2-methoxyethanol, "
          f"{100 * n['S26']['H2O'] * comps['H2O']['molar_mass'] / prod:.3f} wt% water")
    ideal = comps["DEG"]["molar_mass"] / comps["MOR"]["molar_mass"]
    print("per kg of morpholine (100 %): " + ", ".join(
        f"{name} {mass[s] / make:.5f} kg" for name, s in
        (("glycol", "S1"), ("ammonia", "S4"), ("hydrogen", "S5"))))
    print(f"  stoichiometric glycol {ideal:.4f}; morpholine per glycol fed "
          f"{n['S26']['MOR'] / n['S1']['DEG']:.4f} mol/mol")
    lost = {
        "2-methoxyethanol": n["S24"]["MOE"] + n["S26"]["MOE"],
        "residue (as glycol units)": n["S28"]["DEG"] + n["S28"]["ADG"] + 2 * n["S28"]["MDEG"]
        + n["S28"]["MOR"],
        "morpholine with the water": n["S24"]["MOR"],
        "glycol and aminodiglycol in the product": n["S26"].get("DEG", 0) + n["S26"].get("ADG", 0),
    }
    print("  glycol not made into product, % of the feed: " + ", ".join(
        f"{k} {100 * v / n['S1']['DEG']:.2f}" for k, v in lost.items())
        + f"; sum with the product {100 * (sum(lost.values()) + n['S26']['MOR']) / n['S1']['DEG']:.2f}")
    print(f"  ammonia not in the product: washed purge {n['S21']['NH3']:.3f}, water "
          f"{n['S24'].get('NH3', 0):.3f}, residue "
          f"{n['S28']['ADG'] + n['S28']['MDEG'] + n['S28']['MOR']:.3f}, morpholine lost "
          f"{n['S24']['MOR']:.3f} kmol/h of {n['S4']['NH3']:.3f} fed")
    side = n["S21"]["CH4"]
    print(f"  hydrogen {n['S5']['H2']:.3f} kmol/h fed: purge {n['S21']['H2']:.3f}, side reactions "
          f"{n['S5']['H2'] - n['S21']['H2']:.3f} (methane purged {side:.3f}); the main reaction "
          "takes none net")
    water = n["S24"]["H2O"] - n["S20"]["H2O"]
    print(f"  reaction water {water * 18.015 / make:.4f} kg per kg (stoichiometric "
          f"{2 * 18.015 / 87.122:.4f})")
    hps, mps, lps = out["Q1"]["duty"], out["Q3"]["duty"] + out["Q7"]["duty"], out["Q5"]["duty"]
    cw = sum(out[q]["duty"] for q in ("Q2", "Q4", "Q6", "Q8", "Q10"))
    power = sum(out[q]["duty"] for q in ("P1", "P2", "P3"))
    print(f"  HP steam {hps / prod:.3f}, MP steam {mps / prod:.3f}, LP steam {lps / prod:.3f}, "
          f"cooling water {cw / prod:.3f}, power {power / prod:.4f} kWh per kg of product")
    closure = (
        liq(n["S1"], t["S1"]) + liq(n["S4"], t["S4"]) + gas(n["S5"], t["S5"])
        + liq(n["S20"], t["S20"]) + release + hps + mps + lps + p1 + work - cw
        - gas(n["S21"], t["S21"]) - liq(n["S24"], t["S24"]) - liq(n["S26"], t["S26"])
        - liq(n["S28"], t["S28"]))
    print(f"energy closure of the plant: {closure:.1f} kW of {cw:.0f} kW removed (P3's heat is not "
          "counted in the streams)")
    cat = n["S10"]["DEG"] * 106.121 / 1118.0 / 0.2
    print(f"catalyst at the source's 0.2 l glycol per l and h: {cat:.1f} m3")
    if any(v.get("duty", 1.0) < 0 for v in out.values()):
        raise SystemExit("a duty came out negative: check the temperatures and the splits")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def condensed(feed, t, p_kpa):
    """kmol/h condensed from a hot gas by Raoult's law (ammonia in the liquid neglected)."""
    cond = [c for c in feed if c not in GASES + ("NH3",)]
    inert = sum(v for c, v in feed.items() if c not in cond)
    k = {c: p_sat(c, t) / p_kpa for c in cond}
    if sum(feed[c] / k[c] for c in cond) <= sum(feed.values()):
        return {}

    def liquid(total):  # the liquid whose total is *total*
        vap = inert + sum(feed[c] for c in cond) - total
        return {c: feed[c] / (1 + k[c] * vap / total) for c in cond}

    total = brentq(lambda s: sum(liquid(s).values()) / s - 1.0, 1e-9, sum(feed[c] for c in cond))
    return liquid(total)


def v101_flash(feed, t, p_kpa, comps):
    """Fraction of each component to the gas. Ammonia's partial pressure over the liquid is the
    average, by the ammonia-free liquid, of Peng-Robinson's over water and Raoult's over the
    organics at the same mole fraction (ASSUMED mixing rule); water, 2-methoxyethanol and
    morpholine by NRTL among themselves times their share of the liquid; the heavies stay liquid;
    hydrogen and methane are not calculated (their split is ASSUMED)."""
    from thermo import PRMIX, CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL
    from thermo.interaction_parameters import IPDB

    kij = IPDB.get_ip_symmetric_matrix("ChemSep PR", ["7664-41-7", CAS["H2O"]], "kij")
    const, corr = ChemicalConstantsPackage.from_IDs(["ammonia", "water"])
    kw = {"eos_kwargs": {"Tcs": const.Tcs, "Pcs": const.Pcs, "omegas": const.omegas, "kijs": kij},
          "HeatCapacityGases": corr.HeatCapacityGases}
    fl = FlashVL(const, corr, liquid=CEOSLiquid(PRMIX, **kw), gas=CEOSGas(PRMIX, **kw))
    grid = np.linspace(0.05, 0.8, 16)
    over_water = [fl.flash(T=t, VF=0.0, zs=[x, 1 - x]) for x in grid]
    p_w = [r.P * r.gas.zs[0] / 1000.0 for r in over_water]
    ps_n = p_sat("NH3", t)
    vol = ["H2O", "MOE", "MOR"]
    frac = {c: 0.05 for c in vol} | {"NH3": 0.95}
    for _ in range(400):
        gas_tot = sum(feed[c] for c in GASES) + sum(feed[c] * frac[c] for c in frac)
        lq = {c: feed[c] * (1 - frac.get(c, 0.0)) for c in feed if c not in GASES}
        tot = sum(lq.values())
        solvent = tot - lq["NH3"]
        x_n, w = lq["NH3"] / tot, lq["H2O"] / solvent
        p_n = w * np.interp(x_n, grid, p_w) + (1 - w) * x_n * ps_n
        five = np.array([lq["H2O"], lq["MOE"], lq["MOR"], lq["ADG"], lq["DEG"] + lq["MDEG"]])
        g = gamma(t, five / solvent)[0]
        k = {"NH3": p_n / x_n / p_kpa}
        for c in vol:
            k[c] = g[IDS.index(c)] * p_sat(c, t) / p_kpa
        for c in frac:
            s = k[c] * gas_tot / tot
            frac[c] += 0.3 * (s / (1 + s) - frac[c])
    return {c: frac[c] for c in ("NH3", *vol)}


if __name__ == "__main__":
    main()
