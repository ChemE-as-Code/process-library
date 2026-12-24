"""cellulosic-ethanol-1 (#1477): the folder's stated numbers against its own flowsheet.

Fast, without core: the flowsheet's streams (propagated by core from the stover, the acid, the
ammonia, the glucose syrup and the air) are read as YAML, and the statements the folder makes in
DESIGN.md, README.md, process.yaml and the LCA are checked against them:

- the stover feed is the source's 2205 dry US ton a day with its composition (NREL/TP-5100-47764
  Table 4), lumped as process/materials.yaml says;
- the whole plant closes in mass within 0.1 % and in every element, carbon included, within 1 %;
- glucan, xylan and lignin are traceable from the feed to the outlets: what is not converted
  leaves with the lignin cake (and a little with the brine) and is burnt, and none of the three
  leaves the battery limit unburnt;
- the product is at least 99.5 wt% ethanol and the yield is 79.8 gal per dry US ton, within 10 %
  of the source's 79.0 (the issue's requirement) and in fact within 1.1 %;
- the streams the source states are reproduced: 40 wt% side draw, 92.4 wt% rectifier overhead,
  35 wt% cake moisture, about 50 wt% brine solids;
- the steam cycle stands up on the modelled fuel: scripts/boiler_balance.py is imported and run
  here, and the tests fail if the steam no longer covers the pretreatment injection, the
  reboilers and the deaerator, or if the turbogenerator no longer covers the plant's own power,
  or if the flowsheet's Q9, Q20 and Q21 drift from what it gives. Halving the fuel must make
  those checks bite;
- the script is a cited balance script (ADR 0027), not a check script, and the difference from
  the source's larger export is recorded in DESIGN.md and the benchmark;
- the LCA allocates by energy between the ethanol and the exported electricity, declares no
  fossil CO2, and leaves the stover a gap;
- the process is public with CC-BY-4.0, concept and unreviewed, requires cheme-as-code 1.17, is
  registered in coverage.yaml and docs/coverage.md, and its registry slugs exist.
"""

from __future__ import annotations

import csv
import importlib.util
import re
from functools import lru_cache
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "cellulosic-ethanol-1"

pytest.importorskip("chemicals")  # the balance script's IAPWS-95 water and TRC heat capacities


def _module(path: Path):
    """The process folder's balance script, imported by path (it is not a package)."""
    spec = importlib.util.spec_from_file_location("cellulosic_boiler_balance", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOILER = _module(PROCESS / "scripts" / "boiler_balance.py")


@lru_cache(maxsize=1)
def _cycle() -> dict:
    """The steam cycle the folder's own balance script solves from the flowsheet."""
    return BOILER.solve(PROCESS)

GAL_L = 3.785411784  # US gallon in litres (definition)
SHORT_TON_KG = 907.18474  # short ton in kg (definition)
RHO_ETOH_68F = 0.78924  # kg/L at 20 C (68 F): OIML R 22 (1973), p. 5 (DESIGN.md SRC-6)
HOURS = 8410  # SRC-1 Table 34
ATOMIC = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "S": 32.06, "Ca": 40.078}

FEEDS = ("S1", "S3", "S11", "S31", "S33", "S40", "S50", "S54")
PRODUCTS = ("S19", "S28", "S35", "S42", "S44", "S46", "S52", "S53")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


MATERIALS = _load("process/materials.yaml")
MW = {c["id"]: c["molar_mass"] for c in MATERIALS["components"]}
FORMULA = {c["id"]: c["formula"] for c in MATERIALS["components"]}


def _elements(formula: str) -> dict[str, float]:
    out: dict[str, float] = {}
    for symbol, count in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        if symbol:
            out[symbol] = out.get(symbol, 0.0) + (float(count) if count else 1.0)
    return out


