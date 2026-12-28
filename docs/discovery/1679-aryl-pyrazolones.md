# Aryl pyrazolones (1-phenyl-3-methyl-5-pyrazolone as reference)

**First model proposed for [#1679](https://github.com/ChemE-as-Code/process-library/issues/1679):**
1-phenyl-3-methyl-5-pyrazolone (PMP) made batchwise by condensing phenylhydrazine with an
acetoacetic ester in an aqueous-alcoholic medium, closing the ring in the same vessel,
and isolating the solid by filtration or centrifugation, wet or dried.

The candidate name is `aryl-pyrazolones-1`; no process ID is reserved. This is an unreviewed
discovery brief under #306 and #174, and its calculation maturity is not assessed. Numbers in
parentheses such as (1) point to the [source register](#source-register); patent references add
the printed column and line (col., l.). **ASSUMED** marks a choice made here without a source,
**OPEN** a value no source in the register supports, and *calculated* a value derived here from
stoichiometry. No value is taken from an encyclopedia chapter, and no third-party text, table or
figure is reproduced.

## Reference product

**1-phenyl-3-methyl-5-pyrazolone**, C10H10N2O, CAS 89-25-8, molar mass 174.1992 g/mol (9).
It is the phenyl member named in #1679 and is chosen as the single reference product because:

- It is the member of the family with the fullest openly licensed process data found here: a
  1935 US patent giving charges, solvent, temperature window and isolated yield for it
  (1, col. 2, ll. 16–39). The same patent gives isolated yields, but no charges, for three
  ring-substituted aryl variants (1, col. 3, ll. 1–14), and an open-access laboratory
  preparation gives a flask-scale yield for the ester route to it (2, §3.2.1).
- It is a crystalline solid with a sharp identity check, melting at 126–128 °C in that patent
  (1, col. 2, ll. 37–39) and 127–130 °C in a recent open-access laboratory preparation
  (2, §3.2.1).
- Both ring-forming feeds have a library supplier or a library brief: `phenylhydrazine-1` for
  the arylhydrazine and `diketene-1` for the acetoacetyl feed.
- It is the parent of the derivative chemistry that #1679 puts out of scope (methylation to the
  phenazone family, nitrosation and reduction, azo coupling), so a model of it serves the
  downstream dye and pharmaceutical candidates without pre-judging them.

| Variant in scope of #1679 | What changes | Status here |
| --- | --- | --- |
| Sulfonated | Arylhydrazine carries a sulfonic group, so the product is water-soluble and is salted out or spray-dried rather than filtered from water | Named only. No arylhydrazine sulfonic acid supplier in the library, and no openly licensed route data collected |
| 3-carboxy and 3-carbethoxy | The acetoacetyl feed is replaced by a dialkyl oxaloacetate, or an azo intermediate from a diazonium salt and an acetylsuccinate ester rearranges before ring closure (#1679) | Named only. One lead found (8) is a CN patent whose text this library does not use for numbers, so its conditions stay **OPEN** |
| Both at once: the Tartrazine precursor, 1-(4-sulfophenyl)-3-carboxy-5-pyrazolone | Sulfonated arylhydrazine *and* a 3-carboxy group, so both changes above apply together: a 4-hydrazinobenzenesulfonic acid feed with an oxaloacetate or azo-rearrangement route, and a water-soluble product | Named only. It is neither of the two rows above on its own, and no openly licensed route data for the combination were collected |
| Ring-substituted aryl (tolyl, dinitrophenyl) | Same chemistry with another arylhydrazine. Isolated yields of 80% (2,4-dinitrophenyl), 73–74% (m-tolyl) and 57–58% (p-tolyl) on the diketene route show how far the variant moves the yield (1, col. 3, ll. 1–14) | Evidence only, as a spread |
| Fluorinated, for crop-protection actives | β-ketoester carries the fluoroalkyl group; an open-access paper makes such pyrazolones in one pot without solvent (6) | Named only |
| Amino-substituted aryl | Arylhydrazine bearing a free amino group condensed with acetoacetamide (3). The amino group stays on the aryl ring; the acetoacetamide supplies the 3-methyl substituent | Named only |

## Routes

Main reaction of the reference route, with an acetoacetic ester:

`C6H5NHNH2 + CH3COCH2COOR → C10H10N2O + ROH + H2O` (R = C2H5 or CH3)

The hydrazone forms first and the ring closes by loss of the alcohol; the two steps are run in
one vessel and the intermediate is not isolated.

| Route | Evidence collected | Decision |
| --- | --- | --- |
| **Condensation with an acetoacetic ester** | Named as the established prior art in 1935, with the two leaving molecules stated and the yields called low (1, col. 1, ll. 20–28). A current open-access laboratory preparation refluxes 17 mmol of ethyl acetoacetate with 14 mmol of phenylhydrazine, a ratio of 1.21 (*calculated*), in 5 mL of glacial acetic acid for 6 h and isolates 41% after column chromatography (2, §3.2.1) | **Reference boundary.** Chosen for the feed logistics and hazard reasons below, although its industrial conditions and yield are **OPEN** |
| Condensation with diketene | 0.5 mol of phenylhydrazine in 300 cm³ of benzene, 0.5 mol of diketene added over ½ h at the boil with continuous removal of the benzene–water mixture, cooled to 60 °C and crystallised: 71 g, 82% isolated (1, col. 2, ll. 16–39). Up to 85% is claimed with work-up of the mother liquor (1, col. 2, ll. 9–13). Toluene works under reduced pressure at no more than 85 °C for the same yield (1, col. 2, ll. 41–50). Best results at 80–85 °C; 110 °C has been used; below 80 °C the reaction is slow and at 40 °C no appreciable pyrazolone forms (1, col. 3, ll. 15–26) | **The only route with scalable charges and conditions.** Its yield is not the only measured one here — the ester route has a flask yield (2, §3.2.1) — but it is the only route for which a full charge, solvent, temperature window and isolated yield come from the same preparative example. Kept as the modelling fallback: if no openly licensed ester data are found before the block flow diagram, model this one instead and say so |
| Condensation with acetoacetamide (diketene plus ammonia) | A 1953 process patent makes the amide from diketene and ammonia and condenses it with amino-substituted arylhydrazines in aqueous or aqueous-alcoholic medium, near neutral to weakly acid, reported as fast at low temperature (3). No charges or yields were read from it for the unsubstituted phenyl compound | Not selected. It adds an ammonia step and its evidence covers the amino variants |
| Dialkyl oxaloacetate, or diazonium coupling with an acetylsuccinate ester | The routes #1679 names for the carboxy and carbethoxy variants. No openly licensed quantitative source found | Out of the reference boundary; carried as variants |
| Telescoped from the arylamine (diazotisation, reduction, condensation in one train) | #1679 reports this as industrial practice. `phenylhydrazine-1` already models the diazotisation and bisulfite reduction up to the isolated hydrochloride | Not selected as the boundary, see below |

**Why the ester and not diketene.** The decision is about what crosses the battery limit, not
about chemistry. Diketene, stabilized, is a packing group I, division 6.1 material with a
subsidiary flammable hazard, UN 2521 (4); neither acetoacetic ester appears in that table (4).
The library's `diketene-1` brief does not sell diketene either: its product is liquid methyl
acetoacetate, made from captive diketene at the producing site. A boundary that buys the
ester therefore has one acutely toxic feed instead of two, and connects to an existing library
product. The cost is accepted openly: the only charge-and-temperature data at preparative scale
in this brief are for the diketene route, the ester route is quantified here only by a 14 mmol
flask run at 41% after chromatography (2, §3.2.1), and the 1935 patent calls the ester route the
low-yielding one (1, col. 1, ll. 20–28).

**Why from the isolated hydrazine salt and not from aniline.** `phenylhydrazine-1` already
covers diazotisation and reduction to phenylhydrazine hydrochloride, so telescoping would model
the same chemistry twice and make the two briefs hard to review against each other. The brief
therefore starts at the purchased or transferred hydrochloride, which is received as a dried
solid. Two things follow for any later comparison, and they are easy to confuse:

- The crystallisation, centrifuging and drying of the hydrazine salt sit **upstream of this
  battery limit**, inside `phenylhydrazine-1`. This boundary does not carry their duty; it
  carries only the dissolution and the alkali liberation of step 1, and it inherits the salt as
  a purchased feed with a purity it does not control. A telescoped plant would delete those
  upstream operations, but it would delete them from the other brief, not from this one.
- Whether telescoping saves sodium chloride overall is **OPEN** and is not claimed here. The
  liberation in step 1 releases the chloride that the upstream acidification put on, and the
  diazotisation and bisulfite reduction upstream carry their own acid, alkali and salt loads
  that a telescoped train still has to carry in some form. No source in the register balances
  the two arrangements against each other, so the 335 kg/t of sodium chloride in the mass
  balance below is a figure for *this* boundary and must not be read as a penalty against the
  industrial sequence.

`processes/phenylhydrazine-1` is a brief-only folder and is not modified by this work.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained PMP | Choice made here |
| Product form | Centrifuge-wet cake and dried powder as two cases; #1679 records that both wet and dry forms are sold | Split **ASSUMED**; moisture of the wet cake **OPEN** |
| Product specification | Identity by melting point, 126–128 °C (1, col. 2, ll. 37–39). The bispyrazolone by-product is the impurity to limit (#1679) | Assay, colour, residual solvent and the by-product limit all **OPEN** |
| Capacity | 2,000 t/a over 8,000 h/a | **ASSUMED**; no open plant size found |
| Operation | Batch reaction and isolation, campaigned between aryl variants | **ASSUMED** |
| Geography | Generic site, no regional utility mix | **ASSUMED** |
| Phenylhydrazine | Dried phenylhydrazine hydrochloride, CAS 59-88-1, purity **ASSUMED** at least 98 wt% | `phenylhydrazine-1` product record (its own purity is **ASSUMED** there) |
| Acetoacetyl feed | Ethyl acetoacetate, CAS 141-97-9, taken as pure for the balance | No library supplier; see the supply chain table |
| Alkali | Sodium hydroxide to free the base from the hydrochloride | `chlor-alkali-1`; strength **OPEN** |
| Included | Charging and dissolution, condensation and ring closure in one vessel, cooling crystallisation, filtration or centrifugation, cake washing, optional drying, alcohol and mother-liquor handling, packing | Choice made here |
| Excluded | Feed manufacture, final effluent treatment, transport, and all derivative chemistry (methylation, nitrosation, azo coupling) per #1679 | Choice made here |

### Process steps

1. **Charge and liberate.** Dissolve the hydrochloride in water or in an aqueous alcohol and add
   alkali to free the hydrazine. Acid or buffer may instead be used to hold a weakly acid pH
   during the condensation. Solvent system, pH window, concentration and whether the salt is
   used directly are **OPEN**.
2. **Condensation and ring closure.** The addition order is **OPEN**, and so is the dose rate.
   Dosing the acetoacetyl feed into a charge of arylhydrazine holds the arylhydrazine in excess
   for the whole addition, and that excess is the condition under which two moles of
   arylhydrazine consume the acetoacetyl feed as the hydrazide hydrazone instead of closing the
   ring (5; the same 2:1 stoichiometry was reported in 1908 and is recited in
   (1, col. 1, ll. 30–36)). The reverse order, dosing the hydrazine into the ester, keeps the
   ester in excess instead and avoids that, but nothing in the register supports it, and the one
   quantified example does the opposite: diketene dosed into a boiling phenylhydrazine solution
   over ½ h with continuous water removal, 82% isolated (1, col. 2, ll. 16–39). Both of the
   sources for the 2:1 adduct describe the diketene feed too, so whether an ester behaves the
   same way is **OPEN**. The order and the dose rate are to be fixed from ester-route evidence
   and from reaction calorimetry, neither of which exists yet; this brief fixes neither. The
   by-product the specification limits is a different species, the bispyrazolone named in
   #1679, whose formation conditions no source here covers. Temperature, time, molar ratio
   and whether the released alcohol is distilled off to drive the ring closure are **OPEN** for
   this route. For the diketene route the window is 80–85 °C with continuous water removal
   (1, col. 1, ll. 54–55 with col. 2, ll. 1–2, and col. 3, ll. 18–26).
3. **Crystallisation.** Cool to drop the product out. The diketene example cooled to 60 °C
   before crystallising (1, col. 2, ll. 30–33); the cooling curve, seeding and crystal habit for
   an aqueous medium are **OPEN**.
4. **Isolation and wash.** Filter or centrifuge, then wash the cake. Wash medium and quantity
   are **OPEN**; the 1935 example washed three times with ether on the laboratory scale
   (1, col. 2, ll. 34–35), which is not a plant wash.
5. **Drying.** Dry the cake for the dry grade. Dryer type, temperature and the thermal stability
   limit of the solid are **OPEN**.
6. **Mother liquor and alcohol.** The liquor carries dissolved product, the salt from the
   liberation step and the released alcohol. #1679 records that the chapter it cites names
   concentration of the mother liquor and incineration of the residue, with oxidative ring
   opening or activated-carbon adsorption as alternatives; no quantity, concentration or duty is
   available, so the whole effluent train is **OPEN**.

## Mass balance

**ASSUMED limiting case, for bookkeeping only.** Complete conversion and selectivity, complete
recovery of the solid, pure feeds, no dissolved product and no solvent, wash water or purge in
the table. Molar masses from the `chemicals` package (9). Per tonne of PMP, 5.74055 kmol
(*calculated* throughout).

| External stream or component | In (kg/t) | Out (kg/t) |
| --- | ---: | ---: |
| Phenylhydrazine hydrochloride | 830.10 | |
| Sodium hydroxide, as 100% | 229.61 | |
| Ethyl acetoacetate | 747.09 | |
| 1-phenyl-3-methyl-5-pyrazolone | | 1,000.00 |
| Ethanol, from the ring closure | | 264.46 |
| Water, from the hydrazone formation (103.42) and from the liberation (103.42) | | 206.84 |
| Sodium chloride | | 335.49 |
| **Total** | **1,806.79** | **1,806.79** |

External mass closes at the precision shown. Three comparisons follow from the same basis:

- **Methyl ester instead of ethyl.** 666.57 kg/t of methyl acetoacetate, the `diketene-1`
  product, replaces the ethyl ester and 183.94 kg/t of methanol replaces the ethanol; the
  other rows do not change and the totals become 1,726.27 kg/t.
- **Diketene route, from the free base.** 620.79 kg/t of phenylhydrazine and 482.63 kg/t of
  diketene give 1,000 kg of product and 103.42 kg of water, with no alcohol and no salt. It is
  the lightest balance of the three and the only one whose yield comes from a preparative-scale
  example rather than from a flask run.
- **Yield.** At the 82% isolated yield of the diketene example (1, col. 2, ll. 35–36), applied
  to the reference route as an **ASSUMED** placeholder, the feeds rise to 1,012 kg/t of
  hydrochloride and 911 kg/t of ethyl acetoacetate, and 220 kg/t of product-equivalent leaves
  with the liquor and the by-product. The real split between dissolved product, bispyrazolone
  and tar is **OPEN** and decides the effluent load.

## Supply chain and overlap with the library

| Need at 2,000 t/a | Library source | Gap |
| --- | --- | --- |
| Phenylhydrazine hydrochloride, about 1.7 kt/a | `phenylhydrazine-1` (#1582) | Design brief only, no flowsheet or dataset. Its product purity is **ASSUMED**, and it loses about a tenth of what it forms to its own mother liquor, so the delivered assay is uncertain |
| Ethyl acetoacetate, about 1.5 kt/a | None | `diketene-1` (#1489) makes **methyl** acetoacetate. Either the brief switches to the methyl ester, or an ethyl acetoacetate route has to be added |
| Sodium hydroxide, about 0.5 kt/a | `chlor-alkali-1` | Strength and whether the salt is used directly are **OPEN** |
| Aniline and sodium nitrite, indirectly | `aniline-1`, `sodium-nitrite-1` | Already consumed inside `phenylhydrazine-1`; not feeds of this boundary |
| Batch isolation, washing and drying of an organic solid | `salicylic-acid-1` | A different product, but the same unit sequence (crystallise, centrifuge, wash, dry) and a possible pattern to reuse |

`coverage.yaml` has no pyrazolone entry. The nearest entry is `phenylhydrazine`, whose note
states that the pyrazolone and indole steps consuming arylhydrazines are not covered, so this
brief opens new ground rather than duplicating an entry. No pyrazolone appears in the
`processes/` folders or in the other discovery briefs. No coverage entry and no child issue are
proposed here: both should wait until a reviewer accepts the reference product and the boundary,
because the sulfonated and 3-carboxylated Tartrazine precursor would most likely belong with the
dye candidates (#863, #1209)
rather than with this one.

## Hazards

- **Phenylhydrazine.** Division 6.1, packing group II, UN 2572 (4). The OSHA permissible
  exposure limit in Table Z-1 is 5 ppm, 22 mg/m³, with the skin notation (7). It is listed in
  `coverage.yaml` as a carcinogen and as aquatically toxic. Closed charging and containment of
  the solid and of any free base are design requirements, not options.
- **Diketene.** Division 6.1, packing group I, with a subsidiary flammable hazard, UN 2521 (4).
  This is the main argument for the ester boundary.
- **Solvent.** The 1935 examples use benzene or toluene (1, col. 2, ll. 16–50). Benzene is not
  acceptable in a new design; whether an aqueous or alcoholic medium reaches the same
  conversion is **OPEN**.
- **Reaction heat and accumulation.** No heat of reaction, adiabatic rise or onset data were
  found for either condensation. No addition order can be claimed as the safe one here: the
  order that limits accumulation of unreacted feed has to come from calorimetry, and it may be
  the opposite of the order the by-product chemistry favours (step 2). Addition order, dose rate
  and the cooling duty stay **OPEN** until that calorimetry exists.
- **Effluent.** #1679 records a salt-laden, poorly biodegradable water stream as the main
  environmental item. Its load, concentration and treatment route are **OPEN**; the sodium
  chloride row of the balance, 335 kg/t in the limiting case, is a floor and not the load.

## Weakest numbers

1. Every plant condition of the reference route. Temperature, time, molar ratio, medium and the
   achievable yield are **OPEN** at scale; only the stoichiometry, and the single flask result in
   item 2, are fixed.
2. The 41% of the open-access preparation (2, §3.2.1). It is a 14 mmol flask run in glacial
   acetic acid, purified by column chromatography, so it bounds nothing industrial.
3. The 82% carried over from the diketene example (1). It belongs to a different acetoacetyl
   feed and a different solvent.
4. The product loss to the mother liquor, which drives both the yield and the effluent load and
   has no source at all.
5. The delivered assay of the hydrazine salt, which comes from a brief whose own balance is a
   range.

## Open questions for the reviewer

1. Accept 1-phenyl-3-methyl-5-pyrazolone as the single reference product, with the sulfonated
   and carboxy variants named only?
2. Accept the boundary starting at the isolated hydrazine salt, knowing that industrial plants
   telescope from the arylamine, so the salt crystallisation sits upstream in
   `phenylhydrazine-1` and a like-for-like salt comparison between the two arrangements is
   **OPEN**?
3. Ethyl or methyl acetoacetate? The methyl ester has a library supplier; the ethyl ester is the
   one the open literature uses.
4. Is the fallback rule acceptable, that the model switches to the diketene route if no openly
   licensed ester data are found before the block flow diagram?
5. Which product form is the reference, wet cake or dried powder, and at what assay?
6. Is a capacity of 2,000 t/a in the right range for a dye and pharmaceutical intermediate?

## Next deliverable

A **block flow diagram** with the condensation vessel, the crystallisation, the isolation and
wash, the dryer and the mother-liquor and alcohol handling, together with a sourcing pass aimed
specifically at openly licensed conditions for the ester condensation (US and EP patent families
of pyrazolone and edaravone producers, and open-access process-chemistry papers). No inventory,
no balanced PFD and no 3D work are authorised by this brief. A property model is premature: for
later work, an electrolyte-capable activity model would be needed for the aqueous liquor, and
solubility of the product in water and in the alcohol is the first datum to find.

## Source register

Patents were read on Google Patents, whose text is machine-read. Every column and line reference
belongs to (1) and was checked against the page scans linked there, read against the printed
line numbers. From (3) and (5) only the described route was taken, with no value, so they carry
no column reference. All facts are restated here in our own words; no table, figure or passage
is reproduced.

1. F. Johnston, Carbide and Carbon Chemicals Corporation, [US 2,017,815 A, Preparation of
   1-phenyl-3-methyl-pyrazolone-5 and related compounds](https://patents.google.com/patent/US2017815A/en),
   1935. Read in full, scan of both pages checked. Expired; US patent text, public domain.
   **The quantitative source of this brief.**
2. A. Gediz Ertürk and H. Ömerustaoğlu, [Synthesis and Cytotoxic Evaluation of Some Substituted
   5-Pyrazolones and Their Urea Derivatives](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7070565/),
   *Molecules* 25(4) 900, 2020, DOI [10.3390/molecules25040900](https://doi.org/10.3390/molecules25040900).
   Chemistry section and the experimental entry for 3-methyl-1-phenyl-1H-pyrazole-5(4H)-one read.
   Open access, CC BY 4.0; numbers usable.
3. M. Schmid and E. Moser, Ciba Limited, [US 2,637,732 A, Process for the manufacture of
   pyrazolones](https://patents.google.com/patent/US2637732A/en), 1953. Description read for the
   acetoacetamide route; no values taken. Expired; public domain.
4. US DOT, [49 CFR 172.101, Hazardous Materials Table](https://www.ecfr.gov/current/title-49/section-172.101),
   entries for phenylhydrazine (6.1, UN 2572, PG II) and diketene, stabilized (6.1 with
   subsidiary 3, UN 2521, PG I). Read from the eCFR API. US federal regulation, public domain.
5. H. Z. Lecher, R. P. Parker and R. C. Conn, American Cyanamid Company,
   [US 2,227,654 A, 1-aryl-5-methyl-3-pyrazolones](https://patents.google.com/patent/US2227654A/en),
   1941. Description read for the 2:1 arylhydrazine-to-diketene adduct that forms when the
   hydrazine is in excess; no values taken. Expired; public domain.
6. J. L. Howard, W. Nicholson, Y. Sagatov and D. L. Browne, [One-pot multistep mechanochemical
   synthesis of fluorinated pyrazolones](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5629391/),
   *Beilstein Journal of Organic Chemistry* 13, 1950–1956, 2017, DOI
   [10.3762/bjoc.13.189](https://doi.org/10.3762/bjoc.13.189). Noted as an open-access lead for the fluorinated
   variants; not used for any value here. CC BY.
7. OSHA, [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000),
   phenylhydrazine, CAS 100-63-0, 5 ppm / 22 mg/m³, skin notation. Read from the eCFR API. US
   federal regulation, public domain.
8. [CN 102649777 B, Method of preparing 1-aryl-3-carboxyl-5-pyrazolone
   compound](https://patents.google.com/patent/CN102649777B/en). Found as the only route lead for
   the carboxy variants. Its licence for text reuse is not established for this library, so no
   number from it is used and its conditions stay **OPEN**; it is listed only so the next pass
   can look for a US or EP family member.
9. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, molar
   masses: C10H10N2O 174.1992, C6H9ClN2 144.6021, C6H10O3 130.1418, C5H8O3 116.1152,
   C4H4O2 84.0734, C6H8N2 108.1411, C2H6O 46.0684, CH4O 32.0419, H2O 18.0153, NaOH 39.9971,
   NaCl 58.4428 g/mol. MIT licence.
10. CAS numbers were checked against [PubChem](https://pubchem.ncbi.nlm.nih.gov/) records: PMP
    89-25-8, ethyl acetoacetate 141-97-9, phenylhydrazine hydrochloride 59-88-1, diketene
    674-82-8. US National Library of Medicine, free of copyright restriction.
11. [Pyrazolone Derivatives, Ullmann's Encyclopedia of Industrial
    Chemistry](https://doi.org/10.1002/14356007.a22_389). The scope pointer of #1679. Not
    accessed for this brief; no value from it appears here, and the qualitative scope points
    attributed to #1679 above are taken from the issue text, not from the chapter.
