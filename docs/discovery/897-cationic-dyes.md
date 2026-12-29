# Cationic dyes: C.I. Basic Blue 41

Discovery brief for [#897](https://github.com/ChemE-as-Code/process-library/issues/897), under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, **unreviewed**. No process ID is reserved. Calculation maturity: not assessed.

**Choice:** model **C.I. Basic Blue 41 as its tetrachlorozincate salt** (CAS 69852-41-1), a blue azo dye for acrylic fibre. It is made in three steps in water: diazotise 2-amino-6-methoxybenzothiazole, couple it to *N*-ethyl-*N*-(2-hydroxyethyl)aniline, then methylate the dye base with dimethyl sulfate. Zinc chloride and salt precipitate the product.

**Main findings:**

- **The dye was made industrially.** US government statistics list two manufacturers in 1976 and three in 1984 [5, 6]. One of the 1976 names, Toms River Chemical, also owns the patent used here for the methylation step [1].
- **The recipes are laboratory scale.** No source found says which recipe a plant used.
- **The yield of the last step is not known.** The patent gives a product mass but no strength. The balance uses an **ASSUMED** 95%.
- **Dimethyl sulfate is charged at 4.3 mol per mol of dye base.** Most of it ends up as salt and methanol in the wastewater (*calculated*).
- **About 87% of the zinc goes to wastewater,** roughly 470 kg of zinc per tonne of dye (*calculated*). This is the first thing to improve.

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line, read from page scans.

**Out of scope:** the triarylmethane cationic dyes, such as Crystal Violet and Malachite Green, also belong to this class. They are excluded by maintainer decision in #897.

## Product

| Item | Value | Status |
| --- | --- | --- |
| Trade identity | C.I. Basic Blue 41, C.I. 11105 (11154 is also quoted) | [7, 9] |
| Reference salt | Tetrachlorozincate, two dye cations per zinc: C38H46Cl4N8O4S2Zn, CAS 69852-41-1, EC 274-158-6 | [8]; 950.1 g/mol *calculated* |
| Salt usually quoted by suppliers | Methyl sulfate, C20H26N4O6S2, CAS 12270-13-2, 482.6 g/mol | [7, 10] |
| Sales form | Powder for acrylic dyeing | [9, 10] |
| Strength basis | 100% dye salt. One supplier sells a "300%" grade without defining the reference strength | [10]; commercial basis **OPEN** |
| Conversion | 1 t of the zinc salt holds as much dye cation as 1.016 t of the methyl sulfate | *calculated* |

**Why the zinc salt.** The best recipe adds zinc chloride, so it cannot give the pure methyl sulfate. The patent draws the product as a simple chloride [1, Example 1], but its own mass rules that out:

| If the 49 g of dried product were pure | Yield on 35.6 g of dye base |
| --- | ---: |
| Chloride, 406.9 g/mol | 121%, impossible |
| Tetrachlorozincate (2:1), 475.1 g per mol of cation | 103% |
| Trichlorozincate (1:1), 543.2 g/mol | 90% |

All *calculated*. We take the tetrachlorozincate because it is a registered substance [8]. The 3% overshoot then means that the solid holds some water or salt. This is an inference: no zinc, chloride or dye analysis was found. Whether suppliers sell this salt under the CAS number of the methyl sulfate is also **OPEN**.

## Dye and route comparison

| Dye and route | Recipe evidence | Industrial evidence for the dye | Decision |
| --- | --- | --- | --- |
| **A. Basic Blue 41, methylated in water** | Dye base: 400 g amine batch [2, Example 1]. Methylation: 35.6 g base batch [1, Example 1] | Listed for BASF Wyandotte and Toms River Chemical in 1976 [5, pp. 90, 111]; BASF Wyandotte, Ciba-Geigy and Mobay in 1984 [6, pp. 63, 82] | **Reference** |
| B. Same dye, methylated in an organic solvent | Described as the earlier practice: solvent recovery, heating near the boiling point, tar and unreacted base [1, 1:39–61]. No recipe read | As A | Rejected |
| C. Close analogue with a dimethylamino group, methylated as a dry powder | 17.3 lb (7.8 kg) of base in a 4.6 ft³ (130 L) blender with methyl *p*-toluenesulfonate, 80–90 °C, under 1% base left [3, Example 4] | **OPEN** for this route | Variant to test: no solvent and no large excess, but the product is diluted with 51.6 lb of dextrin and Basic Blue 41 itself was not tried |
| D. Basic Yellow 28, a methine (hydrazone) dye | 123 g *p*-anisidine batch in dilute acetic acid. Dye base at 95% yield (*calculated*) [4, Example 13]. Methylated in 500 ml chlorobenzene [4, Example 20] | Listed for GAF and Mobay in 1976 [5, pp. 88, 111]; BASF Wyandotte in 1984 [6, pp. 62, 82] | Second choice |

Reading the evidence:

- **The statistics name the makers, not the routes or tonnages.** Listing means production or sales, reported or estimated [5, 6]. All basic blue dyes together were 1,967 thousand lb of US production in 1984, about 890 t [6, p. 54]. The share of Basic Blue 41 is **OPEN**.
- **Every recipe above is laboratory scale** except C, which is a small pilot batch. Plant scale is **OPEN** for all four routes.
- **D gives a cleaner dye base** and can deliver the methyl sulfate salt by evaporation [4, Example 21]. It is not the reference because its methylation examples report no product mass, and it needs chlorobenzene recovery.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of pure Basic Blue 41 tetrachlorozincate, contained in dried crude solid | Choice |
| Solid at the outlet | 1,087 kg per functional unit, 92% dye | *calculated* at the **ASSUMED** 95% yield |
| Capacity, site, hours | None proposed | **OPEN** |
| Feeds | The two organic intermediates, 42% nitrosylsulfuric acid, 96% sulfuric acid, 85% phosphoric acid, sulfamic acid, 50% caustic soda [2]; dimethyl sulfate, sodium bicarbonate, zinc chloride, salt [1]; water and ice | Commercial purities of the intermediates **OPEN** |

**Inside:** diazotisation, coupling, filtration of the dye base, methylation, precipitation, filtration, vacuum drying, vent treatment, destruction of leftover dimethyl sulfate, and collection of the liquors.

**Outside:** making the intermediates and dimethyl sulfate, final effluent treatment, blending to commercial strength, packing and dyeing.

## Process sequence

1. **Dissolve.** Dissolve the amine at 50–60 °C in water, phosphoric acid and sulfuric acid [2, Example 1].
2. **Diazotise.** Cool to −12 to −8 °C. Add nitrosylsulfuric acid over 1 h, then stir 1 h at −8 to −3 °C [2, Example 1].
3. **Couple.** Run the diazo solution at −2 to 0 °C into the coupler, dissolved in dilute sulfuric acid with sulfamic acid and ice. Stir 1 h [2, Example 1]. The sulfamic acid destroys excess nitrite (**ASSUMED** purpose).
4. **Isolate the dye base.** Raise the pH to 1.5 with caustic soda, dilute, filter and wash [2, Example 1]. Source [2] then dries the base. We keep it as wet cake, because [1] starts from cake at 45% solids (*calculated*).
5. **Methylate.** Stir the cake in water with sodium bicarbonate. Add dimethyl sulfate over 15 min at 25–30 °C and hold 1 h at 30 °C [1, Example 1]. The preferred pH is 4–8 [1, 3:32–36]. Water steers the methyl group to the ring nitrogen instead of the amine nitrogen [1, 2:14–39].
6. **Form the salt.** Dilute to 800 g per 35.6 g of base and bring to pH 4.5 with dilute sulfuric acid. Add zinc chloride and sodium chloride to precipitate the dye [1, Example 1].
7. **Dry.** Filter, then dry in vacuum at 70 °C [1, Example 1]. Cake moisture and dryer duty are **OPEN**.

If the dye cannot be isolated at once, the pH should be below 5.5, because the dye can otherwise split [1, 3:60–4:1].

**One inconsistency in [2].** The text of Example 1 names the 7-methoxy amine, but its drawn product and the preferred formula [2, 2:32–43] have the methoxy group in position 6. Basic Blue 41 needs the 6-methoxy amine (CAS 1747-60-0 [11]). We treat the text as an error.

## Reactions

Our notation: Ar–NH2 is the amine, H–Q the coupler, B the dye base Ar–N=N–Q (C18H20N4O2S) and D⁺ the methylated dye cation (C19H23N4O2S⁺).

1. Ar–NH2 + NOHSO4 → Ar–N2⁺ HSO4⁻ + H2O
2. Ar–N2⁺ HSO4⁻ + H–Q → B + H2SO4
3. B + (CH3)2SO4 → D⁺ CH3SO4⁻
4. 2 D⁺ CH3SO4⁻ + ZnCl2 + 2 NaCl → D2ZnCl4 + 2 NaCH3SO4

Side reactions included in the balance:

- (CH3)2SO4 + NaHCO3 → NaCH3SO4 + CH3OH + CO2
- HNO2 + H2NSO3H → N2 + H2SO4 + H2O

Overall: 2 C8H8N2OS + 2 C10H15NO + 2 NOHSO4 + 2 (CH3)2SO4 + ZnCl2 + 2 NaCl → C38H46Cl4N8O4S2Zn + 2 H2SO4 + 2 H2O + 2 NaCH3SO4

| Ideal feeds | kg/t dye | Ideal products | kg/t dye |
| --- | ---: | --- | ---: |
| 2-Amino-6-methoxybenzothiazole | 379.4 | Dye salt | 1,000.0 |
| *N*-Ethyl-*N*-(2-hydroxyethyl)aniline | 347.8 | Sulfuric acid | 206.4 |
| Nitrosylsulfuric acid | 267.5 | Sodium methyl sulfate | 282.2 |
| Dimethyl sulfate | 265.5 | Water | 37.9 |
| Zinc chloride | 143.4 | | |
| Sodium chloride | 123.0 | | |
| **Total** | **1,526.6** | **Total** | **1,526.5** |

All *calculated*. The 0.1 kg difference is rounding.

## Screening mass balance

### Yield basis

| Step | Data | Result, *calculated* |
| --- | --- | ---: |
| Dye base | 400 g amine (2.219 mol) and 380 g coupler (2.300 mol) in; 740 g of base at 98% purity (2.035 mol) out [2, Example 1] | 91.7% on amine, 88.5% on coupler |
| Dye base, sodium nitrite instead of nitrosylsulfuric acid | 41 g of amine at 88.5% purity in; 63.5 g of base at 96% purity out [2, Example 4] | 84.9% on amine |
| Methylation and precipitation | 35.6 g of base (0.0999 mol) in; 49 g of solid of unknown strength out [1, Example 1] | **OPEN**; 95% **ASSUMED** |
| Overall | 91.7% × 95% | 87.1% on amine |

**Scaling:**

- One methylation batch gives 0.0999 mol × 0.95 × 475.1 g/mol = 45.07 g of pure dye. Its feeds are multiplied by 1000 / 45.07 to give kg/t.
- That needs 35.6 × 1000 / 45.07 = 789.8 kg of dye base. One coupling batch makes 725.2 g, so its feeds are multiplied by 789.8 / 725.2 = 1.089.

**Yield sensitivity** (**ASSUMED** range, 90–100%): dye base 834–750 kg, amine 460–414 kg and dimethyl sulfate 1,265–1,138 kg per tonne of dye.

### Step 1: diazotisation and coupling

| In | kg/t dye | Out | kg/t dye |
| --- | ---: | --- | ---: |
| Amine | 435.6 | **Dye base, to step 2** | **789.8** |
| Coupler | 413.8 | Impurity in the dye base | 16.1 |
| Nitrosylsulfuric acid, 100% | 336.2 | Lost dye base equivalent | 55.7 |
| Sulfuric acid, 100% | 1,085.3 | Excess coupler | 14.4 |
| Phosphoric acid, 100% | 1,231.2 | Nitrogen gas | 6.4 |
| Sulfamic acid | 54.5 | Unused sulfamic acid | 32.3 |
| Caustic soda, 100% | 761.0 | Phosphoric acid | 1,006.0 |
| Water and ice | 16,468.9 | Sodium dihydrogen phosphate | 275.7 |
| | | Sodium hydrogen sulfate | 1,190.0 |
| | | Sodium sulfate | 484.1 |
| | | Sulfuric acid | 60.8 |
| | | Water | 16,855.2 |
| **Total** | **20,786.5** | **Total** | **20,786.5** |

Closure residual: 0.0 kg. **ASSUMED** to close it:

- The other 58% of the nitrosylsulfuric acid solution is sulfuric acid.
- The caustic use is our estimate, because [2] gives only the end point of pH 1.5. We used ideal acid constants (pKa 1.99 for hydrogen sulfate and 2.15 for phosphoric acid, both **ASSUMED**) and an 18 L batch volume.
- All amine is diazotised. The missing 8.3% is booked as dye base equivalent in the liquor, less the impurity in the cake. Its real composition is **OPEN**.
- Dilution and wash water are left out, because [2] gives no amounts.

### Step 2: methylation, precipitation and drying

| In | kg/t dye | Out | kg/t dye |
| --- | ---: | --- | ---: |
| Dye base | 789.8 | **Dye salt** | **1,000.0** |
| Dimethyl sulfate | 1,198.0 | Other matter in the solid, booked as water | 87.1 |
| Sodium bicarbonate | 843.0 | Lost dye, as methyl sulfate salt | 53.5 |
| Sulfuric acid, 100% | 135.0 | Sodium methyl sulfate | 1,258.7 |
| Zinc chloride | 1,118.1 | Methanol | 233.4 |
| Sodium chloride | 155.3 | Carbon dioxide | 441.6 |
| Water | 15,237.8 | Sodium sulfate | 195.5 |
| | | Zinc chloride | 974.7 |
| | | Sodium chloride | 32.3 |
| | | Water | 15,200.3 |
| **Total** | **19,477.0** | **Total** | **19,477.1** |

Closure residual: 0.1 kg, from rounding. **ASSUMED** to close it:

- All excess dimethyl sulfate reacts with bicarbonate within the batch. A real batch may still contain some, see [Hazards](#hazards-and-restrictions).
- Sulfuric acid is just enough to destroy the leftover bicarbonate.
- The 16.1 kg of impurity from step 1 is left out, because [1] states its charge as 100% dye.
- Water in the dilute sulfuric acid and in the zinc chloride solution is left out, because [1] gives no amounts. Any cake wash is left out too: [1] mentions none.
- Water of the wet filter cake is counted with the liquor.

About 963 kg of the step 2 water arrives with the wet dye base cake, so it must not be counted twice when the steps are joined.

## Wastewater and waste

All *calculated* from the tables above, per tonne of dye:

| Stream | Total | Main contents |
| --- | ---: | --- |
| Step 1 liquor, strongly acidic | 19.0 t | 3.0 t of phosphoric and sulfuric acids and their sodium salts; coloured organics |
| Step 2 liquor | 17.9 t | 1.26 t sodium methyl sulfate, 0.97 t zinc chloride, 0.20 t sodium sulfate, 0.23 t methanol; lost dye |
| Off-gas | 0.45 t | Carbon dioxide and nitrogen; methanol and dimethyl sulfate vapour **OPEN** |

- **Zinc.** The recipe charges 7.4 times the zinc chloride needed by the reaction if yield is complete. About 468 kg of zinc per tonne of dye leaves in the liquor. Test a smaller zinc charge, more salt instead of zinc, or zinc recovery.
- **Phosphate.** The step 1 liquor carries 1.2 t of phosphoric acid equivalent. Acid recovery or a phosphate-free medium decides much of the footprint.
- **Oxidant.** The route uses no oxidation step, so there are no spent oxidants. Leftover nitrite is destroyed with sulfamic acid.
- **Real volumes will be higher,** because wash water and the unstated dilution water are missing.
- **US rules, for orientation.** Azo dyes are inside the K181 hazardous waste listing for dye production. It applies when yearly amounts of named amines are exceeded [15]. Neither amine used here is on that list. The organic chemicals effluent rule covers SIC 2865, which includes dyes [16]. A specialist must confirm how these apply.

## Hazards and restrictions

| Substance | Finding | Source |
| --- | --- | --- |
| Basic Blue 41, zinc salt | Notified as toxic to aquatic life with long-lasting effects and as an eye irritant, each by 70% of 10 reports | [8] |
| Basic Blue 41, methyl sulfate | Notified as harmful if swallowed (65% of 208 reports), very toxic to aquatic life with long-lasting effects (53%) and causing severe burns and eye damage (52%) | [7] |
| 2-Amino-6-methoxybenzothiazole | Notified as harmful if swallowed and as an irritant | [11] |
| *N*-Ethyl-*N*-(2-hydroxyethyl)aniline | Notified as harmful if swallowed, damaging to eyes, toxic if inhaled and a skin sensitiser | [12] |
| Dimethyl sulfate | Fatal if inhaled, corrosive, absorbed through skin, probably carcinogenic to humans. No odour warning. Limit 0.1 ppm (TLV, 8 h) | [13] |
| Zinc chloride | Corrosive and very toxic to aquatic life | [14] |

Company notifications are not harmonised classifications, and the companies disagree with each other. No test data for the dye itself were read.

**Restrictions found:**

- **Hair dyes.** Basic Blue 41 and its salts are on the list of substances prohibited in cosmetics, when used in hair dye products [17, entry 1261].
- **Textiles.** Azo dyes that can release a listed aromatic amine above 30 mg/kg may not be used in textiles with long skin contact [18, entry 43]. The two amines expected if the azo bond of this dye is cut are 2-amino-6-methoxybenzothiazole and an *N*-substituted *p*-phenylenediamine (*calculated* from the structure). Neither is on the list of 22 amines [18, Appendix 8]. That does not show that they are harmless.
- Both texts were read in the version retained in UK law. The current EU text must be checked.

**Process hazards:**

- **Dimethyl sulfate excess.** Set an analytical limit for the liquor, the vent and the dried dye before design. None was found for this dye. For orientation, the dry process reports under 0.01% in a different dye [3, Example 1].
- **Gas release.** Methylation and neutralisation free about 442 kg of carbon dioxide per tonne of dye. Dosing rate, foaming and vent size are linked, and the vent can carry dimethyl sulfate vapour.
- **Heat.** Dimethyl sulfate reacts violently with bases and strong acids and gives off heat with water [13]. No calorimetry was found: **OPEN**.
- **Diazonium salt.** Keep it cold and in solution. Its decomposition onset is **OPEN**.

## Overlap and interfaces

`processes/`, `coverage.yaml` and `docs/discovery/` were searched again for this brief. No entry covers a cationic dye for acrylic fibre.

| Existing work | Relation |
| --- | --- |
| [Azo dyes, brief 863](863-azo-dyes.md) | Same diazotisation and coupling chemistry, but an anionic dye. It lists cationic dyes as a separate variant. Methylation and salt formation are new here |
| [Azine dyes, brief 861](861-azine-dyes.md) | Covers nigrosine and screens Methylene Blue, a cationic thiazine. Not repeated here |
| [Naphthoquinone dyes, brief 871](871-disperse-blue-20.md), [nitro dyes, brief 1662](1662-nitro-nitroso-dyes.md) | Disperse dyes for polyester. No shared step |
| [Benzaldehyde, brief 740](740-benzaldehyde.md) | No interface with this route |
| `phosgene-1` | **No interface.** No step uses phosgene |
| `n-n-dimethylaniline-1` | Not a feed here. It is the coupler for the close analogue in [2, Example 3] |
| `phenylhydrazine-1` | Also diazotises an aromatic amine. Possible source of model structure |
| `sulfuric-acid-1`, `phosphoric-acid-1`, `sodium-bicarbonate-1`, `chlor-alkali-1` | Direct feeds |
| `sodium-nitrite-1` | Feed only if sodium nitrite replaces nitrosylsulfuric acid |

**Gaps:** the library has no process for either organic intermediate, dimethyl sulfate, nitrosylsulfuric acid, sulfamic acid or zinc chloride. The methine dye candidate [#1091](https://github.com/ChemE-as-Code/process-library/issues/1091) should own Basic Yellow 28 if that dye is wanted.

## Open questions

**These block a Tier 1 entry:**

1. Composition of the isolated solid: dye, zinc, chloride and water. This fixes the salt form and the yield of the last step.
2. The salt and strength that suppliers actually sell, with a written specification.
3. Supply and inventories for the two organic intermediates and dimethyl sulfate.
4. Measured caustic use, wash water and liquor analysis for step 1.

**These also block a Tier 2 entry:**

1. A plant-scale recipe or capacity for any of the routes.
2. Heat of reaction and decomposition onset for the diazonium salt, the methylation and the dried dye.
3. Rate of dimethyl sulfate destruction, and its residue in the dye, liquor and vent.
4. Dye solubility against zinc and salt concentration, which sets the smallest zinc charge.
5. Filtration rates, cake moisture and dryer duty.
6. Cooling duty at −12 °C with and without ice.

**Next step:** a laboratory check or supplier analysis for question 1. Then draw a batch block flow diagram for route A, with the reduced zinc charge and route C as separate cases.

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
| 7 | PubChem, [CID 83008](https://pubchem.ncbi.nlm.nih.gov/compound/83008), Basic Blue 41 methyl sulfate | Identifiers, synonyms, GHS section | Free to read. Terms of the original contributors apply. Facts only |
| 8 | PubChem, [CID 138401582](https://pubchem.ncbi.nlm.nih.gov/compound/138401582), tetrachlorozincate salt | Identifiers, synonyms, GHS section | As 7 |
| 9 | Emperor Chemical, [Basic Blue 41 data page](https://emperordye.com/tds/basic-blue-41.html), undated | Page read | Supplier page, all rights reserved. Facts only |
| 10 | Autumn Color, [Basic Blue X-GRL 300%](https://autumnchem.com/product/basic-dye-basic-blue-41/), undated | Page read | As 9 |
| 11 | PubChem, [CID 15630](https://pubchem.ncbi.nlm.nih.gov/compound/15630) | Identity, GHS section | As 7 |
| 12 | PubChem, [CID 62338](https://pubchem.ncbi.nlm.nih.gov/compound/62338) | Identity, GHS section | As 7 |
| 13 | ILO/WHO, [Safety Card 0148, Dimethyl sulfate](https://inchem.org/documents/icsc/icsc/eics0148.htm), November 2008 | Full card | Free to read, © ILO/WHO. Facts only |
| 14 | ILO/WHO, [Safety Card 1064, Zinc chloride](https://inchem.org/documents/icsc/icsc/eics1064.htm) | Hazard and environment statements | As 13 |
| 15 | [40 CFR 261.32](https://www.law.cornell.edu/cfr/text/40/261.32) | K181 entry, paragraphs (b)(1) and (c) | US regulation |
| 16 | [40 CFR 414.11](https://www.law.cornell.edu/cfr/text/40/414.11) | Paragraph (a)(4) | US regulation |
| 17 | [Regulation (EC) No 1223/2009, Annex II](https://www.legislation.gov.uk/eur/2009/1223/annex/II), version retained in the UK | Entry 1261 | Open Government Licence |
| 18 | [Regulation (EC) No 1907/2006, Annex XVII](https://www.legislation.gov.uk/eur/2006/1907/annex/XVII), version retained in the UK | Entry 43 and Appendix 8 | As 17 |

The two encyclopedia articles named in #897 were not opened, and nothing was taken from them.
