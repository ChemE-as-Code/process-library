# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/, scripts/balance.py, equipment/, DESIGN.md D-004, D-007, D-009, lca/, tests | C-103 back at 1/3 kPa(a) with its bottoms at 529 K on thermal oil from the gas-fired heater H-101 (285 kW absorbed, 328 kW of gas, 5.5 kW of power, P9); C-203's condenser, decanter and reflux balanced on the gross overhead with one reflux composition and withdrawal point (X203, S60, S61; sixth recycle and specification), its reboiler 925 kW; HP steam 1.71 kWh/kg, thermal oil 0.114 kWh/kg, power 0.163 kWh/kg; LCA files regenerated | maintainer's decision and review of issue #1440 |
| 2026-12-24 | process/flowsheet.yaml, scripts/balance.py, equipment/, DESIGN.md D-004, D-007, lca/ | C-103's residue could not boil at 3 kPa(a) with the plant's steam: column at 0.5/0.8 kPa(a), 0.46 % of the nitrile left in the residue, 464.9 K; the bottoms of C-101, C-102 and C-203 set to their boiling points and C-203's top to its dew point; isophorone 0.841 kg/kg, residue 20 g/kg | review of issue #1440 |
| 2026-12-24 | process/flowsheet.yaml, scripts/balance.py, equipment/, DESIGN.md D-004, D-007, lca/ | C-203's overhead in equilibrium at 313 K and 11 kPa(a): receiver V-204 and vacuum pump K-206 for the 36 kg/h that stay vapour (P8, Q23); C-101's minimum reflux calculated (1.89) and its reflux raised from 1 to 3; margin check on all five vacuum columns; HP steam 1.68 kWh/kg, power 0.161 kWh/kg | review of issue #1440 |
| 2026-12-24 | scripts/balance.py, process/flowsheet.yaml, DESIGN.md D-006, D-007, lca/ | ammonia in the bottoms of C-201 and C-202 by Henry's law instead of a saturation pressure extrapolated beyond the critical point, their splits corrected (make-up 0.105 to 0.108 kg/kg, HP steam 1.62 to 1.67 kWh/kg); C-203's reflux compared with Underwood's minimum in moles (1.17, not 9.23) | review of issue #1440 |
| 2026-12-24 | lca/, process.yaml | preliminary gate-to-gate LCI per kg of isophorone diamine with the Atlas links in lca/mappings.yaml; both catalysts are gaps | D-011 |
| 2026-12-24 | process/simulation.yaml, process/simulation-run.json | DWSIM run (Peng-Robinson) of the hydrogen loop and the make-up compressor; no value filled | D-010 |
| 2026-12-24 | process/, scripts/balance.py, equipment/, DESIGN.md, plant.yaml | design basis, materials, 13 reactions, flowsheet (4 blocks, 36 steps, 5 recycles, 5 specifications), BFD and PFD, duties, equipment list, decisions D-001 to D-011 with the source register | issue #1440, clean-room build from open patents |
| 2026-12-24 | all | scaffold from cheme init (cheme-as-code 1.17.0) | start of the case |
