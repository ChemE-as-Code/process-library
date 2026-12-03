"""What core cannot calculate in the ammonium sulfate plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
acid and ammonia feeds, the vent scrubber's acid and water, the venturi scrubber's water, the
centrifuge wash, the surplus condensate and the fluid-bed air (design specifications), the
reaction zone R101 (conversion step), the crystallizer CR101, the centrifuge CF301 and the dryer
DR401 (core's models), the component separators and the recycle (tear S06). It also writes Q01,
the heat of neutralisation that R101 hands to the crystallizer: core's conversion-step duty on
the liquid basis (ADR 0059). This script reads the propagated streams and gives what core has no
model for, or what a design specification cannot target (L-1):

- the temperature of the saturator feed S06 (the inlets mixed adiabatically on the liquid basis),
  which core's duty of R101 takes, and Q01 reproduced from it;
- the water the crystallizer must evaporate so that its energy balance (core's crystallizer
  model: latent heat less the heat of crystallization) uses exactly Q01, printed as the spec
  `vapour`'s ratio per kg of product (entered in process/flowsheet.yaml by hand);
- the slurry's crystal content that the crystallizer's evaporation share gives;
- the temperatures of the centrifuge's cake and mother liquor (S25, S26: slurry and wash mixed);
- the duties of the ammonia vaporiser (Q02) and of the surface condenser to cooling water (Q03);
- the fluid bed's air (drying air heated to 423.15 K on Q04, cooling air for the cooling zone),
  printed as the spec `air`'s ratio, and the exhaust's temperature S30;
- the dust shares of D401 and S401 that give AP-42's 109 and 0.14 kg per t of product;
- the power: pumps and vacuum pump (P1), centrifuge (P2), fans, screens and conveyors (P3);
- cross-checks: the dryer's duty (core's, Q04), the water balance, the venturi scrubber's
  humidification (not modelled, L-3) and the plant's energy closure.

Enthalpy basis: each component as a liquid at 298.15 K with process/materials.yaml's constant
liquid heat capacities (crystals with their solid value), the same as core's conversion-step
duty, so that Q01 found here reproduces core's. Ammonia, nitrogen and oxygen carry their
ideal-gas heat capacity and no latent heat. Water vapour adds the heat of vaporization at its own
temperature (thermo 0.6.1 EnthalpyVaporization, IAPWS fit). The liquid ammonia feed (S01) is
vaporised on thermo's own data. The heats of solution of ammonia in the condensate and of the acid
in the vent scrubber are left out (a few kW, L-2).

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
R = 8.314462  # kJ/(kmol K)

# design choices (DESIGN.md D-005 to D-008), ASSUMED unless a source is named
T_CR = 343.15  # crystallizer (D-005)
LATENT_CR = 2333.1  # kJ/kg water at 343.15 K (thermo 0.6.1), the crystallizer model's value
HCRYST = -48.5  # kJ/kg crystal (UNIDO chapter VIII Table 1, our reading of its unit)
DUST_UNCONTROLLED = 0.109  # kg/kg product, AP-42 Table 8.4-1, fluidized-bed dryer, uncontrolled
DUST_CONTROLLED = 0.00014  # kg/kg product, AP-42 Table 8.4-1, fluidized-bed dryer, wet scrubber
T_AIR_HOT = 423.15  # drying air after the steam heater (LP steam at 438 K), ASSUMED
T_COOL_AIR_OUT = 333.15  # cooling air leaving the cooling zone, ASSUMED
DRYER_EFF = 0.55  # the dryer model's efficiency (process/flowsheet.yaml DR401)
SUPERHEAT_K = 3.0  # the liquor's temperature rise in the circulation line, ASSUMED (D-005)
CIRC_DP_KPA = 50.0  # circulation pump head (axial pump), ASSUMED
PUMP_EFF = 0.65  # pumps and motors, ASSUMED
FAN_EFF = 0.70  # fans and motors, ASSUMED
FAN_DP_KPA = 11.0  # distributor and bed 4, venturi scrubber 6, ducts 1 kPa, ASSUMED
VACUUM_KW = 15.0  # liquid-ring vacuum pump of the condenser, ASSUMED allowance
CENTRIFUGE_KWH_T = 3.0  # pusher centrifuge, kWh per t of cake, ASSUMED
HANDLING_KWH_T = 1.5  # screens, conveyors, bucket elevator, kWh per t of product, ASSUMED
DP = {  # pump pressure rises, kPa, ASSUMED
    "S01": 600.0,  # ammonia from storage to the vaporiser
    "S03": 300.0,  # acid from storage
    "S11": 200.0,  # slurry to the centrifuge
    "S26": 200.0,  # mother liquor back
    "S16": 300.0,  # condensate from the hotwell
    "S33": 200.0,  # venturi scrubber liquor
}
RHO = {"S01": 680.0, "S03": 1830.0, "S11": 1450.0, "S26": 1270.0, "S16": 990.0, "S33": 1150.0, "LIQUOR": 1250.0}  # kg/m3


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


def water():
    global _WATER
    if _WATER is None:
        from thermo import Chemical

        _WATER = Chemical("7732-18-5")
    return _WATER


def hvap_water(t: float) -> float:
    """kJ/kmol, thermo 0.6.1."""
    return water().EnthalpyVaporization(t)


def h_liq(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a stream on the liquid basis (ammonia, nitrogen, oxygen as gases, crystals as solid)."""
    return sum(v * comps[c]["liquid_heat_capacity"] * (t - T0) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float, comps: dict) -> float:
    """kW: a vapour: its water vaporised at t, the rest as on the liquid basis."""
    return h_liq(n, t, comps) + n.get("H2O", 0.0) * hvap_water(t) / 3600.0


