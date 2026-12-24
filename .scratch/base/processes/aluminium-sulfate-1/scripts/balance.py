"""What core cannot calculate in the aluminium sulfate plant (DESIGN.md D-005 to D-007).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
hydrate, acid and water feeds (design specification rate with UNIDO 1991 Table 4.1-4's ratios),
the digesters R101 (conversion step), the water boiled off (D101), the split between the solid and
the liquid form and the dilution water (design specifications). It also writes Q01, the heat of
reaction R101 releases at 388.15 K: core's conversion-step duty on the liquid basis (core ADR
0059). This script reads the propagated streams and gives what core has no model for (L-1, L-2):

- D101's share of the digester water that boils off, from UNIDO's inputs and product (1.140 t in
  per t of product, D-005), and the liquid alum's Al2(SO4)3 fraction for 8.3 wt% Al2O3 (D-006):
  both printed, entered in the flowsheet by hand;
- the live steam's heat (Q00, 0.003 t of 0.4 MPa steam per t of product, UNIDO Table 4.1-4) and
  the temperature of the hydrate slurry S03 it heats, which core's duty of R101 takes;
- the evaporation of D101 on Q01 and what is left of Q01 after it: the heat the melt carries
  above the crystalline hydrate of the liquid basis (its enthalpy of melting and the heat losses,
  not in the open sources read, L-2), handed with the melt to the cooling belt (Q02) and the
  liquid alum cooler (Q03) in proportion to the melt each takes;
- the condenser (Q04), the cooling belt (Q05), the temperature of the diluted liquor S14 and the
  liquid alum cooler (Q06), on cooling water;
- the power: 10 kWh per t of solid product (UNIDO Table 4.1-4), ASSUMED split half to the
  digestion (agitators, pumps; P1, per t of melt, the liquid alum's share too) and half to the
  belt, crusher and screens (P2, per t of solid product);
- the plant's energy closure and the product grades (Al2O3, free acid, basicity).

Enthalpy basis: each component as a liquid at 298.15 K with process/materials.yaml's constant
liquid heat capacities, the same as core's conversion-step duty, so that Q01 found here
reproduces core's. Water vapour adds the heat of vaporization at its own temperature (thermo
0.6.1 EnthalpyVaporization). The steam's enthalpy is IAPWS-95 (thermo 0.6.1 IAPWS95). The heat of
dilution of the melt to liquid alum is left out (L-2).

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

# UNIDO (1991) Table 4.1-4, aluminium trihydroxide variant, per t of 17 % product (D-003)
UNIDO_HYDRATE = 0.304  # t hydrate (12 % moisture)
UNIDO_ACID = 0.501  # t sulfuric acid 98.5 %
UNIDO_WATER = 0.332  # m3 water (taken as t)
UNIDO_STEAM = 0.003  # t steam 0.4 MPa
UNIDO_POWER = 10.0  # kWh
P_STEAM_KPA = 400.0

# design choices (DESIGN.md D-004 to D-007), ASSUMED unless a source is named
T_DIG = 388.15  # digesters at the boil (D-004)
T_CND = 323.15  # condensate (D-005)
T_BELT = 313.15  # solid product off the belt (D-006)
T_LIQ = 308.15  # liquid alum to storage (D-006)
AL2O3_LIQ = 0.083  # wt% Al2O3 in liquid alum, US 10 954 135 B2 Table 1 (D-006)
P1_SHARE = 0.5  # share of UNIDO's 10 kWh/t to the digestion, ASSUMED (D-007)
M_AL2O3 = 101.961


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


def h_liq(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a stream on the liquid basis at t."""
    return sum(v * comps[c]["liquid_heat_capacity"] * (t - T0) for c, v in n.items()) / 3600.0


def ncp(n: dict[str, float], comps: dict) -> float:
    """kW/K."""
    return sum(v * comps[c]["liquid_heat_capacity"] for c, v in n.items()) / 3600.0


def water_props():
    from thermo import Chemical

    return Chemical("7732-18-5")


def steam_heat_kj_per_kg(p_kpa: float) -> tuple[float, float]:
    """Saturated steam at p over liquid water at 298.15 K, kJ/kg, and its saturation temperature."""
    from chemicals.iapws import iapws95_Tsat
    from thermo.phases import IAPWS95Gas, IAPWS95Liquid

    p = p_kpa * 1000.0
    tsat = iapws95_Tsat(p)
    gas = IAPWS95Gas(T=tsat, P=p, zs=[1.0])
    liq = IAPWS95Liquid(T=T0, P=p, zs=[1.0])
    mw = 18.015268
    return (gas.H() - liq.H()) / mw, tsat


