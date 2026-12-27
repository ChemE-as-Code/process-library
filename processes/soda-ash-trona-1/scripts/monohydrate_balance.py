"""Heat and material balance of the trona monohydrate process (soda-ash-trona-1), concept stage.

An independent sequential balance. Core has no electrolyte model of Na2CO3-H2O (its electrolyte
support covers aqueous NaCl) and its furnace route refuses trona, so this script supplies every
stream and duty of process/flowsheet.yaml, which carries them as ASSUMED with this script as
their source. Each parameter below names its source or says ASSUMED; DESIGN.md D-002 to D-008
and D-013 give the reasons. Enthalpies are formation enthalpies plus constant heat capacities, so that the
heats of decomposition, dissolution, crystallisation and dehydration are inside one balance.

Run: cheme run scripts/monohydrate_balance.py            the balances and figures per t
     cheme run scripts/monohydrate_balance.py --write    also rewrites the streams of
                                                         process/flowsheet.yaml (below `streams:`)
Standard library only.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

SRC = "scripts/monohydrate_balance.py"
T0 = 298.15

# kg/kmol, IUPAC 2021 abridged atomic weights
AW = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Si": 28.085,
      "S": 32.06, "Cl": 35.45}
ELEMENTS = {
    "TRONA": {"Na": 3, "C": 2, "H": 5, "O": 8},     # Na2CO3.NaHCO3.2H2O
    "NA2CO3": {"Na": 2, "C": 1, "O": 3},            # solid, anhydrous
    "NA2CO3_L": {"Na": 2, "C": 1, "O": 3},          # dissolved
    "MONO": {"Na": 2, "C": 1, "H": 2, "O": 4},      # Na2CO3.H2O crystal
    "NACL": {"Na": 1, "Cl": 1}, "NA2SO4": {"Na": 2, "S": 1, "O": 4},
    "INSOL": {"Si": 1, "O": 2},                     # insolubles written as SiO2 (D-003)
    "H2O": {"H": 2, "O": 1}, "CH4": {"C": 1, "H": 4}, "O2": {"O": 2}, "N2": {"N": 2},
    "CO2P": {"C": 1, "O": 2}, "CO2F": {"C": 1, "O": 2},  # process and fuel CO2 kept apart
}
MW = {k: sum(AW[e] * n for e, n in v.items()) for k, v in ELEMENTS.items()}

# --- basis (D-002) ---------------------------------------------------------------------------
PRODUCT = 100000.0      # kg/h dense soda ash (ASSUMED)
P_SECTOR = 111.1        # kWh/t, for comparison only, used in no stream: US potash, soda ash and
                        # borate industry, purchased electricity over production, mean of 1992
                        # (1600 GWh, 13.4 M short tons) and 1997 (1300 GWh, 15.8 M short tons),
                        # DOE mining profile Table 3-1; mines and other products included (D-013)

# --- ore (D-003), mass fractions -------------------------------------------------------------
ORE = {"TRONA": 0.925,  # middle of the 90-95 % of US 4,160,812 A
       "NACL": 0.0009, "NA2SO4": 0.0002}            # typical analysis of US 3,975,499 A
ORE["INSOL"] = 1.0 - sum(ORE.values())              # the rest: shale, iron oxide, organics

# --- calcination (D-004) ---------------------------------------------------------------------
T_ASH = 448.15          # K, 175 C (US 3,975,499 A example; US 4,160,812 A: 150-200 C)
T_GAS = 473.15          # K, calciner off-gas (ASSUMED)
AIR_RATIO = 1.30        # combustion air over stoichiometric (ASSUMED)
O2_AIR = 0.2314         # mass fraction of O2 in dry air, the argon counted with N2
LOSS_KILN = 0.05        # shell loss over the fuel's LHV (ASSUMED)
DUST_RAW = 90.0         # kg/t product, uncontrolled rotary ore calciner, AP-42 Table 8.12-3
DUST_KILN = 0.12        # kg/t product, controlled, total PM, AP-42 Table 8.12-1
DUST_DRYER = 0.25       # kg/t product, rotary soda ash dryer, controlled, total PM, same table

# --- dissolution and insolubles (D-005) ------------------------------------------------------
W_LIQUOR = 0.30         # Na2CO3 mass fraction of the liquor (US 4,160,812 A, US 3,975,499 A)
T_DISS = 363.15         # K, 90 C, the middle of the 85-95 C of US 4,299,799 A
UF_SOLIDS = 0.35        # solids of the clarifier underflow (ASSUMED)
TAIL_SOLIDS = 0.40      # solids of the washed tailings (ASSUMED)

# --- crystallisation (D-006, D-007) ----------------------------------------------------------
W_ML = 0.314            # Na2CO3/(Na2CO3 + H2O) of the mother liquor, US 10,059,600 B2 (at the
                        # 107 C transition; the solubility changes little with temperature)
ML_SHARE = 0.30         # soda in the separated mother liquor / soda in the fresh liquor
                        # (US 4,160,812 A: up to 30 %)
C_FEED, C_LIMIT = 50e-6, 5000e-6  # organic carbon: 50 ppm of the carbon-treated liquor and
                        # 5000 ppm on Na2CO3 as the limit in the crystallizers (US 3,975,499 A,
                        # US 4,160,812 A)
PURGE = C_FEED / W_LIQUOR / C_LIMIT                 # share of the soda purged
CAKE_LIQ = 0.05         # mother liquor in the centrifuge cake (ASSUMED)
T_EFF = (373.15, 348.15, 323.15)  # K, the three effects (US 4,160,812 A: 100, 75, 50 C)
BPE = 4.0               # K boiling-point elevation (US 3,975,499 A: boils at 104 C at 1 atm)
LOSS_EVAP = 0.03        # heat loss of each effect over the heat supplied to it (ASSUMED)

# --- drying (D-008) --------------------------------------------------------------------------
T_PROD, T_VAP = 423.15, 393.15    # K, dense ash and dryer vapour (ASSUMED)
LOSS_DRYER = 0.05       # over the steam heat (ASSUMED)
ETA_BOILER = 0.85       # only for the fuel-equivalent total compared with the literature (ASSUMED)

# --- electric loads (D-013), at the motor terminals; ASSUMED unless a source is named ---------
G, R_GAS, P_ATM = 9.80665, 8.314463, 101.325        # m/s2, kJ/(kmol K), kPa
ETA_FAN = 0.65          # fan and motor together, EPA cost manual eq. 3.46
DP_FAN = {"air": 2.5, "gas": 3.0, "dryer": 2.5}     # kPa. gas: 1.12 kPa of ducts and precipitator
                        # (4.48 in. H2O, EPA cost manual 3.4.5.5), the rest cyclones and kiln
ACFM = 0.3048**3 / 60   # m3/s
ESP_AREA = 35144.0 / (50000 * ACFM)  # ft2 of plate per m3/s, worked example of the EPA manual
ESP_POWER = 1.94e-3     # kW/ft2 of plate, rectifiers and rappers, EPA cost manual eq. 3.48
DRUM = {"kiln": (0.5, 1.15, 2.5), "dryer": (0.5, 1.0, 4.0)}  # h residence, m horizontal offset of
                        # the bed's centre of mass, rpm
ETA_DRUM = 0.85         # gear, rollers and motor
DT_CIRC, H_CIRC = 3.0, 4.0  # K rise of the magma per pass through an effect's heater, m head
ETA_CIRC, ETA_PUMP, ETA_MOTOR = 0.75, 0.70, 0.95
HEAD = {"slurry": 20, "weak": 20, "under": 20, "clear": 50, "tail": 40, "cond": 30, "mag": 25,
        "recycle": 25, "purge": 25}  # m; `clear` through the carbon beds and the filter. The
                        # make-up water arrives at 300 kPa(a) and needs no pump
AIR_LEAK, P_VAC, T_VAC, ETA_VAC = 200.0, 9.0, 313.15, 0.35  # kg/h of air, kPa(a), K, isothermal
                        # efficiency of the liquid-ring pump with its motor
E_CENTRIFUGE = 3.0      # kWh/t of cake
AGITATION, RHO_SLURRY, TAU_DISS = 0.5, 1300.0, 0.5  # kW/m3, kg/m3, h in the dissolver
RAKES = 30.0            # kW, clarifier and thickener together
LIFT = {"ore": 40, "ash": 20, "cake": 15, "product": 30, "dust_return": 20}  # m of conveying
ETA_CONVEYOR = 0.50
AUXILIARY = 0.10        # over the loads above: instrument air, lighting, controls, building
                        # ventilation, transformer losses

# --- enthalpies ------------------------------------------------------------------------------
# kJ/mol at 298.15 K, Robie and Hemingway (1995) USGS Bulletin 2131, first tables; dissolved
# soda as 2 Na+ + CO3-- at 1 molal standard state (ASSUMED for the concentrated liquor). NaCl,
# Na2SO4 and the insolubles undergo no counted reaction: 0.
HF = {"TRONA": -2682.1, "NA2CO3": -1129.2, "NA2CO3_L": 2 * -240.3 - 675.2, "MONO": -1429.7,
      "H2O": -285.8, "CH4": -74.8, "CO2P": -393.5, "CO2F": -393.5}
HF_STEAM = -241.8
# kJ/(kg K), constant, ASSUMED
CP = {"TRONA": 1.1, "NA2CO3": 1.15, "MONO": 1.2, "NACL": 0.88, "NA2SO4": 0.95, "INSOL": 0.90,
      "NA2CO3_L": 1.7, "H2O": 4.19, "CH4": 2.3, "O2": 0.94, "N2": 1.04, "CO2P": 0.92,
      "CO2F": 0.92}     # NA2CO3_L with H2O gives 3.4 kJ/(kg K) for the 30 % liquor
CP_STEAM = 1.90


def h(stream: dict[str, float], temp: float, vapour: bool = False) -> float:
    """Enthalpy flow in kJ/h; `vapour`: the water of the stream is vapour."""
    out = 0.0
    for c, m in stream.items():
        steam = vapour and c == "H2O"
        hf = HF_STEAM if steam else HF.get(c, 0.0)
        out += m * (hf * 1000.0 / MW[c] + (CP_STEAM if steam else CP[c]) * (temp - T0))
    return out


def total(s: dict[str, float]) -> float:
    return sum(s.values())


def add(*streams: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for s in streams:
        for c, m in s.items():
            out[c] = out.get(c, 0.0) + m
    return out


def scale(s: dict[str, float], f: float) -> dict[str, float]:
    return {c: m * f for c, m in s.items()}


def only(s: dict[str, float], *names: str) -> dict[str, float]:
    return {c: s[c] for c in names if c in s}


def elements(s: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for c, m in s.items():
        for e, n in ELEMENTS[c].items():
            out[e] = out.get(e, 0.0) + m / MW[c] * n
    return out


LIQ = ("NA2CO3_L", "NACL", "NA2SO4", "H2O")


def material(ore_kg: float) -> dict[str, dict[str, float]]:
    """The plant's streams for an ore rate, the fuel and its gases left to calciner()."""
    t = PRODUCT / 1000.0
    s: dict[str, dict[str, float]] = {"ore": scale(ORE, ore_kg)}
    n = s["ore"]["TRONA"] / MW["TRONA"]
    soda = 1.5 * n * MW["NA2CO3"]
    s["co2p"] = {"CO2P": 0.5 * n * MW["CO2P"]}
    s["h2o_ore"] = {"H2O": 2.5 * n * MW["H2O"]}
    s["raw_dust"] = {"NA2CO3": DUST_RAW * t}
    s["stack_dust"] = {"NA2CO3": DUST_KILN * t}
    s["ash"] = {"NA2CO3": soda - DUST_KILN * t, "NACL": s["ore"]["NACL"],
                "NA2SO4": s["ore"]["NA2SO4"], "INSOL": s["ore"]["INSOL"]}
    ash, ins = s["ash"], s["ash"]["INSOL"]
    # dissolver, clarifier and tailings thickener: the wash water that gives a 30 % liquor
    weak = {"NA2CO3_L": 0.0, "NACL": 0.0, "NA2SO4": 0.0, "H2O": 0.0}
    for _ in range(200):
        d = ash["NA2CO3"] + weak["NA2CO3_L"]
        salts = {k: ash[k] + weak[k] for k in ("NACL", "NA2SO4")}
        liquor = {"NA2CO3_L": d, **salts, "H2O": d / W_LIQUOR - d - sum(salts.values())}
        under = scale(liquor, ins * (1 - UF_SOLIDS) / UF_SOLIDS / total(liquor))
        tail_liq = ins * (1 - TAIL_SOLIDS) / TAIL_SOLIDS
        water = liquor["H2O"] - under["H2O"] + tail_liq  # first guess of the wash water
        for _ in range(100):  # one mixing stage: tailings liquor and overflow of one composition
            mix = add(under, {"H2O": water})
            tail = scale(mix, tail_liq / total(mix))
            over = add(mix, scale(tail, -1))
            water += liquor["H2O"] - over["H2O"]
        done = abs(over["NA2CO3_L"] - weak["NA2CO3_L"]) < 1e-9
        weak = over
        if done:
            break
    s.update(weak=weak, slurry=add(liquor, {"INSOL": ins}), under=add(under, {"INSOL": ins}),
             tail=add(tail, {"INSOL": ins}), clear=add(liquor, scale(under, -1)))
    wash = water
    # crystallizer loop at steady state
    fresh = s["clear"]
    x = W_ML / (1 - W_ML)                       # kg Na2CO3 per kg water in the mother liquor
    purge_w = PURGE * fresh["NA2CO3_L"] / x
    ml_w = ML_SHARE * fresh["NA2CO3_L"] / x     # water of the separated mother liquor
    cake_w = 0.05 * fresh["NA2CO3_L"]
    for _ in range(200):
        r = {k: fresh[k] / (purge_w + cake_w) for k in ("NACL", "NA2SO4")}  # per kg water
        unit = {"NA2CO3_L": x, **r, "H2O": 1.0}
        crystal_soda = fresh["NA2CO3_L"] - (purge_w + cake_w) * x
        mono = crystal_soda * MW["MONO"] / MW["NA2CO3"]
        new = mono * CAKE_LIQ / (1 - CAKE_LIQ) / total(unit)
        if abs(new - cake_w) < 1e-10:
            break
        cake_w = new
    s["cake"] = add({"MONO": mono}, scale(unit, cake_w))
    s["ml"] = scale(unit, ml_w)
    s["purge"] = scale(unit, purge_w)
    s["recycle"] = scale(unit, ml_w - purge_w)
    s["mag"] = add(s["cake"], s["ml"])
    crystal_w = mono - crystal_soda
    s["cond"] = {"H2O": fresh["H2O"] - purge_w - cake_w - crystal_w}
    s["pw"] = {"H2O": wash - s["cond"]["H2O"]}
    # dryer
    s["dryer_dust"] = {"NA2CO3": DUST_DRYER * t}
    s["product"] = {"NA2CO3": crystal_soda + s["cake"]["NA2CO3_L"] - DUST_DRYER * t,
                    "NACL": s["cake"]["NACL"], "NA2SO4": s["cake"]["NA2SO4"]}
    s["dryer_vent"] = add({"H2O": cake_w + crystal_w}, s["dryer_dust"])
    return s


