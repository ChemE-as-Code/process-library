"""Protect benchmark coverage across family changes. See docs/benchmarks.md."""

from collections import Counter
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tests" / "benchmark_bindings.txt"


def _read(path):
    return yaml.load(path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def _bindings(root):
    rows = []
    for path in sorted((root / "benchmarks").glob("*.yaml")):
        registry = _read(path)
        for binding in registry["datasets"]:
            pid = binding["process"]
            folder = root / "processes" / pid
            dataset = binding["dataset"]
            files = [folder / "lca/dataset.yaml", *(folder / "lca/datasets").glob("*.yaml")]
            if not any(f.is_file() and _read(f)["id"] == dataset for f in files):
                raise AssertionError(f"{pid}: missing dataset {dataset}")
            family = registry["family"]
            if family not in _read(folder / "process.yaml").get("families", []):
                raise AssertionError(f"{pid}: undeclared family {family}")
            rows.append(" ".join([pid, dataset, *sorted(binding["kpis"])]))
    return sorted(rows)


def _check(root, expected):
    actual = Counter(_bindings(root))
    expected = Counter(expected)
    if actual != expected:
        missing = sorted(expected - actual)
        added = sorted(actual - expected)
        raise AssertionError(f"Benchmark bindings changed. Missing {missing}, added {added}")


def test_library_bindings():
    _check(ROOT, BASELINE.read_text().splitlines())


@pytest.mark.parametrize("change", ["missing dataset", "undeclared family", "lost KPI", "lost binding"])
def test_invalid_binding(tmp_path, change):
    folder = tmp_path / "processes/example"
    (folder / "lca").mkdir(parents=True)
    (folder / "process.yaml").write_text("families: [steam]")
    (folder / "lca/dataset.yaml").write_text("id: boiler")
    registry = tmp_path / "benchmarks/steam.yaml"
    registry.parent.mkdir()
    binding = {"process": "example", "dataset": "boiler", "kpis": {"power": {}, "fuel": {}}}
    data = {"family": "steam", "datasets": [binding]}
    if change == "missing dataset":
        binding["dataset"] = "unknown"
    elif change == "undeclared family":
        (folder / "process.yaml").write_text("families: []")
    elif change == "lost KPI":
        del binding["kpis"]["fuel"]
    else:
        data["datasets"].clear()
    registry.write_text(yaml.safe_dump(data))
    reason = "example boiler fuel" if change.startswith("lost") else f"example: {change}"
    with pytest.raises(AssertionError, match=reason):
        _check(tmp_path, ["example boiler fuel power"])


if __name__ == "__main__":
    BASELINE.write_text("\n".join(_bindings(ROOT)) + "\n")
