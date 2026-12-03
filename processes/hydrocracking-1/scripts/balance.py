"""Energy balance of hydrocracking-1 on the propagated material balance (DESIGN.md D-008).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance: the two reactors' conversions, the
component splits of the separators and columns, the recycle gas loop torn at S21, the recycle oil
loop torn at S3 and the design specifications for the make-up hydrogen, the bleed and the
combustion air of the two heaters. Core has no petroleum enthalpies and no adiabatic outlet
temperature for these steps (L-1, L-5), so this script gives, from the propagated streams of
process/flowsheet.yaml:

- the temperatures after the charge and recycle oil pumps, the compressors, the mixers, the two
  adiabatic reactors, the hot sides of E-101, E-104 and E-103 and the stripper bottoms;
- every duty and power: Q1 and Q6 the fired heaters, Q2 the feed/effluent exchanger, Q10 the
  fractionator feed/effluent exchanger, Q3 the stripper feed/effluent exchanger, Q4 the effluent
  air cooler, Q5 the make-up compressor's intercoolers, Q7 the stripper overhead condenser, Q8 and
  Q9 the fractionator's heat removal to air and to cooling water, P1 to P6 the pumps, compressors
  and air cooler fans;
- the heater fuels S52 and S55 for Q1 and Q6 at the flue gas temperatures of S54 and S57.

Thermodynamics: Peng-Robinson with all binary interaction parameters zero and the ideal-gas heat
capacities, formation enthalpies and critical constants of thermo 0.6.1 (chemicals 1.5.2) for the
defined surrogate components of process/materials.yaml (D-008); acentric factors by Lee-Kesler
where the data lack one. Enthalpies include the formation enthalpies, so the reactors' heat
release is the same data as the heats of reaction in process/reactions.yaml. This is a screening
method for a hydrocarbon-hydrogen system (no kij, surrogates for petroleum cuts): its numbers are
concept-stage values, not a design.

It prints checks that are not flowsheet values: the yield slate per t of fresh feed, product
sulfur and nitrogen, hydrogen consumption, the Peng-Robinson flashes of the HP and LP separators
against the assumed splits, the exchanger approaches, per-tonne utilities and the energy closure.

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
T_AIR_OUT = 333.15           # K, products leave the fractionator's air coolers, ASSUMED (D-008)
T_IC = 313.15                # K, make-up compressor intercooling, ASSUMED (D-008)
APPROACH_HOT, APPROACH_COLD = 25.0, 10.0   # K, smallest exchanger approaches accepted, ASSUMED (D-008)
CASING_LOSS = 0.02           # fired heater wall losses, share of the fuel's LHV, ASSUMED (D-009)
LHV_CH4 = 50.01e3            # kJ/kg, chemicals/chemicals.yaml methane (D-009)
RHO_VGO = 931.0              # kg/m3 at 15 degC, the assay's (SRC-2), for Nm3/m3

# ------------------------------------------------------------------ property package (D-008)
IDS = list(COMP)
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


def kgh(n: dict[str, float]) -> float:
    return sum(v * MW[c] for c, v in n.items())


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
    if not n:
        return 0.0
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


def T_of_H(n: dict[str, float], h: float, p_kpa: float, lo: float = 250.0, hi: float = 900.0) -> float:
    return brentq(lambda t: H(n, t, p_kpa) - h, lo, hi, xtol=1e-4)


def compress(n: dict[str, float], t1: float, p1: float, p2: float, eta: float) -> tuple[float, float]:
    """Outlet T and shaft power kW of an adiabatic compressor with isentropic efficiency eta."""
    zs, _ = _zs(n)
    s1 = FLASH.flash(T=t1, P=p1 * 1e3, zs=zs).S()
    t_s = brentq(lambda t: FLASH.flash(T=t, P=p2 * 1e3, zs=zs).S() - s1, t1, t1 + 400, xtol=1e-4)
    h1 = H(n, t1, p1)
    dh = (H(n, t_s, p2) - h1) / eta
    return T_of_H(n, h1 + dh, p2, t1, t1 + 500), dh / 3600.0


def pump(n: dict[str, float], t1: float, p1: float, p2: float) -> tuple[float, float]:
    """Outlet T and shaft power kW of a liquid pump (incompressible, efficiency ETA_PUMP)."""
    zs, tot = _zs(n)
    rho = FLASH.flash(T=t1, P=p1 * 1e3, zs=zs).rho_mass()
    w = kgh(n) / rho * (p2 - p1) / 3600.0 / ETA_PUMP
    t2 = T_of_H(n, H(n, t1, p1) + w * 3600, p2, t1, t1 + 30)
    return t2, w


def main() -> None:
    out: dict[str, dict] = {}
    n = {sid: kmolh(sid) for sid in STREAMS if STREAMS[sid].get("kind") != "energy"}
    feed_t = kgh(n["S1"]) / 1000.0

    # ---------------------------------------------------------- pumps P-101, P-102
    t2, w_p1 = pump(n["S1"], T("S1"), P("S1"), P("S2"))
    out["S2"] = {"temperature": round(t2, 2)}
    out["P1"] = {"duty": round(w_p1 / ETA_MOTOR, 1)}
    t3, w_p2 = pump(n["S44"], T("S44"), P("S44"), P("S3"))
    out["S3"] = {"temperature": round(t3, 2)}
    out["P2"] = {"duty": round(w_p2 / ETA_MOTOR, 1)}

    # ---------------------------------------------------------- compressors and treat gas
    t23, w_k1 = compress(n["S21"], T("S21"), P("S21"), P("S23"), ETA_COMP)
    out["S23"] = {"temperature": round(t23, 2)}
    out["P3"] = {"duty": round(w_k1 / ETA_MOTOR, 1)}
    ratio = (P("S25") / P("S24")) ** (1 / 3)        # three equal stages (D-008)
    t_in, p_in, w_k2, q_ic = T("S24"), P("S24"), 0.0, 0.0
    for stage in range(3):
        p_out = p_in * ratio
        t_out, w = compress(n["S24"], t_in, p_in, p_out, ETA_COMP)
        w_k2 += w
        if stage < 2:
            q_ic += (H(n["S24"], t_out, p_out) - H(n["S24"], T_IC, p_out)) / 3600.0
            t_in = T_IC
        p_in = p_out
    out["S25"] = {"temperature": round(t_out, 2)}
    out["P4"] = {"duty": round(w_k2 / ETA_MOTOR, 1)}
    out["Q5"] = {"duty": round(q_ic, 1)}
    h26 = H(n["S23"], t23, P("S26")) + H(n["S25"], t_out, P("S26"))
    t26 = T_of_H(n["S26"], h26, P("S26"))
    for sid in ("S26", "S5", "S9", "S11"):
        out[sid] = {"temperature": round(t26, 2)}

    # ---------------------------------------------------------- oil and combined feed
    h4 = H(n["S2"], t2, P("S4")) + H(n["S3"], t3, P("S4"))
    t4 = T_of_H(n["S4"], h4, P("S4"))
    out["S4"] = {"temperature": round(t4, 2)}
    h6 = h4 + H(n["S5"], t26, P("S6"))
    t6 = T_of_H(n["S6"], h6, P("S6"))
    out["S6"] = {"temperature": round(t6, 2)}

    # ---------------------------------------------------------- reactors, adiabatic
    h_in1 = H(n["S8"], T("S8"), P("S8")) + H(n["S9"], t26, P("S9"))
    t10 = T_of_H(n["S10"], h_in1, P("S10"), 500, 900)
    out["S10"] = {"temperature": round(t10, 2)}
    h_in2 = H(n["S10"], t10, P("S10")) + H(n["S11"], t26, P("S11"))
    t_r2in = T_of_H(add(n["S10"], n["S11"]), h_in2, P("S10"), 400, 900)
    t12 = T_of_H(n["S12"], h_in2, P("S12"), 500, 900)
    out["S12"] = {"temperature": round(t12, 2)}

    # ---------------------------------------------------------- E-101 and the charge heater F-101
    t7 = T("S7")
    h7 = H(n["S7"], t7, P("S7"))
    q2 = (h7 - h6) / 3600.0
    q1 = (H(n["S8"], T("S8"), P("S8")) - h7) / 3600.0
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q1"] = {"duty": round(q1, 1)}

    # ---------------------------------------------------------- letdown to V-102, isenthalpic
    h19 = H(n["S19"], T("S19"), P("S19"))
    t_lp = brentq(lambda t: H(n["S27"], t, P("S27")) + H(n["S28"], t, P("S28")) - h19, 250.0, 400.0, xtol=1e-4)
    out["S27"] = {"temperature": round(t_lp, 2)}
    out["S28"] = {"temperature": round(t_lp, 2)}

    # ---------------------------------------------------------- stripper C-102, adiabatic column
    ovhd = add(n["S31"], n["S32"], n["S33"])
    zs_o, _ = _zs(ovhd)
    t_top = FLASH.flash(VF=1.0, P=1050e3, zs=zs_o).T          # dew point of the overhead (D-007)
    h_in = H(n["S29"], T("S29"), P("S29")) + H(n["S30"], T("S30"), P("S30"))
    h_ovhd = H(ovhd, t_top, 1050.0)
    t34 = T_of_H(n["S34"], h_in - h_ovhd, P("S34"), 350, 700)
    out["S34"] = {"temperature": round(t34, 2)}
    q7 = (h_ovhd - H(n["S31"], T("S31"), P("S31")) - H(n["S32"], T("S32"), P("S32"))
          - H_free_water(n["S33"], T("S33"), P("S33"))) / 3600.0
    out["Q7"] = {"duty": round(q7, 1)}

    # ---------------------------------------------------------- E-104 and the fractionator heater F-102
    h58 = H(n["S58"], T("S58"), P("S58"))
    q10 = (h58 - H(n["S34"], t34, P("S34"))) / 3600.0
    out["Q10"] = {"duty": round(q10, 1)}

    # ---------------------------------------------------------- effluent train: E-104, then E-101
    h13 = H(n["S12"], t12, P("S13")) - q10 * 3600
    t13 = T_of_H(n["S13"], h13, P("S13"), 300, t12)
    out["S13"] = {"temperature": round(t13, 2)}
    h14 = H(n["S13"], t13, P("S14")) - q2 * 3600
    t14 = T_of_H(n["S14"], h14, P("S14"), 300, t13)
    out["S14"] = {"temperature": round(t14, 2)}
    q6 = (H(n["S35"], T("S35"), P("S35")) - h58) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # ---------------------------------------------------------- E-103, wash water, air cooler E-102
    q3 = (H(n["S29"], T("S29"), P("S29")) - H(n["S28"], t_lp, P("S28"))) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}
    h59 = H(n["S14"], t14, P("S59")) - q3 * 3600
    t59 = T_of_H(n["S59"], h59, P("S59"), 300, t14)
    out["S59"] = {"temperature": round(t59, 2)}
    h16 = h59 + H(n["S15"], T("S15"), P("S16"))
    t16 = brentq(lambda t: H_free_water(n["S16"], t, P("S16")) - h16, 300, t59, xtol=1e-4)
    out["S16"] = {"temperature": round(t16, 2)}
    q4 = (h16 - H_free_water(n["S17"], T("S17"), P("S17"))) / 3600.0
    out["Q4"] = {"duty": round(q4, 1)}
    out["P5"] = {"duty": round(q4 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- main fractionator C-103, adiabatic
    prods = ["S37", "S38", "S39", "S40"]
    h_in3 = H(n["S35"], T("S35"), P("S35")) + H(n["S36"], T("S36"), P("S36"))
    h_out3 = (sum(H(n[s], T(s), P(s)) for s in prods) + H(n["S41"], T("S41"), P("S41"))
              + H(n["S42"], T("S42"), P("S42")))
    q9 = (sum(H(n[s], T_AIR_OUT, P(s)) - H(n[s], T(s), P(s)) for s in prods)
          + H(n["S41"], T_AIR_OUT, P("S41")) - H(n["S41"], T("S41"), P("S41"))) / 3600.0
    q8 = (h_in3 - h_out3) / 3600.0 - q9
    out["Q8"] = {"duty": round(q8, 1)}
    out["Q9"] = {"duty": round(q9, 1)}
    out["P6"] = {"duty": round(q8 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- fired heater fuels (D-009)
    for fuel_id, air_id, flue_id, q in (("S52", "S53", "S54", q1), ("S55", "S56", "S57", q6)):
        f0 = STREAMS[fuel_id]["state"]["design"]["flow"]["value"]
        a0 = STREAMS[air_id]["state"]["design"]["flow"]["value"]
        n_air = {c: v / a0 for c, v in n[air_id].items()}        # kmol per kg air
        air_per_fuel = a0 / f0

        def heat_kw(fuel_kg_h: float) -> float:
            air = {c: v * fuel_kg_h * air_per_fuel for c, v in n_air.items()}
            ch4 = fuel_kg_h / MW["CH4"]
            flue = add(air, {"O2": -2 * ch4, "CO2": ch4, "H2O": 2 * ch4})
            h_in = H({"CH4": ch4}, 298.15, 101.325) + H(air, 298.15, 101.325)
            return ((h_in - H(flue, T(flue_id), P(flue_id))) / 3600.0
                    - CASING_LOSS * fuel_kg_h * LHV_CH4 / 3600.0)

        out[fuel_id] = {"flow": round(brentq(lambda f: heat_kw(f) - q, 1.0, 50000.0), 2)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ---------------------------------------------------------- checks (printed only)
    per_t = lambda kgph: kgph / feed_t
    cuts = {"off-gas": "S46", "LPG": "S48", "light naphtha": "S37", "heavy naphtha": "S38",
            "kerosene": "S39", "diesel": "S40", "bleed": "S43", "H2S": "S50"}
    print("Yields per t of fresh feed (kg): " + ", ".join(f"{k} {per_t(kgh(n[s])):.1f}" for k, s in cuts.items())
          + f"; NH3 in the sour water {per_t(n['S51'].get('NH3', 0) * MW['NH3']):.2f}")
    hc = {c: sum(n[s].get(c, 0.0) for s in ("S46", "S48")) for c in ("CH4", "C2H6", "C3H8", "IC4")}
    print(f"C1-C2 {per_t(hc['CH4'] * MW['CH4'] + hc['C2H6'] * MW['C2H6']):.2f} kg/t, C3-C4 "
          f"{per_t(hc['C3H8'] * MW['C3H8'] + hc['IC4'] * MW['IC4']):.2f} kg/t (in the off-gas and the LPG)")
    for name, sid in (("kerosene", "S39"), ("diesel", "S40"), ("bleed", "S43")):
        m = kgh(n[sid])
        s_ppm = sum(n[sid].get(c, 0.0) for c in ("SUL", "BNT", "H2S")) * 32.06 / m * 1e6
        n_ppm = sum(n[sid].get(c, 0.0) for c in ("CBZ", "NH3")) * 14.007 / m * 1e6
        h_wt = sum(v * MW["H2"] / 2 * {"H2": 2}.get(c, 0) for c, v in n[sid].items())
        print(f"{name}: S {s_ppm:.1f} mg/kg, N {n_ppm:.1f} mg/kg")
    h2_in = n["S8"]["H2"] + n["S9"]["H2"] + n["S11"]["H2"]
    h2_cons = (h2_in - n["S12"]["H2"]) * MW["H2"]
    print(f"H2 consumed in the reactors {per_t(h2_cons):.2f} kg/t ({h2_cons / MW['H2'] * 22.414 / feed_t:.0f} Nm3/t, "
          f"{h2_cons / MW['H2'] * 22.414 / (feed_t / RHO_VGO * 1000):.0f} Nm3/m3); make-up {per_t(n['S24']['H2'] * MW['H2']):.2f} kg/t; "
          f"treat gas {h2_in * 22.414 / (feed_t * 1000 / RHO_VGO):.0f} Nm3 H2/m3 of fresh feed")
    print(f"Recycle gas H2 {100 * n['S21']['H2'] / sum(n['S21'].values()):.2f} mol-%; combined feed ratio "
          f"{(kgh(n['S1']) + kgh(n['S3'])) / kgh(n['S1']):.3f}")
    heavy = ("PAR", "NAP", "MAR", "PNA", "BNT", "CBZ", "SUL")
    h_in_r = sum(n["S10"].get(c, 0) * MW[c] for c in heavy)
    h_out_r = sum(n["S12"].get(c, 0) * MW[c] for c in heavy)
    print(f"Conversion per pass of the heavy lumps in R-102 {100 * (1 - h_out_r / h_in_r):.1f} %; overall "
          f"{100 * (1 - kgh(n['S43']) / kgh(n['S1'])):.1f} %")
    for sid, (t, p) in {"S17": (T("S17"), P("S17")), "S19": (T("S28"), P("S28"))}.items():
        nn = {c: v for c, v in n[sid].items() if c not in ("H2O", "NH3")} if sid == "S17" else n[sid]
        zs, _ = _zs(nn)
        r = FLASH.flash(T=t, P=p * 1e3, zs=zs)
        # above the mixture's critical region Peng-Robinson may label the hydrogen-rich phase a
        # second liquid: the lighter of two phases is taken as the vapour (D-007)
        phases = [(ph, b) for ph, b in zip(r.phases, r.betas)]
        if len(phases) < 2:
            print(f"PR flash of {sid}: one phase only")
            continue
        gas, vf = min(phases, key=lambda pb: pb[0].rho_mass())
        print(f"PR flash of {sid} at {t:.1f} K, {p:.0f} kPa: lighter phase {vf:.4f} of the moles; share to it of:",
              ", ".join(f"{c} {vf * gas.zs[IDS.index(c)] / zs[IDS.index(c)]:.3f}" for c in
                        ("H2", "N2", "CH4", "C2H6", "C3H8", "IC4", "H2S", "NC6", "MCH", "NC8") if zs[IDS.index(c)] > 0))
    print(f"Temperatures: R-101 in {T('S8'):.1f} K, out {t10:.1f} K (rise {t10 - T('S8'):.1f} K); R-102 in "
          f"{t_r2in:.1f} K, out {t12:.1f} K (rise {t12 - t_r2in:.1f} K); treat gas {t26:.1f} K; oil feed {t4:.1f} K; "
          f"combined feed {t6:.1f} K; E-104 hot out {t13:.1f} K; E-101 cold out {t7:.1f} K, hot out {t14:.1f} K; "
          f"E-103 hot out {t59:.1f} K; stripper top {t_top:.1f} K, bottoms {t34:.1f} K")
    for name, hot_in, cold_out, hot_out, cold_in in (("E-104", t12, T("S58"), t13, t34), ("E-101", t13, t7, t14, t6),
                                                       ("E-103", t14, T("S29"), t59, T("S28"))):
        print(f"{name}: hot-end approach {hot_in - cold_out:.1f} K, cold-end approach {hot_out - cold_in:.1f} K")
        if hot_in - cold_out < APPROACH_HOT or hot_out - cold_in < APPROACH_COLD:
            raise SystemExit(f"{name}: approach below {APPROACH_HOT} K (hot end) or {APPROACH_COLD} K (cold end)")
    elec = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4", "P5", "P6"))
    fuel = out["S52"]["flow"] + out["S55"]["flow"]
    steam = kgh(n["S30"]) + kgh(n["S36"])
    print(f"Per t of fresh feed: heaters absorbed {(q1 + q6) * 3.6 / feed_t:.0f} MJ (F-101 {q1 * 3.6 / feed_t:.0f}, "
          f"F-102 {q6 * 3.6 / feed_t:.0f}), fuel {fuel * LHV_CH4 / 1000 / feed_t:.0f} MJ LHV ({fuel / feed_t:.2f} kg CH4); "
          f"electricity {elec / feed_t:.1f} kWh (" + ", ".join(f"{k} {out[k]['duty'] / feed_t:.1f}" for k in
                                                               ("P1", "P2", "P3", "P4", "P5", "P6"))
          + f"); steam {steam / feed_t:.1f} kg; cooling water {(q7 + q9) / feed_t:.1f} kWh; air cooling "
          f"{(q4 + q8 + q_ic) / feed_t:.1f} kWh; heat recovered E-101 {q2 / feed_t:.1f}, E-104 {q10 / feed_t:.1f}, "
          f"E-103 {q3 / feed_t:.1f} kWh")

    q1_eor = (H(n["S8"], T("S8") + 30.0, P("S8")) - h7) / 3600.0
    print(f"End-of-run check: pretreat inlet 30 K higher ({T('S8') + 30.0:.1f} K) with E-101 unchanged: F-101 "
          f"{q1_eor:.0f} kW ({q1_eor / q1:.1f} x start of run, {q1_eor * 3.6 / feed_t:.0f} MJ/t absorbed)")

    # energy closure: material enthalpies (with formation) + heat and shaft power in = out + heat
    # rejected; boundary: the feeds and the streams that leave the reaction, separation, loop and
    # fractionation sections before the gas treating (whose temperatures are set by hand); the
    # amine absorber's duty is that of S18 to S21 and S22
    mats_in = ["S1", "S15", "S24", "S30", "S36"]
    mats_out = ["S20", "S22", "S27", "S31", "S32", "S33", "S37", "S38", "S39", "S40", "S41", "S43"]
    shaft = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4")) * ETA_MOTOR
    hin = sum(H(n[s], T(s), P(s)) for s in mats_in) / 3600.0 + q1 + q6 + shaft
    hout = (sum(H_free_water(n[s], T(s), P(s)) if s in ("S20", "S33", "S41") else H(n[s], T(s), P(s))
                for s in mats_out) / 3600.0 + q4 + q_ic + q7 + q8 + q9)
    amine = (H(n["S18"], T("S18"), P("S18")) - H(n["S21"], T("S21"), P("S21"))
             - H(n["S22"], T("S22"), P("S22"))) / 3600.0
    # the separators are component splits at a set temperature, not adiabatic flashes: what they
    # and the letdown from the HP to the LP separator (isothermal in the model) leave open
    v101 = (H_free_water(n["S17"], T("S17"), P("S17")) - H(n["S18"], T("S18"), P("S18"))
            - H(n["S19"], T("S19"), P("S19")) - H_free_water(n["S20"], T("S20"), P("S20"))) / 3600.0
    v102 = (H(n["S19"], T("S19"), P("S19")) - H(n["S27"], T("S27"), P("S27"))
            - H(n["S28"], T("S28"), P("S28"))) / 3600.0
    print(f"Energy closure: in {hin:.0f} kW, out {hout:.0f} kW plus {amine:.0f} kW to the HP amine; "
          f"difference {hin - hout - amine:.1f} kW, of which V-101's split {v101:.0f} kW and the letdown "
          f"to V-102 {v102:.0f} kW; {hin - hout - amine - v101 - v102:.1f} kW unexplained")


if __name__ == "__main__":
    main()
