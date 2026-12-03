"""What core cannot calculate in the bulk loop polypropylene plant (DESIGN.md D-005 to D-009).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
fresh propylene, the hydrogen and the propane purge (design specifications), the loops R101 and
R102 (conversion steps), the component separators V201, V202, X301, V301, X302, X401, X402, the
purge splitter X201 and the recycle (tear S3). It also writes the loops' duties Q1 and Q2,
core's conversion-step duties on the liquid basis, once the circulation pumps' powers P1 and P2
are given. This script reads the propagated streams and gives what core has no model for:

- the temperatures of the reactor feed (S4, adiabatic mixing of liquids), of the combined flash
  vapours (S13) and of the combined vents (S25), both mixed as ideal gases;
- the powers of the loops' axial circulation pumps (P1, P2: flow from the circulation velocity
  and the loop's bore, the pressure rise ASSUMED), of the recycle gas compressor K-201 (P3, two
  ideal-gas stages) and of the propylene pumps (P4);
- the LP steam to the flash line E-201 (Q3) and to the dryer's nitrogen heater (Q7); the cooling
  water of the recycle condenser E-202 (Q4), of K-201's coolers (Q5), of the steamer's
  condenser (Q6) and of the pelletiser's water loop (Q8);
- as checks, not flowsheet values: the number-average degree of polymerisation and molar mass
  of the polymer made in each loop, the steamer's heat balance, the heat that melting the powder
  takes against the extruder's drive (P6), and the loops' heat release.

Enthalpy basis: each component as a liquid at 298.15 K. A liquid's enthalpy is its liquid heat
capacity integrated from 298.15 K (thermo 0.6.1 HeatCapacityLiquid, HEOS fits); a condensable
vapour adds its heat of vaporization at the temperature where it evaporates (thermo
EnthalpyVaporization) and then its ideal-gas heat capacity (HeatCapacityGas). Hydrogen and
nitrogen are always on the gas path. Vapour-liquid equilibrium of the C3 mixtures: Raoult's law
with thermo's vapour pressures (propylene and propane are an almost ideal pair); hydrogen left
out. The polymer: Gaur and Wunderlich's heat capacity of amorphous and molten polypropylene
(NIST JPCRD 10 (1981) 1051, eq. 9: Cp = 0.151291 T + 42.9561 J/(mol K)) and their heat of fusion
of fully crystalline isotactic PP (6.94 kJ/mol) times an ASSUMED crystallinity of 0.5 (their
0.45 to 0.65, D-006). Heats of mixing and of solution are left out. The electric powers P5 to P7
are ASSUMED allowances (D-009) and are written in the flowsheet by hand, not by this script.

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
T0 = 298.15
R = 8.314462618  # kJ/(kmol K)
CAS = {"PROP": "115-07-1", "PRPN": "74-98-6", "H2": "1333-74-0", "H2O": "7732-18-5", "N2": "7727-37-9"}
GAS = ("H2", "N2", "HEND")  # always on the gas path (HEND: its flow is negligible)
C3 = ("PROP", "PRPN")

# design choices (DESIGN.md D-005 to D-009), ASSUMED unless a source is named
LOOP_BORE_M = 0.65  # inner diameter of a loop leg
LOOP_VELOCITY = 6.0  # m/s, circulation (Manuyko et al. 2022: 5 to 7 m/s)
LOOP_DP_KPA = 200.0  # pressure rise of the axial pump: friction of the legs and the bends of the slurry
LOOP_PUMP_EFF = 0.75  # axial pump and motor
K201_EFF = 0.75  # isentropic efficiency of each stage of K-201
K201_INTER_K = 313.15  # intercooler outlet
PUMP_EFF = 0.65  # pump and motor
FRESH_SUPPLY_KPA = 1800.0  # fresh propylene from the producer's storage, pumped to 4400 kPa(a)
CRYSTALLINITY = 0.5  # of the powder and pellets (Gaur and Wunderlich: 0.45 to 0.65)
DH_FUSION = 6940.0  # kJ/kmol of repeat units, fully crystalline isotactic PP (Gaur and Wunderlich)
T_MELT = 460.7  # K, equilibrium melting temperature of isotactic PP (Gaur and Wunderlich)
P7_INTO_WATER_KW = 315.0  # 90 % of the cutter (150 kW) and the water-loop pump (200 kW) of P7
P6_EXTRUDER_KW = 8000.0  # the extruder's drive, as in the flowsheet (P6, ASSUMED 160 kWh/t)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps, reactions


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def cp_ig(c: str, t: float) -> float:
    return chem("H2" if c == "HEND" else c).HeatCapacityGas(t)


def _h_amorphous(t1: float, t2: float) -> float:
    """kJ/kmol, eq. 9 of Gaur and Wunderlich (amorphous and molten PP, 260 to 600 K)."""
    return 0.151291 / 2.0 * (t2 * t2 - t1 * t1) + 42.9561 * (t2 - t1)


def _h_crystal(t1: float, t2: float) -> float:
    """kJ/kmol, eq. 5 of Gaur and Wunderlich (crystalline PP, 230 to 350 K, used by them up to 460.7 K)."""
    return -1.5912e6 * (1.0 / t2 - 1.0 / t1) + 0.3837 / 2.0 * (t2 * t2 - t1 * t1) - 64.551 * (t2 - t1)


def h_pp(t: float) -> float:
    """kJ/kmol of repeat units above the semicrystalline solid at 298.15 K; molten above T_MELT."""
    if t <= T_MELT:
        return CRYSTALLINITY * _h_crystal(T0, t) + (1.0 - CRYSTALLINITY) * _h_amorphous(T0, t)
    return (CRYSTALLINITY * (_h_crystal(T0, T_MELT) + DH_FUSION) + (1.0 - CRYSTALLINITY) * _h_amorphous(T0, T_MELT)
            + _h_amorphous(T_MELT, t))


def h_comp(c: str, t: float, vapour: bool = False, t_evap: float | None = None) -> float:
    """kJ/kmol above the liquid (or, for H2, N2 and HEND, the ideal gas) at 298.15 K.

    A vapour evaporates at t_evap (default: its own temperature) and is heated as an ideal gas.
    """
    if c == "PP":
        return h_pp(t)
    if c in GAS:
        return chem("H2" if c == "HEND" else c).HeatCapacityGas.T_dependent_property_integral(T0, t)
    ch = chem(c)
    if not vapour:
        return ch.HeatCapacityLiquid.T_dependent_property_integral(T0, t)
    te = t if t_evap is None else t_evap
    return (ch.HeatCapacityLiquid.T_dependent_property_integral(T0, te) + ch.EnthalpyVaporization(te)
            + ch.HeatCapacityGas.T_dependent_property_integral(te, t))


def h_stream(n: dict[str, float], t: float, vapour: bool = False, t_evap: float | None = None) -> float:
    """kW of a stream; the polymer and water (unless vapour) as condensed phases."""
    return sum(v * h_comp(c, t, vapour and c != "PP", t_evap) for c, v in n.items()) / 3600.0


def t_mix(parts: list[tuple[dict, float, bool]]) -> float:
    """Adiabatic mixing temperature of streams (n, T, vapour)."""
    # vapours on one path (evaporated at 298.15 K, then ideal gas), so that mixing changes no phase
    target = sum(h_stream(n, t, vap, T0) for n, t, vap in parts)
    total = {}
    for n, _t, _v in parts:
        for c, v in n.items():
            total[c] = total.get(c, 0.0) + v
    vap = parts[0][2]
    lo, hi = 250.0, 450.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if h_stream(total, mid, vap, T0) > target:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def psat(c: str, t: float) -> float:
    return chem(c).VaporPressure(t) / 1000.0  # kPa


def t_bubble_dew(n: dict[str, float], p_kpa: float, dew: bool) -> float:
    """Bubble or dew temperature of the C3 part of n at p (Raoult)."""
    tot = sum(n[c] for c in C3 if c in n)
    x = {c: n[c] / tot for c in C3 if c in n}
    lo, hi = 200.0, 364.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if dew:
            f = sum(xi * p_kpa / psat(c, mid) for c, xi in x.items()) - 1.0  # > 0: below the dew point
            lo, hi = (mid, hi) if f > 0 else (lo, mid)
        else:
            f = sum(xi * psat(c, mid) for c, xi in x.items()) / p_kpa - 1.0
            lo, hi = (lo, mid) if f > 0 else (mid, hi)
    return 0.5 * (lo + hi)


def rho_liq(n: dict[str, float], comps: dict, t: float) -> float:
    """kg/m3 of a C3 liquid (ideal mixing, thermo's saturated molar volumes at T, m3/mol)."""
    mass = sum(v * comps[c]["molar_mass"] for c, v in n.items())
    vol = 1000.0 * sum(v * chem(c).VolumeLiquid.T_dependent_property(t) for c, v in n.items() if c in C3)  # saturated
    return mass / vol


def compress(n: dict[str, float], t_in: float, p_in: float, p_out: float, stages: int) -> tuple[float, list[float]]:
    """kW of an ideal-gas compressor with intercooling to K201_INTER_K, and the stage outlet temperatures."""
    tot = sum(n.values())
    ratio = (p_out / p_in) ** (1.0 / stages)
    work, t_outs, t = 0.0, [], t_in
    for _ in range(stages):
        cp = sum(v * cp_ig(c, t) for c, v in n.items()) / tot
        k = cp / (cp - R)
        t_is = t * ratio ** ((k - 1.0) / k)
        t_out = t + (t_is - t) / K201_EFF
        work += tot * cp * (t_out - t) / 3600.0
        t_outs.append(t_out)
        t = K201_INTER_K
    return work, t_outs


def main() -> None:
    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind", "material") == "material"}
    energy = {s["id"]: s for s in fs["streams"] if s.get("kind") == "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    pres = {sid: s["state"]["design"]["pressure"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # temperatures of the mixers
    t4 = t_mix([(n["S1"], temp["S1"], False), (n["S2"], temp["S2"], False), (n["S3"], temp["S3"], False)])
    t13 = t_mix([(n["S8"], temp["S8"], True), (n["S12"], temp["S12"], True)])
    t25 = t_mix([(n["S21"], temp["S21"], True), (n["S24"], temp["S24"], True)])
    out["S4"] = {"temperature": round(t4, 2)}
    out["S13"] = {"temperature": round(t13, 2)}
    out["S25"] = {"temperature": round(t25, 2)}

    # loops' circulation pumps
    q_circ = LOOP_VELOCITY * math.pi * LOOP_BORE_M ** 2 / 4.0
    p_loop = q_circ * LOOP_DP_KPA / LOOP_PUMP_EFF  # kW
    out["P1"] = {"duty": round(p_loop, 1)}
    out["P2"] = {"duty": round(p_loop, 1)}

    # flash line E-201: the C3 that leaves in S8 evaporates at the bubble point of the liquid at
    # 1.8 MPa(a); the rest of S7 stays where it is (343 K in, 343 K out)
    t_flash = t_bubble_dew(n["S7"], pres["S7"], dew=False)
    vap = {c: v for c, v in n["S8"].items() if c in C3}
    q3 = h_stream(vap, temp["S8"], True, t_flash) - h_stream(vap, temp["S6"])
    out["Q3"] = {"duty": round(q3, 1)}

    # K-201: two stages with an intercooler, then an aftercooler to S12
    p3, t_outs = compress(n["S10"], temp["S10"], pres["S10"], pres["S12"], 2)
    tot10 = n["S10"]
    q5 = (h_stream(tot10, t_outs[0], True, temp["S10"]) - h_stream(tot10, K201_INTER_K, True, temp["S10"])
          + h_stream(tot10, t_outs[1], True, temp["S10"]) - h_stream(tot10, temp["S12"], True, temp["S10"]))
    out["P3"] = {"duty": round(p3, 1)}
    out["Q5"] = {"duty": round(q5, 1)}

    # E-202: S13 cooled as a gas to its dew point at 1.8 MPa(a), condensed there, subcooled to S14
    t_dew = t_bubble_dew(n["S13"], pres["S13"], dew=True)
    q4 = h_stream(n["S13"], t13, True, t_dew) - h_stream(n["S14"], temp["S14"])
    out["Q4"] = {"duty": round(q4, 1)}

    # P-201 and the fresh propylene pump
    p4 = (mass["S16"] / 3600.0 / rho_liq(n["S16"], comps, temp["S16"]) * (pres["S3"] - pres["S16"])
          + mass["S1"] / 3600.0 / rho_liq(n["S1"], comps, temp["S1"]) * (pres["S1"] - FRESH_SUPPLY_KPA)) / PUMP_EFF
    out["P4"] = {"duty": round(p4, 1)}

    # steamer overhead condenser E-301: steam and C3 from 377 K; the water condensed at 377 K
    # and cooled to 313 K, the C3 cooled as a gas
    w19 = {c: v for c, v in n["S19"].items() if c == "H2O"}
    g19 = {c: v for c, v in n["S19"].items() if c != "H2O"}
    q6 = (h_stream(w19, temp["S19"], True) - h_stream(n["S20"], temp["S20"])
          + h_stream(g19, temp["S19"], True, temp["S10"]) - h_stream(n["S21"], temp["S21"], True, temp["S10"]))
    out["Q6"] = {"duty": round(q6, 1)}

    # dryer: the LP steam heater of the circulating nitrogen closes the dryer's balance: the
    # water evaporated and the purge nitrogen heated, less the powder cooled from 377 to 362 K
    q7 = (h_stream(n["S23"], temp["S23"]) + h_stream(n["S24"], temp["S24"], True, temp["S18"])
          - h_stream(n["S18"], temp["S18"]) - h_stream(n["S22"], temp["S22"], True))
    out["Q7"] = {"duty": round(q7, 1)}

    # steamer: the steam's condensation heats the powder (check, not a flowsheet value)
    steam_in = h_stream(n["S17"], temp["S17"], True, 373.15)
    steamer_gap = (h_stream(n["S11"], temp["S11"]) + steam_in
                   - h_stream(n["S18"], temp["S18"]) - h_stream(n["S19"], temp["S19"], True))

    # extruder and pelletiser: the melt's enthalpy, the pelletiser's water loop
    melt_heat = h_stream(n["S26"], temp["S26"]) - h_stream(n["S23"], temp["S23"])
    q8 = h_stream(n["S26"], temp["S26"]) - h_stream(n["S27"], temp["S27"]) + P7_INTO_WATER_KW
    out["Q8"] = {"duty": round(q8, 1)}

    # checks of the polymer: degree of polymerisation per loop
    ext = {}
    for step, s_in, s_out in (("R101", "S4", "S5"), ("R102", "S5", "S6")):
        dpp = n[s_out].get("PP", 0.0) - n[s_in].get("PP", 0.0)
        dend = n[s_out].get("HEND", 0.0) - n[s_in].get("HEND", 0.0)
        ext[step] = (dpp, dend)
        print(f"{step}: {dpp:.2f} kmol/h repeat units, {dend:.4f} kmol/h chains: DP {dpp / dend:.0f}, "
              f"Mn {dpp / dend * comps['PP']['molar_mass'] / 1000.0:.1f} kg/mol")
    rx = {r["id"]: r for r in reactions["reactions"]}
    released = sum(dpp * -rx["POLY"]["heat_of_reaction"]["value"] + dend * -rx["CT"]["heat_of_reaction"]["value"]
                   for dpp, dend in ext.values()) / 3600.0

    for key, value in out.items():
        print(key, value)
    pp = mass["S27"] / 1000.0  # t/h of pellets
    q1 = energy["Q1"]["state"]["design"]["duty"]["value"] if "state" in energy["Q1"] else float("nan")
    q2 = energy["Q2"]["state"]["design"]["duty"]["value"] if "state" in energy["Q2"] else float("nan")
    print(f"flash: bubble point of S7 at {pres['S7']} kPa(a) {t_flash:.2f} K; dew point of S13 at "
          f"{pres['S13']} kPa(a) {t_dew:.2f} K; K-201 stage outlets {t_outs[0]:.1f} and {t_outs[1]:.1f} K")
    print(f"loops: circulation {q_circ:.3f} m3/s each; heat of polymerisation released {released:.0f} kW "
          f"({released / pp / 1000.0 * 3.6:.3f} GJ/t), removed by the jackets {q1 + q2:.0f} kW (core Q1 + Q2)")
    per_kg_steam = steam_in / mass["S17"]  # kW per kg/h
    print(f"steamer: heat balance gap {steamer_gap:.0f} kW (positive: the steam brings more than the powder and "
          f"overhead take); water left in the steamed powder {mass['S18'] and n['S18'].get('H2O', 0) * 18.015 / mass['S18'] * 100:.2f} wt%")
    print(f"extruder: melting the powder takes {melt_heat:.0f} kW ({melt_heat / pp:.1f} kWh/t), "
          f"{melt_heat / P6_EXTRUDER_KW * 100:.0f} % of the drive P6 ({P6_EXTRUDER_KW:.0f} kW)")
    lps = q3 + q7
    cw_script = q4 + q5 + q6 + q8
    print(f"per t of pellets: LP steam heat {lps / pp:.1f} kWh (E-201 {q3 / pp:.1f}, dryer {q7 / pp:.1f}), "
          f"steam to the steamer {mass['S17'] / pp:.1f} kg, cooling water {(cw_script + q1 + q2) / pp:.1f} kWh "
          f"(loops {(q1 + q2) / pp:.1f}), P1 to P4 {(2 * p_loop + p3 + p4) / pp:.1f} kWh")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        Path(target).write_text(json.dumps({"contract": "balance-output/1", "script": "scripts/balance.py",
                                            "cases": {"design": out}}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
