"""cyclohexanone-1 (#576): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in process.yaml,
DESIGN.md, lca/, the benchmarks and caprolactam-1's link are checked against them:

- the product rate is caprolactam-1's cyclohexanone feed, at 99.95 wt% with about 500 ppm
  cyclohexanol (US 10,301,243 B2 Examples);
- the reactor inlet holds the hydrogen ratio of the specification and cyclohexanone and
  cyclohexanol ratios inside US 10,301,243 B2's claimed ranges;
- the heats of reaction are the ideal-gas formation enthalpies of process/materials.yaml;
- the specific consumptions stated in process.yaml follow from the streams, and the separators
  close per component;
- R-101's steam is Q1 + Q2, and the bought steam and power lie in the benchmark range;
- the phenol and hydrogen are linked to acetone-1 and hydrogen-1, caprolactam-1's cyclohexanone
  to this entry, and the process is public with CC-BY-4.0.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "cyclohexanone-1"


def _load(rel: str, root: Path = PROCESS) -> dict:
    return yaml.safe_load((root / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    sheet = _load("process/flowsheet.yaml")
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in _kmol(state, comps).items()}


def test_the_product_is_caprolactam_1s_feed(streams, comps):
    product = _kg(streams["S19"], comps)
    capro = _load("process/flowsheet.yaml", KIT / "processes" / "caprolactam-1")
    feed = next(s for s in capro["streams"] if s["id"] == "S01")["state"]["design"]["flow"]["value"]
    assert product["CHN"] == pytest.approx(feed, abs=1.0)
    total = sum(product.values())
    assert product["CHN"] / total == pytest.approx(0.9995, abs=5e-5)
    assert product["CHOL"] / total * 1e6 == pytest.approx(500, abs=20)


def test_reactor_inlet_ratios(streams, comps):
    x = _kmol(streams["S09"], comps)
    assert x["H2"] / x["PHEN"] == pytest.approx(5.0, abs=1e-3)
    assert x["N2"] / sum(x.values()) == pytest.approx(0.05, abs=1e-4)
    assert 0.02 <= x["CHN"] / x["PHEN"] <= 0.10  # US 10,301,243 B2 claim 1
    assert 0.001 <= x["CHOL"] / x["PHEN"] <= 0.10


def test_heats_of_reaction_are_the_formation_data(comps):
    hf = {c: v["ideal_gas"]["dHf_298"] for c, v in comps.items()}
    for r in _load("process/reactions.yaml")["reactions"]:
        dh = sum(nu * hf[c] for c, nu in r["stoichiometry"].items())
        assert r["heat_of_reaction"]["value"] == pytest.approx(dh, abs=100), r["id"]


def test_specific_consumptions_and_closure(streams, comps):
    prod = streams["S19"]["flow"]["value"]
    assert streams["S01"]["flow"]["value"] / prod == pytest.approx(0.9625, abs=5e-4)
    assert streams["S05"]["flow"]["value"] / prod == pytest.approx(0.0422, abs=1e-4)
    yield_ = 94.113 / 98.145 / (streams["S01"]["flow"]["value"] / _kg(streams["S19"], comps)["CHN"])
    assert yield_ > 0.99  # US 10,301,243 B2: more than 99 % of the fresh phenol
    for step, inlet, outlets in (("C201", ["S16"], ["S17", "S18"]), ("C202", ["S18"], ["S19", "S20"]),
                                 ("C203", ["S20"], ["S21", "S22"]), ("C204", ["S22"], ["S03", "S23"]),
                                 ("D101", ["S11"], ["S12", "S13"]), ("D301", ["S26"], ["S27", "S28"])):
        fin = {}
        for s in inlet:
            for c, m in _kg(streams[s], comps).items():
                fin[c] = fin.get(c, 0.0) + m
        fout = {}
        for s in outlets:
            for c, m in _kg(streams[s], comps).items():
                fout[c] = fout.get(c, 0.0) + m
        for c in fin:
            assert fout.get(c, 0.0) == pytest.approx(fin[c], abs=0.05), (step, c)


def test_reactor_steam_and_benchmark(streams):
    q = {k: streams[k]["duty"]["value"] for k in streams if "duty" in streams[k]}
    assert q["Q1"] + q["Q2"] == pytest.approx(4221.8, abs=2.0)
    prod = streams["S19"]["flow"]["value"]
    bought = (q["Q4"] + q["Q6"] + q["Q8"] + q["Q10"] + q["Q12"] + q["Q13"]
              + q["P1"] + q["P2"] + q["P3"]) / prod
    assert 0.194 <= bought <= 0.444  # US 10,301,243 B2 Examples 1 and 2, kWh/kg
    bench = _load("benchmarks/oxygenates.yaml", KIT)
    ref = bench["kpis"]["chn-specific-energy"]["references"][0]["range"]
    assert ref[0] <= bought <= ref[1]


def test_links_and_publication():
    own = _load("lca/mappings.yaml")["exchanges"]
    assert own["feed:PHF"]["dataset"]["path"] == "processes/acetone-1/lca/dataset.yaml"
    assert own["feed:H2F"]["dataset"]["path"] == "processes/hydrogen-1/lca/dataset.yaml"
    capro = _load("lca/mappings.yaml", KIT / "processes" / "caprolactam-1")["exchanges"]
    assert capro["feed:CHNF"]["dataset"] == {"path": "processes/cyclohexanone-1/lca/dataset.yaml",
                                             "product": "product:PROD"}
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"


def test_c203_binary_estimate_and_design_split(streams, comps):
    feed, cut, bottoms = (_kmol(streams[s], comps) for s in ("S20", "S21", "S22"))
    assert cut["CHN"] / feed["CHN"] == pytest.approx(0.40, abs=1e-4)
    assert bottoms["CHN"] / (bottoms["CHN"] + bottoms["PHEN"]) == pytest.approx(0.1234, abs=1e-4)
    # D-017 uses the retained phenol and a binary azeotrope at 20 kPa.
    retained = bottoms["PHEN"] * 0.12154 / (1 - 0.12154)
    assert retained / feed["CHN"] == pytest.approx(0.59, abs=0.005)
