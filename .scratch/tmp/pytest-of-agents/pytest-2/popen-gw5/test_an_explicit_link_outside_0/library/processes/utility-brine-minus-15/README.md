# Glycol brine at -15 degC from a two-stage ammonia plant

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Library utility, a concept-stage Tier 2 entry: cold delivered as 40 wt% ethylene glycol brine at
-15 degC (return -10 degC) by a water-cooled two-stage ammonia (R-717) plant with two screw
compressors and an open flash intercooler, condenser on the site's cooling water at 25/35 degC
(`utility-cooling-tower`), 1000 kW of cold. One of three refrigeration levels below
`utility-chiller`'s 6 degC (library ADR 0049): `utility-ice-water`, this one and
`utility-brine-minus-30`.

| per 1000 kWh of cold | |
|---|---|
| electricity | 382.2 kWh: low stage 152.7, high stage 205.1 (COP 2.86), brine pump 24.4 |
| heat to cooling water | 1382.2 kWh |
| ammonia make-up / ammonia to air | 1.95 g / 1.95 g (no direct GWP) |
| compressor oil | 2.5 g (re-refined, burden-free under cut-off) |

## How it is built

- `process/flowsheet.yaml`: the two-stage circuit (evaporator, low-stage compressor, the open
  flash intercooler as a mixer and a vapour/liquid split, high-stage compressor, condenser,
  receiver with the make-up, the lumped losses, two expansion valves) with its mass balance solved
  by `cheme process propagate`; the cold (E3), the condenser heat (E4) and the power (E1, E5, E2)
  as energy streams. BFD and PFD are generated from it.
- `scripts/balance.py` (`cheme run scripts/balance.py`): the ammonia cycle with CoolProp at
  -20/5.3/37 degC, each compressor at the overall efficiency the ASHRAE 90.1 Path A full-load
  minimum gives on the ammonia cycle (each stage's pressure ratio 2.74, close to the rating
  cycle's 2.81), the brine pump with the glycol's properties from CoolProp, and the refrigerant
  losses from the IPCC good-practice ranges for industrial refrigeration (200 kg charge, 7 %/a
  leakage, 1 % at installation and 15 % at end of life over 20 a).
- `lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`): the preliminary
  gate-to-gate LCI, id `ammonia-brine-chiller-brine-at-minus-15c`, per hour (1000 kWh of cold).
- `DESIGN.md`: the decisions, the sources, the core limits.

## Linking and operating range

Its product is cold of the registry slug `chilled-water` at -15 degC (carrier level BR-15). The
shared entry `brine-minus-15c` in `lci/mappings.yaml` (a level of `chilled-water`, ADR 0049)
links heat that a plant gives to chilled water, brine or refrigerant at -15 up to 1 degC here: in
the Atlas to this dataset, in the background to a screening proxy of its inputs. A duty below
-15 degC takes `utility-brine-minus-30`.

## Not counted (in the dataset)

- Infrastructure; the brine loop's glycol make-up.
- Part-load operation: one full-load case.
- In the plant's own assessment (`lca/results.md`, IPCC GWP only) ammonia to air has no factor;
  the electricity and the other inputs are gaps there and are linked in the library build.

Concept stage: no P&ID, layout or datasheets.
