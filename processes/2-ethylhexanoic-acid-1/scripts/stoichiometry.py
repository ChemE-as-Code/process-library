# check-script: DESIGN.md D-002, D-006, D-007 (stoichiometric bounds, illustrative chain, reaction heat)
"""Stoichiometric bounds of 2-ethylhexanoic acid from n-butanal and from 2-ethylhexanol.

A check script (library ADR 0069) for a design brief without a flowsheet: standard library only.
It stops with an error when a reaction does not close on mass, C, H, O, Na or S.

    cheme run scripts/stoichiometry.py      (or: python3 scripts/stoichiometry.py)
"""

from __future__ import annotations

# IUPAC abridged standard atomic weights, g/mol
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "Na": 22.990, "S": 32.06}
ATOMS = {
    "n-butanal": {"C": 4, "H": 8, "O": 1},
    "2-ethylhexenal": {"C": 8, "H": 14, "O": 1},
    "2-ethylhexanal": {"C": 8, "H": 16, "O": 1},
    "2-ethylhexanol": {"C": 8, "H": 18, "O": 1},
    "acid": {"C": 8, "H": 16, "O": 2},
    "hydrogen": {"H": 2},
    "oxygen": {"O": 2},
    "water": {"H": 2, "O": 1},
    "sodium hydroxide": {"Na": 1, "O": 1, "H": 1},
    "sulfuric acid": {"H": 2, "S": 1, "O": 4},
    "sodium sulfate": {"Na": 2, "S": 1, "O": 4},
}
MW = {name: sum(AW[e] * n for e, n in atoms.items()) for name, atoms in ATOMS.items()}

# Per mol of acid; negative = consumed
ALDOL = {"n-butanal": -2, "2-ethylhexenal": 1, "water": 1}
HYDROGENATION = {"2-ethylhexenal": -1, "hydrogen": -1, "2-ethylhexanal": 1}
OXIDATION = {"2-ethylhexanal": -1, "oxygen": -0.5, "acid": 1}
FUSION = {"2-ethylhexanol": -1, "sodium hydroxide": -1, "sulfuric acid": -0.5,
          "acid": 1, "sodium sulfate": 0.5, "hydrogen": 2}  # fmt: skip

# Liquid formation enthalpies at 298.15 K, kJ/mol (chemicals 1.5.2: CRC; 2-ethylhexenal WebBook;
# water ATcT)
DHF = {"n-butanal": -239.2, "2-ethylhexenal": -261.3, "2-ethylhexanal": -348.5, "acid": -635.1,
       "water": -285.825, "hydrogen": 0.0, "oxygen": 0.0}  # fmt: skip

ACID_KG_H = 3750.0  # D-004


def closes(name: str, reaction: dict[str, float]) -> None:
    for element in AW:
        net = sum(n * ATOMS[s].get(element, 0) for s, n in reaction.items())
        if abs(net) > 1e-9:
            raise SystemExit(f"{name}: {element} does not close ({net:+g})")
    mass = sum(n * MW[s] for s, n in reaction.items())
    if abs(mass) > 1e-9:
        raise SystemExit(f"{name}: mass does not close ({mass:+g} g)")


def add(*reactions: dict[str, float]) -> dict[str, float]:
    total: dict[str, float] = {}
    for reaction in reactions:
        for species, n in reaction.items():
            total[species] = total.get(species, 0) + n
    return {s: n for s, n in total.items() if n}


def per_kg_acid(title: str, reaction: dict[str, float]) -> None:
    print(title)
    for species, n in reaction.items():
        if species != "acid":
            print(f"  {species:17s} {'in ' if n < 0 else 'out'} {abs(n) * MW[species] / MW['acid']:.4f} kg/kg acid")


def main() -> None:
    overall = add(ALDOL, HYDROGENATION, OXIDATION)
    for name, reaction in {"aldol": ALDOL, "hydrogenation": HYDROGENATION, "oxidation": OXIDATION,
                           "overall": overall, "alkali fusion": FUSION}.items():  # fmt: skip
        closes(name, reaction)
    print("All reactions close on mass and on every element.")
    print("Molar masses, g/mol: " + ", ".join(f"{s} {m:.3f}" for s, m in MW.items()))
    per_kg_acid("\nRoute (a), theoretical minimum from n-butanal", overall)
    per_kg_acid("\nRoute (b), theoretical minimum from 2-ethylhexanol", FUSION)

    print("\nElements of route (a), g per mol of acid")
    for element in ("C", "H", "O"):
        fed = sum(-n * ATOMS[s].get(element, 0) * AW[element] for s, n in overall.items() if n < 0)
        made = sum(n * ATOMS[s].get(element, 0) * AW[element] for s, n in overall.items() if n > 0)
        print(f"  {element}  in {fed:.3f}  out {made:.3f}")

    # Illustrative chain: three separate sources, not one operating point (D-007)
    aldol = 0.979  # 2-ethylhexanol-1 D-005, ASSUMED there
    hydrogenation = 0.999 * 0.994  # US 5,756,856, Example 1: conversion x selectivity
    oxidation = 0.96  # US 5,504,229, example, read as the molar yield
    total = aldol * hydrogenation * oxidation
    butanal = 1 / total
    o2_ratio = (1.79 / MW["oxygen"]) / (12.82 / MW["2-ethylhexanal"])  # US 5,504,229, kg/h fed
    print("\nIllustrative chain")
    print(f"  overall yield on n-butanal {100 * total:.1f} %")
    print(f"  n-butanal {butanal:.3f} kg/kg acid, as the 98.7 wt% grade {butanal / 0.987:.3f} kg/kg")
    print(f"  oxygen fed {o2_ratio:.3f} mol/mol aldehyde, {100 * (o2_ratio / 0.5 - 1):.0f} % above theory, "
          f"{o2_ratio * MW['oxygen'] / MW['acid'] / oxidation:.3f} kg/kg acid")  # fmt: skip
    enal = 6190 * 0.96 / MW["2-ethylhexenal"]  # mol/h, US 5,756,856, Example 1
    print(f"  hydrogen vented in US 5,756,856 Example 1: {100 * 330 / 22.414 / enal:.0f} % of the stoichiometric need")
    slip = 0.09 / 95.46 * MW["2-ethylhexanal"] / MW["acid"] / oxidation
    slip *= (MW["2-ethylhexenal"] + AW["O"]) / MW["2-ethylhexenal"]
    print(f"  2-ethylhexenoic acid if all the residual enal is oxidised and stays: {100 * slip:.2f} wt% of the acid")

    # Alkali fusion, US 3,957,838 Example 4, second work-up: 195 g alcohol, 42 g NaOH, 100 g acid
    acid = 100 / MW["acid"]
    print("\nUS 3,957,838, Example 4 (acid 100 g)")
    print(f"  yield on alcohol charged {100 * acid / (195 / MW['2-ethylhexanol']):.0f} %, "
          f"on sodium hydroxide {100 * acid / (42 / MW['sodium hydroxide']):.0f} %")  # fmt: skip

    print(f"\nReaction heat at 298 K, liquid organics, at {ACID_KG_H:.0f} kg/h of acid and theoretical yield")
    for name, reaction in {"aldol": ALDOL, "hydrogenation": HYDROGENATION, "oxidation": OXIDATION}.items():
        heat = sum(n * DHF[s] for s, n in reaction.items())
        print(f"  {name:13s} {heat:7.1f} kJ/mol acid  {-heat / MW['acid']:.2f} MJ/kg  "
              f"{-heat / MW['acid'] * ACID_KG_H / 3600:.2f} MW")  # fmt: skip


if __name__ == "__main__":
    main()
