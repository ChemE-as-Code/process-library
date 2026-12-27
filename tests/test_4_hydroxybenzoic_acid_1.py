"""4-hydroxybenzoic-acid-1 (issue #1597): the facts this design brief must keep.

It is a brief, not a plant: no plant.yaml, process/ or lca/, no coverage tier, and the numbers its
texts quote are those scripts/stoichiometry.py prints.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
import yaml

KIT = Path(__file__).resolve().parents[1]
PROC = KIT / "processes" / "4-hydroxybenzoic-acid-1"
MANIFEST = yaml.safe_load((PROC / "process.yaml").read_text(encoding="utf-8"))
README = (PROC / "README.md").read_text(encoding="utf-8")
DESIGN = (PROC / "DESIGN.md").read_text(encoding="utf-8")


def test_it_is_a_brief_and_says_so() -> None:
    for name in ("plant.yaml", "process", "lca"):
        assert not (PROC / name).exists(), name
    assert MANIFEST["maturity"] == "concept"
    assert MANIFEST["validation"]["status"] == "unreviewed"
    assert "without a flowsheet" in MANIFEST["validation"]["notes"]
    assert MANIFEST["lca"]["source"] == "none"
    assert MANIFEST["publication"] == {"status": "public", "license": "CC-BY-4.0"}
    main = [f for f in MANIFEST["chemistry"]["outputs"] if f["role"] == "main-product"]
    assert len(main) == 1 and "inventory_key" not in main[0]
    assert main[0]["note"].startswith("product:4-hydroxybenzoic-acid-1")


def test_no_coverage_tier_is_credited() -> None:
    coverage = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))
    entry = next(e for e in coverage["entries"] if e["id"] == "4-hydroxybenzoic-acid")
    assert "rank" not in entry and entry["covered_by"] == []
    assert entry["chemical"] == "4-hydroxybenzoic-acid"
    assert entry["volume"]["source"] in coverage["sources"]


def test_the_registry_holds_the_product() -> None:
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    acid = next(c for c in registry["chemicals"] if c["slug"] == "4-hydroxybenzoic-acid")
    assert acid["cas"] == "99-96-7" and acid["inchikey"] == "FJKROLUGYXJWQN-UHFFFAOYSA-N"
    assert acid["formula"] == "C7H6O3"
    slugs = {c["slug"] for c in registry["chemicals"]}
    for flow in [f for key in ("inputs", "outputs", "utilities") for f in MANIFEST["chemistry"][key]]:
        assert flow["chemical"].split("/")[0] in slugs, flow


def test_the_process_is_in_the_issue_forms() -> None:
    for form in sorted((KIT / ".github" / "ISSUE_TEMPLATE").glob("[1-4]-*.yml")):
        assert '- "4-hydroxybenzoic-acid-1"' in form.read_text(encoding="utf-8"), form.name


@pytest.fixture(scope="module")
def printed() -> str:
    script = PROC / "scripts" / "stoichiometry.py"
    return subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True, check=True).stdout


@pytest.mark.parametrize(
    ("line", "quoted"),
    [
        ("All reactions close on every element.", "closes on C, H, O, K, S and Cl"),
        ("converted 63.5 %, yield on converted 93.1 %, on charged 59.1 %", "63.5 %\nconverted, 93.1 % yield on converted and 59.1 % on charged"),
        ("phenol 681.4, CO2 318.6", "681.4 kg of phenol and 318.6 kg of CO2"),
        ("in   phenol 705.5, KOH 687.3, CO2 329.2, HCl 468.9", "| 705.5 | 709.0 |"),
        ("KCl 913.2", "| 913.2 | 977.2 |"),
        ("phenol charged to the neutraliser 1152.8", "1152.8 kg of phenol per t passes the"),
        ("returned by the gas loop 421.1, by extraction 26.3", "421.1 condensed from the gas loop and 26.3 extracted"),
        ("without the extraction the phenol need is 731.8", "phenol need would be 731.8 kg/t"),
        ("from 50 wt% KOH 908", "about 908 kg of water per t"),
        ("KCl 19.6 g/100 g water", "**19.6 g KCl per 100 g of water**"),
        ("H2SO4 631, K2SO4 1067 kg/t", "631 kg of H2SO4 and 1067 kg of K2SO4"),
        ("potassium 1.031, aromatic rings 1.012", "1.031 and 1.012 of what entered"),
        ("dipotassium share of the salts 89 %", "89 mol% the dipotassium salt"),
        ("isolated HBA 53.0 %", "54.1 % of the phenolate charged is in them"),
        ("salicylic acid 1040, KOH 845, KCl 1123", "1040 kg of salicylic acid, 845 kg of KOH and still makes 1123 kg of KCl"),
        ("KOH/p-cresol 3.85 mol/mol", "3.85 mol KOH/mol"),
        ("8 h cycle 20 m3; phenolate 2024 kg/h", "about **20 m3**"),
        ("methyl: 152.15 g/mol, HBA 908, methanol 211, water 118", "| methyl (E 218) | 152.15 | 908 | 211 methanol | 118 |"),
        ("benzyl: 228.25 g/mol, HBA 605, benzyl alcohol 474, water 79", "| benzyl | 228.25 | 605 | 474 benzyl alcohol | 79 |"),
    ],
)
def test_the_quoted_numbers_are_the_scripts(printed: str, line: str, quoted: str) -> None:
    assert line in printed
    assert quoted in DESIGN


def test_the_readme_quotes_the_same_balance() -> None:
    for number in ("706 kg of fresh phenol", "687 kg of KOH", "329 kg of CO2", "469 kg of HCl",
                   "913 kg of potassium chloride", "681 kg of phenol and 319 kg of CO2"):  # fmt: skip
        assert number in README, number
