"""mdea-1 (#1449): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and what DESIGN.md, process.yaml and lca/ state is checked:

- the reactor repeats Example 8 of RU 2 380 354 C1: feed ratio, conversion, product split;
- C, H, N and O and the mass close over the plant, and neither feed is used below stoichiometry;
- MMEA and the heavy ethoxylate are tracked: MMEA is recycled, the ethoxylate leaves;
- DESIGN.md's duty table matches every energy stream, and process.yaml's figures follow;
- the LCI links the feeds to methylamines-1 and ethylene-oxide-1, and the MDEA consumer
  natural-gas-processing-1 names the chemical whose market mdea-1 supplies.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "mdea-1"
MW = {"EO": 44.053, "MMA": 31.058, "MMEA": 75.111, "MDEA": 119.164, "HE": 163.217}
ATOMS = {  # C, H, N, O
    "EO": (2, 4, 0, 1), "MMA": (1, 5, 1, 0), "MMEA": (3, 9, 1, 1),
    "MDEA": (5, 13, 1, 2), "HE": (7, 17, 1, 3),
}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


FLOWSHEET = _load("process/flowsheet.yaml")
STREAMS = {s["id"]: s for s in FLOWSHEET["streams"]}


def _flow(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["flow"]["value"]


def _kmol(sid: str) -> dict[str, float]:
    comp = STREAMS[sid]["state"]["design"]["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        total = _flow(sid) / sum(v * MW[c] for c, v in x.items())
        return {c: total * x.get(c, 0.0) for c in MW}
    return {c: _flow(sid) * x.get(c, 0.0) / MW[c] for c in MW}


def _duty(sid: str) -> float:
    return STREAMS[sid]["state"]["design"]["duty"]["value"]


def test_reactor_repeats_the_patent_example() -> None:
    feed, out, ripe = _kmol("S16"), _kmol("S4"), _kmol("S5")
    assert feed["MMA"] / feed["EO"] == pytest.approx(1.7, rel=1e-3)
    assert 1 - out["EO"] / feed["EO"] == pytest.approx(0.83, abs=0.003)
    heavy = {c: out[c] * MW[c] for c in ("MMEA", "MDEA", "HE")}
    share = [100 * v / sum(heavy.values()) for v in heavy.values()]
    # the patent's 63/35/1.3 wt% add up to 99.3
    assert share == pytest.approx([63.4, 35.2, 1.3], abs=0.6)
    assert ripe["EO"] == pytest.approx(0.0, abs=1e-6)
    md, he = ripe["MDEA"] * MW["MDEA"], ripe["HE"] * MW["HE"]
    assert 100 * md / (md + he) == pytest.approx(94.6, abs=0.1)


def test_mass_and_elements_close_over_the_plant() -> None:
    ins, outs = ("S1", "S2"), ("S13", "S14", "S15")
    assert sum(map(_flow, ins)) == pytest.approx(sum(map(_flow, outs)), rel=1e-3)
    for i, element in enumerate("CHNO"):
        a = sum(n * ATOMS[c][i] for s in ins for c, n in _kmol(s).items())
        b = sum(n * ATOMS[c][i] for s in outs for c, n in _kmol(s).items())
        assert a == pytest.approx(b, rel=1e-3), element


def test_feed_use_above_stoichiometry_and_yield() -> None:
    mdea = _kmol("S13")["MDEA"]
    pure = mdea * MW["MDEA"]
    assert _flow("S2") / pure == pytest.approx(0.795, abs=0.001)
    assert _flow("S1") / pure == pytest.approx(0.276, abs=0.001)
    assert _flow("S2") / pure > 2 * MW["EO"] / MW["MDEA"]
    assert _flow("S1") / pure > MW["MMA"] / MW["MDEA"]
    # RU 1 783 771 C, comparable runs: 86 to 95.6 %
    assert 86.0 <= 100 * 2 * mdea / _kmol("S2")["EO"] <= 95.6
    assert 100 * pure / _flow("S13") == pytest.approx(99.7, abs=0.05)


def test_by_products_are_tracked() -> None:
    formed = _kmol("S5")["HE"] - _kmol("S16")["HE"]
    assert _kmol("S14")["HE"] + _kmol("S13")["HE"] == pytest.approx(formed, rel=1e-3)
    recycled = _kmol("S7")["MMEA"] + _kmol("S11")["MMEA"]
    assert recycled / _kmol("S5")["MMEA"] > 0.99


def test_amine_feed_is_liquid_at_the_pump_suction() -> None:
    """V-101 (D-005): the mixed feed stays below its bubble point, and every inlet can enter."""
    script = (PROCESS / "scripts" / "balance.py").read_text(encoding="utf-8")
    suction = float(re.search(r"^P_AMINE_SUCTION = ([\d.]+)", script, re.M).group(1))
    antoine = {c["id"]: c["vapour_pressure"] for c in _load("process/materials.yaml")["components"]}
    n = _kmol("S3")
    # the discharge temperature: P-101's work included, slightly above the drum's
    t = STREAMS["S3"]["state"]["design"]["temperature"]["value"]
    bubble = sum(v * 10 ** (antoine[c]["a"] - antoine[c]["b"] / (t + antoine[c]["c"])) for c, v in n.items()) / sum(n.values())
    assert suction >= 1.2 * bubble
    for sid in ("S1", "S7", "S9", "S11"):
        assert STREAMS[sid]["state"]["design"]["pressure"]["value"] > suction, sid


def test_design_table_matches_energy_streams() -> None:
    rows = dict(re.findall(r"^\| ([QP]\d+) \| ([\d.]+) \|", (PROCESS / "DESIGN.md").read_text(encoding="utf-8"), re.M))
    energy = [s for s, v in STREAMS.items() if v.get("kind") == "energy"]
    assert sorted(rows) == sorted(energy)
    for sid in energy:
        assert float(rows[sid]) == pytest.approx(_duty(sid), abs=0.05), sid


def test_specific_figures_stated() -> None:
    product = _flow("S13")
    per = lambda *ids: sum(map(_duty, ids)) / product  # noqa: E731
    assert round(per("Q2", "Q6"), 3) == 0.298
    assert round(per("Q4", "Q8"), 3) == 0.419
    assert round(per("P1", "P2", "P3"), 3) == 0.026
    assert round(per("Q1", "Q3", "Q7", "Q9"), 2) == 1.28
    assert round(per("Q5"), 3) == 0.061
    assert (round(_flow("S2") / product, 3), round(_flow("S1") / product, 3)) == (0.793, 0.275)
    assert round(_flow("S14") / product, 3) == 0.067


def test_lci_links_and_market() -> None:
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:EOF"]["dataset"] == {"path": "processes/ethylene-oxide-1/lca/dataset.yaml", "product": "product:EOP"}
    assert mappings["feed:MMAF"]["dataset"] == {"path": "processes/methylamines-1/lca/dataset.yaml", "product": "product:MMAP"}
    market = yaml.safe_load((KIT / "markets" / "n-methyldiethanolamine.yaml").read_text(encoding="utf-8"))["markets"][0]
    assert [s["process"] for s in market["suppliers"]] == ["mdea-1"]
    consumer = yaml.safe_load(
        (KIT / "processes" / "natural-gas-processing-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    assert consumer["exchanges"]["consumable:MDEA"]["chemical"] == market["product"]
    # the open background variant takes the same market, not the Tier 0 activity
    shared = yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    entry = next(v[market["product"]] for v in shared.values() if isinstance(v, dict) and market["product"] in v)
    assert entry["open"]["atlas"] == market["product"]


def test_honest_status() -> None:
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