def calciner(s: dict[str, dict[str, float]]) -> float:
    """Fuel (kg CH4/h) that closes the calciner's enthalpy balance; adds fuel, air and gas."""
    lhv = -(HF["CO2F"] + 2 * HF_STEAM - HF["CH4"]) * 1000.0 / MW["CH4"]  # kJ/kg

    def streams(f: float):
        o2 = 2 * f / MW["CH4"] * MW["O2"]
        air = {"O2": o2 * AIR_RATIO, "N2": o2 * AIR_RATIO * (1 - O2_AIR) / O2_AIR}
        gas = add(s["co2p"], s["h2o_ore"],
                  {"CO2F": f / MW["CH4"] * MW["CO2F"], "H2O": 2 * f / MW["CH4"] * MW["H2O"],
                   "O2": air["O2"] - o2, "N2": air["N2"]})
        return {"CH4": f}, air, gas

    def residual(f: float) -> float:
        fuel, air, gas = streams(f)
        heat_in = h(s["ore"], T0) + h(fuel, T0) + h(air, T0)
        out = h(s["ash"], T_ASH) + h(add(gas, s["stack_dust"]), T_GAS, True)
        return heat_in - out - LOSS_KILN * f * lhv

    lo, hi = 0.0, 1e6
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if residual(mid) < 0 else (lo, mid)
    s["fuel"], s["air"], gas = streams(hi)
    s["stack"] = add(gas, s["stack_dust"])
    s["raw_gas"] = add(gas, s["raw_dust"])
    s["dust_return"] = add(s["raw_dust"], scale(s["stack_dust"], -1))
    return lhv


