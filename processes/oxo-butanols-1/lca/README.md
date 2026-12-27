# LCA

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **shares** (`lca.yaml`, `results.md`): NBOL 85.1 %, IBOL 8.3 %, OFFGAS 6.6 %, LPSX 0.0 %. The functional unit, 1 kg NBOL, carries **85.1 %** (factor 0.8509 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg NBOL) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg NBOL times 0.8509. Divide it by 0.8509 for the physical flow.
- **unallocated**: the co-product rows (NBOL, IBOL, OFFGAS, LPSX) are the physical amounts that leave the plant with 1 kg NBOL.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
