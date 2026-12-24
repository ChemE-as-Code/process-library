"""Temperatures, duties and power of ethylene-odh-1 (DESIGN.md D-010).

Run with `cheme run scripts/balance.py` from the process folder (about 20 s). It reads the flows and
compositions that `cheme process propagate --fill` wrote into process/flowsheet.yaml and the
ideal-gas data of process/materials.yaml and prints, for the values the flowsheet gives as
`assumed` with the source "scripts/balance.py":

- the temperatures of the adiabatic mixers (S2, S7, S48), of the heat exchangers' hot outlets (S9, S18), of
  the adiabatic raw gas treatment (S16, S17) and the bubble and dew points of the cold section
  (S30, S32 to S36);
- every duty and power but Q2 (R101) and Q20 (F401), which are core's conversion-step duties and
  which `cheme process propagate` writes.

It also prints, as checks the flowsheet and DESIGN.md cite (not stream values, so the
balance-output contract does not carry them): the water recoveries of T201, V301 and V202 that
leave the gas saturated; the ethylene in the demethaniser overhead in equilibrium at 173 K; the
minimum reflux and stages of the C2 splitter; the heat of the reactor from the formation
enthalpies against Q2; the element balances of the plant; its first-law balance; the oxygen
content along the plant, and in the demethaniser overhead if R-201 is inactive (D-014); the boiler
feed water of the exported steam from the IAPWS-95 enthalpies (D-011).

Properties: ideal-gas enthalpies for the reactor, treatment, compressor and steam side
(materials.yaml); heats of vaporisation from the CRC table of `chemicals` 1.5.2 with Watson's
correlation; the cold section on the Peng-Robinson equation of `thermo` 0.6.1 with ChemSep's
binary parameters, zero where the table has none (the pairs of CO, oxygen and argon among others).
Shortcut estimates for a concept study: no property package of core covers this mixture (L-1).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals import Tc
from chemicals.iapws import iapws95_Psat, iapws95_properties, iapws95_Tsat
from chemicals.phase_change import Hvap_data_CRC
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX
from thermo.interaction_parameters import IPDB

ROOT = Path(__file__).resolve().parents[1]
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15
TA = 313.15      # K, everything cooled with cooling water

MAT = {c["id"]: c for c in yaml.safe_load((ROOT / "process" / "materials.yaml").read_text())["components"]}
FS = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text())
STREAMS = {s["id"]: s for s in FS["streams"]}
LATENT = ("H2O", "ACOH", "ETAC")
# liquid heat capacities, kJ/(kmol K): chemicals 1.5.2, CRC_standard_data 'Cpl' (298 K)
CPL = {"H2O": 75.3, "ACOH": 123.3, "ETAC": 170.7}

# ASSUMED design values (DESIGN.md D-006 to D-010)
ETA_COMP = 0.78          # isentropic efficiency
ETA_DRIVE = 0.95         # motor and gear
COP_FRACTION = 0.60      # of the Carnot COP
REFLUX_T302 = 0.5
STRIP_T303 = 0.08        # kg stripping steam per kg of feed
AMINE_GJ_PER_T = 4.0     # reboiler heat per t of CO2
DRYER_FACTOR = 5.0       # regeneration heat over the heat of vaporisation of the water
BOILUP_T401 = 0.20       # kmol vapour per kmol of demethaniser feed
REFLUX_T402 = 6.1        # 1.15 times the minimum of DWSIM's shortcut column, 5.30 (D-009, D-012)
APPROACH = 10.0          # K, refrigerant to process
T_TOP_T401 = 173.15
P_STEAM = 4000.0         # kPa(a), the exported HP steam, saturated (D-011)
T_FEEDWATER = 378.15     # K, deaerated boiler feed water, the library's default (docs/system-model.md)
T_INTER_T401 = 240.15    # demethaniser vapour condensed by propylene down to here


def state(sid: str) -> dict:
    return STREAMS[sid]["state"]["design"]


def temp(sid: str) -> float:
    return state(sid)["temperature"]["value"]


def kmol(sid: str) -> dict[str, float]:
    st = state(sid)
    comp = st["composition"]
    if comp["basis"] == "mass_fraction":
        return {c: st["flow"]["value"] * v / MAT[c]["molar_mass"] for c, v in comp["values"].items() if v}
    mw = sum(v * MAT[c]["molar_mass"] for c, v in comp["values"].items())
    return {c: v * st["flow"]["value"] / mw for c, v in comp["values"].items() if v}


def h_ig(c: str, t: float) -> float:
    """Sensible ideal-gas enthalpy from 298.15 K, kJ/kmol."""
    a = MAT[c]["ideal_gas"]["cp_R"]
    return R * sum(k / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i, k in enumerate(a))


def sensible(n: dict[str, float], t: float) -> float:
    return sum(v * h_ig(c, t) for c, v in n.items() if "ideal_gas" in MAT[c])


def formation(n: dict[str, float]) -> float:
    return sum(v * MAT[c]["ideal_gas"]["dHf_298"] for c, v in n.items() if "ideal_gas" in MAT[c])


def hvap(c: str, t: float) -> float:
    cas = MAT[c]["cas"]
    tb, h = (float(Hvap_data_CRC.loc[cas][k]) for k in ("Tb", "HvapTb"))
    tc = Tc(cas)
    return h * ((1 - t / tc) / (1 - tb / tc)) ** 0.38


def solve(f, lo: float, hi: float) -> float:
    """Root of an increasing function by bisection."""
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)
    return 0.5 * (lo + hi)


def temperature_of(n: dict[str, float], h: float) -> float:
    return solve(lambda t: sensible(n, t) - h, 150.0, 1200.0)


def saturation(n: dict[str, float], p_kpa: float) -> float:
    """Fraction of the water that condenses so that the gas leaves saturated at 313.15 K."""
    y = iapws95_Psat(TA) / (p_kpa * 1000.0)
    dry = sum(v for c, v in n.items() if c not in LATENT)
    return 1.0 - y / (1.0 - y) * dry / n["H2O"]


def compression(n: dict[str, float], t_in: float, p_in: float, p_out: float, stages: int):
    """Shaft power (kW) and stage outlet temperature: ideal gas, equal ratios, intercooled to t_in."""
    total = sum(n.values())
    cp = (sensible(n, t_in + 45) - sensible(n, t_in - 5)) / 50.0 / total
    rise = t_in * ((p_out / p_in) ** (R / cp / stages) - 1.0) / ETA_COMP
    return stages * total * cp * rise / 3600.0, t_in + rise


class Cold:
    """Peng-Robinson flashes of a cold-section mixture (thermo, ChemSep kij)."""

    def __init__(self, n: dict[str, float]):
        self.n = {c: v for c, v in n.items() if v > 1e-6}
        self.total = sum(self.n.values())
        self.zs = [v / self.total for v in self.n.values()]
        consts, props = ChemicalConstantsPackage.from_IDs([MAT[c]["cas"] for c in self.n])
        kij = IPDB.get_ip_asymmetric_matrix("ChemSep PR", consts.CASs, "kij")
        kw = dict(Tcs=consts.Tcs, Pcs=consts.Pcs, omegas=consts.omegas, kijs=kij)
        self.flash = FlashVL(consts, props, liquid=CEOSLiquid(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases),
                             gas=CEOSGas(PRMIX, kw, HeatCapacityGases=props.HeatCapacityGases))

    def at(self, p_kpa: float, **spec):
        return self.flash.flash(P=p_kpa * 1000.0, zs=self.zs, **spec)

    def duty(self, res) -> float:
        """Enthalpy flow, kW (thermo's reference: ideal gas at 298.15 K, no formation enthalpy)."""
        return res.H() * self.total / 3600.0


def cop(cold: float, hot: float) -> float:
    return COP_FRACTION * cold / (hot - cold)


def main() -> dict:
    out: dict[str, dict] = {}

    def put(sid: str, key: str, value: float, digits: int = 1) -> None:
        out.setdefault(sid, {})[key] = round(value, digits)

    # --- reactor feed and heat recovery
    n2, n3, n5, n6, n7, n8 = (kmol(s) for s in ("S2", "S3", "S5", "S6", "S7", "S8"))
    t2 = temperature_of(n2, sensible(kmol("S1"), temp("S1")) + sensible(kmol("S37"), temp("S37")))
    put("S2", "temperature", t2, 2)
    q1 = (sensible(n3, temp("S3")) - sensible(n2, t2)) / 3600.0
    put("Q1", "duty", q1)
    water = kmol("S4")["H2O"]
    q3 = water * (hvap("H2O", 298.15) + h_ig("H2O", temp("S5"))) / 3600.0
    put("Q3", "duty", q3)
    t7 = temperature_of(n7, sensible(n3, temp("S3")) + sensible(n5, temp("S5")) + sensible(n6, temp("S6")))
    put("S7", "temperature", t7, 2)
    t9 = temperature_of(n8, sensible(n8, temp("S8")) - q1 * 3600.0)
    put("S9", "temperature", t9, 2)
    q_r101 = (formation(n7) + sensible(n7, t7) - formation(n8) - sensible(n8, temp("S8"))) / 3600.0

    # --- acid condensation T201
    n9, n10, n11, n51 = (kmol(s) for s in ("S9", "S10", "S11", "S51"))
    q5 = sensible(n9, t9) - sensible(n9, TA)
    q5 += sum((n11.get(c, 0.0) - n51.get(c, 0.0)) * hvap(c, TA) for c in LATENT)
    put("Q5", "duty", q5 / 3600.0)
    print("T201 water recovery to saturation:", round(saturation({**n9, "H2O": n9["H2O"] + n51["H2O"]}, 290.0), 4))
    print("V301 water recovery to saturation:", round(saturation(kmol("S12"), 2650.0), 4))
    print("V202 water recovery to saturation:", round(saturation(kmol("S19"), 2510.0), 4))

    # --- product gas compressor
    shaft, t_stage = compression(n10, TA, 290.0, 2650.0, 3)
    put("Q6", "duty", shaft / ETA_DRIVE)
    q7 = shaft / ETA_DRIVE + sum(v * hvap(c, TA) for c, v in kmol("S13").items()) / 3600.0
    put("Q7", "duty", q7)
    print("K301 stage discharge (K):", round(t_stage, 1))

    # --- raw gas treatment: feed preheated by the treated gas, both model steps adiabatic
    n14, n16, n17 = (kmol(s) for s in ("S14", "S16", "S17"))
    q4 = (sensible(n14, temp("S15")) - sensible(n14, TA)) / 3600.0
    put("Q4", "duty", q4)
    h15 = formation(n14) + sensible(n14, temp("S15"))
    t16 = temperature_of(n16, h15 - formation(n16))
    t17 = temperature_of(n17, h15 - formation(n17))
    put("S16", "temperature", t16, 2)
    put("S17", "temperature", t17, 2)
    t18 = temperature_of(n17, sensible(n17, t17) - q4 * 3600.0)
    put("S18", "temperature", t18, 2)
    q8 = sensible(n17, t18) - sensible(n17, TA) + sum(v * hvap(c, TA) for c, v in kmol("S20").items())
    put("Q8", "duty", q8 / 3600.0)
    n15 = kmol("S15")
    print("treatment: O2 in", round(100 * n15["O2"] / sum(n15.values()), 3), "mol%, molar CO:O2",
          round(n15["CO"] / n15["O2"], 2), ", temperature rise", round(t17 - temp("S15"), 1), "K")

    # --- CO2 removal and drying
    co2 = kmol("S22")["CO2"] * MAT["CO2"]["molar_mass"] / 1000.0
    q9 = AMINE_GJ_PER_T * co2 * 1e6 / 3600.0
    put("Q9", "duty", q9)
    put("Q10", "duty", q9)
    q11 = DRYER_FACTOR * kmol("S28")["H2O"] * hvap("H2O", TA) / 3600.0
    put("Q11", "duty", q11)
    put("Q26", "duty", q11)

    # --- cold section (Peng-Robinson)
    feed = Cold(kmol("S29"))
    warm = feed.at(2430.0, T=TA)
    bubble = feed.at(2400.0, VF=0)
    put("S30", "temperature", bubble.T, 2)
    ethane = Cold(kmol("S36"))
    bottoms = ethane.at(1950.0, VF=0)
    for sid in ("S34", "S35", "S36"):
        put(sid, "temperature", bottoms.T, 2)
    recycled = ethane.at(450.0, T=temp("S37"))
    boil = ethane.at(450.0, VF=0.5)
    q12 = ethane.duty(recycled) - ethane.duty(bottoms)
    put("Q12", "duty", q12)
    q13 = feed.duty(warm) - feed.duty(bubble) - q12
    put("Q13", "duty", q13)
    print("recycle ethane boils at", round(boil.T, 1), "K at 450 kPa(a)")

    # demethaniser: the vapour above the feed is the boil-up; it holds the overhead's light gases and
    # is condensed by propylene to 240 K and by ethylene refrigerant to 173 K
    n31, n30, n32 = kmol("S31"), kmol("S30"), kmol("S32")
    f = sum(n30.values())
    light = {c: v for c, v in n31.items() if c not in ("C2H4", "C2H6")}

    def slip(x: float) -> float:
        return Cold({**light, "C2H4": x * sum(light.values())}).at(2380.0, VF=1).T - T_TOP_T401

    ratio = solve(slip, 0.005, 1.0)
    print("T401 ethylene lost at 173 K, fraction of its feed:",
          round(ratio * sum(light.values()) / n30["C2H4"], 5), "; mol% in the overhead", round(100 * ratio / (1 + ratio), 2))
    bot = Cold(n32)
    b32 = bot.at(2400.0, VF=0)
    put("S32", "temperature", b32.T, 2)
    vapour = Cold({**n31, "C2H4": n31["C2H4"] + BOILUP_T401 * f})
    v_top = vapour.at(2390.0, VF=1)
    mid = vapour.at(2390.0, T=T_INTER_T401)
    end = vapour.at(2380.0, T=T_TOP_T401)
    q14a = vapour.duty(v_top) - vapour.duty(mid)
    q14b = vapour.duty(mid) - vapour.duty(end)
    q14 = q14a + q14b
    put("Q14", "duty", q14)
    over = Cold(n31)
    h31 = over.duty(over.at(2380.0, T=T_TOP_T401))
    q15 = h31 + bot.duty(b32) + q14 - feed.duty(bubble)
    put("Q15", "duty", q15)

    # C2 splitter: Underwood for the binary ethylene-ethane, saturated liquid feed
    n33, n34 = kmol("S33"), kmol("S34")
    c2 = Cold({c: n32[c] for c in ("C2H4", "C2H6")}).at(1925.0, VF=0)
    k = [y / x for y, x in zip(c2.gas.zs, c2.liquid0.zs)]
    alpha = k[0] / k[1]
    zf, xd = n32["C2H4"] / (n32["C2H4"] + n32["C2H6"]), n33["C2H4"] / sum(n33.values())
    xb = n34["C2H4"] / sum(n34.values())
    r_min = (xd / zf - alpha * (1 - xd) / (1 - zf)) / (alpha - 1)
    stages = math.log(xd / (1 - xd) * (1 - xb) / xb) / math.log(alpha)
    top = Cold(n33)
    dew, bub = top.at(1900.0, VF=1), top.at(1900.0, VF=0)
    put("S33", "temperature", dew.T, 2)
    q16 = REFLUX_T402 * (top.duty(dew) - top.duty(bub))
    put("Q16", "duty", q16)
    bott = Cold(n34)
    q17 = top.duty(dew) + bott.duty(bott.at(1950.0, VF=0)) + q16 - bot.duty(b32)
    put("Q17", "duty", q17)
    print("T402 relative volatility", round(alpha, 3), "minimum reflux (Underwood, binary)", round(r_min, 2), "reflux",
          REFLUX_T402, "minimum stages", round(stages, 1))

    # --- refrigeration: every load lifted to the reboiler level, the reboilers taking heat there,
    # the rest lifted on to cooling water
    t_reb = bottoms.T + APPROACH
    loads = [(q13, bubble.T - APPROACH), (q14a, T_INTER_T401 - APPROACH), (q14b, T_TOP_T401 - APPROACH),
             (q16, bub.T - APPROACH)]
    lift1 = sum(q / cop(t, t_reb) for q, t in loads)
    heat = sum(q for q, _ in loads) + lift1 - q15 - q17
    lift2 = heat / cop(t_reb, TA)
    drive = (lift1 + lift2) / ETA_DRIVE
    put("Q18", "duty", drive)
    put("Q19", "duty", q13 + q14 + q16 + drive - q15 - q17)
    print("refrigeration levels (K), load (kW):", [(round(t, 1), round(q)) for q, t in loads], "reboilers at", round(t_reb, 1))

    # --- acid recovery
    def liquid(n: dict[str, float], t: float) -> float:
        return sum(v * CPL[c] * (t - T0) for c, v in n.items())

    n42, n44, n45 = kmol("S42"), kmol("S44"), kmol("S45")
    q21 = (1 + REFLUX_T302) * sum(v * hvap(c, 345.0) for c, v in n44.items())
    q21 += liquid(n44, 345.0) + liquid(n45, 391.0) - liquid(n42, temp("S42"))
    put("Q21", "duty", q21 / 3600.0)
    put("Q22", "duty", (q21 + liquid(n42, temp("S42")) - liquid(n44, TA) - liquid(n45, TA)) / 3600.0)
    parts = ("S20", "S28", "S43", "S47")
    n48 = kmol("S48")
    h48 = sum(liquid(kmol(s), temp(s)) for s in parts)
    t48 = T0 + h48 / sum(v * CPL[c] for c, v in n48.items())
    put("S48", "temperature", t48, 2)
    feed48 = state("S48")["flow"]["value"]
    q23 = STRIP_T303 * feed48 * hvap("H2O", 373.12) / MAT["H2O"]["molar_mass"] + APPROACH * sum(v * CPL[c] for c, v in n48.items())
    put("Q23", "duty", q23 / 3600.0)
    put("Q24", "duty", (q23 + h48 - liquid(kmol("S49"), TA) - liquid(kmol("S50"), TA)) / 3600.0)

    # --- steam system
    q2, q20 = (state(q)["duty"]["value"] for q in ("Q2", "Q20"))
    put("Q25", "duty", q2 + q20 - q3 - q9 - q11 - (q21 + q23) / 3600.0)

    for sid, val in out.items():
        print(sid, val)
    checks(out, q_r101, q2)
    return out


def feedwater_enthalpies() -> tuple[float, float]:
    """Enthalpy (kJ/kg, IAPWS-95) of the saturated export steam and of its feed water at the steam's pressure."""
    p = P_STEAM * 1000.0
    t_sat = iapws95_Tsat(p)
    return iapws95_properties(t_sat + 1e-6, p)[3] / 1000.0, iapws95_properties(T_FEEDWATER, p)[3] / 1000.0


def checks(out: dict, q_r101: float, q2: float) -> None:
    print("check: R101 heat from formation enthalpies", round(q_r101, 1), "kW, flowsheet Q2", q2,
          "kW, deviation", f"{100 * (q2 / q_r101 - 1):.4f} %")
    atoms = {"C2H6": (2, 6, 0), "C2H4": (2, 4, 0), "C2H2": (2, 2, 0), "ACOH": (2, 4, 2), "CH4": (1, 4, 0),
             "CO": (1, 0, 1), "CO2": (1, 0, 2), "O2": (0, 0, 2), "H2O": (0, 2, 1), "ETAC": (4, 8, 2),
             "NAOH": (0, 1, 1), "NA2CO3": (1, 0, 3)}
    feeds, products = ("S1", "S4", "S6", "S24", "S39", "S53"), ("S22", "S26", "S33", "S40", "S45", "S52")
    mass = [sum(state(s)["flow"]["value"] for s in group) for group in (feeds, products)]
    print("check: total mass in", round(mass[0], 1), "out", round(mass[1], 1), f"({100 * (mass[1] / mass[0] - 1):.4f} %)")
    for i, name in enumerate("CHO"):
        inn, ou = (sum(v * atoms.get(c, (0, 0, 0))[i] for s in group for c, v in kmol(s).items()) for group in (feeds, products))
        print(f"check: {name} in {inn:.2f} out {ou:.2f} kmol/h ({100 * (ou / inn - 1):.4f} %)")
    liquids = {"S4", "S45", "S52", "S53"}
    enthalpy = []
    for group in (feeds, products):
        total = 0.0
        for s in group:
            if s in ("S24", "S26"):
                continue  # caustic loop: no energy data
            n, t = kmol(s), out.get(s, {}).get("temperature", temp(s))
            total += formation(n) + sensible(n, t) - (sum(v * hvap(c, t) for c, v in n.items()) if s in liquids else 0.0)
        enthalpy.append(total / 3.6e6)
    into, away = out["Q6"]["duty"] + out["Q18"]["duty"], sum(out[q]["duty"] for q in ("Q5", "Q7", "Q8", "Q10", "Q19", "Q22", "Q24", "Q25", "Q26"))
    gap = enthalpy[0] + into / 1e3 - enthalpy[1] - away / 1e3
    print("check: first law (MW): feeds", round(enthalpy[0], 1), "+ power", round(into / 1e3, 1), "- products", round(enthalpy[1], 1),
          "- cooling water and steam", round(away / 1e3, 1), "=", round(gap, 2))
    for s, name in (("S7", "reactor feed"), ("S8", "reactor effluent"), ("S10", "gas after T201"), ("S21", "treated gas"), ("S31", "demethaniser overhead"), ("S33", "ethylene")):
        n = kmol(s)
        total = sum(n.values())
        print(f"O2 in {name}: {1e6 * n.get('O2', 0) / total:.4g} ppm(mol);",
              ", ".join(f"{c} {1e6 * n[c] / total:.3g}" for c in ("C2H4", "C2H6", "C2H2", "CO2", "CH4", "CO") if c in n))
    raw, treated, top = kmol("S15"), kmol("S17"), kmol("S31")
    top_total = sum(top.values())
    for slip in (0.1, 0.4, 1.0):  # share of R-201's oxygen conversion lost; the unburnt CO goes overhead too
        o2 = top["O2"] + slip * (raw["O2"] - treated["O2"])
        extra = slip * (raw["O2"] - treated["O2"] + raw["CO"] - treated["CO"])
        print(f"upset: {100 * slip:.0f} % of R-201's oxygen conversion lost: O2 in demethaniser overhead {100 * o2 / (top_total + extra):.1f} mol%")
    steam, water = feedwater_enthalpies()
    per_mwh = 3600.0 / (steam - water)
    print(f"check: boiler feed water of the exported steam: h steam {steam:.1f}, h feed water {water:.1f} kJ/kg, {per_mwh:.3f} t/MWh,",
          f"{per_mwh * out['Q25']['duty'] / 1000:.1f} t/h, {per_mwh * out['Q25']['duty'] / state('S33')['flow']['value']:.2f} kg per kg ethylene")
    n33 = kmol("S33")
    per = state("S33")["flow"]["value"]
    process, fired = kmol("S22")["CO2"] * 44.009, kmol("S40")["CO2"] * 44.009
    print("ethylene", round(100 * n33["C2H4"] / sum(n33.values()), 4), "mol%; acid", round(100 * kmol("S45")["ACOH"] * 60.052 / state("S45")["flow"]["value"], 3), "wt%",
          f"; ethane {state('S1')['flow']['value'] / per:.4f}, oxygen {state('S6')['flow']['value'] / per:.4f}, acid {state('S45')['flow']['value'] / per:.4f} kg/kg;",
          f"power {(out['Q6']['duty'] + out['Q18']['duty']) / per * 1000:.1f} kWh/t; process CO2 {process:.0f}, fired CO2 {fired:.0f} kg/h",
          f"({1000 * process / per:.1f}, {1000 * fired / per:.1f} kg/t)")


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
    write_balance_output({"design": main()})
