# Refined soybean oil from crude soybean oil

**Defined brief for [#977](https://github.com/ChemE-as-Code/process-library/issues/977)** (edible fats and oils, parent tracker #174, priority P3). **Reference product: fully refined (refined, bleached and deodorised) soybean oil, made from crude soybean oil by caustic refining.** Physical refining is the alternative route, and it is the usual one for palm oil.

This is an unreviewed brief. It reserves no process ID. Calculation maturity and review are **not assessed**. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks what is still missing.

Four findings shape the model:

- **1 t of refined oil takes about 1,040 kg of crude, non-degummed oil** (*calculated* from a refining loss measured at a 600 t/d plant [1]).
- **About 79% of that loss is not neutral oil.** Phospholipids and free fatty acids explain 2.8 of the 3.5 points of loss (*calculated*). This is for the American oil. For the poorest feed in [1], from Uruguay, the share is 56%. The model needs the feed analysis, not one fixed loss.
- **Deodorising needs about 0.49 GJ of heat per tonne** with 75% heat recovery (*calculated*, screening). Most of it is steam for the vacuum system, not heat for the oil.
- **The library's open activity for refined soybean oil probably leaves deodorising out.** Its whole steam use is 215 MJ/t [2]. An EU reference document gives 420–1,120 MJ/t for the steam of deodorising alone [3]. See the energy section.

## What the library already has

| Entry | What it covers | Gap left for this brief |
| --- | --- | --- |
| `biodiesel-1` | Uses refined soybean oil as feed | Refining is outside its boundary |
| `epoxidized-soybean-oil-1` | Uses refined soybean oil as feed | Same |
| `soybean-oil-refined` in `lci/open/soybean-oil.yaml` (#1804) | Farming, crushing and refining as background data | No process model, no bleaching earth, no by-products, and deodorising probably missing |
| [Margarine and shortening](804-margarine-shortening.md) (#804) | Blending, chilling and packing of refined oils | Starts from refined oil. Hardening and formulation are treated there and not repeated here |
| [Drying oils](964-drying-oils.md) (#964) | Pressing and refining of linseed oil for coatings | Stops at bleached oil. Its refining loss is **ASSUMED** |
| [Bleaching earth](1473-bleaching-earth.md) (#1473) | Making the earth | Leaves dosing, oil loss and spent earth to #977 |
| [Soap](1688-soap.md) (#1688) | Uses refined fats | Fat refining is outside its boundary |

`coverage.yaml` has no entry for edible oils, soybean oil or palm oil refining. This brief does not add one.

## Product, feed and boundary

**Why soybean oil.** Two processes in the library already use it, and one open record gives feed analysis and loss together for a 600 t/d plant [1]. Palm oil would be the better case for physical refining, but no open plant record of that quality was found.

| Property | Refined oil, target | Crude oil, feed |
| --- | --- | --- |
| Free fatty acids, as oleic | At most 0.05% [4] | 0.65% [1, Table 1, American oil] |
| Colour, Lovibond | At most 20 yellow and 2.0 red [4] | **OPEN** |
| Moisture and volatile matter | At most 0.10% [4] | **OPEN** |
| Peroxide value | At most 2.0 meq/kg [4] | **OPEN** |
| Phosphorus | **OPEN** | 878 mg/kg [1, Table 1] |

The targets come from a US government purchase specification of 2005 for bulk export oil. They are screening targets. A buyer's current specification is **OPEN**. The newer US description for bottled salad oil [5] limits linolenic acid in soybean oil to 3.5%. The fat in US soybean gums and soapstocks holds about 7–8% [6, Table 1], so ordinary soybean oil would probably not meet it.

**Functional unit:** 1 t of refined oil in bulk, at the refinery gate.

| | Streams |
| --- | --- |
| **Feeds** | Crude soybean oil, phosphoric acid (or citric acid), caustic soda, process water, bleaching earth, stripping steam, nitrogen for blanketing |
| **Product** | Refined, bleached and deodorised oil |
| **By-products** | Soapstock (or acid oil, if the soapstock is split), deodoriser distillate |
| **Wastes and emissions** | Spent bleaching earth, wash water, condensate from the vacuum system, vents of the vacuum system |
| **Utilities** | Steam, heat above 240 °C, electricity, cooling water |
| **Outside** | Farming, crushing and extraction, hardening, interesterification, fractionation, bottling, wastewater treatment, soapstock splitting |

**Crushing and extraction are excluded** for three reasons. They have a different feed (beans), a different main co-product (meal) and their own hazard (hexane). Crude oil is also traded, and stand-alone refineries exist: about 15 of the 35 large refineries in the EU in 2015 [7, p. 511].

## Routes and demonstrated scale

| | Caustic (chemical) refining: **reference** | Physical (steam) refining |
| --- | --- | --- |
| Free fatty acids leave as | Soap, in the soapstock | Distillate from the deodoriser |
| Steps | Acid conditioning, neutralising, washing, drying, bleaching, deodorising | Degumming if needed, bleaching, deodorising at higher temperature |
| Suits | Seed oils rich in phospholipids, any feed quality [7, p. 516] | Oils low in phospholipids and high in free fatty acids, such as palm oil [7, p. 516] |
| Main drawback | Oil lost in soapstock; effluent with phosphate and sulphate if the soapstock is split [7, p. 516] | Up to four times more bleaching earth [3, p. 512]; more glycidyl ester and trans fat can form at high temperature [7, p. 515] |
| Demonstrated scale | **600 t/d** of soybean oil, plant of Alex. Co., Alexandria, Egypt [1, Chemical refining method] | For palm oil: **OPEN**. For soybean oil only the enzymatic degumming step is shown, at **600 t/d** in the same plant [1] |

**Two UK refineries are named in open permits, but neither permit states the route:**

- **Purfleet, Essex** (Pura Foods) may produce up to 959 t/d of finished products. These include margarines, shortenings and frying fats as well as refined oils [8, Table S1.1].
- **Hull** (AAK) refines crude oil and palm oil that arrive as liquids [9, p. 14]. Its capacity is **OPEN**.

### Steps of the reference route

| Step | Operating value | Source |
| --- | --- | --- |
| 1. Acid conditioning | 85% phosphoric acid, about 15 min, then cooling to 40–45 °C | [1], Chemical refining method |
| 2. Neutralising | 7–14% caustic soda, 20 min of mixing, then a centrifuge | [1], same section |
| 3. Washing | Water with a little citric acid, then a second separation | [1], same section |
| 4. Drying | Under vacuum. Temperature **OPEN** | [7], p. 513 |
| 5. Bleaching | 90–130 °C for 10–60 min under vacuum, then filtration | [3], p. 77 |
| 6. Deodorising | 180–270 °C at 0.5–8 mbar with stripping steam | [7], p. 518 |

**No winterising step.** Soybean oil does not need it [2, p. 192]. Sunflower oil does, to remove wax [3, p. 77].

## Screening balance

Basis: 1 t of refined oil. One line, no recycles.

| Input | Value | Status |
| --- | --- | --- |
| Loss from crude oil to neutralised oil | 3.50% of the crude oil | [1, Table 4, American oil]. Defined as inlet minus outlet oil by flowmeter. Taken as the loss up to the bleacher (**ASSUMED**) |
| Phosphoric acid | 600 mg of 85% acid per kg of crude oil | [1, Effect of chemical conditioning]. This is the best dose for enzymatic degumming. Use here is **ASSUMED** |
| Caustic soda | 2.55 kg NaOH (100%) per tonne of refined oil | [2, Table 190] |
| Caustic strength | 10.5%, the middle of 7–14% | [1]; choice **ASSUMED** |
| Wash water | 200 kg per tonne of crude oil | [3, Table 4.98, German example] |
| Water in the soapstock | 31.4% | [6, Table 1], mean of the first US sampling; range 12–60% |
| Bleaching earth | 0.5% of the neutralised oil | **ASSUMED**, inside 0.1–3% [7, p. 515] |
| Oil in the spent earth | 30% of the spent earth | Middle of 20–40% [7, p. 527] |
| Deodoriser distillate | 0.15% of the oil fed to the deodoriser | [10], col. 19, lines 53–57, for known processes |

| kg | In | Out |
| --- | ---: | ---: |
| Crude soybean oil | 1,040.1 | |
| Caustic soda solution, 10.5% | 24.3 | |
| Phosphoric acid, 85% | 0.6 | |
| Wash water | 208.0 | |
| Bleaching earth | 5.0 | |
| Refined oil | | 1,000.0 |
| Soapstock, wet | | 56.6 |
| Wash water and dryer vapour, by difference | | 212.7 |
| Spent bleaching earth with its oil | | 7.2 |
| Deodoriser distillate | | 1.5 |
| **Total** | **1,278.0** | **1,278.0** |

**The residual is 0.0 kg by construction**, because the crude oil and the wash water are set from the other lines. It is not a check of the data. The deodoriser and ejector steam is left out of the table: it enters and leaves as water (see energy).

**Losses by step** (*calculated*):

| Step | Loss, kg per tonne of refined oil | Where it goes |
| --- | ---: | --- |
| Acid conditioning, neutralising, washing | 36.4 | Soapstock |
| Bleaching | 2.2 | Spent earth |
| Deodorising | 1.5 | Distillate |
| **Total** | **40.1** | |

### Checks

**1. What is in the refining loss?** Phospholipids are taken as phosphorus × 750/31, using the molar mass of 750 g/mol in [1].

| Part of the 3.50% loss | % of crude oil | kg per tonne of refined oil |
| --- | ---: | ---: |
| Phospholipids, from 878 mg/kg of phosphorus | 2.13 | 22.1 |
| Free fatty acids | 0.65 | 6.8 |
| Rest: neutral oil, water, solids | 0.72 | 7.5 |

This takes all free fatty acids and phospholipids as removed. The measured loss is larger than these two together, as it must be.

**2. Is the caustic dose enough?** Neutralising the free fatty acids takes 0.96 kg of NaOH. Turning the phosphoric acid into disodium phosphate (**ASSUMED**) takes another 0.43 kg. The total is 1.39 kg, so the dose of 2.55 kg leaves an excess of 1.16 kg. The plant also adds an excess, of unknown size [1].

**3. How does the feed compare with the EU figure?** The EU value is 1,025.6 kg of crude oil per tonne [2, Table 190], 14 kg below ours. That record does not say whether its crude oil was degummed before. With degummed feed most of the phospholipids have already gone, so a lower loss is expected.

**4. Is the wastewater plausible?** Our 0.21 m3/t compares with up to 0.3 m3 per tonne of crude oil in a German example [3, Table 4.98].

**5. The soapstock does not match the US survey.** Our soapstock is about 25% free fatty acids and neutral oil, plus about 39% phospholipids. The survey found 23–29% fat in soapstocks and about 47% in separate gums [6, Table 1]. Our stream is gums and soapstock together, so it should not be sold or modelled as the soapstock of a plant that degums first.

### How the inputs move the feed

| Case (*calculated*) | Crude oil, kg/t |
| --- | ---: |
| **Base: American oil, 0.5% earth with 30% oil** | **1,040.1** |
| Argentinian oil, 3.62% loss [1, Table 4] | 1,041.3 |
| Ukrainian oil, 4.46% loss [1, Table 4] | 1,050.5 |
| Uruguayan oil, 5.79% loss [1, Table 4] | 1,065.3 |
| 0.1% earth with 20% oil | 1,038.1 |
| 3% earth with 40% oil | 1,059.0 |

Feed quality and earth dose each move the result by up to about 19–25 kg/t. The oil in the spent earth reaches 20 kg/t in the last case, more than the neutral oil lost in the soapstock.

### Physical refining of the same oil, as an illustration

After enzymatic degumming the plant's American oil held 1.11% free fatty acids, and the oil loss was 1.58% [1, Tables 3 and 4]. We assume that the deodoriser strips the acids to 0.05%, and that the distillate holds 70% fatty acids ([11], col. 5, lines 48–52).

| Case (*calculated*) | Crude oil, kg/t | Distillate, kg/t | Oil in spent earth, kg/t |
| --- | ---: | ---: | ---: |
| 0.5% earth | 1,033.9 | 15.4 | 2.2 |
| 2% earth, four times the base dose [3, p. 512] | 1,040.6 | 15.4 | 8.8 |

**The lower degumming loss does not all become product.** Part of it moves to the distillate, and a high earth dose can use up the rest. These cases are **ASSUMED** combinations, not a plant record. Whether this degummed oil would pass a buyer's taste and colour tests is **OPEN**.

## Energy check: the deodoriser

**Heating the oil.** 1,001.5 kg of oil goes from 105 °C to 240 °C with a heat capacity of 2.5 kJ/(kg K). All three values are **ASSUMED**; the temperatures lie inside the ranges of steps 5 and 6.

> 1,001.5 × 2.5 × 135 / 1,000 = 338 MJ/t. With 75% recovered from the hot product (**ASSUMED**): 84.5 MJ/t.

**Steam.** The vacuum system with two boosters uses about 125 kg of steam per tonne, without the stripping steam, at 3 mbar in the deodoriser [7, p. 520]. Stripping steam is 20 kg/t (**ASSUMED**), inside the 0.5–3% of the oil given for about 4 mbar ([10], col. 18, lines 18–21).

> (125 + 20) × 2.8 MJ/kg = 406 MJ/t.

**Steam basis:** 2.8 MJ/kg is the conversion used by the EU document [3, Table 3.48, note 1]. It is close to the enthalpy of saturated steam at 10 bar counted from water at 0 °C, 2.78 MJ/kg [12]. It is not the latent heat. Boiler losses are not included.

| MJ per tonne of refined oil | Heat for the oil | Steam | Total |
| --- | ---: | ---: | ---: |
| **Base** | 84.5 | 406 | **491** |
| No heat recovery | 338 | 406 | 744 |
| 50% recovery | 169 | 406 | 575 |
| Chilled condenser, 35 kg of vacuum steam [7, p. 520] | 84.5 | 154 | 239 |

Changing the heat capacity to 2.2 or 2.8 kJ/(kg K) moves the base by only 10 MJ/t.

**Comparison.** The EU document gives 420–1,120 MJ/t of steam for deodorising in German plants [3, Table 3.48]. The base fits near the lower end. The chilled system, a later example plant, falls below it. Electricity is quoted at 20 kWh/t for both systems [7, p. 520].

**The heat source needs care.** Saturated steam at 240 °C has a pressure of 33 bar, and at 260 °C 47 bar [12]. Ordinary plant steam cannot heat the oil to 240 °C. A high-pressure boiler or a thermal-oil heater is needed, and the choice is **OPEN**.

**What this means for the open activity.** `soybean-oil-refined` uses 215 MJ of steam and 85 MJ of electricity per tonne [2, Table 190], or 0.08 MWh/t in total.

- The steam alone is about half the lower end for deodorising. It does fit neutralising, at 112–280 MJ/t [3, Table 3.48].
- The EU indicative range for stand-alone refining is 0.1–0.45 MWh/t [7, Table 17.19, p. 686]. Purfleet reported 0.43 MWh/t for 2021 [13, p. 14].
- The source is a biodiesel study, and biodiesel needs no deodorised oil.

The library describes the activity as refined and bleached oil. The numbers suggest that it does not include deodorising. That suits `biodiesel-1`, but not an edible product. This brief changes nothing in `lci/`. The point is for #1804 to confirm.

**Not covered:** steam for neutralising, drying and bleaching, tank heating, and total electricity. These are **OPEN**.

## By-products and allocation

| Stream | Amount, kg/t | Possible use | Status |
| --- | ---: | --- | --- |
| Soapstock with gums, wet | 56.6 | Added to meal at an integrated crusher, sold as it is, or split with sulphuric acid to acid oil [7, pp. 513 and 527] | Splitting is outside; it takes 100–250 kg of sulphuric acid per tonne of soap [7, p. 528] |
| Deodoriser distillate | 1.5 | Raw material for tocopherols and sterols. About 50% fatty acids, 15% tocopherols and 18% sterols after alkali refining ([11], col. 5, lines 45–48) | Price **OPEN** |
| Spent bleaching earth | 7.2 | Meal, biogas or energy use [7, pp. 515 and 527] | Waste in the base case (**ASSUMED**) |

**Allocation is a later decision.** It follows [`docs/system-model.md`](../system-model.md), and prices are **OPEN**. The distillate is small in mass but may be worth more per kilogram than the oil, so the choice between mass and price has to be made with data. A water-degumming step would add lecithin as a further product (#1382) and change the soapstock.

## Library interfaces

| Flow | Library link | Gap |
| --- | --- | --- |
| Crude soybean oil | None as a separate activity | Crushing sits inside `soybean-oil-refined`. It must be split out, or refining is counted twice |
| Caustic soda | `chlor-alkali-1` | Food use not covered |
| Phosphoric acid | `phosphoric-acid-purified-1` | Food grade to be checked |
| Bleaching earth | #1473 | Brief only |
| Nitrogen | `asu-1` | Purfleet makes its own by pressure swing adsorption [8, Table S1.1]. Amount **OPEN** |
| Steam | `utility-steam-ng-boiler` | Heat above 240 °C is not covered |
| Wastewater | `utility-wwtp` | Phosphate and fat load **OPEN** |
| Users of the product | `epoxidized-soybean-oil-1`, `biodiesel-1`, #804 | `biodiesel-1` does not need the deodorised grade |

## Hazards and emissions

**Hazards: not assessed.** A future entry must cover at least:

- **Self-heating of spent bleaching earth.** With 20–40% of fat it can ignite by itself [7, p. 527].
- **Hot oil under vacuum.** An air leak into oil at 240 °C must be studied.
- **Contaminants formed at high temperature.** Glycidyl esters and trans fatty acids are named in [7, p. 515]. Limits and formation rates are **OPEN**.
- **Hexane left in the crude oil.** Its content is **OPEN**.
- **Caustic soda, acids, and ammonia** if a chilled vacuum system is used.

**Emissions:** the vacuum system condenses about 145 kg/t of steam in the base case, which adds to the 0.21 m3/t of wash water. Together this is about 0.36 m3/t, inside the EU range of 0.15–0.9 m3/t for stand-alone refining [7, Table 17.20, p. 686]. Purfleet reported 0.5 m3/t [13, p. 14]. Organic vents and odour are **OPEN**.

## Open points

1. Bleaching earth dose and oil in the spent earth, measured on this oil in one plant.
2. Metered steam, fuel and electricity per step for a soybean oil refinery.
3. Whether the 3.50% loss includes the washing and drying steps.
4. Caustic excess and acid dose of the plant in caustic mode. The supplement of [1] may hold them; it could not be downloaded here.
5. Water, solids and hexane in the crude oil.
6. Soapstock analysis for a plant that does not degum first.
7. A named palm oil refinery with capacity, feed analysis, loss and distillate make.
8. A current buyer specification for refined soybean oil.
9. Prices of soapstock and distillate for the allocation.
10. Confirmation by #1804 of what its refining step covers.

**Next deliverable:** a block flow diagram and stream table for one caustic line fed with 600 t/d of crude oil, about 577 t/d of refined oil (*calculated*). Items 1 to 4 come first.

## Source register

All sources were accessed on 2026-12-29.

| No. | Source and location | Reuse terms | Used for |
| --- | --- | --- | --- |
| 1 | Khamies, Hagar, Kassem and Moustafa, *Case study of chemical and enzymatic degumming processes in soybean oil production at an industrial plant*, [Scientific Reports 14, 4064 (2024)](https://doi.org/10.1038/s41598-024-53865-9). Tables 1, 3 and 4; sections named in the text. Supplement not read | CC BY 4.0 | Feed, losses, conditions, scale |
| 2 | Edwards et al., *Definition of input data to assess GHG default emissions from biofuels in EU legislation*, version 1d, JRC, 2019, EUR 28349 EN, [doi:10.2760/69179](https://doi.org/10.2760/69179). Table 190, p. 192, citing the European Biodiesel Board (2009) | Reuse with acknowledgement, [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj) | Caustic, energy, feed check |
| 3 | European Commission, *Reference Document on Best Available Techniques in the Food, Drink and Milk Industries*, August 2006, superseded. Pp. 76–77; Table 3.48, p. 184; Table 4.98, p. 511; p. 512. Read as an [archived copy](https://web.archive.org/web/2015id_/http://eippcb.jrc.ec.europa.eu/reference/BREF/fdm_bref_0806.pdf) | As [2], except third-party material | Energy, wash water, routes |
| 4 | US Department of Agriculture, [*Commodity Requirements BOT1, Bulk Oil and Tallow for Use in Export Programs*](https://www.ams.usda.gov/sites/default/files/media/bot1.pdf), effective 1 September 2005, section 1.1 B, p. 2. It refers to the trading rules of the National Oilseed Processors Association, which were not read | US Government work | Product targets |
| 5 | US Department of Agriculture, [*Commercial Item Description A-A-20091E, Salad Oils, Vegetable*](https://www.ams.usda.gov/sites/default/files/media/AA20091E_Salad_Oils,_Vegetable.pdf), 14 April 2021, Table I, type IV | US Government work | Named and set aside |
| 6 | Gaffield et al., *An industry survey of the composition and variability of soybean gums and soapstocks across US soybean processing plants*, [Journal of Animal Science 102, skae378 (2024)](https://doi.org/10.1093/jas/skae378). Table 1 | CC BY 4.0 | Soapstock water and fat |
| 7 | European Commission, JRC, *Best Available Techniques Reference Document for the Food, Drink and Milk Industries*, 2019, EUR 29978 EN, [doi:10.2760/243911](https://doi.org/10.2760/243911). Pp. 511–528 and 686. Read as an [archived copy](https://web.archive.org/web/2021id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf) | As [3] | Routes, conditions, vacuum steam, spent earth, performance ranges |
| 8 | Environment Agency, [variation notice EPR/BU7677IZ/V009](https://assets.publishing.service.gov.uk/media/6580586883ba380013e1b7b4/Application_Variation_Notice_Issued_-_08122023.pdf), Purfleet Vegetable Oil Refinery, December 2023, Table S1.1, pp. 15–16 | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | Named site and capacity |
| 9 | Environment Agency, [decision document for EPR/BM9998IT/V004](https://assets.publishing.service.gov.uk/media/655781e0d03a8d001207fb7c/Decision_Document.pdf), Hull Vegetable Oil Plant, p. 14 | As [8] | Named site |
| 10 | US 6,172,247, Copeland and Belcher, 2001, *Methods for refining vegetable oils and byproducts thereof*, [scan](https://patentimages.storage.googleapis.com/pdfs/US6172247.pdf), cols. 18–19 | US patent text, see the note below | Distillate make, stripping steam |
| 11 | US 6,750,359, 2004, *Methods for treating deodorizer distillate*, [scan](https://patentimages.storage.googleapis.com/pdfs/US6750359.pdf), col. 5 | As [10] | Distillate composition |
| 12 | Steam properties from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python packages `chemicals` 1.5.2 and `thermo` 0.6.1 | Packages under MIT | Steam enthalpy and pressure |
| 13 | Environment Agency, [decision document for EPR/BU7677IZ/V009](https://assets.publishing.service.gov.uk/media/6580587783ba38000de1b7b4/Application_Variation_Decision_Document_-_08122023.pdf), 8 December 2023, p. 14. It prints the EU wastewater range as 0.15–1.9 m3/t; [7] gives 0.15–0.9 | As [8] | Energy and wastewater of a named site |

**Conversions:** 3.6 MJ = 1 kWh; molar masses 282.46 (oleic acid), 40.00 (sodium hydroxide), 97.99 (phosphoric acid) and 30.97 g/mol (phosphorus). 3 mm Hg = 4 mbar.

**US patents:** the [US Patent and Trademark Office](https://www.uspto.gov/terms-use-uspto-websites) states that the text and drawings of a patent are typically not subject to copyright, apart from marked parts under 37 CFR 1.71(d) and (e) and 1.84(s). Only single facts are restated.

**Read but set aside, no values used:**

- *Life Cycle Assessment of U.S. Soybeans, Soybean Meal, and Soy Oil* (January 2024). It has refining data from 27 US plants, including the bleaching earth dose. No reuse terms were found. It could fill open points 1 and 2 if its reuse rights are cleared.
- Yung et al., *Life cycle assessment for palm oil refining and fractionation*, [Journal of Oil Palm Research 32, 341 (2020)](https://doi.org/10.21894/jopr.2020.0029). It has data from six Malaysian refineries. The journal reserves all rights. It could fill open point 7.

**Named in #977, not used for values:** the Ullmann and Kirk-Othmer chapters on fats and fatty oils (all rights reserved, not read), and the New Zealand Institute of Chemistry chapter on edible fats and oils (opened, no values taken).
