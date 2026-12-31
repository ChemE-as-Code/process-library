"""The library's consumption mixes (markets/*.yaml, layer consumption-mix, #1753): each names its
trade source and year, its shares sum to 1 and follow from the masses it states, every import
carries transport, and no production mix gave way to one."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import markets as mk  # noqa: E402
import regions as rg  # noqa: E402
import registry as reg  # noqa: E402

REGISTRY = reg.load(yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8")))
MARKETS, PROBLEMS = mk.load(KIT / "markets", KIT / "schemas" / "markets.schema.json", REGISTRY, KIT)
MIXES = [m for m in MARKETS if m.layer == "consumption-mix"]
PRODUCTION = {(m.product, m.region) for m in MARKETS if m.layer == "production-mix" and not m.planned}
IMPORTS = re.compile(r"Calculated: imports of ([\d.]+) kt .*divided by .*?([\d.]+) kt\.$")

each = pytest.mark.parametrize("mix", MIXES, ids=lambda m: m.code)


def test_five_products_in_five_regions_each() -> None:
    assert PROBLEMS == []
    regions: dict[str, set[str]] = {}
    for mix in MIXES:
        regions.setdefault(mix.product, set()).add(mix.region)
    assert sum(len(r) >= 5 for r in regions.values()) >= 5, regions


@each
def test_it_names_its_trade_source_year_and_licence(mix: mk.Market) -> None:
    source = " ".join(mix.data["trade_source"].split())
    assert "Eurostat Comext" in source and re.search(r"\bHS \d{4}\.\d{2}\b", source) and "Licence:" in source
    assert re.search(r"\byear (20\d\d)\b", source)
    # terms not met (docs/markets.md, Trade sources): nothing taken from these
    assert not re.search("comtrade|baci", str(mix.data), re.IGNORECASE)


@each
def test_its_shares_sum_to_1_and_follow_from_the_stated_masses(mix: mk.Market) -> None:
    assert sum(s["share"]["value"] for s in mix.suppliers) == pytest.approx(1.0, abs=mk.SHARE_TOLERANCE)
    for supplier in mix.suppliers:
        share = supplier["share"]
        assert share["status"] == "calculated" and share["url"].startswith("https://ec.europa.eu/eurostat/") and share["accessed"]
        if "market" in supplier:
            found = IMPORTS.search(" ".join(share["source"].split()))
            assert found, share["source"]
            mass, total = map(float, found.groups())
            assert share["value"] == pytest.approx(mass / total, abs=0.01 / total + 1e-6)  # both masses rounded to 0.01 kt


@each
def test_every_import_carries_transport_from_a_production_mix(mix: mk.Market) -> None:
    imports = [s for s in mix.suppliers if "market" in s]
    assert imports
    for supplier in imports:
        assert (mix.product, supplier["market"]) in PRODUCTION, f"{mix.code} imports from {supplier['market']}, not an exported production mix"
        assert supplier.get("transport"), f"{mix.code}: no transport from {supplier['market']}"
        for leg in supplier["transport"]:
            assert leg["use"] and leg["distance"]["value"] > 0
            assert leg["distance"]["status"] != "assumed" or "ASSUMED" in leg["distance"]["source"]


def test_no_region_with_a_production_mix_changes_its_default() -> None:
    """A consumption mix is added only where the region had no market (docs/markets.md, When a
    consumption mix is the default): the world, Europe and the countries with a production mix
    keep it, and a consumer in such a country gets its own mix."""
    assert not PRODUCTION & {(m.product, m.region) for m in MIXES}
    chosen, _ = mk.choose(MARKETS, "ammonia", None, "RER", hierarchy=rg.default())
    assert chosen.code == "market:ammonia:RER" and chosen.layer == "production-mix"
    chosen, _ = mk.choose(MARKETS, "ammonia", None, "FR", hierarchy=rg.default())
    assert chosen.code == "market:ammonia:FR" and chosen.layer == "consumption-mix"
