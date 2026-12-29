# Ceramic colorants: praseodymium zircon yellow by calcination

**First model proposed for [#901](https://github.com/ChemE-as-Code/process-library/issues/901)** (parent tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3): **a yellow glaze pigment made batchwise from zirconia, silica and praseodymium oxide.** The oxides are calcined with sodium fluoride and sodium chloride, then milled, washed and dried.

This is an unreviewed brief. Its maturity is not assessed, and no process ID is reserved. Numbers in brackets such as [1] point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here. **OPEN** marks a value still to be found.

What the evidence supports:

- **Recipe: usable.** A US patent gives a complete oxide batch by weight [1, col. 4, table, composition K].
- **Yield: borrowed.** The only product mass found belongs to another route, which starts from zircon sand [2, col. 4, ll. 5–9].
- **Energy: one plant average for a wider pigment class.** The heat that the solids need is only about 3% of the heat that plant reports (*calculated* below).
- **Fate of fluoride and chloride: OPEN.** The balance gives limits, not a split between off-gas and wash water.

## Product choice

| Pigment | Evidence found | Decision |
| --- | --- | --- |
| **Praseodymium zircon yellow** | Oxide recipe [1], a 185 kg batch with all charges by another route [2], and an industry registration band above 1,000 t/a [9] | **Reference case** |
| Vanadium zircon blue | A 2026 laboratory study with a recipe and phase analysis [5] | **Variant A.** Same equipment, but vanadium enters the waste water [4, p. 149] |
| Cobalt aluminate blue | Industrial calcination at 1200 °C for 4 h [6, §2]; rotary kiln at about 1,100 °C for 20 min in a patent [7, col. 2, ll. 46–49] | **Variant B.** No product mass was found, and it needs cobalt |

Only this evidence was compared; no market study was made. World use of spinel and zircon pigments together was about 20,000 t in 2002 [4, p. 142]. The praseodymium yellow share is **OPEN**.

### Reference grade

| Item | Value | Status |
| --- | --- | --- |
| Name | Zirconium praseodymium yellow zircon, C.I. Pigment Yellow 159, C.I. 77997 | [9] |
| CAS and EC number | 68187-15-5; 269-075-7 | [9] |
| Formula | (Zr,Pr)SiO4 [4, p. 140] | How praseodymium sits in the solid is **OPEN** |
| Praseodymium content | 3.1 wt% as Pr6O11 | *Calculated* from recipe K: 3 / 97 |
| Particle size | Average 4.5 µm | One commercial stain measured in [3, col. 4, table 1]; used here as the target |
| Alternative size | Median 6–7 µm, called suitable for tiles | [3, col. 3, ll. 14–16] |
| Colour, soluble salts, moisture | **OPEN** | Take from a supplier's specification |

**Inkjet grade is a separate product.** It needs further fine milling in a carrier liquid. The paper linked in the issue describes colorants micronised in a **pilot plant** [10]. Only its bibliographic record could be read, so it counts as pilot evidence by its title and gives no numbers here. One study notes that zircon blue loses much of its colour strength when micronised [5, §3.3]. Whether the yellow does too is **OPEN**.

## Route choice

| Route | Feed and conditions | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Solid-state calcination of oxides** | ZrO2, SiO2, Pr6O11, NaF and NaCl at 835 °C [1, col. 4, table, K] | **Industrial for the pigment class:** rotary, tunnel and chamber kilns are named [4, p. 159]. Plant H makes this class in intermittent kilns [4, p. 165]. Output of a named zircon yellow plant: **OPEN** | **Reference** |
| Zircon sand opened with soda ash, then acid, then calcination | Sand and Na2CO3 at 1000 °C for 0.5 h; water, Pr6O11, NaF and 96% H2SO4; then 3 h to 1,100 °C [2, col. 3, l. 53 to col. 4, l. 5] | **About 185 kg per batch**, in a gas-fired rotary furnace [2, col. 3, l. 57; col. 4, l. 8]. Commercial use: **OPEN** | Alternative. Cheap feed, but much more salt (see below) |
| Plasma-dissociated zircon, then calcination | Zircon above 1800 °C in a plasma, then Pr6O11, NaF and (NH4)2SO4 at 1050 °C for 2 h [3, col. 2, ll. 23–28; col. 3, ll. 32–39] | **Batches stated in moles**, with a comparison against a commercial stain [3, col. 3, ll. 22–39]. Plant scale: **OPEN** | Not selected |
| Burning the mixed chlorides in oxygen | ZrCl4, SiCl4 and PrCl3 at 1100 °C [8, col. 4, ll. 46–50] | **None shown.** The example says what "would be" fed and made [8, col. 4, ll. 46–54] | Not selected |

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry, milled pigment, packed, at the plant gate | Choice |
| Capacity | 500 t/a over 8,000 h/a, or 62.5 kg/h | **ASSUMED** |
| Feeds | Bought-in monoclinic zirconia, fine quartz, Pr6O11, NaF and NaCl, all dry and pure | **ASSUMED** purity; real zirconia contains hafnium |
| Geography | Europe | **ASSUMED** |
| Outlet | Bagged pigment powder; glaze mixing and firing are outside | Choice |

**Inside:** weighing, mixing, calcination, milling, washing, drying, packing, off-gas cleaning and waste-water treatment. **Outside:** making zirconia and praseodymium oxide, sagger production, packaging material, transport, ink making and final disposal.

## Process steps

The sequence follows the general description of this pigment class [4, p. 159 and figure 6.8, p. 160]. Recipe-specific details are cited one by one.

1. **Weigh and mix.** The patent hammer-mills the dry batch through a fine screen [1, col. 2, example II]. Mixing time and feed particle size are **OPEN**.
2. **Calcine** in covered saggers (ceramic boxes) in a chamber kiln.
    - **Temperature: 835 °C** for recipe K [1, col. 4, table]. The patent calls 825–950 °C the best range [1, col. 1, ll. 63–64].
    - **Time: OPEN for this recipe.** Other sources report 0.5–3 h at 820–980 °C for a chloride and fluoride batch [8, col. 1, ll. 50–60, citing DE 2642143, not read here] and 3 h at 1000 °C for the vanadium pigment [5, §2.1].
    - **Mineraliser: 2.9% NaF and 3.8% NaCl** of the batch (*calculated* from K: 3 and 4 parts in 104). It lowers the temperature at which zircon forms. Without any mineralising effect the oxides need more than 1400 °C [5, §3.1].
3. **Mill** the clinker wet. Mill type, time and power are **OPEN**.
4. **Wash** out soluble salts and filter. The number of washes and the end point are **OPEN**.
5. **Dry**, break up lumps and check the shade.
6. **Pack** under dust extraction.

The recipe patent only hammer-mills its calcine and does not mention washing [1, col. 2, example II]. Washing is in the reference case because the general scheme for the class has it [4, p. 160] and because both other yellow recipes wash the calcine [2, col. 4, ll. 5–7; 3, col. 3, ll. 40–42].

## Reaction and conversion

ZrO2 + SiO2 → ZrSiO4. The sum has no gas on either side, so the main reaction does not change the mass of the solids. Praseodymium oxide is treated as staying in the solid as Pr6O11 (**ASSUMED**).

Recipe K holds 1.009 mol SiO2 per mol ZrO2 and 0.034 mol Pr per mol ZrO2 (*calculated*).

**Conversion is ASSUMED at 95%.** It lies between two laboratory results for the *vanadium* pigment with 5% NaF and 3% NaCl after 3 h at 1000 °C: 93.3% zircon after stepwise firing and 97.3% after direct firing [5, §3.2]. Those are zircon shares of the powder and semiquantitative, not conversions of a yellow batch. In the same study direct firing at 850 °C gave only 7% zircon [5, §3.2]. **So 835 °C may be too low for a full reaction**, and a trial must settle time and temperature together.

## Mass balance

**Basis: 1,000 kg of dry pigment, recipe K, 96.35% retention of the pigment oxides.**

- **Recipe K**, parts by weight: 63 ZrO2, 31 SiO2, 3 Pr6O11, 3 NaF and 4 NaCl, together 104, of which 97 are pigment oxides [1, col. 4, table].
- **Retention:** 185 kg pigment / (183 kg ZrSiO4 + 9 kg Pr6O11) = 0.9635 (*calculated* from [2, col. 3, l. 53 to col. 4, l. 8]). Using it for the oxide route is **ASSUMED**.
- **Oxide feed:** 1,000 / 0.9635 = 1,037.8 kg. Each feed is its parts × 1,037.8 / 97.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| ZrO2 | 674.1 | Pigment | 1,000.0 |
| SiO2 | 331.7 | Solids lost as dust and in waste water | 40.0 |
| Pr6O11 | 32.1 | NaF, all forms | 32.1 |
| NaF | 32.1 | NaCl, all forms | 42.8 |
| NaCl | 42.8 | | |
| **Total** | **1,112.7** | **Total** | **1,114.9** |

**Closure residual: −2.2 kg/t, or −0.2% of the feed.** The solids loss in the table is not fitted. It is the average dried solid waste that the BREF gives for this whole pigment class [4, p. 171]. The assumed retention alone would give 37.8 kg/t. The agreement is only a plausibility check: the BREF figure covers many pigments and comes from waste-water treatment, so it can include precipitated salts. Water, air and fuel are not in this table.

**The pigment at 95% conversion** (*calculated*, losses taken in proportion): 917.9 kg zircon, 32.5 kg unreacted ZrO2, 18.7 kg unreacted SiO2 and 30.9 kg Pr6O11. Between 93.3 and 97.3% conversion the unreacted ZrO2 runs from 43.5 to 17.5 kg.

### Where the mineraliser goes

The split between kiln gas and wash water is **OPEN**. Two limits per tonne of pigment (*calculated*):

| Limit | Off-gas | Wash water or solid |
| --- | --- | --- |
| Nothing leaves the kiln charge | 0 | 32.1 kg NaF and 42.8 kg NaCl, holding 14.5 kg F and 26.0 kg Cl |
| All halide reacts with water vapour | 15.3 kg HF and 26.7 kg HCl | 46.4 kg Na2O equivalent, as sodium silicate or in the pigment |

The second limit takes up 13.5 kg of water: 74.9 + 13.5 = 15.3 + 26.7 + 46.4 = 88.4 kg. Evaporation of the salts themselves, SiF4 and fluoride kept in the zircon are other possible paths and are not quantified. A covered sagger limits contact with kiln gas, so the real split depends on the sagger.

At the second limit, lime demand is 28.3 kg Ca(OH)2 for HF and 27.1 kg for HCl (*calculated*, no excess): Ca(OH)2 + 2 HF → CaF2 + 2 H2O, and the same with HCl.

### Water

| Item | m³/t | Status |
| --- | ---: | --- |
| Water put into the ball mill, zircon-sand route | 1.1 | *Calculated*: 200 L / 185 kg [2, col. 4, ll. 5–8]. Later wash water is not stated |
| Water demand of the pigment class | up to 150 | [4, p. 171] |
| **Reference wash water** | **10** | **ASSUMED** |

If all 14.5 kg of fluoride dissolves in 10 m³, the raw waste water holds about 1.5 g/L fluoride (*calculated*). It must be treated before discharge. A filter cake with 30% moisture (**ASSUMED**) carries 429 kg of water per tonne of pigment to the dryer (*calculated*: 1,000 × 0.30 / 0.70). The rest, about 9.6 m³/t, leaves as waste water.

### Cross-check with the zircon-sand route

One patent batch gives every charge and the product mass [2, col. 3, l. 53 to col. 4, l. 8]. The outlets below are *calculated*. All sodium is **ASSUMED** to end as Na2SO4 and all fluoride as HF.

| In | kg per batch | Out | kg per batch |
| --- | ---: | --- | ---: |
| Zircon | 183.0 | Pigment | 185.0 |
| Na2CO3 | 106.0 | CO2 | 44.0 |
| Pr6O11 and NaF, 9 kg each | 18.0 | Na2SO4 | 157.3 |
| 96% H2SO4 | 127.0 | H2SO4 in excess, leaving as acid gas or salt | 13.3 |
| Water in the slurry | 250.0 | HF | 4.3 |
| | | Water vapour | 273.1 |
| **Total** | **684.0** | **Total** | **677.0** |

- **The 7.0 kg residual is the pigment shortfall**, 192 − 185 kg. It is the source of the 96.35% retention above, not an independent check.
- **The flow rates agree with the batch.** A slurry of about 513 kg fed at 2 t/h with acid in the same ratio needs 495 kg/h of acid. At the stated 270 L/h that implies 1.83 kg/L (*calculated*).
- **Salt is the price of the cheap feed.** This route makes up to 850 kg Na2SO4 per tonne of pigment, against at most 75 kg of mineraliser salts for the oxide route (*calculated*). It also evaporates about 1.5 t of water per tonne.

## Energy

| Item | GJ per t pigment | Basis |
| --- | ---: | --- |
| Heat to bring ZrO2 and SiO2 from 25 °C to 827 °C | 0.60 | Theoretical, *calculated* |
| The same, to 1027 °C | 0.76 | Theoretical, *calculated* |
| Reaction at 25 °C, 95% conversion | −0.12 (heat released) | Theoretical, *calculated* |
| Evaporating 429 kg of cake moisture at 25 °C | 1.05 | Theoretical, *calculated* |
| **Heat use of plant H, calcination in intermittent kilns plus drying** | **23.5** | 6.54 MWh/t [4, table 6.7, p. 165] |
| Electricity use of plant H | 3.6 | 1 MWh/t [4, table 6.7, p. 165] |

**How the theoretical values were obtained**, with data from [11]:

- The feed holds 5.470 kmol ZrO2 and 5.520 kmol SiO2 (674.1 / 123.22 and 331.7 / 60.083).
- Heat content above 298 K at 1100 K: 56.80 kJ/mol for ZrO2 and 52.46 for quartz. At 1300 K: 72.33 and 66.55 [11, pp. 228 and 214]. So 5.470 × 56.80 + 5.520 × 52.46 = 600 MJ, and 763 MJ at 1300 K.
- Heat of reaction: −2034.2 + 1100.6 + 910.7 = −22.9 kJ/mol [11, pp. 341, 228 and 214]. Times 5.470 × 0.95 gives −119 MJ.
- Evaporation: −241.8 + 285.8 = 44.0 kJ/mol [11, pp. 17 and 16], times 429 / 18.015 = 23.8 kmol.
- Praseodymium oxide and mineralisers, about 10% of the charge, are left out.

**Use 23.5 GJ/t for a first inventory, not the theoretical value.** The solids need 0.6–0.8 GJ/t, about 3% of it. The rest would be sagger and kiln heating, stack loss and drying, but the source gives no split. The source prints the unit as MWh per year per tonne, read here as MWh per tonne. Its pigments are not named, but the plant cleans kiln gas with lime and measures fluoride (below), which fits zircon pigments.

Laboratory furnace figures are no substitute. One study found 1,440 kJ/g in a muffle furnace for cobalt aluminate and says that an industrial kiln, already hot, would need about a tenth [6, §3 and table 3]. Even that tenth is 144 GJ/t (*calculated*), six times the plant value. A published simulation of green chromium oxide pigment models the calcination step after a titanium dioxide kiln [12, §2.1]; it is a method to follow, not data for this product.

Fuel type, kiln load, sagger mass, milling power and direct CO2 are **OPEN**. The recipe contains no carbonate, so direct CO2 comes from fuel only.

## Emissions, waste and hazards

| Item | Value | Source |
| --- | --- | --- |
| Fluoride after fabric filter and lime, plant H | 0.2–2 mg/Nm³ | [4, table 6.8, p. 166] |
| Total dust after cyclone and fabric filter, plant H | 2–4 mg/Nm³ | [4, table 6.8, p. 166] |
| NOx, plant H | 32–65 mg/Nm³ | [4, table 6.8, p. 166] |
| Fluoride removal by lime at a named Italian pigment plant (Colorobbia) | 90–98% | [4, p. 175] |
| Fluoride maximum for this pigment class | about 5 mg/Nm³ | [4, p. 167] |
| Average dried solid waste from waste-water treatment | 40 kg/t | [4, p. 171] |

- **Residual HF** would be 0.3–1.5 kg/t at the upper limit of 15.3 kg/t and 90–98% removal (*calculated*). It is a screening limit, not an expected emission.
- **Metals.** The recipe adds only zirconium, silicon, praseodymium and sodium. Metal losses are bounded by the solids loss: 40 kg/t of mean feed composition holds about 1.2 kg Pr6O11 (*calculated*). Praseodymium in the waste water and in the sludge is **OPEN**. A plant that makes several colours on one line also handles other metals; the BREF lists cobalt, chromium, copper, nickel and zinc for this class [4, p. 171].
- **Waste water** carries fluoride, sodium chloride and suspended pigment. The BREF names fluoride and vanadium for zircon pigments [4, p. 149].
- **Solid waste:** spent lime with fluoride, treatment sludge, filter dust and broken saggers. The BREF says kiln dust can often go back to the process [4, p. 159]. The recycled share is **OPEN**.

**Worker exposure.** This is a list of points to assess, not an assessment.

| Hazard | Where | Limit found |
| --- | --- | --- |
| Respirable crystalline silica | Weighing and mixing quartz; unreacted silica in the calcine | EU 0.1 mg/m³ [13]; US 0.05 mg/m³ [14] |
| Fluorides, as F | Handling NaF, wash water, spent lime | EU 2.5 mg/m³ [15]; US 2.5 mg/m³ [16, table Z-1] |
| Hydrogen fluoride | Kiln gas, opening saggers | US 3 ppm [16, table Z-2]; EU 1.5 mg/m³ [15] |
| Zirconium compounds, as Zr | All powder handling | US 5 mg/m³ [16, table Z-1] |
| Praseodymium compounds | Weighing | No entry in [16, tables Z-1 to Z-3]; elsewhere **OPEN** |

The industry consortium lists the finished pigment as not classified for hazards [9]. That is the registrants' own statement. It does not cover the feeds, the kiln gas or the dust. Hot surfaces and manual handling also apply.

## Use in the glaze of brief 1470

The [sanitaryware brief](1470-whiteware-ceramics.md) puts 80 kg of dry glaze on each tonne of ware. This pigment could enter its wet glaze mill as a bought-in powder and give a yellow glaze.

- **Demand:** published glaze tests used 5% [5, §3.3.1, for zircon blue] and 8% [1, col. 3, ll. 24–29] pigment. That is 4.0–6.4 kg per tonne of ware (*calculated*). If all 10,000 t/a of that plant were yellow, it would need 40–64 t/a, or 8–13% of the capacity assumed here.
- **Firing temperature is the open risk.** That glaze is fired at 1240 °C. Reference [5, §3.3] describes zircon pigments as highly stable in glazes only up to 1200 °C, and the yellow in [3, col. 3, ll. 16–19] was tested at 1080 °C. Colour stability at 1240 °C is **OPEN**.
- **The glaze already contains zircon** as opacifier, up to 16% in that brief. It lightens the colour, so the dose needs a trial.

## Overlap with the library

| Item | Boundary |
| --- | --- |
| [#1470 whiteware](1470-whiteware-ceramics.md) | Customer for the pigment, as above |
| [#781 fired construction ceramics](781-fired-construction-ceramics.md) | Possible customer for body or surface stains. Its reference clay block needs none |
| [#854 artists' colours](854-artists-colors.md) | Buys finished pigment and disperses it. Shares no step with calcination |
| [#776 cobalt refining](776-cobalt-refining.md) | Supplies cobalt sulfate. It matters only for Variant B, which would still need an oxide or hydroxide |
| `titanium-dioxide-1` | Makes raw rutile by the chloride process. It is neither feed nor product here. Rutile-host pigments are made from anatase or titanium dioxide hydrolysate [4, p. 159], which that process does not make |
| `alumina-1` | Possible alumina source for Variant B; suitability is **OPEN** |
| [#792 hafnium](792-hafnium.md) and #1270 zirconium compounds | Zirconium upstream. No library process makes the pigment-grade zirconia needed here |
| #1208 inorganic pigments | Broader issue. Keep iron oxide, chromium oxide and similar pigments there, and mixed-oxide ceramic pigments here |

## Modelling notes

- **Components:** ZrO2, quartz, ZrSiO4, Pr6O11, NaF, NaCl, HF, HCl, water, Ca(OH)2, CaF2, CaCl2 and combustion gas.
- **Kiln:** a batch heat balance with charge, saggers, kiln car and wall as separate heat loads, and a stoichiometric reactor with conversion as an input. No rate equation was found for this recipe.
- **Halides:** keep the off-gas share as an explicit input from 0 to 100% until measured.
- **Reusable units:** chamber kiln, bag filter with lime dosing, wet mill, filter press and dryer.

## Open questions

These block a balanced entry (Tier 1):

1. Calcination time, and conversion of recipe K at 835–950 °C.
2. Pigment yield of the oxide route, measured on a plant or pilot batch.
3. Split of fluoride and chloride between off-gas, wash water and pigment.
4. Wash-water volume, number of washes and the limit for soluble salts in the product.

These also block equipment sizing and an energy inventory (Tier 2):

5. Kiln type, cycle time, load per cycle and sagger mass, with fuel use for zircon pigments alone.
6. Mill type, energy and size distribution before and after milling.
7. Share of dust, fines and off-shade pigment that is reworked.
8. Specification and hafnium content of the purchased zirconia, and a source for its upstream burden.
9. Colour stability at 1240 °C, for the link to brief 1470.

## Next step

After review, ask a pigment producer or a ceramic institute for one batch record that answers questions 1 to 4. Until then, limit further work to a block flow diagram with the halide split shown as a range.

## Source register

All sources were opened on 2026-12-29. Facts are restated in our own words; no table, figure or text is copied. US patent text is typically free of copyright under the USPTO's terms, and patent expiry is a separate matter. Line numbers were read from the page scans. For [2], a line number refers to the printed count in the margin.

1. C. A. Seabright, *Yellow Pigments*, US 3,012,898, The Harshaw Chemical Company, 12 December 1961. [Scan](https://patentimages.storage.googleapis.com/pdfs/US3012898.pdf). US patent.
2. H. Weber, *Process for the Production of Zirconium-Praseodymium Yellow Pigments*, US 3,510,332, Farbenfabriken Bayer, 5 May 1970. [Scan](https://patentimages.storage.googleapis.com/pdfs/US3510332.pdf). US patent.
3. E. Snyders, *Production of Inorganic Doped-Zircon Pigments*, US 7,918,932 B2, The South African Nuclear Energy Corporation, 5 April 2011. [Scan](https://patentimages.storage.googleapis.com/pdfs/US7918932.pdf). US patent.
4. European Commission, *Reference Document on Best Available Techniques for the Production of Speciality Inorganic Chemicals*, August 2007, chapter 6 (printed page numbers). [Internet Archive copy](https://web.archive.org/web/2020/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf). Reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), except third-party parts. Plant data are older than 2007.
5. G. Monrós, J. Badenes, M. Llusar, V. Esteve and G. Monrós-Andreu, "Halide-Free Vanadium-Doped Zircon as Cyan Ceramic Pigment", *Colorants* 5 (2026) 36, [doi:10.3390/colorants5040036](https://doi.org/10.3390/colorants5040036). CC BY 4.0. Laboratory scale.
6. P. Veronesi, C. Leonelli and F. Bondioli, "Energy Efficiency in the Microwave-Assisted Solid-State Synthesis of Cobalt Aluminate Pigment", *Technologies* 5 (2017) 42, [doi:10.3390/technologies5030042](https://doi.org/10.3390/technologies5030042). CC BY 4.0. Laboratory scale, with one industrial sample for comparison.
7. R. Fischer and D. de Ahna, *Inorganic Pigments and Process for Their Production*, US 4,696,700, Degussa, 29 September 1987. [Scan](https://patentimages.storage.googleapis.com/pdfs/US4696700.pdf). US patent.
8. R. D. Stramel, *Process to Manufacture Colored Pigments Based on Zircon*, US 5,199,982, Kerr-McGee Chemical Corporation, 6 April 1993. [Scan](https://patentimages.storage.googleapis.com/pdfs/US5199982.pdf). US patent.
9. IP Consortium (inorganic pigments), [substance page](https://ipconsortium.eu/substance-specific-i/zirconium-praseodymium-yellow-zircon/) and [classification list](https://ipconsortium.eu/classification-and-labelling/). No open licence found; used only for identity, tonnage band and classification status, not in any calculation.
10. M. Ardit et al., "Microstructure and phase evolution of micronized ceramic colorants from a pilot plant for inks production", *Ceramics International* 49 (2023) 882–893, [doi:10.1016/j.ceramint.2022.09.061](https://doi.org/10.1016/j.ceramint.2022.09.061). Closed access. **Only the Crossref and OpenAlex records were read**; no values used.
11. R. A. Robie and B. S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar Pressure and at Higher Temperatures*, US Geological Survey Bulletin 2131, 1995. [PDF](https://pubs.usgs.gov/bul/2131/report.pdf). US government work. Heat contents are the tabulated (H−H298)/T times T.
12. O. Alifieris, D. Katsourinis, D. Giannopoulos and M. Founti, "Process Simulation and Life Cycle Assessment of Ceramic Pigment Production: A Case Study of Green Cr2O3", *Processes* 9 (2021) 1731, [doi:10.3390/pr9101731](https://doi.org/10.3390/pr9101731). CC BY 4.0. Method only; its life cycle results rest on a licensed database and are not used.
13. [Directive (EU) 2017/2398](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017L2398), annex. EUR-Lex reuse terms. Later amendments not checked.
14. US [29 CFR 1910.1053(c)](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1053.xml), 2023 edition. US government work.
15. Directive 2000/39/EC, annex, read on [legislation.gov.uk](https://www.legislation.gov.uk/eudr/2000/39). EUR-Lex content reused under Decision 2011/833/EU. Later amendments not checked.
16. US [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition. US government work.

Atomic masses are the [CIAAW abridged standard atomic weights](https://www.ciaaw.org/abridged-atomic-weights.htm), used as facts.

**Pointer only, no values used:** the issue author read [Ceramic Colorants](https://doi.org/10.1002/14356007.a05_545.pub2) in Ullmann's Encyclopedia. It was not read for this brief and carries no open licence.

**To read next:** a CC BY 4.0 design study of continuous kilns for a brown ceramic pigment, [doi:10.1016/j.energy.2024.133123](https://doi.org/10.1016/j.energy.2024.133123). The files could not be downloaded here. It may help with question 5.
