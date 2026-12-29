# Cleansing agents: phosphate-free dishwasher tablet

**Unreviewed discovery brief for [#924](https://github.com/ChemE-as-Code/process-library/issues/924) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** a pressed, single-phase, phosphate-free tablet for household dishwashers, 20 g, wrapped singly and packed in a carton.
- **Reference route:** granulate the builders with water and surfactant, dry the granules in a fluidised bed, mix in the bleach and enzymes, press, wrap. There is no intended chemical conversion.
- **Main result:** 1 t of tablets takes **1,000 kg of ingredients**, 58% of it soda ash and percarbonate, plus about **68 kg of granulation water** (*calculated*). This is a floor: the net powder loss is **OPEN**.
- **Energy:** the only figure found for making this product is **2.0 GJ/t**, from a 1995 study (2). Current practice is probably lower, but no open plant figure was found.
- **Deployment:** Dalli-De Klok in Heerde, the Netherlands, stated a **nameplate capacity of nearly 45,000 t/a** for dishwasher and laundry tablets together (3). Mifa in Switzerland was reported in 2019 to **sell 1,412 t/a** of dishwasher tablets (4).
- **Recommendation:** worth a small process entry once a plant energy figure or a dryer balance is found. The unit sequence can also serve laundry tablets (#1062).

"Cleansing agents" is a class of products, not one product. The page linked in the issue lists 426 products by function and does not define a grade (5).

## Why the dishwasher tablet

| Member of the title | Open evidence found | Decision |
| --- | --- | --- |
| **Dishwasher tablet** | Two named producers with tonnages (3, 4), a full recipe under CC BY 4.0 (1), a pressed example with process data (6) | **Selected** |
| Hand dishwashing liquid | A model recipe that is 84% water (1, table 65). No plant tonnage found | Second choice. It is blending and filling only, and its burden sits in the surfactants |
| All-purpose, glass, bathroom and toilet cleaners | A model recipe for all-purpose cleaner, 81% water (1, table 63). No plant tonnage found | Not selected, for the same reason |
| Laundry detergents | Not searched | Left to #1062 |
| Soap | Covered by the [soap brief](1688-soap.md) | Excluded as a duplicate |

Tablets also lead their own market. They made up on average 78% of dishwasher detergent sales in six European countries in 2012 (2, p. 74).

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Grade | Consumer automatic dishwasher detergent. EU law requires less than 0.3 g phosphorus per standard dose since 1 January 2017 (7). The recipe has no phosphorus-containing ingredient. |
| Dose | One 20 g tablet per wash (1, table 7) |
| Functional unit | **1,000 kg of net tablets, 50,000 pieces, wrapped and boxed, at the factory gate** |
| Feeds | Soda ash, sodium citrate dihydrate, percarbonate, GLDA, silicate, polymer, TAED, surfactants, enzymes, water |
| Out | Packed tablets, moist dryer air, filter dust, rejects, cleaning water |
| Inside | Weighing, granulation, drying, mixing, pressing, wrapping, boxing, dust collection and recycle |
| Outside | Making the ingredients and packaging, distribution, use in the dishwasher, wastewater treatment |
| Capacity and site | **OPEN**. One wrapping machine sets the scale of a line: at most 1,500 tablets/min (4), or 1.8 t/h at 20 g (*calculated*) |

GLDA is glutamic acid diacetate, a chelating agent. TAED is tetraacetylethylenediamine, a bleach activator.

```text
 soda ash, citrate, silicate,           moist air
 polymer, GLDA                              ^
        |                                   |
        v                                   |
   [granulator] ---> wet granules ---> [fluidised-bed dryer] <--- hot air
        ^                                   |
        |                                   v
 water, surfactants       percarbonate, --> [mixer] <--- recycled dust
                          TAED, enzymes      |           and broken tablets
                                             v                  ^
                                      [rotary press] -----------+
                                             |                  |
                                             v                  |
                        film, carton --> [wrap and box] --------+
                                             |
                                             v
                                   DISHWASHER TABLETS, 20 g
```

## Routes and demonstrated scale

Two kinds of evidence exist, and they do not overlap. The producers publish tonnages but not their granulation method. The patents describe methods but not plant output.

| Evidence of scale | Figure | Kind |
| --- | --- | --- |
| Dalli-De Klok, Heerde (3) | Nearly 45,000 t/a, dishwasher and laundry tablets. Page as archived on 14 August 2024 | Nameplate. Actual output and the dishwasher share are **OPEN** |
| Mifa, Switzerland (4) | 83 million tablets or 1,412 t/a, so 17.0 g each (*calculated*). Trade press, August 2019 | Sales, as told by the machine supplier |

At 20 g, the Heerde capacity equals 2.25 billion tablets a year (*calculated*). The producer's live page no longer gives the tonnage. It still names dishwasher tablets as a product of the site.

| Route | What is shown | Use here |
| --- | --- | --- |
| **Agglomeration, fluidised-bed treatment, post-mixing, rotary press** | Henkel example with commercial machine types: ploughshare mixer and rotary press at 35 kN (6, example 1). Batch size and output not stated | **Reference** |
| **Spray-dried co-granules, then pressing** | Pilot spray tower: slurry with 55% moisture dried to 12% (8, para. 84 and 89) | Rejected: evaporates about 0.96 kg water per kg of powder (*calculated*), against 0.08 kg here |
| **Dry mix pressed directly** | Comparison example: a different recipe gave weaker tablets, 90 N against 370 N, and powder stuck to the punch at higher force (6, example 2B) | Rejected on quality in that patent |
| **Polymer solution sprayed on soda ash and citrate, then mixing and pressing** | 20 g tablets pressed at 50 kN. Without citric acid, hardness was 203–220 N and friability 0.22–0.25% (9, para. 103) | Modern variant. The patent gives part of the recipe only |

## Reported operation of the reference route

From (6), columns 5–8:

1. **Granulate.** Example 1 charges 84.17 parts of builders, polymer, surfactant and enzyme with 7.0 parts of water.
2. **Treat with hot air** in a fluidised bed. Air temperature, residence time and final moisture are not given.
3. **Mix in the sensitive ingredients:** bleach, activator, enzymes and perfume.
4. **Press.** A rotary press applied 35 kN to 35 g tablets of 38 mm diameter and 18.1 mm height. That is 30.9 MPa (*calculated*), inside the preferred 30–100 MPa.
5. **Check strength.** Tablets broke at 370 N when fresh and at 320 N after one and two weeks.

The example uses perborate and a different recipe. We take only its sequence and its water ratio, and **ASSUME** that they suit the percarbonate recipe below.

## Balance per tonne of net tablets

**Recipe:** the ecological scenario in table 47 of (1), a report under CC BY 4.0. It is a model recipe that its authors defined from Ecolabel products on the market, not a plant recipe. It sums to exactly 100.0%.

**ASSUMED:**

- The recipe is the finished tablet as sold, with all ingredients in their delivered form.
- Bleach, activator and enzymes are added after drying. Everything else is granulated.
- Granulation water is 7.0 parts per 84.17 parts of granulator charge, as in (6).
- All of that water leaves in the dryer.
- Dust and broken tablets are recycled in full. The net loss is **OPEN**.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sodium carbonate | 434.8 | Net tablets | 1,000.0 |
| Sodium citrate dihydrate | 250.0 | Water in dryer air | 68.2 |
| GLDA, tetrasodium salt | 50.0 | | |
| Sodium silicate | 40.0 | | |
| Maleic/acrylic copolymer, sodium salt | 30.0 | | |
| Fatty alcohol ethoxylate | 7.5 | | |
| Fatty alcohol alkoxylate | 7.5 | | |
| *Granulator charge* | *819.8* | | |
| Sodium percarbonate | 150.0 | | |
| TAED, 92% active | 30.0 | | |
| Protease and amylase, 0.1 each | 0.2 | | |
| *Added after drying* | *180.2* | | |
| Granulation water | 68.2 | | |
| **Total** | **1,068.2** | **Total** | **1,068.2** |

All flows are *calculated*. **Closure residual: 0.0 kg**, by construction, because losses are assumed to be zero and the water out equals the water in. It does not confirm any plant's balance.

- **Water may stay in the tablet.** The patent wants 3–15% water in its tablets (6, claim 1). Soda ash alone could bind 73.9 kg of water as monohydrate, more than the 68.2 kg added (*calculated* limit, not a prediction). If none evaporated, the mix would hold 6.4% added water, and the ingredients would fall to 936 kg per tonne sold. The real case lies between the two.
- **Each 1% of net loss adds about 10 kg** of ingredients per tonne (*calculated*).
- **Range of granulation water:** the 5–10 parts allowed in (6, col. 4) give 49–97 kg/t.

### Packaging

The masses per 20 g dose are from (1, table 7).

| Item | g per tablet | kg/t |
| --- | ---: | ---: |
| Polypropylene flow wrap | 0.35 | 17.5 |
| Polyethylene shrink wrap | 0.18 | 9.0 |
| Cardboard box | 3 | 150.0 |
| **Total** | **3.53** | **176.5** |

A water-soluble polyvinyl alcohol film is the variant in (1, table 49).

### Energy

| Item | Per tonne | Status |
| --- | ---: | --- |
| Manufacturing, 1995 study | 2.04 GJ (565 kWh) | *Calculated* from 40.7 kJ per 20 g (2, p. 104). Energy carriers and included steps are not split |
| Average of all products, A.I.S.E. member plants, 2024 | 0.57 GJ (158 kWh) | Reported (10). Includes liquids. Comparison only |
| Evaporation of 68.2 kg water | 167 MJ (46 kWh) | *Calculated* latent heat at 25 °C, 2,443 kJ/kg (11) |
| Pressing work on the powder | at most 14 MJ (4 kWh) | *Calculated* bound, see below |
| Mixing, air heating, dust collection, wrapping, room drying | OPEN | No source |

- **The two reported figures differ by a factor of 3.6.** They cover different products and are about 30 years apart, so neither checks the other. Do not add the lower lines to the 1995 figure: it may already contain them.
- **The latent heat is a floor for complete drying.** It leaves out the heat lost with exhaust air and the heat of breaking hydrates.
- **Pressing bound:** 35 kN held over the whole 14.4 mm of travel, from the 950 g/l granule density to 18.1 mm height, for a 35 g tablet (6, example 1). The mixed powder is **ASSUMED** to have the granule density. Friction and machine drives are not included.

### Outlets

| Outlet | What is known |
| --- | --- |
| Moist dryer air | Up to 68 kg/t water. Air flow and dust load **OPEN** |
| Dust | Mifa connects its wrapping machine to an extraction system for tablet dust (4). Amount **OPEN** |
| Rejects | **OPEN**. Recycle is our assumption |
| Cleaning water | **OPEN** |

### What the data do and do not show

- **The base recipe does not close.** The same JRC report lists the common test recipe at 102.0% in table 64 and at 101.0% in table 47, where protease is 0.0% instead of 1%. We therefore use the scenario recipe.
- **The enzyme dose is uncertain.** The scenario has 0.01% of each enzyme and the base recipe 0.5% amylase. The two may use different bases, pure enzyme or commercial granules.
- **The delivered form of GLDA is not stated.** An aqueous solution would bring in extra water and change the dryer balance.
- **The patent example is not exact.** Its charge sums to 101.07 parts, and its tablet dimensions give 1.71 g/cm³ against the 1.75 stated.
- **The scenario's own dose is 19 g** (1, table 50). At 19 g, the unit would be 52,632 tablets and the packaging per tonne about 5% higher.

## Library overlap

Checked against `docs/discovery/`, `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/mappings.yaml` on 29 December 2026.

**No process, coverage entry or brief covers a dishwasher detergent or any other formulated cleaner.** No library process consumes one.

| Library item | Role | What it means here |
| --- | --- | --- |
| [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/soda-ash-1/DESIGN.md) | Largest feed | Makes light ash. The patent uses compacted ash, and densification is outside that process |
| [`sodium-percarbonate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-percarbonate-1/DESIGN.md) | Bleach | Design brief only. `lci/open` has a Tier 0 estimate |
| [Citric acid (#923)](923-citric-acid.md) | Upstream of citrate | Brief only. 250 kg of citrate dihydrate contains 163 kg of citric acid (*calculated*). Neutralisation to citrate is missing |
| [`polyacrylic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyacrylic-acid-1/DESIGN.md) | Nearest polymer | A homopolymer solution, not the dry maleic/acrylic copolymer |
| [`fatty-alcohol-ethoxylates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fatty-alcohol-ethoxylates-1/DESIGN.md) | Surfactant | Design brief only |
| `sodium-silicate`, `enzyme-preparation` in `lci/mappings.yaml` | Stand-ins | Open estimates exist. The silicate is water glass, not a detergent disilicate |
| [`polypropylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/DESIGN.md) | Film resin | Film making is not included |
| [`ldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ldpe-1/DESIGN.md), [`lldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lldpe-1/DESIGN.md) | Potential polyethylene shrink-wrap resin suppliers | The specific polyethylene grade is **OPEN**, so neither is selected. Film making is not included |
| Ethylenediamine in `chemicals/chemicals.yaml`, [`acetic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetic-anhydride-1) | Possible TAED feeds | No TAED process |
| Sodium citrate, GLDA, TAED, copolymer, detergent tablets | Missing | No registry entry. A process entry would have to add them |

## Open points

- **OPEN:** energy of a tablet plant, split into electricity and heat. This is the largest gap.
- **OPEN:** granule moisture after the dryer, air temperature and air flow.
- **OPEN:** net powder loss, reject rate, dust emission and cleaning water.
- **OPEN:** actual output of Heerde and its share of dishwasher tablets.
- **OPEN:** granulation method of any named plant. Producers may buy ready-made granules, which would remove the dryer from the site.
- **OPEN:** cleaning performance and storage life of the reference recipe as pressed here.
- **Not assessed:** percarbonate decomposition with moisture and heat, enzyme and alkaline dust exposure, dust explosion.

**Next deliverable:** a permit or environmental report of a tablet plant with annual tonnes, electricity, gas and dust emission. It would replace the 1995 energy figure and the zero-loss assumption.

## Source register

Facts are restated in our own words. Unless noted, no open licence was established.

1. Castellani et al., [Consumer Footprint: Basket of Products indicator on Household goods](https://eplca.jrc.ec.europa.eu/uploads/Consumer_BoP_householdgoods.pdf), EUR 29710 EN, European Union, 2019. **CC BY 4.0.** Table 7 (p. 19), tables 47–50 (pp. 100–102), tables 63–65 (pp. 148–149). Basis of the balance. Changes made: percentages converted to kg per tonne and grouped by process step. Its background dataset names and results were not used.
2. Arendorf et al., [Revision of EU Ecolabel criteria for detergents for dishwashers, preliminary report](https://web.archive.org/web/2018/http://susproc.jrc.ec.europa.eu/detergents/docs/DD%20Preliminary%20Report.pdf), European Commission, JRC, 2014. Figure 2 (p. 74) and section 4.4.2.2 (pp. 103–104), which takes the energy from Franke et al., 1995. That study was not read.
3. Dalli Group, [Heerde site page](https://web.archive.org/web/20240814015302/https://www.dalli-group.com/en/locations/dalli-de-klok-b.v.-heerde-niederlande.html), archived 14 August 2024. The company's own statement.
4. Theegarten-Pactec, [High-Performance Packaging of Dishwasher Tabs](https://www.theegarten-pactec.de/en/cases/dishwasher-tabs/), customer case on Mifa. The tonnage also appears in [verpacken-aktuell](https://verpacken-aktuell.de/de/2019/8/22/mifa-setzt-weitere-fpc-5-verpackungsmaschine-von-theegarten-pactec-ein-2343.html), August 2019, in German.
5. PCC Group, [Cleansing agents](https://www.products.pcc.eu/en/products/function/cleansing-agents/), product portal, read 29 December 2026.
6. [US 5,358,655](https://patentimages.storage.googleapis.com/77/66/d5/178eb9f26a1430/US5358655.pdf), Henkel, 1994. Columns 3–8, examples 1 and 2, claim 1.
7. [Regulation (EU) No 259/2012](https://www.legislation.gov.uk/eur/2012/259/annex), annex, entry 2.
8. [EP 0 741 776 B2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0741776NWB2/document.html), 2001. Paragraphs 84–90.
9. [EP 2 358 855 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2358855NWB1/document.html), Henkel, 2015, in German. Paragraph 103, examples E1 and E2.
10. A.I.S.E., [Charter KPI performance report 2025](https://aise.eu/app/uploads/AISE-Charter-KPI-performance-report-2025.pdf), p. 2, energy per tonne of production.
11. CODATA, [Key values for thermodynamics](https://www.codata.info/resources/databases/key1.html). Formation enthalpies of liquid and gaseous water, −285.830 and −241.826 kJ/mol.
12. [Ullmann's Cleansing Agents](https://doi.org/10.1002/14356007.a07_137), licensed discovery pointer only. No value, table, figure or wording taken from it.
