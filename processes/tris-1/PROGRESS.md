# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | process/flowsheet.yaml, recipe.yaml, reactions.yaml, lca/, scripts/, DESIGN.md, README.md, process.yaml | review fixes: 95 % methanol recovery with make-up and losses (L301, L401, MUF, MLAIR, MLINC); evaporator E-301 and a 30 % impurity purge (yield 87 %); C-301 bottoms at the bubble point with a concentrate cooler; chilled-water utility for R-101 and R-201; dosing 3 h and 5 h; FORMRED ASSUMED with no source; LCA: incineration CO2, effluent carbon, transport, purified water, GMP sub-activity, carbon accounting (AR6, fossil and biogenic), CPC and ISIC 2011; screening chain moved to lca/screening/ with the methanol make-up, a syngas estimate and the nitromethane-1 arithmetic; steam range 5.8 to 9.4 kWh/kg; source corrections; pin 067587f | independent review of 2026-12-10, findings 1 to 17 |
| 2026-12-10 | lca/, DESIGN.md D-012, README.md | the LCI (inventory, gaps, results) with the library entries as Atlas links (lca/mappings.yaml), project factors, consumables per batch, the nitromethane placeholder estimate (scripts/nitromethane-proxy/) and the chain script scripts/lca_chain.py | cradle-to-gate carbon footprint (#1404) |
| 2026-12-10 | process/recipe.yaml, equipment, DESIGN.md D-003 | the batch recipe (2399 kg every 9.5 h, 834 batches a year), vessels sized, external pump-around exchangers for the dosing's peak duty | the batch basis |
| 2026-12-10 | process/flowsheet.yaml, scripts/ | calculated flowsheet: four recycles and five design specifications converged; duties by scripts/duties.py; reactor-hazard screen, kLa check (scripts/kla_check.py), solubility cross-check (scripts/solubility_check.py) | balanced PFD (#1404) |
| 2026-12-10 | process/materials.yaml, process/reactions.yaml, process/flowsheet.yaml (scaffold by scripts/make_flowsheet.py) | components, the seven reactions of the two steps (ASSUMED rate laws), the flowsheet of 25 steps; BFD and PFD built | the route of CN113200877A (#1404) |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) | start of the case |
