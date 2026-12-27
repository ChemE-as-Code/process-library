"""What core cannot calculate in the propane dehydrogenation plant (DESIGN.md D-007 to D-010).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
fresh propane, the recycle-gas share and the two air flows (design specifications), the side
reactions R101 (a conversion step), the dehydrogenation equilibrium R102, the fireboxes H101 and
the regenerator R201 (conversion steps), the component separators X101, D201, C301, X301, C401
and C402 and the two recycles (tears S17 and S24). It also writes the duties of the fireboxes'
convection-section steam (Q6) and of the regenerator's vent cooler (Q8). This script reads the
propagated streams and gives what core has no model for:

- the heat the heaters give the reactor train: Q2 (the combined feed from the exchanger's outlet
  to the last bed's outlet temperature, with the side reactions; core compares it with R101's own
  conversion duty) and Q3 (the dehydrogenation at the outlet temperature: core writes no duty for
  an equilibrium step, core#403);
- the combined feed's mixing temperature (S4, an adiabatic flash), the combined feed exchanger
  E-101 (Q1) and the effluent's temperature after it (S10);
- the effluent cooler (Q7), the three-stage effluent compressor K-201 (P1, the discharge S12)
  and its coolers (Q9);
- the cold box's net refrigeration with the recycle-gas expander, its refrigeration power (P2)
  and heat rejected (Q10);
- the deethaniser C-401 (bubble point S22, reboiler Q4 from the convection-section steam,
  refrigerated partial condenser in P3 and Q11; the two duties from the stage-by-stage column of
  scripts/c401_column.py, Peng-Robinson, D-015) and the heat-pumped C3 splitter C-402 (bubble
  point S24, heat pump compressor P4, trim condenser Q12);
- the heaters' casing loss Q5 and the small drives (pumps, the regeneration air blower, the
  combustion air fans) in P3.

Thermodynamics (DESIGN.md D-010, SRC-7): ideal-gas enthalpies from process/materials.yaml (the
same data core uses, reference ideal gas at 298.15 K); a liquid's enthalpy is its ideal-gas
enthalpy less each component's heat of vaporization at its temperature (thermo 0.6.1's
EnthalpyVaporization; heats of mixing and the pressure effect left out); phase equilibrium by
Raoult's law with thermo's vapour pressures, hydrogen and methane taken as non-condensable. This
is a screening model for light hydrocarbons at up to 2.7 MPa, not a property package (L-2).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462  # kJ/(kmol K)
T0 = 298.15
CAS = {"C3H8": "74-98-6", "C3H6": "115-07-1", "C2H4": "74-85-1", "C2H6": "74-84-0"}
CONDENSABLE = ("C3H8", "C3H6", "C2H4", "C2H6")  # H2 and CH4 are non-condensable here

# design choices (DESIGN.md D-005 to D-010), ASSUMED unless a source is named
K201_STAGES = 3
K201_EFF = 0.78  # isentropic efficiency, each stage
COOL_K = 313.15  # intercoolers and aftercooler on cooling water
EXPANDER_EFF = 0.80  # recycle-gas expander in the cold box (1200 -> 300 kPa(a))
CARNOT_SHARE = 0.55  # refrigeration COP = 0.55 x Carnot
COLD_BOX_EVAP_K = 238.15  # propylene refrigerant evaporating at -35 degC
DEC_EVAP_K = 263.15  # deethaniser condenser's refrigerant at -10 degC
REJECT_K = 318.15  # refrigerant condensing on cooling water at 45 degC
C401_KPA = 2700.0
# C-401's stages and reflux (per mol of the vapour distillate) are scripts/c401_column.py's (D-015)
C402_TOP_KPA, C402_BOT_KPA = 1000.0, 1100.0
C402_REFLUX = 20.5  # D-014: 1.1 x the stage-by-stage minimum 18.7 on 175 stages, ASSUMED (scripts/c402_column.py)
HP_DT = 8.0  # heat-pump condensing temperature above the splitter bottoms, K
HP_EFF = 0.80  # heat pump compressor, isentropic
CASING_LOSS = 0.015  # of the fired heat (LHV)
PUMP_EFF = 0.65
FAN_DP = 5.0  # kPa, combustion air fans
BLOWER_KPA = 300.0  # regeneration air blower discharge


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    return fs, comps


FS, COMPS = load()
STREAMS = {s["id"]: s for s in FS["streams"]}


def kmol(sid: str) -> dict[str, float]:
    st = STREAMS[sid]["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * COMPS[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / COMPS[c]["molar_mass"] for c, v in x.items()}


def state(sid: str, key: str) -> float:
    return STREAMS[sid]["state"]["design"][key]["value"]


def h_ig(c: str, t: float) -> float:
    """kJ/kmol, ideal gas, formation enthalpy at 298.15 K included (materials.yaml)."""
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    return ig["dHf_298"] + R * sum(a[i] / (i + 1) * (t ** (i + 1) - T0 ** (i + 1)) for i in range(len(a)))


def cp_ig(c: str, t: float) -> float:
    a = COMPS[c]["ideal_gas"]["cp_R"]
    return R * sum(a[i] * t ** i for i in range(len(a)))


def s_ig(c: str, t: float) -> float:
    ig = COMPS[c]["ideal_gas"]
    a = ig["cp_R"]
    return ig["S_298"] + R * (a[0] * math.log(t / T0) + sum(a[i] / i * (t ** i - T0 ** i) for i in range(1, len(a))))


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def psat(c: str, t: float) -> float:
    """kPa."""
    return chem(c).VaporPressure(t) / 1000.0


def hvap(c: str, t: float) -> float:
    """kJ/kmol; 0 above the critical temperature."""
    v = chem(c).EnthalpyVaporization(t)
    return v or 0.0


def h_vap(n: dict[str, float], t: float) -> float:
    """kW of a vapour stream."""
    return sum(v * h_ig(c, t) for c, v in n.items()) / 3600.0


def h_liq(n: dict[str, float], t: float) -> float:
    """kW of a liquid stream (non-condensables dissolved, taken at their gas enthalpy)."""
    return sum(v * (h_ig(c, t) - (hvap(c, t) if c in CONDENSABLE else 0.0)) for c, v in n.items()) / 3600.0


def brent(f, lo: float, hi: float) -> float:
    from scipy.optimize import brentq

    return brentq(f, lo, hi)


def bubble(n: dict[str, float], p: float) -> float:
    tot = sum(n.values())
    return brent(lambda t: sum(v / tot * psat(c, t) for c, v in n.items() if c in CONDENSABLE) / p - 1.0, 180.0, 400.0)


def dew(n: dict[str, float], p: float) -> float:
    """Dew point of the condensables (H2, CH4 non-condensable)."""
    tot = sum(n.values())
    return brent(lambda t: sum(v / tot * p / psat(c, t) for c, v in n.items() if c in CONDENSABLE) - 1.0, 150.0, 400.0)


def flash(n: dict[str, float], p: float, t: float) -> tuple[dict[str, float], dict[str, float]]:
    """Vapour and liquid (kmol/h) of an isothermal flash, Raoult's law."""
    tot = sum(n.values())
    z = {c: v / tot for c, v in n.items()}
    k = {c: (psat(c, t) / p if c in CONDENSABLE else 1.0e6) for c in z}

    def rr(beta: float) -> float:
        return sum(z[c] * (k[c] - 1.0) / (1.0 + beta * (k[c] - 1.0)) for c in z)

    if rr(0.0) <= 0.0:
        return {}, dict(n)
    if rr(1.0) >= 0.0:
        return dict(n), {}
    beta = brent(rr, 0.0, 1.0)
    vap = {c: tot * beta * z[c] * k[c] / (1.0 + beta * (k[c] - 1.0)) for c in z}
    return vap, {c: n[c] - vap[c] for c in z}


