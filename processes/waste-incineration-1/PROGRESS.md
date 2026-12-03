# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-03 | lca/mappings.yaml (comment only) | Records that ammonium-hydroxide-1 now makes the SNCR's 25 wt% ammonia water and why feed:ammonia still links ammonia-1: it counts the NH3 contained (0.5625 kg/t), and linking it kg for kg to the solution would undercount the solution four-fold; no amount changed | issue #595: the re-basing of feed:ammonia on the solution, the dilution water in emission:H2O and the recomputed balance remain |
| 2026-11-19 | README.md (How it is built, Convention) | Text only, no number changed: the energy bullet no longer says "the generator script checks this" (no such script exists; the dataset is hand-written); it now says the 7.34 GJ/t against 9.44 GJ/t check (77.7 %) was made by hand when the dataset was written, and that core's LCA balance only reports the energy closure, never as a pass or fail; the convention paragraph cites pull request #398 instead of "see the pull request" | audit findings: an unsupported provenance claim and an untraceable reference |
