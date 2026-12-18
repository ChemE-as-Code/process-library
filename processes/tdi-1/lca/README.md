# LCA

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): TDIP 53.1 %, HCLG 46.9 %. The functional unit, 1 kg TDIP, carries **53.1 %** (factor 0.5315 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg TDIP) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg TDIP times 0.5315. Divide it by 0.5315 for the physical flow.
- **unallocated**: the co-product rows (TDIP, HCLG) are the physical amounts that leave the plant with 1 kg TDIP.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
