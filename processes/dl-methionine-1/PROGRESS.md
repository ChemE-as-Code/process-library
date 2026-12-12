# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | lca/mappings.yaml, lca/lca.yaml, process.yaml, DESIGN.md D-003, D-014, I-09 | feed:HCNF linked to the new producer hydrogen-cyanide-1 in the Atlas build at its HCN content (ADR 0043, fraction 0.995); dataset version 0.3.0; LCA files regenerated (text only, local result unchanged) | issue #1445: HCN was a gap |
| 2026-12-12 | lca/mappings.yaml, lca/lca.yaml, process.yaml, DESIGN.md | feed:ACRF linked to the new producer acrolein-1 in the Atlas build at its acrolein content (ADR 0043, fraction 0.971145), next to main's methanethiol-1 link; dataset version raised once more; LCA files regenerated (text only, local result unchanged) | issue #826 |
| 2026-12-12 | lca/mappings.yaml, lca/lca.yaml, process.yaml | feed:MESHF links the Atlas producer methanethiol-1 (product:MESH); LCA outputs rewritten (texts only, core's study unchanged) | methanethiol-1 (#1700) now exports the mercaptan |
| 2026-12-10 | all | review fixes: MMP loop (circulation, bubble-point MTT), mercaptan per MMP formed, potassium level 2.8 mol/mol and 21 % evaporation, NBS/assumed reaction heats, KOH counted as KOH, D-016 hazards, solubility check, gate-to-gate LCI, LF line endings, entry test; merged main, plant formats | independent review of d85d43a9 |
| 2026-12-10 | lca/, process.yaml | preliminary gate-to-gate LCI per kg methionine (cheme assess lca --write); Atlas links in lca/mappings.yaml; acrolein, mercaptan, HCN, KOH lye and three treatments are gaps | D-014 |
| 2026-12-10 | process/flowsheet.yaml, scripts/balance.py | two tears and seven design specifications converged; reactor duties by core, the rest by the balance script (ADR 0027 contract checked); R-101 hazard MTT | D-009 to D-013 |
| 2026-12-10 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (5 blocks, 19 steps), BFD and PFD built, equipment list, narrative, decisions D-001 to D-015 with the source register | issue #1441, clean-room build from open sources |
| 2026-12-10 | chemicals/chemicals.yaml (library) | acrolein, methanethiol, methionine added (PubChem identities) | registry slugs for the chemistry of process.yaml |
| 2026-12-10 | all | scaffold from cheme init (cheme-as-code 1.14.0, core 067587f) | start of the case |
