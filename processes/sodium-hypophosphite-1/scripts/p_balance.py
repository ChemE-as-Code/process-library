# check-script: DESIGN.md D-005 and D-006 (phosphorus split and the hand balance of the brief)
"""Hand balance of the sodium hypophosphite brief: the phosphorus split and the element closure.

Run from the process folder with ``cheme run scripts/p_balance.py``. Standard library only; it
writes no balance output (there is no flowsheet yet, library ADR 0069: this is a check script).

Basis: 1 kg of sodium hypophosphite monohydrate (NaH2PO2.H2O) contained in the purified product
solution of the brief (DESIGN.md D-003). The recipe and the phosphorus split are those of
US 4,552,737 A, Example 1 (P4/NaOH/Ca(OH)2/H2O = 1/2.43/1.43/40 by mole, 95-100 C); its measured
split of the charged phosphorus is 61.9 % sodium hypophosphite, 18.79 % calcium phosphite and
19.25 % phosphine, at a reported mass balance of 99.95 %.

R3, the only reaction of the balance that makes phosphite or phosphine, makes one of each, so the
balance cannot carry the measured 0.46 points more phosphine than phosphite. The three numbers are
therefore reconciled to a closing split before the balance is run (ASSUMED simplification, not
covered by any error the patent states, DESIGN.md D-005); both are printed. R8 below would
reproduce the measured split; the script prints what leaving it out changes.

Reactions (own numbering, each checked elementwise below):
  R1  P4 + 4 NaOH + 4 H2O  -> 4 NaH2PO2 + 2 H2
  R2  P4 + 2 Ca(OH)2 + 4 H2O -> 2 Ca(H2PO2)2 + 2 H2
  R3  P4 + 2 Ca(OH)2 + 5 H2O -> 2 CaHPO3.1.5H2O + 2 PH3
  R7  Ca(H2PO2)2 + Na2CO3 -> CaCO3 + 2 NaH2PO2            (workup, US 4,552,737 A description)
  R8  P4 + 3 NaOH + 3 H2O -> 3 NaH2PO2 + PH3              (US 4,379,132 A; comparison only)

R3 lumps the phosphite path: the patent also writes a sodium route (P4 + 4 NaOH + 2 H2O ->
2 Na2HPO3 + 2 PH3) whose phosphite the excess lime precipitates as calcium phosphite while
releasing the caustic again, so the net result is R3 (DESIGN.md D-005). The alkali split follows
from the recipe: all the caustic is taken to end as sodium hypophosphite (R1), which fixes
2.43/4 = 60.75 % of the phosphorus, and the 1.2 points of hypophosphite the patent measures above
that are calcium hypophosphite (R2), converted with soda ash in R7.
"""

from __future__ import annotations

# Atomic weights, g/mol: IUPAC 2021 abridged standard atomic weights, as chemicals/chemicals.yaml
# of the library uses them.
AW = {"H": 1.008, "C": 12.011, "O": 15.999, "Na": 22.990, "P": 30.974, "Ca": 40.078}

#: Species as element counts (the hydrates are written out).
SPECIES = {
    "P4": {"P": 4},
    "NaOH": {"Na": 1, "O": 1, "H": 1},
    "Ca(OH)2": {"Ca": 1, "O": 2, "H": 2},
    "H2O": {"H": 2, "O": 1},
    "Na2CO3": {"Na": 2, "C": 1, "O": 3},
    "NaH2PO2": {"Na": 1, "H": 2, "P": 1, "O": 2},
    "NaH2PO2.H2O": {"Na": 1, "H": 4, "P": 1, "O": 3},
    "Ca(H2PO2)2": {"Ca": 1, "H": 4, "P": 2, "O": 4},
    "CaHPO3.1.5H2O": {"Ca": 1, "H": 4, "P": 1, "O": 4.5},
    "CaCO3": {"Ca": 1, "C": 1, "O": 3},
    "PH3": {"P": 1, "H": 3},
    "H2": {"H": 2},
    "H3PO4": {"H": 3, "P": 1, "O": 4},
}

#: Reactions as {species: stoichiometric coefficient}, negative for a reactant.
REACTIONS = {
    "R1": {"P4": -1, "NaOH": -4, "H2O": -4, "NaH2PO2": 4, "H2": 2},
    "R2": {"P4": -1, "Ca(OH)2": -2, "H2O": -4, "Ca(H2PO2)2": 2, "H2": 2},
    "R3": {"P4": -1, "Ca(OH)2": -2, "H2O": -5, "CaHPO3.1.5H2O": 2, "PH3": 2},
    "R7": {"Ca(H2PO2)2": -1, "Na2CO3": -1, "CaCO3": 1, "NaH2PO2": 2},
    "R8": {"P4": -1, "NaOH": -3, "H2O": -3, "NaH2PO2": 3, "PH3": 1},  # not in the balance
}

# Recipe and measured split, US 4,552,737 A, Example 1 (moles per mole of P4; fractions of the
# charged phosphorus).
NAOH_PER_P4 = 2.43
LIME_PER_P4 = 1.43
WATER_PER_P4 = 40.0
MEASURED = {"hypophosphite": 0.619, "phosphite": 0.1879, "phosphine": 0.1925}

