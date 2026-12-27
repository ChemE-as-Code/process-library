"""4-hydroxybenzoic-acid-1 (issue #1597): the facts this design brief must keep.

It is a brief, not a plant: no plant.yaml, process/ or lca/, no coverage tier, and the numbers its
texts quote are those scripts/stoichiometry.py prints.
"""

from __future__ import annotations

import re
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
COVERAGE = (KIT / "coverage.yaml").read_text(encoding="utf-8")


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


def test_the_registry_holds_the_product_and_the_five_parabens() -> None:
    registry = yaml.safe_load((KIT / "chemicals" / "chemicals.yaml").read_text(encoding="utf-8"))
    acid = next(c for c in registry["chemicals"] if c["slug"] == "4-hydroxybenzoic-acid")
    assert acid["cas"] == "99-96-7" and acid["inchikey"] == "FJKROLUGYXJWQN-UHFFFAOYSA-N"
    assert acid["formula"] == "C7H6O3"
    slugs = {c["slug"] for c in registry["chemicals"]}
    esters = {"methylparaben": ("99-76-3", "C8H8O3"), "ethylparaben": ("120-47-8", "C9H10O3"),
              "propylparaben": ("94-13-3", "C10H12O3"), "butylparaben": ("94-26-8", "C11H14O3"),
              "benzylparaben": ("94-18-8", "C14H12O3")}  # fmt: skip
    for slug, (cas, formula) in esters.items():
        ester = next(c for c in registry["chemicals"] if c["slug"] == slug)
        assert (ester["cas"], ester["formula"]) == (cas, formula), slug
        assert slug in DESIGN and slug in COVERAGE
    sulfate = next(c for c in registry["chemicals"] if c["slug"] == "potassium-sulfate")
    assert sulfate["cas"] == "7778-80-5" and sulfate["formula"] == "K2O4S"
    assert "`potassium-sulfate`" in DESIGN  # the sulfuric-acid variant of D-006 names it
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
        ("the patent's own reading, phenol counted as unconverted phenolate: converted 63.5 %, yield on that 93.1 %",
         "the patent's own wording for them is 63.5 %\nconverted at a 93.1 % yield"),
        ("phenolate converted at least 95.6 %, isolated yield 59.1 % of the phenolate charged",
         "59.1 % of the\ncharge isolated as acid, and 97.6 % of the phenolate converted"),
        ("phenolate converted 97.6 % on this balance (the weights alone give at least 95.6 %",
         "its own conversions are therefore 97.6 % and 92.1 %"),
        ("unreacted 38.9 kg/t, which acidifies back to phenol", "38.9\nand 137.7 kg/t of phenolate left unreacted"),
        ("phenolate converted 92.1 % on this balance (the weights alone give at least 90.2 %",
         "The sensitivity line converts 92.1 %"),
        ("US 3,187,037, stirred autoclave: the patent's own reading", "55 to 59 % of the phenolate charged is isolated as acid"),
        ("by the stoichiometry, from the weights alone: phenolate converted at least 90.2 %",
         "**at least** 95.6 % in S2 and 90.2 % in S3"),
        ("phenol per dipotassium salt 0.96 mol/mol", "0.96 mol per mol of dipotassium"),
        ("phenol 681.4, CO2 318.6", "681.4 kg of phenol and 318.6 kg of CO2"),
        ("in   phenol 705.5, KOH 687.3, CO2 329.2, HCl 468.9; total 2190.9", "| Total in | 2190.9 | 2275.4 |"),
        ("HCl excess 22.3", "| Hydrochloric acid, unreacted excess, in the brine | 22.3 | 23.9 |"),
        ("out  HBA 1000.0", "| Total out | 2190.9 | 2275.4 |"),
        ("the stoichiometric acid is 446.6 kg/t", "447 kg/t at the patents' pH against the 469 kg/t"),
        ("0.132 mol/L of free HCl in the liquor, pH 0.9", "which is pH 0.9 [calculated]"),
        ("0.0434 mol/L at pKa1 4.582, pH 3.0", "6 g/L of HBA at pK1 4.582 [S10] gives pH 3.0"),
        ("in   phenol 705.5, KOH 687.3, CO2 329.2, HCl 468.9", "| 705.5 | 709.0 |"),
        ("KCl 913.2", "| 913.2 | 977.2 |"),
        ("phenol charged to the neutraliser 1152.8", "1152.8 kg of phenol per t passes the"),
        ("returned by the gas loop 421.1, recovered from the acidified mother liquor 26.3 of the 27.7",
         "421.1 condensed from the gas loop and 26.3 recovered from the\nacidified mother liquor"),
        ("the acidification frees from the unreacted phenolate", "27.7 kg/t of free phenol [calculated]"),
        ("without that recovery the phenol need is 731.8", "Without that recovery the phenol need would be 731.8 kg/t"),
        ("from 50 wt% KOH 908", "about 908 kg of water per t"),
        ("KCl 19.6 g/100 g water", "**19.6 g KCl per 100 g of water**"),
        ("H2SO4 631, K2SO4 1067 kg/t", "631 kg of H2SO4 (the same 5 % excess) and 1067 kg of\n`potassium-sulfate`"),
        ("potassium 1.031, aromatic rings 1.012", "1.031 and 1.012 of what entered"),
        ("dipotassium share of the salts 89 %", "89 mol% the dipotassium salt"),
        ("HBA salts 54.1 %", "54.1 % of the phenolate charged is in them"),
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


def test_the_phenol_recovery_follows_the_acidification() -> None:
    """D-005 credits the phenol the acidification frees, so D-007 must recover it after step 4."""
    train = DESIGN.split("### D-007")[1].split("### D-008")[0]
    numbered = re.split(r"^(\d)\. ", train, flags=re.MULTILINE)[1:]
    steps = {int(n): body for n, body in zip(numbered[::2], numbered[1::2])}
    assert "Acidification" in steps[4] and "Phenol recovery from the acidified mother liquor" in steps[6]
    assert "the balance credits this step with no phenol" in steps[2]
    assert "26.3 kg/t back to the neutraliser and 1.4 kg/t out with" in train
    assert "0.35 %" in DESIGN.split("### D-008")[1] and "4-hydroxyisophthalic" not in DESIGN.split("at most 0.35 %")[0][-400:]
    note = next(f["note"] for f in MANIFEST["chemistry"]["outputs"] if f["chemical"] == "salicylic-acid")
    assert "free 4-hydroxybenzoic acid plus salicylic acid in E 218 and E 214 to 0.35 % together" in note


def test_the_readme_quotes_the_same_balance() -> None:
    for number in ("706 kg of fresh phenol", "687 kg of KOH", "329 kg of CO2", "469 kg of HCl",
                   "the stoichiometric 447 kg plus an assumed 5 % excess", "913 kg of potassium chloride",
                   "22 kg of unreacted acid", "total 2191 kg", "681 kg of phenol and 319 kg of CO2",
                   "at least 90 to 96 %", "92 to 98 %", "55 to 59 %"):  # fmt: skip
        assert number in README, number
