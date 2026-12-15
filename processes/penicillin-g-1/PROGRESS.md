# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-15 | layout/site-plan.yaml, layout/equipment-placement.yaml, layout/structures.yaml, layout/zones.yaml, DESIGN.md | The plot plan, all 96 items placed, two steel frames, the hazardous, crane and laydown zones; decisions D-032 to D-035 and open items OI-6 to OI-9 | the last concept gate: all seven now pass. Placing the fermenter exhaust filters showed their 5 m oxygen-deficient zone swallowing the deck they are changed on, which is where the exhaust stack of D-035 comes from |
| 2026-12-15 | DESIGN.md, checks/checks.yaml | Decisions D-001 to D-031, limits L-1 to L-19, the source register and five open items; the assumptions-marked gate given a portable command | the design's reasons in one place. The register is incomplete after a context loss: OI-1 records that, and that SRC-6 is cited for two unrelated claims |
| 2026-12-15 | equipment/equipment-list.yaml, plant.yaml, process/BFD.xml, process/PFD.xml | 96 tagged items on five P&ID sheets; the sheets and the generated diagrams declared | every flowsheet link now resolves and the P&IDs have something to be drawn from |
| 2026-12-15 | process/flowsheet.yaml | Steam duty Q1 corrected from 760 to 286 kW | its note had the 72 % regenerative recovery and the remainder the wrong way round; LP steam falls from 2285 to 1811 kW |
| 2026-12-15 | process/recipe.yaml, process/solutions.yaml, process/flowsheet.yaml | Batch recipe with the three-stage seed train and the cleaning solutions; the fermenter count cut from ten to nine | writing the turnaround out showed the sterilisation in place is 3.5 h, not the 18 assumed, so 34 h of the 72 h turnaround was slack and one 337 m3 fermenter was bought for nothing |
| 2026-12-15 | process/design-basis.yaml | Capacity, every feed and product with its quantity per kg of product, the four utilities and the route's assumptions | the concept's design basis, which the stage gates and every later document refer back to |
| 2026-12-15 | process/flowsheet.yaml | Air compressors K201 and aftercooler E202 drawn as their own steps, with S9B and the duties Q14 and Q15 | their 4 MW is half the plant's power and their heat is rejected outside the broth, so it must not sit in the fermenter's chilled-water duty |
| 2026-12-15 | process/flowsheet.yaml, process/reactions.yaml, process/materials.yaml | Metabolic heat put on each aerobic reaction's own oxygen at 460 kJ/mol, ideal-gas data fitted for the five gases, and Q2 and Q5 left to the energy balance | the fermenter's cooling duty now comes out of the flowsheet itself (13 456 kW), with `cheme process fermenter` as an independent check instead of the only source |
| 2026-12-15 | process/flowsheet.yaml | Filter-dryer carry-over tightened to 0.05 % of the butyl acetate and 0.1 % of the methanol | the product held 8500 ppm of butyl acetate, above the 5000 ppm ICH Q3C class 3 limit; now 2240 ppm |
| 2026-12-15 | process/materials.yaml | NUT given an ASSUMED protein-like formula and the wide `process` template added | a component without a formula blocks every component balance, which the basic gate needs |
| 2026-12-15 | process/reactions.yaml | Growth, product, maintenance, oil and precursor-oxidation reactions and the potassium-salt metathesis, conversions calibrated to the industrial records | the concept's net stoichiometry; no kinetics are published (L-4) |
| 2026-12-15 | process/materials.yaml | Components, the mycelium and medium lumps, and the three stream templates | the process model's component basis |
| 2026-12-15 | (repository) | Folder created from templates/process and `cheme init` on cheme-as-code 1.17.0 | new library entry for issue #1541 |
