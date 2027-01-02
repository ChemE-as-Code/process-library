"""US freight (#3166), from national totals to a metric tonne-km."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "lci"


@pytest.mark.parametrize(
    "entry,work,volume",
    [
        ("lorry", 2331, 36530),
        ("freight-rail", 998, 3163),
        ("freight-inland-barge", 372, 755),
        ("freight-pipeline-gas", 1053, None),
    ],
)
def test_us_freight(entry, work, volume):
    mappings = yaml.safe_load((ROOT / "mappings.yaml").read_text(encoding="utf-8"))["technosphere"]
    target = mappings[entry]["open"]
    assert target["site"] and target["fallback"] == "GLO"
    versions = {
        a["location"]: a
        for file in ("lorry.yaml", "transport.yaml")
        for a in yaml.safe_load((ROOT / "open" / file).read_text(encoding="utf-8"))["activities"]
        if a["id"] == target["activity"]
    }
    us = versions["US"]
    assert us["unit"] == versions["GLO"]["unit"] == "ton kilometer"
    quality = us["data_quality"]
    assert quality["reference_year"] == 2022 and quality["status"] == "screening"
    assert all(s["licence"] == "public-domain" for s in quality["sources"])
    tkm = work * 1e9 * 0.90718474 * 1.609344
    fuel, = us["inputs"]
    co2, = us["emissions"]
    assert co2["flow"]["name"] == "Carbon dioxide, fossil"
    if volume is None:
        supply = "natural-gas-supply"
        amount, kg = 1.3e12 * 0.028316846592, 69.3e9
    else:
        supply = "diesel-supply"
        amount, kg = volume * 1e6 * 3.2, volume * 1e6 * 10.21
    assert mappings[fuel["use"]]["open"]["activity"] == supply
    assert fuel["amount"] * tkm == pytest.approx(amount)
    assert co2["amount"] * tkm == pytest.approx(kg)
