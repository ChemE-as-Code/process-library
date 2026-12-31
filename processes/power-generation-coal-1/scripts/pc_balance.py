"""Balance of power-generation-coal-1: a supercritical pulverised-coal plant without CO2 capture
at the operating point of NETL's Case B12A (DESIGN.md D-002 to D-010).

Run: ``cheme run scripts/pc_balance.py`` (prints the balance). With the environment variable
``BALANCE_OUTPUT`` naming a file it also writes there, as JSON, every value the flowsheet cites
from this script (library ADR 0027, ``balance-output/1``), in the flowsheet's units (kg/h, kW).

Every input is a number read in SRC-1 (NETL, Cost and Performance Baseline for Fossil Energy
Plants Volume 1, Revision 4a, DOE/NETL-2023/4320, 2022), cited by its exhibit, or ASSUMED with its
reason. Nothing here is a fit: the coal's elements, the air and the reagents go in, stoichiometry
gives what comes out, and NETL's own outlet streams are printed beside it as a check.
"""

from __future__ import annotations

import json
import os

# ---- molar masses, kg/kmol (IUPAC 2021 abridged standard atomic weights) ----------------------
ATOM = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Cl": 35.45,
        "Ca": 40.078, "Si": 28.085, "Ar": 39.95}
# The coal's combustible matter as one lump, per 100,000 carbon atoms, from the as-received
# ultimate analysis (SRC-1 Exhibit 2-4); the moisture and the ash are components of their own.
FORMULA = {
    "COAL": {"C": 100000, "H": 84111, "O": 8267, "N": 1681, "S": 1475, "Cl": 80},
    "ASH": {"Si": 1, "O": 2}, "CARB": {"C": 1}, "H2O": {"H": 2, "O": 1}, "N2": {"N": 2},
    "O2": {"O": 2}, "AR": {"Ar": 1}, "CO2": {"C": 1, "O": 2}, "CO2L": {"C": 1, "O": 2},
    "SO2": {"S": 1, "O": 2}, "SO3": {"S": 1, "O": 3}, "NO2": {"N": 1, "O": 2},
    "NH3": {"N": 1, "H": 3}, "HCL": {"H": 1, "Cl": 1}, "CAOH2": {"Ca": 1, "O": 2, "H": 2},
    "CASO4": {"Ca": 1, "S": 1, "O": 4}, "CACL2": {"Ca": 1, "Cl": 2},
    "CACO3": {"Ca": 1, "C": 1, "O": 3}, "GYPS": {"Ca": 1, "S": 1, "O": 6, "H": 4},
}
MW = {c: sum(ATOM[e] * n for e, n in f.items()) for c, f in FORMULA.items()}

