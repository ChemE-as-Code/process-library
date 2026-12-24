# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | benchmarks/biopharmaceuticals.yaml, DESIGN.md, README.md, checks/checks.yaml, coverage.yaml | review of PR #584: the medium per kg stated as a lower bound (29.9 g/L comes from a 2 g/L process; the implied amino-acid and glucose use and with them the oxygen uptake and the off-gas carbon dioxide are low), the source's 31 d against 29 d and the 134 h cycle against its "every second day" explained, the Protein A loading (96 % of the binding capacity) called aggressive, the lump component-balance findings accepted so the basic gate is meaningful, the coverage note updated for the wave's ranks | review findings |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case |
| 2026-12-02 | process/, scripts/balance.py | materials with the lumped antibody, host-cell protein, amino-acid and medium components, the six culture reactions, the flowsheet (buffer and medium preparation, seed train and production bioreactor, harvest, capture and hold, polishing, virus filtration, UF/DF and formulation) and the batch arithmetic: column volumes, cycles, buffer recipes and the year averages | the route of SRC-1's CHROM case with SRC-2's column data (D-001, D-004 to D-008) |
| 2026-12-02 | process/recipe.yaml, equipment/, process/design-basis.yaml | the batch recipe (48.27 kg every 134 h, the production bioreactors the bottleneck, 60 batches in 8040 h), the equipment list and the design basis | the batch basis (D-002, D-003, D-009) |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, tests | the Atlas manifest, the public README, D-001 to D-013 with SRC-1 to SRC-6 and the core limits L-1 to L-9; the preliminary gate-to-gate LCI with the single-use consumables and the resins; benchmarks against SRC-2's water and medium per kg; tests/test_monoclonal_antibody_1.py | concept deliverables (#572) |
