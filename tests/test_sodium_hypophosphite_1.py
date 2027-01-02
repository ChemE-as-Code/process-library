"""sodium-hypophosphite-1 (issue #1458): the facts this design brief must keep.

It is a brief, not a plant: no plant.yaml, no process/, no lca/, maturity concept, review status
unreviewed, and the manifest says in words that there is no flowsheet and no dataset. The numbers
README.md and DESIGN.md quote are those scripts/p_balance.py prints, the balance closes on the
elements the script claims, and the four engineering issue forms list the folder.
"""

from __future__ import annotations

import re
import runpy
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "sodium-hypophosphite-1"
MANIFEST = yaml.safe_load((PROC / "process.yaml").read_text(encoding="utf-8"))
README = (PROC / "README.md").read_text(encoding="utf-8")
DESIGN = (PROC / "DESIGN.md").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def balance() -> str:
    """The check script's own output, run as CI runs it (from the process folder)."""
    out = subprocess.run(
        [sys.executable, "-I", str(PROC / "scripts" / "p_balance.py")],
        cwd=PROC, capture_output=True, text=True, check=True,
    )
    return out.stdout


def _value(text: str, pattern: str) -> float:
    found = re.search(pattern, text)
    assert found, pattern
    return float(found.group(1))


def test_it_is_a_brief_and_says_so() -> None:
    assert not (PROC / "plant.yaml").exists()
    assert not (PROC / "process").exists()
    assert not (PROC / "lca").exists()
    assert sorted(p.name for p in PROC.iterdir()) == [
        "DESIGN.md", "README.md", "brief-acceptance.json", "process.yaml", "scripts",
    ]
    assert MANIFEST["maturity"] == "concept"
    assert MANIFEST["validation"]["status"] == "unreviewed"
    assert "no flowsheet" in MANIFEST["validation"]["notes"] or "without a flowsheet" in MANIFEST["validation"]["notes"]
    assert MANIFEST["lca"]["source"] == "none"
    assert MANIFEST["publication"] == {"status": "public", "license": "CC-BY-4.0"}


def test_the_main_product_note_names_the_functional_unit_and_the_missing_dataset() -> None:
    products = [f for f in MANIFEST["chemistry"]["outputs"] if f["role"] == "main-product"]
    assert len(products) == 1
    product = products[0]
    assert product["chemical"] == "sodium-hypophosphite-solution"
    assert "inventory_key" not in product
    assert product["note"].startswith("product:sodium-hypophosphite-1")
    assert "no lci dataset" in product["note"].lower()


def test_every_chemical_is_in_the_registry() -> None:
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    slugs = {c["slug"] for c in registry["chemicals"]}
    chemistry = MANIFEST["chemistry"]
    for flow in [*chemistry["inputs"], *chemistry["outputs"], *chemistry["utilities"]]:
        assert flow["chemical"].split("/")[0] in slugs, flow["chemical"]


def test_phosphine_is_named_in_the_text_and_listed_as_an_open_item() -> None:
    """It has no registry slug, so it may not be a flow; it must not be silently dropped."""
    assert not any("phosphine" in f["chemical"] for f in MANIFEST["chemistry"]["outputs"])
    assert "phosphine" in str(MANIFEST).lower()
    assert re.search(r"\|\s*O-2\s*\|.*phosphine", DESIGN)


def test_the_balance_closes_and_reproduces_the_published_numbers(balance: str) -> None:
    for element in ("P", "Na", "Ca", "C", "H", "O"):
        residual = _value(balance, rf"\n  {element}\s+[-+][\d.e+-]+ mol \(([\d.]+) %\)")
        assert residual < 0.1, element
    assert _value(balance, r"mass\s+[-+]([\d.e-]+) g") < 1e-6

    phosphorus = _value(balance, r"White phosphorus: ([\d.]+) kg/kg")
    assert phosphorus == pytest.approx(0.472, abs=5e-4)
    assert _value(balance, r"Caustic soda 100 %: ([\d.]+) kg/kg") == pytest.approx(0.370, abs=5e-4)
    assert _value(balance, r"hydrated lime 100 %: ([\d.]+) kg/kg") == pytest.approx(0.403, abs=5e-4)
    assert _value(balance, r"soda ash: ([\d.]+) g/kg") == pytest.approx(9.6, abs=0.05)
    assert _value(balance, r"Phosphine to the incinerator: ([\d.]+) g/kg") == pytest.approx(98.6, abs=0.05)
    assert _value(balance, r"Hydrogen with it: ([\d.]+) g/kg") == pytest.approx(9.5, abs=0.05)

    for number in ("0.472 kg", "0.370 kg", "0.403 kg", "9.6 g", "98.6 g", "9.5 g"):
        assert number in README, number
    assert "471.8" in DESIGN and "1186.7" in DESIGN and "617.4" in DESIGN