def _flow(streams: dict, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def _mass(streams: dict, sid: str) -> dict[str, float]:
    """Component mass flows (kg/h) of a stream."""
    st = streams[sid]
    comp = st["composition"]
    values = comp["values"]
    if comp["basis"] == "mole_fraction":
        total = sum(x * MW[k] for k, x in values.items())
        values = {k: x * MW[k] / total for k, x in values.items()}
    else:
        assert comp["basis"] == "mass_fraction", sid
    return {k: v * st["flow"]["value"] for k, v in values.items() if v}


def _frac(streams: dict, sid: str, component: str) -> float:
    return _mass(streams, sid).get(component, 0.0) / _flow(streams, sid)


def _totals(streams: dict, ids) -> tuple[float, dict[str, float]]:
    mass = 0.0
    elements: dict[str, float] = {}
    for sid in ids:
        for component, kg in _mass(streams, sid).items():
            mass += kg
            for symbol, n in _elements(FORMULA[component]).items():
                elements[symbol] = elements.get(symbol, 0.0) + kg * n * ATOMIC[symbol] / MW[component]
    return mass, elements


def test_the_stover_feed_is_the_sources_2205_dry_tons_a_day(streams):
    values = streams["S1"]["composition"]["values"]
    dry = _flow(streams, "S1") * (1 - values["H2O"])
    assert dry * 24 / SHORT_TON_KG == pytest.approx(2205, rel=2e-4)
    assert values["H2O"] == pytest.approx(0.20, abs=1e-9)
    # SRC-1 Table 4, dry wt%, with the lumping of DESIGN.md D-004
    dry_basis = {k: v / (1 - values["H2O"]) for k, v in values.items() if k != "H2O"}
    assert dry_basis["CELL"] == pytest.approx(0.3505, abs=5e-5)          # glucan
    assert dry_basis["XYLN"] == pytest.approx(0.1953 + 0.0238, abs=5e-5)  # xylan with arabinan
    assert dry_basis["LIG"] == pytest.approx(0.1576, abs=5e-5)
    assert dry_basis["ASH"] == pytest.approx(0.0493, abs=5e-5)
    assert dry_basis["ACET"] == pytest.approx(0.0181, abs=5e-5)
    assert dry_basis["PROT"] == pytest.approx(0.0310, abs=5e-5)
    # extractives with galactan, mannan and sucrose (the source's table sums to 100.01 %, so the
    # composition is normalised: every fraction is 0.01 % lower than its own table value)
    assert dry_basis["EXTR"] == pytest.approx(0.1465 + 0.0143 + 0.0060 + 0.0077, abs=2e-4)
    assert sum(dry_basis.values()) == pytest.approx(1.0, abs=1e-6)


def test_the_whole_plant_closes_in_mass_and_in_every_element(streams):
    mass_in, elements_in = _totals(streams, FEEDS)
    mass_out, elements_out = _totals(streams, PRODUCTS)
    assert mass_out / mass_in - 1 == pytest.approx(0.0, abs=1e-3)  # the issue: within 0.1 %
    for symbol, amount in elements_in.items():
        assert elements_out[symbol] / amount - 1 == pytest.approx(0.0, abs=1e-2), symbol
    # carbon, the issue's own check, closes far inside 1 %
    assert elements_out["C"] / elements_in["C"] - 1 == pytest.approx(0.0, abs=1e-4)


def test_glucan_xylan_and_lignin_are_tracked_from_the_feed_to_the_outlets(streams):
    feed = _mass(streams, "S1")
    cake, brine = _mass(streams, "S29"), _mass(streams, "S44")
    for component in ("CELL", "XYLN", "LIG"):
        # the unconverted solids leave with the cake, which is burnt; of the battery-limit
        # outlets only the brine carries any of them, and less than 1 % of the feed's
        elsewhere = [sid for sid in PRODUCTS
                     if sid != "S44" and _mass(streams, sid).get(component, 0.0) > 1.0]
        assert not elsewhere, (component, elsewhere)
        assert 0 < brine.get(component, 0.0) < 0.02 * feed[component], component
        left = cake.get(component, 0.0) + brine.get(component, 0.0)
        assert 0 < left < feed[component], component
    # what is left of each, as a share of the feed (the conversions of DESIGN.md D-005)
    assert (cake["CELL"] + brine.get("CELL", 0.0)) / feed["CELL"] == pytest.approx(0.078, abs=0.01)
    assert (cake["XYLN"] + brine.get("XYLN", 0.0)) / feed["XYLN"] == pytest.approx(0.05, abs=0.01)
    assert (cake["LIG"] + brine.get("LIG", 0.0)) / feed["LIG"] == pytest.approx(0.95, abs=0.01)
    # the lignin is the largest single fuel the combustor gets
    fuel = {k: v for k, v in _mass(streams, "S49").items() if k not in ("H2O", "CO2B", "ASH")}
    assert max(fuel, key=fuel.get) == "LIG"


def test_the_product_and_the_yield_against_the_source(streams):
    assert _frac(streams, "S28", "ETOH") >= 0.995  # anhydrous, at least 99.5 wt%
    etoh = _mass(streams, "S28")["ETOH"]
    dry_tons_h = _flow(streams, "S1") * 0.8 / SHORT_TON_KG
    gal_per_ton = etoh / RHO_ETOH_68F / GAL_L / dry_tons_h
    assert gal_per_ton == pytest.approx(79.8, abs=0.1)
    assert abs(gal_per_ton / 79.0 - 1) < 0.10  # the issue allows 10 % without explanation
    assert gal_per_ton / 79.0 - 1 == pytest.approx(0.010, abs=0.002)
    assert etoh / (_flow(streams, "S1") * 0.8 / 1000) == pytest.approx(262.7, abs=0.5)  # kg/dry t
    assert round(_flow(streams, "S28") * HOURS / 1e6, 0) == 185  # kt/a
    assert "262.7 kg" in _text("DESIGN.md") and "79.8 gal" in _text("DESIGN.md")
    assert "79.8 gal" in _text("README.md")


def test_the_stated_stream_values_are_reproduced(streams):
    assert _frac(streams, "S23", "ETOH") == pytest.approx(0.40, abs=0.005)   # side draw 40 wt%
    assert _frac(streams, "S26", "ETOH") == pytest.approx(0.925, abs=0.01)   # rectifier 92.5 wt%
    assert _frac(streams, "S6", "ETOH") < 0.001          # rectifier bottoms, below 0.1 wt%
    assert _frac(streams, "S29", "H2O") == pytest.approx(0.35, abs=0.005)    # cake 35 wt% moisture
    assert 1 - _frac(streams, "S44", "H2O") == pytest.approx(0.50, abs=0.02)  # brine about 50 wt%
    # the sieve regenerate is the 70-72 wt% ethanol the source returns to the rectifier
    assert _frac(streams, "S25", "ETOH") == pytest.approx(0.71, abs=0.03)
    # the vent scrubber keeps 99 % of the vented ethanol
    vented = _mass(streams, "S17")["ETOH"]
    assert _mass(streams, "S19")["ETOH"] / vented == pytest.approx(0.01, abs=0.001)


def test_the_power_balance_is_explicit(streams):
    areas = sum(streams[q]["duty"]["value"] for q in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8"))
    assert areas == pytest.approx(28527, abs=1)   # SRC-1 Appendix C, by area
    # what the plant exports is what the steam cycle has left over, never the source's figure
    assert streams["Q9"]["duty"]["value"] == pytest.approx(_cycle()["net_kW"], abs=1 + 0.005 * 4423)
    # the reboiler duties the turbine's extraction must cover
    steam = sum(streams[q]["duty"]["value"] for q in ("Q10", "Q11", "Q12"))
    assert steam == pytest.approx(38398 + 6575 + 2983, abs=1)
    # no electricity and no steam is bought: both come from the plant's own boiler
    inventory = {row["key"] for row in csv.DictReader((PROCESS / "lca" / "inventory.csv").open())}
    assert not {k for k in inventory if k.startswith("feed:") and "POWER" in k.upper()}
    assert "product:ELEC" in inventory


def test_the_fuel_covers_the_process_steam_and_the_plants_own_power():
    """The boiler balance closed on the modelled fuel, not on the source's figures: the steam
    must cover every extraction and the turbogenerator the plant's own demand."""
    r = _cycle()
    demand = r["m_hp_kg_h"] + r["m_reboilers_kg_h"] + r["m_deaerator_kg_h"]
    assert r["steam_kg_h"] > demand                  # else there is no condensing flow at all
    assert r["m_condensing_kg_h"] > 0
    # the high-pressure extraction is sized by the injection itself, so it always supplies it
    injected = {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]
                if "state" in s}["S5"]["flow"]["value"]
    assert r["m_hp_kg_h"] == pytest.approx(injected, rel=1e-9)
    assert r["extract_hp_fraction"] < 1.0
    assert r["generated_kW"] > r["used_kW"]          # no electricity import is modelled
    assert r["net_kW"] > 0
    assert BOILER.failures(r) == []                  # the script agrees, duties included


def test_the_balance_script_fails_on_insufficient_steam_or_electricity(tmp_path):
    """Half the fuel and the checks must bite: this is what keeps an unsupported export out."""
    process = tmp_path / "process"
    process.mkdir()
    for name in ("materials.yaml", "flowsheet.yaml"):
        (process / name).write_text((PROCESS / "process" / name).read_text(encoding="utf-8"),
                                    encoding="utf-8")
    sheet = yaml.safe_load((process / "flowsheet.yaml").read_text(encoding="utf-8"))
    for stream in sheet["streams"]:
        if stream["id"] in ("S49", "S52"):           # a smaller fuel and its smaller flue gas
            stream["state"]["design"]["flow"]["value"] *= 0.5
    (process / "flowsheet.yaml").write_text(yaml.safe_dump(sheet), encoding="utf-8")
    starved = BOILER.solve(tmp_path)
    assert starved["generated_kW"] < starved["used_kW"]
    problems = BOILER.failures(starved)
    assert any("less than the" in p and "the plant uses" in p for p in problems)


def test_the_boiler_balance_is_a_cited_balance_script():
    """ADR 0027: the flowsheet's Q9, Q20 and Q21 come from the script, and the script writes
    them through the balance-output contract. ADR 0069: it is then not a check script."""
    text = (PROCESS / "scripts" / "boiler_balance.py").read_text(encoding="utf-8")
    assert not text.splitlines()[0].startswith("# check-script:")
    assert 'os.environ.get("BALANCE_OUTPUT")' in text
    streams = {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}
    for qid in ("Q9", "Q20", "Q21"):
        source = streams[qid]["state"]["design"]["duty"]["source"]
        assert source.startswith("scripts/boiler_balance.py:")
    # the difference from the source is recorded where the entry states its numbers
    assert "L-7" in _text("DESIGN.md") and "I-1" in _text("DESIGN.md")
    assert "12 797" in _text("process.yaml")         # named as the source's, not as ours
    benchmarks = yaml.safe_load((KIT / "benchmarks" / "bioethanol.yaml").read_text(encoding="utf-8"))
    binding = next(b for b in benchmarks["datasets"] if b["process"] == "cellulosic-ethanol-1")
    assert "boiler_balance" in binding["kpis"]["cellulosic-exported-electricity"]["out_of_range_reason"]


def test_the_benchmark_kpis_match_the_inventory(streams):
    benchmarks = yaml.safe_load((KIT / "benchmarks" / "bioethanol.yaml").read_text(encoding="utf-8"))
    rows = {row["key"]: float(row["quantity"]) for row in
            csv.DictReader((PROCESS / "lca" / "inventory.csv").open())}
    stover = rows["feed:STOVER"] / 1.0  # per kg of product, after allocation
    low, high = benchmarks["kpis"]["cellulosic-specific-stover"]["references"][0]["range"]
    unallocated = _flow(streams, "S1") / _flow(streams, "S28")
    assert low < unallocated < high                      # 3.653 (theoretical) to 4.805 (design)
    assert unallocated == pytest.approx(4.73, abs=0.01)
    assert stover < unallocated                          # energy allocation takes the rest
    # the reference range stays the source's own figure; the dataset's value is this model's,
    # and it is below it, which is why the binding carries an out_of_range_reason
    reference = benchmarks["kpis"]["cellulosic-exported-electricity"]["references"][0]["range"][0]
    assert reference == pytest.approx(12797 / 21781, abs=5e-4)
    exported = rows["product:ELEC"]                      # kWh per kg of product, unallocated
    assert exported == pytest.approx(_cycle()["net_kW"] / _flow(streams, "S28"), rel=0.01)
    assert exported < reference
    binding = next(b for b in benchmarks["datasets"] if b["process"] == "cellulosic-ethanol-1")
    assert binding["kpis"]["cellulosic-exported-electricity"].get("out_of_range_reason")


def test_the_lca_allocates_by_energy_and_declares_no_fossil_carbon():
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "energy"
    assert set(lca["allocation"]["coproducts"]) == {"ETOH", "ELEC"}
    assert lca["allocation"]["properties"]["ELEC"]["energy"] == 3600.0
    assert lca["allocation"]["properties"]["ETOH"]["energy"] == pytest.approx(26690, abs=200)
    origins = {f["key"]: f.get("elementary", {}).get("origin")
               for f in lca["flows"] if "elementary" in f}
    assert origins["emission:CO2B"] == "biogenic"
    assert all(o != "fossil" for key, o in origins.items() if "CO2" in key)
    # no fossil CO2 component exists at all: the plant burns no fossil fuel
    assert not any(c["id"] == "CO2" for c in MATERIALS["components"])
    # the stover is a recorded gap, never a free or invented background
    stover = next(f for f in lca["flows"] if f["key"] == "feed:STOVER")
    assert "missing" in stover and not stover.get("free")
    gaps = {row["key"] for row in csv.DictReader((PROCESS / "lca" / "gaps.csv").open())}
    assert "feed:STOVER" in gaps
    # the exported electricity is a co-product, never a credit in the cut-off build
    assert lca["system_model"] == "cutoff"
    # and it is allocated on the surplus the entry's own steam cycle leaves, not on the source's
    deviation = " ".join(lca["allocation"]["deviation"].split())
    assert "boiler_balance" in deviation and str(round(_cycle()["net_kW"])) in deviation


def test_the_water_balance_in_the_design_is_the_flowsheets(streams):
    returned, surplus, used = (_flow(streams, s) for s in ("S45", "S46", "S47"))
    assert returned - surplus == pytest.approx(used, abs=1)
    design = _text("DESIGN.md")
    for sid, value in (("S45", returned), ("S47", used)):
        assert f"{sid}, {value:,.0f}".replace(",", " ").replace("  ", ", ") in design, sid
    assert f"surplus of {surplus:.0f} kg/h (S46)" in design
    assert f"surplus ({surplus:.0f} kg/h)" in _text("process/design-basis.yaml")
    rows = {r["key"]: r for r in csv.DictReader((PROCESS / "lca" / "inventory.csv").open())}
    assert float(rows["product:CTMU"]["plant"]) == pytest.approx(surplus, rel=1e-5)


def test_the_omitted_nutrients_are_lca_gaps_with_the_sources_amounts():
    gaps = {row["key"]: row for row in csv.DictReader((PROCESS / "lca" / "gaps.csv").open())}
    supplies = {c["id"]: c for c in _load("lca/lca.yaml")["consumables"]}
    # an id that is a registry slug, or a chemistry entry, would link them in the Atlas LCI build
    chemicals = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    assert not set(supplies) & {c["slug"] for c in chemicals["chemicals"]}
    assert "consumable:nutrient" not in _text("process.yaml")
    # SRC-1 Table 30, kg/h
    for name, rate in (("nutrient-csl", 1158 + 164), ("nutrient-dap", 142)):
        assert supplies[name]["per_year"] == rate * HOURS
        assert supplies[name]["missing"]
        gap = gaps[f"consumable:{name}"]
        assert gap["reason"] == "missing" and float(gap["quantity"]) > 0


def test_the_entry_is_registered_and_honest():
    process = _load("process.yaml")
    assert process["id"] == "cellulosic-ethanol-1"
    assert process["maturity"] == "concept"
    assert process["validation"]["status"] == "unreviewed"
    assert process["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert process["families"] == ["bioethanol"]
    plant = _load("plant.yaml")
    assert plant["requires"] == "cheme-as-code>=1.17"
    assert {s["id"] for s in plant["sheets"]} == {"BFD", "PFD"}
    # coverage: the lignocellulosic variant of the bioethanol item
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    item = next(e for e in coverage["entries"] if e["id"] == "bioethanol")
    assert "lignocellulosic" in {v["id"] for v in item["variants"]}
    covered = {c["process"] for c in item["covered_by"]}
    assert {"bioethanol-1", "cellulosic-ethanol-1"} <= covered
    assert "cellulosic-ethanol-1" in (KIT / "docs" / "coverage.md").read_text(encoding="utf-8")
    # every registry slug the manifest names exists
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    slugs = {c["slug"] for c in registry["chemicals"]}
    named = {e["chemical"] for group in process["chemistry"].values() for e in group}
    assert named <= slugs, sorted(named - slugs)
    assert "corn-stover" in slugs
