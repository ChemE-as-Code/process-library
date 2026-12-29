# Citric acid from glucose by submerged fermentation

**Proposed first flowsheet for [#923](https://github.com/ChemE-as-Code/process-library/issues/923)** (P2, [tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)). Use the fermentation and purification sequence at Pernhofen, Austria [1], with purchased glucose syrup and a crystalline food-grade outlet. This discovery brief is unreviewed. **ASSUMED** identifies modelling choices. **OPEN** identifies missing evidence.

## Product and route selection

The functional unit is **1 t net packed anhydrous citric acid** at the factory gate. Use ADM's USP/FCC food acidulant as the commercial target [2]. Its assay range is 99.5–100.5% on an anhydrous basis and its water limit is 0.5%. These are selected release criteria. The Austrian report does not establish that Pernhofen supplies this specific grade.

| *Aspergillus niger* route | Demonstrated scale | Decision |
| --- | --- | --- |
| Submerged liquid culture on glucose or sugar | Commercial. A review attributes about 80% of world output to submerged culture [3]. This is a historical estimate. | Select glucose. Pernhofen lists it as a feed and describes transfer into a production fermenter [1]. Submerged operation there is inferred. |
| Liquid surface culture on sugar medium | Industrial production documented [4]. Individual plant capacity **OPEN**. | Tray culture would require a different fermentation section. |
| Solid-state culture (koji) | Small-scale production in East Asia [4]. Tonnage **OPEN**. | Solid substrate handling falls outside the syrup case. |

**Recovery.** EPA identifies lime and sulfuric acid, solvent extraction and ion exchange as common recovery methods [5]. Plant throughput for the latter two as primary recovery steps is **OPEN**. Select calcium citrate precipitation and acidulation because [1] documents both at commercial scale through to a packed product. Keep ion exchange for polishing. Switching primary recovery would require revisiting both sulfuric acid demand and gypsum production.

## Plant boundary

Jungbunzlauer's Pernhofen installation also produces xanthan and gluconate. Its capacity above 300 t/day applies to the installation [1]. Citric acid capacity remains **OPEN**.

Inside the gate, follow [1, pp. 195–196]:

1. Prepare and sterilise the medium, prepare inoculum and ferment aerobically. Filter out mycelium.
2. Add lime, separate and wash calcium citrate, then add sulfuric acid and filter off gypsum.
3. Polish the liquor by ion exchange and carbon adsorption. Evaporate, crystallise and centrifuge. Redissolve the crystals and repeat crystallisation and centrifugation.
4. Dry, mill, sieve and pack the crystals.

**ASSUMED gate interfaces** for the first model, including auxiliary streams whose rates are **OPEN**:

| Direction | Streams and connections |
| --- | --- |
| In | Glucose syrup including carrier water, inorganic nutrients, starter culture, air for fermentation and drying, make-up and wash water (`demineralised-water-1`), hydrated lime (`hydrated-lime-1`, or slake quicklime from `lime-1` upstream), sulfuric acid (`sulfuric-acid-1`) |
| In | Carbon, replacement resin, regenerants, cleaning chemicals and packaging |
| Utilities | Electricity, steam and cooling water in, condensate, warmed cooling water and heat losses out |
| Out | Packed acid, mycelium for feed use and gypsum for building materials after external cleaning [1, p. 196] |
| Out | Fermenter vent including carbon dioxide, unused air and moisture, dryer exhaust, evaporation condensate, collected fines, spent carbon and resin, packaging scrap |
| Out | Filtrates from citrate washing and precipitation, mother liquor purge, regeneration and cleaning effluent. Screen concentrated organics for `anaerobic-wastewater-pretreatment-1` before biological treatment such as `wwtp-mle` or `wwtp-a2o`. Compatibility is **OPEN**. |

Exclude maize processing (present on site [1]), sugar and molasses production, reagent and utility manufacture, by-product upgrading, wastewater treatment and distribution.

## Screening balance

**ASSUMED** pure dry product, complete acid recovery and a yield of 0.80 mol acid per mol glucose fed. Assign the remaining glucose to complete oxidation for a closed reaction check. This simplification omits biomass growth and dissolved organic losses. Count only consumed oxygen, pure reagents and net reaction water. Carrier water, other air components and auxiliary streams are outside this calculation.

Balanced reactions (*calculated* by atom conservation, with recovery steps from [1]):

- C6H12O6 + 1.5 O2 → C6H8O7 + 2 H2O
- C6H12O6 + 6 O2 → 6 CO2 + 6 H2O
- 2 C6H8O7 + 3 Ca(OH)2 → Ca3(C6H5O7)2 + 6 H2O
- Ca3(C6H5O7)2 + 3 H2SO4 + 6 H2O → 2 C6H8O7 + 3 CaSO4·2H2O

Use H 1.008, C 12.011, O 15.999, Ca 40.078 and S 32.06 [6]. All numerical entries below are *calculated*. Sum atomic weights by formula for each molar mass M. Per mole of product, glucose feed is 1/0.80 = 1.25 mol and oxidation consumes 0.25 mol (*calculated*). Multiply each molar coefficient by 1,000 M / 192.123 to obtain kg per functional unit.

| Stream | mol/mol product | M (kg/kmol) | In (kg) | Out (kg) |
| --- | ---: | ---: | ---: | ---: |
| Glucose | 1.25 | 180.156 | 1,172.14 | |
| Oxygen | 3 | 31.998 | 499.65 | |
| Calcium hydroxide | 1.5 | 74.092 | 578.47 | |
| Sulfuric acid | 1.5 | 98.072 | 765.70 | |
| Citric acid | 1 | 192.123 | | 1,000.00 |
| Gypsum dihydrate | 1.5 | 172.164 | | 1,344.17 |
| Carbon dioxide | 1.5 | 44.009 | | 343.60 |
| Net water | 3.5 | 18.015 | | 328.19 |
| **Total** | | | **3,015.96** | **3,015.96** |

**Closure residual** (*calculated*) = inputs − outputs = **0.00 kg**, or **0.00%** of inputs. This checks reaction bookkeeping only. Pernhofen reports 1,000 kg gypsum per tonne of acid [1, p. 196]. The report does not reconcile that figure with the ideal dihydrate balance. Keep both bases separate pending confirmation of hydration, recovery and reporting conventions.

## Open questions

**Tier 1 — material balance**

- What syrup solids and glucose purity, measured sugar yield, biomass split and broth titre apply?
- What are the actual lime and acid doses, cake compositions, wash ratios, recycle and purge rates, crystal losses and product moisture? Can the gypsum discrepancy be resolved?

**Tier 2 — equipment, utilities and emissions**

- Establish batch cycle, working volume, aeration, heat removal and sterilisation duties.
- Verify crystalliser conditions for anhydrous crystals, evaporation and drying duties, polishing consumables and compliance with the full grade specification.
- Measure vent losses, effluent flow, organic load and sulfate by stream before selecting treatment.

## Source register

1. Umweltbundesamt, [REP-0548](https://www.umweltbundesamt.at/fileadmin/site/publikationen/REP0548.pdf#page=197) (2015), printed p. 195, Pernhofen installation, raw materials, history, fermentation and recovery steps 1–2. P. 196, recovery steps 3–4, purification steps 1–10 and by-product rows for gypsum and mycelium.
2. ADM, [Citric Acid Anhydrous, USP/FCC](https://ingredi.com/content/pdfs/Citric_Acid_Anhydrous_PDS.pdf), p. 1, Description and Standard Specifications, assay and water rows.
3. [An overview of key industrial product citric acid production by Aspergillus niger and its application](https://pmc.ncbi.nlm.nih.gov/articles/PMC11956825/), submerged fermentation discussion, worldwide share paragraph citing references 41–44.
4. [Organic Acids](https://api.pageplace.de/preview/DT0400.9780444640475_A36618043/preview-9780444640475_A36618043.pdf#page=116), p. 90, §1.07.2.3, industrial production overview and surface and koji process descriptions.
5. US EPA, [Citric Acid Supply Chain Profile](https://www.epa.gov/system/files/documents/2023-03/Citric%20Acid%20Supply%20Chain%20Profile.pdf#page=2), PDF p. 2, Manufacturing Process, recovery methods.
6. CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), rows for atomic numbers 1, 6, 8, 16 and 20.
