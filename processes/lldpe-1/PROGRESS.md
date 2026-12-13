# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-13 | lca/, equipment/, pac/, DESIGN.md, README.md | preliminary LCI written by `cheme assess lca --write` (partial: the backgrounds are the Atlas build's; isopentane a gap), equipment list of the 17 items, derived pac documents, decisions D-001 to D-012 and the source register | issue #1514 |
| 2026-12-13 | process/flowsheet.yaml, process/simulation.yaml | gas loop solved by DWSIM 9.0.5 (Peng-Robinson) with the separator splits copied back into `recovery:`; propagate converged with the tear at S14 and six design specifications; energy closes (residual 0.06 kW) | simulation scope of the brief |
| 2026-12-13 | process/materials.yaml, reactions.yaml, scripts/balance.py | components (polymer per structural unit, 1-hexene, isopentane), reactions, and the bed heat balance, extruder, chiller, silo and flare duties with the molar mass check | the cycle gas and bed balance |
| 2026-12-13 | all | copied from `polyethylene-1` and rewritten for LLDPE | start of the entry |
