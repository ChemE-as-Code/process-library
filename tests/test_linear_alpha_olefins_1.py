"""linear-alpha-olefins-1 (coverage rank 178): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (DWSIM run; S1 from scripts/lao_balance.py) are
read as YAML, and the statements of DESIGN.md, process.yaml and lca/ are checked against them:

- 200 kt/a of olefins in 8000 h, fresh ethylene equal to the olefins out (full conversion);
- the Schulz-Flory conversions of reactions.yaml and the cut flows of the balance script;
- the purities of the three comonomer cuts and the ethylene in the C4 cut;
- the utility totals stated in DESIGN.md;
- the plant's mass closes;
- the LCI is cradle-to-gate in C6, allocated by mass over seven cuts, with ethylene linked to
  ethylene-1;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with CC-BY-4.0.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "linear-alpha-olefins-1"
CUTS = {"C4": "S17", "C6": "S19", "C8": "S21", "C10": "S23", "C12C14": "S25", "C16C18": "S27", "C20P": "S28"}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


@pytest.fixture(scope="module")
def balance():
    spec = importlib.util.spec_from_file_location("lao_balance", PROCESS / "scripts" / "lao_balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _flow(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"]


def _mole_fraction(streams, sid: str, comp: str) -> float:
    return streams[sid]["composition"]["values"][comp]


def test_rate(streams):
    """D-002: 200 kt/a in 8000 h; D-005: every kilogram of ethylene leaves as an olefin."""
    assert _flow(streams, "S1") * 8000 / 1000 == pytest.approx(200000, rel=1e-4)
    out = sum(_flow(streams, sid) for sid in CUTS.values())
    assert _flow(streams, "S1") == pytest.approx(25000.0, rel=1e-6)
    assert out == pytest.approx(_flow(streams, "S1"), rel=2e-3)


def test_schulz_flory_conversions(balance):
    """D-004: K = 0.75, 0.75 per pass; the nine conversions of reactions.yaml follow the shares."""
    shares = balance.mass_shares()
    assert sum(shares.values()) == pytest.approx(1.0, abs=1e-9)
    rx = _load("process/reactions.yaml")["reactions"]
    conv = {r["id"]: r["conversion"]["value"] for r in rx}
    assert sum(conv.values()) == pytest.approx(0.75, abs=1e-6)
    for n, w in shares.items():
        assert conv[f"O{n}"] == pytest.approx(0.75 * w, abs=2e-6)
    # the idealised distribution puts about 31 % of the mass in C12 to C18 (D-004)
    assert shares[12] + shares[14] + shares[16] + shares[18] == pytest.approx(0.31, abs=0.01)


def test_cuts_follow_the_distribution(streams, balance):
    """The DWSIM cuts reproduce the balance script's flows to a few per cent."""
    sh = balance.mass_shares()
    kg_h = balance.PRODUCT_KG_H
    expected = {"C4": sh[4], "C6": sh[6], "C8": sh[8], "C10": sh[10],
                "C12C14": sh[12] + sh[14], "C16C18": sh[16] + sh[18], "C20P": sh[20]}
    for cut, sid in CUTS.items():
        assert _flow(streams, sid) == pytest.approx(expected[cut] * kg_h, rel=0.06), cut


def test_comonomer_purities(streams):
    """D-007: 1-hexene, 1-octene and 1-decene cuts are about 99.5 mol% pure in the model."""
    assert _mole_fraction(streams, "S19", "C6") == pytest.approx(0.996, abs=0.002)
    assert _mole_fraction(streams, "S21", "C8") == pytest.approx(0.995, abs=0.002)
    assert _mole_fraction(streams, "S23", "C10") == pytest.approx(0.995, abs=0.002)


def test_c4_cut_carries_ethylene(streams):
    """D-008: the C4 cut holds about 10.5 mol% ethylene, an open item."""
    assert _mole_fraction(streams, "S17", "ETY") == pytest.approx(0.105, abs=0.005)


def test_utilities_as_stated(streams, duties):
    """D-010, D-016: power 1.92 MW, reboiler heat 5.67 MW (C-205 rigorous), LP flash heater 0.71 MW, reactor heat 20.6 MW."""
    assert (duties["Q1"] + duties["Q6"] + duties["Q7"] + duties["Q8"]) / 1000 == pytest.approx(1.92, abs=0.01)
    reb = sum(duties[q] for q in ("Q9", "Q11", "Q13", "Q15", "Q17", "Q19"))
    assert reb / 1000 == pytest.approx(5.67, abs=0.05)
    assert duties["Q5"] / 1000 == pytest.approx(0.71, abs=0.01)
    assert duties["Q3"] / 1000 == pytest.approx(20.6, abs=0.1)


def test_e102_duty(sheet):
    """D-018 fixes Q4 so DWSIM refill preserves the Aspen duty."""
    cooler = next(s for s in sheet["streams"] if s["id"] == "Q4")
    duty = cooler["state"]["design"]["duty"]
    assert duty["value"] == 603
    assert duty["provenance"] == "given"
    assert "Aspen Plus" in duty["source"]


def test_reaction_heat_close_to_the_script(duties, balance):
    """D-012: the DWSIM reaction heat is within 10 % of the ideal-gas value of the script."""
    sh = balance.mass_shares()
    q = 0.0
    for n, w in sh.items():
        j = n // 2
        dh = balance.DHF[n] - j * balance.DHF_ETY
        q += -dh * w * balance.PRODUCT_KG_H / balance.MW[n] / 3600.0
    assert duties["Q3"] == pytest.approx(q, rel=0.10)


def test_lca_scope_and_links():
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "cradle-to-gate"
    assert lca["functional_unit"]["product"] == "C6"
    assert lca["allocation"]["coproducts"] == ["C6", "C4", "C8", "C10", "C12C14", "C16C18", "C20P"]
    assert "method" not in lca["allocation"]  # mass, the default (btx-1)
    assert "deviation" in lca["allocation"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:ETHYLENE"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert (KIT / "processes" / "ethylene-1" / "lca" / "dataset.yaml").is_file()


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"1-hexene", "1-octene", "1-decene", "alpha-olefins-c12-c14", "alpha-olefins-c16-c18",
            "alpha-olefins-c20-plus", "ethylene"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "linear-alpha-olefins")
    assert entry["covered_by"][0]["process"] == "linear-alpha-olefins-1"
    bench = (KIT / "benchmarks" / "olefins.yaml").read_text(encoding="utf-8")
    assert "process: linear-alpha-olefins-1" in bench
    assert "[`linear-alpha-olefins-1`](processes/linear-alpha-olefins-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["maturity"] == "concept"
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_assumed_is_marked():
    assert "ASSUMED" in (PROCESS / "process" / "design-basis.yaml").read_text(encoding="utf-8")
    assert "ASSUMED" in (PROCESS / "DESIGN.md").read_text(encoding="utf-8")


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []


def test_deployment_route_matches():
    records = yaml.safe_load((KIT / "deployments/linear-alpha-olefins.yaml").read_text())
    assert records["processes"] == [PROCESS.name]
    for plant in records["plants"]:
        if plant["id"] == "shell-geismar":
            assert plant["same_route_as"] == [PROCESS.name]
        if "trimerisation" in plant["route"]:
            assert "same_route_as" not in plant
