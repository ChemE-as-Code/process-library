# 1,3,5-Trioxane from formalin

This unreviewed Tier 2 concept supplies 1 t/h of molten monomer for a future
polyoxymethylene plant. Polymer grade is a target. Water, acid and residual
solvent specifications remain open.

Each tonne takes 2.04 t of 50 wt% formalin and an estimated 8.23 t of steam.
The [design decisions](DESIGN.md) explain the two recycle loops, the comparison
with a laboratory example and the limits of these numbers. The [inventory](lca/inventory.csv)
omits several utilities and emissions. It cannot support a footprint claim.

Run `python3 scripts/balance.py` for element checks and steam demand.
`cheme process build` generates the BFD and PFD from the flowsheet.
Only the condensate cooler has a DWSIM result.
