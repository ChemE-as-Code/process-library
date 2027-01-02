"""US freight (#3166), from national totals to a metric tonne-km."""

from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1] / "lci"


@pytest.mark.parametrize(
    "entry,work,volume",
    [
        ("lorry", 2331, 36530),
        ("freight-rail", None, None),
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
    for source in quality["sources"]:
        european = source["citation"].startswith("EMEP/EEA")
        assert source["licence"] == ("cited-facts" if european else "public-domain")
    (fuel,) = us["inputs"]
    flows = {e["flow"]["name"]: e["amount"] for e in us["emissions"]}
    conversion = 0.90718474 * 1.609344
    if entry == "freight-pipeline-gas":
        tkm = work * 1e9 * conversion
        assert mappings[fuel["use"]]["open"]["activity"] == "natural-gas-supply"
        assert fuel["amount"] * tkm == pytest.approx(1.3e12 * 0.028316846592)
        assert flows == {"Carbon dioxide, fossil": pytest.approx(69.3e9 / tkm)}
        return

    # EPA Hub 2025 Table 8 in kg CO2, g CH4 and g N2O per short ton-mile.
    hub_co2, ch4, n2o = {
        "lorry": (0.186, 0.0016, 0.0054),
        "freight-rail": (0.021, 0.0016, 0.0005),
        "freight-inland-barge": (0.077, 0.031, 0.002),
    }[entry]
    if entry == "freight-rail":
        gallons = hub_co2 / conversion / 10.21
    else:
        gallons = volume * 1e6 / (work * 1e9 * conversion)
    assert fuel["use"] == "diesel"
    assert mappings["diesel"]["open"]["activity"] == "diesel-supply"
    assert fuel["amount"] == pytest.approx(gallons * 3.2)
    assert flows.keys() == {e["flow"]["name"] for e in versions["GLO"]["emissions"]}
    co2 = gallons * 10.21
    assert flows["Carbon dioxide, fossil"] == pytest.approx(co2)
    assert flows["Methane, fossil"] == pytest.approx(co2 * ch4 / hub_co2 / 1000)
    assert flows["Dinitrogen monoxide"] == pytest.approx(co2 * n2o / hub_co2 / 1000)
    nox = {"lorry": 25.95, "freight-rail": 52.4, "freight-inland-barge": 72.2}
    assert flows["Nitrogen oxides"] == pytest.approx(fuel["amount"] * nox[entry] / 1000, rel=1e-5)
