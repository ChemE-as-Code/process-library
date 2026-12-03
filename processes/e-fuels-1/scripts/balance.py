"""What core cannot calculate in the FT e-fuel plant (DESIGN.md D-009, L-1, L-4).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
five design specifications (CO2 feed, internal recycle, process steam, hydrocracker hydrogen,
combustion air), the C2+ hydrogenolysis R101A and the RWGS equilibrium R101 (ideal gas, core's
equilibrium model), the FT selectivity step R201, the hydrocracker R301, the furnace H101, the
component separators and the three tears (S24, S25, S35). It writes the duties of the conversion
steps: R201's FT heat (Q11), R301's (Q13) and H101's convection heat to E-102 (Q2). This script
reads the streams propagate wrote and gives what core has no model for:

- the split fractions of the knock-out and flash drums V101, V201, V202 and V301 (`recovery:` in
  the flowsheet): an ideal flash at the drum's temperature and pressure, Raoult's law for the
  hydrocarbon liquid, the water a separate liquid phase (immiscible), the permanent gases,
  methane and ethane not dissolved (L-1); vapour pressures of thermo 0.6.1 (water IAPWS-95);
- every other duty and power: E-100 (CO2 let-down and heating, CoolProp's Span-Wagner EOS),
  E-106 (process steam, IAPWS-95 in CoolProp), the reformer's radiant heat Q1 (R101A and R101
  together), the exchangers E-101, E-103, E-104, E-201, E-202, E-301, E-302, E-303 and E-105,
  the fractionator's condensers and product coolers, the compressors, the pump and the fan;
- the temperatures of the streams core does not derive: the adiabatic mixers, the exchanger
  outlets set by those duties, the compressor discharges, and the stack temperature at which the
  fuel gas closes the furnace balance with E-102's duty (D-008);
- the plant's key figures: carbon and energy efficiencies, the products' LHVs (D-010).

Enthalpies: ideal gas from the formation enthalpies and cp_R of process/materials.yaml (the basis
core's duties use, ADR 0059); a liquid is its ideal gas less the heat of vaporization at its
temperature (thermo 0.6.1, Chemical.EnthalpyVaporization), the gases dissolved in it neglected.

Run: cheme run scripts/balance.py [--recoveries] (prints the table; writes the balance-output
JSON of the library's ADR 0027 when BALANCE_OUTPUT names a file). --recoveries prints the split
fractions only, to be copied into the flowsheet's `recovery:` blocks.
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

# --- design choices (DESIGN.md D-006, D-008, D-009), ASSUMED
ETA_COMPRESSOR = 0.75  # isentropic efficiency of K-201, K-301 and the fan K-101
ETA_DRIVE = 0.95  # motor and gear
ETA_PUMP = 0.65  # P-301, wax pump
STACK_MIN_K = 423.15  # König et al. 2015 section 3.2: flue gas leaves at 150 C

# components that never condense here (L-1): their solubility in the liquids is neglected
GASES = ("H2", "CO", "CO2", "CH4", "C2H6", "N2", "O2", "AR")
HC_CONDENSABLE = ("C3H8", "C4H10", "C6H14", "C11H24", "C18H38", "C27H56")
THERMO_NAME = {
    "H2O": "water", "C3H8": "propane", "C4H10": "n-butane", "C6H14": "n-hexane",
    "C11H24": "n-undecane", "C18H38": "n-octadecane", "C27H56": "n-heptacosane",
}
# elements of each component, for the carbon balance and the heating values
FORMULA = {
    "H2": {"H": 2}, "CO": {"C": 1, "O": 1}, "CO2": {"C": 1, "O": 2}, "H2O": {"H": 2, "O": 1},
    "CH4": {"C": 1, "H": 4}, "C2H6": {"C": 2, "H": 6}, "C3H8": {"C": 3, "H": 8},
    "C4H10": {"C": 4, "H": 10}, "C6H14": {"C": 6, "H": 14}, "C11H24": {"C": 11, "H": 24},
    "C18H38": {"C": 18, "H": 38}, "C27H56": {"C": 27, "H": 56}, "N2": {}, "O2": {"O": 2}, "AR": {},
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") == "energy"}
    steps = {s["id"]: s for s in flowsheet["steps"]}
    return flowsheet, comps, streams, energy, steps


FLOWSHEET, COMPS, STREAMS, ENERGY, STEPS = load()
MW = {c: COMPS[c]["molar_mass"] for c in COMPS}


def state(sid):
    return STREAMS[sid]["state"]["design"]


def kmol(sid):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = state(sid)
    flow = st["flow"]["value"]
    x = st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        mw = sum(x[c] * MW[c] for c in x)
        return {c: flow / mw * v for c, v in x.items() if v > 0}
    return {c: flow * v / MW[c] for c, v in x.items() if v > 0}


def T(sid):
    return state(sid)["temperature"]["value"]


def P(sid):
    return state(sid)["pressure"]["value"]


def kg(n):
    return sum(v * MW[c] for c, v in n.items())


# --- properties
def h_ig(c, t):
    """Ideal-gas molar enthalpy, kJ/kmol, on the elements at 298.15 K (process/materials.yaml)."""
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    integral = sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a)))
    return ig["dHf_298"] + R * integral


def cp_ig(c, t):
    a = COMPS[c]["ideal_gas"]["cp_R"]
    return R * sum(a[i] * t**i for i in range(len(a)))


_CHEM = {}


def chem(c):
    from thermo import Chemical

    if c not in _CHEM:
        _CHEM[c] = Chemical(THERMO_NAME[c])
    return _CHEM[c]


def psat(c, t):
    """Vapour pressure, kPa: water IAPWS-95 (chemicals 1.5.2), the alkanes thermo 0.6.1."""
    if c == "H2O":
        from chemicals.iapws import iapws95_Psat

        return iapws95_Psat(t) / 1000.0
    return chem(c).VaporPressure(t) / 1000.0


def hvap(c, t):
    """Heat of vaporization, kJ/kmol (thermo 0.6.1 Chemical.EnthalpyVaporization); 0 above the
    critical temperature, where the component is counted as gas."""
    return chem(c).EnthalpyVaporization(t) or 0.0


# --- flash (L-1): water and hydrocarbon liquids immiscible, Raoult's law in the hydrocarbon liquid
def flash(n, t, p):
    """(vapour, aqueous, oil) component flows, kmol/h, of feed *n* at *t* K and *p* kPa(a)."""
    gas_only = {c: v for c, v in n.items() if c not in ("H2O", *HC_CONDENSABLE)}
    hc = {c: v for c, v in n.items() if c in HC_CONDENSABLE and v > 0}
    water = n.get("H2O", 0.0)
    k = {c: psat(c, t) / p for c in hc}
    yw = min(psat("H2O", t) / p, 1.0) if water else 0.0
    vap = sum(gas_only.values()) + water + sum(hc.values())
    oil_total = 0.0
    for _ in range(200):
        # hydrocarbon liquid: x_i = n_i / (L + V K_i), sum x = 1, solved for L by bisection
        if hc and sum(v / (vap * k[c]) for c, v in hc.items()) > 1.0:
            lo, hi = 0.0, sum(hc.values())
            for _ in range(200):
                mid = 0.5 * (lo + hi)
                s = sum(v / (mid + vap * k[c]) for c, v in hc.items())
                lo, hi = (mid, hi) if s > 1.0 else (lo, mid)
            oil_total = 0.5 * (lo + hi)
        else:
            oil_total = 0.0
        y_hc = {c: (v / (oil_total + vap * k[c])) * k[c] if oil_total > 0 else v / vap for c, v in hc.items()}
        w_vap = min(water, yw * vap) if water else 0.0
        new_vap = sum(gas_only.values()) + w_vap + sum(y_hc[c] * vap for c in hc)
        if abs(new_vap - vap) < 1e-10 * max(vap, 1.0):
            vap = new_vap
            break
        vap = new_vap
    v_out = dict(gas_only)
    v_out["H2O"] = min(water, yw * vap) if water else 0.0
    oil = {}
    for c, v in hc.items():
        x = v / (oil_total + vap * k[c]) if oil_total > 0 else 0.0
        oil[c] = x * oil_total
        v_out[c] = v - oil[c]
    aq = {"H2O": water - v_out["H2O"]} if water else {}
    return v_out, aq, oil


def h_stream(n, t, p, phase="vapor"):
    """Enthalpy, kW, of flows *n* (kmol/h) at *t*, *p*: vapour all ideal gas; liquid and two-phase
    split by the flash, each liquid component at its ideal gas less its heat of vaporization."""
    if phase == "vapor":
        return sum(v * h_ig(c, t) for c, v in n.items()) / 3600.0
    if phase == "liquid":
        liq = {c: v for c, v in n.items() if c not in GASES}
        gas = {c: v for c, v in n.items() if c in GASES}
    else:
        v_out, aq, oil = flash(n, t, p)
        gas = v_out
        liq = {c: aq.get(c, 0.0) + oil.get(c, 0.0) for c in set(aq) | set(oil)}
    h = sum(v * h_ig(c, t) for c, v in gas.items())
    h += sum(v * (h_ig(c, t) - hvap(c, t)) for c, v in liq.items() if v > 0)
    return h / 3600.0


def h_of(sid, t=None):
    st = state(sid)
    return h_stream(kmol(sid), t if t is not None else T(sid), P(sid), st["phase"]["value"])


def solve_t(target_kw, n, p, phase, lo=200.0, hi=1400.0):
    """Temperature at which flows *n* have the enthalpy *target_kw* (bisection)."""
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if h_stream(n, mid, p, phase) > target_kw:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def mix_t(inlets, out_sid):
    n = {}
    for sid in inlets:
        for c, v in kmol(sid).items():
            n[c] = n.get(c, 0.0) + v
    h = sum(h_of(s) for s in inlets)
    return solve_t(h, n, P(out_sid), state(out_sid)["phase"]["value"])


def compressor(sid_in, p_out):
    """Adiabatic compression of an ideal gas: (power kW at the motor, outlet temperature K)."""
    n = kmol(sid_in)
    t1, p1 = T(sid_in), P(sid_in)
    total = sum(n.values())
    t2s = t1
    for _ in range(50):  # isentropic: integral cp/T dT = R ln(p2/p1)
        tm = 0.5 * (t1 + t2s)
        cp = sum(v * cp_ig(c, tm) for c, v in n.items()) / total
        t2s = t1 * (p_out / p1) ** (R / cp)
    dh_s = h_stream(n, t2s, p_out) - h_stream(n, t1, p1)
    dh = dh_s / ETA_COMPRESSOR
    t2 = solve_t(h_stream(n, t1, p1) + dh, n, p_out, "vapor")
    return dh / ETA_DRIVE, t2


def pump(sid_in, sid_out):
    """A liquid pump: (power kW at the motor, outlet temperature K); the liquid volume from thermo
    0.6.1's molar volumes of the lumps at the suction (ideal mixing), the losses heat the liquid."""
    n = {c: v for c, v in kmol(sid_in).items() if c in HC_CONDENSABLE}
    t1 = T(sid_in)
    v_m3h = sum(v * chem(c).VolumeLiquid(t1, P(sid_in) * 1000.0) for c, v in n.items()) * 1000.0
    work = v_m3h / 3600.0 * (P(sid_out) - P(sid_in)) / ETA_PUMP  # kW to the liquid
    h1 = h_stream(n, t1, P(sid_in), "liquid")
    STREAMS[sid_out]["state"]["design"]["temperature"]["value"] = t1
    t2 = solve_t(h1 + work, n, P(sid_out), "liquid", lo=t1 - 5.0, hi=t1 + 50.0)
    STREAMS[sid_out]["state"]["design"]["temperature"]["value"] = t2
    return work / ETA_DRIVE, t2


