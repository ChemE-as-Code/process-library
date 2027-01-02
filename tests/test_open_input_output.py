"""scripts/open_input_output.py: the USEEIO estimates of the open background (#1812, ADR 0062)."""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import open_input_output as oi  # noqa: E402


def _yaml(path: str | Path) -> dict:
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def book() -> dict:
    return oi.load(ROOT)


@pytest.fixture(scope="module")
def estimates() -> dict[str, dict]:
    return {a["id"]: a for a in _yaml(oi.OUTPUT)["activities"]}


@pytest.fixture(scope="module")
def technosphere() -> dict[str, dict]:
    return _yaml("lci/mappings.yaml")["technosphere"]


@pytest.fixture(scope="module")
def candidates() -> dict[str, dict]:
    return {r["id"]: r for r in _yaml("lci/open/coverage/candidates.yaml")["candidates"]}


def test_committed_output_is_current() -> None:
    assert oi.main(["--library", str(ROOT), "--check"]) == 0


def test_check_fails_when_stale(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / oi.CROSSWALK).parent.mkdir(parents=True)
    shutil.copy(ROOT / oi.CROSSWALK, tmp_path / oi.CROSSWALK)
    shutil.copy(ROOT / oi.open_categories.FACTORS, tmp_path / oi.open_categories.FACTORS)
    (tmp_path / oi.OUTPUT).write_text("stale\n", encoding="utf-8")
    assert oi.main(["--library", str(tmp_path), "--check"]) == 1
    assert "stale" in capsys.readouterr().err
    assert oi.main(["--library", str(tmp_path)]) == 0
    assert (tmp_path / oi.OUTPUT).read_bytes() == (ROOT / oi.OUTPUT).read_bytes()


def test_solvent_based_paint_by_hand(estimates: dict[str, dict]) -> None:
    """Three import lines of 2022 (862.4 million USD landed with duty, 100.8 kt) and the paint sector's factors."""
    paint = estimates["paint-solvent-based-io"]
    assert paint["input_output"]["price"]["value"] == pytest.approx(862.4e6 / 100.76e6, rel=1e-3)
    co2, ch4, n2o, other = (e["amount"] for e in paint["emissions"])
    assert (co2, ch4, n2o) == pytest.approx((0.228 * 8.559, 0.000517 * 8.559, 7.29e-5 * 8.559), rel=1e-3)
    # with EPA's own AR5 factors the rows give back EPA's CO2e factor, 0.264 kg per USD
    assert co2 + 28 * ch4 + 265 * n2o + other == pytest.approx(0.264 * 8.559, rel=1e-3)


def test_every_estimate_gives_back_the_co2e_factor_of_its_sector(book: dict, estimates: dict[str, dict]) -> None:
    gwp = {oi.CO2["uuid"]: 1.0, oi.CH4["uuid"]: 28.0, oi.N2O["uuid"]: 265.0}
    for product in book["products"]:
        act = estimates[product["id"]]
        total = sum(e["amount"] * gwp[e["flow"]["uuid"]] for e in act["emissions"])
        assert total == pytest.approx(book["sectors"][product["naics"]]["co2e"] * act["input_output"]["price"]["value"], rel=5e-3), product["id"]


def test_no_estimate_can_be_read_as_process_data(estimates: dict[str, dict]) -> None:
    for oid, act in estimates.items():
        assert oid.endswith("-io") and "input-output estimate, low resolution" in act["name"], oid
        assert act["input_output"]["model"].startswith("USEEIO ") and "inputs" not in act, oid
        assert act["data_quality"]["status"] == "screening" and "LOW RESOLUTION" in act["data_quality"]["notes"], oid
        assert {s["licence"] for s in act["data_quality"]["sources"]} == {"public-domain"}, oid
    others = [a for p in (ROOT / "lci/open").glob("*.yaml") for a in yaml.safe_load(p.read_text(encoding="utf-8"))["activities"] if a["id"] not in estimates]
    assert not [a["id"] for a in others if a.get("input_output") or a["id"].endswith("-io")]


def test_only_products_without_a_route_use_io(book: dict, estimates: dict[str, dict], technosphere: dict[str, dict]) -> None:
    named = [(e["open"]["io"], e["open"].get("chemical")) for e in technosphere.values() if "io" in (e.get("open") or {})]
    assert sorted(named, key=str) == sorted(((p["id"], p.get("chemical")) for p in book["products"] if p["id"] != "isopentane-io"), key=str)
    assert "isopentane-io" in estimates
    assert technosphere["isopentane"]["open"]["activity"] == "isopentane-c5-distillation"
    slugs = {c["slug"] for c in _yaml("chemicals/chemicals.yaml")["chemicals"]}
    for product in book["products"]:  # the check that lets a process win needs the slug of a registered product
        for row in product["covers"]:
            assert row not in slugs or product.get("chemical") == row, row


def test_coverage_prefers_process_data_to_estimates(book: dict, candidates: dict[str, dict], estimates: dict[str, dict]) -> None:
    """A retained backstop must not displace its replacement in the ranking."""
    process_based = {a["id"] for p in (ROOT / "lci/open").glob("*.yaml") for a in yaml.safe_load(p.read_text(encoding="utf-8"))["activities"]} - set(estimates)
    made = {
        str(c["chemical"]).split("/")[0]
        for p in (ROOT / "processes").glob("*/process.yaml")
        for c in (yaml.safe_load(p.read_text(encoding="utf-8")).get("chemistry") or {}).get("outputs") or []
        if c.get("chemical") and c.get("role") in ("main-product", "co-product")
    } - {"isopentane"}  # butane-isomerisation-1's C5 drag, about 22 wt% n-butane, to the gasoline pool: no product isopentane
    assert {"ammonia", "methanol"} <= made
    covered = [row for product in book["products"] for row in product["covers"]]
    assert len(covered) == len(set(covered))
    for product in book["products"]:
        for row in product["covers"]:
            provider = product["id"]
            if row == "isopentane":
                provider = "isopentane-c5-distillation"
                assert provider in process_based
            assert candidates[row]["status"] == "open-activity" and candidates[row]["covered_by"] == [f"lci/open: {provider}"], row
            assert row not in process_based | made, row
