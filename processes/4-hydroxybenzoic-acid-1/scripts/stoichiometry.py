# check-script: DESIGN.md D-002, D-004 to D-008 (route bounds, patent checks, balance per tonne, brine, esters)
"""Stoichiometry and per-tonne balance of 4-hydroxybenzoic acid (HBA) by the Kolbe-Schmitt route.

A check script (library ADR 0069) for a design brief without a flowsheet: standard library only.
It stops with an error when a reaction or the balance does not close.

    cheme run scripts/stoichiometry.py      (or: python3 scripts/stoichiometry.py)
"""

from __future__ import annotations

from math import log10

# IUPAC 2021 abridged standard atomic weights, g/mol
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "K": 39.098, "S": 32.06, "Cl": 35.45}
ATOMS = {
    "phenol": {"C": 6, "H": 6, "O": 1},
    "KOH": {"K": 1, "O": 1, "H": 1},
    "CO2": {"C": 1, "O": 2},
    "HCl": {"H": 1, "Cl": 1},
    "H2SO4": {"H": 2, "S": 1, "O": 4},
    "O2": {"O": 2},
    "water": {"H": 2, "O": 1},
    "KCl": {"K": 1, "Cl": 1},
    "K2SO4": {"K": 2, "S": 1, "O": 4},
    "phenolate": {"C": 6, "H": 5, "O": 1, "K": 1},
    "K-HBA": {"C": 7, "H": 5, "O": 3, "K": 1},
    "K2-HBA": {"C": 7, "H": 4, "O": 3, "K": 2},
    "HBA": {"C": 7, "H": 6, "O": 3},
    "salicylic": {"C": 7, "H": 6, "O": 3},
    "p-cresol": {"C": 7, "H": 8, "O": 1},
    "methanol": {"C": 1, "H": 4, "O": 1},
    "ethanol": {"C": 2, "H": 6, "O": 1},
    "propanol": {"C": 3, "H": 8, "O": 1},
    "butanol": {"C": 4, "H": 10, "O": 1},
    "benzyl alcohol": {"C": 7, "H": 8, "O": 1},
}
ESTERS = {"methyl": "methanol", "ethyl": "ethanol", "propyl": "propanol", "butyl": "butanol", "benzyl": "benzyl alcohol"}
for ester, alcohol in ESTERS.items():
    ATOMS[ester] = {e: ATOMS["HBA"][e] + ATOMS[alcohol][e] - ATOMS["water"].get(e, 0) for e in ("C", "H", "O")}
MW = {name: sum(AW[e] * n for e, n in atoms.items()) for name, atoms in ATOMS.items()}

# Negative = consumed
REACTIONS = {
    "phenolate formation": {"phenol": -1, "KOH": -1, "phenolate": 1, "water": 1},
    "carboxylation, dipotassium salt": {"phenolate": -2, "CO2": -1, "K2-HBA": 1, "phenol": 1},
    "carboxylation, monopotassium salt": {"phenolate": -1, "CO2": -1, "K-HBA": 1},
    "salt exchange with phenol": {"K2-HBA": -1, "phenol": -1, "K-HBA": 1, "phenolate": 1},
    "acidification, dipotassium salt": {"K2-HBA": -1, "HCl": -2, "HBA": 1, "KCl": 2},
    "acidification with sulfuric acid": {"K2-HBA": -1, "H2SO4": -1, "HBA": 1, "K2SO4": 1},
    "isomerisation, overall": {"salicylic": -1, "KOH": -2, "HCl": -2, "HBA": 1, "water": 2, "KCl": 2},
    "p-cresol oxidation": {"p-cresol": -1, "KOH": -2, "O2": -1.5, "K2-HBA": 1, "water": 3},
    **{f"{e} ester": {"HBA": -1, a: -1, e: 1, "water": 1} for e, a in ESTERS.items()},
}

# Assumptions of the balance (DESIGN.md D-005, D-006)
HBA_IN_LIQUOR = 0.004 * 1500 / 270  # per kg isolated, US 4,814,495 Comparative Example 1
SALICYLIC = 0.002 * 1500 / 270  # per kg isolated HBA, same example
PHENOL_RECOVERY = 0.95  # ASSUMED, as in salicylic-acid-1
ACID_EXCESS = 0.05  # ASSUMED
WATER = 1000 / 270  # kg dissolution water per kg HBA, same example
ACID_STRENGTH = 0.33  # hydrochloric acid of hydrogen-chloride-1
PKA1 = 4.582  # first dissociation of HBA at 25 degC, OECD SIDS


