# Bleaching agents: dry granular calcium hypochlorite

Discovery brief for [#1287](https://github.com/ChemE-as-Code/process-library/issues/1287) (P3).
"Bleaching agents" is a family of products, not one process. This brief selects the member that
the library lacks: **dry granular calcium hypochlorite, 68 wt% Ca(ClO)₂, made from lime, caustic
soda and chlorine by the sodium method**.

US production by this method is documented [1, 2]. Whether any plant runs the closed-loop variant
proposed below is **OPEN**. The brief is unreviewed, its calculation maturity is not assessed, and
no process ID is reserved.

## Which bleaching agent is missing?

| Agent | Where the library covers it |
| --- | --- |
| Sodium hypochlorite solution | `sodium-hypochlorite-1` (design brief, names calcium hypochlorite only as a variant) |
| Chlorine dioxide, sodium chlorate, sodium chlorite | `chlorine-dioxide-1`, `sodium-chlorate-1`, [chlorite brief](909-chlorine-oxides-oxygen-acids.md) |
| Hydrogen peroxide, percarbonate, peracetic acid | `hydrogen-peroxide-1`, `sodium-percarbonate-1`, `peracetic-acid-1` |
| Peroxodisulfates, Caro's acid salts, metal peroxides, ozone | Briefs [1620](1620-peroxodisulfates.md), [1621](1621-caros-acid-peroxomonosulfate.md), [1622](1622-metal-peroxides.md), [1202](1202-ozone-generation.md) |
| Reducing bleaches | [Hydroxymethanesulfinates](1689-hydroxymethanesulfinates.md). Sodium dithionite belongs to [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248) |
| Sodium perborate | No entry. The issue discussion assigns it to a separate candidate |
| **Calcium hypochlorite** | **No entry or brief of its own. Selected here** |

The patents describe the product as a commercial bleaching and sanitising agent [3, col. 1; 5, col. 1].
Bleaching is a minor use today: EPA cites an estimate of 75% of US consumption for swimming pools,
with municipal and industrial disinfection and bleaching making up most of the rest [1, p. 1].

## Product

| Item | Value | Evidence |
| --- | --- | --- |
| Active substance | 68 wt% Ca(ClO)₂, 32 wt% other ingredients | US label of a granular product [6, label p. 1] |
| Available chlorine | **67.4 wt%** | Calculated: 0.68 × 2 × 70.90 / 142.98 |
| Trade range | 65–73% available chlorine for granular product, about 68% typical | [2, pricing product definitions and p. I-9] |
| Other ingredients | Mainly sodium chloride, then calcium salts, lime and water | Analyses of patent products [3, Ex. 1; 4, Table 2]. The commercial make-up is **OPEN** |

"68%" can mean the substance or its available chlorine. The two differ by under 1% here, because
1 kg of Ca(ClO)₂ carries 0.992 kg of available chlorine (calculated). A flow must still say which
one it states.

**Basis:** 1 t of contained Ca(ClO)₂ in unblended granules at the packing outlet. At 68 wt% that is
1,470.6 kg of product. Tablets and blends are downstream variants.

## Route

| Route | Decision | Reason |
| --- | --- | --- |
| **Sodium method, salt crystallised and liquors recycled** | **Selected** | The sodium method is used for all US product [2, p. I-8]. This variant has a published balance [4] |
| Sodium method, mother liquor sold as bleach | Variant | Shown in [3, Fig. 1]. It has two products and needs a local bleach market |
| Sodium method with vacuum evaporation and salt removal | Variant | Shown in [3, Fig. 2], using 50 wt% caustic. Adds evaporation duty |
| Calcium method, lime and chlorine only | Not selected | Leaves calcium chloride. Product about 60% available chlorine, against about 68% [2, p. I-9] |

**Deployment.** EPA lists two US producers, in Tennessee and West Virginia, both next to
chlor-alkali plants. Neither publishes its volume [1, p. 2]. A 2011 company release reports new
slurry-drying technology for the Tennessee plant [7]. Which salt-removal scheme either plant uses,
and whether they still run, is **OPEN**.

## Process and boundary

This sequence follows Example 3 of [4], columns 11–12, with general conditions from columns 6–8.

1. **Slurry the lime** in recycled mother liquor.
2. **Precipitate dibasic calcium hypochlorite** by mixing the slurry with recycled liquors, then thicken it.
3. **Chlorinate** the thickened slurry with caustic soda and chlorine over a bed of seed crystals.
   Keep it below 20 °C and at 0.2–0.4% free alkali, expressed as Ca(OH)₂ [4, col. 7].
4. **Separate the crystals** in two decanters. The fine hypochlorite overflows and the coarse salt sinks.
5. **Filter the hypochlorite** and return the liquor.
6. **Wash and filter the salt** with hypochlorite-poor liquor from step 2, and return that liquor too.
7. **Dry the cake.** Another patent holds the product at 45–90 °C in hot air [3, Ex. 1, col. 12].
8. **Finish:** cool, compact, crush and screen, with off-size material recycled [2, pp. I-8 to I-9]. Then pack.

| Crossing the boundary | Streams |
| --- | --- |
| **Purchased** | Hydrated lime (`hydrated-lime-1`), chlorine and caustic soda (`chlor-alkali-1`), electricity, drying heat, cooling, packaging |
| **Product** | Packed granules, 68 wt% Ca(ClO)₂ |
| **Co-product, if a buyer accepts it** | Damp sodium chloride. The patent considers it fit for electrolysis [4, col. 5]. Otherwise it is waste |
| **To air** | Dryer water vapour and product dust, chlorine from vents. Rates **OPEN** |
| **To water** | None claimed by the patent [4, col. 8]. Scrubber purge, wash-down and upset liquors **OPEN** |
| **Solid waste** | Lime insolubles where lime is purified first [3, Ex. 6], off-spec product. Rates **OPEN** |

**Outside:** lime, chlorine and caustic manufacture, tableting, blending, distribution, and every
bleaching or disinfection use. If the plant is modelled with its chlor-alkali neighbour, the
returned salt is an internal loop and gets no separate credit.

## Balance

### Theoretical demand

Ca(OH)₂ + 2 NaOH + 2 Cl₂ → Ca(ClO)₂ + 2 NaCl + 2 H₂O [1, Fig. 1]

Calculated for 1 t of Ca(ClO)₂ (6.994 kmol) at full conversion, without losses. Water of
crystallisation is left out.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ca(OH)₂ | 518.2 | Ca(ClO)₂ | 1,000.0 |
| NaOH, 100% | 559.5 | NaCl | 817.5 |
| Cl₂ | 991.8 | Water | 252.0 |
| **Total** | **2,069.5** | **Total** | **2,069.5** |

Half of the chlorine fed ends as sodium chloride. At 68 wt%, the granules have room for only
470.6 kg of everything else, so **at least 346.9 kg of salt per tonne must leave separately**
(calculated). Salt separation is therefore part of the process, not an option.

### Published closed-loop example

Example 3 of [4] states flows for 10 t/d of dry product at 73.18 wt% Ca(ClO)₂, which is 7.318 t/d
contained. The right-hand columns are calculated from it.

| Stream | t/d [4] | kg per t contained | Theory ÷ actual |
| --- | ---: | ---: | ---: |
| Lime, 97.1% Ca(OH)₂ | 4.5 | 614.9 as fed, 597.1 as Ca(OH)₂ | 86.8% |
| Caustic soda, 59.5% NaOH | 7.3 | 997.5 as fed, 593.5 as NaOH | 94.3% |
| Chlorine | 7.7 | 1,052.2 | 94.3% |
| Hypochlorite cake, 52.10% Ca(ClO)₂ | 14.7 | 2,008.7 | |
| Damp salt, 93.80% NaCl | 4.8 | 655.9 | |

Calculated checks on this example:

- **Total mass closes:** 4.5 + 7.3 + 7.7 = 14.7 + 4.8 = 19.5 t/d.
- **Chlorine closes within 0.5%:** 7.70 t/d in, 7.66 t/d in dry product and salt.
- **Calcium closes within 2%:** 2.36 t/d in, 2.41 t/d out.
- **Water closes within 1%:** 4.91 t/d from caustic and reaction, 4.95 t/d in the two cakes.
- **Drying loses about 4.4% of the hypochlorite:** 7.66 t/d in the cake, 7.32 t/d in the product.
- **The dryer removes about 646 kg of water** per tonne contained.

These are rounded patent figures, not a plant record. Such close agreement suggests that the
example was itself a design balance.

**The 68% grade is not demonstrated by this example**, whose product is 5 points stronger. Do not
simply rescale it. Either find the diluent and its feed point, or model the 73% product and say so.

### Caustic strength decides whether liquor must be evaporated

The patent avoids evaporation because the only water added comes with 59.5% caustic and leaves in
the two cakes [4, col. 8]. `chlor-alkali-1` supplies 50 wt% caustic. At the same NaOH demand
that brings about **190 kg more water per tonne contained** (calculated). It would accumulate in the
loop, so a model needs stronger caustic, an evaporator or a liquor purge. Settle this first.

## What is missing for an inventory

| Gap | What is known | Status |
| --- | --- | --- |
| Electricity | Nothing found | **OPEN** |
| Drying heat | At least 1.6 GJ per t contained, from 646 kg of water at an **ASSUMED** 2.4 MJ/kg. Excludes air heating and losses | Real demand **OPEN** |
| Cooling | Chlorination is exothermic and runs below 20 °C, which points to refrigeration | Duty **OPEN** |
| Plant yield | One patent example, above | Measured data **OPEN** |
| Chlorine and dust emissions | Sources listed above | Rates and controls **OPEN** |
| Effluent | "No waste" is a patent claim | Purge of chlorate and lime impurities **OPEN** |
| Crystal water | Dihydrate in [3], trihydrate in [4] | **OPEN**, affects the drying duty |
| Capacity | 10 t/d is the patent's basis, not a plant size | **OPEN** |

**Before a model:** obtain a plant or permit record with feeds, dryer energy and vent rates, a
composition for the 68% grade, and a decision on caustic strength. The chemical registry has no
calcium hypochlorite entry yet.

**Hazards to carry forward.** The substance is a strong oxidant, decomposes rapidly above 175 °C,
and gives off chlorine and oxygen with acids. It reacts violently with combustible materials,
ammonia and amines, and is very toxic to aquatic life [8]. Dryer temperature control, dust,
contamination and chlorine release need a proper safety review, which this brief is not.

## Sources

All links were consulted on 2026-12-31. Only facts are used, in our own words. No text, table or
figure is reproduced.

| Key | Source | What was read |
| --- | --- | --- |
| 1 | US EPA (2022), [Calcium Hypochlorite Supply Chain Profile](https://www.epa.gov/system/files/documents/2023-03/Calcium%20Hypochlorite%20Supply%20Chain%20Profile.pdf), EPA 817-F-22-017 | Full text. Page numbers are those of the full profile |
| 2 | US International Trade Commission (2015), [Calcium Hypochlorite from China](https://www.usitc.gov/publications/701_731/pub4515.pdf), Publication 4515 | Pages I-6 to I-9 and the pricing product definitions |
| 3 | Sakowski, Olin (1976), [US 3,954,948](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3954948) | Description and Examples 1–6, partly through text recognition of the scan |
| 4 | Hoffer et al., Potasse et Produits Chimiques (1981), [US 4,258,024](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4258024) | Description and Examples 1–3, partly through text recognition. Example 3 and its analyses checked on the page image |
| 5 | Foster and Shaffer, Olin (1984), [US 4,487,751](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4487751) | Abstract and opening of the description |
| 6 | US EPA (2023), [accepted label, Reg. No. 1258-427](https://www3.epa.gov/pesticides/chem_search/ppls/001258-00427-20231206.pdf) | Composition statement |
| 7 | Arch Chemicals (2011), [press release on NBC News](https://www.nbcnews.com/id/wbna42532487) | Company claim, not independently verified |
| 8 | ILO/WHO, [ICSC 0638](https://www.inchem.org/documents/icsc/icsc/eics0638.htm) | Physical, chemical and environmental dangers |

**Encyclopedia chapter.** The scope record is Farr, Smith and Steichen, "Bleaching Agents",
*Kirk-Othmer Encyclopedia of Chemical Technology* (2003),
[doi:10.1002/0471238961.1921182206011818.a01.pub2](https://doi.org/10.1002/0471238961.1921182206011818.a01.pub2).
Only its Crossref metadata was read. The edition match to the issue, the relevant sections and all
chapter content are **OPEN**, and no value here comes from it.

**Not reached.** The newer USITC Publication 5065 and the Google Patents pages returned HTTP 503.
They were not retried, and the patents were read at the US patent office instead.
