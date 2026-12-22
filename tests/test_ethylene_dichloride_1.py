"""ethylene-dichloride-1 (coverage rank 185): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (the reactor and the purification train by DWSIM, the
incinerator and the scrubber by core's propagate and scripts/edc_balance.py) are read as YAML, and the
statements the folder makes in DESIGN.md, process.yaml and lca/ are checked against them:

- the capacity and the product's composition;
- the reactor's feed ratio, conversions and the heat it raises as steam, the plant's mass, carbon and chlorine balances;
- the specific consumptions stated in process.yaml follow from the streams;
- the duties of DESIGN.md D-008 match the energy streams, the reactor's steam is exported and not credited (D-009);
- the vent and the heavy ends burn at 1373 K, the scrubber is dosed at 5 % excess, the stack gas is saturated (D-010);
- the LCI is cradle-to-gate with one allocated product and links ethylene-1 and chlor-alkali-1;
- the registry, coverage, benchmarks and REFERENCE.md name the entry; it is public with CC-BY-4.0 and requires
  cheme-as-code 1.17.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ethylene-dichloride-1"
CARBON = {"C2H4": 2, "C2H6": 2, "EDC": 2, "TCE": 2, "ETCL": 2, "CH4": 1, "CO2": 1}
CHLORINE = {"CL2": 2, "HCL": 1, "EDC": 2, "TCE": 3, "ETCL": 1, "NACL": 1}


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
    return {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}


@pytest.fixture(scope="module")
def duties(sheet) -> dict[str, float]:
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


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


def _atoms(streams, mw, sids, table) -> float:
    return sum(n * table.get(c, 0) for sid in sids for c, n in _kmol(streams[sid], mw).items())


def test_rate_and_product(streams, mw):
    """D-002, D-019: 400 kt/a in 8000 h (402.4 kt/a with the rigorous C201); 99.7 mol% EDC, at least 99.5 wt%."""
    product = _flow(streams, "S19")
    assert product == pytest.approx(50306.1, abs=1.0)
    assert product * 8000 / 1e6 == pytest.approx(402.4, abs=0.1)
    kg = _kg(streams["S19"], mw)
    assert kg["EDC"] / product >= 0.995
    x = streams["S19"]["composition"]["values"]
    assert x["EDC"] == pytest.approx(0.9973, abs=0.001)
    assert x["TCE"] == pytest.approx(0.000216, rel=0.01)
    assert streams["S19"]["pressure"]["value"] == 300
    assert streams["S19"]["temperature"]["value"] == pytest.approx(313.3, abs=0.5)


def test_reactor_feed_and_conversion(streams, mw, sheet):
    """D-003, D-004, D-005: 1.005 mol of ethylene per mol of Cl2; 99.2 % of the chlorine to EDC."""
    eth = _kmol(streams["S1"], mw)
    cl2 = _kmol(streams["S2"], mw)
    assert sum(eth.values()) / cl2["CL2"] == pytest.approx(1.005, abs=0.0005)  # 1.005 mol of feed per mol, 0.05 mol% of it ethane
    assert cl2["CL2"] == pytest.approx(511.99, abs=0.05)
    out = _kmol(streams["S4"], mw)
    liq = _kmol(streams["S5"], mw)
    edc = out["EDC"] + liq["EDC"]
    assert edc / cl2["CL2"] == pytest.approx(0.992 + 0.0, abs=0.003)
    assert out.get("CL2", 0.0) + liq.get("CL2", 0.0) == pytest.approx(0.0, abs=1e-6)
    r101 = next(s for s in sheet["steps"] if s["id"] == "R101")
    assert r101["reactions"] == ["DCL", "DCS", "DCB"]
    rx = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    assert [rx[k]["conversion"]["value"] for k in ("DCL", "DCS", "DCB")] == [0.992, 0.006, 0.002]
    assert streams["S4"]["temperature"]["value"] == pytest.approx(386.15, abs=0.01)
    assert streams["S4"]["pressure"]["value"] == 250


def test_plant_balances(streams, mw):
    """The plant's mass, carbon and chlorine close (the incinerator and scrubber included)."""
    ins = ("S1", "S2", "S30", "S31", "S34", "S38")
    outs = ("S19", "S36", "S37")
    mass_in = sum(_flow(streams, s) for s in ins)
    mass_out = sum(_flow(streams, s) for s in outs)
    assert mass_in == pytest.approx(mass_out, rel=2e-4)
    c_in = _atoms(streams, mw, ins, CARBON)
    c_out = _atoms(streams, mw, outs, CARBON)
    assert c_in == pytest.approx(c_out, rel=2e-3)
    cl_in = _atoms(streams, mw, ins, CHLORINE)
    cl_out = _atoms(streams, mw, outs, CHLORINE)
    assert cl_in == pytest.approx(cl_out, rel=2e-3)


