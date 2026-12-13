# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-13 | lca/, process.yaml, README.md, DESIGN.md, NOTICE.md, tests | gate-to-gate LCI per kg of hydrogen (demineralised water linked to demineralised-water-1 in the Atlas build, electricity to the new shared entry `electricity-wind-onshore`), screening footprint 0.63 kg CO2-eq/kg on onshore wind with German and EU-27 grid scenarios; the Atlas manifest, the README, the source register SRC-1 to SRC-7, D-001 to D-013, core limits L-1 to L-5, the attributions, the folder's test | concept deliverables (#117) |
| 2026-12-13 | process/ (materials, reactions, cells, flowsheet, simulation, design basis, BFD, PFD), scripts/balance.py, equipment/ | PEM stacks as core's cell model (lifetime-average voltage, crossover with recombination), the anode loop, oxygen vent, hydrogen separators, deoxo bed and TSA dryer, propagated by core; balance script for crossover, drag, saturation, duties and electricity, checked against SRC-1 and SRC-2 | the differential-pressure PEM system of SRC-1 at the DOE 2022 status (D-001 to D-010) |
| 2026-12-13 | all | scaffold from cheme init (core 1.17.0), plant-formats migration | start of the case (#117) |
