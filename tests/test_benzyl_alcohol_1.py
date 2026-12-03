"""benzyl-alcohol-1 (#154): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml, lca/ and the benchmarks are checked against them:

- the reactions' conversions follow from EP 0 064 486 A1 Example 1 (99.90 % conversion, 0.55 wt%
  dibenzyl ether on the alcohol), and the heat of reaction from the packaged formation enthalpies;
- the feeds follow the benzyl chloride at the example's ratios, the toluene enters at 1 kg per kg;
- the specific consumptions, the yield, the product's grade and the vented CO2 stated in
  process.yaml and README.md follow from the streams;
- the separators close per component; DESIGN.md's duty table matches every energy stream;
- the LCI comes from the flowsheet (the Tier 0 dataset is gone), its feeds are linked as stated,
  and the consumer benzyl-chloroformate-1 names the new dataset;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "benzyl-alcohol-1"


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
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v * comps[c]["molar_mass"] for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _kmol(state: dict, comps) -> dict[str, float]:
    return {c: m / comps[c]["molar_mass"] for c, m in _kg(state, comps).items()}


def test_the_conversions_follow_from_example_1(comps):
    reactions = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    a = reactions["HYD"]["conversion"]["value"]
    b = reactions["ETH"]["conversion"]["value"]
    assert a + b == pytest.approx(0.9990, abs=1e-6)
    ether_per_alcohol = (b / 2 * comps["DBE"]["molar_mass"]) / (a * comps["BNOH"]["molar_mass"])
    assert ether_per_alcohol == pytest.approx(0.0055, abs=1e-6)


def test_the_heat_of_hydrolysis_from_the_formation_enthalpies():
    """CRC liquids, ATcT water and CO2 (g), CRC aqueous ions (chemicals 1.5.2), kJ/mol."""
    na, cl, co3 = -240.1, -167.2, -677.1
    dh = (-160.7 + (na + cl) + 0.5 * -393.474) - (-32.5 + 0.5 * (2 * na + co3) + 0.5 * -285.825)
    hyd = next(r for r in _load("process/reactions.yaml")["reactions"] if r["id"] == "HYD")
    assert hyd["heat_of_reaction"]["value"] / 1000 == pytest.approx(dh, abs=0.01)


def test_the_feeds_follow_the_examples_ratios(streams, comps):
    bcl = streams["S1"]["flow"]["value"]
    assert streams["S2"]["flow"]["value"] / bcl == pytest.approx(1.1 * 0.5 * 105.988 / 126.583, rel=1e-4)
    soda = streams["S2"]["flow"]["value"]
    assert soda / (soda + streams["S3"]["flow"]["value"]) == pytest.approx(0.109, abs=1e-4)
    assert streams["S4"]["flow"]["value"] / bcl == pytest.approx(60 / 48.3, rel=1e-4)
    assert _kg(streams["S20"], comps)["TOL"] / bcl == pytest.approx(1.0, abs=1e-4)


def test_the_stated_consumptions_yield_and_product(streams, comps):
    product = streams["S23"]["flow"]["value"]
    assert product * 8000 / 1000 == pytest.approx(10_000, rel=1e-4)
    per = {s: streams[s]["flow"]["value"] / product for s in ("S1", "S2", "S5")}
    assert per["S1"] == pytest.approx(1.190, abs=5e-4)
    assert per["S2"] == pytest.approx(0.548, abs=5e-4)
    assert per["S5"] * 1000 == pytest.approx(8.1, abs=0.05)
    kg = _kg(streams["S23"], comps)
    total = sum(kg.values())
    assert kg["BNOH"] / total >= 0.998  # reagent grade (SRC-1, Second Product)
    assert kg["DBE"] / total <= 0.0001
    assert kg["BCL"] / total * 35.45 / 126.583 <= 0.00003  # at most 0.003 wt% chlorine
    yield_ = _kmol(streams["S23"], comps)["BNOH"] / _kmol(streams["S1"], comps)["BCL"]
    assert yield_ == pytest.approx(0.9834, abs=5e-4)
    co2 = _kg(streams["S15"], comps)["CO2"] / product
    assert co2 == pytest.approx(0.207, abs=5e-4)
    text = _text("process.yaml") + _text("README.md")
    for stated in ("1.190 kg", "0.548 kg", "8.1 g", "0.207 kg", "98.3 %", "99.98 wt%", "0.841 kWh"):
        assert stated in text, stated


def test_the_first_product_meets_its_grade(streams, comps):
    kg = _kg(streams["S18"], comps)
    total = sum(kg.values())
    assert kg["BNOH"] / total >= 0.990
    assert kg["DBE"] / total <= 0.009


@pytest.mark.parametrize("node", ["C101", "W101", "V101", "C201", "V201", "C202"])
def test_separators_close_per_component(sheet, streams, comps, node):
    ins = [s["id"] for s in sheet["streams"] if s.get("to", "").startswith(node + ".") and s.get("kind") != "energy"]
    outs = [s["id"] for s in sheet["streams"] if s.get("from", "").startswith(node + ".") and s.get("kind") != "energy"]
    total_in: dict[str, float] = {}
    total_out: dict[str, float] = {}
    for sid in ins:
        for c, v in _kg(streams[sid], comps).items():
            total_in[c] = total_in.get(c, 0.0) + v
    for sid in outs:
        for c, v in _kg(streams[sid], comps).items():
            total_out[c] = total_out.get(c, 0.0) + v
    for c, v in total_in.items():
        assert total_out.get(c, 0.0) == pytest.approx(v, rel=1e-4, abs=0.01), (node, c)


def test_design_md_duty_table_matches_the_energy_streams(streams):
    design = _text("DESIGN.md")
    for sid in ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "P1"):
        assert f"| {sid} | {streams[sid]['duty']['value']:.1f} |" in design, sid


def test_q2_is_core_s_and_the_rest_the_scripts(sheet):
    energy = {s["id"]: s["state"]["design"]["duty"] for s in sheet["streams"] if s.get("kind") == "energy"}
    assert energy["Q2"]["provenance"] == "calculated"
    for sid, duty in energy.items():
        if sid != "Q2":
            assert duty["source"].startswith("scripts/balance.py"), sid


def test_the_lci_comes_from_the_flowsheet_and_links_as_stated():
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    assert {"product:BA", "feed:BCLF", "feed:SODA", "feed:TOLF", "feed:MPS", "emission:CO2"} <= keys
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:SODA"]["dataset"]["path"] == "processes/soda-ash-1/lca/dataset.yaml"
    assert maps["feed:TOLF"]["dataset"]["path"] == "processes/btx-1/lca/datasets/btx-reformate-extraction.yaml"
    assert maps["feed:BCLF"]["dataset"] == {
        "path": "processes/benzyl-chloride-1/lca/dataset.yaml", "product": "product:BNCLP"}
    for rel in ("processes/soda-ash-1/lca/dataset.yaml", "processes/btx-1/lca/datasets/btx-reformate-extraction.yaml",
                "processes/benzyl-chloride-1/lca/dataset.yaml"):
        assert (KIT / rel).exists()
    manifest_keys = {i["inventory_key"] for group in _load("process.yaml")["chemistry"].values() for i in group}
    assert manifest_keys <= keys


def test_the_consumer_links_the_new_dataset():
    maps = yaml.safe_load((KIT / "processes/benzyl-chloroformate-1/lca/mappings.yaml").read_text(encoding="utf-8"))
    link = maps["exchanges"]["feed:BNOH"]["dataset"]
    assert link == {"path": "processes/benzyl-alcohol-1/lca/dataset.yaml", "product": "product:BA"}


def test_benchmark_rows_use_the_new_keys():
    bench = yaml.safe_load((KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8"))
    row = next(d for d in bench["datasets"] if d["process"] == "benzyl-alcohol-1")
    assert row["dataset"] == _load("lca/dataset.yaml")["id"]
    assert "feed:BCLF" in row["kpis"]["benzyl-alcohol-yield"]["expression"]


def test_published_public_with_cc_by():
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}


def test_requires_core_1_13():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
