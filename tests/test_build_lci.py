"""LCI builder without Brightway: workbook layout, determinism, allocation, linking, errors."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
openpyxl = pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
LIBRARY = FIXTURES / "library"
ASU = FIXTURES / "asu-lca"
DB = "cheme-as-code-atlas-0.1.0"
H2 = "fixture-electrolysis:fixture-electrolysis:product:H2"
NH3 = "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
H2_MARKET = "market:hydrogen:GLO"


def _json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture
def library(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(LIBRARY, copy)
    return copy


def _build(library: Path, out: Path, version: str = "0.1.0") -> build_lci.Report:
    return build_lci.build(library, out, version, commit="fixture")


def _activities(xlsx: Path) -> dict[str, dict]:
    """Read the workbook the way bw2io's ExcelImporter does (sections by their first cell)."""
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    found: dict[str, dict] = {}
    for ws in wb:
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        if rows and rows[0][0] == "skip":
            continue
        current = None
        columns = None
        for row in rows:
            first = row[0] if row else None
            if first == "Activity":
                current = {"name": row[1], "meta": {}, "exchanges": []}
                columns = None
            elif current is None or first is None:
                continue
            elif first == "Exchanges":
                columns = []
            elif columns == []:
                columns = [c for c in row if c is not None]
            elif columns:
                current["exchanges"].append({c: v for c, v in zip(columns, row) if v is not None})
            else:
                current["meta"][first] = row[1]
                if first == "code":
                    found[row[1]] = current
    return found


def _exchange(activity: dict, key: str) -> dict:
    return next(e for e in activity["exchanges"] if e.get("atlas key") == key)


# --- output contract -----------------------------------------------------------------------


def test_fixture_build_writes_workbook_datapackage_and_index(library: Path, tmp_path: Path) -> None:
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [] and report.warnings == []
    assert sorted(p.name for p in (out / "lci").iterdir()) == sorted([f"{DB}.xlsx", f"{DB}-olca-jsonld.zip", f"{DB}-multifunctional.json", f"{DB}-ecospold2.zip", "datapackage.json", "benchmarks.json", "gaps.json", "index.json"])

    index = _json(out / "lci" / "index.json")
    assert index["version"] == "0.1.0" and index["database"] == DB and index["library_commit"] == "fixture"
    for entry in index["files"]:
        data = (out / entry["path"]).read_bytes()
        assert entry["bytes"] == len(data) and entry["sha256"] == hashlib.sha256(data).hexdigest()
    assert sorted(index["processes"]) == ["fixture-ammonia", "fixture-electrolysis"]
    assert [a["code"] for a in index["processes"]["fixture-electrolysis"]] == [H2, H2.replace(":H2", ":O2")]
    assert any("placeholders" in c and c.startswith("fixture-electrolysis") for c in index["caveats"])

    package = _json(out / "lci" / "datapackage.json")
    electrolysis = next(p for p in package["processes"] if p["id"] == "fixture-electrolysis")
    assert electrolysis["maturity"] == "concept" and electrolysis["factors_status"] == "placeholder"
    assert electrolysis["allocation"] == {"method": "mass", "source": "study", "rule": "mass"}
    assert electrolysis["functional_unit"] == {"product": "H2", "amount": 1, "unit": "kg"}
    assert electrolysis["datasets"][0]["data_status"] == {"given": 0, "calculated": 1, "assumed": 8}
    ammonia = next(p for p in package["processes"] if p["id"] == "fixture-ammonia")
    assert ammonia["allocation"] == {"method": "mass", "source": "default", "rule": "single-output"} and ammonia["functional_unit"] is None
    assert ammonia["datasets"][0]["path"] == "processes/fixture-ammonia/lca/datasets/ammonia.yaml"


def test_two_builds_are_byte_identical(library: Path, tmp_path: Path) -> None:
    _build(library, tmp_path / "a")
    _build(library, tmp_path / "b")
    names = sorted(p.name for p in (tmp_path / "a" / "lci").iterdir())
    for name in names:
        assert (tmp_path / "a" / "lci" / name).read_bytes() == (tmp_path / "b" / "lci" / name).read_bytes(), name


def test_workbook_follows_the_bw2io_excel_layout(library: Path, tmp_path: Path) -> None:
    _build(library, tmp_path / "out")
    xlsx = tmp_path / "out" / "lci" / f"{DB}.xlsx"
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    assert wb.sheetnames[0] == "about" and next(wb["about"].iter_rows(values_only=True))[0] == "skip"
    first_cells = [r[0] for ws in wb for r in ws.iter_rows(values_only=True) if r and r[0]]
    assert first_cells.count("Database") == 1
    assert next(wb["database"].iter_rows(values_only=True))[:2] == ("Database", DB)
    assert wb.properties.created.year == 2000 and wb.properties.modified.year == 2000

    activities = _activities(xlsx)
    assert sorted(activities) == sorted([H2, H2.replace(":H2", ":O2"), NH3, H2_MARKET])
    assert "markets" in wb.sheetnames
    for activity in activities.values():
        production = [e for e in activity["exchanges"] if e["type"] == "production"]
        assert len(production) == 1 and production[0]["amount"] == 1
        assert production[0]["name"] == activity["name"]
        assert production[0]["reference product"] == activity["meta"]["reference product"]
        assert set().union(*activity["exchanges"]) <= set(build_lci.EXCHANGE_COLUMNS)
        assert ("Allocation:" if "atlas process" in activity["meta"] else "production mix") in activity["meta"]["comment"]


def test_amounts_are_allocated_per_unit_of_each_product(library: Path, tmp_path: Path) -> None:
    _build(library, tmp_path / "out")
    activities = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")
    share = 41.7 / (41.7 + 333.6)
    h2 = activities[H2]
    power = _exchange(h2, "feed:POWER")
    assert power["amount"] == pytest.approx(2293.5 * share / 41.7, rel=1e-11)
    assert power["unit"] == "kilowatt hour" and power["location"] == "DE" and power["atlas location rule"] == "site"
    emission = _exchange(h2, "emission:H2")
    assert emission["type"] == "biosphere" and emission["categories"] == "air" and "database" not in emission
    steel = _exchange(h2, "construction:steel")  # lognormal gsd2 1.21 -> scale ln(1.21)/2
    assert steel["uncertainty type"] == 2 and steel["scale"] == pytest.approx(0.0953101798, rel=1e-9)
    assert not any(e.get("atlas key") == "emission:H2O" for e in h2["exchanges"])  # pass-through
    assert "emission:H2O (pass-through" in h2["meta"]["comment"]
    o2 = activities[H2.replace(":H2", ":O2")]
    assert _exchange(o2, "feed:POWER")["amount"] == pytest.approx(power["amount"])  # mass: same per kg


def test_inputs_made_by_another_atlas_process_name_its_market_and_plant(library: Path, tmp_path: Path) -> None:
    _build(library, tmp_path / "out")
    hydrogen = _exchange(_activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[NH3], "feed:hydrogen")
    assert hydrogen["name"] == "market for hydrogen, gaseous"  # background by default
    # prefer_atlas: the market of the product (markets/hydrogen.yaml), the plant beside it for pinning
    assert (hydrogen["atlas activity"], hydrogen["atlas reference product"], hydrogen["atlas location"]) == ("market for hydrogen", "Hydrogen", "GLO")
    assert hydrogen["atlas code"] == H2_MARKET and hydrogen["atlas link"] == "market"
    assert hydrogen["atlas check"].startswith("compatible: grade the input names hydrogen only")
    assert (hydrogen["atlas plant activity"], hydrogen["atlas plant reference product"], hydrogen["atlas plant code"]) == ("Fixture: water electrolysis", "Hydrogen at 30 bar", H2)
    assert "boundary plant gate (pinned)" in hydrogen["atlas plant check"]
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    assert [(link["consumer"], link["provider"], link["kind"]) for link in package["atlas_links"]] == [(H2_MARKET, H2, "supply"), (NH3, H2_MARKET, "market")]


# --- ASU-1 (real dataset, staged mappings) ----------------------------------------------------


def test_asu_exports_four_exergy_allocated_activities(tmp_path: Path) -> None:
    library = tmp_path / "library"
    (library / "processes" / "asu-1" / "lca").mkdir(parents=True)
    (library / "chemicals").mkdir()
    shutil.copy(KIT / "processes" / "asu-1" / "process.yaml", library / "processes" / "asu-1")
    shutil.copy(KIT / "processes" / "asu-1" / "lca" / "mappings.yaml", library / "processes" / "asu-1" / "lca")  # its own overrides
    shutil.copy(KIT / "chemicals" / "chemicals.yaml", library / "chemicals")
    for name in ("dataset.yaml", "lca.yaml", "factors.yaml"):
        shutil.copy(ASU / name, library / "processes" / "asu-1" / "lca")
    report = _build(library, tmp_path / "out")
    assert report.errors == []
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    asu = package["processes"][0]
    # the database's rule (lci/mappings.yaml allocation): exergy, hierarchy step 2a, as the study
    assert asu["allocation"] == {"method": "exergy", "source": "mappings", "rule": "physical-exergy"}
    assert asu["datasets"][0]["allocation"]["follows_hierarchy"] is True
    assert asu["datasets"][0]["allocation"]["shares"]["product:GOXP"] == pytest.approx(0.701, abs=5e-4)
    # the four products are distinct registry grades (chemicals.yaml flow_grades), named by them
    assert [a["reference_product"] for a in asu["activities"]] == [
        "Oxygen, gaseous, >= 99.5 mol%, 30 barg", "Nitrogen, gaseous, <= 10 ppm O2, 8 barg", "Oxygen, liquid", "Nitrogen, liquid"
    ]
    assert [(a["chemical"], a["grade"]) for a in asu["activities"]] == [
        ("oxygen", "gox-30barg-99.5"), ("nitrogen", "gan-8barg-10ppm"), ("oxygen", "lox"), ("nitrogen", "lin")
    ]
    # the study's exergies agree with the registry grades' within 2 %, except LIN (a stated reason)
    checks = {c["key"]: c["status"] for c in asu["datasets"][0]["property_checks"]}
    assert checks == {"product:GOXP": "match", "product:GANP": "match", "product:LOX": "match", "product:LIN": "overridden"}
    assert sorted(p["code"] for p in package["proxies"]) == [  # no credit proxies under cut-off
        "proxy:cooling-water", "proxy:fitting", "proxy:grating", "proxy:insulation", "proxy:pipe",
    ]
    goxp = _activities(tmp_path / "out" / "lci" / "cheme-as-code-atlas-0.1.0.xlsx")["asu-1:asu-1-500-t-d-gox:product:GOXP"]
    assert not [e for e in goxp["exchanges"] if e["type"] == "biosphere"]  # every emission is pass-through
    assert _exchange(goxp, "feed:POWER")["amount"] * 1000 == pytest.approx(377.686, abs=5e-4)  # results.csv
    for key in ("feed:AIR", "product:VENT", "emission:CO2", "emission:N2", "emission:O2", "emission:AR", "emission:H2O"):
        assert key in goxp["meta"]["comment"]


# --- errors -----------------------------------------------------------------------------------


def _edit_dataset(library: Path, change) -> None:
    path = library / "processes" / "fixture-electrolysis" / "lca" / "dataset.yaml"
    data = yaml.safe_load(path.read_text())
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False))


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda d: d.update(kind="lca"), "kind is 'lca'"),
                    (lambda d: d["exchanges"][0].update(unit="ea*h"), "unit ea*h: item-hours"),
            (lambda d: d["exchanges"][0].update(unit="barrel"), "unit 'barrel' is not one of"),
        (lambda d: d["exchanges"].append(dict(d["exchanges"][0])), "appear twice: feed:WATER"),
        (lambda d: d["exchanges"][0].update(key="WATER"), "is not <kind>:<id>"),
        (lambda d: d.update(scope="linked"), "only foreground"),
        (lambda d: d.update(allocation={"method": "substitution"}), None),  # the study's mass wins
    ],
)
def test_invalid_datasets_fail_with_the_reason(library: Path, tmp_path: Path, change, message) -> None:
    _edit_dataset(library, change)
    report = _build(library, tmp_path / "out")
    if message is None:
        assert report.errors == [] and any("differs from the dataset's default" in w for w in report.warnings)
    else:
        assert any(message in e and "fixture-electrolysis/lca/dataset.yaml" in e for e in report.errors), report.errors
        assert not (tmp_path / "out" / "lci").exists()


