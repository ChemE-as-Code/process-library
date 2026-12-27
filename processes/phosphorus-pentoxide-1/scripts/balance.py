"""Mass, element and energy balance of phosphorus-pentoxide-1 (P4O10 powder from white phosphorus).

Run with ``cheme run scripts/balance.py`` from the process folder. It prints the balances and,
with the environment variable ``BALANCE_OUTPUT`` set, writes the values that
``process/flowsheet.yaml`` cites from this script (the library's balance-output contract, ADR 0027
of the process library; ``scripts/check_balance_scripts.py`` re-runs it in CI). Standard library
only.

Model (DESIGN.md D-002 to D-009):
- ambient air is compressed in two intercooled stages, aftercooled, freed of condensate and dried
  in a heatless adsorption dryer whose purge is a share of the dried air;
- liquid white phosphorus burns completely in the dry air, P4 + 5 O2 -> P4O10, in a chamber with
  water-cooled walls; the wall duty follows from the gas outlet temperature;
- the gas is cooled, still as vapour, and then condensed on cooled walls: 91 % of the P4O10 falls
  as powder, the rest leaves as fume with the tail gas (US 4,219,533 A, Example);
- the fume is hydrated and absorbed in circulating phosphoric acid, P4O10 + 6 H2O -> 4 H3PO4; the
  vent leaves a fibre mist eliminator saturated with water and with the AP-42 acid mist factor.

Enthalpies: one basis, the elements at 298.15 K (white P4, O2, N2, Ar, H2 at zero), from the NIST
Chemistry WebBook's Shomate fits to NIST-JANAF (Chase 1998). The heat of mixing of phosphoric acid
with water is taken as zero (bound printed below).
"""

from __future__ import annotations

import math
from pathlib import Path

R = 8.314462618  # kJ/(kmol K)
T0 = 298.15
G = 9.80665

# molar masses, kg/kmol: chemicals/chemicals.yaml of the library (IUPAC 2021); P4 = 4 x 30.974
MW = {"P4": 123.896, "O2": 31.998, "N2": 28.014, "AR": 39.95, "H2O": 18.015, "P4O10": 283.886, "H3PO4": 97.994}
ATOMS = {"P4": {"P": 4}, "O2": {"O": 2}, "N2": {"N": 2}, "AR": {"Ar": 1}, "H2O": {"H": 2, "O": 1},
         "P4O10": {"P": 4, "O": 10}, "H3PO4": {"H": 3, "P": 1, "O": 4}}
AW = {"P": 30.974, "O": 15.999, "N": 14.007, "Ar": 39.95, "H": 1.008}

# Shomate coefficients A..E, F of H(T) in kJ/mol with t = T/1000 (NIST WebBook, Chase 1998); with F
# (and not F - H) the value is the enthalpy on the elements' basis.
SHOMATE = {
    "N2": [(500.0, (28.98641, 1.853978, -9.647459, 16.63537, 0.000117, -8.671914)),
           (2000.0, (19.50583, 19.88705, -8.598535, 1.369784, 0.527601, -4.935202))],
    "O2": [(700.0, (31.32234, -20.23531, 57.86644, -36.50624, -0.007374, -8.903471)),
           (2000.0, (30.03235, 8.772972, -3.988133, 0.788313, -0.741599, -11.32468))],
    "P4O10_g": [(600.0, (-10.70062, 979.3740, -1152.412, 513.8161, -0.326534, -2936.352)),
                (6000.0, (318.4915, 9.572616, -2.238758, 0.172783, -18.83829, -3056.399))],
    "P4O10_s": [(1500.0, (67.70925, 576.4548, -219.7520, 18.93072, -0.774806, -3056.437))],
    # liquid P per mol of P, reference white phosphorus
    "P_l": [(1180.0, (26.32602, 0.0, 0.0, 0.0, 0.0, -7.234262))],
    "H3PO4_l": [(1000.0, (55.20955, 301.3204, -0.095194, 0.042310, 0.000512, -1301.517))],
}
DHF_H2O_G, DHF_H2O_L = -241.826, -285.830  # kJ/mol, CODATA key values (Cox et al. 1989)
CP_H2O_G, CP_H2O_L, CP_AR = 33.6, 75.3, 20.786  # J/(mol K), near ambient (JANAF; 5/2 R for Ar)

