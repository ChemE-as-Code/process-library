"""pet-1 (#608): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by core's
conversion steps or by scripts/balance.py) are read as YAML, and the statements the folder makes
in DESIGN.md, README.md, process.yaml and lca/ are checked against them:

- the design specifications hold (400 kt/a, 1.15 mol glycol per mol of diacids in the paste,
  0.5 mol% O2 after the SSP gas cleaning, the isophthalic acid at 2.6 wt% of the diacids);
- the degrees of polymerisation (units over chain-end glycol) are those of DESIGN.md D-005;
- the diacids and glycol per t fall inside the POL BREF's ranges;
- the specific consumptions stated in process.yaml and README.md follow from the streams;
  DESIGN.md's duty table matches every energy stream;
- the LCI links its producers, the Tier 1 dataset is gone, the PTA producer's consumer link holds;
- the process is public with CC-BY-4.0 and requires cheme-as-code 1.13.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "pet-1"
UNITS = ("PETU", "PEIU", "DEGU")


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


def _dp(state: dict, comps) -> float:
    """Every chain end counted: hydroxyl-ended chains (EGE) and acid-ended ones (free PTA, IPA)."""
    n = _kmol(state, comps)
    acid = n.get("PTA", 0.0) + n.get("IPA", 0.0)
    return (sum(n.get(u, 0.0) for u in UNITS) + acid) / (n["EGE"] + acid)


def _duty(streams, sid: str) -> float:
    return streams[sid]["duty"]["value"]


def _per_kg(streams, sid: str) -> float:
    return streams[sid]["flow"]["value"] / streams["S30"]["flow"]["value"]


def test_the_design_specifications_hold(streams, comps):
    """D-002 to D-004, D-006."""
    assert streams["S30"]["flow"]["value"] * 8000 / 1000 == pytest.approx(400_000, rel=1e-4)
    paste = _kmol(streams["S5"], comps)
    assert paste["EG"] / (paste["PTA"] + paste["IPA"]) == pytest.approx(1.15, rel=1e-3)
    ipa = streams["S2"]["flow"]["value"]
    assert ipa / (ipa + streams["S1"]["flow"]["value"]) == pytest.approx(0.026034, rel=1e-4)  # NAPCOR 22.4 / 860.4
    purge = _kmol(streams["S34"], comps)
    assert purge["O2"] / sum(purge.values()) == pytest.approx(0.005, rel=1e-3)


def test_degrees_of_polymerisation(streams, comps):
    """D-005: 7.7, 30, 101 and 157 units after the esterifiers, prepolymerisers, finisher and SSP,
    every chain end counted; Mn of the chips about 30 400 g/mol from its end groups; the chips'
    acetaldehyde about 1 ppm, the melt's about 40 ppm."""
    assert _dp(streams["S8"], comps) == pytest.approx(7.7, abs=0.05)
    assert _dp(streams["S14"], comps) == pytest.approx(30.0, abs=0.1)
    assert _dp(streams["S17"], comps) == pytest.approx(101.0, abs=0.3)
    assert _dp(streams["S30"], comps) == pytest.approx(157.0, abs=0.5)
    n = _kmol(streams["S30"], comps)
    ends = 2 * (n["EGE"] + n["PTA"] + n["IPA"]) / streams["S30"]["flow"]["value"]  # kmol per kg
    assert 2 / ends == pytest.approx(30_400, rel=0.01)  # Mn = 2 / ([OH] + [COOH])
    chips = _kg(streams["S30"], comps)
    assert chips.get("AA", 0.0) / sum(chips.values()) == pytest.approx(1e-6, rel=0.1)
    melt = _kg(streams["S17"], comps)
    assert melt["AA"] / sum(melt.values()) == pytest.approx(40e-6, rel=0.1)
    deg = _kmol(streams["S30"], comps)["DEGU"] * 106.12 / streams["S30"]["flow"]["value"]
    assert deg == pytest.approx(0.013, abs=5e-4)


def test_feeds_inside_the_bref_ranges(streams):
    """POL BREF Table 10.4 (TPA process): 0.825-0.87 t diacids and 0.32-0.355 t glycol per t."""
    assert 0.825 <= _per_kg(streams, "S1") + _per_kg(streams, "S2") <= 0.87
    assert 0.32 <= _per_kg(streams, "S3") <= 0.355


