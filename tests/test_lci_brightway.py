"""LCI export round trip through Brightway 2.5: build the workbook, install it with
cheme_as_code_lci.install() into a temporary project against a stub background, and check that
an LCA of 1 t GOX reproduces plantcode's own result for ASU-1.

plantcode's study gives end-of-life recycling a credit, so the study is reproduced by the
substitution variant of the export; the default cut-off database must differ from it by exactly
those credits (docs/system-model.md).

The project lives in a temporary BRIGHTWAY2_DIR. biosphere3 is bw2io's default biosphere
(``bw2io.create_default_biosphere3()``, packaged data, no network). The background is a STUB:
one activity per background activity the mappings name, with a single "Carbon dioxide, fossil"
emission equal to the ASU's example factor (lca/factors.yaml), characterised 1:1 by a stub
method. So the background carries exactly plantcode's numbers, and any difference is a
difference in the export (allocation, amounts, proxies, linking), not in the data.

    uv run --python 3.12 --with pytest --with pyyaml --with jsonschema --with openpyxl \
        --with ./python --with bw2calc pytest -m brightway tests
"""

from __future__ import annotations

import json
import csv
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.brightway

# bw2data reads BRIGHTWAY2_DIR when it is imported: set it first, never touch the user's projects.
os.environ["BRIGHTWAY2_DIR"] = tempfile.mkdtemp(prefix="atlas-lci-bw-")

if os.environ.get("ATLAS_REQUIRE_BRIGHTWAY"):  # CI: a missing package is a failure, not a skip
    import bw2calc as bc
    import bw2data as bd
    import bw2io as bi
    import openpyxl  # noqa: F401
    import yaml
else:
    yaml = pytest.importorskip("yaml")
    pytest.importorskip("openpyxl")
    bd = pytest.importorskip("bw2data")
    bi = pytest.importorskip("bw2io")
    bc = pytest.importorskip("bw2calc")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
sys.path.insert(0, str(KIT / "python"))

import build_lci  # noqa: E402
from cheme_as_code_lci import install  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
ASU = FIXTURES / "asu-lca"
METHOD = ("atlas-test", "climate change", "stub GWP100")
#: factors.yaml units -> the Brightway unit the mappings use, and the factor to it
PER_UNIT = {"t": 1000.0, "MWh": 1000.0, "kg": 1.0, "kWh": 1.0, "m": 1.0, "m2": 1.0, "m3": 1.0, "ea": 1.0, "tkm": 1.0}


@pytest.fixture(scope="module")
def project():
    bd.projects.set_current("atlas-lci-test")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    co2 = bd.get_node(database="biosphere3", name="Carbon dioxide, fossil", categories=("air",))
    method = bd.Method(METHOD)
    method.register(unit="kg CO2-eq")
    method.write([(co2.key, 1.0)])
    return co2


def _stub_background(name: str, co2, activities: dict[tuple[str, str, str, str], tuple[float, int]]) -> None:
    """*activities*: (name, reference product, unit, location) -> (score per unit, production).
    A treatment activity has production -1; its score is per unit treated, as in core."""
    if name in bd.databases:
        del bd.databases[name]
    data = {}
    for number, ((act, product, unit, location), (score, production)) in enumerate(sorted(activities.items())):
        code = f"stub-{number}"
        data[(name, code)] = {
            "name": act,
            "reference product": product,
            "unit": unit,
            "location": location,
            "type": "process",
            "exchanges": [
                {"input": (name, code), "amount": float(production), "type": "production"},
                {"input": co2.key, "amount": float(score), "type": "biosphere"},
            ],
        }
    bd.Database(name).write(data)


def _score(code: str, database: str, amount: float = 1.0) -> float:
    lca = bc.LCA({bd.get_node(database=database, code=code): amount}, METHOD)
    lca.lci()
    lca.lcia()
    return float(lca.score)


def _drop(name: str) -> None:
    if name in bd.databases:
        del bd.databases[name]


# --- ASU-1: the acceptance test ----------------------------------------------------------------


def _asu_library(tmp: Path) -> Path:
    library = tmp / "library"
    (library / "processes" / "asu-1" / "lca").mkdir(parents=True)
    (library / "chemicals").mkdir()
    shutil.copy(KIT / "processes" / "asu-1" / "process.yaml", library / "processes" / "asu-1")
    shutil.copy(KIT / "processes" / "asu-1" / "lca" / "mappings.yaml", library / "processes" / "asu-1" / "lca")  # its own overrides
    shutil.copy(KIT / "chemicals" / "chemicals.yaml", library / "chemicals")
    for name in ("dataset.yaml", "lca.yaml", "factors.yaml", "results.csv"):
        shutil.copy(ASU / name, library / "processes" / "asu-1" / "lca")
    return library  # no lci/: the builder uses the library's lci/mappings.yaml


def test_asu_round_trip_reproduces_the_plantcode_baseline(project, tmp_path: Path) -> None:
    co2 = project
    out = tmp_path / "out"
    library = _asu_library(tmp_path)
    report = build_lci.build(library, out, "test", system_model="substitution")
    assert report.errors == []
    variant = "cheme-as-code-atlas-test-substitution"
    workbook = out / "lci" / f"{variant}.xlsx"

    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    factors = {f["id"]: f for f in yaml.safe_load((ASU / "factors.yaml").read_text())["factors"]}
    # ASU-1's power links at high voltage (33 kV, D-036); the study's example factor for it is
    # still named electricity.
    factor_of = {"electricity-high-voltage": "electricity"}
    stub = {}
    for tid, entry in mappings["technosphere"].items():
        fid = factor_of.get(tid, tid)
        if "activity" not in entry or fid not in factors:
            continue
        a = entry["activity"]
        location = "FR" if a["location"] == "site" else a["location"]
        factor = factors[fid]
        stub[(a["name"], a["reference_product"], a["unit"], location)] = (factor["values"]["climate-change"] / PER_UNIT[factor["unit"]], 1)
    _stub_background("stub-ecoinvent", co2, stub)
    _drop(variant)

    result = install(workbook, background="stub-ecoinvent", location="FR")
    assert result.unlinked == [], result.summary()
    assert result.written and result.location == "FR" and not result.location_is_default
    assert result.sign_flipped == [] and result.atlas_links == []  # this library has no markets/
    assert result.system_model == "substitution" and "(substitution)" in result.summary()

    rows = list(csv.DictReader((ASU / "results.csv").open(encoding="utf-8")))
    expected = next(float(r["impact"]) for r in rows if r["scenario"] == "baseline" and r["key"] == "total")
    goxp = _score("asu-1:asu-1-500-t-d-gox:product:GOXP", variant, 1000.0)  # 1 t GOXP
    # results.csv prints 6 significant digits (152.996): half a unit of the last digit, no more.
    print(f"ASU-1 round trip: Brightway {goxp!r} kg CO2-eq per t GOXP, plantcode {expected}")
    assert goxp == pytest.approx(expected, abs=5e-4), f"Brightway {goxp:.6f} vs plantcode {expected}"

    # Allocation conserves the burden: the co-products together carry the unallocated total.
    dataset = yaml.safe_load((ASU / "dataset.yaml").read_text())
    amounts = {e["key"]: e["amount"] for e in dataset["exchanges"] if e["type"] == "product"}
    per_hour = {k: _score(f"asu-1:asu-1-500-t-d-gox:{k}", variant, v) for k, v in amounts.items()}
    shares = {k: v / sum(per_hour.values()) for k, v in per_hour.items()}
    assert shares["product:GOXP"] == pytest.approx(0.701, abs=5e-4)  # results.md: exergy, GOXP 70.1 %

    # The default cut-off database: the same result without the recycling credits, no more.
    goxp_activity = build_lci.read_workbook(workbook)["asu-1:asu-1-500-t-d-gox:product:GOXP"]
    credits = sum(
        _score(code, variant, e["amount"] * 1000.0)
        for e in goxp_activity["exchanges"]
        if (code := {"steel-recycling": "proxy:steel-scrap-credit", "aluminium-recycling": "proxy:aluminium-scrap-credit"}.get(str(e.get("atlas key")).removeprefix("end-of-life:")))
    )
    assert credits < 0
    assert build_lci.build(library, tmp_path / "cutoff", "test").errors == []
    _drop("cheme-as-code-atlas-test")
    cutoff = install(tmp_path / "cutoff" / "lci", background="stub-ecoinvent", location="FR")
    assert cutoff.unlinked == [], cutoff.summary()
    goxp_cutoff = _score("asu-1:asu-1-500-t-d-gox:product:GOXP", "cheme-as-code-atlas-test", 1000.0)
    print(f"ASU-1 cut-off: {goxp_cutoff!r} kg CO2-eq per t GOXP (credits {credits!r})")
    assert goxp_cutoff == pytest.approx(goxp - credits, rel=1e-6)


def test_staged_mapping_flows_exist_in_biosphere3(project) -> None:
    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    flows = [e["flow"] for e in mappings["biosphere"].values()] + [e["flow"] for e in mappings["pass_through"].values() if "flow" in e]
    known = {(f["name"], tuple(f["categories"])) for f in bd.Database("biosphere3")}
    missing = [f for f in flows if (f["name"], tuple(f["categories"])) not in known]
    assert missing == []


