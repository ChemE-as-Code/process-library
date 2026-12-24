# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-18 | scripts/balance.py, flowsheet, design-basis, reactions, DESIGN.md D-004 to D-007, D-013, D-014, O-2, O-3, O-5, lca/, BFD/PFD; shared lci/mappings.yaml allocation, lci/open tyre compound, markets/carbon-black.yaml | Review fixes: potassium dose read as 26.93 g K+ per m3 (US 5,190,739 A) and converted to 67.6 g KAc/m3 (1.13 kg/h, 9.0 t/a, about 108 ppm; gap about 0.11 g/kg); sulfur retention cited to BREF 4.4.2 (35-50 %, low end); oil analysis no longer said to lie between the patent oils; tail gas H2O/N2 just outside BREF Table 4.8 stated; design-basis tail-gas wording (ratios, wet basis); steam share of useful energy about 43 %; BFD/PFD and LCA regenerated with core b20bbcc (exergy split 79.1/20.9 %); O-3 and AP-42 citations corrected | independent review of #1111 |
| 2026-12-17 | lca/, process.yaml, design-basis, simulation.yaml, DESIGN.md D-001 to D-014, narrative.md, README.md, NOTICE.md; shared registry, market, benchmarks, coverage, lci allocation rule | Gate-to-gate LCI per kg of black with exergy allocation against the exported MP steam, NOx and dust from BREF Table 4.9, oil linked to fcc-1 product:HCO; CC BY 4.0 notice for the Rotterdam dataset; registry entry `carbon-black`, GLO market, four BREF KPIs, coverage rank 192 | concept stage of #1111 (and #1887): LCI and library links |
| 2026-12-17 | process/, scripts/balance.py, equipment list, BFD/PFD | Materials (oil pseudo-component), reactions, flowsheet with 4 blocks (furnace, filter, finishing, tail-gas boiler), element balances and energies by the balance script, F201 as a mechanical separator, equipment list | concept balance on Rotterdam node CB1 and U8-PL (D-002 to D-012) |
| 2026-12-17 | all | Scaffold from `cheme init` and the process.yaml template | start of carbon-black-1 (#1111) |
