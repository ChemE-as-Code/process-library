"""The library utilities (processes/utility-*, process-library#45): their datasets load, close
their mass, element and energy balances, build into the LCI export without findings, link one
another inside the Atlas, and refuse a link outside their operating range."""

from __future__ import annotations

import json
import math
import shutil
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402

UTILITIES = sorted(p.parent.name for p in (KIT / "processes").glob("utility-*/process.yaml"))
# a utility's dataset: its engineering project's lca/dataset.yaml (Tier 2, written by cheme assess
# lca) or, for a manifest-only utility, its one hand-written lca/datasets/*.yaml (Tier 1)
DATASETS = {
    pid: [KIT / "processes" / pid / "lca" / "dataset.yaml"]
    if (KIT / "processes" / pid / "lca" / "dataset.yaml").is_file()
    else sorted((KIT / "processes" / pid / "lca" / "datasets").glob("*.yaml"))
    for pid in UTILITIES
}
# All ten are Tier 2 concept entries now; the gas turbine CHP's own tests are in
# tests/test_utility_chp_gas.py, the chiller's and instrument air's own tests are in
# tests/test_utility_chiller_air.py, the ammonia refrigeration levels' (ADR 0049) in
# tests/test_utility_cold_levels.py
DB = "cheme-as-code-atlas-0.1.0"
WATER_RESOURCE = "831f249e-53f2-49cf-a93c-7cee105f048e"
# kg exchanges deliberately outside the element balance (generation.balance.outside): the reference
# flow of the service (gas flared, water treated, air delivered), which the balance does not
# follow through the unit, and COD, which is an oxygen demand rather than a substance.
OUTSIDE_BY_DESIGN = {
    "utility-flare": {"product:flare-gas"},
    "utility-instrument-air": {"product:instrument-air"},
    # utility-wwtp (Tier 2): COD is now counted through the effluent's organics (CH2O, C5H7NO2);
    # the N2O formed from the effluent's nitrogen in the receiving water is outside, because IPCC
    # counts that nitrogen as discharged too (its DESIGN.md D-005)
    "utility-wwtp": {"product:wastewater", "emission:COD", "emission:N2O-effluent"},
}
# Tier 2 utilities: the dataset is written from the solved flowsheet by scripts/write_dataset.py
TIER2_WRITTEN = ("utility-flare", "utility-wwtp")


def _load(pid: str) -> dict:
    (path,) = DATASETS[pid]
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _amounts(data: dict) -> dict[str, float]:
    return {e["key"]: e["amount"] for e in data["exchanges"]}


def _params(data: dict) -> dict[str, float]:
    return {p["name"]: p["value"] for p in data["parameters"]}


def test_the_utility_family_is_there() -> None:
    assert UTILITIES == [
        "utility-brine-minus-15", "utility-brine-minus-30", "utility-chiller", "utility-chp-gas", "utility-cooling-tower", "utility-flare", "utility-ice-water",
        "utility-instrument-air", "utility-steam-ng-boiler", "utility-wwtp",
    ]
    assert all(len(files) == 1 for files in DATASETS.values()), DATASETS


@pytest.mark.parametrize("pid", UTILITIES)
def test_every_parameter_has_a_source_and_every_assumption_a_todo(pid: str) -> None:
    for parameter in _load(pid).get("parameters", []):  # a generated (Tier 2) dataset has none
        assert parameter["source"], parameter
        if parameter["source"].startswith("ASSUMED"):
            assert "TODO" in parameter["source"], parameter


@pytest.mark.parametrize("pid", UTILITIES)
def test_the_dataset_loads_in_core_and_its_tier_checks_pass(pid: str) -> None:
    schemas = pytest.importorskip("chemeascode.domains.assessment.lca.schemas")
    estimate = pytest.importorskip("chemeascode.domains.assessment.lca.estimate")
    balance = pytest.importorskip("chemeascode.domains.assessment.lca.balance")
    data = _load(pid)
    dataset = schemas.LciDataset.model_validate(data)  # re-evaluates every formula against its amount
    if data.get("parameters"):  # Tier 1: hand-written from parameters; Tier 2 is written by cheme assess lca
        assert all(e.formula for e in dataset.exchanges), "every amount is a formula of the parameters"
    maturity = yaml.safe_load((KIT / "processes" / pid / "process.yaml").read_text())["maturity"]
    findings = [f for f in estimate.tier_findings(dataset, pid, maturity) if f.level != "info"]
    # core warns (cheme.lci-mass-outside-balance) for kg exchanges outside the element balance.
    # Only the reference flow of a treatment or supply service and COD (an oxygen demand, not a
    # substance) are outside by design; any other exchange outside the balance still fails.
    outside = [f for f in findings if f.rule == "cheme.lci-mass-outside-balance"]
    for finding in outside:
        named = set(finding.message.rsplit(": ", 1)[1].split(", "))
        assert named <= OUTSIDE_BY_DESIGN.get(pid, set()), finding
    assert [f for f in findings if f not in outside] == []
    if dataset.generation is not None:
        found = balance.element_balance(dataset)
        assert found.closed, found.unbalanced()
        assert found.record().model_dump() == data["generation"]["balance"]


