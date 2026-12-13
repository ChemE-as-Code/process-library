"""The region hierarchy (lci/regions.yaml, ADR 0059) and regional supply chains (#1752): the file
and its rules, the chain a link walks and the reason of each fallback, the same rule in the
installer, and what the build records per Atlas input (the regional markets of its product, the
region requested and used) in the workbook and datapackage.json. The install itself is tested in
test_lci_brightway.py (test_a_chain_installed_for_a_region_*)."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
openpyxl = pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
sys.path.insert(0, str(KIT / "python"))

import build_lci  # noqa: E402
import markets as mk  # noqa: E402
import regions as rg  # noqa: E402
from cheme_as_code_lci.install import AtlasLink, _relocate, resolve_region  # noqa: E402  (no Brightway import at module level)

FIXTURES = KIT / "tests" / "fixtures"
NITRIC = "fixture-nitric:fixture-nitric-acid:product:acid"
NH3 = "fixture-ammonia:fixture-ammonia-hb:product:ammonia"
H2 = "fixture-electrolysis:fixture-electrolysis:product:H2"


# --- the file ----------------------------------------------------------------------------------


def test_the_hierarchy_places_every_m49_country_once_and_ends_at_glo() -> None:
    h = rg.default()
    data = yaml.safe_load((KIT / "lci" / "regions.yaml").read_text(encoding="utf-8"))
    countries = [c for r in data["regions"] for c in r["countries"]]
    assert len(countries) == len(set(countries)) == 249  # M49's 248 countries and areas with an ISO code, and TW
    assert rg.problems(data) == []
    assert {r["code"] for r in data["regions"]} == {"GLO", "RER", "EU", "RAS", "RME", "RAF", "RNA", "RLA", "OCE"}
    assert h.chain("FR") == ["FR", "EU", "RER", "GLO"]
    assert h.chain("NO") == ["NO", "RER", "GLO"]  # a YAML 1.1 boolean, read as the string it is
    assert h.chain("CY") == ["CY", "EU", "RER", "GLO"]  # an EU member state, though M49 puts it in Western Asia
    assert h.chain("SA") == ["SA", "RME", "RAS", "GLO"]
    assert h.chain("IR") == ["IR", "RME", "RAS", "GLO"]  # M49 Southern Asia; placed in RME (a departure, noted)
    assert h.chain("MX") == ["MX", "RLA", "GLO"]
    assert h.chain("CA-BC") == ["CA-BC", "CA", "RNA", "GLO"]  # a subdivision takes its country
    assert h.chain("TW") == ["TW", "RAS", "GLO"]
    assert h.chain("RoW") == ["RoW", "GLO"] and h.chain(None) == ["GLO"] and h.chain("GLO") == ["GLO"]
    # every region of the markets schema is in the tree, and every market of the library resolves
    for region in ("RER", "RNA", "RLA", "RAS", "RME", "RAF", "OCE"):
        assert h.chain(region)[-1] == "GLO"
    for path in (KIT / "markets").glob("*.yaml"):
        for market in yaml.safe_load(path.read_text(encoding="utf-8"))["markets"]:
            assert market["region"] == "RoW" or h.known(market["region"]), (path.name, market["region"])


def test_the_rules_of_the_file_refuse_a_country_twice_a_missing_parent_and_a_cycle(tmp_path: Path) -> None:
    data = {"schema": rg.SCHEMA, "source": {"name": "fixture source text", "url": "https://example.org", "accessed": "2026-12-13"}, "regions": [
        {"code": "GLO", "name": "World", "basis": "the top of the tree", "countries": []},
        {"code": "RER", "name": "Europe", "parent": "EU", "basis": "fixture basis", "countries": ["FR"]},
        {"code": "EU", "name": "EU", "parent": "RER", "basis": "fixture basis", "countries": ["FR"]},
        {"code": "RAS", "name": "Asia", "parent": "XXX", "basis": "fixture basis", "countries": []},
    ]}
    found = rg.problems(data)
    assert any("FR is in RER and in EU" in p for p in found)
    assert any("parent 'XXX'" in p for p in found)
    assert any(p.startswith("cycle:") for p in found)
    path = tmp_path / "regions.yaml"
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    with pytest.raises(ValueError, match="belongs to one region"):
        rg.load(path)


def test_resolve_names_the_region_used_and_why() -> None:
    h = rg.default()
    assert rg.resolve({"CN", "GLO"}, "CN", h) == ("CN", None)
    assert rg.resolve({"RAS", "GLO"}, "CN", h) == ("RAS", "none for CN: its region RAS")
    assert rg.resolve({"GLO", "RER"}, "DE", h) == ("RER", "none for DE -> EU: its region RER")
    assert rg.resolve({"GLO"}, "CN", h) == ("GLO", "none for CN -> RAS: the world (GLO)")
    assert rg.resolve({"RER", "CN"}, "US", h) == ("RER", "none for US -> RNA -> GLO: RER, the last fallback outside the hierarchy (as before #1752)")
    assert rg.resolve({"DE"}, "FR", h, anywhere="DE")[0] == "DE"
    assert rg.resolve({"DE", "NL"}, "FR", h) == (None, "none for FR -> EU -> RER -> GLO")
    # an activity that follows the site: no RER step; the stated fallback last
    assert rg.resolve({"DE", "IT"}, "US", h, anywhere="IT", last=None) == ("IT", "none for US -> RNA -> GLO: the stated fallback IT")


@pytest.mark.parametrize("location", ["CN", "JP", "SA", "FR", "DE", "NO", "US", "BR", "CA-BC", "GLO", "RER", "RoW", "XX", None])
def test_the_installer_resolves_as_the_build(location: str | None) -> None:
    """The MIT installer holds its own copy of the rule (it does not import the library's
    scripts); it reads the tree from the workbook. Both must give the same region and reason."""
    h = rg.default()
    parents = json.loads(h.to_json())
    for available in ({"CN", "GLO"}, {"RAS"}, {"RER", "GLO"}, {"GLO"}, {"RER"}, {"US", "IN"}, {"DE"}, {"EU", "RNA"}, set()):
        for anywhere in (None, "DE"):
            for last in (rg.LAST_REGION, None):
                assert resolve_region(available, location, parents, anywhere, last) == rg.resolve(available, location, h, anywhere, last), (available, anywhere, last)


# --- the installer's relocation of one input (no Brightway needed) -----------------------------


ROWS = {
    "market:ammonia:CN": {"name": "market for ammonia", "reference product": "Ammonia", "location": "CN"},
    "market:ammonia:GLO": {"name": "market for ammonia", "reference product": "Ammonia", "location": "GLO"},
}
CHECK = "compatible: grade the input names ammonia only; unit kilogram; boundary delivered (production-mix, GLO: transport and losses included)"


def _market_input() -> dict:
    return {
        "atlas activity": "market for ammonia", "atlas reference product": "Ammonia", "atlas location": "GLO", "atlas code": "market:ammonia:GLO",
        "atlas link": "market", "atlas check": CHECK, "atlas markets": "market:ammonia:CN market:ammonia:GLO",
        "atlas plant activity": "Fixture: ammonia", "atlas plant reference product": "Ammonia", "atlas plant location": "GLO", "atlas plant code": NH3,
        "atlas plant check": "compatible: grade ok; unit kilogram; boundary plant gate (pinned): no distribution or losses",
    }


def test_relocate_takes_the_market_of_the_region_and_reports_a_fallback() -> None:
    parents = json.loads(rg.default().to_json())
    exc = _market_input()
    assert _relocate(exc, "CN", parents, ROWS, "atlas code") == ("CN", "", ("market:ammonia:CN", "market:ammonia:GLO"))
    assert exc["atlas code"] == "market:ammonia:CN" and exc["atlas location"] == "CN" and exc["atlas link"] == "market"
    assert exc["atlas check"].endswith("boundary delivered (market of CN, chosen at install for CN: transport and losses included)")
    assert exc["atlas plant code"] == NH3  # the plant stays beside the market, for pinning
    exc = _market_input()
    assert _relocate(exc, "JP", parents, ROWS, "atlas code") == ("GLO", "none for JP -> RAS: the world (GLO)", ("market:ammonia:CN", "market:ammonia:GLO"))
    assert exc["atlas code"] == "market:ammonia:GLO" and exc["atlas check"] == CHECK  # as built


def test_relocate_falls_back_to_the_plant_gate_when_no_market_is_on_the_chain() -> None:
    parents = json.loads(rg.default().to_json())
    exc = _market_input() | {"atlas markets": "market:ammonia:CN market:ammonia:IN", "atlas code": "market:ammonia:CN", "atlas location": "CN"}
    used, reason, _ = _relocate(exc, "DE", parents, ROWS, "atlas code")
    assert (used, reason) == ("", "none for DE -> EU -> RER -> GLO")
    assert exc["atlas code"] == NH3 and exc["atlas link"] == "plant" and "atlas plant code" not in exc
    assert exc["atlas check"].endswith("boundary plant gate: no market on the chain of DE, so no distribution or losses")
    link = AtlasLink("c", "c", "feed:NH3", "Fixture: ammonia", NH3, "plant", exc["atlas check"], "DE", used, reason)
    assert link.regional == "fallback" and "FALLBACK: none for DE" in str(link)


def test_relocate_moves_a_plant_link_beside_the_market_of_the_region() -> None:
    """The build linked the plant gate (no market on the consumer's chain); installed for CN the
    input takes CN's market, and the plant moves beside it."""
    parents = json.loads(rg.default().to_json())
    exc = {"atlas activity": "Fixture: ammonia", "atlas reference product": "Ammonia", "atlas location": "GLO", "atlas code": NH3, "atlas link": "plant",
           "atlas check": "compatible: grade ok; boundary plant gate: no market of this grade", "atlas markets": "market:ammonia:CN"}
    assert _relocate(exc, "CN", parents, ROWS, "atlas code")[:2] == ("CN", "")
    assert exc["atlas code"] == "market:ammonia:CN" and exc["atlas plant code"] == NH3 and exc["atlas link"] == "market"


# --- the build: what each Atlas input records ---------------------------------------------------


def chain_library(tmp: Path) -> Path:
    """The fixture library with a three-step chain: fixture-nitric takes ammonia (markets of CN and
    GLO, each fixture-ammonia) and pinned hydrogen (link.dataset to the electrolyser, which has
    markets of GLO and RAS); fixture-ammonia takes hydrogen (the markets of GLO and RAS)."""
    library = tmp / "library"
    shutil.copytree(FIXTURES / "library", library)
    mappings = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(mappings.read_text(encoding="utf-8"))
    data["technosphere"]["ammonia"] = {
        "activity": {"name": "market for ammonia, anhydrous, liquid", "reference_product": "ammonia, anhydrous, liquid", "unit": "kilogram", "location": "GLO"},
        "source": "fixture background ammonia, used when prefer_atlas is off",
    }
    mappings.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")

    def market(product: str, region: str, supplier: str) -> dict:
        return {"product": product, "region": region, "layer": "production-mix",
                "consumption": {"equals_production": True, "reason": "fixture: no trade data, consumption equals production"},
                "suppliers": [{"process": supplier, "production_volume": {"value": 100, "unit": "t/a", "status": "assumed", "source": "fixture: synthetic volume"}}],
                "distribution": [{"mode": "pipeline", "distance": {"value": 0, "unit": "km", "status": "assumed", "source": "fixture: on site"}}]}

    hydrogen = yaml.safe_load((library / "markets" / "hydrogen.yaml").read_text(encoding="utf-8"))
    hydrogen["markets"].append(market("hydrogen", "RAS", "fixture-electrolysis"))
    (library / "markets" / "hydrogen.yaml").write_text(yaml.safe_dump(hydrogen, sort_keys=False), encoding="utf-8")
    (library / "markets" / "ammonia.yaml").write_text(yaml.safe_dump(
        {"schema": mk.SCHEMA, "markets": [market("ammonia", "CN", "fixture-ammonia"), market("ammonia", "GLO", "fixture-ammonia")]}, sort_keys=False), encoding="utf-8")
    manifest = library / "processes" / "fixture-ammonia" / "process.yaml"
    data = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    data["chemistry"]["outputs"][0]["inventory_key"] = "product:ammonia"  # the markets' product
    manifest.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    nitric = library / "processes" / "fixture-nitric"
    (nitric / "lca" / "datasets").mkdir(parents=True)
    (nitric / "process.yaml").write_text(yaml.safe_dump({
        "schema": "cheme-as-code/process/v1", "id": "fixture-nitric", "title": "Fixture: nitric acid (manifest only)",
        "summary": "Synthetic manifest-only test process at the end of a three-step chain; not engineering data.",
        "families": ["ammonia"], "maturity": "screening", "validation": {"status": "unreviewed"},
        "chemistry": {"inputs": [{"chemical": "ammonia", "role": "reactant", "inventory_key": "feed:ammonia"},
                                  {"chemical": "hydrogen", "role": "reactant", "inventory_key": "feed:hydrogen"}], "outputs": []},
        "references": [{"title": "Fixture reference", "doi": "10.0000/fixture.2"}],
    }, sort_keys=False), encoding="utf-8")
    (nitric / "lca" / "datasets" / "acid.yaml").write_text(yaml.safe_dump({
        "schema": "cheme/lci_dataset/v2", "kind": "lci_dataset", "id": "fixture-nitric-acid", "title": "Fixture: nitric acid", "basis": "1 t of acid",
        "exchanges": [
            {"key": "feed:ammonia", "title": "Ammonia", "type": "input", "amount": 280.0, "unit": "kg"},
            {"key": "feed:hydrogen", "title": "Hydrogen, pinned to the electrolyser", "type": "input", "amount": 5.0, "unit": "kg",
             "link": {"dataset": {"path": "processes/fixture-electrolysis/lca/dataset.yaml", "product": "product:H2"}}},
            {"key": "feed:electricity", "title": "Compressors", "type": "input", "amount": 100.0, "unit": "kWh"},
            {"key": "product:acid", "title": "Nitric acid", "type": "product", "amount": 1000.0, "unit": "kg"},
        ],
        "provenance": {"generator": "hand-written fixture"},
    }, sort_keys=False), encoding="utf-8")
    return library


def _exchange(rows: list[list], code: str, key: str) -> dict:
    """The exchange *key* of activity *code* in a workbook sheet's rows."""
    current, header = None, None
    for row in rows:
        if row and row[0] == "code":
            current = row[1]
        elif row and row[0] == "name" and len(row) > 3 and row[1] == "amount":
            header = row
        elif header and current == code and row and len(row) > 1 and row[0] is not None:
            entry = dict(zip(header, row, strict=False))
            if entry.get("atlas key") == key:
                return entry
    raise KeyError((code, key))


def test_the_build_records_the_regional_markets_and_the_region_of_each_input(tmp_path: Path) -> None:
    library = chain_library(tmp_path)
    out = tmp_path / "out"
    report = build_lci.build(library, out, "fxr", commit="fixture")
    assert report.errors == [], report.errors
    package = json.loads((out / "lci" / "datapackage.json").read_text(encoding="utf-8"))
    links = {(l["consumer"], l["key"]): l for l in package["atlas_links"]}
    # each consumer at its own location (GLO): ammonia and hydrogen take the GLO market, regional
    ammonia = links[(NITRIC, "feed:ammonia")]
    assert ammonia["provider"] == "market:ammonia:GLO"
    assert ammonia["region"] == {"requested": "GLO", "used": "GLO", "fallback": None, "markets": ["market:ammonia:CN", "market:ammonia:GLO"]}
    pinned = links[(NITRIC, "feed:hydrogen")]
    assert pinned["kind"] == "pinned" and pinned["region"]["used"] is None and pinned["region"]["markets"] == ["market:hydrogen:GLO", "market:hydrogen:RAS"]
    assert links[(NH3, "feed:hydrogen")]["region"]["markets"] == ["market:hydrogen:GLO", "market:hydrogen:RAS"]
    assert "region" not in links[("market:ammonia:CN", "supplier:fixture-ammonia")]  # a market's supplier is no input of a region
    summary = package["regions"]
    assert summary["file"] == "lci/regions.yaml" and summary["parents"]["FR"] == "EU" and summary["last_fallback"] == "RER"
    assert summary["links"]["regional"] == 2 and summary["links"]["pinned"] == 1 and summary["links"]["pinned_bypassing_a_market"] == 1
    # the workbook carries the hierarchy and, per input, the markets for the installer
    wb = openpyxl.load_workbook(out / "lci" / "cheme-as-code-atlas-fxr.xlsx", read_only=True)
    meta = {row[0]: row[1] for row in wb["database"].iter_rows(values_only=True)}
    assert json.loads(meta["atlas regions"])["CN"] == "RAS"
    rows = [list(r) for r in wb["fixture-nitric"].iter_rows(values_only=True)]
    assert _exchange(rows, NITRIC, "feed:ammonia")["atlas markets"] == "market:ammonia:CN market:ammonia:GLO"
    assert _exchange(rows, NITRIC, "feed:hydrogen")["atlas markets"] == "market:hydrogen:GLO market:hydrogen:RAS"


def test_a_market_of_an_unknown_region_is_refused(tmp_path: Path) -> None:
    library = chain_library(tmp_path)
    data = yaml.safe_load((library / "markets" / "ammonia.yaml").read_text(encoding="utf-8"))
    data["markets"][0]["region"] = "XQ"
    (library / "markets" / "ammonia.yaml").write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    report = build_lci.build(library, tmp_path / "out", "fxr", commit="fixture")
    assert any("region XQ is neither a country nor a region of lci/regions.yaml" in e for e in report.errors), report.errors


def test_regional_fixed_is_for_a_pinned_input_only(tmp_path: Path) -> None:
    library = chain_library(tmp_path)
    mappings = library / "lci" / "mappings.yaml"
    data = yaml.safe_load(mappings.read_text(encoding="utf-8"))
    data["exchanges"] = {"fixture-nitric/feed:ammonia": {"regional": {"fixed": "fixture: a reason that does not apply here"}, "source": "fixture"}}
    mappings.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    report = build_lci.build(library, tmp_path / "out", "fxr", commit="fixture")
    assert any("feed:ammonia: regional.fixed keeps a pin in every region" in e for e in report.errors), report.errors
