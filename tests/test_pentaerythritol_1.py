"""pentaerythritol-1 (coverage rank 152): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by scripts/pe_balance.py) are read as YAML, and the statements the folder makes are checked
against them:

- the plant closes its mass balance and its C, H, O and Na balances;
- the design specifications hold: 20 kt/a of product, 6.0 mol formaldehyde per mol acetaldehyde
  and 15 wt% formaldehyde at the reactor inlet, 45 wt% dry matter in the recrystallisation feed;
- the product's grade and the specific consumptions stated in process.yaml and README.md follow
  from the streams;
- the LCI allocates by mass and links the four feeds to their library producers;
- the registries, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "pentaerythritol-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s for s in sheet["streams"]}


def _kg(stream: dict, comps: dict) -> dict[str, float]:
    state = stream["state"]["design"]
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: flow * v * comps[c]["molar_mass"] / total for c, v in x.items()}
    return {c: flow * v for c, v in x.items()}


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def _boundary(sheet, streams, comps):
    feeds = {f["id"] for f in sheet["feeds"]}
    products = {p["id"] for p in sheet["products"]}
    ins = {k: _kg(s, comps) for k, s in streams.items() if s.get("kind", "material") == "material" and s["from"].split(".")[0] in feeds}
    outs = {k: _kg(s, comps) for k, s in streams.items() if s.get("kind", "material") == "material" and s["to"].split(".")[0] in products}
    return ins, outs


def test_mass_and_element_balances_close(sheet, streams, comps) -> None:
    ins, outs = _boundary(sheet, streams, comps)
    m_in = sum(sum(v.values()) for v in ins.values())
    m_out = sum(sum(v.values()) for v in outs.values())
    assert m_out == pytest.approx(m_in, rel=1e-4)

    def atoms(group):
        total: dict[str, float] = {}
        for flows in group.values():
            for c, m in flows.items():
                for el, n in _elements(comps[c]["formula"]).items():
                    total[el] = total.get(el, 0.0) + m / comps[c]["molar_mass"] * n
        return total

    a_in, a_out = atoms(ins), atoms(outs)
    assert set(a_in) == {"C", "H", "O", "Na"}
    for el in a_in:
        assert a_out[el] == pytest.approx(a_in[el], rel=1e-4), el


def test_design_specifications_hold(streams, comps) -> None:
    assert streams["S25"]["state"]["design"]["flow"]["value"] * 8000 / 1000 == pytest.approx(20000, rel=1e-4)
    s6 = _kg(streams["S6"], comps)
    hcho, ach = s6["HCHO"] / comps["HCHO"]["molar_mass"], s6["ACH"] / comps["ACH"]["molar_mass"]
    assert hcho / ach == pytest.approx(6.0, rel=1e-4)
    assert s6["HCHO"] / sum(s6.values()) == pytest.approx(0.15, rel=1e-4)
    assert s6["NAOH"] / comps["NAOH"]["molar_mass"] / ach == pytest.approx(1.20, rel=1e-3)
    s20 = _kg(streams["S20"], comps)
    assert s20["H2O"] / sum(s20.values()) == pytest.approx(0.55, rel=1e-4)


def test_product_grade_and_specific_numbers(sheet, streams, comps) -> None:
    prod = _kg(streams["S25"], comps)
    total = sum(prod.values())
    assert prod["PE"] / total == pytest.approx(0.962, abs=0.001)
    assert prod["DPE"] / total == pytest.approx(0.036, abs=0.001)
    per = {k: streams[k]["state"]["design"]["flow"]["value"] / total for k in ("S1", "S2", "S3", "S8", "S32")}
    assert per["S1"] == pytest.approx(2.229, abs=0.001)
    assert per["S2"] == pytest.approx(0.363, abs=0.001)
    assert per["S3"] == pytest.approx(0.791, abs=0.001)
    assert per["S32"] == pytest.approx(0.697, abs=0.001)
    duties = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}
    steam = sum(duties[q] for q in ("Q2", "Q7", "Q9", "Q10", "Q12"))
    assert steam / total == pytest.approx(4.75, abs=0.01)
    assert steam * 3.6 / total == pytest.approx(17.1, abs=0.05)
    for text in (_text("process.yaml"), _text("README.md")):
        assert "0.363 kg" in text and "17.1 GJ/t" in text


def test_lci_allocation_and_links() -> None:
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["method"] == "mass"
    assert lca["allocation"]["coproducts"] == ["PROD", "NAFP"]
    links = _load("lca/mappings.yaml")["exchanges"]
    assert links["feed:FA"]["dataset"]["path"] == "processes/formaldehyde-1/lca/dataset.yaml"
    assert links["feed:ACH"]["dataset"]["path"] == "processes/acetaldehyde-1/lca/dataset.yaml"
    assert links["feed:NAOH"]["dataset"]["path"] == "processes/chlor-alkali-1/lca/dataset.yaml"
    assert links["feed:FAC"]["dataset"]["path"] == "processes/formic-acid-1/lca/dataset.yaml"


def test_registry_coverage_and_publication() -> None:
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    slugs = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"pentaerythritol", "dipentaerythritol", "sodium-formate"} <= slugs
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in coverage if e["id"] == "pentaerythritol")
    assert entry["covered_by"][0]["process"] == "pentaerythritol-1"
    bench = yaml.safe_load((KIT / "benchmarks" / "oxygenates.yaml").read_text(encoding="utf-8"))
    assert any(d["process"] == "pentaerythritol-1" for d in bench["datasets"])
    assert "pentaerythritol-1" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
