# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | lca/mappings.yaml (new), DESIGN.md D-008 | feed:ferric-chloride marked `atlas: false` (counted as FeCl3, while the library's producer ferric-chloride-1 and its market count the 40 wt% solution): background market in the default build, ferric-chloride-1 at its FeCl3 content in the open build | ferric-chloride-1 added (#1762) |
| 2026-12-03 | process/, scripts/, lca/datasets/, DESIGN.md D-008, D-012, README.md, process.yaml | the CO2 the ferric chloride releases from the influent's bicarbonate modelled (reaction ALK, 5 mol per mol P, 61.5 g/m3, fossil ASSUMED) instead of excluded; Fe:P 2.0 from the US EPA design manual (pp. 3-4, 3-6) instead of 1.5 ASSUMED (90.7 g FeCl3/m3); 91/271/EEC and the 2024/3019 recast limits re-read; dataset 0.4.0 (#696) | the excluded CO2 was a fifth of the dataset's CO2; the ratio had a source |
| 2026-12-03 | process/, scripts/, lca/datasets/, DESIGN.md D-008, README.md, process.yaml, lci/mappings.yaml, coverage.yaml, benchmarks/wastewater-treatment.yaml | simultaneous ferric chloride precipitation to 1 g P/m3 (#689; reaction PREC, stream S10, 68.0 g FeCl3/m3, dataset 0.3.0); at the batch-10 integration review: 91/271/EEC and the 2024/3019 recast read (SRC-7, SRC-8), BSM1 sized at about 59 500 p.e. so 1 g P/m3 is recorded as an ASSUMED design target, the US EPA's Fe:P range read (SRC-9, 1.5 at its low end), the bicarbonate CO2 (about 43 g/m3) stated in system_boundary.excluded, an effluent P KPI | the effluent's 9.6 g P/m3 dominated the consumers' eutrophication |
| 2026-12-03 | plant.yaml, process/, scripts/, equipment/, lca/datasets/, DESIGN.md, README.md, process.yaml | Tier 1 to Tier 2 concept: the BSM1 plant and influent, lumped reactions fitted to its steady state with IPCC 2019 N2O and CH4, flowsheet solved by core, BSM1's energy conventions; the Atlas dataset written from the flowsheet, same key and basis (D-001 to D-010, L-1 to L-3) | upgrade of the library utility (#45, #124) |
| 2026-12-03 | all | scaffold from cheme init (core 1.13.0) | start of the upgrade |