# ---- design basis (DESIGN.md)
PRODUCT = 625.0  # kg/h P4O10 powder: 5000 t/a in 8000 h, ASSUMED (D-002)
YIELD = 0.91  # P collected as powder: US 4,219,533 A, Example (D-006)
O2_OFFGAS = 0.02  # mole fraction O2 in the burnt gas without P4O10 and water: US 4,219,533 A, Example (D-004)
T_P4 = 348.15  # liquid phosphorus feed, 75 C: US 4,219,533 A and 4,525,329 A, Examples
T_AMB, RH, P_ATM = 298.15, 0.60, 101.325  # ambient air, ASSUMED (D-003)
DRY_AIR = {"N2": 0.7812, "O2": 0.2095, "AR": 0.0093}  # dry air, CO2 (0.04 %) counted as N2
P_COMP = 600.0  # kPa(a) after compression, ASSUMED: nozzle air at 5 bar plus the train's losses (D-003)
P_AIR = 500.0  # kPa(a) dry air at the nozzle: US 4,219,533 A and 4,525,329 A, Examples
ETA_S, ETA_M = 0.75, 0.95  # isentropic stage efficiency, motor and gear efficiency, ASSUMED (D-003)
T_COOL = 308.15  # gas after the intercooler and aftercooler, 10 K above cooling water, ASSUMED
DEW_ICE_PA = 12.84  # Pa, vapour pressure of ice at -40 C (dew point ASSUMED, D-003; Murphy and Koop 2005)
PURGE_FACTOR = 1.15  # dryer purge over the ideal pressure ratio, ASSUMED (D-003)
P_CHAMBER = 150.0  # kPa(a): US 4,525,329 A, Example (1.5 bar)
T_CHAMBER = 1173.15  # K, 900 C: US 4,219,533 A, Example (D-005)
T_PRECOOL = 673.15  # K, 400 C, lower end of 650 to 400 C: US 4,219,533 A (D-005)
T_COND = 383.15  # K, 110 C, off-gas 100 to 120 C: US 4,219,533 A (D-006)
P_COND, P_VENT = 110.0, 101.325  # kPa(a), ASSUMED
T_PACK = 313.15  # K, powder to packing, ASSUMED (D-006)
W_ACID = 0.85  # H3PO4 mass fraction of the scrubber acid, ASSUMED: merchant strength (D-007)
MIST = 0.35e-3  # kg acid mist (as H3PO4) per kg P2O5: AP-42 Table 8.9-3, glass fibre mist eliminator (D-008)
CIRC, HEAD_ACID, ETA_PUMP = 15000.0, 30.0, 0.60  # kg/h, m, -: acid circulation, ASSUMED (D-007)
# steam-raising variant, not in the balance (D-009): 80 bar saturated steam from 105 C feed water
H_STEAM_80, H_BFW_105 = 2758.7, 446.5  # kJ/kg, IAPWS-95


def shomate(name: str, t: float) -> float:
    """Enthalpy on the elements' basis, kJ/mol."""
    x = t / 1000.0
    for tmax, (a, b, c, d, e, f) in SHOMATE[name]:
        if t <= tmax:
            return a * x + b * x**2 / 2 + c * x**3 / 3 + d * x**4 / 4 - e / x + f
    raise ValueError(f"{name}: {t} K outside the fit")


def h_mol(comp: str, t: float, phase: str) -> float:
    """kJ/mol on the elements' basis."""
    if comp in ("N2", "O2"):
        return shomate(comp, t)
    if comp == "AR":
        return CP_AR * (t - T0) / 1000.0
    if comp == "H2O":
        return DHF_H2O_G + CP_H2O_G * (t - T0) / 1000.0 if phase == "g" else DHF_H2O_L + CP_H2O_L * (t - T0) / 1000.0
    if comp == "P4":
        return 4.0 * shomate("P_l", t)
    if comp == "P4O10":
        return shomate("P4O10_g" if phase == "g" else "P4O10_s", t)
    if comp == "H3PO4":
        return shomate("H3PO4_l", t)
    raise KeyError(comp)


