"""The EcoSpold2 archive of the Atlas LCI build (ADR 0065, #1847): its layout, the links inside it,
the biosphere3 flows of both variants, the metadata of each dataset and a reproducible archive. The
import with bw2io and the GWP against the workbook are in tests/test_lci_brightway.py."""

from __future__ import annotations

import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")
pytest.importorskip("olca_schema")
pytest.importorskip("scipy")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import export_ecospold2  # noqa: E402
from test_build_lci import H2, _activities, _open_library  # noqa: E402

FIXTURES = KIT / "tests" / "fixtures"
NS = {"es": export_ecospold2.NS}
MASTER = ("ActivityNames", "Compartments", "ElementaryExchanges", "Geographies", "IntermediateExchanges", "Units")


def _archive(path: Path) -> dict[str, ET.Element]:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        assert names == sorted(names)  # sorted entries
        assert all(info.date_time == (1980, 1, 1, 0, 0, 0) for info in archive.infolist())
        return {name: (ET.fromstring(archive.read(name)) if name.endswith((".spold", ".xml")) else archive.read(name)) for name in names}


def _build(tmp_path: Path, background: str | None = None, name: str = "out") -> Path:
    library = tmp_path / "library"
    if not library.exists():
        shutil.copytree(FIXTURES / "library", library)
        if background == "open":
            _open_library(library)
    report = build_lci.build(library, tmp_path / name, "0.1.0", commit="fixture", background=background)
    assert report.errors == []
    return tmp_path / name / "lci"


def _datasets(files: dict) -> dict[str, ET.Element]:
    """Atlas code -> the dataset's activityDataset."""
    found = {}
    for name, root in files.items():
        if name.startswith("datasets/"):
            texts = [t.text for t in root.iterfind(".//es:activity/es:generalComment/es:text", NS)]
            code = next(t for t in texts if t.startswith("Atlas activity code: ")).split(": ", 1)[1].split(" (")[0]
            found[code] = root.find("es:activityDataset", NS)
    return found


