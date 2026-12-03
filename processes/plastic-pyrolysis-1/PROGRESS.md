# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | DESIGN.md, README.md, process.yaml | source register SRC-1..11, decisions D-001..D-014 (route with the rotary kiln chosen over a stirred tank, capacity, functional unit, the cut-off point of the waste as an open maintainer decision, the feed, pretreatment, yields and wax reflux, contaminants, gas cleaning, energy, electricity, hazards, LCI, Tier 1 vs Tier 2, benchmarks, consumers), core limits L-1..L-4 (core#410, core#44, core#418, core#407), open inputs; manifest at concept, Tier 2 | record the route, the balances and what core could not do (#647) |
| 2026-12-03 | lca/ | lca.yaml (per kg of raw oil, the bales free, energy allocation with the model's LHVs, IPCC CH4/N2O estimate, exclusions, cut-offs) and mappings (chlor-alkali-1, asu-1); dataset.yaml and the other outputs written by cheme; the Tier 1 dataset removed | the LCI from the flowsheet replaces the Tier 1 inventory (#647) |
| 2026-12-03 | process/, scripts/balance.py, equipment/, plant.yaml, checks/ | design basis, materials (26 components, polymers per repeat unit, oil and wax lumps), reactions (19), flowsheet (4 blocks, 20 steps, wax reflux tear, air specification), simulation.yaml (adiabatic scrubber), balance script (stoichiometry, caustic, energy); BFD/PFD built; equipment list as far as the PFD; the assumptions gate on grep as the other entries | balanced concept PFD (#647) |
| 2026-12-03 | all | scaffold from cheme init (core v1.13.0) into the Tier 1 folder | start of the upgrade (#647) |
