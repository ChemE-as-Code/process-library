# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | scripts/auxiliary_power.py, lca/, process.yaml, README.md, DESIGN.md | issue #1892: the electricity DWSIM does not give calculated (bed circulation scaled from US 8,722,955 B2, reflux, bottoms and transfer pumps, H-301 fan: 172 kW) and carried as the consumable auxiliary-power linked to electricity; electricity 52.9 -> 63.3 kWh per t of p- and o-xylene; the gap to the LVOC BREF's 292 kWh/t is explained (cooling-tower power in the cooling-water link, crystallisation refrigeration ASSUMED electric, few operators) and the consumers left out (rotary valve, H-301's induced-draft fan, instrument air, lighting) are the cut-off other-power without an amount; bed-circulation scaling marked ASSUMED; the script is a declared check script (ADR 0069); flowsheet not edited (DWSIM not rerun); LCI regenerated | D-010, D-012, D-013, D-016 |
| 2026-12-12 | DESIGN.md | accepted limits recorded: R-301's formation-data warning (5.9 kW) and C-101 as a shortcut column | D-015, review |
| 2026-12-12 | lca/, process.yaml, design-basis | desorbent make-up linked through the shared p-diethylbenzene estimate proxy (lci/mappings.yaml, ADR 0039); toluene cut registered as `toluene/rich-cut`; LCI regenerated | D-009, D-013, review |
| 2026-12-12 | process/flowsheet.yaml | recycle-gas purge 5 % -> 2.2 % and make-up hydrogen 300 -> 191 kg/h: the least purge that holds H2/hydrocarbon about 4 at the reactor | D-004, review |
| 2026-12-12 | process/flowsheet.yaml, process/simulation.yaml, process/*.xml, equipment/ | heat integration: pressurised splitter C-103 (600 kPa(a)) in parallel with C-101, its condenser reboils the raffinate column C-202 (both rigorous, `heat_integration`); E-201 a trim cooler; P-203 added; the desorbent rerun C-203 (X202, ideal split) takes off the C9 aromatics C-103 lets overhead, make-up 1.17 kg/h; resimulated, BFD and PFD rebuilt; total energy about 3200 -> 2550 kWh/t | D-006, D-012, review |
| 2026-12-12 | lca/, process.yaml | preliminary gate-to-gate LCI per kg p-xylene (cheme assess lca --write), energy allocation with mass compared; Atlas links in lca/mappings.yaml (btx-1 xylenes, hydrogen-1, steam, fired heat); desorbent make-up a gap | D-013 |
| 2026-12-12 | process/simulation.yaml, process/flowsheet.yaml, process/*.xml | DWSIM balance (cheme process simulate --fill): three tears converged, C-102 and C-201 rigorous, the other columns shortcut; make-up hydrogen 300 kg/h with a 5 % purge; BFD and PFD built | D-004, D-011 |
| 2026-12-12 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (4 blocks, 31 steps), equipment list, narrative, decisions D-001 to D-014 | issue #1102, clean-room build from open sources |
| 2026-12-12 | all | scaffold from templates/process and cheme init (cheme-as-code 1.17.0) | start of the case |
