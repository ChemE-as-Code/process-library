"""What core cannot calculate in the NPK nitrophosphate plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml (the
eleven design specifications, the conversion steps, the component separators, the two filters
with their washes, the CNTH crystalliser with its imposed yield, the tears S07 and S58) and writes
the crystallisers' duty Q03 (core's crystallizer energy balance). This script reads the propagated
streams and gives:

- the hand-set values of DESIGN.md L-1 (core cannot vary a yield or a recovery, or hold a nutrient
  content or an energy balance): it prints the value each needs for its target, to be entered in
  process/flowsheet.yaml by hand, and checks that the entered one is within 0.5 %;
- the adiabatic mixing temperatures of M101 (S08), M401 (S41), M501 (S52), M502 (S59) and M102
  (S19), and the scrubber's outlet temperature (S58, S60);
- the duties: the digesters (Q01), the liquor precooler on cooling water (Q02) and on ammonia
  (Q02N), the conversion (Q04), the AN evaporator (Q05) and its condenser (Q06), the neutraliser's
  surplus heat (Q07), the product cooler (Q08), and the electricity (P1 to P3);
- the spherodiser's air (S53) and natural gas (S54): the air heater H501 burns the gas into the air
  adiabatically to 593 K, and the spherodiser's heat balance closes with the exhaust at 373 K and
  the granules at 363 K, with a heat loss.

Enthalpy basis: every component in its standard state at 298.15 K (the acids, water and the
solution species as pure liquids or solids, the gases as ideal gases), with the standard formation
enthalpies below and constant heat capacities; water and HF in a vapour stream as gases. Heats of
solution and dilution are left out (DESIGN.md L-2): the reaction heats are those of the pure
substances. Sources (DESIGN.md SRC-3 to SRC-6): chemicals 1.5.2 (CRC standard data and ATcT) and
thermo 0.6.1 (IAPWS and ammonia fits, HEOS_FIT), Robie and Hemingway (1995, USGS Bulletin 2131)
for the minerals, NBS Technical Note 270-3 (1968) for monoammonium phosphate; CNTH and CaHPO4
ASSUMED (no open value read).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# Standard formation enthalpy (kJ/kmol) and heat capacity (kJ/(kmol K)), condensed state
CONDENSED = {
    "FAP": (-6872.0e3, 375.94),   # Robie and Hemingway 1995: fluorapatite
    "CAF2": (-1228.0e3, 67.0),    # chemicals 1.5.2 CRC (Hfs, Cps)
    "CACO3": (-1207.6e3, 83.5),   # chemicals 1.5.2 CRC
    "SIO2": (-910.7e3, 44.4),     # chemicals 1.5.2 CRC (quartz)
    "GANG": (-910.7e3, 44.4),     # inert lump, written as SiO2
    "HNO3": (-174.1e3, 109.9),    # chemicals 1.5.2 CRC liquid
    "H2O": (-285.825e3, 75.3),    # chemicals 1.5.2 ATcT liquid; CRC Cpl
    "H3PO4": (-1271.7e3, 145.0),  # chemicals 1.5.2 CRC liquid
    "HF": (-302.43e3, 51.7),      # chemicals 1.5.2 ATcT liquid; Cp ASSUMED (no CRC value)
    "CN": (-938.2e3, 149.4),      # chemicals 1.5.2 CRC solid Ca(NO3)2
    "CNTH": (-938.2e3 - 4 * 285.825e3 - 33.5e3, 149.4 + 4 * 75.3),  # ASSUMED: CN + 4 H2O(l) less 33.5 kJ/mol (D-008)
    "AN": (-365.6e3, 139.3),      # chemicals 1.5.2 CRC solid
    "MAP": (-1445.07e3, 142.0),   # NBS TN 270-3 (1968); Cp ASSUMED
    "DCP": (-1814.0e3, 110.0),    # ASSUMED (no open value read, D-008)
    "KCL": (-436.5e3, 51.3),      # chemicals 1.5.2 CRC
    "NACL": (-411.2e3, 50.5),     # chemicals 1.5.2 CRC
    "DOL": (-2324.5e3, 157.51),   # Robie and Hemingway 1995: dolomite
}
# ideal gases: formation enthalpy (kJ/kmol) and heat capacity (kJ/(kmol K))
GAS = {
    "NH3": (-45.56e3, 35.1), "CO2": (-393.47e3, 37.1), "NO2": (34.02e3, 37.2), "O2": (0.0, 29.4),
    "N2": (0.0, 29.1), "CH4": (-74.53e3, 35.7), "H2O": (-241.826e3, 33.6), "HF": (-272.71e3, 29.1),
    "HNO3": (-134.16e3, 54.1),
}  # chemicals 1.5.2 (ATcT or CRC Hf; CRC Cpg)
ALWAYS_GAS = {"NH3", "CO2", "NO2", "O2", "N2", "CH4"}

# design choices, ASSUMED unless a source is named (DESIGN.md D-005 to D-012)
NH3_LIQ_CP = 76.83          # kJ/(kmol K), thermo 0.6.1 HeatCapacityLiquid at 252 K (HEOS_FIT)
NH3_HVAP_263 = 22075.2      # kJ/kmol at 263.15 K, thermo 0.6.1 EnthalpyVaporization (HEOS_FIT)
H2O_HVAP = {343.15: 42030.2, 448.5: 36579.5}  # kJ/kmol, thermo 0.6.1 (HEOS_FIT)
EFFECTS = 2                 # AN evaporator, two effects (EFMA booklet No. 7, 2.2.4.2: double or triple)
SPHERODISER_LOSS = 0.10     # heat lost by the spherodiser and air ducts, share of the air heater's heat
T_AIR = 593.15              # hot air (LVIC-AAF BREF 7.2.6: about 320 degC for 15-15-15)
FAN_DP_KPA = 7.0            # spherodiser 0.5 + cyclones 1.5 + scrubber 3.0 + ducts and stack 2.0 kPa
FAN_DP_OG_KPA = 3.0         # digester off-gas scrubber fan
FAN_EFF = 0.75
PUMP_EFF = 0.65
DRIVES_KW = {               # drive allowances, ASSUMED (no open figure read)
    "spherodiser drum": 300.0,
    "screens, crusher, elevators and conveyors": 350.0,
    "belt filters F-101, F-201, F-301 with their vacuum pumps": 250.0,
    "agitators of digesters, crystallisers, converters and neutralisers": 150.0,
}
SCRUBBER_CIRC_M3H = 1800.0  # AMI Linz's combined scrubber circulates about 1800 m3/h (LVIC-AAF BREF 7.4.10)
PUMP_DP_KPA = 300.0         # each process liquid pumped once, ASSUMED
P_STACK = 101.325           # kPa(a), the scrubber's outlet
DUSTY_GAS = {"S56", "S59", "S60"}  # gases with dust: no single phase in the flowsheet, water here as vapour


def psat_water(t: float) -> float:
    """kPa, Antoine equation of water, 255.9 to 373 K (NIST Chemistry WebBook, Stull 1947):
    log10(P/bar) = 4.6543 - 1435.264 / (T - 64.848)."""
    return 100.0 * 10 ** (4.6543 - 1435.264 / (t - 64.848))


def load():
    mats = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text())
    sheet = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text())
    comps = {c["id"]: c for c in mats["components"]}
    return comps, sheet


def stream_kmol(state: dict, comps: dict) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items() if v}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items() if v}


def h(n: dict[str, float], t: float, vapour: bool = False) -> float:
    """Enthalpy flow, kJ/h, of kmol/h n at t (K); vapour: water, HF and HNO3 as gases."""
    total = 0.0
    for c, x in n.items():
        if c in ALWAYS_GAS or (vapour and c in GAS):
            hf, cp = GAS[c]
        else:
            hf, cp = CONDENSED[c]
        total += x * (hf + cp * (t - T0))
    return total


def cp_flow(n: dict[str, float], vapour: bool = False) -> float:
    return sum(x * (GAS[c][1] if (c in ALWAYS_GAS or (vapour and c in GAS)) else CONDENSED[c][1]) for c, x in n.items())


def mix_t(parts: list[tuple[dict, float, bool]], vapour_out: bool = False) -> float:
    """Adiabatic mixing temperature of parts (n, T, vapour) without reaction."""
    hin = sum(h(n, t, v) for n, t, v in parts)
    out: dict[str, float] = {}
    for n, _, _ in parts:
        for c, x in n.items():
            out[c] = out.get(c, 0.0) + x
    return T0 + (hin - h(out, T0, vapour_out)) / cp_flow(out, vapour_out)


def kg(n: dict[str, float], comps: dict) -> float:
    return sum(x * comps[c]["molar_mass"] for c, x in n.items())


def balance(S: dict, T: dict, V: dict, comps: dict, q03: float) -> dict:
    """The duties (kJ/h) and temperatures from the propagated streams S (kmol/h), their T (K),
    V (vapour), and core's crystalliser duty q03 (kJ/h)."""
    r: dict[str, float] = {"Q03": q03}

    def H(sid, t=None):
        return h(S[sid], T[sid] if t is None else t, V.get(sid, False))

    # M101 and the digesters
    r["T_S08"] = mix_t([(S["S01"], T["S01"], False), (S["S03"], T["S03"], False), (S["S07"], T["S07"], False)])
    r["Q01"] = h(S["S08"], r["T_S08"]) - H("S10") - H("S11")
    # E200 and the ammonia
    q200 = H("S15") - H("S15C")
    nh3 = S["S22"]["NH3"]
    r["Q_NH3"] = nh3 * (NH3_LIQ_CP * (T["S23"] - T["S22"]) + NH3_HVAP_263)
    r["Q02N"] = r["Q_NH3"] - r["Q03"]
    r["Q02"] = q200 - r["Q02N"]
    # conversion (R301, R302, D301, M303, R303): the feeds as they come, the products at 323 K
    r["T_S27"] = mix_t([(S["S21"], T["S21"], False), (S["S24"], T["S24"], True), (S["S26"], T["S26"], True)])
    r["Q04"] = h(S["S27"], r["T_S27"]) + H("S05") - H("S30") - H("S32")
    # lime filter: the slurry and the wash water mix adiabatically; cake and filtrate leave at it
    r["T_S35"] = mix_t([(S["S32"], T["S32"], False), (S["S33"], T["S33"], False)])
    T["S34"] = T["S35"] = r["T_S35"]
    # AN evaporator, two effects: the first effect's vapour (half the water, ASSUMED) heats the second
    water_kmol = S["S36"].get("H2O", 0.0)
    l1 = water_kmol / EFFECTS * H2O_HVAP[343.15]
    r["Q05"] = H("S38") + H("S36") - H("S35") - l1 * (EFFECTS - 1)
    r["Q06"] = H("S36") - H("S37") - l1 * (EFFECTS - 1)
    # neutraliser: M401, then R401-R403 and D401 at 403 K; the surplus to cooling water
    r["T_S41"] = mix_t([(S["S20"], T["S20"], False), (S["S25"], T["S25"], True), (S["S58"], T["S58"], False)])
    r["Q07"] = h(S["S41"], r["T_S41"]) - H("S45") - H("S46")
    # M501
    r["T_S52"] = mix_t([(S["S46"], T["S46"], False), (S["S50"], T["S50"], False), (S["S51"], T["S51"], False), (S["S39"], T["S39"], False)])
    # spherodiser heat: what the hot gas must give, down to the exhaust temperature: the granules
    # and what the slurry gives to the exhaust (water, ammonia, dust), less the slurry
    from_slurry = {c: x - S["S55"].get(c, 0.0) for c, x in S["S56"].items()}
    need = H("S61") + h(from_slurry, T["S56"], True) - h(S["S52"], r["T_S52"])
    r["Q_spherodiser"] = need
    # M502 and the combined scrubber: adiabatic, the gas leaves saturated with water at the
    # temperature where gas and liquor leave together (the liquor's other components as propagated)
    r["T_S59"] = mix_t([(S["S56"], T["S56"], True), (S["S45"], T["S45"], True)], vapour_out=True)
    hin = h(S["S59"], r["T_S59"], True) + H("S57")
    w_in = S["S59"].get("H2O", 0.0) + S["S57"].get("H2O", 0.0)
    gas_dry = {c: x for c, x in S["S60"].items() if c != "H2O"}
    liq_dry = {c: x for c, x in S["S58"].items() if c != "H2O"}
    n_dry = sum(gas_dry.values())

    def split(t):
        y = min(psat_water(t) / P_STACK, 0.99)
        wg = min(n_dry * y / (1 - y), w_in)
        return wg, w_in - wg

    lo, hi = 300.0, r["T_S59"]
    for _ in range(100):
        mid = (lo + hi) / 2
        wg, wl = split(mid)
        hout = h(gas_dry | {"H2O": wg}, mid, True) + h(liq_dry | {"H2O": wl}, mid)
        if hout > hin:
            hi = mid
        else:
            lo = mid
    r["T_S60"] = (lo + hi) / 2
    r["w_s501"] = split(r["T_S60"])[0] / w_in
    # product cooler
    r["Q08"] = H("S61") - H("S62")
    # M102
    r["T_S19"] = mix_t([(S["S14"], T["S14"], False), (S["S18"], T["S18"], False), (S["S37"], T["S37"], False)])
    # electricity
    vol60 = sum(S["S60"].values()) * 22.414 * r["T_S60"] / 273.15 / 3600  # m3/s at about 1 atm
    vol17 = sum(S["S17"].values()) * 22.414 * T["S17"] / 273.15 / 3600
    r["P1"] = (vol60 * FAN_DP_KPA + vol17 * FAN_DP_OG_KPA) / FAN_EFF
    r["P2"] = sum(DRIVES_KW.values())
    liquids = ["S02", "S07", "S11", "S15", "S20", "S21", "S29", "S32", "S35", "S38", "S41", "S46", "S52"]
    m3h = sum(kg(S[s], comps) for s in liquids) / 1300.0  # ASSUMED mean density 1300 kg/m3
    r["P3"] = (m3h + SCRUBBER_CIRC_M3H) / 3600 * PUMP_DP_KPA / PUMP_EFF
    r["Nm3_S60"] = sum(S["S60"].values()) * 22.414
    return r


