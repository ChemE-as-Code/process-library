"""Energy balance of sulfur-recovery-1 on the propagated material balance (DESIGN.md D-008).

Run: cheme run scripts/balance.py

core's `cheme process propagate` solves the material balance (conversion steps, component
separators, four design specifications) and writes the waste heat boiler's net steam (Q1) as
the conversion duty of R103 on the elements basis. What core does not derive, this script
does, from the propagated streams of process/flowsheet.yaml and the ideal-gas data of
process/materials.yaml (the same data core uses):

- the adiabatic outlet temperatures of the lumped furnace steps R101 and R102 (intermediate
  states of the model, L-2), of the converters R201, R202 and R301 and of the mixer M301;
- the reheater duties Q2 to Q4 (HP steam) and the sulfur condenser duties Q5 to Q8 (LP steam):
  the gas cooled and the sulfur condensed, with the enthalpy of liquid sulfur from thermo
  0.6.1 (solid heat capacity PERRY151 to the melting point, heat of fusion, liquid heat
  capacity WEBBOOK_SHOMATE; L-3);
- the blowers' and the sulfur pump's power and the blowers' discharge temperatures;
- the incinerator's natural gas, solved so that the adiabatic incinerator reaches the flue
  gas temperature of S26 with the excess air of the flowsheet's `incinerator-air` spec.

It also prints checks that are not flowsheet values: the sulfur recovery per stage, the
furnace's adiabatic temperature with the sulfur as S2 (the species at furnace temperature),
Q1 recomputed, the steam in kg and the plant's energy closure.

When BALANCE_OUTPUT names a file, the values the flowsheet cites are written there as JSON
(balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml
from CoolProp.CoolProp import PropsSI
from scipy.optimize import brentq
from thermo.chemical import Chemical

ROOT = Path(__file__).resolve().parents[1]
R = 8.314462618  # kJ/(kmol K)
T0 = 298.15

MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
FS = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
IG = {c["id"]: c["ideal_gas"] for c in MATS["components"]}
MW = {c["id"]: c["molar_mass"] for c in MATS["components"]}
# S2, only for the furnace temperature check (not a flowsheet component): chemicals 1.5.2,
# `cheme chemistry thermo --fit 298.15,2200 23550-45-0` (dHf_298 CRC, cp fitted to TRCIG)
IG["S2"] = {"dHf_298": 128600.0, "cp_R": [3.25545, 0.00310912, -3.11168e-06, 1.50885e-09, -2.66777e-13]}

BFW_T = 378.15     # K, boiler feed water from the deaerator, ASSUMED (D-008)
ETA_BLOWER = 0.75  # isentropic, ASSUMED (D-008)
ETA_MOTOR = 0.95   # drive, ASSUMED (D-008)
ETA_PUMP = 0.50    # sulfur pump, ASSUMED (D-008)
RHO_SULFUR = 1790.0  # kg/m3, liquid sulfur near 430 K, ASSUMED round value (D-008)

# liquid sulfur per kmol S relative to rhombic sulfur at 298.15 K (the elements basis)
_S = Chemical("7704-34-9")
T_MELT = 388.36  # K, monoclinic sulfur (CRC); thermo's own Tm for this CAS is not sulfur's


def h_sulfur_liquid(T: float) -> float:
    """kJ/kmol of S atoms; thermo 0.6.1: solid PERRY151, heat of fusion, liquid WEBBOOK_SHOMATE."""
    solid = _S.HeatCapacitySolid.T_dependent_property_integral(T0, T_MELT)
    liquid = _S.HeatCapacityLiquid.T_dependent_property_integral(T_MELT, T)
    return solid + _S.Hfusm + liquid  # J/mol = kJ/kmol


def cp_int(a: list[float], T1: float, T2: float) -> float:
    return R * sum(c / (k + 1) * (T2 ** (k + 1) - T1 ** (k + 1)) for k, c in enumerate(a))


def cpT_int(a: list[float], T1: float, T2: float) -> float:
    s = a[0] * math.log(T2 / T1)
    s += sum(c / k * (T2 ** k - T1 ** k) for k, c in enumerate(a) if k > 0)
    return R * s


def h_gas(c: str, T: float) -> float:
    return IG[c]["dHf_298"] + cp_int(IG[c]["cp_R"], T0, T)


def H_gas(n: dict[str, float], T: float) -> float:
    return sum(v * h_gas(c, T) for c, v in n.items() if v)


def stream(sid: str) -> dict:
    for s in FS["streams"]:
        if s["id"] == sid:
            return s["state"]["design"]
    raise KeyError(sid)


def kmol(sid: str) -> dict[str, float]:
    st = stream(sid)
    x = st["composition"]["values"]
    assert st["composition"]["basis"] == "mole_fraction"
    m = sum(x[c] * MW[c] for c in x)
    n = st["flow"]["value"] / m
    return {c: n * v for c, v in x.items() if v}


def T(sid: str) -> float:
    return stream(sid)["temperature"]["value"]


def P(sid: str) -> float:
    return stream(sid)["pressure"]["value"]


def adiabatic(H_in: float, n_out: dict[str, float], lo: float = 300.0, hi: float = 2200.0) -> float:
    return brentq(lambda t: H_gas(n_out, t) - H_in, lo, hi, xtol=1e-6)


def blower(sid_in: str, p_out: float) -> tuple[float, float]:
    """Discharge temperature (K) and electric power (kW) of one stage on ideal-gas air."""
    n, t1, p1 = kmol(sid_in), T(sid_in), P(sid_in)
    tot = sum(n.values())

    def ds(t2):
        return sum(v / tot * cpT_int(IG[c]["cp_R"], t1, t2) for c, v in n.items()) - R * math.log(p_out / p1)

    t2s = brentq(ds, t1, t1 + 300)
    dh = (H_gas(n, t2s) - H_gas(n, t1)) / ETA_BLOWER
    t2 = adiabatic(H_gas(n, t1) + dh, n, t1, t1 + 400)
    return t2, dh / 3600.0 / ETA_MOTOR


def condenser(sid_in: str, t_in: float, sid_gas: str, sid_liq: str) -> float:
    """kW removed: the inlet gas at t_in to the outlet gas and the liquid sulfur."""
    gas, liq = kmol(sid_gas), kmol(sid_liq)
    h_out = H_gas(gas, T(sid_gas)) + liq.get("S8", 0.0) * 8 * h_sulfur_liquid(T(sid_liq))
    return (H_gas(kmol(sid_in), t_in) - h_out) / 3600.0


def heater(sid_in: str, sid_out: str) -> float:
    return (H_gas(kmol(sid_out), T(sid_out)) - H_gas(kmol(sid_in), T(sid_in))) / 3600.0


def main() -> None:
    out: dict[str, dict] = {}

    # blowers
    t3, p1 = blower("S2", P("S3"))
    t18, p2 = blower("S17", P("S18"))
    out["S3"] = {"temperature": round(t3, 2)}
    out["S18"] = {"temperature": round(t18, 2)}
    out["P1"] = {"duty": round(p1, 1)}
    out["P2"] = {"duty": round(p2, 2)}
    sulfur_kg_h = stream("S28")["flow"]["value"]
    p3 = sulfur_kg_h / RHO_SULFUR * (P("S28") - P("S27")) / 3600.0 / ETA_PUMP
    out["P3"] = {"duty": round(p3, 3)}

    # lumped furnace states (adiabatic)
    h_feed = H_gas(kmol("S1"), T("S1")) + H_gas(kmol("S3"), t3)
    t4 = adiabatic(h_feed, kmol("S4"))
    t5 = adiabatic(h_feed, kmol("S5"))
    out["S4"] = {"temperature": round(t4, 2)}
    out["S5"] = {"temperature": round(t5, 2)}

    # Claus stages
    q5 = condenser("S6", T("S6"), "S7", "S8")
    q2 = heater("S7", "S9")
    t10 = adiabatic(H_gas(kmol("S9"), T("S9")), kmol("S10"))
    q6 = condenser("S10", t10, "S11", "S12")
    q3 = heater("S11", "S13")
    t14 = adiabatic(H_gas(kmol("S13"), T("S13")), kmol("S14"))
    q7 = condenser("S14", t14, "S15", "S16")
    # selective oxidation
    h19 = H_gas(kmol("S15"), T("S15")) + H_gas(kmol("S18"), t18)
    t19 = adiabatic(h19, kmol("S19"))
    q4 = (H_gas(kmol("S20"), T("S20")) - h19) / 3600.0
    t21 = adiabatic(H_gas(kmol("S20"), T("S20")), kmol("S21"))
    q8 = condenser("S21", t21, "S22", "S23")
    for sid, t in (("S10", t10), ("S14", t14), ("S19", t19), ("S21", t21)):
        out[sid] = {"temperature": round(t, 2)}
    for qid, q in (("Q2", q2), ("Q3", q3), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7), ("Q8", q8)):
        out[qid] = {"duty": round(q, 1)}

    # incinerator: the fuel for the flue gas temperature, with the air of the O2 spec
    tg, t_tg = kmol("S22"), T("S22")
    air = kmol("S25")
    air_tot = sum(air.values())
    y_air = {c: v / air_tot for c, v in air.items()}
    y_o2 = next(s for s in FS["specs"] if s["id"] == "incinerator-air")["target"]["value"]
    t_flue = T("S26")

    def flue(fuel_kmol: float) -> tuple[dict, float]:
        n = dict(tg)
        h2s, s8 = n.pop("H2S", 0.0), n.pop("S8", 0.0)
        n["SO2"] = n.get("SO2", 0.0) + h2s + 8 * s8
        n["H2O"] = n.get("H2O", 0.0) + h2s + 2 * fuel_kmol
        n["CO2"] = n.get("CO2", 0.0) + fuel_kmol
        n["O2"] = n.get("O2", 0.0) - 1.5 * h2s - 8 * s8 - 2 * fuel_kmol
        base = sum(n.values())
        a = (y_o2 * base - n["O2"]) / (y_air["O2"] - y_o2)
        for c, y in y_air.items():
            n[c] = n.get(c, 0.0) + a * y
        return n, a

    def residual(fuel_kmol: float) -> float:
        n, a = flue(fuel_kmol)
        h_in = H_gas(tg, t_tg) + fuel_kmol * h_gas("CH4", T("S24")) + H_gas({c: a * y for c, y in y_air.items()}, T("S25"))
        return H_gas(n, t_flue) - h_in

    fuel = brentq(residual, 0.0, 200.0)
    fuel_kg_h = fuel * MW["CH4"]
    out["S24"] = {"flow": round(fuel_kg_h, 2)}

    if target := os.environ.get("BALANCE_OUTPUT"):
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")

    # ------------------------------------------------------------------ checks (printed only)
    s_feed = kmol("S1")["H2S"]
    stages = [("thermal stage (E-101)", "S8"), ("first Claus stage (E-201)", "S12"),
              ("second Claus stage (E-202)", "S16"), ("selective oxidation (E-301)", "S23")]
    print("Sulfur recovery, % of the S in the acid gas (cumulative):")
    cum = 0.0
    for name, sid in stages:
        s = kmol(sid).get("S8", 0.0) * 8
        cum += s
        print(f"  {name:30s} {100 * s / s_feed:6.2f}   cumulative {100 * cum / s_feed:6.2f}")
    print(f"  H2S burnt in the furnace: {100 * (s_feed - kmol('S5')['H2S']) / s_feed:.2f} % of the H2S")

    # furnace temperature with the furnace's sulfur as S2 (check against AP-42 and SRC-3)
    n6 = kmol("S6")
    n_s2 = {c: v for c, v in n6.items() if c != "S8"}
    n_s2["S2"] = 4 * n6.get("S8", 0.0)
    t_furnace = adiabatic(h_feed, n_s2, 600, 2200)
    print(f"Furnace adiabatic temperature, sulfur as S2: {t_furnace:.0f} K ({t_furnace - 273.15:.0f} degC)")

    q1 = (h_feed - H_gas(n6, T("S6"))) / 3600.0 - q2 - q3 - q4
    print(f"Q1 net HP steam (cross-check of core's conversion duty): {q1:.1f} kW")
    whb_gross = (h_feed - H_gas(n6, T("S6"))) / 3600.0
    print(f"Waste heat boiler gross {whb_gross:.1f} kW, reheaters {q2 + q3 + q4:.1f} kW")

    # steam in kg: saturated steam raised from boiler feed water at 378.15 K (D-008), IAPWS-95
    def dh_steam(p_kpa: float) -> float:  # kJ/kg
        h_v = PropsSI("H", "P", p_kpa * 1000, "Q", 1, "Water")
        h_w = PropsSI("H", "P", p_kpa * 1000, "T", BFW_T, "Water")
        return (h_v - h_w) / 1000.0

    lps_kw = q5 + q6 + q7 + q8
    print(f"LP steam (condensers) {lps_kw:.1f} kW")
    s_t_h = sulfur_kg_h / 1000.0
    hp_kg, gross_kg = q1 * 3600 / dh_steam(4500), whb_gross * 3600 / dh_steam(4500)
    lp_kg = lps_kw * 3600 / dh_steam(450)
    print(f"Per t of sulfur: HP net {q1 / s_t_h:.1f} kWh ({hp_kg / s_t_h:.0f} kg; gross {gross_kg / s_t_h:.0f} kg), "
          f"LP {lps_kw / s_t_h:.1f} kWh ({lp_kg / s_t_h:.0f} kg), steam produced gross {(gross_kg + lp_kg) / s_t_h:.0f} kg, "
          f"exported {(hp_kg + lp_kg) / s_t_h:.0f} kg")
    lhv_ch4 = -(IG["CO2"]["dHf_298"] + 2 * IG["H2O"]["dHf_298"] - IG["CH4"]["dHf_298"])  # kJ/kmol
    print(f"  electricity {(p1 + p2 + p3) / s_t_h:.1f} kWh, natural gas {fuel_kg_h / s_t_h:.2f} kg "
          f"({fuel * lhv_ch4 / 1000 / s_t_h:.0f} MJ LHV), fuel / acid gas {100 * fuel_kg_h / stream('S1')['flow']['value']:.2f} % by mass")

    # energy closure of the plant (ideal gas + liquid sulfur, elements basis)
    h_in = (H_gas(kmol("S1"), T("S1")) + H_gas(kmol("S2"), T("S2")) + H_gas(kmol("S17"), T("S17"))
            + fuel * h_gas("CH4", T("S24")) + H_gas(air, T("S25")))
    h_out = H_gas(kmol("S26"), T("S26")) + kmol("S28")["S8"] * 8 * h_sulfur_liquid(T("S28"))
    q_out = q1 + lps_kw
    w_in = (p1 + p2) * ETA_MOTOR  # shaft work into the gas
    print(f"Plant closure: in {h_in / 3600:.1f} kW + blower work {w_in:.1f} kW = out {h_out / 3600:.1f} kW + steam {q_out:.1f} kW; "
          f"residual {(h_in / 3600 + w_in - h_out / 3600 - q_out):.2f} kW")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
