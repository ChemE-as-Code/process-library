"""btx-1 (#633): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- the feed is catalytic-reforming-1's reformate (its stream S29, lumped; #648) and the lean
  solvent 3.0 kg per kg of extractor feed;
- the product purities and the per-t figures of process.yaml, README.md and DESIGN.md;
- the energy per t of benzene, toluene and xylenes (steam, fired heat, pumps);
- the Tier 1 dataset is gone, the listed consumers link the Tier 2 dataset by its keys and the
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
    "toluene-disproportionation-1": ("feed:TOLF", "product:TOLUENE"),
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


def _supplier_reformate() -> dict[str, float]:
    """catalytic-reforming-1's stream S29 in btx-1's five lumps, mass fractions (D-003)."""
    root = KIT / "processes" / "catalytic-reforming-1"
    comps = {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml", root)["components"]}
    s29 = next(s for s in _load("process/flowsheet.yaml", root)["streams"] if s["id"] == "S29")
    x = s29["state"]["design"]["composition"]["values"]
    mass = {k: v * comps[k] for k, v in x.items()}
    total = sum(mass.values())
    lumps = {"BZ": ("A6",), "TOL": ("A7",), "XYL": ("A8",), "C9A": ("A9",)}
    out = {lump: sum(mass[k] for k in keys) / total for lump, keys in lumps.items()}
    out["NA"] = 1.0 - sum(out.values())
    return out


def test_feed_and_solvent_ratio(streams, materials):
    feed = streams["S1"]["composition"]["values"]
    for lump, fraction in _supplier_reformate().items():  # the linked supplier's reformate (#648)
        assert feed[lump] == pytest.approx(fraction, abs=6e-5), lump
    assert feed["BZ"] + feed["TOL"] + feed["XYL"] + feed["C9A"] == pytest.approx(0.7578)
    assert _kg(streams, materials, "S12")["SULF"] / _flow(streams, "S2") == pytest.approx(3.0, rel=1e-4)


def test_purities(streams, materials):
    for sid, comp, purity in (("S26", "BZ", 0.9986), ("S29", "TOL", 0.9988), ("S32", "XYL", 0.9986)):
        kg = _kg(streams, materials, sid)
        assert kg[comp] / sum(kg.values()) == pytest.approx(purity, abs=5e-5)
    benzene = _kg(streams, materials, "S26")
    assert 0.998 <= benzene["BZ"] / sum(benzene.values()) <= 0.9995  # LVOC BREF 99.8 to 99.95 %


def test_per_tonne_figures(streams, materials):
    btx = _btx(streams)
    assert btx == pytest.approx(47123, rel=1e-3)
    assert _flow(streams, "S26") == pytest.approx(886, rel=1e-3)  # 0.9 wt% benzene in the reformate
    per_t = lambda kg: kg / btx * 1000.0  # noqa: E731
    assert per_t(_flow(streams, "S1")) == pytest.approx(2122, abs=1)
    assert per_t(_flow(streams, "S7")) == pytest.approx(528, abs=1)
    assert per_t(_flow(streams, "S34")) == pytest.approx(594, abs=1)
    assert per_t(_flow(streams, "S21")) == pytest.approx(0.033, abs=0.001)
    assert per_t(_flow(streams, "S16")) == pytest.approx(0.029, abs=0.001)  # BREF 0.003 to 0.05 kg/t
    water = _flow(streams, "S24") / _flow(streams, "S10") * 1000.0
    assert water == pytest.approx(0.30, abs=0.005)  # 'a few hundred grams' per t of extract


def test_energy_per_tonne(streams):
    btx = _btx(streams)
    steam = sum(_duty(streams, q) for q in ("Q3", "Q5", "Q6", "Q9", "Q12"))
    assert steam / btx * 1000.0 == pytest.approx(681, abs=1)
    assert _duty(streams, "Q3") / btx * 1000.0 == pytest.approx(344, abs=1)
    assert _duty(streams, "Q1") / btx * 1000.0 == pytest.approx(394, abs=1)
    assert _duty(streams, "P1") / btx * 1000.0 == pytest.approx(4.0, abs=0.05)
    power = sum(_duty(streams, p) for p in ("P1", "P2", "P3"))  # pumps and fans (D-014, #1892)
    assert power / btx * 1000.0 == pytest.approx(11.2, abs=0.05)
    assert 11 <= power / btx * 1000.0 <= 72  # LVOC BREF Table 4.3, BB2 electrical energy
    air = sum(_duty(streams, q) for q in ("Q2", "Q7", "Q10", "Q13", "Q16", "Q17", "Q18", "Q19"))
    cw = sum(_duty(streams, q) for q in ("Q4", "Q8", "Q11", "Q14", "Q15"))
    assert air / btx * 1000.0 == pytest.approx(691, abs=1)
    assert cw / btx * 1000.0 == pytest.approx(388, abs=1)
    bb2 = (steam + power) / btx * 1000.0
    assert 633 <= bb2 <= 1564  # LVOC BREF Table 4.3, BTX extraction units
    assert bb2 == pytest.approx(692, abs=1)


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
