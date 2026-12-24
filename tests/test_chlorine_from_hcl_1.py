"""chlorine-from-hcl-1 (coverage rank 215): the folder's stated numbers against its own flowsheet.

Fast and without core. The streams of process/flowsheet.yaml are read as YAML and checked against
what DESIGN.md, process.yaml and lca/ state: the basis (tdi-1's by-product HCl), the reactor, the
balances of mass and elements, the specific consumptions, the LCI links, the market and the registry.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "chlorine-from-hcl-1"
INS, OUTS = ("S1", "S4", "S21", "S29", "S30"), ("S18", "S22", "S26", "S32", "S33", "S34")
ATOMS = {
    "H": {"HCL": 1, "H2O": 2, "ODCB": 4, "H2SO4": 2, "NAOH": 1},
    "CL": {"HCL": 1, "CL2": 2, "ODCB": 2, "NACL": 1, "NACLO": 1},
    "O": {"O2": 2, "H2O": 1, "H2SO4": 4, "NAOH": 1, "NACLO": 1},
    "AR": {"AR": 1},
    "S": {"H2SO4": 1},
    "NA": {"NAOH": 1, "NACL": 1, "NACLO": 1},
    "C": {"ODCB": 6},
}
ATOMIC_MASS = {"H": 1.008, "CL": 35.45, "O": 15.999, "AR": 39.948, "S": 32.06, "NA": 22.990, "C": 12.011}
# D-010: kg/h, for the six-digit flows of the committed flowsheet. The 0.001 kg/h of the
# full-precision balance is enforced by scripts/balance.py itself (check_balance_scripts.py runs it).
FLOWSHEET_TOLERANCE = 0.1


def _yaml(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mw() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _yaml(PROCESS / "process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def states() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _yaml(PROCESS / "process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def kmol(states, mw) -> dict[str, dict[str, float]]:
    out = {}
    for sid, state in states.items():
        if "composition" not in state:
            continue
        x, flow = state["composition"]["values"], state["flow"]["value"]
        if state["composition"]["basis"] == "mole_fraction":
            total = sum(v * mw[c] for c, v in x.items())
            out[sid] = {c: flow * v / total for c, v in x.items()}
        else:
            out[sid] = {c: flow * v / mw[c] for c, v in x.items()}
    return out


@pytest.fixture(scope="module")
def chlorine(kmol, mw) -> float:
    return kmol["S26"]["CL2"] * mw["CL2"]


def test_basis_is_the_by_product_of_tdi_1(states, chlorine):
    """D-002: all of tdi-1's anhydrous HCl; 85.6 kt/a of chlorine in 8000 h."""
    tdi = _yaml(KIT / "processes/tdi-1/lca/dataset.yaml")
    hcl = next(e["amount"] for e in tdi["exchanges"] if e["key"] == "product:HCLG")
    assert states["S1"]["flow"]["value"] == pytest.approx(hcl, rel=1e-4)
    assert chlorine * 8000 / 1e6 == pytest.approx(85.6, abs=0.1)


def test_reactor(kmol, states):
    """D-004: HCl/O2 = 2 at the inlet, 85 % conversion, products 2:2:4:1; the outlet as stated."""
    a, b = kmol["S8"], kmol["S9"]
    assert a["HCL"] / a["O2"] == pytest.approx(2.0, rel=1e-3)
    used = a["HCL"] - b["HCL"]
    assert used / a["HCL"] == pytest.approx(0.85, abs=1e-4)
    assert (a["O2"] - b["O2"]) * 4 == pytest.approx(used, rel=1e-4)
    assert (b["CL2"] - a["CL2"]) * 2 == pytest.approx(used, rel=1e-4)
    assert (b["H2O"] - a["H2O"]) * 2 == pytest.approx(used, rel=1e-4)
    assert states["S9"]["temperature"]["value"] == 583.15
    assert states["S9"]["pressure"]["value"] == 450


def test_plant_balances(states, kmol):
    """D-010: mass and every element of the rounded flowsheet close within 0.1 kg/h."""
    mass_in, mass_out = (sum(states[s]["flow"]["value"] for s in g) for g in (INS, OUTS))
    assert mass_in == pytest.approx(mass_out, rel=0, abs=FLOWSHEET_TOLERANCE)
    for element, table in ATOMS.items():
        a, b = (ATOMIC_MASS[element] * sum(n * table.get(c, 0) for s in g for c, n in kmol[s].items()) for g in (INS, OUTS))
        assert a == pytest.approx(b, rel=0, abs=FLOWSHEET_TOLERANCE), element


