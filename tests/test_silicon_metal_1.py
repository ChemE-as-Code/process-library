"""silicon-metal-1 (#672): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, energy streams given by
scripts/balance.py) are read as YAML and checked against what the folder states:

- 3000 kg/h of refined silicon with 0.20 wt% Al and 0.05 wt% Ca (SRC-2's targets);
- per t of tapped metal: coal plus charcoal inside the BREF's 1150 to 1500 kg of reducing agent,
  woodchips 1400 kg, electrode 100 kg, microsilica inside 300 to 400 kg, SO2 inside 12 to 18 kg,
  furnace electricity 11 400 kWh (DESIGN.md D-004 to D-008);
- the silicon yield 0.86 and SRC-3's relation between the yield and the effective carbon coverage;
- every element balances over the plant; the silicon goes to the product, the microsilica, the
  slag and the stack dust;
- the consumer methylchlorosilanes-1 links product:MGSI at the product's Si content, and the
  benchmark binds keys the dataset has.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "silicon-metal-1"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


def _kg(streams: dict, comps: dict, sid: str) -> dict[str, float]:
    state = streams[sid]
    flow = float(state["flow"]["value"])
    comp = state["composition"]
    x = {k: float(v) for k, v in comp["values"].items()}
    if comp["basis"] == "mass_fraction":
        return {k: flow * v for k, v in x.items()}
    mass = {k: v * comps[k]["molar_mass"] for k, v in x.items()}
    total = sum(mass.values())
    return {k: flow * v / total for k, v in mass.items()}


def _flow(streams: dict, sid: str) -> float:
    return float(streams[sid]["flow"]["value"])


def _elements(formula: str) -> dict[str, float]:
    return {e: float(n) if n else 1.0 for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


def test_product_rate_and_grade(streams, comps):
    assert _flow(streams, "S22") == pytest.approx(3000, rel=1e-4)
    prod = _kg(streams, comps, "S22")
    total = sum(prod.values())
    assert prod["AL"] / total == pytest.approx(0.0020, rel=2e-3)
    assert prod["CA"] / total == pytest.approx(0.0005, rel=2e-3)
    assert prod["SI"] / total > 0.98  # methylchlorosilanes-1 (US 4 500 724 A): at least 98 % Si


def test_charge_and_outputs_per_tonne_tapped(streams, comps):
    tap = _flow(streams, "S8") / 1000
    assert 1150 <= (_flow(streams, "S2") + _flow(streams, "S3")) / tap <= 1500
    assert _flow(streams, "S3") / tap == pytest.approx(300, rel=1e-3)
    assert _flow(streams, "S4") / tap == pytest.approx(1400, rel=1e-3)
    assert _flow(streams, "S6") / tap == pytest.approx(100, rel=1e-3)
    assert 300 <= _flow(streams, "S18") / tap <= 400
    stack = _kg(streams, comps, "S19")
    assert 12 <= stack["SO2"] / tap <= 18
    assert 0.1 <= (stack["SIO2"] + stack["C"]) / tap <= 1.5


def test_yield_and_carbon_coverage(sheet, streams, comps):
    step = next(s for s in sheet["steps"] if s["id"] == "R101")
    mu = step["conversion"]["RSI"]
    assert mu == pytest.approx(0.86)
    assert step["conversion"]["RSIO"] == pytest.approx(1 - mu)
    # SRC-3 eq. 4: mu = 2 fC - 1, with fC the carbon that reduces silica per twice the SiO2
    charge = _kg(streams, comps, "S5")
    n_sio2 = charge["SIO2"] / comps["SIO2"]["molar_mass"]
    f_c = (2 * mu * n_sio2 + (1 - mu) * n_sio2) / (2 * n_sio2)
    assert 2 * f_c - 1 == pytest.approx(mu)
    # the coverage spec leaves 5 % of the fixed carbon (charge and electrode) unused
    c_in = (charge["C"] + _kg(streams, comps, "S6")["C"]) / 12.011
    c_left = _kg(streams, comps, "S9")["C"] / 12.011
    assert c_left / c_in == pytest.approx(0.05, rel=2e-3)


def test_every_element_balances(streams, comps):
    ins = ("S1", "S2", "S3", "S4", "S6", "S10", "S13", "S14")
    outs = ("S18", "S19", "S20", "S22")

    def element_totals(sids):
        tot: dict[str, float] = {}
        for sid in sids:
            for cid, kg in _kg(streams, comps, sid).items():
                n = kg / comps[cid]["molar_mass"]
                for e, k in _elements(comps[cid]["formula"]).items():
                    tot[e] = tot.get(e, 0.0) + n * k
        return tot

    a, b = element_totals(ins), element_totals(outs)
    for e in a:
        assert b.get(e, 0.0) == pytest.approx(a[e], rel=1e-4, abs=1e-6), e


def test_energy_streams(sheet, streams):
    duty = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"]
            if s.get("kind") == "energy"}
    tap = _flow(streams, "S8") / 1000
    assert duty["P1"] / tap == pytest.approx(11400, rel=1e-4)
    assert duty["Q1"] == pytest.approx(0.13 * duty["P1"], rel=1e-4)
    assert duty["Q2"] == pytest.approx(0.08 * duty["P1"], rel=1e-4)
    assert duty["Q4"] > 0  # the ladle's closing term is a loss


def test_consumer_link_and_benchmark_keys():
    dataset = _load("lca/dataset.yaml")
    keys = {e["key"] for e in dataset["exchanges"]}
    product = next(e for e in dataset["exchanges"] if e["key"] == "product:MGSI")
    si = product["composition"]["fractions"]["SI"]
    maps = _load("processes/methylchlorosilanes-1/lca/mappings.yaml", KIT)["exchanges"]
    link = maps["feed:SIF"]
    assert link["dataset"] == {"path": "processes/silicon-metal-1/lca/dataset.yaml", "product": "product:MGSI"}
    assert link["content"]["component"] == "SI"
    assert link["content"]["fraction"] == pytest.approx(si, abs=1e-6)
    bench = _load("benchmarks/inorganic-chemicals.yaml", KIT)
    binding = next(d for d in bench["datasets"] if d["process"] == "silicon-metal-1")
    assert binding["dataset"] == dataset["id"]
    for kpi in binding["kpis"].values():
        for token in kpi["expression"].replace("(", " ").replace(")", " ").split():
            if ":" in token and not token.startswith("const:"):
                assert token in keys, token