def test_check_mappings_records_the_check_of_the_library_mappings(project, tmp_path: Path, capsys) -> None:
    """scripts/check_mappings.py in a project: every name of the library's mappings is in a stub
    background (site entries at DE), except one, which the written record lists."""
    import check_mappings

    library = tmp_path / "library"
    (library / "lci").mkdir(parents=True)
    shutil.copy(KIT / "lci" / "mappings.yaml", library / "lci" / "mappings.yaml")
    shutil.copytree(KIT / "schemas", library / "schemas")
    mappings = build_lci.load_mappings(library / "lci" / "mappings.yaml")
    stub = {}
    for entry in mappings["technosphere"].values():
        if "activity" in entry and entry["activity"]["name"] != "market for lubricating oil":
            a = entry["activity"]
            stub[(a["name"], a["reference_product"], a["unit"], "DE" if a["location"] == "site" else a["location"])] = (1.0, 1)
    _stub_background("stub-check", project, stub)
    args = ["--library", str(library), "--project", bd.projects.current, "--background", "stub-check", "--version", "stub", "--checked-by", "test", "--write"]
    assert check_mappings.main(args) == 1  # one name unmatched
    [path] = (library / "lci" / "mapping-checks").glob("*-stub-check.yaml")
    record = yaml.safe_load(path.read_text())
    assert record["sites"] == ["DE"] and record["biosphere"] == "biosphere3"
    assert [(m["entry"], m["reason"]) for m in record["unmatched"]] == [("technosphere.lube-oil", "name not in the background")]
    state, problems = check_mappings.status(mappings, library / "lci" / "mapping-checks")
    assert problems == [] and state["status"] == "failed"
    assert "technosphere.lube-oil" in capsys.readouterr().err


# --- fixture library: atlas linking, treatment sign, refusal, unlinked ------------------------------

FIXTURE_STUB = {
    ("market for electricity, medium voltage", "electricity, medium voltage", "kilowatt hour", "DE"): (0.4, 1),
    ("market for water, deionised", "water, deionised", "kilogram", "RoW"): (0.001, 1),
    ("market for hydrogen, gaseous", "hydrogen, gaseous", "kilogram", "GLO"): (10.0, 1),
    ("market for nitrogen, liquid", "nitrogen, liquid", "kilogram", "RER"): (0.2, 1),
    ("market for steel, low-alloyed, hot rolled", "steel, low-alloyed, hot rolled", "kilogram", "GLO"): (2.0, 1),
    ("treatment of wastewater, average, wastewater treatment", "wastewater, average", "cubic meter", "RoW"): (0.5, -1),
    # the Tier 2 chiller's R-134a make-up and compressor oil, the instrument air's desiccant and its landfill
    ("market for refrigerant R134a", "refrigerant R134a", "kilogram", "GLO"): (10.0, 1),
    ("market for lubricating oil", "lubricating oil", "kilogram", "RER"): (1.0, 1),
    ("market for zeolite, powder", "zeolite, powder", "kilogram", "GLO"): (1.0, 1),
    ("market for inert waste, for final disposal", "inert waste, for final disposal", "kilogram", "RoW"): (0.01, -1),
}


def test_fixture_install_links_inside_the_atlas_and_flips_treatment_signs(project, tmp_path: Path) -> None:
    co2 = project
    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "fx").errors == []
    _stub_background("stub-fixture", co2, FIXTURE_STUB)
    _drop("cheme-as-code-atlas-fx")
    db = "cheme-as-code-atlas-fx"

    result = install(out / "lci", background="stub-fixture")  # the folder with index.json
    assert result.unlinked == [], result.summary()
    assert result.location == "DE" and result.location_is_default
    # the ammonia's hydrogen goes to the hydrogen market (markets/hydrogen.yaml), which takes the electrolyser's
    assert [(l.kind, l.provider_code) for l in result.atlas_links] == [
        ("market", "market:hydrogen:GLO"), ("supply", "fixture-electrolysis:fixture-electrolysis:product:H2"),
    ]
    assert all(l.compatible for l in result.atlas_links) and result.warnings == []
    assert result.chains() == ["Fixture: ammonia synthesis (manifest only) | Ammonia <- market for hydrogen | Hydrogen <- Fixture: water electrolysis | Hydrogen at 30 bar"]
    assert len(result.sign_flipped) == 2  # wastewater of the H2 and the O2 activity

    # Brightway stores matrix amounts in single precision (bw_processing.create_array: float32,
    # ~6e-8 relative), so a hand calculation agrees to about 1e-7, not to machine precision.
    share = 41.7 / (41.7 + 333.6)  # mass allocation
    h2 = share / 41.7 * (375.3 * 0.001 + 2293.5 * 0.4 + 0.25 * 0.5 + 0.5 * 2.0)  # H2 emission: CF 0
    assert _score("fixture-electrolysis:fixture-electrolysis:product:H2", db) == pytest.approx(h2, rel=1e-6)
    ammonia = "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
    assert _score(ammonia, db) == pytest.approx(0.178 * h2 + 0.823 * 0.2 + 0.4 * 0.4, rel=1e-6)

    with pytest.raises(ValueError, match="overwrite=True"):
        install(out / "lci", background="stub-fixture")
    again = install(out / "lci", background="stub-fixture", prefer_atlas=False, overwrite=True)
    assert again.ok and [l.kind for l in again.atlas_links] == ["supply"]  # the market's own supplier only
    assert not again.verified  # matched by name only
    assert _score(ammonia, db) == pytest.approx(0.178 * 10.0 + 0.823 * 0.2 + 0.4 * 0.4, rel=1e-6)


def test_install_checks_the_background_identity(project, tmp_path: Path) -> None:
    import bw2data as bd

    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "fx").errors == []
    _stub_background("stub-identity", project, FIXTURE_STUB)
    _drop("cheme-as-code-atlas-fx")
    with pytest.raises(ValueError, match="records version '\\(none\\)', expected '3.10'"):
        install(out / "lci", background="stub-identity", expect={"version": "3.10"})
    bd.databases["stub-identity"]["version"] = "3.10"
    bd.databases.flush()
    report = install(out / "lci", background="stub-identity", expect={"version": "3.10"})
    assert report.ok and report.verified


def test_fixture_install_reports_unlinked_exchanges_and_writes_nothing(project, tmp_path: Path) -> None:
    co2 = project
    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "fx2").errors == []
    stub = {k: v for k, v in FIXTURE_STUB.items() if not k[0].startswith("market for nitrogen")}
    _stub_background("stub-partial", co2, stub)
    _drop("cheme-as-code-atlas-fx2")

    result = install(out / "lci" / "cheme-as-code-atlas-fx2.xlsx", background="stub-partial", location="DE")
    assert not result.written and "cheme-as-code-atlas-fx2" not in bd.databases
    assert [(u["name"], u["atlas key"]) for u in result.unlinked] == [("market for nitrogen, liquid", "feed:nitrogen")]
    assert "NOT WRITTEN" in result.summary()


# --- markets (issue #49): a consumer of liquid nitrogen links to the market ---------------------


def test_liquid_nitrogen_consumer_links_to_the_market_with_trailer_and_boil_off(project, tmp_path: Path) -> None:
    """The acceptance test of #49: a downstream dataset that consumes "nitrogen, liquid" links to
    the Atlas market (cryogenic trailer, boil-off and transfer losses), the install report shows
    the chain, and a pin sends it to ASU-1's tank instead."""
    co2 = project
    library = _asu_library(tmp_path)
    # the markets of ASU-1's products only: the fixture library has no other supplier
    (library / "markets").mkdir()
    for name in ("argon.yaml", "nitrogen.yaml", "oxygen.yaml"):
        shutil.copy(KIT / "markets" / name, library / "markets")
    shutil.copytree(FIXTURES / "lin-user", library / "processes" / "fixture-lin-user")
    out = tmp_path / "out"
    report = build_lci.build(library, out, "mk")
    assert report.errors == [] and report.warnings == []

    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    stub = {}
    for tid, score in {"electricity-high-voltage": 0.5, "electricity": 0.4, "lorry": 0.1}.items():
        a = mappings["technosphere"][tid]["activity"]
        stub[(a["name"], a["reference_product"], a["unit"], "FR" if a["location"] == "site" else a["location"])] = (score, 1)
    for tid, entry in mappings["technosphere"].items():  # every other activity ASU-1 uses: no burden
        if "activity" in entry:
            a = entry["activity"]
            stub.setdefault((a["name"], a["reference_product"], a["unit"], "FR" if a["location"] == "site" else a["location"]), (0.0, 1))
    stub[("market for nitrogen, liquid", "nitrogen, liquid", "kilogram", "RER")] = (9.0, 1)  # the background LIN
    _stub_background("stub-markets", co2, stub)
    db = "cheme-as-code-atlas-mk"
    _drop(db)

    result = install(out / "lci", background="stub-markets", location="FR")
    assert result.unlinked == [], result.summary()
    user = "fixture-lin-user:fixture-lin-user-inerting:product:INERTING"
    lin_link = next(l for l in result.atlas_links if l.consumer_code == user)
    assert (lin_link.kind, lin_link.provider_code, lin_link.compatible) == ("market", "market:nitrogen/lin:RER", True)
    summary = result.summary()
    chain = "Fixture: tank inerting with liquid nitrogen | Inerting gas service <- market for nitrogen, liquid | Nitrogen, liquid <- Cryogenic air separation unit (500 t/d GOX) | Nitrogen, liquid"
    assert chain in result.chains() and chain in summary
    assert "boundary delivered (production-mix, RER: transport and losses included)" in summary

    plant = _score("asu-1:asu-1-500-t-d-gox:product:LIN", db)
    gross = 1 / (0.995 * 0.99)
    market = _score("market:nitrogen/lin:RER", db)
    assert market == pytest.approx(gross * plant + gross * 0.1 * 0.1, rel=1e-6)  # supply plus 100 km of trailer
    assert _score(user, db) == pytest.approx(0.05 * market + 0.01 * 0.4, rel=1e-6)

    pinned = install(out / "lci", background="stub-markets", location="FR", overwrite=True, pin=[user])
    assert pinned.ok and pinned.warnings == []
    assert next(l for l in pinned.atlas_links if l.consumer_code == user).kind == "pinned"
    assert _score(user, db) == pytest.approx(0.05 * plant + 0.01 * 0.4, rel=1e-6)
    assert install(out / "lci", background="stub-markets", location="FR", overwrite=True, prefer_atlas="plant").ok
    assert _score(user, db) == pytest.approx(0.05 * plant + 0.01 * 0.4, rel=1e-6)

    unused = install(out / "lci", background="stub-markets", location="FR", overwrite=True, pin=["no-such-activity"])
    assert unused.warnings == ["pin 'no-such-activity' matched no input linked inside the Atlas"]
    with pytest.raises(ValueError, match="prefer_atlas"):
        install(out / "lci", background="stub-markets", overwrite=True, prefer_atlas="cheapest")