def enthalpy(kmol: dict, t: float, phases: dict | None = None) -> float:
    """Enthalpy flow, kW (kmol/h in). Default phases: gas, H3PO4 and P4 liquid."""
    phases = phases or {}
    return sum(n * h_mol(c, t, phases.get(c, "g")) for c, n in kmol.items()) * 1000.0 / 3600.0


def mass(kmol: dict) -> float:
    return sum(n * MW[c] for c, n in kmol.items())


def psat(t: float) -> float:
    """Vapour pressure of water, kPa: Magnus form with the coefficients of Alduchov and Eskridge (1996)."""
    c = t - 273.15
    return 0.61094 * math.exp(17.625 * c / (c + 243.04))


def cp_air(t: float) -> float:
    """cp of dry air at t, kJ/(kmol K), by difference of the enthalpy fits."""
    return sum(y * (h_mol(c, t + 1.0, "g") - h_mol(c, t - 1.0, "g")) / 2.0 * 1000.0 for c, y in DRY_AIR.items())


def stage_work(t_in: float, ratio: float) -> float:
    """Shaft work of one stage, kJ/kmol of air, constant cp."""
    cp = cp_air(330.0)
    return cp * t_in * (ratio ** (R / cp) - 1.0) / ETA_S


def solve() -> dict:
    # ---- phosphorus and oxide
    p4o10_powder = PRODUCT / MW["P4O10"]
    p4 = p4o10_powder / YIELD
    p4o10_fume = p4 - p4o10_powder

    # ---- dry air to the burner
    ballast = (1.0 - DRY_AIR["O2"]) / DRY_AIR["O2"]  # mol N2 and Ar per mol O2
    excess = O2_OFFGAS * ballast / (1.0 - O2_OFFGAS * (1.0 + ballast))  # stoichiometric excess of air
    o2 = 5.0 * p4 * (1.0 + excess)
    dry = {c: o2 / DRY_AIR["O2"] * y for c, y in DRY_AIR.items()}
    y_dew = DEW_ICE_PA / (P_ATM * 1000.0)
    air = dict(dry)
    air["H2O"] = sum(dry.values()) * y_dew / (1.0 - y_dew)

    # ---- dryer purge, ambient air, condensate
    purge_share = PURGE_FACTOR * P_ATM / P_COMP  # of the dried air
    total_dry = {c: n / (1.0 - purge_share) for c, n in air.items()}
    ratio_amb = RH * psat(T_AMB) / (P_ATM - RH * psat(T_AMB))  # mol water per mol dry air
    dry_total = sum(total_dry[c] for c in DRY_AIR)
    ambient = {c: total_dry[c] for c in DRY_AIR}
    ambient["H2O"] = dry_total * ratio_amb
    psat_cool = psat(T_COOL)
    wet = {c: total_dry[c] for c in DRY_AIR}
    wet["H2O"] = dry_total * psat_cool / (P_COMP - psat_cool)
    condensate = {"H2O": ambient["H2O"] - wet["H2O"]}
    purge = {c: wet[c] - air[c] for c in wet}

    # ---- compressor: two equal stages, intercooled
    ratio = math.sqrt(P_COMP / P_ATM)
    p_inter = P_ATM * ratio
    assert ambient["H2O"] / sum(ambient.values()) * p_inter < psat_cool  # nothing condenses between the stages
    n_amb = sum(ambient.values())
    shaft = n_amb * (stage_work(T_AMB, ratio) + stage_work(T_COOL, ratio)) / 3600.0
    power = shaft / ETA_M
    compressed = dict(ambient)
    h_amb = enthalpy(ambient, T_AMB)
    h_comp = enthalpy(wet, T_COOL) + enthalpy(condensate, T_COOL, {"H2O": "l"})
    q_air = h_amb + shaft - h_comp

    # ---- combustion chamber, gas cooler, condensation chamber, powder cooler
    burnt = {"P4O10": p4, "O2": air["O2"] - 5.0 * p4, "N2": air["N2"], "AR": air["AR"], "H2O": air["H2O"]}
    h_p4 = enthalpy({"P4": p4}, T_P4)
    h_air = enthalpy(air, T_COOL)
    q_chamber = h_p4 + h_air - enthalpy(burnt, T_CHAMBER)
    q_precool = enthalpy(burnt, T_CHAMBER) - enthalpy(burnt, T_PRECOOL)
    powder = {"P4O10": p4o10_powder}
    offgas = dict(burnt)
    offgas["P4O10"] = p4o10_fume
    solid = {"P4O10": "s"}
    q_cond = enthalpy(burnt, T_PRECOOL) - enthalpy(powder, T_COND, solid) - enthalpy(offgas, T_COND, solid)
    q_pack = enthalpy(powder, T_COND, solid) - enthalpy(powder, T_PACK, solid)
    q_reaction = -p4 * (h_mol("P4O10", T0, "g")) * 1000.0 / 3600.0  # from solid white P4, to the vapour, 298 K

    # ---- tail-gas scrubber: adiabatic, so its temperature follows from the balance; the vent is
    # saturated with water because the mist eliminator is irrigated with the make-up water
    h3po4 = 4.0 * p4o10_fume
    mist = MIST * p4 * MW["P4O10"] / MW["H3PO4"]
    acid = {"H3PO4": h3po4 - mist}
    acid["H2O"] = acid["H3PO4"] * MW["H3PO4"] * (1.0 - W_ACID) / W_ACID / MW["H2O"]
    inert = {c: offgas[c] for c in ("O2", "N2", "AR")}
    pump = CIRC / 3600.0 * G * HEAD_ACID / ETA_PUMP / 1000.0  # kW shaft, ends in the acid
    pump_power = pump / ETA_M

    def scrubber(t: float) -> tuple:
        w = sum(inert.values()) * psat(t) / (P_VENT - psat(t))
        out = {**inert, "H2O": w, "H3PO4": mist}
        fresh = {"H2O": acid["H2O"] + w + 6.0 * p4o10_fume - offgas["H2O"]}
        h_i = enthalpy(offgas, T_COND, solid) + enthalpy(fresh, T_AMB, {"H2O": "l"}) + pump
        h_o = enthalpy(out, t) + enthalpy(acid, t, {"H2O": "l"})
        return h_i - h_o, w, out, fresh, h_o

    lo, hi = 290.0, 370.0
    for _ in range(200):
        t_scrub = 0.5 * (lo + hi)
        lo, hi = (t_scrub, hi) if scrubber(t_scrub)[0] > 0 else (lo, t_scrub)
    _, vent_water, vent, water, h_scrub_out = scrubber(t_scrub)
    effluent = {**inert, "H2O": acid["H2O"] + vent_water, "H3PO4": h3po4}
    # cooling the loop would need if none of the vent's water evaporated, the opposite bound, kW
    q_scrub_dry = vent_water * (h_mol("H2O", t_scrub, "g") - h_mol("H2O", t_scrub, "l")) * 1000.0 / 3600.0
    mixing_bound = h3po4 * 16.6 * 1000.0 / 3600.0  # kW, H3PO4(l) to infinite dilution, -1271.7 to -1288.3 kJ/mol

    feeds = {"P4F": {"P4": p4}, "AIRF": ambient, "WATER": water}
    products = {"P2O5P": powder, "ACID": acid, "VENT": vent, "COND": condensate, "PURGE": purge}
    m_in, m_out = sum(map(mass, feeds.values())), sum(map(mass, products.values()))
    h_in = (h_p4 + h_amb + enthalpy(water, T_AMB, {"H2O": "l"}) + shaft + pump)
    h_out = (enthalpy(powder, T_PACK, solid) + h_scrub_out + enthalpy(condensate, T_COOL, {"H2O": "l"})
             + enthalpy(purge, T_COOL) + q_air + q_chamber + q_precool + q_cond + q_pack)
    cooling = q_air + q_chamber + q_precool + q_cond + q_pack
    steam_80 = q_chamber * 3600.0 / (H_STEAM_80 - H_BFW_105)  # kg/h, upper bound without wall losses
    return locals()


