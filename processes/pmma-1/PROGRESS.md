# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-31 | DESIGN.md D-014, README.md, process.yaml, LCA provenance hashes, deployments/pmma.yaml, tests/test_pmma_1.py | Document feed and pellet grade, compare three sites and verify the methyl acrylate dataset link | #1217 route evidence and boundary |
| 2026-12-13 | lca/mappings.yaml, lca/lca.yaml, lca/ outputs, process.yaml, README.md, DESIGN.md D-011 | methyl acrylate (feed:SC) relinked from the estimate proxy to acrylate-esters-1's methyl case; the proxy removed from lci/mappings.yaml | acrylate-esters-1 merged in the same pull request makes it |
| 2026-12-13 | DESIGN.md, README.md, process.yaml; library coverage.yaml, chemicals/chemicals.yaml, lci/mappings.yaml, benchmarks/polymers.yaml, tests/test_pmma_1.py, tests/test_registry.py | decisions D-001 to D-012 with the source register (SRC-1 to SRC-9) and limits L-1 to L-5; the public README and manifest; registry entries methyl-acrylate, polymethyl-methacrylate, di-tert-butyl-peroxide, n-dodecyl-mercaptan; the methyl-acrylate estimate proxy; PMMA KPIs as no_open_reference; coverage | concept deliverables (#1217) |
| 2026-12-13 | lca/lca.yaml, lca/mappings.yaml, lca/ outputs | preliminary gate-to-gate LCI per kg of pellets: MMA to methyl-methacrylate-1, methyl acrylate to an estimate proxy, hot oil as heat from natural gas, initiator and mercaptan to the shared specialty additive, purge and vent to incineration and thermal oxidation | the LCI of the PFD |
| 2026-12-13 | process/simulation.yaml, simulation-run.json | DWSIM (Peng-Robinson) model of the monomer recovery: booster, mixer, condenser, receiver, purge splitter; methyl acrylate mapped to ethyl acetate | monomer recovery simulated, polymer a lump outside it |
| 2026-12-13 | equipment/equipment-list.yaml, process/design-basis.yaml | 11 items with ASSUMED sizes (residence times of 2 and 3 h, no rate law); the design basis | PFD links resolve; concept gate |
| 2026-12-13 | process/materials.yaml, reactions.yaml, flowsheet.yaml, BFD.xml, PFD.xml, scripts/pmma_balance.py | components MMA, MA, PMMA, PMA (per repeat unit), two polymerisations, 3 blocks, 12 steps; specs `rate` (60 kt/a) and `purge` (2 wt% of pellets) with the tear S2; the independent balance script | concept PFD |
| 2026-12-13 | (all) | scaffold from polystyrene-1 (core 1.17.0, pin 0168cdd) | start of the case (#1217) |
