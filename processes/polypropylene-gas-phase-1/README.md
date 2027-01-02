# Gas-phase polypropylene

Tier 2 concept, unreviewed. A fluidised bed makes isotactic homopolymer
pellets (CAS 9003-07-0), the same grade as [bulk PP](../polypropylene-1/).
The [design decisions](DESIGN.md) explain the dry gas recycle and purge.
See the [BFD](process/BFD.xml), [PFD](process/PFD.xml) and
[foreground inventory](lca/inventory.csv).

At an ASSUMED 300 kt/a over 8000 hours, output is 37.5 t/h.
Per tonne of dry resin, 1020.4 kg of liquid C3 feed and 32.8 g
hydrogen enter. The purge bin uses 20 kg nitrogen and sends 40.4 kg
mixed gas to flare. Cooling removes 874 kWh including pellet cooling.

LP steam supplies 113.4 kWh/t to the feed vaporiser and 40 kWh/t to
the purge-bin jacket, totalling 153.4 kWh/t.

Against the [family benchmarks](../../benchmarks/polyolefins.yaml),
feed falls inside the LLDPE proxy and steam (0.552 GJ/t) inside the IEA
PP range. Electricity (237.5 kWh/t) falls below the IEA range. Delivered
energy (390.9 kWh/t) falls below the HDPE proxy. The design counts
circulation and finishing drives for electricity and excludes site auxiliaries. Neither PE range establishes PP performance.

**ASSUMED** feed purity, hydrogen uptake, circulation, stripping, catalyst
and additives, and utility loads. The material balance excludes inventory-only
formulation inputs. Reactor heat travels with the gas to E101, so R101
has no separate utility despite the automated warning.

**OPEN** JRC BREF access, gas-phase plant benchmarks, fluidisation and
dew-point checks, grade verification, purge performance, flare emissions
and fugitives. Atlas uses a thermal oxidation proxy for the flare.
The standalone inventory has no characterised background.

Run `cheme run scripts/balance.py`, `cheme process streams`,
`cheme process build` and `cheme assess lca --write` with the library pin.
