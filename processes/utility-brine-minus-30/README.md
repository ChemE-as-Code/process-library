# Glycol brine at -30 degC from a two-stage ammonia plant

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Library utility, a concept-stage Tier 2 entry: cold delivered as 55 wt% ethylene glycol brine at
-30 degC (return -25 degC) by a water-cooled two-stage ammonia (R-717) plant with two screw
compressors and an open flash intercooler, condenser on the site's cooling water at 25/35 degC
(`utility-cooling-tower`), 1000 kW of cold. The coldest of three refrigeration levels below
`utility-chiller`'s 6 degC (library ADR 0049): `utility-ice-water`, `utility-brine-minus-15` and
this one.

| per 1000 kWh of cold | |
|---|---|
| electricity | 532.0 kWh: low stage 203.6, high stage 300.6 (COP 2.04), brine pump 27.7 |
| heat to cooling water | 1532.0 kWh |
| ammonia make-up / ammonia to air | 1.95 g / 1.95 g (no direct GWP) |
| compressor oil | 2.5 g (re-refined, burden-free under cut-off) |

The compressors' efficiency is the one the ASHRAE 90.1 Path A full-load minimum gives on the
ammonia cycle at AHRI rating conditions (pressure ratio 2.81); each stage here works across 3.92,
so the electricity leans optimistic (DESIGN.md D-003).

## How it is built

As `utility-brine-minus-15`, with this level's values: `process/flowsheet.yaml` (the two-stage
circuit, mass balance solved by `cheme process propagate`), `scripts/balance.py` (the ammonia
cycle with CoolProp at -35/-4.3/37 degC, the brine pump, the refrigerant losses), and
`lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`, id
`ammonia-brine-chiller-brine-at-minus-30c`, per hour = 1000 kWh of cold). `DESIGN.md` holds the
decisions, sources and core limits.

## Linking and operating range

Its product is cold of the registry slug `chilled-water` at -30 degC (carrier level BR-30). The
shared entry `brine-minus-30c` in `lci/mappings.yaml` (a level of `chilled-water`, ADR 0049)
links heat that a plant gives to brine or refrigerant at -30 up to -15 degC here: in the Atlas to
this dataset, in the background to a screening proxy of its inputs. A duty below -30 degC is a
reported gap until a colder level exists.

## Not counted (in the dataset)

- Infrastructure; the brine loop's glycol make-up.
- Part-load operation: one full-load case.
- In the plant's own assessment (`lca/results.md`, IPCC GWP only) ammonia to air has no factor;
  the electricity and the other inputs are gaps there and are linked in the library build.

Concept stage: no P&ID, layout or datasheets.
