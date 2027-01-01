"""The UNRAVEL comparison (benchmarks/comparisons/unravel/, ADR 0080) resolves and its protocol
files are consistent. It does not test the stored result against the current datasets: a process
change must not fail on a comparison it does not know about (compare.py --check reports that)."""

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


def test_every_pair_resolves_and_computes():
    pytest.importorskip("chemeascode.foundation.units")
    rows, problems = module("compare").resolve(ROOT)
    assert problems == []
    pairs = load("pairs.yaml")["pairs"]
    assert {(r["pair"], r["kpi"]) for r in rows} == {(p["id"], k) for p in pairs for k in p["kpis"]}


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


def test_fossee_candidates_name_library_processes_once_each():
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
