# Progress

Newest first. One line per change: date, sheet or file, what, why.

## 2026-12-25 - concept entry created

Flowsheet, balances and inventory for 1,3-propanediol by aerobic fermentation of
glucose (issue #2064, split from #1424). Route, organism and the yield and titre
bands from US 2004/0152174 A1; the design point inside them, and every recovery,
duty and medium value, ASSUMED (DESIGN.md). Material, component and element
balances close on every block and step; the energy side is the heuristics of
scripts/balance.py. Open items in DESIGN.md: column vapour-liquid equilibrium,
off-gas humidity, product quality, glycerol recovery, batch schedule, no benchmark entry, HAZOP.

Library-level files this entry needed, outside the folder: the `propanediol-1-3` slug in
chemicals/chemicals.yaml; an entry in coverage.yaml (ranked 222 at first, then 223, 224 and 228 as other branches merged; unranked since ADR 0073) and its row in docs/coverage.md; the process in
the four issue forms; `steam-heat` for feed:HEAT in lca/mappings.yaml, because the shared `steam`
slug is per kg and the duty is in kWh; and declared-zero pass_through decisions for AMS, BIO and
PDO in lci/mappings.yaml, the off-gas template's non-volatile components. Checks: cheme validate
0 errors 0 warnings, cheme assess lca --write clean, scripts/build_lci.py strict 0 errors,
tests/test_propane_1_3_diol_fermentation_1.py.


| date | where | what | why |
|---|---|---|---|
