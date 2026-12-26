"""ethylene-oxide-1 (#670): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
process.yaml and lca/ are checked against them:

- R101's conversions are 9 % per pass at 85 % selectivity, inside the BREF LVOC 2017 ranges;
- the reactor feed meets US 7 193 094 B2 Example 1 (28 mol% ethylene, 7.4 mol% oxygen, 5.2 mol%
  CO2), and the product rate is 160 kt/a;
- the plant closes its mass balance, and the product meets the purity stated;
- the specific consumptions stated in process.yaml follow from the streams and lie inside the
  BREF's ranges;
- DESIGN.md's duty table matches every energy stream;
- the LCI links ethylene to ethylene-1 and oxygen to asu-1, and ethanolamines-1 takes its
  ethylene oxide from this dataset;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ethylene-oxide-1"
MW = {"C2H4": 28.054, "C2H6": 30.070, "CH4": 16.043, "O2": 31.998, "AR": 39.95, "CO2": 44.009,
      "H2O": 18.015, "EO": 44.053, "MEG": 62.068}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _flowsheet() -> dict:
    return _load("process/flowsheet.yaml")


def _streams() -> dict:
    return {s["id"]: s for s in _flowsheet()["streams"]}


def _flow(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["flow"]["value"]


def _kmol(sid: str) -> dict[str, float]:
    st = _streams()[sid]["state"]["design"]
    x = st["composition"]["values"]
    if st["composition"]["basis"] == "mole_fraction":
        total = st["flow"]["value"] / sum(x[c] * MW[c] for c in x)
        return {c: total * x[c] for c in x}
    return {c: st["flow"]["value"] * x[c] / MW[c] for c in x}


def _utility(terminal: str) -> float:
    """kW of every energy stream from or to a utility terminal."""
    ids = [s["id"] for s in _flowsheet()["streams"]
           if s.get("kind") == "energy" and terminal in (s["from"].split(".")[0], s["to"].split(".")[0])]
    return sum(_duty(sid) for sid in ids)


def _mole_fraction(sid: str, comp: str) -> float:
    n = _kmol(sid)
    return n.get(comp, 0.0) / sum(n.values())


def _duty(sid: str) -> float:
    return _streams()[sid]["state"]["design"]["duty"]["value"]


def test_reactor_conversion_and_selectivity() -> None:
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    eox, comb = reactions["EOX"]["conversion"]["value"], reactions["COMB"]["conversion"]["value"]
    assert eox + comb == pytest.approx(0.09)
    assert eox / (eox + comb) == pytest.approx(0.85)
    s7, s8 = _kmol("S7"), _kmol("S8")
    assert 1 - s8["C2H4"] / s7["C2H4"] == pytest.approx(0.09, abs=1e-5)
    assert (s8["EO"] - s7["EO"]) / (s7["C2H4"] - s8["C2H4"]) == pytest.approx(0.85, abs=1e-4)


def test_reactor_feed_meets_the_patent() -> None:
    assert _mole_fraction("S7", "C2H4") == pytest.approx(0.28, abs=1e-4)
    assert _mole_fraction("S7", "O2") == pytest.approx(0.074, abs=1e-4)
    assert _mole_fraction("S7", "CO2") == pytest.approx(0.052, abs=1e-4)
    assert _streams()["S7"]["state"]["design"]["pressure"]["value"] == 1870


def test_product_rate_and_purity() -> None:
    eo_kg = _kmol("S32")["EO"] * MW["EO"]
    assert eo_kg * 8000 / 1000 == pytest.approx(160000, rel=1e-4)
    assert 100 * eo_kg / _flow("S32") == pytest.approx(99.998, abs=0.001)


def test_plant_mass_balance() -> None:
    inputs = _flow("S1") + _flow("S2") + _flow("S5")
    outputs = _flow("S11") + _flow("S19") + _flow("S32") + _flow("S33") + _flow("S34")
    assert inputs == pytest.approx(outputs, rel=1e-4)


def test_specific_consumptions_stated_and_inside_the_bref() -> None:
    product = _flow("S32")
    ethylene, oxygen = _flow("S1") / product, _flow("S5") / product
    co2 = _kmol("S19")["CO2"] * MW["CO2"] / product
    assert (round(ethylene, 3), round(oxygen, 3), round(co2, 3)) == (0.770, 0.761, 0.352)
    assert 0.70 <= ethylene <= 0.85 and 0.60 <= oxygen <= 1.10 and 0.22 <= co2 <= 0.86
    # every energy stream of the utility, so that a new one is counted (C-103's trim and C-106 included)
    power, cw, mps = (_utility(u) / product for u in ("POWER", "CW", "MPS"))
    # with the EO stripper's 303 K reflux, the chilled overhead trim and the light-ends reabsorber
    # (DESIGN.md D-015, D-019)
    assert (round(power, 3), round(cw, 2), round(mps, 3)) == (0.234, 3.07, 0.441)
    manifest = (PROCESS / "process.yaml").read_text(encoding="utf-8")
    for stated in ("0.770 kg ethylene", "0.761 kg oxygen", "0.441 kWh", "0.234 kWh", "3.07 kWh", "0.352 kg CO2"):
        assert stated in manifest, stated


def test_design_table_matches_energy_streams() -> None:
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    rows = dict(re.findall(r"^\| ([QP]\d+) \| ([\d.]+) \|", text, re.M))
    energy = [s["id"] for s in _flowsheet()["streams"] if s.get("kind") == "energy"]
    assert sorted(rows) == sorted(energy)
    for sid in energy:
        assert float(rows[sid]) == pytest.approx(_duty(sid), abs=0.05), sid


def test_lci_links_and_consumer() -> None:
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ETH"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert mappings["feed:OXY"]["dataset"] == {"path": "processes/asu-1/lca/dataset.yaml", "product": "product:GOXP"}
    consumer = yaml.safe_load((KIT / "processes" / "ethanolamines-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert consumer["exchanges"]["feed:EOF"]["dataset"] == {"path": "processes/ethylene-oxide-1/lca/dataset.yaml", "product": "product:EOP"}
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"product:EOP", "feed:ETH", "feed:OXY", "feed:MET", "feed:MPS", "feed:POWER"} <= keys


def test_public_and_core_pin() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