def solve():
    ore = 1.6 * PRODUCT
    for _ in range(100):
        s = material(ore)
        err = total(s["product"]) / PRODUCT
        ore /= err
        if abs(err - 1) < 1e-13:
            break
    lhv = calciner(s)
    d: dict[str, float] = {"lhv": lhv, "loss_kiln": LOSS_KILN * s["fuel"]["CH4"] * lhv / 3600}
    temp: dict[str, float] = {}

    # three effects in parallel feed: every effect takes the same mix of fresh and recycled
    # liquor (ASSUMED), so its evaporation follows its share f_i of that feed
    feed = add(s["clear"], s["recycle"])
    v = s["cond"]["H2O"]
    slurry = s["mag"]
    sat = [t - BPE for t in T_EFF]

    def chain(q1: float, h_feed: float):
        q, shares = q1, []
        for t, ts in zip(T_EFF, sat, strict=True):
            # heat per unit of feed share: slurry and vapour out less the feed in
            need = h(slurry, t) + h({"H2O": v}, t, True) - h_feed
            f = q * (1 - LOSS_EVAP) / need
            shares.append(f)
            q = f * (h({"H2O": v}, t, True) - h({"H2O": v}, ts))  # condensing in the next one
        return shares, q

    t_slurry = 350.0
    for _ in range(200):
        h_feed = h(s["clear"], T_DISS) + h(s["recycle"], t_slurry)
        lo, hi = 0.0, 1e10
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if sum(chain(mid, h_feed)[0]) < 1 else (lo, mid)
        shares, q_cond = chain(hi, h_feed)
        new = sum(f * t for f, t in zip(shares, T_EFF, strict=True))
        if abs(new - t_slurry) < 1e-10:
            break
        t_slurry = new
    d["q_evap"] = hi / 3600
    d["q_condenser"] = q_cond / 3600
    # heat into the liquor of the three effects together: slurry and vapour out less the feed in
    d["q_effects"] = sum(f * (h(slurry, t) + h({"H2O": v}, t, True) - h_feed)
                         for f, t in zip(shares, T_EFF, strict=True)) / 3600
    temp["slurry"] = t_slurry
    temp["cond"] = sum(f * t for f, t in zip(shares, sat, strict=True))
    d["loss_evap"] = (hi + h_feed - h(slurry, t_slurry) - h(s["cond"], temp["cond"]) - q_cond) / 3600
    d["shares"] = shares
    d["economy"] = v * (h({"H2O": 1.0}, 406.7, True) - h({"H2O": 1.0}, 406.7)) / hi

    # dissolver and thickener: the weak liquor's temperature, then that of the condensate
    def temperature(stream: dict[str, float], enthalpy: float) -> float:
        base = h(stream, T0)
        return T0 + (enthalpy - base) / (h(stream, T0 + 1) - base)

    temp["weak"] = temperature(s["weak"], h(s["slurry"], T_DISS) - h(s["ash"], T_ASH))
    need = (h(s["weak"], temp["weak"]) + h(s["tail"], temp["weak"])
            - h(s["under"], T_DISS) - h(s["pw"], T0))
    temp["cond_cold"] = temperature(s["cond"], need)
    d["q_cooler"] = (h(s["cond"], temp["cond"]) - need) / 3600

    # steam-tube dryer
    q = h(s["product"], T_PROD) + h(s["dryer_vent"], T_VAP, True) - h(s["cake"], t_slurry)
    d["q_dryer"] = q / (1 - LOSS_DRYER) / 3600
    d["loss_dryer"] = d["q_dryer"] * LOSS_DRYER
    loads = electric_loads(s, d["q_effects"])
    d["power"] = sum(loads.values())
    return s, d, temp


