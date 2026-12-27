"""Independent stoichiometric and component checks for the melt route."""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes" / "cyclopentanone-1"


def test_yield_recovery_and_purge():
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def mass(i, component):
        state = streams[f"S{i}"]
        return state["flow"]["value"] * state["composition"]["values"].get(component, 0)

    # Check each separation independently so compensating losses cannot pass.
    assert mass(7, "H2O") == pytest.approx(0.714 * streams["S7"]["flow"]["value"])
    assert mass(7, "KETONE") == pytest.approx(0.286 * streams["S7"]["flow"]["value"])
    assert mass(8, "H2O") == pytest.approx(0.144 * streams["S8"]["flow"]["value"])
    assert mass(9, "H2O") == pytest.approx(0.80 * mass(8, "H2O"))
    assert mass(11, "H2O") == pytest.approx(0.98 * mass(10, "H2O"))
    assert mass(11, "KETONE") == pytest.approx(mass(11, "H2O"))

    yield_fraction = 0.90
    organic = (0.714 * (84.118 + 18.015) - 18.015) / (0.714 - 0.144)
    recovery = organic * (0.856 - 0.144 * 0.20 * 0.98) / 84.118
    product = mass(12, "KETONE")
    assert product == pytest.approx(10 * yield_fraction * recovery * 84.118)
    assert mass(1, "AA") / product == pytest.approx(146.142 / 84.118 / yield_fraction / recovery)
    assert mass(5, "CO2") / product == pytest.approx(44.009 / 84.118 / recovery)
    assert mass(4, "AA") == pytest.approx(mass(1, "AA") * (1 - yield_fraction))
    outlets = [7, 9, 11, 12]
    water = sum(mass(i, "H2O") for i in outlets)
    assert water / product == pytest.approx(18.015 / 84.118 / recovery)
    assert sum(mass(i, "KETONE") for i in outlets) == pytest.approx(product / recovery)
    assert product / streams["S12"]["flow"]["value"] >= 0.999


def test_every_step_conserves_elements():
    sheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text())
    mw = {c["id"]: c["molar_mass"] for c in materials["components"]}
    # C, H and O atoms per molecule, independent of the reaction declaration.
    atoms = {"AA": (6, 10, 4), "KETONE": (5, 8, 1), "CO2": (1, 0, 2), "H2O": (0, 2, 1)}
    for step in sheet["steps"]:
        residual = [0.0] * 3
        for stream in sheet["streams"]:
            if stream.get("kind") == "energy":
                continue
            prefix = step["id"] + "."
            sign = int(stream["to"].startswith(prefix)) - int(stream["from"].startswith(prefix))
            state = stream["state"]["design"]
            for component, fraction in state["composition"]["values"].items():
                kmol = sign * state["flow"]["value"] * fraction / mw[component]
                for i, count in enumerate(atoms[component]):
                    residual[i] += count * kmol
        assert residual == pytest.approx([0, 0, 0], abs=1e-8), step["id"]
