# Toluene disproportionation inventory

The reference flow is one kilogram of benzene. The foreground inventory
covers reaction, gas circulation and fractionation. See [DESIGN.md](../DESIGN.md)
for the combined product basis, the provisional mass rule and the energy
recovery boundary. The local study has no characterised total. Atlas links
the purchased materials through [mappings.yaml](mappings.yaml).

Regenerate with `cheme assess lca --write`, then update the allocation
note with `uv run --with pyyaml scripts/lca_allocation_notes.py --process toluene-disproportionation-1 --write`
from the library root.

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): BEN 42.9 %, XYL 57.1 %. The functional unit, 1 kg BEN, carries **42.9 %** (factor 0.4288 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg BEN) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg BEN times 0.4288. Divide it by 0.4288 for the physical flow.
- **unallocated**: the co-product rows (BEN, XYL) are the physical amounts that leave the plant with 1 kg BEN.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
