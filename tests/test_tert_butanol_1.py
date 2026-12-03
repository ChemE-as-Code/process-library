"""tert-butanol-1 (#155): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the raffinate is US 7 179 948 B2's raffinate I (45 wt% isobutene) in three parts, and the
  train converts 80 % of its isobutene, all of it the converted part S1;
- the design specifications hold (100 kt/a, 0.25 kg of recycled tert-butanol per kg of
  raffinate, 1.7 wt% water in the effluent); the distillate of C-201 sits near the azeotrope;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream;
- the LCI subdivides the raffinate and its consumer potassium-tert-butoxide-1 links the new
  dataset; the Tier 0 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "tert-butanol-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state: dict, comps, c: str) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_the_raffinate_is_the_patents_in_three_parts(streams, comps):
    """D-003: 45 wt% isobutene; the passing isobutene 0.25 and the inert C4 55/36 per kg converted."""
    s1, s2, s3 = (streams[s]["flow"]["value"] for s in ("S1", "S2", "S3"))
    assert s2 / s1 == pytest.approx(0.25, rel=1e-5)
    assert s3 / s1 == pytest.approx(55 / 36, rel=1e-5)
    assert _w(streams["S4"], comps, "IB") == pytest.approx(0.45, abs=1e-5)


def test_the_train_converts_the_booked_isobutene(streams, comps):
    """D-004, D-010: 80 % of the isobutene; what is converted is exactly feed:IBC (S1)."""
    ib_in = _kg(streams["S6"], comps)["IB"]
    ib_out = _kg(streams["S7"], comps)["IB"]
    assert 1 - ib_out / ib_in == pytest.approx(0.80, abs=1e-4)
    assert ib_in - ib_out == pytest.approx(streams["S1"]["flow"]["value"], rel=1e-4)
    assert ib_out == pytest.approx(streams["S2"]["flow"]["value"], rel=1e-4)


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-005, D-007."""
    assert streams["S12"]["flow"]["value"] * 8000 / 1000 == pytest.approx(100000, rel=1e-4)
    rec_tba = _kg(streams["S13"], comps)["TBA"]
    assert rec_tba / streams["S4"]["flow"]["value"] == pytest.approx(0.25, rel=1e-4)
    assert _w(streams["S7"], comps, "H2O") == pytest.approx(0.017, abs=1e-5)
    # the C-201 distillate near the azeotrope (88.24 wt% tert-butanol), on its tert-butanol-rich side
    assert 0.8824 < _w(streams["S10"], comps, "TBA") < 0.892
    assert _w(streams["S12"], comps, "TBA") == pytest.approx(0.9996, abs=1e-4)


def test_specific_consumptions_as_stated(streams, comps):
    """process.yaml and README.md: 0.757 kg isobutene, 0.244 kg water, 0.945 kWh steam per kg."""
    p = streams["S12"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(0.757, abs=5e-4)
    assert streams["S5"]["flow"]["value"] / p == pytest.approx(0.244, abs=5e-4)
    assert (_duty(streams, "Q2") + _duty(streams, "Q4")) / p == pytest.approx(0.945, abs=5e-4)
    cw = sum(_duty(streams, q) for q in ("Q1", "Q3", "Q5", "Q7")) / p
    assert cw == pytest.approx(0.997, abs=5e-4)
    assert _duty(streams, "Q6") / p == pytest.approx(0.047, abs=5e-4)
    assert (_duty(streams, "P1") + _duty(streams, "P2")) / p == pytest.approx(0.0033, abs=5e-5)
    for text in ("0.757 kg", "0.244 kg", "0.945 kWh"):
        assert text in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QP]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_subdivides_the_raffinate():
    """D-010: the converted isobutene carries the burden; the rest of the raffinate is free."""
    flows = {f["key"]: f for f in _load("lca/lca.yaml")["flows"]}
    for key in ("feed:IBU", "feed:C4I", "product:RAF2"):
        assert flows[key].get("free") is True, key
    assert "free" not in flows["feed:IBC"]
    link = _load("lca/mappings.yaml")["exchanges"]["feed:IBC"]["dataset"]
    assert link == {"path": "processes/butadiene-1/lca/datasets/butadiene-c4-extractive-distillation.yaml",
                    "product": "product:c4-raffinate"}
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:TBAP" for e in dataset["exchanges"])


def test_the_consumer_links_this_product():
    """potassium-tert-butoxide-1's make-up tert-butanol links the new dataset kg for kg."""
    kotbu = yaml.safe_load((KIT / "processes" / "potassium-tert-butoxide-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert kotbu["exchanges"]["feed:TBAF"]["dataset"] == {"path": "processes/tert-butanol-1/lca/dataset.yaml",
                                                          "product": "product:TBAP"}


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