def test_specific_consumptions(kmol, mw, chlorine):
    """D-006, D-009: 1.030 kg HCl and 0.231 kg O2 per kg, just above the stoichiometry."""
    hcl, o2 = kmol["S1"]["HCL"] * mw["HCL"] / chlorine, kmol["S4"]["O2"] * mw["O2"] / chlorine
    assert hcl == pytest.approx(1.030, abs=0.001) and hcl > 2 * mw["HCL"] / mw["CL2"]
    assert o2 == pytest.approx(0.231, abs=0.001) and o2 > 0.5 * mw["O2"] / mw["CL2"]


def test_product_and_vent(states, kmol):
    """D-008, D-009: 99.9 mol% Cl2 with 0.08 % O2; at most 1 mg Cl2 per dry m3 in the vent."""
    x = states["S26"]["composition"]["values"]
    assert x["CL2"] == pytest.approx(0.999, abs=0.0005) and x["O2"] == pytest.approx(0.0008, abs=0.0001)
    vent = kmol["S33"]
    dry = sum(v for c, v in vent.items() if c != "H2O") * 22.414
    assert vent["CL2"] * 70.9e6 / dry <= 1.005


def test_stripper_bottoms_and_cooler(states):
    """D-008: S25 at the bubble point of its mixture, below pure chlorine's 328.15 K; S26 colder; Q19 as stated."""
    assert states["S25"]["temperature"]["value"] == pytest.approx(326.61, abs=0.01)
    assert states["S26"]["temperature"]["value"] < states["S25"]["temperature"]["value"]
    assert states["Q19"]["duty"]["value"] == pytest.approx(55.4, abs=0.1)


def test_energy(states, chlorine):
    """D-010: 74 kWh/t of shaft power; the reactor's heat goes to the two acid columns."""
    q = {s: v["duty"]["value"] for s, v in states.items() if "duty" in v}
    assert sum(q[s] for s in ("Q1", "Q7", "Q8", "Q14")) / chlorine * 1000 == pytest.approx(74.0, abs=0.2)
    assert q["Q3"] + q["Q4"] == pytest.approx(2172.2, abs=0.2)
    assert q["Q11"] + q["Q18"] == pytest.approx(1954.9, abs=0.2)


def test_lci_links():
    """D-012, D-013: anhydrous HCl of tdi-1, never an acid; the ruthenium stays a stated gap."""
    links = _yaml(PROCESS / "lca/mappings.yaml")["exchanges"]
    assert links["feed:HCLF"]["dataset"] == {"path": "processes/tdi-1/lca/dataset.yaml", "product": "product:HCLG"}
    assert links["feed:GOXF"]["dataset"] == {"path": "processes/asu-1/lca/dataset.yaml", "product": "product:GOXP"}
    lca = _yaml(PROCESS / "lca/lca.yaml")
    assert lca["allocation"]["method"] == "none"
    ruthenium = next(c for c in lca["consumables"] if c["id"] == "catalyst-ruthenium")
    assert "gap" in ruthenium["missing"] and "consumable:catalyst-ruthenium" not in links


def test_market_is_a_technology_market_only():
    """D-012: the route never enters a production mix, so no published share moves."""
    markets = _yaml(KIT / "markets/chlorine.yaml")["markets"]
    using = [m for m in markets if any(s.get("process") == "chlorine-from-hcl-1" for s in m["suppliers"])]
    assert [(m["region"], m["layer"], m["technology"]) for m in using] == [("GLO", "technology", "hydrogen-chloride-oxidation")]


def test_registry_and_status():
    manifest = _yaml(PROCESS / "process.yaml")
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    row = next(p for p in _yaml(KIT / "coverage.yaml")["entries"] if p["id"] == "chlorine-from-hcl")
    assert row["rank"] == 215 and row["covered_by"][0]["process"] == "chlorine-from-hcl-1"
    bound = [d for d in _yaml(KIT / "benchmarks/chlor-alkali.yaml")["datasets"] if d["process"] == "chlorine-from-hcl-1"]
    assert len(bound) == 1 and len(bound[0]["kpis"]) >= 2
