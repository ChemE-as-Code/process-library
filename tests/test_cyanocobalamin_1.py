"""cyanocobalamin-1 (#1406): the folder's stated numbers against its own files.

Fast: scripts/b12_calc.py and b12_build.py are plain Python (numpy only) and repeat what core's
propagate solves (DESIGN.md), so the statements of DESIGN.md, process.yaml and the recipe can be
checked against them and against the flowsheet propagate wrote:

- the downstream yields multiply out to the overall yield, and the plant makes about 10 t/a;
- the cobalt fed is the cobalt of the product and of the effluent (the cobalt balance of D-013);
- the release acid is neutralised: the sodium hydroxide fed covers twice the sulfuric acid;
- the recipe's batch closes the flowsheet's product rate at 628 batches in 8400 h;
- the entry is public with CC-BY-4.0 and every chemical it names is in the registry.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "cyanocobalamin-1"


@pytest.fixture(scope="module")
def model():
    sys.path.insert(0, str(PROCESS / "scripts"))
    try:
        spec = importlib.util.spec_from_file_location("b12_build", PROCESS / "scripts" / "b12_build.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        sys.path.pop(0)


def _yaml(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _stream(sid: str) -> dict:
    return {s["id"]: s for s in _yaml("process/flowsheet.yaml")["streams"]}[sid]["state"]["design"]


def test_the_yields_multiply_to_the_overall_yield_and_the_capacity(model):
    c = model.c
    chain = c.Y_CLAR_CAKE * c.Y_CLAR_UF * c.Y_CN * c.Y_RESIN * c.Y_ALU * c.Y_CRYST * c.Y_DRY
    assert chain == pytest.approx(c.Y_DSP)
    assert 0.6 <= c.Y_DSP <= 0.75  # the dossier's 60-75 %
    assert c.BATCHES == pytest.approx(c.N_FERM * c.HOURS / c.T_CYCLE)
    assert c.PROD_KG_YEAR == pytest.approx(10000.0)
    assert c.TITRE == pytest.approx(c.b12_broth / c.VF)


def test_the_fermenter_balance_closes_on_oxygen_and_carbon(model):
    c = model.c
    # RQ of an aerobic growth on a sugar: close to 1
    assert 0.95 < c.CO2_KMOL / c.O2_KMOL < 1.1
    # the carbon of the sucrose used goes to cells, product and CO2 (plus the betaine's 5 per mol)
    assert c.SUC_USED == pytest.approx(c.SUC_GROW + c.SUC_PROD + c.s_maint)


def test_the_release_acid_is_neutralised(model):
    acid_kmol = model.ACID_KMOL
    assert acid_kmol > 0
    assert model.NAOH_KMOL >= 2 * model.perm["H2SO4"] / model.c.M["H2SO4"]
    # the extract is taken to pH 10.5 on top of the neutralisation
    assert model.NAOH_KMOL > 2 * acid_kmol


def test_the_cobalt_fed_is_in_the_product_and_the_effluent(model):
    c = model.c
    fed = c.CO_FEED_KMOL * c.AW["Co"]
    in_broth = (model.BROTH["COCL"] / c.M["COCL"] + model.BROTH["HOCBL"] / c.M["HOCBL"]) * c.AW["Co"]
    assert in_broth == pytest.approx(fed, rel=1e-6)
    assert c.CO_INC == pytest.approx(0.45)


def test_the_recipe_closes_the_flowsheet_product_rate():
    recipe = _yaml("process/recipe.yaml")
    batch = recipe["batch_size"]
    flow = _stream(batch["stream"])["flow"]["value"]
    hours = recipe["hours_per_year"]["value"]
    batches = 16 * hours / 214.0
    assert batch["value"] * batches / hours == pytest.approx(flow, rel=2e-3)


def test_the_manifest_is_public_and_its_chemicals_are_registered():
    manifest = _yaml("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    registry = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    for group in manifest["chemistry"].values():
        for item in group:
            assert item["chemical"].split("/")[0] in registry, item["chemical"]
    main = [i for i in manifest["chemistry"]["outputs"] if i["role"] == "main-product"]
    assert main and main[0]["inventory_key"] == "product:B12P"


def _results() -> list[dict]:
    import csv

    with (PROCESS / "lca" / "results.csv").open(encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh) if r["scenario"] == "baseline" and r["category"] == "climate-change"]


def _inventory() -> dict[str, float]:
    import csv

    with (PROCESS / "lca" / "inventory.csv").open(encoding="utf-8") as fh:
        return {r["key"]: float(r["quantity"]) for r in csv.DictReader(fh) if r.get("quantity")}


def test_the_stated_headline_is_the_lca_result():
    import re

    rows = _results()
    total = [float(r["impact"]) for r in rows if r["key"] == "total"][0]
    assert sum(float(r["impact"]) for r in rows if r["key"] != "total") == pytest.approx(total, rel=1e-4)
    stated = f"{total:.1f}"
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    assert f"**Result: {stated} kg CO2-eq per kg of product**" in design
    assert f"({stated} kg)" in (PROCESS / "README.md").read_text(encoding="utf-8")
    assert f"{stated} kg CO2-eq" in _yaml("process.yaml")["description"]
    # the sensitivity range quoted in DESIGN.md is the one lca/sensitivity.md reports
    low, high = re.search(r"sensitivity spans (\d+) \(.*? to (\d+) kg CO2-eq", design).groups()
    sens = (PROCESS / "lca" / "sensitivity.md").read_text(encoding="utf-8")
    values = [float(ln.split("|")[2]) for ln in sens.splitlines() if re.match(r"\| .+? \| \d+ \| [+-]", ln)]
    assert len(values) >= 20
    assert round(min(values)) == int(low) and round(max(values)) == int(high)


def test_the_fossil_carbon_leaves_as_fossil_co2():
    # D-011: the acetone, DMBI and cyanide carbon not in the product leaves as fossil CO2 (the
    # emission, and the surplus biogas fired for the GMP heat or flared, charged in their
    # factors) and CH4
    rows = {r["key"]: r for r in _results()}
    factors = {f["id"]: f for f in _yaml("lca/factors.yaml")["factors"]}
    lca = _yaml("lca/lca.yaml")
    content = lca["carbon_accounting"]["content"]
    inv = _inventory()
    fossil_in = sum(inv[k] * content[k]["total"] * (1 - content[k]["biogenic_fraction"]) for k in ("feed:ACEF", "feed:DMBF", "feed:NACNF"))
    product = content["product:B12P"]
    fossil_out = product["total"] * (1 - product["biogenic_fraction"])
    co2 = float(rows["emission:CO2"]["quantity"])
    ch4 = float(rows["emission:CH4"]["quantity"])
    surplus = float(rows["consumable:gmp-sip-heat-surplus"]["quantity"])
    flared = float(rows["consumable:surplus-biogas-flared"]["quantity"])
    import re

    per_kwh = float(re.search(r"fossil CO2 of the acetone, DMBI and cyanide carbon.*?: ([\d.]+) kg CO2 per kWh", factors["heat-surplus-biogas"]["basis"]).group(1))
    per_kwh_flared = float(re.search(r": ([\d.]+) kg CO2 per kWh of methane", factors["flare-surplus-biogas"]["basis"]).group(1))
    carbon_out = (co2 + surplus * per_kwh + flared * per_kwh_flared) * 12.011 / 44.01 + ch4 * 12.011 / 16.043
    assert carbon_out == pytest.approx(fossil_in - fossil_out, rel=0.01)
    assert fossil_in == pytest.approx(50.83, rel=0.01)


def test_the_cobalt_splits_between_the_product_and_the_effluent():
    # D-013: 30.2 % of the cobalt fed leaves in the product, 69.8 % in the effluent
    inv = _inventory()
    mats = {m["id"]: m["molar_mass"] for m in _yaml("process/materials.yaml")["components"]}
    co = 58.933
    fed = inv["feed:COF"] * co / mats["COCL"]
    comp = _stream("S58")["composition"]["values"]  # the product, mole fractions
    mass = sum(x * mats[k] for k, x in comp.items())
    in_product = sum(comp.get(k, 0.0) * co for k in ("B12", "B12S", "HOCBL")) / mass * inv["product:B12P"]
    share = in_product / fed
    assert share == pytest.approx(0.302, abs=0.0015)
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    assert f"{100 * share:.1f} % leaves in the product, {100 * (1 - share):.1f} %" in design


def test_the_stated_electricity_is_the_inventorys():
    inv = _inventory()
    mwh = inv["feed:POWER"] / 1000
    readme = (PROCESS / "README.md").read_text(encoding="utf-8")
    assert f"| Electricity / heat | {mwh:.2f} MWh" in readme
    assert f"{mwh:.2f} MWh of electricity" in _yaml("process.yaml")["description"]


def test_the_boiler_duty_is_the_ideal_gas_combustion():
    # D-010: the boiler's duty is core's, on ideal-gas data of the gases (no water-like liquid
    # heat capacity on them, which once put it at 72.5 % of the LHV): about 92 % with the flue gas
    # at 420 K
    mats = {m["id"]: m for m in _yaml("process/materials.yaml")["components"]}
    for gas in ("O2", "N2", "CO2", "CH4"):
        assert "liquid_heat_capacity" not in mats[gas] and mats[gas]["ideal_gas"]["cp_R"], gas
    assert mats["H2O"]["ideal_gas"]["dHf_298"] == pytest.approx(-241822.0)
    for sid in ("S68", "S70", "S71"):  # biogas, combustion air, flue gas
        assert _stream(sid)["phase"]["value"] == "vapor", sid
    biogas = _stream("S68")
    comp = biogas["composition"]["values"]  # mole fractions
    mass = sum(x * mats[k]["molar_mass"] for k, x in comp.items())
    ch4_kmol = biogas["flow"]["value"] / mass * comp["CH4"]
    h = {k: mats[k]["ideal_gas"]["dHf_298"] for k in ("CH4", "CO2", "H2O")}
    lhv = -(h["CO2"] + 2 * h["H2O"] - h["CH4"])  # kJ/kmol, the materials' own data
    assert lhv == pytest.approx(802.6e3, rel=1e-3)
    lhv_kw = 0.99 * ch4_kmol * lhv / 3600  # burn-out 0.99 (reaction BOIL)
    duty = _stream("S72")["duty"]["value"]
    assert 0.88 < duty / lhv_kw < 0.96


def test_the_effluent_treatment_counts_its_n2o():
    # D-010: IPCC 2019's 0.016 kg N2O-N per kg N treated and 0.005 per kg N discharged, x 273;
    # the CH4 of the COD is the rest of the factor, about a tenth. Bounds from the effluent's own
    # nitrogen and phosphorus (stream S67), not the script's removal shares.
    mats = {m["id"]: m["molar_mass"] for m in _yaml("process/materials.yaml")["components"]}
    sys.path.insert(0, str(PROCESS / "scripts"))
    try:
        import b12_calc as c
    finally:
        sys.path.pop(0)
    eff = _stream("S67")
    comp = eff["composition"]["values"]
    if eff["composition"]["basis"] == "mole_fraction":
        total = sum(x * mats[k] for k, x in comp.items())
        comp = {k: x * mats[k] / total for k, x in comp.items()}
    def element(el, mass):
        return sum(eff["flow"]["value"] * w / mats[k] * c.atoms(c.F.get("B12" if k == "B12S" else k) or "").get(el, 0) * mass
                   for k, w in comp.items() if c.F.get("B12" if k == "B12S" else k)) / _stream("S58")["flow"]["value"]

    n_per_kg, p_per_kg = element("N", 14.007), element("P", 30.974)
    assert n_per_kg == pytest.approx(70.9, rel=0.01)
    import re

    basis = {f["id"]: f for f in _yaml("lca/factors.yaml")["factors"]}["effluent-treatment"]["basis"]
    n2o = float(re.match(r"N2O ([\d.]+) kg per kg of product", basis).group(1))
    # at least the treated nitrogen's 0.016, at most that plus 0.005 on all of it
    assert 0.016 * n_per_kg * 44.013 / 28.014 < n2o < 0.021 * n_per_kg * 44.013 / 28.014
    rows = {r["key"]: float(r["impact"]) for r in _results()}
    assert rows["product:EFF"] - n2o * 273.0 == pytest.approx(0.1 * rows["product:EFF"], rel=0.2)
    assert f"{n2o:.2f} kg N2O per kg of product" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    inv = _inventory()
    # ferric chloride: at most 2 mol Fe per mol of all the effluent's phosphorus
    assert 0 < inv["consumable:effluent-ferric-chloride"] < 2.0 * p_per_kg / 30.974 * 162.2
    # aeration: at least the pumps; at most the pumps plus all the COD (under 500 kg per kg,
    # checks/balances.md) and the nitrification of all the nitrogen at 1 kg O2/kWh
    m3 = eff["flow"]["value"] / 1000.0 / _stream("S58")["flow"]["value"]
    aeration = inv["consumable:effluent-aeration"]
    assert 0.057 * m3 < aeration < 0.057 * m3 + (500.0 + 4.57 * n_per_kg) / 1.0


def test_the_coverage_entry_points_at_the_folder():
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    entry = [e for e in coverage["entries"] if e["id"] == "vitamin-b12"]
    assert entry and entry[0]["covered_by"][0]["process"] == "cyanocobalamin-1"
