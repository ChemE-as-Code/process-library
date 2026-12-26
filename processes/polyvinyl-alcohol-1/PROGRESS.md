# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | polyvinyl alcohol is unranked: its provisional rank 229 dropped, table regenerated with scripts/coverage_report.py | library ADR 0073; merge of main |
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 229 instead of 228 (provisional) | main gave 228 to propanediol-1-3; merge of main |
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 228 instead of 227 (provisional) | main gave 227 to purified-phosphoric-acid; merge of main |
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 227 instead of 226 (provisional) | main gave 226 to isophorone-diamine; merge of main |
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 226 instead of 225 (provisional) | main gave 225 to benzoic-acid; merge of main |
| 2026-12-26 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 225 instead of 224 (provisional) | main gave 224 to chlorine-from-hcl; merge of main |
| 2026-12-25 | coverage.yaml, docs/coverage.md (library) | rank of polyvinyl alcohol 224 instead of 223 (provisional) | main gave 223 to 1-butene; merge of main |
| 2026-12-25 | DESIGN.md D-005, L-2, open items | I-7 added: rigorous model of the stripper C-101 (internals, stage efficiency, non-ideal equilibrium with the dissolved polymer) | maintainer's decision of 2026-12-24, review of the pull request |
| 2026-12-24 | scripts/columns_check.py, DESIGN.md D-005, process.yaml, equipment/equipment-list.yaml | C-101 checked with the actual flow of S06 (383 kmol/h) instead of the overhead's 398: 8 equilibrium stages instead of 7, vapour 1.045 instead of 1.08 times the least; the script fails if no converged stage count meets the residual monomer target | review of the pull request |
| 2026-12-24 | lca/, process.yaml, README.md | preliminary cradle-to-gate LCI per kg of powder (`cheme assess lca --write`), mass allocation with methyl acetate stated as a deviation; Atlas links to vinyl-acetate-1, methanol-1, sodium-methoxide-1, acetic-acid-1 and demineralised-water-1 | D-010 |
| 2026-12-24 | scripts/columns_check.py, DESIGN.md D-005, D-008 | stage-by-stage check of C-101, C-201, C-301 and C-302 with NRTL and, for C-301, UNIFAC; reflux of C-302 raised to 2.3 and the extraction water to 6 kg per kg of methanol, because lower values missed the specifications or sat at the minimum | D-008 |
| 2026-12-24 | scripts/balance.py, process/, equipment/ | balance script of the plant with its recycles, flowsheet (4 blocks), BFD and PFD built, equipment list, design basis, materials, reactions | D-001 to D-009, open sources |
| 2026-12-24 | coverage.yaml, docs/coverage.md (library) | rank 223 appended for polyvinyl alcohol (provisional) | coverage roadmap |
| 2026-12-24 | all | scaffold from `cheme init` | issue ChemE-as-Code/process-library#1153 |
