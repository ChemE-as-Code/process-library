"""Issue 310: flows that were cut without an amount are exchanges, or cut flows with an amount."""
from pathlib import Path

import pytest
import yaml

PROCESSES = Path(__file__).resolve().parents[1] / "processes"


def dataset(process):
    return yaml.safe_load((PROCESSES / process / "lca/dataset.yaml").read_text(encoding="utf-8"))


def by_key(entries):
    return {e["key"]: e for e in entries}


def test_sodium_nitrite_gauze_loss_is_an_exchange():
    data = dataset("sodium-nitrite-1")
    loss = by_key(data["exchanges"])["consumable:pt-rh-gauze-loss"]
    assert loss["type"] == "input" and loss["unit"] == "kg"
    # 0.04 to 0.06 g per t HNO3 equivalent of the NO formed (DESIGN.md D-014), per hour
    ammonia = by_key(data["exchanges"])["feed:NH3"]["amount"]
    acid_t = ammonia / 17.031 * 0.97 * 63.013 / 1000
    assert loss["amount"] == pytest.approx(0.05e-3 * acid_t, rel=0.01)
    cut = " ".join(f"{c['key']} {c.get('title', '')} {c['reason']}" for c in data["cutoff"]).lower()
    assert not any(word in cut for word in ("platinum", "rhodium", "gauze loss", "pt/rh"))
    mappings = yaml.safe_load(
        (PROCESSES / "sodium-nitrite-1/lca/mappings.yaml").read_text(encoding="utf-8"))
    assert mappings["exchanges"]["consumable:pt-rh-gauze-loss"]["use"] == "pt-rh-gauze"


def test_sodium_nitrite_non_routine_n2o_is_counted():
    exchanges = by_key(dataset("sodium-nitrite-1")["exchanges"])
    assert exchanges["emission:N2O.non-routine"]["amount"] == pytest.approx(
        0.01 * exchanges["emission:N2O"]["amount"])


def test_ammonia_furnace_n2o_is_an_emission():
    exchange = by_key(dataset("ammonia-1")["exchanges"])["emission:N2O"]
    assert exchange["type"] == "emission"
    # 40 CFR Part 98 Table C-2: 1e-4 kg per million Btu gross, 501.7 GJ/h (DESIGN.md D-063)
    assert exchange["amount"] == pytest.approx(501.7 / 1.055056 * 1e-4, rel=1e-3)


@pytest.mark.parametrize("catalyst", ["n2o-decomposition-catalyst", "scr-catalyst"])
def test_nitric_acid_tail_gas_catalysts_pass_the_mass_criterion(catalyst):
    data = dataset("nitric-acid-1")
    cut = by_key(data["cutoff"])[f"cutoff:{catalyst}"]
    feeds = sum(e["amount"] for e in data["exchanges"] if e["type"] == "input" and e["unit"] == "kg")
    assert 0 < cut["amount"] < 0.01 * feeds
    assert cut["catalyst"] and cut["contains"] == ["Fe", "Si", "Al", "O"]
