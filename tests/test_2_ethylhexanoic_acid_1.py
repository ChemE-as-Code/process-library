"""2-ethylhexanoic-acid-1 (issue #1580): the facts this design brief must keep.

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
PROC = KIT / "processes" / "2-ethylhexanoic-acid-1"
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
    main = [f for f in MANIFEST["chemistry"]["outputs"] if f["role"] == "main-product"]
    assert len(main) == 1 and "inventory_key" not in main[0]
    assert main[0]["note"].startswith("product:2-ethylhexanoic-acid-1")


def test_no_coverage_tier_is_credited() -> None:
    entries = yaml.safe_load((KIT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in entries if e["id"] == "2-ethylhexanoic-acid")
    assert "rank" not in entry and entry["covered_by"] == []


@pytest.fixture(scope="module")
def printed() -> str:
    script = PROC / "scripts" / "stoichiometry.py"
    return subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True, check=True).stdout


@pytest.mark.parametrize(
    ("line", "quoted"),
    [
        ("n-butanal         in  1.0000", "1.0000"),
        ("hydrogen          in  0.0140", "0.0140"),
        ("oxygen            in  0.1109", "0.1109"),
        ("water             out 0.1249", "0.1249"),
        ("2-ethylhexanol    in  0.9030", "0.903 kg 2-ethylhexanol"),
        ("sodium hydroxide  in  0.2773", "0.277 kg NaOH"),
        ("sulfuric acid     in  0.3400", "0.340 kg H2SO4"),
        ("sodium sulfate    out 0.4924", "0.492 kg sodium sulfate"),
        ("overall yield on n-butanal 93.3 %", "93.3 % on n-butanal"),
        ("n-butanal 1.072 kg/kg acid, as the 98.7 wt% grade 1.086", "1.072 kg per kg of acid (1.086 kg"),
        ("above theory, 0.129 kg/kg", "0.129 kg of oxygen"),
        ("31 % of the stoichiometric need", "31 % of the stoichiometric need"),
        ("stays: 0.10 wt%", "0.10 wt% in the acid"),
        ("charged 46 %, on sodium hydroxide 66 %", "46 % on alcohol charged and 66 % on NaOH"),
        ("-68.7 kJ/mol acid  0.48 MJ/kg  0.50 MW", "| -68.7 | 0.48 | 0.50 |"),
        ("-87.2 kJ/mol acid  0.60 MJ/kg  0.63 MW", "| -87.2 | 0.60 | 0.63 |"),
        ("-286.6 kJ/mol acid  1.99 MJ/kg  2.07 MW", "| -286.6 | 1.99 | 2.07 |"),
    ],
)
def test_the_quoted_numbers_are_the_scripts(printed: str, line: str, quoted: str) -> None:
    assert line in printed
    assert quoted in DESIGN


def test_the_readme_quotes_the_same_minimum() -> None:
    for number in ("1.000 kg n-butanal", "0.014 kg hydrogen", "0.111 kg oxygen", "0.125 kg of water"):
        assert number in README, number
