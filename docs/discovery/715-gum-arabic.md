# Spray-dried gum arabic from raw hashab gum

**First model proposed for [#715](https://github.com/ChemE-as-Code/process-library/issues/715)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): raw lump gum from *Acacia senegal* is cleaned dry, kibbled, dissolved in water, clarified, pasteurised and spray dried to **food-grade** powder (E 414). Candidate name `gum-arabic-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and co-product treatment await agreement. Numbers in parentheses such as (1) point to the source register. Every design value without a source is **ASSUMED** or left **OPEN**.

**Main findings**

- **Cleaning losses and dried-off water are separate streams, about 1 to 16 by mass.** Per tonne of powder, dry cleaning loses 168 kg (153 kg of rejects and 15 kg unaccounted) and the dryer evaporates 2,736 kg of water.
- **The evaporated water comes from two sources.** The dissolver receives 2,761 kg of added water (95%) and 145 kg of moisture in the kibbled gum (5%). Once mixed, they cannot be told apart, so the balance gives no origin for the water that is evaporated or stays in the powder.
- **About 1.28 t of raw gum gives 1 t of powder.** Of the 281 kg difference, 195 kg is lost dry solids and 87 kg is the net fall in water content. A yield quoted on weight alone (78%) mixes the two; on dry solids it is 83%.
- **The rejects are not all dirt.** They include siftings, which are small pieces of gum.
- **Solids content of the solution sets the heat demand.** The dryer needs about 12.5 GJ per tonne of powder at 25% solids, 16.8 at 20% and 9.6 at 30%.

## Grade and variants

**Incoming gum**

| Grade | Description | Decision |
| --- | --- | --- |
| Raw hashab lump | *A. senegal* gum bought before factory cleaning; still holds bark, sand and small pieces | **Selected**: the only grade with a published factory balance (1) |
| Cleaned, or cleaned amber and sifted | Whole or broken lumps, dust and siftings taken out (2, Table 1) | Variant: cleaning losses move upstream to the exporter |
| Hand-picked selected | Largest and palest whole lumps (2, Table 1) | Variant; high price, no need for it before dissolution |
| Siftings and dust | Fines from sorting | Outgoing by-product here; as a feed they need their own impurity data |
| Talha | *A. seyal* gum, more brittle (3) and sold for far less (4, p. 18) | Variant; also allowed as E 414, but rotates light the other way (3) |

**Outgoing gum**

| Grade | Description | Decision |
| --- | --- | --- |
| Spray-dried powder | Dissolved, clarified, pasteurised, dried | **Selected**: the purified grade, with its own moisture limit (3) |
| Kibbled gum | Cleaned lumps broken and screened; no water added | Intermediate here, and also a product in its own right (1; 4, p. 21) |
| Mechanical powder | Cleaned gum milled dry (2, Table 1) | Variant; insoluble dirt is not filtered out |
| Roller-dried, agglomerated or modified gum | Other dryers, or heat treatment | Recorded only |

## Feed and product specification

**Feed (proposed)**

| Property | Value | Evidence |
| --- | --- | --- |
| Species | *A. senegal* only | **ASSUMED** choice; the food text allows *A. seyal* too (3) |
| Moisture | 13% | **ASSUMED**, middle of the 12–14% trade range (1, p. 31) |
| Foreign matter | At most 3–5% | 1, p. 31; trade figure, test method not stated |
| Optical rotation | −25 to −35° | 1, p. 31 |

**Product (proposed)**: JECFA gum arabic, spray-dried form (3). EFSA lists the same four limits for E 414 in the EU, except the granular moisture noted below (5, table of specifications).

| Property | Value | Evidence |
| --- | --- | --- |
| Loss on drying | 8%; limit 10% (105 °C, 4 h) | Value **ASSUMED** inside the 7.6–9.3% of five batches of the feed additive (6); limit from 3 |
| Total ash | At most 4% | 3 |
| Acid-insoluble ash | At most 0.5% | 3 |
| Acid-insoluble matter | At most 1% | 3; the five batches had 0.04–0.05% (6) |
| Starch, dextrin, tannin | Negative in the colour tests | 3 |
| Lead | At most 2 mg/kg | 3; EFSA advised lower limits for toxic elements in the EU (5, section 6) |
| Microbiology | *Salmonella* and *E. coli* negative | 3 |
| Protein | **OPEN** | Not limited in the EU text; industry proposed 3.5% (5) |
| Particle size, viscosity, emulsifying power | **OPEN** | Buyer specifications |

Granular gum may hold more water: 15% in 3 and 17% in the EU text as listed in 5. The EU regulation itself and its later amendments were not checked.

## Boundary and functional unit

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of spray-dried gum arabic at 8% moisture (920 kg dry), in bulk at the plant gate | **ASSUMED** |
| Start | Raw lump gum in sacks at the plant | **ASSUMED** |
| Included | Dry cleaning, kibbling, dissolution, clarification, pasteurisation, spray drying, powder recovery, product sieve | 1 (p. 32 and Fig. 2.5); 4 (p. 21) |
| Excluded | Tapping, collection, sun drying, village sorting, transport, retail packing, use | **ASSUMED** |
| Capacity | **OPEN** | No plant capacity with a usable basis was read |

**Industrial reference.** Gum producer Alland & Robert describes the wet route in its own plants: kibbling, dissolution, decantation, centrifugation, filtration, then spray drying at around 380 °F (193 °C), generally with natural gas (7). The FAO account gives the same order and adds pasteurisation before the dryer (4, p. 21). It is an established process; neither source gives a mass or energy balance.

## First flowsheet

| Step | Purpose | Reported condition |
| --- | --- | --- |
| 1. Dry cleaning: belt, vibrating screen, metal detector | Remove bark, sand, siftings and stray metal | Order as in 1, p. 67 |
| 2. Kibbler, air cyclone and sieve | Smaller, even pieces that dissolve faster | 1, p. 67; 4, p. 21 |
| 3. Stirred dissolver | Make the gum solution | 20% gum, 80 °C water, 30 min in a 2 m³-scale example (8, Comparative Example 1). Another patent names 5–50%, narrowed to 10–40% and 20–30% (9) |
| 4. Centrifuge and filter | Remove what does not dissolve | Filter press (8); decantation, centrifuge and filter (7) |
| 5. Pasteuriser | Reduce microbes and inactivate enzymes | 80 °C for 30 min (8) |
| 6. Spray dryer with cyclone and filter | Evaporate the water | Air 180 °C in, 100 °C out (8); 100–250 °C in, 70–120 °C out (9) |
| 7. Product sieve | Remove lumps | **ASSUMED** |

**No mill after the dryer.** The dryer already makes powder. Milling belongs to the mechanical-powder variant, so step 7 is only a sieve.

**Heat is a quality limit.** The gum protein that gives emulsifying power is sensitive to heat (5, section on manufacturing). Pasteurisation time and temperature therefore need a product test.

## Mass balance per tonne of powder

### Evidence for the losses

**Dry cleaning.** One shift at a Sudanese plant processed 122 t of hashab to 106 t of kibbled gum (1, Table 4.1, p. 70). Our regrouping:

| Stream | t | Share of raw gum (calculated) |
| --- | ---: | ---: |
| Kibbled gum | 106.000 | 86.89% |
| Rejects from cleaning, belt, screen, blower and sieve | 14.528 | 11.91% |
| Unaccounted; the thesis names packing and metal-detector rejects | 1.472 | 1.21% |
| **Raw gum** | **122.000** | **100%** |

- The thesis text gives 11.46% for by-products (p. 73). Its own table adds up to 11.91%, which is used here.
- Gum left after the first cleaning varied from 87 to 98%, depending on origin (1, p. 73). One shift is therefore not an average.
- Merchants in Cameroon lost about 10% when cleaning refuse out of *A. seyal* gum (2, p. 22). This is a different gum and an earlier point in the chain.

**Wet section.** In 8 (Comparative Example 1), 400 kg of milled gum gave 360 kg of spray-dried powder. That is 90% by weight. With **ASSUMED** moistures of 13% in and 8% out, it is 95.2% of the dry solids. It is a single batch, so start-up and hold-up losses probably weigh more than in a continuous plant.

### Inputs

1. Moisture: raw gum, rejects and kibbled gum 13%; powder and dryer dust 8% (**ASSUMED**). No water is lost in dry cleaning (**ASSUMED**).
2. Dry cleaning splits as in the table above. The unaccounted 1.21% is kept as a loss, although part of it is packing, which is outside the boundary.
3. Wet section recovers 95% of dry solids, rounded from the 95.2% above, which itself rests on **ASSUMED** moistures. The split of the other 5% has no source: insoluble matter 1% (**ASSUMED**, set equal to the product limit in 3), dissolved gum held in the sludge 3% (**ASSUMED**), dust lost at the dryer 1% (**ASSUMED**).
4. The solution leaves the dissolver at **25% total dry solids** (**ASSUMED**, middle of the 20–30% in 9).
5. Sludge liquid has the same strength as the clarified solution. No rinse water, no steam injection and no evaporation before the dryer (**ASSUMED**).

### Calculation

- Dry solids to the dissolver: 920 / 0.95 = 968.4 kg. Kibbled gum: 968.4 / 0.87 = 1,113.1 kg.
- Raw gum: 1,113.1 × 122 / 106 = 1,281.1 kg.
- Solution: 968.4 / 0.25 = 3,873.7 kg. Water added: 3,873.7 − 1,113.1 = 2,760.6 kg.

| Stream | Dry solids, kg | Water, kg | Total, kg |
| --- | ---: | ---: | ---: |
| *In* | | | |
| Raw gum, 13% moisture | 1,114.6 | 166.5 | 1,281.1 |
| Dissolution water | 0.0 | 2,760.6 | 2,760.6 |
| **Total in** | **1,114.6** | **2,927.1** | **4,041.7** |
| *Out: product* | | | |
| Gum arabic powder | 920.0 | 80.0 | 1,000.0 |
| *Out: cleaning losses* | | | |
| Dry rejects: bark, sand, siftings | 132.7 | 19.8 | 152.6 |
| Unaccounted in dry cleaning | 13.4 | 2.0 | 15.5 |
| Clarifier sludge: insoluble matter (**ASSUMED** split) | 9.7 | 0.0 | 9.7 |
| Clarifier sludge: gum solution held (**ASSUMED** split) | 29.1 | 88.0 | 117.0 |
| *Out: drying* | | | |
| Dryer dust (**ASSUMED** split) | 9.7 | 0.8 | 10.5 |
| **Water evaporated** | **0.0** | **2,736.4** | **2,736.4** |
| **Total out** | **1,114.6** | **2,927.1** | **4,041.7** |

**Closure: in 4,041.7 kg, out 4,041.7 kg, deviation 0.0 kg (0.00%)**, for total mass, dry solids and water, from unrounded values. Rounded rows may differ by 0.1 kg. Evaporation is found by difference in water, so closure checks the arithmetic and not the inputs.

**Dryer feed:** 3,746.9 kg at 24.8% solids. The strength is just below 25% because the insoluble matter has gone.

### Cleaning losses versus water removed

| Question | Dry solids, kg | Water, kg |
| --- | ---: | ---: |
| Lost in dry cleaning, including unaccounted | 146.2 | 21.8 |
| Lost in clarification (**ASSUMED** split) | 38.7 | 88.0 |
| Lost as dryer dust (**ASSUMED** split) | 9.7 | 0.8 |
| **All losses** | **194.6** | **110.7** |
| Evaporated in the dryer | 0.0 | 2,736.4 |

The raw gum loses 281.1 kg on its way to 1,000 kg of powder. Of this, 194.6 kg is dry solids. The other 86.5 kg is the net difference between the water in the raw gum and in the powder.

**Water around the wet section**

| Water | kg | Share |
| --- | ---: | ---: |
| In: added to the dissolver | 2,760.6 | 95.0% |
| In: moisture of the kibbled gum | 144.7 | 5.0% |
| **Total in** | **2,905.3** | **100%** |
| Out: evaporated in the dryer | 2,736.4 | 94.2% |
| Out: clarifier sludge | 88.0 | 3.0% |
| Out: powder | 80.0 | 2.8% |
| Out: dryer dust | 0.8 | 0.03% |
| **Total out** | **2,905.3** | **100%** |

The two inlet waters mix in the dissolver. The inlet shares describe the mixture only. The balance does not show which water evaporates and which stays in the powder or sludge. The evaporated water is therefore not all added process water. It is still not a loss of gum: evaporation removes no dry solids, so gum yield must be stated on dry solids.

**Rejects contain gum.** If the raw gum meets the 5% foreign-matter limit (1, p. 31), it brings at most 64 kg of dirt. At least 88 kg of the 153 kg of rejects would then be gum (calculated), taken to be mostly siftings (**ASSUMED**). The thesis lumps bark, sand and siftings in one row, so the true split is **OPEN**.

### Sensitivity

Each case changes one input and keeps the others at the reference. No case is a measured plant result.

| Case | Basis of the changed input | Raw gum, kg/t | Dry rejects, kg/t | Water added, kg/t | Evaporated, kg/t |
| --- | --- | ---: | ---: | ---: | ---: |
| Reference | Inputs above | 1,281 | 153 | 2,761 | 2,736 |
| Rejects 10% of raw gum | Value from 2 (p. 22) for *A. seyal*; use for hashab **ASSUMED** | 1,254 | 125 | 2,761 | 2,736 |
| Rejects 2%, clean origin | 98% left after the first cleaning (1, p. 73); no further rejects **ASSUMED** | 1,150 | 23 | 2,761 | 2,736 |
| Wet recovery 98%: 1% insoluble, 0.5% sludge gum, 0.5% dust | **ASSUMED**, recovery and split; no source | 1,242 | 148 | 2,676 | 2,722 |
| Solution at 20% solids | Lower end of 20–30% in 9; use as plant value **ASSUMED** | 1,281 | 153 | 3,729 | 3,676 |
| Solution at 30% solids | Upper end of 20–30% in 9; use as plant value **ASSUMED** | 1,281 | 153 | 2,115 | 2,110 |
| Solution at 40% solids | Upper end of the wider 10–40% in 9; use as plant value **ASSUMED** | 1,281 | 153 | 1,308 | 1,328 |

Cleaning losses move the raw gum demand and leave the dryer unchanged. Solution strength does the opposite. This is why the two must stay separate in the model. At 40% solids the evaporated water exceeds the added water, which shows that gum moisture must be counted. That case is only a limit: viscosity makes strong solutions harder to spray (9).

## Energy, water and residues

**Dryer, minimum.** The latent heat of water at 25 °C is 2.442 MJ/kg (10). Evaporating 2,736.4 kg takes 6.7 GJ per tonne of powder.

**Dryer, with exhaust loss (calculated).** Water enters at 80 °C and leaves as vapour at 100 °C, which takes 2.352 MJ/kg (10). The air supplies this by cooling from 180 to 100 °C, but it must first be heated from 25 °C (**ASSUMED**). The heat demand is 2.352 × (180 − 25) / (180 − 100) = 4.56 MJ per kg of water:

| Solution | Dryer heat, GJ/t of powder |
| --- | ---: |
| 20% solids (**ASSUMED** case) | 16.8 |
| **25% solids (reference, ASSUMED)** | **12.5** |
| 30% solids (**ASSUMED** case) | 9.6 |
| 25% solids, inlet air at 193 °C (7), outlet kept at 100 °C (**ASSUMED**) | 11.6 |

This needs about 80 t of dry air per tonne of powder (heat capacity 1.01 kJ/(kg K), **ASSUMED**). Shell losses, heating of the solids, burner losses and heat recovery are left out.

**Cross-check.** A Dutch guide on spray dryers puts the heat at up to 6 MJ per kg of water (11, p. 4). Our 4.56 MJ/kg lies below that. Its table by feed strength (11, p. 5) corresponds to only about 2.6 MJ/kg (calculated, dry powder), which is close to the latent heat and leaves little room for exhaust losses. Neither figure is for gum, so metered plant data are **OPEN**.

**Dissolution and pasteurisation.** Heating 3,873.7 kg of solution from 25 to 80 °C takes 0.75 GJ/t, with an **ASSUMED** heat capacity of 3.5 kJ/(kg K). The solution goes to the dryer hot, so this heat is not recovered.

**Electricity: OPEN.** No sourced value was found for kibbling, centrifuge, pumps, atomiser or dryer fans. The fans move about 80 t of air per tonne of powder and are likely the largest user.

**Water.** 2.8 m³ of treated water per tonne of powder, before cleaning water. Cleaning-in-place demand and its effluent are **OPEN**.

**Residues.** Dry rejects 153 kg, wet sludge 127 kg (30.6% solids) and 11 kg of dust per tonne. How much dust the filters return or release is **OPEN**.

## Co-products

The Sudanese plant's by-products are nearly all used locally (1, p. 73), and siftings are a trade grade (4, p. 18). **Proposed for the first model: one product, with the rejects as waste and no allocation.** This is provisional. If siftings are sold separately, `docs/system-model.md` (section 2) applies:

- Kibbling, dissolution, clarification and drying serve only the powder and carry no allocation.
- Raw gum supply and dry cleaning would be shared by mass or by price, as the price ratio decides. In 1994/95 gum dust was listed at US$ 2,760/t and cleaned gum at US$ 4,200/t, a ratio of 1.5; no hashab siftings price was given (4, p. 18). These prices are too old to decide the rule.

## Library fit

A text search for gum arabic and acacia found no entry in `processes/`, `coverage.yaml`, `chemicals/`, `lci/` or the other discovery briefs at the time of writing. A raw gum supply dataset would be needed upstream.

The dissolver, clarifier, pasteuriser and dryer can share unit models with [maltodextrin](728-maltodextrin.md) and [dairy powders](762-dairy-powders.md). Dry cleaning resembles the front end of [guar gum](714-guar-gum.md), but there is no husk to remove.

## Open items

- **Assay of the rejects**: bark, sand and gum in each stream, over many lots and origins.
- **Plant solids content** of the solution, with its viscosity at the spraying temperature.
- **Continuous wet-section recovery**: insoluble matter, gum in the sludge and dust, each measured.
- **Metered heat and electricity** of a gum spray dryer.
- **Pre-concentration.** An evaporator before the dryer could save heat if a dilute solution is easier to filter. No source read here shows it for gum arabic.
- **Pasteurisation conditions** that meet the microbiological limits and keep emulsifying power.
- **Capacity, siftings price and raw gum supply data.**
- **Hazards. Not assessed.** Points to resolve: explosive gum dust in the kibbler, dryer and filters; microbial growth in warm gum solution; hot surfaces and slippery spills.

## Next deliverable

A block flow diagram of the seven steps, with a component balance on gum, insoluble matter and water. First agree on the raw hashab feed, the 8% moisture powder and the 25% solution, and obtain one plant's reject assay and dryer meter data. No 3D work is proposed.

## Source register

**Numerical sources**

1. H. E. M. A. ElKhawad, [Gum Arabic processing and marketing in the Sudan](https://core.ac.uk/download/pdf/71675301.pdf), MSc thesis, University of Khartoum, June 2008. Printed pages 31, 32, 67, 70 and 73 and Fig. 2.5; read in an archived copy. No licence stated: facts only.
2. UNCTAD, [Commodities at a glance: special issue on gum arabic](https://unctad.org/system/files/official-document/suc2017d4_en.pdf), 2018. Table 1 (p. 14) and p. 22; read in an archived copy. The notice allows excerpts with credit; only facts are used.
3. JECFA, [Gum arabic](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-219.pdf), specification of the 51st meeting (1998), FNP 52 Add. 6, republished in Add. 7 (1999). Pages 1–2. FAO terms not checked: limits cited as facts.
4. J. J. W. Coppen, [Gums, resins and latexes of plant origin](https://www.fao.org/4/v9236e/v9236e.pdf), FAO Non-Wood Forest Products 6, 1995. Printed pages 18, 20 and 21. FAO terms not checked: facts only.
5. EFSA ANS Panel, [Re-evaluation of acacia gum (E 414) as a food additive](https://doi.org/10.2903/j.efsa.2017.4741), *EFSA Journal* 15 (2017) 4741. Specifications table, account of manufacturing, and section 6. Facts only.
6. EFSA FEEDAP Panel, [opinion on acacia gum as a feed additive](https://pmc.ncbi.nlm.nih.gov/articles/PMC9052199), *EFSA Journal* 20(4) (2022) 7252. Characterisation of the additive. CC BY-ND 4.0: facts only.
7. Alland & Robert, [promotional feature in FoodNavigator](https://www.foodnavigator.com/News/Promotional-features/low-carbon-production-technique-yields-sustainable-beyond-acacia/), 3 February 2025. Company statement, not independent. All rights reserved: facts only.
8. [US 8,460,734 B2, Method of modifying gum arabic](https://patents.google.com/patent/US8460734B2/en). Only Comparative Example 1, which uses unmodified gum, is used. Web text read.
9. [US 12,369,610 B2, Gum arabic](https://patents.google.com/patent/US12369610B2/en). Description of dissolution, filtration and spray drying; web text read. Google Patents lists it as active, and it claims heat-treated gum: a freedom-to-operate check is outside this brief.
10. [CoolProp](https://github.com/CoolProp/CoolProp), water: enthalpy of vaporisation at 298.15 K; vapour at 373.15 K and 10 kPa less liquid at 353.15 K and 2 bar. MIT licence.
11. IP&D experts for RVO, [Ways to reduce energy for spray drying](https://www.rvo.nl/sites/default/files/2022-12/Kennisdossier-droogtechniek-industrie-Energie-besparen-in-de-wereld-van-sproeidrogers.pdf), 29 May 2022. Pages 4–5. Reuse terms not checked: facts only.

**Scope pointer, not used for values**

12. [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2), listed in #715. All rights reserved; not accessed for this brief.
