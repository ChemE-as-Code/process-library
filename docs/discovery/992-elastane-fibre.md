# Elastane fibre production (40-denier spandex)

Discovery brief for [#992](https://github.com/ChemE-as-Code/process-library/issues/992), under #174. **Unreviewed. Calculation maturity is not assessed.**

The functional unit is **one tonne of finished, bare 40-denier elastane yarn on tubes at the plant gate**, net of tubes and packaging. A supplier offers white yarn at this linear density [A]. The engineering target is the three-filament construction tested in [B], Table 3, Example 7. Equivalence to the supplier's formulation, colour and release specification is OPEN.

## Route evidence and selection

| Route | How the strand forms | Demonstrated scale and limits |
| --- | --- | --- |
| Dry | Hot gas evaporates solvent from extruded dope. | The 1994 patent estimated that dry-spinning variants accounted for about 80% of all spandex production [F, col. 9, lines 2–6]. Phoenix lists a used dry-spinning plant rated at 6,300 TPY for 10–1,680 denier yarn [C]. Whether TPY means short or metric tons per year is OPEN. |
| Wet | A nonsolvent bath coagulates dissolved polymer, leaving solvent to separate from bath liquor. | Yarn trials including 140 denier [D]. Plant throughput OPEN. |
| Melt | Thermoplastic polyurethane solidifies on cooling without a spinning solvent. | The 1994 patent reported limited use of melt spinning [F, col. 8, lines 51–55]. Sun Fashion markets MOBILON Spandex as melt-spun elastic yarn made without DMAc [E]. Plant throughput and equivalence to bare 40-denier yarn remain OPEN. |
| Reaction | Extruded prepolymer reacts with diamine in a bath, coupling chain extension to filament formation [F]. | Demonstrated scale OPEN. The route description supplies no basis here for sizing a line. |

Select **dry spinning** because [B] connects measured reactant charges to a tested yarn at the saleable count. The 1994 patent also supports this choice, reporting that dry-spinning variants accounted for about 80% of spandex production while melt spinning saw limited use [F]. Phoenix lists 168 spinning cells and a solvent recovery unit at the same plant [C]. Operating history, recovery performance and commercial deployment of this exact recipe remain OPEN.

## Purchased feeds and plant boundary

- [PTMEG #1677](1677-ptmeg.md) proposes the same nominal 1000 g/mol glycol. Stop upstream accounting at purchased PTMEG. THF polymerisation and [thf-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/thf-1) are outside.
- Buy monomeric MDI ([mdi-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1), isomer specification OPEN), ethylenediamine (EDA, [ethyleneamines-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyleneamines-1)) and 2-methyl-1,5-pentanediamine (MPMD, separate supply OPEN). Exclude their manufacture and that of diethylamine, finish and solvent.
- [Prepolymers #1516](1516-polyurethane-prepolymers.md) shares the dry nitrogen capping step but uses 2.6 mol MDI/mol glycol and sells the intermediate. Here the calculated ratio is about 1.50. Include capping once on site and transfer directly to dissolution. Omit stripping and blocking.

In [B], Example 7, react neat glycol and molten MDI under nitrogen at 90 °C for 120 min. Dissolve the NCO-ended intermediate in N,N-dimethylacetamide (DMAc). Mix in the diamine extenders and monofunctional diethylamine stopper in DMAc, then stir for 15 min. The diamines form urea links in the polyurethane chain. Hold the dope, filter and meter to a spinneret (filtration ASSUMED). The trial used 15 lb/h of nitrogen entering the cell at 400 °C, cell wall temperatures of 210–290 °C across heating zones and take-up at 667 yd/min [B, col. 15]. Apply lubricant and wind onto tubes.

Include gas heating, solvent capture, purification and recycle. ASSUMED configuration is cooling and condensation of cell exhaust, polishing the gas before recirculation, and distilling condensate to return dry DMAc to dope and reagent preparation. Purge treatment, water ingress and recycle purity are OPEN.

## Recipe and equivalents

All charges below are from [B, Example 7]. The recipe used Isonate 125MDR. Dow’s ISONATE 125 M [G] serves only as a proxy for MDI identity. Calculations use ASSUMED nominal molar masses in g/mol of 1000 for bifunctional PTMEG, 250.25 for MDI, 60.10 for EDA, 116.21 for MPMD and 73.14 for diethylamine, with 42.02 g per mol NCO groups. Count each primary or secondary amine group once for chain growth or stopping.

- Capping gives 2 × 250.0/1000 = 0.5000 mol OH and 2 × 93.88/250.25 = 0.75029 mol NCO. Calculated NCO/OH = 1.50058. Complete OH consumption leaves 0.25029 mol NCO.
- The reported 2.962 wt% NCO gives (250.0 + 93.88) × 0.02962/42.02 = 0.24240 mol available, 0.00789 mol below prediction.
- Both solutions supply 2.0 meq/g. Extender supplies 123.35 × 0.002 = 0.24670 mol NH groups and stopper supplies 4.75 × 0.002 = 0.00950 mol. Total = 0.25620 mol.
- Calculated NCO/NH including stopper is 0.25029/0.25620 = 0.977 by charge or 0.24240/0.25620 = 0.946 by assay. Apparent excess NH is **0.00591 or 0.01380 mol** respectively. Check lot OH number, moisture and amine titres before specifying endpoint control. Excess groups could be chain ends. Free amine carryover is OPEN.

## Calculated mass balance

ASSUMED screening case takes finish at 1 wt% of finished yarn, other additives at zero, no rejects, all non-solvent charge retained and complete DMAc removal. Actual pickup, stabilisers, amine volatilisation and residual solvent are OPEN. With the reported 90/10 molar extender split, the following calculations use unrounded intermediates.

| Feed | Recipe mass calculation (g) | kg/t finished yarn |
| --- | --- | ---: |
| PTMEG | 250.0 | 701.77 |
| MDI | 93.88 | 263.53 |
| EDA | 0.24670/2 × 0.90 × 60.10 | 18.73 |
| MPMD | 0.24670/2 × 0.10 × 116.21 | 4.02 |
| Diethylamine | 0.00950 × 73.14 | 1.95 |
| Lubricating finish | applied downstream, 1000 × 0.01 kg/t | 10.00 |
| DMAc, gross | 628.91 + 123.35 + 4.75 − (6.672002 + 1.433450 + 0.694830) | 2100.28 |

The first five rows sum to 352.680282 g. Multiply each recipe mass including 748.209718 g DMAc by (1000 − 10)/352.680282 to obtain kg/t. The ideal addition balance closes with 990 + 10 = 1000 kg yarn and 2100.28 kg solvent leaving the cell, zero mass residual by construction despite the equivalents discrepancy.

**Calculated evaporation and recovery inlet load** = 2100.28/1000 = **2.10028 kg DMAc/kg yarn**. For net reusable fraction R of evaporated DMAc, return 2.10028 × R kg/kg and buy 2.10028 × (1 − R) kg/kg at steady state. R, actual recovery, losses and their split among vents, wastewater and still bottoms are OPEN. Gross evaporation cannot be counted as an air emission. Plant heat and electricity are OPEN. Use the trial flow and temperatures as starting points for gas loop sizing. Plant gas circulation, exhaust conditions and recycle fraction are still needed to estimate heater, chilling or distillation duties.

## Exposure, emissions and priority

MDI can sensitise the respiratory tract [H]. Evaluate enclosed charging and sampling and exposure during maintenance. DMAc can enter through skin and affect the liver [I]. Check leaks at pumps, spinneret cleaning, exhaust breakthrough and solvent in wound yarn. Quantify fugitive amines, finish mist, filter waste and off-grade yarn separately. Nitrogen asphyxiation, hot solvent fire risk, reaction heat removal, control effectiveness and regulatory compliance are unassessed.

**Keep P3.** Seek paired plant records for saleable yield, finish pickup, solvent purchases and return purity, vent and effluent measurements, and metered utility use at this count. These would establish the net burden of the solvent loop and whether the trial scales to commercial quality.

## Source register

Letters identify sources throughout. Only factual observations and original calculations are used.

- A — [Dongguan Letswin Textile Technology, Spandex Yarn 40D](https://www.letswintex.com/spandex-yarn-40d.html), product description and Specs. Commercial listing, no open licence assumed.
- B — [US 9567694 B2](https://patentimages.storage.googleapis.com/9a/c1/4b/4f7ed7ab2a1a6f/US9567694.pdf), Example 7, col. 12 lines 54–65 through col. 13 lines 1–15, spinning in col. 15 lines 46–58 and Table 3. Published patent, facts only, no patent licence inferred.
- C — [Phoenix Equipment, Spandex Plant 6,300 TPY, stock 306](https://www.phxequip.com/plant/132/spandex-plant-6-300-tpy), description of the 1994 plant, rated capacity, yarn range and equipment inventory. Seller listing, no open licence assumed.
- D — [DE 1669555 B2](https://patents.google.com/patent/DE1669555B2/en), wet spinning discussion and Example 2. Published patent, facts only, no patent licence inferred.
- E — [Sun Fashion, MOBILON](https://sunfashion.co.jp/english/product/mobilon-elastomer/), “MOBILON Spandex” section. Vendor material, no open licence assumed.
- F — [US 5340902 A](https://patents.google.com/patent/US5340902A/en), 1994, col. 8, lines 43–55 (prepolymer conversion and limited melt spinning) and col. 9, lines 2–6 (dry-spinning share). Published patent, facts only, no patent licence inferred.
- G — [Dow, ISONATE 125 M](https://www.dow.com/en-us/pdp.isonate-125-m-isocyanate.78292z.html), product description of the MDI blend (about 97% 4,4′-MDI and 3% 2,4′-MDI). Vendor material, no open licence assumed.
- H and I — NIOSH Pocket Guide, [MDI](https://www.cdc.gov/niosh/npg/npgd0413.html) and [DMAc](https://www.cdc.gov/niosh/npg/npgd0218.html), Exposure Routes, Symptoms and Target Organs. US federal government works, public domain in the US.
