# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | lca/, process.yaml, design-basis, simulation.yaml, DESIGN.md D-001 to D-014, narrative.md, README.md, NOTICE.md; shared registry, market, benchmarks, coverage, lci allocation rule | Gate-to-gate LCI per kg of black with exergy allocation against the exported MP steam, NOx and dust from BREF Table 4.9, oil linked to fcc-1 product:HCO; CC BY 4.0 notice for the Rotterdam dataset; registry entry `carbon-black`, GLO market, four BREF KPIs, coverage rank 192 | concept stage of #1111 (and #1887): LCI and library links |
| 2026-12-17 | process/, scripts/balance.py, equipment list, BFD/PFD | Materials (oil pseudo-component), reactions, flowsheet with 4 blocks (furnace, filter, finishing, tail-gas boiler), element balances and energies by the balance script, F201 as a mechanical separator, equipment list | concept balance on Rotterdam node CB1 and U8-PL (D-002 to D-012) |
| 2026-12-17 | all | Scaffold from `cheme init` and the process.yaml template | start of carbon-black-1 (#1111) |
