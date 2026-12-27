"""Check the generated inventory independently on the 20-hour service basis."""

from pathlib import Path

import pytest
import yaml


def test_sodium_cycle():
    folder = Path(__file__).resolve().parents[1] / "processes/water-softening-1"
    inventory = yaml.safe_load((folder / "lca/dataset.yaml").read_text())
    flows = {row["key"]: row for row in inventory["exchanges"]}
    raw, salt, product, drain = (
        flows[key] for key in ("feed:RAW", "feed:SALT", "product:SOFT", "product:WW")
    )

    def mass(stream, component):
        return stream["amount"] * stream["composition"]["fractions"].get(component, 0)

    # Six significant digits in propagated stream values.
    assert product["amount"] + drain["amount"] == pytest.approx(
        raw["amount"] + salt["amount"], abs=0.05
    )
    for component in ("H2O", "NaCl", "CaCl2", "MgCl2"):
        assert mass(product, component) + mass(drain, component) == pytest.approx(
            mass(raw, component) + mass(salt, component), rel=1e-5
        )

        emission = flows[f"emission:{component}"]
        assert emission["type"] == "emission"
        assert emission["link"]["elementary"]["compartment"] == "water"
        assert emission["amount"] == pytest.approx(mass(drain, component), rel=1e-5)

    for key in ("consumable:softening-resin", "disposal:consumable.softening-resin"):
        assert flows[key]["link"]["missing"]

    def exchanged(component, mw):
        return (mass(raw, component) * 20 / 21 - mass(product, component)) * 1000 / mw

    removed = 2 * (exchanged("CaCl2", 110.98) + exchanged("MgCl2", 95.21))
    assert removed == pytest.approx(59.4, rel=1e-5)
    assert -exchanged("NaCl", 58.44) == pytest.approx(removed, rel=1e-5)
    assert removed * 20 <= 1200
    assert salt["amount"] * 1000 / removed > 58.44
    assert salt["amount"] * 20 == pytest.approx(1200 * 0.120)
    assert flows["feed:POWER"]["amount"] == pytest.approx(10.5 * 300 / 3600 / 0.70)

    def chloride_moles(stream):
        return 1000 * (
            mass(stream, "NaCl") / 58.44
            + 2 * mass(stream, "CaCl2") / 110.98
            + 2 * mass(stream, "MgCl2") / 95.21
        )

    # Only the wash share of raw chloride should follow regenerant to drain.
    assert chloride_moles(product) == pytest.approx(70, rel=1e-5)
    assert chloride_moles(drain) == pytest.approx(3.5 + 7200 / 58.44, rel=1e-5)
    residual_moles = 1000 * (
        mass(product, "CaCl2") / 110.98 + mass(product, "MgCl2") / 95.21
    )
    hardness_mg_per_kg = residual_moles * 100_090 / product["amount"]
    assert hardness_mg_per_kg < 5
