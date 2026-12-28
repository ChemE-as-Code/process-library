# Evaporated and condensed milk

**Reference cases proposed for [#761](https://github.com/ChemE-as-Code/process-library/issues/761)**: two products from standardised whole milk, each with its own balance.

- **Evaporated milk** (unsweetened): evaporation, homogenisation, then ultra-high-temperature (UHT) treatment and aseptic filling. Sterilisation in the can is the comparison case.
- **Sweetened condensed milk**: dry sugar dissolved in the milk before preheating, then evaporation and cooling with lactose seeding. Sugar preserves it, so it gets no heat treatment after filling.

The parent tracker is #174. This is an unreviewed brief. No process ID, tier or maturity is claimed. Numbers in parentheses such as (1) point to the source register. Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. BREF page numbers are the printed ones.

## Main results

Per tonne of unpacked product, *calculated* below:

| | Evaporated | Sweetened condensed |
| --- | ---: | ---: |
| Milk in, kg | 2,098.5 | 2,375.7 |
| Sugar in, kg | 0 | 453.8 |
| Water evaporated, kg | 1,085.1 | 1,814.6 |
| Evaporator steam, five effects with vapour recompression, kg | 217 | 363 |
| Water evaporated per tonne of milk solids, kg | 4,255 | 6,367 |

**The sweetened product needs about 50% more evaporation for the same milk solids.** Sugar takes up room in the product, so less of the milk's water can stay in it.

## Basis and boundary

**One milk-solids basis is used throughout.** Milk solids are fat plus solids-not-fat that came from the milk. Added sugar and seed lactose are not milk solids. The functional unit is **1 t of unpacked product at the filler**. Results per tonne of milk solids are given for the comparison between products.

| Item | Evaporated milk | Sweetened condensed milk |
| --- | --- | --- |
| Product fat | 7.6%, **ASSUMED** | 8.2%, **ASSUMED** |
| Product milk solids | 25.5%, **ASSUMED** | 28.5%, **ASSUMED** |
| EU and Codex minimum: fat; milk solids (2, 3, 4) | 7.5%; 25% | 8%; 28% |
| US minimum: fat; milk solids (5) | 6.5%; 23%, with 16.5% solids-not-fat | 8%; 28% |
| Sugar | None | 63.5% of sugar plus water, **ASSUMED**; 62.5–64.5% is the working range (6) |
| Feed fat, *calculated* | 3.645% | 3.474% |
| Feed milk solids, *calculated* | 12.230% | 12.074% |
| **Concentration ratio**, product / feed milk solids | **2.085** | **2.360** |
| US food composition data: water; fat (7) | 74.04%; 7.56% | 27.16%; 8.7% |

- **The targets sit just above the legal minimum**, by a margin that is ASSUMED. A plant sets it from its own measurement error.
- **The English name "evaporated milk" is stricter in the EU.** It is reserved for at least 9% fat and 31% milk solids (2, Annex II). The product modelled here is "condensed milk" in EU law and "evaporated milk" under Codex. The sensitivity table covers the richer grade.
- **Lactose water.** Codex counts the crystal water of lactose as milk solids (3, 4). This brief does not, so its solids are slightly conservative.

**Feed.** Whole milk in (7) has 3.25% fat and 11.87% solids. Its fat to solids-not-fat ratio is 0.377, but the products need 0.425 and 0.404. The feed must therefore be standardised with cream. Its composition is *calculated* by keeping the solids-not-fat at 8.62 / 96.75 = 8.91% of the fat-free part.

**Inside:** standardisation check, sugar addition, preheating, evaporation, homogenisation, cooling, seeding, filling, sterilisation and cleaning in place (CIP). **Outside:** farming, raw-milk reception, cream separation, sugar production, container manufacture, utilities generation and wastewater treatment.

## Routes

| Route | Steps after standardisation | Industrial evidence | Role |
| --- | --- | --- | --- |
| Evaporated, UHT | Preheat, evaporate, homogenise, cool, UHT, fill aseptically | The BREF gives UHT condensed milk as its example of a condensed product (1, p. 339). Arla makes evaporated milk at Upahl and Pronsfeld (1, p. 705); its sterilisation route there is **OPEN** | **Reference** |
| Evaporated, in-can | Preheat, evaporate, homogenise, cool, fill, seal, sterilise in the can | FrieslandCampina in Leeuwarden, Netherlands: see below (16, 17, 18) | Comparison |
| Sweetened condensed | Dissolve dry sugar in the milk, preheat, evaporate, flash cool, seed, flash cool again, crystallise, fill | Galloway in Neenah, US: a second, multi-effect evaporator, for a stated 250 million lb/a (8), or about 113,000 t/a | **Reference** |

**In-can evidence: FrieslandCampina in Leeuwarden.**

- The site mainly makes evaporated and sterilised milk, and almost all of its exports are in cans (16).
- It has its own can factory, which supplies the cans for part of its evaporated milk (17).
- A Dutch government study describes condensed milk as filled, generally into cans, and **then sterilised in the closed pack at 110 °C** (18, pp. 19 and 60). It lists Leeuwarden as the FrieslandCampina site for condensed milk and estimates 150,000–350,000 t/a there (18, Table 18, p. 52).
- **Limit of this evidence:** the study describes the route for the Dutch industry, not the Leeuwarden line itself. The sterilising temperature, time and equipment at the site are **OPEN**.

The BREF supports the unit operation in general: sealed packs of sterilised milk get a second heat treatment in a batch autoclave or continuous retort (1, p. 338). It does not name condensed milk there.

Hochwald also makes condensed milk at Thalfang (1, p. 704), and Nestlé stated a capacity of 50,000 t for its condensed milk plant in Pontecesures, Spain (9). Neither source gives a split between sweetened and unsweetened.

**UHT is the evaporated reference** because the heat treatment ends before packing. The unpacked functional unit then holds without can mass or retort losses. It is also a continuous step that a flowsheet can model.

**Dry sugar before preheating is the sweetened reference.** Both industry descriptions read here list adding sugar at this early stage as an option (6; 18, p. 19). It brings no extra water. The alternative is syrup drawn into the evaporator about halfway (6). A syrup with 65% sugar (**ASSUMED**) would add 244 kg of water per tonne of product, or 13% more evaporation. Early sugar addition may make the product thicken in storage (6), so the choice is a quality question too.

## Unit operations

1. **Sugar addition**, sweetened product only: dry sugar is dissolved in the standardised milk, so it passes through preheating and evaporation with it.
2. **Preheating** at 100–120 °C for 1–3 minutes for evaporated milk, or 110–120 °C for 1–2 minutes for the sweetened product (6). This makes the milk protein stable enough for later heating, and controls viscosity.
3. **Evaporation** in falling-film units under vacuum, boiling at 65–70 °C (6).
4. **Homogenisation** at 5–25 MPa for evaporated milk (6). For the sweetened product it is optional, at 5–7.5 MPa (6). The ideal work at 20 MPa is about 5 kWh/t (*calculated*, density 1,060 kg/m³ **ASSUMED**).
5. **Cooling of evaporated milk** to 5–8 °C if it is stored before sterilisation, for no more than about 16 hours (6). Stabilising salts may be added here; the dose is **OPEN**.
6. **Cooling and seeding of the sweetened product** in two flash steps, from about 60 to 35 °C and then to 18 °C, with fine lactose added in between (6). The aim is crystals of at most 10 μm (6).

**The usual seed dose may be too high for the EU.** The handbook gives about 0.05% of the mix (6), while EU law allows at most 0.03% added lactose in the finished product (2, Annex I, point 3a). The balance uses 0.03%.

## Balance per tonne of product

*Calculated*, with these simplifications:

- Milk losses are 0.64%, the BREF figure for whole milk powder (1, Table 5.2, p. 353), used as a **proxy (ASSUMED)**. No figure for condensed milk was found. The same source says losses can reach 3–4%.
- The loss falls entirely on the milk before sugar addition and evaporation (**ASSUMED**). Losses of sugar and finished product are **OPEN** and set to zero.
- The evaporation figure includes any water removed by flash cooling.
- Steam injected in direct UHT treatment is removed again by flashing, so it cancels.

| Step, kg | Evaporated | Sweetened |
| --- | ---: | ---: |
| Milk solids in product, D | 255.0 | 285.0 |
| Milk to evaporator, D / feed solids | 2,085.1 | 2,360.5 |
| Milk in, divided by (1 − 0.0064) | 2,098.5 | 2,375.7 |
| Sugar, 63.5% of (1,000 − D − 0.3) | 0 | 453.8 |
| Water in product, by difference | 745.0 | 260.9 |

| Total mass, kg | Evaporated, in | Evaporated, out | Sweetened, in | Sweetened, out |
| --- | ---: | ---: | ---: | ---: |
| Standardised milk | 2,098.5 | | 2,375.7 | |
| Sugar | | | 453.8 | |
| Seed lactose | | | 0.3 | |
| Water evaporated | | 1,085.1 | | 1,814.6 |
| Milk lost | | 13.4 | | 15.2 |
| Product | | 1,000.0 | | 1,000.0 |
| **Total** | **2,098.5** | **2,098.5** | **2,829.8** | **2,829.8** |

| Component, kg | Evaporated: in = product + loss | Sweetened: in = product + loss |
| --- | --- | --- |
| Milk solids | 256.6 = 255.0 + 1.6 | 286.8 = 285.0 + 1.8 |
| Fat | 76.5 = 76.0 + 0.5 | 82.5 = 82.0 + 0.5 |

The residual is zero to rounding. Water evaporated is found by difference, so closure does not validate the inputs.

**CIP water is a separate loop** that enters and leaves without touching the product. No figure for condensed milk plants was found. As a scale only, the EU indicative wastewater level for powder plants is 1.2–2.7 m³ per tonne of raw material (1, Table 17.9, p. 677). Applied to the milk intake, that is 2.5–5.7 m³ per tonne of evaporated milk and 2.9–6.4 m³ for the sweetened product (**ASSUMED** proxy, whole-site wastewater). CIP water, chemicals and cycle length are **OPEN**.

**Sensitivity of the evaporation load:**

| Case | Milk in, kg | Sugar, kg | Water evaporated, kg |
| --- | ---: | ---: | ---: |
| Evaporated, at the legal minimum (7.5% fat, 25% solids) | 2,052 | 0 | 1,039 |
| **Evaporated, reference** | **2,099** | **0** | **1,085** |
| Evaporated, English-name EU grade (9.15% fat, 31.5% solids) | 2,617 | 0 | 1,600 |
| Sweetened, at the legal minimum (8% fat, 28% solids) | 2,340 | 457 | 1,782 |
| Sweetened, 62.5% sugar in sugar plus water | 2,376 | 447 | 1,807 |
| **Sweetened, reference (63.5%)** | **2,376** | **454** | **1,815** |
| Sweetened, 64.5% sugar in sugar plus water | 2,376 | 461 | 1,822 |

The product grade matters far more than the sugar ratio.

## Evaporation duty

TVR is thermal vapour recompression with live steam; MVR is mechanical vapour recompression with a fan or compressor. Values are *calculated* as the specific figure times the water evaporated.

| Option | Per kg water evaporated | Evaporated, per t | Sweetened, per t |
| --- | --- | ---: | ---: |
| Five effects, no recompression | 0.40 kg steam (10, Table 3-8, p. 48) | 434 kg | 726 kg |
| Two effects, TVR | 0.25 kg steam (same) | 271 kg | 454 kg |
| **Five effects, TVR (reference)** | **0.20 kg steam** (same) | **217 kg** | **363 kg** |
| Seven effects, TVR | 0.08 kg steam (same) | 87 kg | 145 kg |
| Five stages, TVR | 0.084 kWh total energy (1, Table 2.41, p. 94) | 91 kWh | 152 kWh |
| MVR | 0.010–0.015 kWh, electricity (1, pp. 94–95) | 11–16 kWh | 18–27 kWh |

- **The two five-effect TVR sources disagree.** At 2,345 kJ/kg (11), 0.20 kg of steam is 0.130 kWh, about 1.5 times the BREF figure. The higher one is used. It is an older figure that the source quotes from a 1995 handbook.
- **A model of a two-effect TVR unit gives 0.3 kg of steam** per kg of water before optimisation (12), against 0.25 above.
- **The sweetened figure is less certain.** None of these values is stated for a sugar-rich feed. The product ends at about 74% total solids, where viscosity and boiling-point rise reduce performance. The penalty is **OPEN**.
- **MVR suits evaporated milk best.** A whey plant uses it up to 35% solids (1, p. 386), which is above the 25.5% needed here. The sweetened product would need a steam-heated finisher.
- Electricity of the TVR unit and cooling water for its condenser are **OPEN**.

## Other heating and cooling

*Calculated* per tonne of product, before equipment losses. Milk is taken at 3.95 kJ/(kg K), as in the [market milk brief](760-market-milk-cream.md). Concentrates use 4.18 kJ/(kg K) for water and 1.5 for solids (**ASSUMED**), which gives 3.50 for evaporated and 2.20 for sweetened. Sugar enters at the milk temperature (**ASSUMED**).

| Duty | Evaporated | Sweetened |
| --- | ---: | ---: |
| Preheating from 4 to 118 °C, no heat recovery | 939 MJ (261 kWh) | 1,141 MJ (317 kWh): milk 1,063, sugar 78 |
| Cooling the concentrate | 65 to 5 °C: 210 MJ (58 kWh) | 60 to 18 °C: 92 MJ (26 kWh) |
| Final heat treatment | See next section | None |

**Preheating without recovery would need more heat than the evaporator.** The reference evaporators use 141 and 236 kWh of steam heat (*calculated* at 2,345 kJ/kg). In practice, hot milk and evaporator vapour preheat the feed. The recovered share is **OPEN**, and it is one of the most useful plant values to obtain.

If all 92 MJ of sweetened-product cooling were done by flashing, it would remove about 38 kg of water (*calculated* at 2,400 kJ/kg). The evaporator would then stop at a slightly lower solids content. Heat from lactose crystallisation and the refrigeration electricity are **OPEN**.

## Final thermal treatment

| | Evaporated, UHT (reference) | Evaporated, in-can | Sweetened |
| --- | --- | --- | --- |
| Example conditions | 145 °C for 5 s, direct steam (13) | 118.3 °C for 12 min (14) | No treatment after filling (6) |
| Reported range | 120–128 °C for 2–8 min, to imitate the canned taste and colour (6) | 110–120 °C for 15–20 min (6); 110 °C in the Dutch study (18) | Not applicable |
| What keeps it safe | Heat, then aseptic filling | Heat in the sealed can | Sugar: water activity about 0.78 (6) |
| Lethality F₀, *calculated* | 20 min | 6 min | Not applicable |
| Heat into product, *calculated* | 234 MJ (65 kWh), from 78 to 145 °C | 344 MJ (95 kWh), from 20 to 118.3 °C | 0 |

- **EU law defines UHT** as continuous heating to at least 135 °C with a suitable holding time (15). The 120–128 °C treatment falls below that, even though the industry source calls it UHT. A product labelled UHT in the EU cannot use it.
- **F₀** is holding time in minutes × 10^((T − 121.1)/10), the usual convention with a 10 °C temperature-sensitivity constant (**ASSUMED**). It counts the hold only and assumes the whole product is at temperature. For cans the slow heating at the centre must be measured. At 135 °C and 5 s, F₀ is only 2 min.
- **UHT heat.** The patent example flashes back to 78 °C (13). The figure assumes that recovered heat brings the feed to 78 °C (**ASSUMED**). The last step then needs about 110 kg of condensing steam (*calculated* at 2,129 kJ/kg (11)), and the same mass leaves in the flash. With no recovery from 5 °C, the duty is 490 MJ.
- **In-can heat** leaves out the cans, crates, vessel and vented steam. The Dutch study's method gives about the same: 342 MJ from 14 to 110 °C, without heat recovery (*calculated* from its inputs, 18, p. 60). Real retort steam use is **OPEN**.
- **Quality differs.** In-can treatment browns the milk through a reaction of protein with lactose (6). A model should track this next to F₀; milk-specific constants are **OPEN**.

The example conditions come from patents. They show what has been done, not a validated safe process. A plant must establish its own.

## Whole-plant check

The EU energy levels for dairies list market milk, cheese, powder and fermented milk, but **not condensed milk** (1, Table 17.8, p. 676). A UN guide gives 0.5–1.2 MJ per kg of milk intake as typical across dairies (10, p. vii). For evaporated milk, evaporator steam plus UHT heat is 206 kWh per tonne of product, or 0.35 MJ per kg of milk (*calculated*). For the sweetened product, evaporator steam alone gives 0.36 MJ per kg. Both leave out preheating, cooling, CIP, power and boiler losses, so they should lie below the plant range, and they do. This does not confirm the individual duties.

The Dutch study gives a second check. It estimates 0.79 GJ of heat and 0.27 GJ of electricity per tonne of canned condensed milk, and 0.74 and 0.27 GJ for the sweetened product (18, Table 2, pp. 13–14). These are model results that include recovery and CIP, not meter readings. Its evaporation heat alone is 230 kJ per kg of water, for six effects with TVR (18, p. 19), about half the 469 kJ (0.20 kg of steam) used here. The reference evaporator is therefore on the high side.

## Interfaces

| Issue | Handover | Not done here |
| --- | --- | --- |
| [#760](https://github.com/ChemE-as-Code/process-library/issues/760) [market milk and cream](760-market-milk-cream.md) | Supplies milk standardised to the feed fat and solids above | Reception, separation, cream allocation |
| [#762](https://github.com/ChemE-as-Code/process-library/issues/762) [dairy powders](762-dairy-powders.md) | Shares preheating and evaporation; can supply powder for recombined products | Spray drying |

Recombined condensed milk, made from powder, fat and water, needs little or no evaporation. It is a different process and is not covered.

## Open items

1. Steam, electricity and cooling water of one evaporator on each product, with effects and solids stated.
2. Evaporator performance on sugar-rich feed near 74% total solids.
3. Heat recovery in preheating and in UHT treatment.
4. Milk, sugar and product losses in a condensed milk plant.
5. CIP water, chemicals, cycle length and run length.
6. Retort steam use, with cans and venting included, and the actual sterilising conditions at a named plant such as Leeuwarden.
7. Heating curve in the can, and browning constants for concentrated milk.
8. Stabilising salt type and dose, and the preheating condition matched to it.
9. Seed lactose dose that meets the EU limit and still gives small crystals.
10. A split of industrial output between sweetened and unsweetened, and between UHT and in-can.

**Next deliverable: a block flow diagram with a stream table for UHT evaporated milk**, on the basis above, with a heat balance that links preheating, a five-effect TVR evaporator and direct UHT treatment. Items 1 and 3 should come first. The sweetened product follows as a second case, once item 2 is known.

## Source register

All sources were accessed on 2026-12-28.

1. European Commission, Joint Research Centre, *BAT Reference Document for the Food, Drink and Milk Industries*, EUR 29978 EN, 2019, [doi:10.2760/243911](https://doi.org/10.2760/243911). Read as the Internet Archive copy of the EIPPCB file. Pages 94–95, 338–339, 353, 386, 676–677 and 704–705. Reuse is free with acknowledgement under Decision 2011/833/EU, except for third-party parts. Tables 2.41 and 5.2 name outside sources, so only single facts are restated.
2. Council Directive 2001/114/EC on preserved milk, [consolidated text of 18 November 2013](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02001L0114-20131118), Annexes I and II. Read as an Internet Archive copy; later amendments not checked. Reusable under Decision 2011/833/EU.
3. Codex Alimentarius, [Standard for Evaporated Milks, CXS 281-1971](https://www.fao.org/input/download/standards/172/CXS_281e.pdf), section 3.3. FAO/WHO, all rights reserved; limits restated as facts. The file read shows amendments to 2010; later ones not checked.
4. Codex Alimentarius, [Standard for Sweetened Condensed Milks, CXS 282-1971](https://www.fao.org/input/download/standards/173/CXS_282e.pdf), section 3.3. Same status as (3).
5. US Code of Federal Regulations, [21 CFR 131.120](https://www.law.cornell.edu/cfr/text/21/131.120) (sweetened condensed) and [131.130](https://www.law.cornell.edu/cfr/text/21/131.130) (evaporated), read on the Cornell LII site. Regulation text is public domain.
6. Tetra Pak, *Dairy Processing Handbook*, [Condensed milk](https://dairyprocessinghandbook.tetrapak.com/chapter/condensed-milk). Vendor material, all rights reserved: single facts only.
7. US Department of Agriculture, [FoodData Central](https://fdc.nal.usda.gov/), SR Legacy download of April 2018: records 171265 (whole milk, 3.25% fat), 171276 (canned evaporated milk) and 171275 (canned sweetened condensed milk). US government data. Food composition, not plant data.
8. Dairy Foods, [Inside the plant: Galloway Co.](https://www.dairyfoods.com/articles/98357-inside-the-plant-with-premium-dairy-ingredients-manufacturer-galloway-co), 11 July 2025. Trade press, all rights reserved; a company statement, used for scale only.
9. DairyReporter, [Nestlé condensed milk investment](https://www.dairyreporter.com/Article/2012/05/31/Nestle-invest-in-Spanish-condensed-milk-plant/), 31 May 2012. Trade press, all rights reserved; used for scale only.
10. COWI for the United Nations Environment Programme, [Cleaner Production Assessment in Dairy Processing](https://digitallibrary.un.org/record/441720/files/-CleanerProductionAssessmentDairy.pdf), pp. vii and 48. Licence not checked: single facts only. Table 3-8 quotes Bylund, 1995.
11. Latent heat of water at 65 and 145 °C from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` (MIT) from the slope of the vapour-pressure curve and the saturated densities.
12. A. Tsochatzidi, A. L. Arvanitidis and M. C. Georgiadis, [Processes 2024, 12, 209](https://doi.org/10.3390/pr12010209), CC BY 4.0. Model results, not plant measurements.
13. US patent application [US 2019/0200632 A1](https://patents.google.com/patent/US20190200632A1/en), Example 1, Reference 1. Milk at 25.5% solids. Patent text, single facts only.
14. Canadian patent [CA 2031856 C](https://patents.google.com/patent/CA2031856C/en), Example 1. This product has 33% solids and also had 135 °C for 5 s before canning, so the in-can step is not its only treatment. Patent text, single facts only.
15. Regulation (EC) No 853/2004, Annex III, Section IX, as amended by [Regulation (EC) No 1662/2006](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006R1662). Read as an Internet Archive copy and on legislation.gov.uk. Reusable under Decision 2011/833/EU.
16. Procesverbeteren.nl, [article on purchasing at FrieslandCampina](https://www.procesverbeteren.nl/procesgericht/FrieslandCampina_Inkoop.php), in Dutch, undated in the text read. Trade site, all rights reserved; used only for what the Leeuwarden site makes and how it is packed. The site has been modernised since 2021 (17).
17. FrieslandCampina, [Leeuwarden site page](https://www.frieslandcampina.com/nl/landen/leeuwarden/), in Dutch. Company page, all rights reserved; used only for the can factory and site history.
18. J. M. Pierrot and K. M. Schure, [Decarbonisation options for the Dutch dairy processing industry](https://www.pbl.nl/uploads/default/downloads/pbl-2020-decarbonisation-options-for-the-dutch-dairy-processing-industry_4171.pdf), PBL and TNO, The Hague, 2020, publication 4171. Pages 13–14, 19, 52 and 60. Copyright PBL and TNO; parts may be reproduced with the source stated. Single facts only are used here. Its process description draws on an older Tetra Pak handbook.

**Not used for values:** the Ullmann's chapters named in #761, [milk and dairy products](https://doi.org/10.1002/14356007.a16_589.pub3) and [food technology](https://doi.org/10.1002/14356007.a11_523.pub2) (all rights reserved, not read). They identify the product family only.

Original text and calculations under CC BY 4.0.
