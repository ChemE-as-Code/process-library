"""hydrogen-cyanide-1 (coverage rank 172): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the separations and duties
from scripts/hcn_balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md and lca/ are checked against them:

- 3.45 t/h of HCN contained in a 99.5 wt% product, cooled by E-203 from its 318 K condensate
  to 283 K (D-002, D-007);
- the specific consumptions and duties stated in DESIGN.md D-010/D-012 and the README follow from
  the streams; 77.9 % of the fresh ammonia ends in the HCN (D-006); carbon closes (D-012);
- the converter is sodium-cyanide-1's (D-004): same ratios, same outlet;
- the LCI's 1/0 allocation, its links and gaps, the stabiliser dose (D-013), and the consumers
  dl-methionine-1 and methyl-methacrylate-1 linking the product at its HCN content (ADR 0043);
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "hydrogen-cyanide-1"
DATASET_ID = "liquid-hydrogen-cyanide-by-the-andrussow-process-3.45-t-h-hcn"
PRODUCT = "S13B"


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
def energy(sheet) -> dict[str, dict]:
    return {s["id"]: s for s in sheet["streams"] if s.get("kind") == "energy"}


def _duty(energy, sid: str) -> float:
    return energy[sid]["state"]["design"]["duty"]["value"]


def _kg(state: dict, mw: dict) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * mw[c] for c, v in x.items())
        return {c: flow * v * mw[c] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def test_rate_purity_and_product_cooling(streams, mw):
    """D-002, D-007: 3.45 t/h HCN contained at 99.5 wt%; condensate at 318.15 K, product at 283.15 K."""
    product = _kg(streams[PRODUCT], mw)
    assert product["HCN"] == pytest.approx(3450.0, rel=1e-4)
    assert product["HCN"] / sum(product.values()) == pytest.approx(0.995, abs=1e-4)
    assert streams["S13"]["temperature"]["value"] == pytest.approx(318.15)
    assert streams[PRODUCT]["temperature"]["value"] == pytest.approx(283.15)


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.922), ("S2", 0.805), ("S3", 9.26), ("S30", 5.82), ("S31", 13.86),
])
def test_specific_flows_as_stated(streams, sid, per_kg):
    """D-012 and the README, per kg of product."""
    assert _flow(streams, sid) / _flow(streams, PRODUCT) == pytest.approx(per_kg, rel=0.003)


def test_process_water_as_stated(streams):
    """D-012: 1.94 kg of process water (S10 + S16) per kg of product."""
    assert (_flow(streams, "S10") + _flow(streams, "S16")) / _flow(streams, PRODUCT) == pytest.approx(1.94, abs=0.005)


def test_ammonia_yield(streams, mw):
    """D-006: with the recycle 77.9 % of the fresh ammonia ends in the HCN."""
    hcn = _kg(streams[PRODUCT], mw)["HCN"] / mw["HCN"]
    nh3 = _kg(streams["S2"], mw)["NH3"] / mw["NH3"]
    assert hcn / nh3 == pytest.approx(0.779, abs=0.001)


def test_converter_as_sodium_cyanide_1(streams):
    """D-004: the converter gas of sodium-cyanide-1 (7.47 mol% HCN at 1429 K)."""
    gas = streams["S6"]
    assert gas["composition"]["values"]["HCN"] == pytest.approx(0.0747, abs=2e-4)
    assert gas["temperature"]["value"] == pytest.approx(1429.24, abs=0.5)
    other = {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml", KIT / "processes" / "sodium-cyanide-1")["streams"] if "state" in s}
    for c, x in other["S6"]["composition"]["values"].items():
        assert gas["composition"]["values"][c] == pytest.approx(x, abs=1e-5), c


def test_carbon_closes(streams, mw):
    """D-012: 0.690 kg C in = 0.442 in the product + 0.248 in the stack CO2 (per kg product)."""
    c = 12.011
    p = _flow(streams, PRODUCT)
    c_in = _kg(streams["S1"], mw)["CH4"] * c / mw["CH4"] / p
    c_prod = _kg(streams[PRODUCT], mw)["HCN"] * c / mw["HCN"] / p
    c_stack = _kg(streams["S31"], mw)["CO2"] * c / mw["CO2"] / p
    assert c_in == pytest.approx(0.690, abs=0.001)
    assert c_prod == pytest.approx(0.442, abs=0.001)
    assert c_stack == pytest.approx(0.248, abs=0.001)
    assert c_in == pytest.approx(c_prod + c_stack, abs=0.002)


def test_utilities_as_stated(streams, energy):
    """D-010: steam export 6.64 kWh/kg, power 0.758 MW, cooling water 12.86 MW, chilled water 4.98 MW."""
    p = _flow(streams, PRODUCT)
    export = sum(_duty(energy, i) for i, s in energy.items() if s["to"].startswith("MPSX."))
    power = sum(_duty(energy, i) for i, s in energy.items() if s["from"].startswith("POWER."))
    cw = sum(_duty(energy, i) for i, s in energy.items() if s["to"].startswith("CW."))
    chw = sum(_duty(energy, i) for i, s in energy.items() if s["to"].startswith("CHW."))
    assert export / p == pytest.approx(6.64, abs=0.005)
    assert power == pytest.approx(758, abs=1)
    assert cw == pytest.approx(12860, abs=5)
    assert chw == pytest.approx(4980, abs=5)
    assert power / p == pytest.approx(0.219, abs=0.001)


def test_allocation_links_and_gaps():
    """D-012: shares 1/0 with the deviation; ammonia pinned to ammonia-1; both acid uses to
    phosphoric-acid-1 at its H3PO4 content; chilled water and the gauze gaps."""
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "shares"
    assert lca["allocation"]["shares"] == {"HCNP": 1.0, "MPSX": 0.0}
    assert "deviation" in lca["allocation"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    acid = next(e for e in _load("processes/phosphoric-acid-1/lca/dataset.yaml", KIT)["exchanges"] if e["key"] == "product:MGA")
    for key in ("consumable:phosphate-makeup", "consumable:hcn-stabiliser"):
        assert maps[key]["dataset"]["path"] == "processes/phosphoric-acid-1/lca/dataset.yaml"
        assert maps[key]["content"]["fraction"] == pytest.approx(acid["composition"]["fractions"]["H3PO4"], abs=1e-6)
    assert "product:CHW" not in maps and "consumable:pt-rh-gauze" not in maps


def test_stabiliser_dose(streams):
    """D-013: 0.1 wt% H3PO4 on the liquid HCN product."""
    lca = _load("lca/lca.yaml")
    stab = next(c for c in lca["consumables"] if c["id"] == "hcn-stabiliser")
    # float(): PyYAML reads an exponent without a sign (2.77e4) as a string; core reads YAML 1.2
    assert float(stab["per_year"]) == pytest.approx(0.001 * _flow(streams, PRODUCT) * lca["operation"]["hours_per_year"], rel=0.01)


@pytest.mark.parametrize("consumer", ["dl-methionine-1", "methyl-methacrylate-1"])
def test_consumers_link_the_hcn_content(consumer):
    """D-012, ADR 0043: the consumers' feed:HCNF links product:HCNP with the HCN fraction the
    dataset's product carries."""
    dataset = _load("lca/dataset.yaml")
    assert dataset["id"] == DATASET_ID
    product = next(e for e in dataset["exchanges"] if e["key"] == "product:HCNP")
    link = _load(f"processes/{consumer}/lca/mappings.yaml", KIT)["exchanges"]["feed:HCNF"]
    assert link["dataset"] == {"path": "processes/hydrogen-cyanide-1/lca/dataset.yaml", "product": "product:HCNP"}
    assert link["content"]["component"] == "HCN"
    assert link["content"]["fraction"] == pytest.approx(product["composition"]["fractions"]["HCN"], abs=1e-6)


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"hydrogen-cyanide", "ammonia", "methane", "phosphoric-acid"} <= chems
    cov = _load("coverage.yaml", KIT)["entries"]
    entry = next(e for e in cov if e["id"] == "hydrogen-cyanide")
    assert entry["rank"] == 172 and entry["covered_by"][0]["process"] == "hydrogen-cyanide-1"
    bench = _load("benchmarks/inorganic-chemicals.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "hydrogen-cyanide-1")
    assert binding["dataset"] == DATASET_ID and len(binding["kpis"]) >= 2
    assert "[`hydrogen-cyanide-1`](processes/hydrogen-cyanide-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
