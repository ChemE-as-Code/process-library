# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2027-01-02 | D-017, scripts/c301_column.py, process/, equipment list, manifest, README, LCA, tests | Checked C-301 feed, split and reflux independently and aligned the descriptions with D-014 | #3097 |
| 2026-12-31 | DESIGN.md D-016, README.md, process.yaml, deployments | Compared four plants and defined the dried-bale boundary | #809 |
| 2026-12-24 | DESIGN.md, process/aspen/e201-phase-study/ | D-015 verified in Aspen Plus: E-201 two-phase 6.81 MW (the recorded value), three-phase 8.00 MW (DWSIM 8.05), from the equilibrium inlet 7.60 MW; sizing unchanged | issue #1959 |
| 2026-12-24 | DESIGN.md | D-015: E-201's duty settled (DWSIM 8.05 MW kept; the Aspen and hand values are two-phase flashes, the condensate is two liquids), D-013 and its open item updated | issue #1959 |
| 2026-12-22 | process.yaml, lca/lca.yaml, lca/, ../../tests/test_polybutadiene_1.py | the stated LP steam (0.564 kWh/kg) and cooling water (1.62 kWh/kg) follow the rigorous C-301 of D-014 (reboiler 1500 kW, condenser 626 kW); LCA rewritten | main's failing library and validate jobs |
| 2026-12-13 | lca/, process.yaml, README.md, DESIGN.md, ../../benchmarks/polymers.yaml, ../../coverage.yaml, ../../tests/test_polybutadiene_1.py | preliminary gate-to-gate LCI (butadiene-1 and demineralised-water-1 linked, steam, electricity, cooling water, hexane, antioxidant and waste water by the shared vocabulary, catalyst consumables), manifest, benchmark KPIs, coverage entry, tests | issue #809: LCI and registration |
| 2026-12-13 | process/simulation.yaml, process/flowsheet.yaml, process/BFD.xml, process/PFD.xml | DWSIM (Peng-Robinson) for the recovery section, X201 declared adiabatic, diagrams rebuilt | issue #809: simulation of the solvent and monomer recovery |
| 2026-12-13 | process/, equipment/equipment-list.yaml, chemicals | materials (polymer per C4H6 unit, BHT antioxidant), POL reaction, flowsheet solved by propagate, design basis, 14 equipment items, chemicals polybutadiene and 2,6-di-tert-butyl-4-methylphenol | issue #809: route and balance |
| 2026-12-13 | all | scaffold from cheme init | start of the process |
