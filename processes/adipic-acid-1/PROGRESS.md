# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2027-01-01 | process/, scripts/balance.py, lca/, process.yaml, README.md, DESIGN.md, tests | model redundant catalytic abatement and retain IPCC Tier 1 availability as a sensitivity | #1844 |
| 2026-12-03 | lca/, process.yaml, README.md, DESIGN.md, equipment/, tests, benchmarks, coverage, polyamide-66-1 | preliminary gate-to-gate LCI (cyclohexanone to cyclohexanone-1, nitric acid to nitric-acid-1, steam as heat, stack emissions by component); the two Tier 1 datasets removed; the Atlas manifest, the public README, D-001 to D-014, L-1 to L-4, O-1 to O-5; the equipment list; benchmark bindings moved to the new dataset; polyamide-66-1's adipic acid relinked | concept deliverables (#600) |
| 2026-12-03 | process/flowsheet.yaml, scripts/balance.py | energy streams: R-301's heat to C-201 (Q3 by propagate through `energy_port`), the reboilers, condensers, crystallisers, dissolver, dryer and drives from the script; C-201's and K-201's fractions set by hand for US 5,210,297's mother liquor (D-006, D-009, L-1) | the duties core does not calculate |
| 2026-12-03 | process/ | materials with liquid heat capacities, the six reactions, the flowsheet: three design specifications, two tears, seven component separators (D-002 to D-010) | the EPA/AP-42 nitric acid oxidation route |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) over the manifest-only entry | upgrade to Tier 2 (#600) |
