"""ldpe-1 (#1513): the folder's stated numbers against its own flowsheet.

Fast and without core: the flowsheet's streams (propagated by core, the duties given by
scripts/balance.py) are read as YAML, and the statements of DESIGN.md, README.md, process.yaml and
lca/ are checked against them:

- the design specifications hold (300 kt/a, Mn 21 900 g/mol, 4 mol% ethane, 8 mol% O2);
- the plant closes in mass, carbon, hydrogen and oxygen, the reactor in mass;
- the conversion per pass, the pressures and the peak temperature lie in the sources' ranges;
- the monomer loop's energy closes on the flowsheet's duties;
- the monomer, electricity, steam and hydrocarbon figures are the stated ones, and the
  benchmark's status and written reason fit them;
- the decomposition screen's inventory, gas volumes and pressures fit each other;
- the LCI links ethylene to ethylene-1, and the steam is an exergy co-product.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "ldpe-1"
POLYMER = ("PEU", "PAEND")
ATOMS = {  # C, H, O
    "C2H4": (2, 4, 0), "C2H6": (2, 6, 0), "PA": (3, 6, 1), "PEU": (2, 4, 0), "PAEND": (3, 6, 1),
    "N2": (0, 0, 0), "O2": (0, 0, 2), "CO2": (1, 0, 2), "H2O": (0, 2, 1),
}
FEEDS = ("S1", "S2", "S25", "S29", "S32")
PRODUCTS = ("S16", "S27", "S28", "S30", "S31", "S34")


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def molar_mass() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def kmol(streams, molar_mass) -> dict[str, dict[str, float]]:
    """Component flows of every material stream in kmol/h."""
    out = {}
    for sid, state in streams.items():
        if "flow" not in state:
            continue
        x = state["composition"]["values"]
        assert state["composition"]["basis"] == "mole_fraction"
        total = state["flow"]["value"] / sum(v * molar_mass[c] for c, v in x.items())
        out[sid] = {c: total * v for c, v in x.items()}
    return out


def _duty(streams, *ids: str) -> float:
    return sum(streams[i]["duty"]["value"] for i in ids)


def _tonnes(streams) -> float:
    return streams["S30"]["flow"]["value"] / 1000.0


def _voc(kmol, molar_mass) -> float:
    return sum(kmol[s][c] * molar_mass[c] for s in ("S31", "S34") for c in ("C2H4", "C2H6", "PA"))


def test_capacity_and_design_specifications(streams, kmol, molar_mass):
    """D-002, D-005, D-006, D-007."""
    assert streams["S30"]["flow"]["value"] * 8000 / 1000 == pytest.approx(300_000, rel=1e-4)
    pellets = kmol["S30"]
    mn = sum(pellets[c] * molar_mass[c] for c in POLYMER) / pellets["PAEND"]
    assert mn == pytest.approx(21_900, rel=1e-3)
    assert kmol["S8"]["C2H6"] / sum(kmol["S8"].values()) == pytest.approx(0.04, rel=1e-3)
    assert kmol["S34"]["O2"] / sum(kmol["S34"].values()) == pytest.approx(0.08, rel=1e-3)


def test_the_plant_closes_in_mass(streams):
    def total(ids):
        return sum(streams[s]["flow"]["value"] for s in ids)

    assert total(PRODUCTS) == pytest.approx(total(FEEDS), rel=1e-5)
    assert streams["S10"]["flow"]["value"] == pytest.approx(streams["S9"]["flow"]["value"], rel=1e-6)


@pytest.mark.parametrize("atom", [0, 1, 2], ids=["carbon", "hydrogen", "oxygen"])
def test_the_plant_closes_in_elements(kmol, atom):
    def total(ids):
        return sum(ATOMS[c][atom] * v for s in ids for c, v in kmol[s].items())

    assert total(PRODUCTS) == pytest.approx(total(FEEDS), rel=1e-4)


def test_feeds_and_products_are_the_flowsheet_terminals(streams):
    """The balance above leaves no material terminal out."""
    flowsheet = _load("process/flowsheet.yaml")
    terminals = {t["id"] for t in flowsheet["feeds"]}, {t["id"] for t in flowsheet["products"]}
    material = [s for s in flowsheet["streams"] if "flow" in streams[s["id"]]]
    assert {s["id"] for s in material if s["from"].split(".")[0] in terminals[0]} == set(FEEDS)
    assert {s["id"] for s in material if s["to"].split(".")[0] in terminals[1]} == set(PRODUCTS)


def test_reactor_inside_the_sources_ranges(streams, kmol):
    """D-004: POL BREF Table 3.4 (200 to 350 MPa, up to 36 % per pass in tubes)."""
    conversion = 1 - kmol["S10"]["C2H4"] / kmol["S9"]["C2H4"]
    assert conversion == pytest.approx(0.31, abs=1e-4)
    assert conversion <= 0.36
    assert 200_000 <= streams["S9"]["pressure"]["value"] <= 350_000
    # the let-down heats the mixture (reverse Joule-Thomson effect)
    assert streams["S11"]["temperature"]["value"] > streams["S10"]["temperature"]["value"] + 30


def test_reactor_heat(streams, kmol):
    """D-004: 40.1 MW released; the jackets' net duty is a part of it. The script counts the 0.27 wt%
    of propionaldehyde units as ethylene units, so its figure lies that much above the extent's."""
    released = (kmol["S10"]["PEU"] - kmol["S9"]["PEU"]) * 107_600 / 3600
    assert 40_073 / released == pytest.approx(1.0027, abs=2e-4)
    assert _duty(streams, "Q3") == pytest.approx(24_058, rel=1e-3)
    assert 0.5 < _duty(streams, "Q3") / released < 0.7


