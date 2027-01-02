"""A content on an exchange override's dataset link (ADR 0043, issue #631): a consumer that counts
one component of a library product that is a mixture (pure CaO of a commercial quicklime) links
1/fraction kg of the product per kg it counts; the fraction is checked against the product's
stated composition, the consumer's own composition must be the component alone, and a link
without a content stays kg for kg."""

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

import build_lci  # noqa: E402

LIBRARY = KIT / "tests" / "fixtures" / "library"
DB = "cheme-as-code-atlas-0.1.0"
LIME_PATH = "processes/fixture-lime/lca/datasets/blend.yaml"
LIME = "fixture-lime:fixture-lime-blend:product:lime"
USER = "fixture-scrubber:fixture-scrubber-blend:product:blend"
#: the fixture lime's CaO mass fraction (as lime-1's commercial quicklime states it)
CAO = 0.936117


@pytest.fixture
def library(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(LIBRARY, copy)
    return copy


def _process(library: Path, pid: str, exchanges: list[dict], outputs: list[dict]) -> None:
    """A manifest-only process with one hand-written dataset ``<pid>-blend``."""
    folder = library / "processes" / pid
    (folder / "lca" / "datasets").mkdir(parents=True)
    manifest = {
        "schema": "cheme-as-code/process/v1", "id": pid, "title": f"Fixture: {pid}", "summary": "Synthetic test process; not engineering data.",
        "families": ["ammonia"], "facets": {"product_classes": ["fertilizers"], "unit_operations": ["reaction"]}, "maturity": "screening",
        "validation": {"status": "unreviewed"}, "chemistry": {"outputs": outputs}, "references": [{"title": "Fixture reference", "doi": "10.0000/fixture.1"}],
    }
    (folder / "process.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False))
    dataset = {"schema": "cheme/lci_dataset/v2", "kind": "lci_dataset", "id": f"{pid}-blend", "title": f"Fixture: {pid}", "basis": "1 t of product",
               "exchanges": exchanges, "provenance": {"generator": "hand-written fixture"}}
    (folder / "lca" / "datasets" / "blend.yaml").write_text(yaml.safe_dump(dataset, sort_keys=False))


def _lime(library: Path, composition: dict | None = None) -> None:
    """fixture-lime sells a commercial lime: CaO at ``CAO`` mass fraction, the rest residual CaCO3."""
    product = {"key": "product:lime", "title": "Quicklime", "type": "product", "amount": 1000.0, "unit": "kg"}
    product["composition"] = composition if composition is not None else {
        "fractions": {"CAO": CAO, "CACO3": round(1 - CAO, 6)}, "formulas": {"CAO": "CaO", "CACO3": "CaCO3"}}
    if not product["composition"]:
        del product["composition"]
    _process(library, "fixture-lime", [{"key": "feed:electricity", "title": "Kiln fans", "type": "input", "amount": 20.0, "unit": "kWh"}, product],
             [{"chemical": "water", "role": "main-product", "inventory_key": "product:lime"}])


def _scrubber(library: Path, override: dict | None, composition: dict | None = None, kind: str = "input", **extra) -> None:
    """fixture-scrubber takes 10 kg of pure CaO per tonne of its product (its own composition: CaO 1),
    linked to fixture-lime's product by *override* (``dataset`` added)."""
    feed = {"key": "feed:CAO", "title": "Quicklime (fixture-lime)", "type": kind, "amount": 10.0, "unit": "kg",
            "composition": composition if composition is not None else {"fractions": {"CaO": 1.0}, "formulas": {"CaO": "CaO"}}}
    if not feed["composition"]:
        del feed["composition"]
    feed.update(extra)
    _process(library, "fixture-scrubber", [feed, {"key": "product:blend", "title": "Blend", "type": "product", "amount": 1000.0, "unit": "kg"}],
             [{"chemical": "ammonia", "role": "main-product", "inventory_key": "product:blend"}])
    entry = {"dataset": {"path": LIME_PATH, "product": "product:lime"}, "source": "fixture", **(override or {})}
    (library / "processes" / "fixture-scrubber" / "lca" / "mappings.yaml").write_text(
        yaml.safe_dump({"schema": "cheme-as-code/lci-process-mappings/v1", "exchanges": {"feed:CAO": entry}}, sort_keys=False)
    )


def _build(library: Path, out: Path, **kwargs) -> build_lci.Report:
    return build_lci.build(library, out, "0.1.0", commit="fixture", **kwargs)


def _activities(xlsx: Path) -> dict[str, dict]:
    """The workbook's activities by code, as bw2io's ExcelImporter reads them."""
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    found: dict[str, dict] = {}
    for ws in wb:
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
        if rows and rows[0][0] == "skip":
            continue
        current, columns = None, None
        for row in rows:
            first = row[0] if row else None
            if first == "Activity":
                current, columns = {"meta": {}, "exchanges": []}, None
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


def _feed(out: Path) -> dict:
    user = _activities(out / "lci" / f"{DB}.xlsx")[USER]
    return next(e for e in user["exchanges"] if e.get("atlas key") == "feed:CAO")


def test_a_content_links_one_over_the_fraction_of_the_product(library: Path, tmp_path: Path) -> None:
    _lime(library)
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}})
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [], report.errors

    feed = _feed(out)
    # 10 kg of CaO per tonne is 10 / 0.936117 kg of the commercial lime per tonne
    assert feed["amount"] == pytest.approx(10.0 / 1000.0 / CAO, rel=1e-9)
    assert (feed["database"], feed["atlas code"], feed["atlas link"]) == (DB, LIME, "pinned")
    assert feed["atlas content"].startswith(f"counts CAO: {LIME_PATH}#product:lime holds {CAO:g} mass fraction")
    assert "1.06824 kg of the product per kg of CAO (ADR 0043)" in feed["atlas content"]

    package = json.loads((out / "lci" / "datapackage.json").read_text(encoding="utf-8"))
    page = next(a for a in package["activities"] if a["code"] == USER)
    entry = next(e for e in page["exchanges"] if e["key"] == "feed:CAO")
    assert entry["amount"] == pytest.approx(10.0 / 1000.0 / CAO, rel=1e-9)
    assert entry["atlas"]["code"] == LIME and entry["atlas"]["content"] == feed["atlas content"]
    assert (USER, LIME, "pinned") in [(link["consumer"], link["provider"], link["kind"]) for link in package["atlas_links"]]


