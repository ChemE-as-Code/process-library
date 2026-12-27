# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-27 | `DESIGN.md`, `README.md`, `process.yaml`, `process/`, `lca/lca.yaml` | the reactor's 3.08 mol O2/mol attributed to US 8,357,334 B2 Table 1, not to US 5,719,045 Example 2b (whose feed gas is 1:1.9:1.5); D-004 records the combined operating basis as ASSUMED, with a source-by-input table and an Open item; Ullmann SRC-9 added with section, pages, read status (not read) and reuse limits | PR review of #1522: the oxygen ratio was credited to the wrong patent and the issue's route-only citation was missing |
| 2026-12-27 | `lca/`, `README.md`, `DESIGN.md`, `PROGRESS.md` | preliminary materials-only LCI (`lca/lca.yaml`, `lca/mappings.yaml`, outputs by `cheme assess lca --write`), the source register and D-001 to D-011, the entry README | the issue's LCI, decision and documentation deliverable (#1522) |
| 2026-12-27 | `process/flowsheet.yaml`, `equipment/equipment-list.yaml` | caustic soda and sulfuric acid bought at 50 wt% and 98.5 wt% and diluted on site in M-501 and M-601 (new feed RWF, streams S29 to S32) | so both reagents link to their library producers kg for kg without a strength mismatch (D-010) |
| 2026-12-27 | `process/`, `equipment/`, `plant.yaml`, `process.yaml` | the concept flowsheet: materials, reactions, catalysts, 8 design specs, 2 tears, 15 steps, 32 streams, the equipment list, the narrative, the design basis, the BFD and PFD, the Atlas manifest | the issue's Tier 2 concept flowsheet deliverable (#1522) |
