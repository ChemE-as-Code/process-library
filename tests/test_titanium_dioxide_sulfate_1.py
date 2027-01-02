"""Check the sulfate route independently of the balance generator."""

import re
from collections import defaultdict
from pathlib import Path

import pytest
import yaml

PROCESS = Path(__file__).resolve().parents[1] / "processes/titanium-dioxide-sulfate-1/process"


def test_sulfate_step_balances():
    components = yaml.safe_load((PROCESS / "materials.yaml").read_text())["components"]
    materials = {c["id"]: c for c in components}
    streams = yaml.safe_load((PROCESS / "flowsheet.yaml").read_text())["streams"]
    residual = defaultdict(lambda: defaultdict(float))
    for stream in streams:
        state = stream["state"]["design"]
        if "flow" not in state:
            continue
        for port, sign in (("from", -1), ("to", 1)):
            totals = residual[stream[port].split(".")[0]]
            for key, fraction in state["composition"]["values"].items():
                mass = sign * state["flow"]["value"] * fraction
                totals["kg"] += mass
                material = materials[key]
                for element, count in re.findall(r"([A-Z][a-z]?)(\d*)", material["formula"]):
                    totals[element] += mass / material["molar_mass"] * int(count or 1)

    for step in ("R101", "C101", "R201", "F201", "M201", "R301"):
        assert residual[step]
        for quantity, value in residual[step].items():
            assert value == pytest.approx(0, abs=1e-8), (step, quantity)
    assert residual["PIG"]["kg"] == pytest.approx(12500)
    assert residual["COP"]["Fe"] == pytest.approx(-residual["ORE"]["Fe"])
    assert residual["GYP"]["S"] == pytest.approx(1.5 * residual["PIG"]["Ti"])


def test_sulfate_benchmarks(monkeypatch):
    pytest.importorskip("pint")
    pytest.importorskip("chemeascode.foundation.units")
    monkeypatch.syspath_prepend(str(PROCESS.parents[2] / "scripts"))
    import benchmarks
    import registry

    root = PROCESS.parents[2]
    families = registry.load_families(root / "taxonomy/families.yaml")
    registry_data, errors = benchmarks.load(
        root / "benchmarks", root / "schemas/benchmarks.schema.json", families
    )
    assert not errors
    dataset = yaml.safe_load((PROCESS.parent / "lca/dataset.yaml").read_text())
    rows, warnings = benchmarks.evaluate(registry_data, PROCESS.parent.name, dataset)
    assert not warnings
    assert {row["kpi"]: row["status"] for row in rows} == {
        "tio2-sulfate-ore": "inside",
        "tio2-sulfate-oxide": "explained",
        "tio2-sulfate-acid": "inside",
        "tio2-sulfate-energy": "inside",
    }
