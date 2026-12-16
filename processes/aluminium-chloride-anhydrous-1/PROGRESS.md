# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | lca/, README.md, process/flowsheet.yaml (Q1, Q2), process/materials.yaml, process/narrative.md, DESIGN.md (D-004, D-008, I-06) | review fixes: preliminary LCI scope and inventory added (all backgrounds gaps); duty split redone with the vapour sensible heat in the right place (Q1 3374 to 2738 kW, Q2 301 to 925 kW, total 3675 to 3663 kW with the solid at 50 C); narrative sections and two sentences reworded; README with the disclaimer; AlCl3 molar mass 133.332 as the registry; registration disclosed | independent review |
| 2026-12-16 | all, chemicals/chemicals.yaml (library) | entry built from the sourced concept draft: scaffold with cheme init (1.17.0), publication public, registry entry aluminium-chloride (PubChem 24012), Ullmann values rechecked against the article (reaction heat -705.63 and -1411 kJ/mol, 670-850 C, assay 98-99 %, Fe 0.05 %, market 21 200 t) and the heat of formation against NIST-JANAF; no DWSIM run (solid/molten metal/hypochlorite scrubber outside DWSIM, DESIGN.md D-007) | #1431; PORT of the draft |
| 2026-12-10 | all | draft folder: process.yaml, plant.yaml, design basis, materials, reactions, flowsheet (4 blocks, 7 steps), BFD/PFD, DESIGN.md | stage 6 draft from the Ullmann dossier (candidate issue #1431); balances closed, validate 0 errors / 0 warnings |
