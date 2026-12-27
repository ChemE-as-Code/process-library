# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | lca/lca.yaml (ferric-chloride proxy note), lca/ | the effluent's ferric chloride is linked to ferric-chloride-1 at its FeCl3 content (lca/mappings.yaml `content`, 1/0.4 kg of solution per kg FeCl3) | ferric-chloride-1 added (#1762) |
| 2026-12-10 | lca/, scripts/lca_chain.py, lca_range.py, evaporator_options.py, lca/screening/, DESIGN.md D-014, D-016, D-018, D-019, L-11, README.md | consumables given proxy factors (lower bound 49.7 -> 58.2); thiamine-1's chain, HCl and methanol linked in a screening chain (best 92.5, range 80 to 137); E-502 with two and three effects and MVR simulated (single effect kept as base); azeotrope check | the climate result was a lower bound without the thiamine; E-502 is 46 % of it |
| 2026-12-10 | lca/, DESIGN.md D-014 to D-016, scripts/ | screening LCA with published/proxy factors, sensitivities, balance and unit-model scripts | stage 7 deliverables (#1405) |
| 2026-12-10 | process/, equipment/, process.yaml, README.md, DESIGN.md | components, reactions, flowsheet with energy streams, recipe, columns, hazards, metrics; BFD and PFD built | concept deliverables (#1405) |
| 2026-12-10 | all | scaffold from cheme init (core main after 1.14.0) | start of the case |
