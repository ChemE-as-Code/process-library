"""Check the sulfur tear and the boundary seen by thiamine (#891)."""

from pathlib import Path

import pytest
import yaml

PROCESSES = Path(__file__).resolve().parents[1] / "processes"
PLANT = PROCESSES / "carbon-disulfide-1"


def test_reactor_excess_and_external_claus():
    sheet = yaml.safe_load((PLANT / "process/flowsheet.yaml").read_text())
    states = {s["id"]: s["state"]["design"] for s in sheet["streams"]}

    def mass(stream, component):
        state = states[stream]
        return state["flow"]["value"] * state["composition"]["values"][component]

    methane = mass("S1", "CH4") / 16.043
    fresh = mass("S2", "S8")
    recycle = mass("S4", "S8")
    assert (fresh + recycle) / 256.52 == pytest.approx(1.10 * methane / 2)
    assert recycle == pytest.approx(mass("S3", "S8"))
    product = mass("S6", "CS2")
    assert product == pytest.approx(methane * 0.99 * 0.999 * 76.141)
    assert fresh / product == pytest.approx(1.68619, abs=1e-5)
    assert mass("S7", "H2S") / product == pytest.approx(0.895, abs=0.002)


def test_cs2_supply_chain_has_no_claus_return_credit():
    mappings = yaml.safe_load((PLANT / "lca/mappings.yaml").read_text())["exchanges"]
    assert mappings["feed:NG"]["use"] == "natural-gas"
    assert mappings["feed:NG"]["atlas"] is False
    assert mappings["feed:SULF"]["content"] == {"component": "S8", "fraction": 1.0}
    assert mappings["product:ACID"]["use"] == "acid-gas-to-sulfur-recovery"
    assert "dataset" not in mappings["product:ACID"]
    downstream = yaml.safe_load((PROCESSES / "thiamine-1/lca/mappings.yaml").read_text())
    assert downstream["exchanges"]["feed:CS2F"]["dataset"] == {
        "path": "processes/carbon-disulfide-1/lca/dataset.yaml",
        "product": "product:CS2P",
    }
