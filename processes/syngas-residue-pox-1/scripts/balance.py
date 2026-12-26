"""Mass, element and energy balance of the residue gasification plant (DESIGN.md D-003 to D-010).

What core cannot do for this plant, and this script does:

- the gasifier R-101: the outlet at a set temperature from element balances, a set soot and CH4
  slip, and the equilibria of CO + H2O = CO2 + H2 and COS + H2O = CO2 + H2S at the outlet
  temperature plus an approach; the oxygen feed is the one that closes the adiabatic energy
  balance (D-005). core's equilibrium step reproduces the composition from the same feeds;
- the same model run on the two gas generators of US 4,483,690 A (its example), which gives the
  approach and the CH4 slip used here and an independent check of the oxygen balance (D-006);
- heat recovery, the soot scrubber's saturation temperature, the condensate loop, the acid gas
  removal duties and the powers (D-007 to D-010).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).

Gas enthalpies and equilibrium constants use the ideal-gas data of process/materials.yaml, the
same as core; water and steam enthalpies are IAPWS single values. Left out (stated in D-004):
non-ideality of the gas, gases dissolved in the soot water, NH3 and HCN (the residue's nitrogen is
carried as N2), steam traps' and blowdown losses.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from scipy.optimize import brentq

R = 8.314462618
ROOT = Path(__file__).resolve().parents[1]
COMP = {c["id"]: c for c in yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))["components"]}
MW = {k: c["molar_mass"] for k, c in COMP.items()}
GASES = ("CO", "H2", "CO2", "H2O", "CH4", "H2S", "COS", "N2", "AR", "O2")
ATOMS = {"RES": {"C": 505, "H": 726, "N": 3, "S": 4}, "ASH": {"V": 2, "O": 5}, "C": {"C": 1}, "O2": {"O": 2},
         "AR": {"Ar": 1}, "N2": {"N": 2}, "H2O": {"H": 2, "O": 1}, "CO": {"C": 1, "O": 1}, "H2": {"H": 2},
         "CO2": {"C": 1, "O": 2}, "CH4": {"C": 1, "H": 4}, "H2S": {"H": 2, "S": 1}, "COS": {"C": 1, "O": 1, "S": 1}}
AW = {"C": 12.011, "H": 1.008, "N": 14.007, "S": 32.06, "O": 15.999}

# ---- design basis
RES_KG = 25000.0            # residue with its ash, one 600 t/d train, D-002
W_ASH = 0.0005              # REF BREF 2015 Table 3.69 (0.05 wt% ash of a gasifier bitumen), D-003
STEAM_RATIO = 0.40          # kg moderator steam per kg residue, D-005
T_GAS = 1573.15             # K, about 1300 C (REF BREF 2015 section 2.10), D-005
SOOT_W = 0.0045             # soot, kg per kg residue: with the ash 0.5 wt% dry cake (REF BREF 2015 section 3.10: 0.28 to 0.69 wt%), D-005
T_EQ = 1478.15              # K, the shift equilibrium temperature of the patent's two gases (both 1477 to 1478 K), D-006
APPROACH = T_EQ - T_GAS     # -95 K, the form core's equilibrium step takes
CH4_C = 0.0072              # share of the residue carbon leaving as CH4, from the patent's gas, D-006
HEAT_LOSS = 0.01            # of the residue's LHV through the refractory, ASSUMED, D-005
X_O2 = 0.997115             # mole fraction O2, rest argon: asu-1's GOX, D-003
RES_CP = 2.4                # kJ/(kg K), ASSUMED, D-003
SOLID_CP = 1.7              # kJ/(kg K), soot and ash, mean to gasifier temperature, ASSUMED, D-005
T_RES0, T_RES = 453.15, 523.15   # residue rundown of refinery-distillation-1; preheat, ASSUMED
T_O2, P_O2_IN, P_O2_OUT = 313.15, 3100.0, 7500.0   # asu-1's GOX 31 bar(a), 40 C; burner feed ASSUMED
ETA_C, ETA_M, ETA_P = 0.75, 0.95, 0.70             # ASSUMED
P_BFW = 11000.0
# IAPWS enthalpies, kJ/kg: saturated steam at 10 000 kPa(a) (584.15 K), feed water at 378.15 K and
# 10 000 kPa(a), water at 298.15 K
H_HPS, H_BFW, H_W25 = 2725.5, 447.4, 104.9
T_WHB, T_ECO = 623.15, 473.15    # gas after the boiler and the economiser, ASSUMED, D-007
P_SAT, T_SUP, T_COLD = 6200.0, 10.0, 313.15        # scrubber outlet pressure, superheat before R-201, cold gas
P_COLD = 6000.0
T_FILT = 323.15
W_CAKE = 0.80               # moisture of the filter cake (REF BREF 4.10.3.4 mentions 80 %), D-008
R_H2S, R_CO2 = 0.999, 0.15  # acid gas removal split, ASSUMED, D-009
P_ACID = 180.0
AGR_STEAM, AGR_KWH = 2250.0, 75.0   # kg steam and kWh per t acid gas (REF BREF 4.23.5.1 midpoints per t H2S), D-009
LAT_LP = 2120.0             # kJ/kg, steam at 450 kPa(a) (IAPWS)
OTHER_KWH = 10.0            # kWh per t residue: slurry, filters, burner cooling water, fans, ASSUMED, D-010


def h(c: str, t: float) -> float:
    """Ideal-gas enthalpy with formation, kJ/kmol."""
    g = COMP[c]["ideal_gas"]
    return g["dHf_298"] + R * sum(a / (i + 1) * (t ** (i + 1) - 298.15 ** (i + 1)) for i, a in enumerate(g["cp_R"]))


def s(c: str, t: float) -> float:
    g = COMP[c]["ideal_gas"]
    a = g["cp_R"]
    return g["S_298"] + R * (a[0] * math.log(t / 298.15) + sum(x / i * (t ** i - 298.15 ** i) for i, x in enumerate(a) if i))


def keq(nu: dict[str, int], t: float) -> float:
    return math.exp(-sum(n * (h(c, t) - t * s(c, t)) for c, n in nu.items()) / (R * t))


WGS = {"CO": -1, "H2O": -1, "CO2": 1, "H2": 1}
COSH = {"COS": -1, "H2O": -1, "CO2": 1, "H2S": 1}
SMR = {"CH4": -1, "H2O": -1, "CO": 1, "H2": 3}


def hgas(n: dict[str, float], t: float) -> float:
    return sum(v * h(c, t) for c, v in n.items() if c in GASES) / 3600.0  # kW


def hwat(kg: float, t: float) -> float:
    """Liquid water, kW (formation at 298.15 K, 4.2 kJ/(kg K))."""
    return kg * (-285830.0 / MW["H2O"] + (4.31 if t > 400 else 4.18) * (t - 298.15)) / 3600.0


def hsteam(kg: float, enthalpy: float) -> float:
    return kg * (-285830.0 / MW["H2O"] + enthalpy - H_W25) / 3600.0


def lhv_oil(w: dict[str, float]) -> float:
    """Channiwala-Parikh HHV (2002) less the water's condensation heat, kJ/kg; w in kg/kg."""
    hhv = 349.1 * w["C"] + 1178.3 * w["H"] + 100.5 * w["S"] - 103.4 * w.get("O", 0) - 15.1 * w["N"]
    return (hhv * 100 - 2442.3 * 8.937 * w["H"])


