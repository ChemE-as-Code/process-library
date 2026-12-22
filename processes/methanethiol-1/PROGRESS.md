# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-22 | lca/ (generated) | lca/dataset.yaml was stale after the rigorous-column and Aspen commits of 19 to 21 Dec (an input changed since it was written); rewritten with `cheme assess lca --write` on the pinned core | main's failing validate job |
| 2026-12-12 | lca/lca.yaml, lca/mappings.yaml, lca/ (rewritten), process.yaml, DESIGN.md D-012, I-06 | the CoMo catalyst of R-101 linked in the Atlas build to the new shared estimate proxy cobalt-molybdenum-catalyst (MoO3, CoO, alumina-1; US 4,097,413 A); the caesium tungstate catalyst kept as a gap (no caesium compound in the background) | library catalyst proxies (ADR 0039) |
| 2026-12-12 | lca/lca.yaml, lca/mappings.yaml, lca/ (rewritten), process.yaml, DESIGN.md | chilled water (product:CHW) now linked in the Atlas build by the shared treatment entry chilled-water (the Atlas utility-chiller); the catalysts checked for an ADR 0039 proxy and kept as gaps (no background for the metals) | D-010, D-012; library ADR 0048 |
| 2026-12-12 | process/flowsheet.yaml, process/simulation.yaml, equipment/, lca/, DESIGN.md | C-301 raised to 1000/1020 kPa(a) with the new stripper feed pump P-202 (dew point 292.7 K, 7.5 K above the chilled-water return, was 3 K); resimulated, BFD/PFD rebuilt, LCI rewritten; I-02 and I-04 (purge loss accepted) closed as decided; chilled water and catalysts kept as gaps | D-007, D-008, D-010, D-012 (owner's decisions) |
| 2026-12-12 | process.yaml, DESIGN.md (library: taxonomy, schema, benchmarks) | entry moved to the new family sulfur-organics with its own benchmarks file | D-014 (owner's decision) |
| 2026-12-12 | lca/, process.yaml | preliminary gate-to-gate LCI per kg methyl mercaptan (cheme assess lca --write), mass allocation with the DMS; Atlas links in lca/mappings.yaml (sulfur-recovery-1, hydrogen-1, methanol-1, steam heat, purge to the acid-gas cut-off exclusion); the catalysts are gaps | D-012 |
| 2026-12-12 | process/simulation.yaml, process/flowsheet.yaml, scripts/check_stripper_dew_point.py | DWSIM run (Peng-Robinson, three tears) converged and filled; feed/effluent exchanger E-201; sulfur and methanol feeds set by hand for H2S/MeOH 1.8 and 6.25 t/h; C-301 condenser checked against its dew point | D-006 to D-011 |
| 2026-12-12 | process/, equipment/, DESIGN.md | design basis, materials, reactions, flowsheet (4 blocks, 19 steps), BFD and PFD built, equipment list, narrative, decisions D-001 to D-016 with the source register | issue #1700, clean-room build from open sources |
| 2026-12-12 | chemicals/chemicals.yaml (library) | carbonyl sulfide, dimethyl ether and dimethyl sulfide added (PubChem identities) | registry slugs for the chemistry of process.yaml |
| 2026-12-12 | all | scaffold from templates/process and cheme init (cheme-as-code 1.17.0) | start of the case |
