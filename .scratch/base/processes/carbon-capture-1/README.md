# CO2 capture with MEA from natural-gas combined-cycle flue gas

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant that captures CO2 with 30 wt% aqueous monoethanolamine (MEA)
from the whole flue gas of the library's natural-gas combined cycle (`power-generation-1`, NETL
Case B31A), and compresses and dries it to 15.3 MPa for a pipeline. The solvent's design point,
its reboiler duty, its losses and its emissions are the measured values of the 2015 MEA campaigns
at the CO2 Technology Centre Mongstad (TCM) on natural-gas flue gas. The material balance is
solved by cheme-as-code, the energy flows come from a balance script, and the LCI is generated
from the flowsheet. Needs cheme-as-code 1.13.0.

The folder also keeps its earlier **Tier 1 dataset of the high-purity variant**:
`lca/datasets/co2-conditioning-ammonia-stripper-vent.yaml`, the compression and TEG drying of an
ammonia plant's CO2 stripper vent after NETL (2023), with no separation. `e-methane-1`,
`salicylic-acid-1` and `e-fuels-1` link that dataset. Both datasets deliver the same registry grade,
`carbon-dioxide/dense-153bara-99.95` (DESIGN.md D-001).

## The process

| block | what happens |
|---|---|
| Pretreatment | The flue gas (3927 t/h, 4.08 mol% CO2, 12 % O2, 83 degC) is cooled to 40 degC in a direct-contact cooler and blown to the absorber. |
| Absorption | 30 wt% MEA, lean loading 0.20 mol/mol, absorbs 90 % of the CO2 (rich loading 0.48). A water wash holds back ammonia and amine. The flue gas's oxygen degrades a little MEA, two thirds of the loss to ammonia. |
| Regeneration | The rich solvent is heated in the lean/rich exchanger and stripped at 0.91 barg and 121 degC with LP steam, 3.62 GJ per t of CO2 (TCM's measured specific reboiler duty). A thermal reclaimer with NaOH removes the degradation products. MEA make-up: 1.6 kg/t. |
| Compression and drying | Six intercooled stages from 192 kPa(a) to 15.3 MPa. Triethylene glycol dries the gas to 400 ppm water after stage 4. The product leaves as dense phase at 30 degC. |

## Key numbers, per t of CO2 product

| item | value |
|---|---|
| CO2 captured | 223.8 t/h, 1.67 Mt/a in 7446 h (90 % of the flue gas's CO2) |
| product | 99.96 mol% CO2, 400 ppm(mol) water, 26 ppm(mol) NH3, 15.3 MPa, 30 degC |
| LP steam (reboiler) | 3.62 GJ (1006 kWh) |
| electricity | 136.5 kWh: blower 36.5, CO2 compressor 87.9, pumps 12.2 |
| cooling water (heat rejected) | 1563 kWh |
| MEA make-up | 1.60 kg (ethanolamines-1) |
| NaOH (reclaimer) | 0.035 kg as 50 wt% caustic (chlor-alkali-1) |
| TEG make-up | 1.0 kg (ethylene-glycol-1) |
| emissions to air | NH3 0.29 kg, MEA 0.08 g |
| wastes | reclaimer waste 4.4 kg; condensates 0.21 t to treatment |

## How it is built

`process/flowsheet.yaml` is solved by `cheme process propagate`. The absorber is three steps of
one column: a mixer, the degradation reaction, and a component split. The stripper, reclaimer,
knock-out drum and dryer are component splits. Their split fractions come from the sourced design
point (`cheme run scripts/balance.py --design`). Three design specifications close the solvent
loop: the MEA make-up holds the rich loading, the condensate bleed holds 30 wt% MEA, and the NaOH
dose is set per t of CO2. `scripts/balance.py` gives the temperatures and duties: the reboiler from
TCM's 3.62 GJ/t, and the compressor on CoolProp's equation of state for CO2. It follows the
library's balance-output contract and closes the plant's energy balance to 0.04 % (the pumps' work
aside). `lca/lca.yaml` defines the LCI study, and `lca/mappings.yaml` links the feeds to their
library producers.

## Allocation and carbon

There is one product, the captured CO2, and it carries the whole capture plant (D-011). The flue
gas is the power plant's waste gas and enters free. `power-generation-1` already counts all of its
stack gas as emitted, so the gas that passes through, including the 10 % of the CO2 not captured,
is not counted again here. The ammonia and MEA the plant adds are its own emissions. The CO2 is
fossil, and no capture credit is given. Whether the CO2 is stored or used belongs to the user's
system.

This differs from the high-purity dataset, which keeps its raw vent gas as a reported gap because
`ammonia-1` emits it. Because the flue gas is free here while `power-generation-1` still emits all
of its CO2, a system that combines the two counts the captured 90 % twice.

Two open maintainer decisions are recorded:

- whether the flue gas is a free input or a reported gap;
- whether capture should be modelled as a treatment service of the emitter instead (ADR 0042's
  `treatment: true`).

## What is weak

- **The reboiler duty is optimistic for 90 % capture.** TCM measured 3.62 GJ/t at 83.4 % capture.
  Other open sources give 3.7 to 4.1 GJ/t for MEA on natural-gas flue gas at about 90 %. The
  benchmark records the value as above IPCC's 2.7 to 3.3 GJ/t for the improved solvents of 2005,
  with this reason.
- **Columns are splits.** There is no rate-based absorber or stripper, and no property package
  for aqueous MEA with CO2 (L-1, L-4). The heat of absorption (-85 kJ/mol) is ASSUMED. It moves
  heat between the condenser and the absorber cooling, not the steam.
- **Solvent chemistry is lumped.** One reaction stands for the oxidative degradation: ammonia plus
  formate. The reclaimer is lumped on the whole lean stream. A third of the MEA loss is put into
  the reclaimer waste as MEA, which is ASSUMED.
- **Energy not counted.** The reclaimer's steam and the TEG regenerator's heat are cut-off entries
  without amounts, because the sources do not state them.
- **No integration with the power plant.** The steam comes from a site boiler. Extracting it from
  the NGCC would lower the plant's power output, which is not modelled.
- **One train.** A plant of this size needs several absorbers in parallel.

## Linking

- **Linked:** MEA to `ethanolamines-1`, caustic to `chlor-alkali-1`, TEG to `ethylene-glycol-1`,
  and LP steam as heat. Electricity, cooling water and the condensates use the shared entries. The
  reclaimer waste is a gap, because there is no shared hazardous-waste incineration entry.
- **Consumers:** `e-methane-1` and `salicylic-acid-1` keep their link to the high-purity dataset.
  `e-fuels-1` links the vent dataset too (its Tier 2 design lets the pipeline CO2 down to 2.9 MPa,
  its D-003). `urea-1`, `npk-fertilizers-1` and `co2-electrolysis-bpm-1` take other CO2 grades
  (DESIGN.md D-012).

## The high-purity dataset (Tier 1)

The hand-written dataset `co2-conditioning-ammonia-stripper-vent` covers one tonne of dense-phase
CO2 from the wet CO2 stripper vent of a natural-gas ammonia plant. The vent is compressed in five
reciprocating stages, dried with TEG and cooled, after the ammonia case of NETL's *Cost of
Capturing CO2 from Industrial Sources* (2023, section 5.1). Per tonne it has:

- 1012 kg of raw vent gas at 97.09 mol% CO2;
- 105.6 kWh of electricity;
- 1.0 kg of TEG;
- 131 kg of cooling-tower make-up.

The raw gas carries no burden of the ammonia plant (the co2-cutoff rule) and is a reported gap.
The weak points are recorded in its own `system_boundary`:

- one design case;
- no regenerator heat;
- the inlet water uncertain (2.91 mol% in NETL's stream table against 1 vol% in its design
  inputs);
- no independent benchmark.
