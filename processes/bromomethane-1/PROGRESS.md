# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-25 | process/aspen/, DESIGN.md D-016, I-08 | Aspen Plus V14 model of K-301 and E-301 (input and backup) and its bubble-pressure flashes: Peng-Robinson 349.0 kPa, databank vapour pressure 349.9 kPa at 313.15 K; no design value changed; the mapped cross-check record is not written (all values assumed) | D-016, library #1942 |
| 2026-12-16 | lca/ | preliminary gate-to-gate LCI per kg bromomethane (cheme assess lca --write); Atlas links in lca/mappings.yaml (methanol-1, hydrogen-bromide-1, the site utilities, wastewater); sulfuric acid and the ozone-depleting-substance emission paths are gaps or exclusions | D-011 |
| 2026-12-16 | process/simulation.yaml, process/simulation-run.json, DESIGN.md D-006 | DWSIM run (Peng-Robinson) of K-301 and E-301 only; the aqueous and electrolyte units excluded (cheme.process-sim-electrolyte); cross-check of the script classified (model choice for the duties, property data for the vapour pressure) | D-006, core ADR 0113 |
| 2026-12-16 | process/, scripts/balance.py, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (2 blocks, 7 steps, 12 streams), balance script under the balance-output contract, BFD and PFD built, equipment list, decisions D-001 to D-014 with the source register | issue #1586, built from EP 0 446 537 A1 and Ullmann's Bromine Compounds (Sec. 1.4.6, facts only) |
| 2026-12-16 | coverage.yaml, docs/coverage.md (library) | rank 187 `bromomethane` appended (the next contiguous rank here; other branches claim 187 to 189 too, so it renumbers at merge) | registry |
| 2026-12-16 | all | scaffold from the methanethiol-1 folder and cheme init conventions (cheme-as-code 1.17.0) | start of the case |