def test_a_dataset_without_a_method_is_mass_like_cores_default(library: Path, tmp_path: Path) -> None:
    # cheme assess lca --write leaves allocation.method out when it is mass (methylamines-1)
    _edit_dataset(library, lambda d: d.update(allocation={"coproducts": []}))
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and not any("differs from the dataset's default" in w for w in report.warnings)


def test_substitution_cannot_be_exported_per_co_product(library: Path, tmp_path: Path) -> None:
    (library / "processes" / "fixture-electrolysis" / "lca" / "lca.yaml").unlink()
    _edit_dataset(library, lambda d: d.update(allocation={"method": "substitution"}))
    report = _build(library, tmp_path / "out")
    assert any("allocation 'substitution' cannot be exported" in e for e in report.errors)


def test_unmapped_exchange_is_a_gap_and_uncurated_free_emission_fails(library: Path, tmp_path: Path) -> None:
    def change(d):
        d["exchanges"].append({"key": "feed:CATALYST", "type": "input", "amount": 1.0, "unit": "kg"})
        d["exchanges"].append({"key": "emission:AR", "type": "emission", "amount": 1.0, "unit": "kg", "free": True})

    _edit_dataset(library, change)
    report = _build(library, tmp_path / "out")
    assert any(g["key"] == "feed:CATALYST" and g["reason"].startswith("no mapping") for g in report.gaps)
    assert not any("feed:CATALYST" in e for e in report.errors)
    assert any("free emission of AR is not in lci/mappings.yaml pass_through" in e for e in report.errors)


def test_unit_mismatch_with_the_mapping_fails(library: Path, tmp_path: Path) -> None:
    _edit_dataset(library, lambda d: d["exchanges"][0].update(unit="m3"))
    report = _build(library, tmp_path / "out")
    assert any("mapped to 'water' in kilogram, but the exchange is in cubic meter" in e for e in report.errors)


def test_mappings_are_validated(library: Path, tmp_path: Path) -> None:
    path = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(path.read_text())
    data["technosphere"]["water"]["activity"]["unit"] = "kg"
    path.write_text(yaml.safe_dump(data))
    report = _build(library, tmp_path / "out")
    assert any("technosphere/water/activity/unit" in e for e in report.errors)


@pytest.mark.parametrize("path", [KIT / "lci" / "mappings.yaml", LIBRARY / "lci" / "mappings.yaml"], ids=["staged", "fixture"])
def test_mapping_files_load(path: Path) -> None:
    mappings = build_lci.load_mappings(path)
    assert mappings["default_site_location"]


def test_cli(library: Path, tmp_path: Path, capsys) -> None:
    assert build_lci.main(["--library", str(library), "--out", str(tmp_path / "out"), "--version", "1.2.3"]) == 0
    assert "3 activities from 2 process(es)" in capsys.readouterr().out
    assert (tmp_path / "out" / "lci" / "cheme-as-code-atlas-1.2.3.xlsx").is_file()
    assert build_lci.main(["--library", str(library), "--out", str(tmp_path / "x"), "--version", "bad/version"]) == 1


