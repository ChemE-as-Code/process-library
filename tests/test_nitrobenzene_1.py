"""nitrobenzene-1 (#578): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/balance.py) are read as YAML, and the statements the folder makes are checked
against them:

- the mixed acid holds the 3.2 wt% HNO3 of US 7 763 759 B2's Example 3 with about 67 wt% H2SO4,
  the benzene excess is 6 %, and the reconcentrated acid returns at about 70.8 wt%;
- the reactions' conversions give the crude's stated by-products, and every reaction balances;
- the product's purity, the specific consumptions and the yields stated in process.yaml and
  README.md follow from the streams;
- the alkaline wash water holds the nitrophenolates and NaOH of US 7 344 650 B2's examples;
- the flash's water leaves the acid at the strength it came, and DESIGN.md's duty table matches
  every energy stream;
- the feeds are linked to their library producers, and aniline-1, 4-aminophenol-1 and
  paracetamol-1 to this entry and to 4-aminophenol-1;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "nitrobenzene-1"
ATOMS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999, "S": 32.06, "Na": 22.990}


def _load(rel: str, base: Path = PROCESS) -> dict:
    return yaml.safe_load((base / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kg(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow * v * comps[c]["molar_mass"] / mw for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _w(state, comps, c) -> float:
    kg = _kg(state, comps)
    return kg.get(c, 0.0) / sum(kg.values())


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def test_the_mixed_acid_and_the_benzene_excess(streams, comps):
    assert _w(streams["S4"], comps, "HNO3") == pytest.approx(0.032, abs=1e-6)
    assert _w(streams["S4"], comps, "H2SO4") == pytest.approx(0.671, abs=0.002)
    bz = _kg(streams["S5"], comps)["BZ"] / comps["BZ"]["molar_mass"]
    hno3 = _kg(streams["S4"], comps)["HNO3"] / comps["HNO3"]["molar_mass"]
    assert bz / hno3 == pytest.approx(1.06, rel=1e-5)
    assert _w(streams["S20"], comps, "H2SO4") == pytest.approx(0.708, abs=0.001)
    assert _w(streams["S9"], comps, "H2SO4") == pytest.approx(0.686, abs=0.001)


def test_reactions_balance_and_give_the_stated_by_products(comps, streams):
    reactions = _load("process/reactions.yaml")["reactions"]
    for r in reactions:
        total: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _elements(comps[c]["formula"]).items():
                total[el] = total.get(el, 0.0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), r["id"]
    conv = {r["id"]: r["conversion"]["value"] for r in reactions}
    assert sum(conv.values()) == pytest.approx(0.998, abs=1e-6)
    crude = _kg(streams["S8"], comps)
    for c, ppm in (("DNB", 200), ("DNP", 1800), ("PA", 300)):
        assert crude[c] / crude["NB"] * 1e6 == pytest.approx(ppm, rel=0.01), c


def test_product_purity_and_specific_consumptions(streams, comps):
    p = _kg(streams["S32"], comps)
    total = sum(p.values())
    assert p["NB"] == pytest.approx(270000e3 / 8000, rel=1e-5)
    assert p["NB"] / total == pytest.approx(0.9996, abs=5e-5)
    assert p["BZ"] / total * 1e6 == pytest.approx(100, rel=0.05)
    assert p["H2O"] / total * 1e6 == pytest.approx(63, rel=0.05)
    per = {sid: streams[sid]["flow"]["value"] / total for sid in ("S1", "S2", "S3", "S17", "S22", "S33")}
    assert per["S1"] == pytest.approx(0.637, abs=5e-4)
    assert per["S2"] == pytest.approx(0.859, abs=5e-4)
    assert per["S3"] * 1000 == pytest.approx(3.2, abs=0.05)
    assert per["S17"] * 1000 == pytest.approx(3.9, abs=0.05)
    assert per["S22"] == pytest.approx(0.154, abs=5e-4)
    assert per["S33"] == pytest.approx(0.585, abs=5e-4)
    # yields stated in process.yaml
    nb = p["NB"] / comps["NB"]["molar_mass"]
    assert nb / (streams["S1"]["flow"]["value"] / comps["BZ"]["molar_mass"]) == pytest.approx(0.996, abs=5e-4)
    assert nb / (0.6 * streams["S2"]["flow"]["value"] / comps["HNO3"]["molar_mass"]) == pytest.approx(0.992, abs=5e-4)


def test_alkaline_wash_water_as_the_source(streams, comps):
    s22 = streams["S22"]
    phenolates = _w(s22, comps, "DNP") + _w(s22, comps, "PA")
    assert 0.012 <= phenolates <= 0.0145  # US 7 344 650 B2 Examples 3 and 4: 12 250-13 568 ppm
    assert _w(s22, comps, "NAOH") == pytest.approx(0.0125, abs=1e-6)
    assert _w(streams["S16"], comps, "H2SO4") == pytest.approx(0.0063, abs=2e-4)  # 0.5-2 wt%


def test_duty_table_matches_the_energy_streams(streams):
    design = _text("DESIGN.md")
    for sid in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "P1"):
        assert f"| {sid} | {streams[sid]['duty']['value']:.1f} |" in design, sid
    q = {k: streams[k]["duty"]["value"] for k in ("Q1", "Q6")}
    product = streams["S32"]["flow"]["value"]
    assert q["Q1"] / product == pytest.approx(0.152, abs=5e-4)
    assert q["Q6"] / product == pytest.approx(0.027, abs=5e-4)


def test_feeds_and_consumers_are_linked():
    own = _load("lca/mappings.yaml")["exchanges"]
    assert "btx-1" in own["feed:BZF"]["dataset"]["path"]
    assert "nitric-acid-1" in own["feed:NAF"]["dataset"]["path"]
    assert "sulfuric-acid-1" in own["feed:SAF"]["dataset"]["path"]
    assert "chlor-alkali-1" in own["feed:NAOHF"]["dataset"]["path"]
    procs = KIT / "processes"
    for consumer in ("aniline-1", "4-aminophenol-1"):
        link = _load(f"{consumer}/lca/mappings.yaml", procs)["exchanges"]["feed:NBF"]["dataset"]
        assert link == {"path": "processes/nitrobenzene-1/lca/dataset.yaml", "product": "product:NBP"}
    link = _load("paracetamol-1/lca/mappings.yaml", procs)["exchanges"]["feed:PAPF"]["dataset"]
    assert link == {"path": "processes/4-aminophenol-1/lca/dataset.yaml", "product": "product:PAPP"}


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
