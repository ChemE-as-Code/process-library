"""utility-ice-water, utility-brine-minus-15 and utility-brine-minus-30: the ammonia refrigeration
levels below utility-chiller's 6 degC (library ADR 0049).

Fast and without core where possible: the flowsheets (propagated by core, duties given by each
scripts/balance.py) and the generated datasets are read as YAML and checked:

- each product is cold of the registry slug chilled-water at its level's carrier, which the shared
  entry of that level in lci/mappings.yaml repeats (the levels' order and proxies are checked in
  tests/test_utilities.py);
- the first law (condenser heat = cold + electricity), the electricity as the sum of the
  compressors and the pump, the COP falling with the level, and the refrigerant make-up equal to
  the ammonia emitted, with the losses' arithmetic of each DESIGN.md D-005;
- the datasets load in core's schema (when core is installed).
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESSES = KIT / "processes"
#: process id -> (supply degC, level, technosphere entry, power streams, charge kg, leak /a,
#: installation loss, end-of-life recovery, COP of scripts/balance.py)
LEVELS = {
    "utility-ice-water": (1.0, "ICW", "chilled-water-1c", ("E1", "E2"), 100, 0.05, 0.005, 0.90, 4.414),
    "utility-brine-minus-15": (-15.0, "BR-15", "brine-minus-15c", ("E1", "E5", "E2"), 200, 0.07, 0.01, 0.85, 2.863),
    "utility-brine-minus-30": (-30.0, "BR-30", "brine-minus-30c", ("E1", "E5", "E2"), 200, 0.07, 0.01, 0.85, 1.954),
}
HOURS = 8000.0  # h/a, each D-002


def _load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _amounts(pid: str) -> dict[str, float]:
    return {e["key"]: e["amount"] for e in _load(PROCESSES / pid / "lca" / "dataset.yaml")["exchanges"]}


def _duties(pid: str) -> dict[str, float]:
    sheet = _load(PROCESSES / pid / "process" / "flowsheet.yaml")
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


@pytest.mark.parametrize("pid", LEVELS)
def test_the_product_is_cold_at_its_level(pid: str) -> None:
    temperature, level, tid = LEVELS[pid][:3]
    data = _load(PROCESSES / pid / "lca" / "dataset.yaml")
    cold = next(e for e in data["exchanges"] if e["key"] == "product:cold")
    assert (cold["type"], cold["unit"], cold["amount"]) == ("product", "kWh", pytest.approx(1000.0))  # one hour of 1000 kW
    assert (cold["carrier"]["kind"], cold["carrier"]["temperature"], cold["carrier"]["level"]) == ("cold", temperature, level)
    manifest = _load(PROCESSES / pid / "process.yaml")
    main = next(i for i in manifest["chemistry"]["outputs"] if i["role"] == "main-product")
    assert (main["chemical"], main["inventory_key"]) == ("chilled-water", "product:cold")
    assert manifest["maturity"] == "concept" and manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    entry = _load(KIT / "lci" / "mappings.yaml")["technosphere"][tid]
    assert (entry["carrier"]["temperature"], entry["carrier"]["level"]) == (temperature, level)
    rejected = next(e for e in data["exchanges"] if e["key"] == "product:heat-rejected")
    assert (rejected["type"], rejected["carrier"]["kind"], rejected["carrier"]["temperature"]) == ("output", "cold", 25.0)


@pytest.mark.parametrize("pid", LEVELS)
def test_first_law_power_and_cop(pid: str) -> None:
    powers, cop = LEVELS[pid][3], LEVELS[pid][8]
    a, q = _amounts(pid), _duties(pid)
    assert a["product:heat-rejected"] == pytest.approx(a["product:cold"] + a["feed:electricity"], rel=1e-5)
    assert a["feed:electricity"] == pytest.approx(sum(q[p] for p in powers), rel=1e-5)
    compressors = sum(q[p] for p in powers if p != "E2")
    assert (q["E3"] + q["E2"]) / compressors == pytest.approx(cop, abs=0.002)  # evaporator duty over the compressors' input


def test_colder_levels_cost_more_electricity() -> None:
    chiller = {e["key"]: e["amount"] for e in _load(PROCESSES / "utility-chiller" / "lca" / "dataset.yaml")["exchanges"]}
    per_cold = [chiller["feed:electricity"] / chiller["product:cold"]]
    per_cold += [_amounts(pid)["feed:electricity"] / _amounts(pid)["product:cold"] for pid in LEVELS]
    assert per_cold == sorted(per_cold)


@pytest.mark.parametrize("pid", LEVELS)
def test_ammonia_losses(pid: str) -> None:
    charge, leak, installation, recovery = LEVELS[pid][4:8]
    a = _amounts(pid)
    # D-005: the annual leakage plus the installation and end-of-life losses annualised over 20 a
    losses = charge * (leak + installation / 20 + (1 - recovery) / 20) / HOURS
    assert a["feed:NH3"] == pytest.approx(losses, rel=1e-3)
    assert a["emission:NH3"] == pytest.approx(a["feed:NH3"], rel=1e-4)


@pytest.mark.parametrize("pid", LEVELS)
def test_the_dataset_loads_in_core(pid: str) -> None:
    schemas = pytest.importorskip("chemeascode.domains.assessment.lca.schemas")
    dataset = schemas.LciDataset.model_validate(_load(PROCESSES / pid / "lca" / "dataset.yaml"))
    assert dataset.basis == "1 h of operation"


@pytest.mark.parametrize("pid", LEVELS)
def test_oil_and_proxy_electricity(pid: str) -> None:
    a = _amounts(pid)
    compressors = len(LEVELS[pid][3]) - 1  # exclude the circulation pump
    assert a["consumable:lube-oil"] == pytest.approx(compressors * 20 * 0.5 / HOURS)
    proxy = _load(KIT / "lci" / "mappings.yaml")["proxies"][LEVELS[pid][2]]
    electricity = next(i["amount"] for i in proxy["inputs"] if i["use"] == "electricity")
    expected = (a["feed:electricity"] + 0.01 * a["product:heat-rejected"]) / a["product:cold"]
    assert electricity == pytest.approx(expected, abs=5e-6)
