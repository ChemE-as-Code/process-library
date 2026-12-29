# Cinnamic acid by air oxidation of cinnamaldehyde

**First model proposed for [#922](https://github.com/ChemE-as-Code/process-library/issues/922)** (parent tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3): **synthetic *trans*-cinnamic acid for flavour, fragrance and pharmaceutical use, made by oxidising cinnamaldehyde with oxygen over a silver catalyst in dilute caustic soda, then precipitating the acid with hydrochloric acid.** The cinnamaldehyde itself comes from the aldol condensation of benzaldehyde with acetaldehyde, which is the step that ties this entry to [#740](740-benzaldehyde.md).

This is an unreviewed brief. Maturity and review are **not assessed**, and no process ID is reserved. Numbers in brackets such as [1] point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here. **OPEN** marks a value still to be found.

What the evidence supports:

- **Route selection: usable.** The oxidation route is the only one for which a named company, an operating site and a product catalogue could all be found [1, 2, 3]. The Perkin route is described as the historically dominant commercial process by two patent backgrounds [4, 5], but no operating plant was found for it.
- **Oxidation balance: usable for screening.** One patent example gives every charge and the isolated product, and its stated yield reproduces from its own masses (*calculated*, [below](#a-oxidation-step)).
- **Aldol balance: weak.** The only full example found is from 1950; the balance derived from it leaves 7.7% of the input unaccounted (*calculated*, [below](#b-aldol-step)).
- **Capacity and energy: OPEN.** No open source gives a reactor size, a duty or a measured plant yield for either step.

## Product

| Item | Value | Status |
| --- | --- | --- |
| Name, formula, CAS | *trans*-Cinnamic acid ((*E*)-3-phenylprop-2-enoic acid), C9H8O2, CAS 140-10-3 [3] | Identity |
| Flavour numbers | FEMA 2288, JECFA 657; the flavour register lists CAS 621-82-9 and 16089-48-8 for the substance and its isomers [6] | Identity |
| Grade | At least 99%, white to colourless crystalline powder, melting at about 133 °C, sold for flavours and fragrances, pharmacy and cosmetics | A producer's own catalogue entry [3] |
| Functional unit | **1 t of dried *trans*-cinnamic acid, bagged at the plant gate**, counted as the stated grade | Choice |
| Isomer | The product is the *trans* isomer; the *cis* isomer is a separate article | Identity |
| Water, residual solvent, heavy metals, chloride | **OPEN** | Take from a producer's specification or a pharmacopoeial monograph |

**The natural grade is out of scope.** The certificate linked from the issue covers a *natural* cinnamic acid, which under food law must come from a natural raw material (in practice cinnamaldehyde from cassia or cinnamon oil) rather than from petrochemical benzaldehyde. That is a different feedstock and a different compliance chain, so it is excluded here and the boundary below is the synthetic article only. The linked PDF is encrypted and could not be read, so nothing in this brief rests on it; the natural-grade question is [open question 7](#open-questions).

**Why anyone buys it.** Besides flavour, fragrance and cosmetic use, cinnamic acid is a substrate for enzymatic L-phenylalanine: phenylalanine ammonia-lyase runs in reverse, adding ammonia across the double bond [7]. That is the link to the aspartame chain in [#1535](1535-intense-sweeteners.md) and the amino-acid brief [#845](845-amino-acids-glutamate.md), and it means demand is partly set by a fermentation alternative rather than by flavour volume.

## Routes and their demonstrated scale

| Route | Best evidence of scale found | Decision |
| --- | --- | --- |
| **Cinnamaldehyde oxidation**, O2 over silver in dilute caustic soda | **Operating company.** A draft listing document describes a company making cinnamaldehyde, cinnamyl alcohol and cinnamic acid, says the chain starts from the aldol condensation of benzaldehyde with acetaldehyde and that cinnamaldehyde is taken on to cinnamic acid by oxidation, and reports its 2022 revenue as RMB 91.0 million [1]. That company's own catalogue sells cinnamic acid at the grade above [3], and it is the applicant of a patent on a silver catalyst for exactly this oxidation [2]. A separate government news item reports another producer with 2,000 t/a of food-grade cinnamic acid and 2,000 t/a of potassium cinnamate, in production since June 2023 [8] | **Reference case** |
| Aldol condensation of benzaldehyde with acetaldehyde to cinnamaldehyde | Same company and same document [1]; a 1950 patent gives the full laboratory example used below [9] | **Inside the reference case** (upstream step; may also be bought in) |
| **Perkin**, benzaldehyde + acetic anhydride over an acetate salt | Called the most widely used commercial process for cinnamic acid by two patent backgrounds, in 1986 and 1988 [4, 5]. Both criticise it for the cost of the anhydride and the acetate, the acid precipitation and the wastewater. Yields: 36.7 / 53.6 / 60.7% after 4 / 6 / 8 h without pyridine, and 67.1 / 83 / 85% with it, in a 20 g charge [10]. No operating plant found | Variant A. Historically the main route; the library's own `acetic-anhydride-1` makes it attractive to model later |
| Benzal chloride + an alkali acetate, 180–200 °C | Called a commercial process, and said to be favoured by makers who have by-product benzal chloride from a benzyl chloride plant [4]. Older practice needed about 20 atm and over 200 °C; amine catalysts brought it to normal pressure [4]. A Lewis-acid example gives 59% in a 40 g charge [11] | Variant B. **Directly relevant to the library** (see [below](#overlap-with-the-library)) |
| Benzaldehyde + ketene | Prior-art yields of 22%, 30% (with 70% styrene), 40% and 42% are quoted by the patent that then claims iron and zinc carboxylates as better catalysts [12] | Not selected. Low yields, and styrene is a competing product |
| Knoevenagel–Doebner, benzaldehyde + malonic acid in pyridine | **Laboratory.** 95% at a 50 mmol charge, 21.4 g isolated, 8 h at 80 °C conventionally [13] | Not selected. Stoichiometric pyridine and a malonic acid feed the library does not make; it loses one carbon as CO2 |
| Heck, from an aryl halide and acrylate | **Pilot, and not for this product.** A review identifies five Heck products made above 1 t/a and puts the sunscreen ester 2-ethylhexyl *p*-methoxycinnamate at pilot scale only, several tonnes, from *p*-bromoanisole over Pd/C at 190 °C [14]. Plain cinnamic acid from styrene is not among them | Not selected. The issue plan named this route; the evidence places it at pilot scale and on a substituted ester, not on cinnamic acid |

**Why the oxidation route is the reference.** It is the only route for which a company, a site, a product and a matching patent line up [1, 2, 3], and a second producer gives a capacity in the same band [8]. It also needs no acetic anhydride, no acetate salt and no chlorinated feed, so its gate list is short: cinnamaldehyde, oxygen, caustic soda, acid. The cost is that the real plant boundary then includes the aldol step, whose data are weak.

**A caution on the "industrialised" patent.** One patent is titled as a new industrialised process and claims an unsupported nano-silver catalyst with yields above 95% and reuse over many cycles [15]. Its examples give 40–60 °C, 3.0–4.0 atm and oxygen at 5–15 m3/h, but state the cinnamaldehyde charge only as a feed rate over a feed time, which works out at roughly 2.4 L per batch (*calculated*). An oxygen flow of 5–15 m3/h against a 2.4 L charge is far above what the stoichiometry needs, so the example is either a bench rig with a large purge or incompletely reported. **No number from [15] is used in the balance below.**

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of dried *trans*-cinnamic acid at the stated grade | Choice |
| Capacity | 2 kt/a, over 8,000 h/a | **ASSUMED**, set to the one producer capacity found [8] |
| Feeds in | Cinnamaldehyde, oxygen, caustic soda, hydrochloric acid, process water, silver catalyst make-up, activated carbon | From [16], Example 1 |
| Products out | *trans*-Cinnamic acid | |
| Wastes out | Mother liquor (sodium chloride brine with dissolved product and by-products), wash water, spent carbon, vent gas | |
| Internal | Sodium cinnamate solution, recovered catalyst | |

**Inside the gate:** oxidation reactor with oxygen sparging and catalyst suspension, catalyst filtration and recycle, carbon treatment, acidification, cooling crystallisation, filtration, washing, drying, bagging, and the vent.

**Outside the gate:** making cinnamaldehyde (unless the aldol variant below is taken in), making oxygen, caustic soda and acid, treating the brine, recovering silver from spent catalyst, and transport.

```text
  oxygen ----+                        caustic soda
             v                              |
 cinnamaldehyde --> [1 oxidation, 45-50 C] <+
                             |
                             v
                    [2 catalyst filter] --> silver catalyst recycle
                             |
                             v
                    [3 carbon treatment] --> spent carbon
                             |
                             v
  hydrochloric acid --> [4 acidification, pH 2] 
                             |
                             v
                    [5 cooling crystallisation, filter, wash] --> mother liquor (NaCl brine)
                             |
                             v
                        [6 drying] ---> CINNAMIC ACID
```

The sequence follows the worked example of [16]: oxidise, filter the catalyst off, warm the filtrate, acidify to pH 2, cool, filter and dry; the carbon treatment is from the same patent's third example. The diagram is our own.

**The aldol variant (A+B).** Taking the condensation inside the gate adds a reactor at 70 °C with gradual acetaldehyde addition, a neutralisation, a benzaldehyde recovery column and a cinnamaldehyde column [9]. It is the arrangement the operating producer appears to use [1], and it is the only arrangement that makes this entry a consumer of library benzaldehyde.

## Reactions

```text
  R1  C6H5CHO + CH3CHO           -> C6H5CH=CHCHO + H2O       (aldol condensation)
  R2  C6H5CH=CHCHO + 0.5 O2      -> C6H5CH=CHCOOH            (oxidation)
  R3  C6H5CH=CHCOOH + NaOH       -> C6H5CH=CHCOONa + H2O     (salt formation in the reactor)
  R4  C6H5CH=CHCOONa + HCl       -> C6H5CH=CHCOOH + NaCl     (acidification)
```

R3 and R4 cancel in the product, but not in the inventory: **every tonne of product carries a tonne-scale brine stream**, because the caustic soda used to hold the acid in solution is neutralised again to release it. Molar masses in kg/kmol: cinnamaldehyde 132.159, cinnamic acid 148.159, benzaldehyde 106.124, acetaldehyde 44.053, O2 31.998, NaOH 39.997, HCl 36.458, NaCl 58.440, H2O 18.015 (IUPAC 2021 abridged atomic weights, as in the chemicals registry).

Side reactions to expect: oxidation past the acid and cleavage of the double bond to benzaldehyde and benzoic acid; in the aldol step, self-condensation of acetaldehyde to heavy ends, and oxidation of benzaldehyde to benzoic acid, which the 1950 patent reports as a falling pH that must be corrected with alkali [9].

## Screening balance per tonne

### A. Oxidation step

**Basis: the first worked example of [16]** — 20 g caustic soda, 600 mL water and 6 g of a silver/copper catalyst, oxygen at 4 L/min, 45–50 °C, 60 g of cinnamaldehyde added at 0.5 g/min, then the catalyst filtered off, the filtrate warmed to 70–80 °C, acidified to pH 2 with hydrochloric acid, cooled, filtered and dried: **64.5 g of product, melting at 132–133 °C, a stated 95.8% yield**. Those masses give a molar yield of **95.9%** (*calculated*), so the patent's own figure reproduces.

All quantities below are *calculated* by scaling that example to 1 t of product. The caustic soda and water scale with the cinnamaldehyde charge; the acid is set at the amount that neutralises all the caustic soda, which is the minimum consistent with reaching pH 2.

| Stream, kg per t | Value |
| --- | ---: |
| In: cinnamaldehyde | 930.2 |
| In: oxygen (100%), at 0.5 mol per mol of cinnamaldehyde charged | 112.6 |
| In: caustic soda (100%) | 310.1 |
| In: hydrochloric acid (100% HCl) | 282.6 |
| In: process water | 9,302 |
| **Total in** | **10,937.9** |
| Out: cinnamic acid | 1,000.0 |
| Out: sodium chloride, in the mother liquor | 453.1 |
| Out: water, including that formed on neutralisation | 9,442.0 |
| Out: by-products and losses, counted as oxidised organics | 42.8 |
| **Total out** | **10,937.9** |
| **Closure residual** | **0.0** |

The residual is zero **by construction**: the 4.1% shortfall is assigned to a single by-product lump, counted as oxidised organics at the molar mass of the acid, because [16] reports a yield and not where the rest goes. It does not validate the plant. The silver catalyst (93 kg per t of charge in the example, *calculated*) and the activated carbon are left out of the table, because both are recovered or spent rather than consumed and neither has a make-up rate. As delivered quantities the reagents are about **620 kg of 50 wt% caustic soda** (the grade `chlor-alkali-1` makes) **and 856 kg of 33 wt% hydrochloric acid** (the grade `hydrogen-chloride-1` makes), with 112.6 kg of oxygen (*calculated*).

**The brine is the headline.** The caustic soda is 1.10 mol per mol of cinnamaldehyde, barely above the one mole the salt needs, yet it still leaves **453 kg of sodium chloride per tonne of product**, in about 9.9 t of liquor at **4.6 wt%** (*calculated*). That is too dilute to sell and too salty to ignore. The 600 mL of water per 60 g of aldehyde comes straight from a laboratory example; a plant would run far more concentrated, which is [open question 2](#open-questions).

### B. Aldol step

**Basis: the single example of [9]** — 150 g of technical benzaldehyde and 3.0 g of caustic soda in about 1,000 mL of water at 70 °C, 48 g of acetaldehyde added over 1.5 h, then 1.5 h more, acidified, neutralised with bicarbonate, extracted and fractionated: 63.9 g of benzaldehyde recovered, 86.9 g of cinnamaldehyde at 99% purity, and 25 g of a high-boiling residue sold as a masking odorant.

From those masses (*calculated*): the isolated cinnamaldehyde is **46.5%** of the benzaldehyde charged and **81.0%** of the benzaldehyde consumed, which reproduces the patent's stated 46% conversion and 81% yield and fixes what each number means. Acetaldehyde is charged at **1.66 mol per mol** of cinnamaldehyde made — a large excess that the patent explains by self-condensation, which it limits by adding the acetaldehyde slowly into excess benzaldehyde.

| Stream, kg per t of cinnamic acid | Value |
| --- | ---: |
| In: benzaldehyde consumed | 921.7 |
| In: acetaldehyde charged | 513.8 |
| **Total in** | **1,435.5** |
| Out: cinnamaldehyde to step A | 930.2 |
| Out: water of condensation | 126.8 |
| Out: high-boiling residue | 267.6 |
| **Total out** | **1,324.7** |
| **Closure residual** | **110.8 (7.7% of the input)** |

**This residual is real, not an artefact.** It is the acetaldehyde that neither becomes cinnamaldehyde nor is accounted for in the weighed residue: it leaves as light self-condensation products, in the vent, or in the aqueous phase. The example as weighed closes even worse — its three recovered fractions are 11.2% lighter than its charge (*calculated*) — and the 7.7% above is reached only after crediting the water of condensation, which the patent never weighed. A 1950 example that recovers three fractions by hand cannot close better, and the benzoic acid formed in the same vessel is not weighed at all. **Any inventory needs a modern balance for this step** ([open question 1](#open-questions)).

Benzaldehyde charged to the reactor, including the recovered recycle, is **1,606 kg per t** of final product (*calculated*). Caustic soda in this step is catalytic, about 2 wt% of the benzaldehyde, and is separate from the 310 kg of step A.

### C. The two variants, for comparison

Both are *calculated* at the stoichiometry of the reaction with the stated yield, and both close to zero by the same construction as step A.

| Perkin [10], per t | 85% yield (8 h, pyridine) | 60.7% yield (8 h, no pyridine) |
| --- | ---: | ---: |
| In: benzaldehyde | 842.7 | 1,180.0 |
| In: acetic anhydride, 1.5 eq | 1,216.0 | 1,702.8 |
| In: water for hydrolysis of the excess | 93.0 | 178.9 |
| Out: cinnamic acid | 1,000.0 | 1,000.0 |
| Out: acetic acid | 1,025.2 | 1,597.9 |
| Out: unreacted benzaldehyde, recoverable | 126.4 | 463.8 |
| **Closure residual** | **0.0** | **0.0** |

The acetate salt is left out, because it is recovered as acetate in the same stream and the patent does not quantify its fate. **Perkin makes about a tonne of acetic acid per tonne of product** — which `acetic-acid-recovery-1` and `acetic-anhydride-1` could in principle absorb, and which is the strongest argument for modelling it later.

Knoevenagel–Doebner at 95% [13] would take 754 kg of benzaldehyde and 1,479 kg of malonic acid (2 eq) per tonne, and release **297 kg of CO2** from the productive path alone, one mole per mole of product (*calculated*). The second equivalent of malonic acid is what the classic procedure says is needed for a high yield; whether it also decarboxylates, and so whether the real figure is nearer 600 kg, is **OPEN**. It needs the least benzaldehyde of any route here and the most reagent mass.

## Overlap with the library

Checked on 2026-12-29 in `processes/`, `lci/`, `coverage.yaml`, `chemicals/` and `docs/discovery/`. **No process and no `coverage.yaml` entry makes cinnamic acid, cinnamaldehyde or benzaldehyde**, and `lci/` has no cinnamic acid or cinnamaldehyde dataset. It does hold a Tier-0 estimate for benzaldehyde (`benzaldehyde-toluene-chlorination-hydrolysis` in `lci/open/chemicals-organics-b3.yaml`), which is what a first inventory of this product would pull its main feed from.

| Item | Relation to this boundary |
| --- | --- |
| [#740 benzaldehyde](740-benzaldehyde.md) | **The feed, and the reason this brief matters to it.** That brief records benzaldehyde as having no consumer in the library and names this issue as the candidate. See below |
| `benzyl-chloride-1` | **Feed for variant B.** Its crude benzal chloride co-product is exactly what [4] says makes that route attractive |
| `acetaldehyde-1` | **Feed for the aldol step**, 514 kg/t. That plant makes 99.9 wt% acetaldehyde |
| `acetic-anhydride-1`, `acetic-acid-1`, `acetic-acid-recovery-1` | **Feed and sink for the Perkin variant**: 1,216 kg/t of anhydride in, about 1,025 kg/t of acetic acid out |
| `chlor-alkali-1` | **Caustic soda**, 310 kg/t (100%) for step A, or 620 kg/t of its 50 wt% product; also the origin of the chlorine in the acid |
| `hydrogen-chloride-1` | **The acid**, 283 kg/t as HCl, or 856 kg/t of its 33 wt% product. At 2 kt/a that is 566 t/a, about 2.1% of that plant's 26.4 kt/a |
| `sulfuric-acid-1` | **Alternative acid.** [16] uses sulfuric acid in its third example, after an alkaline redissolution and a carbon treatment. It would give sodium sulfate rather than brine |
| `asu-1` | **Oxygen**, 112.6 kg/t; its GOX is at least 99.5 mol% O2, so the inert it carries is negligible here. Tiny against a 500 t/d plant; a plant this size would more likely use air, which [5] and [16] both allow |
| `utility-wwtp`, `wwtp-a2o` | **The mother liquor**, about 9.9 t/t at 4.6 wt% salt with dissolved organics. The salt load is what decides whether a biological plant can take it |
| `benzoic-acid-1` | **Competitor for benzaldehyde** and a likely by-product sink; benzoic acid forms in both steps |
| `styrene-1` | Cinnamic acid decarboxylates to styrene, and the ketene route makes styrene as the main by-product [12]. No stream is exchanged |
| [#1535 sweeteners](1535-intense-sweeteners.md), [#845 amino acids](845-amino-acids-glutamate.md) | **Demand side.** Cinnamic acid plus ammonia gives L-phenylalanine over phenylalanine ammonia-lyase [7] |
| [#998 flavours and fragrances](https://github.com/ChemE-as-Code/process-library/issues/998) | No brief yet. Cinnamate esters; the producer's catalogue sells the methyl, ethyl, isobutyl and isoamyl esters alongside the acid [3] |

### What the benzaldehyde link needs

The [#740 brief](740-benzaldehyde.md) sizes its route on the crude benzal chloride that `benzyl-chloride-1` makes, and arrives at **about 1.9 kt/a of benzaldehyde**. At 921.7 kg of benzaldehyde consumed per tonne of cinnamic acid, that supply supports **about 2.06 kt/a of cinnamic acid** (*calculated*) — within a few percent of the 2 kt/a capacity found for a real producer [8]. **The two briefs size each other.** For the link to be made, three things are needed:

1. **A decision on which brief owns the aldol step.** It is cinnamaldehyde manufacture, not benzaldehyde manufacture, so it belongs here.
2. **A benzaldehyde specification.** The #740 brief leaves the chlorine limit **OPEN** and argues a vacuum column is needed to show a low-chlorine grade. The 1950 aldol patent says the opposite for this use: technical benzaldehyde with small amounts of chlorine compounds is acceptable, because the impurities come out in the final fractionation of the cinnamaldehyde [9]. **That weakens the case for the column in #740 if cinnamic acid is the only consumer** — worth recording there.
3. **A chlorine limit on this product.** Variant B goes from benzal chloride straight to cinnamic acid without isolating benzaldehyde, which bypasses #740 entirely but puts chlorine into a food-grade article. Our product chlorine limit is **OPEN**, so neither route can be ruled out yet.

## Energy, emissions and hazards

- **Energy: OPEN.** No open source gives a duty. Qualitatively: the oxidation is exothermic and runs at 45–50 °C [16], so it needs cooling, not heat; the filtrate is warmed to 70–80 °C before acidification and then cooled to crystallise; the aldol variant adds two distillation columns and the drying duty is set by the filter cake moisture, which is **OPEN**.
- **Oxygen and an organic liquid in one vessel.** Sparging oxygen through an aqueous organic suspension needs a vent-gas oxygen limit, an inert purge and a relief case. [16] uses oxygen at 4 L/min into a 600 mL charge; [15] runs at 3–4 atm. The flammability assessment is **OPEN** and is not attempted here.
- **Silver loss.** [15] states that catalyst shedding and loss were the problem with earlier supported silver catalysts, and [2] claims reuse over many cycles. The make-up rate decides whether silver shows up in the inventory at all; it is **OPEN**, as is the silver in the filtered liquor.
- **Effluent.** The brine above, plus the organics dissolved in it at pH 2 (cinnamic acid is sparingly soluble in cold water, which is why the crystallisation works, but the loss is not zero). Benzoic acid and heavy ends from the aldol step. No measured figure was found.
- **Toxicology.** Cinnamic acid is an accepted flavouring with FEMA and JECFA numbers [6], and cinnamaldehyde is a known skin sensitiser; neither was assessed here.

## Open questions

These block a balanced entry (Tier 1):

1. A modern balance for the aldol step, closing better than the 7.7% above, with the benzoic acid and the heavy ends weighed.
2. The real water and caustic concentration in the oxidation reactor, which sets the brine volume.
3. Whether the plant buys cinnamaldehyde or makes it, which decides where the gate sits.
4. Conversion, selectivity and catalyst loading for the oxidation at plant scale, and the oxygen excess actually used.
5. The product specification that a flavour buyer accepts, in particular chloride and residual cinnamaldehyde.

These also block an inventory (Tier 2):

6. Steam, electricity, cooling and refrigeration for both steps, and the drying duty.
7. Whether the natural grade is ever made on the same equipment, and how its feed would be modelled.
8. Silver make-up and the fate of silver in the effluent.
9. The outlet for the mother liquor, and whether the sulfuric acid variant (sodium sulfate) is preferable to the brine.
10. Prices, if the Perkin variant is ever modelled, because its acetic acid co-product needs allocation.

## Next step

After review, a block flow diagram and component balance for the oxidation step alone, with cinnamaldehyde as a boundary feed — that step has the one example that reproduces. The aldol step should not be modelled until question 1 is answered. In parallel, record in the [#740 brief](740-benzaldehyde.md) that its benzaldehyde output and a 2 kt/a cinnamic acid plant are the same size, and that a cinnamaldehyde consumer may not need its vacuum column.

## Source register

Read on 2026-12-29. Facts are restated in our own words; no table, figure or text is copied, and the diagram is our own. Patents were read as page images from the patent offices or as machine translations, and no patent clearance is implied. "Expired" or "inactive" repeats what the register page showed and was not checked further.

1. [Draft listing document, chapter on directors and senior management, pp. 219–220](https://newsfile.moomoo.com/public/NN-PersistNoticeAttachment/7781/20240626/HKEX-EPS_20240618_11251877_18.PDF), posted 2024, marked as a draft subject to change. Read for the description of a related company's products, production route and 2022 revenue only. The document itself warns that it is incomplete and may change.
2. Liu Zhihui and Liu Wenjun, *Sponge silver catalyst preparation method and application to the oxidation of cinnamaldehyde to cinnamic acid*, [CN 104368340 A](https://patents.google.com/patent/CN104368340A/en), applicant Yingcheng Wuhan Organic Material Co. Ltd, published 2015-02-25. Read as a machine translation through a patent aggregator; only the applicant, the subject and the background statement are used. Its examples 4 and 5 were not legible in what could be read.
3. Yingcheng Wuhan Organic Material Co. Ltd, product catalogue, [cinnamic acid entry](http://www.whorganic.com/product_detail/58.html) and [cinnamaldehyde entry](http://www.whorganic.com/product_detail/60.html). A producer's own statement of grade; no open licence, facts only.
4. *Preparation of cinnamic acid*, [US 4,571,432](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4571432), granted 1986, expired. Background, col. 1: the Perkin route as the most widely used commercial process, the benzal chloride route and its conditions, and the by-product benzal chloride argument.
5. *Process for the production of cinnamic acid*, [US 4,778,924](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4778924), granted 1988, expired. Background, cols. 1–2: the Perkin route's drawbacks and the silver oxide route's temperature limit. Its own claimed route is a cobalt catalyst in an aromatic solvent, with laboratory examples at 15 g; that route is not used here.
6. FEMA, [cinnamic acid flavour library entry](https://www.femaflavor.org/flavor-library/cinnamic-acid). FEMA 2288, JECFA 657, CAS 621-82-9 and 16089-48-8. The JECFA monograph itself (specification 657) could not be retrieved, so **no assay or melting-point limit is taken from JECFA**; the grade in the table is the producer's [3].
7. *Phenylalanine ammonia lyase-producing microbial cells*, [US 4,598,047](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4598047) and [US 4,636,466](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4636466), granted 1986 and 1987, expired. Cited only for the direction of the enzymatic reaction, cinnamic acid plus ammonia to L-phenylalanine.
8. Wuhan Changjiang New District government, [news item on a flavour producer](https://www.whcjxq.gov.cn/xqdt/zxyw/202412/t20241219_2501542.shtml), 19 December 2024. Capacities of 2,000 t/a food-grade cinnamic acid and 2,000 t/a potassium cinnamate, base in production since June 2023. A government page reporting a company's figures; not independently verified.
9. H. H. Richmond, *Preparation of cinnamaldehyde*, [US 2,529,186](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2529186), United States Rubber Company, filed 1947, granted 1950, expired. The single example, the 75–85% yield range, the order and rate of addition, the pH window and the acceptability of technical benzaldehyde.
10. G. Bacharach, *Manufacture of cinnamic acid*, [US 1,853,030](https://patents.google.com/patent/US1853030A/en), filed 1930, granted 1932, expired. The charge, the 165 °C digestion and the yield table with and without pyridine at 4, 6 and 8 h.
11. *Preparation of cinnamic acid*, [US 4,568,764](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4568764), granted 1986, expired. Example 1: benzal chloride with sodium and potassium acetate and a stannic chloride catalyst in mineral oil, 17 h at 177–182 °C, 59% over two crops. Also the statement that an earlier Japanese catalyst process did not reproduce.
12. *Process for the preparation of optionally substituted cinnamic acid in the presence of a catalyst*, [US 4,609,756](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4609756), granted 1986, expired. Background, col. 1: the Perkin route's drawbacks and the ketene route's prior-art yields of 22, 30, 40 and 42%.
13. L. F. E. S. Soares et al., "Microwave-Assisted *vs.* Conventional Knoevenagel-Doebner Condensation for the Synthesis of 3-Arylacrylic Acids: a Pyridine-Rationalized Approach", *J. Braz. Chem. Soc.* 37 (spe2), 2026, [doi:10.21577/0103-5053.20260089](https://doi.org/10.21577/0103-5053.20260089). Open access. The 95% yield, the 50 mmol scale-up to 21.4 g and the conventional 8 h at 80 °C with 2 eq malonic acid in pyridine.
14. J. G. de Vries, "The Heck reaction in the production of fine chemicals", *Can. J. Chem.* 79 (2001) 1086–1092, [author copy](https://pure.rug.nl/ws/files/3082075/2001CanJChemdeVriesJG.pdf). The five products above 1 t/a, the 1–500 t/a range, and the sunscreen ester at pilot scale over Pd/C at 190 °C in 75–92% yield.
15. Ye Si, Ye Chuanfa and others, *New industrialised synthesis process for cinnamic acid by catalytic oxidation of cinnamaldehyde*, [CN 102826992](https://patents.google.com/patent/CN102826992B/zh), filed 2012-09-28, applicant recorded as a Hubei company, marked expired for unpaid fees. Read as a machine translation through a patent aggregator. **No value from it is used**; it is cited for the claim of an unsupported nano-silver catalyst, the reported conditions and the inconsistency noted above.
16. *New method of synthesising cinnamic acid by catalytic oxidation of cinnamaldehyde*, [CN 1919822 A](https://patents.google.com/patent/CN1919822A/en), filed 2006. Read as a machine translation through a patent aggregator, which gave the three examples: 20/25/17 g caustic soda, 6/9/6 g of a silver/copper catalyst, 600 mL water, 60 g cinnamaldehyde at 0.5 g/min, oxygen at 4 and 3 L/min, 45–50 and 65–70 °C, acidification with hydrochloric acid to pH 2 or with sulfuric acid after a carbon treatment, giving 64.5 / 60.1 / 56.6 g at 95.8 / 89.3 / 84.1% and melting at 131–135 °C. **The balance above uses the first example only.** A summary page of the same example was found independently and agrees.

**Pointers only, no value used:** the issue cites [Cinnamic Acid in Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a07_099) and a Kirk-Othmer chapter; neither was accessed for this brief. The natural-grade certificate linked in the issue is an encrypted PDF that could not be read. A provincial environmental notice reported in a search result mentions an existing approval for 3,000 t/a of cinnamic acid at a third company, but the page did not load and **that figure is not used**.