def air_and_gas(S: dict, T: dict, need_kj_h: float) -> tuple[float, float]:
    """Air (kg/h) and methane (kg/h) for which H501 heats the air to T_AIR and the spherodiser
    gets need_kj_h plus the loss: per kmol of air the hot gas gives h(T_AIR) - h(exhaust)."""
    o2 = 0.21
    mw_air = 0.79 * 28.014 + 0.21 * 31.998
    # per kmol CH4 burnt in air: heat of combustion (LHV basis, gas water) heats the products
    lhv = -(GAS["CO2"][0] + 2 * GAS["H2O"][0] - GAS["CH4"][0])  # kJ/kmol
    cp_air = 0.79 * GAS["N2"][1] + 0.21 * GAS["O2"][1]
    cp_prod_per_ch4 = GAS["CO2"][1] + 2 * GAS["H2O"][1] - 2 * GAS["O2"][1]
    # kmol air per kmol CH4 so that the products reach T_AIR from 298.15 K
    a = (lhv - cp_prod_per_ch4 * (T_AIR - T0)) / (cp_air * (T_AIR - T0))
    t_exh = T["S56"]
    # heat the hot gas gives the spherodiser per kmol CH4, down to the exhaust temperature
    give = (cp_air * a + cp_prod_per_ch4) * (T_AIR - t_exh)
    n_ch4 = need_kj_h / (1 - SPHERODISER_LOSS) / give
    # the exhaust's own enthalpy is in need_kj_h at t_exh; the gas above it is what is given
    return a * n_ch4 * mw_air, n_ch4 * 16.043


