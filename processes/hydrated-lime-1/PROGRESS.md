# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | processes/bromine-1, processes/potassium-permanganate-1 lca/mappings.yaml (library) | feed:LIME linked to this dataset at its Ca(OH)2 content (`content`, ADR 0043) instead of the Tier-0 `calcium-hydroxide` entry | D-013; kept because the strict LCI build stays green |
| 2026-12-17 | benchmarks/cement-lime.yaml, markets/calcium-hydroxide.yaml, coverage.yaml, docs/coverage.md, tests/test_markets.py (library) | KPIs `hydrate-water-per-cao` (BREF about twice stoichiometric, explained) and `hydrate-electricity` (BREF 5-30 kWh/t); RER market with this supplier; coverage rank 192 `hydrated-lime` (provisional), lime's note updated | D-014, issue #1617 |
| 2026-12-17 | lca/ (lca.yaml, mappings.yaml, generated files), process.yaml | preliminary cradle-to-gate LCI per kg of hydrate (`cheme assess lca --write`); quicklime from lime-1, grit to inert landfill, stack dust a gap | D-011 |
| 2026-12-17 | scripts/balance.py, process/flowsheet.yaml | hydrator energy balance with the NASA Glenn data (heat of hydration 1.162 MJ/kg CaO vs BREF 1.14); water, air, power and shell loss cited by the flowsheet (ADR 0027); mass balance propagated by core with the spec `rate` and the tear S9 | D-005 to D-010 |
| 2026-12-17 | process/, equipment/, DESIGN.md, README.md | design basis, materials, reactions, flowsheet (4 blocks, 7 steps), BFD and PFD built, equipment list, narrative, decisions D-001 to D-014 with the source register and the ASSUMED register | issue #1617, open sources (CLM BREF, US 8 673 226 B2, Cimprogetti brochure, NASA TM-4513, NIST WebBook) |
| 2026-12-17 | all | scaffold from `cheme init` (cheme-as-code 1.17.0) | start of the case |
