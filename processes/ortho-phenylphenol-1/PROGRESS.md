# Progress

One entry per change, newest last. What changed, on which sheet or file, and why.

## 2026-12-24 Concept entry created (issue ChemE-as-Code/process-library#1502)

New Tier 2 concept entry `ortho-phenylphenol-1`: 2-phenylphenol from cyclohexanone by
acid-catalysed self-condensation and vapour-phase dehydrogenation, 5 kt/a.

- `process/materials.yaml`: 12 components, every property with its source or marked ESTIMATED;
  the condensation heavies carried as one lumped C18H26O.
- `process/reactions.yaml`: the two main reactions, four by-product reactions and four combustion
  reactions, with their heats of reaction from the formation enthalpies of `materials.yaml`.
- `process/flowsheet.yaml`: 3 blocks, 21 steps, 33 process streams and 19 energy streams, two
  tears (cyclohexanone recycle, carrier gas) and two design specifications (5 kt/a, 3 mol% O2).
  (The dehydration section was reworked later the same day; see the entry below.)
- `scripts/balance.py`: the duties, temperatures, the Raoult flash of V-301, the Fenske-Underwood
  check of the four vacuum columns, the heater's energy balance, and the mass and element closure.
- `process/BFD.xml`, `process/PFD.xml`: built by `cheme process build`.
- `equipment/equipment-list.yaml`, `process/narrative.md`, `process/design-basis.yaml`,
  `DESIGN.md` (12 decisions, 9 open items, 4 limits), `README.md`, `process.yaml`.
- `lca/`: preliminary cradle-to-gate LCI, cyclohexanone linked to `cyclohexanone-1`, energy (LHV)
  allocation between the product (90.9 %) and the hydrogen-rich gas (9.1 %), with the ADR 0070
  allocation note.

No P&ID, no line list, no instrument list, no layout and no DWSIM run: concept stage.

## 2026-12-24 Dehydration energy balance corrected (review of the #1502 pull request)

The condensation section's water removal carried no energy at all: the reactor's effluent lost
140 K on its way to the decanter with no duty anywhere, and neither the vaporisation of the water
of reaction nor its condensation in E-102 was modelled. `process/flowsheet.yaml` now splits that
section into the take-off D102 on R-101 (HP steam, Q17 = 67 kW), the condenser E102 (cooling
water, Q18 = 99 kW), the decanter V102 and the junction M102 where the decanted organic phase
rejoins the reactor's liquid draw (S34 to S37; the material balance and every downstream stream
are unchanged, S8 now arrives at C-201 at 432 K instead of 453 K).

- `scripts/balance.py`: the two new duties, the mixing temperature of S8, and two printed
  cross-checks -- the Raoult flash of the reactor effluent at the reactor's own conditions, which
  is the basis of the take-off's ASSUMED split, and the 434 K bubble point that says the reactor
  boils there.
- Utilities per kg of product: HP steam 0.895 -> 1.003 kWh, cooling water 1.186 -> 1.344 kWh;
  `lca/` rewritten by `cheme assess lca --write`, and `process.yaml`, `README.md` and
  `tests/test_ortho_phenylphenol_1.py` follow.
- `equipment/equipment-list.yaml`: E-102 added; the R-101 and V-102 notes corrected (the reactor
  is a net heat consumer, not a heat source).
- `DESIGN.md`: D-004 rewritten with the loop and its bracket, D-009 and D-010 corrected (the HP
  steam total was quoted as 895 kW instead of 560 kW, and core's R-301 duty as 363.4 kW instead of
  the 362.6 kW it writes), new open item O-9 (the take-off is not sized), and the source table now
  carries the example, table and claim locators of every adopted patent figure -- which also
  corrected what US 4,052,458 A, US 4,080,390 A and DE 2 102 476 C3 are cited for.
- The library's four issue forms (`.github/ISSUE_TEMPLATE/1` to `4`) list the process.

