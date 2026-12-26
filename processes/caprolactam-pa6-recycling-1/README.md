# Caprolactam from PA6 production scrap

A continuous concept plant accepts 1 t/h of sorted, shredded scrap. Pressurised
steam strips monomer from the melt. Partial condensation, evaporation and
vacuum distillation deliver an estimated **921.69 kg/h of molten caprolactam**.
The assumed recovery is 0.931 kg/kg PA6 or 0.92169 kg/kg wet scrap.

The preliminary inventory requires 4.296 kg of boiler makeup and 5.578 kWh
of electricity per kg of product. No heat recovery or avoided virgin production
is credited. Disposal, cooling and trace contaminants remain open. The product
has no demonstrated polymer-grade qualification.

See [design decisions](DESIGN.md), [balance](scripts/balance.py),
[block diagram](process/BFD.xml), [process diagram](process/PFD.xml) and
[inventory](lca/inventory.csv). Run `cheme run scripts/balance.py` for the
stream calculations and `cheme process simulate --check` for the steam heater.
Tier 2 concept, unreviewed. No equipment sizing or construction approval.