def test_specific_consumptions_as_stated(streams, comps):
    """process.yaml and README.md."""
    p = streams["S30"]["flow"]["value"]
    assert _per_kg(streams, "S1") == pytest.approx(0.836, abs=5e-4)
    assert _per_kg(streams, "S3") == pytest.approx(0.332, abs=5e-4)
    htm = sum(_duty(streams, q) for q in ("Q1", "Q2", "Q4", "Q5", "Q6", "Q7", "Q8"))
    assert htm / p == pytest.approx(0.357, abs=5e-4)
    assert _duty(streams, "Q12") / p == pytest.approx(0.054, abs=5e-4)
    assert sum(_duty(streams, f"P{i}") for i in range(1, 6)) / p == pytest.approx(0.072, abs=5e-4)
    # D-013: the site services close the electricity to the IEA's best-practice 0.7 GJ/t
    assert sum(_duty(streams, f"P{i}") for i in range(1, 7)) / p == pytest.approx(0.7 / 3.6, abs=5e-4)
    cw = sum(_duty(streams, q) for q in ("Q3", "Q9", "Q10", "Q11", "Q13", "Q14"))
    assert cw / p == pytest.approx(0.388, abs=5e-4)
    co2 = _kg(streams["S34"], comps)["CO2"] / p
    assert co2 == pytest.approx(0.0012, abs=1e-4)
    for text in ("0.836 kg PTA", "0.332 kg glycol", "0.357 kWh of HTM heat", "0.054 kWh of MP steam",
                 "0.194 kWh electricity", "0.388 kWh to cooling water"):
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
    """D-010: PTA, isophthalic acid (#733), glycol, demineralised water and nitrogen linked; the
    Tier 1 dataset gone; one product."""
    ex = _load("lca/mappings.yaml")["exchanges"]
    assert ex["feed:PTA"]["dataset"] == {"path": "processes/terephthalic-acid-1/lca/dataset.yaml", "product": "product:PTA"}
    assert ex["feed:MEG"]["dataset"] == {"path": "processes/ethylene-glycol-1/lca/dataset.yaml", "product": "product:MEG"}
    assert ex["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    assert ex["feed:N2"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert ex["feed:IPA"]["dataset"] == {"path": "processes/isophthalic-acid-1/lca/dataset.yaml", "product": "product:PIA"}
    assert not (PROCESS / "lca" / "datasets").exists()
    dataset = _load("lca/dataset.yaml")
    products = [e["key"] for e in dataset["exchanges"] if e.get("type") == "product"]
    assert products == ["product:PET"]


def test_the_dataset_states_the_energy_gap():
    """D-008, D-010, D-013: the HTM heat stays heat absorbed (no foreground heater efficiency) and
    a lower bound with its uncertainty; the dataset names what is left out and what the site
    services' allowance holds, and the HTM and power exchanges carry notes."""
    lca = _load("lca/lca.yaml")
    excluded = " ".join(lca["dataset"]["system_boundary"]["excluded"])
    for text in ("Heat losses of the heat-transfer-medium system", "reflux"):
        assert text in excluded, text
    included = " ".join(lca["dataset"]["system_boundary"]["included"])
    assert "site services' power" in included and "no steam export" in included
    flows = {f["key"]: f for f in lca["flows"]}
    # D-013: no explicit gsd2, which would replace the pedigree's wider one
    for key in ("feed:HTM", "feed:MPS"):
        assert "uncertainty" not in flows[key], key
    assert "MIDDEN" in flows["feed:HTM"]["notes"] and "MIDDEN" in flows["feed:POWER"]["notes"]
    assert _load("lca/mappings.yaml")["exchanges"]["feed:HTM"]["use"] == "heat-natural-gas"
    dataset = _load("lca/dataset.yaml")
    assert dataset["system_boundary"]["excluded"] == lca["dataset"]["system_boundary"]["excluded"]


def test_requires_core_1_13_and_is_public():
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"
    assert _load("process.yaml")["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert "Needs cheme-as-code 1.13.0" in _text("README.md")


def test_the_exported_heat_uncertainty_reaches_the_midden_site():
    """D-013: the HTM heat and MP steam are lower bounds; the lognormal the LCI exports for them
    (the exchange's own uncertainty, else its pedigree's) puts the MIDDEN site's heat, up to 1.88
    times the modelled value, inside the 95 % range."""
    import build_lci

    exchanges = {e["key"]: e for e in _load("lca/dataset.yaml")["exchanges"]}
    for key in ("feed:HTM", "feed:MPS"):
        spec = build_lci._uncertainty(exchanges[key], exchanges[key]["amount"])
        assert spec["uncertainty type"] == 2, key
        assert math.exp(1.96 * spec["scale"]) >= 1.88, key
