"""ADR 0056: outputs that are not products, and emission proxies, in the LCI build.

- ``pass_through``: an output released unchanged as a pass-through substance (inerting nitrogen
  vented) is not exported, with the curated pass-through decision; refused on an input, on a
  component without a pass-through entry and on a stated composition with other components.
- ``internal``: a flow between two parts of the same plant whose burden other exchanges of the
  dataset count (``counted_by``) is not exported; refused when those exchanges are missing or it
  names itself.
- emission proxies: a proxy of ``proxies`` with ``emissions`` (and no inputs) is exported with
  biosphere exchanges by their biosphere3 identity; refused on an estimate proxy (``basis``).
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")
openpyxl = pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
sys.path.insert(0, str(KIT / "tests"))

import build_lci  # noqa: E402
from test_build_lci import DB, H2, _activities, _exchange  # noqa: E402

LIBRARY = KIT / "tests" / "fixtures" / "library"
DATASET = "processes/fixture-electrolysis/lca/dataset.yaml"
OVERRIDES = "processes/fixture-electrolysis/lca/mappings.yaml"
CO2_BIOGENIC = {"uuid": "eba59fd6-f37e-41dc-9ca3-c7ea22d602c7", "name": "Carbon dioxide, non-fossil", "categories": ["air"], "unit": "kilogram"}


@pytest.fixture
def library(tmp_path: Path) -> Path:
    copy = tmp_path / "library"
    shutil.copytree(LIBRARY, copy)
    return copy


def _edit(path: Path, change) -> None:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def _add(library: Path, *exchanges: dict) -> None:
    _edit(library / DATASET, lambda d: d["exchanges"].extend(exchanges))


def _overrides(library: Path, exchanges: dict) -> None:
    (library / OVERRIDES).write_text(yaml.safe_dump({"schema": "cheme-as-code/lci-process-mappings/v1", "exchanges": exchanges}), encoding="utf-8")


def _nitrogen_pass_through(library: Path) -> None:
    _edit(library / "lci" / "mappings.yaml", lambda m: m["pass_through"].update(N2={"decision": "fixture - nitrogen is taken from and returned to the air"}))


def _build(library: Path, out: Path, **kwargs) -> build_lci.Report:
    return build_lci.build(library, out, "0.1.0", commit="fixture", **kwargs)


PURGE = {"key": "disposal:consumable.nitrogen", "title": "Purge nitrogen vented", "type": "output", "amount": 2.0, "unit": "kg"}


# --- pass_through -------------------------------------------------------------------------------


def test_an_output_released_unchanged_is_not_exported(library: Path, tmp_path: Path) -> None:
    _nitrogen_pass_through(library)
    _add(library, PURGE)
    _overrides(library, {PURGE["key"]: {"pass_through": "N2", "source": "test: the purge nitrogen leaves as taken"}})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    activity = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[H2]
    assert not any(e.get("atlas key") == PURGE["key"] for e in activity["exchanges"])
    comment = activity["meta"]["comment"]
    assert f"{PURGE['key']} (released unchanged as N2, pass-through: fixture - nitrogen is taken from and returned to the air test: the purge nitrogen" in comment


def test_without_the_override_the_purge_is_a_gap(library: Path, tmp_path: Path) -> None:
    """The gap the override closes (ADR 0054: a disposal of a consumable has no treatment entry)."""
    _nitrogen_pass_through(library)
    _add(library, PURGE)
    report = _build(library, tmp_path / "out")
    assert [g["key"] for g in report.gaps] == [PURGE["key"]]


@pytest.mark.parametrize(
    ("pass_through", "exchange", "message"),
    [
        (True, {**PURGE, "key": "feed:N2", "type": "input"}, "it applies only to an output released unchanged"),
        (False, PURGE, "which is not an entry of lci/mappings.yaml pass_through"),
        (True, {**PURGE, "composition": {"fractions": {"N2": 0.9, "CO2": 0.1}}}, "its stated composition also has CO2"),
        (True, {**PURGE, "key": "product:VENT"}, "states no composition of N2 and is not a consumable's own disposal"),
    ],
    ids=["input", "no-entry", "mixture", "vent-without-composition"],
)
def test_a_pass_through_override_that_cannot_apply_fails(library: Path, tmp_path: Path, pass_through: bool, exchange: dict, message: str) -> None:
    if pass_through:
        _nitrogen_pass_through(library)
    _add(library, exchange)
    _overrides(library, {exchange["key"]: {"pass_through": "N2", "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert any(exchange["key"] in e and message in e for e in report.errors), report.errors
    assert not (tmp_path / "out" / "lci").exists()


def test_a_pure_stated_composition_is_accepted(library: Path, tmp_path: Path) -> None:
    _nitrogen_pass_through(library)
    _add(library, {**PURGE, "composition": {"fractions": {"N2": 1.0, "O2": 0.0}}})
    _overrides(library, {PURGE["key"]: {"pass_through": "N2", "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []


# --- internal -----------------------------------------------------------------------------------

BOILER = {"key": "consumable:own-boiler-heat", "title": "Heat of the plant's own boiler", "type": "input", "amount": 5.0, "unit": "kWh"}


def test_an_internal_flow_is_not_exported(library: Path, tmp_path: Path) -> None:
    _add(library, BOILER)
    _overrides(library, {BOILER["key"]: {"internal": {"counted_by": ["emission:H2", "feed:POWER"]}, "source": "test: the boiler's fuel and stack are counted"}})
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    activity = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")[H2]
    assert not any(e.get("atlas key") == BOILER["key"] for e in activity["exchanges"])
    assert f"{BOILER['key']} (internal to the plant, its burden counted by emission:H2, feed:POWER: test: the boiler" in activity["meta"]["comment"]


@pytest.mark.parametrize(
    ("counted_by", "message"),
    [
        (["emission:CO2"], "is counted by emission:CO2, which dataset"),
        ([BOILER["key"]], "names the exchange itself in counted_by"),
        (["consumable:zero-heat"], "whose amount is 0: it counts nothing"),
        (["consumable:other-boiler-heat"], "which is itself not exported"),
    ],
    ids=["missing", "itself", "zero", "circular"],
)
def test_an_internal_override_that_cannot_apply_fails(library: Path, tmp_path: Path, counted_by: list, message: str) -> None:
    other = {**BOILER, "key": "consumable:other-boiler-heat"}
    _add(library, BOILER, other, {**BOILER, "key": "consumable:zero-heat", "amount": 0.0})
    _overrides(library, {BOILER["key"]: {"internal": {"counted_by": counted_by}, "source": "test"},
                         other["key"]: {"internal": {"counted_by": [BOILER["key"]]}, "source": "test"}})
    report = _build(library, tmp_path / "out")
    assert any(BOILER["key"] in e and message in e for e in report.errors), report.errors


# --- schema ---------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "override",
    [
        {"pass_through": "N2"},  # no source
        {"pass_through": "N2", "use": "nitrogen", "source": "test"},
        {"internal": {"counted_by": ["emission:H2"]}},  # no source
        {"internal": {"counted_by": []}, "source": "test"},
        {"internal": {"counted_by": ["emission:H2"]}, "pass_through": "N2", "source": "test"},
        {"internal": {"counted_by": ["emission:H2"]}, "biosphere": "H2", "source": "test"},
    ],
    ids=["pass-through-no-source", "pass-through-and-use", "internal-no-source", "internal-empty", "internal-and-pass-through", "internal-and-biosphere"],
)
def test_an_invalid_override_is_a_schema_error(library: Path, tmp_path: Path, override: dict) -> None:
    _nitrogen_pass_through(library)
    _add(library, PURGE, BOILER)
    _overrides(library, {PURGE["key"]: override})
    report = _build(library, tmp_path / "out")
    assert any(OVERRIDES in e.replace(chr(92), "/") for e in report.errors), report.errors


# --- emission proxies -----------------------------------------------------------------------------

FLARE = {
    "name": "flaring of a fixture gas, per kWh (Atlas emission proxy)", "reference_product": "fixture gas, flared", "unit": "kilowatt hour", "location": "GLO",
    "emissions": [{"flow": CO2_BIOGENIC, "amount": 0.3, "source": "fixture: synthetic combustion CO2"}],
    "source": "fixture",
}


def _flare(library: Path, proxy: dict) -> None:
    def change(m: dict) -> None:
        m["technosphere"]["fixture-flare"] = {"proxy": "fixture-flare", "source": "fixture: the flare"}
        m.setdefault("proxies", {})["fixture-flare"] = proxy

    _edit(library / "lci" / "mappings.yaml", change)
    _add(library, {"key": "consumable:flare", "title": "Gas flared", "type": "input", "amount": 4.0, "unit": "kWh"})
    _overrides(library, {"consumable:flare": {"use": "fixture-flare", "source": "test"}})


def test_an_emission_proxy_is_exported_with_its_elementary_flows(library: Path, tmp_path: Path) -> None:
    _flare(library, FLARE)
    report = _build(library, tmp_path / "out")
    assert report.errors == [] and report.gaps == []
    activities = _activities(tmp_path / "out" / "lci" / f"{DB}.xlsx")
    proxy = activities["proxy:fixture-flare"]
    co2 = _exchange(proxy, "emission:Carbon dioxide, non-fossil")
    assert co2["type"] == "biosphere" and co2["amount"] == pytest.approx(0.3) and co2["categories"] == "air"
    assert co2["atlas flow uuid"] == CO2_BIOGENIC["uuid"] and co2["unit"] == "kilogram"
    assert [e["type"] for e in proxy["exchanges"]] == ["production", "biosphere"]  # no inputs
    comment = proxy["meta"]["comment"]
    assert comment.startswith("Atlas emission proxy (lci/mappings.yaml, ADR 0056)")
    assert "Inputs: none" in comment and "Emissions: Carbon dioxide, non-fossil (air) 0.3 kilogram: fixture: synthetic combustion CO2" in comment
    linked = _exchange(activities[H2], "consumable:flare")
    assert linked["name"] == FLARE["name"] and linked["database"] == DB


def test_an_emission_proxy_is_not_an_estimate_proxy() -> None:
    data = yaml.safe_load((LIBRARY / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    data["proxies"] = {"bad": {**FLARE, "basis": "mass", "chemical": "hydrogen"}}
    with pytest.raises(build_lci.BuildError, match=re.escape("has no emissions of its own (ADR 0056)")):
        _load(data)


def _load(data: dict) -> dict:
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "mappings.yaml"
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        return build_lci.load_mappings(path)


@pytest.mark.parametrize("proxy", [{k: v for k, v in FLARE.items() if k != "emissions"}, {**FLARE, "emissions": []}], ids=["neither", "empty"])
def test_a_proxy_needs_inputs_or_emissions(proxy: dict) -> None:
    data = yaml.safe_load((LIBRARY / "lci" / "mappings.yaml").read_text(encoding="utf-8"))
    data["proxies"] = {"bad": proxy}
    with pytest.raises(build_lci.BuildError):
        _load(data)