def test_specific_consumptions(streams, duties):
    """process.yaml and D-011: the per-kg figures follow from the streams."""
    p = _flow(streams, "S19")
    assert _flow(streams, "S1") / p == pytest.approx(0.2868, abs=5e-4)
    assert _flow(streams, "S2") / p == pytest.approx(0.7272, abs=5e-4)
    assert _flow(streams, "S2") * 0.991881 / p == pytest.approx(0.7213, abs=5e-4)
    assert _flow(streams, "S34") / p == pytest.approx(0.0127, abs=5e-5)
    assert duties["Q4"] / p == pytest.approx(0.160, abs=1e-3)
    cw = (duties["Q2"] + duties["Q5"] + duties["Q6"] + duties["Q8"]) / p
    assert cw == pytest.approx(0.250, abs=1e-3)
    assert duties["Q1"] / p == pytest.approx(0.544, abs=1e-3)
    assert _flow(streams, "S37") / p == pytest.approx(0.0504, abs=2e-4)
    co2 = _kg(streams["S36"], {"CO2": 44.009, "H2O": 18.015, "N2": 28.013, "O2": 31.999})["CO2"]
    assert co2 / p == pytest.approx(0.0114, abs=1e-4)


def test_duty_table(sheet, duties):
    """D-008, D-009, D-019 (update 2026-12-22): the duties of DESIGN.md match the energy streams; the steam raised is exported, not credited."""
    expected = {"Q1": 27389, "Q2": 2344, "Q3": 142, "Q4": 8063, "Q5": 8691, "Q6": 262, "Q7": 4.2, "Q8": 1283.5,
                "Q9": 34.5, "Q10": 4.1, "Q11": 1.5, "Q12": 16.77, "Q13": 13.16}
    for q, kw in expected.items():
        assert duties[q] == pytest.approx(kw, rel=2e-3, abs=0.02), q
    text = _text("DESIGN.md")
    for token in ("27 389", "2 344", "8 063", "8 691", "1 282"):
        assert token in text, token
    stm = next(p for p in sheet["products"] if p["id"] == "STMX")
    assert stm["utility"]["kind"] == "steam"
    # D-017: the steam raised has at least a 10 K approach to the reactor outlet
    r101_out = next(s["state"]["design"]["temperature"]["value"] for s in sheet["streams"] if s["id"] == "S4")
    assert r101_out - stm["utility"]["supply_temperature"]["value"] >= 10.0
    # D-016: every drive is counted, 74.5 kW or about 1.5 kWh/t of EDC
    power = sum(duties[q] for q in ("Q7", "Q9", "Q10", "Q11", "Q12", "Q13"))
    assert power == pytest.approx(74.5, abs=0.3)
    assert {s["from"].split(".")[0] for s in sheet["streams"] if s.get("kind") == "energy" and s["from"].startswith("POWER.")} == {"POWER"}
    assert sum(1 for s in sheet["streams"] if s.get("kind") == "energy" and s["from"].startswith("POWER.")) == 6
    lca = _load("lca/lca.yaml")
    assert lca["allocation"]["shares"] == {"EDCP": 1.0, "STMX": 0.0}
    # reaction heat: the direct chlorination of the formation enthalpies, -182.65 kJ/mol, within 1.5 % of the BREF's -180
    rx = {r["id"]: r for r in _load("process/reactions.yaml")["reactions"]}
    assert rx["DCL"]["heat_of_reaction"]["value"] == pytest.approx(-182650, abs=100)
    assert abs(rx["DCL"]["heat_of_reaction"]["value"] / -180000 - 1) < 0.015


def test_heavy_ends_and_light_ends_limitation(streams, mw):
    """D-007, D-019: the rigorous column's bottoms close to 1; chloroethane stays in the product (no light-ends column)."""
    heavies = streams["S16"]["composition"]["values"]
    assert sum(heavies.values()) == pytest.approx(1.0, abs=1e-4)
    assert heavies["EDC"] == pytest.approx(0.0541, abs=0.001)
    assert _flow(streams, "S16") / _flow(streams, "S19") == pytest.approx(0.00536, abs=2e-4)
    assert streams["S19"]["composition"]["values"]["ETCL"] == pytest.approx(0.00094, rel=0.02)
    text = _text("DESIGN.md")
    assert "Light-ends column" in text and "not modelled" in text