def elements(streams: dict) -> dict:
    out: dict = {}
    for kmol in streams.values():
        for c, n in kmol.items():
            for e, k in ATOMS[c].items():
                out[e] = out.get(e, 0.0) + n * k * AW[e]
    return out


def mass_frac(kmol: dict) -> dict:
    total = mass(kmol)
    return {c: float(f"{n * MW[c] / total:.8g}") for c, n in kmol.items()}


def cases(r: dict) -> dict:
    """The flowsheet's values, in its units (kPa(a), K, kg/h, kW), mass fractions."""
    def s(kmol: dict, p: float, t: float) -> dict:
        return {"pressure": p, "temperature": t, "flow": round(mass(kmol), 4), "composition": mass_frac(kmol)}

    t_s = round(r["t_scrub"], 2)
    d = {
        "S1": s(r["ambient"], P_ATM, T_AMB),
        "S2": s(r["compressed"], P_COMP, T_COOL),
        "S3": s(r["condensate"], P_COMP, T_COOL),
        "S4": s(r["wet"], P_COMP, T_COOL),
        "S5": s(r["purge"], P_ATM, T_COOL),
        "S6": s(r["air"], P_AIR, T_COOL),
        "S7": s({"P4": r["p4"]}, P_AIR, T_P4),
        "S8": s(r["burnt"], P_CHAMBER, T_CHAMBER),
        "S9": s(r["burnt"], 140.0, T_PRECOOL),
        "S10": s(r["powder"], P_COND, T_COND),
        "S11": s(r["powder"], P_ATM, T_PACK),
        "S12": s(r["offgas"], P_COND, T_COND),
        "S13": s(r["water"], 300.0, T_AMB),
        "S14": s(r["effluent"], 106.0, t_s),
        "S15": s(r["acid"], 300.0, t_s),
        "S16": s(r["vent"], P_VENT, t_s),
    }
    duties = {"P1": "power", "P2": "pump_power", "Q1": "q_air", "Q2": "q_chamber", "Q3": "q_precool",
              "Q4": "q_cond", "Q5": "q_pack"}
    d.update({k: {"duty": round(r[v], 1)} for k, v in duties.items()})
    return {"design": d}


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis.
    """
    import json
    import os

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def main() -> None:
    r = solve()
    p_in = r["p4"] * MW["P4"]
    to_acid = r["acid"]["H3PO4"] * AW["P"]
    to_vent = r["mist"] * AW["P"]
    print(f"phosphorus {p_in:.3f} kg/h, {p_in / PRODUCT:.4f} kg/kg powder (stoichiometric {MW['P4'] / MW['P4O10']:.4f})")
    print(f"phosphorus to powder {YIELD:.2%}, scrubber acid {to_acid / p_in:.3%} ({to_acid:.2f} kg/h), vent {to_vent / p_in:.4%} ({to_vent:.4f} kg/h)")
    dry_nm3 = sum(r["air"].values()) * 22.414
    print(f"dry air {mass(r['air']):.1f} kg/h ({dry_nm3:.0f} Nm3/h), water {r['air']['H2O'] * MW['H2O'] * 1000 / dry_nm3:.3f} g/Nm3; "
          f"purge {r['purge_share']:.1%} of the dried air; ambient air {mass(r['ambient']):.1f} kg/h; condensate {mass(r['condensate']):.2f} kg/h")
    dry_off = {c: r["offgas"][c] for c in ("O2", "N2", "AR")}
    print(f"stoichiometric excess of air {r['excess']:.2%}")
    print(f"off-gas O2 {dry_off['O2'] / sum(dry_off.values()):.2%} dry; P4O10 in burner gas {r['p4'] / sum(r['burnt'].values()):.2%} (as P2O5 {2 * r['p4'] / (sum(r['burnt'].values()) + r['p4']):.2%})")
    print(f"water of the dry air, if all bound in the powder as HPO3: {2 * r['air']['H2O'] * 79.98 / PRODUCT:.3%} of it")
    print(f"reaction heat (P4 white to P4O10 vapour, 298 K) {-h_mol('P4O10', T0, 'g'):.1f} kJ/mol, {r['q_reaction']:.1f} kW; to solid {-h_mol('P4O10', T0, 's'):.1f} kJ/mol")
    print(f"check: 170 kg/h P4 releases {170 / MW['P4'] * -h_mol('P4O10', T0, 'g') / 1000:.2f} GJ/h, 210 kg/h {210 / MW['P4'] * -h_mol('P4O10', T0, 'g') / 1000:.2f} GJ/h")
    print(f"duties kW: Q1 air {r['q_air']:.1f}, Q2 chamber {r['q_chamber']:.1f} ({r['q_chamber'] / r['q_reaction']:.1%} of the reaction heat), "
          f"Q3 gas cooler {r['q_precool']:.1f}, Q4 condensation {r['q_cond']:.1f}, Q5 powder {r['q_pack']:.1f}; total {r['cooling']:.1f}")
    print(f"power kW: P1 {r['power']:.1f}, P2 {r['pump_power']:.2f} (circulation {CIRC:.0f} kg/h); {(r['power'] + r['pump_power']) / PRODUCT:.4f} kWh/kg powder")
    print(f"scrubber acid {mass(r['acid']):.2f} kg/h at {W_ACID:.0%} H3PO4, P2O5 content {r['acid']['H3PO4'] / 4 * MW['P4O10']:.2f} kg/h, "
          f"share of the P2O5 sold {r['acid']['H3PO4'] / 4 * MW['P4O10'] / (r['acid']['H3PO4'] / 4 * MW['P4O10'] + PRODUCT):.4f}; water {mass(r['water']):.2f} kg/h, of it {r['vent_water'] * MW['H2O']:.2f} to the vent")
    vent_dry = sum(dry_off.values()) * 22.414
    mist_kg = r["mist"] * MW["H3PO4"]
    print(f"vent mist {mist_kg:.4f} kg/h H3PO4, {mist_kg / vent_dry * 1e6:.0f} mg/Nm3 dry, {mist_kg / PRODUCT * 1000:.3f} g/kg powder; as P2O5 {r['mist'] / 4 * MW['P4O10'] / PRODUCT * 1000:.3f} g/kg; scrubber efficiency {1 - r['mist'] / r['h3po4']:.3%}")
    print(f"scrubber adiabatic at {r['t_scrub']:.2f} K; loop cooling if no water evaporated: {r['q_scrub_dry']:.1f} kW")
    print(f"heat of mixing left out: at most {r['mixing_bound']:.1f} kW")
    print(f"steam variant (not in the balance): at most {r['steam_80']:.0f} kg/h of 80 bar saturated steam, {r['steam_80'] / PRODUCT:.2f} kg/kg, {r['q_chamber'] / PRODUCT:.2f} kWh/kg")
    print(f"mass in {r['m_in']:.4f}, out {r['m_out']:.4f}, diff {r['m_in'] - r['m_out']:.2e} kg/h")
    e_in, e_out = elements(r["feeds"]), elements(r["products"])
    for e in sorted(e_in):
        print(f"  element {e}: in {e_in[e]:.4f} out {e_out[e]:.4f} kg/h")
        assert abs(e_in[e] - e_out[e]) < 1e-6 * max(1.0, e_in[e])
    print(f"energy in {r['h_in']:.3f}, out {r['h_out']:.3f}, diff {r['h_in'] - r['h_out']:.2e} kW")
    assert abs(r["m_in"] - r["m_out"]) < 1e-6 * r["m_in"]
    assert abs(r["h_in"] - r["h_out"]) < 1e-6
    write_balance_output(cases(r))


if __name__ == "__main__":
    main()
