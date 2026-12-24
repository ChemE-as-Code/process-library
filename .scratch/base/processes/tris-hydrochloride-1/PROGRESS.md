# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | scripts/columns.py (new), scripts/heat_integration.py (new), scripts/duties.py, process/flowsheet.yaml (C101 split, Q5, Q6, S16; re-propagated), lca/lca.yaml, lca/, lca/screening/, scripts/lca_sensitivity.py, DESIGN.md D-004, D-006 to D-009, D-011, L-4, L-6, README.md, process.yaml | C-101 simulated stage by stage on an NRTL VLE: the first build's distillate (0.949 mole fraction) was beyond the azeotrope; now 0.84 at R = 1.25 x Rmin (1.76), 29 stages; LP steam 3.37 -> 4.75 kWh/kg, pinch target 4.23; chain 7.03 -> 6.98, chained 8.49 -> 8.44 kg CO2-eq/kg | rigour of the distillation; DWSIM refuses the acid with water (D-011) |
| 2026-12-10 | scripts/lca_sensitivity.py, lca/screening/, DESIGN.md | the sensitivity reads tris-1's unrounded values (lca/screening/chain-sensitivity.csv of tris-1): lower bound 7.53; the screening chain re-run on tris-1's updated dataset; the dryer's time 3.2 h as the recipe gives it | consistency of the documents |
| 2026-12-10 | process/flowsheet.yaml, recipe.yaml, lca/, scripts/, DESIGN.md, README.md, process.yaml | review fixes: 95 % ethanol recovery with make-up and losses (L101, EAIR, EINC); the neutralisation heat (3.33 kW, dT_ad 19.1 K), the salt's solubility (0.56 to 0.9 kg/kg) and the yield (99.2 %) corrected; LCA: incineration CO2, effluent carbon, transport, carbon accounting, CPC; the chain keeps tris-1's own factors and moved to lca/screening/; pin 067587f | independent review of 2026-12-10 |
| 2026-12-10 | lca/, DESIGN.md D-009, scripts/gmp_overhead.py | the LCI (inventory, gaps, results) with the base linked to tris-1 and the acid and ethanol to their library entries (lca/mappings.yaml), project factors, the GMP finishing area as a labelled consumable sub-activity, the chain script | cradle-to-gate carbon footprint (#1404) |
| 2026-12-10 | process/recipe.yaml, DESIGN.md D-003 | the batch recipe (441.9 kg every 7.0 h, 1131 batches a year) | the batch basis |
| 2026-12-10 | process/flowsheet.yaml, scripts/ | calculated flowsheet: two recycles and three design specifications converged; duties by scripts/duties.py; BFD and PFD built | balanced PFD (#1404) |
| 2026-12-10 | process/materials.yaml, process/reactions.yaml, process/flowsheet.yaml (scaffold by scripts/make_flowsheet.py) | components, the neutralisation, the flowsheet of 11 steps | the salt route (ASSUMED, no open source) |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0) | start of the case |
