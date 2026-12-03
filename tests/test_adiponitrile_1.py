"""adiponitrile-1 (#673): the folder's stated numbers against its own flowsheet and cells.

Fast and without core: the flowsheet's streams (propagated by core and given by
scripts/balance.py) and process/cells.yaml are read as YAML, and the statements the folder makes
in DESIGN.md, README.md and process.yaml are checked against them:

- the reactions balance their elements, and the selectivities use up the acrylonitrile;
- the cells' current efficiencies follow from the selectivities and add up to 1, and their
  current forms the flowsheet's adiponitrile;
- the organic phase is about US 4 789 442 A Example 1's, the off-gas holds 8 mol% oxygen;
- the specific consumptions and the energy totals per kg are the stated ones;
- hexamethylenediamine-1 links its adiponitrile to this entry's product.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "adiponitrile-1"
ATOMS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999}
FARADAY = 96485.33212


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def materials() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, materials: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mole_fraction":
        mass = {k: v * materials[k]["molar_mass"] for k, v in x.items()}
        total = sum(mass.values())
        x = {k: v / total for k, v in mass.items()}
    return {k: flow * v for k, v in x.items()}


def _kmol(streams, materials, sid) -> dict[str, float]:
    return {k: v / materials[k]["molar_mass"] for k, v in _kg(streams, materials, sid).items()}


def _duty(streams, sid: str) -> float:
    return float(streams[sid]["duty"]["value"])


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def test_reactions_balance_their_elements(materials):
    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for comp, nu in r["stoichiometry"].items():
            for el, n in _atoms(materials[comp]["formula"]).items():
                total[el] = total.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), (r["id"], total)


def test_selectivities_use_up_the_acrylonitrile(sheet):
    step = next(s for s in sheet["steps"] if s["id"] == "EL101")
    p = step["selectivity"]["products"]
    assert 2 * p["ADN"] + p["PN"] + 3 * p["TCH"] == pytest.approx(1.0, abs=1e-9)
    assert 2 * p["ADN"] == pytest.approx(0.89)          # US 4 789 442 A: 88.5-89.5 %


def test_current_efficiencies_follow_from_the_selectivities(sheet):
    p = next(s for s in sheet["steps"] if s["id"] == "EL101")["selectivity"]["products"]
    cell = _load("process/cells.yaml")["cells"][0]
    electrons = {"ADN": 2 * p["ADN"], "PNR": 2 * p["PN"], "TRI": 2 * p["TCH"], "HER": 2 * p["H2"]}
    total = sum(electrons.values())
    assert cell["faradaic_efficiency"]["value"] == pytest.approx(electrons["ADN"] / total, rel=1e-5)
    side = {s["reaction"]: s["current_fraction"]["value"] for s in cell["side_reactions"]}
    for rx in ("PNR", "TRI", "HER"):
        assert side[rx] == pytest.approx(electrons[rx] / total, rel=1e-4), rx
    assert cell["faradaic_efficiency"]["value"] + sum(side.values()) == pytest.approx(1.0, abs=1e-6)


def test_the_cells_current_forms_the_flowsheets_adiponitrile(streams, materials):
    cell = _load("process/cells.yaml")["cells"][0]
    formed = _kmol(streams, materials, "S4")["ADN"]                  # kmol/h, the extent of EHD
    current = cell["cells"] * cell["current"]["value"] * 1000.0      # A
    extent = cell["faradaic_efficiency"]["value"] * current / (2 * FARADAY) * 3.6  # kmol/h
    assert extent == pytest.approx(formed, rel=2e-5)
    assert current / cell["cells"] / cell["active_area"]["value"] == pytest.approx(2000.0, rel=1e-3)
    p_dc = cell["cells"] * cell["current"]["value"] * cell["voltage"]["value"]   # kW
    assert _duty(streams, "P2") == pytest.approx(p_dc, rel=1e-5)


def test_organic_phase_and_off_gas(streams, materials):
    org = _kg(streams, materials, "S10")
    total = sum(org.values())
    assert org["H2O"] / total == pytest.approx(0.12, abs=1e-4)      # spec water
    assert org["AN"] / total == pytest.approx(0.290, abs=0.005)      # source about 0.28
    assert org["ADN"] / total == pytest.approx(0.522, abs=0.005)     # source about 0.50
    off = streams["S7"]["composition"]["values"]
    assert off["O2"] == pytest.approx(0.08, abs=1e-5)                 # spec nitrogen


def test_specific_numbers_per_kg(streams, materials):
    product = float(streams["S16"]["flow"]["value"])
    assert _kg(streams, materials, "S16")["ADN"] == pytest.approx(12500.0, rel=1e-6)
    assert float(streams["S1"]["flow"]["value"]) / product == pytest.approx(1.1465, abs=5e-4)
    assert float(streams["S2"]["flow"]["value"]) / product == pytest.approx(0.326, abs=5e-4)
    assert float(streams["S6"]["flow"]["value"]) / product == pytest.approx(1.815, abs=5e-4)
    an_fed = _kg(streams, materials, "S1")["AN"] / 53.064
    assert 2 * 12500.0 / 108.144 / an_fed == pytest.approx(0.858, abs=5e-4)
    power = sum(_duty(streams, k) for k in ("P1", "P3", "P4")) / product
    assert power == pytest.approx(2.634, abs=5e-4)
    assert _duty(streams, "P1") / product == pytest.approx(2.503, abs=5e-4)
    assert (_duty(streams, "Q4") + _duty(streams, "Q8")) / product == pytest.approx(0.643, abs=5e-4)
    assert _duty(streams, "Q6") / product == pytest.approx(0.5735, abs=5e-4)
    cw = sum(_duty(streams, k) for k in ("Q1", "Q2", "Q3", "Q5", "Q7", "Q9", "Q10")) / product
    assert cw == pytest.approx(3.5485, abs=5e-4)


def test_hexamethylenediamine_links_this_product():
    mappings = _load("lca/mappings.yaml", KIT / "processes" / "hexamethylenediamine-1")
    link = mappings["exchanges"]["feed:ADNF"]["dataset"]
    assert link == {"path": "processes/adiponitrile-1/lca/dataset.yaml", "product": "product:ADNP"}
    assert (KIT / link["path"]).is_file()
