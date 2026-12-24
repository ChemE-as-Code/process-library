# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | README.md, DESIGN.md D-008 | Linking and Operating range: the colder consumers now link the ADR 0049 levels (utility-ice-water, utility-brine-minus-15, utility-brine-minus-30), not this chiller; the stale "no library plant links it" text replaced | library cold levels; no change to this dataset |
| 2026-12-12 | DESIGN.md D-008 | Consumers paragraph: library ADR 0048 added the shared `chilled-water` treatment entry with this product's 6 degC range; six consumers at 6 to 10 degC link this dataset, the 32 colder ones stay gaps | library-wide chilled-water link; no change to this dataset |
| 2026-12-03 | plant.yaml, process/*, scripts/balance.py, lca/*, equipment list, DESIGN.md, README.md, process.yaml | Tier 1 -> concept-stage Tier 2: water-cooled R-134a screw chiller, 1000 kW, refrigeration circuit balanced by core, COP 5.46 from the ASHRAE 90.1 Path A minimum (FEMP table), refrigerant losses counted (IPCC GPG ranges); LCI generated with the Tier 1 dataset's id, uuid, product key and basis; Tier 1 dataset removed | close the Tier 1 gap (refrigerant losses not counted) and source the COP (process-library#45) |
