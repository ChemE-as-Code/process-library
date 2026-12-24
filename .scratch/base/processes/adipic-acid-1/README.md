# Adipic acid by nitric acid oxidation of cyclohexanone with catalytic N2O decomposition

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage engineering project (Tier 2): design basis, a flowsheet whose material balance
core solves, the energy balance, generated BFD and PFD, and a preliminary LCI. 100 kt/a of adipic
acid, continuous. Issue ChemE-as-Code/process-library#600. Until 2026-12-03 this folder held a
manifest-only entry with two hand-written datasets (cyclohexane via KA oil, with and without N2O
abatement); DESIGN.md D-014 says what became of them.

## Route

The conventional nitric acid stage of adipic acid making (US EPA 1991, EPA-450/3-91-026,
section 3.2.2.3; AP-42 6.2):

1. **Oxidation (R-101).** Cyclohexanone, the KA of this plant, comes from the library's
   `cyclohexanone-1` (phenol hydrogenation). It is fed into a mother liquor that circulates 40 mol
   of nitric acid per mol of ketone, over dissolved copper and vanadium, at 313 to 343 K and 0.3
   to 0.4 MPa. 94 % goes to adipic acid, the rest to glutaric and succinic acid.
2. **NOx recovery (C-101, C-102).** Air strips the dissolved gases; 95 % of the NO is absorbed
   back to nitric acid.
3. **N2O abatement (R-301).** The tail gas, about 39 mol% N2O, passes a catalytic N2O
   decomposition reactor (2 N2O -> 2 N2 + O2) at the IPCC 2006 defaults: 92.5 % destroyed, the
   unit available 89 % of the year. Its heat raises steam for the water column.
4. **Water removal and crystallisation (C-201, K-201).** A vacuum column boils off the water,
   the liquor is cooled to crystallise adipic acid, and the mother liquor returns to the
   reactors. A purge keeps the by-product acids at the level BASF's US 5,210,297 reports; its
   nitric acid is distilled off and recycled, the dibasic acid melt leaves.
5. **Purification (K-401, D-401).** The crude crystals are recrystallised from water and dried.

The make-up nitric acid is `nitric-acid-1`'s 60 wt% acid.

## Key numbers (per t of adipic acid, 99.87 wt%)

| | |
|---|---|
| cyclohexanone | 724 kg (92.7 mol% overall yield) |
| nitric acid | 1124 kg of 60 wt% acid (674 kg HNO3) |
| LP steam | 1586 kWh (heat delivered) |
| electricity | 38 kWh |
| N2O generated / emitted | 229 kg / 40.5 kg |
| NO (as NO) / CO2 to air | 3.1 kg / 26 kg |
| dibasic acid melt | 71.5 kg |
| effluent | 1277 kg (0.7 wt% nitric acid) |

## What is weak

- **The N2O generation is a stoichiometric estimate.** The main reaction is written with N2O as
  its only nitrogen product, 0.75 mol per mol of adipic acid, the ketone's electron balance. The
  IPCC default of 300 kg/t is for KA, whose alcohol takes more nitric acid (D-005).
- **The abatement uses the IPCC 2006 defaults.** That gives 82 % removal over the year. Modern EU
  plants do better. Thermal destruction at its IPCC defaults would emit about 10 kg/t (D-008).
  The downtime is modelled as an 11 % bypass in the one steady case (L-4, core#406).
- **The crystallisation and water removal are set by hand** to reproduce the mother liquor of
  US 5,210,297 (L-1). No property package covers these liquors, so the column, crystalliser and
  dryer duties come from `scripts/balance.py` (L-2, L-3).
- **Gaps in the LCI:** the dibasic acid melt's fate, the copper and vanadium make-up, and the N2O
  decomposition catalyst. Neither N2 from the nitric acid nor the tank fume sweep is counted.

## Files

- `process/` design basis, materials, reactions, flowsheet, generated BFD/PFD
- `scripts/balance.py` the duties core does not calculate (balance-output contract)
- `lca/` goal and scope, mappings, and the generated inventory and dataset
- `DESIGN.md` sources, decisions D-001 to D-014, core limits, open inputs