#: Product solution: 36.8 parts monohydrate in 40 parts water by mass (US 5,216,099 A, Example 1;
#: the composition chemicals/chemicals.yaml records for sodium-hypophosphite-solution, which
#: polyacrylic-acid-1 consumes). DESIGN.md D-003.
WATER_PER_MONOHYDRATE = 40.0 / 36.8


def mw(species: str) -> float:
    return sum(AW[el] * n for el, n in SPECIES[species].items())


def elements(amounts: dict[str, float]) -> dict[str, float]:
    """Moles of each element in a {species: mol} inventory."""
    out: dict[str, float] = {el: 0.0 for el in AW}
    for species, n in amounts.items():
        for el, count in SPECIES[species].items():
            out[el] += n * count
    return out


def check_reactions() -> None:
    print("Reactions (element balance of each, mol):")
    for name, coeffs in REACTIONS.items():
        residual = {el: v for el, v in elements(coeffs).items() if abs(v) > 1e-12}
        mass = sum(mw(s) * c for s, c in coeffs.items())
        assert not residual, (name, residual)
        assert abs(mass) < 1e-9, (name, mass)
        print(f"  {name}: closes on every element and on mass ({mass:+.2e} g/mol)")


def reconcile() -> dict[str, float]:
    """Scale the measured split to 1 and give phosphite and phosphine the same value.

    R3 ties the two together. This is a modelling simplification: the patent states no measurement
    error for the example, and its 99.95 % balance is only the sum of the three assays.
    """
    total = sum(MEASURED.values())
    hypo = MEASURED["hypophosphite"] / total
    pair = (1.0 - hypo) / 2.0
    split = {"hypophosphite": hypo, "phosphite": pair, "phosphine": pair}
    print("\nPhosphorus split (fraction of the phosphorus charged):")
    for key in MEASURED:
        print(f"  {key:<14} measured {MEASURED[key] * 100:6.2f} %   reconciled {split[key] * 100:6.2f} %")
    print(f"  sum            measured {total * 100:6.2f} %   reconciled 100.00 %")
    return split


def compare_with_r8(split: dict[str, float]) -> None:
    """What the reconciliation changes: fit R8 to the normalised measured split instead."""
    total = sum(MEASURED.values())
    hypo, phosphite, phosphine = (MEASURED[k] / total for k in ("hypophosphite", "phosphite", "phosphine"))
    x8 = 4 * (phosphine - phosphite)            # R8 makes the phosphine that has no phosphite
    x3 = 2 * phosphite
    x12 = hypo - 3 * x8 / 4                     # R1 + R2, the hypophosphite that comes with hydrogen
    assert x12 > 0 and abs(x12 + x3 + x8 - 1.0) < 1e-9, "R1, R2, R3 and R8 must use all the P4"
    per_kg = 1000.0 / (4 * hypo * mw("NaH2PO2.H2O"))
    ph3, ph3_used = (4 * f * mw("PH3") * per_kg for f in (phosphine, split["phosphine"]))
    h2, h2_used = (2 * x * mw("H2") * per_kg for x in (x12, split["hypophosphite"]))
    print(f"\nWith R8 at {x8:.4f} mol per mole of P4 the normalised measured split is met exactly:")
    print(f"  phosphine with R8 {ph3:.1f} g/kg, in the balance {ph3_used:.1f} g/kg ({(ph3 / ph3_used - 1) * 100:+.1f} %)")
    print(f"  hydrogen with R8 {h2:.1f} g/kg, in the balance {h2_used:.1f} g/kg ({(h2 / h2_used - 1) * 100:+.1f} %)")


