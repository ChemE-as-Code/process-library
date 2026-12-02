# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | library shared files (chemicals/chemicals.yaml, coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/nitrogen-organics.yaml, .github/ISSUE_TEMPLATE forms 1 to 4), processes/polyamide-66-1 (lca/mappings.yaml, lca/lca.yaml and outputs, process.yaml, DESIGN.md, PROGRESS.md) | registry slug adiponitrile; coverage item hexamethylenediamine at the provisional rank 140; the REFERENCE row; KPIs hmda-specific-adiponitrile (bound to US 3 758 584 A's yields) and hmda-specific-hydrogen (no open reference); the folder in the forms' Process dropdown; polyamide-66-1's diamine linked to this entry's product | issue #577: the entry's shared rows and its consumer's link |
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/ | preliminary gate-to-gate LCI (hydrogen to hydrogen-1, caustic soda to chlor-alkali-1, MP steam as heat; adiponitrile, off-gas, cuts and Raney nickel gaps), the Atlas manifest, the public README, D-001 to D-010 with the core features used and limits L-1 to L-5, the equipment list | concept deliverables (#577) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py | energy streams: R-101's duty written by propagate from the liquid-basis heats of reaction, the three columns' reboilers and condensers from Underwood's minimum reflux and ASSUMED reflux factors, the product cooler, the circulator and the pumps, the circulator's and mixers' temperatures from the script (D-008) | the duties core does not calculate |
| 2026-12-02 | process/ | materials with liquid heat capacities and the gases' ideal-gas data, five reactions, the flowsheet: three design specifications (rate with the caustic and water as followers, hydrogen circulation, purge), the recycle-gas tear, R101 by selectivities, six component separators (D-003 to D-007) | the low-pressure Raney nickel route (US 3 821 305 A, US 9 446 373 B2) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case (#577) |
