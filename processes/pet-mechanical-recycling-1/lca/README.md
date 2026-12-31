# Recycled PET inventory

The functional unit is one kilogram of melt-filtered pellets at the silo.
[Design decisions](../DESIGN.md) document the US survey conversions and
the cut-off for bales. The local mapping supplies NaOH by active content.
Treatment, fuel combustion and wash additive gaps prevent a complete footprint.

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): RPET 98.0 %, CAPS 2.0 %. The functional unit, 1 kg RPET, carries **98.0 %** (factor 0.98 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg RPET) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg RPET times 0.98. Divide it by 0.98 for the physical flow.
- **unallocated**: the co-product rows (RPET, CAPS) are the physical amounts that leave the plant with 1 kg RPET.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
