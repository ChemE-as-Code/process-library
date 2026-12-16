# Progress

Newest first. One line per change: date, file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-16 | process/, process.yaml, DESIGN.md, coverage.yaml (library) | review fixes: laboratory fed-batch caveat in the design basis, narrative and notes, yield unit stated once as sourced (g/g), main product inventory_key, off-gas oxygen 17 % consumed, narrative sections, coverage entry | independent review |
| 2026-12-16 | all, chemicals/chemicals.yaml (library) | entry built from the sourced concept draft (balances unchanged): conventions of cheme-as-code 1.17.0, main product `l-lysine` listed (registry entry added), unit of the 55 % yield settled from the strain paper (Becker et al. 2011, 0.55 g/g), D-010 (no DWSIM: fermentation and solids broth) | candidate issue #1442 |
| 2026-12-10 | all | first build: materials, reactions, flowsheet (2 blocks, 7 steps, 16 streams, 6 design specs), design basis, narrative, DESIGN.md | first concept build from the Ullmann article (#1442); balances close, `cheme validate` 0 errors, 0 warnings |
