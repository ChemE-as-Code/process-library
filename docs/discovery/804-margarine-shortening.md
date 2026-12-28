# Margarine and shortening from refined oils

**Defined brief for [#804](https://github.com/ChemE-as-Code/process-library/issues/804)** (parent tracker #174, priority P2). **Reference product: salted table margarine, 80.7% fat and 16.5% water, chilled and worked in a scraped-surface line, packed.** Shortening (100% fat, no water) is a second product with its own basis. The two are never added into one tonne.

This is an unreviewed brief. It reserves no process ID. Calculation maturity and review are **not assessed**. Numbers in brackets such as [1] point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks what is still missing.

Four findings shape the model:

- **1 t of margarine takes about 811 kg of fat phase and 166 kg of water** (*calculated* from the product composition, with 0.5% product loss **ASSUMED**).
- **No openly reusable figure for product loss was found.** Each 1% of loss adds about 8 kg of fat phase per tonne.
- **Chilling needs about 28 kWh of cold per tonne**, and the line about 18 kWh of electricity per tonne (*calculated*, screening). Filling, packing and site services are not included.
- **Hot cleaning water may need more energy than the product.** An EU reference document gives 0.75–2 m3 of rinsing and cleaning water per tonne of margarine [1]. How much of it is hot is **OPEN**.

## Products and boundary

| Item | Margarine | Shortening |
| --- | --- | --- |
| Functional unit | 1 t of packed margarine, net of packaging, at the gate | 1 t of packed shortening, net of packaging, at the gate |
| Fat | 80.71% [2a] | 100% [2b] |
| Water | 16.52% [2a] | 0% [2b] |
| Salt | 1.91%, *calculated* from 751 mg sodium per 100 g [2a] | None |
| Structure | Water-in-oil emulsion, partly crystallised | Plastic fat with fine gas bubbles, no aqueous phase |
| Legal definition | US: at least 80% fat [3]. EU: at least 80% and less than 90% fat [4] | No standard checked |
| Reference scale | One line at 1.2 t/h, the throughput of a patent example ([9], col. 4, lines 36–37) | One line at 20,000 lb/h, or 9.1 t/h, the votator system described in [11], col. 2, line 24 |

The USDA composition is an average of retail products, not a plant recipe. The two scales are single line sizes from patents, not plant capacities. Current plant capacities are **OPEN**.

**Inside:** receipt of refined oils, blending, aqueous-phase preparation and pasteurisation, emulsifying, chilling, crystallising and working, filling, rework, and cleaning. **Outside:** oil extraction and refining, hydrogenation, interesterification and fractionation, emulsifier and packaging manufacture, wastewater treatment, distribution and retail.

**Lower-fat spreads are not covered.** EU law gives them other names: three-quarter-fat margarine (60–62% fat), half-fat margarine (39–41%), and fat spreads for the ranges between [4].

**Commercial case.** In June 2021 AAK described its Merksem site in Belgium as mainly a bakery fats plant, making margarines and shortenings for industrial customers. The same release proposed to close it [5]. It gives no capacity and no process data, so it only shows that one site can make both products.

## Two lines

### Margarine: emulsion manufacture

| Step | Operating value | Source |
| --- | --- | --- |
| 1. Blend the oils and add emulsifier, vitamins and colour | Blend heated to about 66 °C (150 °F) to melt the structural fat | [6], col. 28, embodiment of the margarine oil product |
| 2. Prepare and pasteurise the aqueous phase: water, salt, milk solids | 72 °C for 15 s. US margarine rules require pasteurised aqueous ingredients but give no temperature [3]; these are the milk values [7]. Use here is **ASSUMED** | [3], [7] |
| 3. Emulsify in a stirred tank | Emulsion enters the chiller at 36 °C | [8], col. 7, Example 1 |
| 4. Chill in a scraped-surface exchanger (votator) | Outlet 5–6 °C, with ammonia at −22 °C in the jacket | [8], col. 7, Example 1 |
| 5. Crystallise in a resting tube, then work | 7.4 min of rest, 16–17 °C at the outlet; 17–18 °C after working | [8], col. 7, Example 1 |
| 6. Fill and pack | 17.5 °C, the middle of the range after working | [8]; use as packing temperature is **ASSUMED** |
| 7. Melt and return rework | That product from starts and stops is reworked is **ASSUMED**. The amount is **OPEN** | None |

Steps 3 to 6 come from one table-margarine test run at 150 kg/h, so the temperatures belong together. The product warms after the chiller because the fat goes on crystallising and is worked.

**Place of the pasteuriser.** The EU reference document describes pasteurising the whole emulsion, then cooling and crystallising it ([1], p. 78). Our case pasteurises only the aqueous phase, as the US rule asks. The choice changes the heat duty and needs a plant check.

**Variants.** Another crystalliser option is 3–5 min in a static unit, or about 3.8 min in a worker at 260 rpm ([6], col. 29, lines 5–7 and 25–29). Stick margarine can use more than one chiller. One patent runs chiller, chiller, worker, chiller and leaves the chillers well below 0 °C ([6], col. 29, Embodiment 2). Another chills 60% of the fat alone and then adds an oil-in-water emulsion, at 1,200 kg/h ([9], col. 4). Neither is the reference case.

### Shortening: blending and plasticising

1. **Blend** molten fats. No aqueous phase, no pasteuriser and no emulsion tank.
2. **Add nitrogen** before the pump ([10], col. 9, lines 64–66). Vegetable shortenings typically hold 10–12% by volume ([10], col. 5, line 40).
3. **Chill** from about 54–60 °C to 21–30 °C in a scraped-surface exchanger ([11], col. 2, lines 3–9).
4. **Work** the chilled fat in a picker box, usually for 1–8 min ([10], col. 8, lines 60–67).
5. **Fill** the containers, then hold at 27–38 °C for at least 24 h ([10], col. 9, lines 22–25). This is the tempering of that patent's product.

**The lines can share a design but should be modelled separately.** Shortening needs no aqueous phase, pasteuriser or emulsion tank. Its cleaning demand may differ too, but that is **OPEN**.

## Fat blend

The reference blend is **46% palm mid-fraction and 54% soybean oil** ([6], col. 28). Neither oil is hydrogenated in that example. Its measured solid fat is 29.9% at 10 °C and 15.0% at 21 °C, which gives **19.8% at the 17.5 °C packing temperature** (*calculated*, linear between the two points).

The patent uses this blend for a margarine with about 80% oil phase, so it fits the product. It is a patent example from 1983, not a current recipe. The structural fat is bought ready to use; its fractionation is upstream.

**Partially hydrogenated oils are ruled out.** The US food agency no longer accepts them as safe for use in food, with a first compliance date of 18 June 2018 [12a]. A later rule, effective 22 December 2023, also withdrew their older approval for margarine and shortening [12b]. EU law limits industrial trans fat to 2 g per 100 g of fat in food for consumers [13]. The USDA entries used here describe partly older products, so only their fat, water, salt and solids are used.

| Way to make structural fat | Place in this brief |
| --- | --- |
| Fractionation of palm oil | Upstream of the reference blend |
| Interesterification | Upstream variant, not balanced |
| Full hydrogenation, then blending or interesterification | Upstream variant, not balanced. Reactor sections: #1452 |

## Screening balance: margarine

Basis: 1 t of packed margarine. The method has three steps.

1. **Product.** The composition [2a] is 80.71% fat, 16.52% water, 0.16% protein, 0.70% carbohydrate and 1.92% ash. It adds up to 100.01%.
2. **Loss.** 0.5% of the packed mass, or 5.0 kg of margarine at product composition, is taken as lost in cleaning (**ASSUMED**, no source).
3. **Inputs.** Product composition × 1,005.0 kg. The fat splits into 0.3% emulsifier (monoglycerides, on emulsion mass, [14], col. 5, line 63) and the blend above. Taking the 0.3% for this product is **ASSUMED**.

| kg | In | Out |
| --- | ---: | ---: |
| Palm mid-fraction, 46% of the blend | 371.7 | |
| Soybean oil, refined, 54% of the blend | 436.4 | |
| Monoglyceride emulsifier | 3.0 | |
| Water in the product, all sources | 166.0 | |
| Salt | 19.2 | |
| Milk solids without fat, by difference | 8.8 | |
| Packed margarine | | 1,000.0 |
| Margarine lost in cleaning, **ASSUMED** | | 5.0 |
| **Total** | **1,005.1** | **1,005.0** |

**The open residual is +0.1 kg.** It comes from the composition record, which adds up to 100.01%, and it is not adjusted away. The balance follows from the product composition, so closure does not validate the recipe.

**Left out of the table:**

- **Cleaning water**, 750–2,000 kg/t [1], which enters and leaves outside the product. It is listed under cleaning.
- **Rework.** It is an internal loop, melted and returned to the emulsion tank, so it changes the heat duty but not the net feed. Its share, and start-up and flush losses sent to non-food use, are **OPEN**.
- **Overfill** of packs, lecithin, vitamins, colour, flavour, acid and preservatives: **OPEN**. The oil-soluble ones are inside the fat figure.
- **Packaging** mass: **OPEN**.

"Milk solids" is what remains of protein, carbohydrate and ash after salt. The ingredient (skim milk, whey or none) is **OPEN**.

**How the loss moves the feed** (*calculated*; all three losses are **ASSUMED**):

| Margarine lost, % of packed mass | Fat phase needed, kg/t | Fat lost, kg/t |
| ---: | ---: | ---: |
| 0 | 807.1 | 0.0 |
| **0.5** | **811.1** | **4.0** |
| 2 | 823.2 | 16.1 |

The oil demand moves by 2% over this range. The fat load to wastewater moves with the loss itself, so a measured value matters most for treatment.

## Screening balance: shortening

Basis: 1 t of packed shortening. This is a separate product and line.

| kg | In | Out |
| --- | ---: | ---: |
| Refined fat blend, composition **OPEN** | 1,005.0 | |
| Nitrogen kept in the product | 0.2 | |
| Packed shortening, fat only | | 1,000.0 |
| Nitrogen in the product | | 0.2 |
| Fat lost in cleaning, **ASSUMED** | | 5.0 |
| **Total** | **1,005.2** | **1,005.2** |

- **Fat loss:** 0.5% of the packed mass, the same placeholder as for margarine (**ASSUMED**, no source).
- **Nitrogen:** 12% by volume, with a fat density of 915 kg/m3 and gas at 20 °C and 1 atm (both **ASSUMED**), is 0.149 m3 or 0.17 kg. Gas released when the pressure drops is **OPEN**.
- The residual is zero by construction, because the feed is set from the outputs.

## Heat, cold and electricity

No open, metered energy figure for a margarine or shortening line was found. The values below are *calculated* and cover the chilling line only.

**Method.** The cold must remove the heat between the emulsion tank and the filler, plus the shaft work that ends up in the product:

> q = Σ xᵢ cᵢ (T in − T out) + x fat · s · ΔH + w

| Input | Margarine | Shortening |
| --- | --- | --- |
| Temperatures, in → packed | 36 → 17.5 °C, from [8] | 57.2 → 25.6 °C, middles of the ranges in [11] |
| Fat heat capacity, c | 2.20 kJ/(kg K): tripalmitin at room temperature ([15], Table 4), for the whole fat (**ASSUMED**) | Same |
| Water | Enthalpy difference from IAPWS-95 [16] | None |
| Solid fat, s | 19.8% of the fat, from [6] | 20%, **ASSUMED** |
| Heat of crystallisation, ΔH | 156.7 kJ/kg of solid fat: melting enthalpy of tripalmitin in its β′ form ([15], Table 1), **ASSUMED** for the blend | Same |
| Shaft work, w | 8.2 kWh/t: a 20,000 lb/h votator system needs 100 hp ([11], col. 2, lines 24–25), all taken as heat in the product | Same |

Salt and milk solids are left out of the heat capacity. Heat gained from the room and heat for rework are also left out.

| kWh per t of product | Margarine | Shortening |
| --- | ---: | ---: |
| Cooling the product | 12.7 | 19.4 |
| Crystallising the fat | 7.0 | 8.7 |
| Shaft work to remove | 8.2 | 8.2 |
| **Cold needed, q** | **27.9** | **36.3** |
| Electricity for refrigeration, 0.358 kWh per kWh of cold | 10.0 | 13.0 |
| Electricity for the chilling line | 8.2 | 8.2 |
| **Electricity, chilling line and its refrigeration** | **18.2** | **21.2** |

The factor 0.358 is the compressor power of the library's `utility-brine-minus-15`: 152.7 + 205.1 = 357.8 kWh per 1,000 kWh of cold, with ammonia evaporating at −20 °C [17]. Its brine pump is left out, because votators evaporate ammonia in their own jacket ([8], col. 7). Condenser pumps and fans are not included.

**How firm is this?**

| Change to the margarine case | Cold, kWh/t | Electricity, kWh/t |
| --- | ---: | ---: |
| Base, β′ crystals | 27.9 | 18.2 |
| All fat in the α form, ΔH 118.7 kJ/kg ([15], Table 1) | 26.2 | 17.6 |
| All fat in the β form, ΔH 212.2 kJ/kg ([15], Table 1) | 30.3 | 19.1 |
| Low-pressure line at 15.5 hp for 25,000 lb/h, or 1.0 kWh/t ([11], col. 2, lines 25–28) | 20.7 | 8.4 |

The low-pressure figure is a claim by the inventor of that system. The 150 kg/h test line used 18–30 kWh/t for its rotor and worker ([8], col. 7, Example 1; *calculated*), which shows that small lines do not scale.

**Check on the heat of crystallisation.** In [9], a fat stream that had just started to crystallise warmed by 7 °C in a stirred crystalliser while about 11% of it became solid (col. 4, lines 4–21). With our heat capacity that is 7 × 2.20 / 0.11 = 140 kJ per kg of solid fat (*calculated*). This is 11% below the value used. Stirring work and heat exchange with the room are not known, so this is a check of size only.

**Check on the cold.** The EU reference document mentions a refrigeration capacity of 15–20 kW per tonne of finished margarine, without a time basis ([1], Table 3.40, p. 179). Read as per tonne per hour (**ASSUMED**), it is 15–20 kWh/t. Our heat from the product alone, 12.7 + 7.0 = 19.6 kWh/t before rounding, falls in that range. With the votator's shaft work our 27.9 kWh/t lies above it, so the shaft work may be too high. The table is not an input to our result.

**Pasteurising the aqueous phase.** Heating 166 kg of water per tonne from 10 °C (**ASSUMED**) to 72 °C takes 12.0 kWh/t without heat recovery (*calculated*). Recovery, and cooling back to emulsion temperature, are **OPEN**. Heat to keep oils molten in tanks and pipes is also **OPEN**.

**Not to be used for this boundary.** An open study of oilseed plants, some of which make margarine, reports energy for whole sites per tonne of seed [18]. Crushing and refining are included, so its values say nothing about a margarine line.

## Cleaning and wastewater

| Item | Margarine | Shortening |
| --- | --- | --- |
| Wastewater from rinsing and cleaning | 0.75–2 m3/t of finished product ([1], Table 3.40, p. 179) | **OPEN** |
| Water for evaporation in the refrigeration plant | 0.1 m3/t of finished product ([1], Table 3.40, p. 179) | **OPEN** |
| Fat lost to wastewater before fat removal | 4.0 kg/t, from the **ASSUMED** loss | 5.0 kg/t, from the **ASSUMED** loss |
| Organic load, solids, salt | **OPEN** | **OPEN** |
| Cleaning cycle and chemicals | **OPEN** | **OPEN** |

The wastewater range dates from 2002 submissions to a reference document of 2006. It is a sector range, not a plant record. All lost product is taken to reach the wastewater, which is a high case if part of it is reworked or collected.

**Heat for cleaning is OPEN and could be the largest energy use.** Heating 0.75–2 m3 from 15 to 70 °C (**ASSUMED**) would take 48–128 kWh/t (*calculated*). That is an illustration for the case in which all of the water is hot, and it is well above the cold demand. The hot share is not known.

## Allocation

- **Margarine and shortening are separate products on separate lines.** Each carries its own oils, chilling and cleaning. No allocation is needed inside one line.
- **Shared site services** (ammonia plant, boiler, wastewater) should be split by metered use. Without meters, use the duties calculated here and say so.
- **Rework** is an internal loop with no allocation.
- **Fat recovered from wastewater** and margarine sent to non-food use follow section 3 of [`docs/system-model.md`](../system-model.md) if they go to recovery. If they are sold as a co-product, section 2 applies. Amounts and prices are **OPEN**.

## Library interfaces

| Flow | Library link | Gap |
| --- | --- | --- |
| Soybean oil, refined | `soybean-oil-refined` in `lci/mappings.yaml`, the oil of `biodiesel-1` and `epoxidized-soybean-oil-1` | Its open activity leaves out land-use change (#1804). That gap carries over to this product |
| Palm mid-fraction | None | Palm oil and its fractionation have no entry. It is about 37% of the product mass, so this is the first gap to close |
| Edible oils and fats, general | #977 | Refining and deodorising upstream |
| Monoglycerides | Glycerol from `glycerol-1` as a feed | No emulsifier entry; lecithin is #1382 |
| Salt | `sodium-chloride` | Food grade not covered |
| Milk solids | #762 dairy powders | Ingredient **OPEN** |
| Nitrogen for shortening | `asu-1` | Food grade not covered |
| Cold | `utility-brine-minus-15`, or a direct ammonia plant | Direct evaporation in the votator jacket is not an existing utility |
| Steam and hot water | `utility-steam-ng-boiler` | Amount **OPEN** |
| Wastewater | `utility-wwtp` | Needs fat removal first |
| Hydrogenated stock | `hydrogen-1`, #1452 | Upstream variant only |
| Users of the products | #758 bread uses shortening | Its blend is not defined there |

`lci/open/coverage/candidates.yaml` lists margarine as uncovered, with an **ASSUMED** volume and footprint. This brief does not change that entry and does not confirm its values.

## Hazards and emissions

**Hazards: not assessed.** A future entry must cover at least:

- **Ammonia.** Large charges sit next to a food line. US process-safety and accident-release rules both start at 10,000 lb (4.5 t) of anhydrous ammonia [19a, 19b]. The US workplace limit is 50 ppm [19c]. The charge of a reference plant is **OPEN**.
- **Pressure.** Votator systems run above 300 psi, about 21 bar ([11], col. 2, lines 17–18). A blocked or frozen chiller is a case to study.
- **Nitrogen** in closed rooms, from shortening lines.
- **Food safety.** US rules require the aqueous ingredients of margarine to be pasteurised [3]. Allergens from milk and soy need control between products.
- **Cleaning chemicals.** The agents are **OPEN**; mixing of incompatible ones must be checked.
- **Hot oil, moving scrapers and slippery floors.**

**Emissions:** wastewater as above. Ammonia leakage follows the refrigeration utility. Direct process emissions to air were not found in the sources read, and are **OPEN**.

## Open points

1. Metered electricity, cold, steam and output for one margarine line and one shortening line.
2. A current trans-free recipe for each product, with solid fat at 5 to 35 °C. The shortening blend is missing altogether.
3. Product and fat loss, rework share, start-up and flush losses, overfill, and where rejected product goes. The 0.5% loss is a placeholder.
4. Cleaning cycle for each line: water volume, hot share, temperature, chemicals, frequency and wastewater load.
5. Measured heat of crystallisation and heat capacity for the chosen blend.
6. Pasteurisation temperature and heat recovery used in margarine plants.
7. Palm mid-fraction dataset, with land-use change.
8. Packaging mass for sticks, tubs and lined boxes.
9. Current capacity of one named plant, and the ammonia charge that goes with it.

**Next deliverable:** a block flow diagram and stream table for one margarine line at 1.2 t/h, with rework as a recycle and a chiller heat balance. Shortening follows as a second, smaller case. Items 1 and 2 come first.

## Source register

All sources were accessed on 2026-12-28.

| No. | Source and location | Reuse terms | Used for |
| --- | --- | --- | --- |
| 1 | European Commission, [*Reference Document on Best Available Techniques in the Food, Drink and Milk Industries*](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2020-03/superseded_fdm_bref_0806.pdf), August 2006, superseded. Section 2.2.4.4, p. 78; Table 3.40, p. 179. Read as an [archived copy](https://web.archive.org/web/2015id_/http://eippcb.jrc.ec.europa.eu/reference/BREF/fdm_bref_0806.pdf) | Free reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), as the [publisher's page](https://web.archive.org/web/2020/https://eippcb.jrc.ec.europa.eu/reference/) states for these documents, except parts under third-party rights. Table 3.40 names a German and an industry submission as its origin; it carries no rights notice. Single facts are restated | Order of steps, cleaning water, check on the cold. **No input to the balances or the chilling result** |
| 2 | US Department of Agriculture, [FoodData Central](https://fdc.nal.usda.gov/), SR Legacy, April 2018 file: (a) 172346, regular margarine, 80% fat, stick, with salt; (b) 172332, household shortening, soybean and palm | Public domain | Product compositions |
| 3 | [21 CFR 166.110](https://www.ecfr.gov/current/title-21/section-166.110), margarine. The eCFR flags an amendment, 91 FR 65069 of 13 October 2026; its text was not read | US Government work | Definition, pasteurised ingredients |
| 4 | [Regulation (EU) No 1308/2013](https://eur-lex.europa.eu/eli/reg/2013/1308/oj), Annex VII, spreadable fats, original text | Reuse under Decision 2011/833/EU | EU definitions |
| 5 | AAK, [press release of 30 June 2021](https://www.aak.com/news-and-media/press-releases/2021/aak-enters-formal-consultation-process-regarding-production-consolidation-to-further-optimize-its-european-bakery-business/) | Company publication, no open licence. No numerical input | Commercial case only |
| 6 | US 4,388,339, 1983, [scan](https://patentimages.storage.googleapis.com/pdfs/US4388339.pdf), cols. 28–29 | US patent text, see the note below; no copyright notice seen in the parts read | Fat blend, solid fat, crystallising time |
| 7 | [21 CFR 1240.61(b)](https://www.ecfr.gov/current/title-21/section-1240.61), milk pasteurisation | US Government work | Pasteurisation temperature |
| 8 | US 3,245,801, 1966, [scan](https://patentimages.storage.googleapis.com/pdfs/US3245801.pdf), col. 7, Example 1 | As [6] | Test-line temperatures and power |
| 9 | US 3,488,199, 1970, [scan](https://patentimages.storage.googleapis.com/pdfs/US3488199.pdf), col. 4, Example 1 | As [6] | Split-stream variant, heat check |
| 10 | US 6,033,703, 2000, [scan](https://patentimages.storage.googleapis.com/pdfs/US6033703.pdf), col. 5 | As [6] | Nitrogen in shortening |
| 11 | US 4,439,461, 1984, [scan](https://patentimages.storage.googleapis.com/pdfs/US4439461.pdf), col. 2 | As [6] | Shortening temperatures, power of chilling lines |
| 12 | US Food and Drug Administration, partially hydrogenated oils: (a) [80 FR 34650](https://www.federalregister.gov/documents/2015/06/17/2015-14883/final-determination-regarding-partially-hydrogenated-oils), (b) [88 FR 86580](https://www.federalregister.gov/documents/2023/12/14/2023-27506/revocation-of-uses-of-partially-hydrogenated-oils-in-foods-confirmation-of-effective-date). Abstracts and dates read | US Government work | Exclusion of these oils |
| 13 | [Regulation (EU) 2019/649](https://eur-lex.europa.eu/eli/reg/2019/649/oj), Article 1 | As [4] | Trans fat limit |
| 14 | US 6,475,548, 2002, [scan](https://patentimages.storage.googleapis.com/pdfs/US6475548.pdf), col. 5, Example 3, laboratory scale | As [6] | Emulsifier level |
| 15 | Ravotti et al., *Triglycerides as Novel Phase-Change Materials*, [Molecules 2020, 25, 5572](https://doi.org/10.3390/molecules25235572). Tables 1 and 4, tripalmitin. A review; the original measurements were not read here | CC BY 4.0 | Heat capacity, heat of crystallisation |
| 16 | Water enthalpies from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` 1.5.2 at 1 atm | Package under MIT | Water duties |
| 17 | This library, `processes/utility-brine-minus-15/process.yaml`, concept stage, unreviewed | CC BY 4.0 | Refrigeration power |
| 18 | [Energies 2025, 18, 4300](https://doi.org/10.3390/en18164300) | CC BY 4.0 | Named and set aside |
| 19 | (a) [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A; (b) [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130), Table 1; (c) [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | US Government work | Ammonia thresholds and limit |

**Conversions:** 1 lb = 0.45359 kg; 1 hp = 0.7457 kW; molar masses 58.44 (sodium chloride) and 22.99 g/mol (sodium).

**US patents:** the [US Patent and Trademark Office](https://www.uspto.gov/terms-use-uspto-websites) states that the text and drawings of a patent are typically not subject to copyright, apart from marked parts under 37 CFR 1.71(d) and (e) and 1.84(s). Only single facts are restated.

**Read but set aside, no values used:**

- A draft contractor's report of 1975 for the US EPA on foods and beverages ([NEPIS 9100SU79](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100SU79.TXT)). It has wastewater data for margarine and shortening plants. It was written by a company, it says it is not an official EPA publication, and no reuse terms were found. It could fill open points 3 and 4 if its reuse rights are cleared.
- The NIST Chemistry WebBook page on tripalmitin, because copyright is claimed for the compilation.

**Named in #804, not used for values:** the Ullmann chapters on margarines, fats and hydrogenation (all rights reserved, not read), and the Alfa Laval question page (company publication, not read).