# ---- SRC-1: coal (Exhibit 2-4, as received, wt%; Exhibits 4-64 and 4-65) ------------------------
COAL_KG_H = 214_574.0
COAL_AR = {"H2O": 11.12, "C": 63.75, "H": 4.50, "N": 1.25, "Cl": 0.15, "S": 2.51, "ASH": 9.70, "O": 7.02}
HHV_KJ_KG, LHV_KJ_KG = 27_113.0, 26_151.0
UNBURNT = 0.006          # carbon conversion 99.4 % (Exhibit 4-62)
BOTTOM_ASH_SHARE = 0.20  # ash 80/20 fly/bottom (Exhibit 4-62)
# ---- SRC-1 Exhibit 4-64: air streams (kg/h) and their mole fractions ----------------------------
AIR_Y = {"AR": 0.0092, "CO2": 0.0003, "H2O": 0.0099, "N2": 0.7732, "O2": 0.2074}
FD_AIR, FD_LEAK, PA_AIR, PA_LEAK, INFILTRATION = 1_688_112.0, 50_000.0, 518_570.0, 71_368.0, 37_313.0
OXIDATION_AIR = 99_902.0
# ---- SRC-1: reagents and water ------------------------------------------------------------------
TON = 907.18474                       # kg per short ton
NH3_SOLUTION = 52.0 * TON / 24.0      # 19 wt% aqueous ammonia, 52.0 ton/d (Exhibit 4-76)
NH3_WT, NH3_WT_BOUGHT = 0.19, 0.25     # bought as ammonium-hydroxide-1's 25 wt%, diluted on site (D-005)
LIME_SOLID, LIME_WATER = 1_169.0, 12.0  # stream 10
PAC = 47.0                            # stream 13
LIMESTONE = 20_757.0                  # stream 23 solids, Exhibit 4-65
LIMESTONE_C = 2_106.0                 # carbon in the reagent (Exhibit 4-68)
SLURRY_WATER, FGD_MAKEUP = 48_487.0, 87_072.0  # streams 23 and 18, liquid
GYPSUM_MOISTURE = 3_507.0             # stream 21, liquid
BLOWDOWN_WATER = 653.0 * 0.9943 * MW["H2O"]  # stream 22, its water
# ---- SRC-1: emissions (Exhibit 4-67, t/a at an 85 % capacity factor; Exhibits 4-62, 4-69) -------
HOURS = 8760 * 0.85
SO2_STACK = 1_503_000.0 / HOURS
NOX_STACK = 1_622_000.0 / HOURS
SCR_EFF = 0.751
S_BAGHOUSE = 217.0                    # sulfur caught by the hydrated lime, kg/h
HCL_FGD = 0.99                        # section 4.1.7
NH3_SLIP = 2e-6                       # 2 ppmv at the end of the catalyst's life, ASSUMED always
# ---- SRC-1 Exhibits 4-64 (kJ/kg) and 4-72 (lb/h, Btu/lb): the steam cycle -----------------------
LB, BTU_LB = 0.45359237, 2.326
STEAM = {  # lb/h, kJ/kg
    "HP": (4_164_793.0, 3477.96), "CRH": (3_481_788.0, 3049.81), "HRH": (3_481_788.0, 3652.36),
    "E7": (307_907.0, 1358 * BTU_LB), "E6": (375_098.0, 3049.81), "E5": (322_307.0, 1453 * BTU_LB),
    "EDA": (159_019.0, 3000.14), "EBFP": (318_029.0, 3000.14), "E4": (134_844.0, 1217 * BTU_LB),
    "E3": (111_294.0, 1155 * BTU_LB), "E2": (98_183.0, 1102 * BTU_LB), "E1": (63_948.0, 1052 * BTU_LB),
    "EXH": (2_274_164.0, 2343.61),
}
H_FW, H_BFPX, H_DRAIN, H_MAKEUP, H_HOTWELL = (x * BTU_LB for x in (551, 1073, 79, 27, 69))
MAKEUP_LB = 8_346.0
ETA_GEN = 0.985                       # section 4.3.4.2
# ---- SRC-1 Exhibit 4-66: auxiliary loads, kW ----------------------------------------------------
AUX = {
    "Q5": {"condensate pumps": 660},
    "Q6": {"circulating water pumps": 5300, "cooling tower fans": 2740},
    "Q7": {"forced draft fans": 1100, "primary air fans": 1310, "pulverisers": 3220},
    "Q8": {"induced draft fans": 10230},
    "Q9": {"flue gas desulfuriser": 3320},
    "Q10": {"sorbent handling and reagent preparation": 1000},
    "Q11": {"spray dryer evaporator": 240, "dry sorbent injection": 60, "activated carbon injection": 30},
    "Q12": {"baghouse": 90},
    "Q13": {"SCR": 30},
    # 50 kW: Exhibit 4-65's total (35,950) less the sum of Exhibit 4-66's items (35,900), rounding
    "Q14": {"ash handling": 700, "coal handling": 470, "ground water pumps": 500,
            "miscellaneous": 2250, "steam turbine auxiliaries": 500, "rounding": 50},
    "Q15": {"transformer losses": 2150},
}
# ---- SRC-1 Exhibit 4-70: cooling tower, US gallons a minute -------------------------------------
GPM = 3.785411784e-3 * 60.0
CT_EVAP, CT_BLOWDOWN, RHO = 4230.0, 1227.0, 999.1  # kg/m3 at 15 degC, ASSUMED

Stream = dict  # component -> kmol/h


def kg(s: Stream) -> float:
    return sum(n * MW[c] for c, n in s.items())


def mix(*streams: Stream) -> Stream:
    out: Stream = {}
    for s in streams:
        for c, n in s.items():
            out[c] = out.get(c, 0.0) + n
    return out


def react(s: Stream, extent: float, **nu: float) -> None:
    for c, v in nu.items():
        s[c] = s.get(c, 0.0) + v * extent