# --- balances, checked independently of core ----------------------------------------------


def test_steam_boiler_energy_water_and_carbon_balances() -> None:
    # Tier 2 (DESIGN.md of utility-steam-ng-boiler): the dataset per hour of the 20 t/h design
    data = _load("utility-steam-ng-boiler")
    a = _amounts(data)
    steam, fuel = a["product:steam"], a["feed:NG"]
    assert a["feed:DMW"] == pytest.approx(steam + a["product:BD"] + a["product:VENT"], rel=1e-5)
    # efficiency 0.87 on the LHV (EU 2015/2402 Annex II), useful heat above make-up at 15 degC
    # (IAPWS-95: h_g 11 bar(a) 2780.648, h 15 degC 63.077 kJ/kg); LHV of methane from the
    # formation enthalpies of process/materials.yaml, 802584 kJ/kmol / 16.043
    assert fuel * 802584.0 / 16.043 * 0.87 == pytest.approx(steam * (2780.648 - 63.077), rel=1e-4)
    assert 2.6 < (2780.648 - 63.077) / 1000 < 2.8  # MJ/kg: saturated steam at 11 bar(a) from 15 degC water
    kmol = fuel / 16.043  # complete combustion in the balance; CO, CH4 and PM counted on top (add: true)
    assert a["emission:CO2"] / 44.009 == pytest.approx(kmol, rel=1e-4)
    assert a["emission:H2O"] == pytest.approx(2 * kmol * 18.015 + a["product:VENT"], rel=1e-4)
    # AP-42 Section 1.4 factors by fuel energy: lb per 10^6 scf at 1020 Btu/scf HHV (55.49 MJ/kg)
    per_ef = 55490.0 * 0.45359237 / (1020 * 1e6 * 1.05505585)
    for key, factor in (("NOx", 100), ("CO", 84), ("N2O", 2.2), ("PM2.5", 7.6)):
        assert a[f"emission:{key}"] / fuel == pytest.approx(per_ef * factor, rel=1e-4), key
    assert a["emission:CH4"] / fuel == pytest.approx(per_ef * 2.3, rel=1e-3)
    assert 1.5 < a["feed:POWER"] / steam * 1000 < 2.0  # kWh/t: feed pump and forced-draught fan
    product = next(e for e in data["exchanges"] if e["key"] == "product:steam")
    assert product["unit"] == "kg" and product["state"]["pressure"] == 11.0


def test_cooling_tower_water_balance_and_latent_heat() -> None:
    data = _load("utility-cooling-tower")
    a = _amounts(data)
    makeup = a["resource:H2O"]
    assert a["feed:MU"] == pytest.approx(makeup)
    assert makeup == pytest.approx(a["emission:H2O"] + a["product:BD"], rel=1e-5)
    assert a["emission:H2O"] == pytest.approx(a["product:EVAP"] + a["product:DRIFT"], rel=1e-5)
    assert makeup / (a["product:BD"] + a["product:DRIFT"]) == pytest.approx(3.0, rel=1e-4)  # cycles (EU ICS BREF 2 to 4)
    # evaporation can carry no more than the heat rejected: about 2.43 MJ/kg latent heat near 30 degC
    # (h_g - h_f of water at 30 degC, IAPWS-95), so at most ~1.48 kg/kWh; the rest leaves as sensible heat
    evaporated = a["product:EVAP"] / a["product:heat-rejected"]
    assert 0.9 < evaporated < 3600 / 2430
    assert 0.010 < a["feed:POWER"] / a["product:heat-rejected"] < 0.030  # EU ICS BREF Table 3.2: 20 kWe/MWth
    product = next(e for e in data["exchanges"] if e["key"] == "product:heat-rejected")
    assert product["unit"] == "kWh"
    assert product["carrier"] == {**product["carrier"], "kind": "cold", "temperature": 25.0}


def test_wwtp_cod_nitrogen_and_oxygen_balances() -> None:
    # COD in = COD out (effluent, sludge, CH4) + O2 for carbon; N in = N out; against BSM1's steady state
    data = _load("utility-wwtp")
    a, p = _amounts(data), _params(data)
    cod_org, cod_bio = 31.998 / 30.026, 5 * 31.998 / 113.116
    cod_in = a["feed:organics"] * cod_org + a["feed:biomass"] * cod_bio
    assert cod_in == pytest.approx(381.19e-3, rel=1e-4)  # BSM1 Table 5, kg per m3
    cod_out = (a["emission:COD"] + a["output:sludge-organics"]) * cod_org + (a["emission:COD-biomass"] + a["output:sludge"]) * cod_bio
    cod_ch4 = a["emission:CH4"] * 2 * 31.998 / 16.043
    no3_n = (a["emission:NO3"] + a["output:sludge-nitrate"]) * 14.007 / 63.012
    n2o_n, n2_n = a["emission:N2O"] * 28.014 / 44.013, a["emission:N2"]
    n_in = a["feed:nitrogen"] * 14.007 / 17.031 + a["feed:biomass"] * 14.007 / 113.116
    assert n_in == pytest.approx(54.4256e-3, rel=1e-4)  # BSM1 TKN with i_XB 0.08, i_XP 0.06
    n_out = (no3_n + n2_n + n2o_n + (a["emission:NH4"] + a["output:sludge-nitrogen"]) * 14.007 / 17.031
             + (a["emission:COD-biomass"] + a["output:sludge"]) * 14.007 / 113.116)
    assert n_out == pytest.approx(n_in)
    assert cod_out < cod_in and cod_ch4 > 0
    assert a["emission:COD"] * cod_org + a["emission:COD-biomass"] * cod_bio == pytest.approx(46.56e-3, rel=0.01)  # BSM1 Table 8 x Qe/Q0
    assert n2o_n == pytest.approx(0.016 * 54.4256e-3, rel=1e-4)  # IPCC 2019 default on the influent TKN
    assert no3_n == pytest.approx(10.4e-3, rel=1e-4)  # BSM1 S_NO
    assert 0.98 < a["feed:O2"] / 0.2511 < 1.0  # BSM1's own oxygen transfer, 251.1 g/m3 (wwtp-mle rerun)
    assert a["feed:electricity"] == pytest.approx(0.2356, rel=1e-3)
    assert a["product:wastewater"] == 1000.0


