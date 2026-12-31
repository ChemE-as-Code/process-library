"""The library's consumption mixes (markets/*.yaml, layer consumption-mix, #1753): each names its
trade source and year, its shares sum to 1 and follow from the masses it states, every import
carries transport, and none changes the market an input links to by default (ADR 0074)."""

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
REGIONS = yaml.safe_load((KIT / "lci" / "regions.yaml").read_text(encoding="utf-8"))["regions"]
ZERO_ASSUMED = {
    ("polyvinyl-chloride", "BG"), ("aluminium", "BE"), ("aluminium", "HR"), ("methanol", "PT"), ("methanol", "BG"), ("sodium-carbonate", "PT"),
}
IMPORTS = re.compile(r"Calculated: imports of ([\d.]+) kt .*divided by .*?([\d.]+) kt\.(?: ASSUMED: .*)?$")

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
        assert share["status"] == ("assumed" if (mix.product, mix.region) in ZERO_ASSUMED else "calculated")
        assert share["url"].startswith("https://ec.europa.eu/eurostat/") and share["accessed"]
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


def test_a_zero_production_that_prodcom_does_not_state_is_assumed() -> None:
    """PRODCOM gives no total production for these (flag "-"): the zero is marked ASSUMED."""
    stated = {(m.product, m.region) for m in MIXES if "ASSUMED zero production" in " ".join(m.data["trade_source"].split())}
    assert stated == ZERO_ASSUMED
    for mix in MIXES:
        if (mix.product, mix.region) in ZERO_ASSUMED:
            assert all("market" in s and "ASSUMED" in s["share"]["source"] for s in mix.suppliers)


def test_no_consumption_mix_changes_a_default_link() -> None:
    """ADR 0074: at every country and region the default market is the one without the mixes."""
    assert not PRODUCTION & {(m.product, m.region) for m in MIXES}
    hierarchy = rg.default()
    without = [m for m in MARKETS if m.layer != "consumption-mix"]
    places = {m.region for m in MARKETS} | hierarchy.regions() | {c for r in REGIONS for c in r["countries"]} | {None, "XX"}
    for chemical, grade in {(m.chemical, m.grade) for m in MIXES}:
        for place in places:
            chosen, others = mk.choose(MARKETS, chemical, grade, place, hierarchy=hierarchy)
            before, before_others = mk.choose(without, chemical, grade, place, hierarchy=hierarchy)
            assert chosen is before and others == before_others, (chemical, place)
    assert mk.choose(MARKETS, "ammonia", None, "FR", hierarchy=hierarchy)[0].code == "market:ammonia:RER"
