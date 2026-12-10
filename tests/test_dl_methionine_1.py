"""dl-methionine-1 (coverage rank 166): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties and temperatures
given by core's conversion model and scripts/balance.py) are read as YAML, and the statements the
folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- the design specification for 150 kt/a holds and the product is at least 99.5 wt% methionine;
- the specific consumptions stated in process.yaml and DESIGN.md D-010 follow from the streams;
- potassium and formate close over the plant (make-up in, purge and product out), and the
  formate the purge carries equals the HCN excess hydrolysed;
- the purge sits where DESIGN.md D-007 puts it against US 10,800,736 B2 (SRC-5);
- DESIGN.md's duty table matches every energy stream;
- the LCI is gate-to-gate with its stated gaps and process.yaml claims no footprint;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with
  CC-BY-4.0 and requires cheme-as-code 1.14.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "dl-methionine-1"
K = 39.098
HCOO = 45.017


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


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


def _potassium(state: dict, mw: dict) -> float:
    """kg/h of potassium in a stream (every potassium component holds one K)."""
    n = _kmol(state, mw)
    return K * sum(n.get(c, 0.0) for c in ("KHCO3", "HCOOK", "KOH", "METK"))


def test_rate_and_purity(streams, mw):
    """D-002: 150 kt/a in 8000 h; at least 99.5 wt% methionine, the rest potassium salts."""
    product = _flow(streams, "S53")
    assert product * 8000 / 1000 == pytest.approx(150000, rel=1e-4)
    kg = _kg(streams["S53"], mw)
    assert kg["MET"] / product == pytest.approx(0.9953, abs=5e-4)
    assert kg["MET"] / product >= 0.995


@pytest.mark.parametrize(("sid", "per_kg"), [
    ("S1", 0.388), ("S2", 0.327), ("S10", 0.184), ("S11", 0.0027), ("S30", 0.027),
    ("S40", 0.034), ("S41", 1.37), ("S48", 0.160), ("S50", 1.089), ("S45", 0.015),
])
def test_specific_consumptions_as_stated(streams, sid, per_kg):
    """process.yaml chemistry notes and DESIGN.md D-010."""
    assert _flow(streams, sid) / _flow(streams, "S53") == pytest.approx(per_kg, rel=0.02)


def test_yields_and_mercaptan_excess(streams, mw):
    """D-004, D-010: 96.3 % on acrolein; mercaptan 0.2 % above the MMP formed, not on the acrolein."""
    met = _kmol(streams["S53"], mw)["MET"]
    acr = _kmol(streams["S1"], mw)["ACR"]
    assert met / acr == pytest.approx(0.963, abs=0.002)
    mesh_off = _kmol(streams["S5"], mw)["MESH"]
    mmp = _kmol(streams["S6"], mw)["MMP"]
    assert mesh_off / mmp == pytest.approx(0.002, rel=0.01)
    assert _kmol(streams["S2"], mw)["MESH"] / acr == pytest.approx(0.981, abs=0.002)


def test_potassium_and_formate_close(streams, mw):
    """D-006: the KOH make-up leaves with the purge and the product; the formate formed from the
    HCN excess leaves with them too."""
    k_in = _potassium(streams["S30"], mw)
    k_out = sum(_potassium(streams[s], mw) for s in ("S48", "S53", "S50", "S45", "S52"))
    assert k_out == pytest.approx(k_in, rel=0.005)
    hcn_excess = _kmol(streams["S12"], mw)["HCN"] - _kmol(streams["S12"], mw)["MMP"] * 0.998
    formate_out = sum(_kmol(streams[s], mw).get("HCOOK", 0.0) for s in ("S48", "S53"))
    assert formate_out == pytest.approx(hcn_excess, rel=0.02)


def test_purge_against_src5(streams, mw):
    """D-007: potassium and formate inside US 10,800,736 B2's purge ranges, methionine above."""
    kg = _kg(streams["S48"], mw)
    total = sum(kg.values())
    k = _potassium(streams["S48"], mw) / total
    formate = kg["HCOOK"] * HCOO / mw["HCOOK"] / total
    met = kg["MET"] / total
    assert 0.06 <= k <= 0.14 and k == pytest.approx(0.105, abs=0.002)
    assert 0.010 <= formate <= 0.017 and formate == pytest.approx(0.0120, abs=0.0005)
    assert met > 0.06 and met == pytest.approx(0.075, abs=0.002)
    assert _flow(streams, "S48") / (_flow(streams, "S48") + _flow(streams, "S49")) == pytest.approx(0.02, rel=1e-4)


