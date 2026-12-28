# Food-grade agar from harvested red seaweed

**Defined brief for [#712](https://github.com/ChemE-as-Code/process-library/issues/712)**, from the [encyclopedia review](https://github.com/ChemE-as-Code/process-library/issues/174). Industrial production is established (A, B). Library maturity remains unassessed. The calculations below test the proposed boundary with assumed feed properties. Plant validation is **OPEN**.

## Feed, boundary and grade

Start at receipt of freshly harvested *Gelidium sesquipedale* and finish at the sifted powder bin. Cultivation and harvesting are upstream. Purifying agarose would be a separate downstream extension. Choose this species for its industrial history in Iberia (B) and because *Gelidium* can go straight from washing to extraction (A). **ASSUMED** immediate processing avoids a storage drying step. Fresh feed contains **ASSUMED** 80% water by mass and 25% agar on dry matter. Neither is a measured lot assay.

Select conventional industrial food agar powder. Use the historical commercial criteria in B as design targets, pending a current buyer specification.

- Moisture below 18% and ash below 5% (B). Confirm the ash reporting basis with the buyer.
- Gel strength above 750 g/cm² by Nikan-Sui (B). Prepare a fully dissolved 1.5% agar solution, set at 20 °C and measure the load per area causing rupture in 20 seconds. A ramped-load result is not interchangeable.
- **Functional unit** — 1,000 kg of dry agar product solids, including permitted ash. At **ASSUMED** 10% moisture this gives 1,000 / 0.90 = 1,111.1 kg of saleable powder. Release also requires microbiological and contaminant checks (B).

## First flowsheet

Follow the industrial food route in A.

1. Screen and wash away shells, grit and salt. Omit caustic treatment and acid neutralisation. For a *Gracilaria* alternative, hot sodium hydroxide treatment improves gel strength, followed by rinsing and potentially a dilute acid wash (A).
2. Extract in pressurised hot water at 105 °C for 2 h, the lower ends of the ranges in A. Screen out fibrous residue, add filter aid and polish through a filter press. Keep the liquor hot to prevent gel formation in the filter.
3. Cool the clear liquor to gel. Use **pressure syneresis** between cloth-covered plates. Increase pressure gradually over about 24 h to reach about 20% solids (A). Allow for batch capacity and higher capital cost.
4. Shred the pressed gel, dry with hot air, mill and sieve. Screen size is **OPEN**.

Freeze–thaw disrupts the gel so water drains on thawing. It requires refrigeration and leaves only about 10–12% solids (A). At 10%, the dryer would receive 1,000 / 0.10 = 10,000 kg instead of 5,000 kg, an extra 5,000 kg of water per functional unit (calculated). This favours pressing even before counting refrigeration.

## Screening balance

All streams below are calculated in kg per functional unit. **ASSUMED** recovery into clarified liquor is 80% of feed agar, with no subsequent solids losses. Dry feed is therefore 1,000 / (0.25 × 0.80) = 5,000 kg. The combined residue includes 250 kg of unrecovered agar and 3,750 kg of other solids. **ASSUMED** residue holds 4 kg water per kg dry solids. Lump wash rejects and filter solids together and neglect dissolved losses, extraction evaporation and filter aid mass.

Use the approximate 1% agar gel in A as the clarified extract concentration by mass, with no dilution on cooling. Thus extract mass is 1,000 / 0.01 = 100,000 kg. **ASSUMED** wash water is 10,000 kg with equal liquid discharge and no net change in feed moisture. Extraction makeup follows by difference, 99,000 + 16,000 − 20,000 = 95,000 kg.

| Stream | Dry solids | Water | Total |
| --- | ---: | ---: | ---: |
| In — harvested weed | 5,000 | 20,000 | 25,000 |
| In — wash water | 0 | 10,000 | 10,000 |
| In — extraction makeup | 0 | 95,000 | 95,000 |
| Internal — clarified extract and set gel | 1,000 | 99,000 | 100,000 |
| Internal — pressed gel | 1,000 | 4,000 | 5,000 |
| Out — wash discharge | 0 | 10,000 | 10,000 |
| Out — wet residue | 4,000 | 16,000 | 20,000 |
| Out — press liquor | 0 | 95,000 | 95,000 |
| Out — dryer vapour | 0 | 3,888.9 | 3,888.9 |
| Out — powder | 1,000 | 111.1 | 1,111.1 |

Inputs and outputs each total 5,000 kg solids and 125,000 kg water. The press removes 99,000 − 4,000 kg mechanically. Only 4,000 − 111.1 kg evaporates in the dryer.

## Minimum heat and utilities

Calculated partial duties for a single pass without heat recovery, using **ASSUMED** inlet temperature 20 °C, water heat capacity 4.18 kJ/(kg·K) and evaporation enthalpy 2.4 MJ/kg.

- Extraction water heating requires (20,000 + 95,000) × 4.18 × (105 − 20) = **40.86 GJ** per functional unit after unit conversion.
- Dryer latent heat requires 3,888.9 × 2.4 = **9.33 GJ** per functional unit after unit conversion.
- Combined minimum for these terms is **50.19 GJ**. This excludes heating solids, equipment and drying air, holding losses and utility inefficiency. Recovering heat from hot filtrate could reduce purchased heat. A comparable metered plant energy figure is **OPEN**.

## Library fit and outstanding work

Reuse the washing, aqueous extraction, filtration, pressing, drying and milling operations from [sodium alginate](709-alginates.md), with new conditions and splits. Replace carbonate extraction, calcium precipitation, acid conversion and neutralisation with pressurised water extraction and cooling-induced gelation. The gel press needs its own cycle and solids data.

**Open items**

- Verify fresh moisture, agar assay, recovery and gel strength on the same harvest lot. Confirm direct wet processing and buyer release limits.
- Determine filter aid type and dose (A), actual water demand including cleaning, and salt and organic loads in wash water and press liquor. **ASSUMED** segregated collection for wastewater treatment. Treatment requirements and recycle potential are **OPEN**.
- **ASSUMED** send screened biomass for composting after salt and contaminant checks. Confirm local acceptance and separate spent filter aid for approved disposal. No coproduct credit.
- Measure gel cooling duty, press throughput, dryer inlet solids and steam and electricity use.

**Next deliverable** — a reconciled batch stream sheet for a fresh *G. sesquipedale* trial, recording weighed inputs, residue, extract, press liquor and powder with solids assays and the final Nikan-Sui result.

## Source register

- **A** — D. J. McHugh, FAO, [A guide to the seaweed industry, chapter 3](https://www.fao.org/4/y4765e/y4765e06.htm), §3.1.1, food-grade production, especially the discussion around figures 7–11. Industrial operations and dewatering endpoints. FAO copyright, factual use only.
- **B** — R. Armisen and F. Galatas, FAO, [Production and utilization of products from commercial seaweeds, chapter 1](https://www.fao.org/4/x5822e/x5822e03.htm), opening industrial history, food-grade specifications paragraph and gel strength discussion at figure 12. Species, commercial limits and test method. FAO copyright, factual use only.