def split(s: Stream, **amount: float) -> tuple[Stream, Stream]:
    """Take the named kmol/h out of a stream: (taken, rest)."""
    return dict(amount), {c: n - amount.get(c, 0.0) for c, n in s.items()}


def air(kg_h: float) -> Stream:
    mw = sum(y * MW[c] for c, y in AIR_Y.items())
    return {c: kg_h / mw * y for c, y in AIR_Y.items()}


def elements(*streams: Stream) -> dict[str, float]:
    """kg/h of each element."""
    out: dict[str, float] = {}
    for s in streams:
        for c, n in s.items():
            for e, k in FORMULA[c].items():
                out[e] = out.get(e, 0.0) + n * k * ATOM[e]
    return out


def gas_path() -> tuple[dict[str, Stream], dict[str, float]]:
    s: dict[str, Stream] = {}
    x: dict[str, float] = {}
    daf = 100.0 - COAL_AR["H2O"] - COAL_AR["ASH"]
    s["S1"] = {"COAL": COAL_KG_H * daf / 100 / MW["COAL"],
               "H2O": COAL_KG_H * COAL_AR["H2O"] / 100 / MW["H2O"],
               "ASH": COAL_KG_H * COAL_AR["ASH"] / 100 / MW["ASH"]}
    s["S2"] = air(FD_AIR - FD_LEAK + PA_AIR - PA_LEAK + INFILTRATION)
    # furnace: COMB for 99.4 % of the coal, CHAR (all but the carbon burns) for 0.6 % (D-004)
    g = mix(s["S1"], s["S2"])
    n = s["S1"]["COAL"]
    f = FORMULA["COAL"]
    water = (f["H"] - f["Cl"]) / 2
    o2 = f["C"] + f["S"] + water / 2 - f["O"] / 2
    common = {"H2O": water, "N2": f["N"] / 2, "SO2": f["S"], "HCL": f["Cl"], "COAL": -1}
    react(g, n * (1 - UNBURNT), O2=-o2, CO2=f["C"], **common)
    react(g, n * UNBURNT, O2=-(o2 - f["C"]), CARB=f["C"], **common)
    x["nu_O2"], x["nu_H2O"] = o2, water
    nox_raw = NOX_STACK / (1 - SCR_EFF) / MW["NO2"]
    x["conv_NOX"] = nox_raw / 2 / s["S2"]["N2"]
    react(g, nox_raw / 2, N2=-1, O2=-2, NO2=2)
    s["S4"], s["S3"] = split(g, ASH=BOTTOM_ASH_SHARE * g["ASH"], CARB=BOTTOM_ASH_SHARE * g["CARB"])
    # SCR (D-005)
    nh3 = NH3_SOLUTION * NH3_WT / MW["NH3"]
    bought = NH3_SOLUTION * NH3_WT / NH3_WT_BOUGHT
    s["S5"] = {"NH3": nh3, "H2O": bought * (1 - NH3_WT_BOUGHT) / MW["H2O"]}
    s["S22"] = {"H2O": (NH3_SOLUTION - bought) / MW["H2O"]}
    g = mix(s["S3"], s["S5"], s["S22"])
    removed = nox_raw * SCR_EFF
    react(g, removed / 4, NH3=-4, NO2=-4, N2=4, H2O=6, O2=1)
    so3 = S_BAGHOUSE / ATOM["S"]
    x["conv_SO3"] = so3 / g["SO2"]
    react(g, so3, SO2=-1, O2=-0.5, SO3=1)
    slip = NH3_SLIP * sum(v for c, v in g.items() if c not in ("ASH", "CARB", "COAL"))
    excess = nh3 - removed - slip
    react(g, excess / 4, NH3=-4, O2=-3, N2=2, H2O=6)
    x.update(conv_SCR=removed / nh3, conv_NH3OX=excess / nh3)
    s["S6"] = g
    # air preheater leakage, hydrated lime, activated carbon, FGD blowdown evaporated (D-006)
    s["S7"] = air(FD_LEAK + PA_LEAK)
    s["S8"] = {"CAOH2": LIME_SOLID / MW["CAOH2"], "H2O": LIME_WATER / MW["H2O"]}
    s["S9"] = {"CARB": PAC / MW["CARB"]}
    hcl_removed = HCL_FGD * g["HCL"]
    s["S10"] = {"H2O": BLOWDOWN_WATER / MW["H2O"], "CACL2": hcl_removed / 2}
    g = mix(g, s["S7"], s["S8"], s["S9"], s["S10"])
    react(g, so3, SO3=-1, CAOH2=-1, CASO4=1, H2O=1)
    s["S11"] = g
    solids = {c: g[c] for c in ("ASH", "CARB", "CASO4", "CAOH2", "CACL2")}
    s["S12"], s["S13"] = split(g, **solids)
    s["S14"] = dict(s["S13"])
    # limestone slurry and the absorber (D-007)
    caco3 = LIMESTONE_C / ATOM["C"]
    s["S15"] = {"CACO3": caco3, "ASH": (LIMESTONE - caco3 * MW["CACO3"]) / MW["ASH"]}
    s["S16"] = {"H2O": SLURRY_WATER / MW["H2O"]}
    s["S17"] = mix(s["S15"], s["S16"])
    s["S18"] = {"H2O": FGD_MAKEUP / MW["H2O"]}
    s["S19"] = air(OXIDATION_AIR)
    g = mix(s["S14"], s["S17"], s["S18"], s["S19"])
    absorbed = g["SO2"] - SO2_STACK / MW["SO2"]
    x["conv_FGD"] = absorbed / g["SO2"]
    react(g, absorbed, SO2=-1, CACO3=-1, O2=-0.5, H2O=-2, GYPS=1, CO2L=1)
    react(g, hcl_removed / 2, HCL=-2, CACO3=-1, CACL2=1, CO2L=1, H2O=1)
    s["S21"], g = split(g, GYPS=g["GYPS"], CACO3=g["CACO3"], ASH=g["ASH"], H2O=GYPSUM_MOISTURE / MW["H2O"])
    _, s["S20"] = split(g, **s["S10"])
    return {k: {c: v for c, v in d.items() if v > 1e-9} for k, d in s.items()}, x


