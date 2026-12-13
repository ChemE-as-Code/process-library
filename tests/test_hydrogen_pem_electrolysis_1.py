"""hydrogen-pem-electrolysis-1 (#117): the folder's stated numbers against its own flowsheet.

Fast, without core: the flowsheet's streams (propagated by core and given by scripts/balance.py)
and process/cells.yaml are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- the cells: 28 000 x 2000 A x 1.996 V on W0, the lifetime average of SRC-2's 1.9 V and 4.8 mV
  per 1000 h over 40 000 h; the Faradaic efficiency and crossover follow from SRC-1's 1.3 %
  crossover with the ASSUMED quarter reaching the anode gas;
- the cathode outlet carries Faraday's hydrogen less the crossover, the anode gas stays below
  half the lower flammability limit (SRC-1: about 2 % H2 in O2);
- the product is about 50 t/d of dry hydrogen at 3000 kPa(a) with ppm oxygen;
- the electricity adds up to the system figure, close to SRC-2's 57.5 kWh/kg;
- hydrogen and oxygen atoms balance over the plant;
- the LCI links the water to demineralised-water-1 and the power to the wind entry, and the
  e-fuel consumers link their hydrogen to this dataset;
- the source register, decisions and core limits are present; public with CC-BY-4.0.

Slow, with core (marked ``engineering``): core's cell model reproduces W0 and the cathode
hydrogen of the flowsheet.
"""

from __future__ import annotations

import csv
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "hydrogen-pem-electrolysis-1"
F = 96485.33212
ATOMS = {"H2": {"H": 2}, "O2": {"O": 2}, "H2O": {"H": 2, "O": 1}}


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def materials() -> dict:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def cell() -> dict:
    return _load("process/cells.yaml")["cells"][0]


def kmol(state: dict, materials: dict) -> dict[str, float]:
    """Component molar flows (kmol/h) of a stream given in mole fractions and kg/h."""
    comp = state["composition"]
    assert comp["basis"] == "mole_fraction"
    x = {k: float(v) for k, v in comp["values"].items()}
    mean = sum(v * materials[k]["molar_mass"] for k, v in x.items())
    return {k: state["flow"]["value"] / mean * v for k, v in x.items()}


def _duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"]
            if s.get("kind") == "energy" and "state" in s and "duty" in s["state"]["design"]}


def test_cells_at_the_lifetime_average(cell, sheet):
    v = cell["voltage"]["value"]
    assert v == pytest.approx(1.9 + 0.0048 * 40000 / 2 / 1000)           # SRC-2: 1.9 V, 4.8 mV/kh, 40 000 h
    assert 280 * v == pytest.approx(559, abs=1) and 500 < 280 * v < 600   # SRC-1 section 4.1
    assert cell["current"]["value"] / cell["active_area"]["value"] == pytest.approx(2.0)  # A/cm2
    w0 = cell["cells"] * cell["current"]["value"] * v / 1000
    assert _duties(sheet)["W0"] == pytest.approx(w0, abs=0.01)
    # 1.3 % crossover (SRC-1 section 4.6), a quarter of it to the anode gas (ASSUMED, D-004)
    fe = cell["faradaic_efficiency"]["value"]
    assert fe == pytest.approx(1 - 0.013 * 0.75, abs=1e-6)
    assert cell["crossover"]["H2"] == pytest.approx(0.013 * 0.25 / fe, abs=1e-6)


def test_stack_outlets_and_hydrogen_in_oxygen(cell, streams, materials):
    n_th = cell["cells"] * cell["current"]["value"] / (2 * F) * 3.6       # kmol/h the current makes
    cath = kmol(streams["S5"], materials)
    an = kmol(streams["S6"], materials)
    assert cath["H2"] == pytest.approx(n_th * (1 - 0.013), rel=1e-6)
    assert an["H2"] / (an["H2"] + an["O2"]) == pytest.approx(0.00653, abs=2e-5)
    assert an["H2"] / (an["H2"] + an["O2"]) < 0.02                       # below SRC-1's ~2 % (half the LFL)
    # the hydrogen dissolved in the dragged water is SRC-1's 0.3 % (D-007)
    rec = next(s for s in _load("process/flowsheet.yaml")["steps"] if s["id"] == "V102")
    assert rec["recovery"]["outlets"]["gas"]["H2"] == pytest.approx(0.997)


def test_product(streams, materials):
    s18 = streams["S18"]
    assert s18["flow"]["value"] == pytest.approx(2070.5, abs=0.1)
    assert s18["flow"]["value"] * 24 / 1000 == pytest.approx(49.7, abs=0.05)   # SRC-2: 50 t/d
    y = s18["composition"]["values"]
    assert y["H2"] >= 0.99999 and y["H2O"] == 0.0
    assert y["O2"] * 1e6 == pytest.approx(5.0, abs=0.5)
    assert s18["pressure"]["value"] == pytest.approx(3000.0)                 # SRC-1, SRC-2: 30 bar


