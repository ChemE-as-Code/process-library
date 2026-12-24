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
- `scripts/balance.py`: the duties, temperatures, the Raoult flash of V-301, the Fenske-Underwood
  check of the four vacuum columns, the heater's energy balance, and the mass and element closure.
- `process/BFD.xml`, `process/PFD.xml`: built by `cheme process build`.
- `equipment/equipment-list.yaml`, `process/narrative.md`, `process/design-basis.yaml`,
  `DESIGN.md` (12 decisions, 8 open items, 4 limits), `README.md`, `process.yaml`.
- `lca/`: preliminary cradle-to-gate LCI, cyclohexanone linked to `cyclohexanone-1`, energy (LHV)
  allocation between the product (90.9 %) and the hydrogen-rich gas (9.1 %), with the ADR 0070
  allocation note.

No P&ID, no line list, no instrument list, no layout and no DWSIM run: concept stage.
