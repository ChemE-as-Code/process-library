# Thermal coupling inventory

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): BP 72.8 %, TP 27.2 %. The functional unit, 1 kg BP, carries **72.8 %** (factor 0.7281 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg BP) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg BP times 0.7281. Divide it by 0.7281 for the physical flow.
- **unallocated**: the co-product rows (BP, TP) are the physical amounts that leave the plant with 1 kg BP.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
