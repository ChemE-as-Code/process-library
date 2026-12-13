"""1-6-hexanediol-1 (#1423): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (30 kt/a, 1.5 kg methanol per kg acid, 4.5 mol fresh hydrogen
  per mol DMA) and the cycle gas holds about 349 mol hydrogen per mol DMA;
- R201's shares follow from US 8 124 815 B2 Example 1's crude and close the DMA balance; the
  product meets the stated purity and the plant closes its mass balance;
- DESIGN.md's duty table matches every energy stream, and the per-kg figures stated in
  process.yaml and README.md follow from the streams;
- the LCI links the three feeds to their library producers; the registries, coverage and
  benchmarks name the entry; the trip of D-009 is interlock I-01; it is public with CC-BY-4.0.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "1-6-hexanediol-1"
MW = {
    "AA": 146.142, "MEOH": 32.042, "H2O": 18.015, "MMA": 160.169, "DMA": 174.196, "H2": 2.016,
    "N2": 28.014, "HDO": 118.176, "MHC": 146.186, "HEXOL": 102.177, "HHHC": 232.320,
}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * MW[c] for c, v in x.items())
        return {c: flow * v * MW[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict) -> dict[str, float]:
    return {c: v / MW[c] for c, v in _kg(state).items()}


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def test_design_specifications_hold(streams):
    """D-002, D-004, D-005: 30 kt/a; 1.5 kg/kg methanol; 4.5 mol/mol fresh hydrogen; 349 at R-201."""
    assert _kg(streams["S33"])["HDO"] * 8000 / 1000 == pytest.approx(30000, rel=1e-4)
    assert _kg(streams["S4"])["MEOH"] / _kg(streams["S1"])["AA"] == pytest.approx(1.5, rel=1e-4)
    assert _kmol(streams["S12"])["H2"] / _kmol(streams["S14"])["DMA"] == pytest.approx(4.5, rel=1e-4)
    n17 = _kmol(streams["S17"])
    assert n17["H2"] / n17["DMA"] == pytest.approx(349.4, abs=0.5)


def test_hydrogenation_shares_from_the_crude():
    """process/reactions.yaml: the shares of SRC-1's crude, with the unconverted DMA, sum to 1."""
    rx = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    shares = sum(rx[k]["conversion"]["value"] for k in ("H1", "H2", "H3", "H4"))
    assert 1.0 - shares == pytest.approx(0.00099, abs=2e-5)  # 0.1 wt% DMA in the crude
    hdo, mhc, hhhc, hexol, dma = 68 / 118.176, 0.5 / 146.186, 0.06 / 232.320, 0.3 / 102.177, 0.1 / 174.196
    c6 = hdo + mhc + 2 * hhhc + hexol + dma
    assert rx["H1"]["conversion"]["value"] == pytest.approx(hdo / c6, abs=1e-5)
    assert rx["E1"]["conversion"]["value"] + rx["E2"]["conversion"]["value"] == pytest.approx(1.0)


def test_purity_yield_and_mass_balance(streams):
    """D-007, D-010: 99.91 wt% HDO; 97.4 % yield on adipic acid; the plant closes."""
    kg = _kg(streams["S33"])
    assert kg["HDO"] / sum(kg.values()) == pytest.approx(0.9991, abs=1e-4)
    assert _kmol(streams["S33"])["HDO"] / _kmol(streams["S1"])["AA"] == pytest.approx(0.9744, abs=5e-4)
    ins = sum(streams[s]["flow"]["value"] for s in ("S1", "S2", "S12"))
    outs = sum(streams[s]["flow"]["value"] for s in ("S22", "S30", "S33", "S34", "S35"))
    assert ins == pytest.approx(outs, rel=1e-4)


def test_design_table_matches_energy_streams(streams):
    """DESIGN.md D-008 lists every duty as in the flowsheet."""
    design = _text("DESIGN.md")
    for sid in [f"Q{i}" for i in range(1, 19)] + [f"P{i}" for i in range(1, 5)]:
        assert f"| {sid} | {_duty(streams, sid):.1f} |" in design, sid


def test_specific_consumptions_as_stated(streams):
    """process.yaml and README.md: the per-kg figures follow from the streams."""
    p = streams["S33"]["flow"]["value"]
    assert streams["S1"]["flow"]["value"] / p == pytest.approx(1.268, abs=5e-4)
    assert streams["S2"]["flow"]["value"] / p == pytest.approx(0.031, abs=5e-4)
    assert streams["S12"]["flow"]["value"] / p == pytest.approx(0.0798, abs=5e-5)
    steam = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q7", "Q10", "Q12", "Q14", "Q16")) / p
    assert steam == pytest.approx(2.75, abs=5e-3)
    power = sum(_duty(streams, q) for q in ("P1", "P2", "P3", "P4", "P5")) / p
    assert power == pytest.approx(0.315, abs=5e-4)
    for text in (_text("process.yaml"), _text("README.md")):
        assert "1.268 kg adipic acid" in text and "0.315 kWh" in text and "99.91 wt%" in text


def test_lci_links_the_library_producers():
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:AAF"]["dataset"]["path"] == "processes/adipic-acid-1/lca/dataset.yaml"
    assert maps["feed:MEOHF"]["dataset"]["path"] == "processes/methanol-1/lca/dataset.yaml"
    assert maps["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    for key in ("product:PURGE", "product:LIGHTS", "product:RESID"):
        # wastes burnt with heat recovery: cut off at energy recovery, never a supply (ADR 0042, ADR 0054)
        assert maps[key]["use"] == "energy-recovery" and "dataset" not in maps[key]


def test_trip_of_d009_is_interlock_i01():
    ce = _load("control/cause-effect.yaml")["interlocks"]
    i01 = next(i for i in ce if i["id"] == "I-01")
    assert {e["tag"] for e in i01["effects"]} == {"P-201", "K-201"}
    assert "D-009" in i01["notes"]


def test_registries_coverage_and_benchmarks():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert "hexane-1-6-diol" in chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "1-6-hexanediol")
    assert entry["covered_by"][0]["process"] == "1-6-hexanediol-1"
    aa = next(e for e in cov if e["id"] == "adipic-acid")
    assert "1-6-hexanediol" in aa["feeds"]
    bench = (KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8")
    assert "process: 1-6-hexanediol-1" in bench and "hdo-specific-hydrogen" in bench
    assert "1-6-hexanediol-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "requires: cheme-as-code>=1.14" in (PROCESS / "plant.yaml").read_text(encoding="utf-8")