def co2_letdown():
    """E-100: dense CO2 S1 let down to S4 and heated, kW (CoolProp Span-Wagner)."""
    from CoolProp.CoolProp import PropsSI

    h1 = PropsSI("H", "T", T("S1"), "P", P("S1") * 1000.0, "CO2")
    h4 = PropsSI("H", "T", T("S4"), "P", P("S4") * 1000.0, "CO2")
    t_jt = PropsSI("T", "H", h1, "P", P("S4") * 1000.0, "CO2")
    mass = state("S1")["flow"]["value"] / 3600.0
    return mass * (h4 - h1) / 1000.0, t_jt


def steam_duty():
    """E-106: demineralised water S48 to superheated steam S49, kW (IAPWS-95 in CoolProp)."""
    from CoolProp.CoolProp import PropsSI

    h1 = PropsSI("H", "T", T("S48"), "P", P("S48") * 1000.0, "Water")
    h2 = PropsSI("H", "T", T("S49"), "P", P("S49") * 1000.0, "Water")
    return state("S48")["flow"]["value"] / 3600.0 * (h2 - h1) / 1000.0


def lhv(c):
    """Lower heating value, kJ/kg, from the formation enthalpies (water as vapour)."""
    f = FORMULA[c]
    hc = f.get("C", 0) * h_ig("CO2", T0) + f.get("H", 0) / 2 * h_ig("H2O", T0) - h_ig(c, T0)
    return -hc / MW[c]