def test_public_build_exports_only_published_processes(library: Path, tmp_path: Path) -> None:
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", public=True)
    assert report.errors == []
    index = _json(tmp_path / "out" / "lci" / "index.json")
    assert sorted(index["processes"]) == ["fixture-electrolysis"]  # fixture-ammonia is internal
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    assert [p["id"] for p in package["processes"]] == ["fixture-electrolysis"]
    # the LCI carries no factors: placeholder factors stay a caveat, as in the preview build
    assert any("placeholders" in c and c.startswith("fixture-electrolysis") for c in index["caveats"])
    names = {a["name"] for a in _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx").values()}
    assert not any("mmonia" in name for name in names)


def test_public_build_without_public_processes_writes_an_empty_database(library: Path, tmp_path: Path, capsys) -> None:
    path = library / "processes" / "fixture-electrolysis" / "process.yaml"
    path.write_text(path.read_text().replace("status: public", "status: candidate"))
    assert build_lci.main(["--library", str(library), "--out", str(tmp_path / "out"), "--public"]) == 0
    assert "from 0 process(es)" in capsys.readouterr().out


def test_a_second_atlas_producer_is_reported_not_chosen_silently(library: Path, tmp_path: Path) -> None:
    # a second hydrogen producer beside fixture-electrolysis: the ammonia input has two
    source = library / "processes" / "fixture-electrolysis"
    twin = library / "processes" / "fixture-electrolysis-b"
    shutil.copytree(source, twin)
    for rel in ("process.yaml", "lca/dataset.yaml"):
        path = twin / rel
        path.write_text(path.read_text().replace("id: fixture-electrolysis", "id: fixture-electrolysis-b"))
    manifest = twin / "process.yaml"  # a second process of the same title would not be installable
    manifest.write_text(manifest.read_text().replace("Fixture: water electrolysis", "Fixture: water electrolysis B", 1))
    report = _build(library, tmp_path / "out")
    assert report.errors == [], report.errors
    (warning,) = [w for w in report.warnings if "several Atlas producers" in w]
    assert "fixture-ammonia" in warning and "fixture-electrolysis-b:" in warning


def test_a_product_marked_not_a_producer_is_not_a_default_link(library: Path, tmp_path: Path) -> None:
    # ADR 0068: a process that re-delivers the product (a terminal) declares atlas: false on it
    source = library / "processes" / "fixture-electrolysis"
    twin = library / "processes" / "fixture-electrolysis-b"
    shutil.copytree(source, twin)
    for rel in ("process.yaml", "lca/dataset.yaml"):
        path = twin / rel
        path.write_text(path.read_text().replace("id: fixture-electrolysis", "id: fixture-electrolysis-b"))
    manifest = twin / "process.yaml"
    manifest.write_text(manifest.read_text().replace("Fixture: water electrolysis", "Fixture: water electrolysis B", 1))
    (twin / "lca" / "mappings.yaml").write_text(
        "schema: cheme-as-code/lci-process-mappings/v1\nexchanges:\n"
        '  "product:H2": {atlas: false, source: "test: the process re-delivers hydrogen it did not make"}\n'
    )
    report = _build(library, tmp_path / "out")
    assert report.errors == [], report.errors
    assert not [w for w in report.warnings if "several Atlas producers" in w]


# --- cut-off criteria (docs/system-model.md section 4) -------------------------------
# The fixture electrolysis has 750.6 kg of operation inputs in kg (feed and resource water) per
# its basis, so 1 % is about 7.5 kg. The cut flows below are test data, not real inventories.

LUBE = {"key": "aux:lubricant", "amount": 2.0, "unit": "kg", "reason": "test: below the mass rule"}

# The criteria are core's (lca.cutoff). CI installs core and sets ATLAS_REQUIRE_CORE, so a missing
# core fails there instead of skipping.
try:
    import chemeascode.domains.assessment.lca.cutoff as core_cutoff
except ImportError:
    if os.environ.get("ATLAS_REQUIRE_CORE"):
        raise
    core_cutoff = None
needs_core = pytest.mark.skipif(core_cutoff is None, reason="needs cheme-as-code (core's lca.cutoff)")


def _cut(library: Path, *flows: dict) -> None:
    _edit_dataset(library, lambda d: d.update(cutoff=[dict(f) for f in flows]))


def _cutoff_entry(out: Path) -> dict | None:
    package = _json(out / "lci" / "datapackage.json")
    electrolysis = next(p for p in package["processes"] if p["id"] == "fixture-electrolysis")
    return electrolysis["datasets"][0].get("cutoff")


def test_datasets_without_cut_flows_record_no_cutoff_entry(library: Path, tmp_path: Path) -> None:
    out = tmp_path / "out"
    assert _build(library, out).warnings == []
    assert _cutoff_entry(out) is None


@needs_core
def test_cut_flows_within_the_criteria_are_recorded(library: Path, tmp_path: Path) -> None:
    _cut(library, LUBE, {"key": "aux:sealant", "reason": "test: amount not known"})
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [] and report.warnings == []
    entry = _cutoff_entry(out)
    assert entry["checked"] is True and entry["flows"] == ["aux:lubricant", "aux:sealant"]
    assert entry["input_mass_kg"] == pytest.approx(752.6)  # the cut input counts in the basis
    assert [f["rule"] for f in entry["findings"]] == ["cheme.lca-cutoff-unchecked"]  # info, not a warning


@needs_core
@pytest.mark.parametrize(
    ("flows", "rule"),
    [
        ([{**LUBE, "amount": 10.0}], "cheme.lca-cutoff-share"),
        ([{**LUBE, "amount": 5.0}, {**LUBE, "key": "aux:grease", "amount": 5.0}], "cheme.lca-cutoff-sum"),
        ([{"key": "aux:catalyst", "amount": 0.001, "unit": "kg", "reason": "test", "catalyst": True, "contains": ["Pt"]}], "cheme.lca-cutoff-never"),
        ([{"key": "emission:N2O", "direction": "output", "amount": 0.001, "unit": "kg", "reason": "test", "cas": "10024-97-2"}], "cheme.lca-cutoff-never"),
    ],
    ids=["share", "sum", "precious-metal-catalyst", "high-cf"],
)
def test_broken_cutoff_criteria_are_warnings(library: Path, tmp_path: Path, flows, rule) -> None:
    _cut(library, *flows)
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == []
    assert any("fixture-electrolysis/lca/dataset.yaml: cutoff:" in w and rule in w for w in report.warnings), report.warnings
    assert rule in [f["rule"] for f in _cutoff_entry(out)["findings"]]


@needs_core
def test_a_cut_flow_failing_cores_schema_is_an_error(library: Path, tmp_path: Path) -> None:
    _cut(library, {"key": "aux:lubricant", "amount": 2.0})  # no reason
    report = _build(library, tmp_path / "out")
    assert any("fixture-electrolysis/lca/dataset.yaml: cutoff[0].reason:" in e for e in report.errors), report.errors
    assert not (tmp_path / "out" / "lci").exists()


def test_without_core_the_cutoff_criteria_are_not_checked(library: Path, tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setitem(sys.modules, "chemeascode.domains.assessment.lca.cutoff", None)  # import raises ImportError
    _cut(library, LUBE)
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == []
    assert any("cut-off criteria are not checked" in w for w in report.warnings), report.warnings
    assert _cutoff_entry(out) == {"flows": ["aux:lubricant"], "checked": False, "findings": []}


# --- mapping gaps of unpublished processes, per-process overrides (ADR 0022) -----------------

AMMONIA = "processes/fixture-ammonia/lca/datasets/ammonia.yaml"
OVERRIDES = "processes/fixture-ammonia/lca/mappings.yaml"


def _unmapped_feed_and_emission(library: Path) -> None:
    """fixture-ammonia (internal: no publication status) gets a feed and an emission that
    nothing maps."""
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    data["exchanges"].append({"key": "feed:CATALYST", "title": "Iron catalyst", "type": "input", "amount": 0.2, "unit": "kg"})
    data["exchanges"].append({"key": "emission:XE", "title": "Xenon", "type": "emission", "amount": 0.01, "unit": "kg"})
    path.write_text(yaml.safe_dump(data, sort_keys=False))


def _overrides(library: Path, exchanges: dict) -> None:
    (library / OVERRIDES).write_text(yaml.safe_dump({"schema": "cheme-as-code/lci-process-mappings/v1", "exchanges": exchanges}))


def _walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from _walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from _walk(value)


def test_an_internal_process_builds_strictly_with_its_gaps_unlinked(library: Path, tmp_path: Path, capsys) -> None:
    _unmapped_feed_and_emission(library)
    out = tmp_path / "out"
    assert build_lci.main(["--library", str(library), "--out", str(out), "--version", "0.1.0", "--strict"]) == 0
    printed = capsys.readouterr()
    assert f"gap: fixture-ammonia: {AMMONIA} feed:CATALYST: no mapping" in printed.err
    assert f"gap: fixture-ammonia: {AMMONIA} emission:XE: emission of XE (fossil) has no biosphere3 flow identity" in printed.err
    assert "2 mapping gap(s) in 1 preliminary process(es)" in printed.out

    report = build_lci.build(library, tmp_path / "again", "0.1.0", commit="fixture")
    assert report.errors == [] and report.warnings == []
    assert [(g["process"], g["key"], g["link"]) for g in report.gaps] == [("fixture-ammonia", "feed:CATALYST", "technosphere"), ("fixture-ammonia", "emission:XE", "biosphere")]

    # the gaps file and the datapackage list them per process
    gaps = _json(out / "lci" / "gaps.json")
    assert gaps["schema"] == "cheme-as-code/lci-gaps/v1" and gaps["count"] == 2
    assert [(g["key"], g["link"], g["path"]) for g in gaps["processes"]["fixture-ammonia"]] == [("feed:CATALYST", "technosphere", AMMONIA), ("emission:XE", "biosphere", AMMONIA)]
    index = _json(out / "lci" / "index.json")
    assert index["gaps"] == {"fixture-ammonia": 2} and "gaps.json" in [f["name"] for f in index["files"]]
    assert any("mapping gaps" in c for c in index["caveats"])
    package = _json(out / "lci" / "datapackage.json")
    assert [g["key"] for g in next(p for p in package["processes"] if p["id"] == "fixture-ammonia")["gaps"]] == ["feed:CATALYST", "emission:XE"]
    assert next(p for p in package["processes"] if p["id"] == "fixture-electrolysis")["gaps"] == []
    page = next(a for a in package["activities"] if a["code"] == NH3)
    assert {e["key"] for e in page["exchanges"] if "gap" in e} == {"feed:CATALYST", "emission:XE"}

    # in the workbook: exported, with their amounts, unlinked (no database, no categories, no
    # reference product, no Atlas alternative) and marked; nothing zero-filled or dropped
    ammonia = _activities(out / "lci" / f"{DB}.xlsx")[NH3]
    feed, emission = _exchange(ammonia, "feed:CATALYST"), _exchange(ammonia, "emission:XE")
    assert (feed["type"], feed["amount"], feed["unit"]) == ("technosphere", pytest.approx(0.2 / 1000), "kilogram")
    assert (emission["type"], emission["amount"], emission["unit"]) == ("biosphere", pytest.approx(0.01 / 1000), "kilogram")
    for entry in (feed, emission):
        assert entry["atlas gap"].startswith("unlinked, no ")
        assert not {"database", "categories", "reference product", "location", "atlas activity", "atlas flow uuid"} & set(entry)
    assert ammonia["meta"]["atlas gaps"] == 2 and "UNLINKED (mapping gaps" in ammonia["meta"]["comment"]
    # the other activities are untouched
    assert "atlas gaps" not in _activities(out / "lci" / f"{DB}.xlsx")[H2]["meta"]

    # the other formats carry the gaps flagged, never linked
    import zipfile
    with zipfile.ZipFile(out / "lci" / f"{DB}-olca-jsonld.zip") as package_zip:
        members = {n: json.loads(package_zip.read(n)) for n in package_zip.namelist() if n.endswith(".json")}
    flows = [m for n, m in members.items() if n.startswith("flows/") and m.get("category") == "ChemE-as-Code Atlas/unlinked (mapping gaps)"]
    assert sorted(f["name"] for f in flows) == ["CATALYST", "XE"]
    process = next(m for n, m in members.items() if n.startswith("processes/") and "fixture-ammonia" in json.dumps(m) and "CATALYST" in json.dumps(m))
    gap_ids = {f["@id"] for f in flows}
    assert all(e.get("defaultProvider") is None for e in process["exchanges"] if e["flow"]["@id"] in gap_ids)
    assert "UNLINKED" in json.dumps(process)
    multifunctional = _json(out / "lci" / f"{DB}-multifunctional.json")
    marked = [e for e in _walk(multifunctional) if "atlas gap" in e]
    assert sorted(e["atlas key"] for e in marked) == ["emission:XE", "feed:CATALYST"]
    assert not any({"database", "atlas code", "atlas activity code"} & set(e) for e in marked)


def _make_public(library: Path, pid: str = "fixture-ammonia") -> None:
    manifest = library / "processes" / pid / "process.yaml"
    data = yaml.safe_load(manifest.read_text())
    data["publication"] = {"status": "public", "license": "CC-BY-4.0"}
    manifest.write_text(yaml.safe_dump(data, sort_keys=False))


@pytest.mark.parametrize("public", [False, True])
def test_a_public_process_builds_with_its_gaps_unlinked_and_preliminary(library: Path, tmp_path: Path, capsys, public: bool) -> None:
    _unmapped_feed_and_emission(library)
    _make_public(library)
    out = tmp_path / "out"
    flags = ["--public"] if public else []
    assert build_lci.main(["--library", str(library), "--out", str(out), "--version", "0.1.0", "--strict", *flags]) == 0
    printed = capsys.readouterr()
    assert f"gap: fixture-ammonia: {AMMONIA} feed:CATALYST: no mapping" in printed.err.replace(chr(92), "/")
    assert "2 mapping gap(s) in 1 preliminary process(es)" in printed.out

    # unlinked in the workbook, as for an unpublished process; no impact value anywhere
    activity = _activities(out / "lci" / f"{DB}.xlsx")[NH3]
    for key in ("feed:CATALYST", "emission:XE"):
        entry = _exchange(activity, key)
        assert entry["atlas gap"].startswith("unlinked, no ")
        assert not {"database", "categories", "reference product", "location"} & set(entry)
    assert activity["meta"]["atlas gaps"] == 2 and activity["meta"]["atlas preliminary"] is True
    assert "PRELIMINARY: 2 exchange(s)" in activity["meta"]["comment"] and "UNLINKED (mapping gaps" in activity["meta"]["comment"]
    assert "not published" not in activity["meta"]["comment"]

    # stated plainly and machine-readably, and separately from publication
    package = _json(out / "lci" / "datapackage.json")
    entry = next(p for p in package["processes"] if p["id"] == "fixture-ammonia")
    assert entry["preliminary"] is True and entry["gap_count"] == 2 and [g["key"] for g in entry["gaps"]] == ["feed:CATALYST", "emission:XE"]
    page = next(a for a in package["activities"] if a["code"] == NH3)
    assert (page["publication"], page["preliminary"], page["gaps"]) == ("public", True, 2)
    assert {e["key"] for e in page["exchanges"] if "gap" in e} == {"feed:CATALYST", "emission:XE"}
    assert not any("flow" in e or "link" in e or "atlas" in e for e in page["exchanges"] if "gap" in e)
    assert any(c.startswith("PRELIMINARY: 2 exchange(s) of 1 process(es)") and "fixture-ammonia" in c for c in package["caveats"])
    index = _json(out / "lci" / "index.json")
    assert index["preliminary"] == ["fixture-ammonia"] and index["gaps"] == {"fixture-ammonia": 2}
    assert all(a["preliminary"] is True for a in index["processes"]["fixture-ammonia"])
    assert any(c.startswith("PRELIMINARY") for c in index["caveats"])
    gaps = _json(out / "lci" / "gaps.json")
    assert gaps["count"] == 2 and gaps["preliminary"] == ["fixture-ammonia"]

    # a process without gaps is not marked
    assert not next(p for p in package["processes"] if p["id"] == "fixture-electrolysis")["preliminary"]
    assert next(a for a in package["activities"] if a["code"] == H2)["preliminary"] is False
    assert not any("preliminary" in a for a in index["processes"]["fixture-electrolysis"])


def test_a_build_without_gaps_is_not_preliminary(library: Path, tmp_path: Path) -> None:
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    index = _json(tmp_path / "out" / "lci" / "index.json")
    assert index["preliminary"] == [] and not any("PRELIMINARY" in c for c in index["caveats"])
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    assert not any(a["preliminary"] for a in package["activities"]) and not any(p["preliminary"] for p in package["processes"])


@pytest.mark.parametrize(
    "override, message",
    [
        ({"use": "no-such-entry", "source": "test"}, "override uses unknown technosphere entry"),
        ({"dataset": {"path": "processes/no-such/lca/dataset.yaml", "product": "product:H2"}, "source": "test"}, "is not an exported Atlas dataset"),
    ],
)
def test_real_errors_still_fail_a_public_process(library: Path, tmp_path: Path, override: dict, message: str) -> None:
    _unmapped_feed_and_emission(library)
    _make_public(library)
    _overrides(library, {"feed:CATALYST": override})
    for public in (False, True):
        report = build_lci.build(library, tmp_path / f"out-{public}", "0.1.0", commit="fixture", public=public)
        assert any(message in e for e in report.errors), report.errors
        assert not (tmp_path / f"out-{public}" / "lci").exists()


@pytest.mark.parametrize(
    "exchanges, message",
    [
        ({"feed:CATALYSTT": {"use": "water", "source": "test: a mistyped key"}}, "datasets have no exchange 'feed:CATALYSTT'"),
        ({"feed:CATALYST": {"chemical": "no-such-chemical", "source": "test"}}, "chemical 'no-such-chemical' is not in the registry"),
    ],
)
def test_an_override_that_cannot_apply_fails(library: Path, tmp_path: Path, exchanges: dict, message: str) -> None:
    _unmapped_feed_and_emission(library)
    _make_public(library)
    _overrides(library, exchanges)
    for public in (False, True):
        report = build_lci.build(library, tmp_path / f"out-{public}", "0.1.0", commit="fixture", public=public)
        assert any(message in e for e in report.errors), report.errors


def test_the_override_of_an_unpublished_process_is_not_checked_in_a_public_build(library: Path, tmp_path: Path) -> None:
    _overrides(library, {"feed:NOT-THERE": {"use": "water", "source": "test"}})  # fixture-ammonia is internal
    assert not build_lci.build(library, tmp_path / "public", "0.1.0", commit="fixture", public=True).errors
    assert any("feed:NOT-THERE" in e for e in build_lci.build(library, tmp_path / "all", "0.1.0", commit="fixture").errors)


def test_an_override_can_name_an_atlas_producer(library: Path, tmp_path: Path) -> None:
    _unmapped_feed_and_emission(library)
    path = next(p for p in (library / "processes" / "fixture-electrolysis" / "lca").glob("dataset.yaml"))
    product = next(e["key"] for e in yaml.safe_load(path.read_text())["exchanges"] if e["type"] == "product" and e["unit"] == "kg")
    _overrides(library, {"feed:CATALYST": {"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": product}, "source": "test: the chosen producer"}})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and [g["key"] for g in report.gaps] == ["emission:XE"]
    linked = _exchange(_activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[NH3], "feed:CATALYST")
    assert linked["database"] == DB and "atlas gap" not in linked


def test_an_override_naming_an_atlas_producer_in_another_unit_fails(library: Path, tmp_path: Path) -> None:
    _unmapped_feed_and_emission(library)
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    next(e for e in data["exchanges"] if e["key"] == "feed:CATALYST")["unit"] = "m3"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    target = library / "processes" / "fixture-electrolysis" / "lca" / "dataset.yaml"
    product = next(e["key"] for e in yaml.safe_load(target.read_text())["exchanges"] if e["type"] == "product" and e["unit"] == "kg")
    _overrides(library, {"feed:CATALYST": {"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": product}, "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert any("feed:CATALYST" in e and "but the exchange is in" in e for e in report.errors), report.errors


@pytest.mark.parametrize("override", [{"use": "water", "dataset": {"path": "processes/x/lca/dataset.yaml", "product": "product:H2"}}, {"dataset": {"path": "processes/x/lca/dataset.yaml"}}])
def test_an_invalid_atlas_producer_override_is_a_schema_error(library: Path, tmp_path: Path, override: dict) -> None:
    _overrides(library, {"feed:nitrogen": override})
    report = _build(library, tmp_path / "out")
    assert any("processes/fixture-ammonia/lca/mappings.yaml" in e.replace(chr(92), "/") for e in report.errors), report.errors


def test_a_process_override_is_applied(library: Path, tmp_path: Path) -> None:
    _unmapped_feed_and_emission(library)
    _overrides(library, {"feed:CATALYST": {"use": "steel-sections", "source": "test: the catalyst as steel"}, "feed:nitrogen": {"atlas": False}})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and [g["key"] for g in report.gaps] == ["emission:XE"]
    ammonia = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[NH3]
    shared = build_lci.load_mappings(library / "lci" / "mappings.yaml")
    assert _exchange(ammonia, "feed:CATALYST")["name"] == shared["technosphere"]["steel-sections"]["activity"]["name"]
    assert "atlas gap" not in _exchange(ammonia, "feed:CATALYST")


def test_an_exchange_overridden_in_both_files_is_an_error(library: Path, tmp_path: Path) -> None:
    _overrides(library, {"feed:nitrogen": {"atlas": False}})
    path = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(path.read_text())
    data["exchanges"] = {"fixture-ammonia/feed:nitrogen": {"atlas": False}}
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = _build(library, tmp_path / "out")
    assert report.errors == [f"{OVERRIDES}: exchanges.feed:nitrogen is also overridden in lci/mappings.yaml (exchanges.fixture-ammonia/feed:nitrogen): keep one, in this file"]
    assert not (tmp_path / "out" / "lci").exists()


@pytest.mark.parametrize(
    ("exchanges", "message"),
    [
        ({"feed:nitrogen": {"atlas": False, "colour": "red"}}, "exchanges/feed:nitrogen: Additional properties are not allowed ('colour' was unexpected)"),
        ({"fixture-ammonia/feed:nitrogen": {"atlas": False}}, "exchanges: 'fixture-ammonia/feed:nitrogen' does not match"),
        ({"feed:nitrogen": {}}, "exchanges/feed:nitrogen: {} should be non-empty"),
    ],
)
def test_a_process_mappings_file_is_validated_with_its_path(library: Path, tmp_path: Path, exchanges, message) -> None:
    _overrides(library, exchanges)
    report = _build(library, tmp_path / "out")
    assert any(e.startswith(f"{OVERRIDES}: ") and message in e for e in report.errors), report.errors
    assert not (tmp_path / "out" / "lci").exists()


@pytest.mark.parametrize("path", sorted(KIT.glob("processes/*/lca/mappings.yaml")), ids=lambda p: p.parents[1].name)
def test_process_mapping_files_are_valid(path: Path) -> None:
    assert build_lci._schema_problems(yaml.safe_load(path.read_text()), "lci-process-mappings.schema.json") == []


# --- biosphere entries by compartment and CAS, and named by an override (ADR 0053) ----------------

XENON_AIR = {"flow": {"name": "Xenon", "categories": ["air"]}, "source": "test"}


def _biosphere(library: Path, **entries) -> None:
    path = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(path.read_text())
    data["biosphere"].update(entries)
    path.write_text(yaml.safe_dump(data, sort_keys=False))


def _xenon(library: Path, **fields) -> None:
    """fixture-ammonia's emission:XE gets a CAS number and the given fields (e.g. a link)."""
    _unmapped_feed_and_emission(library)
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    next(e for e in data["exchanges"] if e["key"] == "emission:XE").update({"cas": "7440-63-3", **fields})
    path.write_text(yaml.safe_dump(data, sort_keys=False))


def _xe(library: Path, tmp_path: Path) -> tuple[build_lci.Report, dict | None]:
    report = _build(library, tmp_path / "out")
    if report.errors:
        return report, None
    return report, _exchange(_activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[NH3], "emission:XE")


@pytest.mark.parametrize("elementary", [{}, {"subcompartment": "non-urban-high-stack"}, {"compartment": "air"}])
def test_an_emission_stating_its_compartment_links_by_cas(library: Path, tmp_path: Path, elementary: dict) -> None:
    _xenon(library, link={"elementary": elementary})
    _biosphere(library, **{"air:7440-63-3": XENON_AIR})
    report, xe = _xe(library, tmp_path)
    assert report.errors == [] and [g["key"] for g in report.gaps] == ["feed:CATALYST"]
    assert (xe["name"], xe["categories"], xe["unit"]) == ("Xenon", "air", "kilogram") and "atlas gap" not in xe


def test_an_emission_without_a_stated_compartment_is_not_linked_by_cas(library: Path, tmp_path: Path) -> None:
    _xenon(library)  # no link.elementary: core states no receiving compartment
    _biosphere(library, **{"air:7440-63-3": XENON_AIR})
    report, _ = _xe(library, tmp_path)
    gap = next(g for g in report.gaps if g["key"] == "emission:XE")
    assert "CAS 7440-63-3 is not looked up: the dataset states no receiving compartment" in gap["reason"]


def test_a_cas_entry_of_another_compartment_does_not_apply(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {"compartment": "water"}})
    _biosphere(library, **{"air:7440-63-3": XENON_AIR})
    report, _ = _xe(library, tmp_path)
    assert report.errors == [] and "emission:XE" in [g["key"] for g in report.gaps]


def test_a_component_entry_of_another_compartment_does_not_apply(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {"compartment": "water"}})
    _biosphere(library, XE=XENON_AIR)
    report, _ = _xe(library, tmp_path)
    gap = next(g for g in report.gaps if g["key"] == "emission:XE")
    assert "biosphere.XE is to air, the exchange to water" in gap["reason"]


def test_a_component_entry_still_comes_first(library: Path, tmp_path: Path) -> None:
    _xenon(library, link={"elementary": {}})
    _biosphere(library, XE={"flow": {"name": "Noble gas", "categories": ["air"]}, "source": "test"}, **{"air:7440-63-3": XENON_AIR})
    _, xe = _xe(library, tmp_path)
    assert xe["name"] == "Noble gas"


def test_an_override_names_the_biosphere_entry(library: Path, tmp_path: Path) -> None:
    _xenon(library)  # no stated compartment: the curator states it by naming an air entry
    _biosphere(library, **{"air:7440-63-3": XENON_AIR})
    _overrides(library, {"emission:XE": {"biosphere": "air:7440-63-3", "source": "test: the vent's xenon"}})
    report, xe = _xe(library, tmp_path)
    assert report.errors == [] and [g["key"] for g in report.gaps] == ["feed:CATALYST"]
    assert (xe["name"], xe["categories"]) == ("Xenon", "air")


def test_the_data_origin_is_not_the_carbon_origin(library: Path, tmp_path: Path) -> None:
    """An exchange's own `origin` says where its number comes from (core: measured, simulated, ...);
    the carbon's origin is link.elementary.origin, fossil when not stated (ADR 0053)."""
    _xenon(library, origin="simulated")
    _biosphere(library, **{"air:7440-63-3/fossil": XENON_AIR})
    _overrides(library, {"emission:XE": {"biosphere": "air:7440-63-3/fossil", "source": "test"}})
    report, xe = _xe(library, tmp_path)
    assert report.errors == [] and xe["name"] == "Xenon"


def test_an_override_comes_before_the_component_entry(library: Path, tmp_path: Path) -> None:
    _xenon(library)
    _biosphere(library, XE={"flow": {"name": "Noble gas", "categories": ["air"]}, "source": "test"}, xenon=XENON_AIR)
    _overrides(library, {"emission:XE": {"biosphere": "xenon", "source": "test"}})
    _, xe = _xe(library, tmp_path)
    assert xe["name"] == "Xenon"


@pytest.mark.parametrize(
    ("fields", "entries", "override", "message"),
    [
        ({}, {}, {"emission:XE": {"biosphere": "air:7440-63-3", "source": "test"}}, "biosphere 'air:7440-63-3' is not an entry of lci/mappings.yaml biosphere"),
        ({}, {"air:79-10-7": XENON_AIR}, {"emission:XE": {"biosphere": "air:79-10-7", "source": "test"}}, "of CAS 79-10-7, but the exchange is CAS 7440-63-3"),
        ({"link": {"elementary": {"compartment": "water"}}}, {"air:7440-63-3": XENON_AIR}, {"emission:XE": {"biosphere": "air:7440-63-3", "source": "test"}}, "is a flow to air, but the exchange states compartment water"),
        ({"link": {"elementary": {"origin": "biogenic"}}}, {"air:7440-63-3/fossil": XENON_AIR}, {"emission:XE": {"biosphere": "air:7440-63-3/fossil", "source": "test"}}, "of origin fossil, but the exchange states origin biogenic"),
        ({}, {"xenon-resource": {"flow": {"name": "Xenon", "categories": ["natural resource", "in air"]}, "source": "test"}}, {"emission:XE": {"biosphere": "xenon-resource", "source": "test"}}, "a flow to natural resource, for an exchange of type emission"),
        ({}, {"xenon": XENON_AIR}, {"feed:CATALYST": {"biosphere": "xenon", "source": "test"}}, "a biosphere override on an input"),
        ({"link": {"biosphere": {"name": "Xenon", "categories": ["air"]}}}, {"xenon": XENON_AIR}, {"emission:XE": {"biosphere": "xenon", "source": "test"}}, "the override cannot apply"),
    ],
    ids=["unknown-entry", "other-cas", "other-compartment", "other-origin", "resource-for-emission", "not-an-emission", "dataset-links-the-flow"],
)
def test_a_biosphere_override_that_cannot_apply_fails(library: Path, tmp_path: Path, fields, entries, override, message) -> None:
    _xenon(library, **fields)
    _biosphere(library, **entries)
    _overrides(library, override)
    report = _build(library, tmp_path / "out")
    assert any(message in e for e in report.errors), report.errors
    assert not (tmp_path / "out" / "lci").exists()


@pytest.mark.parametrize(
    ("entries", "message"),
    [
        ({"air:7440-63-4": XENON_AIR}, "7440-63-4 is not a CAS number (check digit)"),
        ({"water:7440-63-3": XENON_AIR}, "the flow is to air, the key says water"),
        ({"sky:7440-63-3": XENON_AIR}, "does not match"),
    ],
)
def test_a_cas_keyed_entry_is_checked(library: Path, tmp_path: Path, entries, message) -> None:
    _biosphere(library, **entries)
    with pytest.raises(build_lci.BuildError, match=re.escape(message)):
        build_lci.load_mappings(library / "lci" / "mappings.yaml")


@pytest.mark.parametrize("override", [{"biosphere": "xenon", "use": "water", "source": "test"}, {"biosphere": "xenon"}])
def test_an_invalid_biosphere_override_is_a_schema_error(library: Path, tmp_path: Path, override: dict) -> None:
    _overrides(library, {"feed:nitrogen": override})
    report = _build(library, tmp_path / "out")
    assert any("processes/fixture-ammonia/lca/mappings.yaml" in e.replace(chr(92), "/") for e in report.errors), report.errors


# --- direction: an output never links to a supply (#596, ADR 0042) --------------------------------


def _vent(library: Path, inventory_key: bool = True, **fields) -> None:
    """fixture-electrolysis (public) gets a hydrogen vent, an output; with *inventory_key* its
    process.yaml names it hydrogen, whose shared mapping is a supply (market for hydrogen)."""
    _edit_dataset(library, lambda d: d["exchanges"].append(
        {"key": "product:VENT", "title": "Hydrogen vented", "type": "output", "amount": 0.3, "unit": "kg", **fields}
    ))
    if inventory_key:
        manifest = library / "processes" / "fixture-electrolysis" / "process.yaml"
        data = yaml.safe_load(manifest.read_text())
        data["chemistry"]["outputs"].append({"chemical": "hydrogen", "role": "emission", "inventory_key": "product:VENT"})
        manifest.write_text(yaml.safe_dump(data, sort_keys=False))


def _vent_overrides(library: Path, entry: dict) -> None:
    path = library / "processes" / "fixture-electrolysis" / "lca" / "mappings.yaml"
    path.write_text(yaml.safe_dump({"schema": "cheme-as-code/lci-process-mappings/v1", "exchanges": {"product:VENT": {"source": "test", **entry}}}))


@pytest.mark.parametrize("public", [False, True])
def test_an_output_whose_chemical_maps_to_a_supply_is_a_gap_not_a_purchase(library: Path, tmp_path: Path, capsys, public: bool) -> None:
    _vent(library)
    out = tmp_path / "out"
    flags = ["--public"] if public else []
    assert build_lci.main(["--library", str(library), "--out", str(out), "--version", "0.1.0", "--strict", *flags]) == 0
    printed = capsys.readouterr()
    assert "product:VENT: an output of 'hydrogen', whose mapping is a supply" in printed.err
    shared = build_lci.load_mappings(library / "lci" / "mappings.yaml")["technosphere"]["hydrogen"]["activity"]["name"]
    for code in (H2, "fixture-electrolysis:fixture-electrolysis:product:O2"):
        vent = _exchange(_activities(out / "lci" / f"{DB}.xlsx")[code], "product:VENT")
        assert vent["atlas gap"].startswith("unlinked, no technosphere mapping: an output of 'hydrogen'")
        assert vent["name"] != shared and not {"database", "reference product", "location"} & set(vent)
    gaps = _json(out / "lci" / "gaps.json")
    assert gaps["count"] == 1 and [(g["key"], g["type"]) for g in gaps["processes"]["fixture-electrolysis"]] == [("product:VENT", "output")]
    # no Atlas alternative either: a hydrogen output is not a purchase from the hydrogen market or plant
    assert not any(link["key"] == "product:VENT" for link in _json(out / "lci" / "datapackage.json")["atlas_links"])


@pytest.mark.parametrize(
    "entry, fields, says",
    [
        ({"use": "hydrogen"}, {}, "its override uses 'hydrogen', a supply"),
        ({"use": "water"}, {}, "its override uses 'water', a supply"),
        (None, {"link": {"factor": "hydrogen", "source": "test"}}, "its link.factor names 'hydrogen', a supply"),
        ({"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": "product:O2"}}, {}, "linked to the Atlas product"),
    ],
    ids=["override-use", "override-use-water", "link-factor", "atlas-dataset"],
)
def test_a_mapping_that_links_an_output_to_a_supply_is_an_error(library: Path, tmp_path: Path, entry: dict | None, fields: dict, says: str) -> None:
    _vent(library, inventory_key=False, **fields)
    if entry is not None:
        _vent_overrides(library, entry)
    for public in (False, True):
        report = build_lci.build(library, tmp_path / f"out-{public}", "0.1.0", commit="fixture", public=public)
        errors = [e for e in report.errors if "product:VENT" in e]
        assert len(errors) == 1 and says in errors[0] and "booked as bought in" in errors[0], report.errors  # once, not per co-product
        assert not (tmp_path / f"out-{public}" / "lci").exists()


