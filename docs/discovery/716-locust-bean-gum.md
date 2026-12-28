# Locust bean gum from carob seed

[Issue #716](https://github.com/ChemE-as-Code/process-library/issues/716) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register. **ASSUMED** marks an
estimate of this brief and **OPEN** a point without a usable source.

**Main findings**

- About 2.6 t of carob seed give 1 t of gum, a yield of 38%. The seed split is
  sourced. The recovery of endosperm (90%) is an estimate.
- The reference case buys whole seed and removes the husk with sulfuric acid.
  Buying endosperm halves ("splits") is a second, much shorter case.
- Published acid charges differ by a factor of eight, from 0.11 to 0.90 kg per
  kg of seed. This sets the size of the effluent.
- No open source gives wash water, heat or electricity of a carob gum plant.
  These stay open.

## Selected product and boundary

**Product.** Native, food-grade locust bean gum (E 410), a white to
yellowish-white powder. It is the milled endosperm of the seed of the carob
tree, *Ceratonia siliqua*. It is not washed with alcohol and not clarified.

**Functional unit.** 1 t of gum powder at 10% moisture, at the plant gate.

**Feed decision.** The issue asks for whole seed and purchased endosperm to be
kept apart. They are two cases:

| | Case A: whole seed (**reference**) | Case B: purchased splits |
| --- | --- | --- |
| Feed | Cleaned carob seed (kernels), separated from the pod | Dehusked, degermed endosperm halves |
| Inside | Acid dehusking, washing and brushing, neutralising the spent acid, drying, colour sorting, splitting, germ sieving, milling, screening | Milling and screening; polishing as an option |
| Leaves as by-product | Germ, sorted-out seed, fines | Fines, and bran if polished |
| Husk and acid effluent | At this plant | At the supplier; must be carried by the feed dataset |

Case A is the reference because the husk removal decides the chemicals, the
effluent and the colour of the gum. The patents and EFSA opinions read here
describe plants that start from seed. No open evidence of a mill that runs on
purchased splits was found (**OPEN**), so case B is a comparison only.

**Outside both cases.** Carob growing, pod crushing (kibbling), transport,
packing, treatment of the germ for food, biological wastewater treatment,
alcohol washing and clarification.

**Pods.** Seed is 10–15% of the pod mass [1, Introduction]. The 2.64 t of seed
in case A therefore come from about 17.6–26.4 t of pods. The pulp is by far the
larger product of the kibbling plant, so the seed needs its own allocated
feed dataset. The library has none.

## Routes for removing the husk

| Route | Role here | Evidence |
| --- | --- | --- |
| Hot sulfuric acid, then washing and brushing | **Reference case** | A carob processor in Faro, Portugal, supplied seed dehusked by its own sulfuric acid method [2, §3.1]. A manufacturer's filing describes acid and roasting as its two alternative processes [3, §3.1.3]. A Spanish patent calls the chemical method the most used one at its time [4, col. 1 l. 54–55]. |
| Roasting in a rotating furnace | Variant | Batches from both processes went into the shelf-life tests of the same filing [3, §3.1.4]. The husk pops off. No acid is needed and the gum is darker [3, §3.1.3]. |
| Infrared heating, then mechanical dehusking | Variant, patent only | At least 100 kW/m² on a belt [5, col. 1 l. 45–50]. The worked example is for tara seed, not carob. |
| Mechanical abrasion alone | Not selected | Leaves husk residues and costs yield [4, col. 1 l. 37–53]. |
| Water cooking in an autoclave, rubbing, peroxide bleaching | Not selected | Patent application for 100 kg of seed: 25–30 kg of gum [6, p. 4]. |

**Why acid.** It has quantified recipes, a named industrial user and gives the
lighter gum. Its price is a corrosive step and an acidic, sulfate-rich
effluent [4, col. 1 l. 57 to col. 2 l. 4]. The same patent says the thermal
method was the least used, with lower yield from uneven heating and a loss of
whiteness [4, col. 2 l. 5–13]. It promotes a competing peroxide process, so
its view of both routes is not neutral.

### Published acid recipes

| Source | Seed : acid as charged | Conditions | Acid per kg of seed |
| --- | --- | --- | ---: |
| Meyhall, usual practice of the industry [7, ¶9a] | 90 : 10, acid of for example 98% | About 135 °C, for example 12 min | 0.11 kg |
| Bloede, 1932 [8, p. 1 l. 51–61] | 140 lb : 105 lb concentrated acid (66 °Bé), diluted with 70 lb water | Live steam, about 15 min | 0.75 kg |
| Lantz and Roman, 1943 [9, p. 2, Example I] | 10 : 9, acid of 95% | At most 50 °C; 40–50 min stirred, then 2 h or more | 0.90 kg |

The **reference case uses the first recipe** [7]. It is the most recent, it is
described as general practice, and it needs the least acid. The older recipes
soak the seed in an excess of liquid acid, which must then be recovered or
neutralised.

**A point to settle.** The EU definition of E 410 names *dilute* sulfuric acid
or thermal mechanical treatment [10, Annex II]. The recipe in [7] charges
concentrated acid. Whether moisture and wash water bring that practice within
the wording is **OPEN**, and a food-law check is needed before the recipe is
fixed.

## First flowsheet, case A

| Step | What happens | Conditions |
| --- | --- | --- |
| Cleaning | Sieve out foreign matter [7, ¶9a] | Share removed **OPEN** |
| Acid reactor | Mix seed and acid; the husk chars [7, ¶9a] | About 135 °C, 12 min, 0.11 kg acid per kg |
| Washing and brushing | Wash off acid and charred husk; brushes remove the rest [3, §3.1.3; 8, p. 1 l. 77–87] | Water rate **OPEN** |
| Neutralising | One patent treats the washed seed with soda ash or ammonia [8, p. 1 l. 67–72] | On the seed or only in the effluent: **OPEN** |
| Drying and cooling | Dry the peeled seed [7, ¶9b] | Temperature **OPEN** |
| Colour sorting | Optical sorter rejects dark or badly peeled seed, about 5% in usual production [7, ¶9c] | Rejects may be recycled to the reactor |
| Splitting and germ sieving | The brittle germ shatters, the endosperm halves stay whole, and sieves part them [3, §3.1.3; 7, ¶9d] | Dry |
| Milling and screening | Grind the halves to powder [3, §3.1.3] | 200 mesh in the examples of [7, ¶87] |

**Optional polishing.** Rubbing the halves in a rice-type polisher removes
bran that is rich in protein and insolubles. After two passes, 90% of the mass
was left. Protein fell from 6.2 to 4.5% and acid-insoluble matter from 2.6 to
1.0% [7, Table I]. It is left out of the reference case, because the
unpolished halves already met the EU limits for these two properties.

## Product specification

| Property | Limit in the EU [10, Annex II] | Reported for commercial gum |
| --- | --- | --- |
| Galactomannan | At least 75% | 83.4% on average (by difference) [3, §3.1.1] |
| Loss on drying (105 °C, 5 h) | At most 15% | 9% (8.0–9.9%) [3, §3.1.1] |
| Protein (N × 6.25) | At most 7% | 5.3% (4.9–5.7%) [3, §3.1.1] |
| Acid-insoluble matter | At most 4% | 2.3% (2.04–2.54%) [3, §3.1.1] |
| Ash (800 °C) | At most 1.2% | Not in the text read |
| Starch | Not detectable by the iodine test | Not reported |
| Lead; cadmium, mercury, arsenic | At most 0.4 mg/kg; 0.1 mg/kg each | Lead 0.072 mg/kg, others below detection limits [3, §3.1.1] |
| Total plate count | At most 5,000 cfu/g | Not in the text read |

The reported values are averages of 10 batches, and of 3 for the metals. The EU
limits are those of the amendment that applies from 18 August 2026. It also
sets limits for yeasts, moulds and pathogens. JECFA allows only 14% loss on
drying [11, p. 2].

**Viscosity: OPEN as a sales limit.** Neither text sets a number. As a marker,
gum from unpolished seed gave 2,300 after 1 h in a 1% solution (Brookfield RVT,
20 rpm, 80 °C), and gum from polished seed 4,200–4,500 [7, Table IV]. The table
gives no unit. The patent states its viscosity aims for a 1% solution as
3–4 Pa·s, so mPa·s is the likely unit.

## Seed composition and yield

| Source | Husk | Endosperm | Germ |
| --- | ---: | ---: | ---: |
| Petitjean and Isasi [12, §2.1] | about 30% | about 42% | about 25% |
| Tsatsaragkou et al. [13, §3.1] | 23–33% | 42–56% | 20–25% |
| Patent application [6, p. 3] | 30–33% | 42–46% | 23–25% |
| Two related papers [1, Introduction; 2, Introduction] | 30–35% | 40–50% | 15–30% |
| **Used here** | **30%** | **42%** | **25%** |

The values used are those of [12]. They add up to 97%. The other **3% is kept
as unassigned** and is taken out with the husk (**ASSUMED**). Source 12 speaks
of the pod, but the three parts named belong to the seed. It also lists about
8% moisture on top, which would bring the sum above 100%, so its basis is
unclear. Most of these papers are secondary: they pass on older measurements.

**Endosperm recovery (ASSUMED: 90%).** It is built from two losses:

- 5% of the peeled seed is sorted out and not recycled. The share is from
  [7, ¶9c]. Treating it all as lost is **ASSUMED** and cautious, since the
  source says that rejects are discarded or recycled.
- 5% of the remaining endosperm is lost as fines in splitting, milling and
  screening (**ASSUMED**).

Yield = 0.42 × 0.95 × 0.95 = **0.379 kg of gum per kg of seed**.
Seed = 1 / 0.379 = **2.64 kg per kg of gum**.

| Check | Gum yield on seed | Seed, t per t of gum |
| --- | ---: | ---: |
| This brief | 37.9% | 2.64 |
| Same, all rejects recycled without loss | 39.9% | 2.51 |
| Same, endosperm 56%, the top of [13] | 50.5% | 1.98 |
| Same, seed polished to 90% before milling | 34.1% | 2.93 |
| Laboratory acid route, as cited in [14, p. 3] | 37–48% | 2.08–2.70 |
| Autoclave route [6, p. 4] | 25–30% | 3.33–4.00 |

The result lies at the low end of the laboratory range for acid. The same text
cites 51–61% for a boiling-water route [14, p. 3]. That is more than the
40–50% endosperm it gives for the seed [14, p. 2], so that fraction must hold
other parts of the seed or use another basis. It is not used.

## Screening balance, case A

Basis: 1 t of gum. Seed, gum, germ, rejects and fines are all taken at
**10% moisture (ASSUMED)**. Commercial gum had 9% [3, §3.1.1] and untreated
germ 7–9% [15, col. 3 table]. The seed fractions are then applied to the mass
as received.

1. Endosperm needed = 1,000 / (0.95 × 0.95) = 1,108.0 kg.
2. Seed = 1,108.0 / 0.42 = **2,638.2 kg**. It holds 791.5 kg of husk, 659.5 kg
   of germ and 79.1 kg unassigned.
3. Acid = 2,638.2 × 10 / 90 = **293.1 kg** at 98%, which is 287.3 kg of H₂SO₄.
4. Husk and unassigned solids to the wash = 791.5 + 79.1 = 870.6 kg.
5. Peeled seed = 1,108.0 + 659.5 = 1,767.6 kg. Sorted out: 5%, or 88.4 kg
   (55.4 kg endosperm, 33.0 kg germ).
6. Germ cut = 659.5 × 0.95 = **626.6 kg**, with perfect sieving (**ASSUMED**).
7. Fines = 1,108.0 × 0.95 × 0.05 = 52.6 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Carob seed | 2,638.2 | Locust bean gum | 1,000.0 |
| Sulfuric acid, 98% | 293.1 | Germ cut | 626.6 |
| | | Sorted-out seed | 88.4 |
| | | Endosperm fines | 52.6 |
| | | Charred husk, unassigned solids and spent acid | 1,163.7 |
| **Total** | **2,931.3** | **Total** | **2,931.3** |

The table leaves out wash water, water evaporated in the dryer and the
neutralising agent.

**What this balance does not close.** The total closes by construction: the
last output row is found by difference. The closure therefore tests none of
the inputs. In particular:

- **Wash water** in, and its split between effluent and dryer, is not known.
- **Gases from charring** (water vapour, CO₂ and SO₂) are inside the residue
  row. The acid used up in charring is not known.
- **Endosperm dissolved** or hydrolysed by hot acid is counted as zero.
- **Water by component** is not balanced. It is only assumed that every solid
  returns to 10% moisture.

**Check on the germ.** A patent example obtains 20% of the seed weight as
heat-treated germ at 4% moisture [15, col. 3 l. 31–32 and table]. For
2,638.2 kg of seed that is 527.6 kg, or 506.5 kg dry. Our germ cut holds
563.9 kg dry, 11% more. Real germ recovery is probably lower than step 6
assumes, and the gum may carry some germ.

### Neutralising the spent acid

If all 287.3 kg of H₂SO₄ (2.93 kmol) is neutralised, one of these is needed.
Molar masses are from [16].

| Agent | Agent, kg/t | Salt formed, kg/t |
| --- | ---: | --- |
| Soda ash, Na₂CO₃ | 310 | 416 of Na₂SO₄, with 129 of CO₂ |
| Hydrated lime, Ca(OH)₂ | 217 | 504 of gypsum, CaSO₄·2H₂O |

These are upper values, because charring uses up some acid. The choice of
agent is **OPEN**. Soda ash is named for the seed itself [8]; lime would turn
most of the dissolved sulfate into a solid waste.

### Sensitivity to the acid recipe

| Recipe | Acid as charged, kg per t of gum | Compared with [7] |
| --- | ---: | ---: |
| [7], 98% acid | 293 | 1 |
| [8], 66 °Bé acid | 1,979 | 6.8 |
| [9], 95% acid | 2,374 | 8.1 |

The two older values are charges, not net use. Example I of [9] drains off the
diluted acid before rinsing. No source gives the recovery.

## Screening balance, case B

Splits = 1,000 / 0.95 = **1,052.6 kg**, with the same 5% loss as fines
(**ASSUMED** to occur wholly in milling and screening). Fines are 52.6 kg.

With polishing to 90% [7, Table I], the feed is 1,052.6 / 0.90 = 1,169.6 kg and
117.0 kg of bran leaves. Case B has no acid, no wash water and no germ of its
own. A comparison with case A is fair only if the splits carry their share of
dehusking, effluent and germ from the supplier.

## Water, heat and electricity

| Item | Case A | Case B | Status |
| --- | --- | --- | --- |
| Wash water | **OPEN** | None | No plant value found |
| Reactor heat | **OPEN** | None | Reported temperature only; heat of dilution and charring unknown |
| Drying heat | Formula below | None if milled dry | Moisture after washing **OPEN** |
| Electricity | **OPEN** | **OPEN** | No carob value found |

**Wash water.** The only quantified washes found are not plant data. Example I
of [9] first adds about as much water as acid by volume, and then rinses with
an unstated amount. A laboratory study washed 24.5 g of seed with 87 mL of
water [2, §2.2], or 3.6 L per kg. It used far more acid per kg of seed, and a
mixture with methanesulfonic acid, so scaling it to a plant is not justified.

**Drying heat.** Peeled seed holds 1,767.6 × 0.90 = 1,590.8 kg of dry solids.
The moisture after washing is a parameter here, not a finding. The heat is the
latent heat alone, 2,256.5 kJ/kg at 99.97 °C and 101.325 kPa [16]. Heating the
solids, exhaust air and losses are left out, so a real dryer needs more.

| Moisture after washing (**ASSUMED**) | Water evaporated, kg/t | Latent heat, MJ/t |
| ---: | ---: | ---: |
| 20% | 221 | 499 |
| 30% | 505 | 1,140 |
| 40% | 884 | 1,994 |

**Electricity.** The [guar gum brief](714-guar-gum.md) adds up 221 kWh per tonne
of powder from supplier and model values, 65% of it for the dryer of hydrated
splits. The mills and sieves are of the same kind. Guar has no acid step, no
brushing and no colour sorting, and it is hydrated before milling. The value
must not be copied to locust bean gum.

**Roasting variant.** No fuel use was found (**OPEN**). As an order of
magnitude only, the infrared example for tara puts 100 kW/m² of installed lamps
over 3 kg/m² of seed for about 90 s [5, col. 2 l. 32–41]. At full power that is
3 MJ per kg of seed. Whether 100 kW/m² counts one or both lamp banks is not
clear.

## By-products, waste and emissions

| Stream, case A | kg/t | Fate |
| --- | ---: | --- |
| Germ cut | 627 | By-product. Untreated: 50–52% protein, 6–8% lipids, 7–9% water [15, col. 3 table]. Heating at 205 °C for 6 min gives a food ingredient [15, col. 3 l. 28–30]; this step is outside. |
| Sorted-out seed and fines | 141 | Recycle, or sell with the germ. **OPEN** |
| Charred husk | up to 871 before charring | Waste, wet and acidic. Recovery route and dry mass after charring **OPEN** |
| Spent acid and wash water | 287 as H₂SO₄ | Neutralise, then treat. Sulfate load and organic load **OPEN** |

In the roasting variant the husk leaves as burnt solids and smoke. EFSA notes
that no effluent comes from it, and that polycyclic aromatic hydrocarbons may
matter for the specification [17, "Specifications" and "Manufacturing process"].

**Allocation** between gum and germ follows section 2 of the
[system model](../system-model.md). No dated, open price for carob germ or
splits was found, so the choice between mass and price is **OPEN**.

**Hazards: not assessed.** Points to resolve: hot concentrated sulfuric acid
and its heat of dilution on washing, SO₂ from charring, combustible gum and
germ dust, and slippery wet gum.

## Links to the library

| Need | Entry | Note |
| --- | --- | --- |
| Sulfuric acid | `sulfuric-acid-1` | Check the grade against food processing-aid needs |
| Neutralising agent | `soda-ash-1` or `hydrated-lime-1` | After the agent is chosen |
| Steam or dryer heat | `utility-steam-ng-boiler` | A direct-fired dryer needs another link |
| Effluent after neutralising | `utility-wwtp` | Only once sulfate and organic load are known |
| Splitting, germ sieving, milling, dust filters | [Guar gum brief, #714](714-guar-gum.md) | Shared unit models; not shared numbers |
| Other food gums | [Xanthan](713-xanthan-gum.md), [carrageenan](711-carrageenan.md) | Partners in gelling blends; no process link |

No process, chemical or `coverage.yaml` entry for carob or locust bean gum
exists. A carob seed supply dataset would be needed upstream.

## Open questions

1. A named plant with capacity, annual hours, wash water, fuel and electricity.
   An industry life-cycle study of a plant in Valencia exists [18], but its
   public page gives no inventory numbers.
2. Net acid use, acid recovery and the composition of the wash effluent.
3. Whether concentrated acid fits the word "dilute" in the EU definition.
4. Measured endosperm recovery and gum yield of an acid plant, on a stated
   moisture basis.
5. Seed moisture, and moisture of the peeled seed after washing.
6. Assays of the germ cut, the rejects and the fines, with prices.
7. Fuel, yield and viscosity of the roasting route, for a fair comparison.
8. Whether splits are traded at scale, and with what specification.
9. A viscosity limit and test method for the food grade.

**Next deliverable.** A block flow diagram of case A with component balances on
endosperm, husk, germ, water and sulfate. Items 1, 2 and 4 decide whether
numerical modelling is justified. Until then the first model of this gum family
should remain guar gum, as the issue recommends.

## Source register

All sources were accessed on 28 December 2026. Dates are publication dates,
except for source 18, whose page shows only the date of the project. No source
is undated.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | [Guerra et al., Shedding Light on Carob Seeds: A Non-Destructive Approach to Assess Dehusking Efficiency Using Diffuse Reflectance Spectroscopy and Kubelka–Munk Theory, Polysaccharides 6 (2025) 95](https://doi.org/10.3390/polysaccharides6040095), MDPI, 20 October 2025 | Introduction | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 2 | [Medronho et al., On the Optimization of Carob Seed Peel Extraction Using Aqueous-Based Acidic Systems, Molecules 30 (2025) 1397](https://doi.org/10.3390/molecules30071397), MDPI, 21 March 2025 | Introduction, §§2.2 and 3.1 | CC BY 4.0 |
| 3 | [EFSA FEEDAP Panel, Safety and efficacy of a feed additive consisting of locust bean gum for all animal species (Dupont Nutrition and Health), EFSA Journal 20 (2022) 7435](https://doi.org/10.2903/j.efsa.2022.7435), August 2022 | §3.1 | [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/). Facts restated, nothing adapted. |
| 4 | [ES 2 255 817 B1, Procedimiento para el pelado del garrofín, Procesos de Industrialización de la Garrofa S.L.](https://patents.google.com/patent/ES2255817B1/es), Spanish Patent and Trademark Office, 16 July 2007 | Description, page images | Patent; no open licence found. Facts only. |
| 5 | [EP 0 145 600 B1, Procédé de décorticage de graines dures et son application, notamment à l'isolement de polysaccharides purs, Société Française Hoechst](https://patents.google.com/patent/EP0145600B1/fr), European Patent Office, 9 September 1987 | Description, page images | As source 4 |
| 6 | [WO 2013/129899 A1, Nouveau procédé de traitement et valorisation de graine de caroube par cuisson thermique en autoclave et séparation de l'épluchure par voie mécanique, Université Hassan II Mohammedia](https://patents.google.com/patent/WO2013129899A1/fr), WIPO, 6 September 2013 | Printed pages 2–5 | As source 4. Comparison only. |
| 7 | [EP 0 975 676 B1, Procédé de traitement des graines de dicotylédones pour en récupérer une fraction de l'endosperme et fraction ainsi obtenue, Meyhall AG](https://patents.google.com/patent/EP0975676B1/en), European Patent Office, 14 August 2002 | ¶¶1–14 and 73–102 of the French text | As source 4 |
| 8 | [US 1,849,786, Process of treating seeds to remove the seed coats and to separate out the endosperms, Bloede and Greensfelder](https://patents.google.com/patent/US1849786A/en), US Patent Office, 15 March 1932 | Page images | US patent; text typically free of copyright under the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) |
| 9 | [US 2,326,868, Method for dehusking carob beans, Lantz and Roman](https://patents.google.com/patent/US2326868A/en), US Patent Office, 17 August 1943 | Second page, as image | As source 8 |
| 10 | [Commission Regulation (EU) 2026/196 of 28 January 2026](https://eur-lex.europa.eu/eli/reg/2026/196/oj/eng), amending Regulations (EC) No 1333/2008 and (EU) No 231/2012, European Commission, Official Journal of 29 January 2026 | Recitals and the E 410 entry | EU legal text, reuse with acknowledgement under Commission Decision 2011/833/EU |
| 11 | [JECFA, Carob bean gum, FAO JECFA Monographs 5](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/monograph5/additive-110-m5.pdf), FAO, 2008 | Pages 1–2 | FAO copyright. The file carries no licence of its own. The [FAO website terms](https://www.fao.org/contact-us/terms/en/) allow copying for private study, research, teaching and non-commercial products or services, with acknowledgement; commercial reuse, translation and adaptation need permission. This is **not an open licence** and does not fit CC BY 4.0. One limit is cited as a fact; no text or table is reproduced. |
| 12 | [Petitjean and Isasi, Locust Bean Gum, a Vegetable Hydrocolloid with Industrial and Biopharmaceutical Applications, Molecules 27 (2022) 8265](https://doi.org/10.3390/molecules27238265), MDPI, 26 November 2022 | §2.1 | CC BY 4.0. Source of the seed split used. |
| 13 | [Tsatsaragkou, Mandala and Stoforos, Fermentation Kinetics of Gluten-Free Breads: The Effect of Carob Fraction and Water Content, Foods 12 (2023) 1809](https://doi.org/10.3390/foods12091809), MDPI, 27 April 2023 | §3.1 | CC BY 4.0 |
| 14 | [WO 2019/059751 A1, Nouveau procédé de décorticage de la caroube, Université Sidi Mohamed Ben Abdellah](https://patents.google.com/patent/WO2019059751A1/fr), WIPO, 28 March 2019 | Printed pages 1–4 | As source 4. It cites work by Dakia et al. (2007, 2008), which was not read here. Comparison only. |
| 15 | [US 5,958,473, High-protein carob germ fraction, Klinger and Sprenger, Rhodia Chimie](https://patents.google.com/patent/US5958473A/en), US Patent and Trademark Office, 28 September 1999 | In full, scan | As source 8 |
| 16 | [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, Caleb Bell, released 7 June 2026 | Functions and values listed below the table | MIT |
| 17 | [EFSA ANS Panel, Re-evaluation of locust bean gum (E 410) as a food additive, EFSA Journal 15 (2017) 4646](https://doi.org/10.2903/j.efsa.2017.4646), January 2017 | "Specifications" and "Manufacturing process" | CC BY-ND 4.0. Two statements restated, no values. |
| 18 | [2.-0 LCA consultants, LCA of Locust Bean Gum for Dupont Nutrition & Health](https://lca-net.com/?p=1545), project dated June 2015 | Web page, last changed 6 July 2026 | Company copyright. Used only to show that the plant and the study exist. |

**Functions used from source 16**

- **Molar masses:** `chemicals.MW(CAS)`, in g/mol: H₂SO₄ 98.078, Na₂CO₃ 105.988,
  Na₂SO₄ 142.042, CO₂ 44.010, Ca(OH)₂ 74.093 and CaSO₄·2H₂O 172.171.
- **Latent heat of water at 101.325 kPa:** `chemicals.iapws.iapws95_Tsat` gives
  the boiling point, 99.97 °C. `chemicals.iapws.iapws95_properties` gives the
  enthalpy of vapour and of liquid at that temperature, evaluated 5 Pa below and
  above the saturation pressure. The difference is 2,256.5 kJ/kg.
- **Underlying work, not read here:** the IAPWS-95 formulation, by Wagner and
  Pruß, J. Phys. Chem. Ref. Data 31 (2002) 387,
  [doi:10.1063/1.1461829](https://doi.org/10.1063/1.1461829).

**Not read.** Two encyclopedia articles named in the issue are discovery
pointers only: [BeMiller, Gums, Kirk-Othmer Encyclopedia of Chemical Technology](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2),
Wiley, 18 March 2005, and [Voragen et al., Polysaccharides, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a21_a25.pub2),
Wiley, 15 March 2003. No encyclopedia or licensed inventory values are used.
