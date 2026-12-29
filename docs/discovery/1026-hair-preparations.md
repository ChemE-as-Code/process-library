# Hair preparations: rinse-off shampoo in a 300 g bottle

**Unreviewed discovery brief for [#1026](https://github.com/ChemE-as-Code/process-library/issues/1026) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3.** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** a clear, sulfate-based rinse-off shampoo without silicone or fragrance, 300 g in a polyethylene bottle.
- **Reference route:** cold batch blending of purchased surfactants with purified water, then pH and viscosity adjustment, release and filling. There is no intended reaction.
- **Main result:** 1 t of shampoo in bottles takes **209 kg of purchased ingredients** and **816 kg of purified water**, with 2.5% product loss (*calculated*). Cleaning takes roughly another **0.93 m³ of water**, a weak estimate.
- **Energy:** the blending itself needs very little, about **3 kWh/t** (*calculated* from an ASSUMED power). The one whole-site figure found is about 2,460 kWh of electricity and 27 GJ of heat per tonne, at a small Swiss maker (2). The gap is far too large to blame on mixing.
- **Deployment:** L'Oréal stated that its Rambouillet plant in France makes **300 million units a year** and is the group's largest shampoo factory (3). Tonnage is **OPEN**.
- **Recommendation:** hold the process entry until a plant figure for energy and cleaning water is found. The largest feed, laureth sulfate, already has an open estimate in the library. Datasets for the other two surfactants are missing.

**ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Why shampoo

"Hair preparations" is a class of products. The reasons in the last column are our own process judgement, except where cited.

| Member of the class | Decision | Reason |
| --- | --- | --- |
| **Rinse-off shampoo** | **Selected** | A complete recipe under CC BY 4.0 (1), a producer's loss and energy figures (2) and a named large plant (3) |
| Conditioner | Second choice | A recipe exists (1, table 72), but it is an emulsion of fatty alcohols that must be melted, a different process |
| Hair dye | Not selected | Reactive dye precursors and a separate oxidant, with their own toxicology |
| Hair spray | Not selected | Flammable solvent and propellant, filled under pressure |
| Waving lotion | Not selected | Built on a thiol active. The feed is covered by the [thioglycolic acid brief](1651-thioglycolic-acid.md) |

## Boundary

| Decision | Reference case |
| --- | --- |
| Grade | Consumer cosmetic, rinse-off, for sale in the EU |
| Pack | 300 mL high-density polyethylene bottle of 42 g (1, p. 95), filled with 300 g. Density of 1.00 kg/L **ASSUMED** |
| **Functional unit** | **1,000 kg of net shampoo in 3,333 bottles, at the factory gate** |
| Feeds | Surfactant paste and solutions, glycerine, preservatives, salt, citric acid, city water, bottles |
| Out | Filled bottles, product lost to the drain, cleaning water, water-treatment reject |
| Inside | Water treatment, weighing, blending, adjustment, hold and release, filling, cleaning |
| Outside | Making the ingredients and bottles, distribution, use, wastewater treatment |
| Capacity | **OPEN** |

Bulk shampoo in a tote is the same balance without the bottles.

```text
 city water --> [water treatment] --> reject
                      |
                      v purified water
 preservatives,  --> [blending tank] <--- betaine, glucoside, glycerine
 surfactant paste     |        ^
                      |        +--- citric acid (pH), then salt (viscosity)
                      v
                [hold and release] --> off-spec batch: rework or waste
                      |
                      v
 bottles, caps --> [filling] --> SHAMPOO, 300 g bottles
                      |
 cleaning water --> [cleaning of tank, lines, filler] --> wastewater
```

## Scale

| Evidence | Figure | Kind |
| --- | --- | --- |
| L'Oréal, Rambouillet, France (3) | 300 million units a year, 85% of them Elvive | Company statement, 2020. At 250–300 g per unit, **ASSUMED**, that is 75,000–90,000 t/a (*calculated*) |
| L'Oréal, Florence, Kentucky, USA (4) | More than 170 million units a year | Company statement, 2011. Hair care of all kinds, so the shampoo share is **OPEN** |
| Herb UK, Lymington, UK (5) | A 4,000 L vessel. The article quotes 100,000 t a year | Trade press. **Tonnage not used** |

The Herb UK tonnage does not fit its own article. Mixing took three days and was then halved. One 4 t batch every 1.5 days is about 970 t a year (*calculated*, running all year).

**None of these sources gives the recipe or the mixing route of the plant.** That the reference route runs at this scale is **OPEN**.

## Batch process

| Step | What happens | Basis |
| --- | --- | --- |
| 1. Water treatment | Reverse osmosis and disinfection | **ASSUMED**. Water recovery 75% **ASSUMED** |
| 2. Aqueous phase | Preservatives, betaine and other solubles stirred into the water for 30 min at 20–25 °C | (6, para. 95), 100 kg pilot tank |
| 3. Surfactant paste | 70% laureth sulfate paste metered in through a high-shear or static mixer | (6, para. 95 and claims 7–9) |
| 4. pH | Citric acid. Target pH 5.0 **ASSUMED** | The preservatives need an acid product |
| 5. Viscosity | Salt added as a solution, not dry | (7, p. 3). Target 5–15 Pa·s, the range preferred in another shampoo patent (8, col. 16) |
| 6. Hold and release | pH, viscosity, appearance, microbial count | Time **OPEN** |
| 7. Filling | Bottles filled, capped and labelled | Line speed and overfill **OPEN** |
| 8. Cleaning | Rinse, wash, rinse, disinfect | Sequence **ASSUMED** |

**The paste is the difficult step.** Diluted laureth sulfate forms gels, and it becomes an easy liquid only at 28% active matter or less (7, p. 2). There are three ways around this:

| Option | Evidence | Decision |
| --- | --- | --- |
| **Cold, with a high-shear mixer** | Shown at 11.2 kg/min of aqueous phase and up to 4.7 kg/min of paste (6, table 3) | **Reference**: nothing in this recipe has to be melted |
| Hot, in a jacketed tank | A premix heated to 74 °C, then cooled to 35 °C (8, col. 15). The supplier suggests water at about 80 °C (7, p. 2) | Variant. Needed for pearlising waxes and similar ingredients |
| Purchased 28% solution | The same patent uses one (6, table 1) | Variant. More water is shipped |

## Recipe

The recipe is the Ecolabel scenario in table 42 of (1), a report under CC BY 4.0. It is a model recipe built by its authors, not a plant recipe. **It sums to 100.00%.**

| Ingredient | wt% | Role |
| --- | ---: | --- |
| Water | 88.05 | Solvent |
| Sodium laureth sulfate | 7.00 | Main surfactant |
| Cocamidopropyl betaine | 2.00 | Second surfactant |
| Glycerine | 1.50 | Humectant, viscosity |
| Coco glucoside | 0.80 | Third surfactant |
| Sodium benzoate | 0.30 | Preservative |
| Potassium sorbate | 0.15 | Preservative |
| Sodium chloride | 0.10 | Thickener |
| Citric acid | 0.10 | pH |
| **Total** | **100.00** | |

The source prints the two benzoate columns swapped: 0.765% and 0.30 g. The table only sums to 100% with 0.30%, so we use that.

### Ingredients as delivered

We read the surfactant percentages as **active matter** (**ASSUMED**). The source does not say.

| Raw material | Active | Other solids | Water | Basis |
| --- | ---: | ---: | ---: | --- |
| Laureth sulfate paste | 70% | 3% | 27% | Active 68–73% (7, p. 1). The split of the rest is **ASSUMED** |
| Betaine solution | 30% | 6% | 64% | Active 29–32%, dry matter 35–38%, salt at most 6.0% (9). Values inside these ranges **ASSUMED** |
| Coco glucoside solution | 50% | 0% | 50% | **ASSUMED** |
| All others | 100% | 0% | 0% | **ASSUMED** |

**The betaine brings four times more salt than the recipe adds:** 4.0 kg against 1.0 kg per tonne (*calculated*). In our balance these 7.0 kg of other solids replace water, so the product holds 87.35% water instead of 88.05%.

## Balance per tonne of net shampoo

**ASSUMED:** 2.5% of the batch is lost, and all of it goes to the drain at changeover and cleaning. The 2.5% is the estimate of a small Swiss producer (2, p. 5), who does not say where it is lost. The batch is therefore 1,000 / 0.975 = 1,025.6 kg.

| Batch charge | In sold product, kg | Charged, kg | of which active, kg | of which water, kg |
| --- | ---: | ---: | ---: | ---: |
| Laureth sulfate paste, 70% | 100.0 | 102.6 | 71.8 | 27.7 |
| Betaine solution, 30% | 66.7 | 68.4 | 20.5 | 43.8 |
| Coco glucoside solution, 50% | 16.0 | 16.4 | 8.2 | 8.2 |
| Glycerine | 15.0 | 15.4 | 15.4 | 0 |
| Sodium benzoate | 3.0 | 3.1 | 3.1 | 0 |
| Potassium sorbate | 1.5 | 1.5 | 1.5 | 0 |
| Sodium chloride | 1.0 | 1.0 | 1.0 | 0 |
| Citric acid | 1.0 | 1.0 | 1.0 | 0 |
| *Purchased ingredients* | *204.2* | *209.4* | *122.6* | *79.7* |
| Purified make-up water | 795.8 | 816.2 | 0 | 816.2 |
| **Total** | **1,000.0** | **1,025.6** | **122.6** | **895.9** |

The other solids are 7.2 kg, so 122.6 + 895.9 + 7.2 = 1,025.7, which matches the total within rounding.

### Whole site

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Purchased ingredients | 209.4 | Shampoo in bottles | 1,000.0 |
| City water to treatment | 1,088.3 | Shampoo lost to drain | 25.6 |
| Cleaning water | 928.5 | Cleaning water | 928.5 |
| | | Treatment reject | 272.1 |
| **Total** | **2,226.2** | **Total** | **2,226.2** |

All flows are *calculated*. **Closure residual: 0.0 kg**, by construction. It does not confirm any plant's balance. Cooling water, boiler water and cleaning chemicals are not included.

**Recipe water and cleaning water are separate flows.** L'Oréal reported for its own sites that cleaning of equipment and packing lines takes 35% of the water used (10, p. 2) and that about 30% goes into the product (10, p. 3). We apply the ratio 35/30 to the 795.8 kg of make-up water sold. These are averages over all its cosmetics from about 2017, so the result is an order of magnitude.

**Packaging:** 3,333 bottles at 42 g are **140 kg of polyethylene per tonne** (*calculated*). Whether the 42 g includes the cap is not stated. Labels, cartons and pallets are **OPEN**.

### Sensitivity

Each case changes one input and keeps cleaning water at 928.5 kg unless stated.

| Case | Ingredients, kg | Make-up water, kg | Total in, kg | Total out, kg |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **209.4** | **816.2** | **2,226.2** | **2,226.2** |
| No product loss | 204.2 | 795.8 | 2,193.8 | 2,193.8 |
| 5% product loss | 214.9 | 837.7 | 2,260.3 | 2,260.3 |
| Cleaning water halved | 209.4 | 816.2 | 1,762.0 | 1,762.0 |
| Cleaning water doubled | 209.4 | 816.2 | 3,154.7 | 3,154.7 |
| Laureth sulfate bought as 28% solution | 363.2 | 662.4 | 2,174.9 | 2,174.9 |
| Betaine at 32% active and 3% salt | 205.1 | 820.5 | 2,227.6 | 2,227.6 |
| Water recovery 60% | 209.4 | 816.2 | 2,498.3 | 2,498.3 |

- **Cleaning water moves the water demand most.** It is also the weakest number here.
- The 28% solution is taken with 1.2% other solids, the same ratio as in the paste (**ASSUMED**). It adds 154 kg of purchased mass per tonne, nearly all water.

## Energy

| Item | Per tonne | Calculation |
| --- | ---: | --- |
| Blending, cold reference | 3.1 kWh | 1 kW/m³ for 3 h on 1.026 m³. Power and time **ASSUMED** |
| Check: high-shear mixer | at most 2.9 kWh | Upper end of 10–10,000 J/kg (6, claim 10), on the whole batch |
| Process heat, cold reference | 0 | Feeds enter at room temperature |
| Hot variant, dilution step only | 68 MJ | 287 kg at 25% active, 15 to 74 °C, 4.0 kJ/(kg K) |
| Hot variant, whole batch | 242 MJ, then 160 MJ of cooling | 1,025.6 kg, 15 to 74 °C, then to 35 °C |
| Hot cleaning water | up to 175 MJ | 928.5 kg, 15 to 60 °C, if all of it is hot |
| Water treatment, pumps, filling, compressed air, room ventilation | **OPEN** | No source |

Inlet temperature, heat capacity and the 60 °C are **ASSUMED**. The heats leave out losses and heat recovery. So **hot cleaning can need more heat than a hot dilution step**, and the cold route saves less than it seems.

**Whole-site figures, for comparison only:**

| Site | Electricity | Heat | Note |
| --- | ---: | ---: | --- |
| Small Swiss shampoo maker, 2019 (2, p. 5) | 2,463 kWh/t | 27.4 GJ/t | *Calculated* from 23.4 Wh and 0.26 MJ per 9.5 g. Total site use divided by total output. The authors call the site small and less efficient than large ones |
| Schülke, Norderstedt, Germany, 2021 (11, p. 2) | 249 kWh/t | not used | Disinfectants and similar liquids, not shampoo. Water use 2.61 m³/t |

The two electricity figures differ by a factor of ten. Neither describes a large shampoo plant, whose energy use is **OPEN**.

## Wastewater

| Quantity | Per tonne | Basis |
| --- | ---: | --- |
| Cleaning water with lost shampoo | 954 kg | *Calculated* |
| Reject from water treatment | 272 kg | *Calculated*. Salty but not organic |
| Oxygen demand of the lost shampoo | 6.1 kg | *Calculated* theoretical demand, 0.236 kg per kg of shampoo |
| Concentration | 6.4 g/L | *Calculated* |
| Anionic surfactant | 1.8 kg, or 1.9 g/L | *Calculated* |

The theoretical demand uses one formula per ingredient: lauryl chains, two ethylene oxide units on the sulfate and on the other paste solids, and nitrogen leaving as ammonia. Cleaning agents are not included.

**Check against a real plant.** Three samples from a Polish cosmetics plant that mainly made detergents had a chemical oxygen demand of 9.4–13.6 g/L and 3.0–4.5 g/L of anionic surfactant (12, table 2). Our figures are about half of that. A loss of 5%, or half the cleaning water, would give about 12–13 g/L. **So real losses may be higher, or real water use lower, than assumed here.**

Two of those three samples had a biological oxygen demand below 12% of the chemical one (*calculated*). Coagulation removed 80–92% of the chemical demand with the better coagulants (12, p. 25). Pretreatment before a biological plant is therefore likely.

## Preservation and hygiene

- **The product is about 87% water**, so microbes can grow without a preservative.
- **Legal limits** for rinse-off products are 2.5% benzoic acid and 0.6% sorbic acid (13, annex V, entries 1 and 4). The recipe holds 0.25% and 0.11%, counted as acid (*calculated*).
- **pH decides whether they work.** Only the undissociated acids are active. At pH 5.0 that is about 14% of the benzoic and 37% of the sorbic acid (*calculated* with pKa values of 4.2 and 4.76, **ASSUMED**). The citric acid needed to reach this pH is **OPEN**.
- **Microbial limits** for products of this type are 1,000 CFU per g or mL, with four named organisms absent in 1 g or 1 mL: *E. coli*, *P. aeruginosa*, *S. aureus* and *C. albicans* (14, appendix 9). CFU means colony-forming units.
- **The risk is real.** In 2026 Kao USA recalled lots of a shampoo after *Pluralibacter gergoviae* was found (15).
- **Likely entry points** are the purified-water loop, unpreserved surfactant solutions, dead legs and wet hoses (our judgement). A preservative challenge test of this recipe is **OPEN**.

## Hazards

A first list from our own judgement. A check against safety data sheets is **OPEN**.

| Hazard | Where | Measure |
| --- | --- | --- |
| Irritation of eyes and skin | Concentrated surfactants | Closed transfer, goggles and gloves |
| Skin sensitisation | Amine residues in betaine | Purchase specification |
| 1,4-Dioxane traces | By-product in ethoxylated sulfates | Purchase specification and supplier analysis |
| Dust | Benzoate, sorbate and citric acid | Local extraction, dissolve early |
| Foam and trapped air | Blending and filling | Submerged inlets, slow stirring |
| Slips | Spilled paste and shampoo | Bunding and drains |
| Hot water, caustic and disinfectants | Cleaning | Interlocks, separate storage of acid and chlorine products |
| Entry into tanks | Manual cleaning | Fixed spray cleaning, entry permit |

## Library overlap

Checked against `docs/discovery/`, `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/` on 29 December 2026. **No process or brief covers a shampoo or another liquid surfactant blend.**

| Library item | Role | What it means here |
| --- | --- | --- |
| [Cleansing agents (#924)](924-cleansing-agents.md) | Nearest brief | A pressed tablet. It leaves hand dishwashing liquid as second choice, and that would share this flowsheet |
| [Dermatologicals (#946)](946-dermatologicals.md) | Batch filling | A water-free ointment. It names medicated shampoo as a separate variant |
| [Ultrapure water (#815)](815-ultrapure-water-semiconductor.md) | Water treatment | Far purer than needed. Only the first reverse-osmosis pass is comparable |
| [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/DESIGN.md) | Purified water | Boiler-feed quality. It sets no microbial limit for cosmetics |
| [`fatty-alcohol-ethoxylates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fatty-alcohol-ethoxylates-1/DESIGN.md) | Upstream of laureth sulfate | Design brief only, for 7 ethylene oxide units. Laureth sulfate needs 2 to 3, then sulfation |
| `sodium-lauryl-ether-sulfate-3eo` in `lci/open/` | Largest feed | Open screening estimate per kg of **active matter**: use 71.8 kg/t, not the 102.6 kg of paste. It has 3 ethylene oxide units, and the paste in (7) has 2. The production route belongs to [#1252](https://github.com/ChemE-as-Code/process-library/issues/1252) |
| [Thioglycolic acid (#1651)](1651-thioglycolic-acid.md) | Waving lotions | Not a feed of shampoo |
| [`glycerol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/glycerol-1/DESIGN.md) | Glycerine | Refined grade, usable |
| [`benzoic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/benzoic-acid-1/DESIGN.md), [sorbic acid (#813)](813-sorbic-acid.md) | Preservatives | Sodium benzoate needs a neutralisation step. Sorbate is a brief only |
| [Citric acid (#923)](923-citric-acid.md) | pH | Brief, and the open estimate `citric-acid-fermentation-glucose` |
| [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyethylene-1/DESIGN.md) | Bottle resin | High-density grade. The open estimate `plastic-blow-moulded-bottle-hdpe` covers the bottle |

**Missing datasets, largest first:** cocamidopropyl betaine (68.4 kg/t as solution), coco glucoside (16.4 kg/t as solution), sodium benzoate and potassium sorbate. The `betaine` in the registry is glycine betaine, a different substance, and must not be used in its place.

## Open points

- **OPEN:** electricity, heat and water per tonne at a large shampoo plant.
- **OPEN:** cleaning water per batch, batch size and number of changeovers.
- **OPEN:** where the product loss occurs, and how much is reworked.
- **OPEN:** whether the recipe percentages mean active matter or delivered material.
- **OPEN:** viscosity, pH and preservation of this recipe as blended here. It was not tested in the source.
- **OPEN:** tonnage, recipe and mixing route of any named plant.

**Next deliverable:** a permit or environmental statement of a shampoo plant with annual tonnes, electricity, heat, water and wastewater load. An open dataset for cocamidopropyl betaine would come second.

## Source register

Facts are restated in our own words. No table, figure or text is copied. "No open licence" means that we found none and use single facts only.

1. Castellani et al., [Consumer Footprint: Basket of Products indicator on Household goods](https://eplca.jrc.ec.europa.eu/uploads/Consumer_BoP_householdgoods.pdf), EUR 29710 EN, European Union, 2019. **CC BY 4.0.** Table 42 (p. 94), bottle (p. 95), table 72 (p. 154). Changes made: benzoate columns corrected, percentages converted to kg per tonne. Its background dataset names and results were not used.
2. Kröhnert and Stucki, [Life Cycle Assessment of a Plant-Based, Regionally Marketed Shampoo and Analysis of Refill Options](https://doi.org/10.3390/su13158478), Sustainability 13, 8478, 2021. **CC BY 4.0.** Loss and energy on p. 5. Its recipe is sulfate-free and differs from ours.
3. L'Oréal Paris, [2020 sustainability report](https://www.lorealparis.co.in/-/media/project/loreal/brand-sites/oap/apac/in/because-our-planet-is-worth-it/landing-page/pr-loreal-for-the-future---because-the-planet-is-worth-it.pdf), PDF page 17. No open licence.
4. L'Oréal USA, [Florence plant announcement](https://www.3blmedia.com/news/loreal-usa-launches-innovative-approach-bottle-supply-florence-kentucky-plant), 24 October 2011. No open licence.
5. Process Engineering, [Impellers help shampoo manufacturer to double capacity](https://processengineering.co.uk/article/2003528/shampoo-manufacturer). No open licence.
6. [US 2011/0053826 A1](https://patents.google.com/patent/US20110053826A1/en), 2011. Tables 1–3, paragraphs 93–95, claims 7–10. Patent publication.
7. BASF, [Texapon N 70 technical information](https://promo.basf.com/campaign/Projetos/CaringForYou/Documentos/Geral/Texapon%C2%AE%20N%2070.pdf), revision 12.2, 2015. No open licence.
8. [US 8,361,448 B2](https://patents.google.com/patent/US8361448B2/en), 2013. Columns 15–16. Patent publication.
9. PCC Group, [ROKAmina K30 MB product sheet](https://www.products.pcc.eu/wp-content/uploads/import/product/broszura/917eb826-bf7e-48b6-b7f3-8546b749603d/rokamina-k30-mb_broszura_en.pdf). No open licence.
10. WBCSD, [Circular water management case study: L'Oréal](https://docs.wbcsd.org/2017/09/Water/Circular_Water_Management_Case_study_LOREAL.pdf), 2017. PDF pages 2–3. No open licence.
11. Schülke & Mayr, [EMAS environmental declaration 2022](https://www.schuelke.com/wMedia/docs/ueber-uns/nachhaltigkeit/Schuelke_EMAS-Environment-Declaration-2022.pdf), PDF page 2. No open licence.
12. Naumczyk et al., [Treatment of highly polluted cosmetic wastewater](https://epe.pwr.edu.pl/2017/2-2017/Naumczyk_2-2017.pdf), Environment Protection Engineering 43(2), 2017. Abstract (p. 25) and table 2 (p. 29). Free to read, licence not established.
13. [Regulation (EC) No 1223/2009](https://eur-lex.europa.eu/eli/reg/2009/1223/oj/eng) on cosmetic products, annex V, entries 1 and 4, as published in 2009. Later amendments to these entries were not checked. EU law.
14. Scientific Committee on Consumer Safety, [Notes of Guidance, 12th revision](https://health.ec.europa.eu/system/files/2023-12/sccs_o_273_final.pdf), SCCS/1647/22, 2023. Appendix 9 (pp. 148–149), which cites EN ISO 17516:2014. Licence not established.
15. NBC, [report on the Oribe shampoo recall](https://www.nbcdfw.com/news/local/recall-alert/oribe-shampoo-recalled-pluralibacter-gergoviae-bacteria/4045668/), July 2026. No open licence.
16. [Ullmann's Hair Preparations](https://doi.org/10.1002/14356007.a12_571.pub2), licensed discovery pointer only. Not read. No value, table, figure or wording taken from it.
