"""Energy balance of lube-base-oils-1 on the propagated material balance (DESIGN.md D-011).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance: the four reactors' conversions, the
component splits of the separators and columns, the recycle gas loop torn at S19 and the dewaxing
gas torn at S20, the design specifications for the make-up hydrogen and the combustion air of the
four heaters. Core has no petroleum enthalpies and no adiabatic outlet temperature for these steps
(L-1, L-5), so this script gives, from the propagated streams of process/flowsheet.yaml:

- the temperatures after the charge and waxy oil pumps, the compressors, the mixers, the four
  adiabatic reactors, the hot sides of E-104, E-101, E-103, E-105 and E-108 and the bottoms of the
  stripper C-102 and the atmospheric stripper C-106;
- every duty and power: Q1, Q3, Q9, Q12 the fired heaters, Q2, Q15, Q16, Q10, Q17 the
  feed/effluent exchangers, Q4 and Q11 the effluent air coolers, Q5 the make-up compressor's
  intercoolers, Q6 and Q13 the stripper condensers, Q7, Q8 and Q14 the fractionators' heat removal
  to air and to cooling water, P1 to P8 the pumps, compressors and fans;
- the heater fuels S70, S73, S76 and S79 for Q1, Q3, Q9 and Q12 at the flue gas temperatures of
  S72, S75, S78 and S81.

Thermodynamics: Peng-Robinson with all binary interaction parameters zero and the ideal-gas heat
capacities, formation enthalpies and critical constants of thermo 0.6.1 (chemicals 1.5.2) for the
defined surrogate components of process/materials.yaml (D-011); acentric factors by Lee-Kesler
where the data lack one. Enthalpies include the formation enthalpies, so the reactors' heat
release is the same data as the heats of reaction in process/reactions.yaml. This is a screening
method for a hydrocarbon-hydrogen system (no kij, surrogates for petroleum cuts): its numbers are
concept-stage values, not a design.

It prints checks that are not flowsheet values: the yield slate per t of fresh feed, product
sulfur and nitrogen, hydrogen consumption, the Peng-Robinson flashes of the HP separators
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

ETA_PUMP, ETA_COMP, ETA_MOTOR = 0.70, 0.75, 0.95   # ASSUMED (D-011)
FAN_KW_PER_KW = 0.01         # air cooler fan power per kW of duty, ASSUMED (D-011)
T_TOP_C103 = 380.0           # K, overhead of the main fractionator before its condenser, ASSUMED (D-011)
T_TOP_C106 = 400.0           # K, overhead of the atmospheric stripper before its condenser, ASSUMED (D-011)
T_IC = 313.15                # K, make-up compressor intercooling, ASSUMED (D-011)
APPROACH_HOT, APPROACH_COLD = 25.0, 10.0   # K, smallest exchanger approaches accepted, ASSUMED (D-011)
CASING_LOSS = 0.02           # fired heater wall losses, share of the fuel's LHV, ASSUMED (D-012)
LHV_CH4 = 50.01e3            # kJ/kg, chemicals/chemicals.yaml methane (D-012)
RHO_VGO = 931.0              # kg/m3 at 15 degC, the assay's (SRC-2), for Nm3/m3

# ------------------------------------------------------------------ property package (D-011)
IDS = list(COMP)
consts, props = ChemicalConstantsPackage.from_IDs([str(COMP[c]["cas"]) for c in IDS])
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
    """kJ/h of a stream that carries free (wash or condensed) water: the water as its own phase.

    The vapour-liquid flash cannot hold a second liquid, and Peng-Robinson without kij would
    dissolve the water in the hydrocarbon liquid; the water is taken as a separate phase (D-011)."""
    water = {"H2O": n.get("H2O", 0.0)}
    rest = {c: v for c, v in n.items() if c != "H2O"}
    return H(rest, t, p_kpa) + H(water, t, p_kpa)


def T_of_H(n: dict[str, float], h: float, p_kpa: float, lo: float = 250.0, hi: float = 900.0) -> float:
    return brentq(lambda t: H(n, t, p_kpa) - h, lo, hi, xtol=1e-4)


def T_of_H_free_water(n: dict[str, float], h: float, p_kpa: float, lo: float, hi: float) -> float:
    return brentq(lambda t: H_free_water(n, t, p_kpa) - h, lo, hi, xtol=1e-4)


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

    # ---------------------------------------------------------- pumps P-101, P-103
    t2, w_p1 = pump(n["S1"], T("S1"), P("S1"), P("S2"))
    out["S2"] = {"temperature": round(t2, 2)}
    out["P1"] = {"duty": round(w_p1 / ETA_MOTOR, 1)}
    t45, w_p6 = pump(n["S35"], T("S35"), P("S35"), P("S45"))
    out["S45"] = {"temperature": round(t45, 2)}
    out["P6"] = {"duty": round(w_p6 / ETA_MOTOR, 1)}

    # ---------------------------------------------------------- compressors and treat gas
    t22, w_k1 = compress(n["S21"], T("S21"), P("S21"), P("S22"), ETA_COMP)
    out["S22"] = {"temperature": round(t22, 2)}
    out["P2"] = {"duty": round(w_k1 / ETA_MOTOR, 1)}
    for sid in ("S3", "S7", "S9"):
        out[sid] = {"temperature": round(t22, 2)}
    ratio = (P("S44") / P("S43")) ** (1 / 3)        # three equal stages (D-011)
    t_in, p_in, w_k2, q_ic = T("S43"), P("S43"), 0.0, 0.0
    for stage in range(3):
        p_out = p_in * ratio
        t_out, w = compress(n["S43"], t_in, p_in, p_out, ETA_COMP)
        w_k2 += w
        if stage < 2:
            q_ic += (H(n["S43"], t_out, p_out) - H(n["S43"], T_IC, p_out)) / 3600.0
            t_in = T_IC
        p_in = p_out
    out["S44"] = {"temperature": round(t_out, 2)}
    out["P3"] = {"duty": round(w_k2 / ETA_MOTOR, 1)}
    out["Q5"] = {"duty": round(q_ic, 1)}
    t44 = t_out

    # ---------------------------------------------------------- oil and combined feed
    h4 = H(n["S2"], t2, P("S4")) + H(n["S3"], t22, P("S4"))
    t4 = T_of_H(n["S4"], h4, P("S4"))
    out["S4"] = {"temperature": round(t4, 2)}

    # ---------------------------------------------------------- E-101, F-101, reactors (adiabatic)
    h5 = H(n["S5"], T("S5"), P("S5"))
    q2 = (h5 - h4) / 3600.0
    out["Q2"] = {"duty": round(q2, 1)}
    h6 = H(n["S6"], T("S6"), P("S6"))
    q1 = (h6 - h5) / 3600.0
    out["Q1"] = {"duty": round(q1, 1)}
    h_in1 = h6 + H(n["S7"], t22, P("S7"))
    t8 = T_of_H(n["S8"], h_in1, P("S8"), 500, 900)
    out["S8"] = {"temperature": round(t8, 2)}
    h_in2 = H(n["S8"], t8, P("S8")) + H(n["S9"], t22, P("S9"))
    t_r2in = T_of_H(add(n["S8"], n["S9"]), h_in2, P("S8"), 400, 900)
    t10 = T_of_H(n["S10"], h_in2, P("S10"), 500, 900)
    out["S10"] = {"temperature": round(t10, 2)}

    # ---------------------------------------------------------- letdown to V-102, isenthalpic
    h16 = H(n["S16"], T("S16"), P("S16"))
    t_lp = brentq(lambda t: H(n["S23"], t, P("S23")) + H(n["S24"], t, P("S24")) - h16, 250.0, 400.0, xtol=1e-4)
    out["S23"] = {"temperature": round(t_lp, 2)}
    out["S24"] = {"temperature": round(t_lp, 2)}

    # ---------------------------------------------------------- E-103 and the stripper C-102
    h85 = H(n["S85"], T("S85"), P("S85"))
    q16 = (h85 - H(n["S24"], t_lp, P("S24"))) / 3600.0
    out["Q16"] = {"duty": round(q16, 1)}
    ovhd = add(n["S26"], n["S27"], n["S28"])
    zs_o, _ = _zs(ovhd)
    t_top = FLASH.flash(VF=1.0, P=1050e3, zs=zs_o).T          # dew point of the overhead (D-010)
    h_in = h85 + H(n["S25"], T("S25"), P("S25"))
    h_ovhd = H(ovhd, t_top, 1050.0)
    t29 = T_of_H(n["S29"], h_in - h_ovhd, P("S29"), 350, 700)
    out["S29"] = {"temperature": round(t29, 2)}
    q6 = (h_ovhd - H(n["S26"], T("S26"), P("S26")) - H(n["S27"], T("S27"), P("S27"))
          - H_free_water(n["S28"], T("S28"), P("S28"))) / 3600.0
    out["Q6"] = {"duty": round(q6, 1)}

    # ---------------------------------------------------------- E-104, the fractionator heater F-102
    h86 = H(n["S86"], T("S86"), P("S86"))
    q15 = (h86 - H(n["S29"], t29, P("S29"))) / 3600.0
    out["Q15"] = {"duty": round(q15, 1)}
    h30 = H(n["S30"], T("S30"), P("S30"))
    q3 = (h30 - h86) / 3600.0
    out["Q3"] = {"duty": round(q3, 1)}

    # ---------------------------------------------------------- effluent train: E-104, E-101, E-103
    h83 = H(n["S10"], t10, P("S83")) - q15 * 3600
    t83 = T_of_H(n["S83"], h83, P("S83"), 300, t10)
    out["S83"] = {"temperature": round(t83, 2)}
    h11 = H(n["S83"], t83, P("S11")) - q2 * 3600
    t11 = T_of_H(n["S11"], h11, P("S11"), 300, t83)
    out["S11"] = {"temperature": round(t11, 2)}
    h84 = H(n["S11"], t11, P("S84")) - q16 * 3600
    t84 = T_of_H(n["S84"], h84, P("S84"), 300, t11)
    out["S84"] = {"temperature": round(t84, 2)}

    # ---------------------------------------------------------- wash water, air cooler E-102
    h13 = H(n["S84"], t84, P("S13")) + H(n["S12"], T("S12"), P("S13"))
    t13 = T_of_H_free_water(n["S13"], h13, P("S13"), 300, t84)
    out["S13"] = {"temperature": round(t13, 2)}
    q4 = (h13 - H_free_water(n["S14"], T("S14"), P("S14"))) / 3600.0
    out["Q4"] = {"duty": round(q4, 1)}
    out["P4"] = {"duty": round(q4 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- main fractionator C-103, adiabatic
    prods = ["S32", "S33"]
    h_in3 = h30 + H(n["S31"], T("S31"), P("S31"))
    h_out3 = (sum(H(n[s], T(s), P(s)) for s in prods) + H_free_water(n["S34"], T("S34"), P("S34"))
              + H(n["S35"], T("S35"), P("S35")))
    q8 = (H(n["S32"], T_TOP_C103, P("S32")) + H_free_water(n["S34"], T_TOP_C103, P("S34"))
          - H(n["S32"], T("S32"), P("S32")) - H_free_water(n["S34"], T("S34"), P("S34"))) / 3600.0
    q7 = (h_in3 - h_out3) / 3600.0 - q8
    out["Q7"] = {"duty": round(q7, 1)}
    out["Q8"] = {"duty": round(q8, 1)}
    out["P5"] = {"duty": round(q7 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- dewaxing section
    h46 = H(n["S44"], t44, P("S46")) + H(n["S45"], t45, P("S46"))
    t46 = T_of_H(n["S46"], h46, P("S46"), 300, 700)
    out["S46"] = {"temperature": round(t46, 2)}
    h47 = H(n["S47"], T("S47"), P("S47"))
    q10 = (h47 - H(n["S46"], t46, P("S46"))) / 3600.0
    out["Q10"] = {"duty": round(q10, 1)}
    h48 = H(n["S48"], T("S48"), P("S48"))
    q9 = (h48 - h47) / 3600.0
    out["Q9"] = {"duty": round(q9, 1)}
    t49 = T_of_H(n["S49"], h48, P("S49"), 450, 800)
    out["S49"] = {"temperature": round(t49, 2)}
    h50 = H(n["S49"], t49, P("S50")) - q10 * 3600
    t50 = T_of_H(n["S50"], h50, P("S50"), 300, t49)
    out["S50"] = {"temperature": round(t50, 2)}
    t51 = T_of_H(n["S51"], H(n["S50"], t50, P("S50")), P("S51"), 450, 800)
    out["S51"] = {"temperature": round(t51, 2)}
    h53 = H(n["S53"], T("S53"), P("S53"))
    h88 = H(n["S88"], T("S88"), P("S88"))
    q17 = (h88 - h53) / 3600.0
    out["Q17"] = {"duty": round(q17, 1)}
    h87 = H(n["S51"], t51, P("S87")) - q17 * 3600
    t87 = T_of_H(n["S87"], h87, P("S87"), 300, t51)
    out["S87"] = {"temperature": round(t87, 2)}
    q11 = (H(n["S87"], t87, P("S52")) - H(n["S52"], T("S52"), P("S52"))) / 3600.0
    out["Q11"] = {"duty": round(q11, 1)}
    out["P7"] = {"duty": round(q11 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- atmospheric stripper C-106, adiabatic
    h_in6 = h88 + H(n["S54"], T("S54"), P("S54"))
    top6 = ["S55", "S56", "S57", "S58"]
    h_top6 = sum(H_free_water(n[s], T_TOP_C106, P(s)) if s == "S58" else H(n[s], T_TOP_C106, P(s)) for s in top6)
    t59 = T_of_H(n["S59"], h_in6 - h_top6, P("S59"), 350, 700)
    out["S59"] = {"temperature": round(t59, 2)}
    q13 = (h_top6 - sum(H_free_water(n[s], T(s), P(s)) if s == "S58" else H(n[s], T(s), P(s)) for s in top6)) / 3600.0
    out["Q13"] = {"duty": round(q13, 1)}

    # ---------------------------------------------------------- F-104 and the vacuum column C-107
    h59 = H(n["S59"], t59, P("S59"))
    h60 = H(n["S60"], T("S60"), P("S60"))
    q12 = (h60 - h59) / 3600.0
    out["Q12"] = {"duty": round(q12, 1)}
    h_in7 = h60 + H(n["S61"], T("S61"), P("S61"))
    h_out7 = (sum(H(n[s], T(s), P(s)) for s in ("S62", "S63", "S64", "S65"))
              + H_free_water(n["S66"], T("S66"), P("S66")))
    q14 = (h_in7 - h_out7) / 3600.0
    out["Q14"] = {"duty": round(q14, 1)}
    out["P8"] = {"duty": round(q14 * FAN_KW_PER_KW, 1)}

    # ---------------------------------------------------------- fired heater fuels (D-012)
    fuels = {}
    for fuel_id, air_id, flue_id, q in (("S70", "S71", "S72", q1), ("S73", "S74", "S75", q3),
                                         ("S76", "S77", "S78", q9), ("S79", "S80", "S81", q12)):
        a0 = STREAMS[air_id]["state"]["design"]["flow"]["value"]
        f0 = STREAMS[fuel_id]["state"]["design"]["flow"]["value"]
        n_air = {c: v / a0 for c, v in n[air_id].items()}        # kmol per kg air
        air_per_fuel = a0 / f0

        def heat_kw(fuel_kg_h: float, n_air=n_air, air_per_fuel=air_per_fuel, flue_id=flue_id) -> float:
            air = {c: v * fuel_kg_h * air_per_fuel for c, v in n_air.items()}
            ch4 = fuel_kg_h / MW["CH4"]
            flue = add(air, {"O2": -2 * ch4, "CO2": ch4, "H2O": 2 * ch4})
            h_i = H({"CH4": ch4}, 298.15, 101.325) + H(air, 298.15, 101.325)
            return ((h_i - H(flue, T(flue_id), P(flue_id))) / 3600.0
                    - CASING_LOSS * fuel_kg_h * LHV_CH4 / 3600.0)

        fuels[fuel_id] = brentq(lambda f, q=q, hk=heat_kw: hk(f) - q, 1.0, 50000.0)
        out[fuel_id] = {"flow": round(fuels[fuel_id], 2)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ---------------------------------------------------------- checks (printed only)
    per_t = lambda kgph: kgph / feed_t
    cuts = {"off-gas": "S37", "LPG": "S39", "naphtha": "S67", "middle distillate": "S68", "light neutral": "S63",
            "medium neutral": "S64", "heavy neutral": "S65", "waxy hydrocrackate": "S35", "H2S": "S41"}
    print("Yields per t of fresh feed (kg): " + ", ".join(f"{k} {per_t(kgh(n[s])):.1f}" for k, s in cuts.items())
          + f"; NH3 in the sour water {per_t(n['S42'].get('NH3', 0) * MW['NH3']):.2f}")
    bo = ("S63", "S64", "S65")
    bo_kg = sum(kgh(n[s]) for s in bo)
    print(f"Base oils {per_t(bo_kg):.1f} kg/t of fresh feed; grades {', '.join(f'{100 * kgh(n[s]) / bo_kg:.1f} %' for s in bo)}")
    for name, sid in (("light", "S63"), ("medium", "S64"), ("heavy", "S65")):
        m = kgh(n[sid])
        s_ppm = sum(n[sid].get(c, 0.0) * MW[c] * f for c, f in (("SUL", 32.06 / MW["SUL"]), ("BNT", 32.06 / MW["BNT"]),
                                                                 ("H2S", 32.06 / MW["H2S"]))) / m * 1e6
        arom = sum(n[sid].get(c, 0.0) * MW[c] for c in ("MAR", "PNA", "DDB", "CBZ", "BNT")) / m
        wax = n[sid].get("PAR", 0.0) * MW["PAR"] / m
        iso = sum(n[sid].get(c, 0.0) * MW[c] for c in ("ISL", "ISM")) / m
        print(f"{name} neutral: aromatics {100 * arom:.2f} wt-% (saturates {100 * (1 - arom):.2f} wt-%), "
              f"S {s_ppm:.1f} mg/kg, n-paraffin wax {100 * wax:.2f} wt-%, isoparaffins {100 * iso:.1f} wt-%")
    h2_in = n["S3"]["H2"] + n["S7"]["H2"] + n["S9"]["H2"]
    h2_hc = (h2_in - n["S10"]["H2"]) * MW["H2"]
    h2_dw = (n["S44"]["H2"] - n["S20"]["H2"]) * MW["H2"]
    print(f"H2 consumed in the hydrocracker reactors {per_t(h2_hc):.2f} kg/t ({h2_hc / MW['H2'] * 22.414 / feed_t:.0f} Nm3/t); "
          f"make-up {per_t(n['S43']['H2'] * MW['H2']):.2f} kg/t H2 ({per_t(kgh(n['S43'])):.2f} kg/t with N2); "
          f"treat gas {h2_in * 22.414 / (feed_t * 1000 / RHO_VGO):.0f} Nm3 H2/m3 of fresh feed; net H2 into the dewaxing "
          f"section {per_t(h2_dw):.2f} kg/t; dewaxing treat gas {n['S44']['H2'] * 22.414 / (kgh(n['S35']) / 1000 / 0.85):.0f} Nm3/m3 "
          f"of waxy oil (at ASSUMED 850 kg/m3)")
    print(f"Recycle gas H2 {100 * n['S19']['H2'] / sum(n['S19'].values()):.2f} mol-%; waxy hydrocrackate "
          f"{100 * kgh(n['S35']) / kgh(n['S1']):.1f} % of the fresh feed")
    for sid, (t, p) in {"S14": (T("S14"), P("S14")), "S52": (T("S52"), P("S52"))}.items():
        nn = {c: v for c, v in n[sid].items() if c not in ("H2O", "NH3")}
        zs, _ = _zs(nn)
        r = FLASH.flash(T=t, P=p * 1e3, zs=zs)
        phases = [(ph, b) for ph, b in zip(r.phases, r.betas)]
        if len(phases) < 2:
            print(f"PR flash of {sid}: one phase only")
            continue
        gas, vf = min(phases, key=lambda pb: pb[0].rho_mass())
        print(f"PR flash of {sid} at {t:.1f} K, {p:.0f} kPa: lighter phase {vf:.4f} of the moles; share to it of:",
              ", ".join(f"{c} {vf * gas.zs[IDS.index(c)] / zs[IDS.index(c)]:.3f}" for c in
                        ("H2", "N2", "CH4", "C2H6", "C3H8", "IC4", "H2S", "NC6", "MCH", "NC8") if zs[IDS.index(c)] > 0))
    print(f"Temperatures: R-101 in {T('S6'):.1f} K, out {t8:.1f} K (rise {t8 - T('S6'):.1f} K); R-102 in "
          f"{t_r2in:.1f} K, out {t10:.1f} K (rise {t10 - t_r2in:.1f} K); R-103 in {T('S48'):.1f} K, out {t49:.1f} K "
          f"(rise {t49 - T('S48'):.1f} K); R-104 in {t50:.1f} K, out {t51:.1f} K (rise {t51 - t50:.1f} K); treat gas {t22:.1f} K; "
          f"E-104 hot out {t83:.1f} K; E-101 hot out {t11:.1f} K; E-103 hot out {t84:.1f} K; stripper top {t_top:.1f} K, "
          f"bottoms {t29:.1f} K; C-106 bottoms {t59:.1f} K; E-105 hot out {t50:.1f} K; E-108 hot out {t87:.1f} K")
    for name, hot_in, cold_out, hot_out, cold_in in (
            ("E-104", t10, T("S86"), t83, t29), ("E-101", t83, T("S5"), t11, t4), ("E-103", t11, T("S85"), t84, t_lp),
            ("E-105", t49, T("S47"), t50, t46), ("E-108", t51, T("S88"), t87, T("S53"))):
        print(f"{name}: hot-end approach {hot_in - cold_out:.1f} K, cold-end approach {hot_out - cold_in:.1f} K")
        if hot_in - cold_out < APPROACH_HOT or hot_out - cold_in < APPROACH_COLD:
            raise SystemExit(f"{name}: approach below {APPROACH_HOT} K (hot end) or {APPROACH_COLD} K (cold end)")
    elec = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"))
    fuel = sum(fuels.values())
    steam = sum(kgh(n[s]) for s in ("S25", "S31", "S54", "S61"))
    q_fired = q1 + q3 + q9 + q12
    print(f"Per t of fresh feed: heaters absorbed {q_fired * 3.6 / feed_t:.0f} MJ (F-101 {q1 * 3.6 / feed_t:.0f}, "
          f"F-102 {q3 * 3.6 / feed_t:.0f}, F-103 {q9 * 3.6 / feed_t:.0f}, F-104 {q12 * 3.6 / feed_t:.0f}), fuel "
          f"{fuel * LHV_CH4 / 1000 / feed_t:.0f} MJ LHV ({fuel / feed_t:.2f} kg CH4); electricity {elec / feed_t:.1f} kWh ("
          + ", ".join(f"{k} {out[k]['duty'] / feed_t:.1f}" for k in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"))
          + f"); steam {steam / feed_t:.1f} kg; cooling water {(q6 + q8 + q13) / feed_t:.1f} kWh; air cooling "
          f"{(q4 + q7 + q_ic + q11 + q14) / feed_t:.1f} kWh; heat recovered E-101 {q2 / feed_t:.1f}, E-104 {q15 / feed_t:.1f}, "
          f"E-103 {q16 / feed_t:.1f}, E-105 {q10 / feed_t:.1f}, E-108 {q17 / feed_t:.1f} kWh")
    hc_fuel = (fuels["S70"] + fuels["S73"]) * LHV_CH4 / 1000 / feed_t
    print(f"Hydrocracker part: fuel {hc_fuel:.0f} MJ/t of fresh feed; lube part (F-103, F-104): "
          f"{(fuels['S76'] + fuels['S79']) * LHV_CH4 / 1000 / (kgh(n['S35']) / 1000):.0f} MJ/t of waxy oil")

    # energy closure: material enthalpies (with formation) + heat and shaft power in = out + heat
    # rejected; boundary: the feeds and the products; the separators are component splits at set
    # temperatures, not adiabatic flashes (D-011), so the sum of what they leave open is printed
    mats_in = ["S1", "S12", "S43", "S25", "S31", "S54", "S61"]
    mats_out = ["S37", "S39", "S41", "S67", "S68", "S63", "S64", "S65", "S42"]
    shaft = sum(out[k]["duty"] for k in ("P1", "P2", "P3", "P6")) * ETA_MOTOR
    hin = sum(H(n[s], T(s), P(s)) for s in mats_in) / 3600.0 + q_fired + shaft
    hout = (sum(H_free_water(n[s], T(s), P(s)) if s == "S42" else H(n[s], T(s), P(s)) for s in mats_out) / 3600.0
            + q4 + q_ic + q6 + q7 + q8 + q11 + q13 + q14)
    print(f"Energy closure: in {hin:.0f} kW, out {hout:.0f} kW; difference {hin - hout:.1f} kW "
          f"({100 * (hin - hout) / hin:.2f} % of the input), left open by the isothermal splits of the separators and "
          f"amine absorbers, the mixing of the free water and the pressure levels of the outlets")


if __name__ == "__main__":
    main()
