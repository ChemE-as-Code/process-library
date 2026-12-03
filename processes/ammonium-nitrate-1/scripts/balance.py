"""What core cannot calculate in the ammonium nitrate plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
acid and ammonia feeds, the ammonia dosing, the two nitric acid dosings, the prill tower air and
the scrubbing water (design specifications), the neutraliser R101 and the neutralisations R201
and R301 (conversion steps), the component separators D101, E201, E202, C202, PT101 and S301 and
the two recycles (tears S29, S31). It also writes Q04, the neutraliser loop's heat to the
evaporator E201: core's conversion-step duty of R101 on the liquid basis (ADR 0059), the heat of
reaction less the sensible heat less Q03, the heat that boils the process steam in D101. This
script reads the propagated streams and gives what core has no model for:

- Q03: the water and ammonia of the process steam S12 vaporised at D101's 453.15 K;
- the acid preheat: the temperature of S07 (and of the neutraliser feed S10) for which core's Q04
  is exactly the heat E201 needs to take its feed to 95 wt%; the free variable of the
  neutraliser's heat balance (EFMA Booklet No. 6 section 2.1: the preheat follows from an
  enthalpy balance on the acid's and the solution's concentrations), and its duty Q02;
- the temperatures of the adiabatic mixers M202 (S15) and M204 (S30; S31 leaves R201 at its
  inlet's temperature, its small heat to cooling water: Q12, core's duty);
- the duties of the ammonia vaporiser (Q01), the process steam condenser's surplus (Q05), the
  vacuum condenser (Q06), the final concentrator (Q07) and its condenser (Q08), the condensate
  cooler (Q09) and the prill cooler (Q10);
- the prill tower's heat balance, which gives the air the spec `air` holds (printed: the ratio
  is entered in process/flowsheet.yaml by hand, DESIGN.md L-1);
- the fans (P1) and the pumps, reverse osmosis and vacuum system (P2).

Enthalpy basis: each component as a liquid at 298.15 K with process/materials.yaml's constant
liquid heat capacities, the same as core's conversion-step duty, so that the acid preheat found
here reproduces core's Q04. Ammonia, nitrogen and oxygen carry their ideal-gas heat capacity
(materials.yaml) and no latent heat. Water vapour adds the heat of vaporization at its own
temperature (thermo 0.6.1 EnthalpyVaporization, IAPWS fit). The liquid ammonia feed (S01) is
vaporised on thermo's own data. Solid ammonium nitrate (prills): its heat of fusion (5.86
kJ/mol at 442.85 K, chemicals 1.5.2) and CRC's solid heat capacity (139.3 kJ/(kmol K),
chemicals 1.5.2), and the heats of its crystal transitions I->II (125.2 degC) and II->III (84.2
degC) from Laurent (2002, DESIGN.md SRC-8); one solid heat capacity for every phase (L-2). Heats of
dilution and solution are inside the heat of reaction (D-004) and are otherwise left out (L-2).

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
R = 8.314462  # kJ/(kmol K)
GAS = ("NH3", "N2", "O2")  # on the gas path everywhere (materials.yaml's ideal-gas values)

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
T_D101 = 453.15  # LVIC-AAF BREF section 9.2.2: 180 degC at 4 bar and 76 %
AN_E201 = 0.95  # E201's target, wt% ammonium nitrate (D-005)
AN_E202 = 0.997  # E202's target (D-005)
AN_D101 = 0.76  # D101's (D-005)
EXHAUST_K = 333.15  # prill tower air out (S26), ASSUMED
AN_TM, AN_HFUS, AN_CPS = 442.85, 5860.0, 139.3  # chemicals 1.5.2: Tm, Hfus (kJ/kmol), CRC Cp solid
# Crystal transitions on cooling (K, kJ/kmol released): I->II at 125.2 degC, 13.25 kcal/kg, and
# II->III at 84.2 degC, 4.03 kcal/kg (Laurent 2002, IFA Technical Conference, Table 4; DESIGN.md
# SRC-8); x 4.1868 kJ/kcal x 80.043 kg/kmol. III->IV at 32.3 degC is not reached (storage at 313 K).
AN_TRANSITIONS = ((398.35, 13.25 * 4.1868 * 80.043), (357.35, 4.03 * 4.1868 * 80.043))
FAN_DP_KPA = 4.0  # prill tower 0.5 + scrubber 1.0 + irrigated candle filters 2.5 kPa, ASSUMED
FAN_EFF = 0.75  # fan and motor, ASSUMED
PUMP_EFF = 0.65  # pump and motor, ASSUMED
LOOP_CIRCULATION = 10.0  # neutraliser loop circulation per unit of the solution made, ASSUMED
LOOP_DP_KPA = 300.0  # through the loop's exchanger in E-201, ASSUMED
RO_DP_KPA = 3000.0  # reverse osmosis feed pressure (S36), ASSUMED
VACUUM_KW = 60.0  # liquid-ring vacuum pumps of E-201 and E-202, ASSUMED allowance
DP = {  # pump pressure rises, kPa, ASSUMED
    "S01": 600.0,  # ammonia from storage (110 kPa(a)) to the vaporiser
    "S05": 600.0,  # acid from storage
    "S13": 100.0,  # solution to the evaporator (the separator's pressure carries it)
    "S17": 100.0,  # 95 % solution out of vacuum
    "S20": 400.0,  # melt to the prill tower's spray head
    "S29": 300.0,  # scrubber liquor recycle
    "S30": 300.0,  # condensates to R-201, E-206 and the RO pump's suction
    "S33": 100.0,  # permeate to its users
}
RHO = {"NH3": 680.0, "AN_SOLUTION": 1400.0, "WATER": 990.0, "ACID": 1370.0}  # kg/m3, ASSUMED round values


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


_WATER = None


def hvap_water(t: float) -> float:
    """kJ/kmol, thermo 0.6.1."""
    global _WATER
    if _WATER is None:
        from thermo import Chemical

        _WATER = Chemical("7732-18-5")
    return _WATER.EnthalpyVaporization(t)


def h_liq(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a stream on the liquid basis (ammonia, nitrogen, oxygen as gases)."""
    return sum(v * comps[c]["liquid_heat_capacity"] * (t - T0) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a vapour: its water vaporised at t, the rest (gases, droplets) as on the liquid basis."""
    return h_liq(n, t, comps) + n.get("H2O", 0.0) * hvap_water(t) / 3600.0


def h_solid(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: prills (solid ammonium nitrate below its melting point, its water as a liquid), on the
    liquid basis: the melt's enthalpy at the melting point less the heat of fusion and the heats of
    the crystal transitions above t, then one solid heat capacity (per-phase heat capacities not
    used, L-2)."""
    an = n.get("AN", 0.0)
    rest = {c: v for c, v in n.items() if c != "AN"}
    released = sum(h for t_tr, h in AN_TRANSITIONS if t < t_tr)
    h_an = an * (comps["AN"]["liquid_heat_capacity"] * (AN_TM - T0) - AN_HFUS - released + AN_CPS * (t - AN_TM))
    return h_liq(rest, t, comps) + h_an / 3600.0


def mass(n: dict[str, float], comps: dict) -> float:
    return sum(v * comps[c]["molar_mass"] for c, v in n.items())


def an_fraction(n: dict[str, float], comps: dict) -> float:
    return n.get("AN", 0.0) * comps["AN"]["molar_mass"] / mass(n, comps)


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float], comps: dict) -> float:
    """Adiabatic mixing on the liquid basis (constant heat capacities: closed form)."""
    h_in = sum(h_liq(n, t, comps) for n, t in parts)
    cp_out = sum(v * comps[c]["liquid_heat_capacity"] for c, v in n_out.items()) / 3600.0
    return T0 + h_in / cp_out