def hf_oil(w: dict[str, float], lhv: float) -> float:
    """Formation enthalpy of the oil, kJ/kg, from its LHV (SO2, N2 products)."""
    return lhv + w["C"] / AW["C"] * -393474.0 + w["H"] / 2 / AW["H"] * -241822.0 + w["S"] / AW["S"] * -296800.0


def gasify(el: dict[str, float], o2: float, ar: float, n2: float, steam: float, soot_c: float, ch4: float, t: float, app: float) -> dict[str, float]:
    """Outlet gas (kmol/h) at t; el: kmol/h of C, H, O, N, S of the oil."""
    teq = t + app
    k1, k2 = keq(WGS, teq), keq(COSH, teq)
    c, hh = el["C"] - soot_c - ch4, el["H"] + 2 * steam - 4 * ch4
    oo, ss = el.get("O", 0.0) + 2 * o2 + steam, el["S"]

    def gas(cos: float, co2: float) -> dict[str, float]:
        co = c - co2 - cos
        h2o = oo - co - 2 * co2 - cos
        h2s = ss - cos
        return {"CO": co, "CO2": co2, "COS": cos, "H2O": h2o, "H2S": h2s, "H2": hh / 2 - h2o - h2s, "CH4": ch4,
                "N2": n2 + el["N"] / 2, "AR": ar}

    cos = 0.05 * ss
    for _ in range(200):
        lo = max(0.0, oo - c - hh / 2 + ss - cos) + 1e-9   # H2 > 0
        hi = min(c - cos, oo - c) - 1e-9                   # CO > 0, H2O > 0
        f = lambda x: math.log((g := gas(cos, x))["CO2"] * g["H2"] / (g["CO"] * g["H2O"])) - math.log(k1)  # noqa: E731
        g = gas(cos, brentq(f, lo, hi, xtol=1e-12))
        new = ss / (1 + k2 * g["H2O"] / g["CO2"])
        if abs(new - cos) < 1e-13 * ss:
            break
        cos = new
    return g


