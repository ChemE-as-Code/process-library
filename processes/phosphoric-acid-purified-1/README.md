# Technical phosphoric acid by MIBK extraction

Tier 2 concept for #1455, unreviewed. At the assumed operating point 10 t/h
of merchant wet acid yields 6.14 t/h of 85 wt% solution and 4.39 t/h of
fertiliser return. Trace purity and suitability for sale remain unverified.

[Design and limitations](DESIGN.md) · [Block diagram](process/BFD.xml) ·
[Process flow diagram](process/PFD.xml) · [Inventory basis](lca/README.md)

Run `cheme run scripts/balance.py` for component splits and duties,
`cheme process build` for both sheets and `cheme assess lca --write` for
the preliminary inventory. The balance reports the design case in JSON.
