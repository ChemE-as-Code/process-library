# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | lca/, DESIGN.md D-009, scripts/gmp_overhead.py | the LCI (inventory, gaps, results) with the base linked to tris-1 and the acid and ethanol to their library entries (lca/mappings.yaml), project factors, the GMP finishing area as a labelled consumable sub-activity, the chain script | cradle-to-gate carbon footprint (#1404) |
| 2026-12-10 | process/recipe.yaml, DESIGN.md D-003 | the batch recipe (441.9 kg every 7.0 h, 1131 batches a year) | the batch basis |
| 2026-12-10 | process/flowsheet.yaml, scripts/ | calculated flowsheet: two recycles and three design specifications converged; duties by scripts/duties.py; BFD and PFD built | balanced PFD (#1404) |
| 2026-12-10 | process/materials.yaml, process/reactions.yaml, process/flowsheet.yaml (scaffold by scripts/make_flowsheet.py) | components, the neutralisation, the flowsheet of 11 steps | the salt route (ASSUMED, no open source) |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) | start of the case |
