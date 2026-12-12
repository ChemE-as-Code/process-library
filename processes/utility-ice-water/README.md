# Ice water at 1 degC from an ammonia chiller

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Library utility, a concept-stage Tier 2 entry: cold delivered as ice water at 1 degC (return
6 degC) by a water-cooled single-stage ammonia (R-717) chiller with an open screw compressor and a
plate evaporator, condenser on the site's cooling water at 25/35 degC (`utility-cooling-tower`),
1000 kW of cold. One of three refrigeration levels below `utility-chiller`'s 6 degC (library ADR
0049): this one, `utility-brine-minus-15` and `utility-brine-minus-30`.

| per 1000 kWh of cold | |
|---|---|
| electricity | 252.1 kWh: compressor 231.3 (COP 4.41), ice-water pump 20.8 |
| heat to cooling water | 1252.1 kWh |
| ammonia make-up / ammonia to air | 0.69 g / 0.69 g (no direct GWP) |
| compressor oil | 1.25 g (re-refined, burden-free under cut-off) |

## How it is built

- `process/flowsheet.yaml`: the refrigeration circuit (compressor, condenser, receiver with the
  make-up, the lumped losses, expansion valve, evaporator) with its mass balance solved by `cheme
  process propagate`; the cold delivered (E3), the condenser heat (E4) and the power (E1, E2) as
  energy streams. BFD and PFD are generated from it.
- `scripts/balance.py` (run with `cheme run scripts/balance.py`): the ammonia cycle with CoolProp
  at -2/37 degC, the compressor's overall efficiency from the ASHRAE 90.1 Path A full-load minimum
  (0.628 kW/ton at AHRI 550/590 conditions, as US DOE FEMP tabulates it) taken on the ammonia
  cycle, the ice-water pump, and the refrigerant losses from the IPCC good-practice ranges for
  chillers (100 kg charge, 5 %/a leakage, 0.5 % at installation and 10 % at end of life over
  20 a).
- `lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`): the preliminary
  gate-to-gate LCI, id `ammonia-chiller-ice-water-1c`, per hour of operation (1000 kWh of cold).
- `DESIGN.md`: the decisions, the sources, the core limits.

## Linking and operating range

Its product is cold of the registry slug `chilled-water` at 1 degC (carrier level ICW). The shared
entry `chilled-water-1c` in `lci/mappings.yaml` (a level of `chilled-water`, ADR 0049) links heat
that a plant gives to chilled water at 1 up to 6 degC here: in the Atlas to this dataset, in the
background to a screening proxy of its inputs. A duty at 6 degC or warmer takes
`utility-chiller`; one below 1 degC takes the -15 degC brine. In the dataset, the electricity
links the grid entry, the condenser heat `utility-cooling-tower`, the ammonia make-up the
ammonia market, the oil the shared `lube-oil`, and the ammonia lost is an emission to air.

## Not counted (in the dataset)

- Infrastructure (the chiller and its initial charge as equipment); the ice-water loop's make-up.
- Part-load operation: one full-load case.
- In the plant's own assessment (`lca/results.md`, IPCC GWP only) ammonia to air has no factor;
  the electricity and the other inputs are gaps there and are linked in the library build.

Concept stage: no P&ID, layout or datasheets.
