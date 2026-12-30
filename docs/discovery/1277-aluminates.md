# Aluminates – merchant sodium aluminate solution

**Unreviewed discovery brief** · [#1277](https://github.com/ChemE-as-Code/process-library/issues/1277) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · [Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Library priority P3. Discovery priority pending qualification. **Deployment unverified.** The manufacturer identifies a product and route, but independent confirmation of a specific production line, throughput and operating balance remains **OPEN**.

## Product and route choice

Use **1,000 kg of stabilized liquid sodium aluminate at bulk loadout** as the reference flow (ASSUMED). [USALCO 45 technical data sheet, p. 1](https://www.usalco.com/wp-content/uploads/2021/08/USALCO_TDS_Sodium_Aluminate_Solution_45_Percent-6-30-20.pdf) connects the grade to dissolution of alumina trihydrate in aqueous caustic, tanker shipment and uses including water treatment and zeolite manufacture. Its Specifications section gives 24.6–25.4 wt% Al₂O₃ equivalent and 18.8–19.8 wt% Na₂O equivalent on delivered solution, with 1.25–1.29 mol Na₂O per mol Al₂O₃. Apply these limits together. The nominal 45% solids designation does not give the mass fraction of anhydrous sodium aluminate.

The [Australian Drinking Water Guidelines, sodium aluminate](https://guidelines.nhmrc.gov.au/australian-drinking-water-guidelines/part-5/treatment-chemicals/sodium-aluminate) describe liquid grades with excess alkali and discuss purity for water treatment. Their generic composition cannot substitute for this supplier's assay. [US 2734796, Example 1](https://patents.google.com/patent/US2734796/en) independently demonstrates heated, agitated mixing of commercial trihydrate and caustic for a solid product. Only the dissolution step informs this boundary.

The liquid route avoids solidification, crushing and drying. Buying purified hydrate also keeps bauxite digestion, residue management and carbonate sintering outside the plant. Barium aluminates would require a separate product definition and balance.

Bibliographic leads only — R. J. Keller and J. J. Len, [Aluminates](https://doi.org/10.1002/0471238961.0112211311051212.a01), Kirk-Othmer Encyclopedia of Chemical Technology (2000), and [Aluminum Compounds, Inorganic](https://doi.org/10.1002/14356007.a01_527.pub2), Ullmann's, pub2, §§2.1–2.2 (sodium and barium routes). Detailed edition and section review remains **OPEN**. No design values come from either chapter.

## Gate-to-gate operations

The following equipment and recovery choices are **ASSUMED** pending plant evidence.

1. Receive Bayer aluminium hydroxide, aqueous sodium hydroxide, process water and a purchased stabilizer package. Meter hydrate into a heated, stirred caustic dissolver. Include steam, electricity and cooling water at the utility connections.
2. Polish the liquor by filtration for insoluble feed impurities. Return recovered filtrate to blending and send wet alkaline cake to treatment. No bulk precipitation or hydrate recovery is intended.
3. Adjust water and alkali to assay, stabilize against precipitation, cool and test before tank storage and loading. The ideal balance below permits dilution without evaporation. Actual water losses and stabilizer addition sequence are **OPEN**.
4. Return compatible off-spec liquor to the next batch within impurity limits. Track rejected batches, equipment washes and unrecovered liquor to wastewater treatment. Account for hydrate dust at charging and water vapour and entrained caustic mist at vents. Capture efficiencies, discharge composition and final disposal are **OPEN**. No saleable co-product or recovery credit is assumed.

Exclude upstream feed manufacture, outbound transport and customer use. In the library, `alumina-1` circulates Bayer aluminate liquor to precipitate hydrate for calcination. Its [product declaration](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alumina-1/process.yaml) exports smelter-grade oxide. Neither intermediate liquor nor uncalcined hydrate is a declared merchant output. A separate hydrate supply inventory is **OPEN**. [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/process.yaml) offers `product:NAOH` at 50 wt% NaOH by solution mass.

## Calculated feed check

Use the formal dry-equivalent reaction

    Al(OH)₃ + NaOH → NaAlO₂ + 2 H₂O

In water the equivalent ionic balance is Al(OH)₃ + OH⁻ → [Al(OH)₄]⁻. Formal reaction water stays in the liquor. Each mole of Al₂O₃ equivalent requires two moles of hydrate and stoichiometrically one mole of Na₂O equivalent.

**ASSUMED** design point within the supplier limits — 25.0 wt% Al₂O₃ equivalent in solution and 1.27 mol Na₂O per mol Al₂O₃. Assume pure dry hydrate, complete dissolution, all sodium from caustic and no losses. Omit stabilizer mass for this check only. Using rounded formula masses in kg/kmol, the reference shipment contains 250 / 101.96 = 2.452 kmol Al₂O₃ equivalent (use unrounded amounts below).

| Calculated quantity per 1,000 kg solution | Calculation | Mass |
|---|---|---:|
| Dry Al(OH)₃ feed | 2 × (250 / 101.96) × 78.00 | 382.5 kg |
| Purchased 50 wt% NaOH solution | 2 × 1.27 × (250 / 101.96) × 40.00 / 0.50 | 498.2 kg |
| Added water | Shipment less both feeds | 119.3 kg |

The caustic supplies 249.1 kg pure NaOH equivalent, including 53.0 kg above stoichiometry (27 mol% excess relative to demand). This is a calculated excess, not a measured free-caustic assay. Total Na₂O equivalent is 1.27 × (250 / 101.96) × 61.98 = 193.0 kg, or 19.30 wt% of solution. Dry NaAlO₂ equivalent is (250 / 101.96) × 163.94 = 402.0 kg, consistent with the supplier's 39.6–40.8 wt% Na₂Al₂O₄ equivalent in solution. These assays overlap and must not be summed as separate outputs.

**OPEN before LCI** — obtain hydrate moisture and impurities, stabilizer identity and dose, release tests and storage stability, dissolution temperature and residence time, heat and power demand, filtration yield, recycle and purge rates, vent measurements and waste treatment inputs. Reconcile actual feed water and additive contributions against a weighed shipment before adopting consumption factors.
