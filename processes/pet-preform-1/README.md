# PET preforms for water bottles by injection moulding

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage plant that turns bottle-grade PET chips into packed preforms, the thick-walled
parts a bottler later blows into bottles: 8 t/h, about 340,000 preforms of 23.5 g an hour
(70,080 t/a). Issue #1825, from the discovery brief `docs/discovery/1009-food-packaging.md`.

**Inside:** chip dedusting, drying, melting, injection moulding, cooling, inspection, regrinding of
rejects, packing, the cooling tower and the site's gas use.
**Outside:** making the PET (pet-1), caps and labels, **blowing the bottle, filling it, distribution
and end of life**. One kilogram of preforms is therefore not one kilogram of ready bottles.

Nothing here says that the preforms are fit for food contact.

## How it is built

- `process/flowsheet.yaml`: core (`cheme process propagate`) solves the material balance with the
  reject recycle. The chip feed is a result.
- `scripts/balance.py`: electricity, gas and water per kg from the audit, the recycle solved a
  second time by hand, the least heat of drying and melting, and the sensitivities.
- `lca/`: the life cycle inventory written from the flowsheet by `cheme assess lca --write`.
- `DESIGN.md`: every decision with its source (D-001 to D-010) and the core limits (L-1, L-2).

## Key numbers

| | per kg of preforms | per 1,000 preforms (23.5 kg) | basis |
|---|---|---|---|
| PET chips as delivered | 1.0077 kg | 23.68 kg | result of the balance |
| new dry PET | 1.0052 kg | 23.62 kg | preforms + 0.0042 kg waste + 0.0010 kg fines |
| PET melted | 1.0417 kg | 24.48 kg | 4 % of the melt rejected |
| moisture driven off | 0.0025 kg | 0.059 kg | 0.25 wt% in the chips |
| electricity | 0.889 kWh | 20.9 kWh | one audited site |
| natural gas (HHV) | 0.279 MJ | 6.55 MJ | the same site |
| water | 1.51 kg | 35.4 kg | the same site |
| CO2 from the gas | 13.8 g | 0.32 kg | complete combustion |

The least heat that drying and melting need is 0.141 kWh/kg, 16 % of the audited electricity. The
rest runs hydraulics or drives, chillers, compressed air, dryer regeneration and the building.

## What is weak

- **The weight link is ASSUMED.** The audit counts preforms and gives no weight; 23.5 g is another
  maker's product. The figures per 1,000 preforms do not depend on it, those per kg do: 0.47 kWh/kg
  at 44.1 g and 1.87 kWh/kg at 11.2 g (D-005).
- **One plant** gives the electricity, gas and water. Its electricity is about twice the 0.42 to
  0.50 kWh/kg a trade article gives for a modern moulding system alone (D-010).
- **Losses are thinly sourced**: the 4 % reject share is a published step loss read as rejects, and
  the purge and fines shares are ASSUMED (D-004). New PET per kg moves by less than 0.5 % unless
  rejects are not reground at all, when it is 1.043 kg.
- **Colourant is cut off** at an ASSUMED 1 g/kg; hydraulic oil, refrigerant, desiccant, PET dust and
  acetaldehyde are not quantified (D-007, D-009).
- **No simulation**: core has no property package for semicrystalline PET and its melt (L-1).

## Linking

The chips link to `pet-1` (bottle grade). Water, gas, electricity, wastewater and the packaging (as
drawn steel wire, ASSUMED) use the shared entries (`lca/mappings.yaml`). PET waste and fines are cut
off at the point of recovery, without a credit.

The library also has the open average activity `plastic-injection-moulded-part` (PP and HDPE). It is
another product with another energy source and stays separate; D-010 compares the two.
