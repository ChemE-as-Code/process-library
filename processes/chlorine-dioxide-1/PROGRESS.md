# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | process/, scripts/balance.py, lca/, process.yaml, DESIGN.md, safety/hazards.md | K-301 discharge S20 saturated instead of supersaturated; 2.24 kg/h of condensate to effluent (new S25, terminal EFF); S15 to S18, S21, Q4 and the ClO2 partial pressure at the discharge (1.22 kPa) follow; BFD, PFD and LCA regenerated; saturation check for every gas stream | D-012, review of issue #1567 |
| 2026-12-24 | DESIGN.md, safety/hazards.md, scripts/balance.py, process/narrative.md, process.yaml | basis of the decomposition criterion under vacuum, no safety margin claimed; excessive cooling as a loss of dilution, trips reconciled; checks for it. No stream value changed | D-011, review of issue #1567 |
| 2026-12-23 | layout/, equipment/, process/, lca/ | ASSUMED plot plan and outline sizes; tail-gas template without methanol and formic acid, so the inventory lists no zero emissions of them; air bleed named in process.yaml | D-010, D-005, checks of issue #1567 |
| 2026-12-23 | lca/ | preliminary LCI per kg of 10 g/kg ClO2 water; chlorate, methanol and acid linked to library producers; salt cake cut off | D-008 |
| 2026-12-23 | process/, scripts/balance.py, equipment/, safety/hazards.md | balance script, materials, four reactions, three-block flowsheet, BFD and PFD, equipment list, hazard register | issue #1567, D-001 to D-007 |
| 2026-12-23 | folder | scaffolded with `cheme init` | new library entry chlorine-dioxide-1 |