def steam_cycle() -> tuple[dict[str, float], dict[str, float]]:
    m = {k: v[0] * LB for k, v in STEAM.items()}
    h = {k: v[1] for k, v in STEAM.items()}
    lp_ext = m["E4"] + m["E3"] + m["E2"] + m["E1"]
    make = MAKEUP_LB * LB
    # the loop is closed on the turbine's exhausts, drains and make-up (NETL's stream 29 is 16 kg/h more)
    cond = m["EXH"] + m["EBFP"] + lp_ext + make
    flows = {"S30": m["HP"], "S31": m["HP"], "S32": m["CRH"], "S33": m["HRH"], "S34": m["E7"],
             "S35": m["E6"], "S36": m["E5"], "S37": m["EDA"], "S38": m["EBFP"], "S39": m["E4"],
             "S40": m["E3"], "S41": m["E2"], "S42": m["E1"], "S43": m["EXH"], "S44": m["EBFP"],
             "S45": lp_ext, "S46": cond, "S47": cond, "S48": make, "S49": make}
    inlet = m["HP"] * h["HP"] + m["HRH"] * h["HRH"]
    outlet = sum(m[k] * h[k] for k in m if k not in ("HP", "HRH"))
    shaft = (inlet - outlet) / 3600.0
    q_cond = (m["EXH"] * h["EXH"] + m["EBFP"] * H_BFPX + lp_ext * H_DRAIN + make * H_MAKEUP
              - cond * H_HOTWELL) / 3600.0
    heat = (m["HP"] * (h["HP"] - H_FW) + m["CRH"] * (h["HRH"] - h["CRH"])) / 3600.0
    return flows, {"shaft": shaft, "power": shaft * ETA_GEN, "loss": shaft * (1 - ETA_GEN),
                   "q_cond": q_cond, "boiler_heat": heat}