def check_reactions() -> None:
    for name, reaction in REACTIONS.items():
        for element in AW:
            net = sum(n * ATOMS[s].get(element, 0) for s, n in reaction.items())
            if abs(net) > 1e-9:
                raise SystemExit(f"{name}: {element} does not close ({net:+g})")


def per_t(species: str, mol: float) -> float:
    """kg per tonne of HBA for mol of a species per mol of HBA."""
    return 1000 * mol * MW[species] / MW["HBA"]


def example(name: str, phenolate: float, phenol: float, hba: float) -> dict[str, float]:
    """Read one patent example (kg) as mol per mol of isolated HBA.

    Two readings of the same three weights, and they are not the same number:

    * the patent's own, which counts the distilled phenol as phenolate that did not react, so
      that "conversion" is 1 - phenol/phenolate and the "yield" is on that converted part;
    * this brief's, which follows the stoichiometry: the distilled phenol is made by the
      reaction (2 PhOK + CO2 -> K2(HBA) + PhOH), so it measures the dipotassium salt, not an
      unconverted rest. The potassium then balances as 2*(dipotassium) + (monopotassium) +
      (unreacted phenolate) = phenolate charged, which leaves
      unreacted = phenolate - phenol - HBA and makes the real conversion much higher.

    The second reading is a **lower bound** on the conversion, because the three weights say
    nothing about the acid that stays dissolved or goes to salicylic acid: both came from
    phenolate that did react. balance() below adds those two with the assumed losses of D-005
    and prints the conversion they imply, which is the one its own feeds rest on. Every reading
    is printed, so no conversion figure appears without the rule that produced it.
    """
    k, back, acid = phenolate / MW["phenolate"], phenol / MW["phenol"], hba / MW["HBA"]
    gap = k - back - acid  # unreacted phenolate plus the HBA salts that are not isolated
    print(f"{name}: the patent's own reading, phenol counted as unconverted phenolate: "
          f"converted {100 * (1 - back / k):.1f} %, yield on that {100 * acid / (k - back):.1f} %, "
          f"on charged {100 * acid / k:.1f} %")  # fmt: skip
    print(f"  by the stoichiometry, from the weights alone: phenolate converted at least "
          f"{100 * (back + acid) / k:.1f} %, isolated yield {100 * acid / k:.1f} % of the phenolate charged "
          f"and {100 * acid / (back + acid):.1f} % of the phenolate that this bound counts as reacted; the "
          f"distilled phenol is {100 * back / acid:.1f} % of the HBA, so that much of it is made as the "
          f"dipotassium salt")  # fmt: skip
    print(f"  per mol of isolated HBA: phenolate {k / acid:.4f}, phenol distilled {back / acid:.4f}, "
          f"not isolated {gap / acid:.4f} mol")  # fmt: skip
    return {"K": k / acid, "back": back / acid, "gap": gap / acid}


