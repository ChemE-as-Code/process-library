"""penicillin-g-1: the folder's stated numbers against its own files.

Fast and without core: the flowsheet (propagated by core, every assumption in DESIGN.md) is read
as YAML and the claims the folder makes in process.yaml and README.md are checked against it:

- the capacity closes (2000 t/a of contained salt at 99.5 wt% in 8064 h) and the per-kg figures of
  the manifest follow from the streams;
- the batch recipe's harvest interval matches the cycle and the vessel count;
- the drawing package is the size the README states (sheets, lists, loops, datasheets);
- the HAZOP is wholly `status: proposed` and carries no risk band, as an agent may not rate one;
- the stage is NOT signed off, the three review records are the author's own, and the two critical
  findings are open - the entry must not claim otherwise;
- the entry is public with CC-BY-4.0 and is covered in coverage.yaml.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "penicillin-g-1"
HOURS = 8064.0


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


@pytest.fixture(scope="module")
def manifest() -> dict:
    return _load("process.yaml")


def _flow(streams: dict, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def _kg_by_component(streams: dict, sid: str, mw: dict[str, float]) -> dict[str, float]:
    state = streams[sid]
    comp, flow = state["composition"], _flow(streams, sid)
    x = {c: v for c, v in comp["values"].items() if v > 0}
    if comp["basis"] == "mass_fraction":
        return {c: flow * v for c, v in x.items()}
    total = sum(x[c] * mw[c] for c in x)
    return {c: flow * x[c] * mw[c] / total for c in x}


@pytest.fixture(scope="module")
def product_kg_per_h(streams, mw) -> float:
    """Contained benzylpenicillin potassium in the dried cake S27."""
    return _kg_by_component(streams, "S27", mw)["PENGK"]


def test_capacity_closes(streams, mw, product_kg_per_h):
    cake = _kg_by_component(streams, "S27", mw)
    assert product_kg_per_h / sum(cake.values()) == pytest.approx(0.995, abs=0.001)  # 99.5 wt%
    assert product_kg_per_h * HOURS / 1000 == pytest.approx(2000, rel=0.005)  # 2000 t/a
    basis = _load("process/design-basis.yaml")
    assert basis["capacity"]["benzylpenicillin_potassium"]["value"] == 2000
    assert basis["capacity"]["operating_time"]["value"] == HOURS
    assert basis["capacity"]["product_kg_per_h"] == pytest.approx(product_kg_per_h, rel=0.001)


def test_per_kg_figures_of_the_manifest(streams, mw, product_kg_per_h, manifest):
    """The figures process.yaml and README.md quote per kg of product."""
    per_kg = {
        "glucose": _kg_by_component(streams, "S1", mw)["GLC"] / product_kg_per_h,
        "oil": _flow(streams, "S6") / product_kg_per_h,
        "precursor": _kg_by_component(streams, "S7", mw)["PAA"] / product_kg_per_h,
        "air": _flow(streams, "S9") / product_kg_per_h,
        "water": (_flow(streams, "S2") + _flow(streams, "S12")) / product_kg_per_h,
        "cake": _flow(streams, "S13") / product_kg_per_h,
        "wastewater": sum(_flow(streams, s) for s in ("S19", "S29", "S22")) / product_kg_per_h,
    }
    assert per_kg["glucose"] == pytest.approx(5.83, abs=0.01)
    assert per_kg["oil"] == pytest.approx(2.08, abs=0.01)
    assert per_kg["precursor"] == pytest.approx(0.50, abs=0.01)
    assert per_kg["air"] == pytest.approx(344, abs=1)
    assert per_kg["water"] == pytest.approx(24.9, abs=0.1)
    assert per_kg["cake"] == pytest.approx(4.96, abs=0.01)
    assert per_kg["wastewater"] == pytest.approx(35.9, abs=0.1)
    readme = _text("README.md")
    for quoted in ("5.83 kg", "2.08 kg", "0.50 kg", "344 kg", "24.9 kg", "4.96 kg", "35.9 kg"):
        assert quoted in readme
    described = " ".join(manifest["description"].split())
    assert "5.83 kg of glucose" in described and "344 kg of process air" in described


def test_the_recipe_and_the_flowsheet_agree_on_the_batch(streams):
    """One batch is one fermenter's harvest; nine vessels on the cycle give the harvest interval."""
    recipe = _load("process/recipe.yaml")
    train = recipe["unit_procedures"][0]
    vessels = train["parallel"]
    assert vessels == 9
    cycle_h = 0.0
    for op in train["operations"]:
        if "duration" in op:  # the sterilisation's time is its heat-up and its hold
            cycle_h += op["duration"]["value"]
        else:
            cycle_h += op["sterilise"]["heat_up"]["value"] + op["sterilise"]["hold"]["value"]
    interval_h = cycle_h / vessels
    batch_t = _flow(streams, "S11") * interval_h / 1000
    assert cycle_h == pytest.approx(271.8, abs=0.5)
    assert interval_h == pytest.approx(30.2, abs=0.1)
    assert recipe["batch_size"]["value"] == pytest.approx(batch_t, rel=0.002)
    assert HOURS / interval_h == pytest.approx(267, abs=1)  # batches a year


