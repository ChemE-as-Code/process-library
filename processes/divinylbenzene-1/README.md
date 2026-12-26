# Technical divinylbenzene

This unreviewed Tier 2 concept makes 100 kg/h of inhibited liquid containing
54 kg/h of divinylbenzene and 42 kg/h of ethylvinylbenzene. The feed is mixed
diethylbenzene. The product mass includes the diluent and inhibitor.

See [decisions and limitations](DESIGN.md), the [flowsheet](process/flowsheet.yaml)
and [inventory boundary](lca/README.md). Run `cheme run scripts/balance.py` for
the design point and binary column checks. Rebuild both diagrams with
`cheme process build` and the inventory with `cheme assess lca --write`.

Issue #1485 stays open for vinyltoluene. Feed production is outside this entry.