def test_a_background_of_another_system_model_is_reported(project, tmp_path: Path) -> None:
    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "fx3").errors == []
    _stub_background("stub-apos", project, FIXTURE_STUB)
    bd.databases["stub-apos"]["system_model"] = "apos"
    bd.databases.flush()
    _drop("cheme-as-code-atlas-fx3")
    report = install(out / "lci", background="stub-apos")
    assert report.ok and any("records system model 'apos'; the Atlas database is 'cutoff'" in w for w in report.warnings)


# --- dataset contract v2: elementary flows by UUID, pedigree, system model, deprecated datasets -----


def test_install_links_flows_by_uuid_writes_pedigree_and_reports_the_system_model(project, tmp_path: Path) -> None:
    import shutil

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    folder = library / "processes" / "fixture-electrolysis" / "lca"
    datasets = folder / "datasets"
    datasets.mkdir()
    revised = yaml.safe_load((folder / "dataset.yaml").read_text())
    revised.update(id="fixture-electrolysis-2", version="0.2.0")
    (datasets / "revised.yaml").write_text(yaml.safe_dump(revised, sort_keys=False))
    old = yaml.safe_load((folder / "dataset.yaml").read_text())
    old.update(version="0.1.0", superseded_by={"id": "fixture-electrolysis-2", "version": "0.2.0"})
    (folder / "dataset.yaml").write_text(yaml.safe_dump(old, sort_keys=False))
    out = tmp_path / "out"
    assert build_lci.build(library, out, "v2").errors == []
    db = "cheme-as-code-atlas-v2"
    _stub_background("stub-v2", project, FIXTURE_STUB)
    _drop(db)

    result = install(out / "lci", background="stub-v2")
    assert result.unlinked == [], result.summary()
    assert (result.system_model, result.methodology_version) == ("cutoff", build_lci.METHODOLOGY_VERSION)
    assert "system model: attributional, cut-off (cutoff); methodology" in result.summary()
    # the river water of both electrolysis datasets is linked by its biosphere3 UUID, the H2
    # emissions (no identity) by name and categories
    assert result.biosphere_by_uuid == 4 and result.biosphere_by_name == 4
    # the deprecated dataset is installed, with a pointer
    assert len(result.superseded) == 2 and all("->" in s for s in result.superseded)
    assert "fixture-electrolysis:fixture-electrolysis-2:product:H2" in result.superseded[0]
    assert "deprecated activities" in result.summary()

    node = bd.get_node(database=db, code="fixture-electrolysis:fixture-electrolysis:product:H2")
    flows = [e for e in node.exchanges() if e["type"] == "biosphere" and e.input["name"] == "Water, river"]
    assert len(flows) == 1 and flows[0].input["code"] == "8c75e7ab-8ab8-41e4-b394-c166ff5b050d"
    assert flows[0]["pedigree"] == {
        "reliability": 4, "completeness": 3, "temporal correlation": 1, "geographical correlation": 5, "further technological correlation": 3,
    }
    assert flows[0]["uncertainty type"] == 2
    assert node["atlas superseded by"].endswith(":fixture-electrolysis-2:product:H2")


# --- library utilities (#45): Atlas links, the water resource, the background alternative ----------

UTILITY_STUB = {
    ("market for electricity, medium voltage", "electricity, medium voltage", "kilowatt hour", "DE"): (0.4, 1),
    ("market for water, deionised", "water, deionised", "kilogram", "RoW"): (0.001, 1),
    ("market for natural gas, high pressure", "natural gas, high pressure", "cubic meter", "DE"): (0.3, 1),
    ("treatment of wastewater, average, wastewater treatment", "wastewater, average", "cubic meter", "RoW"): (0.5, -1),
    # the Tier 2 chiller's R-134a make-up and compressor oil, the instrument air's desiccant and its landfill
    ("market for refrigerant R134a", "refrigerant R134a", "kilogram", "GLO"): (10.0, 1),
    ("market for lubricating oil", "lubricating oil", "kilogram", "RER"): (1.0, 1),
    ("market for zeolite, powder", "zeolite, powder", "kilogram", "GLO"): (1.0, 1),
    ("market for inert waste, for final disposal", "inert waste, for final disposal", "kilogram", "RoW"): (0.01, -1),
    # the Tier 2 WWTP's phosphorus precipitant (lci/mappings.yaml ferric-chloride)
    ("market for iron(III) chloride, without water, in 40% solution state", "iron(III) chloride, without water, in 40% solution state", "kilogram", "GLO"): (0.5, 1),
    # the ammonia plants' (ice water, brines; ADR 0049) R-717 make-up (lci/mappings.yaml ammonia)
    ("market for ammonia, anhydrous, liquid", "ammonia, anhydrous, liquid", "kilogram", "RER"): (2.0, 1),
}


def test_utilities_install_link_inside_the_atlas_and_carry_the_water_resource(project, tmp_path: Path) -> None:
    co2 = project
    library = tmp_path / "library"
    for folder in ("chemicals", "lci"):
        shutil.copytree(KIT / folder, library / folder)
    for manifest in sorted((KIT / "processes").glob("utility-*/process.yaml")):
        shutil.copytree(manifest.parent, library / "processes" / manifest.parent.name)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "ut").errors == []
    _stub_background("stub-utilities", co2, UTILITY_STUB)
    _drop("cheme-as-code-atlas-ut")
    db = "cheme-as-code-atlas-ut"

    result = install(out / "lci", background="stub-utilities")
    assert result.unlinked == [], result.summary()
    # boiler, tower, air blowdown/condensate to the WWTP; chiller, ice water, both brines, air heat to the tower;
    # the gas turbine CHP's blowdown to the WWTP once per product (steam, electricity), and nothing links to the CHP
    assert len(result.atlas_links) == 10
    assert not [link for link in result.atlas_links if link.provider_code.startswith("utility-chp-gas:")]
    assert result.biosphere_by_uuid >= 1
    tower_code = "utility-cooling-tower:cooling-tower-evaporative-25-35:product:heat-rejected"
    tower = bd.get_node(database=db, code=tower_code)
    water = [e for e in tower.biosphere() if e.input["name"] == "Water, unspecified natural origin"]
    assert len(water) == 1 and water[0].input["code"] == "831f249e-53f2-49cf-a93c-7cee105f048e"

    def amounts(pid: str) -> dict[str, float]:
        generated = KIT / "processes" / pid / "lca" / "dataset.yaml"  # a Tier 2 utility's
        (path,) = [generated] if generated.is_file() else (KIT / "processes" / pid / "lca" / "datasets").glob("*.yaml")
        return {e["key"]: e["amount"] for e in yaml.safe_load(path.read_text())["exchanges"]}

    t, w = amounts("utility-cooling-tower"), amounts("utility-wwtp")
    # the WWTP's three fossil CO2 flows: the organics' and those of the alkalinity the ferric chloride (#696) and
    # the nitrogen conversion (#124) consume
    wwtp_per_kg = (w["feed:electricity"] * 0.4 + w["feed:ferric-chloride"] * 0.5 + w["emission:CO2"] + w["emission:CO2-alkalinity"] + w["emission:CO2-nitrogen"]) / w["product:wastewater"]
    expected = (t["feed:POWER"] * 0.4 + t["product:BD"] * wwtp_per_kg) / t["product:heat-rejected"]
    assert _score(tower_code, db) == pytest.approx(expected, rel=1e-6)

    # the background alternative: the blowdown goes through the unit proxy to the stub's treatment
    again = install(out / "lci", background="stub-utilities", prefer_atlas=False, overwrite=True)
    assert again.ok and again.atlas_links == [] and again.sign_flipped
    tower_dataset = ("utility-cooling-tower", "cooling-tower-evaporative-25-35")
    assert result.screening_shares[tower_dataset] == 0  # electricity and Atlas treatment
    assert again.screening_shares[tower_dataset] == 1 / 2  # treatment via wastewater-kg
    background = (t["feed:POWER"] * 0.4 + t["product:BD"] * 0.001 * 0.5) / t["product:heat-rejected"]
    assert _score(tower_code, db) == pytest.approx(background, rel=1e-6)

    # the multifunctional file links the same way: the WWTP with prefer_atlas, else the proxy
    _multifunctional()
    from cheme_as_code_lci import install_multifunctional

    mf_db = f"{db}-multifunctional"
    _drop(mf_db)
    mf = install_multifunctional(out / "lci", background="stub-utilities")
    assert mf.ok and len(mf.atlas_links) >= 5, mf.summary()
    assert mf.screening_shares == result.screening_shares
    assert _score(tower_code, mf_db) == pytest.approx(expected, rel=1e-6)
    mf = install_multifunctional(out / "lci", background="stub-utilities", prefer_atlas=False, overwrite=True)
    assert mf.ok and all(link.provider_code.startswith("proxy:") for link in mf.atlas_links), mf.summary()
    assert mf.screening_shares == again.screening_shares
    assert _score(tower_code, mf_db) == pytest.approx(background, rel=1e-6)


