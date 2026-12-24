# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-23 | process/aspen/, process/simulation.aspen-plus.yaml, process/simulation-run.aspen-plus.*, DESIGN.md D-015, equipment/equipment-list.yaml | Aspen Plus cross-check of the DWSIM flowsheet (NRTL pair from VLE-IG written into the model): flows and compositions agree; E-101 and C-201 duties 4 to 6 % lower, DWSIM's methanol latent heat about 7 % high (property data, confirms D-009); sizing keeps DWSIM's | second simulator for the library (ADR 0110) |
| 2026-12-16 | DESIGN.md D-006, D-009, D-013, I-07, I-09; equipment, design basis, lca, process.yaml, safety/README.md; coverage rank 188 | Review fixes: methanol property question settled against the tabulated thermo data (DWSIM 5.5 % high on the heat of vaporization, steam bias recorded), shortcut/rigorous difference reclassified as model choice, dew point reason corrected (pressure open), hazard text added, LF line endings, rebased on main (rank 188), CPC added | Independent review of the first commit |
| 2026-12-16 | lca/ (lca.yaml, mappings.yaml, generated files), process.yaml | preliminary gate-to-gate LCI per kg of 30 wt% solution (`cheme assess lca --write`); Atlas links to chlor-alkali-1 (caustic soda), methanol-1 and steam-heat | D-010 |
| 2026-12-16 | process/simulation.yaml, simulation-run.json, flowsheet.yaml, DESIGN.md D-009 | DWSIM 9.0.5 run (NRTL): P-101, E-101, rigorous C-201 (30 stages, reflux 1.3), E-201 converged and filled; the first run with a shortcut column put a vapour share into the distillate (4 MW in the reboiler) and was replaced by the rigorous column; R-101 and E-102 excluded (salts) | D-007, D-009 |
| 2026-12-16 | scripts/balance.py, process/flowsheet.yaml | balance script of the reaction column (stoichiometry, specified split), the independent McCabe-Thiele and energy check of C-201 and E-101, cited by 21 flowsheet values; `check_balance_scripts.py --strict` passes | D-004 to D-008 |
| 2026-12-16 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (2 blocks, 7 steps), BFD and PFD built, equipment list, narrative, decisions D-001 to D-014 with the source register | issue #1737, open sources (US 6,759,560 B2, US 2,877,274 A) |
| 2026-12-16 | coverage.yaml, docs/coverage.md (library) | rank 188 appended for sodium methoxide (main ends at 187; provisional, renumbers at merge if it collides) | coverage roadmap |
| 2026-12-16 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
| 2026-12-24 | lca/dataset.yaml | Regenerated the LCI dataset to refresh the equipment list checksum. LCA results are unchanged. | #1507 |