def test_an_output_links_to_a_treatment_entry(library: Path, tmp_path: Path) -> None:
    """The fixture's wastewater entry is a treatment (treatment: true): the blowdown links to it,
    and so does an override of the vent; without the flag the same override is refused."""
    _vent(library, unit="m3", amount=0.1)
    _vent_overrides(library, {"use": "wastewater"})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    activity = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[H2]
    for key in ("waste:WASTEWATER", "product:VENT"):
        linked = _exchange(activity, key)
        assert linked["name"].startswith("treatment of wastewater") and "atlas gap" not in linked
    _edit(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["wastewater"].pop("treatment"))
    report = _build(library, tmp_path / "unflagged")
    assert any("waste:WASTEWATER" in e and "its link.factor names 'wastewater', a supply" in e for e in report.errors), report.errors


def test_an_output_to_a_cutoff_exclusion_is_left_out(library: Path, tmp_path: Path) -> None:
    _edit(library / "lci" / "mappings.yaml", lambda m: m.update(cutoff_exclusions={"vent-gas": {"decision": "test: vented, counted by its emissions"}}))
    _vent(library, inventory_key=False)
    _vent_overrides(library, {"use": "vent-gas"})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    assert not any(e.get("atlas key") == "product:VENT" for e in _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[H2]["exchanges"])


