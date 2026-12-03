# Phthalimide by continuous reaction of phthalic anhydride with ammonia

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage plant (Tier 2), 10 kt/a, after BASF's continuous process of US 4,419,519.
Molten phthalic anhydride and ammonia, both at 533 K, are mixed in an ejector at about 1 mol
per mol and react in jacketed tubes at 538 K and about 5 bar:
C8H4O3 + NH3 -> C8H5NO2 + H2O. In a receiver near atmospheric pressure, 80 % of the phthalimide
leaves as melt and is flaked on a cooled drum. The rest goes with the reaction water as vapour.
It is recovered by quenching the off-gas in water, then centrifuging, washing and drying, and it
joins the flakes. The filtrate goes to the site's wastewater treatment.

The entry was first a Tier 0 screening: a manifest and a hand-written stoichiometric dataset.
It now has a balanced flowsheet that core solves. The LCI is regenerated from that flowsheet,
and DESIGN.md D-012 compares the two.

## How it is built

| What | Where | Basis |
|---|---|---|
| Route, rejected alternatives | DESIGN.md D-001 | The tube variant is kept from the Tier 0 entry. The countercurrent column, urea, batch melt and ammoxidation routes are rejected with reasons |
| Material balance | `process/flowsheet.yaml`, `cheme process propagate` | One design specification (10 000 t/a). R101 is a conversion step (99.624 % of the anhydride). The receiver, centrifuge and dryer are component separators |
| Conversion, ammonia ratio, receiver split, purity | US 4,419,519, Example 2 | 100 mm packed pilot tube. The model uses two such tubes in parallel |
| Heat of reaction | `process/reactions.yaml` | -54.6 kJ/mol at 533 K on the melt basis, from formation enthalpies (the patent gives no value) |
| Duties other than the reactor's | `scripts/balance.py` | One enthalpy table built with chemicals, thermo and CoolProp. It also cross-checks core's reactor duty |
| LCI | `lca/lca.yaml` -> `lca/dataset.yaml` | Feeds linked to phthalic-anhydride-1 and ammonia-1 |

Per kg of product (99.8 wt% phthalimide):

| Input or output | Amount |
|---|---|
| Phthalic anhydride | 1.0086 kg |
| Ammonia | 0.1164 kg |
| Wash water | 0.101 kg |
| Electricity | 0.020 kWh |
| Hot oil | 0.051 kWh |
| LP steam | 0.028 kWh |
| Heat to cooling water | 0.267 kWh |
| Filtrate | 0.191 kg |

The reaction heat (124.9 kW) is taken by a tempered-oil circuit on the tube jacket. It preheats
both feeds to 513 K. Hot oil supplies the last 20 K and heats the receiver (DESIGN.md D-008).

## What is weak

- The conditions come from pilot tubes of 25 and 100 mm (1979 to 1983). The receiver pressure,
  quench, cake moisture, wash and dryer are ASSUMED.
- The heat capacities of the organics are estimation methods, so the duties are concept
  estimates. The drives' power figures are allowances.
- The filtrate is linked to wastewater treatment by mass only. Its ammonia and organic load is
  not counted in the background.
- No thermal screening by core applies to the melt-phase tube (core limit L-3). DESIGN.md D-009
  gives a hand estimate: an adiabatic rise of 36 to 89 K on loss of the jacket cooling.
- There are no open energy figures for a phthalimide plant to benchmark against.

## Linking

- **Product:** registry slug `phthalimide`. No library process consumes it yet.
- **`feed:PA`:** phthalic-anhydride-1, `product:PAN`, the melt at 433 K.
- **`feed:NH3`:** ammonia-1, `product:NH3`, refrigerated liquid.
- **Hot oil:** linked as heat from natural gas.
- **LP steam:** linked as steam heat.
- **Water, power, cooling water and filtrate:** linked through the shared mappings.
