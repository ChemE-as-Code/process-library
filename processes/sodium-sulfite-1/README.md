# Anhydrous sodium sulfite

Part of #1248. This unreviewed Tier 2 concept supplies 8 kt/a of dry technical
sodium sulfite from soda ash and recovered sulfur. The plant sells one grade.
It consumes recovered heat internally. Thiosulfates and dithionites require
separate models.

[Design and evidence](DESIGN.md) explains the specified electrolyte splits,
balance and limits of the preliminary inventory. Run `python3 scripts/balance.py`
to check unit balances and print the design case. Rebuild the diagrams with
`cheme process build` and the inventory with `cheme assess lca --write`.
