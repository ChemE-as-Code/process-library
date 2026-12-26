# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-25 | DESIGN.md, balance, flowsheet, diagrams, equipment, metadata and LCA | Agent check of cycle, ammonia and oil, corrected stage efficiency | #1786 |
| 2026-12-12 | scripts/balance.py | the balance output now carries every value the flowsheet cites from it (S3 temperature, S4/S6/S11/S12/S13 pressures, S11/S13 phase); no value changed | CI balance-scripts check (ADR 0027): 8 cited values were missing from the output |
| 2026-12-12 | process.yaml, lca/dataset.yaml, lca/manifest.json | Summary shortened to the schema's 400 characters (same facts, less wording); LCA provenance hash rewritten | registry check: summary too long |
| 2026-12-12 | plant.yaml, process/*, scripts/balance.py, equipment list, lca/*, DESIGN.md, README.md, process.yaml | New concept-stage Tier 2 utility: water-cooled two-stage ammonia plant with an open flash intercooler, 55 wt% glycol brine -25/-30 degC, 1000 kW, COP 2.04 (optimistic at the stages' pressure ratio of 3.92, D-003), ammonia losses from the IPCC GPG industrial-refrigeration ranges; LCI generated (id ammonia-brine-chiller-brine-at-minus-30c) | library ADR 0049: the -30 degC level for the 4 brine and refrigerant duties at -20 to -30 degC that were gaps |
