# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-23 | process/aspen/, process/simulation.aspen-plus.yaml, process/simulation-run.aspen-plus.*, DESIGN.md D-015, equipment/equipment-list.yaml | Aspen Plus cross-check of the DWSIM flowsheet: all flows, temperatures and fractions agree; C-201 at 1.3 times Aspen's minimum reflux (the case's 0.5 is below it), its condenser +12.6 % (model choice), sized for 9.7 kW | second simulator for the library (ADR 0110) |
| 2026-12-16 | lca/, process.yaml | preliminary gate-to-gate LCI per kg isobutylbenzene (cheme assess lca --write); Atlas links in lca/mappings.yaml (steam heat, energy recovery for the two organic by-product streams, hazardous-waste deposit of the spent catalyst); the catalyst is a gap | D-012 |
| 2026-12-16 | process/simulation.yaml, process/flowsheet.yaml | DWSIM run (Peng-Robinson, tear S10) converged and filled; toluene loop closed by hand (S1 486.2 kg/h at the fixed point, M-101 excluded); C-201/C-202/C-203 shortcut columns at 1.3 x the DWSIM minimum reflux (C-201 at the 0.5 floor) | D-007, D-008, D-011 |
| 2026-12-16 | process/, equipment/, DESIGN.md, plant.yaml | design basis, materials, reactions, flowsheet (2 blocks, 14 steps), BFD and PFD built, equipment list, decisions D-001 to D-014 with the source register | issue #1736, clean-room build from open sources |
| 2026-12-16 | chemicals/chemicals.yaml (library) | n-butylbenzene and 4-methyl-1-pentene added (PubChem identities) | registry slugs for the chemistry of process.yaml |
| 2026-12-16 | all | scaffold from cheme init (cheme-as-code 1.17.0) | start of the case |