def test_both_variants_write_one_dataset_per_activity_with_its_links_inside_the_archive(tmp_path: Path) -> None:
    for background in (None, "open"):
        lci = _build(tmp_path / str(background), background)
        db = "cheme-as-code-atlas-0.1.0" + ("-open" if background else "")
        index = build_lci.json.loads((lci / "index.json").read_text())
        entry = next(f for f in index["files"] if f["name"] == f"{db}-ecospold2.zip")
        assert entry["format"] == "EcoSpold 2 (ecoSpold02)" and entry["format_version"] and len(entry["sha256"]) == 64
        files = _archive(lci / f"{db}-ecospold2.zip")
        assert {f"MasterData/{m}.xml" for m in MASTER} | {"README.txt"} <= set(files)
        assert b"CC BY 4.0" in files["README.txt"]
        workbook = _activities(lci / f"{db}.xlsx")
        datasets = _datasets(files)
        assert sorted(datasets) == sorted(workbook)
        products = {e.get("id"): e for e in files["MasterData/IntermediateExchanges.xml"]}
        flows = {e.get("id"): e for e in files["MasterData/ElementaryExchanges.xml"]}
        units = {e.get("id") for e in files["MasterData/Units.xml"]}
        by_activity = {}
        for code, stem in datasets.items():
            activity = stem.find("es:activityDescription/es:activity", NS)
            reference = [e for e in stem.iterfind("es:flowData/es:intermediateExchange", NS) if e.findtext("es:outputGroup", namespaces=NS) == "0"]
            assert len(reference) == 1 and reference[0].get("amount") == "1"
            by_activity[activity.get("id")] = reference[0].get("intermediateExchangeId")
            assert stem.findtext("es:activityDescription/es:geography/es:shortname", namespaces=NS) == workbook[code]["meta"]["location"]
            assert activity.findtext("es:activityName", namespaces=NS) == workbook[code]["name"]
            texts = " ".join(t.text for t in activity.iterfind("es:generalComment/es:text", NS))
            assert "Licence: CC BY 4.0" in texts and "Cite the Process Atlas paper" in texts
            period = stem.find("es:activityDescription/es:timePeriod", NS)
            assert period.get("startDate") and period.get("endDate")
        for code, stem in datasets.items():
            exported = [e for e in workbook[code]["exchanges"] if e["type"] != "production" and not e.get("atlas gap")]
            exchanges = [e for e in stem.find("es:flowData", NS) if e.findtext("es:outputGroup", namespaces=NS) != "0"]
            assert len(exchanges) == len(exported), code
            for xml, entry in zip(exchanges, exported, strict=True):
                assert xml.get("unitId") in units
                if entry["type"] == "biosphere":
                    assert xml.tag.endswith("elementaryExchange") and xml.get("elementaryExchangeId") in flows
                    # both variants name biosphere3 flows (ADR 0065): the open one through the crosswalk
                    want = entry.get("atlas biosphere3 uuid") or entry.get("atlas flow uuid")
                    if want:
                        assert xml.get("elementaryExchangeId") == want
                    factor = float(entry.get("atlas biosphere3 factor") or 1.0)
                    assert float(xml.get("amount")) == pytest.approx(entry["amount"] * factor, rel=1e-12)
                    continue
                assert xml.get("intermediateExchangeId") in products and xml.findtext("es:inputGroup", namespaces=NS) == "5"
                assert float(xml.get("amount")) == pytest.approx(entry["amount"], rel=1e-12)
                link = xml.get("activityLinkId")
                if background == "open" or entry.get("database") or entry.get("atlas activity"):
                    # an input inside the database names the providing dataset and its product
                    assert by_activity[link] == xml.get("intermediateExchangeId"), (code, entry.get("atlas key"))
                else:  # the default variant's background input, by name
                    assert link is None and "Provider by name" in xml.findtext("es:comment", namespaces=NS)
        if background == "open":
            power = next(e for e in datasets[H2].iterfind("es:flowData/es:intermediateExchange", NS) if "feed:POWER" in (e.findtext("es:comment", namespaces=NS) or ""))
            grid = datasets["open:grid-electricity-mv:DE"].find("es:activityDescription/es:activity", NS).get("id")
            assert power.get("activityLinkId") == grid  # the site input at the build's default site (DE), as install() without location


def test_the_open_variant_names_biosphere3_flows_through_the_crosswalk(tmp_path: Path) -> None:
    """Water in the open variant is FEDEFL's kg; in EcoSpold2 it is biosphere3's m3 again (ADR 0060)."""
    lci = _build(tmp_path, "open")
    files = _archive(lci / "cheme-as-code-atlas-0.1.0-open-ecospold2.zip")
    datasets = _datasets(files)
    water = next(e for e in datasets["open:water-deionised"].iterfind("es:flowData/es:elementaryExchange", NS))
    assert water.findtext("es:name", namespaces=NS) == "Water, river" and water.findtext("es:unitName", namespaces=NS) == "m3"
    assert water.get("elementaryExchangeId") == "8c75e7ab-8ab8-41e4-b394-c166ff5b050d" and float(water.get("amount")) == pytest.approx(0.0011)
    assert water.findtext("es:compartment/es:compartment", namespaces=NS) == "natural resource"
    assert water.findtext("es:inputGroup", namespaces=NS) == "4"
    lognormal = next(e for e in datasets[H2].iter(f"{{{export_ecospold2.NS}}}lognormal"))
    assert float(lognormal.get("mu")) == pytest.approx(export_ecospold2.math.log(float(lognormal.get("meanValue"))))


