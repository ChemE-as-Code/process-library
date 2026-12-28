# Butter and anhydrous milk fat

**Reference case proposed for [#765](https://github.com/ChemE-as-Code/process-library/issues/765)**: salted sweet-cream butter from raw milk, by separation, cream pasteurisation, ageing and continuous churning. Anhydrous milk fat (AMF) from the same cream is an extension with its own basis. The parent tracker is #174.

This is an unreviewed hand balance. No process ID, tier or maturity is claimed. Numbers in parentheses such as (1) point to the source register. Values without a source are **ASSUMED**, *calculated* here, or **OPEN**.

## Result in brief

One tonne of butter at 81% fat needs about **21.2 t of raw milk** at 3.9% fat. It leaves **19.1 t of skim milk** and **1.07 t of buttermilk**. The butter holds 98.2% of the milk fat. For energy, the best butter-specific evidence is a 2009 survey of Irish plants: means of **142 kWh of electricity and 221 kWh of heat per tonne**, with wide ranges (3).

## Basis and boundary

| Item | Butter | Anhydrous milk fat (extension) |
| --- | --- | --- |
| Functional unit | 1 t packed butter | 1 t packed AMF |
| Composition used | 81.0% fat, 15.9% water, 1.5% milk solids-not-fat, 1.6% salt (**ASSUMED** target) | 99.8% fat, at most 0.1% water |
| Standard met | EU definition: fat 80% to below 90%, water at most 16%, dry non-fat milk material at most 2% (1). Codex CXS 279: fat at least 80%, with no upper fat limit stated; water at most 16%, milk solids-not-fat at most 2% (2a) | Codex 280: fat at least 99.8%, water at most 0.1% (4) |
| Neighbouring grade | Unsalted butter: needs its own water and solids target | "Butteroil" and "milkfat": fat at least 99.6% (4) |

The water target is only 0.1 percentage points below the limit, so moisture control decides whether a batch complies.

**Inside:** raw milk from the reception tank, separation, cream treatment, churning, working, packing, cooling and cleaning in place (CIP). **Outside:** farming and milk collection, drying of skim milk or buttermilk, packaging materials, cold storage after packing, and wastewater treatment. Skim milk and buttermilk leave as chilled liquids.

A site that buys cream starts at the cream line of the balance below. Its milk demand must not be counted again.

## Route

**Butter**

1. **Separation.** Preheat the milk and split it into skim milk and cream. The EU reference document gives cream at 35–40% fat (5, p. 341). This brief uses 40%.
2. **Cream pasteurisation** at 85 °C for 15 s or hotter (2a). A Dutch study uses 95 °C or higher (6, p. 17). Vacuum deaeration is optional, for off-flavours (2a).
3. **Ageing.** Chill the cream and hold it so that the fat crystallises. The temperature programme follows the iodine value of the fat (2a). Holding time is **OPEN**.
4. **Sweet or cultured cream.** Sweet cream is the reference. Cultured butter adds souring in the ageing tank and gives acid buttermilk, which is harder to use (2a).
5. **Continuous churning** (Fritz type). Beating breaks the fat globules and forms butter grains, and buttermilk drains off. Machines for sweet cream make 0.2–10 t/h (2a).
6. **Working and salting.** Kneading disperses the water. Salt is dosed as a slurry; a vacuum section removes air (2a).
7. **Packing**, then chilled or frozen storage (5, p. 341).

**AMF from cream** (2b). Values are from this one supplier source.

1. **Concentration** of 35–40% cream to about 75% fat in a centrifuge, at about 60 °C. A second separator recovers fat from the serum.
2. **Phase inversion** in a homogeniser, which breaks the globules and frees the oil.
3. **Final concentration** to about 99.5% fat. The fat-rich heavy phase is recycled.
4. **Polishing** (optional): wash the oil with 20–30% water and separate it again.
5. **Vacuum drying** at 95–98 °C to at most 0.1% water, then cooling to about 40 °C and filling under nitrogen.

AMF can also be made from **melted butter**. It then skips steps 1 and 2 and suits stored or surplus butter. At least 1.22 t of 82% fat butter is needed per tonne of AMF before losses (*calculated*, 998 / 0.82).

## Butter balance

**Inputs**

| Input | Value | Status |
| --- | --- | --- |
| Raw milk | 3.9% fat, 13.0% total solids | As in the [market milk brief](760-market-milk-cream.md) |
| Skim milk fat | 0.05% | As in the same brief, **ASSUMED** there |
| Cream fat | 40% | Upper end of (5, p. 341) |
| Fat left in buttermilk | 0.5% of cream fat | (2a) gives 0.5% as its example and calls less than 0.7% acceptable; (6, p. 54) also uses 99.5% yield |
| Milk lost to drain | 0.17% of milk received | Butter plant that ships its skim milk (5, Table 5.2, p. 353). 1990s World Bank data, a low case |
| Salt | 16 kg, dosed with 16 kg water | **ASSUMED** 50% slurry |
| Wash water to butter grains | 0 | Washing is rare today (2a). (5) and (6) still describe it |
| Butter lost in packing | 0 | **ASSUMED**; plant value **OPEN** |

**Method.** The non-fat part of milk, cream, skim milk and buttermilk is treated as one serum with 9.47% solids: (13.0 − 3.9) / (100 − 3.9). All milk loss is taken before separation, at milk composition.

- Cream fat = 810 / 0.995 = 814.1 kg, so cream = 814.1 / 0.40 = 2,035.2 kg.
- Separated milk = 2,035.2 × (0.40 − 0.0005) / (0.039 − 0.0005) = 21,118.3 kg. Milk received = 21,118.3 / (1 − 0.0017).
- Serum kept in butter = 1,000 − 810 − 32 = 158 kg. It brings 15.0 kg of solids and 143.0 kg of water, which with the slurry gives the target composition.
- Buttermilk = 2,035.2 − 810 − 158 = 1,067.2 kg.

**Total mass and fat, kg per tonne of butter**

| Stream | Total mass, in | Total mass, out | Fat, in | Fat, out | Fat content |
| --- | ---: | ---: | ---: | ---: | ---: |
| Raw milk | 21,154.2 | | 825.0 | | 3.9% |
| Salt | 16.0 | | 0 | | |
| Slurry water | 16.0 | | 0 | | |
| Milk lost to drain | | 36.0 | | 1.4 | 3.9% |
| Skim milk (co-product) | | 19,083.1 | | 9.5 | 0.05% |
| Buttermilk (co-product) | | 1,067.2 | | 4.1 | 0.38% |
| Butter | | 1,000.0 | | 810.0 | 81.0% |
| **Total** | **21,186.2** | **21,186.3** | **825.0** | **825.0** | |
| **Residual, in minus out** | | **−0.1 kg (−0.0005%)** | | **0.0 kg (0.0%)** | |

*Internal stream:* cream, 2,035.2 kg with 814.1 kg of fat.

The mass residual is rounding. Closure follows from how the balance is built, so it does not validate the inputs. Milk solids-not-fat leave as 1,806.1 kg in skim milk, 100.7 kg in buttermilk, 15.0 kg in butter and 3.3 kg in the loss.

**Sensitivity**

| Change | Raw milk, t/t butter | Effect |
| --- | ---: | --- |
| **Base case** | **21.15** | |
| Milk at 3.7% fat | 22.31 | Milk fat dominates the yield |
| Milk at 4.5% fat | 18.30 | |
| Skim milk at 0.04% / 0.07% fat | 21.10 / 21.25 | Fat in skim milk 7.6 / 13.4 kg |
| Churning loss 0.45% / 0.70% | 21.14 / 21.20 | Buttermilk fat 0.34% / 0.53% |
| Milk loss 1% | 21.33 | (5, p. 381) reports 1% of raw milk wasted in dairies |

More fat leaves in the skim milk than in the buttermilk. Separator performance is therefore worth measuring first.

**Cross-checks**

- **Buttermilk fat.** A laboratory study with 40% cow's cream measured 0.9–1.0% fat for unfrozen cream (7, Table 2), more than twice the value here. Batch churning on a small scale may explain it. A plant assay is needed.
- **Default ratios.** The European dairy footprint rules allow 18 kg of skim milk and 1 kg of buttermilk per kg of butter, from 20 kg of milk (8, p. 122). The ratios here are 19.1, 1.07 and 21.2.
- **Dutch model.** It needs 17.9 t of milk per tonne of butter (6, p. 18). That milk, at its 45 g/l fat and 1.03 kg/l, holds only 782 kg of fat (*calculated*). This is too little for butter at 80% fat by mass, because the model sets butter fat at 800 g per litre. Its milk demand is not used here.

**Washing variant.** Wash water leaves mostly with the drained liquid and carries buttermilk solids with it. It would add equally to both sides of the mass balance. The amount is **OPEN**.

## AMF balance

*Calculated* per tonne of AMF from 40% cream. The serum fat of 1.0% is **ASSUMED**; no plant value was found. The oil enters the dryer at 99.5% fat (2b). All mass removed there is counted as water.

| Stream, kg | Total mass, in | Total mass, out | Fat, in | Fat, out |
| --- | ---: | ---: | ---: | ---: |
| Cream, 40% fat | 2,533.3 | | 1,013.3 | |
| Serum (AMF buttermilk) | | 1,530.2 | | 15.3 |
| Water removed under vacuum | | 3.0 | | 0 |
| AMF, 99.8% fat | | 1,000.0 | | 998.0 |
| **Total** | **2,533.3** | **2,533.2** | **1,013.3** | **1,013.3** |
| **Residual, in minus out** | | **0.1 kg (0.004%)** | | **0.0 kg (0.0%)** |

- Fat recovery from cream is 98.5%. It would be 99.2% at 0.5% serum fat and 96.9% at 2%.
- With the milk and separation inputs above, this cream needs **26.3 t of raw milk** and leaves 23.8 t of skim milk.
- Polishing adds 0.2–0.3 t of water per tonne and removes about the same amount as wastewater. Its fat loss is **OPEN**.

## Utilities per tonne of butter

No measured record of a single, separately metered butter line was found. The four sources below have different boundaries and must not be averaged.

| Source | Electricity, kWh | Heat | Boundary |
| --- | ---: | ---: | --- |
| (3), Irish mean, 2009 | 142 (range 50–324) | 221 kWh = 796 MJ (range 47–438 kWh) | Butter share of **multi-product sites**: churning and direct process, intake and separation, utilities. Electricity mostly metered; heat estimated from steam use. Allocated by the author |
| (6), Dutch model | 197 | 1,560 MJ | *Calculated by its authors*, not measured. All 17.9 t of milk, heated twice, plus butter-making and CIP |
| (9), US representative | 125 | 835 MJ steam | Pasteurisation, refrigeration and mechanical power only. **CIP excluded** |
| (8), European example data | 435 | 1,947 MJ | "Butterfat products" as a group, which includes spreads. An example, not a benchmark |

Units were converted here from kWh, GJ and Btu/lb.

**Proposed starting values: 142 kWh of electricity and 796 MJ of heat**, from (3). The author suspects that some heat for powder was booked on butter, so the true heat may be lower (3, p. 29). At 2,789 kJ per kg of steam, the content used in (6, p. 59), this is about **0.29 t of steam**.

The parts of the Irish mean, in kWh/t (3, p. 26):

| | Direct process | Intake and separation | Utilities | Sum |
| --- | ---: | ---: | ---: | ---: |
| Electricity | 66.6 | 10.6 | 64.2 | 141.4 |
| Heat | 137.6 | 72.0 | 10.7 | 220.3 |

Refrigeration takes 33.7 kWh/t of the electricity (3, Table 3, p. 28). The utilities in that table add up to 73.1 kWh/t, not 64.2. The source notes for the parts above that not every plant supplied a full breakdown, so sample sizes differ; the same may explain this gap.

**Heat check** (*calculated*). Use the milk and cream masses above, 3.77 kJ/(kg K) and 85% heat recovery, both from (6, pp. 57–58).

- Milk from 4 to 60 °C: 21,118 × 3.77 × 56 × 0.15 = 669 MJ.
- Cream from 60 to 95 °C: 2,035 × 3.77 × 35 × 0.15 = 40 MJ.
- The sum is 709 MJ without CIP. It serves **all the skim milk too**, so it depends on recovery and allocation, not on churning. The value in (3) carries only a share of milk intake, so the two cannot confirm each other.

**Chilled water** (*calculated*). Cooling the cream from 60 to 8 °C without recovery removes 399 MJ. That equals **about 19 t of circulated ice water** warmed from 2 to 7 °C, the range in (6, p. 58). It is circulation, not consumption. Heat of fat crystallisation, churning work and butter cooling are not included and are **OPEN**.

**Water and cleaning**

| Item | Value per tonne of butter | Status |
| --- | --- | --- |
| Water | 14.1 m³ | Example for the butterfat group (8, Table 35, p. 123). Not a butter-line measurement |
| Wastewater | 14.1 m³, with 45 kg COD | Default for the same group (8, Table 36, p. 123) |
| CIP chemicals | 30 kg acid and 60 kg base | Same table. The same figures appear for every dairy product group, so they are placeholders. Concentration is not stated |
| CIP heat | 26% of butter energy use | Dutch estimate quoted in (9, p. 25). (6, p. 59) assumes 15% |
| CIP water, cycle count and run length | **OPEN** | No butter-line value found |

The EU conclusions give indicative energy and wastewater levels for market milk, cheese and powder, and energy also for fermented milk. They give **none for butter** (10, sections 4.1 and 4.2). Those levels must not be applied to a butter line. One technique is specific to butter: rinse the cream heater with skim milk or water and reuse the rinse before cleaning (10, BAT 22).

**AMF utilities are OPEN.** Only two duties can be stated here, both *calculated* and before heat recovery. Heating the cream from 4 to 60 °C takes 535 MJ/t AMF at 3.77 kJ/(kg K). Heating the oil from 60 to 95 °C takes about 74 MJ/t at an **ASSUMED** 2.1 kJ/(kg K). Electricity of the separators and homogeniser needs a supplier value.

## Co-products and allocation

Skim milk and buttermilk are co-products, not waste. No credit is taken here. The later allocation must follow the [system model, section 2](../system-model.md#2-multi-functionality), at each of the two splits:

| Split | Share by mass | Share by milk dry matter |
| --- | --- | --- |
| Separation: cream / skim milk | 9.6% / 90.4% | 33.9% / 66.1% |
| Churning: butter / buttermilk | 48.4% / 51.6% | 88.7% / 11.3% |

Shares are *calculated*; added salt is not counted as milk dry matter.

- **Subdivide first.** Cream pasteurisation, ageing, churning and packing do not serve the skim milk.
- **Step 3 of the system model** needs prices per kg at both splits. Above a ratio of 5 it gives economic allocation, otherwise mass. The prices are **OPEN**.
- **Step 5** lets a published sector rule override this. The European dairy rules use dry matter for both splits (8, pp. 106–107). Their stated validity ended in December 2025, so a person must decide whether they still apply.
- The [market milk brief](760-market-milk-cream.md) proposes provisional mass allocation for the same separator. The two entries should use one rule.

## Reference plants and scale

**FrieslandCampina Lochem (Netherlands)** is the proposed reference site. The source lists **permitted maximum capacities of 130 kt/a of butter and 60 kt/a of butter oil**, next to milk powders. They rest on the maximum input expected for 2014–2017 (6, p. 52). They are **not production figures**: actual butter and butter oil output is **OPEN**.

- **Fat at the permit maxima** (*calculated*). If both products ran at their maxima, they would hold about 165 kt/a of fat, at 81% and 99.8% fat. The source puts the site's milk at about 1.2 Mt/a, from a 2018 company share. That milk would hold 47 kt/a at 3.9% fat (**ASSUMED** for this site).
- **Cream supply is conditional.** Only if output came near those maxima would most of the fat have to arrive as cream or another fat-rich feed. At lower output the share would be smaller.
- **Site evidence.** The same page reports that the site takes 55% of the company's cream, and 0.3 Mt/a of cream and other milk products together, citing the 2014 permit application. This supports that cream is received. It gives neither the cream tonnage alone nor its fat content, so the split of fat between milk and cream is **OPEN**.
- Butter from Den Bosch moved there in 2025, and new capacity opened in June 2026 (11). The present capacity is **OPEN**.

**Valio Seinäjoki (Finland)**, named in #765, makes all Valio butters and has a separate fat plant. The site makes about 130 kt/a of fresh products, powders and fats together (12). **No butter or AMF split is published there.** The EUR 70 million programme describes a powder tower, a washing centre and a laboratory, not a butter line.

**Proposed model size:** one continuous line at 5 t/h for 6,000 h/a, or 30 kt/a (**ASSUMED**). It lies within the machine range in (2a) and would need about 635 kt/a of raw milk, or 61 kt/a of cream.

## Interfaces

| Entry | Handover |
| --- | --- |
| [Market milk and cream](760-market-milk-cream.md) (#760) | Supplies surplus cream at 40% fat. Its reception and separation steps are shared |
| [Dairy powders](762-dairy-powders.md) (#762) | Can take the skim milk and the buttermilk. Drying energy stays there |
| [Whey fractionation](750-whey-fractionation.md) (#750) | Whey cream is a possible fat source, with a different serum. Not covered here |

In this library, `lci/open/coverage/candidates.yaml` lists butter and raw cow milk as uncovered. This brief does not change that status.

## Open items

1. Fat assays of skim milk, buttermilk and AMF serum from one plant.
2. Metered electricity, steam and chilled water of one butter line, with CIP reported separately.
3. CIP water, chemicals with their concentration, and run length.
4. Milk and butter losses at start-up, changeover and packing; current values to replace the 1990s data.
5. Ageing time and temperature, and the heat of fat crystallisation.
6. AMF line power, polishing losses and dryer vacuum.
7. Prices for skim milk, cream, butter and buttermilk, and the choice of allocation rule.
8. A raw-milk supplier dataset.

**Next deliverable: a block flow diagram with a stream table for a 5 t/h butter line**, with AMF as a branch from the cream tank. Items 1 and 2 should come first.

## Source register

All sources were accessed on 2026-12-28. Only facts are used, in our own form.

1. Regulation (EU) No 1308/2013, [Annex VII](https://www.legislation.gov.uk/eur/2013/1308/annex/VII), Appendix II, point A.1. Read as the UK-hosted copy. Legislation.
2. Tetra Pak, *Dairy Processing Handbook*: (a) [Butter](https://dairyprocessinghandbook.tetrapak.com/chapter/butter), (b) [Anhydrous milk fat and butter oil](https://dairyprocessinghandbook.tetrapak.com/chapter/anhydrous-milk-fat-amf-and-butter-oil). Supplier publication, all rights reserved. The Codex butter limits were read here, not in the standard itself.
3. R. Geraghty, *Benchmarking Resource Efficiency in Irish Dairy Processing*, Enterprise Ireland, 2011, [PDF](https://leanbusinessireland.ie/includes/documents/Resource%20Efficiency%20Dairy%20Processing%20Ireland%20TOTAL%20JUNE%202011.pdf). Printed pp. 18 (method), 26, 28 and 29. Copyright Enterprise Ireland.
4. Codex Alimentarius, [Standard for milkfat products, 280-1973](https://www.fao.org/input/download/standards/171/CXS_280e.pdf), section 3.3.
5. European Commission, Joint Research Centre, *BAT Reference Document for the Food, Drink and Milk Industries*, EUR 29978 EN, 2019, [doi:10.2760/243911](https://doi.org/10.2760/243911). Read as an Internet Archive copy. Printed pp. 341, 353 and 381. Reuse with acknowledgement under Decision 2011/833/EU, except third-party parts; Table 5.2 names the World Bank as its source, so single facts are restated.
6. J. M. Pierrot and K. M. Schure (2020), [*Decarbonisation options for the Dutch dairy processing industry*](https://www.pbl.nl/sites/default/files/downloads/pbl-2020-decarbonisation-options-for-the-dutch-dairy-processing-industry_4171.pdf), PBL and TNO, The Hague. Printed pp. 17–18, 52, 54 and 57–60. Parts may be reproduced with the source stated.
7. [*Properties of Sweet Buttermilk Released from the Churning of Cream Separated from Sheep or Cow Milk or Sheep Cheese Whey*](https://doi.org/10.3390/foods11030465), Foods 2022, 11, 465. Section 2 and Table 2. CC BY 4.0. Laboratory scale.
8. European Dairy Association and others, [*PEFCR for Dairy Products*](https://eda.euromilk.org/wp-content/uploads/2025/02/PEFCR-DairyProducts_update_final.pdf), February 2025. Printed pp. 106–107 and 122–123. No reuse licence was found, so single facts are restated.
9. A. Brush, E. Masanet and E. Worrell, [*Energy Efficiency Improvement and Cost Saving Opportunities for the Dairy Processing Industry*](https://www.osti.gov/servlets/purl/1171534), Lawrence Berkeley National Laboratory, 2011. Printed pp. 25–26, Figure 4.5.
10. European Commission, [Implementing Decision (EU) 2019/2031](https://www.legislation.gov.uk/eudn/2019/2031/annex/division/4/adopted), Annex, section 4. Legislation.
11. Oils & Fats International, [report on the Lochem expansion](https://www.ofimagazine.com/news/friesland-campina-expands-butter-production-capacity-at-lochem-factory), 17 July 2026. Trade press, fact of operation only.
12. Valio, [news release of 12 September 2024](https://www.valio.com/news/valio-is-investing-eur-70-million-in-seinajoki-production-plant/). All rights reserved, facts of operation only.

**Not used for values:** [Ullmann's chapter](https://doi.org/10.1002/14356007.a16_589.pub3) named in #765 (all rights reserved, not read) and Agribalyse (named in #765 as a lead only). **Leads not read:** Finnegan et al. (2017) on Irish milk powder and butter, and *Water use efficiency of Irish dairy processing*, [Journal of Dairy Science 2019](https://www.journalofdairyscience.org/article/S0022-0302(19)30649-6/pdf), which could not be opened.
