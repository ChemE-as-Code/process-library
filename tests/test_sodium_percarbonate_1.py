"""sodium-percarbonate-1 (issue #1619): the balance quoted in the design brief is recomputed.

The folder holds no flowsheet, so nothing else checks these figures.
"""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "processes" / "sodium-percarbonate-1"
NA2CO3, H2O2, H2O, NACL, NA, O = 105.988, 34.014, 18.015, 58.440, 22.990, 15.999
SPC = 2 * NA2CO3 + 3 * H2O2


def balance(strength: float, decomposed: float) -> dict[str, float]:
    """kg per tonne of coated product, on the assumptions of DESIGN.md D-005."""
    core, coating, wash, coating_water = 950.0, 50.0, 50.0, 200.0
    spc, soda, salt, stabiliser, moisture = (core * x for x in (0.95, 0.025, 0.01, 0.01, 0.005))
    density = 1180.0  # g/L
    liquor = {"NACL": 200 / density, "NA2CO3": 0.455 * NA2CO3 / density, "H2O2": 0.79 * H2O2 / density}
    liquor["H2O"] = 1 - sum(liquor.values())
    cake_water = (core - moisture) / 9  # 10 wt% of the wet cake
    # water: (per_kg * peroxide) + wash = cake_water + purge * w(H2O)
    # peroxide: peroxide * (1 - decomposed) = in product + purge * w(H2O2)
    per_kg = (1 - strength) / strength + decomposed * H2O / H2O2
    ratio = liquor["H2O2"] / liquor["H2O"]
    peroxide = (spc * 3 * H2O2 / SPC + ratio * (wash - cake_water)) / (1 - decomposed - ratio * per_kg)
    purge = (per_kg * peroxide + wash - cake_water) / liquor["H2O"]
    soda_in = spc * 2 * NA2CO3 / SPC + soda + purge * liquor["NA2CO3"]
    salt_in = salt + purge * liquor["NACL"]
    oxygen = decomposed * peroxide * O / H2O2
    return {
        "peroxide": peroxide, "purge": purge, "soda": soda_in, "salt": salt_in, "oxygen": oxygen,
        "sodium": purge * (liquor["NACL"] * NA / NACL + liquor["NA2CO3"] * 2 * NA / NA2CO3),
        "dried": cake_water - moisture,
        "active_oxygen": spc * 3 * O / SPC / 10,
        "in": peroxide / strength + soda_in + salt_in + stabiliser + wash + coating + coating_water,
        "out": 1000 + purge + oxygen + cake_water - moisture + coating_water,
    }


def test_reference_balance_closes_and_is_the_one_quoted():
    b = balance(0.50, 0.05)
    assert b["in"] == pytest.approx(b["out"], abs=0.05)
    text = (FOLDER / "DESIGN.md").read_text(encoding="utf-8")
    for label, value in (
        ("Soda ash", b["soda"]), ("Sodium chloride", b["salt"]),
        ("Peroxide solution, 50 wt% (317.2 kg H2O2)", b["peroxide"] / 0.5),
    ):
        assert f"| {label} | {value:.1f} |" in text
    for label, value in (
        ("Mother-liquor purge", b["purge"]), ("Water evaporated in the dryer", b["dried"]),
        ("Oxygen from decomposition", b["oxygen"]),
    ):
        assert f"| {label} | {value:.1f} |" in text
    assert b["peroxide"] == pytest.approx(317.2, abs=0.05)
    assert "13.8 wt%" in text and b["active_oxygen"] == pytest.approx(13.8, abs=0.05)
    # LVIC-S BREF Table 7.85 ranges, kg/t
    assert 573 <= b["soda"] <= 720 and 310 <= b["peroxide"] <= 485 and 29 <= b["salt"] <= 150


@pytest.mark.parametrize(("label", "strength", "decomposed"), [
    ("40 wt% peroxide", 0.40, 0.05), ("70 wt% peroxide", 0.70, 0.05),
    ("50 wt%, 15 % decomposed", 0.50, 0.15),
])
def test_sensitivity_rows(label, strength, decomposed):
    b = balance(strength, decomposed)
    row = " | ".join(f"{b[k]:.0f}" for k in ("peroxide", "purge", "salt", "sodium"))
    assert f"| {label} | {row} |" in (FOLDER / "DESIGN.md").read_text(encoding="utf-8")


def test_it_stays_a_brief_without_a_tier_claim():
    manifest = yaml.safe_load((FOLDER / "process.yaml").read_text(encoding="utf-8"))
    assert manifest["maturity"] == "concept"
    assert manifest["validation"]["status"] == "unreviewed"
    assert manifest["lca"] == {"source": "none"}
    assert not (FOLDER / "plant.yaml").exists() and not (FOLDER / "lca").exists()
    entries = yaml.safe_load((ROOT / "coverage.yaml").read_text(encoding="utf-8"))["entries"]
    entry = next(e for e in entries if e["id"] == "sodium-percarbonate")
    assert "rank" not in entry and not entry.get("covered_by")