def patent() -> None:
    """The two gas generators of US 4,483,690 A, lb/h; generator 2 burns fresh residue only."""
    w = {"C": 0.8345, "H": 0.1010, "N": 0.0035, "S": 0.055, "O": 0.006}
    lhv = lhv_oil(w)
    lb = 0.45359237
    cases = {1: dict(oil=160408 + 5530 * 0.95, soot_in=5530 * 0.05, o2=174453, st=65981, soot=2822, T=(2596 + 459.67) / 1.8,
                     y={"CO": 44.87, "H2": 39.51, "CO2": 4.33, "H2O": 9.51, "CH4": .36, "H2S": 1.15, "COS": .06}),
             2: dict(oil=164304, soot_in=0.0, o2=167612, st=63838, soot=2706, T=(2504 + 459.67) / 1.8,
                     y={"CO": 44.25, "H2": 40.23, "CO2": 4.21, "H2O": 9.53, "CH4": .36, "H2S": 1.15, "COS": .06})}
    print("US 4,483,690 A example, this model on the patent's feeds:")
    for i, p in cases.items():
        oil = p["oil"] * lb
        el = {a: oil * x / AW[a] for a, x in w.items()}
        el["C"] += p["soot_in"] * lb / 12.011
        moles = p["o2"] * lb / (0.995 * 31.998 + 0.005 * 39.95)
        st, soot = p["st"] * lb / MW["H2O"], p["soot"] * lb / 12.011
        y = p["y"]
        carb = y["CO"] + y["CO2"] + y["CH4"] + y["COS"]
        ch4 = y["CH4"] / carb * (el["C"] - soot)
        kw = y["CO2"] * y["H2"] / y["CO"] / y["H2O"]
        kc = y["CO2"] * y["H2S"] / y["COS"] / y["H2O"]
        t_w = brentq(lambda t: keq(WGS, t) - kw, 1000, 2000)
        t_c = brentq(lambda t: keq(COSH, t) - kc, 700, 3000)
        print(f" generator {i}: outlet {p['T']:.0f} K; shift equilibrium temperature of its gas {t_w:.0f} K (approach {t_w - p['T']:+.0f} K), COS {t_c:.0f} K; "
              f"CH4 {ch4 / el['C'] * 100:.2f} % and soot {soot / el['C'] * 100:.2f} % of the carbon")
        print(f"   O2 {p['o2'] / (p['oil'] + p['soot_in']):.3f}, steam {p['st'] / (p['oil'] + p['soot_in']):.3f} kg/kg feed")

        def balance(t: float, moles: float = moles) -> float:
            g = gasify(el, 0.995 * moles, 0.005 * moles, 0.0, st, soot, ch4, t, T_EQ - t)
            hin = oil * (hf_oil(w, lhv) + RES_CP * (566.5 - 298.15)) / 3600 + 0.995 * moles * h("O2", 422.0) / 3600 \
                + hsteam(st * MW["H2O"], 2740.0) + p["soot_in"] * lb * SOLID_CP * 268 / 3600
            return hgas(g, t) + soot * 12.011 * SOLID_CP * (t - 298.15) / 3600 + HEAT_LOSS * oil * lhv / 3600 - hin

        t_ad = brentq(balance, 1100, 2400)
        o2_need = brentq(lambda m: balance(p["T"], m), 0.9 * moles, 1.1 * moles) / moles
        g = gasify(el, 0.995 * moles, 0.005 * moles, 0.0, st, soot, ch4, p["T"], T_EQ - p["T"])
        tot = sum(g.values())
        n_gas = (el["C"] - soot) / carb   # kmol/h per mol% of the patent's gas
        cge = lhv_gas({c: y[c] * n_gas for c in ("CO", "H2", "CH4")}) / (oil * lhv / 3600) * 100
        print(f"   cold gas efficiency of the patent's gas {cge:.1f} % (LHV, without H2S)")
        print("   mol% model / patent: " + ", ".join(f"{c} {g[c] / tot * 100:.2f}/{y[c]:.2f}" for c in y))
        dry = sum(v * MW[c] for c, v in g.items() if c != "H2O")
        print(f"   adiabatic outlet {t_ad:.0f} K against {p['T']:.0f} K stated; O2 needed at the stated temperature {o2_need * 100:.1f} % of the patent's; H2+CO {(g['H2'] + g['CO']) * 22.414 / oil * 1000:.0f} Nm3/t, "
              f"patent's gas {(y['H2'] + y['CO']) / carb * (el['C'] - soot) * 22.414 / oil * 1000:.0f} Nm3/t; dry gas less H2S, COS {(dry - g['H2S'] * MW['H2S'] - g['COS'] * MW['COS']) / oil:.3f} kg/kg")


