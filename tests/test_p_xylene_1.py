"""p-xylene-1 (coverage rank 170): the folder's stated numbers against its own flowsheet.

Fast and without core or DWSIM: the flowsheet's streams (simulated by DWSIM through
`cheme process simulate --fill`) are read as YAML, and the statements the folder makes in
DESIGN.md, process.yaml and lca/ are checked against them:

- the feed is btx-1's mixed-xylenes stream, and the products meet the stated grades;
- the specific consumptions and yields stated in process.yaml and DESIGN.md follow from the
  streams; the plant's mass balance closes as stated;
- the hydrogen loop is at the stated H2/hydrocarbon ratio and the adsorber at the stated
  desorbent/feed ratio;
- the pressurised splitter's condenser reboils the raffinate column (heat integration);
- the LCI allocates by energy, links btx-1 and hydrogen-1, and the desorbent through the shared
  estimate proxy; the toluene cut is its own registry grade;
- the consumers terephthalic-acid-1 and phthalic-anhydride-1 link to this dataset;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "p-xylene-1"
DATASET = "processes/p-xylene-1/lca/dataset.yaml"
AROMATICS = ("BZ", "TOL", "EB", "PX", "MX", "OX", "C9A", "PDEB")


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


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


def _wt(streams, mw, sid: str, comp: str) -> float:
    return _kg(streams[sid], mw)[comp] / _flow(streams, sid)


def test_feed_is_btx1_xylenes(streams, mw):
    """D-002, D-003: S1 is btx-1's S32 (its dataset's product:XYLENES), split by the registry."""
    btx = _load("processes/btx-1/process/flowsheet.yaml", KIT)
    s32 = next(s for s in btx["streams"] if s["id"] == "S32")["state"]["design"]
    assert _flow(streams, "S1") == pytest.approx(s32["flow"]["value"], rel=1e-4)
    assert streams["S1"]["flow"]["provenance"] == "given"
    c8 = sum(_wt(streams, mw, "S1", c) for c in ("EB", "PX", "MX", "OX"))
    assert c8 == pytest.approx(0.99858, abs=2e-4)
    assert _wt(streams, mw, "S1", "EB") / c8 == pytest.approx(0.255, abs=1e-3)


def test_product_grades(streams, mw):
    """D-007: p-xylene at least 99.7 wt%, o-xylene at least 98 wt%, benzene 99.9 wt%."""
    assert _wt(streams, mw, "S17", "PX") >= 0.997
    assert _wt(streams, mw, "S17", "PX") == pytest.approx(0.9976, abs=2e-4)
    assert _wt(streams, mw, "S6", "OX") >= 0.98
    assert _wt(streams, mw, "S6", "OX") == pytest.approx(0.9927, abs=5e-4)
    assert _wt(streams, mw, "S55", "BZ") == pytest.approx(0.9991, abs=5e-4)


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 2.01), ("S31", 0.0165), ("S6", 0.429), ("S55", 0.367),
])
def test_specific_consumptions_as_stated(streams, sid, per_kg):
    """process.yaml and DESIGN.md: per kg of p-xylene (S17)."""
    assert _flow(streams, sid) / _flow(streams, "S17") == pytest.approx(per_kg, rel=0.01)


def test_rates_and_xylene_yield(streams, mw):
    """process.yaml: 11.6 t/h p-xylene, 5.0 t/h o-xylene; 95 % of the fresh xylenes."""
    assert _flow(streams, "S17") == pytest.approx(11588, rel=2e-3)
    assert _flow(streams, "S6") == pytest.approx(4966, rel=2e-3)
    fresh = sum(_kg(streams["S1"], mw)[c] for c in ("PX", "MX", "OX"))
    made = _kg(streams["S17"], mw)["PX"] + _kg(streams["S6"], mw)["OX"]
    assert made / fresh == pytest.approx(0.952, abs=0.003)


def test_plant_mass_balance_as_stated(streams):
    """D-011 and process.yaml: the plant closes within 7 kg/h (0.03 %)."""
    feeds = sum(_flow(streams, s) for s in ("S1", "S31", "S24"))
    products = sum(_flow(streams, s) for s in ("S17", "S6", "S55", "S57", "S8", "S25", "S42", "S50"))
    assert abs(products - feeds) < 10.0
    assert abs(products - feeds) / feeds < 5e-4


def test_hydrogen_loop(streams, mw):
    """D-004: H2/hydrocarbon about 3.9 at the reactor inlet (4.0 without benzene); 59 % of the
    make-up consumed, the purge about 40 % (US 6,323,382 B1's conventional share)."""
    n = _kmol(streams["S35"], mw)
    assert n["H2"] / sum(n.get(c, 0.0) for c in AROMATICS) == pytest.approx(3.9, abs=0.1)
    assert n["H2"] / sum(n.get(c, 0.0) for c in AROMATICS if c != "BZ") == pytest.approx(4.0, abs=0.1)
    consumed = (_kmol(streams["S35"], mw)["EB"] - _kmol(streams["S36"], mw)["EB"]) * mw["H2"]
    assert consumed / _flow(streams, "S31") == pytest.approx(0.59, abs=0.01)
    assert consumed / _kmol(streams["S35"], mw)["EB"] / mw["H2"] == pytest.approx(0.75, abs=1e-3)
    purged = _kg(streams["S42"], mw)["H2"]
    assert purged / _flow(streams, "S31") == pytest.approx(0.40, abs=0.02)


def test_heat_integration(sheet):
    """D-012: C-103's condenser reboils C-202 (no utility on either), C-202 on no steam, E-201
    on cooling water; the condenser and reboiler duties match within core's 5 %."""
    sim = _load("process/simulation.yaml")
    assert sim["specs"]["C202"]["heat_integration"]["condenser_of"] == "C103"
    energy = {s["id"]: s for s in sheet["streams"] if s.get("kind") == "energy"}
    to_reb = {s["to"] for s in energy.values()}
    from_ = {s["from"] for s in energy.values()}
    assert "C202.reb" not in to_reb and "C103.cond" not in from_
    assert energy["Q202"]["to"] == "CW.e201"
    hps = next(f for f in sheet["feeds"] if f["id"] == "HPS")
    assert {p["id"] for p in hps["ports"]} == {"c103", "c201", "c401"}


def test_desorbent_ratio_and_drum(streams):
    """D-006, D-011: desorbent/feed 1.19 by mass at the adsorber; the drum closes within 0.01 %
    (the rigorous columns' closure), after the rerun has taken the C9 aromatics off."""
    assert _flow(streams, "S12") / _flow(streams, "S11") == pytest.approx(1.19, abs=0.01)
    assert _flow(streams, "S23B") + _flow(streams, "S24") == pytest.approx(_flow(streams, "S12"), rel=1e-4)
    assert _flow(streams, "S23") - _flow(streams, "S23B") == pytest.approx(_flow(streams, "S25"), abs=1e-3)
    assert _flow(streams, "S25") == pytest.approx(1.2, abs=0.05)


def test_lci_energy_allocation_and_links():
    """D-013: energy allocation, mass compared; btx-1 and hydrogen-1 linked; the desorbent a gap
    of the study (no background), linked in the Atlas by the shared estimate proxy."""
    lca = _load("lca/lca.yaml")
    assert lca["functional_unit"]["product"] == "PX"
    assert lca["allocation"]["method"] == "energy"
    assert set(lca["allocation"]["coproducts"]) == {"PX", "OX", "BZ", "TOL", "HEAVY", "FUELGAS"}
    assert "deviation" in lca["allocation"]
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:XYLF"]["dataset"] == {"path": "processes/btx-1/lca/dataset.yaml", "product": "product:XYLENES"}
    assert maps["feed:H2MU"]["dataset"] == {"path": "processes/hydrogen-1/lca/dataset.yaml", "product": "product:H2"}
    assert "feed:DESMU" not in maps
    assert "feed:DESMU" in (PROCESS / "lca" / "gaps.csv").read_text(encoding="utf-8")
    shared = _load("lci/mappings.yaml", KIT)
    assert shared["technosphere"]["1-4-diethylbenzene"]["proxy"] == "1-4-diethylbenzene"
    proxy = shared["proxies"]["1-4-diethylbenzene"]
    assert proxy["basis"] == "stoichiometric"
    assert sum(i["amount"] for i in proxy["inputs"]) == pytest.approx(1.0, abs=1e-3)
    assert {i["dataset"]["path"] for i in proxy["inputs"]} == {
        "processes/ethylbenzene-1/lca/dataset.yaml", "processes/ethylene-1/lca/dataset.yaml"}
    chemistry = _load("process.yaml")["chemistry"]["outputs"]
    assert next(o for o in chemistry if o["inventory_key"] == "product:TOL")["chemical"] == "toluene/rich-cut"
    assert "energy (PX 48.7%" in (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")
    assert _load("process.yaml")["lca"]["source"] == "auto"


def test_auxiliary_electricity(streams):
    """D-016 (#1892): the consumers DWSIM does not give are a consumable linked to electricity;
    with the simulated machines 63 kWh per t of p- and o-xylene; the consumers left out are a
    cut-off without an amount, the gap to the BREF's 292 is stated in its reason, not added."""
    lca = _load("lca/lca.yaml")
    aux = next(c for c in lca["consumables"] if c["id"] == "auxiliary-power")
    assert aux["unit"] == "kWh"
    assert _load("lca/mappings.yaml")["exchanges"]["consumable:auxiliary-power"]["use"] == "electricity"
    product = _flow(streams, "S17") + _flow(streams, "S6")  # kg/h
    machines = sum(streams[q]["duty"]["value"] for q in ("Q108", "Q201", "Q208", "Q301", "Q304"))
    per_t = lambda kw: kw / product * 1000.0  # noqa: E731
    assert per_t(machines) == pytest.approx(52.9, abs=0.1)
    assert per_t(aux["per_year"] / 8000.0) == pytest.approx(10.4, abs=0.1)
    total = machines + aux["per_year"] / 8000.0
    assert per_t(total) == pytest.approx(63.3, abs=0.1)
    # the consumers left out are a cut-off without an amount; the gap to the BREF is context
    other = next(c for c in lca["cutoff"] if c["id"] == "other-power")
    assert "per_year" not in other
    gap_mw = (292.0 * product / 1000.0 - total) / 1000.0
    assert f"{gap_mw:.2f} MW" in other["reason"]
    keys = {e["key"] for e in _load("lca/dataset.yaml")["exchanges"]}
    assert "consumable:auxiliary-power" in keys


def test_consumers_link_this_dataset():
    """D-014: terephthalic-acid-1 takes p-xylene, phthalic-anhydride-1 o-xylene from here."""
    tpa = _load("processes/terephthalic-acid-1/lca/mappings.yaml", KIT)["exchanges"]["feed:PX"]
    assert tpa["dataset"] == {"path": DATASET, "product": "product:PX"}
    pa = _load("processes/phthalic-anhydride-1/lca/mappings.yaml", KIT)["exchanges"]["feed:OX"]
    assert pa["dataset"] == {"path": DATASET, "product": "product:OX"}
    keys = {e["key"] for e in _load("lca/dataset.yaml")["exchanges"]}
    assert {"product:PX", "product:OX"} <= keys


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in _load("chemicals/chemicals.yaml", KIT)["chemicals"]}
    assert {"p-xylene", "o-xylene", "xylenes", "1-4-diethylbenzene", "ethane", "heavy-aromatics"} <= chems
    cov = _load("coverage.yaml", KIT)["entries"]
    entry = next(e for e in cov if e["id"] == "p-xylene")
    assert entry["covered_by"][0]["process"] == "p-xylene-1"
    bench = (KIT / "benchmarks" / "aromatics.yaml").read_text(encoding="utf-8")
    assert "process: p-xylene-1" in bench
    assert "[`p-xylene-1`](processes/p-xylene-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["maturity"] == "concept"
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_route_choice_recorded():
    """D-006: adsorption chosen over crystallisation, with the reason."""
    design = _text("DESIGN.md")
    assert "p-Xylene recovery: simulated-moving-bed adsorption, not crystallisation" in design
    assert "72 %" in design and "99 %" in design


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and "build" not in p.parts
            and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
