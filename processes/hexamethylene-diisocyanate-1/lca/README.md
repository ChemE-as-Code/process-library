# Inventory of liquid HDI

The foreground ends at the integrated site's gate. HMDA and phosgene link to
hexamethylenediamine-1 and phosgene-1. Only chlorobenzene makeup crosses the
boundary. The Atlas supplies electricity and cooling mappings. The physical
benchmarks use hourly flows before allocation.

HDI and dry HCl form together in fixed proportion. Subdivision cannot separate
the reaction inputs, and there is no verified displacement market. Following
docs/system-model.md, we provisionally use output mass. No product-specific
physical key or comparable site prices were verified. This is an ASSUMED
deviation pending the price test. If the high to low price ratio exceeds five,
reassess with economic allocation. The shares are 1000 and 880.239672 divided
by their sum, so they add to one.

The residue uses the nearest fossil carbon incineration proxy. S9 needs dedicated
destruction. The thermal oxidation proxy counts waste carbon and generic utility demand.
Acid scrubbing, residual stack emissions, vacuum leakage and
non-routine releases remain gaps. No complete climate score is claimed.

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): HDIP 53.2 %, HCLG 46.8 %. The functional unit, 1 kg HDIP, carries **53.2 %** (factor 0.5318 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg HDIP) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg HDIP times 0.5318. Divide it by 0.5318 for the physical flow.
- **unallocated**: the co-product rows (HDIP, HCLG) are the physical amounts that leave the plant with 1 kg HDIP.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