def test_wwtp_ferric_chloride_alkalinity_co2() -> None:
    # #696: the ferric chloride's acid takes the influent's bicarbonate, each HCO3- leaves as CO2:
    # 2 mol per mol FePO4 (US EPA design manual 2010 Eq. 3-2), 3 per mol Fe(OH)3 (Eq. 3-6); at the
    # manual's 2.0 mol Fe per mol P (p. 3-6), 5 mol CO2 per mol P precipitated
    a = _amounts(_load("utility-wwtp"))
    p_prec = a["output:sludge-iron-phosphate"] / 150.815  # kmol P precipitated per m3
    fe = a["feed:ferric-chloride"] / 162.195
    assert fe / p_prec == pytest.approx(2.0, rel=1e-6)
    assert a["output:sludge-iron-hydroxide"] / 106.866 == pytest.approx(fe - p_prec, rel=1e-6)
    co2 = a["emission:CO2-alkalinity"] / 44.009
    # the influent's alkalinity (S1) and the dose (S10) are rounded in the flowsheet: within 1e-4
    assert co2 / p_prec == pytest.approx(2 + 3 * (fe / p_prec - 1), rel=1e-4)
    assert a["emission:CO2-alkalinity"] == pytest.approx(0.0615, rel=1e-3)  # kg per m3
    assert a["feed:alkalinity"] / 84.006 == pytest.approx(co2, rel=1e-6)  # the NaHCO3 consumed, all of it
    assert co2 < 7.00e-3 - 4.13e-3  # less than BSM1 leaves without the precipitation (Tables 5, 8)
    # chloride: all 3 mol per mol Fe leaves dissolved, as HCl (the phosphate's proton, 1 per P) or NaCl
    cl = (a["emission:chloride"] + a["output:sludge-chloride"]) / 36.458 + (a["emission:chloride-alkalinity"] + a["output:sludge-sodium-chloride"]) / 58.44
    assert cl == pytest.approx(3 * fe, rel=1e-6)
    assert (a["emission:chloride"] + a["output:sludge-chloride"]) / 36.458 == pytest.approx(p_prec, rel=1e-3)


def test_wwtp_nitrogen_alkalinity_co2() -> None:
    # #124, D-013: BSM1's alkalinity falls from 7.00 to 4.13 mol/m3 (Tables 5 and 8), each HCO3- leaving
    # as CO2; the same from its nitrogen: ammonium removed plus nitrate formed, 1/14 mol per g N each
    a = _amounts(_load("utility-wwtp"))
    co2 = a["emission:CO2-nitrogen"] / 44.009  # kmol per m3
    assert co2 == pytest.approx((7.00 - 4.13) * 1e-3, rel=1e-4)
    assert co2 == pytest.approx((31.56 - 1.73 + 10.4) / 14.007 * 1e-3, rel=2e-3)
    assert a["feed:alkalinity-nitrogen"] / 62.024 == pytest.approx(co2, rel=1e-6)
    assert co2 + a["emission:CO2-alkalinity"] / 44.009 < 7.00e-3  # no more than the influent brings


def test_wwtp_effluent_methane() -> None:
    # #124, D-017: IPCC 2019 Tier 1, 0.028 kg CH4 per kg COD discharged (US EPA GHG inventory 2024, Eq. 7-25)
    data = _load("utility-wwtp")
    a = _amounts(data)
    cod = a["emission:COD"] * 32.0 / 30.026 + a["emission:COD-biomass"] * 5 * 31.998 / 113.116
    assert a["emission:CH4-effluent"] == pytest.approx(0.028 * cod, rel=1e-6)
    assert a["emission:CH4-effluent"] == pytest.approx(0.028 * 46.56e-3, rel=0.01)  # BSM1 Table 8 x Qe/Q0
    assert data["generation"]["balance"]["closed"] is True


