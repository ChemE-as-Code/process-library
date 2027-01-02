"""Independent checks of the gas-phase PP basis and recycle on the committed streams."""
from pathlib import Path

import pytest
import yaml


def test_gas_phase_pp():
    root = Path(__file__).resolve().parents[1] / "processes/polypropylene-gas-phase-1"
    model = yaml.safe_load((root / "process/flowsheet.yaml").read_text())
    streams = {s["id"]: s["state"]["design"] for s in model["streams"]}

    def mass(name, component=None):
        state = streams[name]
        flow = state["flow"]["value"]
        if component is None:
            return flow
        assert state["composition"]["basis"] == "mass_fraction"
        return flow * state["composition"]["values"][component]

    assert mass("S10") * 8000 == pytest.approx(300e6)
    assert mass("S10", "PP") / 42.081 == pytest.approx(1500 * mass("S10", "HEND") / 2.016)
    for component in ("PROP", "PRPN"):
        assert mass("S11", component) == pytest.approx(mass("S1", component))
    assert streams["Q4"]["duty"]["value"] == pytest.approx(mass("S1") * 400 / 3600)
    steam = sum(streams[q]["duty"]["value"] for q in ("Q2", "Q4"))
    assert steam / mass("S10") == pytest.approx(0.1534, abs=0.00005)
    assert mass("S1", "PROP") == pytest.approx(mass("S10", "PP") + mass("S8", "PROP"))
    assert mass("S1", "PRPN") == pytest.approx(mass("S8", "PRPN"))
    assert mass("S2") == pytest.approx(mass("S10", "HEND") + mass("S8", "H2"))
    assert mass("S7") == pytest.approx(mass("S8", "N2"))
    for component in ("PROP", "PRPN", "H2"):
        for stream in ("S4", "S5"):
            assert mass(stream, component) == pytest.approx(mass("S3", component))
    assert streams["Q1"]["duty"]["value"] == pytest.approx(
        mass("S10", "PP") * 2400 / 3600 + streams["P1"]["duty"]["value"]
    )