def test_monomer_consumption(streams):
    """D-003, D-011: 1009.2 kg/t, inside the POL BREF's Table 3.9 and near its BAT of 1006."""
    ethylene = streams["S1"]["flow"]["value"] / _tonnes(streams)
    assert ethylene == pytest.approx(1009.2, abs=0.2)
    assert 1005 <= ethylene <= 1044
    assert streams["S2"]["flow"]["value"] / _tonnes(streams) == pytest.approx(2.74, abs=0.02)


def test_electricity_split(streams):
    """D-008: compression and extrusion apart, and their sum."""
    t = _tonnes(streams)
    assert _duty(streams, "P1", "P2", "P4") / t == pytest.approx(640.5, abs=0.3)
    assert _duty(streams, "P5") / t == pytest.approx(68.0, abs=0.1)
    assert _duty(streams, "P1", "P2", "P3", "P4", "P5", "P6") / t == pytest.approx(742.3, abs=0.3)
    assert _duty(streams, "Q5") / t == pytest.approx(159.3, abs=0.2)
    assert "742 kWh/t" in _text("README.md")


def test_benchmark_kpis(streams, kmol, molar_mass):
    """D-011: every KPI has a reference; the one out of range has its reason."""
    doc = yaml.safe_load((KIT / "benchmarks" / "polyolefins.yaml").read_text(encoding="utf-8"))
    entry = next(d for d in doc["datasets"] if d["process"] == "ldpe-1")
    t = _tonnes(streams)
    electricity = _duty(streams, "P1", "P2", "P3", "P4", "P5", "P6") / t
    values = {
        "ldpe-specific-monomer": streams["S1"]["flow"]["value"] / t,
        "ldpe-specific-electricity": electricity,
        "ldpe-direct-energy": electricity,
        "ldpe-voc-air": _voc(kmol, molar_mass) / streams["S30"]["flow"]["value"] * 1000,
    }
    assert set(entry["kpis"]) == set(values)
    assert values["ldpe-voc-air"] == pytest.approx(1.02, abs=0.01)
    for kpi, value in values.items():
        chosen = entry["kpis"][kpi]
        reference = next(r for r in doc["kpis"][kpi]["references"] if r["id"] == chosen["reference"])
        assert reference["source"]["locator"]
        low, high = reference["range"]
        assert (low <= value <= high) != ("out_of_range_reason" in chosen), kpi


def test_lci_links_and_steam_co_product():
    """D-010: ethylene from ethylene-1; the exported steam by exergy (ADR 0056)."""
    mappings = _load("lca/mappings.yaml")["exchanges"]
    assert mappings["feed:ETH"]["dataset"] == {"path": "processes/ethylene-1/lca/dataset.yaml", "product": "product:ETHYLENE"}
    assert mappings["consumable:nitrogen"]["dataset"]["path"] == "processes/asu-1/lca/dataset.yaml"
    assert mappings["feed:DMW"]["dataset"]["path"] == "processes/demineralised-water-1/lca/dataset.yaml"
    for entry in mappings.values():
        if "dataset" in entry:
            assert (KIT / entry["dataset"]["path"]).is_file()
    assert "product:LPS" not in mappings
    allocation = _load("lca/lca.yaml")["allocation"]
    assert allocation["method"] == "exergy" and set(allocation["coproducts"]) == {"PE", "LPS"}
    assert "exergy" in _text("lca/README.md") and "99.65 %" in _text("lca/README.md")


def test_decomposition_screen_has_one_basis():
    """D-009: the stated ethylene, gas volumes and temperatures give the stated ideal-gas pressures."""
    design = _text("DESIGN.md")
    assert "5.28 t of ethylene in 10.48 m3 and 0.91 t of melt in 0.98 m3" in design
    assert "neither a lower nor an upper bound" in design
    tube = 11.46
    assert 10.48 + 0.98 == pytest.approx(tube, abs=0.01)
    n = 5276 / 28.054  # kmol of ethylene
    for share, celsius, row in ((1.0, 1478, (239, 261, 293)), (0.875, 1412, (259, 283, 322))):
        carbon = n * (2 - share) * 12.011 / 2000  # m3
        for volume, stated in zip((tube, 10.48, 10.48 - carbon), row):
            pressure = n * (2 - share) * 8.314462618 * (celsius + 273.15) / volume / 1000  # MPa
            assert pressure == pytest.approx(stated, rel=5e-3)
            assert f"{stated} / " in design


def test_registered_and_honest():
    """The polyethylene entry covers LDPE; a concept entry, unreviewed and public."""
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    entries = next(v for v in coverage.values() if isinstance(v, list) and any("covered_by" in e for e in v))
    holders = [e["id"] for e in entries if any(c["process"] == "ldpe-1" for c in e.get("covered_by", []))]
    assert holders == ["polyethylene"]
    manifest = _load("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    design = _text("DESIGN.md")
    assert "This is a screen, not a relief design." in design
    assert "No process simulator was run" in design
