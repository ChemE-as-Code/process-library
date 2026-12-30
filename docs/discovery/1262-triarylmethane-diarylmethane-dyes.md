# Triarylmethane and diarylmethane dyes: malachite green oxalate (C.I. Basic Green 4)

**Unreviewed discovery brief** for
[#1262](https://github.com/ChemE-as-Code/process-library/issues/1262), under coverage tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) and parent
[#306](https://github.com/ChemE-as-Code/process-library/issues/306). Priority P3. No process ID is
reserved. Calculation maturity and review are **not assessed**.

Letters in brackets refer to the [source register](#source-register). **ASSUMED** marks a value
chosen here, **OPEN** a value no source we could read settles, and *calculated* our own arithmetic.
Patent locations are given as column and line read from the page scan; line numbers are printed in
the margin of the scan and are accurate to about ±2 lines.

## Decision

**Make one named grade of malachite green oxalate — a cationic triarylmethane dye — by condensing
benzaldehyde with two equivalents of *N*,*N*-dimethylaniline in glacial acetic acid, oxidising the
leuco base with air over a chloranil/nitrogen-oxide catalyst, freeing the carbinol base with caustic
soda and crystallising the oxalate.** The grade chosen is Macsen Laboratories' *Malachite Green
Oxalate (C.I. 42000, Basic Green 4)* [B].

The issue asks for the grade to be chosen *before* synthesis and formulation are specified. That
order is followed here: the grade in [the next section](#product-and-the-two-gates) fixes the
counterion (oxalate, in the 2:3 salt), and only the [route](#route-and-reactions) and
[balance](#mass-balance-per-functional-unit) follow from it.

| Candidate | Class | Why or why not |
| --- | --- | --- |
| **Malachite green oxalate**, C.I. Basic Green 4, C.I. 42000, CAS 2437-29-8 | Triarylmethane, cationic | **Selected.** A named manufacturer publishes a full specification for the grade [B], a public patent gives a complete charge-to-crystal preparation ending in this exact salt [A, Example 1], and both feeds are in or near the library |
| Crystal violet, C.I. Basic Violet 3, CAS 548-62-9 (C25H30ClN3 [C4]) | Triarylmethane, cationic | Not selected. The same manufacturer sells it [B], but no preparation with weighed charges and a yield could be read: the patents reached describe a different chemistry (chloropicrin) or the lactone colour former, not a plant-type recipe. Recipe **OPEN** |
| Methyl violet 2B, C.I. Basic Violet 1, C.I. 42535 | Triarylmethane, cationic | Not selected. Made by salt-melt air oxidation of dimethylaniline; no readable open recipe with charges. **OPEN** |
| **Auramine O**, C.I. Basic Yellow 2, CAS 2465-27-2 (C17H22ClN3 [C5]) | **Diarylmethane** (ketone imine), cationic | Not selected, and it is the diarylmethane the issue asks to be weighed. It needs a sulfur-containing melt step whose charges, temperature and off-gas we could not source; the sulfur off-gas would also be a new unit. Recipe **OPEN** |
| Victoria blue type dyes from Michler's ketone | Triarylmethane, cationic | Not selected. The route starts from phosgene on dimethylaniline. `phosgene-1` exists, but no recipe was read, and Michler's ketone brings its own carcinogen handling |
| Rhodamine 6G, C.I. Basic Red 1, CAS 989-38-8 (C28H31ClN2O3 [C6]) | Xanthene, a ring-closed member of the same family | Not selected here, see [scope fit](#how-this-fits-897-and-1001). Its feed 3-ethylaminophenol has no library entry and no issue, and no recipe was read |
| Patent blue V and other sulfonated acid dyes | Triarylmethane, anionic | Not selected. They add a sulfonation step and, in part, dichromate oxidation. A better second case once the cationic balance exists |

**What the selection does not settle.** The patent [A] is a laboratory preparation by a dye producer;
it is not evidence that this manufacturer, or any other, makes the grade this way. See
[deployment](#deployment).

### How this fits #897 and #1001

- [#897, cationic dyes](897-cationic-dyes.md) selects an azo cationic dye (C.I. Basic Blue 41) and
  **excludes the triarylmethane cationics, naming Crystal Violet and Malachite Green, by maintainer
  decision**. This brief takes exactly that excluded set and does not repeat the Basic Blue 41 case:
  no diazotisation, no coupling and no methylation with dimethyl sulfate appear here.
- [#1001, fluorescent dyes and pigments](1001-fluorescent-dyes-pigments.md) models a daylight
  fluorescent pigment and **refers the rhodamines to this issue**. That referral is accepted: the
  xanthenes stay inside #1262's class scope. This brief does **not** select one, because no
  preparation with charges and a yield could be read for rhodamine 6G, and its aminophenol feed has
  no library entry. A rhodamine remains the obvious second case for #1262.
- There is therefore one dye class per brief and no overlapping product.

## Product and the two gates

**Functional unit: 1,000 kg of the named grade as shipped**, packaging excluded.

| Item | Value | Basis |
| --- | --- | --- |
| Product name | Malachite Green Oxalate | [B] |
| C.I. name and number | Basic Green 4, C.I. 42000 | [B]; the dye is also indexed as C.I. Basic Green 4 in [D] and [J] |
| CAS number | 2437-29-8 | [B], [C1]. The page also prints "4569-64-2", which is not a CAS number of this dye; the chloride is 569-64-2 [C2]. Read as a typing error (**ASSUMED**) |
| Formula and molar mass | C52H54N4O12, 927.0 g/mol | [B], confirmed by [C1] |
| Counterion | Oxalate, as the 2:3 salt: two dye cations, two hydrogen oxalate and one oxalic acid, *calculated* from C52H54N4O12 minus two C23H25N2+ [C3] | See the [salt sensitivity](#sensitivity-3-which-oxalate-salt) |
| Physical form | Green crystals, de-dusted or low-dusted | [B] |
| Dye content | 100.0% | [B] |
| Moisture | 2.0% | [B] |
| Matter insoluble in water | 1.0% | [B] |
| Solubility | 110 ± 10 g/L | [B] |
| pH of a 2% solution | 4 ± 1 | [B] |
| Strength | Equal to standard, 100 ± 3% by reflectance, dE below 1 | [B] |
| Stated uses | Paper and textile dye, biological stain, mild antiseptic in aquaculture | [B] |

**The specification is not internally consistent**, and this brief says so rather than smoothing it
over:

- *Dye content 100.0% together with 2.0% moisture and 1.0% insolubles cannot all be mass fractions of
  the shipped solid.* "Dye content" here is most likely a relative strength against a retained
  standard, which is what the separate "strength" line also measures. The basis is **OPEN**.
- *The stated wavelength of maximum absorption, 460 ± 20 nm, does not match a green dye.* Malachite
  green absorbs in the red, near 615–620 nm; a 460 nm band would be yellow. We treat the line as an
  error in the published table and do not use it. A measured λmax for this grade is **OPEN**.

**Reference composition used below (ASSUMED):** 980 kg of malachite green oxalate (C52H54N4O12) and
20 kg of water per 1,000 kg of grade, that is moisture at its limit and no other diluent. The
[dye-content sensitivity](#sensitivity-2-dye-content) covers the alternative readings.

| Gate | Product | Treatment here |
| --- | --- | --- |
| **1. Isolated dye** | Crystalline malachite green oxalate, washed and dried | **Reference case ends here.** For this grade, gate 1 *is* the sold product: the specification describes a neat crystal with no diluent [B] |
| **2. Sold formulation** | Standardised powders cut to a fixed strength with a diluent, and the 40–50% liquid brands offered elsewhere in the trade | **OPEN.** No diluent identity, cut ratio, liquid composition or blending energy could be sourced. Not modelled, not estimated |

Because gate 2 is open, every number below is a gate 1 number. A standardised or liquid brand would
need its own functional unit, since it contains less dye per tonne.

**Inside gate 1:** condensation, air oxidation, acetic acid evaporation, liberation of the carbinol
base with caustic soda, salt formation with oxalic acid, filtration, crystallisation and drying.
**Outside:** manufacture of every feed, acetic acid purification beyond the simple recovery assumed
here, effluent treatment, off-gas abatement and packing.

## Deployment

- **The dye is made and sold at industrial scale.** US national aggregate production and import
  volume of malachite green chloride was reported as 75,000 to under 500,000 lb (about 34 to 227 t)
  for each of the years 2020 to 2023, and the substance is ACTIVE on the TSCA inventory, under the
  industry sector "Synthetic Dye and Pigment Manufacturing" [D]. Those figures are for the chloride,
  not the oxalate.
- **A named producer sells the selected grade.** Macsen Laboratories (Udaipur, India) publishes the
  specification as its own manufactured product [B]. The claim is the company's own.
- **The route of this brief is not verified for industrial use.** [A] is a producer's patent with
  laboratory charges in grams; nothing read ties it to a plant, and [B] names no route. Industrial
  deployment of catalytic air oxidation for this grade is therefore **unverified**, which is what the
  issue itself records.
- Older descriptions of the trade route name lead peroxide oxidation of the leuco base, or
  benzotrichloride with dimethylaniline, and note that the dye for textile use is often sold as the
  zinc chloride double salt [D]. We did not select any of these.

## Route and reactions

Charges and conditions come from [A, Example 1, col. 3, l. 38–62]; the ranges come from the
description of the process in [A, col. 3, l. 15–36].

1. **Condensation to the leuco base**, 100 °C, 5 h, in glacial acetic acid, in the presence of urea.
   The declared window for the step is 60–120 °C in an aliphatic carboxylic acid [A, col. 3, l. 19–23].

   `C6H5CHO + 2 C6H5N(CH3)2 → C23H26N2 + H2O`

2. **Catalytic air oxidation of the leuco base**, after cooling, with chloranil added and air blown
   in at 30 °C for about 12 h, nitrogen monoxide/dioxide metered in throughout. The dye leaves as its
   acetate in the acid medium. The declared windows are 0–150 °C, preferably 20–70 °C, with
   10⁻³–10⁻¹ mol quinone per mol of aldehyde and 1–20 mol% of the nitrogen-oxide catalyst
   [A, col. 3, l. 15–36]. The patent notes 2.5 g of sodium nitrite or of iron(III) nitrate per batch
   as equally good catalyst sources [A, col. 3, l. 57–62].

   `C23H26N2 + ½ O2 + CH3COOH → [C23H25N2]+[CH3COO]− + H2O`

3. **Evaporate the acetic acid, then free the carbinol base with caustic soda** [A, col. 3, l. 51–54].

   `[C23H25N2]+[CH3COO]− + NaOH → C23H26N2O + CH3COONa`

4. **Form and crystallise the oxalate**: warm the carbinol base with oxalic acid to 70 °C, filter the
   mixture, and cool the filtrate, from which very pure crystalline malachite green oxalate
   precipitates [A, col. 3, l. 54–57].

   `2 C23H26N2O + 3 H2C2O4 → C52H54N4O12 + 2 H2O`

**Reported result.** The dye yield after step 2, determined photometrically, is **90% on the aldehyde
charged** [A, col. 3, l. 48–50]. **Scale: laboratory**, a batch built on 31.8 g of benzaldehyde. The
patent gives **no mass of isolated salt and no isolation yield**, so the crystallisation yield below
is ASSUMED.

**Why this route and not the classical one.** The classical preparation oxidises the leuco base with
lead dioxide or dichromate and leaves a heavy-metal sludge [D names the lead peroxide route]. Route
[A] replaces that with air, 8 mol% chloranil and about 4 mol% nitrogen oxides, so the oxidant residue
is organic and small. It is also the only route for which we could read a complete preparation that
ends in the **named grade's salt**.

**Unexplained charge.** The 10 g of urea per batch is not given a purpose in [A]. A plausible role is
to bind water or nitrous species, but the brief does not assert one: its purpose is **OPEN** and its
fate is ASSUMED unreacted.

## Mass balance per functional unit

**Closure basis.** Kilograms per 1,000 kg of shipped grade, that is per 980 kg of
C52H54N4O12. Feeds are taken as pure and anhydrous, including the oxalic acid, which is normally
traded as the dihydrate — that choice adds no mass to the product but changes the purchase figure
(**OPEN**). Dissolution, dilution and wash water are not in [A] and are left out, so the water
figures are reaction water only. Displayed values are rounded; the closure is computed unrounded.

### Theoretical demand

At complete conversion and no isolation loss, 980 kg of salt is 1.0571 kmol, or 2.1143 kmol of dye
cation. All *calculated*:

| Feed | kmol | kg per functional unit |
| --- | ---: | ---: |
| Benzaldehyde | 2.1143 | 224.4 |
| *N*,*N*-Dimethylaniline | 4.2286 | 512.4 |
| Oxygen | 1.0571 | 33.8 |
| Oxalic acid | 3.1714 | 285.5 |
| Caustic soda | 2.1143 | 84.6 |

### Yields used

| Step | Source | Value |
| --- | --- | --- |
| Condensation and oxidation to the dye | [A, col. 3, l. 48–50], photometric, on aldehyde | **90%** |
| Crystallisation of the oxalate from the filtrate | None. [A] reports no isolated mass | **90%, ASSUMED** |
| Overall, grade on benzaldehyde | *calculated* | 81% |

The patent charges benzaldehyde and dimethylaniline in exactly the 1:2 stoichiometric ratio
(31.8 g = 0.2997 mol against 72.6 g = 0.5991 mol, *calculated*), so neither feed is in excess and the
10% shortfall is carried below as unreacted feed of both.

**Scaling.** 2.6102 kmol of benzaldehyde is needed, which is 8,711 times the 0.2997 mol of the
patent batch (*calculated*). Every charge of [A, Example 1] is multiplied by that factor.

### Balance

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Benzaldehyde | 277.0 | **Grade shipped** (980 salt + 20 moisture) | **1,000.0** |
| *N*,*N*-Dimethylaniline | 632.6 | Acetic acid recovered for reuse | 4,831.2 |
| Urea | 87.1 | Acetic acid lost | 254.3 |
| Glacial acetic acid | 5,226.5 | Sodium acetate, in the liquor | 192.7 |
| Chloranil | 52.3 | Salt left in the mother liquor | 108.9 |
| Nitrogen oxides, metered | 10.5 | Reaction water, to liquor and vapour | 107.0 |
| Oxygen, from air | 37.6 | Urea, unreacted | 87.1 |
| Caustic soda, 100%, 10% excess ASSUMED | 103.4 | Chloranil and its reduced form | 52.3 |
| Oxalic acid, anhydrous | 317.3 | Unreacted dimethylaniline | 63.3 |
| | | Unreacted benzaldehyde | 27.7 |
| | | Nitrogen oxides, to vent | 10.5 |
| | | Caustic soda, excess | 9.4 |
| **Total** | **6,744.2** | **Total** | **6,744.2** |

**Residual: 0.0 kg on 6,744.2 kg of feeds.** The closure tests our arithmetic and the four equations,
not a plant: every loss term is set by difference from an ASSUMED yield.

**ASSUMED to close it:**

- The 10% that does not become dye stays as unreacted benzaldehyde and dimethylaniline in their
  charged ratio. In reality part of it is tar and part is over-oxidised; the split is **OPEN**.
- Of the 5,226.5 kg of acetic acid charged, 141.1 kg is consumed as the dye's acetate and leaves as
  sodium acetate (*calculated*); the free remainder is evaporated, of which **95% is ASSUMED
  recovered**. A measured recovery is **OPEN**.
- Reaction water is 127.0 kg (one mole each from condensation, oxidation and salt formation,
  *calculated*). 20 kg of it is ASSUMED to stay in the product as the specified moisture.
- The chloranil leaves unchanged in mass; as a catalyst it is reduced and reoxidised, and its real
  fate between liquor, filter cake and product is **OPEN**.
- All metered nitrogen oxides leave with the air. Their real conversion is **OPEN**.
- Sodium acetate, excess caustic soda, unreacted feeds and the uncrystallised salt all report to one
  liquor. No wash water is counted, so the real liquor is larger.

### Sensitivity 1: dye yield

Recomputed in full from the same equations; the crystallisation yield stays at the ASSUMED 90%. All
*calculated*:

| Dye yield on aldehyde | Benzaldehyde | Dimethylaniline | Acetic acid charged | Overall on benzaldehyde |
| ---: | ---: | ---: | ---: | ---: |
| 80% | 311.6 | 711.7 | 5,880 | 72% |
| **90%, [A]** | **277.0** | **632.6** | **5,227** | **81%** |
| 95% | 262.4 | 599.3 | 4,951 | 86% |

Because the solvent is charged in a fixed ratio to the aldehyde in [A], the yield moves the solvent
inventory by about ±12% as well, and with it the evaporation duty below.

### Sensitivity 2: dye content

If "dye content" is read as a mass fraction of salt in the shipped grade rather than as a relative
strength:

| Salt per 1,000 kg of grade | Benzaldehyde | Oxalic acid | Reading |
| ---: | ---: | ---: | --- |
| 1,000 kg | 282.7 | 323.8 | 100% dye content, no moisture; inconsistent with the stated 2.0% moisture |
| **980 kg** | **277.0** | **317.3** | **Reference case:** moisture at its 2.0% limit |
| 950 kg | 268.5 | 307.6 | 2% moisture plus 1% insolubles and 2% other matter |

A 5% band in dye content moves every feed by 5%. For a dye sold on strength this is the single
largest open quantity in the brief, larger than the crystallisation yield.

### Sensitivity 3: which oxalate salt

Two salts are traded under the name *malachite green oxalate* and the choice changes the oxalic acid
demand by a factor of three:

| Salt | Formula and molar mass | Oxalic acid per kmol of dye cation | Oxalic acid per functional unit |
| --- | --- | ---: | ---: |
| **2:3, CAS 2437-29-8** | C52H54N4O12, 927.0 [C1] | 1.5 kmol | **317.3 kg** |
| 2:1, CAS 18015-76-4 | C48H50N4O4, 746.9 [C7] | 0.5 kmol | 131.2 kg |

The selected grade states C52H54N4O12 [B], so the reference case is the 2:3 salt. The EU cosmetics
restriction, however, lists malachite green oxalate under CAS 18015-76-4 [G], so the two numbers must
not be mixed up when the product is checked against a legal list. All values *calculated*.

## Energy

No source gives metered energy for this chemistry at any scale. The figures below are a **labelled
screening calculation** from our own balance, not a plant result; everything else is **OPEN**.

| Item | Basis | MJ per functional unit |
| --- | --- | ---: |
| Heat the charge from 25 to 100 °C | 6,223 kg of charge, 2.050 kJ/(kg·K) from 123.1 J/(mol·K) for liquid acetic acid at 298.15 K [I], ASSUMED for the whole mixture | **960** |
| Evaporate the free acetic acid | 5,085 kg, 23.7 kJ/mol at 391.1 K [I] | **2,010** |
| Evaporate it, upper reading | the same mass at 42.0 kJ/mol, the value tabulated at 305 K [I] | 3,560 |

Acetic acid vapour is strongly associated, which is why the tabulated enthalpy of vaporisation near
the boiling point is about half the low-temperature value [I]. Which one applies depends on how the
evaporation is run, so the honest screening range is **3.0 to 4.5 GJ per tonne of grade before any
heat recovery**, or roughly 1.5 to 2.3 t of condensing steam at an ASSUMED 2.0 MJ/kg. Not counted:
12 h of cooling during the air oxidation, the condenser duty of the acetic acid recovery, drying,
agitation and air compression. The reaction enthalpies of all four steps are **OPEN**: no
calorimetry was found for the condensation or the oxidation.

## Waste and off-gas

Per functional unit, all from the balance above (*calculated*):

| Stream | Mass | Contents that matter |
| --- | ---: | --- |
| Liquor after crystallisation | ≥ 596 kg, plus all unstated wash and dilution water | 192.7 kg sodium acetate, 108.9 kg dissolved dye salt, 63.3 kg dimethylaniline, 87.1 kg urea, 9.4 kg caustic soda |
| Acetic acid not recovered | 254.3 kg | At the ASSUMED 95% recovery. The dominant single loss by mass |
| Catalyst residue | 52.3 kg chloranil | A chlorinated quinone; its fate is **OPEN** and it should not reach the product |
| Vent from the oxidiser | 10.5 kg nitrogen oxides in a large air stream | NOx abatement is needed; the air rate is **OPEN** |

- **The coloured liquor is the environmental story of this process.** 108.9 kg of dye per tonne of
  product stays dissolved under the ASSUMED 90% crystallisation, and the dye is acutely toxic to fish
  at tens of micrograms per litre (see [hazards](#hazards-and-restrictions)).
- **No heavy-metal oxidant residue arises on this route**, unlike the lead or chromium oxidations
  named for the older practice [D]. That is its main waste advantage and the reason to prefer it.
- **US rules, for orientation only.** The K181 hazardous waste listing for dye production names the
  triarylmethane class explicitly; whether it bites depends on yearly amounts of listed constituents,
  which a specialist must check against this feed list. We assert nothing about the listing's
  application here.

## Hazards and restrictions

Company notifications in [C] are not harmonised classifications, and notifiers disagree; the
percentages are the share of notifiers.

| Substance | Role | Findings |
| --- | --- | --- |
| Malachite green oxalate | Product | Harmful (76%) or toxic (24%) if swallowed; causes serious eye damage (98%); suspected of causing genetic defects; suspected of damaging the unborn child [C1] |
| Malachite green chloride and leucomalachite green | Product family, and the reduction product formed in use | NTP 2-year feed studies: **equivocal evidence** of carcinogenic activity of malachite green chloride in female rats, no evidence in female mice; equivocal evidence for leucomalachite green in male and female rats and **some evidence** in female mice, based on liver tumours. Non-neoplastic lesions of thyroid, liver and urinary bladder in both [F] |
| *N*,*N*-Dimethylaniline | Feed, 632.6 kg/t | Toxic if swallowed, in contact with skin and if inhaled (100% for each route); may cause an allergic skin reaction; causes serious eye damage [C8] |
| Benzaldehyde | Feed, 277.0 kg/t | Harmful if swallowed (100%); skin and eye irritant; may cause an allergic skin reaction and respiratory sensitisation [C9] |
| Chloranil | Catalyst, 52.3 kg/t | Causes skin irritation (100%) and serious eye damage; may cause an allergic skin reaction; harmful if inhaled; may damage organs on repeated exposure [C10] |
| Oxalic acid | Salt former, 317.3 kg/t | Harmful if swallowed and in contact with skin (both ~100%); causes severe skin burns and eye damage [C11] |

**Aquatic toxicity.** Reported 96 h LC50 values for malachite green are 0.0305 mg/L for bluegill,
0.0998 mg/L for rainbow trout, 0.173 mg/L for frog and 0.338 mg/L for salmon; the conditions of the
assays are not stated in the compiled source. The estimated bioconcentration factor is 3, from a
log Kow of 0.62, which indicates low bioconcentration, but the cation adsorbs strongly to organic
carbon and clay [D]. **No ecotoxicity test on the oxalate salt itself was read.**

**Restrictions, with their jurisdiction.**

| Jurisdiction | Restriction |
| --- | --- |
| EU/UK cosmetics | **Prohibited in cosmetic products**: malachite green hydrochloride (CAS 569-64-2) and malachite green oxalate (CAS 18015-76-4), Annex II entry 1188; leucomalachite green (CAS 129-73-7), entry 1550 [G] |
| EU/UK food of animal origin | **Reference point for action 0.5 µg/kg** for the sum of malachite green and leucomalachite green — a residue level above which a consignment is acted against, not a permitted level [H] |
| Aquaculture | The compiled record states the dye is prohibited in aquaculture in many parts of the world and that it is not a registered pesticide in the US [D]. The exact instruments were not read and are **OPEN** |

Both legal texts were read in the version retained in UK law; the current EU text must be checked
before any claim is made for an EU plant. Transport: the dye is assigned UN 2811, toxic solid [J].

**Process hazards.** Air is blown through a hot solution of organics in acetic acid for about 12 h
[A], so the oxidiser works near a flammable-vapour envelope and needs oxygen control, not just
agitation. Nitrogen oxides are generated on purpose. Dimethylaniline is toxic by every route, which
makes the charge, the vent and the liquor the exposure points. Decomposition onsets and reaction
enthalpies are **OPEN**.

## Library links

Checked against `processes/` for this brief.

| Entry | Relation |
| --- | --- |
| `n-n-dimethylaniline-1` | **Direct feed, 632.6 kg/t** — the largest organic input. That entry is a design brief at `maturity: concept` and already names this issue |
| `acetic-acid-1` | Solvent; make-up only if the ASSUMED 95% recovery holds |
| `acetic-acid-recovery-1` | The nearest existing model of the evaporation and recovery loop this process needs |
| `oxalic-acid-1` | **Direct feed, 317.3 kg/t** (anhydrous basis) |
| `chlor-alkali-1` | Caustic soda for the carbinol step, 103.4 kg/t |
| `sodium-nitrite-1` | Feed only for the sodium-nitrite variant of the catalyst, 21.8 kg/t by the same scaling [A, col. 3, l. 57–62] |
| `urea-1` | 87.1 kg/t, purpose unexplained in [A] |
| [Benzaldehyde, brief #740](740-benzaldehyde.md) | **Direct feed, 277.0 kg/t.** No process folder exists yet; the brief's hydrolysis route is the likely supply |
| [Cationic dyes, #897](897-cationic-dyes.md) | Same product family, complementary scope, see above |
| [Fluorescent dyes and pigments, #1001](1001-fluorescent-dyes-pigments.md) | Refers the rhodamines here; its pigment uses dyes of this class as colorants |
| [Azo dyes, #863](863-azo-dyes.md), [methine dyes, #1091](1091-methine-polymethine-dyes.md), [nitro and nitroso dyes, #1662](1662-nitro-nitroso-dyes.md) | Neighbouring classes; no shared step with this route |
| `phosgene-1`, `phosphorus-oxychloride-1` | **Not used here.** They would be needed only for the Michler's ketone variants |
| No entry | Chloranil, and the 3-aminophenols a rhodamine case would need |

## Data needed before a folder is started

1. **The meaning of "dye content 100.0%"** for the selected grade, and a measured λmax, so that the
   functional unit rests on an analysis instead of an ASSUMED composition.
2. **An isolated mass or yield for the oxalate crystallisation**, which is the one yield in the chain
   with no source at all.
3. **Acetic acid recovery and solvent make-up**, metered — it sets both the largest waste stream and
   the energy figure.
4. **Fate of the chloranil and of the metered nitrogen oxides**, and the air rate of the oxidiser.
5. **Wash and dilution water**, missing from [A] entirely, and a liquor analysis.
6. **Reaction enthalpies and decomposition onsets** for the condensation, the oxidation and the dried
   dye.
7. **Any plant-scale recipe** for this or any triarylmethane dye, which would also let the
   deployment claim be upgraded from unverified.
8. **Gate 2 data**: diluent, cut ratio and blending energy for a standardised powder or a liquid
   brand.

## Source register

No tables, figures or passages are reproduced; facts are restated in our own words. Nothing is taken
from the encyclopedias named in #1262 beyond their titles, which came from the issue. Public access
to a patent gives no right to copy its text and says nothing about freedom to operate. All sources
were read on 2026-12-30.

| Key | Source and location used | Read status and reuse |
| --- | --- | --- |
| A | K. H. Hermann (Bayer AG), [US 4,330,476](https://patentimages.storage.googleapis.com/pdfs/US4330476.pdf), *Preparation of cationic triarylmethane dyestuffs*, 18 May 1982. Process description col. 3, l. 15–36; Example 1, col. 3, l. 38–62 | Full page scan read. Free to read, US patent. Facts only |
| B | Macsen Laboratories, [Malachite Green Oxalate (C.I. 42000, Basic Green 4)](https://www.macsenlab.com/?p=3855), undated. Identity block and the 15-line specification table | Page read. Company copyright, facts only. Manufacturer's own claims |
| C1 | PubChem, [CID 2724411](https://pubchem.ncbi.nlm.nih.gov/compound/2724411), malachite green oxalate. Formula, molar mass, GHS classification | Read through the PubChem REST interface. Free to read; the original contributors' terms apply. Facts only |
| C2 | PubChem, [CID 11294](https://pubchem.ncbi.nlm.nih.gov/compound/11294), malachite green chloride. Identity | As C1 |
| C3 | PubChem, [CID 11295](https://pubchem.ncbi.nlm.nih.gov/compound/11295), malachite green cation. Formula and molar mass | As C1 |
| C4 | PubChem, [CID 11057](https://pubchem.ncbi.nlm.nih.gov/compound/11057), crystal violet. Identity | As C1 |
| C5 | PubChem, [CID 17170](https://pubchem.ncbi.nlm.nih.gov/compound/17170), C.I. Basic Yellow 2 (auramine O). Identity | As C1 |
| C6 | PubChem, [CID 13806](https://pubchem.ncbi.nlm.nih.gov/compound/13806), rhodamine 6G hydrochloride. Identity | As C1 |
| C7 | PubChem, [CID 14513293](https://pubchem.ncbi.nlm.nih.gov/compound/14513293), the 2:1 oxalate salt. Formula and molar mass | As C1 |
| C8 | PubChem, [CID 949](https://pubchem.ncbi.nlm.nih.gov/compound/949), *N*,*N*-dimethylaniline. GHS classification | As C1 |
| C9 | PubChem, [CID 240](https://pubchem.ncbi.nlm.nih.gov/compound/240), benzaldehyde. GHS classification | As C1 |
| C10 | PubChem, [CID 8371](https://pubchem.ncbi.nlm.nih.gov/compound/8371), chloranil. GHS classification | As C1 |
| C11 | PubChem, [CID 971](https://pubchem.ncbi.nlm.nih.gov/compound/971), oxalic acid. GHS classification | As C1 |
| D | PubChem, [CID 11294](https://pubchem.ncbi.nlm.nih.gov/compound/11294), *Use and Manufacturing* and *Ecological Information* sections, which compile HSDB, EPA TSCA Chemical Data Reporting and EPA pesticide records. US production/import volumes 2020–2023, TSCA status, industry sector, historical route descriptions, LC50 values, BCF estimate | As C1. The underlying records are US federal compilations |
| F | US National Toxicology Program, [TR-527, *Toxicology and Carcinogenesis Studies of Malachite Green Chloride and Leucomalachite Green*](https://ntp.niehs.nih.gov/publications/reports/tr/500s/tr527/index.html), February 2005. Abstract and Conclusions | Abstract page read, full report not opened. US federal publication |
| G | [Regulation (EC) No 1223/2009, Annex II](https://www.legislation.gov.uk/eur/2009/1223/annex/II), version retained in UK law. Entries 1188 and 1550 | Annex read. Open Government Licence |
| H | [Regulation (EU) 2019/1871, Annex](https://www.legislation.gov.uk/eur/2019/1871/annex), version retained in UK law. Reference point for action for malachite green | Annex read. Open Government Licence |
| I | NIST Chemistry WebBook, acetic acid: [phase change data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64197&Mask=4) (ΔvapH 23.7 kJ/mol at 391.1 K and 42.0 kJ/mol at 305 K) and [condensed phase data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64197&Mask=2) (Cp,liquid 123.1 J/(mol·K) at 298.15 K) | Read. Single values, facts only |
| J | NOAA CAMEO Chemicals, [C.I. Basic Green 4](https://cameochemicals.noaa.gov/chemical/16112). Description, UN number, reactivity | Read. US federal publication |

**Not reached, recorded as OPEN.** None was retried behind a different user agent, a cookie jar or
another endpoint:

- Supplier specifications that would give a second reading of "dye content": TCI (403),
  Sigma-Aldrich (connection reset), VWR/Avantor (Cloudflare block), HiMedia (403), Electron
  Microscopy Sciences (Cloudflare challenge), and a university-hosted supplier safety data sheet
  (403). Only [B] could be read, so **the grade rests on a single supplier source**.
- Patent full text through USPTO (429) and Google Patents (503), and Espacenet (403). The patent
  above was read as the published page scan served by Google's patent image store.
- EUR-Lex returned an empty response, so both EU texts were read in their UK-retained versions [G, H].
- No preparation with weighed charges could be found for crystal violet, methyl violet, auramine O or
  rhodamine 6G, which is why those rows in the decision table are **OPEN** rather than argued.
