"""Cross-check the D-014 outlet specifications independently of the recycle solver."""

from pathlib import Path

import pytest
import yaml


def test_membrane_plant_stoichiometric_endpoints():
    plant = Path(__file__).resolve().parents[1] / "processes" / "chlor-alkali-1"
    sheet = yaml.safe_load((plant / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in sheet["streams"] if s["id"].startswith("S")}

    def mass(stream, component):
        state = streams[stream]
        return state["flow"]["value"] * state["composition"]["values"][component]

    # Molecular weights from scripts/balance.py, kg/kmol. Allow for rounded kg/h.
    carbonate = mass("S12", "Na2CO3") / 105.99
    assert mass("S18", "CO2") == pytest.approx(carbonate * 44.009, abs=0.01)
    assert mass("S17", "HCl") == pytest.approx(
        (2 * carbonate + mass("S12", "NaOH") / 39.997) * 36.461, abs=0.01
    )
    chlorine = mass("S31", "Cl2") / 70.906
    assert mass("S32", "Na2SO3") == pytest.approx(chlorine * 126.04, abs=0.01)
    assert mass("S33", "Na2SO4") - mass("S31", "Na2SO4") == pytest.approx(
        chlorine * 142.04, abs=0.01
    )
    assert mass("S45", "NaOH") == pytest.approx(mass("S27", "NaOH"), abs=0.01)
    assert mass("S4", "H2O") == pytest.approx(mass("S27", "H2O") - mass("S45", "H2O"), abs=0.01)
