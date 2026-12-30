# Carbon: prebaked anodes for aluminium smelting

**Unreviewed discovery brief for [#889](https://github.com/ChemE-as-Code/process-library/issues/889) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Library priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Recommended first model:** a stand-alone plant that turns purchased calcined petroleum coke, coal-tar pitch and returned anode butts into baked anode blocks, sold without rods.

Main findings:

1. **The route is industrial and the product is traded.** China made 23.1 Mt of prebaked anodes in 2024 and exported 2.17 Mt [6].
2. **One plant recipe closes.** 1,052.4 kg of green anode gives 1,000 kg of baked anode and 52.4 kg of loss [1]. The loss may itself have been found by difference, so this is not an independent check. The BREF's pitch loss leaves a residual of −9.8 kg.
3. **Direct CO₂ is about 441 kg/t** (*calculated*): 215 from fuel, 173 from pitch volatiles and 52 from packing coke. The plant reported 433 kg/t for 2017.
4. **Butts must be counted once.** `aluminium-1` buys anodes net of butts, but this plant sells them gross.
5. **Both main feeds lack a process.** The library has no coke calciner and no pitch distillation.

## What the title "Carbon" covers

The encyclopedia chapters were not opened for this brief. The table places them by title, and chapter 5 also by the scope note in #889.

| Record named in #889 | Place in the library |
| --- | --- |
| Ullmann, Carbon; Carbon, 1. General; Kirk-Othmer, Carbon | Umbrella titles, no single product. No entry proposed |
| Ullmann, Carbon, 4. Industrial Carbons | **Selected here:** prebaked anode. Other baked and graphitised shapes are left for separate work |
| Ullmann, Carbon, 5. Activated Carbon; Kirk-Othmer, Carbon, Activated | Covered by `activated-carbon-1` (coal, steam activation). Other activation routes are variants of that entry |
| Ullmann, Carbon, 6. Carbon Black | Covered by `carbon-black-1`. The PBL report linked in #889 is about this product [12] |
| Ullmann, Carbon, 7. Fullerenes and Carbon Nanomaterials | Left for separate work |

## Product and boundary

**Functional unit:** 1 t of baked anode blocks, unrodded, at the plant gate.

**Grade:** the high-purity export grade assessed by Shanghai Metals Market: conforming to the Chinese standard YS/T 285-2022, at most 2% sulfur and at most 150 ppm vanadium, FOB China [7]. The standard itself was not read, so its limits for density, strength, resistivity and reactivity are **OPEN**. Block size is set by the customer's cell.

| Step | In or out | Reason |
| --- | --- | --- |
| Coke receipt, crushing, sizing, preheating | In | |
| Butt crushing | In | The Vlissingen plant receives butts already cleaned of bath [1, p. 27–28] |
| Pitch storage, mixing, forming, cooling | In | |
| Baking, packing coke, fume treatment | In | |
| **Coke calcining** | **Out** | A separate kiln process, #1106. Coke enters calcined |
| Coal-tar distillation to pitch | Out | No library process |
| Butt cleaning and bath recovery | Out | At the smelter |
| **Rodding** | **Out** | Done in the smelter's rodding plant [2, p. 382] |
| **Graphitisation** | **Out** | Not a step of the anode route. It belongs to graphite electrodes [2, p. 965] |

**Outlet:** the aluminium smelter. Spent butts come back as a feed.

**Reference size:** 333,523 t/a, the 2017 sales of Aluchemie in Rotterdam [1, Fig. 7, p. 13]. The size, the recipe (from a 2012 company report quoted in [1]) and the gas use therefore describe one plant, though not one year.

## Routes and demonstrated scale

| Route or product | Demonstrated scale | Decision |
| --- | --- | --- |
| **Prebaked anode, stand-alone plant** | Aluchemie: 333,523 t sold in 2017, permit 375,000 t/a. Century, Vlissingen: 144,585 t sold in 2017 [1, p. 13 and 15] | **Selected.** Best open data, and a real sale |
| Prebaked anode, plant at the smelter | Emirates Global Aluminium, Al Taweelah: two captive carbon plants for a 1.35 Mt/a aluminium smelter [5, p. 447]. Anode tonnage **OPEN** | Variant. Same steps; fumes usually go to an alumina scrubber [2, p. 381] |
| Søderberg paste, baked in the cell | About 5% of world aluminium in 2019 [8, section 2.8]. Paste tonnage **OPEN** | Not selected. The product is paste, and baking moves to the smelter |
| Baked carbon electrode for arc furnaces | 15,000 t in Europe in 2012, all in Poland [2, Table 1.29, p. 45] | Variant for `silicon-metal-1`. Up to 40% pitch [2, p. 380] and slower heating |
| Graphite electrode | 289,000 t in Europe in 2012 [2, Table 1.29] | Separate entry. Graphitising needs 9–20 GJ/t [2, p. 968] |
| Cathode blocks; speciality graphite | 98,000 t and 57,700 t in Europe in 2012 [2, Table 1.29] | Separate entries |
| Carbon nanotubes, fluidised bed | LG Chem: a 500 t/a plant from 2017 and a 1,200 t/a plant by 2023 [9] | Separate entry |
| Fullerenes | **OPEN** | Separate entry |

**The Rotterdam plant is a data source, not a current producer.** In February 2021 its owners announced their intention to close it by the end of that year. It then made 216,000 t/a on three of seven furnaces [10]. Its status today was not checked. Its 2012 capacity in the BREF, 565,000 t/a [2, p. 45], is far above its later output.

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `aluminium-1` | **Main user.** Buys 430 kg of net anode per t of tapped metal and reports the anode plant as a gap |
| `silicon-metal-1` | Uses 100 kg of carbon electrode per t. That is a different product; do not link it to this one |
| `delayed-coking-1` | Makes fuel-grade **green** coke. It needs calcining, and its fitness for anodes is **OPEN** |
| `coke-oven-1` | Makes crude coal tar, 36.7 kg per t of coke. Tar distillation is missing |
| `prebaked-anode-from-coke-and-pitch` | Open estimate, compared below. It would be replaced by a finished entry |
| `carbon-electrode-baked-coke-pitch` | Open estimate for electrodes. This brief gives no reason to change its yield; the BREF puts baking at up to 11 GJ/t [2, p. 968], against 6 GJ/t ASSUMED there |

**Pitch supply is thin.** At a pitch yield of about 50% of the tar [4, p. 822], 155.5 kg of pitch needs 311 kg of tar, the by-product of about 8.5 t of coke from `coke-oven-1` (*calculated*).

**The open anode estimate** has a different scope: it includes calcining and leaves out butts and packing coke.

| Per kg of anode | Open estimate (ASSUMED) | Plant data [1, Table 3] |
| --- | ---: | ---: |
| Pitch, kg | 0.20 | 0.156 |
| Butts, kg | none | 0.141 |
| Fuel, MJ | 3.0 | 3.83 |
| Electricity, kWh | 0.05 | 0.131 |

## Process steps

1. **Prepare the solids.** Crush and size the coke and butts, and preheat them to about 160 °C [1, p. 25].
2. **Mix.** Add hot liquid pitch from heated, vented tanks.
3. **Form.** Shape green blocks in a vibrating compactor, then cool them.
4. **Bake.** Stack the blocks in the pits of a ring furnace and cover them with packing coke. The gas burners move from section to section while the blocks stay in place. Rotterdam bakes for 13–15 days at a flue wall temperature of 1,190–1,200 °C [1, Fig. 13]. The BREF gives 14–21 days and 1,100 °C [2, p. 381].
5. **Clean the fume.** Both Dutch plants use regenerative thermal oxidisers. Rotterdam adds dry scrubbers, Vlissingen a caustic wet scrubber [1, p. 30–31].
6. **Unload, inspect and ship.** Packing coke is reused, and part of it burns.

During baking, pitch turns partly into coke that binds the block. The rest leaves as volatiles, and more than 95% of the volatile hydrocarbons burn inside the furnace [2, p. 395].

## Screening mass balance

**Basis:** 1,000 kg of baked anode, Aluchemie recipe [1, Table 3, p. 25–26].

| Stream | kg | Source |
| --- | ---: | --- |
| Calcined petroleum coke | 755.7 | [1] |
| Anode butts | 141.2 | [1] |
| Coal-tar pitch | 155.5 | [1] |
| **Green anode** | **1,052.4** | 755.7 + 141.2 + 155.5 |
| Baked anode | 1,000.0 | Basis |
| Baking loss | 52.4 | [1] |
| **Residual** | **0.0** | 1,052.4 − 1,000.0 − 52.4 |

The loss is 5.0% of the green anode and 33.7% of the pitch (*calculated*). All of it is booked as pitch volatiles.

**Packing coke is separate.** It never enters the block. The furnace burns 12–18 kg/t [2, p. 393]; 15 kg/t is used here. The balance assumes no burn-off of the block itself, which is **ASSUMED**. Combustion air and flue gas are left out; the air rate is **OPEN**.

### How firm is the loss?

The zero residual may only show that the source found the loss by difference. Independent figures for the pitch loss test it, with the same 1,052.4 kg of green anode:

| Pitch lost in baking | Basis | Loss, kg | Baked anode, kg | Residual against 1,000 kg |
| --- | --- | ---: | ---: | ---: |
| 33.7% | Plant [1] | 52.4 | 1,000.0 | 0.0 |
| 40% | BREF [2, p. 395] | 62.2 | 990.2 | −9.8 |
| 41.2% | Laboratory coking value of 58.8% [11, Table 3] | 64.1 | 988.3 | −11.7 |
| 50% | Assumption of a Quebec study [4, p. 823] | 77.8 | 974.7 | −25.3 |

**Use the plant value, with 40% as the sensitivity case.** At 40% the plant needs about 1% more green anode.

The other recipes confirm that published figures do not always close. Century lists 1,021.1 kg of feeds and a loss of about 50 kg [1], which leaves about −29 kg. The European average lists 1,016 kg of feeds, which implies a loss of 16 kg, the low end of its own 16–76 kg range [1].

### Carbon: feed and fuel kept apart

The feed assays are industry defaults, not plant data. Coke has 1.9% S and 0.2% ash; pitch has 0.6% S, 0.2% ash and 3.3% H; baked anodes have 0.4% ash; packing coke has 2% S and 2.5% ash [3, p. 25–29]. Butts and anode sulfur are taken as 2%, close to the 2.01% of `aluminium-1`. Carbon is the remainder, **ASSUMED**.

| **Feed carbon** | kg | Carbon share | kg C |
| --- | ---: | ---: | ---: |
| Coke | 755.7 | 97.9% | 739.8 |
| Butts | 141.2 | 97.6% | 137.8 |
| Pitch | 155.5 | 95.9% | 149.1 |
| **In** | | | **1,026.8** |
| Baked anode | 1,000.0 | 97.6% | 976.0 |
| Pitch volatiles: 52.4 less 5.1 kg of hydrogen | 52.4 | 90.2% | 47.3 |
| **Out** | | | **1,023.3** |
| **Residual** | | | **3.5 kg (0.3%)** |

The 3.5 kg comes from the defaults. They put more sulfur and ash into the anode (24.0 kg) than the feeds bring (20.5 kg).

| **Direct CO₂** | Calculation | kg CO₂/t | Kind |
| --- | --- | ---: | --- |
| Pitch volatiles | 47.3 kg C × 3.664 | 173 | Feed carbon |
| Packing coke | 15 × 95.5% = 14.3 kg C × 3.664 | 52 | Consumable carbon |
| Natural gas | 121.3 Nm³ × 31.65 MJ/Nm³ ÷ 1,000 MJ/GJ × 56.1 kg CO₂/GJ | 215 | Fuel carbon (58.8 kg C) |
| **Total** | | **441** | |

- **3.664 kg CO₂ per kg C** is *calculated*, the molar mass of CO₂ over that of carbon: (12.011 + 2 × 15.999) / 12.011 = 44.009 / 12.011 = 3.664. The atomic weights are the C and O rows of [14]. It assumes complete oxidation to CO₂. The aluminium industry protocol uses the rounded ratio 44/12 = 3.667 [3, p. 24–31 of the PDF file].
- **31.65 MJ/Nm³** is the net calorific value of natural gas used in [1, section 2.3.3, p. 35, with footnote 26; again in footnote 32, p. 40]. The report applies it to Dutch aluminium cast houses. Its use for the anode plant is ours, but it reproduces the report's own 3.83 GJ for 121.3 Nm³ to within 0.3% [1, Table 3, p. 26].
- **56.1 kg CO₂/GJ**, on the same net basis, is in [1, footnote 32, p. 40], which cites the Dutch Emissions Authority (2014, p. 98; not opened). It equals the IPCC default of 56,100 kg CO₂/TJ for natural gas in manufacturing industries [15, Table 2.3, p. 2.18]. The gas actually burned in Rotterdam may differ.
- **Check:** Rotterdam reported 144,368 t of CO₂ for 333,523 t of anodes in 2017, or 433 kg/t. Vlissingen reported 450 kg/t [1]. The calculated total is 2% above the first figure, but its gas use comes from the 2012 report, for which [1] quotes 540 kg/t.
- **Assumption:** all volatiles burn to CO₂. The slip as CO, tar and hydrocarbons is small in mass but matters for toxicity.
- **All of this carbon is fossil.** The 976.0 kg of carbon in the gross anode is not emitted here, and the smelter does not emit all of it either: part comes back in the butts.

**Where the gross anode carbon goes** (*calculated*, per t of gross anode). Butts are about 20% of the original anode [2, p. 382]. They are taken at the anode's 97.6% carbon, **ASSUMED**; the butt assay is **OPEN**.

| Anode carbon at the smelter | Calculation | kg C |
| --- | --- | ---: |
| Gross anode delivered | 1,000 kg × 97.6% | 976.0 |
| Returned in butts | 200 kg × 97.6% | 195.2 |
| **Net, consumed in the cells** | 976.0 − 195.2 | **780.8** |

Only the net 780.8 kg can leave the smelter as carbon emissions. That is at most 2,861 kg of CO₂ (780.8 × 3.664), if none leaves as dust or other solids. These emissions belong to the smelter's inventory, not to this plant's 441 kg. Of the returned carbon, the Rotterdam recipe takes 137.8 kg back into new anodes. The other 57.4 kg, in 58.8 kg of butts, needs another outlet, which is **OPEN**; see the next section.

### Butts and the link to `aluminium-1`

Butts are about 20% of the original anode [2, p. 382]. For `aluminium-1`, with 430 kg of net use per t of metal (*calculated*):

- gross anode: 430 / 0.80 = 537.5 kg;
- returned butts: 107.5 kg, or 200 kg per t of anode.

A survey average for world smelters is 500 kg gross [8]. The reference recipe takes back only 141.2 kg of butts per t of anode, so 58.8 kg would be left over. Vlissingen uses 247.4 kg [1], more than the loop returns. The recipe must match the smelter.

**Proposed rule:** sell gross anodes and return butts as a separate stream in a closed loop. Linking the present net demand of 0.43 kg/kg straight to a gross anode dataset would undercount production by 20%.

## Energy

| Quantity per t of anode | Value | Source |
| --- | ---: | --- |
| Natural gas, whole plant, Rotterdam | 121.3 Nm³, 3.83 GJ | [1, Table 3] |
| Natural gas, whole plant, Vlissingen | 110.7 Nm³, 3.50 GJ | [1, Table 3] |
| Fuel, European reference range | 2.0–2.4 GJ | [2, p. 393] |
| Electricity, Rotterdam | 131 kWh | [1, Table 3] |
| Electricity, Vlissingen | 145 kWh | [1, Table 3] |

Use the plant values; the BREF range appears to cover baking only. Volatiles supply about 25–30% of the heat entering a typical baking furnace, packing coke 7–12% and gas 30–35% [1, Table 4, p. 29]. The first two are not extra fuel: their CO₂ is already counted above.

## Emissions

| Emission | Per t of anode | Status |
| --- | --- | --- |
| CO₂ | 441 kg | *Calculated* above |
| SO₂ | 0.1–6.0 kg [2, Table 4.8, p. 395]; Rotterdam permit 1,100 t/a, or 2.93 kg [1, p. 31] | The Dutch plant averaged 250 mg/Nm³ after its oxidiser [2, Table 4.41, p. 441]. At 5,500 m³ of fume per t, typical of a modern open furnace [2, p. 436], that is about 1.4 kg (*calculated*, volume **ASSUMED** at normal conditions). Metered kg/t **OPEN** |
| Fluorides | 0.01–0.1 kg [2, Table 4.8]; 0.01 kg in Rotterdam [1, Table 3] | Come from bath left on the butts |
| Benzo(a)pyrene | 0.0015–3.0 g [2, Table 4.8] | A range of 2,000 to 1, so no midpoint is used |
| Total PAH | 0.5 g from baking and 3.4 g from mixing, quoted second-hand from an industry survey [4, p. 813] | Original value and PAH list **OPEN** |
| NOₓ; dust | 0.1–0.4 kg; 0.01–1.0 kg [2, Table 4.8] | Ranges only |
| CO | **OPEN** | |

EU limits for baking at a stand-alone plant: BaP 0.001–0.01, HF at most 3 and dust 2–5 mg/Nm³ [13, Table 9]. That table sets no SO₂ limit.

**Sulfur does not close yet.** The feeds bring 18.1 kg of sulfur per t with the default assays. If 2.93 kg of SO₂ leaves, taking 1.5 kg of sulfur with it, the anode holds 1.66% (*calculated*, leaving out sulfur from packing coke). That meets the 2% grade, and it is near the 1.5% yearly average that a stand-alone Dutch plant reported for 2011–2013 [2, p. 441]. `aluminium-1` assumes 2.01%, which would need coke with about 2.4% sulfur.

**Vanadium may limit the feed.** Three cokes used at Al Taweelah hold 240, 50 and 190 ppm [5, Table 2]. Two of the three exceed the 150 ppm set for the product, so blending is likely.

## Upstream calcining, for orientation

Calcining is outside, but it is large. The Quebec study uses 1,033.2 kg of green coke for 728.8 kg of calcined coke, with 10% moisture and 10% volatiles in the green coke [4, p. 812 and 825]. At that ratio, 770.7 kg of calcined coke (recipe plus packing) needs about 1,093 kg of green coke (*calculated*). The open estimate assumes a yield of 0.85; the study's figures give 0.71 on wet coke or 0.78 on dry coke. The issue for #1106 should settle this.

## Hazards

A hazard review is **not assessed**. Points for it:

- **Pitch fume** contains PAH, including benzo(a)pyrene. Exposure arises at pitch storage, mixing and baking.
- **Hot pitch** is stored and pumped molten.
- **Volatiles** burn in the furnace and flues. Poor combustion leaves tar in the ducts; the fire risk needs study.
- **Coke dust** is fine and abrasive. Its explosibility is **OPEN**.

## Open questions

**These block a Tier 1 entry**

1. How are butts counted between this plant and `aluminium-1`: gross with a return loop, or net?
2. What inventory stands for calcined coke (#1106) and for coal-tar pitch? Today only green coke and hard coal stand in.
3. What is the measured sulfur in coke, pitch, butts and anode for one plant and one year?
4. Which SO₂, PAH and CO values represent an operating plant, not a permit or a wide range?

**These also block a Tier 2 entry**

5. What are the measured green and baked weights, and is the loss measured or found by difference?
6. How much air enters the furnace, and what is the flue gas flow and composition?
7. How do gas and electricity split between paste plant, baking and fume treatment?
8. What are the YS/T 285-2022 limits, or the guaranteed specification of a named seller?
9. What are the rates of green and baked scrap, and are they recycled?
10. What reagent does the dry scrubber use, and what waste does it leave?

**Next deliverable:** a block flow diagram with a carbon, sulfur and ash balance for one plant and one year. Settle questions 1 to 3 first.

## Source register

All sources below were opened on 29 December 2026. Facts are restated in our own words. No text, table or figure is copied. No value was taken from a licensed database.

| No. | Source | Used for | Access and licence |
| --- | --- | --- | --- |
| 1 | [Kortes and van Dril, Decarbonisation options for the Dutch aluminium industry, PBL and ECN part of TNO (2019)](https://pbl.nl/downloads/pbl-2019-decarbonisation-options-for-the-dutch-aluminium-industry-3479pdf) | Recipes, energy, CO₂, plant output, heating value and CO₂ factor of natural gas | Free. Parts may be reproduced if the source is stated. It cites company reports that we did not open |
| 2 | [Cusano et al., BREF for the Non-Ferrous Metals Industries, EUR 28648 EN (2017)](https://doi.org/10.2760/8224) | Steps, pitch loss, packing coke, emissions, European output. Printed page numbers | Free. Reproduction authorised with acknowledgement; third-party tables inside keep their own rights |
| 3 | [International Aluminium Institute, Aluminium Sector Greenhouse Gas Protocol (2006)](https://ghgprotocol.org/sites/default/files/aluminium_1.pdf) | Default assays, calculation method, 44/12 ratio | Free, no open licence found; facts only |
| 4 | [Osei et al., Cradle-to-gate LCA of prebaked anode production, ICSOBA (2024)](https://doi.org/10.71659/icsoba2024-el004) | Alternative pitch loss, calcining, tar yield, PAH. Its background data come from ecoinvent; none of those or its impact results are used | Free, no open licence found; facts only |
| 5 | [Khaji and Al Qassemi, Role of anode manufacturing processes in net carbon consumption, ICSOBA (2015)](https://icsoba.org/assets/files/publications/2015/Papers/CB05%20-%20Role%20of%20anode%20manufacturing%20processes%20in%20net%20carbon%20consumption.pdf) | Captive plant, coke assays | Free, no open licence found; facts only |
| 6 | [Lang et al., Development of China's anode industry in 2024, ICSOBA (2025)](https://doi.org/10.71659/icsoba2025-kn006) | Chinese output and exports. The authors work for an anode maker | Free, no open licence found; facts only |
| 7 | [Shanghai Metals Market, prebaked anode methodology, assessment SMM-AL-PA-005](https://www.metal.com/methodology/scrap-metals/smm_aluminum_price/pa) | Grade | Web page, all rights reserved; facts only |
| 8 | [International Aluminium Institute, 2019 life cycle inventory report (2022)](https://international-aluminium.org/wp-content/uploads/2022/11/LCA-Report-2019-final-1.docx) | Søderberg share, gross anode use | Free, no open licence found; facts only |
| 9 | [LG Chem news release, 31 May 2023](https://www.lgcorp.com/media/release/26344) | Nanotube plant sizes | Company page, all rights reserved; facts only |
| 10 | [Rio Tinto, intention to close Aluchemie (2021)](https://www.riotinto.com/en/news/releases/2021/rio-tinto-and-hydro-announce-intention-to-close-aluchemie-anode-plant) | Status and later output of the reference plant | Company page, all rights reserved; facts only |
| 11 | [Metals 7, 98 (2017)](https://www.mdpi.com/2075-4701/7/3/98) | Pitch coking value | Open access, CC BY 4.0 |
| 12 | [PBL and TNO, Decarbonisation options for the Dutch carbon black industry (2020)](https://www.pbl.nl/sites/default/files/downloads/pbl-2020-decarbonistation-options-for-the-dutch-carbon-black-industry_3884_0.pdf#page=4) | Scope check of the link in #889 | Free; no value used |
| 13 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), read in the [INERIS copy](https://aida.ineris.fr/sites/aida/files/documents-bref/NFM_BATC_CELEX_32016D1032_EN_TXT_Corr.pdf) | Emission limits, BAT 61 | EU legal text, free; facts only |
| 14 | [IUPAC Commission on Isotopic Abundances and Atomic Weights, Abridged Standard Atomic Weights 2024](https://ciaaw.org/abridged-atomic-weights.htm) | Atomic weights of C and O | Web page, no open licence found; facts only |
| 15 | [IPCC, 2006 Guidelines for National Greenhouse Gas Inventories, Volume 2, Chapter 2, Stationary Combustion](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf), read in the [web archive copy](https://web.archive.org/web/2023/https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf) | Check of the CO₂ factor of natural gas | Free. The reuse terms could not be read (the page blocks automated access); one factor used, no table copied |