def main() -> None:
    comps, sheet = load()
    S, T, V, given = {}, {}, {}, {}
    for s in sheet["streams"]:
        st = s.get("state", {}).get("design", {})
        if s.get("kind") == "energy":
            if "duty" in st:
                given[s["id"]] = st["duty"]["value"]
            continue
        S[s["id"]] = stream_kmol(st, comps)
        T[s["id"]] = st["temperature"]["value"]
        V[s["id"]] = st.get("phase", {}).get("value") == "vapor" or s["id"] in DUSTY_GAS
    r = balance(S, T, V, comps, given.get("Q03", 0.0) * 3600.0)
    air, ch4 = air_and_gas(S, T, r["Q_spherodiser"])
    kw = {k: v / 3600.0 for k, v in r.items() if k.startswith("Q")}
    print("duties, kW (positive: as the energy stream's direction)")
    for k in ["Q01", "Q02", "Q02N", "Q03", "Q04", "Q05", "Q06", "Q07", "Q08"]:
        print(f"  {k:5s} {kw[k]:10.1f}")
    print(f"  ammonia evaporation capacity {kw['Q_NH3']:.1f} kW, spherodiser heat {kw['Q_spherodiser']:.1f} kW")
    print(f"  electricity P1 {r['P1']:.1f}, P2 {r['P2']:.1f}, P3 {r['P3']:.1f} kW; stack {r['Nm3_S60']:.0f} Nm3/h")
    print(f"  air S53 {air:.1f} kg/h, natural gas S54 {ch4:.2f} kg/h (entered: {sheet_flow(sheet, 'S53')}, {sheet_flow(sheet, 'S54')})")
    for k in ["T_S08", "T_S27", "T_S35", "T_S41", "T_S52", "T_S59", "T_S60", "T_S19"]:
        print(f"  {k} {r[k]:.2f} K")
    entered = next(s for s in sheet["steps"] if s["id"] == "S501")["recovery"]["outlets"]["gas"]["H2O"]
    flag = "" if abs(entered - r["w_s501"]) <= 0.005 * r["w_s501"] else "  <- re-enter"
    print(f"  S501 water share, the gas saturated at {r['T_S60']:.2f} K: {entered:.6g}, {r['w_s501']:.6g}{flag}")
    print_hand_set(S, comps, sheet)
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        design = {
            "S08": {"temperature": round(r["T_S08"], 2)},
            "S19": {"temperature": round(r["T_S19"], 2)},
            "S34": {"temperature": round(r["T_S35"], 2)},
            "S35": {"temperature": round(r["T_S35"], 2)},
            "S27": {"temperature": round(r["T_S27"], 2)},
            "S41": {"temperature": round(r["T_S41"], 2)},
            "S52": {"temperature": round(r["T_S52"], 2)},
            "S59": {"temperature": round(r["T_S59"], 2)},
            "S58": {"temperature": round(r["T_S60"], 2)},
            "S60": {"temperature": round(r["T_S60"], 2)},
            "S53": {"flow": round(air, 1)},
            "S54": {"flow": round(ch4, 2)},
        }
        for q in ["Q01", "Q02", "Q02N", "Q04", "Q05", "Q06", "Q07", "Q08"]:
            design[q] = {"duty": round(kw[q], 1)}
        for p in ["P1", "P2", "P3"]:
            design[p] = {"duty": round(r[p], 1)}
        Path(target).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py",
                                             "cases": {"design": design}}, indent=1))


