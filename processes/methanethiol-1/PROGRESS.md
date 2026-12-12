# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-12 | process.yaml, DESIGN.md (library: taxonomy, schema, benchmarks) | entry moved to the new family sulfur-organics with its own benchmarks file | D-014 (owner's decision) |
| 2026-12-12 | lca/, process.yaml | preliminary gate-to-gate LCI per kg methyl mercaptan (cheme assess lca --write), mass allocation with the DMS; Atlas links in lca/mappings.yaml (sulfur-recovery-1, hydrogen-1, methanol-1, steam heat, purge to the acid-gas cut-off exclusion); the catalysts are gaps | D-012 |
| 2026-12-12 | process/simulation.yaml, process/flowsheet.yaml, scripts/check_stripper_dew_point.py | DWSIM run (Peng-Robinson, three tears) converged and filled; feed/effluent exchanger E-201; sulfur and methanol feeds set by hand for H2S/MeOH 1.8 and 6.25 t/h; C-301 condenser checked against its dew point | D-006 to D-011 |
| 2026-12-12 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (4 blocks, 19 steps), BFD and PFD built, equipment list, narrative, decisions D-001 to D-016 with the source register | issue #1700, clean-room build from open sources |
| 2026-12-12 | chemicals/chemicals.yaml (library) | carbonyl sulfide, dimethyl ether and dimethyl sulfide added (PubChem identities) | registry slugs for the chemistry of process.yaml |
| 2026-12-12 | all | scaffold from templates/process and cheme init (cheme-as-code 1.17.0) | start of the case |