def h_two(n: dict[str, float], p: float, t: float) -> float:
    vap, liq = flash(n, p, t)
    return h_vap(vap, t) + h_liq(liq, t)


def gas_compression(n: dict[str, float], t_in: float, p_in: float, p_out: float, eff: float) -> tuple[float, float]:
    """kW and outlet K of one adiabatic ideal-gas stage (entropy-exact on materials.yaml)."""
    tot = sum(n.values())
    y = {c: v / tot for c, v in n.items()}

    def s_mix(t: float, p: float) -> float:
        return sum(yc * (s_ig(c, t) - R * math.log(max(yc, 1e-30) * p / 101.325)) for c, yc in y.items())

    s1 = s_mix(t_in, p_in)
    t_s = brent(lambda t: s_mix(t, p_out) - s1, t_in, t_in + 600.0) if p_out > p_in else brent(lambda t: s_mix(t, p_out) - s1, 20.0, t_in)
    dh_s = h_vap(n, t_s) - h_vap(n, t_in)
    dh = dh_s / eff if p_out > p_in else dh_s * eff
    t_out = brent(lambda t: h_vap(n, t) - h_vap(n, t_in) - dh, 20.0, t_in + 800.0)
    return dh, t_out


def cop(t_evap: float) -> float:
    return CARNOT_SHARE * t_evap / (REJECT_K - t_evap)