# --- unallocated multi-output datasets (multifunctional, process-library#51) --------------------


def _multifunctional():
    if os.environ.get("ATLAS_REQUIRE_BRIGHTWAY"):
        import multifunctional

        return multifunctional
    return pytest.importorskip("multifunctional")


def test_multifunctional_allocated_by_the_build_method_gives_the_workbook_activities(project, tmp_path: Path) -> None:
    """The fixture library: the electrolyser's H2 and O2 (mass allocation), the ammonia process
    that takes the Atlas H2, a treatment link. Allocating the multi-output datasets with each
    process's default strategy (the build's) gives the workbook's activities, code for code."""
    _multifunctional()
    from cheme_as_code_lci import install_multifunctional

    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "mf").errors == []
    _stub_background("stub-mf", project, FIXTURE_STUB)
    for name in ("cheme-as-code-atlas-mf", "cheme-as-code-atlas-mf-multifunctional"):
        _drop(name)
    assert install(out / "lci", background="stub-mf").ok

    report = install_multifunctional(out / "lci", background="stub-mf")
    assert report.ok, report.summary()
    assert len(report.sign_flipped) == 1  # the electrolyser's wastewater, once (not per co-product)
    # the ammonia's hydrogen goes to the market (markets/hydrogen.yaml), which takes the electrolyser's H2
    assert [(l.kind, l.provider_code) for l in report.atlas_links] == [
        ("market", "market:hydrogen:GLO"), ("supply", "fixture-electrolysis:fixture-electrolysis:product:H2"),
    ]
    assert report.chains() == ["Fixture: ammonia synthesis (manifest only) | Ammonia <- market for hydrogen | Hydrogen <- Fixture: water electrolysis | Hydrogen at 30 bar"]
    mf_db = "cheme-as-code-atlas-mf-multifunctional"
    parent = bd.get_node(database=mf_db, code="fixture-electrolysis:fixture-electrolysis")
    assert parent["type"] == "multifunctional" and parent["default_allocation"] == "mass"
    market = bd.get_node(database=mf_db, code="market:hydrogen:GLO")
    assert [e.input["code"] for e in market.technosphere()] == ["fixture-electrolysis:fixture-electrolysis:product:H2"]
    ammonia = bd.get_node(database=mf_db, code="fixture-ammonia:fixture-ammonia-hb:product:ammonia")
    assert (mf_db, "market:hydrogen:GLO") in [e.input.key for e in ammonia.technosphere()]
    for code in ("fixture-electrolysis:fixture-electrolysis:product:H2", "fixture-electrolysis:fixture-electrolysis:product:O2", "market:hydrogen:GLO", "fixture-ammonia:fixture-ammonia-hb:product:ammonia"):
        expected = _score(code, "cheme-as-code-atlas-mf")
        assert expected > 0 and _score(code, mf_db) == pytest.approx(expected, rel=1e-6), code
    allocated = bd.get_node(database=mf_db, code="fixture-electrolysis:fixture-electrolysis:product:H2")
    assert allocated["type"] == "readonly_process" and allocated["mf_parent_key"] == parent.key


def test_multifunctional_asu_reallocates_by_another_property(project, tmp_path: Path) -> None:
    """ASU-1: exergy (the build's method) reproduces the workbook; mass, a property the export
    attaches too, gives other shares and conserves the unallocated total."""
    _multifunctional()
    from cheme_as_code_lci import install_multifunctional

    library = _asu_library(tmp_path)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "mfasu").errors == []
    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    stub = {}
    for entry in mappings["technosphere"].values():
        if "activity" in entry:
            a = entry["activity"]
            stub[(a["name"], a["reference_product"], a["unit"], "FR" if a["location"] == "site" else a["location"])] = (1.0, 1)
    _stub_background("stub-mf-asu", project, stub)
    for name in ("cheme-as-code-atlas-mfasu", "cheme-as-code-atlas-mfasu-multifunctional"):
        _drop(name)
    assert install(out / "lci", background="stub-mf-asu", location="FR").ok
    report = install_multifunctional(out / "lci", background="stub-mf-asu", location="FR")
    assert report.ok, report.summary()

    mf_db = "cheme-as-code-atlas-mfasu-multifunctional"
    dataset = yaml.safe_load((ASU / "dataset.yaml").read_text())
    amounts = {e["key"]: e["amount"] for e in dataset["exchanges"] if e["type"] == "product"}
    codes = {k: f"asu-1:asu-1-500-t-d-gox:{k}" for k in amounts}
    for key, code in codes.items():
        expected = _score(code, "cheme-as-code-atlas-mfasu")
        assert expected > 0 and _score(code, mf_db) == pytest.approx(expected, rel=1e-6), key
    exergy_total = sum(_score(code, mf_db, amounts[k]) for k, code in codes.items())

    parent = bd.get_node(database=mf_db, code="asu-1:asu-1-500-t-d-gox")
    assert parent["default_allocation"] == "exergy"
    parent["default_allocation"] = "mass"
    parent.save()
    bd.Database(mf_db).process()
    per_hour = {k: _score(code, mf_db, amounts[k]) for k, code in codes.items()}
    assert sum(per_hour.values()) == pytest.approx(exergy_total, rel=1e-6)
    assert per_hour["product:GOXP"] / sum(per_hour.values()) == pytest.approx(amounts["product:GOXP"] / sum(amounts.values()), rel=1e-6)
    assert _score(codes["product:GOXP"], mf_db) != pytest.approx(_score(codes["product:GOXP"], "cheme-as-code-atlas-mfasu"), rel=1e-3)


# --- the open background variant (ADR 0052) ----------------------------------------------------


def test_open_variant_installs_without_a_background_and_follows_the_site(project, tmp_path: Path) -> None:
    """The open variant links inside itself and to the biosphere only; grid electricity takes the
    site's version (DE), and the stated fallback (GLO) with a warning where the site has none (FR)."""
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library)
    out = tmp_path / "out"
    report = build_lci.build(library, out, "fxo", commit="fixture", background="open")
    assert report.errors == [] and report.open_gaps == 0
    db = "cheme-as-code-atlas-fxo-open"
    h2, ammonia = "fixture-electrolysis:fixture-electrolysis:product:H2", "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
    share = 41.7 / (41.7 + 333.6)  # mass allocation

    def expected(grid: float) -> tuple[float, float]:
        # per kg H2: water (0.001 kWh each), power, wastewater (0.5 kWh per m3), steel (2 kg CO2/kg); the H2 emission has CF 0
        hydrogen = share / 41.7 * (375.3 * 0.001 * grid + 2293.5 * grid + 0.25 * 0.5 * grid + 0.5 * 2.0)
        return hydrogen, 0.178 * hydrogen + 0.823 * 0.5 * grid + 0.4 * grid  # nitrogen: the proxy's 0.5 kWh per kg

    _drop(db)
    with pytest.raises(ValueError, match="links no background database"):
        install(out / "lci", background="stub-fixture")
    # the stub method is keyed by biosphere3: the open variant's FEDEFL flows are linked back to it (ADR 0060)
    result = install(out / "lci", location="DE", flows="biosphere3")
    assert result.ok, result.summary()
    assert result.screening_shares == {
        ("fixture-ammonia", "fixture-ammonia-hb"): 2 / 3,
        ("fixture-electrolysis", "fixture-electrolysis"): 3 / 4,
    }
    assert result.background == "" and "no background" in result.summary() and result.warnings == []
    assert {l.provider_code for l in result.atlas_links} >= {"open:grid-electricity-mv:DE", "market:hydrogen:GLO", "open:water-deionised"}
    assert _score(h2, db) == pytest.approx(expected(0.4)[0], rel=1e-6)
    assert _score(ammonia, db) == pytest.approx(expected(0.4)[1], rel=1e-6)

    result = install(out / "lci", location="FR", overwrite=True, flows="biosphere3")
    assert result.ok and result.warnings == [
        "open:grid-electricity-mv has no version for the site location FR: GLO is used (none for FR -> EU -> RER: the world (GLO); open background ADR 0052, region hierarchy ADR 0059)"
    ]
    assert _score(h2, db) == pytest.approx(expected(0.5)[0], rel=1e-6)
    assert _score(ammonia, db) == pytest.approx(expected(0.5)[1], rel=1e-6)

    # the unallocated form installs the same way, and gives the workbook's activity by the build's allocation
    from cheme_as_code_lci import install_multifunctional

    _drop(f"{db}-multifunctional")
    unallocated = install_multifunctional(out / "lci", location="FR", flows="biosphere3")
    assert unallocated.ok and unallocated.background == "" and len(unallocated.warnings) == 1, unallocated.summary()
    assert _score(h2, f"{db}-multifunctional") == pytest.approx(expected(0.5)[0], rel=1e-6)

    # the default database still needs its background
    assert build_lci.build(library, tmp_path / "default", "fxo", commit="fixture").errors == []
    with pytest.raises(ValueError, match="links its background by name"):
        install(tmp_path / "default" / "lci", background=None)



