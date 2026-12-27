"""Audit niacin-1: every element closes over every step, and the headline numbers that
README.md and DESIGN.md quote are the flowsheet's own."""

import csv
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml

ENTRY = Path(__file__).resolve().parents[1] / "processes/niacin-1"
PROCESS = ENTRY / "process"
ELEMENT = re.compile(r"([A-Z][a-z]?)(\d*)")


def _materials():
    components = yaml.safe_load((PROCESS / "materials.yaml").read_text())["components"]
    weights = {c["id"]: c["molar_mass"] for c in components}
    atoms = {
        c["id"]: {a: int(n or 1) for a, n in ELEMENT.findall(c["formula"])}
        for c in components
    }
    return weights, atoms


def _flowsheet():
    return yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())


def _mass_fractions(state, weights):
    """The composition of a stream as mass fractions, whatever basis it is written in."""
    composition = state["composition"]
    values = composition["values"]
    if composition["basis"] == "mass_fraction":
        total = sum(values.values())
        assert total == pytest.approx(1, abs=1e-9)
        return values
    assert composition["basis"] == "mole_fraction"
    assert sum(values.values()) == pytest.approx(1, rel=1e-6)
    masses = {key: value * weights[key] for key, value in values.items()}
    total = sum(masses.values())
    return {key: mass / total for key, mass in masses.items()}


def _flows(flowsheet, weights):
    """Per stream: its mass flow in kg/h and its element flows in kmol/h."""
    flows = {}
    for stream in flowsheet["streams"]:
        state = stream["state"]["design"]
        mass = state["flow"]["value"]
        elements = Counter()
        for key, fraction in _mass_fractions(state, weights).items():
            for element, count in _flows.atoms[key].items():
                elements[element] += count * mass * fraction / weights[key]
        flows[stream["id"]] = (mass, elements)
    return flows


def test_elements_close_over_every_step():
    weights, atoms = _materials()
    _flows.atoms = atoms
    flowsheet = _flowsheet()
    flows = _flows(flowsheet, weights)
    seen, elements_seen = set(), set()
    for step in flowsheet["steps"]:
        prefix = step["id"] + "."
        residual, scale = Counter(), Counter()
        for stream in flowsheet["streams"]:
            sign = int(stream["to"].startswith(prefix)) - int(
                stream["from"].startswith(prefix)
            )
            if not sign:
                continue
            mass, elements = flows[stream["id"]]
            residual["kg"] += sign * mass
            scale["kg"] += mass
            for element, amount in elements.items():
                residual[element] += sign * amount
                scale[element] += amount
        assert scale["kg"] > 0, step["id"]
        seen.add(step["id"])
        for key, value in residual.items():
            # The YAML carries six significant figures, so the closure is checked against
            # the throughput of the step rather than against zero.
            assert abs(value) <= 1e-4 * scale[key] + 1e-9, (step["id"], key, value)
        elements_seen |= {key for key, value in scale.items() if value > 0}
    assert seen == {s["id"] for s in flowsheet["steps"]}
    assert {"C", "H", "N", "O", "Na", "S"} <= elements_seen


def test_nitrogen_leaves_the_boundary_accounted():
    """Every nitrogen atom fed is in a product, a wastewater or the stack."""
    weights, atoms = _materials()
    _flows.atoms = atoms
    flowsheet = _flowsheet()
    flows = _flows(flowsheet, weights)
    terminals = {t["id"] for t in flowsheet["feeds"]}
    sinks = {t["id"] for t in flowsheet["products"]}
    fed = out = 0.0
    for stream in flowsheet["streams"]:
        _, elements = flows[stream["id"]]
        if stream["from"].split(".")[0] in terminals:
            fed += elements["N"]
        if stream["to"].split(".")[0] in sinks:
            out += elements["N"]
    assert fed > 0
    assert out == pytest.approx(fed, rel=1e-4)


