# Wool scouring: greasy fleece to clean dry fibre

**Unreviewed discovery brief for [#820](https://github.com/ChemE-as-Code/process-library/issues/820) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**Recommendation: model aqueous multi-bowl scouring of crossbred (coarse) wool with a dirt-removal and grease-recovery loop, followed by flocculation of the scour effluent and off-site biological treatment.** The base case is Mill H in the 2003 EU reference document [1]. It is an unnamed European mill, and the only coarse-wool mill there that reports water, recycle, detergent, grease and effluent load together.

Numbers in brackets point to the source register. **ASSUMED** marks our own choices, *calculated* marks results worked out here, and **OPEN** marks missing data.

Four results shape the model:

- **1 t of clean wool takes about 1.43 t of greasy wool** (*calculated*, a yield of 70%).
- **Only a quarter of the grease is sold.** That is 19 kg per tonne of clean wool. More than twice as much leaves in the effluent.
- **The raw effluent carries about 318 kg of COD per tonne of clean wool.** On-site flocculation cuts this to 86 kg, and sewage treatment to about 17 kg.
- **The survey data are from 1997–98.** Current plant data are the main gap.

## Basis and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of scoured, dried, pressed wool | Scope of #820 |
| Product moisture | 12% of the wet mass | **ASSUMED**. A solvent plant's product has 10.7%, *calculated* from [1, p. 152]. |
| Residual grease | 0.5% | **ASSUMED** within the 0.4–1.0% regarded as optimal [1, p. 256] |
| Residual dirt and suint | 0.5% | **ASSUMED**. The solvent plant leaves 0.55%, *calculated* from [1, p. 152]. |
| Feed | Greasy crossbred wool, composition below | [1, p. 28] |
| Inside | Opening and blending, scouring, squeezing, rinsing, drying, pressing, grease and dirt recovery, on-site effluent treatment | Scope of #820 |
| Effluent route | Sewer and municipal biological treatment, shown as a separate step | Mill H [1, p. 146] |
| Upstream, outside | Sheep farming, shearing, classing, transport | Choice |
| Downstream, outside | Carbonising, carding, combing, dyeing, spinning, lanolin refining | Choice |

**Carbonising is left out.** It soaks scoured wool in acid to destroy plant matter that mechanical cleaning cannot remove [1, p. 49]. Only some lots need it, so it should be a separate process.

### Greasy wool composition

| Component | Crossbred, reference | Merino, alternative | Source |
| --- | ---: | ---: | --- |
| Grease | 5% | 13% | [1, p. 28] |
| Suint (dried sweat salts) | 8% | 8% | [1, p. 28] |
| Dirt | 15% | 15% | [1, p. 28] |
| Moisture | 9.4% | 9.4% | **ASSUMED** for both, *calculated* from the solvent plant's feed [1, p. 152] |
| Vegetable matter | 2% | 2% | **ASSUMED** for both, from an Australian average [3, p. 2] |
| Dry clean fibre | 60.6% | 52.6% | *Calculated* by difference |

Real lots vary widely: grease 2–25%, suint 2–12%, dirt 5–45% and clean fibre 40–90% [1, p. 19].

## Industrial evidence

WoolWorks in New Zealand is the commercial case named in #820. Its published steps are inspection and removal of plant matter, scouring in large bowls with biodegradable detergent, squeezing, drying, testing and pressing [4]. It washes more than 100,000 t/a at three sites, from superfine merino to crossbred [5]. The Awatoto site handles more than half of New Zealand's wool [6].

At the Washdyke site, wool passes through three heated bowls on each of two scour lines. An 8 MW electric boiler has replaced a coal boiler. A heat pump recovers heat from wastewater at 35 °C and delivers water at 85–90 °C [5].

WoolWorks publishes no water, energy, grease or effluent figures that we could find. It therefore supports the route and scale, while Mill H supplies the numbers. Crossbred wool as the reference is our choice (**ASSUMED**).

## Routes

| Route | Evidence | Decision |
| --- | --- | --- |
| Aqueous bowls without a recovery loop | Mill C: 13.2 l of water per kg of greasy wool, no grease recovered [1, p. 139] | Not selected, because #820 asks for grease recovery |
| **Aqueous bowls with dirt and grease loops, then flocculation** | Mill H [1, pp. 139 and 146] | **Reference** |
| Loops, then effluent evaporation and incineration | Mill N, 65,000 t/a. The incinerated residue covers the energy of the evaporator system. It was the only such plant known in 2003 [1, pp. 275–279]. | Best alternative for low discharge. Whether it still runs is **OPEN**. |
| Solvent scouring with trichloroethylene | Wooltech, one plant in Trieste, up to 500 kg/h of clean wool [1, pp. 152 and 282–283] | Not selected: rare, and the solvent is persistent and hazardous |

Current EU rules expect grease recovery and partial water recycling as standard practice [2, BAT 31].

## Process chain

| Step | Reference value | What sets the flow |
| --- | --- | --- |
| Opening, dusting, blending | Removes half of the vegetable matter and 1% of the fibre (**ASSUMED**) | Feed dirt and machine severity. Mills report 6–200 kg of dust per tonne of greasy wool [1, p. 151]. |
| Scouring | 4–8 bowls in counter-current [1, p. 24], at 55–70 °C [1, p. 25] | Grease melts near 40 °C, and non-ionic detergents weaken below 60 °C [1, p. 25] |
| Detergent | 8.0 g per kg of greasy wool | Mill H [1, p. 139]. Alcohol ethoxylate is **ASSUMED**, the type used by seven of twelve scourers [1, p. 142]. |
| Alkali (builder) | 1.0 g per kg of greasy wool | Mill H [1, p. 139]. Sodium carbonate is **ASSUMED**, used by eight of twelve scourers [1, p. 142]. |
| Fresh water | 4.57 l per kg of greasy wool | Mill H, net [1, p. 139] |
| Water recycled through the loops | 5.71 l per kg of greasy wool | Mill H [1, p. 139] |
| Grease recovery | 13 g per kg of greasy wool, or 25% of the grease | Mill H [1, p. 139]. Primary centrifuge, then one or two more to give dry grease [1, p. 26]. |
| Dirt removal | 50% of the dirt, plus 10% of the grease, as sludge at 50% solids | Planning values in [1, p. 435], applied to Mill H (**ASSUMED**) |
| Rinsing, last bowl | 60–65 °C | Optimum above about 500 kg/h of wool, because hot wool squeezes drier [1, p. 280] |
| Final squeeze | 50% moisture | **ASSUMED** midpoint of 40–60% [1, p. 25] |
| Drying | Hot air, to 12% moisture | Steam or direct gas heating, controlled by humidity or wool moisture [1, p. 25] |

## Screening balance

All flows are per tonne of clean wool and *calculated*.

### Greasy wool inlet

The product holds 880 kg of dry matter, including 10 kg of residual grease, dirt and suint. The other 870 kg is fibre and vegetable matter. Each kilogram of greasy wool supplies 0.606 × 0.99 + 0.02 × 0.5 = 0.610 kg of these:

870 / 0.610 = **1,426 kg of greasy wool**, a yield of 70.1%.

An EU industry estimate also uses a 70% average yield [1, p. 4]. The feed moisture matters: at 6% the inlet falls to 1,352 kg, and at 12% it rises to 1,489 kg.

### Dry matter

| kg per t clean wool | In | Product | Opening waste | Grease sold | Loop sludge | Effluent |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fibre | 864 | 856 | 9 | – | – | – |
| Vegetable matter | 29 | 14 | 14 | – | – | – |
| Grease | 71 | 5 | – | **19** | 7 | 41 |
| Dirt | 214 | 5 | – | – | 107 | 102 |
| Suint | 114 | 0 | – | – | – | 114 |
| **Total** | **1,292** | **880** | **23** | **19** | **114** | **257** |

Totals are rounded separately. The residual contaminant is counted as dirt. Detergent (11.4 kg) and alkali (1.4 kg) are extra and leave mainly in the effluent.

**The table closes because the effluent column is found by difference.** Its zero residual proves nothing. The water and COD checks below are the real tests.

### Water

| Item | kg per t clean wool | Arithmetic |
| --- | ---: | --- |
| Fresh water | 6,517 | 4.57 × 1,426 |
| Moisture in the greasy wool | 134 | 9.4% |
| **In** | **6,651** | |
| Left in the product | 120 | 12% |
| Evaporated in the dryer | 760 | 880 kg of water at 50% moisture, less 120 |
| In the loop sludge | 114 | 50% solids |
| **Effluent** | **5,656** | By difference |

Evaporation from the bowls is **OPEN** and would lower the effluent. The result is 3.97 l per kg of greasy wool. Mill H's discharge of 60 g/kg at 15,000 mg/l [1, p. 146] means 4.0 l/kg, so **the water balance agrees within 1%**.

### Effluent load

| COD | kg per t greasy wool | kg per t clean wool | Basis |
| --- | ---: | ---: | --- |
| **Raw effluent, reported** | **223** | **318** | Mill H, scour 218.5 and rinse 4.46 [1, p. 139] |
| Raw effluent, from our balance | 198 | 283 | *Calculated* with the COD factors for grease, suint and dirt in [1, p. 27] |
| **Residual, reported − balance** | **25** | **35** | **11% of the reported load** |
| After on-site flocculation | 60 | 86 | Mill H, 73% removed (*calculated*) [1, p. 146] |
| After sewage treatment | 12 | 17 | The source assumes 80% removal, not measured [1, pp. 145–146] |

The source's own estimate for this layout is 203 kg per tonne of greasy wool [1, p. 435], close to our 198. Detergent is not in the COD factors and explains part of the residual. In our balance, grease gives 43% of the COD, suint 33% and dirt 23%. Suint dissolves and does not flocculate [1, p. 436], so it needs biological treatment or evaporation.

**BOD is OPEN for Mill H.** A screening value is 137 kg per tonne of clean wool, using the BOD/COD ratio of 0.43 at Mill N in 1982, after settling and grease recovery (*calculated* from [1, p. 278]). A patent's general figures of 7,000 mg/l and 10–20 l per kg [7, col. 1] give 100–200 kg on the same basis.

### Sludge

The loop gives 114 kg of dry solids, or 228 kg wet. Mill H reports 145 kg of dry sludge per tonne of greasy wool [1, p. 146], which is 207 kg per tonne of clean wool. We read this as loop and flocculation sludge together (**ASSUMED**), which leaves 93 kg for flocculation. Flocculant use at Mill H is **OPEN**. The survey range is 18–85 kg per tonne of greasy wool [1, p. 151].

### Merino alternative

The same method, with water, detergent and grease recovery from fine-wool Mill G [1, p. 138], shows how strongly the wool type matters.

| Per t clean wool | Crossbred, Mill H | Merino, Mill G |
| --- | ---: | ---: |
| Greasy wool, kg | 1,426 | 1,639 |
| Grease in the feed, kg | 71 | 213 |
| Grease recovered, kg | 19 | 44 |
| Fresh water, m³ | 6.5 | 4.9 |
| Detergent, kg | 11.4 | 9.8 |
| Raw effluent COD from our balance, kg | 283 | 614 |

Mill G does not report its raw COD, so the last merino figure is unchecked against a plant. The source's planning estimate of 352 kg per tonne of greasy wool [1, p. 436] gives 577 kg.

### Grease recovery against benchmarks

| Source | kg per t greasy wool |
| --- | ---: |
| EU performance level, coarse wool, above about 35 μm [2, Table 1.8] | 10–15 |
| **Reference case, Mill H** | **13** |
| Fine-wool mills in the survey, centrifuge only [1, p. 142] | 22–42 |
| EU performance level, extra-fine and superfine wool, below about 20 μm [2, Table 1.8] | 50–60 |

The reference case still fits the 2022 level for coarse wool. The older fine-wool mills fall short of the level for superfine wool, though the wool types do not match exactly. Centrifuges mainly recover unoxidised grease, which limits the yield [1, p. 273].

## Energy

Mill H's energy use is not reported. The base case uses the source's figure for a well-run medium or large plant.

| Item | Per kg greasy wool | Per t clean wool | Basis |
| --- | ---: | ---: | --- |
| **Heat** | 3.5 MJ | **5.0 GJ** | [1, p. 281] |
| **Electricity** | 0.75 MJ | **297 kWh** | **ASSUMED** from a total of 4–4.5 MJ, less the heat [1, p. 281] |

| Share of the heat | GJ per t clean wool | Basis |
| --- | ---: | --- |
| Evaporating 760 kg of water in the dryer | 1.86 (37%) | At 2.45 MJ/kg (**ASSUMED**) |
| Heating fresh water from 10 to 60 °C | 1.36 (27%) | 0.209 MJ/l [1, p. 280], with no heat recovery |
| Dryer exhaust, bowl surfaces, boiler and other losses | 1.77 (35%) | By difference, **OPEN** |

**Squeezing drives the dryer duty.** At 40% moisture after the press, evaporation takes 1.14 GJ. At 60% it takes 2.94 GJ.

| Check | MJ per kg greasy wool | Comment |
| --- | ---: | --- |
| Base case | 4.25 | Heat and electricity |
| Bowls with a loop, 1988 estimates [8, report p. 4] | 3.3–4.1 | Best practice, not measured |
| Eleven UK mills, 1998 [1, p. 143] | 4.28–19.98, average 9.29 | Mill survey. The source is unclear on whether effluent treatment is included. |
| The same mills, at Mill H's water use | 5.4 | *Calculated* from their average and the slope of 1.09 MJ/l [1, p. 145] |

The base case is therefore a good modern plant, not an average one. An ordinary mill at this water use would need about 7.7 GJ in total instead of 6.1 GJ. Energy for effluent treatment is **OPEN**.

## Products and allocation

| Outlet | Amount per t clean wool | Treatment |
| --- | ---: | --- |
| Scoured wool | 1,000 kg | Reference product |
| **Wool grease** | **19 kg** | **Co-product**, sold for lanolin refining |
| Opening waste | 23 kg | Waste |
| Sludge, dry | 207 kg | Waste: landfill, composting or brickmaking [1, p. 147]. EU rules call for biological treatment such as composting [2, BAT 33]. |
| Effluent after flocculation | 5.7 m³, 86 kg COD | To sewage treatment. Water leaving with the flocculation sludge is not deducted. |

[System model §2](../system-model.md#2-multi-functionality) sets the allocation:

1. **Subdivide.** Grease dewatering serves only the grease. The loop itself also saves water and cleans the liquor, so it stays shared.
2. **Physical relationship.** None is evident.
3. **WBCSD rule.** Grease is 1.8% of the product mass, above the 1% cut-off, so prices decide. The source used EUR 2 per kg of grease around 2000 and calls it very variable [1, p. 274]. Current wool and grease prices are **OPEN**, and so is the method.

Mass allocation would give grease 1.8% of the burden. Grease lost to acid cracking or sludge has no market value [1, p. 29] and is waste.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `lci/open/coverage/candidates.yaml`, `wool-greasy` | Listed as uncovered, with an unverified intensity. A sourced greasy-wool dataset is needed first, and farming is likely to dominate the footprint (**ASSUMED**). |
| `fatty-alcohol-ethoxylates-1`, `soda-ash-1` | Possible suppliers of detergent and alkali |
| `lci/open/wastewater-treatment.yaml` | Built on municipal sewage. Our flocculated effluent has 15 g/l of COD, so do not use it per cubic metre without scaling to the load. |
| Heat, electricity and water entries in `lci/open/` | Utilities, once their conditions match |

## Hazards and emissions

- **Sheep-treatment pesticides.** Mill H's feed was estimated to carry 18.7 g of organophosphates, 4.55 g of synthetic pyrethroids and 0.22 g of organochlorines per tonne of greasy wool [1, p. 148]. About 4% stays on the fibre. Fat-soluble types follow the grease, so they also reach the sold product. Water-soluble types pass to the effluent [1, p. 148]. Current levels are **OPEN**.
- **Detergent.** The source singles out alkylphenol ethoxylates as harmful surfactants [1, p. 27]. The model should not use them.
- **Dust.** Opening and dusting need extraction. Grease, dirt and fibre dust can also feed a fire.
- **Air.** Direct gas firing or a boiler gives CO₂ and NOₓ. If all the heat came from gas, fossil CO₂ would be about 280 kg per tonne of clean wool, *calculated* at the 0.0561 kg/MJ used in `lci/open/heat.yaml`. Hot acid cracking has caused odour complaints [1, p. 30].
- **Sludge.** It carries grease, dirt and pesticide residues, which limits land use.

## Open points

1. Current plant data for one line: greasy wool, clean wool, moistures, water, heat, power and grease. WoolWorks would be the best match.
2. Greasy wool moisture, vegetable matter and fibre loss for the same lot. These set the yield.
3. Dirt removed by dusting, by the loop and by flocculation, each weighed dry.
4. BOD, nitrogen, phosphorus and potassium in the effluent, and the bowl evaporation.
5. Flocculant and acid type and dose, and the energy for effluent treatment.
6. Heat split between bowls, dryer and losses.
7. Present-day pesticide residues in wool, grease and sludge.
8. Wool and grease prices for one region and year.
9. The 2023 EU reference document (JRC131874). Its text could not be downloaded for this brief, and it may update the 1997–98 survey.

**Next bounded deliverable:** a bowl-by-bowl balance of grease, suint, dirt and water with the two recovery loops, checked against Mill H's water, grease and COD figures. Start a process folder only once the calculated raw COD is within about 10% of plant data (**ASSUMED** target) and the feed moisture is sourced.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | [European Commission, Reference Document on BAT for the Textiles Industry (July 2003)](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/txt_bref_0703.pdf), archived copy, printed page numbers | Wool parts of chapters 1–4: pp. 3–5, 19, 24–33, 49, 137–153, 256, 272–283 and 435–436. Superseded in 2022–23. Its mill data come from a 1997–98 industry survey that was not read. | Commission document. Decision 2011/833/EU allows reuse with acknowledgement. The document itself states no terms that we found, so facts only |
| 2 | [Commission Implementing Decision (EU) 2022/2508](https://eur-lex.europa.eu/eli/dec_impl/2022/2508/oj/eng), BAT conclusions for the textiles industry, §1.2, BAT 31–33 and Table 1.8, OJ L 325, pp. 147–148 | That section, from a [PDF copy](https://aida.ineris.fr/sites/aida/files/documents-bref/CELEX_32022D2508_EN_TXT.pdf) | EU legal act, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 3 | [National Pollutant Inventory, Emission Estimation Technique Manual for Wool Scouring (July 1999)](https://web.archive.org/web/2023/https://www.dcceew.gov.au/sites/default/files/documents/fwool.pdf), archived copy, p. 2 | Sections 1–2 | Australian Government document, licence not checked, facts only |
| 4 | [WoolWorks, Services](https://woolworks.co.nz/services/) | Whole page | Company copyright, process steps only |
| 5 | [EECA, WoolWorks leading the way in the wool industry (4 April 2024)](https://eeca.govt.nz/insights/case-studies-and-articles/woolworks-leading-the-way-in-the-wool-industry) | Whole article | New Zealand government agency, licence not checked, facts only |
| 6 | [New Zealand Government press release on the Awatoto reopening (22 April 2024)](https://www.scoop.co.nz/stories/PA2404/S00136/patterson-reopens-worlds-largest-wool-scouring-facility.htm) | Capacity statements | Licence not checked, single fact only |
| 7 | [US 4,168,143, Process and apparatus for the purification and re-use of wool-scouring liquors](https://patents.google.com/patent/US4168143A/en), col. 1 | Columns 1–2, from the page image | US patent, text typically free of copyright under the USPTO terms of use, facts only |
| 8 | [UNIDO, Survey of Argentine wool scouring methods (1988)](https://downloads.unido.org/ot/48/20/4820040/15001-20000_17252.pdf), report p. 4 | Report pp. 3–15. Energy values read from the page image. | UNIDO fair use policy: quoting and referencing with credit. Facts only |

**Leads not used.** [Wiedemann et al. (2020)](https://doi.org/10.1007/s11367-020-01766-0) surveyed seven scouring and top-making plants, mainly in China and India. Only its supplement was opened, and it gives no scouring inventory of its own that we could use. The [Westmoreland et al. (2006)](https://connectsci.au/an/article-pdf/46/7/921/1047696/ea05352.pdf) fleece data cited in #820 were not read for this brief. [Wool, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a28_395) is a discovery pointer only.
