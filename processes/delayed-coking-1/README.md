# Delayed coking of vacuum residue

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage (Tier 2) delayed coker for 1.0 Mt/a of Johan Sverdrup vacuum residue (19.0 wt% carbon
residue, 1.84 wt% S), once-through, making fuel-grade green petroleum coke, coker gas, naphtha and gas
oils. Fluid coking, flexicoking, needle coke and calcining are not covered.

## How it works

The residue is preheated against the main fractionator's pumparounds and heated in a fired heater to
496 degC, with some steam to keep it moving. It cracks mostly in the coke drum behind the heater: the
vapours leave overhead and the coke fills the drum. Drums work in pairs. One fills for 18 h while the
other is steamed out, quenched with water, opened, cut out with high-pressure water jets, closed and
warmed again. The vapours are split in the main fractionator (light and heavy coker gas oil), and its
overhead goes through the wet gas compressor to the gas plant (coker gas, stabilised naphtha).

**The flowsheet is a year average of that cycle** (DESIGN.md D-006). It is right for an inventory per
kg, not for sizing the quench, blowdown or cutting equipment.

| file | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet, its surrogate components and reactions; BFD and PFD generated from them |
| `scripts/yields.py` | derives the yields, the feed lumps and the lumped coking reaction from the sources (balance-output contract for S1) |
| `scripts/balance.py` | heater duty and fuel, quench water, every other duty and power (balance-output contract) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | concept-level equipment, lines and instrument functions of the flowsheet; no P&ID yet (D-011) |
| `scripts/line_sizes.py` | first-pass line diameters from assumed velocities, checked against the line list |
| `lca/lca.yaml`, `lca/dataset.yaml` | the LCI study and the dataset generated from the flowsheet |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-011), the core limits L-1 to L-4 |

## Key numbers (per t of residue)

| | |
|---|---|
| green coke, dry | 252.3 kg (REF BREF: 25 to 30 %) |
| coker gas incl. H2S / naphtha | 89.5 / 162.9 kg |
| light / heavy coker gas oil | 187.0 / 308.3 kg |
| liquids together (naphtha and gas oils, C5+) | 658.2 kg (reported for conventional coking: about 650 kg, at a lower drum pressure; D-004) |
| heater duty / fuel / its CO2 | 1046 MJ / 1163 MJ / 63.8 kg (REF BREF: 800 to 1200 MJ of fuel) |
| electricity | 15.8 kWh (REF BREF: 20 to 30 kWh) |
| steam used / raised and exported | 55 kg / 77 kg (53 kWh) (REF BREF: 50 to 60 / 50 to 125 kg) |
| cooling water | 90 kWh, 4.6 m3 at 17 K (REF BREF: 6 to 10 m3) |
| make-up water / sour water | 72 / 99 kg |

Allocation by energy over the five products and the exported steam: 19.8 % of the burdens to the coke.

## What is weak

- **The yields are a pilot-plant correlation** (University of Tulsa, 2002) with its own scale-up factors,
  without recycle. Its coke is at the low end of open figures: the Gary et al. correlation gives 30 %
  for the same carbon residue. Its liquid yield, 65.8 %, is probably 2 to 3 points high for a real unit
  with recycle (D-004). The product qualities are partly ASSUMED (nitrogen split, naphtha
  olefins and hydrogen).
- **The heater duty rests on pyrolysis enthalpies of two other residues**, taken from an abstract. The
  spread of the two values is about +/- 70 MJ/t of fuel; other residues in the same source are much higher.
- **Surrogates.** Core takes no pseudocomponents (core#44), so feed and products are defined molecules;
  their formulas carry C, H, S and N, not the boiling curves. Metals are left out.
- **Electricity is below the REF BREF's range**: coke handling, water pumps and buildings are missing.
- **Direct releases are missing**: drum venting and opening, coke dust and fugitives have no factor and are
  declared exclusions, so the direct VOC and methane of the unit are not zero but unknown.
- Not reviewed.

## Linking

The feed links the vacuum residue of `refinery-distillation-1` (`lca/mappings.yaml`). The products carry
the registry slugs `petroleum-coke`, `refinery-fuel-gas`, `coker-naphtha`, `coker-light-gas-oil` and
`coker-heavy-gas-oil`. The coke is not offered as an Atlas producer yet: `titanium-dioxide-1` and
`silicon-carbide-1` keep the shared `petroleum-coke` entry until their coke grade is reviewed (DESIGN.md
D-009). The exported steam is a co-product, not a supply for other entries.
