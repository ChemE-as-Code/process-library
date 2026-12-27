# Foreground inventory

Both streams are material feedstocks delivered at the same state. They share the
sieve and solvent loop. We propose mass allocation by throughput pending prices
for the WBCSD ratio test in docs/system-model.md. LHV allocation with ASSUMED
44 and 42 MJ/kg respectively would give PAR 38.5% and RAF 61.5%, raising
the extract burden by about 3%. No displacement credit. Solvent manufacture,
guard service and sieve replacement remain gaps. See DESIGN.md D-003.

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **mass** (`lca.yaml`, `results.md`): PAR 37.4 %, RAF 62.6 %. The functional unit, 1 kg PAR, carries **37.4 %** (factor 0.3739 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg PAR) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg PAR times 0.3739. Divide it by 0.3739 for the physical flow.
- **unallocated**: the co-product rows (PAR, RAF) are the physical amounts that leave the plant with 1 kg PAR.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