def test_wwtp_conversions_are_the_balance_scripts() -> None:
    # check_balance_scripts.py compares streams only: the conversions of R101 against scripts/balance.py
    import importlib.util

    folder = KIT / "processes" / "utility-wwtp"
    spec = importlib.util.spec_from_file_location("utility_wwtp_balance", folder / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    design = module.design()
    reactions = yaml.safe_load((folder / "process" / "reactions.yaml").read_text(encoding="utf-8"))["reactions"]
    conversions = {r["id"]: r["conversion"]["value"] for r in reactions}
    assert set(conversions) == set(design["x"]) | {"PREC", "ALK", "ALKN"}
    for rid, value in design["x"].items():
        assert conversions[rid] == pytest.approx(value, rel=1e-5), rid
    assert [conversions[r] for r in ("PREC", "ALK", "ALKN")] == [1.0, 1.0, 1.0]


def test_wwtp_benchmark_constants_follow_the_flowsheet() -> None:
    p = _params(_load("utility-wwtp"))
    registry = yaml.safe_load((KIT / "benchmarks" / "wastewater-treatment.yaml").read_text(encoding="utf-8"))
    constants = next(d for d in registry["datasets"] if d["process"] == "utility-wwtp")["constants"]
    assert constants["aeration-share"]["value"] == pytest.approx(p["e_aer"] / (p["e_lift"] + p["e_aer"] + p["e_aux"]), rel=1e-4)
    bod5 = 0.65 * (69.50 + 202.32 + (1 - 0.08) * 28.17)  # g/m3, BSM1 Table 5
    assert constants["influent-bod5"]["value"] == pytest.approx(bod5 * 1e-6, rel=1e-4)


def test_flare_stoichiometry() -> None:
    a, p = _amounts(_load("utility-flare")), _params(_load("utility-flare"))
    ch4_in = a["feed:gas"] + a["feed:natural-gas"]
    assert a["emission:CH4"] == pytest.approx(ch4_in * 0.02, rel=1e-4)  # AP-42: at least 98 % destruction
    assert a["emission:CO2"] / 44.009 + a["emission:CO"] / 28.010 == pytest.approx(ch4_in * 0.98 / 16.043, rel=1e-6)
    btu, lb = 1.05505585, 0.45359237  # kJ per Btu, kg per lb
    assert a["emission:CO"] / ch4_in == pytest.approx(0.31 * lb / (1e6 * btu) * 50008.9, rel=1e-4)  # AP-42 Table 13.5-2, LHV
    assert a["emission:NOx"] / ch4_in == pytest.approx(0.068 * lb / (1e6 * btu) * 55494.6, rel=1e-3)  # AP-42 Table 13.5-1, HHV
    assert a["feed:natural-gas"] == pytest.approx(p["ng"] / p["wg"])


@pytest.mark.parametrize("pid", TIER2_WRITTEN)
def test_tier2_utility_dataset_is_current_with_its_flowsheet(pid: str) -> None:
    pytest.importorskip("chemeascode.domains.assessment.lca.schemas")
    import importlib.util

    script = KIT / "processes" / pid / "scripts" / "write_dataset.py"
    spec = importlib.util.spec_from_file_location(f"write_dataset_{pid.replace('-', '_')}", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    written = yaml.safe_load(module.OUT.read_text(encoding="utf-8"))
    assert written == module.build(), f"{pid}: rerun `cheme run scripts/write_dataset.py` in the process folder"


# --- the export --------------------------------------------------------------------------------


def _library(tmp: Path, consumer: dict | None = None, mappings_change=None) -> Path:
    """The utilities and ASU-1 (its dataset only) with the real registry and mappings, plus an
    optional synthetic manifest-only consumer."""
    library = tmp / "library"
    for folder in ("chemicals", "lci", "taxonomy"):
        shutil.copytree(KIT / folder, library / folder)
    # the markets of ASU-1's products only: the other markets' suppliers (demineralised-water-1,
    # ammonia-1, chlor-alkali-1, ...) are not in this fixture, so the boiler's feedwater stays on
    # the background, as before demineralised-water-1 existed
    (library / "markets").mkdir()
    for name in ("argon.yaml", "nitrogen.yaml", "oxygen.yaml"):
        shutil.copy(KIT / "markets" / name, library / "markets")
    for pid in UTILITIES:
        shutil.copytree(KIT / "processes" / pid, library / "processes" / pid)
    (library / "processes" / "asu-1" / "lca").mkdir(parents=True)
    shutil.copy(KIT / "processes" / "asu-1" / "process.yaml", library / "processes" / "asu-1")
    shutil.copy(KIT / "processes" / "asu-1" / "lca" / "mappings.yaml", library / "processes" / "asu-1" / "lca")  # its own overrides
    shutil.copy(KIT / "processes" / "asu-1" / "lca" / "dataset.yaml", library / "processes" / "asu-1" / "lca")
    if consumer is not None:
        folder = library / "processes" / "test-consumer"
        (folder / "lca" / "datasets").mkdir(parents=True)
        (folder / "process.yaml").write_text(yaml.safe_dump({
            "schema": "cheme-as-code/process/v1", "id": "test-consumer", "title": "Test consumer", "summary": "synthetic",
            "families": ["utilities"], "maturity": "concept", "validation": {"status": "unreviewed"},
            "chemistry": {"inputs": [{"chemical": "steam", "role": "utility", "inventory_key": "feed:steam"}, {"chemical": "nitrogen/gan-8barg-10ppm", "role": "utility", "inventory_key": "feed:nitrogen"}],
                          "outputs": [{"chemical": "hydrogen", "role": "main-product", "inventory_key": "product:x"}]},
        }))
        (folder / "lca" / "datasets" / "consumer.yaml").write_text(yaml.safe_dump(consumer, sort_keys=False))
    if mappings_change is not None:
        path = library / "lci" / "mappings.yaml"
        data = yaml.safe_load(path.read_text())
        mappings_change(data)
        path.write_text(yaml.safe_dump(data, sort_keys=False))
    return library


def _consumer(steam: dict) -> dict:
    return {
        "schema": "cheme/lci_dataset/v2", "kind": "lci_dataset", "id": "consumer", "title": "Test consumer", "basis": "1 kg",
        "exchanges": [
            {"key": "product:x", "title": "Product", "type": "product", "amount": 1.0, "unit": "kg"},
            {"key": "feed:steam", "title": "Steam", "type": "input", "amount": 2.0, "unit": "kg", **steam},
            {"key": "feed:nitrogen", "title": "Nitrogen", "type": "input", "amount": 0.5, "unit": "kg"},
        ],
    }


def _build(library: Path, tmp: Path) -> build_lci.Report:
    return build_lci.build(library, tmp / "out", "0.1.0", commit="test")


def _activities(tmp: Path) -> dict[str, dict]:
    return build_lci.read_workbook(tmp / "out" / "lci" / f"{DB}.xlsx")


def _exchange(activity: dict, key: str) -> dict:
    return next(e for e in activity["exchanges"] if e.get("atlas key") == key)


# (process, exchange) -> the utility that serves its supply temperature (#1787)
REFRIGERATION = {
    ("phosgene-1", "product:BRINE"): "utility-brine-minus-30",
    ("thionyl-chloride-1", "product:BRINE"): "utility-brine-minus-30",
    ("titanium-dioxide-1", "product:BRINE"): "utility-brine-minus-30",
    ("benzyl-chloride-1", "product:BRINE"): "utility-brine-minus-30",
    ("methanesulfonyl-chloride-1", "product:BRINE"): "utility-brine-minus-30",
    ("mdi-1", "product:REFR"): "utility-brine-minus-30",
    ("hydrogen-fluoride-1", "product:REF"): "utility-brine-minus-15",
    ("tert-butyldimethylsilyl-chloride-1", "product:BRINE"): "utility-brine-minus-15",
    ("iodomethane-1", "product:BRINE"): "utility-brine-minus-15",
    ("iodomethane-1", "product:CHW"): "utility-ice-water",
    ("paracetamol-1", "product:CHW"): "utility-ice-water",
    ("sodium-azide-1", "product:CHW"): "utility-ice-water",
    ("4-aminophenol-1", "product:CHW"): "utility-ice-water",
}


def test_the_library_builds_strict_with_the_utilities(tmp_path: Path) -> None:
    report = build_lci.build(KIT, tmp_path / "out", "0.1.0", commit="test")
    assert (report.errors, report.strict_failures) == ([], [])
    variant = build_lci.build(KIT, tmp_path / "substitution", "0.1.0", commit="test", system_model="substitution")
    assert (variant.errors, variant.strict_failures) == ([], [])
    package = json.loads((tmp_path / "out" / "lci" / "datapackage.json").read_text())
    built = {p["id"] for p in package["processes"]}
    assert set(UTILITIES) <= built
    steam = next(a for p in package["processes"] if p["id"] == "utility-steam-ng-boiler" for a in p["activities"])
    assert (steam["chemical"], steam["grade"], steam["carrier"]["pressure"]) == ("steam", "mp-11bara", 11.0)
    # ADR 0059: exported energy (a steel works' power, a reformer's export steam) is never the
    # automatic Atlas producer of an input: grid electricity follows the site, steam its utility
    exported = {a["code"] for p in package["processes"] for a in p["activities"]
                if a["chemical"] in ("electricity", "steam") and len(p["activities"]) > 1 and p["id"] != "utility-steam-ng-boiler"}
    assert any(code.startswith("iron-steel-1:") for code in exported)
    assert any(code.startswith("hydrogen-1:") for code in exported)
    automatic = [link for link in package["atlas_links"] if link["provider"] in exported and link["kind"] in ("plant", "market")]
    assert automatic == [], automatic[:3]
    # every refrigeration duty of #1787 links the utility of its cold level (ADR 0049), none is a gap
    links = {(link["consumer"].split(":")[0], link["key"]): link["provider"].split(":")[0] for link in package["atlas_links"] if link["kind"] == "plant"}
    assert {duty: links.get(duty) for duty in REFRIGERATION} == REFRIGERATION
    gaps = {(gap["process"], gap["key"]) for gap in report.gaps}
    assert gaps.isdisjoint(REFRIGERATION)


def test_utilities_link_one_another_inside_the_atlas_and_asu_1_stays_on_its_proxy(tmp_path: Path) -> None:
    assert _build(_library(tmp_path), tmp_path).errors == []
    acts = _activities(tmp_path)
    wwtp = "Wastewater treatment, activated sludge"
    tower = "Cooling water, evaporative cooling tower, 25/35 degC"
    links = {
        ("utility-steam-ng-boiler:steam-mp-11bara-natural-gas-boiler:product:steam", "product:BD"): wwtp,
        ("utility-cooling-tower:cooling-tower-evaporative-25-35:product:heat-rejected", "product:BD"): wwtp,
        ("utility-chiller:chiller-chilled-water-6c:product:cold", "product:heat-rejected"): tower,
        ("utility-instrument-air:instrument-air-8bara-dried:product:instrument-air", "product:heat-rejected"): tower,
        ("utility-instrument-air:instrument-air-8bara-dried:product:instrument-air", "product:condensate"): wwtp,
    }
    for (code, key), name in links.items():
        exchange = _exchange(acts[code], key)
        assert exchange["atlas activity"] == name, (code, key)
        assert exchange["database"] == DB  # the background alternative: a unit proxy or the screening proxy
    # the water resource of the cooling tower is in the export, by its biosphere3 UUID, in m3
    water = _exchange(acts["utility-cooling-tower:cooling-tower-evaporative-25-35:product:heat-rejected"], "resource:H2O")
    assert (water["atlas flow uuid"], water["unit"]) == (WATER_RESOURCE, "cubic meter")
    tower = _amounts(_load("utility-cooling-tower"))  # per hour of the design: per kWh rejected, in m3
    assert water["amount"] == pytest.approx(tower["resource:H2O"] / tower["product:heat-rejected"] * 0.001)
    # ASU-1's heat rejected keeps the screening proxy (atlas: false) until ASU-1 decides its cooling (#77)
    asu = _exchange(acts["asu-1:asu-1-500-t-d-gox:product:GOXP"], "product:CW")
    assert "atlas activity" not in asu and asu["name"].startswith("cooling water service")


def test_without_the_override_asu_1_links_the_cooling_tower(tmp_path: Path) -> None:
    library = _library(tmp_path)
    path = library / "processes" / "asu-1" / "lca" / "mappings.yaml"  # its own overrides (ADR 0022)
    data = yaml.safe_load(path.read_text())
    data["exchanges"].pop("product:CW")
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    assert _build(library, tmp_path).errors == []
    asu = _exchange(_activities(tmp_path)["asu-1:asu-1-500-t-d-gox:product:GOXP"], "product:CW")
    assert asu["atlas activity"] == "Cooling water, evaporative cooling tower, 25/35 degC"


@pytest.mark.parametrize(
    ("need", "supply", "refused"),
    [
        ({"kind": "steam", "pressure": 5.0}, {"kind": "steam", "pressure": 11.0}, False),
        ({"kind": "steam", "pressure": 40.0}, {"kind": "steam", "pressure": 11.0}, True),
        ({"kind": "heat", "temperature": 150.0}, {"kind": "steam", "pressure": 11.0, "temperature": 184.06}, False),
        ({"kind": "heat", "temperature": 250.0}, {"kind": "steam", "pressure": 11.0, "temperature": 184.06}, True),
        ({"kind": "cold", "temperature": 30.0}, {"kind": "cold", "temperature": 25.0}, False),
        ({"kind": "cold", "temperature": 10.0}, {"kind": "cold", "temperature": 25.0}, True),
        ({"kind": "electricity"}, {"kind": "steam", "pressure": 11.0}, True),
        (None, {"kind": "steam", "pressure": 11.0}, False),
    ],
)
def test_carrier_refusal(need, supply, refused: bool) -> None:
    assert bool(build_lci.carrier_refusal(need, supply)) is refused


def test_a_consumer_in_range_links_the_utility_and_asu_1_nitrogen(tmp_path: Path) -> None:
    consumer = _consumer({"carrier": {"kind": "steam", "pressure": 6.0, "level": "LP"}})
    report = _build(_library(tmp_path, consumer), tmp_path)
    assert (report.errors, report.warnings) == ([], [])
    activity = _activities(tmp_path)["test-consumer:consumer:product:x"]
    steam = _exchange(activity, "feed:steam")
    assert steam["atlas activity"] == "Steam generation, natural-gas boiler, saturated 11 bar(a)"
    assert steam["name"].startswith("steam, saturated, 11 bar(a), per kg")  # the background alternative (unit proxy)
    nitrogen = _exchange(activity, "feed:nitrogen")
    # the market of the grade it names (markets/nitrogen.yaml), with ASU-1 beside it for pinning
    assert nitrogen["atlas link"] == "market" and nitrogen["atlas code"].startswith("market:")
    assert nitrogen["atlas plant activity"] == "Cryogenic air separation unit (500 t/d GOX)"
    assert nitrogen["atlas plant reference product"] == "Nitrogen, gaseous, <= 10 ppm O2, 8 barg"
    assert nitrogen["name"] == "market for nitrogen, liquid"


def test_a_consumer_outside_the_range_is_refused(tmp_path: Path) -> None:
    consumer = _consumer({"carrier": {"kind": "steam", "pressure": 40.0, "level": "HP"}})
    report = _build(_library(tmp_path, consumer), tmp_path)
    assert report.errors == []
    assert any("feed:steam" in w and "outside its operating range" in w and "40 bar(a)" in w for w in report.warnings), report.warnings
    steam = _exchange(_activities(tmp_path)["test-consumer:consumer:product:x"], "feed:steam")
    assert "atlas activity" not in steam
    # the refusal is recorded in atlas_links, as a grade refusal is
    links = json.loads((tmp_path / "out" / "lci" / "datapackage.json").read_text())["atlas_links"]
    refused = next(link for link in links if link["key"] == "feed:steam")
    assert (refused["kind"], refused["compatible"]) == ("refused", False) and "40 bar(a)" in refused["checks"]["carrier"]["text"]


def _chilled_water_consumer(tmp: Path, temperature: float, override: dict | None = None) -> Path:
    """The synthetic consumer with heat to chilled water (an output, ADR 0042) at *temperature*."""
    consumer = _consumer({"carrier": {"kind": "steam", "pressure": 6.0}})
    consumer["exchanges"].append({"key": "product:CHW", "title": "Chilled water return", "type": "output", "amount": 0.3, "unit": "kWh",
                                  "carrier": {"kind": "cold", "temperature": temperature}})
    library = _library(tmp, consumer)
    path = library / "processes" / "test-consumer" / "process.yaml"
    manifest = yaml.safe_load(path.read_text())
    manifest["chemistry"]["utilities"] = [{"chemical": "chilled-water", "role": "utility", "inventory_key": "product:CHW"}]
    path.write_text(yaml.safe_dump(manifest, sort_keys=False))
    if override is not None:
        (library / "processes" / "test-consumer" / "lca" / "mappings.yaml").write_text(yaml.safe_dump(
            {"schema": "cheme-as-code/lci-process-mappings/v1", "exchanges": {"product:CHW": override}}, sort_keys=False))
    return library


def test_heat_to_chilled_water_links_the_chiller_in_its_range(tmp_path: Path) -> None:
    """ADR 0048: chilled water is a treatment entry with the chiller's range (6 degC or warmer)."""
    report = _build(_chilled_water_consumer(tmp_path, 10.0), tmp_path)
    assert (report.errors, report.warnings, report.gaps) == ([], [], [])
    chw = _exchange(_activities(tmp_path)["test-consumer:consumer:product:x"], "product:CHW")
    assert chw["atlas activity"] == "Chilled water at 6 degC from an electric chiller"
    assert chw["name"].startswith("chilled water service, 6 degC supply")  # the background alternative (screening proxy)
    assert chw["amount"] == pytest.approx(0.3)  # an input of the service: the heat the plant gives to it


#: ADR 0049: the cold levels, warmest first: (technosphere entry, its utility, the utility's title,
#: the background proxy's name)
COLD_LEVELS = {
    "chilled-water": ("utility-chiller", "Chilled water at 6 degC from an electric chiller", "chilled water service, 6 degC supply"),
    "chilled-water-1c": ("utility-ice-water", "Ice water at 1 degC from an ammonia chiller", "ice water service, 1 degC supply"),
    "brine-minus-15c": ("utility-brine-minus-15", "Glycol brine at -15 degC from a two-stage ammonia plant", "brine service, -15 degC supply"),
    "brine-minus-30c": ("utility-brine-minus-30", "Glycol brine at -30 degC from a two-stage ammonia plant", "brine service, -30 degC supply"),
}


@pytest.mark.parametrize(
    ("temperature", "level"),
    [(10.0, "chilled-water"), (6.0, "chilled-water"), (5.0, "chilled-water-1c"), (1.0, "chilled-water-1c"), (0.0, "brine-minus-15c"),
     (-15.0, "brine-minus-15c"), (-20.0, "brine-minus-30c"), (-30.0, "brine-minus-30c")],
)
def test_heat_to_colder_chilled_water_links_the_closest_level(tmp_path: Path, temperature: float, level: str) -> None:
    """ADR 0049: of the chilled-water entry and its levels, the warmest supply at or below the
    duty's temperature serves it, in the background (the level's proxy) and in the Atlas (the
    level's utility), without a warning that several producers compete."""
    report = _build(_chilled_water_consumer(tmp_path, temperature), tmp_path)
    assert (report.errors, report.warnings, report.gaps) == ([], [], [])
    chw = _exchange(_activities(tmp_path)["test-consumer:consumer:product:x"], "product:CHW")
    pid, title, proxy = COLD_LEVELS[level]
    assert chw["atlas activity"] == title and chw["atlas code"].startswith(f"{pid}:")
    assert chw["name"].startswith(proxy)


def test_heat_colder_than_every_level_is_a_gap(tmp_path: Path) -> None:
    report = _build(_chilled_water_consumer(tmp_path, -40.0), tmp_path)
    assert (report.errors, report.warnings) == ([], [])
    (gap,) = [g for g in report.gaps if g["key"] == "product:CHW"]
    assert "-40 degC is below the supply's -30 degC" in gap["reason"] and "ADR 0048" in gap["reason"]
    # an override that names a level outside the range is an error, as an explicit link.dataset outside the range is
    errors = _build(_chilled_water_consumer(tmp_path / "use", -15.0, {"use": "chilled-water-1c", "source": "test"}), tmp_path / "use").errors
    assert any("product:CHW" in e and "outside its operating range" in e for e in errors), errors
    # an override that names the entry with levels takes the level that serves it
    report = _build(_chilled_water_consumer(tmp_path / "family", -15.0, {"use": "chilled-water", "source": "test"}), tmp_path / "family")
    assert report.errors == []
    chw = _exchange(_activities(tmp_path / "family")["test-consumer:consumer:product:x"], "product:CHW")
    assert chw["name"].startswith("brine service, -15 degC supply")


@pytest.mark.parametrize(
    ("levels", "problem"),
    [
        (["chilled-water-1c", "brine-minus-15c", "brine-minus-30c"], None),
        (["brine-minus-15c", "chilled-water-1c"], "not colder than the level before it"),
        (["cooling-water"], "not a treatment entry with a cold carrier"),
        (["nothing-here"], "not a technosphere entry"),
    ],
)
def test_levels_are_colder_treatment_entries_warmest_first(levels: list[str], problem: str | None) -> None:
    technosphere = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text())["technosphere"]
    found = build_lci._levels_problem("chilled-water", {**technosphere["chilled-water"], "levels": levels}, technosphere)
    assert (found is None) if problem is None else (problem in found), found


@pytest.mark.parametrize(("tid", "refrigerant"), [
    ("chilled-water", ("1-1-1-2-tetrafluoroethane", "feed:R134A")), ("chilled-water-1c", ("ammonia", "feed:NH3")),
    ("brine-minus-15c", ("ammonia", "feed:NH3")), ("brine-minus-30c", ("ammonia", "feed:NH3")),
])
def test_each_cold_proxy_follows_its_utility_dataset(tid: str, refrigerant: tuple[str, str]) -> None:
    """Each level's proxy amounts are its utility's per kWh of cold (and the cooling-water proxy's
    pumps and fans for its condenser heat), and its carrier is the utility product's, so that a
    change of the utility shows here."""
    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text())
    entry = mappings["technosphere"][tid]
    proxy = {i["use"]: i["amount"] for i in mappings["proxies"][entry["proxy"]]["inputs"]}
    pid = COLD_LEVELS[tid][0]
    data = _amounts(_load(pid))
    cold = data["product:cold"]
    tower = mappings["proxies"]["cooling-water"]["inputs"][0]["amount"]
    assert proxy["electricity"] == pytest.approx((data["feed:electricity"] + tower * data["product:heat-rejected"]) / cold, rel=1e-4)
    assert proxy[refrigerant[0]] == pytest.approx(data[refrigerant[1]] / cold, rel=1e-4)
    assert proxy["lube-oil"] == pytest.approx(data["consumable:lube-oil"] / cold, rel=1e-4)
    assert entry["treatment"] is True
    product = next(e for e in _load(pid)["exchanges"] if e["key"] == "product:cold")
    assert (entry["carrier"]["temperature"], entry["carrier"]["level"]) == (product["carrier"]["temperature"], product["carrier"]["level"])
    assert mappings["technosphere"]["chilled-water"]["levels"] == list(COLD_LEVELS)[1:]