def test_install_leaves_out_mapping_gaps_only_when_asked(project, tmp_path: Path) -> None:
    """A database with a mapping gap is refused by default; leave_out_gaps=True writes it without
    the gap's exchange and lists it, as the EcoSpold2 archive and the results table do (ADR 0065)."""
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library, hydrogen=False)  # ammonia's hydrogen feed has no open target
    out = tmp_path / "out"
    report = build_lci.build(library, out, "fxgap", commit="fixture", background="open")
    assert report.errors == [] and report.open_gaps == 1
    db = "cheme-as-code-atlas-fxgap-open"
    ammonia = "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
    _drop(db)

    refused = install(out / "lci", location="DE", flows="biosphere3")
    assert not refused.written and db not in bd.databases and refused.gaps_left_out == []
    result = install(out / "lci", location="DE", flows="biosphere3", leave_out_gaps=True)
    assert result.ok and result.written, result.summary()
    assert len(result.gaps_left_out) == 1 and "feed:hydrogen" in result.gaps_left_out[0]
    assert "mapping gaps left out" in result.summary()
    node = bd.get_node(database=db, code=ammonia)
    assert all(exc.get("atlas key") != "feed:hydrogen" for exc in node.exchanges())
    # without hydrogen: nitrogen (the proxy's 0.5 kWh per kg) and the 0.4 kWh of power, grid DE 0.4
    assert _score(ammonia, db) == pytest.approx(0.823 * 0.5 * 0.4 + 0.4 * 0.4, rel=1e-6)


# --- the open flow list and its method (ADR 0060) -----------------------------------------------


@pytest.fixture
def own_project():
    """The tests below install into projects of their own; afterwards the module's project is
    current again, so the tests after them find its biosphere and method."""
    before = bd.projects.current
    yield
    bd.projects.set_current(before)


AR6 = ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100")
AR6_20 = ("ChemE-as-Code", "IPCC AR6", "climate change", "GWP20")
PM = ("ChemE-as-Code", "TRACI 2.2", "human health particulate air", "PM2.5-eq")
#: the other TRACI 2.2 methods (#1818)
TRACI = [("ChemE-as-Code", "TRACI 2.2", *last) for last in (("acidification air", "SO2-Eq"), ("ozone depletion air", "CFC-11-Eq"), ("photochemical ozone formation air", "O3-Eq"))]
CED = {g: ("ChemE-as-Code", "CED 1.0", "cumulative energy demand", g) for g in ("fossil", "nuclear", "renewable", "total")}
FEDEFL = "fedefl-1.4.0"
#: biosphere3 UUIDs the fixture adds to its open activities: fossil methane, N2O (non-urban air or high
#: stacks), non-fossil methane, non-fossil CO2
CH4_FOSSIL, N2O_HIGH, CH4_BIO, CO2_BIO = (
    "0795345f-c7ae-410c-ad25-1845784c75f5", "afd6d670-bbb0-4625-9730-04088a5b035e", "da1157e2-7593-4dfd-80dd-a3449b37a4d8", "eba59fd6-f37e-41dc-9ca3-c7ea22d602c7",
)


def _ghg_library(tmp_path: Path) -> Path:
    """The open fixture library, its grid (DE) emitting methane and N2O beside CO2 and its steel
    biogenic methane and CO2: a small chain with every kind of factor of the AR6 method."""
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library)
    path = library / "lci" / "open" / "fixture.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for act in data["activities"]:
        more = []
        if (act["id"], act["location"]) == ("grid-electricity-mv", "DE"):
            more = [(CH4_FOSSIL, "Methane, fossil", ["air"], 0.001), (N2O_HIGH, "Dinitrogen monoxide", ["air", "non-urban air or from high stacks"], 0.0001)]
        if act["id"] == "steel":
            more = [(CH4_BIO, "Methane, non-fossil", ["air"], 0.01), (CO2_BIO, "Carbon dioxide, non-fossil", ["air"], 1.0)]
        for uuid, name, categories, amount in more:
            act["emissions"].append({"flow": {"uuid": uuid, "name": name, "categories": categories, "unit": "kilogram"}, "amount": amount, "source": "fixture: synthetic"})
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return library


def _ar6(code: str, database: str, method: tuple = AR6) -> float:
    lca = bc.LCA({bd.get_node(database=database, code=code): 1.0}, method)
    lca.lci()
    lca.lcia()
    return float(lca.score)


def test_open_variant_installs_its_open_flow_list_and_the_ar6_method_without_biosphere3(tmp_path: Path, own_project) -> None:
    """In a project without biosphere3, the open variant creates its FEDEFL flows and the IPCC AR6
    GWP methods, and every elementary exchange links to them; the scores are the hand sums."""
    library = _ghg_library(tmp_path)
    out = tmp_path / "out"
    report = build_lci.build(library, out, "fxg", commit="fixture", background="open")
    assert report.errors == [] and report.open_gaps == 0
    db = "cheme-as-code-atlas-fxg-open"

    bd.projects.set_current("atlas-open-flows-no-biosphere3")
    assert "biosphere3" not in bd.databases
    result = install(out / "lci", location="DE")
    assert result.ok, result.summary()
    assert result.flow_list == "open" and result.biosphere == FEDEFL and result.biosphere_by_name == 0
    assert set(result.methods) == {" | ".join(AR6), " | ".join(AR6_20), " | ".join(PM), *(" | ".join(m) for m in TRACI), *(" | ".join(m) for m in CED.values())}
    assert [d for d in bd.databases if "biosphere" in d] == []
    # every elementary exchange of the database is a FEDEFL flow, by its UUID
    for node in bd.Database(db):
        for exc in node.biosphere():
            assert exc.input["database"] == FEDEFL and exc.input["code"] == exc["atlas flow uuid"]
    river = bd.get_node(database=FEDEFL, name="Water, fresh", categories=("resource", "water", "fresh water body", "river"))
    assert river["unit"] == "kilogram"
    water = next(e for e in bd.get_node(database=db, code="open:water-deionised").biosphere())
    assert water["amount"] == pytest.approx(0.0011 * 1000) and water["atlas biosphere3 factor"] == pytest.approx(0.001)  # m3 -> kg

    # hand sums, IPCC AR6 Table 7.15 and 7.SM.7: CO2 1, CH4 fossil 29.8 (GWP20 82.5), non-fossil 27.0 (79.7),
    # N2O 273, biogenic CO2 0 (the method's convention)
    grid = 0.4 + 0.001 * 29.8 + 0.0001 * 273
    steel = 2.0 + 0.01 * 27.0 + 1.0 * 0
    assert _ar6("open:grid-electricity-mv:DE", db) == pytest.approx(grid, rel=1e-9)
    assert _ar6("open:grid-electricity-mv:DE", db, AR6_20) == pytest.approx(0.4 + 0.001 * 82.5 + 0.0001 * 273, rel=1e-9)
    assert _ar6("open:steel", db) == pytest.approx(steel, rel=1e-9)
    # a chain: deionised water takes 0.001 kWh of the site's grid
    assert _ar6("open:water-deionised", db) == pytest.approx(0.001 * grid, rel=1e-9)
    # the hydrogen plant of the fixture (as test_open_variant_installs_without_a_background_and_follows_the_site)
    share = 41.7 / (41.7 + 333.6)
    h2 = share / 41.7 * (375.3 * 0.001 * grid + 2293.5 * grid + 0.25 * 0.5 * grid + 0.5 * steel)
    assert _ar6("fixture-electrolysis:fixture-electrolysis:product:H2", db) == pytest.approx(h2, rel=1e-6)

    # again: the flows exist, none is added, the methods are rewritten, not doubled
    again = install(out / "lci", location="DE", overwrite=True)
    assert again.ok and again.flows_added == 0
    assert _ar6("open:steel", db) == pytest.approx(steel, rel=1e-9)

    # the unallocated form links to the same flows and gives the same result
    from cheme_as_code_lci import install_multifunctional

    unallocated = install_multifunctional(out / "lci", location="DE")
    assert unallocated.ok and unallocated.flow_list == "open", unallocated.summary()
    assert unallocated.screening_shares == again.screening_shares
    assert _ar6("fixture-electrolysis:fixture-electrolysis:product:H2", f"{db}-multifunctional") == pytest.approx(h2, rel=1e-6)


