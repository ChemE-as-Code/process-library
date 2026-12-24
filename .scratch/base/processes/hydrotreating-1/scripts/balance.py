"""Energy balance of hydrotreating-1 on the propagated material balance (DESIGN.md D-008).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance: the reactor's conversions, the
component splits of the separators, the recycle loop torn at S17 and the design specifications
for the make-up hydrogen and the combustion air. Core has no petroleum enthalpies and no
adiabatic outlet temperature for these steps (L-1, L-5), so this script gives, from the
propagated streams of process/flowsheet.yaml:

- the temperatures after the charge pump, the compressors, the mixers, the adiabatic reactor,
  the hot sides of E-103 and E-101, the stripper feed after E-106, the stripper bottoms and the
  vacuum drier;
- every duty and power: Q1 heater, Q2 feed/effluent exchanger, Q3 stripper feed heater, Q4 air
  cooler, Q5 stripper overhead and ejector condensers, Q6 product cooler, Q7 make-up compressor
  coolers, Q8 stripper feed/bottoms exchanger, P1 to P4 pump, compressors and air cooler fans;
- the heater fuel S43 for Q1 at the flue gas temperature of S45.

Thermodynamics: Peng-Robinson with all binary interaction parameters zero and the ideal-gas heat
capacities, formation enthalpies and critical constants of thermo 0.6.1 (chemicals 1.5.2) for
the defined surrogate components of process/materials.yaml (D-008). Enthalpies include the
formation enthalpies, so the reactor's heat release is the same data as the heats of reaction in
process/reactions.yaml. This is a screening method for a hydrocarbon-hydrogen system (no kij,
surrogates for a petroleum cut): its numbers are concept-stage values, not a design.

It prints checks that are not flowsheet values: product sulfur, nitrogen and water, hydrogen
consumption, the Peng-Robinson flash of the cold HP separator and the LP drum against the
assumed splits, per-tonne utilities, an end-of-run heater check and the energy closure.

When BALANCE_OUTPUT names a file, the values the flowsheet cites are written there as JSON
(balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml
from chemicals.acentric import LK_omega
from scipy.optimize import brentq
from thermo import CEOSGas, CEOSLiquid, ChemicalConstantsPackage, FlashVL, PRMIX

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
STREAMS = {s["id"]: s for s in FS["streams"]}

ETA_PUMP, ETA_COMP, ETA_MOTOR = 0.70, 0.75, 0.95   # ASSUMED (D-008)
FAN_KW_PER_KW = 0.01         # air cooler fan power per kW of duty, ASSUMED (D-008)
P_DRIER = 20.0               # kPa(a), vacuum drier, ASSUMED (D-007)
APPROACH_HOT = 25.0          # K, smallest E-101 hot-end approach accepted, ASSUMED (D-008)
CASING_LOSS = 0.02           # fired heater wall losses, share of the fuel's LHV, ASSUMED (D-009)
LHV_CH4 = 50.01e3            # kJ/kg, chemicals/chemicals.yaml methane (D-009)

# ------------------------------------------------------------------ property package (D-008)
IDS = [c for c in COMP]
consts, props = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in IDS])
consts = consts.with_new_constants(
    omegas=[o if o is not None else LK_omega(tb, tc, pc) for o, tb, tc, pc in
            zip(consts.omegas, consts.Tbs, consts.Tcs, consts.Pcs)],
    MWs=[COMP[c]["molar_mass"] for c in IDS])
EOS = dict(Tcs=consts.Tcs, Pcs=consts.Pcs, omegas=consts.omegas)
KW = dict(HeatCapacityGases=props.HeatCapacityGases, Hfs=consts.Hfgs, Sfs=[s or 0.0 for s in consts.Sfgs],
          Gfs=[g or 0.0 for g in consts.Gfgs])
FLASH = FlashVL(consts, props, liquid=CEOSLiquid(PRMIX, EOS, **KW), gas=CEOSGas(PRMIX, EOS, **KW))
MW = dict(zip(IDS, consts.MWs))


def kmolh(sid: str) -> dict[str, float]:
    """Component flows of a propagated stream, kmol/h."""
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


def add(*ns: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for n in ns:
        for c, v in n.items():
            out[c] = out.get(c, 0.0) + v
    return out


def _zs(n: dict[str, float]) -> tuple[list[float], float]:
    tot = sum(n.values())
    return [n.get(c, 0.0) / tot for c in IDS], tot


def H(n: dict[str, float], t: float, p_kpa: float) -> float:
    """kJ/h, with formation enthalpies (ideal gas, 298.15 K reference)."""
    zs, tot = _zs(n)
    return FLASH.flash(T=t, P=p_kpa * 1e3, zs=zs).H_reactive() * tot  # J/mol = kJ/kmol


def H_free_water(n: dict[str, float], t: float, p_kpa: float) -> float:
    """kJ/h of a stream that carries free (wash) water: the water as its own phase.

    The vapour-liquid flash cannot hold a second liquid, and Peng-Robinson without kij would
    dissolve the wash water in the hydrocarbon liquid; the water is taken as a separate phase
    (D-008)."""
    water = {"H2O": n.get("H2O", 0.0)}
    rest = {c: v for c, v in n.items() if c != "H2O"}
    return H(rest, t, p_kpa) + H(water, t, p_kpa)


def S(n: dict[str, float], t: float, p_kpa: float) -> float:
    zs, tot = _zs(n)
    return FLASH.flash(T=t, P=p_kpa * 1e3, zs=zs).S()


def T_of_H(n: dict[str, float], h: float, p_kpa: float, lo: float = 250.0, hi: float = 900.0) -> float:
    return brentq(lambda t: H(n, t, p_kpa) - h, lo, hi, xtol=1e-4)


def compress(n: dict[str, float], t1: float, p1: float, p2: float, eta: float) -> tuple[float, float]:
    """Outlet T and shaft power kW of an adiabatic compressor with isentropic efficiency eta."""
    zs, tot = _zs(n)
    s1 = FLASH.flash(T=t1, P=p1 * 1e3, zs=zs).S()
    t_s = brentq(lambda t: FLASH.flash(T=t, P=p2 * 1e3, zs=zs).S() - s1, t1, t1 + 400, xtol=1e-4)
    h1 = H(n, t1, p1)
    dh = (H(n, t_s, p2) - h1) / eta
    return T_of_H(n, h1 + dh, p2, t1, t1 + 500), dh / 3600.0


def main() -> None:
    out: dict[str, dict] = {}
    n = {sid: kmolh(sid) for sid in STREAMS if STREAMS[sid].get("kind") != "energy"}
    feed_t = STREAMS["S1"]["state"]["design"]["flow"]["value"] / 1000.0

    # ---------------------------------------------------------- charge pump P-101
    zs, tot = _zs(n["S1"])
    st1 = FLASH.flash(T=T("S1"), P=P("S1") * 1e3, zs=zs)
    vol = tot * sum(z * MW[c] for z, c in zip(zs, IDS)) / st1.rho_mass()  # m3/h
    w_p = vol * (P("S2") - P("S1")) / 3600.0 / ETA_PUMP                   # kW shaft
    t2 = T_of_H(n["S1"], H(n["S1"], T("S1"), P("S1")) + w_p * 3600, P("S2"), T("S1"), T("S1") + 30)
    out["S2"] = {"temperature": round(t2, 2)}
    out["P1"] = {"duty": round(w_p / ETA_MOTOR, 1)}

    # ---------------------------------------------------------- compressors and treat gas
    t21, w_k1 = compress(n["S17"], T("S17"), P("S17"), P("S21"), ETA_COMP)
    out["S21"] = {"temperature": round(t21, 2)}
    out["P2"] = {"duty": round(w_k1 / ETA_MOTOR, 1)}
    p_mid = (P("S22") * P("S23")) ** 0.5
    t_a, w_a = compress(n["S22"], T("S22"), P("S22"), p_mid, ETA_COMP)
    q_ic = (H(n["S22"], t_a, p_mid) - H(n["S22"], 313.15, p_mid)) / 3600.0
    t23, w_b = compress(n["S22"], 313.15, p_mid, P("S23"), ETA_COMP)
    out["S23"] = {"temperature": round(t23, 2)}
    out["P3"] = {"duty": round((w_a + w_b) / ETA_MOTOR, 1)}
    out["Q7"] = {"duty": round(q_ic, 1)}
    h24 = H(n["S21"], t21, P("S24")) + H(n["S23"], t23, P("S24"))
    t24 = T_of_H(n["S24"], h24, P("S24"))
    for sid in ("S24", "S3", "S7"):
        out[sid] = {"temperature": round(t24, 2)}

    # ---------------------------------------------------------- combined feed
    h4 = H(n["S2"], t2, P("S4")) + H(n["S3"], t24, P("S4"))
    t4 = T_of_H(n["S4"], h4, P("S4"))
    out["S4"] = {"temperature": round(t4, 2)}

    # ---------------------------------------------------------- reactor R-101, adiabatic
    h_in = H(n["S6"], T("S6"), P("S6")) + H(n["S7"], t24, P("S7"))
    t8 = T_of_H(n["S8"], h_in, P("S8"), 550, 800)
    out["S8"] = {"temperature": round(t8, 2)}

    # ---------------------------------------------------------- stripper C-102, adiabatic column
    ovhd = add(n["S29"], n["S30"], n["S31"])
    zs_o, _ = _zs(ovhd)
    t_top = FLASH.flash(VF=1.0, P=P("S29") * 1e3, zs=zs_o).T   # dew point of the overhead (D-007)
    h_in = H(n["S27"], T("S27"), P("S27")) + H(n["S28"], T("S28"), P("S28"))
    h_ovhd = H(ovhd, t_top, P("S32"))
    t32 = T_of_H(n["S32"], h_in - h_ovhd, P("S32"), 350, 650)
    out["S32"] = {"temperature": round(t32, 2)}
    q5_str = (h_ovhd - H(n["S29"], T("S29"), P("S29")) - H(n["S30"], T("S30"), P("S30"))
              - H(n["S31"], T("S31"), P("S31"))) / 3600.0

    # ---------------------------------------------------------- vacuum drier V-104 and ejectors
    steam_ej = n["S33"]
    vap_dry = add(n["S34"], {c: -v for c, v in steam_ej.items()})  # what the drier takes off the bottoms
    h_b = H(n["S32"], t32, P("S32"))
    t35 = T_of_H(n["S35"], h_b - H(vap_dry, t32, P_DRIER), P("S35"), 300, t32 + 1)
    out["S35"] = {"temperature": round(t35, 2)}
    q5_ej = (H(vap_dry, t32, P_DRIER) + H(steam_ej, T("S33"), P("S33")) - H(n["S34"], T("S34"), P("S34"))) / 3600.0
    out["Q5"] = {"duty": round(q5_str + q5_ej, 1)}

    # ---------------------------------------------------------- E-106, E-105
    q8 = (H(n["S35"], t35, P("S35")) - H(n["S47"], T("S47"), P("S47"))) / 3600.0
    out["Q8"] = {"duty": round(q8, 1)}
    t46 = T_of_H(n["S46"], H(n["S26"], T("S26"), P("S46")) + q8 * 3600, P("S46"), 300, t35)
    out["S46"] = {"temperature": round(t46, 2)}
    q6 = (H(n["S47"], T("S47"), P("S47")) - H(n["S36"], T("S36"), P("S36"))) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # ---------------------------------------------------------- effluent: E-103 first, then E-101
    q3 = (H(n["S27"], T("S27"), P("S27")) - H(n["S46"], t46, P("S46"))) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}
    h9 = H(n["S8"], t8, P("S9")) - q3 * 3600
    t9 = T_of_H(n["S9"], h9, P("S9"), 330, t8)
    out["S9"] = {"temperature": round(t9, 2)}
    t5 = T("S5")                                 # E-101 cold outlet, ASSUMED (D-008)
    if t9 - t5 < APPROACH_HOT:
        raise SystemExit(f"E-101 hot-end approach {t9 - t5:.1f} K below {APPROACH_HOT} K")
    h5 = H(n["S5"], t5, P("S5"))
    q2 = (h5 - h4) / 3600.0
    q1 = (H(n["S6"], T("S6"), P("S6")) - h5) / 3600.0
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q1"] = {"duty": round(q1, 1)}
    h10 = H(n["S9"], t9, P("S10")) - q2 * 3600
    t10 = T_of_H(n["S10"], h10, P("S10"), 300, t9)
    out["S10"] = {"temperature": round(t10, 2)}
    if t10 - t4 < 10.0:
        raise SystemExit(f"E-101 cold-end approach {t10 - t4:.1f} K below 10 K")
    h12 = h10 + H(n["S11"], T("S11"), P("S12"))
    t12 = brentq(lambda t: H_free_water(n["S12"], t, P("S12")) - h12, 300, t10, xtol=1e-4)
    out["S12"] = {"temperature": round(t12, 2)}
    q4 = (h12 - H_free_water(n["S13"], T("S13"), P("S13"))) / 3600.0
    out["Q4"] = {"duty": round(q4, 1)}
    out["P4"] = {"duty": round(q4 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- fired heater fuel (D-009)
    air_per_fuel = (STREAMS["S44"]["state"]["design"]["flow"]["value"]
                    / STREAMS["S43"]["state"]["design"]["flow"]["value"])
    n_air = {c: v / STREAMS["S44"]["state"]["design"]["flow"]["value"] for c, v in n["S44"].items()}  # kmol/kg air

    def heat_kw(fuel_kg_h: float) -> float:
        air = {c: v * fuel_kg_h * air_per_fuel for c, v in n_air.items()}
        ch4 = fuel_kg_h / MW["CH4"]
        flue = add(air, {"O2": -2 * ch4, "CO2": ch4, "H2O": 2 * ch4})
        h_in = H({"CH4": ch4}, 298.15, 101.325) + H(air, 298.15, 101.325)
        return (h_in - H(flue, T("S45"), P("S45"))) / 3600.0 - CASING_LOSS * fuel_kg_h * LHV_CH4 / 3600.0

    fuel = brentq(lambda f: heat_kw(f) - q1, 1.0, 20000.0)
    out["S43"] = {"flow": round(fuel, 2)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ---------------------------------------------------------- checks (printed only)
    prod = n["S36"]
    m_prod = sum(v * MW[c] for c, v in prod.items())
    s_prod = sum(prod.get(c, 0.0) for c in ("PBT", "DBT", "DMDBT", "H2S")) * 32.06 / m_prod * 1e6
    n_prod = prod.get("CBZ", 0.0) * 14.007 / m_prod * 1e6 + prod.get("NH3", 0.0) * 14.007 / m_prod * 1e6
    w_prod = prod.get("H2O", 0.0) * MW["H2O"] / m_prod * 1e6
    print(f"ULSD {m_prod / 1000:.2f} t/h: S {s_prod:.1f} mg/kg, N {n_prod:.1f} mg/kg, water {w_prod:.0f} mg/kg")
    h2_in = n["S6"]["H2"] + n["S7"]["H2"]
    print(f"H2 consumed in R-101 {(h2_in - n['S8']['H2']) * MW['H2'] / feed_t:.2f} kg/t; make-up "
          f"{n['S22']['H2'] * MW['H2'] / feed_t:.2f} kg/t; treat gas {h2_in * 22.414 / (feed_t * 1000 / 877):.0f} Nm3 H2/m3")
    rec_h2 = n["S17"]["H2"] / sum(n["S17"].values())
    print(f"Recycle gas H2 {100 * rec_h2:.2f} mol-%")
    for sid, (t, p) in {"S13": (T("S13"), P("S13")), "S15": (T("S25"), P("S25"))}.items():
        zs, tot = _zs(n[sid])
        r = FLASH.flash(T=t, P=p * 1e3, zs=zs)
        gas = r.gas
        if gas is None:
            print(f"PR flash of {sid}: no vapour")
            continue
        vf = r.VF
        print(f"PR flash of {sid} at {t:.1f} K, {p:.0f} kPa: vapour fraction {vf:.4f}; share to vapour of:",
              ", ".join(f"{c} {vf * gas.zs[IDS.index(c)] / zs[IDS.index(c)]:.3f}" for c in
                        ("H2", "N2", "CH4", "C2H6", "C3H8", "NC4", "H2S", "NC7", "NC9") if zs[IDS.index(c)] > 0))
    print(f"Temperatures: reactor in {T('S6'):.1f} K, out {t8:.1f} K (rise {t8 - T('S6'):.1f} K); E-103 hot out "
          f"{t9:.1f} K; E-101 cold out {t5:.1f} K, hot out {t10:.1f} K; stripper top {t_top:.1f} K, bottoms {t32:.1f} K; "
          f"drier out {t35:.1f} K; stripper feed after E-106 {t46:.1f} K")
    per_t = lambda kw: kw / feed_t
    elec = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4"))
    print(f"Per t of feed: heater absorbed {per_t(q1) * 3.6:.0f} MJ, fuel {fuel * LHV_CH4 / 1000 / feed_t:.0f} MJ LHV "
          f"({fuel / feed_t:.2f} kg CH4), electricity {per_t(elec):.1f} kWh (P-101 {per_t(out['P1']['duty']):.1f}, "
          f"K-101 {per_t(out['P2']['duty']):.1f}, K-102 {per_t(out['P3']['duty']):.1f}, fans {per_t(out['P4']['duty']):.1f}), "
          f"steam {(STREAMS['S28']['state']['design']['flow']['value'] + STREAMS['S33']['state']['design']['flow']['value']) / feed_t:.1f} kg, "
          f"cooling water {per_t(out['Q5']['duty'] + q6):.1f} kWh (Q5 {per_t(out['Q5']['duty']):.1f}, Q6 {per_t(q6):.1f}), air cooling {per_t(q4 + q_ic):.1f} kWh")
    print(f"Feed/effluent exchanger {q2:.0f} kW, heater {q1:.0f} kW ({100 * q1 / (q1 + q2):.0f} % of the feed preheat)")
    q1_eor = (H(n["S6"], 663.15, P("S6")) - h5) / 3600.0
    print(f"End-of-run check: reactor inlet 663.15 K (390 degC) with E-101 unchanged: heater {q1_eor:.0f} kW "
          f"({q1_eor / q1:.1f} x start of run, {q1_eor * 3.6 / feed_t:.0f} MJ/t absorbed)")

    # energy closure: material enthalpies (with formation) + power in = out + heat rejected
    # boundary: the feeds and the streams that leave the reaction, separation, loop and
    # stripping sections (before the off-gas collection, whose temperatures are set by hand);
    # the HP amine absorber's cooling of the recycle gas (323 to 318 K) goes to the amine
    mats_in = ["S1", "S11", "S22", "S28", "S33"]
    mats_out = ["S16", "S18", "S25", "S29", "S30", "S31", "S34", "S36"]  # E-106 is internal
    shaft = (out["P1"]["duty"] + out["P2"]["duty"] + out["P3"]["duty"]) * ETA_MOTOR
    hin = sum(H(n[s], T(s), P(s)) for s in mats_in) / 3600.0 + q1 + shaft
    hout = sum(H(n[s], T(s), P(s)) for s in mats_out) / 3600.0 + q4 + q_ic + out["Q5"]["duty"] + q6
    amine = (H(n["S14"], T("S14"), P("S14")) - H(n["S17"], T("S17"), P("S17"))
             - H(n["S18"], T("S18"), P("S18"))) / 3600.0
    print(f"Energy closure: in {hin:.0f} kW, out {hout:.0f} kW plus {amine:.0f} kW to the HP amine; "
          f"difference {hin - hout - amine:.1f} kW")


if __name__ == "__main__":
    main()
