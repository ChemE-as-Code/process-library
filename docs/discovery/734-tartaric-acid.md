# L(+)-Tartaric acid from wine-industry residues

**Unreviewed discovery brief for [#734](https://github.com/ChemE-as-Code/process-library/issues/734)**
under #174 and #306. No process ID is reserved. Calculation maturity and review are
*not assessed*. Numbers in brackets refer to the source register. **ASSUMED** marks a
choice made here, **OPEN** a missing input.

## Decision

| Item | Proposal |
| --- | --- |
| First model | Recovery from wine dregs (lees) through calcium tartrate, then decomposition with sulfuric acid |
| Product | Crystalline L(+)-tartaric acid, C₄H₆O₆, to the EU food-additive specification E 334 |
| Basis | 1 t of crystals, calculated as pure C₄H₆O₆. The balance below stops at the acid contained in calcium tartrate, because the crystal recovery is **OPEN** |
| Recovery basis | Tartrate, counted as C₄H₆O₆, from residue at the gate to crystals |
| Variants | Racemic acid from maleic anhydride; L(+)-acid from the same feed with an enzyme step; direct fermentation. Each has its own product record |
| Capacity, site, operating season, utilities | **OPEN** |

Recovery comes first because it gives the natural isomer without a resolution step, and
because its commercial use is documented. A certificate for Caviro Extra covers acid made
from wine lees, grape pomace and potassium bitartrate, with calcium tartrate made in
Faenza and the acid in Villorba [1, p. 2]. The intermediate is therefore shipped
between sites, so the model should be able to start or stop there.

## Boundary

| | Inside | Outside |
| --- | --- | --- |
| Feed | Wine dregs at the gate, with alcohol already removed | Wine making (#753), alcohol distillation |
| Section A | Hot digestion, solids removal, neutralisation, calcium tartrate precipitation, washing | Drying of spent dregs for feed or fertiliser |
| Intermediate | Calcium tartrate tetrahydrate, CaC₄H₄O₆·4H₂O | Sale of calcium tartrate as a product |
| Section B | Decomposition with sulfuric acid, gypsum filtration and washing, purification, vacuum evaporation, crystallisation, drying | Packaging |
| Reagents | Hydrated lime, gypsum, sulfuric acid, calcium carbonate, wash water | Their manufacture |
| Leaving | Gypsum, potassium sulfate liquor, spent dregs, evaporator condensate, mother-liquor purge | Final treatment and disposal |

**Out of scope:** potassium bitartrate (cream of tartar), Rochelle salt and calcium
tartrate as products. They belong to #735. Potassium bitartrate appears here only as the
main tartrate in the feed.

**Other residues.** Argols (tartar crusts) and marc (pressed skins) use the same chemistry.
Argols can be suspended and limed directly [4, p. 2]. For marc, [3, col. 3]
names the liquor from leached grape skins as a possible feed.
Their tartrate contents are **OPEN**, so neither is the first feed.

## Chemistry of the selected route

1. 2 KC₄H₅O₆ + Ca(OH)₂ → CaC₄H₄O₆ + K₂C₄H₄O₆ + 2 H₂O
2. K₂C₄H₄O₆ + CaSO₄ → CaC₄H₄O₆ + K₂SO₄
3. CaC₄H₄O₆ + H₂SO₄ → C₄H₆O₆ + CaSO₄

Lime alone recovers only half of the bitartrate as calcium salt. The other half stays
dissolved as neutral potassium tartrate until a second calcium source is added [2, col. 2].
Two consequences set the flowsheet:

- **Gypsum is both a reagent and a by-product.** Step 2 can use half of what step 3 makes.
  Whether recycled gypsum is clean enough is **OPEN**.
- **All potassium leaves in dilute liquor.** With gypsum it leaves as sulfate. With calcium
  chloride it leaves as chloride, which one patent recovers by crystallisation [4, p. 2].

## What the patents show

These are reported examples, not design values.

| Quantity | Value | Locator |
| --- | --- | --- |
| Moist dregs: water / potassium bitartrate / calcium tartrate | 54 / 14.2 / 0.8 % | [2, col. 6 l. 15–19] |
| Bitartrate in the reactor before calcium is added | 2–5 g/L | [2, col. 6 l. 53–55] |
| Tartaric acid in pure calcium tartrate | 57.7 % | [2, col. 1 l. 55–56] |
| Calcium tartrate solubility in water | about 0.04 % at 0 °C, 0.2 % at 85 °C | [2, col. 1 l. 57–60] |
| Decomposition with acid | Heated to 120 °F (49 °C), then held at 150–160 °F (66–71 °C) for half an hour | [5, p. 2, left col. l. 7–14] |
| Practical upper strength of the acid liquor | about 40 % tartaric acid | [5, p. 1, right col. l. 24–33] |
| Gypsum washing | Counter-current, with liquors of about 14 % and 2.5 %, then hot water | [5, p. 2, left col. l. 20–40] |
| Sulfate removal before crystallisation | Calcium salt at about 75 °C | [6, p. 1, right col. l. 23–32] |

The 57.7 % figure equals 150.087 / 260.21, so this patent expresses purity as the
**tetrahydrate**. The EU additive E 354 is the dihydrate [8]. Every calcium tartrate
analysis must state its hydrate, or be given as contained tartaric acid.

### Recovery to calcium tartrate, calculated from three examples

No patent states a recovery on total tartrate, so it is calculated here:
recovery = (product mass × tartaric acid content ÷ 150.087) ÷ (bitartrate ÷ 188.177 +
calcium tartrate ÷ 260.21). **ASSUMED**: calcium tartrate in the feed is the tetrahydrate.

| Example | Tartrate in | Product | Recovery |
| --- | --- | --- | ---: |
| [2], Example I, col. 5 l. 9–22 | 5,175 kg bitartrate + 750 kg calcium tartrate | 6,690 kg at 52.5 % tartaric acid | 77 % |
| [2], Example III, col. 6 l. 11–47 | 9,940 kg + 560 kg, in 70 t of moist dregs | about 13,000 kg at 52.5 % | 83 % |
| [3], col. 2 l. 35–69 | 50 kg + 10 kg | 80 kg at 87 % titre, read as tetrahydrate | 88 % |

The 52.5 % for Example I is taken from Example II, which reports the same mass and the same
91 % purity. Example I starts from digestion liquid, so its losses exclude the digestion
itself. A fourth patent claims about 99 % from argols [4, p. 2]; that is a cleaner feed and
is not applied to dregs.

Two checks on the evidence:

- **Gypsum dose agrees.** Reaction 2 needs 22.9 kg of gypsum for the 50 kg of bitartrate in
  [3]; the patent used 23 kg.
- **One acid dose does not.** [5, p. 2, left col. l. 5–9] prints about 100 lb of 93 % sulfuric
  acid for 1,500 lb of tartaric acid. Reaction 3 needs 1,054 lb. The printed figure is not used.

### Recovery from calcium tartrate to crystals: OPEN

No source found gives this recovery for an aqueous plant with mother-liquor recycle. The
nearest is a bench example [18, Example 1]: calcium tartrate is decomposed with 20 % sulfuric
acid, methanol is added, and the crude acid is recrystallised from water.

| Step in [18], Example 1 | Reported |
| --- | ---: |
| Crude acid from 500 g of calcium tartrate | 260 g, printed as 93.6 % |
| First crop, cooled from 75 °C to 5 °C | 117 g, 45 % of the crude acid |
| First and second crops together | 195 g, 75 % of the crude acid |

These values are **not applied** here. The solvent is not in the selected route, there are only
two crops and no recycle, and the hydrate is not stated: as tetrahydrate, 260 g would be 90 %,
not 93.6 %. The example does show that the recovery depends on how the mother liquor is reused,
so it must come from a solved recycle or plant data.

## Mass balance per tonne of tartaric acid in calcium tartrate

With the crystallisation recovery **OPEN**, no feed, reagent or gypsum figure is given per tonne
of crystals. The basis is 1,000 kg of tartaric acid **contained in the calcium tartrate sent to
section B**. Dividing a value by the recovery, once known, converts it to the crystal basis.

The ideal column is reactions 1–3 with pure bitartrate and full recovery to calcium tartrate. The
screening column uses the dregs of [2], Example III, and these inputs:

- Recovery to calcium tartrate 82.7 %, calculated above. **ASSUMED** equal for both tartrate
  salts; the rest leaves unreacted with the spent dregs.
- **ASSUMED** complete decomposition in section B. Tartrate left in the gypsum is **OPEN**.
- **ASSUMED** 2 % excess sulfuric acid, removed with calcium carbonate. The patents say only
  "slight" excess.
- **ASSUMED** calcium sulfate leaves as the dihydrate in both columns.

| kg per 1,000 kg tartaric acid in calcium tartrate | Ideal | Screening |
| --- | ---: | ---: |
| **Section A in** | | |
| Potassium bitartrate | 1,253.8 | 1,456.4 |
| Calcium tartrate tetrahydrate in the dregs | – | 82.1 |
| Calcium hydroxide | 246.8 | 237.2 |
| Gypsum, CaSO₄·2H₂O | 573.6 | 551.1 |
| Water bound as hydrate, net | 240.1 | 230.7 |
| *Total in* | *2,314.3* | *2,557.4* |
| **Section A out** | | |
| Calcium tartrate tetrahydrate to section B | 1,733.7 | 1,733.7 |
| Potassium sulfate in the liquor | 580.5 | 557.8 |
| Unrecovered potassium bitartrate | – | 251.7 |
| Unrecovered calcium tartrate | – | 14.2 |
| *Total out* | *2,314.3* | *2,557.4* |
| **Section B in** | | |
| Calcium tartrate tetrahydrate | 1,733.7 | 1,733.7 |
| Sulfuric acid, as H₂SO₄ | 653.5 | 666.5 |
| Calcium carbonate | – | 13.3 |
| Water bound as hydrate | – | 2.4 |
| *Total in* | *2,387.2* | *2,416.0* |
| **Section B out** | | |
| **Tartaric acid released: crystals, purge and cake losses together** | **1,000.0** | **1,000.0** |
| of which crystals | **OPEN** | **OPEN** |
| **Gypsum, dry** | **1,147.1** | **1,170.1** |
| Water released from the hydrate | 240.1 | 240.1 |
| Carbon dioxide | – | 5.9 |
| *Total out* | *2,387.2* | *2,416.0* |

**Closure residual:** below 0.05 kg in each section and column before rounding. The balance
covers reacting species only. Dregs solids, dilution water and wash water pass outside it.

**What follows from the screening case, on the same basis:**

- **Feed:** 10.3 t of moist dregs, or 4.7 t dry. They hold 1,209 kg of tartrate as tartaric
  acid, of which 209 kg is lost in section A. The loss in section B and the overall recovery
  to crystals are **OPEN**.
- **Acid:** 677 kg at 98.5 wt%, the strength `sulfuric-acid-1` delivers.
- **Gypsum:** 1.17 t dry. Recycling 551 kg to section A would leave a net 619 kg.
- **Liquor:** [2], Example III, processed about 6,000 L/h for 75 h for 70 t of dregs
  [col. 6 l. 41–48], or about 66 m³ here, before further dilution. At the
  solubilities above, that volume alone can hold 26–132 kg of calcium tartrate, 1.5–7.6 % of
  the amount made. The regulation gives a lower
  solubility for the dihydrate, about 0.01 g per 100 mL at 20 °C [8], so the loss is **OPEN**.
  Precipitation temperature and liquor recycle matter for yield.
- **Evaporation:** a 40 % liquor carries 1.5 t of water per tonne of dissolved acid. At
  2,358 kJ/kg, the latent heat of water at 60 °C [15], boiling all of it off once takes 3.5 GJ
  in a single effect. This excludes sensible heat, boiling-point rise, recrystallisation and
  digestion heat. The duty per tonne of crystals is **OPEN**. It does not size a steam system.

## First flowsheet

**ASSUMED** sequence, for the first stream table:

1. Digest the dregs in hot water, remove seeds, sand and coarse solids, and recover heat.
2. Dilute with returned liquor. Add lime and gypsum slurry over calcium tartrate seed crystals.
   Classify, centrifuge and wash the crystals.
3. Suspend the crystals in returned 25 % acid liquor and add sulfuric acid. Filter the gypsum
   and wash it counter-current, so that wash liquors return to the reactor.
4. Remove residual sulfate with a calcium salt, then colour with activated carbon.
5. Evaporate under vacuum, crystallise, centrifuge, wash, dry and screen. Recycle mother
   liquor with a purge. Recrystallise if the specification requires it.

Do not copy the whole purification of [6]. It removes iron with ferrocyanide and sulfate with
barium carbonate and oxalic acid. The toxicity of those residues and possible hydrogen cyanide
release in hot acid are **not assessed**, and oxalate is a limited impurity in E 334. Ion
exchange is a candidate replacement; its data are **OPEN**.

## Route comparison

| Route | Isomer obtained | Evidence | Position |
| --- | --- | --- | --- |
| Wine residues through calcium tartrate | L(+) | Certified commercial chain [1]; EFSA describes the same sequence from industry data [9] | **First model** |
| Wine residues through potassium bitartrate and cation exchange | L(+) | Patent flowsheet that avoids calcium tartrate [7] | Alternative; removes the gypsum but needs resin regeneration, **OPEN** |
| Maleic anhydride, peroxide epoxidation, chemical hydrolysis | DL with some meso | Bench and small continuous examples [10, 11, 12] | Separate variant; different product |
| Maleic anhydride, peroxide epoxidation, enzymatic hydrolysis | L(+) | Commercial since the late 1990s according to a review [13, §2] | Strongest later variant for the same product |
| Direct fermentation of sugar or 5-ketogluconate | L(+) | Potassium bitartrate, not the free acid, at 22.4 % of theory after 17 days from 5-ketogluconate [14, col. 3 l. 30–36] | Not selected |

### Racemic synthesis

C₄H₂O₃ + H₂O₂ + H₂O → C₄H₆O₆. One tonne needs 653.3 kg maleic anhydride, 226.6 kg hydrogen
peroxide and 120.0 kg water at full yield, which closes at 1,000.0 kg. Maleic acid
is epoxidised over tungstate to *cis*-epoxysuccinic acid, which is then hydrolysed.

- With free maleic acid, 70 % yield needs excess maleic acid, and recycling the mother liquor
  drops it below 50 % [10, col. 1 l. 29–41].
- The calcium maleate version reports 98 % [10, col. 2 l. 63–65]. Its feed was 2 mol of maleic
  anhydride but only about 1 mol each of peroxide and lime, so the yield refers to **one mole
  of acid calcium maleate**. On maleic anhydride, that first pass is about 49 %. The rest stays
  in the mother liquor for reuse.
- The cost of tungsten recovery, peroxide decomposition and salt waste is **OPEN**.

### Enzymatic hydrolysis

This is a biocatalytic step, not a fermentation to tartaric acid. Bacteria or their enzyme,
*cis*-epoxysuccinate hydrolase, open the epoxide made from maleic anhydride. The sodium
tartrate formed is then precipitated as calcium tartrate and decomposed with sulfuric acid
[9, 16]. **Section B is therefore shared with the wine route**, plus a crystallisation that
removes DL-tartaric acid [9]. This makes gypsum too, and its carbon source is fossil. Recent
work hydrolyses the calcium salt directly at 10 mL scale [16, CESCa results], which does not
support a plant design.

### Direct fermentation

[14, col. 1] calls the tartaric yield of the earlier glucose process very low. No open source
found here documents an operating plant for direct fermentation. The example in [14] stops at
precipitated potassium bitartrate and reports no analysis of it, so most of this route's product
data in the next table are **OPEN**.

## Stereochemistry and specification by route

Tartaric acid has two stereocentres. L(+) is the (2R,3R) form found in grapes, D(−) its mirror
image, DL (racemic acid) an equal mixture of the two, and meso an achiral diastereomer.
Older patents, including [14], write "d-tartaric" for *dextrorotatory*: that is the L(+)-acid.

| | Wine residues | Enzymatic | Racemic synthesis | Direct fermentation |
| --- | --- | --- | --- | --- |
| Isomer | L(+), (2R,3R) | L(+); the review reports nearly 100 % enantiomeric excess [13, abstract]. The D(−) enzyme gives the other isomer | DL, with 1.1–2.0 % meso from hydrolysis at pH 6.4–12 [11, Table I] and 9.2 mol% in an acid example [12, col. 13 l. 1–5] | L(+), (2R,3R), named "d-tartaric" in [14]. Enantiomeric excess and meso content **OPEN** |
| Specification used | E 334 | E 334 | None selected, **OPEN** | E 334 as the target; that a fermentation product meets it is **OPEN** |
| Assay, dry basis | at least 99.5 % | at least 99.5 % | **OPEN** | Target at least 99.5 %; achieved value **OPEN** |
| Specific rotation | +11.5° to +13.5° | +11.5° to +13.5° | Zero for the racemate and meso, so it fails E 334 | Target +11.5° to +13.5°; measured value **OPEN** |
| Lead | at most 2 mg/kg | at most 2 mg/kg | **OPEN** | Target at most 2 mg/kg; achieved value **OPEN** |
| Mercury | at most 1 mg/kg | at most 1 mg/kg | **OPEN** | Target at most 1 mg/kg; achieved value **OPEN** |
| Arsenic, cadmium | No limit in E 334; **OPEN** | No limit in E 334; **OPEN** | **OPEN** | No limit in E 334; **OPEN** |
| Impurities to add | Iron, colour, potassium, pesticide and mycotoxin carry-over: limits **OPEN** | Tungsten, molybdenum, vanadium, DL-acid, protein: limits **OPEN** | Maleic and fumaric acid, tungsten, meso-acid: limits **OPEN** | Residual 5-ketogluconate, protein, cells and nutrient salts; vanadium if the older glucose process is used [14, col. 1]: limits **OPEN** |

The E 334 values in the table are limits, not measured product data, for every route.

Other E 334 limits from Regulation (EU) No 231/2012 [8], which is also the source of the table values: loss on drying at most 0.5 %, sulphated
ash 1,000 mg/kg, and oxalates 100 mg/kg as oxalic acid.
Rotation is measured at 20 °C on a 20 % w/v aqueous solution. Later amendments, pharmacopoeia limits and a sulfate limit are **OPEN**.

EFSA's panel considered that acid from the chemical and microbiological route may carry
different impurities and needs its own specification, with limits for catalyst metals [9].
The L(+) routes therefore share an isomer but **not** automatically a specification.

**Consequence for the library:** the racemic product needs its own chemical entry. It must not
be recorded as a second supplier of L(+)-tartaric acid.

## Library overlap

| Entry | Link |
| --- | --- |
| `sulfuric-acid-1` | Supplies the acid for section B at 98.5 wt% |
| `hydrated-lime-1` | Supplies the lime for section A |
| `lactic-acid-1` | Also acidifies a calcium salt and filters gypsum; a source of model structure, not of data |
| `maleic-anhydride-1`, `hydrogen-peroxide-1` | Feeds for both synthetic variants |
| `fumaric-acid-1` | Its first step hydrolyses maleic anhydride to maleic acid. Fumaric acid itself is the *trans* isomer and is not the feed of the cited synthesis |
| `potassium-hydroxide-1` | Alkali for potassium salts, relevant to #735 only. Potassium carbonate has a chemical entry but no process |
| #753 wine production | Should hand over dregs, argols and marc with tartrate stated as tartaric acid |
| #735 tartrate salts | Shares section A and the bitartrate feed; the mother-liquor split must be agreed |

No `coverage.yaml` entry covers tartaric acid, and `chemicals.yaml` has no entry for the acid or
its salts. This brief changes neither file.

## Open items

- **Residue:** composition and tartrate content of current lees, argols and marc, with season
  and storage losses. The only analysis used here comes from a 1963 patent.
- **Recovery:** plant yields for sections A and B, wash losses, purge split. The recovery from
  calcium tartrate to crystals blocks every figure per tonne of product.
- **Solubility:** the two calcium tartrate values above disagree. Also needed: tartaric acid, bitartrate and calcium tartrate against temperature, pH and
  potassium sulfate. Needed before either crystalliser is modelled.
- **Gypsum:** hydrate formed at the chosen acid strength and temperature, residual tartrate,
  colour, reuse in section A, and an outlet or landfill class.
- **Potassium liquor and spent dregs:** strength, organic load, and use as fertiliser or feed.
- **Energy:** digestion heat, number of evaporator effects, drying, seasonal operation.
- **Allocation:** whether dregs enter as waste or as a priced co-product of wine.
- **Safety:** not assessed. Start with sulfuric acid handling, hot acid slurry, combustible
  product dust, carbon dioxide from carbonate, and residual ethanol in dregs.

## Next deliverable

A stream table for section B from a specified calcium tartrate feed, with separate tartrate,
calcium, sulfate and water closures and the mother-liquor recycle solved. It needs the
solubility data first. Section A follows once #753 or a measured analysis fixes the dregs.

## Source register

US patents are cited by column and line, or by page where columns are not numbered. The scans
of the cited passages were read, except for [18]. Patent facts are restated in our own words.

1. SGS Italia, [certificate IT24/00001413 for Caviro Extra](https://caviroextra.it/wp-content/uploads/2025/03/2025_SGS_Certificate-for-Tartaric-Acid-of-Agricultural-Origin-Rev.-0-eng.pdf), 2024. All rights reserved: raw materials and sites cited as facts, no process numbers.
2. I. Dabul, [US 3,114,770](https://patents.google.com/patent/US3114770A/en), calcium tartrate from wine dregs, 1963. US patent.
3. E. Petrich, [US 2,870,202](https://patents.google.com/patent/US2870202A/en), calcium tartrate without prior decantation, 1959. US patent.
4. G. Braun, [US 2,303,602](https://patents.google.com/patent/US2303602A/en), calcium tartrate from argols with potassium chloride recovery, 1942. US patent.
5. G. Braun, [US 2,303,603](https://patents.google.com/patent/US2303603A/en), concentrated tartaric acid from calcium tartrate, 1942. US patent.
6. G. Braun, [US 2,303,607](https://patents.google.com/patent/US2303607A/en), purification of the acid liquor, 1942. US patent.
7. D. Stein et al., [US 7,311,837 B2](https://patents.google.com/patent/US7311837B2/en), bitartrate crystallisation and cation exchange, 2007. US patent; description only.
8. [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/eli/reg/2012/231/oj), Annex, entries E 334 and E 354. Consolidated text of 23 April 2024 read. Reuse permitted with acknowledgement.
9. EFSA FAF Panel, [re-evaluation of tartaric acid and tartrates](https://doi.org/10.2903/j.efsa.2020.6030), *EFSA Journal* 18(3), 6030, 2020. Manufacturing process section. CC BY-ND 4.0: facts in our own words, no process numbers.
10. H. Wagner, F. Schäfer, [US 3,769,339](https://patents.google.com/patent/US3769339A/en), calcium tartrate from calcium maleate, 1973. US patent.
11. Bosch et al., [US 5,087,746](https://patents.google.com/patent/US5087746A/en), hydrolysis of epoxysuccinate, 1992. US patent; Table I is in relative weight percent.
12. [US 4,150,241](https://patents.google.com/patent/US4150241A/en), racemic and meso-tartaric acid with catalyst separation, 1979. US patent.
13. J. Xuan, Y. Feng, [enantiomeric tartaric acid by *cis*-epoxysuccinate hydrolase](https://doi.org/10.3390/molecules24050903), *Molecules* 24, 903, 2019. CC BY 4.0.
14. L. B. Lockwood, G. E. N. Nelson, [US 2,559,650](https://patents.google.com/patent/US2559650A/en), fermentation of 5-ketogluconate, 1951. US patent, assigned to the US Government.
15. `chemicals` 1.5.2 (MIT), IAPWS-95 water equation (Wagner and Pruß, 2002; not read here), saturation at 333.15 K. Molar masses in this brief also come from this package.
16. Ouyang et al., [fed-batch biotransformation of *cis*-epoxysuccinate](https://doi.org/10.1186/s40643-026-01010-x), *Bioresources and Bioprocessing* 13, 2026. CC BY 4.0.
17. [Ullmann's Encyclopedia, Tartaric Acid](https://doi.org/10.1002/14356007.a26_163). Proprietary, pointer from the issue, not used for any value.
18. I. Szekely et al., [AT 398 760 B](https://patents.google.com/patent/AT398760B/de), L(+)-tartaric acid from calcium tartrate with organic solvents, 1995. Austrian patent; machine-read text, not the scan.
