"""sulfur-recovery-1 (#623): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion step or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the stage recoveries (thermal, after the two Claus stages, overall 98.5 %) and the H2S burnt;
- the design specifications hold (100 t/d, 1.5 mol% H2S after the Claus stages, 1 mol O2 per mol
  H2S at the oxidation reactor, 2 mol% O2 in the flue gas);
- the per-t figures of process.yaml and README.md follow from the streams; DESIGN.md's duty
  table matches every energy stream;
- the functional unit and multi-functionality decision (D-010): the acid gas free, the steam
  co-products without an inventory_key, exergy allocation; the cut-off exclusion of the refineries'
  H2S and the consumers' links; the Tier 1 dataset is gone;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "sulfur-recovery-1"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    assert comp["basis"] == "mole_fraction"
    x = {c: v for c, v in comp["values"].items() if v > 0}
    total = state["flow"]["value"] / sum(x[c] * comps[c]["molar_mass"] for c in x)
    return {c: total * v for c, v in x.items()}


def _x(state: dict, comps, c: str) -> float:
    n = _kmol(state, comps)
    return n.get(c, 0.0) / sum(n.values())


def _sulfur(streams, comps, sid: str) -> float:
    """kmol/h of S atoms in a liquid sulfur stream."""
    return 8 * _kmol(streams[sid], comps)["S8"]


def test_stage_recoveries(streams, comps):
    """D-006: thermal 67.07 %, 95.16 % after the Claus stages, 98.50 % overall; 31.9 % of the H2S burnt."""
    s_in = _kmol(streams["S1"], comps)["H2S"]
    cum = 0.0
    expected = {"S8": 67.07, "S12": 91.50, "S16": 95.16, "S23": 98.50}
    for sid, value in expected.items():
        cum += _sulfur(streams, comps, sid)
        assert 100 * cum / s_in == pytest.approx(value, abs=0.01), sid
    burnt = (s_in - _kmol(streams["S5"], comps)["H2S"]) / s_in
    assert burnt == pytest.approx(0.3194, abs=5e-4)
    # inside the sources' ranges: thermal 65-70 % (AP-42, SRC-3), two Claus reactors 95-96.5 % typical (BREF)
    assert 65 <= expected["S8"] <= 70
    assert 95 <= expected["S16"] <= 96.5


def test_design_specifications_hold(streams, comps):
    assert streams["S28"]["flow"]["value"] * 24 / 1000 == pytest.approx(100, rel=1e-4)
    assert _x(streams["S15"], comps, "H2S") == pytest.approx(0.015, abs=1e-6)
    n19 = _kmol(streams["S19"], comps)
    assert n19["O2"] / n19["H2S"] == pytest.approx(1.0, rel=1e-4)
    assert _x(streams["S26"], comps, "O2") == pytest.approx(0.02, abs=1e-6)
    # the incinerator burns every H2S and sulfur vapour
    n26 = _kmol(streams["S26"], comps)
    assert n26.get("H2S", 0.0) == 0.0 and n26.get("S8", 0.0) == 0.0


def test_per_t_figures_as_stated(streams, comps):
    t = streams["S28"]["flow"]["value"] / 1000
    assert streams["S1"]["flow"]["value"] / t == pytest.approx(1269, abs=0.6)
    h2s = _kmol(streams["S1"], comps)["H2S"] * comps["H2S"]["molar_mass"]
    assert h2s / t == pytest.approx(1079, abs=0.6)
    air = sum(streams[s]["flow"]["value"] for s in ("S2", "S17", "S25"))
    assert air / t == pytest.approx(3737, abs=1)
    assert streams["S24"]["flow"]["value"] / t == pytest.approx(56.5, abs=0.05)
    power = sum(streams[p]["duty"]["value"] for p in ("P1", "P2", "P3"))
    assert power / t == pytest.approx(45.2, abs=0.05)
    assert streams["Q1"]["duty"]["value"] / t == pytest.approx(1278, abs=0.6)
    lp = sum(streams[q]["duty"]["value"] for q in ("Q5", "Q6", "Q7", "Q8"))
    assert lp / t == pytest.approx(610, abs=0.6)
    n26 = _kmol(streams["S26"], comps)
    assert n26["SO2"] * comps["SO2"]["molar_mass"] / t == pytest.approx(30.4, abs=0.05)
    assert n26["CO2"] * comps["CO2"]["molar_mass"] / t == pytest.approx(317, abs=0.6)
    for text in ("1079 kg", "56.5 kg", "45.2 kWh", "1278 kWh", "30.4 kg", "317 kg", "98.5 %"):
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QP]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(streams[sid]["duty"]["value"], abs=0.06), sid


def test_functional_unit_and_multifunctionality():
    """D-010: acid gas free, sulfur the functional unit, steam by exergy without an inventory_key."""
    lca = _load("lca/lca.yaml")
    flows = {f["key"]: f for f in lca["flows"]}
    assert flows["feed:AG"].get("free") is True
    assert lca["functional_unit"]["product"] == "SULF"
    assert lca["allocation"]["method"] == "exergy"
    assert set(lca["allocation"]["coproducts"]) == {"SULF", "HPS", "LPS"}
    outputs = {o.get("inventory_key"): o for o in _load("process.yaml")["chemistry"]["outputs"]}
    assert outputs["product:SULF"]["chemical"] == "sulfur"
    steam = [o for o in _load("process.yaml")["chemistry"]["outputs"] if o["chemical"] == "steam"]
    assert len(steam) == 2 and all("inventory_key" not in o for o in steam)
    assert not (PROCESS / "lca" / "datasets").exists()


def test_links_of_the_library():
    shared = _load("lci/mappings.yaml", KIT)
    assert "acid-gas-to-sulfur-recovery" in shared["cutoff_exclusions"]
    assert "acid-gas-to-sulfur-recovery" in shared["substitution"]["technosphere"]
    ht = _load("processes/hydrotreating-1/lca/mappings.yaml", KIT)["exchanges"]
    hc = _load("processes/hydrocracking-1/lca/mappings.yaml", KIT)["exchanges"]
    assert ht["output:hydrogen-sulfide"]["use"] == "acid-gas-to-sulfur-recovery"
    # hydrocracking-1 is Tier 2 since process-library#651: the key is its generated dataset's
    assert hc["product:H2S"]["use"] == "acid-gas-to-sulfur-recovery"
    target = {"path": "processes/sulfur-recovery-1/lca/dataset.yaml", "product": "product:SULF"}
    for consumer in ("sulfuric-acid-1", "thionyl-chloride-1"):
        assert _load(f"processes/{consumer}/lca/mappings.yaml", KIT)["exchanges"]["feed:SULFUR"]["dataset"] == target
    dataset = _load("lca/dataset.yaml")
    assert any(e["key"] == "product:SULF" for e in dataset["exchanges"])


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")
