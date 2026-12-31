# Mechanical recycling of PET bottles

This unreviewed Tier 2 concept delivers 1 t/h of melt-filtered pellets for non-food
fibre from 1.25 t/h of sorted post-consumer bales. The US screening inventory
uses 2011 as the reference year. It does not establish buyer acceptance.

See [design decisions and sources](DESIGN.md) for the cut-off, balance and gaps.
The [flowsheet](process/flowsheet.yaml) drives the BFD and PFD and the
[unallocated inventory](lca/dataset.yaml). Regenerate with `cheme process build`
and `cheme assess lca --write`. Treatment and fuel gaps preclude a complete footprint.
