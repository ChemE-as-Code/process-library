# LCA

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **exergy** (`lca.yaml`, `results.md`): GOXP 70.2 %, GANP 23.9 %, LOX 3.1 %, LIN 2.9 %. The functional unit, 1 t GOXP, carries **70.2 %** (factor 0.7018 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 t GOXP) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 t GOXP times 0.7018. Divide it by 0.7018 for the physical flow.
- **unallocated**: the co-product rows (GOXP, GANP, LOX, LIN) are the physical amounts that leave the plant with 1 t GOXP.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