def nh3_vaporiser(n_nh3: float, t_in: float, p_kpa: float, t_out: float) -> float:
    """kW to take liquid ammonia from t_in to vapour at t_out (thermo 0.6.1)."""
    from thermo import Chemical

    nh3 = Chemical("7664-41-7")
    t_sat = nh3.VaporPressure.solve_property(p_kpa * 1000.0)
    h = (nh3.HeatCapacityLiquid.T_dependent_property_integral(t_in, t_sat) + nh3.EnthalpyVaporization(t_sat)
         + nh3.HeatCapacityGas.T_dependent_property_integral(t_sat, t_out))
    return n_nh3 * h / 3600.0, t_sat


def main() -> None:
    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    energy = {s["id"]: s for s in fs["streams"] if s.get("kind") == "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    st = {sid: s["state"]["design"] for sid, s in streams.items()}
    temp = {sid: s["temperature"]["value"] for sid, s in st.items()}
    flow = {sid: s["flow"]["value"] for sid, s in st.items()}
    out: dict[str, dict] = {}

    # the concentrations the hand-set water shares give (L-1), and the shares that hit the targets
    def share(target: float, inlet: str, liquid: str) -> float:
        an = n[liquid]["AN"] * comps["AN"]["molar_mass"]
        other = sum(v * comps[c]["molar_mass"] for c, v in n[liquid].items() if c not in ("AN", "H2O"))
        water = an / target - an - other
        return 1.0 - water / (n[inlet]["H2O"] * comps["H2O"]["molar_mass"])

    for step, inlet, liquid, target in (("D101", "S11", "S13", AN_D101), ("E201", "S15", "S17", AN_E201),
                                        ("E202", "S17", "S20", AN_E202)):
        print(f"{step}: {an_fraction(n[liquid], comps) * 100:.3f} wt% AN in {liquid} (target {target * 100:.1f}); "
              f"water share to the vapour for the target {share(target, inlet, liquid):.5f}")

    # D101: the process steam boiled at 453.15 K on Q03
    q03 = n["S12"].get("H2O", 0.0) * hvap_water(T_D101) / 3600.0
    out["Q03"] = {"duty": round(q03, 1)}

    # mixers: M202 (S13, S29, S32) and M204 (S14, S18, S21)
    t15 = mix_t([(n[s], temp[s]) for s in ("S13", "S29", "S32")], n["S15"], comps)
    t30 = mix_t([(n[s], temp[s]) for s in ("S14", "S18", "S21")], n["S30"], comps)
    out["S15"] = {"temperature": round(t15, 2)}
    out["S30"] = {"temperature": round(t30, 2)}
    out["S31"] = {"temperature": round(t30, 2)}

    # E201: the heat its feed needs to leave as S16 (vapour) and S17 (95 %) at their temperatures
    need_e201 = h_vap(n["S16"], temp["S16"], comps) + h_liq(n["S17"], temp["S17"], comps) - h_liq(n["S15"], t15, comps)

    # R101 as core counts it (ADR 0059): Q04 = -extent x dHr - [out from 298.15 K to its T] + [in
    # from S10's one temperature to 298.15 K] - Q03. S10's temperature: S03 and S07 mixed on the
    # liquid basis, without reaction.
    dhr = next(r for r in reactions["reactions"] if r["id"] == "NEU")["heat_of_reaction"]["value"]
    extent = n["S10"]["HNO3"] - n["S11"].get("HNO3", 0.0)
    released = -extent * dhr / 3600.0
    t10 = mix_t([(n["S03"], temp["S03"]), (n["S07"], temp["S07"])], n["S10"], comps)
    out["S10"] = {"temperature": round(t10, 2)}
    q04 = released - h_liq(n["S11"], temp["S11"], comps) + h_liq(n["S10"], t10, comps) - q03
    # E201's two stages: the loop's heat Q04 and the process steam's Q11 together give what it needs
    q11 = need_e201 - q04
    out["Q11"] = {"duty": round(q11, 1)}

    # E203: the process steam condensed and subcooled; E-201's first stage first, the rest to CW
    q_e203 = h_vap(n["S12"], temp["S12"], comps) - h_liq(n["S14"], temp["S14"], comps)
    q05 = q_e203 - q11
    out["Q05"] = {"duty": round(q05, 1)}

    # E101: liquid ammonia vaporised at S01's pressure and superheated (thermo); E102: the acid
    # preheated; both on E-204's condensing vapour, the rest to CW
    q01, t_sat = nh3_vaporiser(n["S01"]["NH3"], temp["S01"], st["S01"]["pressure"]["value"], temp["S02"])
    out["Q01"] = {"duty": round(q01, 1)}
    q02 = h_liq(n["S07"], temp["S07"], comps) - h_liq(n["S06"], temp["S06"], comps)
    out["Q02"] = {"duty": round(q02, 1)}
    q_e204 = h_vap(n["S16"], temp["S16"], comps) - h_liq(n["S18"], temp["S18"], comps)
    q06 = q_e204 - q01 - q02
    out["Q06"] = {"duty": round(q06, 1)}

    # E202 on MP steam and its condenser E205
    q07 = h_vap(n["S19"], temp["S19"], comps) + h_liq(n["S20"], temp["S20"], comps) - h_liq(n["S17"], temp["S17"], comps)
    q08 = h_vap(n["S19"], temp["S19"], comps) - h_liq(n["S21"], temp["S21"], comps)
    out["Q07"] = {"duty": round(q07, 1)}
    out["Q08"] = {"duty": round(q08, 1)}

    # E206: condensate cooled for the membranes
    q09 = h_liq(n["S31"], t30, comps) - h_liq(n["S36"], temp["S36"], comps)
    out["Q09"] = {"duty": round(q09, 1)}

    # PT101: the melt (with its dosed ammonia, S22) and the air (S23) in; the prills (S24, solid)
    # and the air with ammonia and fume (S26) out, adiabatic. The fume is counted as solid at the
    # air's temperature. Gives the air per kg of ammonium nitrate in the melt.
    h22 = h_liq(n["S22"], temp["S22"], comps)
    gas_part = {c: v for c, v in n["S26"].items() if c != "AN"}
    fume = {"AN": n["S26"].get("AN", 0.0)}
    heat_given = h22 - h_solid(n["S24"], temp["S24"], comps) - h_solid(fume, EXHAUST_K, comps) \
        - h_liq({"NH3": gas_part.get("NH3", 0.0)}, EXHAUST_K, comps)
    air = {c: v for c, v in n["S23"].items()}
    per_kmol_air = sum(air[c] / sum(air.values()) * comps[c]["liquid_heat_capacity"] for c in air) * (EXHAUST_K - temp["S23"])
    kmol_air = heat_given * 3600.0 / per_kmol_air
    n2_per_an = kmol_air * 0.79 * comps["N2"]["molar_mass"] / (n["S22"]["AN"] * comps["AN"]["molar_mass"])
    air_in_flowsheet = mass(n["S23"], comps)
    print(f"PT101: heat given to the air {heat_given:.1f} kW; air {kmol_air:.1f} kmol/h, "
          f"{kmol_air * 22.414:.0f} Nm3/h; N2 per AN in the melt (spec air) {n2_per_an:.4f} kg/kg "
          f"(flowsheet: {air_in_flowsheet:.0f} kg/h of air)")
    # S301: the shares of the dust and the ammonia reaching the air that give EFMA's levels for
    # prill towers of new plants (15 mg/Nm3 dust, 10 mg/Nm3 ammonia) in the flowsheet's air (L-1)
    nm3 = sum(n["S27"].values()) * 22.414
    an_in = n["S26"].get("AN", 0.0) * comps["AN"]["molar_mass"]
    nh3_in = n["S26"].get("NH3", 0.0) * comps["NH3"]["molar_mass"]
    kg27 = {c: v * comps[c]["molar_mass"] for c, v in n["S27"].items()}
    print(f"S301: {nm3:.0f} Nm3/h; AN {kg27.get('AN', 0.0) * 1e6 / nm3:.2f} mg/Nm3, NH3 "
          f"{kg27.get('NH3', 0.0) * 1e6 / nm3:.2f} mg/Nm3; shares for 15 and 10 mg/Nm3: AN "
          f"{15e-6 * nm3 / an_in:.4f}, NH3 {10e-6 * nm3 / nh3_in:.4f}")

    # E301: prills from the tower foot to storage temperature
    q10 = h_solid(n["S24"], temp["S24"], comps) - h_solid(n["S25"], temp["S25"], comps)
    out["Q10"] = {"duty": round(q10, 1)}

    # P1: the fans move the cleaned air (S27) at its temperature against FAN_DP_KPA
    n27 = sum(n["S27"].values())
    v27 = n27 * R * temp["S27"] / st["S27"]["pressure"]["value"] / 3600.0  # m3/s
    p1 = v27 * FAN_DP_KPA / FAN_EFF
    out["P1"] = {"duty": round(p1, 1)}

    # P2: pumps, the neutraliser loop's circulation, the RO high-pressure pump, the vacuum pumps
    def pump(kg_h: float, rho: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / rho * dp_kpa / PUMP_EFF

    p2 = (pump(flow["S01"], RHO["NH3"], DP["S01"]) + pump(flow["S05"], RHO["ACID"], DP["S05"])
          + pump(flow["S13"], RHO["AN_SOLUTION"], DP["S13"]) + pump(flow["S17"], RHO["AN_SOLUTION"], DP["S17"])
          + pump(flow["S20"], RHO["AN_SOLUTION"], DP["S20"]) + pump(flow["S29"], RHO["AN_SOLUTION"], DP["S29"])
          + pump(flow["S30"], RHO["WATER"], DP["S30"]) + pump(flow["S33"], RHO["WATER"], DP["S33"])
          + pump(LOOP_CIRCULATION * flow["S11"], RHO["AN_SOLUTION"], LOOP_DP_KPA)
          + pump(flow["S36"], RHO["WATER"], RO_DP_KPA) + VACUUM_KW)
    out["P2"] = {"duty": round(p2, 1)}

    for key, value in out.items():
        print(key, value)
    product = flow["S25"] / 1000.0  # t/h
    print(f"ammonia: vaporised at {t_sat:.2f} K; neutraliser feed S10 {t10:.2f} K")
    print(f"per t of prills: MP steam {q07 / product:.1f} kWh ({q07 / product * 3.6:.1f} MJ), "
          f"electricity {(p1 + p2) / product:.2f} kWh (fans {p1 / product:.2f}), "
          f"cooling water {(q05 + q06 + q08 + q09 + q10) / product:.1f} kWh")
    print(f"surplus heat to cooling water: E-203 {q05:.1f} kW (of {q_e203:.1f}), E-204 {q06:.1f} kW (of {q_e204:.1f})")

    # cross-checks, not flowsheet values
    core_q04 = energy["Q04"]["state"]["design"]["duty"]["value"] if energy["Q04"].get("state") else float("nan")
    print(f"R101: heat released {released:.1f} kW, to D101 (Q03) {q03:.1f} kW, to E201 (Q04) {q04:.1f} kW here, "
          f"{core_q04:.1f} kW core; E201 needs {need_e201:.1f} kW, from the process steam (Q11) {q11:.1f} kW")
    # the heat of reaction against the BREF's pipe reactor (section 9.2.2): 63 % acid preheated to
    # 60 degC and gaseous ammonia give a 97 % solution without evaporation (separator at about
    # 1 bar). Per kmol: the water left in a 97 % solution, the rest vaporised; the outlet
    # temperature is not stated (taken as 453.15 K, the BREF's limit); the ammonia as fed here.
    w_in = 0.37 / 0.63 * comps["HNO3"]["molar_mass"] / comps["H2O"]["molar_mass"]
    w_left = comps["AN"]["molar_mass"] * 0.03 / 0.97 / comps["H2O"]["molar_mass"]
    cp = {c: comps[c]["liquid_heat_capacity"] for c in comps}
    heat_in = -dhr + (cp["HNO3"] + w_in * cp["H2O"]) * (333.15 - T0) + cp["NH3"] * (temp["S03"] - T0)
    heat_out = (cp["AN"] + w_in * cp["H2O"]) * (T_D101 - T0) + (w_in - w_left) * hvap_water(T_D101)
    print(f"BREF pipe-reactor check (63 % acid at 60 degC to 97 %): available {heat_in / 1000:.1f}, needed "
          f"{heat_out / 1000:.1f} MJ/kmol ({(heat_in - heat_out) / heat_out * 100:+.1f} %)")
    # the plant's energy closure on the same basis: the heats of the three neutralisations, the
    # MP steam and the feeds' enthalpy against the products' enthalpy and the cooling water; the
    # duties between steps (Q01 to Q04, Q11) cancel; R201's and R301's cooling (Q12, Q13) are
    # core's. The scrubber's outlet temperatures are ASSUMED, so they are the residual.
    released_free_nh3 = (n["S30"].get("NH3", 0.0) + n["S28"].get("NH3", 0.0)) * -dhr / 3600.0
    q12_13 = sum(energy[q]["state"]["design"]["duty"]["value"] for q in ("Q12", "Q13") if energy[q].get("state"))
    h_s01 = h_liq(n["S01"], temp["S02"], comps) - q01  # liquid ammonia: the gas at S02 less E101's duty
    h_feeds = h_s01 + h_liq(n["S05"], temp["S05"], comps) + h_liq(n["S23"], temp["S23"], comps)
    h_products = (h_solid(n["S25"], temp["S25"], comps) + h_liq(n["S35"], temp["S35"], comps)
                  + h_liq({c: v for c, v in n["S27"].items() if c != "AN"}, temp["S27"], comps)
                  + h_solid({"AN": n["S27"].get("AN", 0.0)}, temp["S27"], comps))
    e_in = released + released_free_nh3 + q07 + h_feeds
    e_out = q05 + q06 + q08 + q09 + q10 + q12_13 + h_products
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.2f} % "
          f"(R201 and R301 release {released_free_nh3:.1f} kW; Q12 + Q13 {q12_13:.1f} kW, core)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
