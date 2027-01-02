# Titanium dioxide by the sulfate process

Tier 2 concept, unreviewed. At an ASSUMED 100 kt/a of uncoated anatase,
the plant digests ilmenite, crystallises copperas, hydrolyses titanyl sulfate,
calcines the hydrate and steam mills the pigment. Lime neutralisation replaces
acid recovery. Each tonne of pigment yields 3.48 t of copperas co-product
and 3.23 t of gypsum waste on a dry crystal basis.

[Design and sources](DESIGN.md) · [BFD](process/BFD.xml) · [PFD](process/PFD.xml) ·
[Flowsheet](process/flowsheet.yaml) · [Inventory](lca/inventory.csv)

Run `cheme run scripts/balance.py` for the continuous equivalent.
ASSUMED pure feed and complete recovery make titanium demand optimistic.
Utilities use historical EU proxies. The open mining proxy covers electricity use and
particulate emissions. The [chloride route](../titanium-dioxide-1/)
ends before finishing, so compare boundaries before comparing energy.

**OPEN** site-specific ore supply inventory, iron solubility, crystalliser (C101) cooling duty,
wash and evaporation loads,
kiln and scrubber emissions, grade qualification, copperas market and waste
characterisation. All burdens stay with pigment. The LCA is incomplete.
