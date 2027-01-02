"""Check the net process independently of core's diagram checks."""
import runpy
from pathlib import Path

import pytest
import yaml


def test_smelter_acid_balance():
    folder = Path(__file__).resolve().parents[1] / "processes/sulfuric-acid-metallurgical-1"
    model = runpy.run_path(str(folder / "scripts/balance.py"))
    flows = model["balance"]()
    sheet = yaml.safe_load((folder / "process/flowsheet.yaml").read_text())
    atoms = {"N2": "NN", "O2": "OO", "SO2": "SOO", "SO3": "SOOO",
             "H2O": "HHO", "H2SO4": "HHSOOOO", "SiO2": "XOO"}
    for step in sheet["steps"]:
        residual = dict.fromkeys("HSONX", 0.0)
        for link in sheet["streams"]:
            if link.get("kind") == "energy":
                continue
            sign = int(link["to"].startswith(step["id"] + ".")) - int(
                link["from"].startswith(step["id"] + "."))
            state = flows[link["id"]]
            for species, fraction in state["composition"].items():
                for element in atoms[species]:
                    residual[element] += sign * state["flow"] * fraction / model["MW"][species]
        assert max(map(abs, residual.values())) < 1e-8, step["id"]
    assert flows["PRODUCT"]["composition"]["H2SO4"] == pytest.approx(.98)
    assert flows["PRODUCT"]["flow"] * .98 * 24 == pytest.approx(1e6)
