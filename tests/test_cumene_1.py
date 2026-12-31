"""cumene-1's feed suppliers (#788, processes/cumene-1/DESIGN.md D-019, D-020): the links of
lca/mappings.yaml, and the producers' grades D-019 and D-020 argue with, against the datasets."""

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
DESIGN = " ".join((KIT / "processes/cumene-1/DESIGN.md").read_text(encoding="utf-8").split())


def _exchange(process: str, key: str) -> dict:
    data = yaml.safe_load((KIT / f"processes/{process}/lca/dataset.yaml").read_text(encoding="utf-8"))
    return next(e for e in data["exchanges"] if e["key"] == key)


def test_the_feeds_link_their_chosen_suppliers_kg_for_kg():
    links = yaml.safe_load((KIT / "processes/cumene-1/lca/mappings.yaml").read_text(encoding="utf-8"))["exchanges"]
    for key, process, product in (
        ("feed:BZF", "btx-1", "product:BENZENE"),
        ("feed:PRF", "propylene-pdh-1", "product:propylene"),
    ):
        assert links[key]["dataset"] == {"path": f"processes/{process}/lca/dataset.yaml", "product": product}
        assert "content" not in links[key] and "atlas" not in links[key]
        assert _exchange(process, product)["unit"] == _exchange("cumene-1", key)["unit"] == "kg"


def test_btx_benzene_brings_the_least_toluene_as_d019_states():
    feed, cumene = _exchange("cumene-1", "feed:BZF")["amount"], _exchange("cumene-1", "product:CUMENE")["amount"]
    ppm = {}
    for process in ("btx-1", "hda-1", "styrene-1"):
        fractions = _exchange(process, "product:BENZENE")["composition"]["fractions"]
        # all the toluene propylated to cymene (134.22 / 92.14) and kept in the product
        ppm[process] = feed * fractions["TOL"] * 134.22 / 92.14 / cumene * 1e6
    assert min(ppm, key=ppm.get) == "btx-1"
    for process, value in ppm.items():
        row = next(r for r in (KIT / "processes/cumene-1/DESIGN.md").read_text(encoding="utf-8").splitlines() if r.startswith(f"| {process} ("))
        assert float(row.split("|")[-2]) == pytest.approx(value, rel=0.01)


def test_the_propylene_overstatement_is_the_one_d019_states():
    feed = _exchange("cumene-1", "feed:PRF")["composition"]["fractions"]["C3H6"]
    supplied = _exchange("propylene-pdh-1", "product:propylene")["composition"]["fractions"]["C3H6"]
    assert supplied / feed - 1 == pytest.approx(0.051, abs=0.001)
    assert "the link draws 5.1 % more" in DESIGN


def test_the_modelled_impurities_of_the_product_are_the_ones_d020_states():
    fractions = _exchange("cumene-1", "product:CUMENE")["composition"]["fractions"]
    assert (fractions["BZ"] + fractions["DIPB"]) * 1e6 == pytest.approx(184, abs=1)
    assert "184 wt-ppm of benzene and DIPB" in DESIGN
