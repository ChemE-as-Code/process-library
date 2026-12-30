# Dairy powders: skim and whole milk powder

**Reference case proposed for [#762](https://github.com/ChemE-as-Code/process-library/issues/762)**: skim milk powder from standardised skim milk, by preheating, falling-film evaporation, spray drying and fluid-bed finishing. Whole milk powder is a separate feed with its own balance. Butter, buttermilk and protein powders are variants only. The parent tracker is #174.

This is an unreviewed brief. No process ID, tier or maturity is claimed. Numbers in parentheses such as (1) point to the source register. Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. BREF page numbers are the printed ones.

## Two feeds, one first model

| | Skim milk powder | Whole milk powder |
| --- | --- | --- |
| Feed solids | 9.2% (2a) | 11.9% (2b) |
| Feed fat | 0.08% (2a) | 3.25% (2b) |
| Powder moisture used here | 4%, **ASSUMED** | 3%, **ASSUMED** |
| Powder moisture in food composition data | 3.16% (2c) | 2.47% (2d) |
| Powder fat, *calculated* from the feed | 0.8% | 26.5% |
| EU limits: water; fat (3) | At most 5%; at most 1.5% | At most 5%; 26% to below 42% |
| Homogenisation | Not needed | Needed |
| Storage risk | Lower fat, so less exposed to rancidity | Oxidative rancidity; may be packed in protective gas (1, p. 339) |

Solids are 100% minus the water content in (2). Powder fat is feed fat / feed solids × powder solids, for example 3.25 / 11.9 × 97% = 26.5%. That is only half a point above the legal minimum, so **the whole-milk feed must be standardised on fat in dry matter**, not on fat alone.

**Skim milk powder is the first model**, for three reasons:

- It has fewer steps: no homogeniser and almost no fat to track through the dryer.
- The one plant-level dryer energy record found is for a dairy making skim milk and whey powder (1, p. 370).
- Cleaning is easier. The BREF reports higher cleaning cost for dryers on whole milk, because fat is hard to remove (1, p. 391).

Industrial production is not in doubt: the Arla Westbury case named in #762 describes a site making both skim milk powder and butter (4). It gives no dryer or evaporator duty, so no value is taken from it.

## Basis and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t unpacked powder at the dryer outlet, at the stated moisture and fat | Choice |
| Grade | Food grade, regular (not instant) powder | Choice |
| Heat class, solubility, bulk density, microbiology | **OPEN** | Set by the buyer |
| Capacity | 5 t/h of powder, 8,000 h/a | **ASSUMED** |
| Concentrate solids | 50% for both feeds | Low end of the 50–60% in (1, p. 369); (5, section 3.3) also uses 50% before drying |

**Inside:** receipt of standardised milk, preheating, evaporation, homogenisation (whole milk only), spray drying, fluid-bed finishing, powder recovery from the exhaust air, and cleaning in place. **Outside:** farming, raw-milk reception, cream separation and standardisation, steam and power supply, and wastewater treatment. **Packing is a separate step** with its own material and gas demand.

## Unit operations

1. **Preheating** of the milk, which also sets the heat class. Temperature and holding time are **OPEN**.
2. **Evaporation** in falling-film units under vacuum, from feed solids to 50%. Reverse osmosis can remove part of the water first, without heat (1, p. 339).
3. **Homogenisation** for whole milk. Sources differ on its place: the BREF puts it before evaporation (1, p. 339), and a paper on cream powder puts it after (6, introduction). The position is **OPEN**.
4. **Spray drying.** Inlet air reaches about 250 °C or more depending on the product, and outlet air is about 95 °C (1, p. 340).
5. **Fluid-bed finishing.** Two or three drying stages are usual in modern plants. An integrated fluid bed can cut drying energy by about 20% (1, pp. 369–370). The moisture between chamber and fluid bed is **OPEN**: the BREF gives 3–5% after the chamber, which already equals its final 95–97% solids.
6. **Powder recovery** by cyclone, bag filter or both.

## Balance per tonne of powder

*Calculated*. Inputs are the feed solids and powder moistures above, 50% concentrate solids, and milk losses of 0.60% for skim and 0.64% for whole milk (1, Table 5.2, p. 353). The skim figure is reported there for combined butter and skim milk powder production. Two simplifications are **ASSUMED**: the loss is by mass and falls entirely on the milk before evaporation, and no water is added or lost elsewhere.

| kg per t powder | Skim | Whole |
| --- | ---: | ---: |
| Dry matter in powder, D = 1,000 × (1 − moisture) | 960.0 | 970.0 |
| Milk to evaporator, D / feed solids | 10,434.8 | 8,151.3 |
| **Milk in**, divided by (1 − loss) | **10,497.8** | **8,203.8** |
| Concentrate, D / 0.50 | 1,920.0 | 1,940.0 |

| Total mass, kg | Skim, in | Skim, out | Whole, in | Whole, out |
| --- | ---: | ---: | ---: | ---: |
| Milk | 10,497.8 | | 8,203.8 | |
| Milk lost | | 63.0 | | 52.5 |
| Water removed in evaporator | | 8,514.8 | | 6,211.3 |
| Water removed in dryer and fluid bed | | 920.0 | | 940.0 |
| Powder | | 1,000.0 | | 1,000.0 |
| **Total** | **10,497.8** | **10,497.8** | **8,203.8** | **8,203.8** |

| Total solids, kg | Skim | Whole |
| --- | ---: | ---: |
| In with milk | 965.8 | 976.3 |
| Out in powder | 960.0 | 970.0 |
| Out in lost milk | 5.8 | 6.3 |

Both balances close to rounding. This follows from how they are built, so closure does not validate the inputs. The evaporator removes 90% of the water for skim milk and 87% for whole milk.

**Concentrate solids move the load between the two units.** They are the most useful plant value to obtain:

| Concentrate solids | Skim: evaporator / dryer, kg | Whole: evaporator / dryer, kg |
| --- | ---: | ---: |
| 45% | 8,301 / 1,133 | 5,996 / 1,156 |
| **50%** | **8,515 / 920** | **6,211 / 940** |
| 55% | 8,689 / 745 | 6,388 / 764 |
| 60% | 8,835 / 600 | 6,535 / 617 |

## Evaporator options

TVR is thermal vapour recompression with live steam; MVR is mechanical vapour recompression with a fan or compressor. The per-tonne columns are *calculated* as the specific figure times the water removed in the evaporator.

| Option | Energy per kg water removed | Skim, kWh/t powder | Whole, kWh/t powder |
| --- | --- | ---: | ---: |
| Single effect, no recompression | 1.2–1.4 kg steam (1, p. 93) | 10.2–11.9 t steam | 7.5–8.7 t steam |
| TVR, 3 stages | 0.140 kWh total (1, Table 2.41, p. 94) | 1,192 | 870 |
| TVR, 5 stages | 0.084 kWh total (same) | 715 | 522 |
| TVR, 7 stages | 0.060 kWh total (same) | 511 | 373 |
| MVR | 0.010–0.015 kWh, electricity (1, pp. 94–95) | 85–128 | 62–93 |

- **The TVR figures are totals.** The table does not split steam from electricity, so the electricity of TVR units (pumps, vacuum) is **OPEN**. Read as heat only, 0.140 to 0.060 kWh/kg would equal about 0.21 to 0.09 kg of steam per kg of water (*calculated* with 2,345 kJ/kg).
- **A real plant can be worse.** A model of an industrial two-effect TVR unit gives 0.3 kg of steam, or 814 kJ, per kg of water before optimisation (5, section 3.3.1).
- **The two MVR figures differ.** The BREF table gives 0.015 and its text about 0.010 kWh/kg. MVR and TVR energy cannot be compared kWh for kWh, since one is electricity and the other mainly steam.
- **MVR alone may not reach 50%.** The BREF says it needs a steam-heated finisher (1, p. 95). One whey plant uses MVR from 6 to 35% solids and TVR from 35 to 60% (1, p. 386).

**Proposed reference: MVR to 35% solids, then a TVR finisher to 50%.** Taking the 35% split from the whey plant is **ASSUMED** for milk. For skim milk, MVR removes 7.69 t of water with 77–115 kWh of electricity. The finisher removes 0.82 t and needs about 115 kWh at the three-stage TVR figure (*calculated*). A multi-effect TVR unit stays as the comparison case.

## Dryer duty check

**Minimum heat.** The latent heat of water at 65 °C is 2,345 kJ/kg (7). Taking the concentrate as entering at 65 °C (**ASSUMED**), 920 kg of water needs 2.16 GJ, or 599 kWh, per tonne of skim powder. Whole milk powder needs 612 kWh for 940 kg. Superheating the vapour, heating the solids and binding of the last water are left out.

**Plant figure.** The dairy in (1, p. 370) reports, per tonne of powder, **2,053 kWh of heat** (7.4 GJ) and 316 kWh of electricity for its two-stage drying. That heat is **3.4 times the minimum**, or about 2,230 kWh per tonne of water if the dryer feed is 50% solids.

**Most of the difference can be the exhaust air.** The same source gives 45,000 m³/h of waste gas for a capacity of 1 t/h. With dry air of 1.293 kg/Nm³ and 1.01 kJ/(kg K), warmed from 15 °C to the 95 °C outlet (all **ASSUMED** for this plant):

| Reading of the gas volume | Air, t per t powder | Heat leaving with air, kWh | Plus evaporation, kWh | Share of 2,053 kWh |
| --- | ---: | ---: | ---: | ---: |
| At normal conditions | 58.2 | 1,306 | 1,905 | 93% |
| At 95 °C | 43.2 | 969 | 1,568 | 76% |

The rest would cover heater and wall losses, and is not resolved. Three cautions apply:

- The BREF calls its figures close to the theoretical need, at about 600 kWh per tonne of water. That would require 3.2–3.4 t of water per tonne of powder, or a feed near 22–23% solids. It does not fit the 50–60% given on the page before, unless the metered heat covers more than the dryer.
- A capacity of 1 t/h cannot make the stated 19,000 t/a, which needs at least 2.2 t/h over a full year. The capacity may refer to one dryer, or to something other than powder.
- The product is a mix of skim milk and whey powder, so the figure is not specific to either.

The plant value is therefore an **upper reference**, not a design value. A model should calculate dryer heat from air flow and temperatures. Exhaust heat recovery is the clearest saving to test.

**Cross-check on the whole plant.** For skim milk, the example dryer (heat and electricity) plus the evaporator gives 0.23 MWh per tonne of milk with MVR and 0.27 with seven-stage TVR (*calculated*). The EU indicative level for powder plants is 0.2–0.5 MWh per tonne of raw material (1, Table 17.8, p. 676). The result lies in the range, but preheating, cleaning and cooling are not in it.

## Losses, dust, water and cleaning

| Topic | Evidence | Consequence |
| --- | --- | --- |
| Milk losses | 0.60% and 0.64% (1, p. 353); 1990s World Bank data. Losses can reach 3–4% (same page) | Use as a low case; obtain a plant value |
| Dust to air, EU level | Below 2–10 mg/Nm³ for drying in dairies (1, Table 17.10, p. 678) | At 10 mg/Nm³ and 45,000 Nm³/t this is at most 0.45 kg/t powder (*calculated*) |
| Dust, measured | Skim milk dryers with bag filters: 0.7 and 2.6 mg/Nm³ (1, pp. 389–390). A dryer on infant and whole milk powder with a wet scrubber: 6.1 (1, p. 393). Oil-fired skim and buttermilk dryers: yearly average 21 (1, p. 391) | Bag filter as reference; cyclone only as a pre-stage |
| Evaporator condensate | Can serve the rinse step of cleaning, and the cleanest part boiler feed, subject to hygiene checks (1, p. 375) | 0.81 t per t of skim milk received (*calculated*). Quality and reused share are **OPEN** |
| Water use | 0.50–4.27 m³ per t of raw material for powder plants (1, Table 5.1, p. 351) | Condensate could cover a large part at the low end |
| Wastewater | 1.2–2.7 m³ per t of raw material, indicative level (1, Table 17.9, p. 677) | Organic load of the lost milk is **OPEN** |
| Cleaning | Evaporators are regularly cleaned in place, and the first flush holds recoverable solids. A whey plant sorts it by turbidity (1, pp. 385–386) | Dryer cleaning, caustic, acid and water per cycle, and run length, are **OPEN** |

**Dust explosion is a hazard of this process.** Spray dryers can form explosive mixtures of dust and air, and fire and explosion protection is required; carbon monoxide detection is one early warning (1, p. 370). **Not assessed here:** ignition and explosion data for each powder, venting, suppression and housekeeping. Whole milk and high-fat powders need their own test data.

## Variants

These are outlines for comparison, not designs.

| Powder | Feed to the plant | Feed to the dryer | Powder moisture | Main difference |
| --- | --- | --- | --- | --- |
| Butter powder (high fat) | Butter or cream with a protein and sugar carrier | 30% solids in one laboratory study with yak butter (8, Table 1); industrial value **OPEN** | 2.9–4.0% (8); a cream powder with 54% fat had 3.5% (6) | Carrier and homogenisation needed to hold the fat; sticky, fatty deposits |
| Sweet-cream buttermilk powder | 8.2% solids (9, citing earlier work) | Industrial value **OPEN**; reverse osmosis reached 21% (9, citing earlier work) | 2.97% (2e) | By-product of butter; the US definition requires at least 30% protein (10) |
| Sour buttermilk powder | 4.1% solids (9, Table 1) | 12.9% after reverse osmosis (9); 19.6% after nanofiltration (11) | 2.2% (9) | Acid and low in solids, so it costs far more drying heat |
| Milk protein concentrate powder | Skim milk, 9.3% solids (12) | **OPEN** for fresh retentate; 21.2% for a rewetted powder in a pilot study (13) | 2.3–3.6% (12) | Ultrafiltration replaces most evaporation; lactose-rich permeate is a co-product |
| Whey powder | 6.9% solids for sweet whey (2f) | About 60% (1, p. 346) | 3.2% (2g) | Lactose is crystallised first (1, p. 386); belongs to #750 |

**Low dryer-feed solids dominate the protein and buttermilk variants.** At 21% solids and 4% moisture, the dryer removes 3.6 t of water per tonne of powder, almost four times the skim case (*calculated*: 960 / 0.21 − 1,000). Their energy must not be copied from skim milk powder.

EU law has no "butter powder" class in the list read here. A dried milk product with 42% fat or more is a high-fat milk powder (3); a product with added carrier falls outside that definition.

## Interfaces

| Issue | Handover | Not done here |
| --- | --- | --- |
| [#760](https://github.com/ChemE-as-Code/process-library/issues/760) market milk and cream | Supplies standardised skim or whole milk at the gate, with solids and fat stated | Raw-milk reception, the cream split and its allocation |
| [#763](https://github.com/ChemE-as-Code/process-library/issues/763) infant formula | Can take skim milk powder or concentrate, and reuse the evaporator and dryer blocks | Recipe, wet or dry blending, hygiene class |
| [#750](https://github.com/ChemE-as-Code/process-library/issues/750) whey fractionation | Shares the evaporator and dryer blocks | Whey, whey protein and lactose powders |

In this library, `lci/open/coverage/candidates.yaml` lists raw cow milk, whole milk powder and whey protein as uncovered. A powder entry would therefore have no milk supplier yet. Its raw-milk burden stays **OPEN** until one exists.

## Open items

1. Concentrate solids, dryer air flow and air temperatures from one skim milk powder plant.
2. A dryer heat figure with a clear boundary, to replace the mixed-product record.
3. Steam and electricity of the TVR finisher, given separately.
4. Preheating temperature, holding time and heat recovery.
5. Position and pressure of the homogeniser for whole milk.
6. Current milk losses, cleaning chemicals, cycle length and condensate quality.
7. Dryer-feed solids for butter, sweet buttermilk and fresh protein retentate at industrial scale.
8. Ignition and explosion test data for each powder.
9. A raw-milk supplier activity and the skim and cream allocation (#760).

**Next deliverable: a block flow diagram with a stream table for skim milk powder** at 5 t/h, showing MVR, TVR finisher, dryer, fluid bed, bag filter, condensate and cleaning streams. It should include a dryer heat balance written from air flow and temperatures. Items 1 and 2 should come first; without them the dryer stays marked ASSUMED.

## Source register

All sources were accessed on 2026-12-28.

1. European Commission, Joint Research Centre, *BAT Reference Document for the Food, Drink and Milk Industries*, EUR 29978 EN, 2019, [doi:10.2760/243911](https://doi.org/10.2760/243911). Read as the Internet Archive copy of the EIPPCB file. Sections 2.3.2.2.4, 5.2.2, 5.2.7, 5.3, 5.4.2.8, 5.4.3.3, 5.4.4.6.3, 5.4.6.1 and 17.4. Reuse is free with acknowledgement under Decision 2011/833/EU, except for third-party parts. Table 2.41 and Table 5.2 name outside sources, so only single facts are restated.
2. US Department of Agriculture, [FoodData Central](https://fdc.nal.usda.gov/), SR Legacy records, read through its API: (a) 171269 skim milk, (b) 171265 whole milk with 3.25% fat, (c) 170877 nonfat dry milk, (d) 170876 dry whole milk, (e) 171274 dried buttermilk, (f) 171282 fluid sweet whey, (g) 171283 dried sweet whey. US government data. Food composition averages, not plant data.
3. Council Directive 2001/114/EC on preserved milk, [consolidated text of 18 November 2013](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02001L0114-20131118), Annex I, point 2. Read as an Internet Archive copy; later amendments not checked. EU law, reusable under Decision 2011/833/EU.
4. Grundfos, [Arla Westbury case](https://www.grundfos.com/content/dam/global/page-assets/about-us/cases/documents/case-Arla-Westbury-en-gb-master.pdf#page=2), 2022, p. 2. Read as an Internet Archive copy. Supplier marketing, all rights reserved: used only to confirm that the site makes both products.
5. A. Tsochatzidi, A. L. Arvanitidis and M. C. Georgiadis, [Processes 2024, 12, 209](https://doi.org/10.3390/pr12010209), CC BY 4.0. Sections 3.3 and 3.3.1. Model results, not plant measurements.
6. Khademi et al., [Food Science & Nutrition, 2024](https://doi.org/10.1002/fsn3.4248), CC BY 4.0. Introduction and section 3.1. Laboratory cream powder.
7. Latent heat of water from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` 1.5.2 (MIT) as T × (vapour minus liquid entropy) at saturation: 338.15 K × 6.936 kJ/(kg K).
8. Agyare et al., [Scientific Reports, 2022](https://doi.org/10.1038/s41598-022-22629-8), CC BY 4.0. Table 1 and the powder property table. Laboratory yak butter powder with caseinate, lactose or maltodextrin.
9. Manik et al., [Membranes 2023, 13, 799](https://doi.org/10.3390/membranes13090799), CC BY 4.0. Table 1 and sections 3.1 and 3.2. The sweet-buttermilk values are quoted there from Govindasamy-Lucey et al., not read here.
10. US Code of Federal Regulations, [7 CFR part 58](https://www.ecfr.gov/current/title-7/part-58), definition of dry buttermilk. Public domain.
11. Manik et al., [Frontiers in Nutrition, 2026](https://doi.org/10.3389/fnut.2026.1790618), CC BY. Abstract.
12. Dileep, Meletharayil and Amamcharla, [Foods 2024, 13, 3832](https://doi.org/10.3390/foods13233832), CC BY 4.0. Results and Table 1. Pilot dryer.
13. Maidannyk et al., [Foods 2022, 11, 292](https://doi.org/10.3390/foods11030292), CC BY 4.0. Methods. Pilot dryer.

**Not used for values:** [Ullmann's chapter](https://doi.org/10.1002/14356007.a16_589.pub3) named in #762 (all rights reserved, not read) and Agribalyse (named in #762 as a lead only). An open data paper on semi-industrial infant formula, [Data in Brief, 2025, 111892](https://doi.org/10.1016/j.dib.2025.111892), CC BY, is a lead for #763; its data files were not opened.

**Library records**: the files named above, as of this brief. Data under CC BY 4.0.