def test_a_link_without_content_stays_kg_for_kg(library: Path, tmp_path: Path) -> None:
    _lime(library)
    _scrubber(library, None)
    out = tmp_path / "out"
    report = _build(library, out)
    assert report.errors == [], report.errors
    feed = _feed(out)
    assert feed["amount"] == pytest.approx(10.0 / 1000.0, rel=1e-12) and "atlas content" not in feed
    assert feed["atlas code"] == LIME


@pytest.mark.parametrize(
    "content, composition, message",
    [
        ({"component": "CAO", "fraction": 0.95}, None, "content CAO 0.95, but the product's composition states 0.936117"),
        ({"component": "MGO", "fraction": 0.02}, None, "content MGO 0.02, but the product's composition states CACO3, CAO, not MGO: the fraction cannot be checked"),
        ({"component": "CAO", "fraction": CAO}, {}, f"content CAO {CAO:g}, but the product's composition states no composition, not CAO: the fraction cannot be checked"),
    ],
    ids=["fraction-mismatch", "component-not-stated", "no-composition"],
)
def test_a_content_the_product_does_not_state_fails_the_build(library: Path, tmp_path: Path, content: dict, composition: dict | None, message: str) -> None:
    _lime(library, composition)
    _scrubber(library, {"content": content})
    report = _build(library, tmp_path / "out")
    assert any(f"{LIME_PATH}#product:lime: {message} (ADR 0043)" in e for e in report.errors), report.errors
    assert sum("feed:CAO" in e for e in report.errors) == 1  # once per exchange
    if composition is None:
        # within the tolerance of 0.0001 (the rounding of the stated fraction) the content is accepted
        shutil.rmtree(library / "processes" / "fixture-scrubber")
        _scrubber(library, {"content": {"component": "CAO", "fraction": round(CAO, 4)}})
        assert _build(library, tmp_path / "rounded").errors == []


