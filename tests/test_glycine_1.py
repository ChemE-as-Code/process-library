"""glycine-1 (issue #1443): the facts its files must keep.

- the process is public with CC-BY-4.0, its chemicals are in the registry, and coverage names it;
- the plant's overall mass balance closes on the flowsheet's boundary streams;
- the methanol ratio follows US 3,215,736 Example II (3.4 kg per kg dissolved glycine);
- every reaction balances by element.
"""

from __future__ import annotations

import re
from pathlib import Path

import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "glycine-1"


def _load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_public_registry_and_coverage():
    manifest = _load(PROC / "process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    slugs = {c["slug"] for c in _load(KIT / "chemicals" / "chemicals.yaml")["chemicals"]}
    for group in ("inputs", "outputs", "utilities"):
        for flow in manifest["chemistry"][group]:
            assert flow["chemical"].split("/")[0] in slugs, flow["chemical"]
    entry = next(e for e in _load(KIT / "coverage.yaml")["entries"] if e["id"] == "glycine")
    assert any(c["process"] == "glycine-1" for c in entry["covered_by"])


def _streams():
    flow = _load(PROC / "process" / "flowsheet.yaml")
    return flow, {s["id"]: s for s in flow["streams"] if s.get("kind") != "energy"}


def test_overall_mass_balance_closes():
    flow, streams = _streams()
    feeds = {f["id"] for f in flow["feeds"]}
    products = {p["id"] for p in flow["products"]}
    mass_in = sum(s["state"]["design"]["flow"]["value"] for s in streams.values() if s["from"].split(".")[0] in feeds)
    mass_out = sum(s["state"]["design"]["flow"]["value"] for s in streams.values() if s["to"].split(".")[0] in products)
    assert abs(mass_in - mass_out) <= 1.0 + 0.005 * mass_in


def test_methanol_ratio_follows_example_ii():
    flow, _ = _streams()
    spec = next(s for s in flow["specs"] if s["id"] == "methanol")
    assert spec["target"]["per"] == {"stream": "S09", "component": "GLY"}
    assert spec["target"]["value"] == 3.4


def _elements(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def test_reactions_balance_by_element():
    comps = {c["id"]: c["formula"] for c in _load(PROC / "process" / "materials.yaml")["components"]}
    for rx in _load(PROC / "process" / "reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for cid, nu in rx["stoichiometry"].items():
            for el, n in _elements(comps[cid]).items():
                total[el] = total.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in total.values()), (rx["id"], total)
