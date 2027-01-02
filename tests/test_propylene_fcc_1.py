"""Integration checks for the FCC LPG recovery boundary."""
import runpy
from pathlib import Path

import pytest
import yaml

PROCESSES = Path(__file__).resolve().parents[1] / "processes"
SCRIPT = PROCESSES / "propylene-fcc-1/scripts/balance.py"


def test_recovery_uses_the_complete_fcc_cut():
    upstream = yaml.safe_load((PROCESSES / "fcc-1/process/flowsheet.yaml").read_text())
    lpg = next(s for s in upstream["streams"] if s["to"] == "LPG.in")["state"]["design"]
    feed = runpy.run_path(str(SCRIPT))["balance"]()["S1"]
    assert feed["flow"] == pytest.approx(lpg["flow"]["value"])
    values = lpg["composition"]["values"]
    assert feed["composition"] == pytest.approx({k: v / sum(values.values()) for k, v in values.items() if v})


def test_recovery_conserves_each_component_and_meets_spec():
    model = runpy.run_path(str(SCRIPT))
    streams = model["balance"]()

    def moles(stream, component):
        x = streams[stream]["composition"]
        return streams[stream]["flow"] * x[component] / model["mass"](x)

    for inlet, outlets in [("S1", ["S2"]), ("S2", ["S3", "S4"]), ("S3", ["S5", "S6"])]:
        for component in model["MW"]:
            assert sum(moles(s, component) for s in outlets) == pytest.approx(moles(inlet, component))
    assert streams["S5"]["composition"]["C3H6"] >= .995
    assert moles("S5", "C3H6") / moles("S1", "C3H6") == pytest.approx(.985)
    fractions = [streams[s]["composition"]["C3H6"] for s in ("S3", "S5", "S6")]
    minimum, stages = model["stages"](*fractions, 1.10, 20.5)
    assert minimum < 20.5
    assert stages <= 175
