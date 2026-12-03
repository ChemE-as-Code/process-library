"""polycarbonate-1 (#669): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications and fixed ratios hold (100 kt/a; 15 wt% bisphenol A with 2.1 mol NaOH
  per mol; 1.15 mol phosgene and 4.5 mol% phenol; 0.03 wt% free NaOH in the brine; 15 wt%
  polymer in the organic phase);
- the degree of polymerisation counts every chain end, with the end groups of DESIGN.md D-005;
- every element and the carbon balance close over the plant;
- the brine and the product meet the sources' figures DESIGN.md quotes;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream;
- the LCI links its producers; the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "polycarbonate-1"
POLYMER = ("PCU", "PCE", "PHOE")
FEEDS = ("S1", "S2", "S3", "S5", "S6", "S7", "S8", "S14", "S15", "S21", "S30")
OUTLETS = ("S31", "S32", "S35", "S38")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"] if "state" in s}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: v * comps[c]["molar_mass"] for c, v in _kmol(state, comps).items()}


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _per_kg(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S31"]["flow"]["value"]


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def test_the_design_specifications_hold(streams, comps):
    """D-002, D-004."""
    assert streams["S31"]["flow"]["value"] * 8000 / 1000 == pytest.approx(100_000, rel=1e-4)
    sol = _kg(streams["S4"], comps)
    assert sol["BPA"] / sum(sol.values()) == pytest.approx(0.15, rel=1e-4)
    n4 = _kmol(streams["S4"], comps)
    assert n4["NAOH"] / n4["BPA"] == pytest.approx(2.1, rel=1e-4)
    bpa = _kmol(streams["S1"], comps)["BPA"]
    assert _kmol(streams["S5"], comps)["COCL2"] / bpa == pytest.approx(1.15, rel=1e-4)
    assert _kmol(streams["S6"], comps)["PHOH"] / bpa == pytest.approx(0.045, rel=1e-4)
    brine = _kg(streams["S20"], comps)
    assert brine["NAOH"] / sum(brine.values()) == pytest.approx(0.0003, rel=0.01)
    org = _kg(streams["S13"], comps)
    assert sum(org[c] for c in POLYMER) / sum(org.values()) == pytest.approx(0.15, abs=5e-4)


def test_degree_of_polymerisation_counts_every_chain_end(streams, comps):
    """D-005: chains = PCE + PHOE; DP about 43.4, Mn about 11 240 g/mol, 80 ppm phenolic OH,
    173 mmol/kg phenyl carbonate ends, 0.5 ppm dichloromethane."""
    n = _kmol(streams["S31"], comps)
    mass = streams["S31"]["flow"]["value"]
    chains = n["PCE"] + n["PHOE"]
    assert n["PCU"] / chains == pytest.approx(43.4, abs=0.1)
    poly = sum(n[c] * comps[c]["molar_mass"] for c in POLYMER)
    assert poly / chains == pytest.approx(11_240, rel=0.002)
    assert n["PHOE"] * 17.007 / mass * 1e6 == pytest.approx(80.0, rel=0.01)  # ppm OH
    assert (2 * n["PCE"] + n["PHOE"]) / mass * 1e6 == pytest.approx(173, abs=1)  # mmol/kg phenyl ends
    assert _kg(streams["S31"], comps)["DCM"] / mass * 1e6 == pytest.approx(0.5, abs=0.05)


def test_elements_close_over_the_plant(streams, comps):
    """Every element in = out (the formulas of the end pseudo-components close the balance)."""
    def elements(sids):
        tot: dict[str, float] = {}
        for s in sids:
            for c, v in _kmol(streams[s], comps).items():
                for el, k in _elements(comps[c]["formula"]).items():
                    tot[el] = tot.get(el, 0.0) + v * k
        return tot
    ins, outs = elements(FEEDS), elements(OUTLETS)
    for el in ins:
        assert outs.get(el, 0.0) == pytest.approx(ins[el], rel=1e-4, abs=1e-3), el


def test_brine_and_washes_as_stated(streams, comps):
    """D-006: brine 9.4 wt% NaCl and 0.95 wt% Na2CO3 (US 8 106 144 B2: 5-10 and 0.3-1.5), about
    17 ppm bisphenol A and phenol (US 6 613 868 B2: 10-20 ppm), 1.0 wt% dichloromethane; organic
    phase 0.25 wt% water; stripped brine about 1 ppm dichloromethane, 7.4 wt% NaCl."""
    b = _kg(streams["S20"], comps)
    tot = sum(b.values())
    assert b["NACL"] / tot == pytest.approx(0.094, abs=5e-4)
    assert b["NA2CO3"] / tot == pytest.approx(0.0095, abs=5e-5)
    assert 10e-6 <= (b["BPA"] + b["PHOH"]) / tot <= 20e-6
    assert b["DCM"] / tot == pytest.approx(0.010, abs=2e-4)
    org = _kg(streams["S13"], comps)
    assert org["H2O"] / sum(org.values()) == pytest.approx(0.0025, abs=1e-4)
    s = _kg(streams["S38"], comps)
    assert s["DCM"] / sum(s.values()) * 1e6 == pytest.approx(1.0, abs=0.1)
    assert s["NACL"] / sum(s.values()) == pytest.approx(0.0735, abs=5e-4)
    assert _kg(streams["S25"], comps)["DCM"] / streams["S25"]["flow"]["value"] == pytest.approx(0.35, abs=0.005)


def test_specific_consumptions_as_stated(streams, comps):
    """process.yaml and README.md."""
    p = streams["S31"]["flow"]["value"]
    assert _per_kg(streams, "S1") == pytest.approx(0.881, abs=5e-4)
    assert _per_kg(streams, "S5") == pytest.approx(0.439, abs=5e-4)
    assert _per_kg(streams, "S2") + _per_kg(streams, "S7") == pytest.approx(0.793, abs=5e-4)
    assert _per_kg(streams, "S6") == pytest.approx(0.0163, abs=5e-5)
    assert _per_kg(streams, "S14") == pytest.approx(0.0121, abs=5e-5)
    assert sum(_per_kg(streams, s) for s in ("S3", "S15", "S21", "S30")) == pytest.approx(6.05, abs=0.005)
    assert _per_kg(streams, "S38") + _per_kg(streams, "S32") == pytest.approx(7.19, abs=0.005)
    assert (_duty(streams, "Q3") + _duty(streams, "Q7")) / p == pytest.approx(0.745, abs=5e-4)
    assert _duty(streams, "Q4") / p == pytest.approx(0.158, abs=5e-4)
    assert sum(_duty(streams, f"P{i}") for i in range(1, 7)) / p == pytest.approx(0.201, abs=5e-4)
    cw = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q5", "Q6", "Q8"))
    assert cw / p == pytest.approx(1.27, abs=5e-3)
    for text in ("0.881 kg bisphenol A", "0.439 kg phosgene", "0.793 kg caustic soda 50 wt%", "16.3 g phenol",
                 "12.1 g hydrochloric acid 33 wt%", "6.05 kg demineralised water", "0.745 kWh of LP steam",
                 "0.158 kWh of HTM heat", "0.201 kWh electricity", "1.27 kWh to cooling water"):
        assert text in _text("process.yaml"), text
        assert text in _text("README.md"), text


def test_design_duty_table_matches_the_flowsheet(streams):
    """D-008's table lists every energy stream with the flowsheet's value."""
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| ([QP]\d+) \| ([0-9.]+) \|", design, flags=re.M))
    energy = {k for k, v in streams.items() if "duty" in v}
    assert set(table) == energy
    for sid, value in table.items():
        assert float(value) == pytest.approx(_duty(streams, sid), abs=0.06), sid


def test_the_lci_links_its_producers():
    """D-010: the producers linked, dichloromethane and triethylamine gaps."""
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:BPA"]["dataset"] == {"path": "processes/bisphenol-a-1/lca/dataset.yaml", "product": "product:BPAP"}
    assert ex["feed:PHOS"]["dataset"] == {"path": "processes/phosgene-1/lca/dataset.yaml", "product": "product:PHOSGENE"}
    assert ex["feed:NAOH"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:NAOH"}
    assert ex["feed:PHOH"]["dataset"] == {"path": "processes/acetone-1/lca/dataset.yaml", "product": "product:PHENOL"}
    assert ex["feed:HCLA"]["dataset"]["product"] == "product:HCLACID"
    assert ex["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert ex["consumable:nitrogen"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert ex["feed:DCM"]["atlas"] is False
    assert ex["consumable:triethylamine"]["atlas"] is False
    for producer in ("bisphenol-a-1", "phosgene-1", "chlor-alkali-1", "acetone-1", "hydrogen-chloride-1"):
        assert (KIT / "processes" / producer / "lca" / "dataset.yaml").exists(), producer


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