def test_electricity_matches_the_system_figure(sheet, streams):
    duty = _duties(sheet)
    total = sum(duty[k] for k in ("W1", "W2", "W3", "W4", "W5"))
    sec = total / streams["S18"]["flow"]["value"]
    assert sec == pytest.approx(57.31, abs=0.01)
    assert sec == pytest.approx(57.5, rel=0.01)                              # SRC-2, lifetime average
    assert duty["W1"] == pytest.approx(duty["W0"] / 0.95, abs=0.01)          # SRC-1 Eq. 15
    assert duty["Q1"] == pytest.approx(duty["W1"] - duty["W0"], abs=0.01)
    assert duty["Q3"] == pytest.approx(duty["Q2"] + duty["W2"], abs=0.01)


def test_atom_balance(streams, materials):
    inflow = [kmol(streams["S1"], materials)]
    outflow = [kmol(streams[s], materials) for s in ("S18", "S7", "S15")]

    def atoms(flows, el):
        return sum(n * ATOMS[c].get(el, 0) for f in flows for c, n in f.items())

    for el in ("H", "O"):
        assert atoms(outflow, el) == pytest.approx(atoms(inflow, el), rel=2e-5)


def test_stated_numbers(sheet, streams):
    readme, design, manifest = _text("README.md"), _text("DESIGN.md"), _text("process.yaml")
    with (PROCESS / "lca" / "results.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    total = {r["scenario"]: float(r["impact"]) for r in rows if r["key"] == "total"}
    for text in (readme, design, manifest):
        assert f"{total['baseline']:.2f} kg CO2-eq" in text
        assert f"{total['grid-de']:.1f}" in text
    sec = sum(_duties(sheet)[k] for k in ("W1", "W2", "W3", "W4", "W5")) / streams["S18"]["flow"]["value"]
    for text in (readme, design, manifest):
        assert f"{sec:.2f} kWh" in text or f"{sec:.1f} kWh" in text
    water = streams["S1"]["flow"]["value"] / streams["S18"]["flow"]["value"]
    for text in (readme, design, manifest):
        assert f"{water:.2f} kg" in text


def test_lci_links():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert mappings["feed:POWER"]["use"] == "electricity-wind-onshore"
    shared = _load("lci/mappings.yaml", KIT)["technosphere"]["electricity-wind-onshore"]
    assert shared["open"] == {**shared["open"], "activity": "electricity-wind-onshore", "fallback": "GLO"}
    opened = _load("lci/open/electricity-renewable.yaml", KIT)["activities"][0]
    factor = _load("lca/factors.yaml")["factors"][0]
    assert opened["emissions"][0]["amount"] == factor["values"]["climate-change"] == 0.011  # IPCC AR5
    dataset = _load("lca/dataset.yaml")
    assert dataset["id"].startswith("hydrogen-by-pem-water-electrolysis")
    link = {"path": "processes/hydrogen-pem-electrolysis-1/lca/dataset.yaml", "product": "product:H2"}
    assert _load("processes/e-methane-1/lca/mappings.yaml", KIT)["exchanges"]["feed:H2"]["dataset"] == link
    fuels = _load("processes/e-fuels-1/lca/mappings.yaml", KIT)["exchanges"]
    assert fuels["feed:H2"]["dataset"] == link and fuels["feed:H2HC"]["dataset"] == link


def test_register_decisions_limits_publication():
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    for i in range(1, 8):
        assert f"| SRC-{i} |" in design
    for i in range(1, 14):
        assert f"## D-{i:03d} " in design
    for i in range(1, 6):
        assert f"**L-{i}**" in design
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert (PROCESS / "NOTICE.md").is_file()


def _cheme() -> str | None:
    return shutil.which("cheme")


@pytest.mark.engineering
@pytest.mark.skipif(_cheme() is None and not os.environ.get("ATLAS_REQUIRE_CORE"),
                    reason="needs cheme-as-code (core) for the cell model")
def test_core_cell_model_reproduces_the_flowsheet(sheet, streams, materials):
    out = subprocess.run([_cheme() or "cheme", "process", "cell", "--json"], cwd=PROCESS,
                         capture_output=True, text=True, check=True)
    cell = json.loads(out.stdout)["cells"][0]
    assert not cell["refused"]
    assert cell["power_kw"] == pytest.approx(_duties(sheet)["W0"], abs=0.01)
    cath = kmol(streams["S5"], materials)["H2"] * materials["H2"]["molar_mass"]
    assert cell["products"]["H2"]["outlet_kg_h"] == pytest.approx(cath, rel=1e-5)
    an = kmol(streams["S6"], materials)["H2"] * materials["H2"]["molar_mass"]
    assert cell["products"]["H2"]["crossover_kg_h"] == pytest.approx(an, rel=1e-4)
