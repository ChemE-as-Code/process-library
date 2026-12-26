# Sodium polyacrylate dispersant solution

This unreviewed Tier 2 concept makes 13.73 kt per year of aqueous dispersant on one
dedicated batch train. The inventory counts **one kilogram of solution** at 303 K.
That kilogram contains about 372 g of dry polymer repeat units. Dissolved initiator
and transfer-agent residues are accounted for separately.

[Design decisions](DESIGN.md) explain the patent comparison, assumptions and thermal
screening limits. The [recipe](process/recipe.yaml) sets the time basis of the
[flowsheet](process/flowsheet.yaml). Run `cheme process recipe` for the campaign
and `cheme process reactor-hazards` for the preliminary accumulation screen.

The [inventory](lca/inventory.csv) is incomplete. Use the library mappings for supply
links. No equipment rating, safety approval or product qualification is claimed.
