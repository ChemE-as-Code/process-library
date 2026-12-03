# Instrument air, dried, 8 bar(a)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Library utility (process-library#45), a concept-stage Tier 2 entry. Dry instrument air at 8 bar(a)
and a -40 degC pressure dew point from an oil-free two-stage screw compressor package (intake
filter, intercooler, water-cooled aftercooler to 30 degC, moisture separator), a coalescing
prefilter, a heatless twin-tower activated-alumina dryer purging 15 % and a particulate
afterfilter; 1000 Nm3/h.

| per kg of instrument air | Tier 1 (until 2026-12) | Tier 2 (this entry) |
|---|---|---|
| electricity | 0.0960 kWh (isothermal efficiency 0.6, ASSUMED) | 0.1177 kWh (0.152 kWh/Nm3; 19.5 kW/100 cfm at 100 psig, the middle of the DOE sourcebook's 17-22 for oil-free screws) |
| heat to cooling water | 0.0975 kWh (all input) | 0.1099 kWh (motor losses to the room) |
| condensate to wastewater treatment | 6.32 g | 6.55 g |
| dryer purge to the atmosphere | 15 % (ASSUMED) | 15 % of the dryer's inlet air (inside the sourcebook's 10-18 %), 0.180 kg with its moisture |
| desiccant | not counted | 0.017 g activated alumina, to landfill when spent |

## How it is built

- `process/flowsheet.yaml`: compressor, aftercooler, moisture separator, prefilter, dryer and
  afterfilter, with the intake solved by a design specification for 1000 Nm3/h and the separator
  and dryer as component separators (`cheme process propagate`). BFD and PFD are generated from it.
- `scripts/balance.py` (run with `cheme run scripts/balance.py`): humid-air states with CoolProp
  (ASHRAE RP-1485), the compressor power from the DOE compressed-air sourcebook's specific power,
  the heat to cooling water by the package's energy balance.
- `lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`): the preliminary
  gate-to-gate LCI. It keeps the Tier 1 dataset's id (`instrument-air-8bara-dried`), uuid,
  product key (`product:instrument-air`), unit (kg) and functional unit (1 kg), so the Atlas
  activity code is unchanged; the dataset's basis is now core's "1 h of operation". The hand-written Tier 1 dataset is removed.
- `DESIGN.md`: the decisions (oil-free compressor, heatless dryer), the sources and the core limits.

## Linking

Its product has the registry slug `instrument-air`. A consumer's input (kg of dry air) of that slug
links to this dataset by default (`install(prefer_atlas=True)`); `lci/mappings.yaml` has no curated
background alternative yet. No library plant consumes instrument air in its LCI today. In the
dataset, the electricity links the shared grid entry, the heat to cooling water
`utility-cooling-tower`, the condensate `utility-wwtp`, the desiccant the shared `adsorbent` and
its disposal `inert-waste-landfill`.

## Operating range

8 bar(a). The product states its pressure (`state`), but core's carriers cover energy only, so a
consumer at a higher pressure is not refused yet (TODO: a pressure check for gas products).

## Not counted (in the dataset)

- Infrastructure, air receivers and the distribution network with its leaks (the consumer counts
  the air it uses); filter elements (cut off with their amount, about 15 kg/a).
- Part-load operation: one full-load case.

Concept stage: no P&ID, layout or datasheets. `cheme check` passes every concept gate except
`layout-plot-plan` (no layout at concept, as other concept entries).
