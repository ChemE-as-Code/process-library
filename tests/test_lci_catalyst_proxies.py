"""The sourced catalyst proxies of lci/mappings.yaml (#1783): their shares against the formula or
the loadings their sources state."""

from __future__ import annotations

from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

KIT = Path(__file__).resolve().parents[1]
#: IUPAC 2021 abridged standard atomic weights, g/mol
C, H, O, CO = 12.011, 1.008, 15.999, 58.933


@pytest.fixture(scope="module")
def mappings() -> dict:
    return yaml.safe_load((KIT / "lci" / "mappings.yaml").read_text(encoding="utf-8"))


def _amounts(mappings: dict, proxy: str) -> dict[str, float]:
    return {item["use"]: item["amount"] for item in mappings["proxies"][proxy]["inputs"]}


def test_cobalt_acetate_is_the_tetrahydrate_and_closes_with_its_hydrogen(mappings: dict) -> None:
    acetic, water = 2 * C + 4 * H + 2 * O, 2 * H + O
    salt = CO + 2 * (acetic - H) + 4 * water
    amounts = _amounts(mappings, "cobalt-acetate")
    assert amounts == pytest.approx({"cobalt": CO / salt, "acetic-acid-glacial": 2 * acetic / salt, "water": 4 * water / salt}, abs=1e-4)
    # Co + 2 CH3COOH + 4 H2O -> Co(CH3COO)2.4H2O + H2
    assert sum(amounts.values()) == pytest.approx(1 + 2 * H / salt, abs=2e-4)
    # US 4,160,108 A, Example 1: 25.4 g in 12 kg of acetic acid is 0.05 wt% Co
    assert 25.4 * amounts["cobalt"] / 12000 == pytest.approx(0.0005, rel=0.01)


@pytest.mark.parametrize(("proxy", "metals"), [
    ("pt-sn-alumina-catalyst", {"platinum": 0.003, "tin": 0.003}),
    ("nickel-silica-alumina-catalyst", {"nickel": 0.3}),
])
def test_a_supported_catalyst_is_its_metals_and_the_support(mappings: dict, proxy: str, metals: dict) -> None:
    amounts = _amounts(mappings, proxy)
    assert amounts == pytest.approx({**metals, "alumina-support": 1 - sum(metals.values())})
    assert mappings["technosphere"][proxy]["proxy"] == proxy
