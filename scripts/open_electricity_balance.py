"""Grid electricity of a location from its national energy balance (#3162, ADR 0052).

For the locations under ``balances`` of ``lci/open/sources/electricity-factors.yaml``,
``open_electricity.py`` takes the activities from here instead of Ember's shares and life cycle
medians. The model, per kWh delivered:

- the fuel burned for electricity, by fuel and plant type (Eurostat ``nrg_bal_c``). The fuel of a
  combined heat and power plant is shared between electricity E and heat Q by exergy,
  E / (E + Ch Q);
- the stack's CO2, CH4 and N2O from that fuel. The fuels' supply chains are inputs, and so are
  wind, photovoltaic and hydro power;
- divided by the net supply: gross production less the power plants' own use, pumping and battery
  charging, and less the grid loss over all electricity the grid takes in, imports included.

Electricity imported is taken to be like the national generation. The extract is written from the two
JSON answers of the Eurostat API (the query and their sha256 are in the factors file):

    python3 scripts/open_electricity_balance.py --library . --location DE --bal-c c.json --bal-peh peh.json
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import open_categories
import open_electricity as grid

CH4_BIO = {"uuid": "da1157e2-7593-4dfd-80dd-a3449b37a4d8", "name": "Methane, non-fossil", "categories": ["air"], "unit": "kilogram"}
MMBTU_GJ = 1.055056  # the international table Btu
PLANTS = ("MAPE", "MAPCHP", "APE", "APCHP")  # main activity and autoproducers; electricity only and CHP
#: electricity (E7000) of the balance: what the grid takes in and where it goes
GRID_ROWS = ("IMP", "EXP", "DL", "AFC", "NRG_E", "NRG_EHG_E", "TI_EHG_EPS", "TI_EHG_CB", "TI_EHG_EDHP", "TI_HYDP_E")
COLUMNS = ["geo", "table", "nrg_bal", "siec", "gwh"]


def decode(data: dict) -> dict[tuple[str, str], float]:
    """(balance item, fuel) -> GWh of a Eurostat JSON-stat answer for one country, year and unit."""
    out = {}
    for index, value in data["value"].items():
        offset, labels = int(index), {}
        for dimension, size in reversed(list(zip(data["id"], data["size"], strict=True))):
            offset, position = divmod(offset, size)
            codes = data["dimension"][dimension]["category"]["index"]
            labels[dimension] = next(code for code, i in codes.items() if i == position)
        out[labels["nrg_bal"], labels["siec"]] = value
    return out


def write_extract(library: Path, code: str, answers: dict[str, Path]) -> Path:
    factors = grid.load_factors(library)
    spec, pinned = factors["balances"][code], factors["sources"]["eurostat-balance"]["sha256"]
    rows = []
    for table, path in answers.items():
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != pinned[table]:
            raise SystemExit(f"{path}: sha256 is not the pinned one of {table}")
        for (item, siec), value in sorted(decode(json.loads(raw)).items()):
            fuels = siec in spec["fuels"] or siec in spec["generation"] or siec == "TOTAL"
            if table == "nrg_bal_c":
                keep = siec == "E7000" and item in GRID_ROWS or siec in spec["fuels"] and item in {f"TI_EHG_{p}_E" for p in PLANTS}
            else:
                keep = fuels and item in {*(f"GEP_{p}" for p in PLANTS), "GHP_MAPCHP", "GHP_APCHP"}
            if keep and value:
                rows.append({"geo": code, "table": table, "nrg_bal": item, "siec": siec, "gwh": value})
    target = library / spec["extract"]
    with target.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return target


def read(library: Path, code: str, spec: dict) -> dict[tuple[str, str], float]:
    with (library / spec["extract"]).open(encoding="utf-8", newline="") as handle:
        return {(r["nrg_bal"], r["siec"]): float(r["gwh"]) for r in csv.DictReader(handle) if r["geo"] == code}


def fuel_for_electricity(balance: dict, siec: str, heat_exergy: float) -> float:
    """GWh of a fuel charged to electricity, over the plant types."""
    total = 0.0
    for plant in PLANTS:
        fuel = balance.get((f"TI_EHG_{plant}_E", siec), 0.0)
        electricity = balance.get((f"GEP_{plant}", siec), 0.0)
        heat = balance.get((f"GHP_{plant}", siec), 0.0)
        if fuel and not electricity + heat:
            raise SystemExit(f"{siec}: fuel in {plant} plants without an output")
        if fuel:
            total += fuel * electricity / (electricity + heat_exergy * heat)
    return total


def supply(balance: dict) -> dict[str, float]:
    """Net generation and what the grid takes in, GWh, and the loss share of the latter."""
    row = {item: balance.get((item, "E7000"), 0.0) for item in GRID_ROWS}
    gross = sum(balance[f"GEP_{plant}", "TOTAL"] for plant in PLANTS)
    net = gross - row["NRG_EHG_E"] - row["TI_EHG_EPS"] - row["TI_EHG_CB"]
    taken_in = net + row["IMP"] - row["EXP"]
    used = row["AFC"] + row["DL"] + row["NRG_E"] - row["NRG_EHG_E"] + row["TI_EHG_EDHP"] + row["TI_HYDP_E"]
    if abs(taken_in - used) > 0.001 * taken_in:
        raise SystemExit(f"the electricity balance does not close: {taken_in} GWh in, {used} GWh out")
    return {"gross": gross, "net": net, "taken_in": taken_in, "loss": row["DL"] / taken_in, "imports": (row["IMP"] - row["EXP"]) / taken_in}


def activities(library: Path, code: str, factors: dict, categories: dict) -> list[dict]:
    """electricity-mv, -hv and -lv of one location."""
    spec = factors["balances"][code]
    balance = read(library, code, spec)
    exergy, trace = spec["heat_exergy"]["value"], spec["trace_gases"]
    flows = supply(balance)
    net, year = flows["net"], spec["year"]
    burned = {siec: fuel_for_electricity(balance, siec, exergy) for siec in spec["fuels"]}  # GWh
    gj = {siec: gwh * 3600 / (net * 1e6) for siec, gwh in burned.items()}  # GJ per kWh of net generation
    stack = {"co2": 0.0, "ch4": 0.0, "ch4-bio": 0.0, "n2o": 0.0}
    chain = 0.0
    for siec, fuel in spec["fuels"].items():
        biogenic = fuel.get("biogenic", False)
        stack["co2"] += gj[siec] * fuel.get("co2", 0.0)
        chain += gj[siec] * fuel.get("chain_co2e", 0.0)
        if "gases" in fuel:
            per_gj = spec["gross_to_net"][fuel["phase"]] * MMBTU_GJ * 1000.0  # g per mmBtu gross -> kg per GJ net
            methane, nitrous = trace[fuel["gases"]]
            stack["ch4-bio" if biogenic else "ch4"] += gj[siec] * methane / per_gj
            stack["n2o"] += gj[siec] * nitrous / per_gj
    produced = {siec: sum(balance.get((f"GEP_{p}", siec), 0.0) for p in PLANTS) for siec in [*spec["fuels"], *spec["generation"]]}
    rest = flows["gross"] - sum(produced.values())
    transmission = factors["losses"]["transmission_share"]["fraction"]
    sources = [grid.src_entry(factors["sources"][k]) for k in ("eurostat-balance", "eu-mrr", "eu-red", "us-cfr-98")]
    fuels_text = ", ".join(f"{fuel['name']} {burned[siec]:.0f}" for siec, fuel in spec["fuels"].items())
    out = []
    for vid, label, loss in (
        ("mv", "medium voltage", flows["loss"]),
        ("hv", "high voltage", flows["loss"] * transmission[0] / transmission[1]),
        ("lv", "low voltage", flows["loss"]),
    ):
        gross = 1.0 / (1.0 - loss)
        per = f"over {net:.0f} GWh of net generation and (1 - loss {loss:.4f})"
        emissions = [
            {"flow": dict(flow), "amount": grid.sig(amount * gross), "source": f"{text}; {per}."}
            for flow, amount, text in (
                (grid.CO2, stack["co2"] + chain, f"Stack CO2, {stack['co2'] * gross:.5g} kg: fuel charged to electricity times the factors of Regulation (EU) 2018/2066 Annex VI Table 1, biogenic CO2 left out. Biogas chain, {chain * gross:.5g} kg CO2e carried as fossil CO2: 24.1 g per MJ, Directive (EU) 2018/2001 Annex VI"),
                (grid.CH4, stack["ch4"], "Combustion CH4 of the fossil fuels and wastes, 40 CFR 98 Table C-2"),
                (CH4_BIO, stack["ch4-bio"], "Combustion CH4 of solid biofuels and renewable waste, 40 CFR 98 Table C-2"),
                (grid.N2O, stack["n2o"], "Combustion N2O, 40 CFR 98 Table C-2"),
            )
        ]
        inputs = []
        for name, item in spec["supply"].items():
            gwh = sum(burned[s] for s, fuel in spec["fuels"].items() if fuel.get("supply") == name)
            inputs.append({"use": item["use"], "amount": grid.sig(gwh * 3.6e6 / item["mj"] / (net * 1e6) * gross), "source": f"{name}: {gwh:.0f} GWh net charged to electricity (Eurostat {year}), {item['source']}, {per}."})
        for siec, item in spec["generation"].items():
            note = f"; ASSUMED {item['note']}" if "note" in item else ""
            inputs.append({"use": item["use"], "amount": grid.sig(produced[siec] / net * gross), "source": f"{item['name']}: {produced[siec]:.0f} GWh generated (Eurostat {year}){note}, {per}."})
        status = "screening" if vid == "hv" else "sourced"
        activity = {
            "id": f"electricity-{vid}",
            "name": f"grid electricity, {label}, national generation mix (open)",
            "reference_product": f"electricity, {label}",
            "unit": "kilowatt hour",
            "location": code,
            "inputs": inputs,
            "emissions": emissions,
            "data_quality": {
                "status": status,
                "sources": sources,
                "reference_year": year,
                "geography": f"{spec['name']}, all main activity producers and autoproducers of the national energy balance; {code}",
                "notes": (
                    f"Fuel charged to electricity, GWh net, {year}: {fuels_text}. Combined heat and power by exergy, Carnot factor {exergy} of heat at 150 degC, "
                    f"an upper bound for district heat, which leaves electricity slightly too little of the fuel. Gross production {flows['gross']:.0f} GWh less the power plants' own use, pumping and battery charging = {net:.0f} GWh net. "
                    f"Grid loss {loss * 100:.2f} % at this voltage (distribution losses over the electricity the grid takes in, {flows['loss'] * 100:.2f} % for all voltages"
                    + ("; ASSUMED one third of it at transmission, so this level stays screening" if vid == "hv" else "; the statistic gives no split" + (", so medium voltage carries the low-voltage loss too, an upper bound" if vid == "mv" else ""))
                    + f"). Net imports {flows['imports'] * 100:.1f} % of the supply, taken as the national generation. "
                    f"Generation counted without burden: {rest:.0f} GWh (pumped storage and batteries, whose charging is taken off; geothermal, hydrogen, liquid biofuels and other fuels the balance gives no fuel input for). "
                    "ASSUMED: briquettes as lignite, other recovered gases as oxygen steel furnace gas, all biogas from maize silage with closed digestate storage, solid biofuels as wood chips, every oil product supplied as fuel oil, "
                    "the net to gross ratios for CH4 and N2O. Blast furnace and coke oven gas and waste arrive without supply burden, their combustion counts here. "
                    "The EMEP/EEA guidebook is published under CC BY (EEA legal notice, read 2027-01-02). The supply activities are screening. The plants and the grid, and SF6, are not counted."
                ),
            },
            "source": (
                f"Grid electricity at {label} per kWh delivered, {spec['name']} {year}: the fuel of the national energy balance burned in its power plants, "
                "with the supply chains of the fuels and wind, photovoltaic and hydro power as inputs, per kWh of net supply after the grid loss."
            ),
        }
        out.append(open_categories.apply(activity, categories, plan(activity, categories, spec, gj, {s: kwh / net for s, kwh in produced.items()}, gross)))
    return out


def plan(activity: dict, factors: dict, spec: dict, gj: dict[str, float], generated: dict[str, float], gross: float) -> open_categories.Plan:
    """Water, air pollutants and the energy of biogas; the other energy comes through the inputs.
    *gj* of fuel and *generated* kWh by fuel, per kWh of net supply."""
    result = open_categories.Plan()
    burnt: dict[str, float] = {}
    made: dict[str, float] = {}
    for siec, fuel in spec["fuels"].items():
        if "set" in fuel:
            burnt[fuel["set"]] = burnt.get(fuel["set"], 0.0) + gj[siec] * gross
            made[fuel["set"]] = made.get(fuel["set"], 0.0) + generated[siec] * gross
    texts = "; ".join(f"{name} {amount:.5g} GJ" for name, amount in burnt.items())
    open_categories.particulates(result, factors, list(burnt.items()), f"Combustion at the plant: EMEP/EEA 2023, 1.A.1.a Tier 1 (sets of category-factors.yaml), {texts}, fuel charged to electricity.")
    biogas = burnt["power-biogas"] * 1000.0
    open_categories.energy(result, factors, "biomass", biogas, "Biogas burnt, net; the crop's own energy and its farming not counted.", "own")
    gal = factors["water_m3_per_kwh_of_gal_per_mwh"]
    withdrawn = evaporated = 0.0
    rows = []
    for name, tid in spec["water"].items():
        kwh = made[name]
        take, lose = factors["technologies"][tid]["water"]
        withdrawn += kwh * take
        evaporated += kwh * lose
        if take > 0:
            rows.append(f"{tid} {take:g}/{lose:g} x {kwh:.4f} kWh")
    basis = f"{open_categories.WATER_BASIS}: {'; '.join(rows)}"
    result.add(factors, "resources", "water-cooling", withdrawn * gal, f"Water withdrawal. {basis}.", "eia-water")
    result.add(factors, "emissions", "water-to-air", evaporated * gal, f"Water consumption (evaporation). {basis}.", "eia-water")
    result.add(factors, "emissions", "water-to-river", (withdrawn - evaporated) * gal, f"Water returned, withdrawal less consumption. {basis}.", "eia-water")
    carried, inputs = open_categories.CARRIED, open_categories.INPUTS
    result.status = {
        "Energy resources": f"{carried}, biogas; the rest {inputs}; waste and recovered gases carry none",
        "Water": f"{carried}, plant operation with tower cooling (ASSUMED){open_categories.missing_water(factors['technologies'], spec['water'].values())}; the rest {inputs}; reservoir evaporation not modelled",
        "Particulate matter and precursors": f"{carried}, combustion at the plant, that of waste not estimated; the rest {inputs}",
    }
    open_categories.further(result, activity["emissions"], activity["inputs"], "")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the committed Eurostat extract of a location.")
    parser.add_argument("--library", type=Path, default=Path("."))
    parser.add_argument("--location", default="DE")
    parser.add_argument("--bal-c", type=Path, required=True, metavar="JSON", help="the API's answer for nrg_bal_c")
    parser.add_argument("--bal-peh", type=Path, required=True, metavar="JSON", help="the API's answer for nrg_bal_peh")
    args = parser.parse_args(argv)
    print(f"wrote {write_extract(args.library, args.location, {'nrg_bal_c': args.bal_c, 'nrg_bal_peh': args.bal_peh})}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
