"""Hydrator energy balance of hydrated-lime-1 (dry hydrated lime by atmospheric hydration), concept.

Run with `cheme run scripts/balance.py` from the process folder. It gives the values
process/flowsheet.yaml cites from it (DESIGN.md D-006 to D-010) and the splits its `recovery:`
blocks name:

- S3, the water to the premixer: the water the hydration binds, the free moisture the hydrate
  keeps and the excess water that the hydration heat evaporates. The excess is not chosen: it is
  what closes the energy balance of the premixer, hydrator and finishing chamber (one adiabatic
  box apart from the ASSUMED shell loss Q1), with the hydrate and the vent gas leaving at the
  ASSUMED hydrator temperature;
- S4, the air drawn into the hydrator by the filter fan: the air that makes the vent gas the
  CLM BREF's 800 m3 per t of hydrated lime (read as m3 at 273.15 K and 101.325 kPa, wet, D-008);
- Q1, the shell loss: an ASSUMED share of the hydration heat;
- P1 and P2, the electricity per t of quicklime (CLM BREF ranges, D-010);
- the splits: the vent's water share of V101 (steam against the moisture kept), the dust share
  of V101 (1.6 kg per t of hydrated lime, CLM BREF), the grit splits of S201 with the water that
  keeps the grit at the hydrate's moisture.

Thermochemistry: NASA Glenn polynomials (McBride et al., NASA TM-4513; JANAF-based data of the
solids) through core's Cantera integration, the data core's furnace model uses for lime-1. All
enthalpies are on the elements at 298.15 K, so the heat of hydration is inside them
(-65.18 kJ/mol at 298.15 K, printed as a check against the CLM BREF's 1.14 MJ per kg of CaO).
The MgO and the inerts do not react (D-005). The mass balance itself is core's (`cheme process
propagate`, with the specification `rate` and the tear S9); this script solves the same balance
to find the water, and prints the propagated streams beside its own as a cross-check.
"""

import json
import math
import os
from pathlib import Path

import yaml
from chemeascode.integrations import cantera

ROOT = Path(__file__).resolve().parents[1]
FLOWSHEET = yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
MATERIALS = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
REACTIONS = yaml.safe_load((ROOT / "process" / "reactions.yaml").read_text(encoding="utf-8"))
MW = {c["id"]: c["molar_mass"] for c in MATERIALS["components"]}
CASE = "design"

# ---- design inputs (DESIGN.md D-006 to D-010) ---------------------------------------------------
T_QL = 303.15  # K, ground quicklime to the premixer, ASSUMED (from the bin after the mill)
T_WATER = 288.15  # K, process water, ASSUMED
T_AIR = 298.15  # K, air drawn into the hydrator, design ambient
T_HYD = 373.15  # K, hydrate and vent gas at the hydrator outlet, ASSUMED (D-006)
MOISTURE = 0.005  # mass fraction of free water in the hydrate, ASSUMED (D-007)
VENT_NM3_PER_T = 800.0  # m3 (273.15 K, 101.325 kPa, wet) per t of hydrated lime, CLM BREF p. 227
DUST_KG_PER_T = 1.6  # kg dust raised per t of hydrated lime, CLM BREF p. 227 (800 m3 x 2 g/m3)
FILTER = 0.9975  # share of the vent dust collected and returned to the hydrator, ASSUMED (D-008)
LOSS_SHARE = 0.05  # shell loss as a share of the hydration heat, ASSUMED (D-006)
KWH_CRUSH = 7.0  # kWh per t of quicklime, quicklime mill, midpoint of 4-10 (CLM BREF 2.3.2.3)
KWH_HYD = 17.5  # kWh per t of quicklime, hydrator, classifier, conveying and filter fan,
#                 midpoint of 5-30 (CLM BREF 2.3.2.2)
NM3_PER_KMOL = 22.414  # m3 per kmol of ideal gas at 273.15 K and 101.325 kPa
P_ATM = 101.325  # kPa
# share of each component of the classifier feed rejected to the grit, ASSUMED (D-009)
GRIT = {"CACO3": 0.60, "SIO2": 0.50, "AL2O3": 0.50, "FE2O3": 0.50, "MGO": 0.30, "CAO": 0.80, "CAOH2": 0.01}

