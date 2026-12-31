# Unbleached thermomechanical market pulp

Tier 2 screening concept, unreviewed. One hour represents one air-dry tonne
of baled softwood TMP at 90% solids. The [design](DESIGN.md) explains the
2024 global proxy, the steam loop and the limits of the inventory.

Run `cheme process build` to regenerate the BFD and PFD from
[the flowsheet](process/flowsheet.yaml), then `cheme assess lca --write`
for the [foreground dataset](lca/dataset.yaml). The library links purchased
inputs separately through [local mappings](lca/mappings.yaml).

The concept gates pass. Calculation maturity is **none** because the feed
quantities and compositions are assumptions. Basic and detailed engineering
remain open, including P&IDs and independent review.