def main() -> None:
    s, x = gas_path()
    w, c = steam_cycle()
    aux = {q: float(sum(v.values())) for q, v in AUX.items()}
    net = c["power"] - sum(aux.values())
    evap, blow = CT_EVAP * GPM * RHO, CT_BLOWDOWN * GPM * RHO
    hhv, lhv = COAL_KG_H * HHV_KJ_KG / 3600, COAL_KG_H * LHV_KJ_KG / 3600

    print("== gas path, kg/h (NETL Exhibit 4-64 in brackets) ==")
    netl = {"S4": 4326, "S11": 2_448_804 + 18_931, "S12": 529 + 18_944, "S13": 2_448_262,
            "S20": 2_657_150, "S21": 3_507 + 31_549}
    for k in sorted(s, key=lambda k: int(k[1:])):
        print(f"{k:4s} {kg(s[k]):12.1f}", f"({netl[k]})" if k in netl else "")
    for k, ref in (("S13", "Ar .0087 CO2 .1372 H2O .0911 N2 .7281 O2 .0329 SO2 .0020 HCl .0001"),
                   ("S20", "Ar .0081 CO2 .1245 H2O .1508 N2 .6803 O2 .0363")):
        t = sum(s[k].values())
        print(k, f"{t:.0f} kmol/h", {q: round(n / t, 5) for q, n in s[k].items()}, "NETL:", ref)
    print("reaction data:", {k: round(v, 10) for k, v in x.items()})
    print("== element balances over the gas path, kg/h (in, out) ==")
    ins = [s[k] for k in ("S1", "S2", "S5", "S7", "S8", "S9", "S15", "S16", "S18", "S19", "S22")]
    outs = [s[k] for k in ("S4", "S12", "S20", "S21")]
    ein, eout = elements(*ins), elements(*outs)
    for e in ein:
        print(f"{e:3s} {ein[e]:14.3f} {eout[e]:14.3f}  residual {ein[e] - eout[e]:.2e}")
    print("coal as entered, kg/h:", {e: round(COAL_KG_H * v / 100, 1) for e, v in COAL_AR.items()})
    print("lump formula, kg/h:", {e: round(v, 1) for e, v in elements({"COAL": s["S1"]["COAL"]}).items()})
    st = s["S20"]
    air_co2 = sum(s[k]["CO2"] for k in ("S2", "S7", "S19")) * MW["CO2"]
    print("== CO2 at the stack, kg/h and kg/kWh net ==")
    for name, v in (("coal carbon", st["CO2"] * MW["CO2"] - air_co2), ("combustion air", air_co2),
                    ("limestone", st["CO2L"] * MW["CO2L"])):
        print(f"{name:15s} {v:10.0f} {v / net:.5f}")
    print(f"total {(st['CO2'] + st['CO2L']) * MW['CO2'] / net:.4f} (NETL 0.779)")
    print("sulfur kg/h: coal", round(ein["S"]), "bag filter", S_BAGHOUSE, "gypsum",
          round(elements(s["S21"])["S"]), "(NETL 5,056), stack", round(elements(st)["S"], 1), "(NETL 105)")
    print("carbon kg/h: bag filter", round(elements(s["S12"])["C"]), "(703), bottom ash",
          round(elements(s["S4"])["C"]), "(164), FGD product", round(elements(s["S21"])["C"]),
          "(162), stack", round(elements(st)["C"]), "(138,222)")
    print("== steam cycle ==")
    print({k: round(v, 1) for k, v in c.items()}, "NETL: 686 MW, condenser 2,592 GJ/h = 720,000 kW")
    print(f"boiler efficiency (heat to steam / HHV) {c['boiler_heat'] / hhv:.4f} (NETL 0.880)")
    print(f"auxiliaries {sum(aux.values()):.0f} kW (NETL 35,950); gross {c['power']:.1f}, net {net:.1f} kW")
    print(f"net efficiency HHV {net / hhv:.4f} (0.402), LHV {net / lhv:.4f} (0.417);"
          f" coal {COAL_KG_H / net:.5f} kg/kWh, {hhv / net * 3600:.0f} kJ HHV/kWh (8,957)")

    def item(v: Stream) -> dict:
        t = kg(v)
        return {"flow": round(t, 1), "composition": {q: round(n * MW[q] / t, 8) for q, n in v.items()}}

    case = {k: item(v) for k, v in s.items()}
    case.update({k: {"flow": round(v, 1)} for k, v in w.items()})
    case.update({"S50": {"flow": round(evap + blow, 1)}, "S51": {"flow": round(evap, 1)},
                 "S52": {"flow": round(blow, 1)}})
    duty = {"Q1": c["boiler_heat"], "Q2": c["power"], "Q3": c["loss"], "Q4": c["q_cond"], **aux, "Q16": net}
    case.update({k: {"duty": round(v, 1)} for k, v in duty.items()})
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        with open(out, "w") as f:
            json.dump({"contract": "balance-output/1", "script": "scripts/pc_balance.py",
                       "cases": {"design": case}}, f, indent=1)


if __name__ == "__main__":
    main()