def mass(n: dict[str, float], comps: dict) -> float:
    return sum(v * comps[c]["molar_mass"] for c, v in n.items())


def cp_kw(n: dict[str, float], comps: dict) -> float:
    return sum(v * comps[c]["liquid_heat_capacity"] for c, v in n.items()) / 3600.0


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float], comps: dict) -> float:
    """Adiabatic mixing on the liquid basis (constant heat capacities: closed form)."""
    h_in = sum(h_liq(n, t, comps) for n, t in parts)
    return T0 + h_in / cp_kw(n_out, comps)


def nh3_vaporiser(n_nh3: float, t_in: float, p_kpa: float, t_out: float) -> tuple[float, float]:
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
    mw = {c: comps[c]["molar_mass"] for c in comps}
    out: dict[str, dict] = {}
    product = n["S34"]["AS_s"] * mw["AS_s"]  # kg/h of crystals in the product
    product_t = flow["S34"] / 1000.0  # t/h of product

    # centrifuge: the slurry and the wash water mixed; cake and mother liquor leave at it
    t_cf = mix_t([(n["S11"], temp["S11"]), (n["S24"], temp["S24"])],
                 {c: n["S25"].get(c, 0.0) + n["S26"].get(c, 0.0) for c in comps}, comps)
    out["S25"] = {"temperature": round(t_cf, 2)}
    out["S26"] = {"temperature": round(t_cf, 2)}

    # the scrubber liquors: M202 (absorbed ammonia, acid, condensate) and M401 (dust in
    # condensate), mixed adiabatically; the dust comes at the exhaust's temperature (below)
    t21 = mix_t([(n[s], temp[s]) for s in ("S05", "S18", "S23")], n["S21"], comps)
    out["S21"] = {"temperature": round(t21, 2)}

    # fluid bed: drying air carries Q04 (core's dryer duty) from 298.15 to 423.15 K; cooling air
    # takes the crystals from 373.15 to 318.15 K and leaves at 333.15 K
    q04 = energy["Q04"]["state"]["design"]["duty"]["value"]
    air = n["S29"]
    cp_air_kmol = sum(air[c] / sum(air.values()) * comps[c]["liquid_heat_capacity"] for c in air)
    kmol_dry = q04 * 3600.0 / (cp_air_kmol * (T_AIR_HOT - temp["S29"]))
    # the cooling zone: the crystals and their dust from 373.15 K; the dust leaves with the air
    q_cool = h_liq(n["S27"], temp["S27"], comps) - h_liq(n["S31"], temp["S31"], comps) \
        - h_liq(n["S35"], temp["S31"], comps)
    kmol_cool = q_cool * 3600.0 / (cp_air_kmol * (T_COOL_AIR_OUT - temp["S29"]))
    kmol_air = kmol_dry + kmol_cool
    n2_ratio = kmol_air * 0.79 * mw["N2"] / product
    # exhaust: the drying air's heat left after the cake (1 - efficiency) and the cooling heat,
    # dust and air at one temperature
    gas30 = n["S30"]
    t30 = T0 + (h_liq(gas30, temp["S29"], comps) + h_liq(n["S35"], temp["S31"], comps)
                + (1.0 - DRYER_EFF) * q04 + q_cool) / cp_kw(gas30, comps)
    out["S30"] = {"temperature": round(t30, 2)}
    # the venturi scrubber passes the gas and the dryer vapour without a heat balance (its
    # humidification is not modelled, L-3): the cleaned gas leaves at the two mixed, the dust at
    # the gas's temperature
    t32 = (h_liq(gas30, t30, comps) + h_liq(n["S28"], temp["S28"], comps)) / cp_kw(
        {c: gas30.get(c, 0.0) + n["S28"].get(c, 0.0) for c in comps}, comps) + T0
    out["S32"] = {"temperature": round(t32, 2)}
    out["S35"] = {"temperature": round(t30, 2)}
    t33 = mix_t([(n["S19"], temp["S19"]), (n["S35"], t30)], n["S33"], comps)
    out["S33"] = {"temperature": round(t33, 2)}
    air_kg = mass({c: kmol_air * air[c] / sum(air.values()) for c in air}, comps)
    print(f"fluid bed: Q04 {q04:.1f} kW (core's dryer model), cooling zone {q_cool:.1f} kW; air {air_kg:.0f} kg/h "
          f"({kmol_air * 22.414:.0f} Nm3/h: drying {kmol_dry * 22.414:.0f}, cooling {kmol_cool * 22.414:.0f}); "
          f"spec air ratio N2 per product {n2_ratio:.4f} (flowsheet {n['S29']['N2'] * mw['N2'] / product:.4f}); "
          f"exhaust {t30:.2f} K, after the scrubber {t32:.2f} K")

    # S06: the saturator's inlets mixed on the liquid basis, without reaction, at the
    # temperatures written above
    inlets = ("S02", "S04", "S17", "S21", "S26", "S33", "S36")
    temps_in = {s: temp[s] for s in inlets}
    temps_in.update({"S26": t_cf, "S21": t21, "S33": t33})
    t06 = mix_t([(n[s], temps_in[s]) for s in inlets], n["S06"], comps)
    out["S06"] = {"temperature": round(t06, 2)}

    # R101 as core counts it (ADR 0059): Q01 = -sum(extent x dHr) - [out from 298.15 K to its T]
    # + [in from S06's one temperature to 298.15 K]
    dhr = {r["id"]: r["heat_of_reaction"]["value"] for r in reactions["reactions"]}
    ext_neu = n["S06"]["H2SO4"] - n["S07"].get("H2SO4", 0.0)
    ext_dis = n["S06"].get("AS_s", 0.0) - n["S07"].get("AS_s", 0.0)
    released = -(ext_neu * dhr["NEU"] + ext_dis * dhr["DIS"]) / 3600.0
    q01 = released - h_liq(n["S07"], temp["S07"], comps) + h_liq(n["S06"], t06, comps)
    core_q01 = energy["Q01"]["state"]["design"]["duty"]["value"] if energy["Q01"].get("state") else float("nan")

    # CR101: core's crystallizer energy (feed at its own temperature: no sensible heat):
    # duty = evaporated x latent + crystals x heat of crystallization. The water that uses Q01
    crystals = n["S11"]["AS_s"] * mw["AS_s"]
    evap = n["S10"]["H2O"] * mw["H2O"]
    duty_cr = (evap * LATENT_CR + crystals * HCRYST) / 3600.0
    evap_needed = (q01 * 3600.0 - crystals * HCRYST) / LATENT_CR
    slurry_solids = crystals / flow["S11"]
    feed_water = n["S09"]["H2O"] * mw["H2O"]
    print(f"R101: extents NEU {ext_neu:.3f}, DIS {ext_dis:.3f} kmol/h; heat released {released:.1f} kW; "
          f"feed S06 at {t06:.2f} K; Q01 here {q01:.1f} kW, core {core_q01:.1f} kW")
    print(f"CR101: crystals {crystals:.1f} kg/h, evaporated {evap:.1f} kg/h (duty {duty_cr:.1f} kW); "
          f"evaporation that uses Q01: {evap_needed:.1f} kg/h; spec vapour ratio {evap_needed / product:.4f} "
          f"(flowsheet {evap / product:.4f}); slurry {slurry_solids * 100:.1f} wt% crystals; "
          f"evaporation share of the feed's water {evap / feed_water:.4f}")

    # E101: liquid ammonia vaporised at S01's pressure and superheated (thermo), on E-201's vapour
    q02, t_sat = nh3_vaporiser(n["S01"]["NH3"], temp["S01"], st["S01"]["pressure"]["value"], temp["S02"])
    out["Q02"] = {"duty": round(q02, 1)}
    # E201: the vapour with the slip and the in-leakage condensed and subcooled; the
    # non-condensables (air, ammonia) cool as gases
    gas_in_14 = {c: v for c, v in n["S13"].items() if c in ("N2", "O2", "NH3")}
    water_13 = {"H2O": n["S13"].get("H2O", 0.0)}
    t13 = mix_t([(n["S10"], temp["S10"]), (n["S08"], temp["S08"]), (n["S12"], temp["S12"])], n["S13"], comps)
    q_e201 = (h_vap(water_13, temp["S10"], comps) + h_liq(gas_in_14, t13, comps)
              - h_liq(n["S14"], temp["S14"], comps))
    out["Q03"] = {"duty": round(q_e201 - q02, 1)}

    # dust: AP-42's factors per t of product, as shares of what enters D401 and S401
    d401 = DUST_UNCONTROLLED * product / (n["S27"]["AS_s"] * mw["AS_s"])
    s401 = DUST_CONTROLLED / DUST_UNCONTROLLED
    dust_out = n["S32"].get("AS_s", 0.0) * mw["AS_s"]
    dust_in = n["S30"].get("AS_s", 0.0) * mw["AS_s"]
    print(f"dust: D401 share for {DUST_UNCONTROLLED * 1000:.0f} kg/t: {d401:.5f} (gives {dust_in / product * 1000:.1f} kg/t); "
          f"S401 share for {DUST_CONTROLLED * 1000:.2f} kg/t: {s401:.6f} (gives {dust_out / product * 1000:.3f} kg/t)")

    # power
    def pump(kg_h: float, rho: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / rho * dp_kpa / PUMP_EFF

    circ = q01 / (2.70 * SUPERHEAT_K)  # kg/s of liquor through the circulation line
    p_circ = circ / RHO["LIQUOR"] * CIRC_DP_KPA / PUMP_EFF
    p1 = p_circ + sum(pump(flow[s], RHO[s], DP[s]) for s in DP) + VACUUM_KW
    p2 = CENTRIFUGE_KWH_T * flow["S25"] / 1000.0
    v_exh = (sum(n["S30"].values()) + n["S28"]["H2O"]) * R * t30 / st["S30"]["pressure"]["value"] / 3600.0  # m3/s
    p3 = v_exh * FAN_DP_KPA / FAN_EFF + HANDLING_KWH_T * product_t
    out["P1"] = {"duty": round(p1, 1)}
    out["P2"] = {"duty": round(p2, 1)}
    out["P3"] = {"duty": round(p3, 1)}
    print(f"power: circulation {circ * 3.6:.0f} t/h ({circ / RHO['LIQUOR'] * 3600:.0f} m3/h) {p_circ:.1f} kW; "
          f"P1 {p1:.1f}, P2 {p2:.1f}, P3 {p3:.1f} kW (fans {v_exh * FAN_DP_KPA / FAN_EFF:.1f}); "
          f"{(p1 + p2 + p3) / product_t:.2f} kWh per t of product")

    for key, value in out.items():
        print(key, value)
    print(f"ammonia: vaporised at {t_sat:.2f} K; Q02 {q02:.1f} kW, E-201 in all {q_e201:.1f} kW")

    # per t of product
    print(f"per t of product: ammonia {flow['S01'] / product_t:.2f} kg, acid 98.5 % {flow['S03'] / product_t:.2f} kg, "
          f"wash water {flow['S24'] / product_t:.2f} kg, steam heat {q04 / product_t:.2f} kWh, cooling water "
          f"{(q_e201 - q02) / product_t:.1f} kWh, surplus condensate {flow['S20'] / product_t:.1f} kg, "
          f"dryer vapour {flow['S28'] / product_t:.1f} kg")

    # cross-checks, not flowsheet values
    # the dryer's duty by hand (core's model): the cake to 373.15 K, its water evaporated
    cake = flow["S25"]
    q04_hand = (cake * 1.48 * (373.15 - t_cf) + flow["S28"] * 2256.4) / 3600.0 / DRYER_EFF
    print(f"dryer: Q04 by hand at the cake's {t_cf:.2f} K {q04_hand:.1f} kW, core's model {q04:.1f} kW "
          f"(the model takes the inlet temperature given in dryer.energy)")
    # water balance: in with the acid and the wash, out with the dryer vapour, the surplus
    # condensate, the vent and the product
    w_in = n["S03"].get("H2O", 0.0) * mw["H2O"] + flow["S24"]
    w_out = sum(n[s].get("H2O", 0.0) * mw["H2O"] for s in ("S28", "S20", "S22", "S34"))
    print(f"water: in {w_in:.1f} kg/h (acid {n['S03']['H2O'] * mw['H2O']:.1f}, wash {flow['S24']:.1f}), "
          f"out {w_out:.1f} kg/h (dryer vapour {flow['S28']:.1f}, surplus {n['S20']['H2O'] * mw['H2O']:.1f}, "
          f"product {n['S34'].get('H2O', 0.0) * mw['H2O']:.1f})")
    # the venturi scrubber's humidification (L-3): the exhaust cooled adiabatically to saturation,
    # solved by bisection on the temperature
    p_kpa = st["S32"]["pressure"]["value"]
    dry_kmol = sum(v for c, v in n["S30"].items() if c in ("N2", "O2"))
    w_kmol = n["S28"]["H2O"]
    cp_gas = (dry_kmol * cp_air_kmol + w_kmol * 33.6) / 3600.0  # kW/K, water vapour 33.6 kJ/(kmol K)

    def excess(t: float) -> float:
        psat = water().VaporPressure(t) / 1000.0
        w_sat = dry_kmol * psat / (p_kpa - psat)
        return cp_gas * (t32 - t) - (w_sat - w_kmol) * hvap_water(t) / 3600.0

    lo, hi = 280.0, t32
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if excess(mid) > 0 else (lo, mid)
    t_sat_ex = 0.5 * (lo + hi)
    psat = water().VaporPressure(t_sat_ex) / 1000.0
    humid = max(dry_kmol * psat / (p_kpa - psat) - w_kmol, 0.0) * mw["H2O"]
    print(f"venturi scrubber, not modelled (L-3): the exhaust would saturate at about {t_sat_ex:.1f} K and take up "
          f"{humid:.0f} kg/h of water ({humid / product_t:.0f} kg/t), which the surplus condensate "
          f"({flow['S20']:.0f} kg/h) {'covers' if flow['S20'] >= humid else 'does not cover'}")
    # the plant's energy closure on the liquid basis: the heats released (neutralisation and
    # dissolution in R101, crystallization in CR101) and the steam in, the feeds' enthalpies
    # (the liquid ammonia: its gas less what E-101 gave it), against the cooling water and the
    # products' enthalpies (the cleaned exhaust and the dryer vapour, the surplus condensate, the
    # vent, the crystals)
    feeds = (h_liq(n["S01"], temp["S02"], comps) - q02
             + sum(h_liq(n[s], temp[s], comps) for s in ("S03", "S24", "S29", "S12")))
    products = (h_liq(n["S34"], temp["S34"], comps) + h_liq(n["S20"], temp["S20"], comps)
                + h_liq(n["S22"], temp["S22"], comps) + h_liq(n["S32"], t32, comps)
                + n["S32"].get("H2O", 0.0) * hvap_water(temp["S28"]) / 3600.0)
    heat_cryst = -crystals * HCRYST / 3600.0
    # core's crystallizer takes its heat of crystallization at its own temperature, the liquid
    # basis at 298.15 K: the crystals' (solid) and the dissolved salt's heat capacities differ, so
    # the crystals formed carry this much more sensible heat on the liquid basis than the salt
    # they came from (L-2)
    n_cryst = n["S11"]["AS_s"]
    basis_term = n_cryst * (comps["AS_s"]["liquid_heat_capacity"] - comps["AS"]["liquid_heat_capacity"]) \
        * (T_CR - T0) / 3600.0
    e_in = released + heat_cryst + basis_term + q04 + feeds
    e_out = (q_e201 - q02) + products
    print(f"energy closure: in {e_in:.1f} kW (reactions {released:.1f}, crystallization {heat_cryst:.1f}, "
          f"basis term {basis_term:.1f}, steam {q04:.1f}), out {e_out:.1f} kW (cooling water {q_e201 - q02:.1f}); "
          f"difference {(e_in - e_out) / e_in * 100:.2f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    _ = math  # imported for interactive use


if __name__ == "__main__":
    main()