def test_land_transformation_goes_through_every_export_and_installs_as_a_flow_in_m2(tmp_path: Path, own_project) -> None:
    """ADR 0075: FEDEFL has no transformation flow, so the open variant carries the library's own, in m2, labelled as
    its own list in every file; with flows="biosphere3" it is biosphere3's transformation flow again."""
    import zipfile

    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library)
    path = library / "lci" / "open" / "fixture.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    forest, crop = "0930b6b8-d9c6-4462-966f-ac7495b63bed", "c3f83a91-4888-41a4-add9-fd01678a1e5f"
    steel = next(a for a in data["activities"] if a["id"] == "steel")
    steel["resources"] = [*(steel.get("resources") or []), *(
        {"flow": {"uuid": uuid, "name": name, "categories": ["natural resource", "land"], "unit": "square meter"}, "amount": 0.03, "source": "fixture: synthetic"}
        for uuid, name in ((forest, "Transformation, from forest, unspecified"), (crop, "Transformation, to annual crop")))]
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxl", commit="fixture", background="open").errors == []
    lci, db = out / "lci", "cheme-as-code-atlas-fxl-open"

    package = json.loads((lci / "datapackage.json").read_text(encoding="utf-8"))
    flows = {f["biosphere3"]["uuid"]: f for f in package["elementary_flows"]["flows"]}
    own = flows[forest]["library"]
    assert (own["name"], own["unit"], own["list"]) == ("Land transformation, from forest", "square meter", "atlas-1.0.0") and "fedefl" not in flows[forest]
    assert package["elementary_flows"]["crosswalk"]["library_flows"]["licence"] == "CC-BY-4.0"
    with zipfile.ZipFile(lci / f"{db}-olca-jsonld.zip") as archive:
        flow = json.loads(archive.read(f"flows/{own['uuid']}.json"))
    assert flow["flowType"] == "ELEMENTARY_FLOW" and "atlas-1.0.0" in flow["description"] and "NOT FEDEFL" in flow["description"]
    with zipfile.ZipFile(lci / f"{db}-ecospold2.zip") as archive:
        text = "".join(archive.read(n).decode("utf-8") for n in archive.namelist() if n.endswith(".spold"))
    assert forest in text and "Library flow (atlas-1.0.0, not FEDEFL" in text

    bd.projects.set_current("atlas-land-open")
    assert install(lci, location="DE").ok
    rows = {e.input["name"]: e for e in bd.get_node(database=db, code="open:steel").biosphere() if e.input["unit"] == "square meter"}
    assert set(rows) == {"Land transformation, from forest", "Land transformation, to annual crop"}
    node = rows["Land transformation, from forest"].input
    assert (node["code"], node["type"], node["atlas flow list"], rows[node["name"]]["amount"]) == (own["uuid"], "natural resource", "atlas-1.0.0", 0.03)

    bd.projects.set_current("atlas-land-biosphere3")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    assert install(lci, location="DE", flows="biosphere3").ok
    assert {e.input["code"]: e["amount"] for e in bd.get_node(database=db, code="open:steel").biosphere() if e.input["unit"] == "square meter"} == {forest: 0.03, crop: 0.03}


def test_open_variant_links_biosphere3_on_request_and_the_ar6_method_agrees(tmp_path: Path, own_project) -> None:
    """flows="biosphere3": the same open database on biosphere3 (an ecoinvent user's methods apply);
    the AR6 method written for biosphere3 gives the score of the FEDEFL install."""
    library = _ghg_library(tmp_path)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxb", commit="fixture", background="open").errors == []
    db = "cheme-as-code-atlas-fxb-open"
    bd.projects.set_current("atlas-open-flows-biosphere3")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    result = install(out / "lci", location="DE", flows="biosphere3")
    assert result.ok and result.flow_list == "biosphere3" and result.biosphere == "biosphere3", result.summary()
    assert FEDEFL not in bd.databases
    water = next(e for e in bd.get_node(database=db, code="open:water-deionised").biosphere())
    assert (water.input["database"], water.input["name"], water["amount"]) == ("biosphere3", "Water, river", pytest.approx(0.0011))
    n2o = next(e for e in bd.get_node(database=db, code="open:grid-electricity-mv:DE").biosphere() if e.input["code"] == N2O_HIGH)
    assert n2o["amount"] == pytest.approx(0.0001)
    assert _ar6("open:grid-electricity-mv:DE", db) == pytest.approx(0.4 + 0.001 * 29.8 + 0.0001 * 273, rel=1e-9)
    assert _ar6("open:steel", db) == pytest.approx(2.0 + 0.01 * 27.0, rel=1e-9)

    # the default database names biosphere3 already and cannot take the open flow list
    assert build_lci.build(library, tmp_path / "default", "fxb", commit="fixture").errors == []
    with pytest.raises(ValueError, match="names biosphere3 flows"):
        install(tmp_path / "default" / "lci", background="x", flows="open")


def test_the_cumulative_energy_demand_is_installed_and_gives_the_hand_sums(tmp_path: Path, own_project) -> None:
    """ADR 0074: every energy resource on the fixture's grid and steel, the groups and their total by hand, the
    same on FEDEFL flows, on biosphere3 flows and in the openLCA package, also through a chain."""
    import export_formats
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    _open_library(library)
    spec = yaml.safe_load((KIT / "lci/open/sources/category-factors.yaml").read_text(encoding="utf-8"))["flows"]
    amounts = {
        "grid-electricity-mv": {"coal-hard": 0.1, "coal-brown": 0.2, "gas": 0.03, "oil": 0.01, "uranium": 1.0e-5, "hydro": 0.5, "wind": 0.6, "solar": 0.7, "geothermal": 0.8, "biomass": 2.0},
        "steel": {"biomass": 16.34, "water-river": 1.0},  # water has no energy
    }
    path = library / "lci" / "open" / "fixture.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    for act in data["activities"]:
        if act["id"] == "steel" or (act["id"], act["location"]) == ("grid-electricity-mv", "DE"):
            act.setdefault("resources", []).extend(
                {"flow": {k: spec[key][k] for k in ("uuid", "name", "categories", "unit")}, "amount": amount, "source": "fixture: synthetic"} for key, amount in amounts[act["id"]].items()
            )
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxe", commit="fixture", background="open").errors == []
    db = "cheme-as-code-atlas-fxe-open"

    # by hand, MJ: IPCC 2006 net calorific values of coal, lignite and crude oil, the gas of DESNZ, 500000 MJ per kg of uranium
    grid = {"fossil": 0.1 * 25.8 + 0.2 * 11.9 + 0.03 * 36.116 + 0.01 * 42.3, "nuclear": 5.0, "renewable": 0.5 + 0.6 + 0.7 + 0.8 + 2.0}
    grid["total"] = sum(grid.values())
    steel = {"fossil": 0.0, "nuclear": 0.0, "renewable": 16.34, "total": 16.34}  # 1 kg of biomass
    expected = {("open:grid-electricity-mv:DE", g): v for g, v in grid.items()} | {("open:steel", g): v for g, v in steel.items()}
    expected |= {("open:water-deionised", g): 0.001 * v for g, v in grid.items()}  # 0.001 kWh of the grid

    for project, flows in (("atlas-open-ced", "open"), ("atlas-open-flows-biosphere3", "biosphere3")):
        bd.projects.set_current(project)
        if flows == "biosphere3" and "biosphere3" not in bd.databases:
            bi.create_default_biosphere3()
        result = install(out / "lci", location="DE", flows=flows)
        assert result.ok and {" | ".join(m) for m in CED.values()} <= set(result.methods), result.summary()
        assert all(bd.methods[m]["unit"] == "MJ" for m in CED.values())
        for (code, group), value in expected.items():
            assert _ar6(code, db, CED[group]) == pytest.approx(value, rel=1e-5, abs=1e-12), (flows, code, group)
        [biomass] = [e for e in bd.get_node(database=db, code="open:steel").biosphere() if "iomass" in e.input["name"]]
        assert (biomass["amount"], biomass.input["unit"]) == ((pytest.approx(1.0, rel=1e-5), "kilogram") if flows == "open" else (pytest.approx(16.34), "megajoule"))

    for group in CED:
        found = _jsonld_scores(out / "lci" / f"{db}-olca-jsonld.zip", export_formats.atlas_uuid("impact category", "cumulative-energy-demand", f"ced{group}"))
        for (code, g), value in expected.items():
            if g == group:
                assert found[export_formats.atlas_uuid("flow", code)] == pytest.approx(value, rel=1e-5, abs=1e-12), (code, group)


def _jsonld_scores(path: Path, category: str) -> dict[str, float]:
    """Our own calculation over the openLCA JSON-LD package alone (ADR 0064): every product of a
    process allocated by its default allocation factors, inputs linked to their default providers,
    the impact category's factors on the package's elementary flows; one linear solve. Returns the
    score per Atlas product flow id."""
    import json
    import zipfile

    import numpy as np

    with zipfile.ZipFile(path) as package:
        entities = {n: json.loads(package.read(n)) for n in package.namelist()}
    flows = {d["@id"]: d for n, d in entities.items() if n.startswith("flows/")}
    factors = {f["flow"]["@id"]: f["value"] for f in entities[f"lcia_categories/{category}.json"]["impactFactors"]}
    nodes = {}
    for name, process in entities.items():
        if name.startswith("processes/"):
            products = [e for e in process["exchanges"] if not e.get("isInput") and flows[e["flow"]["@id"]]["flowType"] == "PRODUCT_FLOW"]
            for product in products:
                nodes[(process["@id"], product["flow"]["@id"])] = (process, product, products)
    index = {key: i for i, key in enumerate(sorted(nodes))}
    matrix, direct = np.eye(len(index)), np.zeros(len(index))
    for key, (process, product, products) in nodes.items():
        given = {f.get("exchange", {}).get("internalId"): f["value"] for f in process.get("allocationFactors", [])
                 if f["allocationType"] == process.get("defaultAllocationMethod") and f["product"]["@id"] == product["flow"]["@id"]}
        for exchange in process["exchanges"]:
            if exchange in products:
                continue
            share = given.get(exchange["internalId"], given.get(None, 1.0)) if len(products) > 1 else 1.0
            amount = exchange["amount"] * share / product["amount"]
            if flows[exchange["flow"]["@id"]]["flowType"] == "ELEMENTARY_FLOW":
                if exchange["flow"]["@id"] in factors:
                    # an emission is an output, a resource an input; openLCA counts both as positive
                    assert bool(exchange.get("isInput")) == flows[exchange["flow"]["@id"]]["category"].startswith("Elementary flows/resource")
                    direct[index[key]] += factors[exchange["flow"]["@id"]] * amount
            elif exchange.get("defaultProvider"):
                matrix[index[(exchange["defaultProvider"]["@id"], exchange["flow"]["@id"])], index[key]] -= amount
    found = np.linalg.solve(matrix.T, direct)
    return {flow: float(found[index[(pid, flow)]]) for pid, flow in nodes}


