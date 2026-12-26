# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-24 | DESIGN.md D-011, D-012 | normal vent flow of R-101: 4.5 m3/h is the reaction gas alone; with the nitrogen sweep (12.2 m3/h at 333 K) 16.7 m3/h dry; the 48 Nm3 purge and the vapours stated as not included; no flow changed | PR review: the sweep was missing from the gas in normal operation |
| 2026-12-24 | scripts/kinetics.py, process/reactions.yaml and everything calculated from it | the rate-constant fit converges to one minimum on every machine (tighter integration, peak temperature from dT/dt = 0, central differences over a step above the integration error); constants refitted: PFAF +49 %, EPOX -6 %, ROPN -2 %; iodine value 2.2 to 2.4, MTSR 440 to 439 K; sensitivities, BFD/PFD and LCI redone | CI's check-script step failed: the old fit stopped where the processor's rounding took it |
| 2026-12-24 | DESIGN.md D-001, D-008, D-012, process/, equipment/, lca/ | the effluent S26 (about 920 mg/kg H2O2) ends at the battery limit and requires peroxide polishing before biological treatment; wastewater link pinned to the biological step, polishing declared as a cut-off; BFD/PFD and LCI rebuilt; no flow changed | PR review: 99 % destruction contradicted "peroxide must be gone before a biological plant" |
| 2026-12-24 | process.yaml, lca/ | Atlas manifest (public, concept, unreviewed); preliminary gate-to-gate LCI per kg of product; oil, peroxide, formic acid, caustic soda, nitrogen and steam linked | issue #1475 |
| 2026-12-24 | DESIGN.md, scripts/kinetics.py | source register, decisions D-001 to D-012, limits L-1 to L-6; the rate-constant fit as a check script | record the route, the rates, the product quality and the hazard findings |
| 2026-12-24 | process/, equipment/ | design basis, surrogate oil, reactions, semi-batch flowsheet with vent, wash, drying and effluent treatment, batch recipe; BFD/PFD built; equipment list as far as the PFD | balanced concept PFD |
| 2026-12-24 | all | scaffold (`cheme init`) | start of the case |