def _edit(path: Path, change) -> None:
    data = yaml.safe_load(path.read_text())
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False))


def _library_outputs() -> list[tuple[str, str, dict]]:
    found = []
    for path in sorted(KIT.glob("processes/*/lca/mappings.yaml")):
        overrides = (yaml.safe_load(path.read_text()) or {}).get("exchanges") or {}
        exchanges = {}
        for dataset in [path.parent / "dataset.yaml", *sorted((path.parent / "datasets").glob("*.yaml"))]:
            if dataset.is_file():
                exchanges.update({e["key"]: e for e in (yaml.safe_load(dataset.read_text()) or {}).get("exchanges") or []})
        for key, entry in overrides.items():
            exchange = exchanges.get(key)
            if exchange and exchange["type"] == "output" and float(exchange["amount"]) >= 0 and entry.get("use"):
                found.append((path.parents[1].name, key, entry))
    return found


def test_no_library_override_links_an_output_to_a_supply() -> None:
    """The library's own overrides (#596: mto-olefins-1's exported steam was `use: steam-heat`):
    every output's `use` is a treatment entry or a cut-off exclusion."""
    shared = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    linker = build_lci.Linker(shared, DB, set())
    outputs = _library_outputs()
    assert outputs, "the library has outputs with overrides (wastewater, landfill)"
    wrong = [(pid, key, e["use"]) for pid, key, e in outputs if not linker.takes_output(e["use"])]
    assert wrong == []
    mto = {key: e for pid, key, e in outputs if pid == "mto-olefins-1"}
    assert "product:HPS" not in mto
    assert ("hydrogen-1", "product:BD", "wastewater") in [(pid, key, e["use"]) for pid, key, e in outputs]


def test_the_atlas_alternative_of_an_output_is_a_treatment_service_only() -> None:
    """prefer_atlas (``atlas_alternative``): an input of a utility links its Atlas producer; an
    output links one only when the utility's entry is a treatment (wastewater to the WWTP), never
    a supplied utility (exported water or steam to its producer), nor a utility without an entry
    (instrument air is a utility of the registry, but a supply)."""
    mappings = build_lci.load_mappings(LIBRARY / "lci" / "mappings.yaml")
    rows = {slug: {"name": f"{slug} plant", "reference product": slug, "unit": "kilogram", "location": "GLO", "code": f"{slug}-plant", "chemical": slug}
            for slug in ("water", "wastewater", "instrument-air")}
    linker = build_lci.Linker(mappings, DB, set(rows), utilities=set(rows), producers={slug: [(f"{slug}-plant", row)] for slug, row in rows.items()})
    process = build_lci.Process("consumer", {}, None, None, [], {f"product:{s}": s for s in rows} | {f"feed:{s}": s for s in rows})

    def alternative(kind: str, slug: str):
        key = f"{'product' if kind == 'output' else 'feed'}:{slug}"
        return linker.atlas_alternative(process, {"key": key, "type": kind, "amount": 1.0, "unit": "kg"}, "kilogram")

    assert linker.service("wastewater") and not linker.service("water") and not linker.service("instrument-air")
    assert alternative("output", "wastewater").target["code"] == "wastewater-plant"
    assert alternative("output", "water") is None
    assert alternative("output", "instrument-air") is None
    assert alternative("input", "water").target["code"] == "water-plant"


# --- the open background variant (ADR 0052) --------------------------------------------------

OPEN = f"{DB}-open"
OPEN_FIXTURE = FIXTURES / "open-background" / "fixture.yaml"
GRID = "open:grid-electricity-mv"
NITROGEN_PROXY = {
    "name": "nitrogen, liquid, per kg (fixture screening proxy)", "reference_product": "nitrogen, liquid, screening", "unit": "kilogram", "location": "GLO",
    "inputs": [{"use": "electricity", "amount": 0.5, "source": "fixture: synthetic liquefaction power"}], "source": "fixture",
}


def _open_library(library: Path, hydrogen: bool = True, nitrogen_input: str = "electricity") -> None:
    """The fixture library with `open:` targets on its entries and the open background fixture in
    lci/open/: grid electricity follows the site (fallback GLO), nitrogen goes through a proxy whose
    input is *nitrogen_input*, hydrogen links its Atlas market only when *hydrogen*."""
    path = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    tech = data["technosphere"]
    tech["electricity"]["open"] = {"activity": "grid-electricity-mv", "fallback": "GLO", "source": "fixture"}
    tech["water"]["open"] = {"activity": "water-deionised", "source": "fixture"}
    tech["wastewater"]["open"] = {"activity": "wastewater-treatment", "source": "fixture"}
    tech["steel-sections"]["open"] = {"activity": "steel", "source": "fixture"}
    tech["nitrogen"]["open"] = {"proxy": "nitrogen-screening", "source": "fixture"}
    if hydrogen:
        tech["hydrogen"]["open"] = {"atlas": "hydrogen", "source": "fixture: the Atlas market"}
    data["proxies"] = {"nitrogen-screening": {**NITROGEN_PROXY, "inputs": [{**NITROGEN_PROXY["inputs"][0], "use": nitrogen_input}]}}
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    (library / "lci" / "open").mkdir(exist_ok=True)
    shutil.copy(OPEN_FIXTURE, library / "lci" / "open" / "fixture.yaml")


def _build_open(library: Path, out: Path) -> build_lci.Report:
    return build_lci.build(library, out, "0.1.0", commit="fixture", background="open")


@pytest.mark.parametrize("hydrogen", ["default", "market", "dataset", "gap"])
def test_screening_share_for_every_dataset(library: Path, tmp_path: Path, hydrogen: str) -> None:
    background = None if hydrogen == "default" else "open"
    _open_library(library, hydrogen=hydrogen != "gap")
    # Convert nitrogen from kg to m3. Both variants use the proxy, and the
    # open variant resolves its single input to a screening activity.
    def convert_nitrogen(mappings):
        tech = mappings["technosphere"]
        tech["nitrogen"] = {"proxy": "nitrogen-screening", "source": "fixture"}
        tech["nitrogen-volume"] = {
            "activity": {"name": "nitrogen by volume", "reference_product": "nitrogen", "unit": "cubic meter", "location": "GLO"},
            "open": {"activity": "nitrogen-volume", "source": "fixture"}, "source": "fixture",
        }
        mappings["proxies"]["nitrogen-screening"]["inputs"] = [
            {"use": "nitrogen-volume", "amount": 0.8, "source": "fixture: m3 per kg"}
        ]

    def add_nitrogen(data):
        steel = next(a for a in data["activities"] if a["id"] == "steel")
        data["activities"].append({**steel, "id": "nitrogen-volume", "name": "nitrogen by volume",
                                   "reference_product": "nitrogen", "unit": "cubic meter"})

    _edit_yaml(library / "lci" / "mappings.yaml", convert_nitrogen)
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", add_nitrogen)
    if hydrogen == "dataset":
        _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["hydrogen"].update(
            open={"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": "product:H2"}, "source": "fixture"}))
    out = tmp_path / "out"
    assert not build_lci.build(library, out, "fixture", background=background).errors
    package = _json(out / "lci" / "datapackage.json")
    # Ammonia takes electricity, hydrogen (market, dataset or gap) and a nitrogen proxy.
    # Electrolysis takes electricity, steel, wastewater treatment and sourced water.
    expected = {"fixture-ammonia": (2 if background else 1, 3), "fixture-electrolysis": (3 if background else 0, 4)}
    for process in package["processes"]:
        screening, total = expected.pop(process["id"])
        for dataset in process["datasets"]:
            assert dataset["screening_definition"] == "direct-nonzero-technosphere-keys-v1"
            assert dataset["relevant_inputs"] == total
            assert dataset["screening_inputs"] == screening
            assert dataset["screening_share"] == screening / total
    assert not expected


