"""n-butyraldehyde-1 (coverage rank 169): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the column and coolers
solved by DWSIM, the oxo section's duties from scripts/balance.py) are read as YAML, and the
statements the folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- the design specification for 120 kt/a of n-butanal into C-102 holds, and the product and
  the isobutanal carry the purities of DESIGN.md D-005;
- the specific consumptions stated in process.yaml and the README follow from the streams;
- 99.3 % of the propylene fed becomes aldehyde (D-004), n/iso 18.8 : 1 by mole;
- DESIGN.md D-007's duty table matches every energy stream, and the cooling water and power
  per kg are as stated;
- the LCI's mass allocation follows from the streams, its gaps are the stated ones, and the
  consumer trimethylolpropane-1 links to the product with its n-butanal content (ADR 0043);
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "n-butyraldehyde-1"
DATASET_ID = "n-butyraldehyde-by-propylene-hydroformylation-aqueous-rh-tppts-and-n-iso-butanal-distillation-120-kt-a"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


def _kg(state: dict, mw: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * mw[c] for c, v in x.items())
        return {c: flow * v * mw[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict, mw: dict) -> dict[str, float]:
    return {c: v / mw[c] for c, v in _kg(state, mw).items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_and_purities(streams, mw):
    """D-002, D-005: 120 kt/a of n-butanal into C-102 in 8000 h; product 98.7 wt% n-butanal with
    0.2 wt% isobutanal; isobutanal 99.9 wt%."""
    assert _kg(streams["S17"], mw)["NBAL"] * 8000 / 1000 == pytest.approx(120000, rel=1e-4)
    product = _kg(streams["S21"], mw)
    total = sum(product.values())
    assert product["NBAL"] / total == pytest.approx(0.987, abs=5e-4)
    assert product["IBAL"] / total == pytest.approx(0.002, abs=2e-4)
    iso = _kg(streams["S19"], mw)
    assert iso["IBAL"] / sum(iso.values()) >= 0.998


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.622), ("S2", 0.462), ("S4", 0.011), ("S19", 0.051), ("S22", 0.032), ("S16", 0.011),
])
def test_specific_flows_as_stated(streams, sid, per_kg):
    """process.yaml chemistry notes and the README, per kg of product before allocation."""
    assert _flow(streams, sid) / _flow(streams, "S21") == pytest.approx(per_kg, rel=0.05)


def test_propylene_to_aldehydes_and_n_iso(streams, mw):
    """D-004: 99.3 % of the propylene fed becomes aldehyde (the heavies are two aldehydes each);
    n/iso 18.8 : 1 by mole."""
    out = [_kmol(streams[s], mw) for s in ("S16", "S19", "S21", "S22")]
    nbal = sum(n.get("NBAL", 0.0) for n in out) + 2 * sum(n.get("BUBU", 0.0) for n in out)
    ibal = sum(n.get("IBAL", 0.0) for n in out)
    c3 = _kmol(streams["S1"], mw)["C3H6"]
    assert (nbal + ibal) / c3 == pytest.approx(0.993, abs=0.002)
    assert nbal / ibal == pytest.approx(18.8, abs=0.2)


def test_design_table_matches_energy_streams(duties):
    """DESIGN.md D-007's duty table holds every energy stream's duty."""
    text = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table: dict[str, float] = {}
    for ids, values in re.findall(r"^\| ((?:[QP]\d+)(?:, [QP]\d+)*) \| ([\d.]+(?:, [\d.]+)*) \|", text, re.M):
        for sid, value in zip(ids.split(", "), values.split(", "), strict=True):
            table[sid] = float(value)
    assert set(table) == set(duties)
    for sid, value in duties.items():
        assert table[sid] == pytest.approx(value, abs=0.15), sid


def test_cooling_water_and_power_as_stated(sheet, streams, duties):
    """D-007: no steam, 0.656 kWh/kg to cooling water, 0.0050 kWh/kg of electricity."""
    energy = {s["id"]: s for s in sheet["streams"] if s.get("kind") == "energy"}
    to_cw = sum(duties[i] for i, s in energy.items() if s["to"].startswith("CW."))
    power = sum(duties[i] for i, s in energy.items() if s["from"].startswith("POWER."))
    product = _flow(streams, "S21")
    assert to_cw / product == pytest.approx(0.656, abs=0.001)
    assert power / product == pytest.approx(0.0050, abs=0.0001)
    assert not any("STEAM" in s["from"] or "MPS" in s["from"] for s in energy.values())


def test_allocation_and_gaps(streams):
    """D-009: mass allocation from the streams; synthesis gas and off-gas the gaps."""
    lca = _load("lca/lca.yaml")
    nbal, ibal = _flow(streams, "S21"), _flow(streams, "S19")
    shares = lca["allocation"]["shares"]
    assert lca["allocation"]["method"] == "shares"
    assert shares["NBAL"] == pytest.approx(nbal / (nbal + ibal), abs=1e-4)
    assert shares["IBAL"] == pytest.approx(ibal / (nbal + ibal), abs=1e-4)
    assert "deviation" in lca["allocation"]
    flows = {f["key"]: f for f in lca["flows"]}
    assert "not mapped" in flows["feed:SYN"]["missing"]
    assert "not mapped" in flows["product:OFFGAS"]["missing"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:C3"]["dataset"]["path"] == "processes/propylene-pdh-1/lca/dataset.yaml"
    assert "feed:SYN" not in maps and "product:OFFGAS" not in maps


def test_rhodium_consumable_and_ligand_cutoff(streams):
    """D-009 amendment: rhodium at the open upper bound of 1 ppb of the aldehyde made, linked to
    rhodium; the TPPTS make-up an unsourced catalyst cut-off."""
    lca = _load("lca/lca.yaml")
    rh = next(c for c in lca["consumables"] if c["id"] == "rhodium-loss")
    aldehydes = (_flow(streams, "S21") + _flow(streams, "S19")) * lca["operation"]["hours_per_year"]
    assert rh["per_year"] == pytest.approx(1e-9 * aldehydes, rel=1e-3)
    assert rh["metals"] == {"Rh": 1.0} and rh["catalyst"] is True
    assert _load("lca/mappings.yaml")["exchanges"]["consumable:rhodium-loss"]["use"] == "rhodium"
    assert any(c["id"] == "tppts-make-up" and c.get("catalyst") for c in lca["cutoff"])


def test_property_package_substitution_recorded():
    """D-008 amendment: NRTL recorded as the accepted substitute for UNIFAC."""
    sim = _load("process/simulation.yaml")
    assert sim["property_package"] == "NRTL"
    assert "accepted by the owner" in sim["method_selection"]["substitution"]


def test_consumer_trimethylolpropane_links_the_n_butanal_content():
    """D-009, ADR 0043: trimethylolpropane-1's feed:BA links to product:NBAL with the n-butanal
    fraction the dataset's product carries."""
    dataset = _load("lca/dataset.yaml")
    assert dataset["id"] == DATASET_ID
    product = next(e for e in dataset["exchanges"] if e["key"] == "product:NBAL")
    fraction = product["composition"]["fractions"]["NBAL"]
    link = _load("processes/trimethylolpropane-1/lca/mappings.yaml", KIT)["exchanges"]["feed:BA"]
    assert link["dataset"] == {"path": "processes/n-butyraldehyde-1/lca/dataset.yaml", "product": "product:NBAL"}
    assert link["content"]["component"] == "NBAL"
    assert link["content"]["fraction"] == pytest.approx(fraction, abs=1e-6)


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"n-butyraldehyde", "isobutyraldehyde", "propylene", "synthesis-gas"} <= chems
    cov = _load("coverage.yaml", KIT)["entries"]
    entry = next(e for e in cov if e["id"] == "n-butyraldehyde")
    assert entry["rank"] == 169 and entry["covered_by"][0]["process"] == "n-butyraldehyde-1"
    bench = _load("benchmarks/oxygenates.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "n-butyraldehyde-1")
    assert binding["dataset"] == DATASET_ID and len(binding["kpis"]) >= 2
    assert "[`n-butyraldehyde-1`](processes/n-butyraldehyde-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