def test_the_sourced_split_is_the_patents_and_the_reconciliation_is_marked(balance: str) -> None:
    assert "US 4,552,737 A" in DESIGN
    assert _value(balance, r"hypophosphite  measured\s+([\d.]+) %") == pytest.approx(61.90, abs=0.01)
    assert _value(balance, r"phosphite      measured\s+([\d.]+) %") == pytest.approx(18.79, abs=0.01)
    assert _value(balance, r"phosphine      measured\s+([\d.]+) %") == pytest.approx(19.25, abs=0.01)
    assert "ASSUMED" in DESIGN and "reconcil" in DESIGN.lower()


def test_the_reconciliation_is_quantified_and_not_called_measurement_error(balance: str) -> None:
    """R8 (phosphine without phosphite) meets the measured split; DESIGN.md quotes what it changes."""
    assert _value(balance, r"With R8 at ([\d.]+) mol") == pytest.approx(0.018, abs=5e-4)
    for name in ("phosphine", "hydrogen"):
        found = re.search(rf"{name} with R8 ([\d.]+) g/kg, in the balance ([\d.]+) g/kg \(([-+][\d.]+) %\)", balance)
        assert found, name
        for number in found.groups():
            assert number in DESIGN, (name, number)
    for text in (DESIGN, balance):
        assert "mass-balance error" not in text
        assert "states no measurement" in text or "not\ncovered by any error" in text


def test_the_spontaneous_ignition_of_phosphine_is_named_with_its_source() -> None:
    hazards = DESIGN.split("## D-008", 1)[1].split("## D-009", 1)[0]
    assert "Phosphine can ignite by itself on contact with air" in hazards
    assert "NIOSH" in hazards
    assert "ignite spontaneously" in README
    assert any("npgd0505" in ref["url"] for ref in MANIFEST["references"])


def test_every_related_issue_of_1458_is_reviewed() -> None:
    overlap = DESIGN.split("## D-000", 1)[1].split("## D-001", 1)[0]
    for number in (1334, 1138, 612, 1167):
        assert re.search(rf"^\| #{number} ", overlap, re.M), number
    assert "not read" not in overlap


def test_the_check_script_declares_itself_and_writes_no_balance_output() -> None:
    source = (PROC / "scripts" / "p_balance.py").read_text(encoding="utf-8")
    assert source.startswith("# check-script:")
    assert "BALANCE_OUTPUT" not in source


def test_the_issue_forms_list_the_folder() -> None:
    for name in ("1-action-item", "2-engineering-hold", "3-technical-query", "4-design-change"):
        text = (KIT / ".github" / "ISSUE_TEMPLATE" / f"{name}.yml").read_text(encoding="utf-8")
        dropdown = re.search(r"\n    id: process\n(.*?)\n  - type:", text, re.S)
        assert dropdown, name
        options = re.findall(r'^        - "([a-z0-9-]+)"$', dropdown.group(1), re.M)
        assert "sodium-hypophosphite-1" in options, name
        at = options.index("sodium-hypophosphite-1")
        assert options[at - 1] < options[at] < options[at + 1], name  # at its alphabetical place


def test_the_brief_claims_no_coverage_or_reference_row() -> None:
    """A brief reaches no coverage tier: it is registered nowhere outside the issue forms."""
    coverage = (KIT / "coverage.yaml").read_text(encoding="utf-8")
    assert "sodium-hypophosphite-1" not in coverage
    assert "sodium-hypophosphite-1" not in (KIT / "REFERENCE.md").read_text(encoding="utf-8")
    assert re.search(r"\|\s*O-10\s*\|", DESIGN)


def test_the_script_runs_as_a_module_too() -> None:
    """``cheme run`` executes the file; make sure importing it has no side effect beyond printing."""
    runpy.run_path(str(PROC / "scripts" / "p_balance.py"), run_name="not-main")
