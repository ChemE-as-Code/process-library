"""Independent atom counts and gate checks for the acrolein route (#1424)."""
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/propane-1-3-diol-1/process"
COMP = {c["id"]: c for c in yaml.safe_load((ROOT / "materials.yaml").read_text())["components"]}
SHEET = yaml.safe_load((ROOT / "flowsheet.yaml").read_text())


def atoms(key, element):
    formula = COMP[key]["formula"]
    return sum(int(n or 1) for symbol, n in re.findall(r"([CHO])(\d*)", formula)
               if symbol == element)


def test_reaction_atoms():
    reactions = yaml.safe_load((ROOT / "reactions.yaml").read_text())["reactions"]
    assert len(reactions) == 4  # reversible acetal excluded, D-002
    for reaction in reactions:
        for element in "CHO":
            assert sum(n * atoms(k, element)
                       for k, n in reaction["stoichiometry"].items()) == 0


def test_gate_and_recycles():
    states = {s["id"]: s["state"]["design"] for s in SHEET["streams"]
              if s.get("kind") != "energy"}

    def kg(i, key):
        state = states[i]
        return state["flow"]["value"] * state["composition"]["values"].get(key, 0)

    def total(ids, element=None):
        return sum(kg(i, k) * (atoms(k, element) / c["molar_mass"] if element else 1)
                   for i in ids for k, c in COMP.items())

    for element in [None, *"CHO"]:
        assert total("ABH", element) == pytest.approx(total("FLNRS", element), rel=1e-6)
    assert kg("R", "PDO") >= 0.995 * total("R")
    assert kg("R", "PDO") == pytest.approx(2500)
    assert kg("C", "AC") == pytest.approx(0.99 * 0.60 * kg("D", "AC"))
    assert kg("J", "H2") == pytest.approx(0.98 * kg("K", "H2"))
    moles = kg("R", "PDO") / 76.095 / 0.99 / 0.81
    assert kg("A", "AC") == pytest.approx(moles / 0.8 * 1.015 * 56.064)
    assert kg("H", "H2") == pytest.approx(moles * 1.19 * 1.01 * 2.016)
