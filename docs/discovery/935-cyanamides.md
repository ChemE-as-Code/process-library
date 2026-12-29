# Calcium cyanamide from calcium carbide and nitrogen in a rotary furnace

[Issue #935](https://github.com/ChemE-as-Code/process-library/issues/935) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use ground technical calcium cyanamide with 24% total nitrogen as the reference case, made from purchased calcium carbide and nitrogen in a continuous rotary furnace.** It is the first product of the cyanamide family. Aqueous cyanamide and dicyandiamide are made from it and can follow as linked processes.

- **Scale is shown.** A works in Ningxia, China, with two 100,000 t/a rotary lines had its stacks measured for acceptance in December 2017 (1, PDF p. 174).
- **Calcium carbide is outside the boundary.** It has its own briefs, and it carries most of the energy of the chain.
- **Selling it as a fertiliser in the EU may soon be limited.** A draft regulation of 2026 would allow only granules, and only for professional users ([details](#eu-status)).

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. Nm³ is at 0 °C and 101.325 kPa. t is a metric tonne.

## Which product

| Product | Evidence that it is sold | Decision |
| --- | --- | --- |
| **Calcium cyanamide, ground technical powder** | Planned for sale at 50,000 t/a (1, PDF pp. 126, 172) | **Selected.** One reaction step, no water, and the feed of the other two |
| Calcium cyanamide, granulated fertiliser | Perlka, 19.8% total nitrogen, of which 1.8% is nitrate (2) | Variant. It adds a nitrate and a granulation step for which no open data were found |
| Aqueous cyanamide, 30% or 50% | 11,000 and 4,000 t/a, built and accepted at the same Ningxia site (1, PDF p. 109) | Later process, fed by this one |
| Dicyandiamide | 25,000 t/a at Schalchen, Germany (3) | Later process, fed by this one |

### Selected grade

| Property | Value | Basis |
| --- | --- | --- |
| Total nitrogen | 24.0 wt% | The impact report expects 24% from a rotary furnace (1, PDF p. 168). Two patent runs gave 24.95% and 24.55% (4) |
| Minimum for the top grade | 20.0 wt% nitrogen | Quality table in (1, PDF p. 133); lower grades 19.0 and 17.0 wt% |
| Residual calcium carbide | At most 0.2 wt% in the top grade; 0.1 wt% in the balance | Limit from (1, PDF p. 133). The patent runs gave 0.12 and 0.05 wt% (4) |
| Form | Black powder, ground to about 40 mesh | (1, PDF pp. 133, 169) |

- **The report gives two quality tables.** The one for its product (1, PDF p. 126) also asks for 20 wt% nitrogen in the top grade, counted as "effective" nitrogen, but allows 1.5 wt% carbide. The one we use (1, PDF p. 133) is for calcium cyanamide as a feed and is stricter on carbide. The patent runs meet it.
- **The current Chinese standards were not read.** HG/T 2427-2021 covers the fertiliser grade and HG/T 5922-2021 the industrial grade. Their limits are **OPEN**.

### EU status

- **The draft.** The Commission sent draft D106531/05 to the Council in October 2026. It would end sales to the general public, and allow professional use only as granules, with labelling and rules for application. The sales limits would start two years after entry into force (5).
- **What it means here.** The powder selected here could then not be sold as a fertiliser in the EU. Industrial use as a raw material is not covered by the draft, which addresses fertiliser use only.
- **Why not a full ban.** The draft says about 40% of EU output goes into the fertiliser and about 50% into specialty chemicals, all from one site. A full ban could end EU production (5, recital 20).
- **Adoption is OPEN.** We found no publication in the Official Journal by 29 December 2026.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Carbide and nitrogen, continuous rotary furnace** | Two lines of 100,000 t/a in Ningxia, with stack tests in 2017 (1, PDF p. 174). Trostberg, Germany, started its first rotary furnace in the 1950s and later added eight production furnaces (6) | 1,000–1,150 °C with fluorspar and recycled product (4); about 900 °C in (1, PDF p. 169) | **Selected** |
| Carbide and nitrogen, settling furnace | **OPEN** as plant size. The report calls it mature, with 24% nitrogen in the product (1, PDF p. 168) | Dust is harder to contain than in the rotary furnace (1, PDF p. 168) | Not selected |
| Carbide and nitrogen, finished at 20–100 kg/cm² | **OPEN**. Patent examples only | Raised the total nitrogen yield from 92.5% to 98.4% in one example (7) | Not selected |
| Urea with lime or limestone | Trial with 1,400 kg of reaction mixture, fed at 100 kg/h (8, Example 3) | Two steps, up to 500 °C and then 600–900 °C. No carbide, but it releases ammonia | Alternative without carbide |
| Lime with ammonia and carbon monoxide | **OPEN**. Patent abstract only | 600–750 °C, with a separate step to remove carbonate (9) | Not selected |
| Lime with hydrogen cyanide | **OPEN**. Named in the issue comments; no open source read | None | Not selected |
| Aqueous cyanamide from calcium cyanamide, water and carbon dioxide | Trostberg: 5,000 t/a in 1972, doubled in the 1980s and quadrupled in the 1990s (10) | Water frees the cyanamide and carbon dioxide binds the calcium as carbonate | Downstream product |
| Dicyandiamide by dimerisation of cyanamide | Schalchen: 25,000 t/a (3). Ningxia: 20,000 t/a under construction in the report (1, PDF p. 109) | Hydrolysis, calcium removal, filtration, dimerisation, crystallisation, drying (1, PDF p. 109) | Downstream product |

**Why the rotary furnace.** It is continuous, it is proven at the largest scale found, and it is the only route with a feed list, equipment list and emission data in one open document. That document (1) describes a planned 50,000 t/a line. Its feeds are design values, not measurements.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of ground calcium cyanamide at 24.0 wt% total nitrogen, in the product silo | Selected |
| Capacity | 50,000 t/a in 7,200 h/a, or 6.94 t/h | Capacity from (1). Hours *calculated* from its dust rates (1, PDF p. 176) |
| Calcium carbide | 80 wt% CaC₂, 15 wt% CaO, 5 wt% other minerals | CaC₂: the report's grade of 300 L/kg gas at 20 °C equals 79.9 wt% (*calculated*). The split of the rest is **ASSUMED** |
| Nitrogen | At least 99.99 vol%, dry | (1, PDF p. 168). Oxygen and moisture limits are **OPEN** |
| Nitrogen supply | 400 Nm³ per t of product | (1, PDF p. 168), see [nitrogen demand](#nitrogen-demand) |
| Fluorspar | 0.7 parts per 79.3 parts of carbide, taken as pure CaF₂ | (4, Example 1) |

**Inside:** carbide crushing and grinding, fluorspar dosing, rotary furnace, cooler, product grinding, product silo, bag filters, return of product and dust.

**Outside:** calcium carbide, nitrogen production, granulation, cyanamide and dicyandiamide, packing and use.

```text
 calcium carbide   fluorspar        nitrogen (ASU, outside)
        |              |                 |
        v              v                 |
 [1 Crush + grind, under nitrogen] <-----+
        |                                |
        v                                v
 [2 Rotary furnace, about 1,000 C] <-----+
        |             |        ^
        | solids      |        +---- fine product, to hold temperature
        v             |                        |
 [3 Cooler]           +--> hot off-gas         |
        |                  (N2 + dust)         |
        v                       |              |
 [4 Crush + grind] -------------|--------------+
        |                       v
        |                 [5 Bag filters] --> stacks: N2, air, dust, fluoride
        |                       |
        |                       +--> dust back to feed or product
        v
 [6 Silo] --> 1 t calcium cyanamide, 24% N
```

This outline is our own arrangement. The nitrogen blanket on carbide grinding is **ASSUMED**. In (4) the ground mix is blown into the furnace with nitrogen.

- **The reaction heats itself.** Returned product dilutes the carbide and holds the temperature (4, 11). One patent run fed 2 t/h of product with 3.3 t/h of carbide (11).
- **Caking on the furnace wall is the main operating problem.** Finer returned product (11) or compacted feed (4) reduces it.
- **There is no process wastewater** (1, PDF p. 177).

## Mass balance per tonne

**Reaction:** CaC₂ + N₂ → CaCN₂ + C

**Nitrogen check.** Pure CaCN₂ holds 28.014 / 80.103 = 34.97 wt% nitrogen. A product with 24.0 wt% therefore contains 240.0 / 0.3497 = **686.3 kg of CaCN₂ per tonne**. The rest is carbon, lime, minerals and fluorspar.

### Assumptions

- All product nitrogen is in CaCN₂ (**ASSUMED**). One patent reports about 5% of the fixed nitrogen in a form insoluble in water (7).
- Carbide that does not form CaCN₂ or stay in the product is oxidised by leaking air: CaC₂ + ½ O₂ → CaO + 2 C (**ASSUMED**). The real side reactions are **OPEN**.
- Leaking air is 21 vol% oxygen and 79 vol% nitrogen (**ASSUMED**). All its oxygen reacts.
- All solids end in the product. Dust is returned; the small stack loss is listed [separately](#dust-and-off-gas).
- Atomic masses: Ca 40.078, C 12.011, N 14.007, O 15.999, F 18.998.

With these rules, 24.0 wt% nitrogen needs **92.4% conversion of CaC₂ to CaCN₂** (*calculated*). The two patent runs report yields of 93.7% and 93.3% (4).

### Screening case

Moles per tonne: 9.267 kmol CaC₂ fed, 8.567 kmol to CaCN₂, 0.684 kmol oxidised, 0.016 kmol left over.

| In | Calculation | kg |
| --- | --- | ---: |
| Calcium carbide, 80 wt% | 9.267 × 64.100 / 0.80 | 742.5 |
| Nitrogen | 400 / 22.414 × 28.014 | 499.9 |
| Air leak, oxygen | 0.684 × 15.999 | 10.9 |
| Air leak, nitrogen | 0.342 × 79/21 × 28.014 | 36.0 |
| Fluorspar | 742.5 × 0.7 / 79.3 | 6.6 |
| **Total in** | | **1,296.0** |

| Out | Calculation | kg |
| --- | --- | ---: |
| CaCN₂ | 8.567 × 80.103 | 686.3 |
| Free carbon | (8.567 + 2 × 0.684) × 12.011 | 119.3 |
| Lime | 111.4 from the carbide + 0.684 × 56.077 | 149.7 |
| Other minerals | 5% of 742.5 | 37.1 |
| Fluorspar | as fed | 6.6 |
| Residual CaC₂ | 0.1 wt% | 1.0 |
| **Product** | | **1,000.0** |
| Off-gas, nitrogen | 499.9 + 36.0 − 240.0 | 296.0 |
| **Total out** | | **1,296.0** |

| Element | In, kg | Out, kg | Residual, kg |
| --- | ---: | ---: | ---: |
| Total | 1,296.0 | 1,296.0 | 0.0 |
| Calcium | 451.0 in carbide + 3.4 in fluorspar | 454.4 in product | 0.0 |
| Carbon | 222.6 | 102.9 in CaCN₂ + 119.3 free + 0.4 in CaC₂ | 0.0 |
| Nitrogen | 499.9 + 36.0 | 240.0 in product + 296.0 in off-gas | 0.0 |
| Oxygen | 31.8 in lime + 10.9 from air | 42.7 in lime | 0.0 |

Oxygen in the other minerals is not counted. Hydrogen is not balanced because no water is used; moisture in the feeds is **OPEN**. The zero residuals follow from the rules above. They show that the arithmetic is consistent, not that a plant performs this way.

### Checks against other data

| Quantity | This balance | Independent value |
| --- | ---: | --- |
| Carbide per t of product | 743 kg | 770 kg in the design (1, PDF p. 172), 3.7% more. One patent puts losses in grinding and handling at about 2% (7) |
| Free carbon, scaled to 19.8% nitrogen | 9.8 wt% | About 10 wt% in Perlka (2) |
| All calcium as CaO, scaled to 19.8% nitrogen | 52 wt% | Over 50 wt% (2) and 48 wt% (12) for Perlka |

The scaling treats Perlka as diluted furnace product and ignores its nitrate salt, so the last two rows are rough.

**The patent runs do not fit fully.** Their carbide was about 79 and 78 wt% CaC₂ (*calculated*). At the reported yields our rules give 24.0 and 23.6 wt% nitrogen, but the patent reports 24.95 and 24.55 wt%. Matching these would need about 97% conversion. The yield may count grinding losses, or some solids may leave as dust. This is **OPEN**.

### Sensitivity

Product grade, with 80 wt% carbide:

| Total nitrogen, wt% | CaCN₂, kg | Conversion | Carbide, kg | Nitrogen bound, kg (Nm³) |
| ---: | ---: | ---: | ---: | ---: |
| 20.0 (top-grade minimum) | 571.9 | 75.6% | 756.7 | 200.0 (160) |
| 22.0 | 629.1 | 83.9% | 749.6 | 220.0 (176) |
| **24.0** | **686.3** | **92.4%** | **742.5** | **240.0 (192)** |
| 24.95 (best patent run) | 713.4 | 96.5% | 739.1 | 249.5 (200) |

Nitrogen in the product, wt%, for a given carbide and conversion:

| CaC₂ in the carbide | 88% | 93.5% | 97% |
| ---: | ---: | ---: | ---: |
| 76 wt% | 22.1 | 23.3 | 24.1 |
| 78 wt% | 22.5 | 23.8 | 24.6 |
| **80 wt%** | 23.0 | 24.2 | 25.1 |
| 82 wt% | 23.4 | 24.7 | 25.5 |

**Carbide use per tonne hardly changes, but the nitrogen content does.** Lost conversion shows up as a weaker product. Results should therefore also be given per kg of nitrogen: 3.09 kg of carbide in the base case, 3.78 kg at 20 wt%.

## Nitrogen demand

Only 192 Nm³ per tonne is bound. The rest carries feed into the furnace and leaves with the off-gas.

| Source | Nm³ per t of product |
| --- | ---: |
| Bound at 24.0 wt% nitrogen | 192 |
| Patent run of 1988, 550–700 Nm³/h (4) | 294–374 |
| Patent run of 1960, 1,650–1,700 m³/h (11), gas conditions not stated | 371–382 |
| **Design text (1, PDF p. 168)** | **400** |
| Design mass balance, 28,125 t/a (1, PDF p. 172) | 450 |

The patent rows are *calculated* with our 742.5 kg of carbide per tonne. The report also states a need of 5,600 m³/h, about twice what 400 Nm³/t gives at 7,200 h/a. It does not explain this.

## Dust and off-gas

Design values from (1, PDF pp. 172–177), divided by 50,000 t/a:

| Stream | Per t of product |
| --- | ---: |
| Dust caught in bag filters and returned | 45 kg |
| Dust to air from three stacks | 0.46 kg |
| Fluoride to air | 0.002 kg |
| Off-gas in the design mass balance | 307 kg, against 296 kg here |

- **The dust figures come from tests at the larger Ningxia works.** Stack dust there was 8–15 mg/m³. Fluoride was not detected; the report assumed 1% of the dust.
- **Filter efficiency is a design value** of 99%.
- **The design balance counts returned dust as an outlet**, although its text sends the dust back. We do not copy that.
- **Ammonia is missing from (1).** Alzchem reports that it cut ammonia emissions of its Perlka plant by more than 80% between 1989 and 2000 (12), so some is formed. The amount is **OPEN**.
- **The main reaction releases no CO₂.** Off-gas analysis, including CO, acetylene and cyanides, is **OPEN**.

## Energy

- **Reaction heat: about 2.5 GJ per tonne**, or 4.8 MW at 6.94 t/h (*calculated* from −69.0 kcal/mol (13)). This is a tertiary source and needs a better one.
- **Planned energy use of the product: 42.75 kg of coal equivalent per tonne** (14), or 1.25 GJ (*calculated* at 29.3 MJ/kg). If it were all electricity, it would be 348 kWh. The split, and whether nitrogen production is included, are **OPEN**.
- **Furnace demand on its own is OPEN.** This covers start-up fuel, drives, cooling and wall losses.
- **Heat can be recovered.** Trostberg heats buildings with heat from its calcium cyanamide production (15).
- **Carbide dominates.** At 3,200 kWh per tonne of carbide ([#883 brief](883-calcium-carbide.md)), the carbide for one tonne takes about 2,380 kWh of electricity. That brief's range of 0.79–1.22 t CO₂ per tonne of carbide adds 0.59–0.91 t (*calculated*). Neither belongs to this process, but a life cycle assessment must include both.

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/open/`. **No library process makes calcium cyanamide, cyanamide or dicyandiamide**, and none has a coverage entry.

| Entry | Relation |
| --- | --- |
| [#883 brief](883-calcium-carbide.md), [#887 brief](887-calcium-carbide.md) | **Carbide supply; no process exists yet.** Both use 80 wt% CaC₂, as here. This case needs 37,100 t/a, slightly more than the 35,000 t/a assumed in #883 |
| `lime-1` | Lime for the carbide furnace, not for this process |
| `asu-1` | **Fits as a nitrogen source.** This case needs 2,780 Nm³/h, or 28% of its 10,000 Nm³/h. That gas has at most 10 ppm oxygen at 8 barg |
| [On-site nitrogen brief](1646-on-site-nitrogen-generation.md) | Its adsorption unit is an alternative only if it reaches 99.99%. The Ningxia report rejected adsorption for purity (1, PDF p. 168) |
| `ammonium-sulfate-1`, `npk-fertilizers-1`, `urea-1` | Neighbouring nitrogen fertilisers. Compare per kg of nitrogen. `urea-1` would also feed the route without carbide |
| [Thiourea brief](1684-thiourea.md) | **Possible user.** It asks for calcium cyanamide without detectable carbide, stricter than the 0.1 wt% here |
| `lci/open`: `calcium-carbide-electric-arc-furnace` | Screening dataset for the carbide |
| `lci/open`: `dicyandiamide-calcium-carbide-cyanamide` | Existing estimate of the full chain at 100% yield. Our 92.4% conversion alone would raise its carbide use by about 8% |
| `sodium-cyanide-1` | No link. It uses hydrogen cyanide, not calcium cyanamide |

## Hazards to address in a design

**Not assessed.** This is a starting list.

- **Acetylene.** Carbide in the feed or product forms acetylene with water or moist air. Water taken up during storage may cause an explosion (16). Grinding, silos and filters must stay dry and inert.
- **Transport class.** Material with more than 0.1% carbide is listed as UN 1403, dangerous when wet (16). The top-grade limit of 0.2% is above this threshold, and our 0.1% is right at it.
- **Runaway temperature.** The reaction is strongly exothermic. Loss of the returned product stream or of nitrogen control needs its own study.
- **Nitrogen.** Asphyxiation risk around the furnace, silos and filters.
- **Product dust.** It is harmful if swallowed, damages eyes and may cause skin allergy. Alcohol must be avoided before, during and after handling (12).
- **Ammonium nitrate.** Keep it apart from the product (2).

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. Measured feeds and product analyses from a running rotary furnace, with a carbon and calcium balance.
2. Furnace energy: start-up fuel, drives, fans, grinding and cooling water.
3. Off-gas flow and composition, including ammonia, and measured filter performance.
4. An explanation of the gap between yield and nitrogen content in the patent runs.
5. Actual nitrogen consumption, and limits for oxygen and moisture.
6. The current standards HG/T 2427-2021 and HG/T 5922-2021, and the final text of the EU restriction.
7. A decision on whether carbide is bought in or linked to a future library process.

**For Tier 2** (flowsheet and simulation):

1. Rate of nitrogen uptake against temperature, particle size and fluorspar content.
2. Side reactions and the limit set by decomposition at high temperature.
3. A sourced heat of reaction and heat capacities for an energy balance of the furnace.
4. Returned product flow needed to hold the temperature.
5. Cooler duty, heat recovery and dust loading.
6. Data for granulation with a nitrate, if the EU fertiliser grade is wanted.
7. A hazard study for carbide grinding and storage.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026. PDF page numbers count from the first page of the file. Chinese and German texts are our own reading. Patents were read as machine text on Google Patents.

| No. | Source | Read |
| --- | --- | --- |
| 1 | Ningxia Jinhua Chemical, [environmental impact report, carbide and cyanamide project, phase 2](https://www.huinong.gov.cn/zwgk/fdzdgknr/shgysyjsly/sthjbh/202111/P020220407732683595619.pdf) (in Chinese) | PDF pp. 109–112, 122–126, 133, 168–177 |
| 2 | Alzchem, [Perlka technical data sheet](https://www.alzchem.com/fileadmin/Produktkatalog/datenblatt/TDS_Perlka_english_022022.pdf), February 2022 | Whole sheet. Trade literature |
| 3 | Alzchem, [dicyandiamide page](https://www.alzchem.com/en/brands/dicyandiamide/) | Paragraph on capacity. Trade literature |
| 4 | SKW Trostberg, [US 4,849,197](https://patents.google.com/patent/US4849197A/en), 1989 (filed 1988) | Description and Examples 1 and 2 |
| 5 | Council of the EU, [document 15249/26](https://data.consilium.europa.eu/doc/document/ST-15249-2026-INIT/en/pdf) and its [annex](https://data.consilium.europa.eu/doc/document/ST-15249-2026-ADD-1/en/pdf), 3 November 2026 | Recitals and annex |
| 6 | Evonik, [history of the Trostberg site](https://history.evonik.com/en/predecessor-companies/skw-trostberg/trostberg) | Section on the 1950s |
| 7 | Société Belge d'Électrochimie, [US 2,900,233](https://patents.google.com/patent/US2900233A/en) | Description, Examples in part; the machine text is poor |
| 8 | [US 5,753,199](https://patents.google.com/patent/US5753199A/en), calcium cyanamide from urea | Description, Examples 1 to 3 |
| 9 | [GB 1,072,664](https://patents.google.com/patent/GB1072664A/en), calcium cyanamide from lime, ammonia and carbon monoxide | Abstract |
| 10 | Evonik, [history of cyanamide](https://history.evonik.com/en/predecessor-companies/skw-trostberg/cyanamide) | Sections on 1962–1990s |
| 11 | Süddeutsche Kalkstickstoff-Werke, [US 3,051,549](https://patents.google.com/patent/US3051549A/en), 1962 (filed 1960) | Description and Examples 1 and 2 |
| 12 | Alzchem, [Perlka product page](https://www.alzchem.com/en/brands/perlka/product-calcium-cyanamide/) | Manufacture, composition, quality and safety. Trade literature |
| 13 | Wikipedia, [calcium cyanamide](https://en.wikipedia.org/wiki/Calcium_cyanamide) | Reaction enthalpy only |
| 14 | Ningxia Department of Industry and Information Technology, [energy review of the same project](https://gxt.nx.gov.cn/zwgk/fdzdgknr/zdlygk/gyjn/202208/t20220809_3664621.html), March 2022 (in Chinese) | Whole letter |
| 15 | Alzchem Group, [annual report 2025](https://www.lobbyregister.bundestag.de/media/e8/67/792376/Alzchem-Geschaeftsbericht-2025s-10.pdf) (in German) | Paragraphs on heat recovery and on the restriction |
| 16 | NOAA CAMEO Chemicals, [calcium cyanamide with more than 0.1% calcium carbide](https://cameochemicals.noaa.gov/chemical/303) | Hazard and reactivity sections |

**Not read:** Ullmann and Kirk-Othmer, both titled Cyanamides (leads from the issue, not accessed); the ECHA restriction dossier (the site refused access); the acceptance report of the larger Ningxia works, cited only through (1); HG/T 2427-2021 and HG/T 5922-2021, known only from search results.
