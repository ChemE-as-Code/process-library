# Naphthoquinone dyes: C.I. Disperse Blue 20

Discovery brief for [#871](https://github.com/ChemE-as-Code/process-library/issues/871), under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, unreviewed. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Choice:** take **C.I. Disperse Blue 20**, the dibrominated naphthazarin intermediate, as the reference dye. It is made in one pot: sulfur in oleum reduces 1,5-dinitronaphthalene, then bromine is added to the same acid. The boundary ends at the washed and dried crude dye.

**Main findings:**

- **No operating plant was found.** The recipe is a laboratory example from a 1951 Sandoz patent [1]. Manufacture by this route is unverified at any scale.
- **The balance does not close by stream.** The patent gives every charge up to the quench, the product mass and its analysis. It gives no liquor or gas figures, so everything else is one residual.
- **Spent acid dominates.** The example leaves about **18.7 t of sulfuric acid equivalent per tonne of dye** (*calculated*).
- **The yield is about 80%** on dinitronaphthalene (*calculated*), for crude dye.

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line where a page scan was checked, otherwise by example.

## Product

| Item | Value | Status |
| --- | --- | --- |
| Compound | 5-Amino-3,7-dibromo-8-hydroxy-1,4-naphthoquinone-1-imine, C10H6Br2N2O2, 345.98 g/mol | Name from [2, Example 3]; mass *calculated* |
| Trade identity | C.I. Disperse Blue 20, C.I. 56062, CAS 12222-74-1 | [3, 4] |
| Use | Blue disperse dye for cellulose ester fibres [2, Example 2] and polyester [3] | Reported |
| Form at the boundary | Dry crude powder, 44.6 wt% bromine and 7.9 wt% nitrogen | [1, 5:10–14] |
| Sales form | A disperse dye is normally milled with a dispersant. Strength, dispersant and particle size | **OPEN** |

**The link between the patent and the trade name is our inference.** PubChem's substance record names an aminodibromo-hydroxy-imino-naphthalenone without giving the bromine positions [4]. That matches the patent's compound. A dye listing describes the same route, from 1,5-dinitronaphthalene with sulfur, then bromine in fuming sulfuric acid [3]. No producer document confirms it.

The same listing prints the formula with 16 hydrogen atoms, but its molar mass fits 6. We treat the 16 as a misprint.

### What this brief does not cover

| Entry | Product | Difference |
| --- | --- | --- |
| [#745 brief](745-benzoquinone.md) | 1,4-Benzoquinone | A quinone chemical, not a dye |
| [#850 brief](850-1-aminoanthraquinone.md) | 1-Aminoanthraquinone | Three-ring anthraquinone intermediate. Anthraquinone dyes are out of scope here |
| [#1661 brief](1661-quinacridone-pigments.md) | Quinacridone | An insoluble pigment that needs a crystal finish |
| [#1662 brief](1662-nitro-nitroso-dyes.md) | C.I. Disperse Yellow 42 | Also a disperse dye, but a nitrodiphenylamine made in water |
| `anthraquinone-1` | Anthraquinone | Feed for the anthraquinone family |

## Routes and demonstrated scale

| Route | Process evidence | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **A. Dinitronaphthalene, sulfur and oleum, then bromine in the same acid** | Charges, times, temperatures, product mass and analysis [1, 4:63–5:14] | 50 g of feed. Larger scale **unverified** | **Reference** |
| B. Isolate the intermediate, then brominate in acetic acid with sodium acetate | Charges for 37.6 g of intermediate, but no yield [1, 4:42–61] | Laboratory. A patent from before 1900 describes treating 500 kg of the intermediate's acid melt [5], see below | Variant. Far less acid in the bromination, but adds an isolation and a solvent loop |
| C. Reduce with tin instead of sulfur | 12 g of product from 10 g of feed [1, 5:39–56] | Laboratory | Rejected. Leaves tin in the acid |
| D. Couple 1,5-dihydroxynaphthalene with a diazo compound, brominate, reduce, reoxidise | Several examples [2] | Laboratory | Rejected. More steps, and the examples reduce with tin chloride |
| E. Chlorine in place of bromine | Dichloro product with 26.56% chlorine [1, 5:57–6:2] | Laboratory | A different dye |

**The 500 kg figure.** German patent 101371 pours 500 kg of melt, equal to 15 kg of pure naphthazarin, into 2,500 litres of ice water [5]. It shows a works-size recipe for the first step only, from before 1900. It does not prove a plant ran, and it involves no bromine. It also points to a dilute melt: about 33 kg per kg of naphthazarin.

**Other members of the class:**

- **The unbrominated intermediate** has been patented as a direct hair dye, used crude or purified [6]. It would be a simpler entry, but no sale was confirmed.
- **Arylamine condensation products** dye cellulose acetate greenish blue [7]. They start from the same intermediate.
- **Benzoquinone vat dyes and dyes from dichloronaphthoquinone** are named in the issue's scope note, which calls the first group historical and the second minor. They were not researched further here.

**Evidence of sale.** The listing [3] names two Chinese trading companies for "Disperse Blue GFL". It is undated and gives no volumes. The annual US production reports for synthetic organic chemicals might list the dye. The publisher's site refused access, so they were not read.

## Boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry crude dye at 44.6 wt% bromine, at the plant gate | Choice made here |
| Inside | Reduction, bromination, quench, filtration, hot-water wash, drying, off-gas scrubbing | Choice made here |
| Feeds | 1,5-Dinitronaphthalene, sulfur, 100% sulfuric acid, 40% oleum, bromine, water | [1]; purities **OPEN** |
| Outside, but counted | Spent acid with its organics, wash water, off-gas | Each a stream to treatment or recovery |
| Outside | Naphthalene nitration, spent acid regeneration, dispersion and packing | Choice made here |
| Capacity, hours, site, utilities | None found | **OPEN** |

```text
 1,5-dinitronaphthalene, sulfur,
 100% sulfuric acid, 40% oleum
        |
        v
 +--------------+
 |  Reduction   |-----> SO2 -------------------+
 |  50-55 C     |                              |
 +--------------+                              |
        |                                      v
        v                               +--------------+
 +--------------+                       |   Off-gas    |--> vent
 | Bromination  |<--- bromine           |   scrubber   |--> bromide and
 | 50, then 70 C|-----> HBr, Br2 ------>|  (ASSUMED)   |    sulfite liquor
 +--------------+                       +--------------+
        |
        v
 +--------------+
 |    Quench    |<--- ice and water
 +--------------+
        |
        v
 +--------------+
 |  Filter and  |<--- hot water
 |     wash     |-----> dilute spent acid, wash water
 +--------------+       (monobromo dye, bromide)
        |
        v
 +--------------+
 |    Dryer     |-----> water vapour
 +--------------+
        |
        v
 dry crude Disperse Blue 20
```

### Reported operation

| Step | Condition | Source |
| --- | --- | --- |
| Charge | 50 g dinitronaphthalene and 14 g sulfur in 1,000 g of 100% sulfuric acid | [1, 4:64–66] |
| Reduction | 200 g of oleum (40% SO3) added so that the mass warms to 50–55 °C; solids dissolve in about 1 h | [1, 4:66–71] |
| Bromine | 100 g run in at 50 °C; hydrogen bromide evolves at once | [1, 4:73–75] |
| Hold | 24 h at 50 °C, then 60 h at 70 °C | [1, 4:75–5:3] |
| End point | Absorption bands at 630 and 579 nm in ethanol | [1, 5:3–8] |
| Isolation | Pour into ice water, filter, wash with hot water; 65 g of dark blue solid | [1, 5:8–12] |
| Second crop | Air blown into the mother liquor precipitates a less brominated dye; mass not given | [1, 5:15–20] |

Drying is not described in this example. The 65 g is taken as dry (**ASSUMED**). The amount of water for the quench and wash is **OPEN**.

## Stoichiometric minimum

The patent draws the stages but gives no balanced equation. This overall form is our own, with sulfur leaving as sulfur dioxide (**ASSUMED**):

1. C10H6N2O4 + 1.5 S + H2O → C10H8N2O2 + 1.5 SO2
2. C10H8N2O2 + 2 Br2 → C10H6Br2N2O2 + 2 HBr

The active reductant is described as sulfur sesquioxide, formed from sulfur and SO3 [1]. That does not change the overall equation, because the SO3 is released again. The water of step 1 comes from the acid.

*Calculated*, per tonne of pure dye at 100% yield:

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| 1,5-Dinitronaphthalene | 631 | Dye | 1,000 |
| Sulfur | 139 | Hydrogen bromide | 468 |
| Bromine | 924 | Sulfur dioxide | 278 |
| Water | 52 | | |
| **Total** | **1,746** | **Total** | **1,746** |

Half the bromine leaves as hydrogen bromide even in the ideal case.

## The example, scaled to one tonne

No openly licensed source with a complete balance was found. The table below is therefore the patent's own batch multiplied up, **not a fitted or design balance**.

| Per tonne of dry crude dye | kg | Status |
| --- | ---: | --- |
| **In** | | |
| 1,5-Dinitronaphthalene | 769 | *Calculated* from [1] |
| Sulfur | 215 | *Calculated* from [1] |
| Sulfuric acid, 100% | 15,385 | *Calculated* from [1] |
| Oleum, 40% SO3 | 3,077 | *Calculated* from [1] |
| Bromine | 1,538 | *Calculated* from [1] |
| **Total before water** | **20,985** | |
| **Out** | | |
| Crude dye | 1,000 | Reported mass, scaled |
| **Residual:** acid liquor, second crop, off-gas and losses | **19,985** | By difference |
| Split of the residual | | **OPEN** |
| Quench and wash water, in and out | | **OPEN** |

The residual is 95% of the charge. The totals agree only because it is taken by difference, so this is no check on the data.

### Reagent excess

| Reagent | Charged, mol per mol of dinitronaphthalene | Needed | Excess |
| --- | ---: | ---: | ---: |
| Sulfur | 1.91 | 1.5 | 27% |
| Bromine (as Br2) | 2.73 | 2 | 37% |

### Yield

| Basis | Yield, mol% |
| --- | ---: |
| Product mass taken as pure dibromo compound | 82.0 |
| Nitrogen found in the product | 80.0 |
| Bromine found in the product | 79.2 |

All three are *calculated* from [1]. The nitrogen and bromine figures agree within about 1%, and give 1.98 bromine atoms per two nitrogen atoms. **Use 80%.** It is one laboratory result for crude dye. The purity of the dye by a direct assay is **OPEN**.

### Where the elements go

| Element, kg per tonne of dye | Charged | In product | Not in product |
| --- | ---: | ---: | ---: |
| Nitrogen | 98.8 | 79 | 20 |
| Bromine | 1,538 | 446 | 1,092 |

- **Bromine use is only 29%.** Forming the dye turns at least another 446 kg of bromine into bromide. The other 646 kg is excess bromine, bromine in the second crop, or further bromide. The split is **OPEN**.
- **Nitrogen** in the residual means about 20% of the naphthalene rings are lost to the liquor or the second crop.
- **Sulfur dioxide** from the reduction could reach 339 kg per tonne if all the feed reacts as in step 1. How much is released, and how much reacts with the excess bromine after the quench, is **OPEN**.

### Spent acid

The acid and SO3 together equal **18.7 t of sulfuric acid per tonne of dye**. This ignores the small change from the reaction. Neutralising it all would take about 14.2 t of hydrated lime and make about 32.9 t of gypsum as dihydrate (*calculated*).

That would swamp every other flow, so acid regeneration or a lower acid ratio has to be settled before a flowsheet is useful. The sources show a wide range:

| Example | Acid plus oleum, kg per kg of dinitronaphthalene | Note |
| --- | ---: | --- |
| Reference [1, Example 2] | 24 | Dibromo dye, 80% yield |
| Hair-dye intermediate [6, Example 4] | 15.2 | No bromination; yield not given |
| Concentrated batch [1, Example 6] | 4.5 | Monobromo dye; yield not given |

The last case shows the reduction may run in about a fifth of the acid. It does **not** show that the dibromo dye can be made that way.

**A figure that does not fit.** Example 6 charges only 0.75 mol of bromine per mol of feed. Full monobromination by simple substitution needs 1 mol. Either conversion was incomplete, or some hydrogen bromide was oxidised back to bromine in the hot acid. The patent does not say. If the acid does this, the bromine demand of the reference case could also be lower.

## Feeds and library links

| Feed | Library source | Note |
| --- | --- | --- |
| 1,5-Dinitronaphthalene | None | Gap. See below |
| Bromine | `bromine-1` | |
| Sulfur | `sulfur-recovery-1` | |
| Sulfuric acid, 100%, and oleum | `sulfuric-acid-1` | That entry makes 98.5 wt% acid. An oleum grade is a gap |
| Hydrated lime | `hydrated-lime-1` | Only if the acid is neutralised |
| Acetic acid | `acetic-acid-1` | Route B only |

**The dinitronaphthalene gap matters.** Nitrating naphthalene gives mostly the unwanted 1,8-isomer. In one patent example [8, Example 5], 40 g of naphthalene gave 23.0 g of 98.5% 1,5-isomer, a 33% yield. The crude also held about 36.7 g of 1,8-isomer. Scaled to one tonne of dye, that is about **1.34 t of naphthalene and 1.23 t of 1,8-dinitronaphthalene** (*calculated*). An entry needs an outlet or an allocation rule for this co-product.

## Hazards

- **Bromine and hydrogen bromide** are present for more than 80 hours of hold time. Both are toxic and corrosive, so the vessel needs a closed vent to a scrubber.
- **Oleum and the quench** release much heat. Quench cooling duty is **OPEN**.
- **Nitroaromatic feed with sulfur in hot acid** is an exothermic reduction. No calorimetry was found; the safe temperature limit is **OPEN**.
- **Air in the mother liquor** strips bromine and sulfur dioxide, so the second crop also needs a scrubbed vent.

## Open questions

1. Is Disperse Blue 20 still made, by whom, and by this route? Start with the US production reports and Chinese plant permits.
2. What is the sales specification, including dispersant content and strength?
3. Can the dibromo dye be made at the acid ratio of Example 6?
4. How is the spent acid treated, given its bromide and organic content?
5. Is hydrogen bromide recovered, or oxidised back to bromine in the acid?
6. How much second crop forms, and can it be brominated further?
7. How much water do the quench and wash need?
8. Who supplies 1,5-dinitronaphthalene, and where does the 1,8-isomer go?

**Next step:** answer question 1 before any modelling. If no producer is found, keep this as a historical route. If one is, settle the acid ratio, then draw the block flow diagram.

## Source register

Only facts are used, restated in our own form. No text, table or figure is reproduced. None of these sources states an open licence.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Sandoz, [US 2,553,048 A, Halogenated naphthoquinone imides](https://patents.google.com/patent/US2553048A/en), 1951 | Description and Examples 1–10; columns 3–8 checked on page scans | Public patent; facts only |
| 2 | Sandoz, [US 2,623,872 A, Bis-benzene-azo-1,5-dihydroxynaphthalenes](https://patents.google.com/patent/US2623872A/en), 1952 | Description, Examples 1–9, machine-read text | Public patent; facts only |
| 3 | World Dye Variety, [Disperse Blue 20](http://www.worlddyevariety.com/disperse-dyes/disperse-blue-20.html), undated | Whole page. Weak secondary source; identity, route and trade name only | No licence stated; facts only, no property values used |
| 4 | PubChem, [substance records for CAS 12222-74-1](https://pubchem.ncbi.nlm.nih.gov/rest/pug/substance/name/12222-74-1/synonyms/TXT), December 2026 | Synonyms. No compound record with a structure was found under this number | Depositor data; identity facts only |
| 5 | [DE 101371 C](https://patents.google.com/patent/DE101371C/en), undated in the copy read; cited in [DE 108551 C](https://patents.google.com/patent/DE108551C/en), in force from April 1899 (German) | Description, machine-read original and translation | Public patent; facts only |
| 6 | Clairol, [US 3,516,778 A, Naphthoquinone imine compositions](https://patents.google.com/patent/US3516778A/en), 1970 | Description and Example 4, machine-read text | Public patent; facts only |
| 7 | General Aniline Works, [US 2,183,870 A, Dyestuffs of the naphthalene series](https://patents.google.com/patent/US2183870A/en), 1939 | Description and example, machine-read text | Public patent; facts only |
| 8 | [US 6,992,230 B2, Process for the production of 1,5-dinitronaphthalene](https://patents.google.com/patent/US6992230B2/en), 2006 | Description and Table 1, machine-read text | Public patent; facts only |
| 9 | Ullmann's Encyclopedia, [Benzoquinone and Naphthoquinone Dyes](https://doi.org/10.1002/14356007.a03_575.pub2) | Scope note on #871 only; article not accessed, no values used | Licensed; not used |

**Leads dropped.** A shared copy of the encyclopedia article turned up in a search and was not opened. Supplier catalogue pages were not used for values, because their reuse terms are not established.
