"""Issue 1906. Check the published streams independently of the design script."""

import csv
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


def test_joint_product_inventory():
    """Mass allocation makes each input per kg benzene equal to its joint intensity."""
    with (PROCESS / "lca/inventory.csv").open(newline="") as inventory:
        rows = {row["key"]: row for row in csv.DictReader(inventory)}
    rates = {key: float(row["plant"]) for key, row in rows.items()}
    products = rates["product:BEN"] + rates["product:XYL"]
    assert rates["product:BEN"] / products == pytest.approx(0.4288, abs=0.00005)
    assert rates["product:BEN"] / rates["product:XYL"] == pytest.approx(0.751, abs=0.0005)
    for key in ("feed:TOLF", "feed:H2F", "feed:MPS", "feed:FUEL", "feed:POWER", "product:CW"):
        assert float(rows[key]["quantity"]) == pytest.approx(rates[key] / products, rel=1e-5)
    supplied = sum(rates[key] for key in ("feed:MPS", "feed:FUEL", "feed:POWER"))
    assert rates["product:CW"] == pytest.approx(supplied, abs=0.1)