def test_conversion_and_selectivity_give_the_product_rate():
    """The per-pass conversion and nitrile selectivity of D-004 reproduce the nitrile made."""
    weights, atoms = _materials()
    _flows.atoms = atoms
    flowsheet = _flowsheet()
    reactions = {r["id"]: r for r in yaml.safe_load((PROCESS / "reactions.yaml").read_text())["reactions"]}
    conversions = {
        key: reactions[key]["conversion"]["value"] for key in ("AMMOX", "MP_HCN", "MP_COMB")
    }
    assert sum(conversions.values()) == pytest.approx(0.98, abs=5e-4)
    assert conversions["AMMOX"] == 0.904
    states = {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}
    inlet = states["S4"]
    fed = inlet["flow"]["value"] * _mass_fractions(inlet, weights)["MP"] / weights["MP"]
    outlet = states["S5"]
    # The recycle gas carries back the nitrile the recovery column did not wash out, so the
    # nitrile made in the pass is the difference across the reactor.
    into = inlet["flow"]["value"] * _mass_fractions(inlet, weights)["CP"] / weights["CP"]
    out = outlet["flow"]["value"] * _mass_fractions(outlet, weights)["CP"] / weights["CP"]
    assert into > 0
    assert out - into == pytest.approx(fed * conversions["AMMOX"], rel=2e-3)


def test_reactor_feed_ratios_are_the_sourced_ones():
    weights, atoms = _materials()
    flowsheet = _flowsheet()
    inlet = {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}["S4"]
    moles = {
        key: inlet["flow"]["value"] * fraction / weights[key]
        for key, fraction in _mass_fractions(inlet, weights).items()
    }
    assert moles["NH3"] / moles["MP"] == pytest.approx(1.48, rel=1e-3)
    assert moles["O2"] / moles["MP"] == pytest.approx(3.08, rel=1e-3)


def test_headline_numbers_are_the_flowsheet_values():
    """The figures README.md and DESIGN.md print are computed here from the flowsheet."""
    weights, atoms = _materials()
    _flows.atoms = atoms
    flowsheet = _flowsheet()
    flows = _flows(flowsheet, weights)
    mass = {key: value[0] for key, value in flows.items()}
    products = mass["S19"] + mass["S27"]
    assert mass["S19"] == pytest.approx(500, abs=0.5)
    assert mass["S27"] == pytest.approx(492.5, abs=0.5)
    assert products / 1000 * 8000 / 1000 == pytest.approx(7.94, abs=0.01)

    per_kg = {
        "3-picoline": mass["S1"] / products,
        "ammonia": mass["S2"] / products,
        "air": mass["S3"] / products,
        "caustic as delivered": mass["S21"] / products,
        "acid as delivered": mass["S25"] / products,
        "water": (mass["S6"] + mass["S16"] + mass["S29"] + mass["S31"]) / products,
        "natural gas": mass["S11"] / products,
        "wastewater": (mass["S20"] + mass["S28"]) / products,
    }
    assert per_kg["3-picoline"] == pytest.approx(0.863, abs=5e-4)
    assert per_kg["ammonia"] == pytest.approx(0.095, abs=5e-4)
    assert per_kg["air"] == pytest.approx(2.67, abs=5e-3)
    assert per_kg["caustic as delivered"] == pytest.approx(0.341, abs=5e-4)
    assert per_kg["acid as delivered"] == pytest.approx(0.212, abs=5e-4)
    assert per_kg["water"] == pytest.approx(3.90, abs=5e-3)
    assert per_kg["natural gas"] == pytest.approx(0.020, abs=5e-4)
    assert per_kg["wastewater"] == pytest.approx(4.70, abs=5e-3)

    caustic = mass["S21"] * 0.5 / products
    acid = mass["S25"] * 0.985 / products
    assert caustic == pytest.approx(0.170, abs=5e-4)
    assert acid == pytest.approx(0.209, abs=5e-4)

    sulfate = (
        mass["S28"]
        * _mass_fractions(
            {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}["S28"], weights
        )["NA2SO4"]
        / products
    )
    assert sulfate == pytest.approx(0.30, abs=5e-3)

    # Overall molar yield of the two vitamins on fresh 3-picoline.
    yield_ = (mass["S19"] / weights["NAM"] + mass["S27"] / weights["NIA"]) / (
        mass["S1"] / weights["MP"]
    )
    assert yield_ == pytest.approx(0.880, abs=5e-4)

    readme = (ENTRY / "README.md").read_text()
    for text in [
        "500 kg/h of nicotinamide and 492 kg/h of nicotinic acid",
        "7.94 kt/a",
        "**0.863 kg 3-picoline**",
        "0.095 kg ammonia make-up",
        "2.67 kg\n  process air",
        "0.170 kg NaOH and 0.209 kg H2SO4",
        "0.341 kg of 50 wt% caustic and 0.212 kg\n  of 98.5 wt% acid",
        "3.90 kg water in all and 0.020 kg natural gas",
        "**88.0 %**",
        "4.70 kg wastewater",
        "0.30 kg\n  of sodium sulfate",
        "**0.255 kg fossil CO2**",
    ]:
        assert text in readme, text
    assert "7.94 kt/a" in (ENTRY / "DESIGN.md").read_text()