def electric_loads(s, q_effects: float) -> dict[str, float]:
    """kW at the motor terminals of the refinery's principal drives (D-013). The cooling-water
    pumps and tower fans belong to the cooling-water utility, crushing to the mine."""
    def volume(stream: dict[str, float], temp: float) -> float:  # m3/s of ideal gas, without dust
        n = sum(m / MW[c] for c, m in stream.items() if c != "NA2CO3")
        return n * R_GAS * temp / P_ATM / 3600

    def drum(name: str, feed: float) -> float:
        hours, arm, rpm = DRUM[name]
        return feed * hours * G * arm * rpm * 2 * math.pi / 60 / 1000 / ETA_DRUM

    def lifting(metres: dict[str, float]) -> float:
        return sum(total(s[k]) / 3600 * G * m / 1000 for k, m in metres.items())

    gas = volume(s["raw_gas"], T_GAS)
    magma_cp = sum(m * CP[c] for c, m in s["mag"].items()) / total(s["mag"])
    circulation = q_effects / (magma_cp * DT_CIRC)  # kg/s, three effects together
    loads = {
        "Kiln drive": drum("kiln", total(s["ore"]) + total(s["dust_return"])),
        "Combustion air blower": volume(s["air"], T0) * DP_FAN["air"] / ETA_FAN,
        "Kiln induced-draught fan": gas * DP_FAN["gas"] / ETA_FAN,
        "Electrostatic precipitator": gas * ESP_AREA * ESP_POWER,
        "Dissolver agitator": AGITATION * TAU_DISS * total(s["slurry"]) / RHO_SLURRY / ETA_MOTOR,
        "Clarifier and thickener rakes": RAKES,
        "Process pumps": lifting(HEAD) / (ETA_PUMP * ETA_MOTOR),
        "Crystallizer circulation pumps": circulation * G * H_CIRC / 1000 / (ETA_CIRC * ETA_MOTOR),
        "Vacuum pump": AIR_LEAK / 28.96 / 3600 * R_GAS * T_VAC * math.log(P_ATM / P_VAC) / ETA_VAC,
        "Centrifuges": E_CENTRIFUGE * total(s["cake"]) / 1000,
        "Dryer drive": drum("dryer", total(s["cake"])),
        "Dryer exhaust fan": volume(s["dryer_vent"], T_VAP) * DP_FAN["dryer"] / ETA_FAN,
        "Conveyors": lifting(LIFT) / ETA_CONVEYOR,
    }
    loads["Auxiliaries"] = AUXILIARY * sum(loads.values())
    return loads


