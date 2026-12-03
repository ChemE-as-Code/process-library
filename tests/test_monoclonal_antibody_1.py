"""monoclonal-antibody-1 (#572): the folder's stated numbers against its own files.

Fast, without core: scripts/balance.py is plain Python and repeats what propagate does
(DESIGN.md D-006), so the statements the folder makes in DESIGN.md, process.yaml, README.md and
the comments can be checked against it and against the flowsheet propagate wrote:

- the script's boundary feeds are the values the flowsheet cites (the balance-output contract,
  library ADR 0027) and its drug substance agrees with propagate's;
- the step yields multiply out to the overall yield and the annual output the two sources give
  (SRC-1: 62 % and 123 kg per 60 batches);
- the conversions of process/reactions.yaml are the ones the script runs, and the two protein
  syntheses conserve mass (their lumps carry no formula, DESIGN.md L-5);
- the buffer volumes follow the column volumes and cycles the equipment list states;
- the recipe's batch closes the flowsheet's product rate at 60 batches in 8040 h;
- the entry is public with CC-BY-4.0 and its chemicals are in the registry.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROCESS = KIT / "processes" / "monoclonal-antibody-1"


def _balance():
    spec = importlib.util.spec_from_file_location(
        "mab_balance", PROCESS / "scripts" / "balance.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def solved():
    b = _balance()
    cul = b.culture()
    dsp = b.downstream(cul["broth"])
    return b, cul, dsp


def _yaml(rel: str) -> dict:
    return yaml.safe_load((PROCESS / rel).read_text(encoding="utf-8"))


def _text(rel: str) -> str:
    return " ".join((PROCESS / rel).read_text(encoding="utf-8").split())


def _streams() -> dict:
    return {s["id"]: s for s in _yaml("process/flowsheet.yaml")["streams"]}


def _value(stream: dict, quantity: str) -> float:
    return stream["state"]["design"][quantity]["value"]


def test_titre_and_overall_yield_are_the_source_s(solved):
    """SRC-1: a harvest titre of 6.6 g/L and an overall process yield of 62 % for this route."""
    b, cul, dsp = solved
    assert cul["broth"]["MAB"] / b.V_PROD * 1000 == pytest.approx(6.6, abs=0.01)
    overall = dsp["streams"]["ds"]["MAB"] / cul["broth"]["MAB"]
    assert overall == pytest.approx(0.62, abs=0.005)
    # the product of the nine step yields is the overall yield: nothing else loses antibody
    product = 1.0
    for y in b.Y.values():
        product *= y
    assert product == pytest.approx(overall, rel=1e-9)


def test_annual_output_matches_the_source(solved):
    """SRC-1 Table 2: 123 kg per 60 batches for the CHROM route at 6.6 g/L."""
    b, cul, dsp = solved
    per_batch = dsp["streams"]["ds"]["MAB"]
    assert per_batch == pytest.approx(2.047, abs=0.005)
    assert per_batch * b.BATCHES == pytest.approx(123.0, abs=1.0)


def test_flowsheet_product_is_the_script_s(solved):
    """The flowsheet's drug substance (propagate) is the script's year average."""
    b, cul, dsp = solved
    assert _value(_streams()["S57"], "flow") == pytest.approx(
        b.year(dsp["streams"]["ds"]), rel=1e-4
    )


def test_boundary_feeds_are_the_script_s(solved):
    """Every feed the flowsheet cites from the script (the balance-output contract)."""
    b, cul, dsp = solved
    q = b.duties(cul, dsp)
    cited = b.balance_output(cul, dsp, q)
    streams = _streams()
    assert len(cited) == 20
    for sid, values in cited.items():
        if "flow" in values:
            assert _value(streams[sid], "flow") == pytest.approx(values["flow"], rel=1e-5)
        if "duty" in values:
            assert _value(streams[sid], "duty") == pytest.approx(values["duty"], rel=1e-5)


def test_reactions_declare_the_conversions_the_script_runs(solved):
    """process/reactions.yaml and scripts/balance.py state the same conversions."""
    b, cul, dsp = solved
    declared = {
        r["id"]: r["conversion"]["value"] for r in _yaml("process/reactions.yaml")["reactions"]
    }
    for name, value in b.X.items():
        assert declared[name] == pytest.approx(value)
    for name in ("MABF", "HCPF"):
        assert declared[name] == pytest.approx(cul["conversions"][name], abs=5e-5)


def test_protein_syntheses_conserve_mass(solved):
    """MABF and HCPF use lumps without a formula (L-5): their coefficients must close on mass."""
    b, _, _ = solved
    for name, product in (("MABF", "MAB"), ("HCPF", "HCP")):
        _, stoich = b.REACTIONS[name]
        closure = sum(nu * b.M[c] for c, nu in stoich.items())
        assert abs(closure) < 1e-6 * b.M[product]


def test_buffer_volumes_follow_the_column_volumes(solved):
    """D-007, D-008: 19 CV x 4 cycles on 50 L, 21 CV on 65 L, 10 CV on 10 L, plus the flushes."""
    b, cul, dsp = solved
    expected = 19 * b.PA_CV * b.PA_CYCLES + 21 * b.CX_CV + 10 * b.AX_CV + b.VF_FLUSH
    expected += b.VI_BASE_FRAC * b.PA_ELUTE_CV * b.PA_CV * b.PA_CYCLES
    assert dsp["v_buffer"] == pytest.approx(expected)
    assert dsp["v_buffer"] == pytest.approx(5305.0, abs=1.0)
    # the Protein A column holds the load at SRC-2's binding capacity over its cycles
    assert b.PA_CV * b.PA_DBC * b.PA_CYCLES >= dsp["load_pa_mab"] * 1000


def test_water_for_injection_per_kg_of_antibody(solved):
    """README and DESIGN.md state 6308 kg per batch and 3082 kg per kg of antibody."""
    b, cul, dsp = solved
    wfi = b.wfi_total(cul, dsp)
    assert wfi == pytest.approx(6308.0, abs=5.0)
    assert wfi / dsp["streams"]["ds"]["MAB"] == pytest.approx(3082.0, abs=10.0)


def test_recipe_closes_the_flowsheet_rate():
    """batch = rate x cycle: 48.27 kg every 134 h gives the flowsheet's 0.360201 kg/h."""
    recipe = _yaml("process/recipe.yaml")
    batch = recipe["batch_size"]["value"]
    hours = recipe["hours_per_year"]["value"]
    assert recipe["batch_size"]["stream"] == "S57"
    assert hours == 8040
    assert batch * 60 / hours == pytest.approx(_value(_streams()["S57"], "flow"), rel=2e-4)
    # the production bioreactors are the bottleneck: four units, 536 h each, 134 h per batch
    culture = next(p for p in recipe["unit_procedures"] if p["id"] == "CULTURE")
    assert culture["parallel"] == 4
    assert sum(o["duration"]["value"] for o in culture["operations"]) / 4 == pytest.approx(134.0)


def test_manifest_is_public_and_its_chemicals_are_registered():
    manifest = _yaml("process.yaml")
    assert manifest["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    assert manifest["maturity"] == "concept"
    assert manifest["families"] == ["biopharmaceuticals"]
    registry = {c["slug"] for c in yaml.safe_load(
        (KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))["chemicals"]}
    used = {e["chemical"] for group in manifest["chemistry"].values() for e in group}
    assert used <= registry, sorted(used - registry)
    families = {f["slug"] for f in yaml.safe_load(
        (KIT / "taxonomy" / "families.yaml").read_text(encoding="utf-8"))["families"]}
    assert "biopharmaceuticals" in families


def test_design_md_states_the_limits_and_the_sources():
    text = _text("DESIGN.md")
    for limit in ("L-1", "L-2", "L-3", "L-4", "L-5", "L-6", "L-7", "L-8", "L-9"):
        assert f"**{limit}**" in text
    for src in ("SRC-1", "SRC-2", "SRC-3", "SRC-4", "SRC-5", "SRC-6"):
        assert src in text
    # the entry says, in its own words, that it is not a validated GMP process
    assert "not a validated" in _text("README.md").lower()
