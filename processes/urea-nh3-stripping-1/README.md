# Urea by ammonia self-stripping

One 2,000 t/d train makes fertiliser prills with 98.9 wt% urea. Excess ammonia
strips the reactor effluent. Fresh CO2 goes to the synthesis loop's condenser.
The [CO2-stripping alternative](../urea-1/) uses the same product grade,
evaporation, prilling, wet scrubbing and condensate treatment.

Per tonne of prills the concept consumes 565.3 kg of ammonia, 738.1 kg of
CO2 feed gas, 850 kg of steam and 98.8 kWh of electricity. Cooling requires
about 71.6 m³ of circulation at a 10 K rise. The [design decisions](DESIGN.md)
explain why the electricity and cooling estimates fall below the plant reference.

**Tier 2, concept, unreviewed.** Conversion, separator splits, utility grades,
heat recovery and losses are ASSUMED. Electrolyte equilibrium, separate MP
condensation, auxiliary drives, CO2 supply allocation and independent
verification of the use-phase carbon treatment remain OPEN. The inventory
excludes construction and field application. Its gaps preclude a full footprint.

See the [BFD](process/BFD.xml), [PFD](process/PFD.xml) and [inventory](lca/dataset.yaml).
Run `cheme run scripts/urea_balance.py` for the balance and `cheme process
propagate --check` for the calculated outlets. Rebuild diagrams with
`cheme process build` and the inventory with `cheme assess lca --write`.
Data CC BY 4.0, code AGPL-3.0-or-later.
