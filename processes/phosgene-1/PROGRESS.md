# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2027-01-02 | DESIGN.md, README.md | Clarified the unknown direction of duty errors and the disagreement on S7 purity margin in D-016 and the README | library#3156 |
| 2026-12-30 | DESIGN.md | Clarified the uncertainty from missing phosgene binary parameters, the retained E-103 duty and the effect of dissolved CO on S7 purity (D-015, D-016) | library#2878 |
| 2026-12-27 | DESIGN.md | D-014 (Aspen primary, model choices, diagnostics), D-015 (comparison with the hand balance, classified), D-016 (open: scrubber needs about 115 kW cooling, missing phosgene binary parameters, dissolved CO against the purity spec) | ADR 0122, library#1941 and #2120 |
| 2026-12-27 | process/flowsheet.yaml | Mass flows of S3-S6, S31, S32 now Aspen's (17 700.8 -> 17 700.807996, 2526.298 -> 2526.2979984, 2795.68 -> 2795.6800008 kg/h; origin simulated); their stream `design:` blocks reformatted to block style after `simulate --fill` | the simulator publishes flows only; compositions stay propagate's |
| 2026-12-27 | process/simulation.yaml, process/simulation-run.json | simulator aspen-plus, exclude M201 and T201, no specs, writes for S1, S2, S23, S30, compare of streams, temperatures and duties; run record written | ADR 0122: Aspen primary, no DWSIM package for phosgene or the liquor |
| 2026-12-27 | process/aspen/phosgene-1.inp, phosgene-1.bkp, phosgene-1-scrubber-study.inp | Peng-Robinson model of the gas section (input-only backup, USER empty); ELECNRTL study of T-201 outside the mapped model | ADR 0122, D-014, D-016 |
| 2026-11-12 | DESIGN.md | source register SRC-6 no longer calls the package values open data: it names chemicals 1.5.2 and thermo 0.6.1 and the method of each value (ATcT, the packaged CRC tables, WAGNER_MCGARRY, HEOS_FIT, and thermo's VDI_PPDS correlation, VDI Heat Atlas 2nd ed., behind phosgene's heat of vaporization of 26.019 kJ/mol at 253.15 K), the underlying works not read | issue #426: ADR 0037 sweep of the older source registers; text only, no number changes |
| 2026-10-28 | DESIGN.md, process.yaml, PROGRESS.md | Source register, decisions D-001..D-013, maturity note, Atlas manifest (internal, concept, unreviewed) | Document the concept stage of issue #164 |
| 2026-10-28 | lca/lca.yaml, lca/mappings.yaml, lca/*.csv, dataset.yaml, manifest.json | Preliminary gate-to-gate LCI per kg liquid phosgene, every background unmapped (12 gaps); mass, element and carbon-origin balances closed | Case scope step 4 (D-012) |
| 2026-10-28 | process/simulation.yaml | X301 declared adiabatic | Its energy is in no utility; core confirms duty 0 |
| 2026-10-28 | process/materials.yaml, reactions.yaml, flowsheet.yaml, design-basis.yaml, BFD.xml, PFD.xml, scripts/balance.py, equipment-list.yaml | Design basis, components, five reactions, 4-block / 9-step PFD with 16 material and 6 energy streams, balance script, equipment list | Case scope steps 1-3, 5 (D-001..D-011) |
| 2026-10-28 | all | Scaffold from cheme init and the process template | Start of phosgene-1 |
