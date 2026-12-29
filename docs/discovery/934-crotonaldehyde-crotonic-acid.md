# Crotonaldehyde from acetaldehyde, with crotonic acid as a variant

[Issue #934](https://github.com/ChemE-as-Code/process-library/issues/934) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use liquid crotonaldehyde of at least 99 wt% as the reference product, made by aldol condensation of acetaldehyde with caustic soda, dehydration with acetic acid, and distillation.** This route runs at 10 kt/a in Nantong, China, and the plant's consumption figures are public (1). Crotonic acid is a downstream variant, outside the boundary.

One tonne of product needs about 1,375 kg of fresh acetaldehyde. The largest gaps are the steam demand and the vapour–liquid–liquid data for the separation.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Product and grade

| Property | Basis | Status |
| --- | --- | --- |
| Identity | Crotonaldehyde (2-butenal), C4H6O, CAS 4170-30-3 | (2) |
| Assay | At least 99.0% | Sold grade (2) |
| Water | At most 0.20% | (2) |
| Acidity, as crotonic acid | At most 0.30% | (2) |
| Form | Clear to slightly yellow liquid, specific gravity 0.850–0.860 at 20 °C | (2) |
| Isomers | Mainly the *trans* form, above 95% in industrial material | (3, section 1) |

- **It is on sale.** Godavari Biorefineries (India) lists this grade (2). The Nantong plant also reports a product above 99% (1, PDF p. 36).
- **A wetter grade exists.** IARC quotes a typical specification of at least 90% with up to 8.5% water (4, PDF p. 190). It would save the last column and suits users that tolerate water.
- **Main use:** sorbic acid (3, section 2.2.1; 4).

### Crotonic acid

**Crotonic acid is a variant, not a co-product.** It is made in a separate step by oxidising crotonaldehyde, and a crotonaldehyde plant does not need it. Godavari sells a solid grade of at least 99% with at most 0.5% water, and names this same route (5). A sketch is [below](#crotonic-acid-variant).

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Acetaldehyde, caustic soda, then acid dehydration** | **10 kt/a**, built and accepted by the environmental authority (1, PDF p. 10). China had about 100 kt/a in 2011, with the largest producer at 30 kt/a (6, Table 2) | Consumption figures and equipment list (1); continuous example with recycle (7) | **Selected** |
| Acetaldehyde, amine catalyst | **OPEN.** Filed by a producer; example at 2,000 L/h of acetaldehyde (8, Example 1) | 67.2% conversion, 94.3% yield, product at 99.6% (8) | Main alternative |
| From ethanol, through acetaldehyde | 500 t/month, about 6 kt/a, listed as existing in 2018 (9, PDF p. 2). The site also makes industrial alcohol (10, PDF p. 16) | Ethanol oxidised over silver at 540–560 °C, then as above (8) | Feed variant; same crotonaldehyde section |
| Acetaldehyde and water, no catalyst | **OPEN**, examples only | 160 °C, 35 atm; about 75% of the converted acetaldehyde recovered as product (11) | Not selected: lower yield |
| Acetaldehyde vapour over tantalum/magnesium oxide | Laboratory, 14 g of feed | 24.5% conversion to product, 65% yield (12) | Not selected |
| Butadiene or butene, by oxidation | Laboratory tube of 8 mm. The patent found no earlier steady-state process at useful conversion (13) | 64.2% conversion, 29.3% selectivity, with 1% butadiene in air (13) | Not selected |
| By-product of acetaldehyde made from ethylene | About 0.2 kt/a in `acetaldehyde-1` (*calculated*) | Dilute side draw with chlorinated aldehydes | Not a route to a 99% grade |
| **Crotonic acid** by oxidation of crotonaldehyde | Sold commercially (5). 20 t/month appears in an application, in campaigns; whether existing or only planned is **OPEN** (10, PDF p. 18) | Batch oxidation with oxygen is the usual method; continuous flow with air gave over 91% yield (14, abstract) | Variant |

**Why caustic soda.** It is the only route found with both plant consumption data and a described recycle. Its weak points are salts, wastewater and fouling (3, section 3.1). The amine route may reduce them, but no plant data were found.

**How far to trust the scale evidence:**

- The Nantong report dates from July 2020 and lists the unit with an actual capacity of 10 kt/a (1, PDF pp. 10 and 24). Whether it still runs is **OPEN**.
- Its consumption table is tied to that capacity, so it may repeat design figures rather than measurements.
- The 2011 capacities come from a trade journal. Current capacities are **OPEN**.

### Check on the patent example

The Jilin patent feeds 4,000 L/h of acetaldehyde at 65% conversion and 97% yield, and draws about 2,000 L/h of 89% crude (7, Example 1). With densities of 0.78 and 0.85 kg/L (**ASSUMED**), the feed gives 1.55 t/h of crotonaldehyde and the crude holds 1.51 t/h (*calculated*). The two agree within 3%, so 65% is a conversion **per pass** on the total feed. The rate equals about 12 kt/a, but the patent does not say it was a running plant.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of crotonaldehyde product at 99.0 wt%, at the plant gate | Selected |
| Capacity | 10 kt/a, 8,000 h/a, 1.25 t/h | Capacity from (1); hours **ASSUMED** |
| Acetaldehyde | 99.9 wt%, rest water, from `acetaldehyde-1` | The plant uses 99.5% (1, PDF p. 25) |
| Caustic soda | 30 wt%, 2.96 kg/t | (1, PDF p. 25) |
| Acetic acid | 99 wt%, 3.94 kg/t | (1, PDF p. 25) |
| Conversion per pass | 65% | (7); a review gives 50–65% for industry (3, section 3.1) |
| Selectivity | 90.6% of converted acetaldehyde to crotonaldehyde | *Calculated* from (1) |

**Inside:** condensation, neutralisation, dehydration, acetaldehyde recycle, water removal, final distillation, vent treatment and product storage.

**Outside:** production of acetaldehyde, caustic soda and acetic acid; wastewater treatment; incineration of heavies; any use of the product.

```text
            ┌───────────── acetaldehyde recycle ─────────────┐
            ▼                                                │
fresh ─►[1 Condensation]─►[2 Dehydration]─ vapour ─►[3 Recycle column]
acetaldehyde  ▲ 42–49 °C      ▲       │                      │ side draw:
              │               │       │                      │ product + water
        caustic soda     acetic acid  │                      ▼
                                      │       ┌─ water ─[4 Decanter]
                                      │       │              │ crude, 89–90%
                                      ▼       ▼              ▼
                            wastewater ◄─ (back to 3)  [5 Final column]─► overhead
                                                             │            to decanter
                                                             ▼
                                              [6 Heavies removal]─► product, 99%
                                                             │
                                                             └─► heavies to incineration
```

This outline is our own arrangement of steps described in (1), (7) and (8).

1. **Condensation.** Acetaldehyde forms 3-hydroxybutanal over dilute caustic soda at 42–49 °C (7). The reaction releases heat; vapour is condensed and returned.
2. **Dehydration.** Acetic acid stops the first reaction and drives off water. The plant holds pH 3 at 103–108 °C for 8 h (1, PDF pp. 35–36); the patent uses 0.25 MPa and live steam at the bottom (7).
3. **Acetaldehyde recycle.** A column at about 0.25 MPa returns acetaldehyde of 99% overhead (7).
4. **Water removal.** The side draw splits into two liquids on cooling. The organic layer holds 89–90% crotonaldehyde, and the water layer goes back to the column (7, 8).
5. **Final column.** At atmospheric pressure, the water leaves overhead with some crotonaldehyde, at 84 °C, and is recycled through a second decanter. The dry product leaves near the bottom at 106 °C (8).
6. **Heavies.** The plant sends polymers to incineration (1, PDF p. 36). Where they leave is **OPEN**, so step 6 is **ASSUMED** as a separate step.

## Mass balance per tonne

### Reactions

| Reaction | Role |
| --- | --- |
| 2 CH3CHO → C4H6O + H2O | Product |
| 3 CH3CHO → C6H8O + 2 H2O | Heavies, with 2,4-hexadienal as a stand-in. This by-product is reported (3, section 3.1), but using it for all losses is **ASSUMED** |
| NaOH + CH3COOH → CH3COONa + H2O | Neutralisation |

Molar masses in g/mol: acetaldehyde 44.053, crotonaldehyde 70.091, water 18.015, hexadienal 96.129, sodium hydroxide 39.997, acetic acid 60.052, sodium acetate 82.034 (*calculated* from C 12.011, H 1.008, O 15.999, Na 22.990).

### Selectivity from the plant figures

The plant uses 13,807.49 t/a of 99.5% acetaldehyde for 10,000 t/a of product (1, PDF p. 25):

- **Acetaldehyde used:** 1,380.75 × 0.995 = 1,373.8 kg per t.
- **Theoretical need** for 990 kg of crotonaldehyde: 990 / 70.091 × 2 × 44.053 = 1,244.5 kg.
- **Overall selectivity:** 1,244.5 / 1,373.8 = **90.6%**. The product is taken as 99.0%; the source only says above 99%.

This figure includes every loss, also vents and wastewater. It is lower than the 94.3% and 97% in the patents (7, 8) and the "above 95%" in the review (3). An independent product database gives 1,405 kg per t (15), which equals 88.6%.

### Base case

Product composition, **ASSUMED** within the grade: 99.0% crotonaldehyde, 0.2% water, 0.8% heavies. All losses count as heavies; vents are zero.

- Crotonaldehyde: 990 / 70.091 = 14.124 kmol.
- Acetaldehyde converted: 2 × 14.124 / 0.906 = 31.180 kmol, or 1,373.6 kg.
- Heavies: (31.180 − 28.249) / 3 = 0.977 kmol, or 93.9 kg, of which 8.0 kg stay in the product.

| Per t of product | Total, kg | C, kg | H, kg | O, kg | Na, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fresh acetaldehyde, 99.9% (1,373.57 + 1.37 water) | 1,374.94 | 749.00 | 125.87 | 500.07 | 0.00 |
| Caustic soda, 30% (0.89 + 2.07 water) | 2.96 | 0.00 | 0.25 | 2.20 | 0.51 |
| Acetic acid, 99% (3.90 + 0.04 water) | 3.94 | 1.56 | 0.27 | 2.12 | 0.00 |
| **In** | **1,381.85** | **750.57** | **126.39** | **504.38** | **0.51** |
| Product (990.0 + 2.0 water + 8.0 heavies) | 1,000.00 | 684.59 | 86.32 | 229.09 | 0.00 |
| Aqueous effluent (291.54 water + 1.82 sodium acetate + 2.57 acetic acid) | 295.93 | 1.56 | 32.87 | 260.99 | 0.51 |
| Heavies to incineration | 85.92 | 64.41 | 7.21 | 14.30 | 0.00 |
| **Out** | **1,381.85** | **750.57** | **126.39** | **504.38** | **0.51** |

**Residual: 0.00 kg in total and for C, H, O and Na**, below the limit of 0.5 kg/t. Rows may differ from the totals by 0.01 kg through rounding. This shows that the arithmetic is consistent, not that a plant performs this way.

### Water and recycle

| Water, kg per t of product | |
| --- | ---: |
| Formed with crotonaldehyde, 14.124 × 18.015 | 254.5 |
| Formed with heavies, 2 × 0.977 × 18.015 | 35.2 |
| From neutralisation | 0.4 |
| Brought in with the three feeds | 3.5 |
| **Total** | **293.5** |
| Leaves in product / effluent | 2.0 / 291.5 |

**Acetaldehyde recycle: 740 kg per t** (1,373.6 × 0.35 / 0.65). The reactor therefore takes 2,113 kg of acetaldehyde per t of product. The recycle stays inside the boundary and is counted as pure.

**Real effluent is larger.** A review gives about 1 t of wastewater per t of product (3, section 3.1), some 0.7 t above this balance. Live steam and dilution water are the likely cause. Both enter and leave as water, so they do not change the residuals, but their amounts are **OPEN**.

### Sensitivity

| Case | Fresh acetaldehyde, kg | Recycle, kg | Heavies out, kg | Water in effluent, kg |
| --- | ---: | ---: | ---: | ---: |
| **Base: 65% conversion, 90.6% selectivity** | **1,374.9** | **739.6** | **85.9** | **291.5** |
| Conversion 50% | 1,374.9 | 1,373.6 | 85.9 | 291.5 |
| Conversion 60% | 1,374.9 | 915.7 | 85.9 | 291.5 |
| Conversion 67.2% (8) | 1,374.9 | 670.4 | 85.9 | 291.5 |
| Selectivity 85% | 1,465.5 | 788.3 | 151.7 | 316.3 |
| Selectivity 94.3% (8) | 1,321.0 | 710.6 | 46.7 | 276.8 |
| Selectivity 97% (7) | 1,284.2 | 690.8 | 20.0 | 266.7 |

**Selectivity sets the feed demand; conversion only sets the recycle.** In practice the two are linked, because higher conversion favours heavies. That link is **OPEN**.

**Caustic soda and acid are uncertain.** The plant figure is 0.89 kg of pure NaOH per t. The patent example gives about 1.3–1.5 kg (*calculated* from (7)) and the product database 4.7 kg (15). The effect on the total balance is small, but the salt load would rise in proportion.

### Crotonic acid variant

C4H6O + ½ O2 → C4H6O2 (86.090 g/mol)

| Per t of contained crotonic acid | Crotonaldehyde, kg | Oxygen reacted, kg |
| --- | ---: | ---: |
| Theoretical: 814.2 + 185.8 = 1,000.0 | 814.2 | 185.8 |
| At 91% yield (14); oxygen for by-products not included | 894.7 | **OPEN** |

By-products, the *cis* isomer, catalyst and unreacted aldehyde are **OPEN**. No plant balance was found.

## Energy

**Reaction heat: about 0.57 GJ released per t of product, or 0.20 MW at 1.25 t/h** (*calculated*). Heavies are not included.

- With liquid formation enthalpies of −192.2 (acetaldehyde), −138.7 (*trans*-crotonaldehyde) and −285.8 kJ/mol (water) (16), the overall reaction gives −40.1 kJ per mol of crotonaldehyde.
- A measured value for the aldol step alone is −9.84 kcal/mol, or −41.2 kJ/mol (17). Nearly all heat is therefore released in the condensation step, and dehydration is close to neutral.

Steam, power and cooling demand are **OPEN**. Distillation with a recycle of 0.74 t per t, plus two water-bearing columns, will likely dominate.

## Library links

Checked against `processes/`, `coverage.yaml` and `chemicals/`. No process, coverage entry or chemicals registry entry for crotonaldehyde or crotonic acid was found.

| Entry | Relation |
| --- | --- |
| `acetaldehyde-1` | **Feed.** Demand is 1.375 kg per kg, or 13.7 kt/a: **14% of its 100 kt/a**. Its 99.9% product exceeds the plant's 99.5%. It also burns a side draw with about 2 kg of crotonaldehyde per t of acetaldehyde (*calculated*), too dilute and too contaminated to use directly |
| `ethanol-1` | **Indirect feed.** Ethanol must first become acetaldehyde, a step the library does not have. At full yield, 1.046 kg of ethanol gives 1 kg of acetaldehyde, so about 1.44 kg per kg of product |
| `bioethanol-1`, `bioethanol-sugarcane-1`, `cellulosic-ethanol-1` | The same link for a bio-based grade, as sold by Godavari |
| `chlor-alkali-1` | Caustic soda at 50%, to be diluted |
| `acetic-acid-1` | Acetic acid; about 39 t/a is needed |
| `pentaerythritol-1` | Competes for the same acetaldehyde |
| `n-butyraldehyde-1`, `oxo-butanols-1` | **Neighbours, not users.** They start from propylene. Crotonaldehyde can also be hydrogenated to these products (4) |
| `vinyl-acetate-1` | No crotonaldehyde link. Its product is copolymerised with crotonic acid (5) |
| `trimethylphenol-1` | Mentions crotonaldehyde only for a deferred route |
| [1,3-Butanediol brief](877-1-3-butanediol.md) | **Shares the first reaction** and yields a crotonaldehyde cut of unknown quality |
| [Butanals](876-butanals.md) and [butanols](878-butanols.md) briefs | Neighbours, as above |

**Consumers:**

- **[Sorbic acid brief](813-sorbic-acid.md): the main user.** It needs 0.735 kg per kg. At its assumed 10 kt/a that is 7.35 kt/a, or 74% of the capacity here. It also reports lower yields with less pure crotonaldehyde, which supports the 99% grade.
- **Others without a library process:** crotonic acid, vitamin E intermediates and crotyl alcohol (4), and 3-methoxybutanol, which Godavari lists beside crotonaldehyde (10, PDF p. 17).

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Runaway in condensation.** Caustic soda drives both the exothermic main reaction and further condensation. Loss of cooling near 45 °C, above the boiling point of acetaldehyde, and a caustic overdose need their own study.
- **Polymerisation in storage.** Crotonaldehyde may polymerise with fire or explosion hazard and can presumably form explosive peroxides (18). Traces of acid or alkali must be kept out. A stabiliser is **OPEN**.
- **Flammability.** Flash point 13 °C, explosive limits 2.1–15.5 vol% in air, autoignition at 232 °C (18). Acetaldehyde boils near 21 °C (16), so the recycle is pressurised or chilled.
- **Toxicity.** The ceiling limit is 0.86 mg/m³, with uptake through the skin. It is possibly carcinogenic to humans (18).
- **Inventory.** US risk management rules start at 20,000 lb (9,072 kg) of crotonaldehyde and 10,000 lb (4,536 kg) of acetaldehyde (19). The first equals about 7 h of production (*calculated*). The Nantong plant may store up to 116 t (1, PDF p. 25).
- **Vents and wastewater.** The plant scrubs acetaldehyde vents with water and passes crotonaldehyde vents over activated carbon (1, PDF pp. 35–36). Emissions are **OPEN**.
- **Crotonic acid.** Oxygen or air meets a flammable aldehyde, and peroxy acids can form. The published batch method is described as having safety hazards (14, abstract).

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. Steam, power and cooling per tonne; no source was found.
2. Live steam and dilution water, to close the gap to about 1 t of wastewater per tonne.
3. Measured consumption for a running year, instead of figures tied to nameplate capacity.
4. Amount and composition of heavies, vents and organics in the wastewater.
5. Conversion per pass at the same plant that gave the consumption. Here they come from two sources.
6. Chemicals registry entries for crotonaldehyde and crotonic acid.
7. For crotonic acid: plant scale, yield and by-products.

**For Tier 2** (flowsheet and simulation):

1. **Kinetics** of condensation, further condensation and dehydration at 40–50 °C and process concentration. Published work in water disagrees on whether the rate is first or second order in acetaldehyde (20). Data at 22 °C in dilute solution are no basis for a reactor.
2. **Heat of reaction** measured for dehydration and for heavies, plus heat capacity of 3-hydroxybutanal mixtures.
3. **Separation data:** vapour–liquid and liquid–liquid equilibria for acetaldehyde, water and crotonaldehyde, including the azeotrope, and the properties of 3-hydroxybutanal and its adducts.
4. Stability of crotonaldehyde in the hot columns, and fouling by polymers and sodium acetate.
5. Location of the heavies outlet, reactor residence time and materials.
6. For crotonic acid: oxidation kinetics, peroxy acid limits, and solid–liquid equilibria for the *cis*/*trans* split.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026. Chinese patents were read in machine translation.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Nantong Liyang Chemical, [soil and groundwater monitoring plan](http://www.ntacf.com/Public/userfiles/files/%E7%AB%8B%E6%B4%8B%E5%9C%9F%E5%A3%A4%E5%92%8C%E5%9C%B0%E4%B8%8B%E6%B0%B4%E8%87%AA%E8%A1%8C%E7%9B%91%E6%B5%8B%E6%96%B9%E6%A1%882020_7_7.pdf), July 2020, in Chinese | Sections 2.1 and 4.1–4.4, PDF pp. 10, 24–26, 35–36, 43–46 |
| 2 | Godavari Biorefineries, [crotonaldehyde product page](https://www.godavaribiorefineries.com/industries/agriculture/crop-protection/crotonaldehyde) and [safety data sheet](https://www.godavaribiorefineries.com/sites/default/files/Crotonaldehyde_Min_99.pdf), 12 December 2023 | Technical overview; section 1 of the data sheet |
| 3 | [Catalytic Systems and Mechanistic Insights into Crotonaldehyde Synthesis from Acetaldehyde](https://www.mdpi.com/2073-4344/16/4/353), *Catalysts* 2026, 16(4), 353 | Sections 1, 2.2.1 and 3.1 |
| 4 | IARC, [Monographs volume 128](https://www.inchem.org/documents/iarc/iarcmono/v128iarc.pdf), Acrolein, Crotonaldehyde, and Arecoline | Crotonaldehyde, sections 1.1–1.2, PDF pp. 190–191; section 5.1 |
| 5 | Godavari Biorefineries, [crotonic acid product page](http://www.godavaribiorefineries.com/crotonic-acid-5) | Whole page |
| 6 | China Chemical Information Weekly, [acetaldehyde derivatives](https://www.chemnews.com.cn/c/2012-05-02/569140.shtml), 2 May 2012, in Chinese | Section 2 and Table 2. Trade press |
| 7 | Jilin Chemical Industry, [CN 1394840 A](https://patents.google.com/patent/CN1394840A/en), 2003 | Description, Example 1 |
| 8 | Qihe Golden Energy Chemical and China University of Petroleum, [CN 1807381 A](https://patents.google.com/patent/CN1807381A/en), 2006 | Description, Examples 1 and 2 |
| 9 | Godavari Biorefineries, [Form 1 and pre-feasibility report](https://environmentclearance.nic.in/writereaddata/modification/Amendment/Attach_file/05052018U0QO1R2GAnnexureForm1_PFR.pdf), Sakarwadi, 4 May 2018 | Product table, PDF pp. 2–3 and 34 |
| 10 | Godavari Biorefineries, [updated Form I and pre-feasibility report](https://environmentclearance.nic.in/writereaddata/modification/Amendment/Attach_file/280620177GBZ5LPRGodavariBiorefineriesUpdatedFORMIandPFR.pdf), 2017 | Capacity tables, PDF pp. 16–18 |
| 11 | Distillers Company, [US 2,296,958](https://patents.google.com/patent/US2296958), 1942 | Description, Example II |
| 12 | Escambia Chemical, [US 2,810,760](https://patents.google.com/patent/US2810760), 1957 | Description, Example 1 |
| 13 | [US 7,071,363 B2](https://patents.google.com/patent/US7071363B2/en), Structured catalyst bed | Prior art section and butadiene example |
| 14 | *Org. Process Res. Dev.*, [Continuous Flow Synthesis of Crotonic Acid from Crotonaldehyde](https://doi.org/10.1021/acs.oprd.3c00376) | **Abstract only**, from the publisher's figshare record |
| 15 | ChemicalBook, [crotonaldehyde](https://www.chemicalbook.com/ProductChemicalPropertiesCB3733701.htm), in Chinese | Production paragraph. No original source given, so used only as a cross-check |
| 16 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals), MIT licence | `Hfl`, method `CRC`; boiling point of acetaldehyde, 293.95 K |
| 17 | J. P. Guthrie, *Can. J. Chem.* 1974, 52, 2037–2040, [doi:10.1139/v74-294](https://doi.org/10.1139/v74-294) | **Abstract only**, through a search index |
| 18 | ILO and WHO, [ICSC 0241, Crotonaldehyde](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_version=2&p_card_id=0241) | Whole card |
| 19 | 40 CFR 68.130, [list of substances](https://www.law.cornell.edu/cfr/text/40/68.130) | Entries for crotonaldehyde and acetaldehyde; Cornell copy |
| 20 | B. Nozière and P. Chabert, *Int. J. Chem. Kinet.* 2010, 42, 676–686, [doi:10.1002/kin.20518](https://doi.org/10.1002/kin.20518) | **Abstract only**, through a search index |
| 21 | This library: the process folders, briefs and `coverage.yaml` named above | December 2026 |

**Not read:** the Ullmann chapter on crotonaldehyde and crotonic acid, linked in the issue; no value from it is used here. The review (3) cites it and may repeat some of its figures.