def test_the_drawing_package_is_the_size_the_readme_states():
    plant = _load("plant.yaml")
    sheets = [s for s in plant["sheets"] if s.get("kind") not in ("bfd", "pfd")]
    assert len(sheets) == 10 and all(s.get("generator") for s in sheets)
    assert len(_load("equipment/equipment-list.yaml")["equipment"]) == 122
    assert len(_load("piping/line-list.yaml")["lines"]) == 320
    assert len(_load("control/instrument-list.yaml")["instruments"]) == 80
    assert len(_load("control/loops.yaml")["loops"]) == 32
    assert len(list((PROCESS / "equipment" / "datasheets").glob("*.yaml"))) == 122
    readme = _text("README.md")
    for quoted in ("ten A3 sheets", "122 equipment items", "320 lines", "80 instruments", "32 control loops"):
        assert quoted in readme


def test_the_hazop_is_proposed_throughout_and_unrated():
    study = _load("safety/hazop/H-01/study.yaml")
    scenarios = [s for n in study["nodes"] for d in n.get("deviations", []) for s in d.get("scenarios", [])]
    assert (len(study["nodes"]), len(scenarios)) == (22, 91)
    assert (len(study["safeguards"]), len(study["actions"])) == (45, 67)
    entries = study["nodes"] + scenarios + study["safeguards"] + study["actions"]
    assert {e["status"] for e in entries} == {"proposed"}
    assert not [e for e in entries if "band" in e], "an agent never writes a risk band"


def test_the_stage_is_not_signed_off_and_the_reviews_are_the_author_s_own():
    assert not (PROCESS / "checks" / "status.json").exists(), "no stage is signed off"
    records = sorted((PROCESS / "reviews").glob("*-*.md"))
    assert len(records) == 3
    criticals = 0
    for record in records:
        text = record.read_text(encoding="utf-8")
        front = yaml.safe_load(text.split("---")[1])
        assert front["reviewer_kind"] == "self" and "approved_by" not in front
        assert front["merge"] == "pending"
        criticals += len(re.findall(r"\|\s*critical\s*\|\s*open\s*\|", text))
    # three findings on two defects: no interlocks anywhere (raised in the design and the HAZOP
    # review) and one relief device against six relief cases
    assert criticals == 3


def test_the_entry_is_public_and_covered(manifest):
    assert manifest["id"] == "penicillin-g-1"
    assert manifest["families"] == ["bio-based-chemicals", "biopharmaceuticals"]
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["lca"]["source"] == "none", "there is no LCA: no footprint is claimed"
    product = [f for f in manifest["chemistry"]["outputs"] if f["role"] == "main-product"]
    assert len(product) == 1
    assert product[0]["chemical"] == "benzylpenicillin-potassium/bulk-crystalline"
    assert product[0]["note"].startswith("product:PROD")  # the LCA functional unit (ADR 0040)
    entries = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    covered = [e for e in entries if any(c["process"] == "penicillin-g-1" for c in e.get("covered_by", []))]
    assert [e["id"] for e in covered] == ["penicillin-g"]
