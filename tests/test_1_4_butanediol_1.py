"""1-4-butanediol-1 (#579): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes in DESIGN.md,
README.md, process.yaml and lca/ are checked against them:

- the ethynylation's per-pass shares follow from US 4 117 248 A Example 1's effluent, and the
  reactor liquor and the butynediol solution are inside the patents' ranges;
- every reaction balances its elements and its heat of reaction follows from the formation
  enthalpies scripts/balance.py uses (read from the script);
- the separators' outlets close on their inlets per component;
- scripts/balance.py runs and closes the plant's energy balance; DESIGN.md's duty table
  matches the energy streams;
- the acetylene's partial pressure in R-101 is inside the patent's range and the compressed
  acetylene below 1.4 bar and the total below 200 kPa(a) (D-009);
- the yields, the product purity and the specific consumptions stated in process.yaml,
  README.md and lca/lca.yaml follow from the streams, the LCA outputs are current with their
  inputs, the feeds are linked to their library producers, thf-1 links this entry, and the
  process is public with CC-BY-4.0.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "1-4-butanediol-1"
GASES = ("C2H2", "CO2", "H2", "N2")


def _balance():
    spec = importlib.util.spec_from_file_location("bdo_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _sha(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def _atoms(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"]
            if s.get("kind") == "energy"}


def _kmol(state: dict, comps) -> dict[str, float]:
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def _kg(state: dict, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in _kmol(state, comps).items()}


def _wt(state, comps) -> dict[str, float]:
    kg = _kg(state, comps)
    total = sum(kg.values())
    return {c: v / total for c, v in kg.items()}


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["id"] == PROCESS.name
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.13"


def test_ethynylation_shares_of_the_patent():
    """US 4 117 248 A Example 1: 30.6 wt% butynediol, 0.7 wt% propargyl alcohol, 1.31 wt%
    formaldehyde in the effluent; the formaldehyde shares that leaves to each."""
    byd, pa, hcho = 30.6 / 86.090, 0.7 / 56.064, 1.31 / 30.026
    total = 2 * byd + pa + hcho
    shares = {r["id"]: r["conversion"]["value"] for r in _load("process/reactions.yaml")["reactions"]}
    assert shares["EB"] == pytest.approx(2 * byd / total, abs=0.01)
    assert shares["EP"] == pytest.approx(pa / total, abs=0.001)


def test_liquors_inside_the_patents_ranges(streams, comps):
    feed = _wt(streams["S5"], comps)  # R-101's liquid feed: 20-50 wt% formaldehyde (SRC-1)
    assert 0.20 <= feed["HCHO"] <= 0.50
    eff = _wt(streams["S10"], comps)  # its degassed effluent: 20-60 wt% butynediol (SRC-1)
    assert 0.20 <= eff["BYD"] <= 0.60
    hyd = _wt(streams["S12"], comps)  # hydrogenated as a 30-60 wt% solution (SRC-2)
    assert 0.30 <= hyd["BYD"] <= 0.60
    product = _wt(streams["S26"], comps)
    assert product["BDO"] >= 0.999


def test_reactions_balance_and_heats(comps):
    script = _balance()
    for r in _load("process/reactions.yaml")["reactions"]:
        change: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for el, n in _atoms(comps[c]["formula"]).items():
                change[el] = change.get(el, 0) + nu * n
        assert all(abs(v) < 1e-9 for v in change.values()), r["id"]
        hf = {c: (script.HF_GAS[c] if c in GASES else script.HF_LIQ[c]) for c in r["stoichiometry"]}
        dh = sum(nu * hf[c] for c, nu in r["stoichiometry"].items())
        assert r["heat_of_reaction"]["value"] == pytest.approx(dh, abs=10.0), r["id"]


def test_separators_close(sheet, streams, comps):
    ins: dict[str, list[str]] = {}
    outs: dict[str, list[str]] = {}
    for s in sheet["streams"]:
        if s.get("kind") == "energy":
            continue
        outs.setdefault(s["from"].split(".")[0], []).append(s["id"])
        ins.setdefault(s["to"].split(".")[0], []).append(s["id"])
    separators = [st["id"] for st in sheet["steps"] if "recovery" in st]
    assert len(separators) == 6
    for sid in separators:
        total_in: dict[str, float] = {}
        total_out: dict[str, float] = {}
        for s in ins[sid]:
            for c, v in _kg(streams[s], comps).items():
                total_in[c] = total_in.get(c, 0.0) + v
        for s in outs[sid]:
            for c, v in _kg(streams[s], comps).items():
                total_out[c] = total_out.get(c, 0.0) + v
        for c in set(total_in) | set(total_out):
            assert total_out.get(c, 0.0) == pytest.approx(total_in.get(c, 0.0), abs=0.05), (sid, c)


def test_balance_script_closes_the_energy_balance(capsys):
    _balance().main()
    out = capsys.readouterr().out
    closure = float(re.search(r"closes within (-?[\d.]+) kW", out).group(1))
    assert abs(closure) < 1.0


def test_acetylene_pressures(streams, comps):
    """D-009: R-101's acetylene partial pressure as SRC-1 (0.4-1.5 atm), the compressed gas
    below 1.4 bar of acetylene (acetylene-1's source) and 200 kPa(a) in total (Wikipedia)."""
    s4 = _kmol(streams["S4"], comps)
    p4 = streams["S4"]["pressure"]["value"]
    assert p4 < 200.0
    assert p4 * s4["C2H2"] / sum(s4.values()) <= 140.0
    s6 = _kmol(streams["S6"], comps)
    liquid = {c: n for c, n in s6.items() if c not in GASES}
    p_w = liquid["H2O"] / sum(liquid.values()) * _balance().PSAT_H2O_R101
    dry = {c: n for c, n in s6.items() if c in GASES}
    p_c2h2 = (streams["S6"]["pressure"]["value"] - p_w) * dry["C2H2"] / sum(dry.values())
    assert 0.4 * 101.325 <= p_c2h2 <= 1.5 * 101.325


def test_design_duty_table_matches(duties):
    design = (PROCESS / "DESIGN.md").read_text(encoding="utf-8")
    for row in re.findall(r"^\| ([QP]\d+) \| ([\d.]+) \|", design, re.M):
        assert duties[row[0]] == pytest.approx(float(row[1]), abs=0.05), row[0]


def test_yields_and_consumptions(streams, comps, duties):
    bdo_kmol = _kmol(streams["S26"], comps)["BDO"]
    product = sum(_kg(streams["S26"], comps).values())
    desc = _text("process.yaml")
    for feed, comp, n in (("S1", "C2H2", 1), ("S2", "HCHO", 2), ("S13", "H2", 2)):
        yld = n * bdo_kmol / _kmol(streams[feed], comps)[comp]
        assert f"{yld * 100:.1f} %" in desc, feed
    per = {s: sum(_kg(streams[s], comps).values()) / product for s in ("S1", "S2", "S13", "S28")}
    assert f"{per['S1']:.3f} kg acetylene" in desc
    assert f"{per['S2']:.3f} kg formalin" in desc
    assert f"{per['S13']:.4f} kg hydrogen" in desc
    mps = (duties["Q9"] + duties["Q11"]) / product
    power = sum(v for k, v in duties.items() if k.startswith("P")) / product
    cw = sum(duties[k] for k in ("Q1", "Q2", "Q4", "Q6", "Q7", "Q8", "Q10", "Q12", "Q13")) / product
    for text in (_text("README.md"), _text("DESIGN.md")):
        assert f"{mps:.3f} kWh MP steam" in text
        assert f"{cw:.2f} kWh to cooling water" in text
        assert f"{power:.3f} kWh" in text
    lca = _text("lca/lca.yaml")
    assert f"S1, {per['S1']:.3f} kg/kg" in lca and f"S28, {per['S28']:.3f} kg/kg" in lca
    assert f"{mps:.3f} kWh/kg" in lca and f"{power:.3f} kWh/kg" in lca and f"{cw:.2f} kWh/kg" in lca


def test_lca_outputs_are_current_with_their_inputs():
    """cheme assess lca --check fails when an input changed after --write; so does this."""
    manifest = json.loads((PROCESS / "lca" / "manifest.json").read_text(encoding="utf-8"))
    dataset = _load("lca/dataset.yaml")
    recorded = {**manifest["inputs"], **dataset["provenance"]["files"]}
    assert "process.yaml" in recorded and "process/flowsheet.yaml" in recorded
    stale = [rel for rel, h in recorded.items() if _sha(PROCESS / rel) != h]
    assert not stale, f"edited after cheme assess lca --write: {stale}; rerun it and commit"


def test_lci_links():
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ACET"]["dataset"] == {"path": "processes/acetylene-1/lca/dataset.yaml", "product": "product:ACETYLENE"}
    assert mappings["feed:FORM"]["dataset"] == {"path": "processes/formaldehyde-1/lca/dataset.yaml", "product": "product:FORMALIN"}
    assert mappings["feed:H2F"]["dataset"] == {"path": "processes/hydrogen-1/lca/dataset.yaml", "product": "product:H2"}
    for rel in ("acetylene-1", "formaldehyde-1", "hydrogen-1"):
        assert (KIT / "processes" / rel / "lca" / "dataset.yaml").exists()


def test_thf_links_this_entry():
    thf = yaml.safe_load((KIT / "processes" / "thf-1" / "lca" / "mappings.yaml").read_text(encoding="utf-8"))
    link = thf["exchanges"]["feed:BDOF"]["dataset"]
    assert link == {"path": "processes/1-4-butanediol-1/lca/dataset.yaml", "product": "product:BDOP"}
    products = [e for e in _load("lca/dataset.yaml")["exchanges"] if e.get("key") == "product:BDOP"]
    assert products, "the dataset must export product:BDOP"
