"""Offline release comparison and annual source contracts."""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import refetch_eia
import refetch_ember
import release_metadata


def test_source_outputs():
    assert [p.name for p in refetch_ember.OUTPUTS] == ["ember-generation.csv", "electricity.yaml"]
    assert [p.name for p in refetch_eia.OUTPUTS] == ["gas-production-review.csv"]
    assert [p.name for p in refetch_eia.AFFECTED] == ["natural-gas-2024-extract.csv", "natural-gas-country.yaml"]
    lines = [json.dumps({"series_id": "INTL.26-1-ABC-BCM.A", "data": [["2025", 3]]})]
    assert refetch_eia.production(lines, 2025, ["ABC"]) == {"ABC": 3}
    with pytest.raises(ValueError):
        refetch_eia.production(lines, 2026, ["ABC"])


ROOT = Path(__file__).resolve().parents[1]
BASE, CANDIDATE = "a" * 40, "b" * 40


def snapshots(tmp_path, base=BASE, candidate=CANDIDATE, dirty=False):
    """Two small open builds, the second with the change report of the first."""
    old, new = tmp_path / "old", tmp_path / "new"
    changes = {"datasets": [{"dataset": "example", "status": "changed"}], "activities": {"changed": {"x": {}}}}
    for folder, side, values in [(old, "from", dict(x=10, y=0, z=-10, gone=1)),
                                 (new, "to", dict(x=10.5, y=2, z=-11, added=1))]:
        folder.mkdir()
        commit = {"from": base, "to": candidate}[side]
        changes[side] = {"database": side, "library_commit": commit, "version": "0.0.0-dev"}
        package = {"name": side, "library": {"commit": commit, "dirty": dirty and side == "to"}}
        (folder / "datapackage.json").write_text(json.dumps(package))
        with (folder / "fixture-open-lcia-results.csv").open("w") as stream:
            stream.write("code,indicator,value,value unit,reference product,location\n")
            for code, value in values.items():
                stream.write(f"{code},IPCC AR6 GWP100,{value},kg/kg,test,GLO\n")
    (new / "changes.json").write_text(json.dumps(changes))
    return old, new, changes


def test_release_comparison(tmp_path):
    old, new, changes = snapshots(tmp_path)
    release_metadata.release_diff(old, new, tmp_path)
    log = json.loads((tmp_path / "dataset-changes.json").read_text())
    assert log["datasets"] == changes["datasets"]
    assert log["review"] == ["y", "z"]
    with (tmp_path / "GWP100.csv").open() as stream:
        rows = {r["code"]: r for r in csv.DictReader(stream)}
    assert rows["added"]["status"] == "added" and rows["gone"]["status"] == "removed"
    assert rows["z"]["percent"] == "-10" and rows["y"]["percent"] == ""


def test_report_readme_names_both_commits(tmp_path):
    old, new, _ = snapshots(tmp_path)
    release_metadata.release_diff(old, new, tmp_path)
    text = (tmp_path / "README.md").read_text()
    assert f"| base | `{BASE}` |" in text and f"| candidate | `{CANDIDATE}` |" in text
    assert "uncommitted" not in text
    assert "| `y` | GLO | kg/kg | 0 | 2 | from zero |" in text and "| -10 | -11 | -10.0% |" in text


def test_report_marks_uncommitted_changes(tmp_path):
    old, new, _ = snapshots(tmp_path, candidate=BASE, dirty=True)
    release_metadata.release_diff(old, new, tmp_path)
    base, candidate = [line for line in (tmp_path / "README.md").read_text().splitlines() if f"`{BASE}`" in line]
    assert "| clean |" in base and "uncommitted changes" in candidate


@pytest.mark.parametrize("sides", [{"base": None}, {"candidate": None}, {"candidate": "main"}, {"base": "a" * 7}])
def test_report_without_a_commit_is_refused(tmp_path, sides):
    old, new, _ = snapshots(tmp_path, **sides)
    with pytest.raises(ValueError, match="records no full commit SHA"):
        release_metadata.release_diff(old, new, tmp_path)
    assert not any((tmp_path / name).exists() for name in ("README.md", "GWP100.csv", "dataset-changes.json"))


@pytest.mark.parametrize("report", sorted(p.parent for p in (ROOT / "reports").glob("annual-*/GWP100.csv")), ids=lambda p: p.name)
def test_committed_report_is_the_generated_one(report):
    """The committed README is the generator's text for the committed files, then review notes."""
    log = json.loads((report / "dataset-changes.json").read_text())
    with (report / "GWP100.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    text = (report / "README.md").read_text(encoding="utf-8")
    assert text.startswith(release_metadata.comparison_readme(log, rows))
    assert log["from"]["library_commit"] in text and log["to"]["library_commit"] in text
    assert log["review"] == [row["code"] for row in rows if row["status"] == "review"]


def test_other_source_reviews():
    import refetch_climate_trace as trace
    import refetch_eurostat as eurostat
    import refetch_faostat as faostat
    import refetch_usgs as usgs

    assert [p.name for p in trace.OUTPUTS] == ["trace-production-review.json", "trace-transport-review.json"]
    assert eurostat.OUTPUTS == (Path("eurostat-import-review.json"),)
    assert faostat.OUTPUTS == (Path("faostat-production-review.json"),)
    assert usgs.OUTPUTS == (Path("usgs-sulfur-review.json"),)
    rows = [{"country": "ABC", "emissions": {"co2": 1, "ch4": 2}}]
    old = {"ABC": {"prod_co2_t": 1, "prod_ch4_t": 3}}
    assert trace.observations(rows, 2025, "production", old)["ABC"]["ch4"]["changed"]
    with pytest.raises(ValueError, match="Missing Climate TRACE countries: DEF, GHI"):
        trace.observations(rows, 2025, "production", {**old, "GHI": {}, "DEF": {}})
    crop = dict(Area="Example", Item="Crop", Year="2025", Element="Production", Unit="t", Value="2")
    assert faostat.production([crop], 2025, {"Example": "EX"}, {("EX", "Crop"): 1})["EX/Crop"]["changed"]
    codes = dict(geo="EX", time="2025", unit="TJ_GCV", siec="G3000", partner="TOTAL")
    dims = {k: {"category": {"index": {v: 0}}} for k, v in codes.items()}
    table = dict(id=list(codes), size=[1]*5, dimension=dims, value={"0": 2})
    assert eurostat.imports(table, "EX", 2025, {"TOTAL": 2})["TOTAL"]["changed"] is False
    with pytest.raises(ValueError, match="Missing Eurostat partners: DE, FR"):
        eurostat.imports(table, "EX", 2025, {"TOTAL": 2, "FR": 1, "DE": 1})
    with pytest.raises(ValueError):
        eurostat.imports(table, "EX", 2024, {})