def main() -> None:
    flowsheet, comps, reactions = load()
    mw = {c: comps[c]["molar_mass"] for c in comps}
    streams = {s["id"]: s for s in flowsheet["streams"]}
    mat = {k: s for k, s in streams.items() if s.get("kind") != "energy"}
    n = {k: kmol(s, comps) for k, s in mat.items()}
    flow = {k: s["state"]["design"]["flow"]["value"] for k, s in mat.items()}
    temp = {k: s["state"]["design"].get("temperature", {}).get("value") for k, s in mat.items()}
    out: dict[str, dict] = {}

    # --- D-005: the water boiled off, from UNIDO's inputs and product (per t of product)
    ath = UNIDO_HYDRATE * 0.88 / mw["ATH"]
    acid = UNIDO_ACID * 0.985 / mw["H2SO4"]
    water_in = UNIDO_HYDRATE * 0.12 + UNIDO_ACID * 0.015 + UNIDO_WATER + UNIDO_STEAM
    water_out = water_in + 6.0 * acid / 3.0 * mw["H2O"]
    vapour = UNIDO_HYDRATE + UNIDO_ACID + UNIDO_WATER + UNIDO_STEAM - 1.0
    print(f"UNIDO per t of product: acid/hydrate {acid / ath:.5f} mol/mol (stoichiometric 1.5), water at the "
          f"digester outlet {water_out:.4f} t, boiled off {vapour:.4f} t: D101 share {vapour / water_out:.5f}")
    print(f"feed ratios: acid/hydrate {UNIDO_ACID / UNIDO_HYDRATE:.5f}, (water + steam)/hydrate "
          f"{(UNIDO_WATER + UNIDO_STEAM) / UNIDO_HYDRATE:.5f} kg/kg")

    # --- product grades
    def al2o3(k: str) -> tuple[float, float]:
        sol = n[k].get("ALS", 0.0) * M_AL2O3 / flow[k]
        free = n[k].get("ATH", 0.0) / 2.0 * M_AL2O3 / flow[k]
        return sol + free, free

    for k, name in (("S07", "melt"), ("S11", "solid product"), ("S15", "liquid alum")):
        tot, free = al2o3(k)
        h14 = n[k].get("ALS", 0.0) * (mw["ALS"] + 14 * mw["H2O"]) / flow[k]
        print(f"{name} {k}: {flow[k]:.1f} kg/h, Al2O3 {tot * 100:.3f} wt% (as unreacted hydrate {free * 100:.3f}), "
              f"free H2SO4 {n[k].get('H2SO4', 0.0) * mw['H2SO4'] / flow[k] * 100:.3f} wt%, as the 14-hydrate {h14 * 100:.1f} wt%, "
              f"water per Al2(SO4)3 {n[k].get('H2O', 0.0) / max(n[k].get('ALS', 1e-12), 1e-12):.2f} mol/mol")
    x_als = AL2O3_LIQ * mw["ALS"] / M_AL2O3
    print(f"spec dilution: Al2(SO4)3 mass fraction for {AL2O3_LIQ * 100:.1f} wt% Al2O3 in liquid alum, all dissolved "
          f"after the trim R401: {x_als:.5f}; trim acid S18 {flow['S18']:.2f} kg/h")

    # --- Q00: live steam, S03's temperature
    q_steam, tsat = steam_heat_kj_per_kg(P_STEAM_KPA)
    m_steam = UNIDO_STEAM * flow["S07"]  # kg/h, per t of product (the melt)
    q00 = m_steam * q_steam / 3600.0
    t03 = T0 + q00 / ncp(n["S03"], comps)
    print(f"Q00: {m_steam:.1f} kg/h of steam at {P_STEAM_KPA:.0f} kPa(a) (saturated {tsat:.2f} K), {q_steam:.1f} kJ/kg "
          f"over water at 298.15 K: {q00:.2f} kW; S03 {t03:.2f} K")
    out["S03"] = {"temperature": round(t03, 2)}
    out["Q00"] = {"duty": round(q00, 2)}

    # --- Q01 (core) reproduced: released at 388.15 K on the liquid basis
    dh = reactions["reactions"][0]["heat_of_reaction"]["value"]  # kJ/kmol extent
    xi = n["S05"]["ALS"]  # kmol/h, no ALS in the feeds
    released = -xi * dh / 3600.0
    h16 = h_liq(n["S03"], t03, comps) + h_liq(n["S04"], temp["S04"], comps)
    t16 = T0 + h16 / ncp(n["S16"], comps)
    out["S16"] = {"temperature": round(t16, 2)}
    print(f"M102: S16 {t16:.2f} K")
    q01 = released - h_liq(n["S05"], T_DIG, comps) + h16
    core_q01 = streams["Q01"]["state"]["design"]["duty"]["value"] if streams["Q01"].get("state") else float("nan")
    print(f"R101: extent {xi:.3f} kmol/h, heat of reaction released {released:.1f} kW, Q01 at {T_DIG} K "
          f"{q01:.1f} kW (core: {core_q01:.1f} kW)")

    # --- D101 evaporation and the rest of Q01 (L-2)
    wat = water_props()
    hvap_dig = wat.EnthalpyVaporization(T_DIG)  # kJ/kmol... thermo gives J/mol = kJ/kmol
    n_v = n["S06"]["H2O"]
    q_evap = n_v * hvap_dig / 3600.0
    rest = q01 - q_evap
    m_melt = flow["S07"]
    print(f"D101: {n_v * mw['H2O']:.1f} kg/h boiled off at {T_DIG} K ({hvap_dig / mw['H2O']:.1f} kJ/kg): {q_evap:.1f} kW; "
          f"left of Q01 {rest:.1f} kW = {rest * 3600 / xi / 1000:.1f} kJ per mol Al2(SO4)3 ({rest * 3600 / m_melt:.1f} kJ/kg melt), "
          f"{rest / released * 100:.1f} % of the heat of reaction: the melt's enthalpy above the crystalline hydrate and the losses")
    q02 = rest * flow["S09"] / m_melt
    q03 = rest * flow["S12"] / m_melt
    out["Q02"] = {"duty": round(q02, 1)}
    out["Q03"] = {"duty": round(q03, 1)}

    # --- condenser, belt, liquid alum
    cp_w = comps["H2O"]["liquid_heat_capacity"]
    q04 = q_evap + n_v * cp_w * (T_DIG - T_CND) / 3600.0
    q05 = q02 + h_liq(n["S09"], T_DIG, comps) - h_liq(n["S10"], T_BELT, comps)
    h_mix = h_liq(n["S12"], T_DIG, comps) + h_liq(n["S08"], T_CND, comps) + h_liq(n["S13"], temp["S13"], comps) \
        + h_liq(n["S18"], temp["S18"], comps)
    t14 = T0 + h_mix / ncp(n["S14"], comps)
    # R401 (core's conversion duty Q07) held at S14's temperature: its heat goes to E401
    dh_trim = reactions["reactions"][1]["heat_of_reaction"]["value"]
    xi_trim = n["S14"].get("ATH", 0.0) / 2.0
    q07 = -xi_trim * dh_trim / 3600.0 + h_mix - h_liq(n["S17"], t14, comps)
    core_q07 = streams["Q07"]["state"]["design"]["duty"]["value"] if streams["Q07"].get("state") else float("nan")
    print(f"R401: extent {xi_trim:.4f} kmol/h, Q07 {q07:.2f} kW (core: {core_q07:.2f} kW)")
    q06 = q03 + q07 + h_liq(n["S17"], t14, comps) - h_liq(n["S15"], T_LIQ, comps)
    out["S14"] = {"temperature": round(t14, 2)}
    out["S17"] = {"temperature": round(t14, 2)}
    out["Q04"] = {"duty": round(q04, 1)}
    out["Q05"] = {"duty": round(q05, 1)}
    out["Q06"] = {"duty": round(q06, 1)}
    print(f"Q04 condenser {q04:.1f} kW, Q05 cooling belt {q05:.1f} kW, S14 {t14:.2f} K, Q06 liquid alum cooler {q06:.1f} kW")

    # --- power
    p1 = UNIDO_POWER * P1_SHARE * m_melt / 1000.0
    p2 = UNIDO_POWER * (1 - P1_SHARE) * flow["S11"] / 1000.0
    out["P1"] = {"duty": round(p1, 1)}
    out["P2"] = {"duty": round(p2, 1)}
    print(f"P1 {p1:.1f} kW, P2 {p2:.1f} kW: {(p1 * flow['S09'] / m_melt + p2) / flow['S11'] * 1000:.2f} kWh per t of solid")

    # --- energy closure on the liquid basis
    feeds = h_liq(n["S01"], temp["S01"], comps) + h_liq(n["S02"], temp["S02"], comps) \
        + h_liq(n["S04"], temp["S04"], comps) + h_liq(n["S13"], temp["S13"], comps)
    released += -xi_trim * dh_trim / 3600.0
    feeds += h_liq(n["S18"], temp["S18"], comps)
    e_in = released + q00 + feeds
    e_out = q04 + q05 + q06 + h_liq(n["S11"], T_BELT, comps) + h_liq(n["S15"], T_LIQ, comps)
    print(f"energy closure: in {e_in:.1f} kW (reaction {released:.1f}, steam {q00:.1f}), out {e_out:.1f} kW "
          f"(cooling water {q04 + q05 + q06:.1f}); difference {(e_in - e_out) / e_in * 100:.3f} %")

    # --- specific figures per kg of each product
    for k in ("S01", "S04", "S02", "S13", "S18"):
        print(f"{k}: {flow[k]:.2f} kg/h")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
