"""The protocol files of the UNRAVEL comparison (benchmarks/comparisons/unravel/, ADR 0080) are
consistent. Nothing here reads the library's datasets: a process change must not fail on a
comparison it does not know about. Whether every pair still resolves and the stored result is
current is compare.py --check, which CI runs as a warning."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "benchmarks" / "comparisons" / "unravel"


def module(name: str):
    spec = importlib.util.spec_from_file_location(f"unravel_{name}", FOLDER / f"{name}.py")
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def load(name: str):
    return yaml.safe_load((FOLDER / name).read_text(encoding="utf-8"))


def test_every_kpi_expression_parses_into_known_key_kinds():
    compare = module("compare")
    for pair in load("pairs.yaml")["pairs"]:
        for kid, kpi in pair["kpis"].items():
            library = compare.keys_of(kpi["library"])
            external = compare.keys_of(kpi["external"])
            assert library and external, (pair["id"], kid)
            assert all(k.split(":")[0] in {"feed", "product", "emission"} for k in library), (pair["id"], kid)
            assert all(k.split(":")[0] in {"raw", "product", "waste", "utility", "indicator"} for k in external), (pair["id"], kid)


def test_stored_result_covers_every_kpi_of_pairs():
    import json

    stored = json.loads((FOLDER / "comparison.json").read_text(encoding="utf-8"))
    protocol = load("pairs.yaml")
    pairs = protocol["pairs"]
    assert {(r["pair"], r["kpi"]) for r in stored["rows"]} == {(p["id"], k) for p in pairs for k in p["kpis"]}
    for row in stored["rows"]:
        expected = protocol.get("explanations", {}).get(row["pair"], {}).get(row["kpi"])
        assert row["explanation"] == (" ".join((expected or "").split()) or None), (row["pair"], row["kpi"])


def test_bands_are_ascending_with_an_open_last_band():
    bands = load("bands.yaml")
    maxima = [b["max"] for b in bands["bands"][:-1]]
    assert maxima == sorted(maxima) and all(m > 0 for m in maxima)
    assert "max" not in bands["bands"][-1]
    assert set(bands["explain"]) <= {b["id"] for b in bands["bands"]}


def test_band_of_places_differences_and_refuses_no_base():
    compare = module("compare")
    bands = load("bands.yaml")
    assert compare.band_of(0.05, bands) == "agrees"
    assert compare.band_of(-0.2, bands) == "differs"
    assert compare.band_of(3.0, bands) == "large"
    assert compare.band_of(None, bands) == "external-zero"


def test_pairs_name_open_workbooks_and_every_open_record_is_accounted_for():
    records = {r["id"]: r for r in load("source.yaml")["records"]}
    pairs = load("pairs.yaml")
    for pair in pairs["pairs"]:
        record = records[pair["record"]]
        assert record["access"] == "open", pair["id"]
        assert pair["workbook"] in {f["name"] for f in record["files"]}, pair["id"]
        assert pair["independence"] in {"blind", "shared-basis", "derived"}, pair["id"]
        assert pair["route"] in {"same", "differs"}, pair["id"]
    accounted = {p["record"] for p in pairs["pairs"]} | set(pairs["unpaired"])
    assert accounted == {i for i, r in records.items() if r["access"] == "open"}
    for pid, kpis in (pairs.get("explanations") or {}).items():
        kpi_ids = next(p["kpis"] for p in pairs["pairs"] if p["id"] == pid)
        assert set(kpis) <= set(kpi_ids), pid


def table_labels(text: str) -> set[str]:
    return {line.split("|")[1].strip() for line in text.splitlines() if line.startswith("| ")} - {"label", "record"}


def test_notice_and_readme_say_which_records_are_compared():
    label = {r["id"]: r["label"] for r in load("source.yaml")["records"]}
    protocol = load("pairs.yaml")
    compared = {label[p["record"]] for p in protocol["pairs"]}
    unpaired = {label[i] for i in protocol["unpaired"]}
    used, others = (FOLDER / "NOTICE.md").read_text(encoding="utf-8").split("`reference.json` also carries")
    assert table_labels(used) == compared
    assert table_labels(others) == unpaired
    section = (FOLDER / "README.md").read_text(encoding="utf-8").split("## Records not paired")[1].split("\n## ")[0]
    assert table_labels(section) == unpaired


def test_readme_counts_are_those_of_the_stored_result():
    import json

    stored = json.loads((FOLDER / "comparison.json").read_text(encoding="utf-8"))
    s, pairs = stored["summary"], len({r["pair"] for r in stored["rows"]})
    section = (FOLDER / "README.md").read_text(encoding="utf-8").split("## Current result")[1].split("\n## ")[0]
    assert f"{s['kpis']} KPIs on {pairs} pairs, {s['counted']} counted" in section
    bands = s["bands"]
    assert f"{bands['agrees']} agree, {bands['differs']} differ, {bands['large']} are large" in section
    assert s["unexplained"] == 0


def test_fossee_candidates_are_listed_once_and_name_existing_processes():
    data = yaml.safe_load((ROOT / "benchmarks" / "comparisons" / "fossee-dwsim" / "candidates.yaml").read_text(encoding="utf-8"))
    numbers = [c["fossee"] for c in data["candidates"]]
    assert len(numbers) == len(set(numbers))
    assert all(1 <= n <= data["listed"] for n in numbers)
    missing = sorted({c["process"] for c in data["candidates"] if not (ROOT / "processes" / c["process"]).is_dir()})
    assert missing == []


def test_extract_and_compare_spell_keys_alike():
    pytest.importorskip("openpyxl")
    extract, compare = module("extract"), module("compare")
    for name in ("Low pressure steam (LP)", "FS-CAT (1)", "Make-up water", "C7+ stream/Pygas tail"):
        assert extract.slug(name) == compare.slug(name)