def lhv(c: str) -> float:
    """kJ/kmol, lower heating value from the formation enthalpies of materials.yaml."""
    f = COMPS[c]["formula"]
    import re

    atoms = {e: int(k or 1) for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", f)}
    nc, nh = atoms.get("C", 0), atoms.get("H", 0)
    return h_ig(c, T0) - nc * COMPS["CO2"]["ideal_gas"]["dHf_298"] - nh / 2 * COMPS["H2O"]["ideal_gas"]["dHf_298"]


def ln_k_dh(t: float) -> float:
    g = sum(v * (h_ig(c, t) - t * s_ig(c, t)) for c, v in (("C3H6", 1), ("H2", 1), ("C3H8", -1)))
    return -g / (R * t)


def main() -> None:
    n = {sid: kmol(sid) for sid, s in STREAMS.items() if s.get("kind") != "energy"}
    temp = {sid: state(sid, "temperature") for sid in n}
    pres = {sid: state(sid, "pressure") for sid in n}
    mass = {sid: state(sid, "flow") for sid in n}
    out: dict[str, dict] = {}

    # --- C3 splitter bubble points (needed for S24 before the combined feed)
    t_top402 = bubble(n["S23"], C402_TOP_KPA)
    t_bot402 = bubble(n["S24"], C402_BOT_KPA)
    out["S24"] = {"temperature": round(t_bot402, 2)}

    # --- combined feed: S1 (liquid), S24 (liquid at the splitter's bottoms) and S17 (gas) mixed
    # and flashed adiabatically at 300 kPa(a)
    h_in4 = h_liq(n["S1"], temp["S1"]) + h_liq(n["S24"], t_bot402) + h_vap(n["S17"], temp["S17"])
    t4 = brent(lambda t: h_two(n["S4"], pres["S4"], t) - h_in4, 150.0, 400.0)
    out["S4"] = {"temperature": round(t4, 2)}
    vap4, _ = flash(n["S4"], pres["S4"], t4)
    # --- E-101: the effluent S8 cooled to S10 (its outlet temperature ASSUMED, D-005) vaporises
    # and heats the combined feed to S5
    t10 = temp["S10"]
    q1 = h_vap(n["S8"], temp["S8"]) - h_vap(n["S10"], t10)
    t5 = brent(lambda t: h_vap(n["S5"], t) - (h_in4 + q1), 300.0, 900.0)
    out["Q1"] = {"duty": round(q1, 1)}
    out["S5"] = {"temperature": round(t5, 2)}
    # --- heaters to the train: Q2 (feed to the outlet temperature, side reactions) and Q3
    # (dehydrogenation at the outlet temperature)
    q2 = h_vap(n["S6"], temp["S6"]) - h_vap(n["S5"], t5)
    q3 = h_vap(n["S7"], temp["S7"]) - h_vap(n["S6"], temp["S6"])
    out["Q2"] = {"duty": round(q2, 1)}
    out["Q3"] = {"duty": round(q3, 1)}

    # --- effluent cooler and compressor
    q7 = h_vap(n["S10"], t10) - h_vap(n["S11"], temp["S11"])
    out["Q7"] = {"duty": round(q7, 1)}
    ratio = (pres["S12"] / pres["S11"]) ** (1.0 / K201_STAGES)
    p, t, p1, t_dis = pres["S11"], temp["S11"], 0.0, 0.0
    for _ in range(K201_STAGES):
        w, t_dis = gas_compression(n["S11"], t, p, p * ratio, K201_EFF)
        p1 += w
        p *= ratio
        t = COOL_K
    q9 = p1 + h_vap(n["S11"], temp["S11"]) - h_vap(n["S13"], temp["S13"])
    out["S12"] = {"temperature": round(t_dis, 2)}
    out["P1"] = {"duty": round(p1, 1)}
    out["Q9"] = {"duty": round(q9, 1)}

    # --- deethaniser C-401 stage by stage (scripts/c401_column.py, D-015): its refrigerated partial
    # condenser and its reboiler are the Peng-Robinson column's at the design's stages and reflux;
    # the overhead leaves at the condenser's temperature, the bottoms at their bubble point
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import c401_column

    col401 = c401_column.solve(c401_column.N_DESIGN, c401_column.FEED_DESIGN, c401_column.R_DESIGN)
    t_bot401 = bubble(n["S22"], C401_KPA)
    t_top401 = float(col401["t"][0])
    out["S22"] = {"temperature": round(t_bot401, 2)}
    q_c401 = float(col401["qc"]) * 1000.0
    q4 = float(col401["qr"]) * 1000.0
    p_c401 = q_c401 / cop(DEC_EVAP_K)
    out["Q4"] = {"duty": round(q4, 1)}

    # --- cold box: S14 to the warmed gas S15 and the liquid S16 (pumped), the deethaniser
    # overhead warmed from its dew point to S21 in it; the recycle gas let down through an
    # expander, whose work leaves the box as cold
    pump16 = mass["S16"] / 3600.0 / 500.0 * (pres["S16"] - pres["S14"]) / PUMP_EFF  # kW, ~500 kg/m3
    q_box = (h_vap(n["S14"], temp["S14"]) - h_vap(n["S15"], temp["S15"]) - h_liq(n["S16"], temp["S16"]) + pump16
             + h_vap(n["S21"], t_top401) - h_vap(n["S21"], temp["S21"]))
    w_exp, _ = gas_compression(n["S17"], temp["S15"], pres["S15"], pres["S17"], EXPANDER_EFF)
    refrig = q_box + w_exp  # w_exp < 0: the expander's work is cold given to the box
    p2 = refrig / cop(COLD_BOX_EVAP_K)
    q10 = refrig + p2
    out["P2"] = {"duty": round(p2, 1)}
    out["Q10"] = {"duty": round(q10, 1)}

    # --- C3 splitter C-402 with a heat pump: the overhead vapour (R + 1) D compressed until it
    # condenses HP_DT above the bottoms, condensing in the reboiler; trim condenser from the
    # column's balance
    vap_top = {c: (C402_REFLUX + 1.0) * v for c, v in n["S23"].items()}
    psat_hp = sum(v / sum(n["S23"].values()) * psat(c, t_bot402 + HP_DT) for c, v in n["S23"].items() if c in CONDENSABLE)
    p4, t_hp = gas_compression(vap_top, t_top402, C402_TOP_KPA, psat_hp, HP_EFF)
    q12 = p4 + h_liq(n["S22"], t_bot401) - h_liq(n["S23"], temp["S23"]) - h_liq(n["S24"], t_bot402)
    out["P4"] = {"duty": round(p4, 1)}
    out["Q12"] = {"duty": round(q12, 1)}

    # --- fired heaters: fired heat (LHV), casing loss
    fired = sum(v * lhv(c) for c, v in n["S30"].items()) / 3600.0
    q5 = CASING_LOSS * fired
    out["Q5"] = {"duty": round(q5, 1)}

    # --- small drives: pumps, regeneration air blower, combustion air fans, deethaniser
    # condenser refrigeration
    rho_c3 = 500.0  # kg/m3, ASSUMED for the C3 liquids
    pumps = (pump16
             + mass["S23"] / 3600.0 / rho_c3 * (pres["S23"] - C402_TOP_KPA) / PUMP_EFF
             + C402_REFLUX * mass["S23"] / 3600.0 / rho_c3 * 100.0 / PUMP_EFF
             + mass["S1"] / 3600.0 / rho_c3 * 300.0 / PUMP_EFF)
    w_blow, _ = gas_compression(n["S35"], temp["S35"], pres["S35"], BLOWER_KPA, 0.75)
    air_m3s = sum(n["S31"].values()) / 3600.0 * R * temp["S31"] / pres["S31"]
    fans = air_m3s * FAN_DP / 0.7
    p3 = p_c401 + pumps + w_blow + fans
    q11 = q_c401 + p_c401
    out["P3"] = {"duty": round(p3, 1)}
    out["Q11"] = {"duty": round(q11, 1)}

    for key, value in out.items():
        print(key, value)

    # --- cross-checks and key figures (not flowsheet values)
    prod = mass["S23"]
    c3_in = n["S5"]["C3H8"]
    converted = c3_in - n["S7"]["C3H8"]
    dh = n["S7"]["C3H6"] - n["S5"].get("C3H6", 0.0)
    t_eq, p_eq = temp["S7"], pres["S7"]
    k_eq = math.exp(ln_k_dh(t_eq))
    k_app = math.exp(ln_k_dh(t_eq - 10.0))
    y = {c: v / sum(n["S7"].values()) for c, v in n["S7"].items()}
    q_ratio = y["C3H6"] * y["H2"] / y["C3H8"] * p_eq / 101.325
    # equilibrium conversion of the train's propane without the side reactions, for the record
    h0 = n["S5"]["H2"] / c3_in
    xeq = brent(lambda x: x * (h0 + x) / ((1 - x) * (1 + h0 + x)) * p_eq / 101.325 - k_eq, 1e-6, 0.999)
    print(f"per pass: propane converted {converted / c3_in:.4f} of the train's propane, to propylene {dh / converted:.4f}; "
          f"equilibrium conversion at {t_eq:.2f} K and {p_eq:.0f} kPa(a) without side reactions {xeq:.4f}; "
          f"Q/K at the outlet {q_ratio / k_eq:.3f} (approach -10 K: K {k_app:.4f} vs {k_eq:.4f})")
    print(f"combined feed: {t4:.2f} K at {pres['S4']:.0f} kPa(a), vapour fraction {sum(vap4.values()) / sum(n['S4'].values()):.3f}; "
          f"effluent after E-101 {t10:.2f} K")
    print(f"K-201 stage ratio {ratio:.3f}, discharge {t_dis:.1f} K; C-401 top {t_top401:.1f} K, bottom {t_bot401:.1f} K; "
          f"C-402 top {t_top402:.1f} K, bottom {t_bot402:.1f} K, heat pump to {psat_hp:.0f} kPa(a) ({t_hp:.1f} K), "
          f"overhead vapour's latent heat {(C402_REFLUX + 1) * sum(v * hvap(c, t_top402) for c, v in n['S23'].items()) / 3600 / 1000:.1f} MW")
    print(f"cold box: net refrigeration {refrig / 1000:.2f} MW (expander {w_exp / 1000:.2f} MW), COP {cop(COLD_BOX_EVAP_K):.2f}; "
          f"deethaniser condenser {q_c401 / 1000:.2f} MW, COP {cop(DEC_EVAP_K):.2f}")
    power = p1 + p2 + p3 + p4
    print(f"fired heat {fired / 1000:.2f} MW LHV; heat to the train {(q2 + q3) / 1000:.2f} MW (Q2 {q2 / 1000:.2f}, Q3 {q3 / 1000:.2f})")
    flue_h = h_vap(n["S33"], temp["S33"]) - h_vap(n["S30"], temp["S30"]) - h_vap(n["S31"], temp["S31"])
    q6 = -flue_h - q2 - q3 - q4 - q5
    print(f"HP steam exported (cross-check of core's Q6) {q6 / 1000:.2f} MW; heaters' efficiency to the process "
          f"{(q2 + q3) / fired:.3f}, with the steam {(q2 + q3 + q4 + q6) / fired:.3f}")
    print(f"per t of propylene: propane {mass['S1'] / prod * 1000:.1f} kg, hydrogen {mass['S19'] / prod * 1000:.2f} kg, "
          f"electricity {power / prod * 1000:.1f} kWh (K-201 {p1 / prod * 1000:.1f}, cold box {p2 / prod * 1000:.1f}, "
          f"heat pump {p4 / prod * 1000:.1f}, other {p3 / prod * 1000:.1f}), fired {fired / prod * 3.6:.3f} GJ, "
          f"steam exported {q6 / prod * 1000:.1f} kWh, cooling water {(q7 + q9 + q10 + q11 + q12) / prod * 1000:.1f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