def design(t_gas: float = T_GAS, steam_ratio: float = STEAM_RATIO, soot_w: float = SOOT_W, approach: float = APPROACH, loss: float = HEAT_LOSS) -> dict:
    ash = RES_KG * W_ASH
    oil = RES_KG - ash
    n_res = oil / MW["RES"]
    el = {a: k * n_res for a, k in ATOMS["RES"].items()}
    w = {a: k * AW[a] / MW["RES"] for a, k in ATOMS["RES"].items()}
    lhv = lhv_oil(w)
    hf = hf_oil(w, lhv)
    steam = round(steam_ratio * RES_KG, 1)
    n_st = steam / MW["H2O"]
    soot = soot_w * RES_KG / 12.011
    ch4 = CH4_C * el["C"]
    mw_o2 = X_O2 * MW["O2"] + (1 - X_O2) * MW["AR"]
    # oxygen compressor outlet (single stage)
    cp_o2 = (h("O2", 380) - h("O2", 340)) / 40
    t_is = T_O2 * (P_O2_OUT / P_O2_IN) ** (R / cp_o2)
    t_o2 = T_O2 + (t_is - T_O2) / ETA_C
    h_oil_in = (oil * hf + RES_KG * RES_CP * (T_RES - 298.15)) / 3600
    h_st = hsteam(steam, H_HPS)
    q_loss = loss * oil * lhv / 3600

    def resid(n_ox: float) -> float:
        g = gasify(el, X_O2 * n_ox, (1 - X_O2) * n_ox, 0.0, n_st, soot, ch4, t_gas, approach)
        return (hgas(g, t_gas) + (soot * 12.011 + ash) * SOLID_CP * (t_gas - 298.15) / 3600 + q_loss
                - h_oil_in - h_st - n_ox * (X_O2 * h("O2", t_o2) + (1 - X_O2) * h("AR", t_o2)) / 3600)

    n_min = (1.002 * (el["C"] - soot - ch4) - n_st) / 2 / X_O2      # oxygen for CO alone
    n_ox = brentq(resid, n_min, 0.75 * el["C"])
    n_ox = round(n_ox * mw_o2, 1) / mw_o2      # the value the flowsheet carries
    g = gasify(el, X_O2 * n_ox, (1 - X_O2) * n_ox, 0.0, n_st, soot, ch4, t_gas, approach)
    return dict(ash=ash, oil=oil, n_res=n_res, el=el, w=w, lhv=lhv, steam=steam, n_st=n_st, soot=soot, ch4=ch4, n_ox=n_ox,
                o2_kg=n_ox * mw_o2, t_o2=t_o2, g=g, resid=resid(n_ox), q_loss=q_loss, h_in=h_oil_in + h_st)


LHV = {"CO": 282949.0, "H2": 241822.0, "CH4": 802584.0, "H2S": 518022.0, "COS": 0.0}


