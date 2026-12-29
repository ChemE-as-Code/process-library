# Photochromic naphthopyran dye from benzophenone, acetylene and 2-naphthol

[Issue #921](https://github.com/ChemE-as-Code/process-library/issues/921) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use 3,3-diphenyl-3H-naphtho[2,1-b]pyran, a dye that turns yellow under UV light and fades back, as the reference case for chromogenic materials.** It is a single compound with a fixed formula, its synthesis is published with quantities, and the library already covers several of its feeds.

**No industrial-scale evidence was found for this route.** The process data are laboratory examples of about 0.1 mol. Among the options checked, electrochromic glass has much better evidence of real factories, but no open recipe was found for it. If proven deployment matters more than process data, that is the option to reopen.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Which product

### Options checked

| Option | Evidence of scale | Open process data | Decision |
| --- | --- | --- | --- |
| **Photochromic dye, unsubstituted naphthopyran** | Sold in packs up to 2 kg (1). Production scale **OPEN** | Quantities, temperatures, yield and purity for the last step (2, 3, 4); close analogues for the step before (5) | **Selected** |
| Photochromic dye, substituted naphthopyrans for lenses | Naphthopyrans are used commercially in plastic spectacle lenses (6). Which compounds, and how much, is **OPEN** | Examples of a few grams; one gives 1.4 g after crystallisation (2, col. 11) | Later variant; same type of plant |
| Thermochromic microcapsule slurry | Capsules with melamine–formaldehyde shells are described as widely commercialised (7). Plant size **OPEN** | One patent example gives parts by weight and about 6 h at 90 °C, but names two ingredients only by trade name (8, col. 8). An open-access paper uses a different, formaldehyde-free shell at beaker scale (7) | Rejected: no element balance possible without the resin composition |
| Electrochromic coated glass or film | **Best of the group.** A glass plant rated at 4 million ft² per year, about 370,000 m² (9). A film plant announced in 2019 for over 500,000 m² per year (10); whether it reached this is **OPEN** | No film thickness, target use or gas flow found in the news items, or in a word search of a maker's public project report (11) | Rejected for now: no sourced coat weight |
| Piezochromic materials | Not searched | Not searched | Not assessed |

### Selected product

| Property | Basis | Status |
| --- | --- | --- |
| Identity | 3,3-Diphenyl-3H-naphtho[2,1-b]pyran, C25H18O, CAS 4222-20-2, 334.4 g/mol | (1, 12) |
| Grade | At least 98% by liquid chromatography, white to light yellow solid | Several listings (1) |
| Melting point | 156–158 °C (2); 158 °C (4) | Sourced |
| Behaviour | Colourless in toluene, intense yellow under near-UV light, reversible | (4) |
| Hazard | H411, toxic to aquatic life with long-lasting effects | (12) |

**It is on sale, but as a fine chemical.** A distributor lists it from several brands. The largest pack is 2 kg (1).

**It is not a lens dye.** The patent that describes the synthesis says the compound fades too fast at room temperature for spectacle lenses (2, col. 1). It serves here as the simplest member of the commercial class.

### Check against the library

On 29 December 2026 the process descriptions, the discovery briefs and `coverage.yaml` were searched for chromogenic, photochromic, thermochromic, electrochromic, leuco and microcapsule. **No entry was found.** The nearest briefs cover other colorants: azo, azine and nitro dyes, and ceramic pigments.

## Routes and demonstrated scale

The dye is made in two steps:

1. **Ethynylation:** benzophenone + acetylene → 1,1-diphenyl-2-propyn-1-ol ("the carbinol" below).
2. **Condensation:** carbinol + 2-naphthol → dye + water, with an acid catalyst.

### Condensation

| Route | Demonstrated scale | Evidence | Decision |
| --- | --- | --- | --- |
| **p-Toluenesulfonic acid in an aromatic solvent** | **Laboratory only:** 20.8 g of carbinol, 18.4 g of dye | In benzene, from 55 °C, self-heating to 70 °C, 30 min; 98% pure (2, 3) | **Selected**, with toluene instead of benzene |
| Same acid in chloroform | **Laboratory only:** 205 mg of dye | Reflux, 30 min, crystallised with methanol; 61% yield on 2-naphthol with 1.2 mol of carbinol per mol (4) | Check on the yield |
| Acidic alumina in toluene | **Laboratory only:** 5 g of 2-naphthol, for a methoxy analogue | 40 g of alumina, reflux, 30 min (2, col. 11). A review calls alumina useful on large scale, without a size (6) | Variant; much solid waste |
| One pot with trimethyl orthoformate as drying agent | Scale **OPEN** | A review reports excellent yields in 1–3 h and calls it better than older methods in nearly every respect (6) | **Best lead for improvement**; the original paper could not be opened |
| Solid state, by grinding or ball milling | Scale **OPEN** | Poor to moderate yield with the sulfonic acid and silica, excellent with indium chloride (6) | Not selected |

**A misprint to avoid.** Source (2) prints 515 g of 2-naphthol. Two later patents describe the same experiment with 15 g (3), which matches the reaction: 1.04 mol per mol of carbinol. This brief uses 15 g.

### Ethynylation

| Route | Demonstrated scale | Evidence | Decision |
| --- | --- | --- | --- |
| **Potassium tert-butoxide in tetrahydrofuran (THF)** | **Laboratory only:** 119–300 g of ketone in the main examples | About 20–22 °C, atmospheric pressure, under 2 h; 91–98.5% for most substituted benzophenones (5) | **Selected** |
| Sodium acetylide suspension | **Laboratory only:** 0.035 mol | 16 h at room temperature, for an analogue (3) | Not selected |
| Potassium hydroxide with alcohols | **OPEN** | 57–76% yield at atmospheric pressure, as reported by a competing patent (5, col. 2) | Cheaper base; candidate for later |
| Sodium or potassium in liquid ammonia | **OPEN** | −60 to −70 °C, described as dangerous by the same patent (5, col. 1) | Not selected |

**Limits of the selected case**

- Source (5) has no example with plain benzophenone. The transfer from substituted ones is **ASSUMED**.
- Its claim to be easily performed on a commercial scale is the applicant's own statement, not proof of a plant.
- Replacing benzene by toluene is **ASSUMED** to keep the yield. Other examples in (3) run the same type of reaction in toluene.

## Library links

Checked against the process files, `coverage.yaml` and `lci/open/`. Needs are per t of dye, from the [balance](#mass-balance-per-tonne).

| Entry | Relation | Need, kg/t |
| --- | --- | ---: |
| `2-naphthol-1` | Feed, at least 99 wt%. A design brief only: no flowsheet or dataset | 815 |
| `acetylene-1` | Feed. Impurity limits **OPEN** | 221, of which 141 react |
| `potassium-tert-butoxide-1` | Base, 1,000 t/a | 832 |
| `tert-butanol-1` | No feed here. The 550 kg/t of tert-butanol released could return to the butoxide plant, if dried to its feed limit of about 0.04 wt% water | — |
| `btx-1` | Toluene make-up | 187 |
| `thf-1` | THF make-up | 75 |
| `hydrogen-chloride-1` | 33% hydrochloric acid | 819 |
| `chlor-alkali-1` | Caustic soda, counted as 100% NaOH | 1,207 |
| `lci/open`: n-hexane from raffinate | Tier 0 dataset for hexane make-up | 142 |
| `lci/open`: p-toluenesulfonic acid | Tier 0 dataset for the catalyst | 14 |
| **Benzophenone** | **Gap.** No process, coverage entry or open dataset found | 1,030 |

`benzoyl-chloride-1`, `btx-1` and `aluminium-chloride-anhydrous-1` could supply a benzophenone plant based on benzoyl chloride and benzene. That route was not researched here.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dye at 98% purity, dry | Selected |
| Capacity | 5 t/a, in about 34 batches of 150 kg | **ASSUMED.** No production volume was found; the largest pack seen is 2 kg |
| Operation | Batch, multi-purpose plant | **ASSUMED** |
| Benzophenone | Dry; taken as pure | Specification **OPEN** |
| Acetylene | Dry gas at about atmospheric pressure; taken as pure | Specification **OPEN** |
| 2-Naphthol | At least 99 wt%, as from `2-naphthol-1`; taken as pure | Impurity effect on colour **OPEN** |
| THF | Dry | Water limit **OPEN** |

**Inside:** both reaction steps, quench, washing, solvent recovery, slurry wash with hexane, filtration, drying, vent treatment.

**Outside:** production of all feeds, effluent treatment, incineration of residues, drying of tert-butanol for reuse, and blending the dye into a plastic or coating.

```text
 acetylene    benzophenone, THF, KOtBu
     │              │
     ▼              ▼
   [1 Ethynylation, 20-22 °C]──── excess acetylene ────► flare or recycle
     │
     ▼
   [2 Quench with HCl, strip THF]──► THF + tert-butanol ─►[9 Split]─► THF to 1
     │                                                       └─► tert-butanol
     ▼
   [3 Extract into toluene]──► KCl brine
     │
     ▼
   [4 Condensation, 55-70 °C]◄── 2-naphthol, acid catalyst
     │
     ▼
   [5 Caustic and water washes]──► alkaline effluent with 2-naphthol
     │
     ▼
   [6 Evaporate toluene]──► toluene, dried, to 3
     │
     ▼
   [7 Hexane slurry, filter]──► mother liquor ─►[10 Still]─► hexane to 7
     │                                             └─► organic residue
     ▼
   [8 Vacuum dryer]──► vapour ─► condenser ─► vent treatment
     │
     ▼
   dye, 98%
```

The outline is our own arrangement. Going to step 4 with the toluene extract, without isolating the carbinol, is **ASSUMED**. All vents from 2, 3, 6, 7, 9 and 10 go to a common treatment; its type is **OPEN**.

## Mass balance per tonne

### Reactions

- C13H10O + C2H2 → C15H12O (182.222 + 26.038 = 208.260)
- C15H12O + C10H8O → C25H18O + H2O (208.260 + 144.173 = 334.418 + 18.015)
- C4H9OK + HCl → C4H10O + KCl, the overall fate of the base

At 100% yield, 1 t of dye would need 545 kg of benzophenone, 78 kg of acetylene and 431 kg of 2-naphthol, and release 54 kg of water (*calculated*).

### Basis

| Quantity | Value | Status |
| --- | --- | --- |
| Condensation yield | 55.1% on carbinol: (18.4 / 334.418) / (20.8 / 208.260). Counting only the 98% that is dye, 54.0% | *Calculated* from (3) |
| 2-Naphthol | 1.042 mol per mol of carbinol | *Calculated* from (3) |
| Catalyst | 0.25 g per 20.8 g of carbinol | (3) |
| Ethynylation yield | 96% | **ASSUMED**, inside the range in (5) |
| Potassium tert-butoxide | 1.31 mol per mol of ketone | *Calculated* from example 3 of (5) |
| Acetylene | 1.5 mol per mol of ketone | **ASSUMED**; the source gives no flow |
| THF | 4.0 L per kg of ketone | *Calculated* from example 3 of (5) |
| Toluene | 200 mL per 20.8 g of carbinol, the volume used for benzene | From (3), solvent changed |
| Hexane | 200 mL per 18.4 g of dye | (3) |
| Caustic washes | Two of 100 mL per 20.8 g of carbinol, 10 wt% NaOH, 1.11 kg/L | First wash from (3); size of the second and density **ASSUMED** |
| Water wash | 100 mL per 20.8 g of carbinol | **ASSUMED** |
| Brine | 20 wt% KCl, with 33% hydrochloric acid for the quench | **ASSUMED** |
| Solvent loss | 2% of each solvent per pass | **ASSUMED** |

The 2% impurity is **ASSUMED** to have the same formula as the dye. Feeds that do not end in the dye are listed as if unchanged. In reality they are partly unknown by-products, and if some of them also formed by losing water, the residue would be slightly lighter and the water slightly higher.

### Amounts

1,000 / 334.418 = 2.9903 kmol of dye. Carbinol: 2.9903 / 0.5509 = 5.4280 kmol (1,130.4 kg). Benzophenone: 5.4280 / 0.96 = 5.6542 kmol.

| Per t of dye | Calculation, kmol × kg/kmol | kg |
| --- | --- | ---: |
| Benzophenone | 5.6542 × 182.222 | 1,030.3 |
| Acetylene | 8.4812 × 26.038 | 220.8 |
| Potassium tert-butoxide | 7.4167 × 112.213 | 832.3 |
| Hydrogen chloride, as 100% | 7.4167 × 36.458 | 270.4 |
| 2-Naphthol | 5.6544 × 144.173 | 815.2 |
| p-Toluenesulfonic acid | 0.0789 × 172.198 | 13.6 |
| Sodium hydroxide, as 100% | 30.1653 × 39.997 | 1,206.5 |
| Water with acid, caustic and washes | 549.0 + 10,858.7 + 1,662.6 + 5,434.8 | 18,505.1 |
| Solvent make-up | THF 74.8 + toluene 187.4 + hexane 142.4 | 404.6 |
| **In** | | **23,298.8** |
| **Dye, 98%** | 2.9903 × 334.418 | **1,000.0** |
| Carbinol not turned into dye | 2.4377 × 208.260 | 507.7 |
| 2-Naphthol not turned into dye | 2.6642 × 144.173 | 384.1 |
| Benzophenone not converted | 0.2262 × 182.222 | 41.2 |
| Excess acetylene | 3.0532 × 26.038 | 79.5 |
| tert-Butanol | 7.4167 × 74.123 | 549.8 |
| Potassium chloride | 7.4167 × 74.548 | 552.9 |
| p-Toluenesulfonic acid, to the caustic wash | 0.0789 × 172.198 | 13.6 |
| Sodium hydroxide, to effluent | 30.1653 × 39.997 | 1,206.5 |
| Water | 18,505.1 + 2.9903 × 18.015 | 18,559.0 |
| Solvent lost | THF 74.8 + toluene 187.4 + hexane 142.4 | 404.6 |
| **Out** | | **23,298.8** |

In the caustic wash, 2-naphthol and the catalyst are really sodium salts plus water. Listing them as acid and base does not change the totals.

**Element balance, kg per t of dye**

| | C | H | O | K | Cl | Na | S |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| In | 2,468.6 | 2,344.4 | 17,236.8 | 290.0 | 262.9 | 693.5 | 2.5 |
| Out | 2,468.6 | 2,344.4 | 17,236.8 | 290.0 | 262.9 | 693.5 | 2.5 |

**Residual: below 0.1 kg/t in total and for each element**, before rounding of the table rows. This shows that the arithmetic is consistent, not that a plant performs this way: the losses are set by difference from the yields.

### What the balance shows

- **Almost 1 t of organic feed is lost per t of dye** (933 kg), nearly all in the condensation.
- **Solvents circulate at about 20 t per t of dye:** THF 3.7 t, toluene 9.4 t and hexane 7.1 t.
- **Water leaves at 18.6 t per t of dye**, of which only 54 kg comes from the reaction. The laboratory washes use 5.3 mol of caustic per mol of 2-naphthol; a plant would aim for less.

### Sensitivity

| Case | Benzophenone, kg | 2-Naphthol, kg | Butoxide, kg | Organic feed lost, kg | Solvent lost, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base: 55.1% on carbinol | 1,030 | 815 | 832 | 933 | 405 |
| Conditions of (4): 61% on 2-naphthol, 50.8% on carbinol | 1,117 | 707 | 902 | 923 | 427 |
| Condensation yield 80% (**ASSUMED**) | 709 | 561 | 573 | 314 | 323 |
| Condensation yield 95% (**ASSUMED**) | 597 | 473 | 483 | 98 | 294 |
| Ethynylation yield 90% | 1,099 | 815 | 888 | 1,002 | 410 |
| Ethynylation yield 98% | 1,009 | 815 | 815 | 912 | 403 |
| Butoxide at 1.05 mol per mol (**ASSUMED**) | 1,030 | 815 | 666 | 933 | 405 |
| Solvent loss 1% or 5% | 1,030 | 815 | 832 | 933 | 202 or 1,011 |

The case for (4) changes only the yield and the feed ratio; its different solvent and work-up are not modelled. **The condensation yield matters most.** The 61% in (4) looks better than the base case but uses more carbinol per t of dye.

## Energy

Only partial estimates are possible:

- **Evaporating the solvents once takes about 7.3 GJ per t of dye** (*calculated*: THF 1.6, toluene 3.4, hexane 2.4, from (13)). Heating to the boiling point, reflux, heat recovery and drying are not included.
- **Condensation heat is at least about 48 kJ per mol of carbinol, or 0.26 GJ per t of dye** (*calculated* from the 15 °C rise in (3)). Heat lost from the flask is ignored, and a heat capacity of 1.2 kJ/(kg·K) for the solids is **ASSUMED**.
- The heat of ethynylation, power, refrigeration and the THF/tert-butanol split are **OPEN**.

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Acetylene.** Extremely flammable gas under pressure (H220, H280) (12). It can also decompose without air, and forms explosive compounds with some metals such as copper and silver. Limits for pressure and materials need their own source.
- **Alkali acetylide and butoxide.** Both react with water, and the butoxide is a strong, moisture-sensitive base. The quench releases heat and any dissolved acetylene.
- **Fast exotherm.** The condensation warmed itself from 55 to 70 °C after the catalyst was added all at once (3). At plant size, controlled dosing and calorimetry are needed.
- **Solvents.** THF, toluene and hexane are highly flammable (H225). THF is suspected of causing cancer (H351), and toluene and hexane of reproductive harm (H361) (12). THF can form peroxides during storage and distillation.
- **Benzene is not proposed.** It may cause cancer and genetic defects (H350, H340) (12).
- **Effluent.** The caustic wash carries up to 384 kg of 2-naphthol per t of dye, and the dye itself is toxic to aquatic life.
- **Dust.** Explosion data for the dye and for 2-naphthol are **OPEN**.

## What is still missing

**No industrial-scale evidence exists in this brief for the selected route.** Before any entry is created, two things are needed: proof that a plant makes this dye or a close relative by this route, such as a permit, a maker's statement or a patent example at kilogram scale; and a decision by a person that a product sold in kilograms fits the library.

**For Tier 1** (sourced route, basis and mass balance):

1. A producer, a production volume and a plant size.
2. The orthoformate one-pot paper, read in full, with its yield for this compound.
3. A yield in toluene, and an ethynylation example with plain benzophenone.
4. A benzophenone source: a library process or an open dataset.
5. The acetylene excess and the fate of the vented gas.
6. What the lost carbinol and 2-naphthol turn into.
7. Whether a dye used in lenses would be a better reference, with its identity and open data.

**For Tier 2** (flowsheet and simulation):

1. Kinetics and heats of both reactions.
2. Solubility of the dye in toluene and hexane, to size crystallisation and washing.
3. Separation of THF, tert-butanol and water, and the purity needed for reuse.
4. Smaller washes, effluent composition and a treatment route.
5. Solvent recovery and vent emissions based on data instead of the assumed 2%.
6. Batch times, equipment sizes, utilities and a hazard study.
7. A check of chemical regulations and of patents in force. None was made.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026. Patent texts were read by text recognition from the scans; column numbers can be off slightly.

| No. | Source | Read |
| --- | --- | --- |
| 1 | CymitQuimica, [listings for CAS 4222-20-2](https://cymitquimica.com/cas/4222-20-2) | Product list, through an automated page summary. Trade listing |
| 2 | Transitions Optical, [US 5,274,132](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5274132), Photochromic naphthopyran compounds, 1993 | Cols. 1–2; comparative examples 1 and 2 |
| 3 | [US 5,384,077](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5384077) and [US 5,458,815](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5458815), Photochromic naphthopyran compounds | Comparative example 1 in both; start of the examples in the second |
| 4 | P. J. Coelho, [Química Nova 29 (3), 2006](https://www.scielo.br/j/qn/a/Zn9StQswcLs4WHzhBfBx63C/?format=pdf&lang=pt), study of a naphthopyran as a teaching experiment, in Portuguese | Experimental section on the synthesis; abstract |
| 5 | Richter Gedeon, [US 4,066,709](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4066709), α-Ethynyl benzhydrols, 1978 | Whole text |
| 6 | M. E. McFadden and others, [Naphthopyran molecular switches](https://pdfs.semanticscholar.org/b96d/ae71c290435fb7e394cc707add795042cb5f.pdf), Chemical Science 14, 2023, 10041–10067 | Passages on synthesis (section 2) and commercial use |
| 7 | [Reversible Thermochromic Microcapsules and Their Applications in Anticounterfeiting](https://pmc.ncbi.nlm.nih.gov/articles/PMC10384105/), Materials 16 (14), 2023, 5150 | Abstract, introduction and preparation section |
| 8 | [US 6,770,125](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6770125), Reversible thermochromic composition | Production example 1, cols. 7–8 |
| 9 | Trellis, [Sage builds a brighter future for smart glass](https://trellis.net/article/sage-builds-brighter-future-smart-glass/), 17 June 2013 | Opening paragraphs. Trade press |
| 10 | glassonweb.com, [ChromoGenics factory in Uppsala](https://www.glassonweb.com/news/chromogenics-aims-world-market-with-new-factory-uppsala), 1 July 2019 | Whole item. Company announcement |
| 11 | Sage Electrochromics for the US Department of Energy, [Electrochromic Windows: Advanced Processing Technology](https://www.osti.gov/servlets/purl/896321), 2006 | Start of the summary; word search for thickness, tungsten and capacity |
| 12 | PubChem, records for [the dye](https://pubchem.ncbi.nlm.nih.gov/compound/3104870), [acetylene](https://pubchem.ncbi.nlm.nih.gov/compound/6326), [THF](https://pubchem.ncbi.nlm.nih.gov/compound/8028), [hexane](https://pubchem.ncbi.nlm.nih.gov/compound/8058), [toluene](https://pubchem.ncbi.nlm.nih.gov/compound/1140) and [benzene](https://pubchem.ncbi.nlm.nih.gov/compound/241) | Hazard classification sections. Notifiers can differ |
| 13 | [CoolProp](https://github.com/CoolProp/CoolProp) 8.2.0 and [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, both MIT licence | CoolProp: density at 25 °C, heat of vaporisation at the boiling point and heat capacity of toluene, hexane and benzene. `chemicals`: the same for THF by the COSTALD and Riedel estimates (907 kg/m³, 415 kJ/kg) |
| 14 | This library: the process folders, `coverage.yaml` and `lci/open/` files named above | December 2026 |

Statements in the hazard list without a number are general chemical knowledge and still need a source.

**Not read:** the five Ullmann and Kirk-Othmer articles named in the issue, and the review linked there; the reviews by A. Towns on naphthopyran and photochromic dyes (Physical Sciences Reviews, 2020 and 2021), which cover industrial manufacture and are the best next lead; the original papers on the orthoformate and solid-state routes. The publisher sites tried for the last two groups refused access.