def write_balance_output(cases) -> None:
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (the process library's balance-output contract, docs/adr/0027 of the library)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": SRC, "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


def rows(s, temp):
    """id, title, from, to, stream, K, kPa(a), note."""
    ts, tw = temp["slurry"], temp["weak"]
    atm = 101.325
    return [
        ("S1", "Crushed trona ore", "ORE.out", "R101.ore", s["ore"], T0, atm, "ore rate for 100 t/h of dense soda ash, D-003"),
        ("S2", "Natural gas (as methane)", "NG.out", "R101.fuel", s["fuel"], T0, 300, "closes the calciner's enthalpy balance, D-004"),
        ("S3", "Combustion air", "AIR.out", "R101.air", s["air"], T0, atm, "air ratio 1.30, D-004"),
        ("S4", "Calcined ore (crude soda ash)", "R101.ash", "R201.ash", s["ash"], T_ASH, atm, "complete decomposition, D-004"),
        ("S5", "Calciner gas with dust", "R101.gas", "F101.in", s["raw_gas"], T_GAS, atm, "90 kg dust/t (AP-42 Table 8.12-3), D-004"),
        ("S6", "Collected dust, returned", "F101.dust", "R101.dust", s["dust_return"], T_GAS, atm, "D-004"),
        ("S7", "Calciner stack gas", "F101.gas", "STACK.kiln", s["stack"], T_GAS, atm, "0.12 kg dust/t (AP-42 Table 8.12-1), D-004"),
        ("S8", "Weak liquor (thickener overflow)", "T202.ovf", "R201.liq", s["weak"], tw, atm, "D-005"),
        ("S9", "Dissolver slurry", "R201.out", "T201.in", s["slurry"], T_DISS, atm, "30 wt% Na2CO3 in the liquor, D-005"),
        ("S10", "Clarifier underflow (insolubles)", "T201.uf", "T202.uf", s["under"], T_DISS, atm, "35 wt% solids, D-005"),
        ("S11", "Clarified liquor", "T201.ovf", "A201.in", s["clear"], T_DISS, 300, "D-005"),
        ("S12", "Treated liquor to the crystallizers", "A201.out", "X301.feed", s["clear"], T_DISS, 300, "carbon-treated and filtered, D-006"),
        ("S13", "Washed tailings slurry", "T202.tail", "TAIL.in", s["tail"], tw, atm, "40 wt% solids, D-005"),
        ("S14", "Process water make-up", "PW.out", "T202.pw", s["pw"], T0, 300, "closes the water balance, D-005"),
        ("S15", "Evaporator condensate", "X301.cond", "E202.in", s["cond"], temp["cond"], atm, "D-007"),
        ("S16", "Cooled condensate to the thickener", "E202.out", "T202.cond", s["cond"], temp["cond_cold"], atm, "holds the dissolver at 363 K, D-005"),
        ("S17", "Monohydrate slurry", "X301.out", "S301.in", s["mag"], ts, atm, "D-006"),
        ("S18", "Monohydrate cake", "S301.cake", "DR401.in", s["cake"], ts, atm, "5 wt% liquor, D-006"),
        ("S19", "Mother liquor", "S301.ml", "V301.in", s["ml"], ts, atm, "30 % of the fresh liquor's soda, D-006"),
        ("S20", "Recycled mother liquor", "V301.rec", "X301.ml", s["recycle"], ts, 300, "D-006"),
        ("S21", "Purge liquor", "V301.purge", "PURGE.in", s["purge"], ts, atm, "3.33 % of the soda, organic carbon limit, D-006"),
        ("S22", "Dense soda ash", "DR401.prod", "SODA.in", s["product"], T_PROD, atm, "D-002, D-008"),
        ("S23", "Dryer vent after dust collection", "DR401.vent", "STACK.dryer", s["dryer_vent"], T_VAP, atm, "0.25 kg dust/t (AP-42 Table 8.12-1), D-008"),
    ]


def energy(d):
    return [
        ("Q1", "LP steam to the first effect", "LPS.x301", "X301.heat", d["q_evap"], "triple effect at 100/75/50 C, D-007"),
        ("Q2", "Surface condenser of the third effect", "X301.cw", "CW.x301", d["q_condenser"], "D-007"),
        ("Q3", "Condensate cooler", "E202.cw", "CW.e202", d["q_cooler"], "surplus heat of the dissolving section, D-005"),
        ("Q4", "HP steam to the steam-tube dryer", "HPS.dr401", "DR401.heat", d["q_dryer"], "dehydration and drying, 5 % loss, D-008"),
        ("P1", "Electric power (all drives, lumped)", "POWER.aux", "X301.power", d["power"], "sum of the refinery's principal loads, D-013"),
    ]


def yaml_text(s, d, temp) -> tuple[str, dict]:
    out, values = [], {}
    for sid, title, fr, to, st, t, p, note in rows(s, temp):
        m = total(st)
        comp = {c: round(x / m, 9) for c, x in st.items() if x / m >= 1e-9}
        out.append(
            f"  - id: {sid}\n    title: \"{title}\"\n    from: {fr}\n    to: {to}\n"
            f"    template: {'stack' if to.startswith('STACK') else 'plant'}\n    state:\n      design:\n"
            f"        pressure: {{value: {p}, provenance: assumed, source: \"{SRC}: nominal, D-009\"}}\n"
            f"        temperature: {{value: {t:.2f}, provenance: assumed, source: \"{SRC}: {note}\"}}\n"
            f"        flow: {{value: {m:.3f}, basis: mass, provenance: assumed, source: \"{SRC}: {note}\"}}\n"
            f"        composition: {{basis: mass_fraction, values: "
            f"{{{', '.join(f'{c}: {x:.9f}' for c, x in comp.items())}}}, "
            f"provenance: assumed, source: \"{SRC}: {note}\"}}")
        values[sid] = {"temperature": t, "pressure": p, "flow": {"value": m, "basis": "mass"},
                       "composition": {"basis": "mass_fraction", "values": comp}}
    for qid, title, fr, to, q, note in energy(d):
        out.append(
            f"  - {{id: {qid}, title: \"{title}\", kind: energy, from: {fr}, to: {to}, state: "
            f"{{design: {{duty: {{value: {q:.2f}, provenance: assumed, source: \"{SRC}: {note}\"}}}}}}}}")
        values[qid] = {"duty": q}
    return "\n".join(out) + "\n", values


def report(s, d, temp) -> None:
    t = PRODUCT / 1000
    for sid, title, _fr, _to, st, temp_k, _p, _n in rows(s, temp):
        print(f"{sid:4s}{total(st):12.1f} kg/h {temp_k:7.2f} K  {title}: "
              + ", ".join(f"{c} {x / total(st):.5f}" for c, x in st.items() if x > 1e-9))
    for qid, title, *_x, q, _n in energy(d):
        print(f"{qid:4s}{q:12.1f} kW  {q * 3.6 / PRODUCT:7.4f} GJ/t  {title}")
    ins = add(s["ore"], s["fuel"], s["air"], s["pw"])
    outs = add(s["product"], s["tail"], s["purge"], s["stack"], s["dryer_vent"])
    print(f"mass in {total(ins):.3f} out {total(outs):.3f} kg/h")
    ei, eo = elements(ins), elements(outs)
    print("elements, relative residual: "
          + ", ".join(f"{e} {(ei[e] - eo.get(e, 0)) / ei[e]:.1e}" for e in sorted(ei)))
    print(f"heat losses kiln {d['loss_kiln']:.0f}, evaporators {d['loss_evap']:.0f}, dryer "
          f"{d['loss_dryer']:.0f} kW; effect shares " + ", ".join(f"{f:.3f}" for f in d["shares"])
          + f"; economy {d['economy']:.2f} kg/kg steam at 300 kPa(a)")
    heat_in = (h(ins, T0) / 3600 + d["q_evap"] + d["q_dryer"])
    heat_out = (h(s["product"], T_PROD) + h(s["dryer_vent"], T_VAP, True) + h(s["stack"], T_GAS, True)
                + h(s["purge"], temp["slurry"]) + h(s["tail"], temp["weak"])) / 3600 + sum(
        d[k] for k in ("q_condenser", "q_cooler", "loss_kiln", "loss_evap", "loss_dryer"))
    print(f"plant enthalpy balance: residual {heat_in - heat_out:.3f} kW")
    fuel = s["fuel"]["CH4"] * d["lhv"] / 1e6 / t
    evap, dry = d["q_evap"] * 3.6 / 1000 / t, d["q_dryer"] * 3.6 / 1000 / t
    power = d["power"] * 3.6 / 1000 / t
    tot = fuel + (evap + dry) / ETA_BOILER + power
    for name, kw in electric_loads(s, d["q_effects"]).items():
        print(f"  {name:32s}{kw:8.1f} kW {kw / t:7.2f} kWh/t {kw / d['power']:7.1%}")
    print(f"electricity {d['power'] / t:.2f} kWh/t; US sector figure, for comparison only, "
          f"{P_SECTOR} kWh/t (ratio {d['power'] / t / P_SECTOR:.2f}); with it the fuel equivalent "
          f"below would be {tot - power + P_SECTOR * 3.6 / 1000:.3f} GJ/t")
    soda = s["ash"]["NA2CO3"] + s["stack_dust"]["NA2CO3"]
    print(f"per t: ore {total(s['ore']) / t:.1f} kg, trona {s['ore']['TRONA'] / t:.1f}, water "
          f"{total(s['pw']) / t:.1f}, methane {total(s['fuel']) / t:.2f} kg = {fuel:.3f} GJ (LHV "
          f"{d['lhv'] / 1000:.3f} MJ/kg); CO2 process {s['stack']['CO2P'] / t:.2f}, fuel "
          f"{s['stack']['CO2F'] / t:.2f}; tailings {total(s['tail']) / t:.1f} (dry insolubles "
          f"{s['tail']['INSOL'] / t:.1f}); purge {total(s['purge']) / t:.1f}")
    print(f"energy GJ/t: calciner {fuel:.3f}, evaporator steam {evap:.3f}, dryer steam {dry:.3f}, "
          f"electricity {power:.3f}; fuel equivalent with boiler efficiency {ETA_BOILER}: {tot:.3f}; "
          f"shares evaporator {evap / ETA_BOILER / tot:.3f}, calciner {fuel / tot:.3f}")
    print(f"soda (as Na2CO3) lost of {soda:.1f} kg/h: purge {s['purge']['NA2CO3_L'] / soda:.4f}, "
          f"tailings {s['tail']['NA2CO3_L'] / soda:.4f}, dust "
          f"{(s['stack_dust']['NA2CO3'] + s['dryer_dust']['NA2CO3']) / soda:.5f}; recovery "
          f"{s['product']['NA2CO3'] / soda:.4f}; CO2 per kg Na2CO3 formed "
          f"{s['stack']['CO2P'] / soda:.5f}, per kg trona {s['stack']['CO2P'] / s['ore']['TRONA']:.5f}")


def main() -> None:
    s, d, temp = solve()
    text, values = yaml_text(s, d, temp)
    write_balance_output({"design": values})
    if "--write" in sys.argv:
        path = Path(__file__).resolve().parents[1] / "process" / "flowsheet.yaml"
        old = path.read_text(encoding="utf-8")
        head, mark, rest = old.partition("\nstreams:\n")
        assert mark, "process/flowsheet.yaml has no `streams:` section"
        tail = rest[rest.index("\nlayout:"):] if "\nlayout:" in rest else "\n"
        path.write_text(head + mark + text + tail.lstrip("\n"), encoding="utf-8")
    report(s, d, temp)


if __name__ == "__main__":
    main()
