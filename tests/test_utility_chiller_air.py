"""utility-chiller and utility-instrument-air (Tier 2 upgrade of two library utilities, #45).

Fast and without core where possible: the flowsheets (propagated by core, duties given by
scripts/balance.py) and the generated datasets are read as YAML and checked:

- the upgrade kept what consumers link by: the dataset id, uuid, product key, unit, the 1000 kWh
  (chiller) and 1 kg (instrument air) functional unit, the registry slug and the chiller's carrier;
  the superseded Tier 1 datasets are gone, so each product has one producer;
- the chiller's first law (condenser heat = cold + electricity), its COP and the refrigerant
  make-up equal to the HFC-134a emitted, with the losses' arithmetic of DESIGN.md D-005;
- the instrument air's mass and water balances, its specific power and the dryer purge share;
- the datasets load in core's schema (when core is installed).
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
CHILLER = KIT / "processes" / "utility-chiller"
AIR = KIT / "processes" / "utility-instrument-air"


def _load(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _amounts(folder: Path) -> dict[str, float]:
    return {e["key"]: e["amount"] for e in _load(folder / "lca" / "dataset.yaml")["exchanges"]}


def _duties(folder: Path) -> dict[str, float]:
    sheet = _load(folder / "process" / "flowsheet.yaml")
    return {s["id"]: s["state"]["design"]["duty"]["value"] for s in sheet["streams"] if s.get("kind") == "energy"}


@pytest.mark.parametrize(
    ("folder", "dataset_id", "uuid", "product", "unit", "fu", "slug"),
    [
        (CHILLER, "chiller-chilled-water-6c", "e4c7c18b-1960-5523-b2f2-23b36098127b", "product:cold", "kWh", 1000, "chilled-water"),
        (AIR, "instrument-air-8bara-dried", "3be6516b-3389-5119-a874-25a57bf61cb9", "product:instrument-air", "kg", 1, "instrument-air"),
    ],
)
def test_the_upgrade_keeps_what_consumers_link_by(folder, dataset_id, uuid, product, unit, fu, slug) -> None:
    data = _load(folder / "lca" / "dataset.yaml")
    assert (data["id"], data["uuid"]) == (dataset_id, uuid)
    reference = next(e for e in data["exchanges"] if e["key"] == product)
    assert (reference["type"], reference["unit"]) == ("product", unit)
    study = _load(folder / "lca" / "lca.yaml")
    assert study["functional_unit"]["product"] == product.split(":", 1)[1]
    assert (study["functional_unit"]["amount"], study["functional_unit"]["unit"]) == (fu, unit)
    manifest = _load(folder / "process.yaml")
    main = next(i for i in manifest["chemistry"]["outputs"] if i["role"] == "main-product")
    assert (main["chemical"], main["inventory_key"]) == (slug, product)
    assert manifest["maturity"] == "concept" and manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert not list((folder / "lca" / "datasets").glob("*.yaml")), "the superseded Tier 1 dataset is removed"


def test_chiller_keeps_its_carrier_and_basis() -> None:
    data = _load(CHILLER / "lca" / "dataset.yaml")
    cold = next(e for e in data["exchanges"] if e["key"] == "product:cold")
    assert cold["amount"] == pytest.approx(1000.0)  # one hour of the 1000 kW design = the 1000 kWh basis
    assert (cold["carrier"]["kind"], cold["carrier"]["temperature"]) == ("cold", 6.0)
    rejected = next(e for e in data["exchanges"] if e["key"] == "product:heat-rejected")
    assert (rejected["type"], rejected["carrier"]["kind"], rejected["carrier"]["temperature"]) == ("output", "cold", 25.0)


def test_chiller_first_law_cop_and_refrigerant() -> None:
    a, q = _amounts(CHILLER), _duties(CHILLER)
    assert a["product:heat-rejected"] == pytest.approx(a["product:cold"] + a["feed:electricity"], rel=1e-5)
    assert a["feed:electricity"] == pytest.approx(q["E1"] + q["E2"])
    cop = (q["E3"] + q["E2"]) / q["E1"]  # evaporator duty over the compressor's input
    assert cop == pytest.approx(5.457, abs=0.002)
    assert 0.611 / 3.516853 < q["E1"] / q["E3"] < 0.680 / 3.516853  # the compressor alone, inside the FEMP range
    # D-005: 250 kg x (5 %/a + 0.5 %/20 a + 10 %/20 a) over 8000 h/a, replaced and emitted
    losses = 250 * (0.05 + 0.005 / 20 + 0.10 / 20) / 8000
    assert a["feed:R134A"] == pytest.approx(losses, rel=1e-4)
    assert a["emission:R134A"] == pytest.approx(a["feed:R134A"], rel=1e-4)
    mappings = _load(KIT / "lci" / "mappings.yaml")
    assert mappings["biosphere"]["R134A"]["flow"]["uuid"] == "e87f039d-d9ce-4242-ac18-c9284cc80f3d"
    assert "1-1-1-2-tetrafluoroethane" in mappings["technosphere"]


def test_instrument_air_balances_and_specific_power() -> None:
    a = _amounts(AIR)
    product = a["product:instrument-air"]
    assert product == pytest.approx(1292.36, rel=1e-5)  # 1000 Nm3/h of dry air with its residual water
    out = product + a["product:condensate"] + a["product:PURGE"]
    assert a["feed:AIR"] == pytest.approx(out, rel=1e-5)
    assert a["feed:electricity"] / product == pytest.approx(0.1177, abs=5e-5)
    purge = a["product:PURGE"] / (a["product:PURGE"] + product)
    assert 0.10 < purge < 0.18  # the DOE sourcebook's 10-18 % of the dryer's rating
    # the package's energy: input = cooling water + motor losses + the air's enthalpy change (small)
    q = _duties(AIR)
    assert q["E1"] * 0.08 == pytest.approx(q["E3"], rel=1e-3)
    assert q["E2"] == pytest.approx(q["E1"] * 0.92, rel=0.05)  # shaft work plus the small enthalpy change of the air


@pytest.mark.parametrize("folder", [CHILLER, AIR])
def test_the_dataset_loads_in_core(folder: Path) -> None:
    schemas = pytest.importorskip("chemeascode.domains.assessment.lca.schemas")
    dataset = schemas.LciDataset.model_validate(_load(folder / "lca" / "dataset.yaml"))
    assert dataset.basis == "1 h of operation"
