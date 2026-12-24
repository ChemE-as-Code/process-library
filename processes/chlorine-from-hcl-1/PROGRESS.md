# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | DESIGN.md SRC-13 and D-004, process.yaml references | package versions, the method of each property, the scripts that use it and the underlying works, none of them read here; chlorine's heat capacity is extrapolated above 440 K, effect quantified; no value changes | review of #1487: library ADR 0037 |
| 2026-12-24 | DESIGN.md D-010, scripts/balance.py, tests/test_chlorine_from_hcl_1.py | closure stated separately for the full-precision balance (0.001 kg/h, now enforced by the script) and the six-digit flowsheet (0.1 kg/h, found 0.0671; the test uses it for mass and every element); no stream changes | review of #1487: the flowsheet does not meet 0.001 kg/h |
| 2026-12-24 | scripts/balance.py, scripts/check_product_liquid.py, process/flowsheet.yaml, process/PFD.xml, lca/ | S25 at the bubble point of the stripper's product mixture (326.61 K, was 328.15 K for pure chlorine), from the flash that gives h_prod; new check script; no duty or flow changes | review of #1487 |
| 2026-12-24 | library shared files (coverage.yaml, docs/coverage.md, benchmarks/chlor-alkali.yaml, markets/chlorine.yaml, issue forms, tests) | rank 215 (213 and 214 were taken on main); three KPIs; the technology market hydrogen-chloride-oxidation; the Process dropdown; the entry's own test | issue #1487 |
| 2026-12-24 | lca/ | lca.yaml (per kg of chlorine, no allocation, catalyst metals, ruthenium a stated gap), mappings.yaml (tdi-1 HCl, asu-1 oxygen); outputs written by cheme | the LCI of the entry |
| 2026-12-24 | DESIGN.md, README.md, process.yaml, process/narrative.md | source register, decisions D-001 to D-014, limits, open items | record the route and the sources |
| 2026-12-24 | process/, scripts/, equipment/, plant.yaml | design basis, materials, reactions, flowsheet (7 blocks, 21 steps), simulation modes, balance and equilibrium scripts, equipment list; BFD and PFD built | balanced concept PFD |
| 2026-12-24 | all | scaffold from cheme init (core 1.17.0) | start of the entry (#1487) |