def test_open_results_jsonld_and_ecospold2_agree_with_brightway(tmp_path: Path, own_project) -> None:
    """One chain, four paths (ADR 0064-0066): the open workbook installed with install() and
    computed by bw2calc; the build's results table (lci-results.csv); our own solve over the openLCA
    JSON-LD package and its AR6 method; and the EcoSpold2 archive imported with bw2io's
    SingleOutputEcospold2Importer into a project with biosphere3, linked completely, with the AR6
    method written for biosphere3. Every activity's GWP100 and GWP20 agree."""
    import zipfile

    import export_ecospold2
    import export_formats
    from bw2io.utils import es2_activity_hash
    from cheme_as_code_lci import flows as fl

    library = _ghg_library(tmp_path)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxr", commit="fixture", background="open").errors == []
    db = "cheme-as-code-atlas-fxr-open"
    lci = out / "lci"
    bd.projects.set_current("atlas-open-results")
    assert install(lci).ok
    rows = {(r["code"], r["indicator"]): r for r in csv.DictReader((lci / f"{db}-lcia-results.csv").open(encoding="utf-8-sig"))}
    codes = sorted({code for code, _ in rows})
    assert codes == sorted(node["code"] for node in bd.Database(db))
    brightway = {}
    for code in codes:
        for method in (AR6, AR6_20):
            brightway[(code, method[-1])] = _ar6(code, db, method)
            assert float(rows[(code, f"IPCC AR6 {method[-1]}")]["value"]) == pytest.approx(brightway[(code, method[-1])], rel=1e-7, abs=1e-12), (code, method)
    assert brightway[("open:grid-electricity-mv:DE", "GWP100")] == pytest.approx(0.4 + 0.001 * 29.8 + 0.0001 * 273, rel=1e-9)

    jsonld = lci / f"{db}-olca-jsonld.zip"
    for indicator in ("GWP100", "GWP20"):
        found = _jsonld_scores(jsonld, export_formats.atlas_uuid("impact category", "ipcc-ar6-gwp", indicator.lower()))
        for code in codes:
            assert found[export_formats.atlas_uuid("flow", code)] == pytest.approx(brightway[(code, indicator)], rel=1e-9, abs=1e-12), (code, indicator)

    bd.projects.set_current("atlas-open-ecospold2")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    folder = tmp_path / "ecospold2"
    with zipfile.ZipFile(lci / f"{db}-ecospold2.zip") as archive:
        archive.extractall(folder)
    importer = bi.SingleOutputEcospold2Importer(str(folder / "datasets"), "atlas-ecospold2", use_mp=False)
    importer.apply_strategies()
    assert importer.statistics()[2:] == (0, 0)  # every exchange linked: inside the archive, or to biosphere3
    importer.write_database()
    assert fl.write_methods(bd, "biosphere3", "biosphere3", fl.read_workbook_tables(lci / f"{db}.xlsx"))
    workbook = {node["code"]: node for node in bd.Database("atlas-ecospold2")}
    assert len(workbook) == len(codes)
    rows_by_code = {code: rows[(code, "IPCC AR6 GWP100")] for code in codes}
    for code in codes:
        row = rows_by_code[code]
        key = es2_activity_hash(export_ecospold2.activity_id("cutoff-open", code), export_ecospold2.product_id(row["reference product"], row["unit"]))
        for method in (AR6, AR6_20):
            assert _ar6(key, "atlas-ecospold2", method) == pytest.approx(brightway[(code, method[-1])], rel=1e-9, abs=1e-12), (code, method)


def test_plain_bw2io_silently_drops_the_default_archives_unlinked_background_inputs(tmp_path: Path, own_project) -> None:
    """The reason the docs and the archive's README say not to import the default variant with plain
    bw2io: its background inputs have no activityLinkId; bw2io deletes them and reports 0 unlinked."""
    import xml.etree.ElementTree as ET
    import zipfile

    import export_ecospold2

    library = _ghg_library(tmp_path)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxr", commit="fixture").errors == []
    archive = out / "lci" / "cheme-as-code-atlas-fxr-ecospold2.zip"
    folder = tmp_path / "ecospold2"
    with zipfile.ZipFile(archive) as z:
        z.extractall(folder)
        assert "NOT LINKED" in z.read("README.txt").decode()
    ns = {"es": export_ecospold2.NS}
    exchanges = [e for f in (folder / "datasets").glob("*.spold") for e in ET.parse(f).iterfind(".//es:intermediateExchange", ns) if e.findtext("es:inputGroup", namespaces=ns) == "5"]
    unlinked = [e for e in exchanges if e.get("activityLinkId") is None]
    assert unlinked  # background inputs by name
    bd.projects.set_current("atlas-default-plain-bw2io")
    if "biosphere3" not in bd.databases:
        bi.create_default_biosphere3()
    importer = bi.SingleOutputEcospold2Importer(str(folder / "datasets"), "atlas-default-plain", use_mp=False)
    importer.apply_strategies()
    assert importer.statistics()[2:] == (0, 0)  # reported fully linked ...
    importer.write_database()
    kept = sum(1 for node in bd.Database("atlas-default-plain") for e in node.technosphere())
    assert kept == len(exchanges) - len(unlinked)  # ... because the unlinked inputs are gone


# --- a market route without an Atlas process (ADR 0047, ADR 0059) --------------------------------

ROUTE_MARKET = """\
schema: cheme-as-code/markets/v1
markets:
  - product: hydrogen
    region: GLO
    layer: production-mix
    consumption: {equals_production: true, reason: "fixture: a world market"}
    statistic: {basis: production, year: 2025}
    suppliers:
      - process: fixture-electrolysis
        technology: electrolysis
        share: {value: 0.75, status: cited, source: "fixture: a synthetic statistic", url: "https://example.org/fixture-statistic", locator: "table 1", accessed: "2026-12-12"}
      - technology: coal-gasification
        gap: "fixture: no Atlas process of the route"
        share: {value: 0.25, status: cited, source: "fixture: a synthetic statistic", url: "https://example.org/fixture-statistic", locator: "table 1", accessed: "2026-12-12"}
    distribution:
      - {mode: pipeline, distance: {value: 0, unit: km, status: assumed, source: "fixture: on site"}}
"""


def test_a_market_route_without_an_atlas_process_takes_its_stand_in_or_is_left_out(project, tmp_path: Path) -> None:
    """The default variant links the route to the build's stand-in, the product's background market
    (an estimate); the open variant, whose profile counts the route a gap of the market, installs
    with the route left out (a cut-off, not renormalised). Either way the workbook installs."""
    from test_build_lci import _open_library

    library = tmp_path / "library"
    shutil.copytree(FIXTURES / "library", library)
    (library / "markets" / "hydrogen.yaml").write_text(ROUTE_MARKET, encoding="utf-8")
    share = 41.7 / (41.7 + 333.6)  # mass allocation
    h2 = share / 41.7 * (375.3 * 0.001 + 2293.5 * 0.4 + 0.25 * 0.5 + 0.5 * 2.0)

    assert build_lci.build(library, tmp_path / "default", "fxr", commit="fixture").errors == []
    _stub_background("stub-fixture", project, FIXTURE_STUB)
    _drop("cheme-as-code-atlas-fxr")
    result = install(tmp_path / "default" / "lci", background="stub-fixture")
    assert result.ok, result.summary()
    assert result.route_gaps == [] and result.route_stand_ins == [
        "market for hydrogen | Hydrogen: route:coal-gasification (0.25 kilogram) <- market for hydrogen, gaseous | hydrogen, gaseous [GLO]"
    ]
    assert "1 linked to the build's background stand-in" in result.summary()
    assert _score("market:hydrogen:GLO", "cheme-as-code-atlas-fxr") == pytest.approx(0.75 * h2 + 0.25 * 10.0, rel=1e-6)

    _open_library(library)
    assert build_lci.build(library, tmp_path / "open", "fxr", commit="fixture", background="open").errors == []
    db = "cheme-as-code-atlas-fxr-open"
    _drop(db)
    result = install(tmp_path / "open" / "lci", location="DE", flows="biosphere3")  # scored with the biosphere3 test method (ADR 0060)
    assert result.ok, result.summary()
    assert result.route_stand_ins == [] and result.route_gaps == [
        "market for hydrogen | Hydrogen: route:coal-gasification (0.25 kilogram): unlinked, no Atlas process of the route coal-gasification: fixture: no Atlas process of the route"
    ]
    assert "1 left out (a cut-off" in result.summary()
    h2_open = share / 41.7 * (375.3 * 0.001 * 0.4 + 2293.5 * 0.4 + 0.25 * 0.5 * 0.4 + 0.5 * 2.0)  # the open fixture's water and wastewater
    assert _score("market:hydrogen:GLO", db) == pytest.approx(0.75 * h2_open, rel=1e-6)

    from cheme_as_code_lci import install_multifunctional  # the unallocated form, the same way

    _drop(f"{db}-multifunctional")
    unallocated = install_multifunctional(tmp_path / "open" / "lci", location="DE")
    assert unallocated.ok and len(unallocated.route_gaps) == 1, unallocated.summary()


