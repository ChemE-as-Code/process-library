# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | DESIGN SRC-1 SRC-4a SRC-4b D-004 D-005 D-007 D-012, scripts/sensitivity.py, scripts/b12_lca.py, lca/ | SRC-1's examples use a maltose medium (beet molasses 140-163 mg/L there): stated, with a titre 0.163 kg/m3 sensitivity case; SRC-4a's 77.7-88 % are overall yields, not resin step yields, and its eluents corrected; SRC-4b converts on the loaded adsorbent; cobalt 0.2477 kg Co per kg CoCl2.6H2O (was 0.2472) | the patents checked on Google Patents against what the entry cited them for |
| 2026-12-10 | scripts/b12_lca.py, lca/, DESIGN D-005 D-010 D-012, README, process.yaml | GMP air heating and steam-in-place on the boiler's unused heat (core's calculated duty, 72.5 % of the LHV) plus the surplus biogas fired, 0.76 kWh/kg purchased gas-steam shortfall, no surplus-biogas credit; fermenters 2.08 MWh/kg with the seed train; result 2495.4 kg CO2e/kg, sensitivity 1715-3203 | the boiler's real duty is below the 90 % it was sized at, and the docs quoted 1.98 MWh without the seed train |
| 2026-12-10 | all | review fixes F1-F18: acid release and neutralisation (D-006), all site heat on the plant's own biogas with 1.5 % fugitive methane (D-010), compressor basis and the circular kLa margin stated (D-005), Y_p/s, m_s, compressor and slip in the sensitivity, effluent concentrations and 'not demonstrated' (D-010), factors upgraded (Ember, IPCC 2006, ESIG/OSPA, Cobalt Institute), citations corrected, coverage.yaml entry and tests/test_cyanocobalamin_1.py, shared plant formats (cheme migrate), LF output | independent review of c06cbfdf; everything at the pinned core 067587fa |
| 2026-12-10 | lca/, scripts/b12_lca.py, scripts/sensitivity.py, checks/ | screening LCA (climate change, ASSUMED proxy factors), the sensitivity of the result, PMI, cobalt and carbon balances | LCI and LCA of the issue's checklist (D-011 to D-013) |
| 2026-12-10 | process/recipe.yaml | batch recipe: 16 fermenters, 628 batches, 13.375 h cadence, seed train | batch basis (D-003) |
| 2026-12-10 | scripts/b12_calc.py, b12_build.py, process/ | the batch arithmetic, components, reactions, flowsheet with fermenter, two columns, crystalliser, dryer, solvent loop, digester | balanced PFD (D-004 to D-010) |
| 2026-12-10 | all | scaffold from cheme init (core 2513faf) | start of the case, issue #1406 |
