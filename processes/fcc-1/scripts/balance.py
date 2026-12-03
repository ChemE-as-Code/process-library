"""Reactor-regenerator heat balance and energy balance of fcc-1 (DESIGN.md D-006, D-008).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance: the lumped cracking step R101, the
coke withdrawal X101, the coke burn R201 with the air specification, and the component splits of
the fractionator, the receiver and the gas plant. Core has no calculation for the FCC heat balance
(the catalyst circulation is not a stream) and no enthalpies for the heavy surrogates as liquids
(L-3, L-5), so this script gives, from the propagated streams of process/flowsheet.yaml:

- the heat balance of the converter: the regenerator R-201 burns the coke (S8) with the air (S10)
  to the flue gas (S11) at the regenerator temperature; what is left after its heat loss (Q4) heats
  the circulating catalyst, which carries it to the riser (Q2). The riser R-101 takes the feed
  (S3) and the dispersion steam (S4) with Q2 to its outlet temperature (S5) and drives the
  endothermic cracking; with the riser's heat loss (Q3) this fixes the feed preheat temperature
  of S3. The catalyst circulation follows from Q2 and the catalyst's heat capacity (printed);
- the temperatures after the charge pump (S2), the main air blower (S10) and the stripper (S7);
- every duty and power: Q1 feed preheat, Q5 waste heat boiler, Q6 slurry steam generator (the
  closure of the main fractionator's balance), Q7 gas plant reboilers (a rule), Q8 overhead
  condenser, Q9 and Q10 product coolers, Q11 wet gas compressor coolers, Q12 gas plant condensers
  and coolers; P1 to P4 charge pump, air blower, wet gas compressor, fans and other pumps.

Thermodynamics (D-008): ideal-gas enthalpies with the formation enthalpies at 298.15 K (thermo
0.6.1, chemicals 1.5.2; the coke and its sulfur from the ideal_gas data of process/materials.yaml),
a liquid taken as the ideal gas less the component's heat of vaporisation at the stream
temperature (thermo's EnthalpyVaporization; zero above the critical temperature), two-phase
streams split by an ideal (Raoult) flash with thermo's vapour pressures. A screening method for
surrogates of petroleum cuts: concept-stage numbers, not a design. The steam the waste heat boiler
and the slurry steam generator raise is reported in kg from IAPWS-IF97 (thermo).

It prints checks that are not flowsheet values: the catalyst circulation and catalyst-to-oil
ratio, the coke burn heat, the receiver flash against the assumed splits, the overhead dew point,
per-tonne utilities and the energy closure.

When BALANCE_OUTPUT names a file, the values the flowsheet cites are written there as JSON
(balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from chemicals.phase_change import Riedel, Watson
from scipy.optimize import brentq
from thermo import EnthalpyVaporization, HeatCapacityGas, VaporPressure
from thermo.phases import IAPWS97

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
STREAMS = {s["id"]: s for s in FS["streams"]}
MW = {c: COMP[c]["molar_mass"] for c in COMP}
R = 8.314462618

# ------------------------------------------------------------------ assumptions (D-006, D-008)
CP_CAT = 1.10            # kJ/(kg K), equilibrium catalyst, ASSUMED
LOSS_REG = 0.015         # regenerator wall losses, share of the coke's burn heat, ASSUMED
LOSS_RX = 0.005          # riser, disengager and stripper losses, share of the burn heat, ASSUMED
ETA_PUMP, ETA_COMP, ETA_MOTOR = 0.70, 0.80, 0.95   # ASSUMED
FAN_KW_PER_KW = 0.01     # air cooler fan power per kW of duty, ASSUMED (as hydrotreating-1)
OTHER_PUMPS_KWH_T = 1.5  # pumparound, reflux, product and water pumps, kWh per t of feed, ASSUMED
RHO_FEED = 880.0         # kg/m3 of the feed at 90 degC (931 at 15 degC, SRC-2), ASSUMED
REFLUX_DEBUT = 1.0       # gas plant reboil: the C3/C4 vaporised (1 + R) times, R ASSUMED (D-008)
BFW_T, BFW_P = 378.15, 4.2e6       # boiler feed water to the steam generators, ASSUMED
HPS_T = 673.15                     # HP steam, 4200 kPa(a), 400 degC (design basis)

# ------------------------------------------------------------------ pure-component data
SOLID = {c for c in COMP if "ideal_gas" in COMP[c]}           # COKE, SCK
CPG = {c: HeatCapacityGas(CASRN=COMP[c]["cas"]) for c in COMP if c not in SOLID}
HVAP = {c: EnthalpyVaporization(CASRN=COMP[c]["cas"]) for c in COMP if c not in SOLID}
PSAT = {c: VaporPressure(CASRN=COMP[c]["cas"]) for c in COMP if c not in SOLID}
from thermo import ChemicalConstantsPackage  # noqa: E402

_ids = [c for c in COMP if c not in SOLID]
_consts, _ = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in _ids])
HF = dict(zip(_ids, _consts.Hfgs))                  # J/mol = kJ/kmol
TC = dict(zip(_ids, _consts.Tcs))
PC = dict(zip(_ids, _consts.Pcs))
for c in SOLID:
    HF[c] = COMP[c]["ideal_gas"]["dHf_298"]


def h_ig(c: str, t: float) -> float:
    """kJ/kmol, ideal gas (solids: their ideal_gas block) with formation enthalpy."""
    if c in SOLID:
        a = COMP[c]["ideal_gas"]["cp_R"]
        integ = sum(a[k] / (k + 1) * (t ** (k + 1) - 298.15 ** (k + 1)) for k in range(len(a)))
        return HF[c] + R * integ
    return HF[c] + CPG[c].T_dependent_property_integral(298.15, t)


def hvap(c: str, t: float) -> float:
    if c in SOLID or t >= TC[c]:
        return 0.0
    v = HVAP[c].T_dependent_property(t)
    if v is None:
        # no correlation in thermo (the feed's sulfur lump): Riedel at the normal boiling point,
        # carried to t by Watson (chemicals 1.5.2), D-008
        tb = COMP[c]["normal_boiling_point"]
        v = Watson(t, Riedel(tb, TC[c], PC[c]), tb, TC[c])
    return v


def kmolh(sid: str) -> dict[str, float]:
    d = STREAMS[sid]["state"]["design"]
    flow, comp = d["flow"]["value"], d["composition"]
    vals = comp["values"]
    if comp["basis"] == "mass_fraction":
        return {c: flow * x / MW[c] for c, x in vals.items() if x > 0}
    mw = sum(x * MW[c] for c, x in vals.items())
    return {c: flow / mw * x for c, x in vals.items() if x > 0}


def T(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["temperature"]["value"]


def P(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["pressure"]["value"]


def mass(n: dict[str, float]) -> float:
    return sum(v * MW[c] for c, v in n.items())


def H(n: dict[str, float], t: float, phase: str = "vapor") -> float:
    """kW (kJ/h / 3600) of a stream in one phase; solids always as their ideal_gas block."""
    h = sum(v * h_ig(c, t) for c, v in n.items())
    if phase == "liquid":
        h -= sum(v * hvap(c, t) for c, v in n.items())
    return h / 3600.0


def raoult(n: dict[str, float], t: float, p_kpa: float) -> tuple[dict[str, float], dict[str, float]]:
    """Ideal flash: vapour and liquid kmol/h (water excluded by the caller)."""
    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}
    k = {c: (1e4 if t >= TC[c] else PSAT[c].T_dependent_property(t) / (p_kpa * 1e3)) for c in z}
    if sum(z[c] * k[c] for c in z) <= 1.0:
        return {}, dict(n)
    if sum(z[c] / k[c] for c in z) <= 1.0:
        return dict(n), {}
    psi = brentq(lambda v: sum(z[c] * (k[c] - 1) / (1 + v * (k[c] - 1)) for c in z), 1e-12, 1 - 1e-12)
    vap = {c: tot * psi * z[c] * k[c] / (1 + psi * (k[c] - 1)) for c in z}
    return vap, {c: n[c] - vap[c] for c in n}


def H2ph(n: dict[str, float], t: float, p_kpa: float) -> float:
    """kW of a two-phase hydrocarbon stream (no free water) from the ideal flash."""
    vap, liq = raoult(n, t, p_kpa)
    return H(vap, t) + H(liq, t, "liquid")


def dew_point(n: dict[str, float], p_kpa: float) -> float:
    hc = {c: v for c, v in n.items()}
    tot = sum(hc.values())
    return brentq(lambda t: sum(v / tot / (1e4 if t >= TC[c] else PSAT[c].T_dependent_property(t) / (p_kpa * 1e3))
                                for c, v in hc.items()) - 1.0, 300.0, 700.0)


def compress_ig(n: dict[str, float], t1: float, p1: float, p2: float, eta: float) -> tuple[float, float]:
    """Ideal-gas adiabatic compression: outlet T and shaft power kW."""
    tot = sum(n.values())
    def s_rise(t: float) -> float:
        return sum(v / tot * (CPG[c].T_dependent_property_integral_over_T(t1, t)) for c, v in n.items()) - R * math.log(p2 / p1)
    t_s = brentq(s_rise, t1, t1 + 600)
    w = (H(n, t_s) - H(n, t1)) / eta
    t2 = brentq(lambda t: H(n, t) - H(n, t1) - w, t1, t1 + 800)
    return t2, w


def main() -> None:
    out: dict[str, dict] = {}
    n = {sid: kmolh(sid) for sid in STREAMS if STREAMS[sid].get("kind") != "energy"}
    feed_t = STREAMS["S1"]["state"]["design"]["flow"]["value"] / 1000.0

    # ---------------------------------------------------------- charge pump P-101
    vol = mass(n["S1"]) / RHO_FEED                                    # m3/h
    w_p = vol * (P("S2") - P("S1")) / 3600.0 / ETA_PUMP               # kW shaft
    t2 = brentq(lambda t: H(n["S1"], t, "liquid") - H(n["S1"], T("S1"), "liquid") - w_p, T("S1"), T("S1") + 20)
    out["S2"] = {"temperature": round(t2, 2)}
    out["P1"] = {"duty": round(w_p / ETA_MOTOR, 1)}

    # ---------------------------------------------------------- main air blower K-101
    t10, w_k1 = compress_ig(n["S9"], T("S9"), P("S9"), P("S10"), ETA_COMP)
    out["S10"] = {"temperature": round(t10, 2)}
    out["P2"] = {"duty": round(w_k1 / ETA_MOTOR, 1)}

    # ---------------------------------------------------------- regenerator R-201
    t_rx, t_reg = T("S5"), T("S11")
    burn = (H(n["S8"], 298.15) + H(n["S10"], 298.15) - H(n["S11"], 298.15))   # heat of the burn at 298 K
    q4 = LOSS_REG * burn
    q2 = H(n["S8"], T("S8")) + H(n["S10"], t10) - H(n["S11"], t_reg) - q4
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q4"] = {"duty": round(q4, 1)}

    # ---------------------------------------------------------- riser R-101: the feed preheat closes it
    q3 = LOSS_RX * burn
    out["Q3"] = {"duty": round(q3, 1)}
    h_out = H(n["S5"], t_rx) + q3
    h_steam = H(n["S4"], T("S4"))
    t3 = brentq(lambda t: H(n["S3"], t, "liquid") + h_steam + q2 - h_out, 300.0, 700.0)
    out["S3"] = {"temperature": round(t3, 2)}
    cat = q2 * 3600.0 / (CP_CAT * (t_reg - t_rx)) / 1000.0           # t/h of circulating catalyst

    # ---------------------------------------------------------- stripper X-101, adiabatic
    h5 = H(n["S5"], t_rx) + H(n["S6"], T("S6")) - H(n["S8"], T("S8"))
    t7 = brentq(lambda t: H(n["S7"], t) - h5, 600.0, t_rx + 1)
    out["S7"] = {"temperature": round(t7, 2)}

    # ---------------------------------------------------------- feed preheat E-101
    q1 = H(n["S3"], t3, "liquid") - H(n["S2"], t2, "liquid")
    out["Q1"] = {"duty": round(q1, 1)}

    # ---------------------------------------------------------- waste heat boiler E-201
    q5 = H(n["S11"], t_reg) - H(n["S12"], T("S12"))
    out["Q5"] = {"duty": round(q5, 1)}

    # ---------------------------------------------------------- receiver V-201 and condenser E-202
    water = {"H2O": n["S19"].get("H2O", 0.0)}
    h15 = H(n["S16"], T("S16")) + H(n["S18"], T("S18"), "liquid") + H(n["S19"], T("S19"), "liquid")
    q8 = H(n["S14"], T("S14")) - h15
    out["Q8"] = {"duty": round(q8, 1)}

    # ---------------------------------------------------------- gas plant: reboilers by rule (D-008)
    lpg = n["S23"]
    # two columns (absorber-stripper and debutaniser) each boil the C3/C4 up (1 + R) times at 60 degC
    q7 = 2 * (1 + REFLUX_DEBUT) * sum(v * hvap(c, 333.15) for c, v in lpg.items()) / 3600.0
    out["Q7"] = {"duty": round(q7, 1)}

    # ---------------------------------------------------------- main fractionator C-201
    # the slurry and HCO pumparounds take the heat above the bottoms temperature: the reactor vapours
    # cooled to the bottoms and the HCO condensed; they preheat the feed (Q1) and raise the
    # slurry steam (Q6). The LCO pumparound heats the gas plant reboilers (Q7); the top pumparound
    # and what is left go to air coolers (Q13), D-008
    hco_lumps = {c: v for c, v in n["S7"].items() if c in n["S21"]}
    rest = {c: v - hco_lumps.get(c, 0.0) for c, v in n["S7"].items()}
    q_ht = H(n["S7"], t7) - H(rest, T("S21")) - H(hco_lumps, T("S21"), "liquid")
    q6 = q_ht - q1
    if q6 < 0:
        raise SystemExit(f"slurry pumparound short of heat for the feed preheat: {q6:.0f} kW")
    out["Q6"] = {"duty": round(q6, 1)}
    q13 = (H(n["S7"], t7) + H(n["S13"], T("S13")) - H(n["S14"], T("S14")) - H(n["S20"], T("S20"), "liquid")
           - H(n["S21"], T("S21"), "liquid") - q1 - q6 - q7)
    if q13 < 0:
        raise SystemExit(f"main fractionator short of heat for the gas plant reboilers: {q13:.0f} kW")
    out["Q13"] = {"duty": round(q13, 1)}
    q9 = H(n["S20"], T("S20"), "liquid") - H(n["S25"], T("S25"), "liquid")
    q10 = H(n["S21"], T("S21"), "liquid") - H(n["S26"], T("S26"), "liquid")
    out["Q9"] = {"duty": round(q9, 1)}
    out["Q10"] = {"duty": round(q10, 1)}

    # ---------------------------------------------------------- wet gas compressor K-201
    p_mid = (P("S16") * P("S17")) ** 0.5
    ta, wa = compress_ig(n["S16"], T("S16"), P("S16"), p_mid, ETA_COMP)
    tb, wb = compress_ig(n["S16"], T("S17"), p_mid, P("S17"), ETA_COMP)
    w_k2 = wa + wb
    h17 = H2ph(n["S17"], T("S17"), P("S17"))
    q11 = H(n["S16"], T("S16")) + w_k2 - h17
    out["P3"] = {"duty": round(w_k2 / ETA_MOTOR, 1)}
    out["Q11"] = {"duty": round(q11, 1)}

    # ---------------------------------------------------------- gas plant C-301 balance
    q12 = (h17 + H(n["S18"], T("S18"), "liquid") + q7 - H(n["S22"], T("S22"))
           - H(n["S23"], T("S23"), "liquid") - H(n["S24"], T("S24"), "liquid"))
    out["Q12"] = {"duty": round(q12, 1)}
    out["P4"] = {"duty": round((q8 + q13) * FAN_KW_PER_KW + OTHER_PUMPS_KWH_T * feed_t, 1)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ---------------------------------------------------------- checks (printed only)
    for k, v in out.items():
        print(f"{k}: {v}")
    coke_kg = mass(n["S8"])
    print(f"\nCoke {coke_kg / feed_t:.2f} kg/t; burn heat {burn:.0f} kW = {burn * 3.6 / coke_kg:.2f} MJ/kg of coke "
          f"({burn * 3.6 / feed_t:.0f} MJ/t of feed)")
    print(f"Catalyst circulation {cat:.0f} t/h, catalyst-to-oil {cat / feed_t:.2f} kg/kg; feed preheat {t3:.1f} K "
          f"({t3 - 273.15:.0f} degC; REF BREF 250 to 425 degC)")
    print(f"Regenerator: Q2 to the catalyst {q2:.0f} kW, losses {q4:.0f} kW; riser losses {q3:.0f} kW; "
          f"air {mass(n['S9']) / feed_t:.0f} kg/t, blower outlet {t10:.1f} K")
    crack = (H(n["S5"], 298.15) - H(n["S3"], 298.15) - H(n["S4"], 298.15)) * 3.6 / feed_t
    print(f"Heat of cracking at 298 K {crack:.0f} MJ/t of feed (ideal gas)")
    nm3 = sum(n["S11"].values()) * 22.414 / feed_t
    dry = sum(v for c, v in n["S11"].items() if c != "H2O")
    o2_dry = n["S11"].get("O2", 0) / dry
    nm3_3 = dry * 22.414 * (0.2095 - o2_dry) / (0.2095 - 0.03) / feed_t
    print(f"Flue gas {nm3:.0f} Nm3/t wet, {nm3_3:.0f} Nm3/t dry at 3 % O2 (dry O2 {100 * o2_dry:.2f} %); "
          f"CO2 {n['S11'].get('CO2', 0) * MW['CO2'] / feed_t:.1f} kg/t, SO2 {n['S11'].get('SO2', 0) * MW['SO2'] / feed_t:.2f} kg/t "
          f"({n['S11'].get('SO2', 0) * MW['SO2'] * 1e6 / (nm3_3 * feed_t):.0f} mg/Nm3 dry at 3 % O2)")
    vap, liq = raoult({c: v for c, v in add(n["S16"], n["S18"]).items()}, T("S15"), P("S15"))
    tot = add(n["S16"], n["S18"])
    print("Receiver ideal flash, vapour share:", ", ".join(f"{c} {vap.get(c, 0) / tot[c]:.2f}" for c in
          ("CH4", "C2H4", "C2H6", "H2S", "C3H6", "C3H8", "IC4", "C4H8", "NC4", "C6H12", "IC8", "TOL", "THI")))
    hc14 = {c: v for c, v in n["S14"].items() if c != "H2O"}
    print(f"Overhead hydrocarbon dew point at {P('S14'):.0f} kPa(a): {dew_point(hc14, P('S14') * sum(hc14.values()) / sum(n['S14'].values())):.1f} K "
          f"(top {T('S14'):.1f} K)")
    h_steam = IAPWS97(T=HPS_T, P=BFW_P, zs=[1.0]).H() - IAPWS97(T=BFW_T, P=BFW_P, zs=[1.0]).H()   # J/kg
    stx = (q5 + q6) * 3600.0 / (h_steam / 1000.0)
    per_t = lambda kw: kw / feed_t
    steam_in = sum(STREAMS[s]["state"]["design"]["flow"]["value"] for s in ("S4", "S6", "S13")) / feed_t
    elec = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4"))
    print(f"Per t of feed: electricity {per_t(elec):.1f} kWh (P-101 {per_t(out['P1']['duty']):.1f}, K-101 "
          f"{per_t(out['P2']['duty']):.1f}, K-201 {per_t(out['P3']['duty']):.1f}, fans and pumps {per_t(out['P4']['duty']):.1f}); "
          f"steam consumed {steam_in:.0f} kg; steam raised {stx / feed_t:.0f} kg ({per_t(q5 + q6):.0f} kWh: WHB "
          f"{per_t(q5):.0f}, slurry {per_t(q6):.0f}; {h_steam / 1000:.0f} kJ/kg from {BFW_T - 273.15:.0f} degC BFW); "
          f"cooling water {per_t(q9 + q10 + q11 + q12):.0f} kWh ({(q9 + q10 + q11 + q12) * 3600 / (4.18 * 17) / 1000 / feed_t:.1f} m3 at 17 K); "
          f"air cooling {per_t(q8 + q13):.0f} kWh (overhead {per_t(q8):.0f}, top pumparound {per_t(q13):.0f}); feed preheat {per_t(q1):.0f} kWh; gas plant reboil {per_t(q7):.0f} kWh; fuel 0")

    # lower heating values of the products from the formation enthalpies (to CO2, H2O vapour, SO2),
    # a check on the IPCC defaults the allocation takes (D-010)
    import re
    for sid, name in (("S24", "gasoline"), ("S23", "C3/C4"), ("S22", "dry gas"), ("S25", "LCO"), ("S26", "HCO")):
        lhv = 0.0
        for c, v in n[sid].items():
            el = {e: int(k or 1) for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", COMP[c]["formula"])}
            prod_h = el.get("C", 0) * HF["CO2"] + el.get("H", 0) / 2 * HF["H2O"] + el.get("S", 0) * HF["SO2"]
            lhv += v * (h_ig(c, 298.15) - prod_h)
        print(f"LHV {name} ({sid}): {lhv / mass(n[sid]):.0f} kJ/kg")

    # energy closure: material enthalpies (with formation) + shaft work in = out + heat out
    mats_in = [("S1", "liquid"), ("S4", "vapor"), ("S6", "vapor"), ("S9", "vapor"), ("S13", "vapor")]
    mats_out = [("S12", "vapor"), ("S19", "liquid"), ("S22", "vapor"), ("S23", "liquid"), ("S24", "liquid"),
                ("S25", "liquid"), ("S26", "liquid")]
    shaft = (out["P1"]["duty"] + out["P2"]["duty"] + out["P3"]["duty"]) * ETA_MOTOR
    hin = sum(H(n[s], T(s), ph) for s, ph in mats_in) + shaft
    hout = sum(H(n[s], T(s), ph) for s, ph in mats_out) + q3 + q4 + q5 + q6 + q8 + q13 + q9 + q10 + q11 + q12
    print(f"Energy closure: in {hin:.0f} kW, out {hout:.0f} kW, difference {hin - hout:.1f} kW")


def add(*ns: dict[str, float]) -> dict[str, float]:
    o: dict[str, float] = {}
    for x in ns:
        for c, v in x.items():
            o[c] = o.get(c, 0.0) + v
    return o


if __name__ == "__main__":
    main()
