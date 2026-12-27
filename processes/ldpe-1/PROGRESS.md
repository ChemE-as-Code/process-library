# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | scripts/decomposition_screen.py, DESIGN.md D-009 | the inventory and the constant-volume pressure on one basis (closed tube, 520 K, ethylene and melt each with its volume; 6.2 t instead of 5.8 t); pressure given for three stated gas volumes; the claim that the ideal-gas pressure is a floor removed | review of #1513 |
| 2026-12-24 | lca/, equipment/, pac/, DESIGN.md, README.md | preliminary LCI written by `cheme assess lca --write` (partial: the backgrounds are the Atlas build's), equipment list of the 17 items, derived pac documents, decisions D-001 to D-011 and the source register | issue #1513 |
| 2026-12-24 | scripts/decomposition_screen.py | hand screen of an ethylene decomposition and the inventory released (D-009); not a relief design | safety scope of the issue |
| 2026-12-24 | process/flowsheet.yaml, scripts/balance.py, process/BFD.xml, process/PFD.xml | material balance solved by propagate (four design specifications, the tear at S8); compressors, let-downs and the reactor's heat balance on the reference equation of state of ethylene; the monomer loop's energy closes within 0.014 % of the heat released | the balances of the concept stage |
| 2026-12-24 | process/materials.yaml, reactions.yaml, design-basis.yaml | components (polymer per structural unit, propionaldehyde), conversions, design basis | start of the entry, after `polyethylene-1` and `lldpe-1` |