def carbon(n):
    return sum(v * FORMULA[c].get("C", 0) for c, v in n.items())


def recoveries():
    """The split fractions of the four drums at their streams (the flowsheet's recovery:)."""
    out = {}
    for step, sid, keys in (("V101", "S11", ("water",)), ("V201", "S16", ("wax",)),
                            ("V202", "S19", ("aq", "oil")), ("V301", "S34", ("gas",))):
        n = kmol(sid)
        v, aq, oil = flash(n, T(sid), P(sid))
        frac = {}
        if step == "V101":
            frac["water"] = {"H2O": aq["H2O"] / n["H2O"]}
        elif step == "V201":
            frac["wax"] = {c: oil[c] / n[c] for c in ("C27H56", "C18H38", "C11H24") if n.get(c)}
        elif step == "V202":
            frac["aq"] = {"H2O": aq["H2O"] / n["H2O"]}
            frac["oil"] = {c: oil[c] / n[c] for c in HC_CONDENSABLE if n.get(c)}
        else:
            frac["gas"] = {c: v[c] / n[c] for c in ("H2", "C3H8", "C6H14") if n.get(c)}
        out[step] = {k: {c: round(x, 4) for c, x in d.items()} for k, d in frac.items()}
    return out


def main():
    if "--recoveries" in sys.argv:
        print(json.dumps(recoveries(), indent=1))
        return
    q = {}
    # E-100: CO2 let-down and heating, from the FT steam (Q10)
    q["Q10"], t_jt = co2_letdown()
    # E-106: process steam (Q8)
    q["Q8"] = steam_duty()
    # K-201 first: its discharge feeds the mixers M101 and M201 and the fuel gas
    w_k201, t_k201 = compressor("S20", P("S23"))
    temps = {}
    for sid in ("S23", "S24", "S25", "S26"):
        temps[sid] = t_k201
        STREAMS[sid]["state"]["design"]["temperature"]["value"] = t_k201
    # M101 and the reformer feed train: E-101 (Q5), E-102 (core's Q2), the tubes (Q1)
    temps["S5"] = mix_t(["S4", "S2", "S49", "S25", "S35"], "S5")
    q["Q5"] = h_of("S6") - h_stream(kmol("S5"), temps["S5"], P("S5"))
    q_e102 = h_of("S7") - h_of("S6")  # E-102, to compare with core's Q2
    # the furnace's radiant heat Q1: the tubes' whole duty less the hydrogenolysis heat of the
    # inlet zone R101A (core's conversion duty Q0, recomputed here as a cross-check)
    q0 = h_of("S7") - h_of("S7A")
    q_rad = h_of("S8") - h_of("S7")
    q["Q1"] = q_rad
    temps["S9"] = solve_t(h_of("S8") - q["Q5"], kmol("S9"), P("S9"), "vapor")  # E-101 hot side
    # FT feed: M201, the feed-effluent exchanger E-204 (Q16), the trim heater E-201 (Q6)
    temps["S14"] = mix_t(["S12", "S24"], "S14")
    q["Q16"] = h_of("S14A") - h_stream(kmol("S14"), temps["S14"], P("S14"))
    q["Q6"] = h_of("S15") - h_of("S14A")
    temps["S18A"] = solve_t(h_of("S18") - q["Q16"], kmol("S18A"), P("S18A"), "two-phase", lo=300.0, hi=500.0)
    STREAMS["S18A"]["state"]["design"]["temperature"]["value"] = temps["S18A"]
    # hydrocracker train: the pumps P-301 and P-302, K-301, M301, E-301 (Q7)
    w_p301, temps["S28"] = pump("S17", "S28")
    w_p302, temps["S51"] = pump("S50", "S51")
    w_k301, t_k301 = compressor("S29", P("S30"))
    temps["S30"] = t_k301
    STREAMS["S30"]["state"]["design"]["temperature"]["value"] = t_k301
    temps["S31"] = mix_t(["S28", "S30", "S51"], "S31")
    q["Q7"] = h_of("S32") - h_stream(kmol("S31"), temps["S31"], P("S31"), "two-phase")
    # E-103: the reformer effluent gives Q6, Q7 and Q8
    h9 = h_stream(kmol("S9"), temps["S9"], P("S9"))
    temps["S10"] = solve_t(h9 - q["Q6"] - q["Q7"] - q["Q8"], kmol("S10"), P("S10"), "vapor")
    # E-104 trim cooler (Q9): to the knock-out
    h10 = h_stream(kmol("S10"), temps["S10"], P("S10"))
    q["Q9"] = h10 - h_of("S11")
    # FT gas trim cooler E-202 (Q12)
    q["Q12"] = h_of("S18A") - h_of("S19")
    # hydrocracker effluent cooler E-302 (Q14)
    q["Q14"] = h_of("S33") - h_of("S34")
    # fractionator feed M302 (let down to 250 kPa(a)), E-303 (Q3), T-301 (Q15)
    temps["S37"] = mix_t(["S22", "S36"], "S37")
    h37 = h_stream(kmol("S37"), temps["S37"], P("S37"), "two-phase")
    q["Q3"] = h_of("S38") - h37
    q["Q15"] = h_of("S38") - sum(h_of(s) for s in ("S39", "S40", "S41", "S42"))
    # reaction water M401
    temps["S27"] = mix_t(["S13", "S21"], "S27")
    # furnace: fuel gas, fan, air preheater, stack
    temps["S43"] = mix_t(["S26", "S39"], "S43")
    STREAMS["S43"]["state"]["design"]["temperature"]["value"] = temps["S43"]
    w_k101, t_k101 = compressor("S44", P("S45"))
    temps["S45"] = t_k101
    STREAMS["S45"]["state"]["design"]["temperature"]["value"] = t_k101
    q["Q4"] = h_of("S46") - h_of("S45")
    h_in = h_of("S43") + h_of("S46")
    # the stack temperature at which H101 gives Q1, Q3, Q4 and E-102's duty
    h47 = h_in - q_rad - q["Q3"] - q["Q4"] - q_e102
    temps["S47"] = solve_t(h47, kmol("S47"), P("S47"), "vapor", lo=250.0, hi=2000.0)
    # the flue gas leaving the radiant section (bridgewall): what is left after Q1 (D-008)
    t_bw = solve_t(h_in - q_rad, kmol("S47"), P("S47"), "vapor", lo=250.0, hi=3000.0)
    w = {"W1": w_k201, "W2": w_k301, "W3": w_p301, "W4": w_k101, "W5": w_p302}

    # --- key figures (D-010)
    prod = {s: kmol(s) for s in ("S40", "S41", "S42")}
    m_prod = {s: kg(n) for s, n in prod.items()}
    lhv_lump = {c: lhv(c) for c in ("H2", "CH4", "C6H14", "C11H24", "C18H38", "C27H56")}
    e_prod = {s: sum(v * MW[c] * lhv(c) for c, v in n.items()) / 3600.0 for s, n in prod.items()}
    h2_in = kg(kmol("S2")) + kg(kmol("S29"))
    c_feed = carbon(kmol("S1"))
    c_prod = sum(carbon(n) for n in prod.values())
    e_h2 = h2_in * lhv("H2") / 3600.0
    power = sum(w.values())
    q2_core = ENERGY["Q2"]["state"]["design"].get("duty", {}).get("value")
    checks = {
        "E100_JT_outlet_without_heating_K": round(t_jt, 2),
        "E102_duty_kW (core Q2 must equal it)": round(q_e102, 2),
        "core_Q2_kW": q2_core,
        "stack_temperature_K": round(temps["S47"], 2),
        "bridgewall_temperature_K": round(t_bw, 2),
        "R101A_hydrogenolysis_heat_kW (core's Q0, cross-check)": round(q0, 1),
        "S10_after_E103_K": round(temps["S10"], 2),
        "S9_after_E101_K": round(temps["S9"], 2),
        "products_kg_h": {s: round(v, 2) for s, v in m_prod.items()},
        "products_MW_LHV": {s: round(v / 1000.0, 3) for s, v in e_prod.items()},
        "allocation_shares_energy": {s: round(v / sum(e_prod.values()), 4) for s, v in e_prod.items()},
        "LHV_kJ_kg": {c: round(v, 1) for c, v in lhv_lump.items()},
        "product_LHV_kJ_kg": {s: round(e_prod[s] * 3600.0 / m_prod[s], 1) for s in prod},
        "H2_total_kg_h": round(h2_in, 3),
        "CO2_kg_h": round(kg(kmol("S1")), 2),
        "carbon_efficiency (C in products / C in CO2)": round(c_prod / c_feed, 4),
        "fuel_LHV_over_H2_LHV": round(sum(e_prod.values()) / e_h2, 4),
        "plant_power_kW": round(power, 1),
        "FT_heat_kW (core Q11 + this script's Q10)": round(ENERGY["Q11"]["state"]["design"]["duty"]["value"] + q["Q10"], 1),
        "furnace_fuel_kg_h": round(kg(kmol("S43")), 1),
        "furnace_fuel_MW_LHV": round(sum(v * MW[c] * lhv(c) for c, v in kmol("S43").items()) / 3.6e6, 3),
        "flue_CO2_kg_h": round(kmol("S47").get("CO2", 0.0) * MW["CO2"], 1),
        "per_t_products": {
            "CO2_t": round(kg(kmol("S1")) / sum(m_prod.values()), 4),
            "H2_t": round(h2_in / sum(m_prod.values()), 4),
            "electricity_kWh": round(power / sum(m_prod.values()) * 1000.0, 1),
            "reaction_water_t": round(kg(kmol("S27")) / sum(m_prod.values()), 4),
            "flue_CO2_t": round(kmol("S47").get("CO2", 0.0) * MW["CO2"] / sum(m_prod.values()), 4),
        },
        "duties_kW": {k: round(v, 1) for k, v in sorted(q.items())},
        "powers_kW": {k: round(v, 2) for k, v in w.items()},
        "temperatures_K": {k: round(v, 2) for k, v in temps.items() if v is not None},
        "recoveries": recoveries(),
    }
    print(json.dumps(checks, indent=1))

    cases = {"design": {}}
    for sid, t in temps.items():
        if t is not None:
            cases["design"][sid] = {"temperature": round(t, 2)}
    for k, v in {**q, **w}.items():
        cases["design"][k] = {"duty": round(v, 2)}
    write_balance_output(cases)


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
    main()