def test_open_variant_links_every_input_inside_its_own_database(library: Path, tmp_path: Path) -> None:
    _open_library(library)
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == [] and report.open_gaps == 0
    lci = tmp_path / "out" / "lci"
    assert (lci / f"{OPEN}.xlsx").is_file()
    found = _activities(lci / f"{OPEN}.xlsx")
    # every technosphere exchange links inside the database: nothing is left for a background
    for code, activity in found.items():
        for e in activity["exchanges"]:
            if e["type"] == "technosphere":
                assert e["database"] == OPEN, (code, e)
    power = _exchange(found[H2], "feed:POWER")
    assert (power["name"], power["location"], power["atlas location rule"], power["atlas open fallback"], power["atlas code"]) == (
        "electricity, medium voltage, grid mix (fixture open background)", "DE", "site", "GLO", f"{GRID}:DE")
    assert _exchange(found[H2], "feed:WATER")["atlas code"] == "open:water-deionised"
    assert _exchange(found[H2], "waste:WASTEWATER")["atlas code"] == "open:wastewater-treatment"
    hydrogen = _exchange(found[NH3], "feed:hydrogen")
    assert (hydrogen["atlas code"], hydrogen["atlas link"]) == (H2_MARKET, "open") and "atlas activity" not in hydrogen
    assert _exchange(found[NH3], "feed:nitrogen")["name"] == NITROGEN_PROXY["name"]
    # the site-following activity in every location, the fixed ones once; a proxy's input resolves too
    assert {c for c in found if c.startswith("open:")} == {f"{GRID}:DE", f"{GRID}:GLO", "open:water-deionised", "open:wastewater-treatment", "open:steel"}
    assert _exchange(found["proxy:nitrogen-screening"], "proxy:electricity")["atlas code"] == f"{GRID}:DE"
    co2 = found[f"{GRID}:GLO"]["exchanges"][1]
    # ADR 0060: under its FEDEFL identity (Carbon dioxide, emission/air), the biosphere3 flow kept beside it
    assert (co2["type"], co2["atlas flow uuid"], co2["name"], co2["categories"], co2["amount"], co2["unit"]) == (
        "biosphere", "b6f010fb-a764-3063-af2d-bcb8309a97b7", "Carbon dioxide", "emission::air", 0.5, "kilogram")
    assert co2["atlas biosphere3 uuid"] == "349b29d1-3e58-4c66-98b9-9d1a076efd2e" and "atlas biosphere3 factor" not in co2
    assert found["open:water-deionised"]["meta"]["atlas data quality"] == "sourced"

    package = _json(lci / "datapackage.json")
    assert package["name"] == OPEN and package["system_model"]["default"] is False and package["brightway"]["default_background"] is None
    assert package["background"]["profile"] == "open" and package["background"]["gap_count"] == 0
    steel = next(a for a in package["background"]["open_activities"] if a["code"] == "open:steel")
    assert steel["data_quality"]["status"] == "screening" and steel["file"] == "lci/open/fixture.yaml"
    assert next(a for a in package["activities"] if a["code"] == "open:steel")["kind"] == "open"
    assert package["caveats"][0].startswith("Open background variant")
    assert _json(lci / "gaps.json")["open"]["count"] == 0
    index = _json(lci / "index.json")
    assert index["background"] == "open" and f"{GRID}:GLO" in index["open_activities"]


STANDALONE = {
    "id": "heat-standalone", "name": "heat, electric resistance, per kWh (fixture standalone open activity)", "reference_product": "heat, electric",
    "unit": "kilowatt hour", "location": "GLO", "inputs": [{"use": "electricity", "amount": 1.02, "source": "fixture: synthetic heater"}],
    "data_quality": {"status": "screening", "sources": [{"citation": "fixture, synthetic", "licence": "CC0-1.0"}], "reference_year": 2024, "geography": "fixture: world"},
    "source": "fixture: a product no Atlas process consumes",
}


def test_a_standalone_open_activity_is_exported_and_one_with_a_gap_fails_the_build(library: Path, tmp_path: Path) -> None:
    """ADR 0063: an activity of lci/open that no exchange reaches (a #1811 screening product) is in the
    open database, its inputs linked as any other; with an input without an open target it cannot be
    published (an error), unless an entry names it (then it is left out with an advisory)."""
    _open_library(library)
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", lambda o: o["activities"].append(dict(STANDALONE)))
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.open_gaps == 0
    found = _activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")
    heat = found["open:heat-standalone"]
    power = next(e for e in heat["exchanges"] if e["type"] == "technosphere")
    assert (power["atlas code"], power["amount"]) == (f"{GRID}:DE", 1.02)
    package = _json(tmp_path / "out" / "lci" / "datapackage.json")
    assert "open:heat-standalone" in {a["code"] for a in package["background"]["open_activities"]}
    # the default build does not export it
    assert _build(library, tmp_path / "default").errors == []
    assert "open:heat-standalone" not in _activities(tmp_path / "default" / "lci" / f"{DB}.xlsx")
    # an input without an open target: an error for a standalone activity
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"].update(lorry={
        "activity": {"name": "transport, freight, lorry", "reference_product": "transport, freight, lorry", "unit": "ton kilometer", "location": "RER"}, "source": "fixture"}))
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", lambda o: o["activities"][-1]["inputs"].append({"use": "lorry", "amount": 0.1, "source": "fixture: delivery"}))
    report = _build_open(library, tmp_path / "gap")
    assert any("heat-standalone: a standalone open activity has an input without an open target" in e and "lorry" in e for e in report.errors), report.errors
    # named by an entry: left out with an advisory, the build does not fail
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"].update({"heat-electric": {
        "activity": {"name": "heat, electric", "reference_product": "heat, electric", "unit": "kilowatt hour", "location": "GLO"},
        "open": {"activity": "heat-standalone", "source": "fixture"}, "source": "fixture"}}))
    report = _build_open(library, tmp_path / "named")
    assert report.errors == [], report.errors
    assert any("heat-standalone" in a and "not exported" in a for a in report.advisories), report.advisories
    assert "open:heat-standalone" not in _activities(tmp_path / "named" / "lci" / f"{OPEN}.xlsx")


def test_open_variant_links_an_entry_only_to_its_explicit_target(library: Path, tmp_path: Path, capsys) -> None:
    """An entry without `open:` is a gap with link open, even when an Atlas process makes the
    product: prefer_atlas's automatic pick (here market:hydrogen:GLO) is never the open link."""
    _open_library(library, hydrogen=False)
    assert _build(library, tmp_path / "default").errors == []
    default = _exchange(_activities(tmp_path / "default" / "lci" / f"{DB}.xlsx")[NH3], "feed:hydrogen")
    assert default["atlas code"] == H2_MARKET  # the default build names the Atlas alternative
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.open_gaps == 1
    [gap] = report.gaps
    assert (gap["process"], gap["key"], gap["link"]) == ("fixture-ammonia", "feed:hydrogen", "open") and gap["reason"].startswith("no open target: hydrogen")
    exchange = _exchange(_activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")[NH3], "feed:hydrogen")
    assert "database" not in exchange and "atlas activity" not in exchange and "atlas code" not in exchange
    assert exchange["atlas gap"].startswith("unlinked, no open target")
    gaps = _json(tmp_path / "out" / "lci" / "gaps.json")
    assert gaps["open"] == {"count": 1, "dataset_exchanges": 1, "market_exchanges": 0, "mapping_gaps": 0, "missing_targets": {"hydrogen": 1}, "markets": []}
    assert gaps["count"] == 1
    assert gaps["processes"]["fixture-ammonia"][0]["link"] == "open"
    # --strict fails on an exchange without an open target in the open variant only
    args = ["--library", str(library), "--version", "0.1.0", "--strict"]
    assert build_lci.main([*args, "--out", str(tmp_path / "strict-default")]) == 0
    assert build_lci.main([*args, "--out", str(tmp_path / "strict-open"), "--background", "open"]) == 1
    assert "1 exchange(s) have no open target" in capsys.readouterr().err
    assert build_lci.main(["--library", str(library), "--version", "0.1.0", "--out", str(tmp_path / "open"), "--background", "open"]) == 0
    assert "1 exchange(s) without an open target" in capsys.readouterr().out


def _second_hydrogen_plant(library: Path) -> None:
    """A second producing process of hydrogen (a copy of fixture-electrolysis) and no hydrogen market."""
    source = library / "processes" / "fixture-electrolysis"
    copy = library / "processes" / "fixture-electrolysis-b"
    shutil.copytree(source, copy)
    for path in copy.rglob("*"):
        if path.is_file() and path.suffix in (".yaml", ".json"):
            text = path.read_text(encoding="utf-8").replace("fixture-electrolysis", "fixture-electrolysis-b")
            text = text.replace('title: "Fixture: water electrolysis"', 'title: "Fixture: water electrolysis, second plant"')
            path.write_text(text.replace("5b0c1a52-2f0e-5a7e-9d3a-0c3c6c1f7a10", "5b0c1a52-2f0e-5a7e-9d3a-0c3c6c1f7a11"), encoding="utf-8")
    (library / "markets" / "hydrogen.yaml").unlink()


def test_an_atlas_target_with_several_producers_and_no_market_is_a_gap_until_pinned(library: Path, tmp_path: Path) -> None:
    """ADR 0052 (amended 2026-12-13): `atlas: <chemical>` with no market of it and more than one
    producing process would take the first by code, so a producer added later redirects every
    consumer unseen (e-fuels-1's naphtha took the refinery's place). Such a target is a gap naming
    the processes; `dataset: {path, product}` pins one and links it."""
    _open_library(library)
    _second_hydrogen_plant(library)
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.open_gaps == 1
    [gap] = report.gaps
    assert (gap["process"], gap["key"], gap["link"]) == ("fixture-ammonia", "feed:hydrogen", "open")
    assert "no market and 2 producing processes (fixture-electrolysis, fixture-electrolysis-b)" in gap["reason"]
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["hydrogen"].update(
        open={"dataset": {"path": "processes/fixture-electrolysis-b/lca/dataset.yaml", "product": "product:H2"}, "source": "fixture: pinned"}))
    report = _build_open(library, tmp_path / "pinned")
    assert report.errors == [] and report.gaps == [] and report.open_gaps == 0
    exchange = _exchange(_activities(tmp_path / "pinned" / "lci" / f"{OPEN}.xlsx")[NH3], "feed:hydrogen")
    assert exchange["atlas code"].startswith("fixture-electrolysis-b:") and exchange["atlas link"] == "open"


def test_a_market_leg_without_an_open_target_is_counted_with_the_gaps(library: Path, tmp_path: Path) -> None:
    """gaps.json count is every exchange exported unlinked: a market's transport leg too."""
    _open_library(library)
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"].update(lorry={
        "activity": {"name": "transport, freight, lorry", "reference_product": "transport, freight, lorry", "unit": "ton kilometer", "location": "RER"}, "source": "fixture"}))
    _edit_yaml(library / "markets" / "hydrogen.yaml", lambda d: d["markets"][0]["distribution"].append(
        {"mode": "lorry", "use": "lorry", "distance": {"value": 100, "unit": "km", "status": "assumed", "source": "fixture: synthetic road leg"}}))
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == [] and report.open_gaps == 1
    gaps = _json(tmp_path / "out" / "lci" / "gaps.json")
    assert gaps["count"] == 1 and gaps["processes"] == {}
    assert (gaps["open"]["count"], gaps["open"]["market_exchanges"], gaps["open"]["missing_targets"]) == (1, 1, {"lorry": 1})
    assert [m["activity"] for m in gaps["open"]["markets"]] == [H2_MARKET]


def test_a_proxy_whose_input_has_no_open_target_is_a_gap_of_its_consumer(library: Path, tmp_path: Path) -> None:
    _open_library(library, nitrogen_input="nitrogen-feed")
    path = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["technosphere"]["nitrogen-feed"] = {"activity": {"name": "market for nitrogen, gaseous", "reference_product": "nitrogen, gaseous", "unit": "kilogram", "location": "RER"}, "source": "fixture"}
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    report = _build_open(library, tmp_path / "out")
    assert report.errors == []
    [gap] = report.gaps
    assert gap["key"] == "feed:nitrogen" and "nitrogen -> proxy:nitrogen-screening: nitrogen-feed (market for nitrogen, gaseous) has none" in gap["reason"]
    assert report.open_missing == {"nitrogen-feed": 1}
    assert "proxy:nitrogen-screening" not in _activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")  # never a partial proxy


def test_a_site_entry_falls_back_where_the_default_site_has_no_version(library: Path, tmp_path: Path) -> None:
    _open_library(library)
    data = yaml.safe_load(OPEN_FIXTURE.read_text(encoding="utf-8"))
    data["activities"] = [a for a in data["activities"] if a["location"] != "DE"]
    (library / "lci" / "open" / "fixture.yaml").write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    report = _build_open(library, tmp_path / "out")
    assert report.errors == []
    power = _exchange(_activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")[H2], "feed:POWER")
    assert (power["location"], power["atlas location rule"], power["atlas code"]) == ("GLO", "site", f"{GRID}:GLO")
    # the author learns that the default site has no version (the installer warns at each install too)
    assert any("technosphere.electricity.open" in a and "no version at the default site location DE" in a for a in report.advisories), report.advisories


def test_a_fixed_entry_follows_the_site_when_its_open_target_says_so(library: Path, tmp_path: Path) -> None:
    """ADR 0058: `open: {site: true, fallback}` on an entry whose licensed activity has a fixed location
    (the steam market at RER): the open activity is exported per location and the exchange follows the site."""
    _open_library(library)

    def edit_mappings(m: dict) -> None:
        m["technosphere"]["water"]["open"] = {"activity": "water-deionised", "site": True, "fallback": "GLO", "source": "fixture"}

    def add_version(o: dict) -> None:
        water = next(a for a in o["activities"] if a["id"] == "water-deionised")
        o["activities"].append({**water, "location": "DE"})

    _edit_yaml(library / "lci" / "mappings.yaml", edit_mappings)
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", add_version)
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [], report.errors
    found = _activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")
    water = _exchange(found[H2], "feed:WATER")
    assert (water["location"], water["atlas location rule"], water["atlas open fallback"], water["atlas code"]) == ("DE", "site", "GLO", "open:water-deionised:DE")
    assert {"open:water-deionised:DE", "open:water-deionised:GLO"} <= set(found)
    # without a fallback the entry is refused
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["water"]["open"].pop("fallback"))
    assert any("name the `fallback` location of water-deionised" in e for e in _build_open(library, tmp_path / "nofallback").errors)