def test_incinerator_and_scrubber(streams, mw):
    """D-010: 1373 K flue gas, caustic at 5 % over the HCl, stack gas saturated at 343 K."""
    assert streams["S33"]["temperature"]["value"] == pytest.approx(1373.15)
    hcl = _kmol(streams["S33"], mw)["HCL"]
    naoh = _kmol(streams["S34"], mw)["NAOH"]
    assert naoh / hcl == pytest.approx(1.05, abs=1e-3)
    n = _kmol(streams["S36"], mw)
    p_w = n["H2O"] / sum(n.values()) * streams["S36"]["pressure"]["value"]
    t = streams["S36"]["temperature"]["value"]
    p_sat = 100.0 * 10 ** (5.20389 - 1733.926 / (t - 39.485))
    assert p_w == pytest.approx(p_sat, rel=0.02)
    brine = _kg(streams["S37"], mw)
    assert brine["NACL"] / _flow(streams, "S37") == pytest.approx(0.17, abs=0.01)
    # the flue gas holds no organics: complete destruction is the model's assumption
    for c in ("C2H4", "C2H6", "EDC", "TCE", "ETCL"):
        assert streams["S33"]["composition"]["values"].get(c, 0.0) == 0.0
    assert "Article 50(2)" in _text("DESIGN.md") or "Art. 50(2)" in _text("DESIGN.md")


def test_simulation_scope():
    """D-012: the incinerator and the scrubber are outside DWSIM (electrolyte); the rest is simulated.
    D-016: the power-only steps of the drives are excluded too (their power comes from scripts/edc_balance.py)."""
    sim = _load("process/simulation.yaml")
    assert sim["simulator"] == "dwsim"
    assert set(sim["exclude"]) == {"M501", "X501", "R501", "V501", "P101", "P202", "K201"}
    assert {"R101", "E101", "V101", "E102", "C201", "E201", "P201"} <= set(sim["specs"])
    assert sim["method_selection"]["facts"]["is_electrolyte"] is False
    assert (PROCESS / "process" / "simulation-run.json").is_file()


def test_lci_allocation_and_links():
    """D-011: cradle-to-gate, one allocated product, ethylene and chlorine from the library's producers."""
    lca = _load("lca/lca.yaml")
    assert lca["boundary"] == "cradle-to-gate"
    assert lca["allocation"]["coproducts"] == ["EDCP", "STMX"]
    flows = {f["key"]: f for f in lca["flows"]}
    for key in ("feed:ETH", "feed:CL2", "feed:POWER", "feed:STEAM", "product:CW", "product:WW"):
        assert "missing" in flows[key], key
    assert flows["product:STK"]["emission"] is True
    assert flows["feed:QW"]["resource"] is True
    assert {c["id"] for c in lca["cutoff"]} == {"ferric-chloride", "stabiliser-and-nitrogen"}
    maps = _load("lca/mappings.yaml")["exchanges"]
    assert maps["feed:ETH"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert maps["feed:CL2"]["dataset"] == {"path": "processes/chlor-alkali-1/lca/dataset.yaml", "product": "product:CL2"}
    assert maps["feed:NAOH"]["dataset"]["product"] == "product:NAOH"
    assert maps["feed:STEAM"]["use"] == "steam-heat"
    assert maps["feed:NG"]["use"] == "natural-gas"
    assert "EDCP 100.0%" in (PROCESS / "lca" / "results.md").read_text(encoding="utf-8")


def test_registry_coverage_benchmarks_and_reference():
    chems = {c["slug"]: c for c in yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    assert {"ethylene-dichloride", "ethylene", "chlorine", "sodium-hydroxide"} <= set(chems)
    assert chems["ethylene-dichloride"]["cas"] == "107-06-2"
    cov = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in cov if e["id"] == "ethylene-dichloride")
    assert entry["covered_by"][0]["process"] == "ethylene-dichloride-1"
    assert entry["chemical"] == "ethylene-dichloride"
    bench = (KIT / "benchmarks" / "chlorinated-organics.yaml").read_text(encoding="utf-8")
    assert "process: ethylene-dichloride-1" in bench
    assert bench.count("edc-specific-") >= 6  # three KPIs, defined and bound
    assert "[`ethylene-dichloride-1`](processes/ethylene-dichloride-1/)" in (KIT / "REFERENCE.md").read_text(encoding="utf-8")


def test_public_and_core_pin():
    proc = _load("process.yaml")
    assert proc["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert proc["maturity"] == "concept"
    assert re.search(r"requires: cheme-as-code>=1\.17", (PROCESS / "plant.yaml").read_text(encoding="utf-8"))
    assert proc["id"] == "ethylene-dichloride-1"


def test_text_files_are_lf():
    crlf = [p.relative_to(PROCESS).as_posix() for p in PROCESS.rglob("*")
            if p.is_file() and ".claude" not in p.parts and p.suffix in {".yaml", ".md", ".py", ".csv", ".json", ".xml"}
            and b"\r\n" in p.read_bytes()]
    assert crlf == []