def sheet_flow(sheet: dict, sid: str) -> float:
    s = next(x for x in sheet["streams"] if x["id"] == sid)
    return s["state"]["design"]["flow"]["value"]


def print_hand_set(S: dict, comps: dict, sheet: dict) -> None:
    """The value each hand-set share needs for its target (DESIGN.md L-1)."""
    steps = {s["id"]: s for s in sheet["steps"]}
    specs = {s["id"]: s for s in sheet["specs"]}
    p = kg(S["S62"], comps)
    n62 = S["S62"]
    nmap = 2 * 0.15 * p / 141.943 - n62.get("DCP", 0.0)
    nan = (0.15 * p / 14.007 - nmap) / 2
    s20 = S["S20"]
    cao = s20["CN"] * 56.077 / (s20["H3PO4"] / 2 * 141.943)
    y = steps["K201"]["crystallizer"]["yield"]["value"]
    def share(step, port, comp):
        return steps[step]["recovery"]["outlets"][port][comp]

    def mass(sid, comp=None):
        n = S[sid]
        if comp:
            return n.get(comp, 0.0) * comps[comp]["molar_mass"]
        return kg(n, comps)

    def water_share_for(step, port, inlets, outlet, frac):
        """the water share to port that leaves frac (mass) of water in outlet"""
        w_in = sum(mass(s, "H2O") for s in inlets)
        dry = mass(outlet) - mass(outlet, "H2O")
        return 1 - frac / (1 - frac) * dry / w_in

    w52_other = mass("S52", "H2O") - mass("S46", "H2O")
    dry52 = mass("S52") - mass("S52", "H2O")
    w46 = 0.12 / 0.88 * dry52 - w52_other
    an38, other38 = mass("S38", "AN"), mass("S38") - mass("S38", "AN") - mass("S38", "H2O")
    f_hf = 18.998 / 20.006
    t_air = p / 1000 * 0.02  # kg F/h, EFMA 8.1.1
    t_water = 0.7 * 0.15 * p / 1000 - mass("S14", "HF") * f_hf  # kg F/h, EFMA 8.1.2, less the sand wash
    gas_f = (mass("S17", "HF") + mass("S18", "HF")) * f_hf
    rows = [
        ("filler: MAP mass fraction for 15 % P2O5", specs["filler"]["target"]["value"], nmap * comps["MAP"]["molar_mass"] / p),
        ("an-return: AN mass fraction for 15 % N", specs["an-return"]["target"]["value"], nan * comps["AN"]["molar_mass"] / p),
        ("K201 yield for CaO/P2O5 0.2522 in S20", y, 1 - (1 - y) * (5.8 / 23) / cao),
        ("D401 water share for 12 wt% water in S52", share("D401", "vap", "H2O"), 1 - w46 / mass("S44", "H2O")),
        ("G501 water share for 1.0 wt% water in S61", share("G501", "exh", "H2O"), water_share_for("G501", "exh", ["S52", "S55"], "S61", 0.01)),
        ("E301 water share for 95 wt% AN in S38", share("E301", "vap", "H2O"), 1 - (an38 / 0.95 - an38 - other38) / mass("S35", "H2O")),
        ("E301 AN share for 0.2 kg N/t to water", share("E301", "vap", "AN"), share("E301", "vap", "AN") * 0.2 * p / 1000 / (mass("S36", "AN") * 28.014 / 80.043)),
        ("D101 HF share for EFMA's F to air and water", share("D101", "gas", "HF"), share("D101", "gas", "HF") * (t_air + t_water) / gas_f),
        ("C101 HF passing for 0.02 kg F/t to air", share("C101", "out", "HF"), t_air / (t_air + t_water)),
        ("DN conversion for 0.2 kg NO2/t (S17)", None, mass("S17", "NO2") / (0.2 * p / 1000)),
        ("NX conversion for 5.6 kg/h NO2 (S60)", None, mass("S60", "NO2") / 5.6),
        ("R401 F1 for 0.4 kg/h HF (S60)", None, mass("S60", "HF") / 0.4),
        ("D301 NH3 share for 0.2 kg NH3/t (S30)", share("D301", "gas", "NH3"), share("D301", "gas", "NH3") * 0.2 * p / 1000 / mass("S30", "NH3")),
    ]
    print("hand-set values (entered, needed; for the last three the ratio found/target, 1 = met):")
    for name, entered, needed in rows:
        if entered is None:
            flag = "" if abs(needed - 1) <= 0.005 else "  <- re-tune"
            print(f"  {name}: {needed:.5f}{flag}")
            continue
        flag = "" if abs(entered - needed) <= 0.005 * abs(needed) else "  <- re-enter"
        print(f"  {name}: {entered:.6g}, {needed:.6g}{flag}")
    grade = {
        "N": (2 * n62.get("AN", 0) + n62.get("MAP", 0) + n62.get("NH3", 0)) * 14.007 / p * 100,
        "P2O5": (n62.get("MAP", 0) + n62.get("DCP", 0)) / 2 * 141.943 / p * 100,
        "K2O": n62.get("KCL", 0) / 2 * 94.195 / p * 100,
        "H2O": n62.get("H2O", 0) * 18.015 / p * 100,
    }
    print("  product: " + ", ".join(f"{k} {v:.3f} %" for k, v in grade.items()) + f"; CaO/P2O5 of S20 {cao:.4f}")


if __name__ == "__main__":
    main()
