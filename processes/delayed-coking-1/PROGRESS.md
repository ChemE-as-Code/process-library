# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-27 | scripts/balance.py, process/, lca/, equipment/, piping/, DESIGN.md D-006, D-007, README.md, process.yaml | the quench evaporates water down to saturation at the 200 kPa(a) of S12 (393.36 K), not to 100 degC: quench steam 43.6 to 41.6 kg/t, make-up 71.7 to 69.6, E-301 3.79 to 3.61 MW, fuel 0.07 % lower; regression test of pressure against temperature | review of #1501: the end temperature and the pressure of the quench steam did not match |
| 2026-12-26 | piping/line-list.yaml, control/instrument-list.yaml, scripts/line_sizes.py, DESIGN.md D-011, README.md | 28 lines with first-pass diameters (checked by the script) and 52 instrument functions, seven of them trip candidates for the HAZOP | review of #1501: both lists were empty templates |
| 2026-12-24 | process/, scripts/balance.py, equipment/, lca/, DESIGN.md D-008 | gas oil rundown pumps P-201 and P-202 (streams S32, S33; power P5, P6) ahead of E-202 and E-203; their power taken out of the small-pump lump P4, total electricity unchanged, cooling water +13 kW | review of #1501: the pressure rose across the two coolers without a pump |
| 2026-12-24 | scripts/yields.py, process/flowsheet.yaml | yields.py writes the composition of S1 to BALANCE_OUTPUT and S1's source starts with the script's path; no value changed | review of #1501: S1 was not checked by CI (library ADR 0027) |
| 2026-12-24 | DESIGN.md D-004, README.md, scripts/yields.py | the C5+ liquid yield (65.8 wt%) compared on its own with reported coker yields and the Gary correlation, on one feed and product basis, deviations explained; no yield changed | review of #1501: the comparison of gas and liquids together did not cover it |
| 2026-12-24 | process/, equipment/, lca/, scripts/, DESIGN.md, README.md, process.yaml | new Tier 2 concept entry: flowsheet as a year average of the drum cycle, BFD and PFD, yield and balance scripts, LCI with energy allocation (D-001 to D-010) | the library has no producer of green petroleum coke (#1501) |