def balance(name: str, case: dict[str, float]) -> dict[str, float]:
    k = case["K"]
    freed = case["gap"] - HBA_IN_LIQUOR - SALICYLIC  # taken as phenolate that acidifies back to phenol
    lost = (1 - PHENOL_RECOVERY) * freed
    carboxylated = 1 + HBA_IN_LIQUOR + SALICYLIC
    feeds = {"phenol": carboxylated + lost, "KOH": k, "CO2": carboxylated, "HCl": k * (1 + ACID_EXCESS)}
    outs = {"HBA": 1.0, "HBA in liquor": HBA_IN_LIQUOR, "salicylic": SALICYLIC, "phenol lost": lost,
            "KCl": k, "HCl excess": k * ACID_EXCESS, "water": k}  # fmt: skip
    alias = {"HBA in liquor": "HBA", "phenol lost": "phenol", "HCl excess": "HCl"}
    fed = sum(per_t(s, n) for s, n in feeds.items())
    made = sum(per_t(alias.get(s, s), n) for s, n in outs.items())
    if abs(fed - made) > 1e-6:
        raise SystemExit(f"{name}: balance does not close ({fed - made:+g} kg/t)")
    print(f"\n{name}, kg per t of isolated HBA (100 % basis)")
    print("  in   " + ", ".join(f"{s} {per_t(s, n):.1f}" for s, n in feeds.items()) + f"; total {fed:.1f}")
    print("  out  " + ", ".join(f"{s} {per_t(alias.get(s, s), n):.1f}" for s, n in outs.items()) + f"; total {made:.1f}")
    print(f"  phenol charged to the neutraliser {per_t('phenol', k):.1f}, returned by the gas loop "
          f"{per_t('phenol', case['back']):.1f}, recovered from the acidified mother liquor "
          f"{per_t('phenol', freed - lost):.1f} of the {per_t('phenol', freed):.1f} the acidification frees "
          f"from the unreacted phenolate")  # fmt: skip
    print(f"  without that recovery the phenol need is {per_t('phenol', 1 + case['gap']):.1f}")
    reacted = case["back"] + carboxylated  # phenolate taken by reactions 2 and 3, 2 per dipotassium salt
    print(f"  phenolate converted {100 * reacted / k:.1f} % on this balance (the weights alone give at least "
          f"{100 * (case['back'] + 1) / k:.1f} %; the difference is the {1000 * HBA_IN_LIQUOR:.1f} kg/t "
          f"dissolved and {1000 * SALICYLIC:.1f} kg/t of salicylic acid, both ASSUMED), unreacted "
          f"{per_t('phenolate', k - reacted):.1f} kg/t, which acidifies back to phenol")  # fmt: skip
    print(f"  water evaporated to dry the phenolate, from 50 wt% KOH {per_t('KOH', k) + per_t('water', k):.0f}")
    return feeds


