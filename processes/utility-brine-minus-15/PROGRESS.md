# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-25 | DESIGN.md | Agent check of cycle, ammonia and oil | #1786 |
| 2026-12-12 | scripts/balance.py | the balance output now carries every value the flowsheet cites from it (S3 temperature, S4/S6/S11/S12/S13 pressures, S11/S13 phase); no value changed | CI balance-scripts check (ADR 0027): 8 cited values were missing from the output |
| 2026-12-12 | process.yaml, lca/dataset.yaml, lca/manifest.json | Summary shortened to the schema's 400 characters (same facts, less wording); LCA provenance hash rewritten | registry check: summary too long |
| 2026-12-12 | plant.yaml, process/*, scripts/balance.py, equipment list, lca/*, DESIGN.md, README.md, process.yaml | New concept-stage Tier 2 utility: water-cooled two-stage ammonia plant with an open flash intercooler, 40 wt% glycol brine -10/-15 degC, 1000 kW, COP 2.86, ammonia losses from the IPCC GPG industrial-refrigeration ranges; LCI generated (id ammonia-brine-chiller-brine-at-minus-15c) | library ADR 0049: the -15 degC level for the 16 brine and chilled-water duties at -15 to 0 degC that were gaps |
