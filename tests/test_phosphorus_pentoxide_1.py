"""phosphorus-pentoxide-1 (#1454): the folder's stated numbers against its own balance.

- the balance closes in total mass, in every element and in energy;
- stoichiometry, excess air, phosphorus split, duties and vent as DESIGN.md quotes them;
- the reaction heat reproduces the figure US 4,379,131 A states for its example;
- the allocation shares follow the P2O5 of the two products;
- the manifest stays public, concept and unreviewed, and the links use the registry slugs;
- the market makes the entry the supplier of phosphorus pentoxide, without a new supplier of the
  wet-process acid.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "phosphorus-pentoxide-1"


def _load(rel: str, base: Path = PROCESS) -> dict:
    return yaml.safe_load((base / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


@pytest.fixture(scope="module")
def script():
    spec = importlib.util.spec_from_file_location("p2o5_balance", PROCESS / "scripts" / "balance.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def r(script) -> dict:
    return script.solve()


def test_mass_elements_and_energy_close(script, r) -> None:
    assert r["m_in"] == pytest.approx(r["m_out"], rel=1e-6)
    e_in, e_out = script.elements(r["feeds"]), script.elements(r["products"])
    assert set(e_in) == set(e_out) == {"P", "O", "N", "H", "Ar"}
    for element, value in e_in.items():
        assert e_out[element] == pytest.approx(value, rel=1e-3), element
    assert r["h_in"] == pytest.approx(r["h_out"], abs=1e-3)


def test_the_flowsheet_file_closes_in_phosphorus_and_mass() -> None:
    """From the committed flowsheet, not from the script."""
    states = {s["id"]: s["state"]["design"] for s in _load("process/flowsheet.yaml")["streams"]}

    def flow(sid: str) -> float:
        return states[sid]["flow"]["value"]

    def comp(sid: str, name: str) -> float:
        composition = states[sid]["composition"]
        assert composition["basis"] == "mass_fraction"
        return composition["values"][name]

    assert flow("S1") + flow("S7") + flow("S13") == pytest.approx(sum(flow(s) for s in ("S3", "S5", "S11", "S15", "S16")), rel=1e-3)
    p_out = flow("S11") * 4 * 30.974 / 283.886 + sum(flow(s) * comp(s, "H3PO4") * 30.974 / 97.994 for s in ("S15", "S16"))
    assert p_out == pytest.approx(flow("S7"), rel=1e-3)


def test_phosphorus_use_and_split(script, r) -> None:
    fed = r["p4"] * script.MW["P4"]
    stoichiometric = script.MW["P4"] / script.MW["P4O10"]
    assert stoichiometric == pytest.approx(0.4364, abs=5e-5)
    assert fed / script.PRODUCT == pytest.approx(stoichiometric / 0.91, rel=1e-9)
    acid = r["acid"]["H3PO4"] * script.AW["P"] / fed
    vent = r["mist"] * script.AW["P"] / fed
    assert acid == pytest.approx(0.0897, abs=1e-4) and vent == pytest.approx(0.00025, abs=1e-5)
    assert 0.91 + acid + vent == pytest.approx(1.0, abs=1e-5)
    for rel in ("DESIGN.md", "README.md"):
        text = _text(rel)
        assert "0.480 kg" in text and "0.436" in text and "91.00 %" in text and "8.97 %" in text, rel


def test_excess_air_and_dryness(script, r) -> None:
    dry = {c: r["offgas"][c] for c in ("O2", "N2", "AR")}
    assert dry["O2"] / sum(dry.values()) == pytest.approx(0.02, rel=1e-9)
    assert r["excess"] == pytest.approx(0.083, abs=5e-4)
    water = r["air"]["H2O"] * script.MW["H2O"] * 1000 / (sum(r["air"].values()) * 22.414)
    assert water == pytest.approx(0.102, abs=5e-4) and 0.01 < water < 5.0  # US 4,379,131 A
    text = _text("DESIGN.md")
    assert "8.3 %" in text and "0.102 g of water per Nm3" in text


def test_reaction_heat_and_duties(script, r) -> None:
    to_vapour = -script.h_mol("P4O10", script.T0, "g")
    assert to_vapour == pytest.approx(2904.1, abs=0.1)
    # US 4,379,131 A states 4 GJ/h for 170 kg/h of phosphorus
    assert 170 / script.MW["P4"] * to_vapour / 1000 == pytest.approx(4.0, rel=0.01)
    assert r["q_reaction"] == pytest.approx(1951.6, abs=0.1)
    assert r["q_chamber"] == pytest.approx(1418.3, abs=0.1)
    assert r["q_precool"] == pytest.approx(326.3, abs=0.1)
    assert r["cooling"] == pytest.approx(2147.4, abs=0.1)
    assert r["cooling"] / script.PRODUCT == pytest.approx(3.44, abs=0.005)
    assert (r["power"] + r["pump_power"]) / script.PRODUCT == pytest.approx(0.255, abs=5e-4)
    text = _text("DESIGN.md")
    for quoted in ("1951.6 kW", "1418.3 kW", "326.3 kW", "2147 kW", "3.44 kWh/kg", "0.255 kWh/kg", "157.4 kW"):
        assert quoted in text, quoted


def test_vent_and_scrubber_acid(script, r) -> None:
    mist = r["mist"] * script.MW["H3PO4"]
    p2o5_made = r["p4"] * script.MW["P4O10"]
    assert mist / p2o5_made * 1000 == pytest.approx(0.35, rel=1e-9)  # AP-42 Table 8.9-3, glass fibre
    assert mist / script.PRODUCT * 1000 == pytest.approx(0.385, abs=5e-4)
    acid = script.mass(r["acid"])
    assert acid == pytest.approx(100.13, abs=0.01)
    assert r["acid"]["H3PO4"] * script.MW["H3PO4"] / acid == pytest.approx(0.85, rel=1e-9)
    assert "0.385 g per kg of powder" in _text("DESIGN.md")


def test_allocation_follows_the_p2o5_of_the_products(script, r) -> None:
    allocation = _load("lca/lca.yaml")["allocation"]
    in_acid = r["acid"]["H3PO4"] / 4 * script.MW["P4O10"]
    assert allocation["method"] == "shares" and allocation["deviation"]
    assert allocation["shares"]["ACID"] == pytest.approx(in_acid / (in_acid + script.PRODUCT), abs=5e-4)
    assert sum(allocation["shares"].values()) == pytest.approx(1.0)
    by_mass = script.PRODUCT / (script.PRODUCT + script.mass(r["acid"]))
    assert by_mass == pytest.approx(0.862, abs=5e-4) and "0.862" in allocation["deviation"]
    assert "co-product" in _text("lca/README.md")


def test_manifest_and_links() -> None:
    manifest = _load("process.yaml")
    assert manifest["maturity"] == "concept" and manifest["validation"]["status"] == "unreviewed"
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    chemistry = manifest["chemistry"]
    slugs = {f["inventory_key"]: f["chemical"] for part in chemistry.values() for f in part}
    assert slugs["product:P2O5P"] == "phosphorus-pentoxide" and slugs["feed:P4F"] == "phosphorus"
    # its own grade: the consumers of the wet-process acid keep their supplier (D-011)
    assert slugs["product:ACID"] == "phosphoric-acid/thermal-85"


def test_the_market_has_this_entry_as_its_supplier() -> None:
    market, = _load("markets/phosphorus-pentoxide.yaml", KIT)["markets"]
    supplier, = market["suppliers"]
    assert supplier["process"] == "phosphorus-pentoxide-1"
    assert supplier["share"]["value"] == 1.0 and supplier["share"]["status"] == "assumed"


def test_hazards_and_variants_not_covered_are_recorded() -> None:
    design = _text("DESIGN.md")
    for words in ("ignites by itself in air", "reacts violently with water", "Corrosive fume and mist",
                  "**thermal phosphoric acid**", "**polyphosphoric acid**"):
        assert words in design, words
