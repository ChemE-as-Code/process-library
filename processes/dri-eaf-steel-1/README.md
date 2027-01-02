# Liquid steel from natural gas DRI and scrap

Tier 2 concept, unreviewed. A reformer and shaft deliver 250 t/h of cold
direct reduced iron (DRI). The electric arc shop melts that iron with
62.5 t/h of scrap and taps 284.09 t/h of liquid crude steel. Casting is outside
the gate. This is the gas route alongside [scrap melting](../electric-arc-furnace-steel-1/)
and [integrated steelmaking](../iron-steel-1/).

Per tonne at tap, the [inventory](lca/inventory.csv) requires 1.202 t of
pellets, 167.2 kg of natural gas, 220 kg of scrap, 696.8 kWh of power,
32.6 kg of oxygen, 59 kg of lime, 9 kg of injection carbon and 2.5 kg of
electrodes. It sends 137.5 kg of slag to disposal. The two exhausts release
497.2 kg of fossil CO2 directly. Purchased power and pellet production add
upstream burdens outside that figure.

**ASSUMED** scale, charge split, simplified assays, iron recovery, energy
set points, complete postcombustion and inert slag disposal drive the result.
**OPEN** plant validation, gas circulation and condensation, heat closure,
dust, trace gases, cooling water, refractories, finishing and DR-grade pellet
supply. The [pellet brief](../iron-ore-pellets-1/) covers blast-furnace feed.
The LCI build substitutes the shared pellet background. See [decisions](DESIGN.md)
for transfer limits and [gaps](lca/gaps.csv) for the standalone study.

Run `python3 scripts/balance.py` for hourly rates, `cheme process build`
for the [BFD](process/BFD.xml) and [PFD](process/PFD.xml), then
`cheme assess lca --write` for the [dataset](lca/dataset.yaml).