def test_the_consumer_must_count_the_component_alone(library: Path, tmp_path: Path) -> None:
    _lime(library)
    # a 90 % slurry is not "kg of CaO": a content would link the wrong mass
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}},
              composition={"fractions": {"CaO": 0.9, "H2O": 0.1}, "formulas": {"CaO": "CaO", "H2O": "H2O"}})
    report = _build(library, tmp_path / "out")
    assert any("a content CAO on" in e and "states CaO 0.9, H2O 0.1, not CAO alone" in e for e in report.errors), report.errors
    # matched by formula when the keys differ (lime-1's CAO, a consumer's CaO or CALCIUM_OXIDE)
    shutil.rmtree(library / "processes" / "fixture-scrubber")
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}}, composition={"fractions": {"CALCIUM_OXIDE": 1.0}, "formulas": {"CALCIUM_OXIDE": "CaO"}})
    assert _build(library, tmp_path / "formula").errors == []
    # a consumer exchange without a composition is taken at its word
    shutil.rmtree(library / "processes" / "fixture-scrubber")
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}}, composition={})
    assert _build(library, tmp_path / "none").errors == []


def test_a_content_needs_a_dataset_link_and_an_input(library: Path, tmp_path: Path) -> None:
    _lime(library)
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}})
    path = library / "processes" / "fixture-scrubber" / "lca" / "mappings.yaml"
    data = yaml.safe_load(path.read_text())
    del data["exchanges"]["feed:CAO"]["dataset"]
    data["exchanges"]["feed:CAO"]["use"] = "water"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = _build(library, tmp_path / "out")
    assert any("'dataset' is a dependency of 'content'" in e for e in report.errors), report.errors


@pytest.mark.parametrize(
    "kind, extra, what",
    [
        ("output", {}, "an output"),
        ("emission", {"cas": "1305-78-8"}, "an emission"),
        ("resource", {"cas": "1305-78-8"}, "a resource"),
        ("input", {"free": True, "source": "fixture: free"}, "a free input"),
        ("emission", {"free": True, "cas": "1305-78-8"}, "a free emission"),
    ],
    ids=["output", "emission", "resource", "free-input", "free-emission"],
)
def test_a_content_on_anything_but_a_linked_input_is_refused(library: Path, tmp_path: Path, kind: str, extra: dict, what: str) -> None:
    # an output, an emission or a resource takes in no product, and a free exchange is not linked:
    # the content would be ignored, so it is refused before any skip, biosphere link or output rule
    _lime(library)
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}}, kind=kind, **extra)
    report = _build(library, tmp_path / "out")
    message = f"fixture-scrubber/lca/datasets/blend.yaml feed:CAO: a content on {what}: a content counts a component"
    assert any(message in e and "(ADR 0043)" in e for e in report.errors), report.errors
    assert sum("feed:CAO" in e for e in report.errors) == 1  # once per exchange


def test_a_content_on_a_product_not_in_kilogram_is_refused(library: Path, tmp_path: Path) -> None:
    # a mass fraction scales mass: a product (and the exchange linked to it) counted by volume is refused
    _lime(library)
    path = library / "processes" / "fixture-lime" / "lca" / "datasets" / "blend.yaml"
    data = yaml.safe_load(path.read_text())
    next(e for e in data["exchanges"] if e["key"] == "product:lime")["unit"] = "m3"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    _scrubber(library, {"content": {"component": "CAO", "fraction": CAO}}, unit="m3")
    report = _build(library, tmp_path / "out")
    assert any(f"feed:CAO: a content on {LIME_PATH}#product:lime, which is in cubic meter: a mass fraction scales kilogram only (ADR 0043)" in e
               for e in report.errors), report.errors


#: the consumers of lime-1 that count pure CaO (issue #631) and their exchange
CAO_CONSUMERS = {
    "alumina-1": "feed:LIME",
    "hydrogen-fluoride-1": "feed:LIME",
    "kraft-pulp-1": "feed:CAO",
    "lactic-acid-1": "feed:LIMEF",
    "titanium-dioxide-1": "feed:LIME",
    "titanium-dioxide-sulfate-1": "feed:LIME",
    "waste-incineration-1": "feed:CAO",
}


