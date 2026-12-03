"""Unit tests of the LCI build's helpers for the Tier 2 utilities (ADR 0044): ``grade_carrier``
(the carrier of a steam product from its registry grade), the skip of an input taken from nature
in ``Linker.resolve``, and the ``--check`` of a utility's ``scripts/write_dataset.py``.

The end-to-end tests in tests/test_utilities.py exercise these through the whole library build;
these pin each behaviour on its own, so that a regression names the helper that broke."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

yaml = pytest.importorskip("yaml")
pytest.importorskip("openpyxl")

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))

import build_lci  # noqa: E402
import registry as reg  # noqa: E402


@pytest.fixture(scope="module")
def registry() -> reg.Registry:
    return reg.load(yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8")))


# --- grade_carrier -----------------------------------------------------------------------------


def test_a_steam_grade_gives_its_pressure_and_temperature(registry: reg.Registry) -> None:
    graded = registry.grade("steam", "mp-11bara")
    assert graded is not None, "chemicals/chemicals.yaml: steam/mp-11bara is the MP steam of utility-steam-ng-boiler"
    carrier = build_lci.grade_carrier("steam", "mp-11bara", graded)
    assert carrier == {
        "kind": "steam",
        "pressure": 11.0,
        "temperature": 184.06,
        "source": "registry grade steam/mp-11bara (chemicals/chemicals.yaml): the dataset's product states no carrier (ADR 0044)",
    }


def test_an_unknown_steam_grade_gives_no_carrier(registry: reg.Registry) -> None:
    # the build looks the grade up in the registry first; an unknown grade is not there
    assert registry.grade("steam", "hp-99bara") is None
    assert build_lci.grade_carrier("steam", "hp-99bara", registry.grade("steam", "hp-99bara")) is None
    assert build_lci.grade_carrier("steam", None, None) is None


@pytest.mark.parametrize(
    "chemical, state, expected",
    [
        # only steam has a carrier from its grade
        ("nitrogen", {"pressure": {"value": 11, "unit": "bara"}}, None),
        (None, {"pressure": {"value": 11, "unit": "bara"}}, None),
        # a pressure in bar(a) is needed: gauge pressure or none at all gives no carrier
        ("steam", {"pressure": {"value": 10, "unit": "barg"}}, None),
        ("steam", {"pressure": {"unit": "bara"}}, None),
        ("steam", {"temperature": {"value": 184.06, "unit": "degC"}}, None),
        ("steam", {}, None),
        # both spellings of bar(a); a temperature only in degC
        ("steam", {"pressure": {"value": 4, "unit": "bar(a)"}}, {"kind": "steam", "pressure": 4.0}),
        ("steam", {"pressure": {"value": 4, "unit": "bara"}, "temperature": {"value": 420, "unit": "K"}}, {"kind": "steam", "pressure": 4.0}),
        ("steam", {"pressure": {"value": 4, "unit": "bara"}, "temperature": {"value": 143.6, "unit": "degC"}}, {"kind": "steam", "pressure": 4.0, "temperature": 143.6}),
    ],
)
def test_grade_carrier_mapping(chemical: str | None, state: dict, expected: dict | None) -> None:
    carrier = build_lci.grade_carrier(chemical, "lp-test", {"slug": "lp-test", "state": state})
    if expected is None:
        assert carrier is None
    else:
        assert carrier is not None
        assert carrier.pop("source").startswith("registry grade steam/lp-test ")
        assert carrier == expected


def test_a_product_stating_its_own_carrier_keeps_it(registry: reg.Registry) -> None:
    # _product_rows: the dataset's own carrier takes precedence over its grade's
    own = {"kind": "steam", "pressure": 41.0, "temperature": 400.0}
    keys = ("product:steam", "product:steam-2")
    process = SimpleNamespace(
        pid="utility-test",
        manifest={"title": "Test boiler"},
        chemicals=dict.fromkeys(keys, "steam"),
        grades=dict.fromkeys(keys, "mp-11bara"),
    )
    dataset = SimpleNamespace(
        path="processes/utility-test/lca/datasets/steam.yaml",
        data={
            "id": "steam",
            "exchanges": [
                {"key": "product:steam", "type": "product", "amount": 1.0, "unit": "kg", "carrier": own},
                {"key": "product:steam-2", "type": "product", "amount": 1.0, "unit": "kg"},
            ],
        },
        shares=dict.fromkeys(keys, 0.5),
        successor=None,
    )
    rows = {row["key"]: row for row in build_lci._product_rows(process, dataset, registry)}
    assert rows["product:steam"]["carrier"] == own
    assert rows["product:steam-2"]["carrier"]["pressure"] == 11.0


# --- an input taken from nature ----------------------------------------------------------------


@pytest.fixture(scope="module")
def linker() -> build_lci.Linker:
    mappings = build_lci.load_mappings(KIT / "lci" / "mappings.yaml")
    return build_lci.Linker(mappings=mappings, db_name="test-db", registry=set())


def _water_input(source: str, **extra) -> dict:
    return {"key": "feed:MU", "title": "Raw-water make-up", "type": "input", "amount": 1.0, "unit": "kg", "source": source, **extra}


# the input's chemical is mapped to electricity (kilowatt hour) so that a linked kg input fails on the unit: a
# visible sign that resolve() went on to link it rather than skip it
PROCESS = SimpleNamespace(pid="utility-test", chemicals={"feed:MU": "electricity"}, grades={})


def test_an_input_taken_from_nature_is_skipped(linker: build_lci.Linker) -> None:
    exchange = _water_input("taken from nature: counted by its resource:* exchanges")
    kind, why = linker.resolve(PROCESS, SimpleNamespace(path="x.yaml"), exchange)
    assert kind == "skip"
    assert why == "feed:MU (taken from nature: counted by its resource:* exchanges)"


@pytest.mark.parametrize(
    "exchange",
    [
        # the same input bought in: linked by its chemical's mapping, never skipped
        _water_input("bought from the site's grid"),
        # "taken from nature" must start the source, as core writes it
        _water_input("a resource taken from nature: counted by its resource:* exchanges"),
        # an explicit link wins over the source
        _water_input("taken from nature: counted by its resource:* exchanges", link={"factor": "electricity"}),
    ],
    ids=["bought", "not-at-start", "linked"],
)
def test_a_normal_input_is_not_skipped(linker: build_lci.Linker, exchange: dict) -> None:
    with pytest.raises(build_lci.BuildError, match="mapped to 'electricity' in kilowatt hour, but the exchange is in kilogram"):
        linker.resolve(PROCESS, SimpleNamespace(path="x.yaml"), exchange)


def test_an_output_taken_from_nature_is_not_skipped(linker: build_lci.Linker) -> None:
    exchange = {**_water_input("taken from nature: counted by its resource:* exchanges"), "type": "output"}
    with pytest.raises(build_lci.BuildError):
        linker.resolve(PROCESS, SimpleNamespace(path="x.yaml"), exchange)


# --- a utility's write_dataset.py --check --------------------------------------------------------


@pytest.fixture
def write_dataset(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """utility-flare's scripts/write_dataset.py on a copy of its process folder in *tmp_path*
    (the flowsheet, materials and reactions it reads, and its committed dataset)."""
    pytest.importorskip("chemeascode.domains.assessment.lca.schemas")
    real = KIT / "processes" / "utility-flare"
    spec = importlib.util.spec_from_file_location("write_dataset_utility_flare_check", real / "scripts" / "write_dataset.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    here = tmp_path / "utility-flare"
    out = here / module.OUT.relative_to(real)
    for path in (real / "process").glob("*.yaml"):
        (here / "process").mkdir(parents=True, exist_ok=True)
        (here / "process" / path.name).write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    out.parent.mkdir(parents=True)
    out.write_text(module.OUT.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(module, "HERE", here)
    monkeypatch.setattr(module, "OUT", out)
    return module


def _check(module, monkeypatch: pytest.MonkeyPatch) -> int:
    monkeypatch.setattr(sys, "argv", ["write_dataset.py", "--check"])
    return module.main()


def test_check_passes_on_the_committed_dataset(write_dataset, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    assert _check(write_dataset, monkeypatch) == 0
    assert "current" in capsys.readouterr().out


def test_check_fails_when_the_dataset_is_stale(write_dataset, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    out = write_dataset.OUT
    text = out.read_text(encoding="utf-8")
    stale = text.replace("version: 0.2.0", "version: 0.1.9", 1)
    assert stale != text
    out.write_text(stale, encoding="utf-8")
    assert _check(write_dataset, monkeypatch) == 1
    assert "out of date" in capsys.readouterr().out
    assert out.read_text(encoding="utf-8") == stale, "--check must write nothing"


def test_check_fails_when_the_dataset_is_missing(write_dataset, monkeypatch: pytest.MonkeyPatch) -> None:
    write_dataset.OUT.unlink()
    assert _check(write_dataset, monkeypatch) == 1
    assert not write_dataset.OUT.exists()
