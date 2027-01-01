"""scripts/open_crops.py: open crop production per country (#1815, ADR 0052)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_crops as oc  # noqa: E402


@pytest.fixture(scope="module")
def library(tmp_path_factory: pytest.TempPathFactory) -> Path:
    lib = tmp_path_factory.mktemp("lib")
    (lib / "lci/open/sources").mkdir(parents=True)
    for name in (oc.FACTORS, oc.EXTRACT, oc.LAND_EXTRACT, oc.OUTPUT, oc.open_categories.FACTORS):
        shutil.copy(ROOT / name, lib / name)
    return lib


@pytest.fixture(scope="module")
def activities() -> dict[str, dict]:
    return {a["id"]: a for a in yaml.safe_load((ROOT / oc.OUTPUT).read_text(encoding="utf-8"))["activities"]}


def test_committed_output_is_current() -> None:
    assert oc.main(["--library", str(ROOT), "--check"]) == 0


def test_check_fails_when_stale_and_a_rewrite_restores_the_bytes(library: Path, capsys: pytest.CaptureFixture[str]) -> None:
    target = library / oc.OUTPUT
    original = target.read_bytes()
    target.write_bytes(original + b"# stale\n")
    assert oc.main(["--library", str(library), "--check"]) == 1
    assert "stale" in capsys.readouterr().err
    assert oc.main(["--library", str(library)]) == 0
    assert target.read_bytes() == original


def test_the_tier_1_factors_are_those_of_faostats_own_series() -> None:
    """France 2018: every factor of ``field:`` is a ratio of two published FAOSTAT values."""
    model = oc.Model(ROOT)
    field = model.f["field"]
    fr = {e: v for (s, c, i, e, y), v in model.x.items() if (s, c, i) == ("faostat-gce", "FR", "Nutrient nitrogen N (total)")}
    used, gone, leached = (fr[k] for k in ("Synthetic fertilizers (Agricultural use)", "Nitrogen fertilizer content applied that volatilises", "Nitrogen fertilizer content applied that leaches"))
    to_n = 1e6 * 28 / 44  # kt N2O to kg N2O-N
    assert fr["Synthetic fertilizers (Direct emissions N2O)"] * to_n / used == pytest.approx(field["ef_direct"]["value"], rel=1e-4)
    assert gone / used == pytest.approx(field["frac_volatilised"]["value"], rel=1e-6)
    assert leached / used == pytest.approx(field["frac_leached"]["value"], rel=1e-6)
    assert fr["Indirect emissions (N2O that volatilises) (Synthetic fertilizers)"] * to_n / gone == pytest.approx(field["ef_volatilised"]["value"], rel=1e-4)
    assert fr["Indirect emissions (N2O that leaches) (Synthetic fertilizers)"] * to_n / leached == pytest.approx(field["ef_leached"]["value"], rel=1e-4)


def test_nitrogen_and_phosphate_inputs_give_back_the_survey_rates(activities: dict[str, dict]) -> None:
    """The N and P2O5 of the inputs times the yield are the rates of the survey, for every crop and country."""
    model = oc.Model(ROOT)
    for crop in model.f["crops"].values():
        for code in crop["countries"]:
            rows = {i.get("use") or i["dataset"]["path"].split("/")[1]: i["amount"] for i in activities[f"{crop['id']}-{code.lower()}"]["inputs"]}
            per_ha = model.crop_yield(crop, code)
            nitrogen = rows.get("urea-1", 0.0) * 0.46 + rows.get("ammonium-nitrate-1", 0.0) * 0.335
            assert nitrogen * per_ha == pytest.approx(model.rate(crop, code, "N")[0], rel=1e-4), (crop["id"], code)
            assert rows.get("triple-superphosphate", 0.0) * 0.53628 * per_ha == pytest.approx(model.rate(crop, code, "P2O5")[0], rel=1e-4)


def test_every_crop_has_three_countries_says_what_it_excludes_and_keeps_field_rows_apart(activities: dict[str, dict]) -> None:
    crops = oc.load_factors(ROOT)["crops"].values()
    assert len(crops) >= 6 and all(len(c["countries"]) >= 3 for c in crops)
    assert len(activities) == sum(len(c["countries"]) for c in crops)
    for oid, act in activities.items():
        quality = act["data_quality"]
        assert "including direct land-use change" in act["name"] and "LAND-USE CHANGE INCLUDED" in quality["notes"], oid
        assert "straw" in act["source"] and quality["status"] == "screening" and quality["reference_year"] == 2018, oid
        field = [e for e in act["emissions"] if e["source"].startswith("FIELD")]
        assert any("indirect N2O" in e["source"] for e in field) and any("direct N2O of crop residues" in e["source"] for e in field), oid
        assert any("CH4" in e["source"] for e in field) == oid.startswith("rice-paddy-"), oid


def _luc(act: dict) -> dict[str, float]:
    """The two rows of the land-use change, kg CO2 per kg, by the carbon they carry."""
    rows = [e for e in act["emissions"] if e["source"].startswith("LUC, ")]
    return {e["source"].split(",")[1].split()[0]: e["amount"] for e in rows}


def _land(act: dict) -> dict[str, float]:
    """The land transformed, m2 per kg, by the name of its flow."""
    return {r["flow"]["name"].removeprefix("Transformation, "): r["amount"] for r in act["resources"] if r["flow"]["unit"] == "square meter"}


def test_every_crop_carries_land_transformation_in_m2_and_what_is_taken_is_what_is_turned_into_crop(activities: dict[str, dict]) -> None:
    flows = {f["uuid"] for f in (*oc.TRANSFORMED.values(), oc.TO_CROP)}
    for oid, act in activities.items():
        rows = [r for r in act["resources"] if r["flow"]["unit"] == "square meter"]
        assert {r["flow"]["uuid"] for r in rows} == flows and len(rows) == 4, oid
        assert all(r["source"].startswith("Land transformation, ") and "20 years (1998 to 2018)" in r["source"] and "FAOSTAT" in r["source"] for r in rows), oid
        land = _land(act)
        to_crop = land.pop("to annual crop")
        assert to_crop == pytest.approx(sum(land.values()), rel=1e-5), oid
        # carbon is lost where, and only where, land is transformed
        assert (to_crop > 0) == (sum(_luc(act).values()) > 0), oid


def test_land_transformation_by_hand(activities: dict[str, dict]) -> None:
    """Brazilian soybeans from FAOSTAT: the new share of the area, over 20 years, by the net loss of forest and of pasture."""
    grain = (3378.5 + 3390.4 + 3184.7) / 3
    then, now = (11.486478 + 13.303656 + 13.06141) / 3, (33.959879 + 34.777936 + 35.895207) / 3
    total = (now - then) / now * (63.494 - 52.964) / 35.554442 * 10000 / grain / 20
    forest, pasture = 572.26495 - 507.6237, 175.1521 - 173.3608
    assert _land(activities["soybeans-br"]) == pytest.approx({
        "from forest, unspecified": total * forest / (forest + pasture), "from grassland, natural, for livestock grazing": total * pasture / (forest + pasture),
        "from unspecified": 0.0, "to annual crop": total}, rel=1e-4, abs=1e-12)
    assert total == pytest.approx(0.0285, rel=1e-2)
    # Viet Nam: forest grew and pasture did not shrink, so the statistics show no previous use
    rice = _land(activities["rice-paddy-vn"])
    assert rice["from unspecified"] == rice["to annual crop"] > 0
    assert set(_land(activities["wheat-grain-fr"]).values()) == {0.0}


def test_every_crop_reports_land_use_change_as_a_component_with_method_period_and_sensitivity(activities: dict[str, dict]) -> None:
    for oid, act in activities.items():
        rows = [e for e in act["emissions"] if e["source"].startswith("LUC, ")]
        assert [e["flow"]["uuid"] for e in rows] == [oc.CO2_BIOMASS["uuid"], oc.CO2_SOIL["uuid"]], oid
        assert all("20 years (1998 to 2018)" in e["source"] and "ADR 0075" in e["source"] for e in rows), oid
        # no other row uses these flows, so the component can be taken out of a result
        assert sum(e["flow"]["name"] == oc.CO2_SOIL["name"] for e in act["emissions"]) == 2, oid
        notes = act["data_quality"]["notes"]
        assert "Sensitivity, statistical land-use change" in notes and "Indirect land-use change is not counted" in notes, oid
        occupation = [r for r in act["resources"] if r["flow"]["uuid"] == oc.OCCUPATION["uuid"]]
        assert len(occupation) == 1 and occupation[0]["amount"] > 0, oid


def test_land_use_change_and_occupation_by_hand(activities: dict[str, dict]) -> None:
    """Soybeans of Brazil and Argentina from the FAOSTAT values, in Mha and Gt C: three-year means of 1997 to 1999 and 2017 to 2019."""
    # Brazil: yield, soy area, cropland, growth of all growing crops, forest and pasture
    grain = (3378.5 + 3390.4 + 3184.7) / 3
    then, now = (11.486478 + 13.303656 + 13.06141) / 3, (33.959879 + 34.777936 + 35.895207) / 3
    cropland = 63.494 - 52.964
    new = (now - then) / now * cropland / 35.554442
    forest, pasture = 572.26495 - 507.6237, 175.1521 - 173.3608
    share = forest / (forest + pasture)
    biomass = share * 57085.35 / 572.26495 + (1 - share) * 7.57 - 5.0  # t C per ha
    act = activities["soybeans-br"]
    per_kg = new * 1000 * 44 / 12 / 20 / grain
    assert _luc(act) == pytest.approx({"biomass": biomass * per_kg, "soil": 47 * (1 - 0.48) * per_kg}, rel=1e-4)
    assert act["resources"][0]["amount"] == pytest.approx(10000 / grain, rel=1e-5)
    # about 1.8 times the map-based 0.69 kg CO2e per kg of Pereira et al. 2025: a check of scale
    assert 0.3 < sum(_luc(act).values()) < 2.1
    # Argentina, warm temperate: the cropland explains nearly all growth, most of it from grassland
    model = oc.Model(ROOT)
    change, soy = model.expansion("AR"), model.f["crops"]["soybeans"]
    assert change.forest == pytest.approx((53.9517 - 47.875) / (53.9517 - 47.875 + 99.890 - 74.953), rel=2e-3)
    assert change.soil == pytest.approx(88 * 0.31)
    assert sum(_luc(activities["soybeans-ar"]).values()) == pytest.approx(
        model.new_land(soy, "AR") * (change.biomass + 27.28) * 1000 * 44 / 12 / 20 / model.crop_yield(soy, "AR"), rel=1e-4)


def test_no_land_use_change_where_the_cropland_or_the_crop_did_not_grow(activities: dict[str, dict]) -> None:
    """France's cropland shrank from 1998 to 2018; Indonesia's grew, but its rice area did not."""
    for oid, reason in (("wheat-grain-fr", "the country's cropland did not grow"), ("rice-paddy-id", "the crop's harvested area did not grow")):
        assert _luc(activities[oid]) == {"biomass": 0.0, "soil": 0.0}
        assert reason in activities[oid]["data_quality"]["notes"]


def test_the_coverage_rows_name_exactly_these_activities(activities: dict[str, dict]) -> None:
    rows = yaml.safe_load((ROOT / "lci/open/coverage/candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    ids = ("wheat", "rice-paddy", "soybeans", "barley", "rapeseed", "potatoes", "sugar-beet", "sugar-cane")
    named = [c.removeprefix("lci/open: ") for r in rows if r["id"] in ids for c in r["covered_by"]]
    assert sorted(named) == sorted(activities)
