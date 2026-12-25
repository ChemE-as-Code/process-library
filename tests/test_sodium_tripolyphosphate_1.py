"""Independent formula and battery-limit checks for issue 1456."""
from pathlib import Path
from runpy import run_path
import re

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/sodium-tripolyphosphate-1"


def test_stpp_elements_and_assay():
    streams = run_path(str(ROOT / "scripts/balance.py"))["balance"]()
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text())
    for element in ("Na", "P", "C", "H", "O", "N"):
        def atoms(key):
            stream = streams[key]
            return sum(
                stream["flow"] * stream["composition"].get(c["id"], 0)
                * int(count or 1) / c["molar_mass"]
                for c in materials["components"]
                for symbol, count in re.findall(r"([A-Z][a-z]?)(\d*)", c["formula"])
                if symbol == element
            )

        assert sum(map(atoms, ["A", "B", "F", "AIRIN"])) == pytest.approx(
            atoms("P") + atoms("VENT"), rel=1e-5
        )
    product = streams["P"]
    assert product["composition"]["STPP"] == pytest.approx(.9686, abs=.0001)
    assert 15 * 141.945 / (product["flow"] * product["composition"]["STPP"]) >= .579
    assert streams["R"]["flow"] + .18 == pytest.approx(36)
    assert streams["VENT"]["flow"] * streams["VENT"]["composition"]["CO2"] == pytest.approx(
        streams["F"]["flow"] * 44.009 / 16.043
    )


def test_stpp_burner_trace_oxidation():
    streams = run_path(str(ROOT / "scripts/balance.py"))["balance"]()

    def mass(key, species):
        return streams[key]["flow"] * streams[key]["composition"][species]

    # AP-42 small boiler proxy on the methane higher heating value.
    heat_gj = mass("F", "CH4") * 55.49 / 1000
    assert mass("VENT", "NO2") * 1000 / heat_gj == pytest.approx(42.15)
    no2 = mass("G", "NO2") / 46.005
    methane = mass("F", "CH4") / 16.043
    assert (mass("AIRIN", "N2") - mass("G", "N2")) / 28.014 == pytest.approx(no2 / 2)
    assert (mass("AIRIN", "O2") - mass("G", "O2")) / 31.998 == pytest.approx(2 * methane + no2)
