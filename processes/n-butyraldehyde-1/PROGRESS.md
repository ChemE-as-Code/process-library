# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | `lca/lca.yaml`, `lca/mappings.yaml`, `lca/` (regenerated), DESIGN.md D-009 and SRC-10, process.yaml, README | rhodium lost counted as a consumable at the open upper bound (< 1 ppb of the aldehyde made, basis ASSUMED), linked to rhodium; TPPTS make-up a catalyst cut-off with its reason; the ASSUMED 5 % purge kept, with a trial showing a sourced vent rate cannot be transferred (follow-up #1764) | owner's decisions on the review: quantify the rhodium if an open source exists; replace the purge only with a sourced value |
| 2026-12-12 | `process/simulation.yaml`, DESIGN.md D-005 and D-008 | NRTL recorded as the accepted substitution for UNIFAC; the 98.7 wt% product grade and the temperature-consistent column pressures recorded as decided, the merchant rerun column a named unmodelled variant | owner's decisions on the review |
| 2026-12-12 | `process.yaml` summary, `lca/dataset.yaml`, `lca/manifest.json` | summary shortened below the schema's 400 characters; LCA files re-written | `build_catalog.py --strict` refused the summary as too long |
| 2026-12-12 | `process/flowsheet.yaml` S21, BFD, PFD, `pac/simulation-basis.yaml`, `lca/manifest.json` | the product stream's title gives the model's 98.7 wt% instead of the patent's 98.8 wt%; sheets rebuilt | the title stated the source's grade, not the stream's |
| 2026-12-12 | `lca/`, `DESIGN.md` D-009 | preliminary gate-to-gate LCI per kg of n-butanal product, mass allocation with isobutanal, propylene to propylene-pdh-1 and make-up water to deionised water; synthesis gas and off-gas left as gaps; consumer trimethylolpropane-1 linked | issue #1735: an n-butanal dataset for trimethylolpropane-1 |
| 2026-12-12 | `process/simulation.yaml`, `process/flowsheet.yaml` | C-102 (shortcut, reflux 70) and E-102/E-103 solved in DWSIM 9.0.5 with NRTL, the oxo section excluded; duties filled | the column needs a property package; NRTL vs the recommended UNIFAC left open (D-008) |
| 2026-12-12 | `scripts/balance.py`, `process/flowsheet.yaml` | the oxo section's duties and powers (Q1 from DWSIM to R-101's heat, Q18, Q17, Q4, P1, P6, P3), every closure 0 kW | core has no property package for the oxo section (D-007, L-2) |
| 2026-12-12 | `process/*.yaml`, `process/BFD.xml`, `process/PFD.xml`, `equipment/equipment-list.yaml` | the oxo section of 2-ethylhexanol-1 with a product terminal for C-102's bottoms (98.7 wt% n-butanal) and no rerun column; propagated with three specs and two tears; BFD and PFD built | a process of its own, since a design case cannot change the product (D-001, D-005) |
| 2026-12-12 | folder | created from `templates/process` and `cheme init` | issue #1735 |