def test_the_summary_of_a_large_chain_is_bounded(project) -> None:
    """A whole library has millions of supply-chain paths: chains() stops at its limit and the
    summary gives one line per top activity instead of every path (it ran out of memory before)."""
    from cheme_as_code_lci.install import CHAIN_LINES, AtlasLink, InstallReport

    report = InstallReport("db", "", "", "biosphere3", "GLO", True, True)
    # 20 layers of 3 activities, each taking all 3 of the layer below: 3**20 paths from each top
    for layer in range(20):
        for a in range(3):
            for b in range(3):
                report.atlas_links.append(AtlasLink(f"L{layer}A{a}", f"{layer}:{a}", "feed:X", f"L{layer + 1}A{b}", f"{layer + 1}:{b}", "plant", ""))
    assert len(report.chains(limit=50)) == 50
    assert report.chain_summary() == [{"activity": f"L0A{a}", "code": f"0:{a}", "inputs": 3, "reached": 60, "levels": 20} for a in range(3)]
    summary = report.summary()
    assert f"more than {CHAIN_LINES} paths" in summary and "L0A1: 3 inputs, reaches 60, 20 levels" in summary


# --- regional supply chains (#1752, ADR 0059) --------------------------------------------------


def test_a_chain_installed_for_a_region_links_its_markets_and_reports_each_fallback(project, tmp_path: Path) -> None:
    """The acceptance test of #1752 on the fixture chain (test_regions.chain_library): nitric acid
    <- ammonia (markets of CN and GLO) <- hydrogen (markets of RAS and GLO) <- the electrolyser,
    and hydrogen pinned to the electrolyser. Installed for CN, the ammonia links CN's market, the
    ammonia plant's hydrogen falls back to RAS (CN's region), and the pinned hydrogen yields to
    that RAS market ("pin yielded to market"); each link names the region requested and used.
    Without a location the build's links stay, pin included; installed for DE all fall back to
    GLO. A pin its override fixes (regional.fixed) keeps its plant in every region."""
    from test_regions import H2, NH3, NITRIC, chain_library

    co2 = project
    library = chain_library(tmp_path)
    out = tmp_path / "out"
    assert build_lci.build(library, out, "fxr", commit="fixture").errors == []
    stub = {**FIXTURE_STUB, ("market for electricity, medium voltage", "electricity, medium voltage", "kilowatt hour", "CN"): (0.6, 1),
            ("market for ammonia, anhydrous, liquid", "ammonia, anhydrous, liquid", "kilogram", "GLO"): (2.0, 1)}
    _stub_background("stub-regional", co2, stub)
    db = "cheme-as-code-atlas-fxr"
    _drop(db)

    result = install(out / "lci", background="stub-regional", location="CN")
    assert result.ok, result.summary()
    links = {(l.consumer_code, l.key): l for l in result.atlas_links}
    ammonia, hydrogen, pinned = links[(NITRIC, "feed:ammonia")], links[(NH3, "feed:hydrogen")], links[(NITRIC, "feed:hydrogen")]
    assert (ammonia.provider_code, ammonia.requested, ammonia.used, ammonia.fallback, ammonia.regional) == ("market:ammonia:CN", "CN", "CN", "", "regional")
    assert (hydrogen.provider_code, hydrogen.used, hydrogen.fallback, hydrogen.regional) == ("market:hydrogen:RAS", "RAS", "none for CN: its region RAS", "fallback")
    assert (pinned.provider_code, pinned.kind, pinned.regional, pinned.note) == ("market:hydrogen:RAS", "market", "fallback", f"pin yielded to market (pinned to {H2})")
    # the database: the nitric acid takes CN's ammonia market and RAS hydrogen; the ammonia plant takes RAS hydrogen
    node = bd.get_node(database=db, code=NITRIC)
    assert {e.input["code"] for e in node.technosphere()} >= {"market:ammonia:CN", "market:hydrogen:RAS"}
    assert "market:hydrogen:RAS" in {e.input["code"] for e in bd.get_node(database=db, code=NH3).technosphere()}
    # the chain-level check of the nitric acid: its inputs, and everything the Atlas supplies it, down the chain
    chain = result.regional(NITRIC)
    assert (chain["inputs"], chain["regional"], chain["fallback"], chain["plant"]) == (3, 1, 2, 0)
    assert chain["share_regional"] == pytest.approx(1 / 3) and chain["location"] == "CN"
    assert "Fixture: ammonia synthesis (manifest only) | Ammonia <- market for hydrogen | Hydrogen (feed:hydrogen): CN -> RAS: none for CN: its region RAS" in chain["fallbacks"]
    assert chain["yielded"] == [f"Fixture: nitric acid (manifest only) | Nitric acid (feed:hydrogen): pin yielded to market (pinned to {H2}), now market:hydrogen:RAS"]
    assert chain["bypassed"] == []
    summary = result.summary()
    assert "every Atlas input installed for CN" in summary and "FALLBACK: none for CN: its region RAS" in summary and "pin yielded to market" in summary

    # without a location: the build's links (each activity at its own location, GLO here); the pin stays
    result = install(out / "lci", background="stub-regional", overwrite=True)
    assert result.ok and not result.relocated
    links = {(l.consumer_code, l.key): l for l in result.atlas_links}
    assert (links[(NITRIC, "feed:ammonia")].provider_code, links[(NITRIC, "feed:ammonia")].regional) == ("market:ammonia:GLO", "regional")
    assert (links[(NITRIC, "feed:hydrogen")].provider_code, links[(NITRIC, "feed:hydrogen")].kind) == (H2, "pinned")
    assert "the build links" in result.summary()

    # installed for DE: no market of DE, EU or RER: all three fall back to GLO, with their reasons
    result = install(out / "lci", background="stub-regional", location="DE", overwrite=True)
    assert result.ok
    chain = result.regional(NITRIC)
    assert (chain["regional"], chain["fallback"], chain["plant"]) == (0, 3, 0)
    assert all(text.endswith("none for DE -> EU -> RER: the world (GLO)") for text in chain["fallbacks"])

    # the unallocated form relocates the same way
    from cheme_as_code_lci import install_multifunctional

    _drop(f"{db}-multifunctional")
    unallocated = install_multifunctional(out / "lci", background="stub-regional", location="CN")
    assert unallocated.ok, unallocated.summary()
    links = {(l.key, l.provider_code) for l in unallocated.atlas_links if l.regional}
    assert {("feed:ammonia", "market:ammonia:CN"), ("feed:hydrogen", "market:hydrogen:RAS")} <= links
    assert H2 not in {code for _, code in links} and unallocated.regional()["fallback"] == 2

    # a pin fixed by its override (regional.fixed, a technical reason) keeps its plant in every region
    mappings = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(mappings.read_text(encoding="utf-8"))
    data["exchanges"] = {"fixture-nitric/feed:hydrogen": {"regional": {"fixed": "fixture: the electrolyser's 30 bar hydrogen, a grade the market does not deliver"}, "source": "fixture"}}
    mappings.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    assert build_lci.build(library, out, "fxr", commit="fixture").errors == []
    result = install(out / "lci", background="stub-regional", location="CN", overwrite=True)
    pinned = next(l for l in result.atlas_links if (l.consumer_code, l.key) == (NITRIC, "feed:hydrogen"))
    assert (pinned.provider_code, pinned.kind, pinned.regional) == (H2, "pinned", "plant")
    assert pinned.note == "pin fixed in every region: fixture: the electrolyser's 30 bar hydrogen, a grade the market does not deliver"
    assert result.regional(NITRIC)["bypassed"][0].endswith("not taken: market:hydrogen:RAS (pin fixed in every region: fixture: the electrolyser's 30 bar hydrogen, a grade the market does not deliver)")


def test_a_site_input_the_background_lacks_falls_back_up_the_hierarchy(project, tmp_path: Path) -> None:
    """Grid electricity follows the site; a background without the site's country takes the
    first region up the hierarchy that it has (ADR 0059), with a warning; with none it stays
    unlinked and nothing is written, as before."""
    co2 = project
    out = tmp_path / "out"
    assert build_lci.build(FIXTURES / "library", out, "fxs").errors == []
    stub = {**FIXTURE_STUB, ("market for electricity, medium voltage", "electricity, medium voltage", "kilowatt hour", "RER"): (0.3, 1)}
    _stub_background("stub-sites", co2, stub)
    _drop("cheme-as-code-atlas-fxs")
    result = install(out / "lci", background="stub-sites", location="FR")
    assert result.ok, result.summary()
    assert "stub-sites: market for electricity, medium voltage has no activity for the site location FR: RER is used (none for FR -> EU: its region RER; region hierarchy, ADR 0059)" in result.warnings
    result = install(out / "lci", background="stub-sites", location="CN", overwrite=True)
    assert not result.written and {u["location"] for u in result.unlinked} == {"CN"}
