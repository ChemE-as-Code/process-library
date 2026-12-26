# Granular activated carbon from hard coal

Tier 2 concept for [#1461](https://github.com/ChemE-as-Code/process-library/issues/1461).
One continuous line makes 429.99 kg/h of dry water-treatment granules.
The grade and furnace performance are unverified.

[Design decisions](DESIGN.md) · [Block diagram](process/BFD.xml) ·
[Process flow diagram](process/PFD.xml) · [Inventory](lca/inventory.csv)

Run `cheme run scripts/balance.py` for the heat margin. The library balance
checker compares its stream output with the flowsheet. Rebuild diagrams with
`cheme process build` and refresh the inventory with `cheme assess lca --write`.