# 298.15 K, the reference of the formation enthalpies, may lie up to 2 K below a solid's data
# (300 K), as core's furnace model allows (its BELOW_RANGE)
BELOW_RANGE = 2.0
NASA = {"CAO": "CaO(s)", "CAOH2": "CaO2H2(s)", "CACO3": "CaCO3(caL)", "MGO": "MgO(s)",
        "SIO2": "SiO2(Lqz)", "AL2O3": "AL2O3(a)", "FE2O3": "Fe2O3(s)", "H2O(l)": "H2O(L)",
        "H2O(g)": "H2O", "N2": "N2", "O2": "O2", "AR": "Ar"}
SOLIDS = ["CAO", "CAOH2", "CACO3", "MGO", "SIO2", "AL2O3", "FE2O3"]
GASES = ["N2", "O2", "AR"]


def h(species: str, temperature: float) -> float:
    """kJ/kmol on the elements at 298.15 K (NASA Glenn data through Cantera)."""
    name = NASA[species]
    lo = cantera.nasa_species([name])[name]["temperature_ranges"][0]
    if temperature < lo - BELOW_RANGE:
        raise ValueError(f"{name} at {temperature} K is below its data ({lo} K)")
    return cantera.nasa_properties(name, temperature)[0]


def state(stream: str) -> dict:
    for s in FLOWSHEET["streams"]:
        if s["id"] == stream:
            return s["state"][CASE]
    raise KeyError(stream)


def mass_fractions(stream: str) -> dict[str, float]:
    comp = state(stream)["composition"]
    values = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return values
    total = sum(x * MW[k] for k, x in values.items())
    return {k: x * MW[k] / total for k, x in values.items()}


def target() -> float:
    spec = next(s for s in FLOWSHEET["specs"] if s["id"] == "rate")
    return float(spec["target"]["value"])


def conversion() -> float:
    return float(next(r for r in REACTIONS["reactions"] if r["id"] == "HYD")["conversion"]["value"])


def p_sat_water(t: float) -> float:
    """kPa, Antoine of Stull (1947), 255.9-373 K, NIST WebBook (bar -> kPa)."""
    return 100.0 * 10 ** (4.6543 - 1435.264 / (t - 64.848))


def dew_point(p_kpa: float) -> float:
    return 1435.264 / (4.6543 - math.log10(p_kpa / 100.0)) + 64.848


def air_mole_fractions() -> dict[str, float]:
    comp = state("S4")["composition"]
    assert comp["basis"] == "mole_fraction"
    return {k: float(v) for k, v in comp["values"].items() if float(v) > 0}