def test_stack_emissions_are_the_inventory_values():
    weights, atoms = _materials()
    flowsheet = _flowsheet()
    states = {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}
    products = states["S19"]["flow"]["value"] + states["S27"]["flow"]["value"]
    stack = states["S13"]
    fractions = _mass_fractions(stack, weights)
    grams = {
        key: stack["flow"]["value"] * fractions.get(key, 0.0) / products * 1000
        for key in ("CO2", "NO", "HCN", "NH3")
    }
    assert grams["CO2"] / 1000 == pytest.approx(0.255, abs=5e-4)
    assert grams["NO"] == pytest.approx(4.3, abs=0.05)
    assert grams["HCN"] == pytest.approx(0.21, abs=0.005)
    assert grams["NH3"] == pytest.approx(0.11, abs=0.005)

    with (ENTRY / "lca/inventory.csv").open(newline="") as inventory:
        rows = {row["key"]: row for row in csv.DictReader(inventory)}
    # The inventory is per kg of nicotinamide after the mass allocation, which is the same
    # number per kg as the two products together (D-011).
    assert float(rows["emission:CO2"]["quantity"]) == pytest.approx(
        grams["CO2"] / 1000, rel=1e-3
    )
    for key in ("feed:MPF", "feed:NAOHF", "feed:SAF", "feed:RWF"):
        assert rows[key]["mapping"], key


def test_reagents_are_bought_at_their_producers_strength():
    """D-010: the two reagent exchanges count the strength their library producers sell."""
    weights, _ = _materials()
    states = {s["id"]: s["state"]["design"] for s in _flowsheet()["streams"]}
    assert states["S21"]["composition"]["values"]["NAOH"] == pytest.approx(0.50)
    assert states["S25"]["composition"]["values"]["H2SO4"] == pytest.approx(0.985)
    # and the dilution water brings each to the strength the hydrolysis patent uses
    assert _mass_fractions(states["S30"], weights)["NAOH"] == pytest.approx(0.30, abs=1e-4)
    assert _mass_fractions(states["S32"], weights)["H2SO4"] == pytest.approx(0.20, abs=1e-4)

    mappings = yaml.safe_load((ENTRY / "lca/mappings.yaml").read_text())["exchanges"]
    assert mappings["feed:NAOHF"]["dataset"]["product"] == "product:NAOH"
    assert mappings["feed:SAF"]["dataset"]["product"] == "product:ACID"
    for key in ("feed:NAOHF", "feed:SAF"):
        assert "content" not in mappings[key], key
