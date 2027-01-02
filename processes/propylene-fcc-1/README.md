# Polymer-grade propylene from FCC LPG

Tier 2 concept • public CC BY 4.0 data • unreviewed • issue #3132

The complete [FCC LPG cut](../fcc-1/) feeds amine and caustic polishing, a
depropaniser and a heat-pumped splitter. At 8000 hours per year the unit
delivers **66.17 kt/a of 99.6 mol% propylene** (CAS 115-07-1), plus 3.675 t/h
of propane-rich LPG and 24.518 t/h of C4 for alkylation.

[Design and sources](DESIGN.md) · [Flowsheet](process/flowsheet.yaml) ·
[BFD](process/BFD.xml) · [PFD](process/PFD.xml) · [Inventory](lca/dataset.yaml)

**ASSUMED** sharp C3/C4 cut, 98.5% propylene recovery, ideal stages, compressor
efficiency and approximate heat duties. Energy allocation follows the refinery.
**OPEN** trace quality, treating chemicals and waste, column performance on
real feed, auxiliary loads, fugitive emissions and independent utility benchmarks.
The binary purity alone cannot certify polymer feed for a particular catalyst.

Run `python3 scripts/balance.py` for component splits and reflux checks,
`cheme process build` for diagrams and `cheme assess lca --write` for inventory.