def lhv_gas(n: dict[str, float]) -> float:
    return sum(n.get(c, 0.0) * v for c, v in LHV.items()) / 3600.0  # kW


def main() -> None:
    from chemicals.iapws import iapws95_Psat

    patent()
    d = design()
    g, ash, soot_kg = d["g"], d["ash"], d["soot"] * 12.011
    solids = ash + soot_kg
    hsol = lambda t: solids * SOLID_CP * (t - 298.15) / 3600  # noqa: E731
    q: dict[str, dict] = {}

    # ---- heat recovery (D-007)
    q_whb = hgas(g, T_GAS) + hsol(T_GAS) - hgas(g, T_WHB) - hsol(T_WHB)
    q_eco = hgas(g, T_WHB) + hsol(T_WHB) - hgas(g, T_ECO) - hsol(T_ECO)
    q_mod = d["steam"] * (H_HPS - H_BFW) / 3600
    q_res = RES_KG * RES_CP * (T_RES - T_RES0) / 3600

    # ---- soot scrubber on returned condensate, gas saturated (D-008)
    dry = {c: v for c, v in g.items() if c != "H2O"}
    n_dry = sum(dry.values())
    psat = lambda t: iapws95_Psat(t) / 1000.0  # noqa: E731
    y_cold = psat(T_COLD) / P_COLD

    def loop(t: float) -> tuple[float, float, float, dict, dict]:
        y = psat(t) / P_SAT
        wet = dict(dry, H2O=n_dry * y / (1 - y))
        # COS hydrolysis at equilibrium at the superheated inlet temperature
        k = keq(COSH, t + T_SUP)
        x = brentq(lambda x: (wet["CO2"] + x) * (wet["H2S"] + x) - k * (wet["COS"] - x) * (wet["H2O"] - x), 0, wet["COS"] * (1 - 1e-12))
        hyd = dict(wet, COS=wet["COS"] - x, H2O=wet["H2O"] - x, CO2=wet["CO2"] + x, H2S=wet["H2S"] + x)
        out_dry = sum(v for c, v in hyd.items() if c != "H2O")
        h2o_out = out_dry * y_cold / (1 - y_cold)
        cond = (hyd["H2O"] - h2o_out) * MW["H2O"]
        slurry = cond + (g["H2O"] - wet["H2O"]) * MW["H2O"]
        return cond, slurry, h2o_out, wet, hyd

    def scrub(t: float) -> float:
        cond, slurry, _, wet, _ = loop(t)
        return hgas(g, T_ECO) + hsol(T_ECO) + hwat(cond, T_COLD) - hgas(wet, t) - hwat(slurry, t) - hsol(t)

    t_scr = brentq(scrub, 390.0, 470.0)
    cond, slurry, h2o_out, wet, hyd = loop(t_scr)
    q_sup = hgas(wet, t_scr + T_SUP) - hgas(wet, t_scr)
    t_r2 = brentq(lambda t: hgas(hyd, t) - hgas(wet, t_scr + T_SUP), 390, 520)
    cold = dict(hyd, H2O=h2o_out)
    q_cool = hgas(hyd, t_r2) - hgas(cold, T_COLD) - hwat(cond, T_COLD)
    q_slurry = hwat(slurry, t_scr) + hsol(t_scr) - hwat(slurry, T_FILT) - hsol(T_FILT)
    cake_w = solids * W_CAKE / (1 - W_CAKE)

    # ---- acid gas removal (D-009)
    acid = {"H2S": R_H2S * cold["H2S"], "CO2": R_CO2 * cold["CO2"]}
    ya = psat(T_COLD) / P_ACID
    acid["H2O"] = sum(acid.values()) * ya / (1 - ya)
    syn = {c: v - acid.get(c, 0.0) for c, v in cold.items()}
    m_acid = sum(acid[c] * MW[c] for c in ("H2S", "CO2"))
    q_reb = m_acid / 1000 * AGR_STEAM * LAT_LP / 3600
    q_exp_w = q_whb - q_mod - q_res - q_sup - q_reb
    q_hps = q_exp_w + q_eco
    hps_kg = q_hps * 3600 / (H_HPS - H_BFW)

    # ---- power (D-010)
    mw_o2 = X_O2 * MW["O2"] + (1 - X_O2) * MW["AR"]
    w_o2 = d["n_ox"] * (X_O2 * (h("O2", d["t_o2"]) - h("O2", T_O2)) + (1 - X_O2) * (h("AR", d["t_o2"]) - h("AR", T_O2))) / 3600 / ETA_M
    w_res = RES_KG / 950.0 * (7500.0 - 500.0) / 3600 / ETA_P / ETA_M
    w_bfw = (d["steam"] + hps_kg) / 955.0 * P_BFW / 3600 / ETA_P / ETA_M
    w_other = m_acid / 1000 * AGR_KWH + OTHER_KWH * RES_KG / 1000 + w_bfw

    gc = {c: MW[c] * v for c, v in syn.items()}
    syn_kg = sum(gc.values())
    # ---- values the flowsheet cites
    q["S3"] = {"flow": round(d["o2_kg"], 1)}
    q["S4"] = {"temperature": round(d["t_o2"], 2)}
    for sid in ("S12", "S13"):
        q[sid] = {"temperature": round(t_scr, 2)}
    q["S14"] = {"temperature": round(t_scr + T_SUP, 2)}
    q["S15"] = {"temperature": round(t_r2, 2)}
    q["S18"] = {"flow": round(cond, 1)}
    for k, v in {"Q1": q_mod, "Q2": q_res, "Q3": q_sup, "Q4": q_reb, "Q5": q_exp_w, "Q6": q_eco, "Q7": q_cool, "Q8": q_slurry,
                 "Q9": q_reb, "E1": w_o2, "E2": w_res, "E3": w_other}.items():
        q[k] = {"duty": round(v, 1)}
    # recoveries and conversions typed into process/*.yaml
    typed = {
        "SOOT": d["soot"] / d["el"]["C"], "METH": d["ch4"] / d["el"]["C"],
        "scrubber H2O to soot water": slurry / MW["H2O"] / (g["H2O"] + cond / MW["H2O"]),
        "separator H2O to condensate": cond / MW["H2O"] / hyd["H2O"],
        "cake H2O of soot water": cake_w / slurry, "AGR H2O to acid gas": acid["H2O"] / cold["H2O"]}

    # ---- report
    tot = sum(g.values())
    print(f"\ndesign: residue {RES_KG:.0f} kg/h (LHV {d['lhv'] / 1000:.2f} MJ/kg ash-free), O2 stream {d['o2_kg']:.1f} kg/h = {d['o2_kg'] / RES_KG:.4f} kg/kg, steam {d['steam']:.0f} kg/h")
    print(f"gasifier outlet {T_GAS:.0f} K, {tot:.1f} kmol/h; mol%: " + ", ".join(f"{c} {v / tot * 100:.3f}" for c, v in g.items()))
    print(f"  energy residual {d['resid']:.2f} kW of {d['oil'] * d['lhv'] / 3600:.0f} kW residue LHV; heat loss {d['q_loss']:.0f} kW; K shift {keq(WGS, T_GAS + APPROACH):.4f}, K COS {keq(COSH, T_GAS + APPROACH):.2f}")
    ych4 = (g["CO"] * g["H2"] ** 3 / g["H2O"] / keq(SMR, T_GAS)) * (6500 / 100 / tot) ** 2
    print(f"  CH4 at reforming equilibrium would be {ych4 / tot * 100:.3f} mol%; dry vol%: " + ", ".join(f"{c} {v / (tot - g['H2O']) * 100:.2f}" for c, v in g.items() if c != "H2O"))
    print(f"heat: boiler {q_whb:.0f}, economiser {q_eco:.0f}, moderator steam {q_mod:.0f}, residue preheat {q_res:.0f}, superheat {q_sup:.0f}, reboiler {q_reb:.0f}, exported {q_hps:.0f} kW = {hps_kg:.0f} kg/h")
    print(f"scrubber {t_scr:.2f} K, wash water {cond:.1f}, soot water {slurry:.1f} kg/h ({solids / slurry * 100:.2f} wt% solids), effluent {slurry - cake_w:.1f}, cake {cake_w + solids:.1f}")
    print(f"COS {wet['COS'] * 60.07:.2f} -> {hyd['COS'] * 60.07:.4f} kg/h at {t_scr + T_SUP:.1f} K; cooler {q_cool:.0f} kW")
    na = sum(acid.values())
    print(f"acid gas {sum(acid[c] * MW[c] for c in acid):.1f} kg/h: " + ", ".join(f"{c} {v / na * 100:.1f} mol%" for c, v in acid.items()))
    ns = sum(syn.values())
    print(f"syngas {syn_kg:.1f} kg/h, {ns:.1f} kmol/h; mol%: " + ", ".join(f"{c} {v / ns * 100:.4f}" for c, v in syn.items()))
    print(f"  H2/CO {syn['H2'] / syn['CO']:.3f}; H2+CO {(syn['H2'] + syn['CO']) * 22.414:.0f} Nm3/h = {(syn['H2'] + syn['CO']) * 22.414 / RES_KG * 1000:.0f} Nm3/t residue; LHV {lhv_gas(syn) * 3.6 / syn_kg:.3f} MJ/kg")
    cge = lhv_gas(syn) / (d["oil"] * d["lhv"] / 3600)
    raw = {c: v for c, v in g.items() if c not in ("H2S", "COS")}
    print(f"  cold gas efficiency {cge * 100:.2f} % (LHV; H2, CO and CH4 of the product over the residue; raw gas without its sulfur {lhv_gas(raw) / (d['oil'] * d['lhv'] / 3600) * 100:.2f} %)")
    print(f"  per kg syngas: residue {RES_KG / syn_kg:.4f}, O2 stream {d['o2_kg'] / syn_kg:.4f}, steam export {q_hps / syn_kg:.4f} kWh; syngas {syn_kg / RES_KG:.4f} kg/kg residue; O2 {X_O2 * d['n_ox'] * 22.414 / ((syn['H2'] + syn['CO']) * 22.414) * 1000:.0f} Nm3 per 1000 Nm3 H2+CO")
    print(f"power: O2 compressor {w_o2:.1f}, residue pump {w_res:.1f}, other {w_other:.1f} (feed water pumps {w_bfw:.1f}) kW")
    print("typed: " + ", ".join(f"{k} {v:.8f}" for k, v in typed.items()))
    print("cited: " + json.dumps(q))

    # ---- closure over the plant
    ins = [{"RES": d["n_res"], "ASH": ash / MW["ASH"]}, {"O2": X_O2 * d["n_ox"], "AR": (1 - X_O2) * d["n_ox"]}, {"H2O": d["n_st"]}]
    outs = [syn, acid, {"H2O": slurry / MW["H2O"], "C": d["soot"], "ASH": ash / MW["ASH"]}]
    # water taken in and given up inside the loop closes by construction of `cond`

    def el(ms: list[dict]) -> dict[str, float]:
        e: dict[str, float] = {}
        for m in ms:
            for c, v in m.items():
                for a, k in ATOMS[c].items():
                    e[a] = e.get(a, 0.0) + k * v
        return e
    a, b = el(ins), el(outs)
    print("element closure (kmol/h in/out): " + ", ".join(f"{k} {a[k]:.3f}/{b.get(k, 0):.3f}" for k in a))
    mi, mo = (sum(v * MW[c] for m in x for c, v in m.items()) for x in (ins, outs))
    print(f"mass in {mi:.2f}, out {mo:.2f} kg/h")

    print("\nsensitivity (O2 kg/kg residue, H2/CO, H2+CO Nm3/t residue of the raw gas):")
    for label, kw in {"design": {}, "1200 C": dict(t_gas=1473.15, approach=0.0), "1400 C": dict(t_gas=1673.15, approach=T_EQ - 1673.15), "steam 0.30": dict(steam_ratio=0.3),
                      "steam 0.50": dict(steam_ratio=0.5), "soot 1.7 wt%": dict(soot_w=0.017), "approach 0 K": dict(approach=0.0), "approach -150 K": dict(approach=-150.0),
                      "heat loss 2.5 %": dict(loss=0.025)}.items():
        x = design(**kw)
        print(f"  {label}: {x['o2_kg'] / RES_KG:.3f}, {x['g']['H2'] / x['g']['CO']:.3f}, {(x['g']['H2'] + x['g']['CO']) * 22.414 / RES_KG * 1000:.0f}")

    out_file = os.environ.get("BALANCE_OUTPUT")
    if out_file:
        Path(out_file).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py", "cases": {"design": q}}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
