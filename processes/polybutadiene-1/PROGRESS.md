# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-13 | lca/, process.yaml, README.md, DESIGN.md, ../../benchmarks/polymers.yaml, ../../coverage.yaml, ../../tests/test_polybutadiene_1.py | preliminary gate-to-gate LCI (butadiene-1 and demineralised-water-1 linked, steam, electricity, cooling water, hexane, antioxidant and waste water by the shared vocabulary, catalyst consumables), manifest, benchmark KPIs, coverage entry, tests | issue #809: LCI and registration |
| 2026-12-13 | process/simulation.yaml, process/flowsheet.yaml, process/BFD.xml, process/PFD.xml | DWSIM (Peng-Robinson) for the recovery section, X201 declared adiabatic, diagrams rebuilt | issue #809: simulation of the solvent and monomer recovery |
| 2026-12-13 | process/, equipment/equipment-list.yaml, chemicals | materials (polymer per C4H6 unit, BHT antioxidant), POL reaction, flowsheet solved by propagate, design basis, 14 equipment items, chemicals polybutadiene and 2,6-di-tert-butyl-4-methylphenol | issue #809: route and balance |
| 2026-12-13 | all | scaffold from cheme init | start of the process |