def solve(product_kg_h: float) -> dict:
    w = mass_fractions("S1")
    y_air = air_mole_fractions()
    mw_air = sum(y * MW[k] for k, y in y_air.items())
    h_air = lambda t: sum(y * h(k, t) for k, y in y_air.items())  # noqa: E731, kJ/kmol of air
    x_conv = conversion()
    dh_298 = h("CAOH2", 298.15) - h("CAO", 298.15) - h("H2O(l)", 298.15)  # kJ/kmol, < 0
    feed = product_kg_h * 0.77  # first guess of the quicklime, kg/h
    ret = {k: 0.0 for k in SOLIDS}  # dust returned by the filter, kg/h
    for _ in range(200):
        ql = {k: feed * w.get(k, 0.0) for k in SOLIDS}
        into = {k: ql[k] + ret[k] for k in SOLIDS}
        xi = x_conv * into["CAO"] / MW["CAO"]  # kmol/h hydrated
        dry = dict(into)
        dry["CAO"] -= xi * MW["CAO"]
        dry["CAOH2"] += xi * MW["CAOH2"]
        dry_total = sum(dry.values())
        dust_total = DUST_KG_PER_T * product_kg_h / 1000.0
        d = dust_total / dry_total
        dust = {k: d * dry[k] for k in SOLIDS}
        solid = {k: dry[k] - dust[k] for k in SOLIDS}  # V101's solid outlet, dry
        solid_dry = sum(solid.values())
        moist = MOISTURE / (1.0 - MOISTURE) * solid_dry
        grit = {k: GRIT.get(k, 0.0) * solid[k] for k in SOLIDS}
        grit_dry = sum(grit.values())
        grit_h2o_share = grit_dry / solid_dry  # the grit keeps the hydrate's moisture
        product = (solid_dry - grit_dry) + moist * (1.0 - grit_h2o_share)
        # energy balance of the hydrator box (premixer, hydrator, finishing chamber): linear in
        # the vent's steam V and air A (kmol/h); the water fed is bound + moisture + steam
        q_loss = LOSS_SHARE * xi * (-dh_298)  # kJ/h
        h_in_fixed = (sum(ql[k] / MW[k] * h(k, T_QL) for k in SOLIDS)
                      + sum(ret[k] / MW[k] * h(k, T_HYD) for k in SOLIDS))
        h_out_fixed = (sum(dry[k] / MW[k] * h(k, T_HYD) for k in SOLIDS)  # solid and dust
                       + moist / MW["H2O"] * h("H2O(l)", T_HYD))
        water_fixed = xi + moist / MW["H2O"]  # kmol/h of the water fed that does not evaporate
        # V (h_g(T_HYD) - h_l(T_WATER)) + A (h_air(T_HYD) - h_air(T_AIR))
        #   = h_in_fixed + water_fixed h_l(T_WATER) - h_out_fixed - q_loss
        rhs = h_in_fixed + water_fixed * h("H2O(l)", T_WATER) - h_out_fixed - q_loss
        a_v = h("H2O(g)", T_HYD) - h("H2O(l)", T_WATER)
        a_a = h_air(T_HYD) - h_air(T_AIR)
        n_vent = VENT_NM3_PER_T * product_kg_h / 1000.0 / NM3_PER_KMOL  # kmol/h, V + A
        # V a_v + (n_vent - V) a_a = rhs
        steam = (rhs - n_vent * a_a) / (a_v - a_a)
        air = n_vent - steam
        new_ret = {k: FILTER * dust[k] for k in SOLIDS}
        new_feed = feed * product_kg_h / product
        if abs(new_feed - feed) < 1e-9 and all(abs(new_ret[k] - ret[k]) < 1e-9 for k in SOLIDS):
            break
        feed, ret = new_feed, new_ret
    water = (water_fixed + steam) * MW["H2O"]
    # the closure of the hydrator box with every stream at its own state (kW): in - out - loss
    residual = (h_in_fixed + (water_fixed + steam) * h("H2O(l)", T_WATER) + air * h_air(T_AIR)
                - h_out_fixed - steam * h("H2O(g)", T_HYD) - air * h_air(T_HYD) - q_loss) / 3600.0
    return {
        "residual": residual,
        "feed": feed, "ql": ql, "ret": ret, "xi": xi, "dry": dry, "dust": dust, "d": d,
        "solid": solid, "moist": moist, "grit": grit, "grit_h2o_share": grit_h2o_share,
        "product": product, "steam": steam, "air": air, "air_kg": air * mw_air, "water": water,
        "q_loss": q_loss / 3600.0, "dh_298": dh_298, "n_vent": n_vent,
        "terms": {"quicklime in": sum(ql[k] / MW[k] * h(k, T_QL) for k in SOLIDS),
                  "water bound + moisture (liquid in)": water_fixed * h("H2O(l)", T_WATER)},
        "a_v": a_v, "a_a": a_a,
    }


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON
    (the process library's balance-output contract, its docs/adr/0027)."""
    out = os.environ.get("BALANCE_OUTPUT")
    if out:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(out).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


def propagated(stream: str) -> float | None:
    f = state(stream).get("flow")
    return float(f["value"]) if f else None


def main() -> None:
    p = target()
    r = solve(p)
    feed, xi = r["feed"], r["xi"]
    cao_in = r["ql"]["CAO"]
    heat = -r["dh_298"] * xi / 3600.0  # kW at 298.15 K
    p1 = KWH_CRUSH * feed / 1000.0
    p2 = KWH_HYD * feed / 1000.0
    stoich = xi * MW["H2O"]
    steam_kg = r["steam"] * MW["H2O"]
    print(f"quicklime S1 {feed:.1f} kg/h (CaO {cao_in:.1f}); product {r['product']:.1f} kg/h")
    print(f"heat of hydration {r['dh_298'] / 1000:.3f} kJ/mol at 298.15 K = "
          f"{-r['dh_298'] / MW['CAO'] / 1000:.4f} MJ/kg CaO (CLM BREF: 1.14)")
    print(f"hydration heat {heat:.1f} kW; shell loss Q1 {r['q_loss']:.1f} kW")
    print(f"water S3 {r['water']:.2f} kg/h = {r['water'] / feed:.4f} kg/kg quicklime = "
          f"{r['water'] / stoich:.3f} x the water bound ({stoich:.1f} kg/h); "
          f"steam {steam_kg:.1f} kg/h; moisture {r['moist']:.1f} kg/h")
    print(f"air S4 {r['air_kg']:.2f} kg/h ({r['air']:.2f} kmol/h); vent {r['n_vent'] * NM3_PER_KMOL:.0f} Nm3/h wet")
    y_steam = r["steam"] / (r["steam"] + r["air"])
    p_steam = y_steam * P_ATM
    print(f"vent steam mole fraction {y_steam:.4f}, partial pressure {p_steam:.1f} kPa, dew point "
          f"{dew_point(p_steam):.1f} K (hydrator {T_HYD} K; p_sat there {p_sat_water(T_HYD):.1f} kPa)")
    actual = r["n_vent"] * 8.314462618 * T_HYD / P_ATM  # m3/h at T_HYD
    print(f"vent at {T_HYD} K: {actual:.0f} m3/h, {actual / p * 1000:.0f} m3 per t hydrated lime")
    dust = sum(r["dust"].values())
    slip = dust * (1 - FILTER)
    print(f"vent dust {dust:.2f} kg/h, {dust / (r['n_vent'] * NM3_PER_KMOL) * 1e6:.0f} mg/Nm3 raw; stack "
          f"{slip:.3f} kg/h, {slip / (r['n_vent'] * NM3_PER_KMOL) * 1e6:.1f} mg/Nm3 (as emitted, wet)")
    print(f"V101 split: dust share {r['d']:.8f}; H2O to vent {r['steam'] * MW['H2O'] / (steam_kg + r['moist']):.7f}")
    print(f"S201 H2O to grit {r['grit_h2o_share']:.7f}")
    grit = sum(r["grit"].values()) + r["moist"] * r["grit_h2o_share"]
    print(f"grit {grit:.2f} kg/h = {grit / p:.4f} kg/kg product")
    prod = {k: r["solid"][k] - r["grit"][k] for k in SOLIDS}
    prod["H2O"] = r["moist"] * (1 - r["grit_h2o_share"])
    print("product mass fractions: " + ", ".join(f"{k} {v / r['product']:.5f}" for k, v in prod.items()))
    print(f"P1 {p1:.1f} kW, P2 {p2:.1f} kW; {(p1 + p2) / p * 1000:.2f} kWh per t hydrated lime")
    # energy terms (kW) of the hydrator box, for DESIGN.md
    sens_solids = sum(r["dry"][k] / MW[k] * (h(k, T_HYD) - h(k, 298.15)) for k in SOLIDS) / 3600
    sens_ql = sum(r["ql"][k] / MW[k] * (h(k, T_QL) - h(k, 298.15)) for k in SOLIDS) / 3600
    evap = r["steam"] * (h("H2O(g)", T_HYD) - h("H2O(l)", T_WATER)) / 3600
    moist_heat = r["moist"] / MW["H2O"] * (h("H2O(l)", T_HYD) - h("H2O(l)", T_WATER)) / 3600
    bound_heat = xi * (h("H2O(l)", 298.15) - h("H2O(l)", T_WATER)) / 3600
    air_heat = r["air"] * r["a_a"] / 3600
    print(f"energy (kW): hydration {heat:.1f} + quicklime above 298 K {sens_ql:.1f} = steam "
          f"{evap:.1f} + solids to {T_HYD} K {sens_solids:.1f} + moisture {moist_heat:.1f} + "
          f"bound water to 298 K {bound_heat:.1f} + air {air_heat:.1f} + loss {r['q_loss']:.1f}")
    print(f"energy balance of the hydrator box: residual {r['residual']:.2e} kW "
          f"(in - out - loss, every stream at its own temperature and phase)")
    for s in ("S1", "S3", "S4", "S12", "S13", "S10"):
        try:
            print(f"  flowsheet {s}: {propagated(s)}")
        except KeyError:
            pass
    write_balance_output({CASE: {
        "S3": {"flow": round(r["water"], 2)},
        "S4": {"flow": round(r["air_kg"], 2)},
        "P1": {"duty": round(p1, 1)},
        "P2": {"duty": round(p2, 1)},
        "Q1": {"duty": round(r["q_loss"], 1)},
    }})


if __name__ == "__main__":
    main()