def test_an_explicit_link_outside_the_range_is_an_error(tmp_path: Path) -> None:
    link = {"dataset": {"path": "processes/utility-steam-ng-boiler/lca/dataset.yaml", "product": "steam"}}
    consumer = _consumer({"carrier": {"kind": "steam", "pressure": 40.0}, "link": link})
    errors = _build(_library(tmp_path, consumer), tmp_path).errors
    assert any("feed:steam" in e and "outside its operating range" in e for e in errors), errors
    consumer = _consumer({"carrier": {"kind": "steam", "pressure": 6.0}, "link": link})
    assert _build(_library(tmp_path / "ok", consumer), tmp_path / "ok").errors == []


def test_a_kwh_of_steam_heat_is_condensing_duty_with_the_stated_condensate_return() -> None:
    """ADR 0080 (#1795): kg of steam per kWh from the latent heat at 11 bar(a), and the boiler's heat
    per kg from the feed water that the ASSUMED condensate return leaves. IAPWS-95 enthalpies, kJ/kg."""
    vapour, liquid, returned, makeup = 2780.648, 781.028, 377.063, 63.077  # 11 bar(a) sat., 90 degC, 15 degC
    share = 0.80
    mappings = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    (steam,) = mappings["proxies"]["steam-mp"]["inputs"]
    (heat,) = mappings["proxies"]["steam-heat-kwh"]["inputs"]
    assert mappings["technosphere"]["steam-heat"]["proxy"] == "steam-heat-kwh"
    assert steam["use"] == heat["use"] == "heat-from-steam"  # one boiler chain, in both builds
    kg = 3600 / (vapour - liquid)
    assert kg == pytest.approx(1.800341, rel=1e-5)
    assert steam["amount"] == pytest.approx((vapour - makeup) / 1000, rel=1e-6)
    drained = kg * steam["amount"]
    assert heat["amount"] == pytest.approx(drained - kg * share * (returned - makeup) / 1000, rel=1e-5)
    assert 3.6 < heat["amount"] < drained  # all returned at saturation; all drained
    for stated in ("1.800341 kg", "80 % condensate returned at 90 degC", "ASSUMED"):
        assert stated in heat["source"]
