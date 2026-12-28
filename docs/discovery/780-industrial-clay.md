# Industrial clay beneficiation: water-washed kaolin

**Reference case proposed for [#780](https://github.com/ChemE-as-Code/process-library/issues/780)**: spray-dried, water-washed kaolin powder with at most 1% moisture and at least 90% of its mass finer than 2 µm. The route is wet: dispersion, degritting, centrifugal classification, reductive bleaching, filtration and spray drying. Bentonite, ball clay, fuller's earth and dry-process kaolin are alternative feeds with their own balances. The parent tracker is #174.

This is an unreviewed brief. No process ID is reserved, and maturity and review status are not assessed. Numbers in parentheses such as (1) point to the source register. Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. "Solids" and "moisture" are mass fractions on the wet basis.

## Alternative feeds and routes

USGS estimates for 2025 give the US scale and the average price at the plant (1, p. 58). The last column is *calculated* from the moistures in the row.

| Feed and route | US output, Mt; price, USD/t | Moisture before and after drying | Main steps | Water evaporated, kg per t product |
| --- | --- | --- | --- | ---: |
| **Kaolin, wet process** | 4.8; 170 (all kaolin) | Filter cake 45% (3, Example I) to under 1% (4, col. 3, ll. 30–33) | Blunging, degritting, classification, bleaching, filtration, drying | **798** |
| Kaolin, dry (air-float) process | Included above | Crude 20%, **ASSUMED**, to 1%, **ASSUMED** | Crushing, rotary drying, pulverising, air flotation (2, p. 11.25-2) | 238 |
| Bentonite | 4.1; 110 | 16–18% after air drying in the stockpile, to 7–8% (2, p. 11.25-8) | Crushing, rotary or fluid-bed drying, milling, optional soda ash | 108 (17% to 8%) |
| Ball clay | 0.99; 47 | 20–24% after shed storage, to 8–10% (2, p. 11.25-2) | Shredding, indirect drying, roller milling | 167 (22% to 9%) |
| Fuller's earth | 2.4; 88 | 40–50% to 0–10% (2, p. 11.25-8) | Crushing, optional extrusion, drying, milling | 727 (45% to 5%) |

Common clay and fire clay are mostly used near the pit for fired products and belong to the ceramics entries. Calcined kaolin, organoclays and delaminated grades are further steps on a refined clay, not separate feeds.

**Wet kaolin is selected**, for four reasons:

- It has the highest unit value of the clays above.
- It holds nearly all the separation, chemistry, water and wastewater of the sector. The other feeds need mainly drying and milling.
- It has the best open evidence: plant water flows, reagent doses, slurry solids and sector energy.
- Its drying, milling and dust steps can be reused for the dry routes.

**Bentonite should be the second model.** It is a short dry train, and its product feeds the [bleaching earth brief](1473-bleaching-earth.md).

## Product and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1,000 kg of bulk powder at the dryer outlet, as shipped | Choice |
| **Moisture** | At most 1.0%; the balance uses 1.0% | A dry shipped powder has less than about 1% (4, col. 3, ll. 30–33) |
| **Fineness** | At least 90% by mass below 2 µm equivalent spherical diameter | Preferred range for the fine fraction is 90–95%, minimum 80% (3, col. 4, ll. 54–58) |
| Grit | At most 0.1% retained on 325 mesh (about 45 µm) | **ASSUMED**; screening at 325 mesh is sourced (3, col. 4, ll. 46–49) |
| Brightness | About 88 | One laboratory result with conventional bleaching (3, col. 7, ll. 61–64). Buyer limit **OPEN** |
| Capacity | 450,000 t/a, 8,000 h/a, so 56 t/h | EPA's representative plant (5, Table 43, p. 392); hours **ASSUMED** |

Fineness refers to the clay particles in dispersion. The spray-dried beads are much coarser, typically 5–150 µm (6, col. 8, ll. 10–13).

**Inside the boundary:** crude clay receipt and all steps below, up to three outlets: powder at the dryer, rejects at 50% solids, and **untreated acidic filtrate** at the filter. **Outside:** overburden removal, mining and haulage, reject disposal, filtrate neutralisation and settling, bleach vent treatment, site reclamation, bagging, calcination and slurry make-up. The waste-to-clay ratio of kaolin mining is about 7:1 (7, PDF p. 17), so mining must be a separate supplier activity and not be left out of a footprint.

**Neutralisation is excluded because it cannot be balanced yet**: no lime dose or sludge quantity was found. A plant needs it before discharge, so a footprint or cost study must add the lime, the sludge and the treated water as a separate effluent-treatment activity. The pH rise at redispersion (step 7) is a different step; it is inside, and its reagent is the redispersant in the balance.

## Unit operations

1. **Blunging** of crude clay with water and dispersant to 35% solids.
2. **Degritting** on hydroseparators and 325-mesh screens; sand and mica leave here.
3. **Classification** in solid-bowl centrifuges. The coarse fraction is discarded in the reference case.
4. **Magnetic separation**, optional, for iron-bearing impurities (3, col. 1, ll. 55–59). Left out of the balance.
5. **Bleaching.** Sulfuric acid lowers the pH to 2.5–3.5, which also flocculates the clay. Sodium dithionite then reduces ferric iron to soluble ferrous iron, at 20–30% solids (3, col. 1, l. 60 to col. 2, l. 9).
6. **Filtration and rinsing**, most commonly on rotary vacuum filters, to 50–60% solids (3, col. 2, ll. 20–27).
7. **Redispersion** of the cake at pH 6–7.5, so that it can be pumped and sprayed (3, col. 2, ll. 28–36).
8. **Spray drying** with gas at 1,000–1,200 °F (538–649 °C), then a bag filter that returns the fines.

An overall bleaching reaction is given in (8, col. 4, l. 41): Fe₂O₃ + Na₂S₂O₄ + 3 H₂SO₄ → Na₂SO₄ + 2 FeSO₄ + 3 H₂O + 2 SO₂. It balances. It also shows that **sulfur dioxide can be released**, so the bleach tank needs a vent treatment (outside the boundary).

## Balance per tonne of product

*Calculated* from these inputs:

| Input | Value | Source or status |
| --- | --- | --- |
| Overall clay recovery, dry basis | 60% | About 40% of the kaolin delivered to US plants was discarded, over all routes (7, PDF p. 17). Using this figure for the wet route and as dry mass is **ASSUMED** |
| Crude moisture | 20% | **ASSUMED** |
| Blunger solids | 35% | (3, Example I, col. 7, ll. 25–27) |
| Reject solids | 50% | **ASSUMED**; all clay losses are placed here |
| Bleaching solids | 25% | Middle of 20–30% (3, col. 2, ll. 4–7) |
| Rinse water | 1.0 kg per kg dry clay | **ASSUMED** |
| Filter cake solids | 55% | (3, Example I, col. 7, ll. 39–42) |
| Dispersant | 2.75 kg/t dry crude | 5.5 lb per ton (3, Example I); a blend of sodium hexametaphosphate, sodium polyacrylate and soda ash |
| Sodium dithionite | 4.0 kg/t dry clay | 8 lb (3, Example I). The example does not repeat "per ton"; that reading fits 0.4–7.0 kg/t in (9, col. 3, ll. 29–33) |
| Sulfuric acid, 100% | 2 kg/t dry clay | **ASSUMED**. (8, col. 4, ll. 20–23) gives 2–7 kg/t but on a slurry basis that is not clear. The real control is pH |
| Redispersant | 2.75 kg/t dry product | **ASSUMED** equal to the first dose; stays in the product |

**The recovery rests on one source.** AP-42 is not used for it. Its text says only that washing and sizing losses "can reach" 30 to 40 percent, for clays in general (2, p. 11.25-2). That is an upper level, not a range for kaolin. It is also not independent: AP-42 lists the 1991 report (7) among its references, and that report has a similar general statement (7, PDF p. 21).

**Steps.** Dry product is 990.0 kg, of which 2.7 kg is redispersant and 987.3 kg is clay. Dry crude is 987.3 / 0.60 = 1,645.5 kg, with 411.4 kg of moisture. Slurry at 35% solids holds 3,055.9 kg of water. Rejects are 658.2 kg dry with 658.2 kg of water. That leaves the fines at 29.2% solids, and the bleaching step dilutes them to 25%. The cake holds 807.8 kg of water.

| Total mass, kg | In | Out |
| --- | ---: | ---: |
| Crude clay, 20% moisture | 2,056.8 | |
| Water to blunger | 2,644.5 | |
| Dilution water to bleaching | 564.2 | |
| Rinse water | 987.3 | |
| Dispersant | 4.5 | |
| Sodium dithionite | 3.9 | |
| Sulfuric acid | 2.0 | |
| Redispersant | 2.7 | |
| Product, 1% moisture | | 1,000.0 |
| Grit and coarse clay, 50% solids | | 1,316.4 |
| Filtrate and rinse water, not neutralised | | 3,141.3 |
| Reagents and salts in the filtrate | | 10.4 |
| Water evaporated in the dryer | | 797.8 |
| **Total** | **6,265.9** | **6,265.9** |

| Water, kg | In | Out |
| --- | ---: | ---: |
| With crude | 411.4 | |
| Fresh water (three streams) | 4,195.9 | |
| Product | | 10.0 |
| Rejects | | 658.2 |
| Filtrate | | 3,141.3 |
| Evaporated | | 797.8 |
| **Total** | **4,607.3** | **4,607.3** |

Closure follows from how the balance is built, so it does not validate the inputs. Four simplifications are **ASSUMED**: all first-stage reagents end in the filtrate, dissolved iron and reaction water are neglected, SO₂ is not split out, and no fines are lost at the filter or dryer.

**Check against plants.** EPA reports two US wet-process plants without water recycle (5, p. 191):

| Per tonne of product | This balance | Plant 3024 | Plant 3025 |
| --- | ---: | ---: | ---: |
| Water intake, kg | 4,196 | 4,250 | 4,290 |
| Water evaporated, kg | 798 | 850 | 290 |
| Process wastewater, kg | 3,800 | 3,400 | 4,000 |
| Dissolved solids, kg | 10 | 8 | 10 |
| Suspended solids to wastewater, kg | Up to 658 (all rejects) | 35 | 100 |

Water agrees well, but it depends on the **ASSUMED** rinse: with no rinse the intake falls to 3,209 kg. Plant 3025 ships part of its product as slurry at 70% solids (5, p. 189), which fits its low evaporation. Both plants then used zinc-based bleach, so their salts differ. **The rejects do not agree.** The plant figures cover only wastewater loads, so coarse clay may be stockpiled, or sold as filler. The fate of the coarse fraction is the largest gap in the mass balance.

**Sensitivity**, *calculated*; each input is **ASSUMED** unless a source is named:

| Change | Crude, kg | Fresh water, kg | Evaporated, kg | Dryer heat, GJ (LHV) |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **2,057** | **4,196** | **798** | **2.53** |
| Recovery 70% (**ASSUMED** test value, no source) | 1,763 | 4,020 | 798 | 2.53 |
| Recovery 78% (census ratio, see below) | 1,582 | 3,911 | 798 | 2.53 |
| Cake 50% solids (3) | 2,057 | 4,196 | 977 | 3.08 |
| Cake 60% solids (3) | 2,057 | 4,196 | 648 | 2.07 |
| Crude moisture 25% | 2,194 | 4,059 | 798 | 2.53 |
| Rejects at 70% solids | 2,057 | 3,820 | 798 | 2.53 |

**The recovery may be too low.** In the 2002 census, 10,105 kt of kaolin and ball clay was shipped against 12,994 kt of crude mined and prepared in the same establishments (14, Tables 6a and 7), a ratio of 78% (*calculated*). It mixes all routes and grades, its moisture basis is not stated, and crude received from others is withheld. It is an indication only.

## Dryer duty

The cake at 55% solids is dried to 1% moisture:

| Step | Value |
| --- | ---: |
| Water removed: 807.8 − 10.0 | 797.8 kg |
| Evaporation at 25 °C, latent heat 2,441.7 kJ/kg (10) | 1.948 GJ |
| Heating the vapour from 25 to 110 °C, 1.88 kJ/(kg K), **ASSUMED** | 0.127 GJ |
| Heating the product from 25 to 107 °C, 0.90 kJ/(kg K), **ASSUMED** | 0.074 GJ |
| **Heat taken up in the dryer** | **2.149 GJ (597 kWh)** |
| Share of the gas heat used: (593 − 110) / (593 − 25) | 85.0% |
| **Fuel heat, lower heating value** | **2.53 GJ (702 kWh)** |

The gas inlet of 593 °C is the preferred 1,100 °F in (4, col. 6, ll. 17–21). The product leaves at 107 °C, the low end of 225–250 °F in (6, col. 8, ll. 6–8). The gas outlet of 110 °C, the feed and ambient air at 25 °C, constant gas heat capacity and no wall losses are **ASSUMED**. The result is 3.2 GJ per tonne of water. It is a lower estimate for a dryer without heat recovery.

**Shipping slurry instead of powder nearly halves the evaporation.** Going from 55% to 70% solids removes 0.39 kg of water per kg of dry clay, against 0.81 for the powder (*calculated*). A slurry grade should be a named product option, because most commercial shipments were slurry at 65% solids or more, typically 70–75% (4, col. 3, ll. 27–30).

**One published dryer factor does not fit.** AP-42 gives 81 kg of CO₂ per tonne for a kaolin spray dryer with a fabric filter, rated D (2, Table 11.25-2). The test had a feed near 60% solids and under 1% product moisture, both estimated (11, section 4.1.1). At 53.06 kg CO₂ per million Btu of natural gas (12), 81 kg equals 1.61 GJ (higher heating value). Evaporating the 650 kg of water needs 1.59 GJ by latent heat alone. That would leave almost nothing for hot exhaust, and the fuel is not named. **Do not use it as an energy value.**

## Electricity and sector energy

No unit-level power data were found. The US Economic Census gives a sector figure for kaolin and ball clay mining (NAICS 212324):

| | 1997 (13) | 2002 (14) |
| --- | ---: | ---: |
| Electricity purchased, GWh | 1,112.7 | 1,002.7 |
| Kaolin and ball clay shipped, kt | 9,375.2 + 1,093.2 | 9,307.5 + 797.5 |
| **Electricity, kWh/t shipped**, *calculated* | **106** | **99** |
| Gas used as fuel, billion ft³ | 14.0 | Withheld |
| Gas, GJ/t shipped (higher heating value), *calculated* | 1.45 | — |

Gas is converted at 1,026 Btu/ft³ (12). **Use 100 kWh/t as an ASSUMED screening value** for the plant. It is an average, not a value for this grade:

- It includes mining power, calcination, delamination, dry-process kaolin and ball clay.
- Shipments cover all industries, while energy covers establishments in this industry only.
- The gas figure is lower than the 2.53 GJ here because it averages in slurry, crude and air-floated products. It also includes calciners.

## Emissions, wastes and hazards

| Topic | Evidence | Consequence |
| --- | --- | --- |
| Dust from the spray dryer | 0.12 kg/t after a fabric filter, rated D (2, Table 11.25-2) | About 54 t/a at 450,000 t/a (*calculated*). Current limits **OPEN** |
| Rejects | 658 kg dry per tonne (*calculated*) | Mostly off-grade clay with quartz, mica, feldspar and iron minerals (7, PDF p. 17). Backfill, pond or sale is **OPEN** |
| Filtrate | 3.1 m³/t, acidic, with sulfate, sulfite and ferrous iron | EPA plants settled the water in ponds and dosed lime (5, p. 298). This treatment is **outside the boundary**; lime dose and sludge **OPEN** |
| Water recycle | Both plants reported that recycle disturbs the chemical treatment (5, p. 191) | Once-through water is the reference; test recycle of clean rinse water |

**Hazards are not assessed.** Points to cover first are respirable quartz in crude, grit and dust; sodium dithionite, which can self-heat when damp; sulfur dioxide from acid bleaching; sulfuric acid handling; and pond stability.

## Library interfaces

| Entry | Handover | Boundary |
| --- | --- | --- |
| [Bleaching earth, #1473](1473-bleaching-earth.md) | Takes dried crude **calcium bentonite** from the bentonite variant | **Different clay and different chemistry.** Here a small acid dose removes iron stains and leaves the clay mineral intact. There, strong hot acid partly dissolves bentonite to create an adsorbent. Acid activation, its washing and its sulfate effluent stay in #1473. The kaolin reference case does not supply it |
| `quartz-sand-1` | None | Similar scrubbing, sizing and drying blocks. The grit here is a waste, not a qualified sand product |
| `soda-ash-1`, `soda-ash-trona-1` | Soda ash for the dispersant blend, and for sodium exchange of calcium bentonite | Bentonite dose **OPEN** |
| `sulfuric-acid-1` | Acid for bleaching | About 2 kg/t |
| `hydrated-lime-1` | Lime for neutralising the filtrate | Outside the boundary and not in the balance; dose **OPEN** |
| `polyacrylic-acid-1`, `sodium-tripolyphosphate-1` | Dispersant options | Tripolyphosphate would replace hexametaphosphate; both are listed as dispersants in (3, col. 4, ll. 30–40) |
| `demineralised-water-1` | Not needed in the reference case | Plants used well water (5, p. 189). Hardness limits for dispersion **OPEN** |
| [Whiteware, #1470](1470-whiteware-ceramics.md), [mullite, #1694](1694-synthetic-mullite.md), [zeolites, #759](759-synthetic-zeolites.md) | Take refined kaolin, or ball clay for whiteware | Each needs its own grade; the 2 µm product here is not automatically suitable |

**Chemical registry.** Existing entries: `bentonite`, `clay` (a raw-meal mixture, not a refined product), `sodium-carbonate`, `sulfuric-acid`, `sodium-polyacrylate-solution`, `sodium-tripolyphosphate`, `methane` and `water`. A process entry would need new ones for **kaolin**, with crude and water-washed forms, **sodium dithionite** and **sodium hexametaphosphate**. None is added here.

**Existing LCI estimates.** `lci/open/inorganics-gases-fertilisers.yaml` holds two screening activities whose inputs are all ASSUMED. For `kaolin-mined-processed` they are higher than the values found here:

| Per kg of product | Library, ASSUMED | This brief |
| --- | ---: | ---: |
| Crude, kg | 4.0 | 2.1 |
| Electricity, kWh | 0.25 | 0.10 (sector average) |
| Dryer heat, kWh | 1.2 | 0.70 (lower estimate) |

The crude ratio depends on the deposit: 4 kg suits an ore with 25% kaolin, while the 60% recovery here describes US sedimentary clay. For `bentonite-mined-dried-milled` the library uses 0.9 kWh of heat per kg. Latent heat for drying from 17% to 8% is only 0.07 kWh, and 0.21 kWh from 30% (*calculated*). Both activities should be revisited in a separate change; none is edited here.

## Open points

1. Yield by step, and where the coarse fraction goes. This decides whether the crude demand is 2.1 t or much less.
2. Crude moisture, grit content and particle size of one named deposit.
3. Acid dose per tonne of dry clay at pH 3, iron removed, and SO₂ released.
4. Rinse ratio, residual salts in the product and possible water recycle.
5. Lime dose, sludge mass and sludge moisture for neutralising the filtrate. With these, the step can move inside the boundary.
6. Power of blungers, centrifuges, vacuum filters, dryer fans and an optional magnet, each on its own.
7. A measured spray-dryer gas use with feed solids, product moisture and fuel stated.
8. Buyer limits for brightness, grit, viscosity, soluble salts and quartz.
9. For bentonite: soda ash dose, milling power and dryer fuel, plus a product fineness.
10. Current European plant data. The EU ceramics BREF covers firing of clay products; it was not searched for clay refining here.
11. Plant evidence is old: water flows are from the 1970s, recovery from 1991 and energy from 1997 and 2002.

**Next deliverable:** a block flow diagram with a stream table for the kaolin reference case at 56 t/h, with solids, water, iron and sulfate followed separately, and with powder and 70% slurry as two product options. Points 1 and 7 should come first; until then recovery and dryer fuel remain screening values.

## Source register

All sources were accessed on 2026-12-28. US government works are in the public domain in the United States. Patent text: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that it is typically not under copyright. Only facts are restated, and whether a patent is in force was not checked.

1. US Geological Survey, [Mineral Commodity Summaries 2026](https://pubs.usgs.gov/publication/mcs2026), [Clays](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-clays.pdf), pp. 58–59. Public domain. Values for 2025 are estimates.
2. US EPA, [AP-42 section 11.25, Clay Processing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s25.pdf), January 1995. Public domain.
3. [US 5,223,463](https://patents.google.com/patent/US5223463A/en), kaolin bleaching and dewatering, 1993. Background, description and Example I (first portion, conventional practice). Read from the page scan. Laboratory scale.
4. [US 4,642,904](https://patents.google.com/patent/US4642904A/en), spray drying of clay slurry with heat recovery, 1987. Read from the page scan.
5. US EPA, [Development Document for Effluent Limitations Guidelines, Mineral Mining and Processing](https://archive.org/details/micro_IA41159417_0161), 1979. Kaolin sections, pp. 188–191, the treatment section, p. 298, and Table 43, p. 392. Public domain.
6. [US 4,246,039](https://patents.google.com/patent/US4246039A/en), electrofiltration and spray drying of kaolin, 1981. Read from the page scan.
7. R. L. Virta, *Annual Report 1991: Clays (Draft)*, US Bureau of Mines, September 1992, [copy in the AP-42 reference file](https://gaftp.epa.gov/ap42/ch11/s25/reference/ref02_c11s25_1995.pdf), PDF p. 17. Public domain.
8. [US 7,922,806](https://patents.google.com/patent/US7922806B2/en), kaolin for paper coating, 2011. Reaction and acid range only.
9. [US 4,186,027](https://patents.google.com/patent/US4186027A/en), processing of kaolinitic clays at high solids, 1980. Dithionite range only.
10. Latent heat of water at 298.15 K from IAPWS-95 (Wagner and Pruß, 2002; not read here), computed with the Python package `chemicals` 1.5.2 (MIT) by the Clapeyron equation from `iapws95_saturation` and `iapws95_dPsat_dT`.
11. US EPA, [Background report for AP-42 section 11.25](https://www.epa.gov/sites/default/files/2020-10/documents/b11s25.pdf), section 4.1.1 and Table 4-1. Public domain.
12. US Code of Federal Regulations, [40 CFR part 98, Table C-1](https://www.ecfr.gov/current/title-40/part-98/subpart-C), natural gas. Public domain.
13. US Census Bureau, *1997 Economic Census, Kaolin and Ball Clay Mining*, EC97N-2123G, 1999, [archived copy](https://web.archive.org/web/20000815235131/http://www.census.gov/prod/ec97/97n2123g.pdf), Tables 3, 6a and 7, pp. 8–10. Public domain.
14. US Census Bureau, *2002 Economic Census, Kaolin and Ball Clay Mining*, EC02-21I-212324, 2004, [archived copy](https://web.archive.org/web/20060830132320/http://www.census.gov/prod/ec02/ec0221i212324.pdf), Tables 3, 6a and 7. Public domain. The ball clay quantity is 20–29% estimated.

**Not used for values:** the two Ullmann articles named in #780 (all rights reserved, not read) and ProBas (named there as a lead only). An [Argonne catalyst report](https://publications.anl.gov/anlpubs/2015/10/121493.pdf) has a kaolin energy table, but it borrows the mining energy from olivine and the filtration energy from algae processing.

**Library records**: the files named above, as of this brief. Data under CC BY 4.0.
