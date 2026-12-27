# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-23 | lca/lca.yaml, lca/mappings.yaml, lca/ (rewritten), process.yaml, process/design-basis.yaml, README.md, DESIGN.md | the 75 wt% monochloroacetic acid solution (feed:MCAF) linked to the new library producer chloroacetic-acid-1, kg for kg, in place of the shared background entry, which counts 100 % acid and overstated it; no flowsheet number changed | D-011; process-library#911 |
| 2026-12-12 | lca/lca.yaml, lca/mappings.yaml, lca/ (rewritten), process.yaml, DESIGN.md | chilled water (product:CHW, 7 degC) no longer a gap: the library's shared treatment entry chilled-water links it to the Atlas utility-chiller | D-011; library ADR 0048 |
| 2026-12-10 | library files: chemicals/chemicals.yaml, coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/nitrogen-organics.yaml | registry entries glycine, chloroacetic-acid, hexamethylenetetramine (PubChem identifiers); coverage entry glycine (rank 152, variants mca-hmt, strecker, hydantoin); two KPIs recorded as no_open_reference and bound | shared rows (#1443) |
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md | preliminary gate-to-gate LCI from the flowsheet (ammonia and methanol linked to ammonia-1 and methanol-1, LP steam as heat; MCA, HMT and chilled water gaps; mass allocation glycine/ammonium chloride); Atlas manifest, public README; source register SRC-1 to SRC-10, decisions D-001 to D-011, limits L-1 to L-6 | concept deliverables (#1443) |
| 2026-12-10 | process/, scripts/glycine_balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet: ammonia vaporiser, conversion reactor (CRC heats of reaction), core's methanol drown-out crystallizer, centrifuge with methanol wash and dryer, methanol column as a component split, core's vacuum evaporative NH4Cl crystallizer, centrifuge and dryer, catalyst liquor recycle with purge, condensate as dilution water; six design specifications, two tears; duties from core and the script; BFD/PFD; reactor-hazard screen | Tier 2 concept entry from open patents (#1443) |
| 2026-12-10 | all | scaffold from cheme init (core pin 067587fa) | start |