def test_an_open_version_takes_its_site_inputs_at_its_own_location(library: Path, tmp_path: Path) -> None:
    """ADR 0085: a located version links the site inputs of its own location, up the hierarchy, not the default site's."""
    _open_library(library)

    def edit_mappings(m: dict) -> None:
        m["technosphere"]["water"]["open"] = {"activity": "water-deionised", "site": True, "fallback": "GLO", "source": "fixture"}

    def add_versions(o: dict) -> None:
        water = next(a for a in o["activities"] if a["id"] == "water-deionised")
        water["inputs"] = [{"use": "electricity", "amount": 0.001, "source": "fixture"}]
        grid = next(a for a in o["activities"] if a["id"] == GRID.split(":")[1])
        o["activities"] += [{**water, "location": "DE"}, {**water, "location": "US-ERCT"}, {**water, "location": "US-AKGD"}, {**grid, "location": "US"}, {**grid, "location": "US-ERCT"}]

    _edit_yaml(library / "lci" / "mappings.yaml", edit_mappings)
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", add_versions)
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [], report.errors
    found = _activities(tmp_path / "out" / "lci" / f"{OPEN}.xlsx")
    for location, used in (("DE", "DE"), ("GLO", "GLO"), ("US-ERCT", "US-ERCT"), ("US-AKGD", "US")):
        power = _exchange(found[f"open:water-deionised:{location}"], "open:electricity")
        assert (power["location"], power["atlas code"], power["atlas open fallback"]) == (used, f"{GRID}:{used}", "GLO"), location


def test_a_gap_on_a_cycle_of_open_activities_is_a_gap_of_every_entry_on_it(library: Path, tmp_path: Path) -> None:
    """water -> open:water-deionised takes wastewater and steel (no target); wastewater ->
    open:wastewater-treatment takes water: a cycle with a gap on it. Whichever exchange is resolved
    first, both entries are gaps (never a complete link to an activity whose input is a gap)."""
    _open_library(library)
    for first in ("water", "wastewater"):
        _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["steel-sections"].pop("open", None))
        fixture = library / "lci" / "open" / "fixture.yaml"

        def cycle(o: dict) -> None:
            water, wastewater = o["activities"][2], o["activities"][3]
            water["inputs"] = [{"use": "wastewater", "amount": 0.001, "source": "fixture"}, {"use": "steel-sections", "amount": 0.0001, "source": "fixture"}]
            wastewater["inputs"] = [{"use": "water", "amount": 1.0, "source": "fixture"}]
            if first == "wastewater":  # the H2 dataset resolves feed:WATER before waste:WASTEWATER; prime the other order
                o["activities"][0]["inputs"] = [{"use": "wastewater", "amount": 0.001, "source": "fixture"}]

        _edit_yaml(fixture, cycle)
        report = _build_open(library, tmp_path / first)
        assert report.errors == [], report.errors
        reasons = {g["key"]: g["reason"] for g in report.gaps if g["process"] == "fixture-electrolysis"}
        assert "steel-sections" in reasons["feed:WATER"] and "steel-sections" in reasons["waste:WASTEWATER"], reasons
        found = _activities(tmp_path / first / "lci" / f"{OPEN}.xlsx")
        assert "open:water-deionised" not in found and "open:wastewater-treatment" not in found
        shutil.rmtree(library / "lci" / "open")
        _open_library(library)


def test_an_open_activity_is_told_apart_from_the_atlas_activities(library: Path, tmp_path: Path) -> None:
    _open_library(library)
    assert _build(library, tmp_path / "default").errors == []
    market = _activities(tmp_path / "default" / "lci" / f"{DB}.xlsx")[H2_MARKET]
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", lambda o: o["activities"][4].update(
        name=market["name"], reference_product=market["meta"]["reference product"], location=market["meta"]["location"], unit=market["meta"]["unit"]))
    market = {"location": market["meta"]["location"]}
    report = _build(library, tmp_path / "out")
    assert any(f"steel ({market['location']}) has the name, reference product, location and unit of {H2_MARKET}" in e for e in report.errors), report.errors


@pytest.mark.parametrize("hydrogen", ["atlas", "dataset"])
def test_open_targets_leave_the_default_build_unchanged(library: Path, tmp_path: Path, hydrogen: str) -> None:
    """Every kind of target (an open activity that follows the site and fixed ones, a proxy, an
    Atlas market or a dataset) and lci/open/ change no byte of the default build, nor of the
    public one, but the supply-chain data quality ratings, which the open background weights (ADR
    0076). (The library's own default build was compared against its base the same way.)"""
    for public in (False, True):
        build_lci.build(library, tmp_path / f"before-{public}", "0.1.0", commit="fixture", public=public)
    _open_library(library)
    if hydrogen == "dataset":
        _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"]["hydrogen"].update(
            open={"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": "product:H2"}, "source": "fixture"}))
    for public in (False, True):
        before, after = tmp_path / f"before-{public}" / "lci", tmp_path / f"after-{public}" / "lci"
        report = build_lci.build(library, after.parent, "0.1.0", commit="fixture", public=public)
        assert report.errors == [] and report.open_gaps == 0
        names = sorted(p.name for p in before.iterdir())
        assert names == sorted(p.name for p in after.iterdir())
        for name in names:
            if name not in ("datapackage.json", "index.json"):
                assert (before / name).read_bytes() == (after / name).read_bytes(), (public, name)
        packages, indexes = [_json(d / "datapackage.json") for d in (before, after)], [_json(d / "index.json") for d in (before, after)]
        for package in packages:
            assert all(entry.pop("supply_chain_quality") for entry in package["activities"])
        for index in indexes:
            listed = next(f for f in index["files"] if f["name"] == "datapackage.json")
            del listed["sha256"], listed["bytes"]
        assert packages[0] == packages[1] and indexes[0] == indexes[1]


def test_the_open_variant_is_built_with_the_cutoff_model_only(library: Path, tmp_path: Path) -> None:
    report = build_lci.build(library, tmp_path / "out", "0.1.0", commit="fixture", system_model="substitution", background="open")
    assert any("--background" in e and "cutoff system model only" in e for e in report.errors)
    assert not (tmp_path / "out" / "lci").exists()


def _edit_yaml(path: Path, change) -> None:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda m, o: m["technosphere"]["water"]["open"].update(activity="no-such-activity"), "no open background activity 'no-such-activity'"),
        (lambda m, o: m["technosphere"]["electricity"]["open"].pop("fallback"), "name the `fallback` location"),
        (lambda m, o: m["technosphere"]["electricity"]["open"].update(fallback="FR"), "fallback 'FR' is not a location"),
        (lambda m, o: m["technosphere"]["hydrogen"].update(open={"activity": "grid-electricity-mv", "source": "x" * 3}), "named by an entry that follows the site and by a fixed one"),
        (lambda m, o: m["technosphere"]["hydrogen"]["open"].update(atlas="hydrogen", proxy="nitrogen-screening"), "technosphere/hydrogen/open"),
        (lambda m, o: m["technosphere"]["water"]["open"].update(activity="grid-electricity-mv"), "kilowatt hour, the entry in kilogram"),
        (lambda m, o: m["technosphere"]["nitrogen"]["open"].update(proxy="missing"), "unknown proxy 'missing'"),
        # the licence is on an allow-list (schema); every text is searched for a licensed database's name (ADR 0052)
        (lambda m, o: o["activities"][4]["data_quality"]["sources"].append({"citation": "a database", "licence": "CC BY-NC 4.0"}), "is not one of ['CC0-1.0'"),
        # a share-alike source cannot be carried by the CC BY 4.0 database (ADR 0062)
        (lambda m, o: o["activities"][4]["data_quality"]["sources"].append({"citation": "a share-alike table", "licence": "CC-BY-SA-4.0"}), "'CC-BY-SA-4.0' is not one of"),
        (lambda m, o: o["activities"][4]["data_quality"]["sources"].append({"citation": "ecoinvent 3.11, market for steel", "licence": "CC-BY-4.0"}), "names 'ecoinvent'"),
        (lambda m, o: o["activities"][4]["emissions"][0].update(source="scaled from the GaBi steel dataset"), "names 'gabi'"),
        (lambda m, o: o["activities"][4]["data_quality"].update(notes="values: all rights reserved"), "names 'all rights reserved'"),
        (lambda m, o: m["technosphere"]["water"]["open"].update(source="as in Sphera's water dataset"), "technosphere.water.open: names 'Sphera'"),
        # the versions of one id are one activity per location; two activities the installer cannot tell apart
        (lambda m, o: o["activities"][1].update(name="electricity, world average (fixture)"), "the versions of grid-electricity-mv differ in name"),
        (lambda m, o: o["activities"].append({**o["activities"][4], "id": "steel-b"}), "steel-b (GLO) has the name, reference product, location and unit of steel (GLO)"),
        # an atlas: or dataset: target names what exists (a typo is an error, not a silent gap)
        (lambda m, o: m["technosphere"]["hydrogen"]["open"].update(atlas="hydrogenn"), "atlas: 'hydrogenn' is not a chemical"),
        (lambda m, o: m["technosphere"]["hydrogen"]["open"].update(atlas="hydrogen/no-such-grade"), "'no-such-grade' is not a grade of hydrogen"),
        (lambda m, o: m["technosphere"]["hydrogen"].update(open={"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": "product:H3"}, "source": "fixture"}),
         "dataset: processes/fixture-electrolysis/lca/dataset.yaml#product:H3 is not a product of a dataset"),
        (lambda m, o: o["activities"][4].update(inputs=[{"dataset": {"path": "processes/nope/lca/dataset.yaml", "product": "product:H2"}, "amount": 1.0, "source": "x" * 3}]),
         "input processes/nope/lca/dataset.yaml#product:H2 is not a product of a dataset"),
        # a site entry needs versions per location: a target of one location would ignore the install site
        (lambda m, o: m["technosphere"]["electricity"].update(open={"proxy": "nitrogen-screening", "source": "fixture"}), "the entry follows the site, but"),
        (lambda m, o: o["activities"][2]["inputs"][0].update(use="unknown-entry"), "input 'unknown-entry' is not a technosphere entry"),
        (lambda m, o: o["activities"].append({**o["activities"][4], "location": "DE"}), "steel has several locations"),
        (lambda m, o: o["activities"][4].pop("data_quality"), "'data_quality' is a required property"),
        # an entry mapped to a proxy takes no open target (its proxy's inputs resolve under the open profile)
        (lambda m, o: m["technosphere"].update({"steel-sections": {"proxy": "nitrogen-screening", "open": m["technosphere"]["steel-sections"]["open"], "source": "fixture"}}),
         "should not be valid under {'required': ['proxy', 'open']}"),
    ],
)
def test_open_background_files_and_targets_are_checked_in_every_build(library: Path, tmp_path: Path, change, message: str) -> None:
    _open_library(library)
    mappings, fixture = library / "lci" / "mappings.yaml", library / "lci" / "open" / "fixture.yaml"
    m, o = yaml.safe_load(mappings.read_text(encoding="utf-8")), yaml.safe_load(fixture.read_text(encoding="utf-8"))
    change(m, o)
    mappings.write_text(yaml.safe_dump(m, sort_keys=False), encoding="utf-8")
    fixture.write_text(yaml.safe_dump(o, sort_keys=False), encoding="utf-8")
    report = _build(library, tmp_path / "out")  # the default build checks them too
    assert any(message in e for e in report.errors), report.errors