@pytest.mark.parametrize("pid, key", sorted(CAO_CONSUMERS.items()))
def test_the_library_cao_consumers_link_lime_at_its_cao_content(pid: str, key: str) -> None:
    """Each consumer counts pure CaO and links lime-1's commercial quicklime with the CaO content
    its dataset states, so the build links about 1.068 kg of quicklime per kg of CaO."""
    lime = yaml.safe_load((KIT / "processes" / "lime-1" / "lca" / "dataset.yaml").read_text(encoding="utf-8"))
    product = next(e for e in lime["exchanges"] if e["key"] == "product:quicklime")
    entry = yaml.safe_load((KIT / "processes" / pid / "lca" / "mappings.yaml").read_text(encoding="utf-8"))["exchanges"][key]
    assert entry["dataset"] == {"path": "processes/lime-1/lca/dataset.yaml", "product": "product:quicklime"}
    content = entry["content"]
    assert content["component"] in product["composition"]["fractions"]
    assert abs(content["fraction"] - product["composition"]["fractions"][content["component"]]) <= build_lci.CONTENT_TOLERANCE
    assert "understated" not in entry["source"]
    dataset = yaml.safe_load((KIT / "processes" / pid / "lca" / "dataset.yaml").read_text(encoding="utf-8"))
    feed = next(e for e in dataset["exchanges"] if e["key"] == key)
    assert set(feed["composition"]["formulas"].values()) == {"CaO"}  # the consumer counts pure CaO


#: ferric-chloride-1's product: the grade ferric-chloride/solution-40, counted by mass of the solution
FECL3_DATASET = {"path": "processes/ferric-chloride-1/lca/dataset.yaml", "product": "product:FECL3"}


def _ferric_chloride_inputs() -> list[tuple[str, str]]:
    """Every (process, inventory_key) of a process.yaml input that names ferric chloride (the
    substance or a grade of it), read from the library so that a new consumer is caught."""
    found = []
    for path in sorted((KIT / "processes").glob("*/process.yaml")):
        text = path.read_text(encoding="utf-8")
        if "ferric-chloride" not in text:
            continue
        chemistry = (yaml.safe_load(text) or {}).get("chemistry") or {}
        for flow in (chemistry.get("inputs") or []) + (chemistry.get("utilities") or []):
            chemical = str(flow.get("chemical") or "")
            if (chemical == "ferric-chloride" or chemical.startswith("ferric-chloride/")) and flow.get("inventory_key"):
                found.append((path.parent.name, flow["inventory_key"]))
    return found


def _fecl3_fraction() -> float:
    data = yaml.safe_load((KIT / FECL3_DATASET["path"]).read_text(encoding="utf-8"))
    product = next(e for e in data["exchanges"] if e["key"] == FECL3_DATASET["product"])
    return product["composition"]["fractions"]["FeCl3"]


def test_the_library_has_ferric_chloride_consumers() -> None:
    # the guard below is not vacuous: the three consumers of #1762 are found
    assert {"cocarboxylase-1", "cyanocobalamin-1", "utility-wwtp"} <= {pid for pid, _ in _ferric_chloride_inputs()}


@pytest.mark.parametrize("pid, key", _ferric_chloride_inputs())
def test_the_library_ferric_chloride_consumers_link_at_the_fecl3_content(pid: str, key: str) -> None:
    """ferric-chloride-1 and its market (the grade ferric-chloride/solution-40) deliver a 40 wt%
    solution, while the library's consumers count FeCl3 without water. An input that names the
    substance would be linked to that market kg for kg (docs/markets.md, Chaining Atlas
    processes, step 2), 2.5-fold low, and the build only notes the grade. So each consumer either
    pins ferric-chloride-1 with the FeCl3 content its dataset states (ADR 0043) or keeps
    `atlas: false` (#1762)."""
    mappings = KIT / "processes" / pid / "lca" / "mappings.yaml"
    assert mappings.is_file(), f"{pid} {key}: no lca/mappings.yaml: pin ferric-chloride-1 with a content or set atlas: false"
    entry = (yaml.safe_load(mappings.read_text(encoding="utf-8"))["exchanges"] or {}).get(key)
    assert entry is not None, f"{pid} {key}: not in lca/mappings.yaml: pin ferric-chloride-1 with a content or set atlas: false"
    if entry.get("atlas") is False:
        return
    assert entry.get("dataset") == FECL3_DATASET, entry
    content = entry.get("content") or {}
    assert content.get("component") == "FeCl3", entry
    assert abs(content["fraction"] - _fecl3_fraction()) <= build_lci.CONTENT_TOLERANCE


def test_the_shared_ferric_chloride_open_target_links_at_the_fecl3_content() -> None:
    entry = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))["technosphere"]["ferric-chloride"]
    assert entry["open"]["dataset"] == FECL3_DATASET
    assert entry["open"]["content"]["component"] == "FeCl3"
    assert abs(entry["open"]["content"]["fraction"] - _fecl3_fraction()) <= build_lci.CONTENT_TOLERANCE