def test_saponification_potassium_level(streams, mw):
    """D-006: about 8 wt% potassium in the saponification, 12 wt% in the recycled liquor;
    K+/(hydantoin + methionine) 2.0."""
    for sid, wt in (("S31", 0.0805), ("S51", 0.122)):
        assert _potassium(streams[sid], mw) / _flow(streams, sid) == pytest.approx(wt, abs=0.002)
    n = _kmol(streams["S31"], mw)
    ratio = (n["KHCO3"] + n["HCOOK"] + n.get("KOH", 0.0)) / (n["HYD"] + n["MET"])
    assert ratio == pytest.approx(2.0, abs=0.03)


def test_design_table_matches_energy_streams(sheet):
    """DESIGN.md D-012's duty table holds every energy stream's duty."""
    duties = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}
    table = dict(re.findall(r"^\| (Q\d+|QX|P\d) \| [^|]+ \| ([\d.]+) \|", (PROCESS / "DESIGN.md").read_text(encoding="utf-8"), re.M))
    assert set(table) == set(duties)
    for sid, value in duties.items():
        assert float(table[sid]) == pytest.approx(value, abs=0.15), sid


def test_steam_as_stated(sheet, streams):
    """D-011: LP 0.925 and MP 1.853 kWh/kg, 10.0 GJ/t, stated as not validated."""
    d = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}
    product = _flow(streams, "S53")
    assert (d["Q2"] + d["Q9"] + d["Q11"]) / product == pytest.approx(0.925, abs=0.002)
    assert (d["Q5"] + d["Q6"]) / product == pytest.approx(1.853, abs=0.002)
    assert "not validated" in _text("DESIGN.md")


def test_lci_gate_to_gate_with_its_gaps():
    """D-014: gate-to-gate, the stated feeds missing, no footprint claimed."""
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "gate-to-gate"
    flows = {f["key"]: f for f in lca["flows"]}
    for key in ("feed:ACRF", "feed:MESHF", "feed:HCNF", "product:OFFGAS", "product:RES", "product:PURGE"):
        assert "missing" in flows[key], key
    assert all(flows[f"emission:{c}"].get("free") for c in ("ACR", "MESH", "MMP", "HCN", "METK"))
    gaps = (PROCESS / "lca" / "gaps.csv").read_text(encoding="utf-8")
    assert "feed:ACRF" in gaps and "feed:HCNF" in gaps
    assert _load("process.yaml")["lca"]["source"] == "none"
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:NH3F"]["dataset"]["path"] == "processes/ammonia-1/lca/dataset.yaml"
    assert maps["feed:KOHF"]["use"] == "potassium-hydroxide"


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"] for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"acrolein", "methanethiol", "methionine", "hydrogen-cyanide", "potassium-hydroxide"} <= chems
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "methionine")
    assert entry["rank"] == 166 and entry["covered_by"][0]["process"] == "dl-methionine-1"
    bench = (KIT / "benchmarks" / "nitrogen-organics.yaml").read_text(encoding="utf-8")
    assert "process: dl-methionine-1" in bench
    assert "[`dl-methionine-1`](processes/dl-methionine-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert re.search(r"requires: cheme-as-code>=1\.14", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))


def test_text_files_are_lf():
    """The review's CRLF finding: every text file of the folder is LF."""
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