def main() -> None:
    check_reactions()
    print("All reactions close on every element.")
    print("Molar masses, g/mol: " + ", ".join(f"{s} {m:.3f}" for s, m in MW.items()))

    print("\nPatent examples")
    bed = example("US 3,435,068, granular bed", 800, 208, 494)
    stirred = example("US 3,187,037, stirred autoclave", 6325, 1575, 3650)
    k2, k1 = 15.56 / MW["K2-HBA"], 1.62 / MW["K-HBA"]
    fed, phenol, rest = 20 / MW["phenolate"], 6.57 / MW["phenol"], 0.20 / MW["phenolate"]
    print(f"US 3,816,521 Example 5, reactor outlet over inlet: potassium {(2 * k2 + k1 + rest) / fed:.3f}, "
          f"aromatic rings {(k2 + k1 + phenol + rest) / fed:.3f}; dipotassium share of the salts {100 * k2 / (k1 + k2):.0f} %, "
          f"HBA salts {100 * (k1 + k2) / fed:.1f} % and isolated HBA {100 * 11.07 / MW['HBA'] / fed:.1f} % of the phenolate; "
          f"phenol per dipotassium salt {phenol / k2:.2f} mol/mol, the 1.00 of the reaction")  # fmt: skip
    koh, kcl = 57.66 * 0.5 / MW["KOH"], 230 * 0.166 / MW["KCl"]
    print(f"US 4,814,495 Example 1: potassium as KCl in the liquor {100 * kcl / koh:.1f} % of the KOH; salicylic acid "
          f"{100 * (0.71 + 230 * 0.003) / 37.1:.1f} % of the isolated HBA, half of it in the crystals")  # fmt: skip
    kcl, hcl = 1500 * 0.20 / MW["KCl"], 350 * 0.35 / MW["HCl"]
    print(f"US 4,814,495 Comparative Example 1: {kcl:.2f} mol KCl reported from {hcl:.2f} mol HCl")

    print("\nTheoretical minimum, kg per t of HBA")
    print(f"  phenol {per_t('phenol', 1):.1f}, CO2 {per_t('CO2', 1):.1f}")
    for salt, n in (("dipotassium", 2), ("monopotassium", 1)):
        print(f"  {salt}: KOH {per_t('KOH', n):.1f}, HCl {per_t('HCl', n):.1f}, KCl {per_t('KCl', n):.1f}, "
              f"or H2SO4 {per_t('H2SO4', n / 2):.1f}, K2SO4 {per_t('K2SO4', n / 2):.1f}")  # fmt: skip

    feeds = balance("Reference balance (granular bed)", bed)
    balance("Sensitivity (stirred autoclave)", stirred)

    k = bed["K"]
    acid_water = per_t("HCl", feeds["HCl"]) * (1 / ACID_STRENGTH - 1)
    water = 1000 * WATER + acid_water
    print("\nMother liquor of the reference balance")
    print(f"  dissolution water {1000 * WATER:.0f} and water with the {100 * ACID_STRENGTH:.0f} wt% acid {acid_water:.0f} kg/t; "
          f"KCl {100 * per_t('KCl', k) / water:.1f} g/100 g water")  # fmt: skip
    print(f"  HBA dissolved at 6 g/kg of the dissolution water {6 * WATER:.1f} kg/t, assumed loss {1000 * HBA_IN_LIQUOR:.1f} kg/t")
    excess_mol = 1000 / MW["HBA"] * k * ACID_EXCESS * 1000  # mol of free HCl per t of HBA
    free = excess_mol / water  # mol/L, taking 1 kg of liquor as 1 L
    saturated = 6.0 / MW["HBA"]  # mol/L of HBA at its 25 degC solubility
    stoichiometric = (PKA1 - log10(saturated)) / 2  # weak-acid pH where the acid only frees the salts
    print(f"  acid excess and pH: the stoichiometric acid is {per_t('HCl', k):.1f} kg/t, the assumed "
          f"{100 * ACID_EXCESS:.0f} % excess {per_t('HCl', k * ACID_EXCESS):.1f} kg/t more, which leaves "
          f"{free:.3f} mol/L of free HCl in the liquor, pH {-log10(free):.1f}")  # fmt: skip
    print(f"  at the stoichiometric point the dissolved HBA sets the pH itself: {saturated:.4f} mol/L at pKa1 "
          f"{PKA1}, pH {stoichiometric:.1f}, which is the pH 3.0 to 3.4 the patents acidify to")  # fmt: skip
    k2so4 = per_t("K2SO4", k / 2)
    need = k2so4 / 0.12
    print(f"  with sulfuric acid: H2SO4 {per_t('H2SO4', k / 2 * (1 + ACID_EXCESS)):.0f}, K2SO4 {k2so4:.0f} kg/t, "
          f"which needs {need:.0f} kg/t of water at 12 g/100 g, holding {need * 0.006:.0f} kg/t of HBA")  # fmt: skip

    print("\nAlternative routes, kg per t of HBA")
    iso = 1 / (15.0 / 15.6)
    print(f"  isomerisation at the {100 / iso:.1f} % yield of US 1,937,477 Example 1: salicylic acid {1000 * iso:.0f}, "
          f"KOH {per_t('KOH', 2 * iso):.0f}, KCl {per_t('KCl', 2 * iso):.0f}")  # fmt: skip
    cresol = 1 / (0.70 * 0.78)
    print(f"  p-cresol oxidation, theoretical: p-cresol {per_t('p-cresol', 1):.0f}, KOH {per_t('KOH', 2):.0f}, O2 {per_t('O2', 1.5):.0f}")
    print(f"  p-cresol oxidation, US 3,360,553 test at 70 % conversion and 78 % yield read as on converted: p-cresol charged "
          f"{per_t('p-cresol', cresol):.0f}, KOH charged {2 * per_t('p-cresol', cresol):.0f}, "
          f"KOH/p-cresol {2 * MW['p-cresol'] / MW['KOH']:.2f} mol/mol")  # fmt: skip

    print("\nReactor volume at 10 kt/a, 8000 h/a")
    rate = 10_000_000 / 8000
    print(f"  {rate:.0f} kg/h of HBA; at 494 kg per batch and m3 and an 8 h cycle {rate * 8 / 494:.0f} m3; phenolate {rate * 800 / 494:.0f} kg/h")

    print("\nEsters, theoretical kg per t of ester")
    for ester, alcohol in ESTERS.items():
        n = 1000 / MW[ester]
        print(f"  {ester}: {MW[ester]:.2f} g/mol, HBA {n * MW['HBA']:.0f}, {alcohol} {n * MW[alcohol]:.0f}, water {n * MW['water']:.0f}")


if __name__ == "__main__":
    main()
