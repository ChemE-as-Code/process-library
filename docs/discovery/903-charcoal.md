# Lump charcoal for metallurgical use from eucalyptus wood

**Unreviewed discovery brief for [#903](https://github.com/ChemE-as-Code/process-library/issues/903) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is selected or reserved. Calculation maturity and review: **not assessed**.

Keys in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. "Dry" means free of moisture, and moisture is given as a share of the wet weight.

**Reference case:** low-volatile lump charcoal from air-dried eucalyptus roundwood in a continuous vertical retort. The retort burns its own gas, tar and pyroligneous vapour for heat. The plant gate is cooled, screened lump charcoal.

Main findings:

1. **Both routes run at industrial scale.** One Brazilian producer reports 450,000 t/a from 289 batch kilns [AP]. A continuous retort makes about 2,000–6,000 t/a [L].
2. **The retort needs about 3.0 t of dry wood per tonne of dry charcoal** (*calculated* at a 33% yield). The library's present estimate uses 4 t.
3. **Methane has the largest known climate effect at the kiln.** Kilns that vent their gas emit 32–62 kg CH₄ per tonne of charcoal [P]. Routes that burn it report about 2–4 kg [K, G]. None of these figures was measured on the reference retort.
4. **The main gap is a plant record.** We found no open data set that gives wood, charcoal, gas and emissions for one retort over the same period.

## Product and functional unit

| Property | Selected grade | Basis |
| --- | --- | --- |
| Fixed carbon | at least 85 wt%, dry | Retort licensor guarantees a value in the range 80–90% [L]. A review recommends more than 85% for ferroalloys [R, section 4.1.1] |
| Volatile matter | at most 12 wt%, dry | Licensor's guaranteed maximum [L] |
| Ash | at most 3 wt%, dry | FAO calls about 3% typical of good lump charcoal [F, 2.9.1.4]. Eucalyptus alone gives 0.3–0.7% [E, Table 6; T, Table 2.5] |
| Moisture | at most 4 wt% as sold | Licensor states 3–4% [L] |
| Size | 5–40 mm | Range for ferroalloy reductants [R, Table 5] |
| Functional unit | **1 t dry lump charcoal**, equal to 1.042 t as sold at 4% moisture (*calculated*) | State the fixed carbon with every result |

The licensor's page does not say whether its percentages are on a dry basis. We read them as dry, which is **ASSUMED**.

**Fit with silicon making.** The review lists these limits for silicon reductants: fixed carbon at least 84%, volatile matter at most 9.5%, ash at most 12%, moisture at most 6% and phosphorus below 0.02% [R, Table 5]. The selected grade meets the carbon, ash and moisture limits. It can miss the volatile limit, and its phosphorus is **OPEN**. The limits are not absolute: a thesis on charcoal for silicon tested grades with only about 71% fixed carbon [T, Table 2.5].

## Relation to library entries

| Entry | What it holds | What this brief adds |
| --- | --- | --- |
| `silicon-metal-1` | Uses 0.31 kg charcoal per kg silicon. Its D-004 assumes 82% fixed carbon, 15% volatiles, 3% ash (dry) and 5% moisture | A documented grade with less volatile matter. Using it means rerunning D-004. The furnace needs about 7,000 t/a of dry charcoal (*calculated* from 925 kg/h at 5% moisture, 8,000 h/a **ASSUMED**), or about three 2,500 t/a retorts |
| `charcoal-wood-kiln-assumed` in `lci/open/chemicals-feeds-c1.yaml` | Tier-0 estimate: 4 kg dry wood per kg charcoal, 0.02 kg diesel and 0.1 kWh, all ASSUMED | A sourced yield, a carbon balance and a methane range. See below |
| `activated-carbon-1` | Granular carbon from hard coal | No overlap in feed. Charcoal could be a precursor for another grade |
| `carbon-disulfide-1` | Methane and sulfur route, charcoal excluded | A possible user of charcoal, not a supplier |

**What the Tier-0 estimate leaves out.** Its notes say that it counts no methane and no carbon monoxide, and call it a lower bound by a wide margin. It also leaves out biogenic CO₂, wood growing and land use. At its own diesel rate of 0.005 kg per kg of dry wood, our wood demand would give 0.015 kg diesel per kg instead of 0.02 (*calculated*). That change is small. Adding methane is not. This brief does not change the estimate.

## Routes and demonstrated scale

| Route | Demonstrated scale | Gas and liquids | Decision |
| --- | --- | --- | --- |
| **Continuous vertical retort** (Lambiotte, SIFIC or CISR type) | Typical unit: 7,000 t/a dry wood to 2,500 t/a charcoal [F, 3.4]. Licensor offers 2,000 or 6,000 t/a [L] | Burnt to heat the retort. Recovery of liquids is possible | **Reference.** Closed gas system and one published wood-to-charcoal pair |
| Large masonry batch kilns | Aperam, Brazil: 450,000 t/a from 289 kilns [AP], or about 1,560 t/a per kiln (*calculated*) | Vented, or led to a gas burner. Aperam planned burners at all its units by 2023 [AP] | **Comparison case.** Largest scale found, but no open balance |
| Missouri batch kiln | About 16 t per 3-week cycle [A, p. 10.7-1] | Usually no control. Some have afterburners [A, p. 10.7-5] | *Variant* of the batch case |
| Vallourec Carboval, continuous vertical reactor | Up to 22 t per reactor in 16 h [V1], or 22 t per day [V2]. Pilot made 32,000 t from 2008 to 2015 [V2]. Three more reactors started in 2024 [V1] | Part is burnt for heat, the rest can feed a power plant [VP, cols. 5–6] | *Variant*. Company evidence only |
| Reichert batch retort | Charge of about 100 m³, more than 40 years of commercial use by 1985 [F, 3.3]. Tonnage OPEN | Gas is recirculated, liquids can be condensed | *Variant* |
| Multiple-hearth furnace | 2.5 t/h on average in the US [A, p. 10.7-1] | Burnt in an afterburner | *Rejected*: makes powder, not lump [F, 3.5] |
| Small retort with gas burning (Green Mad Retort, Madagascar) | About 650 kg per cycle [G, p. 53] | Burnt in the chimney | *Rejected* as reference because it is small. Used for measured yield and methane |

- **Current retort fleet: OPEN.** Lambiotte has stopped making charcoal and sells know-how only [L]. The review puts Lambiotte plants at 2,000–9,000 t/a in its text and 2,000–8,000 t/a in its table, and the largest charcoal plants at 25,000–27,000 t/a [R, section 5 and Table 7].
- **Vallourec's figures disagree.** 22 t per day is about 8,000 t/a, and 22 t per 16 h would be about 12,000 t/a (*calculated* for 365 days). Neither is a reported annual output. The company also claims operation without methane release and up to 85% fixed carbon [V1]. We found no independent test of either claim.

## Feed

**Eucalyptus roundwood from plantations**, cut to about 0.3 m length and 0.1 m thickness. The retort needs these short pieces [F, 3.4 and 4.2.4].

| Property | Value | Basis |
| --- | --- | --- |
| Moisture at the retort | 20 wt% | FAO aims for about 18–20% after some 12 months of drying [F, 4.2.4]. The retort limit is about 30% [F, 3.4] |
| Carbon, dry | 48 wt% | **ASSUMED**. Six clones averaged 45.41%, and the same paper cites 47.21–49.93% for 15 others [E, p. 4579] |
| Hydrogen, dry | 5.8 wt% | Mean of the six clones [E, p. 4579] |
| Nitrogen, dry | 0.1 wt% | Rounded from the six clones [E, Table 2] |
| Ash, dry | 0.135 wt% | Mean of the six clones (*calculated*) [E, Table 3] |
| Oxygen, dry | 45.97 wt% | *Calculated* by difference |

Bark and soil would raise the ash. Wood drier than 30% moisture matters because wetter wood makes a gas that is hard to burn, and then the retort needs extra fuel [F, 3.4].

## Boundary

| | Content |
| --- | --- |
| Inside | Wood cutting to length, yard drying, retort, gas burner, charcoal cooling, screening, storage |
| Outside | Forest growth, felling, haulage and land use. They are separate upstream data sets, not zero burdens. Charcoal use is also outside |
| Feeds in | Wood at 20% moisture, combustion air, power, cooling water, start-up fuel |
| Leaving | Lump charcoal, fines, flue gas, blowdown from gas cooling |
| Scale | One retort of 2,500 t/a dry charcoal at 8,000 h/a (**ASSUMED**), or 313 kg/h (*calculated*) |

```text
 wood, 20% moisture
        |
 [cut, air-dry]
        |
        v
 [drying zone]        ---> gas + tar + acid vapour --+--> [burner] <-- air
 [carbonising zone]   <--- hot oxygen-free gas ------|------+  |
 [cooling zone]       <--- cooled, cleaned gas <-----+         +--> flue gas
        |
 [air lock, screen] ---> fines
        |
        v
 1 t dry lump charcoal
```

**Fate of the by-products**

| Stream | Reference retort | Batch kiln without burner | Recovery variant |
| --- | --- | --- | --- |
| Pyrolysis gas | Burnt for heat | Vented after partial burning | Burnt |
| Tar | Burnt as vapour. Tar from gas cleaning goes to the burner (**ASSUMED**) | Vented as smoke | Condensed and sold or burnt |
| Pyroligneous liquid | Burnt as vapour. Any condensate is **OPEN** | Vented as vapour | Condensed, then refined to acetic acid and methanol |

FAO considers new by-product refineries economically unattractive in most cases [F, 3.7]. We leave recovery out of the reference case.

## Reported operation

Values are per tonne of charcoal unless stated. The sources do not always say whether that charcoal is dry.

| Quantity | Value | Source |
| --- | --- | --- |
| Dry wood, typical CISR retort | 2,800 kg | *Calculated* from 7,000 and 2,500 t/a [F, 3.4] |
| Yield on dry wood against volatile matter, *E. saligna* | 35.4% at 15.8% volatiles, 31.1% at 4.1% | [F, Table 3] |
| Same, mean of 15 species | 34.1% at 16.2%, 30.0% at 4.6% | [F, Table 3] |
| Yield, small gas-burning retort, 25 runs | 33.9% with fines, 31.0% lump only, wood at 36% moisture, retort fuel wood included | [G, Table IV] |
| Yield, commercial European retorts | about 35% on dry wood | [R, section 3.1] |
| Yield, kiln with gas burner, three runs | 25.8% on dry wood, wood at 53% moisture | [S, sections 3.1 and 4.1] |
| Power, CISR retort | about 25 kW, or 80 kWh (*calculated* at 8,000 h/a) | [F, 3.4] |
| Heat in gas and condensables | 9,500 MJ per tonne of **dry wood** | [F, 3.7] |
| Carbon kept in charcoal, eight kilns | 37–69% of wood carbon | [P] |

## Mass balance per tonne

**Basis:** 1,000 kg dry charcoal. The yield is **33% of dry wood**. FAO gives about 33% at 13% volatile matter [F, 2.3]. Interpolating its Table 3 to 12% volatiles gives 34.0% for *E. saligna* and 32.6% for the 15-species mean (*calculated*).

**ASSUMED:** charcoal has 90% carbon and 2.5% hydrogen. All wood ash stays in the charcoal, all wood nitrogen leaves as N₂, and no fines are lost. The gas burns completely in exactly the air it needs. Real burners use excess air. Dry air holds 23.15 wt% oxygen, a rounded value for which no source was consulted. The other 76.85 wt% is counted as nitrogen, argon included.

- Dry wood: 1,000 / 0.33 = 3,030.3 kg. Its moisture: 3,030.3 × 0.20 / 0.80 = 757.6 kg.
- Ash in charcoal: 3,030.3 × 0.00135 = 4.1 kg, or 0.4%. Fixed carbon at 12% volatiles is then 87.6%, inside the grade.

| Element, kg | Dry wood | Charcoal | To gas, tar and liquid |
| --- | ---: | ---: | ---: |
| Carbon | 1,454.5 | 900.0 | 554.5 |
| Hydrogen | 175.8 | 25.0 | 150.8 |
| Oxygen | 1,392.9 | 70.9 | 1,322.0 |
| Nitrogen | 3.0 | 0.0 | 3.0 |
| Ash | 4.1 | 4.1 | 0.0 |
| **Sum** | **3,030.3** | **1,000.0** | **2,030.3** |

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Dry wood | 3,030.3 | Dry charcoal | 1,000.0 |
| Wood moisture | 757.6 | CO₂, biogenic | 2,031.9 |
| Dry air (23.15 wt% O₂, **ASSUMED**) | 5,839.2 | Water, from moisture and combustion | 2,104.7 |
| | | Nitrogen | 4,490.5 |
| **Total** | **9,627.1** | **Total** | **9,627.1** |

The residual is zero **by construction**, because the volatile stream is found by difference. The totals prove nothing about the data. These checks do say something:

- **Against the retort pair:** 3,030 kg is 8% more wood than the 2,800 kg of the typical unit. At 12% volatiles, that unit's 35.7% yield would mean a fixed-carbon yield of 31.3% of dry wood. The review's range is 20–30% [R, section 3.1]. Our case gives 28.9%. The retort pair may describe a charcoal with more volatiles, or one weighed wet.
- **Against a laboratory pair:** the six clones at 450 °C gave a 35.0% yield, with 78.03% carbon in charcoal and 45.41% in wood [E, Table 4 and pp. 4579, 4587]. That keeps 60% of the carbon. Our case keeps 62%, in a harder-burnt charcoal.
- **Heat:** the gas and condensables hold about 29 GJ per tonne of charcoal. Evaporating 757.6 kg of moisture takes about 2 GJ at an **ASSUMED** 2.6 MJ/kg. This supports running without extra fuel, but it is not a heat balance.
- **Fines are missing.** The small retort made 8.5% of its carbonised product as fines (*calculated* from [G, Table IV]). At that share the reference case would need about 3,310 kg of dry wood per tonne of lump.

## Carbon balance and sensitivity

In the reference case **61.9% of the wood carbon stays in the charcoal and 38.1% leaves with the gas**.

| Case | Dry wood, kg | Carbon in, kg | To gas, kg | CO₂ if all is burnt, kg |
| --- | ---: | ---: | ---: | ---: |
| **Reference:** 33% yield, wood 48% C, charcoal 90% C | 3,030 | 1,455 | 555 | 2,032 |
| Retort pair, 35.7% yield | 2,800 | 1,344 | 444 | 1,627 |
| Wood at 45.41% C | 3,030 | 1,376 | 476 | 1,744 |
| Wood at 50% C (**ASSUMED**) | 3,030 | 1,515 | 615 | 2,254 |
| Charcoal at 85% C (**ASSUMED**) | 3,030 | 1,455 | 605 | 2,215 |
| Charcoal at 93% C (**ASSUMED**) | 3,030 | 1,455 | 525 | 1,922 |
| Library estimate, 25% yield | 4,000 | 1,920 | 1,020 | 3,737 |

Each case changes only the input it names. Where the inputs come from:

- **Wood at 45.41% C** is the measured mean of the six clones [E, p. 4579].
- **Wood at 50% C** is **ASSUMED** as a rounded upper case. It lies just above the 47.21–49.93% that the same paper cites for 15 other clones [E, p. 4579].
- **Charcoal at 85% and 93% C** are both **ASSUMED**. They are test values below and above the reference 90%, which is itself assumed. They are not a measured range for this grade.

**Batch kilns, for comparison.** Over eight kilns in Kenya and Brazil, wood carbon went on average 51% to charcoal, 27% to CO₂ and 13% to products of incomplete combustion [P]. The remaining 9% is not assigned in the abstract we read (*calculated*).

An older US record shows how poorly kiln data close. From 1.82 t of wood it reports 440 kg charcoal and 532 kg of tar, acids and gases [B, pp. 4-2 to 4-3]. Per tonne of charcoal that is 4,136 kg in, 2,209 kg accounted for and **1,927 kg missing** (*calculated*). Water is probably most of it, but the source does not list water or the wood moisture. EPA itself suspects that the emissions came from a balance, not a test.

## Biogenic CO₂, methane and other emissions

Values are kg per tonne of charcoal. The last column uses 27.0 kg CO₂-eq per kg of non-fossil methane, the 100-year value in the library's method file `lci/methods/ipcc-ar6-gwp.yaml`.

| Case | CO₂, biogenic | CH₄ | CO | CH₄ as CO₂-eq |
| --- | ---: | ---: | ---: | ---: |
| Eight kilns, Kenya and Brazil [P] | 543–3,027 | 32–62 | 143–373 | 864–1,674 |
| US kilns, no control, rated E [A, Tables 10.7-1 and 10.7-2] | 550 | 55 | 145 | 1,485 |
| Small retort, gas not burnt, 17 runs [G, Table V] | OPEN | 39.0 ± 12.3 | OPEN | 1,053 |
| Small retort, gas burnt, 6 runs [G, Table V] | OPEN | 4.3 ± 2.5 | OPEN | 116 |
| US continuous furnace with control [K, Table 5] | OPEN | 2.2–2.9 | 8–8.9 | 59–78 |
| **Reference retort** | about 2,010 | **OPEN.** Screen with 2.2–4.3 | **OPEN.** Screen with 8–9 | 59–116 |

- **Do not enter methane as zero.** One review of older data lists 0 for industrial retorts [G, Table II], and Vallourec claims none. Neither shows a measurement or a detection limit. The screening range comes from other equipment and must be marked as a proxy.
- **The proxy has its own flaw.** The small-retort paper describes the burnt exhaust as free of methane but still reports 4.3 kg/t [G, p. 53]. The authors ask for confirmation with better instruments.
- **Carbon in the screening range is small.** The methane and CO together hold 5–7 kg of carbon, so CO₂ falls from 2,032 to about 2,010 kg (*calculated*). Methane matters for climate, not for the carbon balance.
- **A burner is not a guarantee.** A Brazilian kiln study applies default methane destruction of 50% for intermittent and 80% for continuous burners [S, section 3.4]. These are method defaults, not its own measurements.
- **Other products of incomplete combustion.** The kilns also emit 24–124 kg of non-methane organics, 13–41 kg of particles and 0.011–0.30 kg of N₂O [P]. For the reference retort these are **OPEN**.

**Accounting rules for a later entry**

1. Report biogenic CO₂ as its own flow. Whether it counts as zero depends on forest regrowth, which must be shown and not assumed.
2. Count methane and N₂O in full, even when the wood is regrown.
3. The 900 kg of carbon in the charcoal becomes 3,298 kg CO₂ at the user (*calculated*). `silicon-metal-1` already counts it as biogenic, so the charcoal entry must not count it again.

## Hazards to carry into a design

This is not a hazard assessment.

- **Fire:** hot charcoal ignites on contact with air [F, 3.2 and 3.4]. It must leave cold, through an air lock.
- **Toxic and flammable gas:** the retort gas contains CO, hydrogen and methane [R, section 3.2]. Leaks and start-up need attention.
- **Tar and acids:** cold gas mains clog with tar, so FAO keeps them at about 300 °C [F, 3.7]. Acetic acid corrodes steel [F, 3.4].

## Open questions

These block a Tier 1 or Tier 2 entry:

1. **Plant balance.** Which retort can supply wood, moisture, lump, fines, gas and condensate for the same period?
2. **Stack test.** What are the CH₄, CO, N₂O, organics and particles of a continuous retort, including start-up and by-pass venting?
3. **Wood origin and land use.** Is the wood from existing plantations, new plantations or natural forest? What stood there before, and what is the carbon change in soil and biomass? No land-use value is given here.
4. **Forestry inputs.** Fertiliser, diesel, haulage distance and yield per hectare are not collected here.
5. **Temperature and quality.** FAO's text gives 13% volatiles at 500 °C, but its Table 3 gives about 16% at 590 °C [F, 2.3 and Table 3]. The Carboval patent names 400 °C as normal [VP, col. 5]. Which temperature makes the selected grade?
6. **Gas and heat.** What are the gas composition, tar load and excess heat? This decides the burner design and any power credit.
7. **Fines.** What share is made, and is it sold, briquetted or burnt? Allocation depends on this.
8. **Phosphorus.** Does eucalyptus charcoal meet the limit for silicon?

**Next step:** ask a retort operator for items 1 and 2. If only one can be had, take the stack test, because methane has the widest effect on the result.

## Source register

Read on 2026-12-29. Facts are restated in our own words. No table, figure or text is reproduced. Public access is not treated as a licence.

| Key | Source | Access and reuse status |
| --- | --- | --- |
| F | FAO, *Industrial charcoal making*, Forestry Paper 63, Rome, 1985. [Contents](https://www.fao.org/4/X5555E/x5555e00.htm), [chapter 2](https://www.fao.org/4/X5555E/x5555e03.htm), [chapter 3](https://www.fao.org/4/X5555E/x5555e04.htm), [chapter 4](https://www.fao.org/4/X5555E/x5555e05.htm). Locators are section numbers | Free to read, all rights reserved. Single facts only |
| L | Lambiotte & Cie, [Carbonization](https://www.lambiotte.com/carbonization/) | Company copyright. Licensor's claims |
| R | Surup, Trubetskaya, Tangstad, *Charcoal as an Alternative Reductant in Ferroalloy Production: A Review*, Processes 8 (2020) 1432. [Article](https://www.mdpi.com/2227-9717/8/11/1432) | CC BY 4.0. Secondary source for limits and scale |
| E | Pereira et al., *Influence of chemical composition of Eucalyptus wood on gravimetric yield and charcoal properties*, BioResources 8 (2013) 4574–4592. [PDF](https://bioresources.cnr.ncsu.edu/BioRes_08/BioRes_08_3_4574_Pereira_Chem_Wood_Yield_Charcoal_3908.pdf) | Free to read, no licence seen in the file. Laboratory data |
| T | D. C. Ramos, doctoral thesis on eucalyptus charcoal for silicon production, Universidade Federal de Viçosa, 2018. [PDF](https://poscienciaflorestal.ufv.br/wp-content/uploads/2023/05/DIEGO-CORREA-RAMOS.pdf) | Free to read, no licence seen. Comparison only |
| G | Temmerman, Andrianirina, Richter, *Performances techniques et environnementales du four de carbonisation Green Mad Retort à Madagascar*, Bois et Forêts des Tropiques 340 (2019) 43–55. [DOI](https://doi.org/10.19182/bft2019.340.a31700), read as an Internet Archive copy | CC BY-ND 4.0. Facts only, nothing adapted. Field measurements |
| P | Pennise et al., *Emissions of greenhouse gases and other airborne pollutants from charcoal making in Kenya and Brazil*, J. Geophys. Res. 106 (2001) 24143–24155. [DOI](https://doi.org/10.1029/2000JD000041) | **Only the abstract was read**, in the [Duke University record](https://scholars.duke.edu/publication/1114128). Publisher's copyright. Facts only |
| K | Kammen, Lew, *Review of Technologies for the Production and Use of Charcoal*, 1 March 2005, Table 5, p. 9. [PDF](https://rael.berkeley.edu/old-site/Kammen.charcoal.pdf) | Free to read, no licence seen. It cites a 1978 EPA report that we did not read |
| S | *Kiln-Furnace System: Validation of a Technology for Producing Charcoal with Less Environmental Impact in Brazil*, Forests 15 (2024) 645. [Article](https://www.mdpi.com/1999-4907/15/4/645) | CC BY 4.0 |
| A | US EPA, [AP-42, Section 10.7, Charcoal](https://www.epa.gov/sites/default/files/2020-10/documents/c10s07.pdf), September 1995. 1 lb/ton is taken as 0.5 kg/t, as printed there | US government work. Factors rated E, the lowest rating |
| B | US EPA, [background report for AP-42, Section 10.7](https://www.epa.gov/sites/default/files/2020-10/documents/b10s07.pdf), section 4.2.4 | US EPA publication, treated as US government work. Data rated D |
| AP | Aperam South America, [Aperam BioEnergia charcoal page](https://brasil.aperam.com/aperam-bioenergia-is-a-global-benchmark-in-terms-of-sustainability-and-high-performance-in-charcoal-production/), 27 February 2023 | Company copyright. Company claims |
| V1 | Vallourec, [press release](https://www.vallourec.com/news/vallourec-begins-plant-operations-for-the-production-of-biomass-charcoal-with-pioneering-technology/), 26 June 2024 (the page named in the issue) | Company copyright. Company claims |
| V2 | Vallourec Brazil, [news page](https://brazil.vallourec.com/en/?p=767), 5 June 2020 | As V1 |
| VP | [US 11,060,034 B2](https://patentimages.storage.googleapis.com/1a/22/e4/0947dd386d7560/US11060034.pdf), Vallourec Tubos do Brasil, 2021 | US patent text, typically free of copyright (USPTO terms). Applicant's description, no yields |

The Ullmann chapter named in the issue was not consulted, and no licensed database was used.

**Atomic masses** (calculation convention): C 12.011, H 1.008, O 15.999, N 14.007.