def balance(split: dict[str, float]) -> None:
    # extents per mole of P4 charged
    x1 = NAOH_PER_P4 / 4.0                      # all the caustic ends as sodium hypophosphite
    x2 = split["hypophosphite"] - x1            # the rest of the hypophosphite is the calcium salt
    x3 = 1.0 - x1 - x2                          # phosphite and phosphine path
    assert x2 > 0, "the measured hypophosphite is below what the caustic alone can give"
    assert abs(2 * x3 / 4 - split["phosphite"]) < 1e-9, "R3 must carry the reconciled phosphite"
    lime_used = 2 * (x2 + x3)
    lime_excess = LIME_PER_P4 - lime_used
    assert lime_excess > 0, "the recipe's lime does not cover the phosphite and calcium hypophosphite"
    x7 = 2 * x2                                 # mol Ca(H2PO2)2 converted with soda ash
    print("\nExtents per mole of P4 charged (mol):")
    print(f"  R1 {x1:.4f}   R2 {x2:.4f}   R3 {x3:.4f}   R7 {x7:.4f}")
    print(f"  lime used {lime_used:.4f} of {LIME_PER_P4:.2f} fed; {lime_excess:.4f} left over (leaves with the cake, ASSUMED)")

    # inventory per mole of P4
    feed = {
        "P4": 1.0,
        "NaOH": NAOH_PER_P4,
        "Ca(OH)2": LIME_PER_P4,
        "Na2CO3": x7,
        "H2O": WATER_PER_P4,
    }
    product_monohydrate = 4 * x1 + 4 * x2       # mol NaH2PO2.H2O in the product solution
    water_consumed = 4 * x1 + 4 * x2 + 5 * x3
    water_hydrate_product = product_monohydrate  # one water per monohydrate, out of the free water
    # the cake's water of crystallisation is already inside R3's five moles of water
    water_solution = product_monohydrate * mw("NaH2PO2.H2O") * WATER_PER_MONOHYDRATE / mw("H2O")
    water_evaporated = WATER_PER_P4 - water_consumed - water_hydrate_product - water_solution
    assert water_evaporated > 0, "the recipe's water does not cover the product solution"
    out = {
        "NaH2PO2.H2O": product_monohydrate,
        "H2O": water_solution + water_evaporated,
        "CaHPO3.1.5H2O": 2 * x3,
        "Ca(OH)2": lime_excess,
        "CaCO3": x7,
        "PH3": 2 * x3,
        "H2": 2 * x1 + 2 * x2,
    }

    scale = 1000.0 / (product_monohydrate * mw("NaH2PO2.H2O"))  # to 1 kg of monohydrate
    print("\nPer kg of NaH2PO2.H2O contained in the product solution (g):")
    print("  in:")
    for species, n in feed.items():
        print(f"    {species:<16} {n * mw(species) * scale:9.1f}")
    print(f"    {'total':<16} {sum(n * mw(s) * scale for s, n in feed.items()):9.1f}")
    print("  out:")
    for species, n in out.items():
        print(f"    {species:<16} {n * mw(species) * scale:9.1f}")
    print(f"    {'total':<16} {sum(n * mw(s) * scale for s, n in out.items()):9.1f}")
    print(f"    of which product solution {(product_monohydrate * mw('NaH2PO2.H2O') + water_solution * mw('H2O')) * scale:9.1f}"
          f" at {100.0 / (1.0 + WATER_PER_MONOHYDRATE):.1f} wt% monohydrate")
    print(f"    of which water evaporated {water_evaporated * mw('H2O') * scale:9.1f}")
    print(f"    filter cake (phosphite, excess lime, carbonate) {(2 * x3 * mw('CaHPO3.1.5H2O') + lime_excess * mw('Ca(OH)2') + x7 * mw('CaCO3')) * scale:9.1f}")

    print("\nClosure (in - out, per kg of monohydrate):")
    mass_in = sum(n * mw(s) for s, n in feed.items())
    mass_out = sum(n * mw(s) for s, n in out.items())
    print(f"  mass      {(mass_in - mass_out) * scale:+.3e} g   ({abs(mass_in - mass_out) / mass_in * 100:.4f} %)")
    assert abs(mass_in - mass_out) / mass_in < 1e-9
    el_in, el_out = elements(feed), elements(out)
    for el in ("P", "Na", "Ca", "C", "H", "O"):
        if el_in[el] == 0:
            continue
        rel = (el_in[el] - el_out[el]) / el_in[el]
        print(f"  {el:<9} {(el_in[el] - el_out[el]) * scale:+.3e} mol ({abs(rel) * 100:.4f} %)")
        assert abs(rel) < 1e-9, (el, rel)
    print("  P, Na, Ca and C close as a check; H and O close by construction, because the water"
          "\n  evaporated is what the water balance leaves over (DESIGN.md D-006).")

    print("\nPhosphorus leaving the block (fraction of the P4 charged):")
    print(f"  product solution {4 * (x1 + x2) / 4 * 100:6.2f} %")
    print(f"  filter cake      {2 * x3 / 4 * 100:6.2f} %")
    print(f"  phosphine        {2 * x3 / 4 * 100:6.2f} %")
    print(f"\nPhosphine to the incinerator: {2 * x3 * mw('PH3') * scale:.1f} g/kg of monohydrate,"
          f" {2 * x3 * mw('H3PO4') * scale:.0f} g/kg as H3PO4 if burnt and scrubbed")
    print(f"Hydrogen with it: {(2 * x1 + 2 * x2) * mw('H2') * scale:.1f} g/kg")
    print(f"White phosphorus: {feed['P4'] * mw('P4') * scale / 1000:.3f} kg/kg of monohydrate"
          f" (stoichiometric minimum {AW['P'] / mw('NaH2PO2.H2O'):.3f})")
    print(f"Caustic soda 100 %: {feed['NaOH'] * mw('NaOH') * scale / 1000:.3f} kg/kg;"
          f" hydrated lime 100 %: {feed['Ca(OH)2'] * mw('Ca(OH)2') * scale / 1000:.3f} kg/kg;"
          f" soda ash: {feed['Na2CO3'] * mw('Na2CO3') * scale:.1f} g/kg")


def main() -> None:
    print(__doc__)
    check_reactions()
    split = reconcile()
    compare_with_r8(split)
    balance(split)


if __name__ == "__main__":
    main()
