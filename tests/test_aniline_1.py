"""aniline-1 (#2247): the ammonia vent and the diphenylamine split, read as YAML without core.

- the vent S24 is drawn from C-102 to its own product, and it is open in the flowsheet exactly as
  long as the hand balance's C102_VENT is None: the rerun's value goes into both or neither;
- while it is open, the stripped water carries all the ammonia the reactor makes;
- the decanter sends the script's DPA_TO_ORG of the diphenylamine to the organic phase, and the
  residue and the stripped water carry the two parts;
- the stripped water S23 holds 50 ppm(wt) aniline, the specification of D-008;
- the product stays at the 25 000 kg/h of the design basis.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "aniline-1"


def _load(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def streams() -> dict[str, dict]:
    return {s["id"]: s for s in _load("process/flowsheet.yaml")["streams"]}


@pytest.fixture(scope="module")
def molar_mass() -> dict[str, float]:
    return {c["id"]: c["molar_mass"] for c in _load("process/materials.yaml")["components"]}


@pytest.fixture(scope="module")
def constants() -> dict[str, object]:
    """The balance script's module constants DPA_TO_ORG, C102_VENT and ANL_WW_PPM."""
    tree = ast.parse((PROCESS / "scripts/aniline_balance.py").read_text(encoding="utf-8"))
    return {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign)
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in ("DPA_TO_ORG", "C102_VENT", "ANL_WW_PPM")
    }


def _kg(stream: dict, component: str, molar_mass: dict[str, float]) -> float:
    state = stream["state"]["design"]
    x = state["composition"]["values"]
    mean = sum(v * molar_mass[c] for c, v in x.items())
    return state["flow"]["value"] * x.get(component, 0.0) * molar_mass[component] / mean


def test_the_vent_is_open_in_the_flowsheet_and_the_balance_together(streams, constants):
    vent = streams["S24"]
    assert (vent["from"], vent["to"]) == ("C102.vent", "NH3VENT.in")
    state = vent["state"]["design"]
    is_open = constants["C102_VENT"] is None
    assert ("flow" not in state) == is_open
    assert ("composition" not in state) == is_open
    assert ("OPEN" in vent["title"]) == is_open


def test_the_ammonia_made_leaves_with_the_vent_or_the_stripped_water(
    streams, constants, molar_mass
):
    vent = (constants["C102_VENT"] or {}).get("NH3", 0.0) * molar_mass["NH3"]
    made = _kg(streams["S14"], "NH3", molar_mass)
    assert _kg(streams["S23"], "NH3", molar_mass) + vent == pytest.approx(made, rel=1e-3)


def test_the_diphenylamine_split_reaches_the_residue_and_the_wastewater(
    streams, constants, molar_mass
):
    split = constants["DPA_TO_ORG"]
    made = _kg(streams["S14"], "DPA", molar_mass)
    assert 0.978 < split < 1.0  # D-016: the saturation limit and a complete split
    for sid in ("S15", "S21"):
        assert _kg(streams[sid], "DPA", molar_mass) == pytest.approx(split * made, rel=5e-4)
    for sid in ("S16", "S23"):
        assert _kg(streams[sid], "DPA", molar_mass) == pytest.approx((1 - split) * made, rel=0.02)


def test_the_stripped_water_meets_the_aniline_specification(streams, constants, molar_mass):
    # D-008: 50 ppm by mass of the bottoms S23 itself, not of the C-102 feed (that gave 59 ppm)
    aniline = _kg(streams["S23"], "ANL", molar_mass)
    fraction = aniline / streams["S23"]["state"]["design"]["flow"]["value"]
    assert constants["ANL_WW_PPM"] == 50.0
    assert fraction == pytest.approx(50e-6, rel=1e-3)


def test_the_product_is_the_design_basis_figure(streams):
    basis = _load("process/design-basis.yaml")["capacity"]["product_kg_per_h"]
    assert streams["S20"]["state"]["design"]["flow"]["value"] == basis == 25000.0