IO_STEEL = {
    "id": "steel-io", "name": "steel products, sector average (fixture input-output estimate)", "reference_product": "steel products, sector average",
    "unit": "kilogram", "location": "US",
    "input_output": {"model": "USEEIO v2.5", "sector": "331110", "sector_name": "iron and steel mills (fixture)", "region": "US", "currency": "USD2022",
                     "price": {"value": 0.8, "source": "fixture: synthetic unit value"}},
    "emissions": [{"flow": {"uuid": "349b29d1-3e58-4c66-98b9-9d1a076efd2e", "name": "Carbon dioxide, fossil", "categories": ["air"], "unit": "kilogram"},
                   "amount": 1.6, "source": "fixture: 2.0 kg per USD x 0.8 USD per kg"}],
    "data_quality": {"status": "screening", "sources": [{"citation": "fixture, synthetic", "licence": "public-domain"}], "reference_year": 2022, "geography": "fixture: US"},
    "source": "fixture: an input-output estimate",
}


def _io_library(library: Path, target: dict | None = None, entry: str = "steel-sections") -> None:
    """The open fixture library with the input-output estimate IO_STEEL in lci/open/ and *entry*
    linked to it (``open: {io: steel-io}``, or *target*)."""
    _open_library(library)
    _edit_yaml(library / "lci" / "open" / "fixture.yaml", lambda o: o["activities"].append(json.loads(json.dumps(IO_STEEL))))
    _edit_yaml(library / "lci" / "mappings.yaml", lambda m: m["technosphere"][entry].update(open=target or {"io": "steel-io", "source": "fixture: no process covers it"}))


def test_an_input_output_estimate_is_linked_labelled_and_counted(library: Path, tmp_path: Path) -> None:
    """ADR 0062: an `io:` target links its estimate inside the open database like an open
    activity, but every exchange linked to it says it is a low-resolution sector average, the
    estimate's metadata says which model, sector and price, and datapackage.json and index.json
    count the exchanges apart from the process data."""
    _io_library(library)
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.open_gaps == 0
    lci = tmp_path / "out" / "lci"
    found = _activities(lci / f"{OPEN}.xlsx")
    steel = _exchange(found[H2], "construction:steel")
    assert (steel["atlas code"], steel["atlas link"], steel["database"], steel["location"]) == ("open:steel-io", "open", OPEN, "US")
    assert steel["atlas check"].startswith(build_lci.IO_LABEL) and "USEEIO v2.5 sector 331110" in steel["atlas check"]
    estimate = found["open:steel-io"]
    assert "Input-output estimate, low resolution" in estimate["meta"]["comment"] and "0.8 USD2022 per kilogram" in estimate["meta"]["comment"]
    assert [e["type"] for e in estimate["exchanges"]] == ["production", "biosphere"]
    package = _json(lci / "datapackage.json")
    io = package["background"]["input_output"]
    # the plant is allocated to H2 and O2, each activity with its share of the steel
    assert io["exchanges"] == 2 and io["by_activity"] == {H2: 1, H2.replace("product:H2", "product:O2"): 1}
    assert [e["code"] for e in io["estimates"]] == ["open:steel-io"] and io["estimates"][0]["sector"] == "331110"
    assert _json(lci / "index.json")["input_output_exchanges"] == 2
    # the default build ignores open targets and estimates alike
    assert _build(library, tmp_path / "default").errors == []
    assert "input_output_exchanges" not in _json(tmp_path / "default" / "lci" / "index.json")


def test_a_process_dataset_wins_over_an_input_output_estimate(library: Path, tmp_path: Path) -> None:
    """ADR 0062: an `io:` target whose `chemical` an Atlas activity of the build makes is a gap
    until the curator links that activity: the estimate is never taken where a process exists."""
    _io_library(library, {"io": "steel-io", "chemical": "hydrogen", "source": "fixture"}, entry="hydrogen")
    report = _build_open(library, tmp_path / "out")
    assert report.errors == [] and report.open_gaps == 1
    [gap] = report.gaps
    assert gap["key"] == "feed:hydrogen" and "a process dataset always wins over an input-output estimate" in gap["reason"]


def _io_change(change):
    def apply(m: dict, o: dict) -> None:
        o["activities"].append(json.loads(json.dumps(IO_STEEL)))
        m["technosphere"]["steel-sections"]["open"] = {"io": "steel-io", "source": "fixture"}
        change(m, o)
    return apply


@pytest.mark.parametrize(
    ("change", "message"),
    [
        # only a model whose licence ADR 0062 accepts; a share-alike or non-commercial one is refused
        (lambda m, o: o["activities"][-1]["input_output"].update(model="EXIOBASE 3.8.2"), "input-output model 'EXIOBASE 3.8.2' is not one ADR 0062 accepts"),
        (lambda m, o: o["activities"][-1]["input_output"].update(model="USEEIOX"), "input-output model 'USEEIOX' is not one"),
        # an estimate is a cradle-to-gate total: no inputs (they would count the chain twice), and screening only
        (lambda m, o: o["activities"][-1].update(inputs=[{"use": "water", "amount": 1.0, "source": "x" * 3}]), "should not be valid under {'required': ['inputs']}"),
        (lambda m, o: o["activities"][-1]["data_quality"].update(status="sourced"), "'screening' was expected"),
        (lambda m, o: o["activities"][-1]["input_output"].update(currency="USD"), "does not match"),
        # the mappings say which link is an estimate: io: names an estimate, activity: never does
        (lambda m, o: m["technosphere"]["steel-sections"].update(open={"activity": "steel-io", "source": "fixture"}), "steel-io is an input-output estimate: name it with `io:`"),
        (lambda m, o: m["technosphere"]["steel-sections"].update(open={"io": "steel", "source": "fixture"}), "io: steel has no input_output block"),
        (lambda m, o: m["technosphere"]["steel-sections"]["open"].update(chemical="hydrogenn"), "chemical: 'hydrogenn' is not a chemical"),
        (lambda m, o: m["technosphere"]["steel-sections"]["open"].update(fallback="GLO"), "technosphere/steel-sections/open"),
        (lambda m, o: m["technosphere"]["electricity"].update(open={"io": "steel-io", "source": "fixture"}), "the entry follows the site, but"),
    ],
)
def test_input_output_estimates_and_targets_are_checked_in_every_build(library: Path, tmp_path: Path, change, message: str) -> None:
    test_open_background_files_and_targets_are_checked_in_every_build(library, tmp_path, _io_change(change), message)


def test_library_mappings_open_targets_resolve() -> None:
    """The library's own `open:` targets load and name what exists: an open activity of lci/open/,
    a chemical and grade of the registry, a product of a library dataset (the default build checks
    the same, check_open_targets; whether the open build holds an Atlas activity of the chemical,
    its CI step reports as a gap)."""
    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    found, _, problems = build_lci.load_open_background(KIT / "lci" / "open", mappings)
    assert problems == []
    products = build_lci.reg.load(yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8")))
    targets = {tid: e["open"] for tid, e in mappings["technosphere"].items() if e.get("open")}
    assert set(targets) >= {"ammonia", "nitrogen"}
    for tid, target in targets.items():
        if "atlas" in target:
            chemical, _, grade = target["atlas"].partition("/")
            assert chemical in products.chemicals and (not grade or (chemical, grade) in products.grades), tid
        elif "dataset" in target:
            assert build_lci._library_product(KIT, target["dataset"]["path"], target["dataset"]["product"]), tid
        elif "activity" in target:
            assert target["activity"] in found, tid


# --- a declared zero without a flow identity or mapping is not a gap (ADR 0053) -------------------


def _zeros(library: Path, provenance: str | None) -> None:
    """fixture-ammonia's unmapped feed and emission at exactly 0, with *provenance*."""
    _unmapped_feed_and_emission(library)
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    for exchange in data["exchanges"]:
        if exchange["key"] in ("feed:CATALYST", "emission:XE"):
            exchange["amount"] = 0.0
            if provenance:
                exchange["provenance"] = provenance
    path.write_text(yaml.safe_dump(data, sort_keys=False))


@pytest.mark.parametrize("provenance", ["calculated", "given"])
def test_a_declared_zero_is_an_advisory_not_a_gap(library: Path, tmp_path: Path, capsys, provenance: str) -> None:
    _zeros(library, provenance)
    out = tmp_path / "out"
    assert build_lci.main(["--library", str(library), "--out", str(out), "--version", "0.1.0", "--strict"]) == 0
    printed = capsys.readouterr()
    assert "gap:" not in printed.err and "mapping gap(s)" not in printed.out
    assert "lci: 2 declared zero(s) without a flow identity or mapping" in printed.out
    assert f"fixture-ammonia: {AMMONIA} emission:XE: declared zero, no flow identity: not exported, not a gap (ADR 0053)" in printed.err
    assert f"fixture-ammonia: {AMMONIA} feed:CATALYST: declared zero, no technosphere mapping" in printed.err
    report = build_lci.build(library, tmp_path / "again", "0.1.0", commit="fixture")
    assert report.gaps == [] and report.strict_failures == []
    assert [(z["key"], z["link"]) for z in report.declared_zeros] == [("feed:CATALYST", "technosphere"), ("emission:XE", "biosphere")]
    assert _json(out / "lci" / "gaps.json")["count"] == 0 and _json(out / "lci" / "index.json")["preliminary"] == []
    ammonia = _activities(out / "lci" / f"{DB}.xlsx")[NH3]
    assert not {"feed:CATALYST", "emission:XE"} & {e.get("atlas key") for e in ammonia["exchanges"]}
    assert "emission:XE (declared zero, no flow identity)" in ammonia["meta"]["comment"]
    assert "atlas gaps" not in ammonia["meta"]


@pytest.mark.parametrize("provenance", [None, "assumed", "estimated"])
def test_a_zero_that_may_be_a_placeholder_stays_a_gap(library: Path, tmp_path: Path, provenance: str | None) -> None:
    _zeros(library, provenance)
    report = _build(library, tmp_path / "out")
    assert [g["key"] for g in report.gaps] == ["feed:CATALYST", "emission:XE"] and report.declared_zeros == []


def test_a_zero_its_dataset_calls_not_estimated_stays_a_gap(library: Path, tmp_path: Path) -> None:
    """A release the dataset names but does not quantify ("the CO that escapes is not estimated") is a
    missing number, not a known zero (ADR 0053)."""
    _zeros(library, "calculated")
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    xe = next(e for e in data["exchanges"] if e["key"] == "emission:XE")
    xe["link"] = {**(xe.get("link") or {}), "missing": "not a flow: 0 kg in the vent (template); the xenon that escapes is not estimated"}
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = _build(library, tmp_path / "out")
    assert [g["key"] for g in report.gaps] == ["emission:XE"]
    assert [z["key"] for z in report.declared_zeros] == ["feed:CATALYST"]


def test_a_zero_output_to_a_supply_stays_a_gap(library: Path, tmp_path: Path) -> None:
    """Only a flow nothing names can be a declared zero; a link the build refuses (an output to a
    supply, #596) stays a gap at amount 0 too, with its own reason (ADR 0053)."""
    path = library / AMMONIA
    data = yaml.safe_load(path.read_text())
    data["exchanges"].append({"key": "output:nitrogen", "title": "Nitrogen purge", "type": "output", "amount": 0.0, "unit": "kg",
                              "provenance": "calculated", "link": {"chemical": "nitrogen"}})
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = _build(library, tmp_path / "out")
    gap = next(g for g in report.gaps if g["key"] == "output:nitrogen")
    assert "whose mapping is a supply" in gap["reason"]
    assert "output:nitrogen" not in [z["key"] for z in report.declared_zeros]


def test_methanol_and_urea_are_public_without_lci_gaps(tmp_path: Path) -> None:
    library = tmp_path / "library"
    processes = {"methanol-1", "urea-1"}
    for process in processes:
        source = KIT / "processes" / process
        target = library / "processes" / process
        target.mkdir(parents=True)
        shutil.copy(source / "process.yaml", target)
        shutil.copytree(source / "lca", target / "lca")
    shutil.copytree(KIT / "chemicals", library / "chemicals")
    out = tmp_path / "out"
    report = build_lci.build(library, out, "0.1.0", commit="fixture", public=True)
    assert report.errors == []
    assert processes <= _json(out / "lci" / "index.json")["processes"].keys()
    assert processes.isdisjoint(_json(out / "lci" / "gaps.json")["processes"])
