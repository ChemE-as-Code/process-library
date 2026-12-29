# Cationic dyes: C.I. Basic Blue 41

Discovery brief for [#897](https://github.com/ChemE-as-Code/process-library/issues/897), under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, **unreviewed**. No process ID is reserved. Calculation maturity: not assessed.

**Choice:** model **C.I. Basic Blue 41 as its methyl sulfate salt** (CAS 12270-13-2), a blue azo dye for acrylic fibre, delivered as an acidic aqueous liquid. It is made in three steps: diazotise 2-amino-6-methoxybenzothiazole, couple it to *N*-ethyl-*N*-(2-hydroxyethyl)aniline in water, then methylate the dried dye base with dimethyl sulfate in gamma-butyrolactone. The reaction mixture is diluted and sold as a liquid; the dye itself is never isolated.

**Main findings:**

- **The salt is a sold product.** A Hoechst patent describes a commercially available liquid brand of Basic Blue 41 with about 20% dye methyl sulfate [19, 2:41–44].
- **A recipe leads directly to that salt.** BASF methylates in gamma-butyrolactone and dilutes with water and acetic acid [20]. Basic Blue 41 is its Example 4, but the quantities are given only for a related dye, Example 1.
- **The dye was made industrially.** US government statistics list two manufacturers in 1976 and three in 1984 [5, 6]. They do not name the salt or the route.
- **The recipes are laboratory scale,** and no yield is stated for the methylation. The balance uses an **ASSUMED** 95%.
- **Nearly all the wastewater comes from the first stage:** about 19.7 t per tonne of dye, with 3.0 t of acids and salts (*calculated*).
- **Overall closure is 0.1 kg on 24,006 kg of feeds,** with the impurity of the dye base followed through both stages (*calculated*).

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line, read from page scans.

**Out of scope:** the triarylmethane cationic dyes, such as Crystal Violet and Malachite Green, also belong to this class. They are excluded by maintainer decision in #897.

## Product

| Item | Value | Status |
| --- | --- | --- |
| Trade identity | C.I. Basic Blue 41, C.I. 11105 (11154 is also quoted) | [7, 9] |
| Reference salt | Methyl sulfate, C20H26N4O6S2, CAS 12270-13-2, EC 235-546-0 | [7]; 482.6 g/mol *calculated* |
| Sales form, liquid | About 20% dye methyl sulfate, 20% acetic acid and 60% water | [19, 2:41–44] |
| Sales form, powder | Sold for acrylic dyeing under CAS 12270-13-2, at "250%" or "300%" strength | [10, 21]; the reference strength is not defined, **OPEN** |
| Strength basis here | 100% methyl sulfate salt, contained in the liquid | Choice |

### Which salt is sold

| Salt | Evidence | Conclusion |
| --- | --- | --- |
| **Methyl sulfate**, CAS 12270-13-2 | Named as the dye in a commercially available liquid brand in four examples [19, Examples 1, 16, 20 and 21]. Listed as REACH-registered and as active in US commerce under TSCA [7]. Suppliers use this CAS number [21] | **Reference** |
| Chlorozincate; the 2:1 tetrachlorozincate is CAS 69852-41-1, EC 274-158-6 [8] | Used "100% pure as chlorozincate" to make a powder blend [19, 4:29–32]. That source does not call it a commercial brand and gives no zinc ratio | Real product form; present sale **OPEN** |
| Chloride, 406.9 g/mol | Drawn as the product of the aqueous recipe [1, Example 1] | Possible; sale **OPEN** |

### What the aqueous recipe makes

The older recipe [1, Example 1] precipitates the dye with zinc chloride and salt. It reports 49 g of dried solid from 35.6 g (0.0999 mol) of dye base, with no analysis. The mass does not tell which salt it is (all *calculated*):

| Salt | Most dye salt that 0.0999 mol can give | Least share of other matter in the 49 g |
| --- | ---: | ---: |
| Chloride | 40.6 g | 17% |
| Tetrachlorozincate (2:1) | 47.4 g | 3% |
| Trichlorozincate (1:1) | 54.3 g | none needed; 90% yield if pure |

So the solid cannot be **pure** chloride, but it can be **impure** chloride: 17% or more of salts or water would explain the mass, and the recipe adds zinc chloride and common salt to the liquor. A chlorozincate or a mixture also fits. The salt form of this solid is **OPEN**, and this is one reason why the recipe is not the reference.

## Dye and route comparison

| Dye and route | Recipe evidence | Industrial evidence for the dye | Decision |
| --- | --- | --- | --- |
| **A. Basic Blue 41, methylated in gamma-butyrolactone** | Dye base: 400 g amine batch [2, Example 1]. Methylation: 335 g (1 mol) batch of a related dye [20, Example 1]; "the same method" gives Basic Blue 41 [20, 4:68 and Example 4] | Listed for BASF Wyandotte and Toms River Chemical in 1976 [5, pp. 90, 111]; BASF Wyandotte, Ciba-Geigy and Mobay in 1984 [6, pp. 63, 82] | **Reference:** gives the methyl sulfate in a liquid like the one sold |
| B. Same dye, methylated in water and precipitated with zinc chloride | 35.6 g base batch [1, Example 1] | As A. The patent owner, Toms River Chemical, is one of the 1976 makers | Rejected as reference: salt form of the solid unknown, 4.3 mol of dimethyl sulfate per mol of base, and 50.4 g of zinc chloride per 35.6 g of base |
| B2. Same dye, methylated in chlorobenzene, chloroform or similar | Described as the earlier practice: solvent recovery, heating near the boiling point, tar and unreacted base [1, 1:39–61]. No recipe read | As A | Rejected |
| C. Close analogue with a dimethylamino group, methylated as a dry powder | 17.3 lb (7.8 kg) of base in a 4.6 ft³ (130 L) blender with methyl *p*-toluenesulfonate, 80–90 °C, under 1% base left [3, Example 4] | **OPEN** for this route | Variant to test: no solvent and no large excess, but the product is diluted with 51.6 lb of dextrin and Basic Blue 41 itself was not tried |
| D. Basic Yellow 28, a methine (hydrazone) dye | 123 g *p*-anisidine batch in dilute acetic acid. Dye base at 95% yield (*calculated*) [4, Example 13]. Methylated in 500 ml chlorobenzene [4, Example 20] | Listed for GAF and Mobay in 1976 [5, pp. 88, 111]; BASF Wyandotte in 1984 [6, pp. 62, 82] | Second choice |

Reading the evidence:

- **The statistics name the makers, not the routes or tonnages.** Listing means production or sales, reported or estimated [5, 6]. All basic blue dyes together were 1,967 thousand lb of US production in 1984, about 890 t [6, p. 54]. The share of Basic Blue 41 is **OPEN**.
- **Every recipe above is laboratory scale** except C, which is a small pilot batch. Plant scale is **OPEN** for all routes.
- **D gives a cleaner dye base** and can deliver the methyl sulfate salt by evaporation [4, Example 21]. It is not the reference because its methylation examples report no product mass, and it needs chlorobenzene recovery.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of Basic Blue 41 methyl sulfate (100%), contained in the liquid product | Choice |
| Liquid at the outlet | 4,221 kg per functional unit, 23.7% dye | *calculated* at the **ASSUMED** 95% yield |
| Capacity, site, hours | None proposed | **OPEN** |
| Feeds | The two organic intermediates, 42% nitrosylsulfuric acid, 96% sulfuric acid, 85% phosphoric acid, sulfamic acid, 50% caustic soda, water and ice [2]; dimethyl sulfate, gamma-butyrolactone, activated carbon, acetic acid and water [20] | Commercial purities of the intermediates **OPEN** |

**Inside:** diazotisation, coupling, filtration, washing and drying of the dye base, methylation, destruction of leftover dimethyl sulfate, carbon filtration, dilution, vent treatment, and collection of the liquor and filter cake.

**Outside:** making the intermediates and dimethyl sulfate, final effluent treatment, packing and dyeing.

## Process sequence

1. **Dissolve.** Dissolve the amine at 50–60 °C in water, phosphoric acid and sulfuric acid [2, Example 1].
2. **Diazotise.** Cool to −12 to −8 °C. Add nitrosylsulfuric acid over 1 h, then stir 1 h at −8 to −3 °C [2, Example 1].
3. **Couple.** Run the diazo solution at −2 to 0 °C into the coupler, dissolved in dilute sulfuric acid with sulfamic acid and ice. Stir 1 h [2, Example 1]. The sulfamic acid destroys excess nitrite (**ASSUMED** purpose).
4. **Isolate the dye base.** Raise the pH to 1.5 with caustic soda, dilute, filter, wash and dry [2, Example 1].
5. **Methylate.** Add the dye base to gamma-butyrolactone while heating to 85–90 °C. Add dimethyl sulfate over 1 h at 80–90 °C and stir for 5 h [20, Example 1].
6. **Destroy the excess.** Cool to 50 °C, add water and stir 45 min at 70 °C [20, Example 1].
7. **Clarify and dilute.** Add activated carbon and filter. Dilute with acetic acid and water to the wanted strength [20, Example 1]. No salt is added and no dye is precipitated.

**Two inconsistencies in the patents.** Basic Blue 41 needs the 6-methoxy amine (CAS 1747-60-0 [11]).

- The text of [2, Example 1] names the 7-methoxy amine, but its drawn product and preferred formula [2, 2:32–43] have the methoxy group in position 6.
- The drawing of [20, Example 4] places the methoxy group in position 5, but the description names only 2-amino-6-methoxybenzothiazole as the methoxy amine [20, 2:6–10].

We treat both as errors (**ASSUMED**). The rest of the structure in [20, Example 4], with the methyl sulfate anion, is that of Basic Blue 41.

## Reactions

Our notation: Ar–NH2 is the amine, H–Q the coupler, B the dye base Ar–N=N–Q (C18H20N4O2S) and D⁺ the methylated dye cation (C19H23N4O2S⁺).

1. Ar–NH2 + NOHSO4 → Ar–N2⁺ HSO4⁻ + H2O
2. Ar–N2⁺ HSO4⁻ + H–Q → B + H2SO4
3. B + (CH3)2SO4 → D⁺ CH3SO4⁻

Side reactions included in the balance:

- NOHSO4 + H2O → HNO2 + H2SO4
- HNO2 + H2NSO3H → N2 + H2SO4 + H2O
- (CH3)2SO4 + H2O → CH3OH + CH3HSO4

Overall: C8H8N2OS + C10H15NO + NOHSO4 + (CH3)2SO4 → C20H26N4O6S2 + H2SO4 + H2O

| Ideal feeds | kg/t dye | Ideal products | kg/t dye |
| --- | ---: | --- | ---: |
| 2-Amino-6-methoxybenzothiazole | 373.5 | Dye methyl sulfate | 1,000.0 |
| *N*-Ethyl-*N*-(2-hydroxyethyl)aniline | 342.4 | Sulfuric acid | 203.2 |
| Nitrosylsulfuric acid | 263.3 | Water | 37.3 |
| Dimethyl sulfate | 261.4 | | |
| **Total** | **1,240.6** | **Total** | **1,240.5** |

All *calculated*. The 0.1 kg difference is rounding.

## Screening mass balance

### Yield basis

| Step | Data | Result, *calculated* |
| --- | --- | ---: |
| Dye base | 400 g amine (2.219 mol) and 380 g coupler (2.300 mol) in; 740 g of base at 98% purity (2.035 mol) out [2, Example 1] | 91.7% on amine, 88.5% on coupler |
| Dye base, sodium nitrite instead of nitrosylsulfuric acid | 41 g of amine at 88.5% purity in; 63.5 g of base at 96% purity out [2, Example 4] | 84.9% on amine |
| Methylation | 1 mol of base with 238 g (1.887 mol) of dimethyl sulfate [20, Example 1]. Yield called high, no figure [20, 4:19–20] | **OPEN**; 95% **ASSUMED** |
| Overall | 91.7% × 95% | 87.1% on amine |

**Scaling:**

- 1 t of dye is 1,000 / 482.57 = 2.0722 kmol. At 95% yield it needs 2.1813 kmol, or 777.5 kg, of dye base.
- The base is 98% pure, so 777.5 × 2 / 98 = 15.9 kg of impurity comes with it.
- One coupling batch makes 725.2 g of base, so its feeds are multiplied by 777.5 / 725.2 = 1.0721 to give kg/t.
- The methylation feeds of [20, Example 1] are given for 1 mol of base and are multiplied by 2.1813. Using them for Basic Blue 41 is **ASSUMED**.

**Yield sensitivity** (**ASSUMED** range, 90–100%): dye base 821–739 kg, amine 453–407 kg and dimethyl sulfate 548–493 kg per tonne of dye.

### Step 1: diazotisation and coupling

| In | kg/t dye | Out | kg/t dye |
| --- | ---: | --- | ---: |
| Amine | 428.9 | **Dye base, to step 2** | **777.5** |
| Coupler | 407.4 | **Impurity in the dye base, to step 2** | **15.9** |
| Nitrosylsulfuric acid, 100% | 331.0 | Lost dye base equivalent | 54.8 |
| Sulfuric acid, 100% | 1,068.4 | Excess coupler | 14.2 |
| Phosphoric acid, 100% | 1,212.0 | Nitrogen gas | 6.3 |
| Sulfamic acid | 53.6 | Unused sulfamic acid | 31.8 |
| Caustic soda, 100% | 749.2 | Phosphoric acid | 990.3 |
| Water and ice | 16,212.9 | Sodium dihydrogen phosphate | 271.4 |
| | | Sodium hydrogen sulfate | 1,171.5 |
| | | Sodium sulfate | 476.6 |
| | | Sulfuric acid | 59.9 |
| | | Water | 16,593.2 |
| **Total** | **20,463.4** | **Total** | **20,463.4** |

Residual: 0.0 kg. **ASSUMED** to close it:

- The other 58% of the nitrosylsulfuric acid solution is sulfuric acid.
- The caustic use is our estimate, because [2] gives only the end point of pH 1.5. We used ideal acid constants (pKa 1.99 for hydrogen sulfate and 2.15 for phosphoric acid, both **ASSUMED**) and an 18 L batch volume.
- All amine is diazotised. The missing 8.3% is booked as dye base equivalent: 15.9 kg as impurity in the dried base and 54.8 kg in the liquor. The real composition of both is **OPEN**.
- Dilution and wash water are left out, because [2] gives no amounts. The water removed by the dryer is counted with the liquor.

### Step 2: methylation, clarification and dilution

| In | kg/t dye | Out | kg/t dye |
| --- | ---: | --- | ---: |
| **Dye base, from step 1** | **777.5** | **Dye methyl sulfate** | **1,000.0** |
| **Impurity in the dye base, from step 1** | **15.9** | Impurity from step 1, in the liquid | 15.9 |
| Dimethyl sulfate | 519.2 | Methyl hydrogen sulfate, in the liquid | 229.1 |
| Gamma-butyrolactone | 320.7 | Methanol, in the liquid | 65.5 |
| Water to destroy the excess | 1,090.7 | Gamma-butyrolactone, in the liquid | 320.7 |
| Activated carbon | 76.3 | Acetic acid, in the liquid | 691.5 |
| Acetic acid | 691.5 | Water, in the liquid | 1,898.0 |
| Water for dilution | 844.2 | Activated carbon, in the filter cake | 76.3 |
| | | Unconverted dye base, in the filter cake | 38.9 |
| **Total** | **4,336.0** | **Total** | **4,335.9** |

Residual: 0.1 kg, from rounding. **ASSUMED** to close it:

- The 5% of dye base that is not converted stays on the carbon. The split between carbon and liquid is **OPEN**.
- The impurity does not react and all of it stays in the liquid. This is the worst case for the product. It could also be methylated or held by the carbon.
- All excess dimethyl sulfate reacts with water to methanol and methyl hydrogen sulfate, and stops there. Real batches may still contain some, see [Hazards](#hazards-and-restrictions).
- Gamma-butyrolactone does not react. Its ring may open in hot acid: **OPEN**.
- Liquid held in the filter cake is left out.

### Overall closure

The dye base and its impurity leave step 1 and enter step 2, so they cancel. All *calculated*:

| Across both stages | In, kg/t dye | Out, kg/t dye |
| --- | ---: | ---: |
| Step 1 feeds | 20,463.4 | |
| Step 2 feeds other than the dye base cake | 3,542.6 | |
| Liquid product | | 4,220.7 |
| Step 1 liquor and dryer water | | 19,663.7 |
| Nitrogen gas | | 6.3 |
| Filter cake | | 115.2 |
| **Total** | **24,006.0** | **24,005.9** |

- **Mass residual: 0.1 kg, or 0.0004% of the feeds.** It is rounding.
- **Impurity:** 15.9 kg made in step 1, 15.9 kg into step 2, 15.9 kg out in the liquid. Residual 0.0 kg. It is 1.6% of the dye.
- **Sulfur:** 658.7 kg in and 658.7 kg out, counting the impurity and losses as dye base.

**What this shows.** The losses are set by difference and the reactions are balanced, so the closure checks our arithmetic and not the plant data. No measured liquor or product analysis is available to test it.

**Comparison with the sold liquid.** The calculated product has 23.7% dye, 16% acetic acid, 45% water, 7.6% gamma-butyrolactone, 5.4% methyl hydrogen sulfate and 1.6% methanol. About 779 kg more water would bring it to 20% dye. The brand in [19] is described by three rounded figures that add up to 100% and names no gamma-butyrolactone, so it was probably not made with this solvent or not fully described. That is **OPEN**.

## Wastewater and waste

All *calculated* from the tables above, per tonne of dye:

| Stream | Total | Main contents |
| --- | ---: | --- |
| Step 1 liquor, strongly acidic | 19.7 t | 3.0 t of phosphoric and sulfuric acids and their sodium salts; coloured organics |
| Filter cake from step 2 | 0.12 t dry | Activated carbon and unconverted dye base; retained liquid **OPEN** |
| Off-gas | 6 kg | Nitrogen; methanol, acetic acid and dimethyl sulfate vapour **OPEN** |

- **Phosphate.** The step 1 liquor carries 1.2 t of phosphoric acid equivalent. Acid recovery or a phosphate-free medium decides much of the footprint.
- **Step 2 has no process wastewater in the recipe.** Its solvent and by-products leave with the product and reach the dye house. Cleaning water is **OPEN**.
- **No zinc.** Zinc arises only in route B.
- **Oxidant.** The route uses no oxidation step, so there are no spent oxidants. Leftover nitrite is destroyed with sulfamic acid.
- **Real volumes will be higher,** because wash water and the unstated dilution water are missing.
- **US rules, for orientation.** Azo dyes are inside the K181 hazardous waste listing for dye production. It applies when yearly amounts of named amines are exceeded [15]. Neither amine used here is on that list. The organic chemicals effluent rule covers SIC 2865, which includes dyes [16]. A specialist must confirm how these apply.

## Hazards and restrictions

| Substance | Finding | Source |
| --- | --- | --- |
| Basic Blue 41, methyl sulfate | Notified as harmful if swallowed (65% of 208 reports), very toxic to aquatic life with long-lasting effects (53%) and causing severe burns and eye damage (52%) | [7] |
| 2-Amino-6-methoxybenzothiazole | Notified as harmful if swallowed and as an irritant | [11] |
| *N*-Ethyl-*N*-(2-hydroxyethyl)aniline | Notified as harmful if swallowed, damaging to eyes, toxic if inhaled and a skin sensitiser | [12] |
| Dimethyl sulfate | Fatal if inhaled, corrosive, absorbed through skin, probably carcinogenic to humans. No odour warning. Limit 0.1 ppm (TLV, 8 h) | [13] |
| Gamma-butyrolactone | Notified as harmful if swallowed, damaging to eyes, and causing drowsiness or dizziness | [14] |

Company notifications are not harmonised classifications, and the companies disagree with each other. No test data for the dye itself were read.

**Restrictions found:**

- **Hair dyes.** Basic Blue 41 and its salts are on the list of substances prohibited in cosmetics, when used in hair dye products [17, entry 1261].
- **Textiles.** Azo dyes that can release a listed aromatic amine above 30 mg/kg may not be used in textiles with long skin contact [18, entry 43]. The fragments below follow from the structure (*calculated*), and none is one of the 22 listed amines [18, Appendix 8].

| Source of the fragment | Fragment if the azo bond is cut | On the list of 22? |
| --- | --- | --- |
| Dye, benzothiazole side | 2-Amino-6-methoxy-**3-methyl**benzothiazolium, C9H11N2OS⁺ [22]; without its proton it is 6-methoxy-3-methylbenzothiazol-2(3*H*)-imine, C9H10N2OS [23] | No |
| Dye, aniline side | *N*-Ethyl-*N*-(2-hydroxyethyl)-*p*-phenylenediamine, C10H16N2O [24] | No |
| Residual unmethylated dye base, benzothiazole side | 2-Amino-6-methoxybenzothiazole, C8H8N2OS [11] | No |

The methyl group sits on the ring nitrogen and is not part of the azo bond, so it stays on the benzothiazole fragment. The amine used as feed is therefore **not** the fragment of the dye. It is expected only from dye base left unmethylated.

**What this comparison does not show.** It compares structures with a list. It is not the test that entry 43 requires (Appendix 10), it does not cover listed amines brought in as impurities, whose content is **OPEN**, and it does not show that the fragments are harmless. No toxicity data for the *N*-methyl fragment were read.

**Scope of the legal texts:**

- Both the cosmetics and the textile text were read in the version retained in UK law. The current EU text must be checked.

**Process hazards:**

- **Dimethyl sulfate excess.** The recipe leaves 0.94 mol per mol of base to be destroyed with water (*calculated*). The product is not isolated, so any residue goes to the customer. Set an analytical limit for the liquid and the vent before design. None was found for this dye.
- **Hot dimethyl sulfate.** Methylation runs at 80–90 °C [20], so closed equipment and vent treatment are needed.
- **Heat.** Dimethyl sulfate reacts violently with bases and strong acids and gives off heat with water [13]. No calorimetry was found: **OPEN**.
- **Diazonium salt.** Keep it cold and in solution. Its decomposition onset is **OPEN**.

## Overlap and interfaces

`processes/`, `coverage.yaml` and `docs/discovery/` were searched again for this brief. No entry covers a cationic dye for acrylic fibre.

| Existing work | Relation |
| --- | --- |
| [Butyrolactone, brief 880](880-butyrolactone.md) | Makes the methylation solvent. No process entry exists yet |
| [Azo dyes, brief 863](863-azo-dyes.md) | Same diazotisation and coupling chemistry, but an anionic dye. It lists cationic dyes as a separate variant. Methylation and salt formation are new here |
| [Azine dyes, brief 861](861-azine-dyes.md) | Covers nigrosine and screens Methylene Blue, a cationic thiazine. Not repeated here |
| [Naphthoquinone dyes, brief 871](871-disperse-blue-20.md), [nitro dyes, brief 1662](1662-nitro-nitroso-dyes.md) | Disperse dyes for polyester. No shared step |
| [Benzaldehyde, brief 740](740-benzaldehyde.md) | No interface with this route |
| `phosgene-1` | **No interface.** No step uses phosgene |
| `n-n-dimethylaniline-1` | Not a feed here. It is the coupler for the close analogue in [2, Example 3] |
| `phenylhydrazine-1` | Also diazotises an aromatic amine. Possible source of model structure |
| `sulfuric-acid-1`, `phosphoric-acid-1`, `chlor-alkali-1`, `acetic-acid-1`, `activated-carbon-1` | Direct feeds |
| `sodium-nitrite-1` | Feed only if sodium nitrite replaces nitrosylsulfuric acid |

**Gaps:** the library has no process for either organic intermediate, dimethyl sulfate, nitrosylsulfuric acid, sulfamic acid or gamma-butyrolactone. The methine dye candidate [#1091](https://github.com/ChemE-as-Code/process-library/issues/1091) should own Basic Yellow 28 if that dye is wanted.

## Open questions

**These block a Tier 1 entry:**

1. Yield of the methylation for Basic Blue 41 itself, and quantities for this dye instead of the related one.
2. Full composition of a sold liquid or powder: dye, solvent, methyl hydrogen sulfate, and the meaning of "300%".
3. Supply and inventories for the two organic intermediates and dimethyl sulfate.
4. Measured caustic use, wash water and liquor analysis for step 1.
5. Identity of the 2% impurity in the dye base, and where it goes in step 2.

**These also block a Tier 2 entry:**

1. A plant-scale recipe or capacity for any of the routes.
2. Heat of reaction and decomposition onset for the diazonium salt, the methylation and the dried dye base.
3. Rate of dimethyl sulfate destruction, and its residue in the liquid and vent.
4. Solubility and storage life of the liquid, and stability of gamma-butyrolactone in it.
5. Filtration rates, cake moisture and dryer duty for the dye base.
6. Cooling duty at −12 °C with and without ice.

**Next step:** a laboratory check or supplier analysis for question 1. Then draw a batch block flow diagram for route A, with routes B and C as separate cases.

## Source register

Only sources that were opened are listed. Facts are restated in our own words. Public access to a patent gives no right to copy its text and says nothing about freedom to operate.

| No. | Source | Read | Access and terms |
| --- | --- | --- | --- |
| 1 | H. Illy (Toms River Chemical Corp.), [US 3,991,043](https://patents.google.com/patent/US3991043A/en), 9 November 1976 | Description and Examples 1–4 in page scans | Free to read, US patent. Facts only |
| 2 | R. Bermes (BASF AG), [US 5,597,905](https://patents.google.com/patent/US5597905A/en), 28 January 1997 | Description and Examples 1–4 in page scans | As 1 |
| 3 | R. B. Balsley (American Cyanamid Co.), [US 4,081,436](https://patents.google.com/patent/US4081436A/en), 28 March 1978 | Full text in page scans | As 1 |
| 4 | R. Raue, H.-P. Kühlthau (Bayer AG), [US 4,376,728](https://patents.google.com/patent/US4376728A/en), 15 March 1983 | Columns 1–16 in page scans | As 1 |
| 5 | US International Trade Commission, [Synthetic Organic Chemicals, 1976](https://archive.org/details/micro_IA41153510_0291) | Printed pp. 88, 90 and 111 | US government report, scan on the Internet Archive |
| 6 | US International Trade Commission, [Synthetic Organic Chemicals, 1984](https://archive.org/details/micro_IA41152806_0873) | Printed pp. 54, 62, 63 and 82 | As 5 |
| 7 | PubChem, [CID 83008](https://pubchem.ncbi.nlm.nih.gov/compound/83008), Basic Blue 41 methyl sulfate | Identifiers, synonyms, GHS section, REACH and TSCA listings | Free to read. Terms of the original contributors apply. Facts only |
| 8 | PubChem, [CID 138401582](https://pubchem.ncbi.nlm.nih.gov/compound/138401582), tetrachlorozincate salt | Identifiers, synonyms, GHS section | As 7 |
| 9 | Emperor Chemical, [Basic Blue 41 data page](https://emperordye.com/tds/basic-blue-41.html), undated | Page read | Supplier page, all rights reserved. Facts only |
| 10 | Autumn Color, [Basic Blue X-GRL 300%](https://autumnchem.com/product/basic-dye-basic-blue-41/), undated | Page read | As 9 |
| 11 | PubChem, [CID 15630](https://pubchem.ncbi.nlm.nih.gov/compound/15630) | Identity, GHS section | As 7 |
| 12 | PubChem, [CID 62338](https://pubchem.ncbi.nlm.nih.gov/compound/62338) | Identity, GHS section | As 7 |
| 13 | ILO/WHO, [Safety Card 0148, Dimethyl sulfate](https://inchem.org/documents/icsc/icsc/eics0148.htm), November 2008 | Full card | Free to read, © ILO/WHO. Facts only |
| 14 | PubChem, [CID 7302](https://pubchem.ncbi.nlm.nih.gov/compound/7302), gamma-butyrolactone | GHS section | As 7 |
| 15 | [40 CFR 261.32](https://www.law.cornell.edu/cfr/text/40/261.32) | K181 entry, paragraphs (b)(1) and (c) | US regulation |
| 16 | [40 CFR 414.11](https://www.law.cornell.edu/cfr/text/40/414.11) | Paragraph (a)(4) | US regulation |
| 17 | [Regulation (EC) No 1223/2009, Annex II](https://www.legislation.gov.uk/eur/2009/1223/annex/II), version retained in the UK | Entry 1261 | Open Government Licence |
| 18 | [Regulation (EC) No 1907/2006, Annex XVII](https://www.legislation.gov.uk/eur/2006/1907/annex/XVII), version retained in the UK | Entry 43 and Appendices 8 and 10 | As 17 |
| 19 | M. Hähnke, S. Ong, K. Hohmann (Hoechst AG), [US 4,765,797](https://patents.google.com/patent/US4765797A/en), 23 August 1988 | Full description and Examples 1–21 in page scans | As 1 |
| 20 | G. Hansen, J. P. Dix, H. Reichelt, C. Grund (BASF AG), [US 5,264,560](https://patents.google.com/patent/US5264560A/en), 23 November 1993 | Full text in page scans | As 1 |
| 21 | Alan Chemical Industries, [Basic Blue 41](https://www.alanchemindustries.com/dyestuff/cationic-dyes-for-textile/basic-blue-41.html), undated | Page read | As 9 |
| 22 | PubChem, [CID 21806761](https://pubchem.ncbi.nlm.nih.gov/compound/21806761) | Name and formula | As 7 |
| 23 | PubChem, [CID 314212](https://pubchem.ncbi.nlm.nih.gov/compound/314212) | Name and formula | As 7 |
| 24 | PubChem, [CID 66713](https://pubchem.ncbi.nlm.nih.gov/compound/66713) | Name and formula | As 7 |

The two encyclopedia articles named in #897 were not opened, and nothing was taken from them.
