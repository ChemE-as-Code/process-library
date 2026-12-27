# Concentrated nitric acid by magnesium nitrate rectification

**AI-generated, unreviewed research concept.** This entry is for inventory screening only.
It has no authorization for design, construction, procurement, safety decisions or operation.

At the assumed generic site, each kilogram of product solution uses 1.645 kg of clean
60 wt% acid from [the weak-acid plant](../nitric-acid-1/). The product contains
98.36 wt% HNO3. The model specifies the split. It does not certify fuming grade,
colour, dissolved oxides or trace purity.

[Design decisions](DESIGN.md) explain the salt loop, water removal, estimated utilities
and limits of the [inventory](lca/inventory.csv). Run `cheme run scripts/balance.py` to
reproduce the basis and `cheme run scripts/check_energy.py` for the evaporation check.
The generated [BFD](process/BFD.xml) and [PFD](process/PFD.xml) come from
[the flowsheet](process/flowsheet.yaml). Review and detailed design remain open.
