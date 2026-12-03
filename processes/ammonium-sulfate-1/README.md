# Ammonium sulfate by direct neutralisation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous concept-stage plant for 150 kt/a of crystalline fertiliser-grade ammonium sulfate:
gaseous ammonia and 98.5 wt% sulfuric acid react in a vacuum saturator-crystallizer, whose heat of
neutralisation evaporates water and so crystallizes the salt. The crystals are centrifuged and
washed, dried in a steam-heated fluid-bed dryer and cooler, and screened. The balance is solved by
cheme-as-code, and the LCI is generated from the flowsheet.

## Why this route

Most of the world's ammonium sulfate is a by-product: of caprolactam (the largest single source),
of coke-oven gas, of methyl methacrylate and acrylonitrile (US EPA AP-42 section 8.4.2; UNIDO
fertilizer manual chapter VIII). Such a by-product's inventory is a share of its main process's
dataset. The caprolactam route is in `caprolactam-1`.

This entry is the **direct (synthetic) route**, the one whose purpose is the salt. It links the
library's `ammonia-1` and `sulfuric-acid-1`. A reader who needs the market average must add the
by-product routes; the direct route is the smaller share (DESIGN.md D-001).

## How it works

| section | what | source |
|---|---|---|
| Ammonia | refrigerated liquid from ammonia-1, vaporised on the crystallizer vapour, 0.1 % excess | ASSUMED excess |
| Saturator-crystallizer CR-101 | ammonia and acid react in the circulation line at 343 K; the flash at 25.3 kPa(a) evaporates 0.84 t of water per t; no steam | UNIDO chapter VIII (Oslo units, flash at 55 to 58 cm Hg; read as vacuum, 24 to 28 kPa(a), our reading); heat of reaction 275.1 kJ/mol (CRC) |
| Crystallizer model | core's, the liquor saturated at 0.938 kg/kg water; slurry 35 wt% crystals | UNIDO Table 1 solubility |
| Centrifuge CF-301 | 2 wt% liquid in the cake, water wash 0.05 kg/kg | AP-42: 1 to 2.5 % moisture |
| Fluid-bed dryer DR-401 | LP steam 53 kWh/t, cooling zone, 59 400 Nm3/h of air | AP-42: fluid beds are steam heated; efficiency ASSUMED |
| Venturi scrubber S-401 | 109 kg/t of dust in, 0.14 kg/t out, the liquor back to the saturator | AP-42 Table 8.4-1 (one caprolactam plant, rating C) |
| Vent scrubber S-201 | the vacuum vent's ammonia absorbed in 10 % acid | ASSUMED shares |

Per t of product (99.88 wt% (NH4)2SO4, 21.2 % N): 257.5 kg ammonia, 752.8 kg of 98.5 wt% acid,
58 kg of wash water, 53.2 kWh of steam heat (dryer only), 27.9 kWh of electricity, 464 kWh to
cooling water, 46 kg of surplus condensate; 0.14 kg of dust and 0.5 g of ammonia to air.

## What is weak

- **The dust factors come from one caprolactam by-product plant tested in 1978/79** (AP-42's
  fluid-bed factors, rating C). They set the 11 % dust recycle and the dust to air, 0.14 kg/t,
  just inside the 1980 US limit of 0.15 kg/t.
- **No electrolyte model.** The liquor has no pH or free acid; the solubility is linear between two
  points; the boiling point comes from a constant water activity (DESIGN.md L-2).
- **Energy targets are entered by hand.** Core cannot vary a feed until an energy balance closes,
  so the evaporated water and the dryer air come from `scripts/balance.py` (L-1). The plant's energy
  balance closes to 0.01 %.
- **The scrubber's humidification is not modelled** (about 70 kg/t of water, L-3). Counted, the
  plant would import about 24 kg/t of make-up water instead of exporting 46 kg/t of condensate.
- **Ammonia to air rests on ASSUMED shares.** No open figure was found.
- **Electricity and steam have no open reference.** Their values come from the flowsheet's pumps,
  fans and dryer, with ASSUMED efficiencies.

## Linking

`lca/mappings.yaml` links the liquid ammonia to `ammonia-1` and the 98.5 wt% acid to
`sulfuric-acid-1`, and counts the LP steam as heat delivered. Electricity, cooling water, process
water and the surplus condensate resolve through the shared mappings. The dust to air is a reported
gap (no particulate identity yet).

No library plant consumes ammonium sulfate. The hand-written Tier 0 dataset of the manifest-only
entry is replaced (DESIGN.md D-012).

## Files

`process/` (flowsheet, materials, reactions, design basis, BFD and PFD), `scripts/balance.py`,
`equipment/equipment-list.yaml`, `lca/` and `DESIGN.md` (decisions D-001 to D-012, core limits
L-1 to L-5, open inputs). Needs cheme-as-code 1.13.0.
