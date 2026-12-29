# Azine dyes: spirit-soluble nigrosine

Discovery brief for [#861](https://github.com/ChemE-as-Code/process-library/issues/861), under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, unreviewed. No process ID is reserved. Calculation maturity: not assessed.

**Choice:** model **spirit-soluble nigrosine** (C.I. Solvent Black 5, CAS 11099-03-9 [1]), sold as a dry, ground black powder. It is made batchwise by heating aniline and nitrobenzene with hydrochloric acid and iron chloride, then drowning the melt in dilute acid.

**Main results, per kg of dye at an ASSUMED 90% yield (all *calculated*):**

- **Nitrobenzene: 0.49 kg.** It is the limiting feed.
- **Aniline: 1.29 kg charged, about 0.76 kg net** if 95% of the excess is recovered.
- **Salt: about 0.46 kg of sodium chloride** once the acid liquors are neutralised.
- **Process water: 14.6 kg**, before the filter wash.
- **The dye yield is the main unknown.** No plant yield was found, and the one laboratory example supports anything from 43% to 91%.

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line, or page and column where the columns are not numbered.

## Why this product

"Azine dyes" is a class covering phenazines, oxazines and thiazines. Nigrosine is a phenazine-type member, so it is in scope. It is chosen because:

- One patent gives a complete batch in production quantities for this sales form [2].
- Commercial production is documented. A 1977 patent puts Spirit Black, its trade name for this dye type, at more than 10,000 t/y [3, 1:31–39].
- Both organic feeds, aniline and nitrobenzene, are already made in the library.

Nigrosine is sold in several forms. Only the first is modelled:

| Sales form | How it differs | Status |
| --- | --- | --- |
| **Spirit-soluble powder** | Hydrochloride of the dye, soluble in alcohol, practically insoluble in water [2, p. 1 left, 4–12; p. 2 left, 56–59] | **Reference** |
| Nigrosine base (C.I. Solvent Black 7) | Melt or cake treated with more alkali. Can self-ignite, see [Hazards](#hazards) | Variant |
| Water-soluble | Sulfonated with sulfuric acid or oleum [4, 3:54–58] | Variant, adds an acid-rich effluent |

## Route screen

| Route | Evidence and demonstrated scale | Decision |
| --- | --- | --- |
| **A. Batch nigrosine melt, drowned in acid** | One batch charges 723 kg of aniline and 272 kg of nitrobenzene (converted from pounds) [2]. In 1977 this dye type was made only in batches [3, 1:58–69] | **Selected** |
| B. Semicontinuous nigrosine, two or three heated sections | Example in 1,500 L glass-lined vessels. Cycle falls from 32 h to 16 h [3, 6:33–62; 7:4–56] | Variant |
| C. Continuous nigrosine, reactors in series with continuous work-up | Example 2 feeds 640 kg/h of aniline and 235 kg/h of nitrobenzene [4, 4:20–51]. The patent does not say that a plant ran | Variant, and source of the aniline recovery step |
| D. Induline from aniline, aniline hydrochloride and diazoaminobenzene | Example charges 300, 130 and 100 kg [3, 8:62–9:26]. Named as commercially important [3, 5:63–66] | Variant, needs an extra intermediate |
| E. Methylene Blue by the thiosulfate route | A 1980 patent calls the dichromate version the only commercial method [5, 1:52–62]. Its own manganese dioxide examples are gram scale [5, 3:29–4:38]. Plant scale **OPEN** | Rejected as first model: several steps and metal sludge, no plant recipe found |
| F. Dioxazine violet | Belongs with organic pigments, [#1209](https://github.com/ChemE-as-Code/process-library/issues/1209) | Rejected here |
| G. Safranines, oxazines, aniline black | Named in the Ullmann cross-reference in #861. No open process data collected, scale **OPEN** | Rejected here |

**Capacity of route C** (*calculated*): 235 kg/h of nitrobenzene could give at most 508 kg/h of nigrosine base, about 4 kt over 8,000 h. This is a size indication, not a plant record.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of dry spirit-soluble nigrosine powder, counted as 100% dye hydrochloride | Choice |
| Strength | No standard strength was found. Dilution to a commercial strength is excluded | **OPEN** |
| Impurities | One commercial spirit grade held 0.96% iron, 5.56% chlorine and 3.21% aniline [6, Table 1, row SB]. The balance leaves out the iron and aniline | Evidence only |
| Plant scale, site, hours | No operating plant with a stated capacity was found | **OPEN** |
| Feeds | Aniline, nitrobenzene, 20 °Bé hydrochloric acid, iron, 47 °Bé caustic soda, water [2] | Purities **OPEN** |

**Inside:** iron liquor preparation, melt reaction with reflux and water removal, acid drowning, decanting and washing, alkali treatment, filtration, drying, grinding, neutralisation of the liquors, and steam stripping to recover aniline.

**Outside:** making the feeds, final effluent and sludge treatment, sulfonation, blending to strength, packing and use.

**Aniline recovery is our addition.** Source [2] does not describe it. Source [4, 4:14–19] neutralises the filtrates and condensates with caustic soda, strips them with steam and reuses the aniline.

## Process sequence

From [2, p. 1 right, 48 to p. 2 left, 59], unless noted:

1. **Iron liquor.** Dissolve iron borings in hot hydrochloric acid and let it settle.
2. **Dewatering.** Heat aniline, hydrochloric acid and iron liquor to about 140 °C. Water distils off and carries some aniline.
3. **Reaction.** Add nitrobenzene gradually while heating to about 160 °C, then hold at about 180 °C for about 12 h. Reaction water leaves through a hot reflux condenser. The end point is the disappearance of nitrobenzene.
4. **Drowning.** Blow the melt into dilute hydrochloric acid, boil for 1 h, settle and decant.
5. **Wash.** Boil with fresh water for 1 h, settle and decant.
6. **Alkali treatment.** Suspend at about 40 °C and add caustic soda until faintly alkaline. The powder then dissolves better in alcohol and filters more easily.
7. **Finish.** Filter, wash, blow dry, then dry and grind.
8. **Recovery.** Neutralise the liquors and strip out the aniline [4].

Batch cycle, vessel size and filter wash are **OPEN** for this recipe.

## Reaction model

Nigrosine is a mixture, so the balance needs a stand-in molecule. We use the tetraanilino-*N*-phenylphenazinium chloride listed among the possible components in [6, formula VI]: **C42H33N6Cl, 657.2 g/mol** (**ASSUMED** as the only dye).

Two checks support it:

- Its free base weighs 620.8 g/mol. A commercial nigrosine base is described as about 600 [7, 6:65–68].
- It holds 5.4% chlorine (*calculated*). Two commercial spirit grades held 4.33% and 5.56% [6, Table 1, rows AB and SB].

With water and ammonia as the only by-products, the elements allow one overall equation (*calculated*):

14 C6H5NH2 + 7 C6H5NO2 + 3 HCl → 3 C42H33N6Cl + 14 H2O + 3 NH3

| Ideal feeds | kg/kg dye | Ideal products | kg/kg dye |
| --- | ---: | --- | ---: |
| Aniline | 0.661 | Dye | 1.000 |
| Nitrobenzene | 0.437 | Water | 0.128 |
| Hydrogen chloride | 0.055 | Ammonia | 0.026 |
| **Total** | **1.154** | **Total** | **1.154** |

Ammonia release is reported for a related nigrosine made from chlorodinitrobenzene [8, p. 2 left, 59–62]. For this route it is inferred. The mixture is also not fixed: slower nitrobenzene addition raised the average molar mass from 148 to 592 in one test series [9, Table 1].

## Batch balance

Charges from [2], in pounds as printed:

| Charge | lb | Dry content used |
| --- | ---: | --- |
| Aniline | 1,595 | 100% (**ASSUMED**) |
| Nitrobenzene | 600 | 100% (**ASSUMED**) |
| Hydrochloric acid 20 °Bé, melt | 465 | 31.5% HCl (**ASSUMED** from the density grade) |
| Iron liquor | 120 | 35.9% FeCl2, 6.0% HCl (*calculated* from 1,400 lb iron in 7,500 lb acid, all iron dissolved) |
| Hydrochloric acid 20 °Bé, drowning | about 800 | 31.5% HCl |
| Water: drowning, wash, alkali step | about 8,000 + 8,000 + 2,000 | |
| Caustic soda 47 °Bé | about 30 | 45% NaOH (**ASSUMED**) |

**From batch to 1 kg** (*calculated*):

- Nitrobenzene: 600 / 123.11 = 4.874 lbmol.
- Theoretical dye: 4.874 × 3/7 × 657.2 = **1,373 lb**. Source [2] reports no yield.
- Dye at 90% yield (**ASSUMED**): **1,235 lb**, or 560 kg. Every charge is divided by this figure.
- Aniline used: 4.874 × 2 × 93.13 = 908 lb. The other 687 lb is excess.

| In | kg/kg dye | Out | kg/kg dye |
| --- | ---: | --- | ---: |
| Aniline | 1.291 | **Dye** | **1.000** |
| Nitrobenzene | 0.486 | Dye equivalent lost | 0.111 |
| HCl, melt | 0.124 | Water distilled from the melt | 0.456 |
| HCl, drowning | 0.204 | Excess aniline, in the liquors | 0.556 |
| Iron(II) chloride | 0.035 | HCl held by that aniline | 0.195 |
| Sodium hydroxide | 0.011 | Ammonium chloride | 0.090 |
| Water in acids and caustic | 0.771 | Iron(II) chloride | 0.035 |
| Water added | 14.569 | Sodium chloride | 0.016 |
| | | Water in the liquors | 15.031 |
| **Total** | **17.491** | **Total** | **17.491** |

The sums agree to within 0.001 from rounding. **ASSUMED** to close the balance:

- All nitrobenzene follows the equation above. The 10% loss stands for tar, soluble by-products and fine dye, whose split is **OPEN**.
- All excess aniline is shown in the liquors. In practice some leaves with the distilled water.
- All iron stays dissolved until neutralisation. The filter wash and the hydrogen from the iron liquor are left out.

**Closure only checks the arithmetic, but the acid charge is a useful independent check.** The model needs 11.6 lbmol of HCl to hold the dye, the excess aniline and the ammonia as salts. The recipe supplies 11.1 lbmol, or 96%, and tells the operator to add more if the liquor is not acid [2, p. 2 left, 26–32].

### Yield check

One laboratory example reports a product mass: 140 mL of aniline, 40 mL of nitrobenzene, 25 g of ferric chloride and 5.5 g of concentrated acid gave 100 g of "condensate" after 14 h at 180 °C [6, 12:57–63]. With **ASSUMED** densities of 1.02 and 1.20 g/mL, the nitrobenzene limit is 110 g of dye hydrochloride (*calculated*).

| Reading | Arithmetic | Yield |
| --- | --- | ---: |
| The 100 g is all dry dye | 100 / 110 | 91% |
| Only the 47 g isolated after sulfuric acid treatment is dye | 47 / 110 | 43% |

**The source is inconsistent.** It reports the 47 g as a 94% yield [6, 13:1–4], which fits a 50 g input and not the 100 g it says was treated. Half of the condensate may have been aniline, or only half was used. The 43% also compares a sulfate with a chloride, and the ferric chloride can oxidise too, by up to 7% of the nitrobenzene's capacity (*calculated*). Treat both figures as limits, not as plant yields.

### Sensitivity

Values in kg/kg dye, *calculated*:

| Case | Nitrobenzene | Aniline charged | Aniline net | Lost dye equivalent | Sodium chloride |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference: 90% yield, 95% aniline recovery** | **0.49** | **1.29** | **0.76** | **0.11** | **0.46** |
| Yield 100%, the limit | 0.44 | 1.16 | 0.69 | 0 | 0.41 |
| Yield 43% | 1.02 | 2.70 | 1.60 | 1.33 | 0.96 |
| Aniline recovery 90% | 0.49 | 1.29 | 0.79 | 0.11 | 0.46 |
| Aniline recovery 99% | 0.49 | 1.29 | 0.74 | 0.11 | 0.46 |

The 95% recovery is **ASSUMED**; no source gives a figure.

## Wastewater and residues

Per kg of dye in the reference case, *calculated*:

- **Liquor:** about 15 kg of water from drowning, washing and the alkali step. The filter wash comes on top and is **OPEN**.
- **Caustic for aniline recovery:** 0.30 kg of NaOH, far more than the 0.011 kg in the dye recipe.
- **Salt:** 0.46 kg of sodium chloride after neutralisation, about 3 wt% of the liquor.
- **Iron sludge:** 0.025 kg as dry iron(II) hydroxide. Wet mass and adsorbed dye are **OPEN**.
- **Ammonia:** 0.029 kg, released on neutralisation and likely to follow the aniline to the stripper overhead.
- **Aniline not recovered:** 0.028 kg, to effluent, vents or product.
- **Colour and organic load:** up to 0.11 kg of lost dye equivalent. Its form is **OPEN**.

## Hazards

- **Self-heating.** Nigrosine **base** is described as prone to ignite on its own in storage and transport. In an air-flow test, samples that kept heating ignited above about 160 °C [10, 1:14–20 and 1:56–68]. Blowing air through its aniline solution for 4 to 30 h before drying prevented this [10, 1:21–36]. Whether the spirit-soluble hydrochloride behaves the same way is **OPEN**.
- **Corrosion.** Hot hydrochloric acid with iron chloride calls for glass-lined vessels, which limits heating and cooling rates [3, 1:40–54]. The older recipe used an iron kettle [2, p. 2 left, 1–2].
- **Reaction heat, aniline and nitrobenzene exposure, dust explosion, dye toxicity:** **Not assessed.**

## Overlap with the library

`processes/`, `docs/discovery/` and `coverage.yaml` were searched. None makes an azine dye.

| Entry | Relation |
| --- | --- |
| `aniline-1` | **Direct feed**, about 0.76 kg/kg net |
| `nitrobenzene-1` | **Direct feed**, 0.49 kg/kg. Also the feed of `aniline-1` |
| `chlor-alkali-1` | Caustic soda, about 0.32 kg/kg as NaOH including recovery |
| `ferric-chloride-1` | Makes iron(III) chloride solution. This recipe uses iron(II) chloride made on site |
| `n-n-dimethylaniline-1` | No link here. Feed of the Methylene Blue route |
| `m-phenylenediamine-1` | No link to this dye |
| `xylidines-1` | No link here. Xylidine gives a greenish-black nigrosine in [8, p. 3 right, 89–95] |
| [Quinacridone pigments](1661-quinacridone-pigments.md) | Also uses aniline, but is a pigment with other chemistry |
| [Nitro and nitroso dyes](1662-nitro-nitroso-dyes.md) | Also uses aniline and strips the excess with steam. The recovery step could be shared |
| [Aryl pyrazolones](1679-aryl-pyrazolones.md) | Intermediates for azo dyes. No overlap |

## Open questions

In order of importance:

1. **Yield:** dry dye per batch from a plant, with its aniline, iron and moisture content.
2. **Aniline recovery:** the fraction recovered, stripping steam use, and aniline left in the dye and effluent.
3. **By-products:** what the lost organics are, and whether ammonia forms as the model says.
4. **Dye composition:** whether one stand-in molecule is enough for the grade chosen.
5. **Plant data:** capacity, batch cycle, filter wash and dryer type of an operating plant.
6. **Safety:** reaction heat, and self-heating of the hydrochloride powder.
7. **Energy:** heating to 180 °C, boiling two dilute batches, stripping and drying. None is quantified.

**Next step:** a batch block flow diagram for route A with aniline recycle, once a reviewer accepts the product, the stand-in molecule and the 90% yield.

## Source register

Sources were read on 2026-12-29, the patents as page images. Facts are restated in our own words; no text, table or figure is copied. Patents are used for facts only, and public access to one says nothing about freedom to operate.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | NOAA, [CAMEO Chemicals, C.I. Solvent Black 5](https://cameochemicals.noaa.gov/chemical/21026) | CAS number, black powder, insoluble in water | US government database; facts only |
| 2 | S. C. Kimmel (National Aniline and Chemical Co.), [US 1,988,499](https://patents.google.com/patent/US1988499A/en), 1935 | Batch recipe and sequence | Patent, expired |
| 3 | Y. Maekawa (Orient Chemical Industries), [US 4,056,530](https://patents.google.com/patent/US4056530A/en), 1977 | Production volume, batch practice, routes B and D | Patent, expired |
| 4 | W. Maurer, J. Zimmer (Bayer AG), [US 4,376,859](https://patents.google.com/patent/US4376859A/en), 1983 | Route C, aniline recovery, water-soluble form | Patent, expired |
| 5 | F. V. Randvere, L. M. Konzelman (American Cyanamid), [US 4,212,971](https://patents.google.com/patent/US4212971A/en), 1980 | Route E | Patent, expired |
| 6 | [US 6,395,809 B1](https://patents.google.com/patent/US6395809B1/en), nigrosine compound | Dye formula, laboratory yield, impurities | Patent; facts only |
| 7 | [US 4,624,709](https://patents.google.com/patent/US4624709A/en), nigrosine dyes | Average molar mass of a commercial base | Patent, expired |
| 8 | [US 1,896,244](https://patents.google.com/patent/US1896244A/en), nigrosines from nitrodiphenylamines | Ammonia release, xylidine variant | Patent, expired |
| 9 | [US 8,541,152 B2](https://patents.google.com/patent/US8541152B2/en), magnetic toner | Spread of molar mass | Patent; facts only |
| 10 | A. H. Granzow, E. Klingsberg (American Cyanamid), [US 4,359,577](https://patents.google.com/patent/US4359577A/en), 1982 | Self-heating of nigrosine base | Patent, expired |

**One example was not used for the balance.** The reference example of [3] charges 750 kg of aniline with only 35 kg of nitrobenzene. That could give at most 80 kg of dye (*calculated*) and is far from the ratios in [2] and [4], so the figure may be a misprint.

**Not read:** [Ullmann's Encyclopedia, Azine Dyes](https://doi.org/10.1002/14356007.a03_213.pub3). Only the citation and scope notes in #861 were used as a lead. No text, table or value is taken from it.
