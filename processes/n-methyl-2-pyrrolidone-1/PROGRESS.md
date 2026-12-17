# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-17 | whole folder | New concept process n-methyl-2-pyrrolidone-1 (issue #1674): materials, reactions, flowsheet from scripts/balance.py (ideal-solution model, mass and energy closed), BFD and PFD built, equipment list, design basis, narrative, DESIGN.md D-001 to D-012, preliminary gate-to-gate LCA with mappings | NMP from GBL and MMA in three adiabatic stages (US 6,248,902 B1); open sources only |
| 2026-12-17 | library shared files | Registry entry gamma-butyrolactone; shared estimate proxy gamma-butyrolactone from 1-4-butanediol-1 (ADR 0039); market n-methyl-2-pyrrolidone GLO; benchmarks nmp-specific-gbl and nmp-specific-mma (no_open_reference); coverage rank 192 (provisional) | the feed without a producer gets a stoichiometric estimate; the new product enters the Atlas |
| 2026-12-17 | consumers | butadiene-1 feed:NMPM links the new Atlas NMP market by its slug (comment updated); acetylene-1 feed:NMP pinned to the shared background entry with `atlas: false` | the Atlas link from acetylene-1 would close a loop through the GBL estimate proxy (BDO by the Reppe route takes acetylene), which the strict LCI build refuses |
