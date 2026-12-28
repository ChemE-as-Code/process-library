# Market milk and cream

For #760, select plain cow’s milk standardised to **3% fat by mass** [A], partially homogenised and pasteurised at **72 °C for 15 s** [C]. The functional unit is **1 kg of bulk milk at 4 °C** at the chilled buffer outlet before filling. The calculation basis is 1,000 kg of accepted raw milk. Farm production, collection, filling and distribution lie outside the boundary.

## Line and outlets

Follow the market-milk arrangement in [A]. At reception, weigh, sample and release chilled loads against a site specification (acceptance limits OPEN). Feed from the balance tank through the regenerative plate section to a centrifugal separator. Control cream concentration by density and flow, then meter back only the cream needed for the milk target. Dilute this return with part of the skim to 18% fat [A] for homogenisation and recombine with the remaining skim.

Heat the blend, hold it in a tube sized for the maximum permitted flow and divert underheated milk. Recover heat into incoming milk before final chilling to 4 °C [C]. The alternative UHT route uses brief heating at 135–140 °C and a closed path through aseptic filling [C]. It needs a separate heat balance and filling specification. The selected pasteurised product requires refrigeration.

- **Cream** leaves before milk pasteurisation. Send surplus to separate cream treatment or butter manufacture (#765). No finished cream yield is implied.
- **Skim milk** is entirely internal here. Diversion to powders (#762) or sale as skim requires a new blend balance. A cheese line (#748) could take separately standardised feed. Whey for #750 arises at cheesemaking, with no whey stream here.
- **Flavoured beverages** need their own milk draw, ingredient masses, mixing losses and thermal specification. No additions enter the plain product.
- **Packaging** starts at the filler. Account separately for containers, closures, rejects and filling utilities. None enter the calculations below.

For cleaning in place (CIP), isolate the product circuit, recover displaced milk and segregate the first rinse. Allow for detergent circulation, rinsing and sanitation before release (ASSUMED sequence). Track spent solutions, rinse water and unrecovered solids to wastewater. Fouling limits the production interval over which each wash is spread.

## Fat and total mass

Use the cow’s milk means in [B] on a wet mass basis. These are 13.0% total solids, 3.9% fat, 3.4% protein, 4.8% lactose and 0.8% minerals (ASSUMED proxy for ash). The listed fractions sum to 12.9%, leaving 0.1 percentage point unassigned by difference. Only fat and total mass constrain this split.

The calculation assumes steady operation (ASSUMED) without sludge, holdup changes or product losses for this theoretical balance. Use 40% cream [A] and ASSUMED 0.05% skim fat within the 0.04–0.07% range [D]. Feed fat is 1,000 × 0.039 = 39 kg. All stream quantities below are calculated in kg and rounded after solving.

- Separator cream C = (39 − 1,000 × 0.0005)/(0.40 − 0.0005) = 96.370. Skim S = 1,000 − C = 903.630.
- Cream return R = S × (0.03 − 0.0005)/(0.40 − 0.03) = 72.046. Skim used for dilution is included in S.

| Step | Mass in = mass out (kg) | Fat in = fat out (kg) |
| --- | --- | --- |
| Separation into cream and skim | 1,000 = 96.370 + 903.630 | 39 = 38.5482 + 0.4518 |
| Cream split into return and surplus | 96.370 = 72.046 + 24.324 | 38.5482 = 28.8185 + 9.7297 |
| Skim plus return to milk | 903.630 + 72.046 = 975.676 | 0.4518 + 28.8185 = 29.2703 |
| Overall milk and surplus cream | 1,000 = 975.676 + 24.324 | 39 = 29.2703 + 9.7297 |


## Heat and plant benchmarks

Screen the pasteuriser as a balanced milk exchanger on the final milk flow. Use the 4 → 72 → 4 °C cycle in [C], ASSUMED constant heat capacity of 3.95 kJ/(kg·K) from its cheese-milk example and ASSUMED 95% regeneration at the upper end reported there.

- Without recovery, sensible heating is 975.676 × 3.95 × (72 − 4) = **262.07 MJ** after dividing kJ by 1,000.
- With recovery, external heating is 262.07 × (1 − 0.95) = **13.10 MJ**, or **3.64 kWh** per tonne received (divide MJ by 3.6). Equal cooling duty remains on this ideal cycle before refrigeration efficiency.

The EU industrial benchmark [E] for plants making at least 80% market milk averages **0.1–0.6 MWh per tonne of raw material** annually (100–600 kWh/t). The calculated heater load covers only part of that scope. It omits the heat carried out by warm surplus cream, holding losses, utility conversion, drives, refrigeration power and CIP. The plant range cannot validate exchanger recovery.

For the same product class [E], annual average wastewater discharge is **0.3–3.0 m³/t raw material**, excluding separately discharged cooling water and runoff. Freshwater intake is OPEN because reuse and separate discharges prevent inference from effluent alone.

## Shared burdens

Following [the system model](../system-model.md#2-multi-functionality), assign downstream milk operations directly to milk. For reception and separation assume comparable outlet temperatures and pressures pending measurements. Check the physical exergy rule if the separation delivers distinct thermodynamic states. Otherwise propose provisional mass allocation because common handling scales with throughput. Calculated shares are 97.57% milk and 2.43% cream from the overall masses divided by feed. Both exceed the model’s 1% threshold. Comparable gate prices are OPEN, so the rule remains unresolved. Switch to economic allocation if the higher price per kg exceeds five times the lower [system model, section 2].

## Open items and next deliverable

OPEN items include feed assays and ash, separator discharge losses, start-up and shutdown milk losses, CIP water and chemicals per run, run length, effluent solids, cream outlet state, measured regeneration and paired product prices.

**Next deliverable** — a reconciled campaign balance sheet linking intake and outlet weights and fat tests to separator discharges, first-rinse losses, water meters and heater readings over a complete production and wash cycle.

## Source register

[A]–[D] are Tetra Pak *Dairy Processing Handbook* chapters. Each is treated as copyrighted vendor material, used for individual facts only. [E] is public EU legislation used for numerical benchmarks only. All calculations and descriptions are original.

- [A] [Pasteurized and ESL dairy products](https://dairyprocessinghandbook.tetrapak.com/chapter/pasteurized-and-esl-dairy-products), “Processing of pasteurized market milk”, discussion of Fig. 9.1.
- [B] [The chemistry of milk](https://dairyprocessinghandbook.tetrapak.com/chapter/chemistry-milk), “Quantitative composition of milk”, mean column.
- [C] [Heat exchangers](https://dairyprocessinghandbook.tetrapak.com/chapter/heat-exchangers), “Regenerative heating and cooling”, example following formula 7.1.2 and “UHT treatment”.
- [D] [Centrifugal separators and milk standardization](https://dairyprocessinghandbook.tetrapak.com/chapter/centrifugal-separators-and-milk-standardization), “Skimming efficiency”.
- [E] [European Commission, Implementing Decision (EU) 2019/2031](https://www.legislation.gov.uk/eudn/2019/2031/annex/division/4/adopted), Annex §§4.1–4.2, market milk entries and general definition of specific wastewater discharge.
