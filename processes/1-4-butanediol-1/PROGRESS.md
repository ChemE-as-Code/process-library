# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-02 | lca/, process.yaml, README.md, DESIGN.md, equipment/, design basis, ../thf-1, tests | preliminary gate-to-gate LCI (acetylene to acetylene-1, formalin to formaldehyde-1, hydrogen to hydrogen-1, MP steam as heat; the purges and the residue gaps), the Atlas manifest, the public README, D-001 to D-010 with the core features used and limits L-1 to L-6, the equipment list; thf-1's butanediol feed linked to this entry; the folder's tests | concept deliverables (#579) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py, DESIGN.md D-004, D-009 | R-101 moved from US 4 117 248 A Example 1's 378 K and 191 kPa(a) to 368 K and 140 kPa(a), K-101's discharge from 210 to 150 kPa(a): the acetylene's partial pressure in R-101 stays at Example 1's 9.7 psi and the compressed gas holds about 139 kPa of acetylene, at the 1.4 bar limit and below 200 kPa absolute | acetylene decomposition limits (D-009) |
| 2026-12-02 | process/flowsheet.yaml, scripts/balance.py | energy streams: R-101's coils and E-101 to cooling water, R-201's LP steam to C-101 and EV-301 with a trim cooler, MP steam to C-301 and C-302, condensers and coolers, compressors and pumps; the mixers' and K-201's outlet temperatures (D-008) | the duties core does not calculate (L-2) |
| 2026-12-02 | process/ | materials, the eight reactions, the flowsheet: three design specifications (product rate, acetylene excess, hydrogen ratio), three tears, six component separators (D-003 to D-007); BFD and PFD built | GAF's US 4 117 248 A and BASF's US 6 262 317 B1 (SRC-1, SRC-2) |
| 2026-12-02 | all | scaffold from cheme init (core 1.13.0) | start of the case (#579) |
