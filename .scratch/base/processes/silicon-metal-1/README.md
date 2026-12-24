# Metallurgical-grade silicon by the submerged-arc furnace

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of a silicon plant, 3.0 t/h of refined silicon lump (24 kt/a): lump
quartz reduced with low-ash coal, charcoal and woodchips in one semi-closed three-phase
submerged-arc furnace of about 35 MW with a consumed carbon electrode (SiO2 + 2 C -> Si + 2 CO
overall); the SiO that escapes the charge burns in the hood to microsilica, which the bag filter
collects as a co-product; the metal is refined in the ladle with oxygen-enriched air, cast and
crushed. The rates are the EU Non-Ferrous Metals BREF's (EUR 28648 EN, 2017), with assumptions
from Nostvold et al. (2025) and the furnace relations of Voldsund et al. (2026). Issue #672.

## How it is built

- `process/flowsheet.yaml`: core (`cheme process propagate`) solves the material balance: eight
  design specifications set the quartz for the product rate, the coal for the carbon coverage
  that leaves 5 % of the fixed carbon unused, the charcoal, woodchips and electrode per t of
  tapped metal, the hood air and the refining gases; conversion steps carry the furnace's overall
  reactions with a silicon yield of 0.86, the hood combustion and the ladle refining
  (`process/reactions.yaml`).
- `scripts/balance.py`: what core has no model for: the furnace energy balance (NASA data via
  Cantera) that sets the hood air, the cooling water and losses, the off-gas, ladle and casting
  heats, the fuels' formation enthalpies from their heating values, the checks against the BREF
  and the allocation shares.
- `lca/`: the gate-to-gate LCI written from the flowsheet by `cheme assess lca --write`.
- `DESIGN.md`: every decision with its source (D-001 to D-013), the core limits (L-1 to L-6).

## Key numbers (per t of tapped metal unless stated)

| | model | open reference |
|---|---|---|
| furnace electricity | 11 400 kWh/t (35.2 MW) | 10 800 to 12 000 kWh/t (BREF Table 8.7, the midpoint chosen); 11 to 13 MWh/t Si (Nostvold et al.) |
| quartz | 2456 kg | 2700 kg (BREF Table 8.7; the model has no handling losses) |
| coal + charcoal | 865 + 300 = 1165 kg | 1150 to 1500 kg reducing agent (BREF Table 8.7) |
| woodchips, electrode | 1400 kg, 100 kg | 1000 to 2000 kg, 100 kg (BREF Table 8.7) |
| silicon yield | 0.86 (carbon coverage 0.883) | 0.92 tapped, 0.88 by filter dust in a pilot (Voldsund et al.) |
| microsilica | 345 kg (98.6 % SiO2) | 300 to 400 kg (BREF Table 8.26) |
| SO2 | 13.8 kg | 12 to 18 kg (BREF Table 8.18) |
| CO2 | 5040 kg (46 % biogenic) | 7500 kg fossil and biogenic, a single value not representative of the industry (BREF Table 8.18; p. 830): below, explained |
| product | Si 99.27, Fe 0.48, Al 0.20, Ca 0.05 wt% | Al 0.2 and Ca 0.05 % refined targets (Nostvold et al.) |
| electricity per kg of product | 11.90 kWh | - |

## What is weak

- **Solids and high-temperature chemistry are a stretch for core.** The furnace is one conversion
  step on its overall reactions; the SiO and SiC cycle between its zones is not modelled and the
  yield is ASSUMED, checked only through the microsilica it gives (L-3). The energy balances are in
  the script, not in core (L-1); the electricity is a sourced specific energy, not a prediction.
- **Compositions and the mix are ASSUMED.** Typical quartz, coal, charcoal and woodchip analyses;
  the charcoal and woodchip rates (and so the 46 % biogenic carbon) are design choices. The
  reductant split is plant-specific: an open LCA inventory of the route (Pastor-Valles et al.
  2025, CC BY 4.0) carries about twice the coal, no charcoal and a third of the woodchips by
  mass, and the model rerun on that mix gives about 1.5 times the fossil CO2 (D-013).
- **Allocation rests on an ASSUMED microsilica price.** Economic shares 0.9655 / 0.0345 by the
  WBCSD rule; mass allocation would give the microsilica 26 % (D-011).
- **Gaps.** No background for quartz, coal, charcoal, woodchips and the electrode; the electricity
  links a placeholder grid. The LCA climate value is the direct fossil CO2 only, not a footprint.

## Linking

The electricity links the shared high-voltage entry, the oxygen asu-1's GOX, the cooling water the
shared service and the slag the inert-waste landfill (`lca/mappings.yaml`). The product is the
silicon supply of `methylchlorosilanes-1`, linked at its Si content (its feed:SIF).
