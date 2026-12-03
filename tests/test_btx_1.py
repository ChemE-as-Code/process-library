"""btx-1 (#633): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the feed is the DOE slate and the lean solvent 3.0 kg per kg of extractor feed;
- the product purities and the per-t figures of process.yaml, README.md and DESIGN.md;
- the energy per t of benzene, toluene and xylenes (steam, fired heat, pumps);
- the Tier 1 dataset is gone, the seven consumers link the Tier 2 dataset by its keys and the
  benchmark binds it.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "btx-1"
CONSUMERS = {
    "acrylic-acid-1": ("feed:TOL", "product:TOLUENE"),
    "benzyl-alcohol-1": ("feed:TOLF", "product:TOLUENE"),
    "benzyl-bromide-1": ("feed:TOL", "product:TOLUENE"),
    "benzyl-chloride-1": ("feed:TOL", "product:TOLUENE"),
    "methyltriphenylphosphonium-bromide-1": ("feed:TOL", "product:TOLUENE"),
    "p-toluenesulfonyl-chloride-1": ("feed:TOL", "product:TOLUENE"),
    "nitrobenzene-1": ("feed:BZF", "product:BENZENE"),
}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in x.items()}
    mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _flow(streams: dict, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def _duty(streams: dict, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def _btx(streams) -> float:
    return _flow(streams, "S26") + _flow(streams, "S29") + _flow(streams, "S32")


def test_feed_and_solvent_ratio(streams, materials):
    feed = streams["S1"]["composition"]["values"]
    assert feed["BZ"] == 0.085 and feed["TOL"] == 0.263 and feed["XYL"] == 0.261
    assert feed["BZ"] + feed["TOL"] + feed["XYL"] + feed["C9A"] == pytest.approx(0.743)
    assert _kg(streams, materials, "S12")["SULF"] / _flow(streams, "S2") == pytest.approx(3.0, rel=1e-4)


def test_purities(streams, materials):
    for sid, comp, purity in (("S26", "BZ", 0.9989), ("S29", "TOL", 0.9986), ("S32", "XYL", 0.9988)):
        kg = _kg(streams, materials, sid)
        assert kg[comp] / sum(kg.values()) == pytest.approx(purity, abs=5e-5)
    benzene = _kg(streams, materials, "S26")
    assert 0.998 <= benzene["BZ"] / sum(benzene.values()) <= 0.9995  # LVOC BREF 99.8 to 99.95 %


def test_per_tonne_figures(streams, materials):
    btx = _btx(streams)
    assert btx == pytest.approx(60043, rel=1e-3)
    per_t = lambda kg: kg / btx * 1000.0  # noqa: E731
    assert per_t(_flow(streams, "S1")) == pytest.approx(1666, abs=1)
    assert per_t(_flow(streams, "S7")) == pytest.approx(440, abs=1)
    assert per_t(_flow(streams, "S34")) == pytest.approx(226, abs=1)
    assert per_t(_flow(streams, "S21")) == pytest.approx(0.031, abs=0.001)
    assert per_t(_flow(streams, "S16")) == pytest.approx(0.027, abs=0.001)  # BREF 0.003 to 0.05 kg/t
    water = _flow(streams, "S24") / _flow(streams, "S10") * 1000.0
    assert water == pytest.approx(0.30, abs=0.005)  # 'a few hundred grams' per t of extract


def test_energy_per_tonne(streams):
    btx = _btx(streams)
    steam = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q6", "Q9", "Q12"))
    assert steam / btx * 1000.0 == pytest.approx(662, abs=1)
    assert _duty(streams, "Q3") / btx * 1000.0 == pytest.approx(342, abs=1)
    assert _duty(streams, "Q1") / btx * 1000.0 == pytest.approx(310, abs=1)
    assert _duty(streams, "P1") / btx * 1000.0 == pytest.approx(3.6, abs=0.05)
    bb2 = (steam + _duty(streams, "P1")) / btx * 1000.0
    assert 633 <= bb2 <= 1564  # LVOC BREF Table 4.3, BTX extraction units


def test_tier1_dataset_removed_and_consumers_linked():
    assert not (PROCESS / "lca" / "datasets").exists()
    keys = {e["key"] for e in _load("lca/dataset.yaml")["exchanges"]}
    for consumer, (key, product) in CONSUMERS.items():
        link = _load("lca/mappings.yaml", KIT / "processes" / consumer)["exchanges"][key]["dataset"]
        assert link == {"path": "processes/btx-1/lca/dataset.yaml", "product": product}, consumer
        assert product in keys
    bench = _load("benchmarks/aromatics.yaml", KIT)
    bound = next(d for d in bench["datasets"] if d["process"] == "btx-1")
    assert bound["dataset"] == _load("lca/dataset.yaml")["id"]
    reformate = _load("lca/mappings.yaml")["exchanges"]["feed:RFF"]["dataset"]
    assert (KIT / reformate["path"]).is_file()
