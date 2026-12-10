# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | process/, scripts/balance.py, lca/, DESIGN.md, README.md, process.yaml, shared files | independent review fixes: the UNIDO plant is MOTIM (Mosonmagyarovar); acid trim R401 (reaction TRIM, spec trim, feed ACL) dissolves the melt's unreacted hydrate in the liquid alum; acid named the limiting reagent (hydrate 2.2 % excess); Q01 described as the net duty (heat of reaction 1531 kW); 388 K ASSUMED with US 4 332 778 A as an analogue; D-006 note on the single boiling train; WBCSD note on the allocation; registry grade section 2.4.1; sulfuric-acid feeds aluminium-sulfate in coverage; merged main (#1444) and `cheme migrate --to plant-formats`; LF line endings | review of #1430 |
| 2026-12-10 | library shared files (chemicals/chemicals.yaml, coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/inorganic-chemicals.yaml, tests/test_aluminium_sulfate_1.py) | registry entries aluminium-hydroxide and aluminium-sulfate with the grades solid-17 and liquid-alum; coverage rank 152 (provisional); the REFERENCE row and counts; three benchmark KPIs bound to UNIDO 1991 Table 4.1-4; the folder's test | shared-file rows of a new entry (#1430) |
| 2026-12-10 | DESIGN.md, README.md, process.yaml | source register SRC-1..9, decisions D-001..D-011 (route, capacity, feeds, reaction and heat, evaporation, products, utilities, model, hazards, LCI, allocation), limits L-1..L-3, ASSUMED values, open items | concept deliverables (#1430) |
| 2026-12-10 | lca/ | lca.yaml (allocation by Al2O3 with its deviation, exclusions, cut-offs) and mappings (sulfuric-acid-1, steam as heat); outputs written by cheme | preliminary LCI (#1430) |
| 2026-12-10 | process/, scripts/balance.py, equipment/, plant.yaml | design basis, materials (4 components), reactions (1), flowsheet (4 blocks, 10 steps, 3 design specifications), narrative, balance script (balance-output contract), equipment list; BFD/PFD built | concept balance (#1430) |
| 2026-12-10 | all | scaffold from cheme init (core v1.14.0, 067587fa) and the library template | start of the clean-room entry (#1430) |
