# LCA

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **energy** (`lca.yaml`, `results.md`): PG 22.1 %, PA 10.2 %, C4 67.7 %. The functional unit, 1 kg PG, carries **22.1 %** (factor 0.2212 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg PG) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg PG times 0.2212. Divide it by 0.2212 for the physical flow.
- **unallocated**: the co-product rows (PG, PA, C4) are the physical amounts that leave the plant with 1 kg PG.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
