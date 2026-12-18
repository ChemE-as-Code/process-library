# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-18 | lca/lca.yaml, process.yaml, process/design-basis.yaml, DESIGN.md, scripts/edc_balance.py, lca/ | review of #1921: the brine link text names the -30 degC brine level the -20 degC supply actually links to (ADR 0049); design basis brought to 110 kPa(a) / 375.4 K steam and the six drives with their efficiencies; P-501's water cp for the NaCl liquor marked ASSUMED with its bias; LCA regenerated | D-016, D-017 |
| 2026-12-17 | scripts/edc_balance.py, process/flowsheet.yaml, process/simulation.yaml, equipment/equipment-list.yaml, lca/, DESIGN.md, process.yaml, tests | issue #1899: the drives DWSIM does not model (loop condensate pump, reflux and heavy-ends pumps, vacuum pump, combustion-air fan, scrubber pump) calculated by the balance script, electricity 0.084 to 1.48 kWh/t; raised steam from 150 to 110 kPa(a) for a 10.7 K approach (was 1.6 K); LCI regenerated | D-016, D-017 |
| 2026-12-13 | all | scaffold from the library template and cheme init (cheme-as-code 1.17.0) | start of the case, issue #905 |
| 2026-12-13 | process/materials.yaml, process/reactions.yaml, process/flowsheet.yaml | components with ideal-gas data (as vcm-1), the three chlorination reactions and the combustion and neutralisation reactions; flowsheet of three blocks and 16 steps (reaction and condensation, degassing and vent train, heavy-ends column, incinerator and scrubber) | D-001 to D-010 |
| 2026-12-13 | process/simulation.yaml, process/flowsheet.yaml | DWSIM model (Peng-Robinson) of the reactor and the purification train, energy closure on the formation basis; the incinerator and scrubber excluded (electrolyte); the light-ends column dropped after rigorous columns did not converge and the shortcut column gave an unphysical condenser temperature | D-005 to D-008, D-012 |
| 2026-12-13 | scripts/edc_balance.py, process/flowsheet.yaml | the incinerator's air for 1373 K and the scrubber's duty from an enthalpy balance (ADR 0027 contract); quench water feed S38 and the water split of V501 set to a saturated stack gas | D-010 |
| 2026-12-13 | equipment/, process/design-basis.yaml, plant.yaml, pac/, plant.pac.yaml, BFD, PFD | equipment list, design basis, shared formats (cheme migrate --to plant-formats), BFD and PFD built | D-002 to D-010 |
| 2026-12-13 | lca/, process.yaml, DESIGN.md, README.md | preliminary LCI per kg EDC (cheme assess lca --write), links to ethylene-1 and chlor-alkali-1, the steam raised allocated with share 0; manifest, decisions and source register; registry, coverage rank 174, REFERENCE.md and benchmarks (no_open_reference) | D-011, D-013 |