def test_the_archive_is_byte_identical_for_the_same_input(tmp_path: Path) -> None:
    first = _build(tmp_path, "open", "a")
    second = _build(tmp_path, "open", "b")
    for name in ("cheme-as-code-atlas-0.1.0-open-ecospold2.zip", "cheme-as-code-atlas-0.1.0-open-lcia-results.csv"):
        assert (first / name).read_bytes() == (second / name).read_bytes(), name


def test_variance_is_the_basic_part_and_the_total_is_with_pedigree() -> None:
    """ecoSpold02: ``variance`` = (ln GSD)^2 of the basic uncertainty, ``varianceWithPedigreeUncertainty``
    the total; without pedigree scores the total is in both and there is no pedigree matrix."""
    math = export_ecospold2.math
    basic_gsd2, scores = 1.5, [2, 3, 1, 1, 3]
    terms = [math.log(basic_gsd2) ** 2] + [math.log(f[s - 1]) ** 2 for (_, f), s in zip(export_ecospold2.PEDIGREE_FACTORS, scores, strict=True)]
    scale = math.log(math.exp(math.sqrt(sum(terms)))) / 2  # build_lci._uncertainty
    entry = {"uncertainty type": 2, "scale": scale, "atlas pedigree": ",".join(map(str, scores))}
    parent = ET.Element("x")
    export_ecospold2._uncertainty(parent, entry, 2.0)
    lognormal = parent.find(f".//{{{export_ecospold2.NS}}}lognormal")
    assert float(lognormal.get("variance")) == pytest.approx((math.log(basic_gsd2) / 2) ** 2, rel=1e-12)
    assert float(lognormal.get("varianceWithPedigreeUncertainty")) == pytest.approx(scale**2, rel=1e-12)
    assert float(lognormal.get("variance")) < float(lognormal.get("varianceWithPedigreeUncertainty"))
    assert parent.find(f".//{{{export_ecospold2.NS}}}pedigreeMatrix") is not None
    bare = ET.Element("x")
    export_ecospold2._uncertainty(bare, {"uncertainty type": 2, "scale": 0.2}, 2.0)
    lognormal = bare.find(f".//{{{export_ecospold2.NS}}}lognormal")
    assert float(lognormal.get("variance")) == float(lognormal.get("varianceWithPedigreeUncertainty")) == pytest.approx(0.04)
    assert bare.find(f".//{{{export_ecospold2.NS}}}pedigreeMatrix") is None


def test_a_product_keeps_the_cpc_class_whichever_dataset_visits_it_first() -> None:
    from test_lci_results import DB, _activity, _input

    import lci_results

    # a consumer ("a") sorts before the provider ("b") of the product and visits it first
    b = _activity("b", "B", [])
    a = _activity("a", "A", [_input("b", "B", 1.0)])
    nodes = lci_results.network([a, b], DB)
    files = export_ecospold2.build_ecospold2(nodes, {"b": {"cpc": ["3411"]}}, "db", "0.1.0", "cutoff", False, {}, "cite", [])
    master = ET.fromstring(files["MasterData/IntermediateExchanges.xml"])
    product = next(e for e in master if e.findtext("es:name", namespaces=NS) == "B")
    assert [v.text for v in product.iterfind("es:classification/es:classificationValue", NS)] == ["3411"]
    assert files == export_ecospold2.build_ecospold2(nodes, {"b": {"cpc": ["3411"]}}, "db", "0.1.0", "cutoff", False, {}, "cite", [])


def test_the_default_archive_names_but_does_not_link_its_background_and_says_so(tmp_path: Path) -> None:
    files = _archive(_build(tmp_path) / "cheme-as-code-atlas-0.1.0-ecospold2.zip")
    unlinked = [e for stem in _datasets(files).values() for e in stem.iterfind("es:flowData/es:intermediateExchange", NS)
                if e.findtext("es:inputGroup", namespaces=NS) == "5" and e.get("activityLinkId") is None]
    assert unlinked
    readme = files["README.txt"].decode()
    assert "NOT LINKED" in readme and "silently low" in readme and "plain bw2io" in readme.lower()
