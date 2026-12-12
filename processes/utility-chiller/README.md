# Chilled water at 6 degC from an electric chiller

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Library utility (process-library#45), a concept-stage Tier 2 entry. Cold delivered as chilled
water at 6 degC (return 12 degC) by a water-cooled vapour-compression chiller: R-134a, a
semi-hermetic screw compressor, a flooded evaporator and a shell-and-tube condenser on the site's
cooling water at 25/35 degC (`utility-cooling-tower`), 1000 kW of cold.

| per 1000 kWh of cold | Tier 1 (until 2026-12) | Tier 2 (this entry) |
|---|---|---|
| electricity | 276.2 kWh (COP 3.62: 0.5 x Carnot, ASSUMED) | 203.8 kWh: compressor 186.4 (COP 5.46), chilled-water pump 17.3 |
| heat to cooling water | 1276.2 kWh | 1203.8 kWh |
| R-134a make-up / HFC-134a to air | not counted | 1.727 g / 1.727 g (about 2.6 kg CO2-eq at GWP100 1530) |
| compressor oil | not counted | 1.25 g (re-refined, burden-free under cut-off) |

## How it is built

- `process/flowsheet.yaml`: the refrigeration circuit (compressor, condenser, receiver with the
  make-up, the lumped losses, expansion valve, evaporator) with its mass balance solved by `cheme
  process propagate`; the cold delivered (E3), the condenser heat (E4) and the power (E1, E2) as
  energy streams. BFD and PFD are generated from it.
- `scripts/balance.py` (run with `cheme run scripts/balance.py`): the R-134a cycle with CoolProp,
  the compressor's overall efficiency from the ASHRAE 90.1 Path A full-load minimum for its size
  (0.628 kW/ton at AHRI 550/590 conditions, as US DOE FEMP tabulates it) carried to 4/37 degC, the
  chilled-water pump, and the refrigerant losses from the IPCC good-practice ranges for chillers
  (250 kg charge, 5 %/a leakage, 0.5 % at installation and 10 % at end of life over 20 a).
- `lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`): the preliminary
  gate-to-gate LCI. It keeps the Tier 1 dataset's id (`chiller-chilled-water-6c`), uuid, product
  key (`product:cold`), unit (kWh) and 1000 kWh functional unit, so the Atlas activity code is
  unchanged; the dataset's basis is now core's "1 h of operation" (one hour of the 1000 kW design
  is 1000 kWh). The hand-written Tier 1 dataset is removed.
- `DESIGN.md`: the decisions (refrigerant choice, water-cooled condenser, efficiency, losses), the
  sources and the core limits.

## Linking

Its product has the registry slug `chilled-water`. A consumer's input of cold (kWh) of that slug
links to this dataset by default (`install(prefer_atlas=True)`); the shared `chilled-water` entry
of `lci/mappings.yaml` (library ADR 0048) holds a screening proxy from this dataset's inputs as its
background alternative. In the dataset, the electricity links the shared grid entry,
the condenser heat `utility-cooling-tower`, the R-134a make-up the shared entry
`1-1-1-2-tetrafluoroethane` (refrigerant R134a), the oil the shared `lube-oil`, and the HFC-134a
lost is an emission to air (biosphere identity `R134A`).

Six exchanges of library plants at 6 to 10 degC link it (DESIGN.md D-008); chlor-alkali-1's
`product:CHW` keeps its own override (mapped free).

## Operating range

Chilled water at 6 degC. It serves a duty that needs 6 degC or warmer. A colder duty that names
`chilled-water` links the closest level that serves it (library ADR 0049): ice water at 1 degC
(`utility-ice-water`), glycol brine at -15 degC (`utility-brine-minus-15`) or at -30 degC
(`utility-brine-minus-30`); a duty below -30 degC is a reported gap. An explicit `link.dataset`
to this chiller for a colder exchange is an error (`scripts/build_lci.py` `carrier_refusal`). An
exchange without a carrier cannot be checked and links this chiller.

## Not counted (in the dataset)

- Infrastructure (the chiller, its initial charge as equipment, which is recovered at end of
  life); the closed chilled-water loop's inhibited make-up (a few tens of kg of water a year).
- Part-load operation: one full-load case (a chiller's seasonal efficiency is better).
- In the plant's own assessment (`lca/results.md`) the HFC-134a leak is the only characterised
  flow (core#428, GWP100 1530): 2.64 kg CO2-eq per 1000 kWh cold; the electricity and the other
  inputs are gaps there and are linked in the library build (DESIGN.md L-5).

Concept stage: no P&ID, layout or datasheets. `cheme check` passes every concept gate except
`layout-plot-plan` (no layout at concept, as other concept entries).
