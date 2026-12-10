"""trimethylolpropane-1 (#1420): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements the folder makes are checked against
them:

- the reactor feed holds US 3 183 274 A's 8 mol formaldehyde and 1.1 mol NaOH per mol
  n-butyraldehyde at 16.1 wt% formaldehyde, the recovered formalin is about 20 wt%, the
  concentrate holds 44.5 wt% water and 20 wt% sodium formate, the extract 0.15 part formate per
  100 parts TMP, and the extraction runs at the patent's solvent and water ratios;
- every reaction balances its elements, and the whole plant closes its C, H, O and Na balances;
- scripts/balance.py closes every step's energy balance and gives R-101's outlet near the
  patent's 58 C; the duties it writes are the flowsheet's;
- the specific consumptions stated in process.yaml follow from the streams; the process is
  public with CC-BY-4.0.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "trimethylolpropane-1"
ATOMS = {"C": 12.011, "H": 1.008, "O": 15.999, "Na": 22.990}


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def sheet() -> dict:
    return _load("process/flowsheet.yaml")


@pytest.fixture(scope="module")
def comps() -> dict[str, dict]:
    return {c["id"]: c for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams(sheet) -> dict[str, dict]:
    return {s["id"]: s for s in sheet["streams"] if s.get("kind") != "energy"}


def _kg(stream: dict, comps) -> dict[str, float]:
    state = stream["state"]["design"]
    comp = state["composition"]
    x = comp["values"]
    flow = state["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] * comps[c]["molar_mass"] for c in x if x[c] > 0}
    return {c: flow * x[c] for c in x if x[c] > 0}


def _wt(stream, comps) -> dict[str, float]:
    kg = _kg(stream, comps)
    total = sum(kg.values())
    return {c: v / total for c, v in kg.items()}


def _kmol(stream, comps) -> dict[str, float]:
    return {c: v / comps[c]["molar_mass"] for c, v in _kg(stream, comps).items()}


def _atoms(formula: str) -> dict[str, int]:
    return {e: int(n) if n else 1 for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)}


def test_public_and_core_version():
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert _load("plant.yaml")["requires"] == "cheme-as-code>=1.14"


def test_reactor_feed_of_the_patent(streams, comps):
    feed = _kmol(streams["S8"], comps)
    assert feed["HCHO"] / feed["NBAL"] == pytest.approx(8.0, rel=1e-3)
    assert feed["NAOH"] / feed["NBAL"] == pytest.approx(1.1, rel=1e-3)
    assert _wt(streams["S8"], comps)["HCHO"] == pytest.approx(0.161, abs=5e-4)
    # methanol stays far below US 4 514 578 A's 0.1 mol per mol formaldehyde
    assert feed.get("MEOH", 0.0) / feed["HCHO"] < 0.01


def test_compositions_of_the_patent(streams, comps):
    assert _wt(streams["S14"], comps)["HCHO"] == pytest.approx(0.20, abs=0.005)
    conc = _wt(streams["S17"], comps)
    assert conc["H2O"] == pytest.approx(0.445, abs=0.003)
    assert conc["NAFO"] == pytest.approx(0.200, abs=0.003)
    ext = _kg(streams["S21"], comps)
    assert ext["NAFO"] / ext["TMP"] * 100 == pytest.approx(0.15, abs=0.03)
    feed = sum(_kg(streams["S18"], comps).values())
    assert sum(_kg(streams["S19"], comps).values()) / feed == pytest.approx(0.18, rel=1e-3)
    assert _kg(streams["S20"], comps)["ETAC"] / feed == pytest.approx(3.24, rel=1e-3)
    assert _wt(streams["S32"], comps)["TMP"] > 0.999
    assert sum(_kg(streams["S32"], comps).values()) == pytest.approx(5000, rel=0.001)


def test_reactions_balance_their_elements(comps):
    for r in _load("process/reactions.yaml")["reactions"]:
        total: dict[str, float] = {}
        for c, nu in r["stoichiometry"].items():
            for e, k in _atoms(comps[c]["formula"]).items():
                total[e] = total.get(e, 0.0) + nu * k
        assert all(abs(v) < 1e-9 for v in total.values()), r["id"]


def test_plant_closes_its_element_balance(sheet, streams, comps):
    feeds = {t["id"] for t in sheet["feeds"]}
    products = {t["id"] for t in sheet["products"]}
    inflow: dict[str, float] = {}
    outflow: dict[str, float] = {}
    for s in streams.values():
        src, dst = s["from"].split(".")[0], s["to"].split(".")[0]
        side = inflow if src in feeds else outflow if dst in products else None
        if side is None:
            continue
        for c, n in _kmol(s, comps).items():
            for e, k in _atoms(comps[c]["formula"]).items():
                side[e] = side.get(e, 0.0) + n * k * ATOMS[e]
    for e in ATOMS:
        assert outflow[e] == pytest.approx(inflow[e], rel=1e-4), e


def test_balance_script_closes_and_matches_the_flowsheet(sheet, tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("tmp_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    target = tmp_path / "out.json"
    monkeypatch.setenv("BALANCE_OUTPUT", str(target))
    module.main()  # raises SystemExit when a step's energy balance is open or a duty negative
    out = json.loads(target.read_text(encoding="utf-8"))["cases"]["design"]
    duties = {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"]
              if s.get("kind") == "energy"}
    for k, v in out.items():
        if "duty" in v:
            assert duties[k] == pytest.approx(v["duty"], abs=0.11), k
    # R-101 is adiabatic, as US 3 183 274 A runs it to 58 C
    assert out["S9"]["temperature"] == pytest.approx(331.15, abs=3.0)


def test_stated_consumptions(streams, comps):
    product = sum(_kg(streams["S32"], comps).values())
    per_kg = {sid: sum(_kg(streams[sid], comps).values()) / product
              for sid in ("S1", "S2", "S3", "S35", "S33", "S37")}
    text = " ".join((PROCESS / "process.yaml").read_text(encoding="utf-8").split())
    for sid, stated in (("S1", "0.610"), ("S2", "1.609"), ("S3", "0.745"), ("S35", "0.604"),
                        ("S33", "0.117"), ("S37", "2.03")):
        assert f"{float(stated):.{len(stated.split('.')[1])}f}" == f"{per_kg[sid]:.{len(stated.split('.')[1])}f}", sid
        assert stated in text, sid
