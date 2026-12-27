"""Independent checks of the #1485 technical-grade design case."""

import re
import runpy
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "processes/divinylbenzene-1"


def load(name):
    return yaml.safe_load((ROOT / f"process/{name}.yaml").read_text())


def test_each_operation_conserves_mass_and_elements():
    atoms = {}
    for c in load("materials")["components"]:
        atoms[c["id"]] = {
            element: int(count or 1) / c["molar_mass"]
            for element, count in re.findall(r"([CHO])(\d*)", c["formula"])
        }
    sheet = load("flowsheet")
    for step in sheet["steps"]:
        for element in ("mass", "C", "H", "O"):
            residual = 0
            for stream in sheet["streams"]:
                if stream.get("kind") == "energy":
                    continue
                state = stream["state"]["design"]
                fractions = state["composition"]["values"]
                assert sum(fractions.values()) == pytest.approx(1)
                rate = state["flow"]["value"]
                if element != "mass":
                    rate *= sum(
                        x * atoms[k].get(element, 0) for k, x in fractions.items()
                    )
                for end, sign in (("from", -1), ("to", 1)):
                    if stream[end].split(".")[0] == step["id"]:
                        residual += sign * rate
            assert residual == pytest.approx(0, abs=1e-8), (step["id"], element)


def test_grade_consumption_and_duties():
    model = runpy.run_path(str(ROOT / "scripts/balance.py"))
    s = model["streams"]
    assert s["S17"]["flow"] == 100
    assert s["S17"]["composition"] == pytest.approx(
        dict(DVB=0.54, EVB=0.42, DEB=0.02, NAP=0.019, TBC=0.001)
    )
    minimum = 134.222 * (54 / 130.19 + 42 / 132.206) + 2
    excess = 134.222 * (2.9 / 128.174 + s["S11"]["flow"] / 106.168)
    assert s["S1"]["flow"] == pytest.approx(minimum + excess)
    assert s["S1"]["flow"] / 100 == pytest.approx(1.07446, abs=1e-5)
    assert s["S3"]["flow"] / 100 == pytest.approx(5.62379, abs=1e-5)
    assert s["Q2"]["duty"] == pytest.approx(40.767, abs=0.001)
    for i, (n, r, duty) in enumerate(model["columns"]):
        assert n == pytest.approx([14.67, 44.66, 30.43][i], abs=0.01)
        assert r == pytest.approx([4.784, 8.835, 0.211][i], abs=0.001)
        assert s[f"S{12 + i}"]["temperature"] < 363
        assert s[f"Q{5 + 2 * i}"]["duty"] == duty
