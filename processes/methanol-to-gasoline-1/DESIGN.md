# Methanol to gasoline — proposed design basis

AI-generated discovery brief for [#1563](https://github.com/ChemE-as-Code/process-library/issues/1563).
Unreviewed, without warranty and unsuitable for engineering or safety decisions.
Source keys refer to the reading record below.

## Product and overlap

Propose a future [registry](../../chemicals/chemicals.yaml) mixture
`mtg-gasoline` for stabilised synthetic gasoline blendstock. Its origin and
heavy aromatic treatment distinguish it from `fcc-gasoline`, pyrolysis gasoline
and the olefin plant's `c5-plus-cut`. Leave composition unset pending assays.
Propose [coverage](../../coverage.yaml) item `methanol-to-gasoline`, family
`synthetic-fuels`, chemical `mtg-gasoline`, variant `fixed-bed`. The folder name
is provisional. No coverage or registration is requested in this change.

Overlap check against local coverage and the related work identified in #1563:

- [methanol-1](../methanol-1/) (#118) is the upstream interface. Gas or coal
  origin changes the supply case. Exclude synthesis and purification upstream
  of purchased liquid methanol.
- [mto-olefins-1](../mto-olefins-1/) (related issue #926) also converts
  oxygenates over a shape-selective catalyst. Revisit its quench, water
  separation and coke accounting, keeping its SAPO-34 olefin yields and
  circulating catalyst loop out of the fixed-bed case.
- [e-fuels-1](../e-fuels-1/) (#650) covers the Fischer–Tropsch route.
  The listed `e-fuels` variant `mtj` targets jet fuel. Neither defines this
  gasoline gate. No child issue proposed.

## Route decision and operating boundary

Choose **adiabatic fixed beds**. A and B document commercial operation in
New Zealand and demonstration of fluidised MTG in Germany. The latter offers
continuous regeneration and better temperature uniformity, but requires
solids circulation and separation. Its light olefin recovery can change the
gasoline yield substantially (A, p. 173). Keep it as a separate alternative.
These are historical precedents, not a survey of operating plants today.

**ASSUMED calculation basis** is 1 t dry methanol equivalent over a complete
catalyst cycle. Record purchased water and impurities separately. Annual
capacity, availability, methanol grade, inlet conditions, country and season
remain open. New Zealand is evidence for route selection only.

1. Vaporise feed and approach ether equilibrium over a dehydration catalyst.
   Mix the wet vapour with compressed light gas before ZSM-5 conversion.
   A's pilot reference gives 9 mol recycle per mol charge and a conversion
   bed rise from 360 to 415 °C at a reported 2170 kPa. Check the charge
   definition and pressure reference before sizing. Recycle absorbs heat.
   Recover heat into feed or steam, then cool and condense before separation.
   Close compressor power, purge and bed temperature rise together.
2. Separate gas, liquid hydrocarbons and water. Return light gas with a purge
   to limit inert accumulation. Recover pressurised liquid LPG and export net
   fuel gas after light-end recovery. Stabilise gasoline, fractionate off the
   heavy cut, hydrotreat it with purchased hydrogen and recombine with light
   gasoline (C). Durene can crystallise on cooling. Check cold storage,
   transfer and blended assay before release. Durene maximum, octane, vapour
   pressure, distillation curve, aromatics and LPG and gas acceptance limits
   await a market and buyer. No finished motor fuel compliance claimed.
3. Send oxygenate-bearing water to oil separation, evaluate stripping with
   overhead recovery, then test biological treatment against measured chemical
   oxygen demand and discharge limits. D links oxygenate partition to separator
   conditions. Measure both phases before assigning removal or recovery.
4. Alternate beds through service and isolated oxidative coke removal (A, B).
   For the ideal carbon fraction, C + O₂ → CO₂. Track regeneration air,
   stack CO₂, CO, heat and spent catalyst separately from conversion products.
   Require review of air isolation, hot spots, flammable releases, methanol
   exposure, hydrogen service and wet-stream corrosion before equipment work.

## Independent mass checks

Atom balances for the sequence in A:

- 2 CH₃OH ⇌ CH₃OCH₃ + H₂O
- CH₃OCH₃ → 2 [CH₂] + H₂O
- Net CH₃OH → [CH₂] + H₂O

[CH₂] represents average hydrocarbon units only. Olefin formation, hydrogen
transfer to paraffins, aromatisation and coke formation need separate
selectivities. From registry molar masses for methanol and water in g/mol,
the ideal water fraction is 18.015 / 32.042 = 0.56223 and the hydrocarbon
fraction is (32.042 − 18.015) / 32.042 = 0.43777. Thus the assumed tonne
gives 562.23 kg water and 437.77 kg hydrocarbon before side reactions.

On the same basis, converting A's cycle-average fixed-bed pilot percentages
(Table 5.2-1) to kg gives a residual of
1000 − (434 hydrocarbons + 560 water + 4 carbon oxides + 2 coke and other)
= **0 kg** at reported precision. Methanol plus ether rounds to zero.
This checks total mass only. The combined coke category cannot establish
carbon burned. Air and finishing hydrogen are outside this check, and the
hydrocarbon total includes gases. It cannot serve as a gasoline yield.

## Dependencies and review gate

Screen `hydrogen-1`, `utility-steam-ng-boiler`, `utility-cooling-tower`,
`utility-wwtp` and `utility-flare` for finishing, net steam, cooling, water
treatment and relief respectively. Grid power and regeneration air supply
remain unassigned. Meter internal fuel separately. For exported gasoline,
LPG and fuel gas, document subdivision opportunities and the energy or
exergy allocation choice under the [system model](../../docs/system-model.md).
No cut-off credits or new allocation rule proposed.

A is a pilot cross-check. A commercial cycle balance with net saleable cuts,
utility intensities and emissions is still missing. Obtain per-pass conversion,
space velocity basis, kinetics, catalyst life and losses, coke analysis,
hydrogen demand, recycle composition and cut recoveries. Screen Peng–Robinson
for gas and hydrocarbon recovery and NRTL for aqueous oxygenates against
measured vapour–liquid and liquid–liquid equilibria. Component assays,
interaction data, materials selection and treatment performance remain open.

**Human acceptance pending.** Agree the feed and product envelopes, site and
capacity before the next deliverable, a block flow diagram identifying recycle,
regeneration and effluent interfaces. No automatic progression to detailed
design or 3D.

## Reading record

| Key and title | Year and locator | Access and reading | Reuse limit |
|---|---|---|---|
| A · DOE COGARN, [Coal Gasification: Direct Applications and Syntheses of Chemicals and Fuels — A Research Needs Assessment](https://www.fischer-tropsch.org/DOE/DOE_reports/30076/30076-1/30076-1_sec2.pdf#page=42) | June 1987, §5.2-2B, pp. 171–173, Table 5.2-1 | Open PDF, reactor discussion and pilot yields read | Facts and independent arithmetic only |
| B · Mallon, ExxonMobil, [Fluidized bed Methanol to Gasoline (MTG): A reliable and cost-effective solution for production of renewable gasoline](https://www.exxonmobilchemical.com/-/media/media-assets/media-library-assets/15/fluidized_bed_methanol_to_gasoline_mtg_v6.pdf) | 2021 copyright, slides 7–8 and reactor comparison | Public PDF, timeline and process descriptions read | Vendor copyright, link and facts only |
| C · [Single loop multistage fuel production](https://patents.google.com/patent/US9169166B2/en) | 2015, US9169166B2, description ¶0010 (prior Mobil MTG scheme) | Open patent, prior process discussion read | Technical facts only, no patent clearance |
| D · [Control of waste water chemical oxygen demand in an oxygenate to hydrocarbon conversion process](https://patents.google.com/patent/US4851606A/en) | 1989, US4851606A, claim 1 and description | Open patent, separator discussion and claim read | Technical facts only, no patent clearance |
| [Coal Liquefaction, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a07_197.pub2) | pub2, §§1.1–1.2 and §2.3 pp. 33–35 per issue, year unverified | Licensed pointer only, not consulted here | Citation only, no product data used |
