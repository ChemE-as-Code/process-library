"""Issue 1906. Check the published streams independently of the design script."""

from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes" / "toluene-disproportionation-1"


def test_reactor_and_recycle():
    materials = yaml.safe_load((PROCESS / "process/materials.yaml").read_text())
    mw = {c["id"]: c["molar_mass"] for c in materials["components"]}
    flowsheet = yaml.safe_load((PROCESS / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in flowsheet["streams"]}

    def moles(tag, component):
        state = streams[tag]
        return state["flow"]["value"] * state["composition"]["values"].get(component, 0) / mw[component]

    charge = moles("S13", "TOL")
    assert charge == pytest.approx(moles("S1", "TOL") + moles("S3", "TOL"))
    assert moles("S3", "TOL") == pytest.approx(moles("S5", "TOL"))
    conversion = 1 - moles("S5", "TOL") / charge
    assert conversion == pytest.approx(0.40)
    assert conversion <= 1 - 0.437  # US3281483A at 400 °C
    for species in ("H2", "N2"):
        assert moles("S2", species) == pytest.approx(moles("S6", species))

    x = [moles("S5", i) for i in ("PX", "MX", "OX")]
    assert [n / sum(x) for n in x] == pytest.approx([0.241, 0.514, 0.245], abs=0.01)
    b, heavy = moles("S5", "BZ"), moles("S5", "TMB")
    assert 7 * charge * conversion == pytest.approx(6 * b + 8 * sum(x) + 9 * heavy)
    assert 8 * charge * conversion == pytest.approx(6 * b + 10 * sum(x) + 12 * heavy)
