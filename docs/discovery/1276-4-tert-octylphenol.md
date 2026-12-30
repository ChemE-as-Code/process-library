# 4-tert-Octylphenol by alkylation of phenol with diisobutene

**P3 · Unreviewed discovery brief** for [#1276](https://github.com/ChemE-as-Code/process-library/issues/1276)
(alkylphenols) under trackers #174 and #306. No process ID is reserved. Calculation maturity and review:
**not assessed**.

- **Product:** 4-tert-octylphenol, 4-(1,1,3,3-tetramethylbutyl)phenol, CAS 140-66-9.
- **Route:** phenol and diisobutene over a fixed bed of acidic ion-exchange resin, distillation, and a second resin bed
  that turns dioctylphenol back into product.
- **Balance, reference case:** 515 kg of phenol and 579 kg of diisobutene per tonne, with 94 kg of butylphenol leaving.
- **Deployment:** continuous fixed-bed resin alkylation is commercial [1, p. 10]. The two-bed layout is **not shown at a named plant**.
- **Largest gaps:** the fate of the butylphenol, heavy residue, resin life, steam and electricity, and a library source of diisobutene.

Numbers in brackets point to the [sources](#sources); "6:15" means column 6, line 15 of a patent. *Calculated* values
follow from the inputs shown, **ASSUMED** marks our own choices and **OPEN** marks a gap. t is a metric tonne.

**Split with #1171.** [That brief](1171-acylation-and-alkylation.md) covers 4-tert-butylphenol, made from isobutene.
This one covers 4-tert-octylphenol. Here butylphenol is only a by-product.

## Why this product

US volumes are manufacture plus imports in 2023 [2]. They show a market, not a route.

| Candidate | US volume | Decision |
|---|---|---|
| **4-tert-Octylphenol** (140-66-9) | 10 to under 25 million lb (4.5–11.3 kt) | **Selected.** One defined isomer, a continuous run with flows [3], and an olefin that is the dimer of a library product |
| 4-Nonylphenol, branched (84852-15-3) | 100 to under 250 million lb (45–113 kt) | Not selected, although the market is larger. It is an isomer mixture from a nonene cut that also holds octene and decene [1, p. 5], so its feed needs a pseudo-component. No library process makes propene trimer |
| 4-Dodecylphenol, branched (210555-94-5) | 25 to under 75 million lb (11–34 kt) | Not selected, for the same reasons: the olefin is propene tetramer |

One BASF patent makes all three over the same type of resin [4, Examples 2–4]. A later nonylphenol or dodecylphenol
entry could therefore reuse this flowsheet with another olefin.

## Product and functional unit

**Functional unit: 1,000 kg of 4-tert-octylphenol, counted as 100%, in molten product at the plant gate.** Impurities come on top.

| Property | Value | Basis |
|---|---|---|
| Purity | 99.2 wt%, with 0.2% ortho isomer and 0.1% 4-tert-butylphenol | One reported commercial grade [1, p. 5]. The same page lists grades down to 75% |
| Setting point | 80.2 °C | [3, Examples 1–3] |
| Boiling point | 277–283 °C at atmospheric pressure; 160–162 °C at 27 mbar | [1, p. 6]; [4, Example 2] |
| Form | Melt; granulate as an option | A Swiss plant shipped mostly liquid, in heated rail tankers [1, p. 10] |
| Buyer's limits on phenol, colour and isomers | **OPEN** | None found |

In 2001, 98% of EU use went into phenolic resins, mainly tackifiers for tyre rubber; the rest became ethoxylates [1, p. v].

**Reference capacity: 5 kt/a over 8,000 h/a, 625 kg/h (ASSUMED).** This is close to the one plant with a published
tonnage (below) and to the 750 kg/h of the patent run.

## Routes and demonstrated scale

| Route | Evidence of scale | Decision |
|---|---|---|
| **Fixed bed of ion-exchange resin, continuous** | One of two commercial routes in the EU report [1, p. 10]. Patent run at 750 kg/h [3, Example 4]; the patent does not say in which plant | **Reference** |
| Ion-exchange resin or BF₃ complex, batch | The other commercial route [1, p. 10]. Batches of 4.5 t on average, 7.2 t at most, at 80–100 °C; the Swiss plant made 377 t in 1993 [1, pp. 10–11] | Variant. The catalyst must be neutralised or deactivated and discarded |
| Powdered resin in suspension, continuous | Patent example only: 100 °C, 100 h, 1,161 parts/h [4, Example 2]. The size of the "parts" is not given | Variant and yield check |
| Acid clay | **OPEN** for octylphenol. #1171 cites a patent for butylphenol | Not selected |

Soluble acids also bring corrosion and environmental problems, according to the resin patent [3, 1:15–20].
That is a competitor's view; salt and acid amounts are **OPEN**.

### Producers

| Evidence | What it shows | What it does not show |
|---|---|---|
| **Durez, Kenton, Ohio** [2]: 7,672,623 lb made in 2023 (3,480 t) and 10,069,974 lb in 2021 (4,568 t). All of the 2023 output was used on site | A named plant with its tonnage | Route, catalyst |
| SI Group, Freeport (Texas) and Rotterdam Junction (New York) [2] | Two more US sites that report the substance | Volumes and activity are withheld; route |
| EU: 22,633 t in 2001 at six sites in Germany, Belgium, Switzerland, France and the UK [1, p. 11]; about 24,000 t estimated for 2006, from three companies at five sites [5, pp. 15–16] | Commercial scale. About 80–90% was used on site | Which company used which route. The present state is **OPEN** |

SI Group announced in 2024 that it would close its alkylphenol plant in Singapore in the second half of 2025 [6]. The notice does not name octylphenol.

## Process outline

The sequence follows Figure 1 and column 4 of the Hüls patent [3].

1. **Alkylation (R1).** Phenol, diisobutene and water pass a resin bed. Example 4 feeds 760, 458 and 23 kg/h, holds 2.3 bar
   and sets the inlet temperature so that the outlet is 130 °C [3, 6:4–19]. The patent calls its pressures "excess" pressure, so 2.3 bar is read as gauge (**ASSUMED**).
2. **Light ends (K1).** Unreacted diisobutene and water go overhead and back to R1.
3. **Phenol recovery (K2).** Phenol leaves overhead **together with the butylphenols** and is "processed" in a way the patent does not describe.
   We add a column that returns phenol and removes butylphenol (**ASSUMED**). Without that outlet, butylphenol would build up.
4. **Forerun (K3).** Low-boiling octylphenol isomers go overhead. Their amount and fate are **OPEN**.
5. **Product (K4).** 4-tert-Octylphenol goes overhead to heated storage.
6. **Heavy ends.** A thin-film evaporator recovers dioctylphenol and leaves a residue.
7. **Transalkylation (R2).** Dioctylphenol, fresh or recycled phenol and water pass a second resin bed at 130 °C and 2.3 bar. The outflow joins the feed to K1.

**Water is part of the recipe.** At 130 °C without water, butylphenol rises from 8.7% to 28.6% of the phenol-free product
[3, Tables 1 and 3]. The dose is about 2% of the feed, and K1 returns it.

Column pressures, temperatures and reflux ratios are **OPEN**. With the product boiling near 280 °C, vacuum is **ASSUMED** for K2 to K4.

### Boundary

| Item | Inside | Outside |
|---|---|---|
| Feeds | Storage, melting, pumping and heating of phenol and diisobutene; water make-up | Making phenol; making isobutene and **dimerising it** |
| Reaction and recovery | R1, R2, all columns, the evaporator, vacuum system and recycles | |
| Catalyst | Loading and discharge of resin | Making it; burning the spent resin |
| Product | Molten storage | Granulation, bags, transport, resins and ethoxylates |
| By-products and waste | Collection of butylphenol, forerun, residue, vents and waste water | Sale, incineration and water treatment |

## Chemistry

| Reaction | Equation |
|---|---|
| Main | C₆H₅OH + C₈H₁₆ → C₁₄H₂₂O |
| Dialkylation | C₁₄H₂₂O + C₈H₁₆ → C₂₂H₃₈O (dioctylphenol) |
| Olefin cleavage | 2 C₆H₅OH + C₈H₁₆ → 2 C₁₀H₁₄O (butylphenol) |
| Transalkylation in R2 | C₂₂H₃₈O + C₆H₅OH → 2 C₁₄H₂₂O |

Molar masses in g/mol, from the atomic masses in [7]: phenol 94.111, diisobutene 112.213, octylphenol 206.324, dioctylphenol 318.537, butylphenol 150.218.

## Balance per tonne of product

**Inputs.** Example 3a ran at the temperature and pressure of the continuous Example 4 [3, Table 1]: 88.5% conversion, and a phenol-free
product of 8.7 wt% butylphenol, 86.5% octylphenol and 4.75% dioctylphenol. It was a stirred flask, so using its conversion and composition for the fixed bed is **ASSUMED**.

**What was converted?** The patent does not say. It must be diisobutene: at the 2:1 feed, this product mix uses 1.03 mol of phenol per mol of
diisobutene, so phenol conversion cannot exceed 51% (*calculated*).

**Method.** Per 100 kg of phenol-free product there are 8.7/150.218 = 0.0579 kmol of butylphenol (b), 86.5/206.324 = 0.4192 of octylphenol (o)
and 4.75/318.537 = 0.0149 of dioctylphenol (d).

- Diisobutene used = b/2 + o + 2d = 0.4780 kmol. **Selectivity to octylphenol: 87.7%** on diisobutene.
- Phenol used in R1 = b + o + d = 0.4920 kmol. **Selectivity: 85.2%** on phenol. R2 uses another d.
- Octylphenol after R2 = o + 2d = 0.4491 kmol, or 92.65 kg. Dividing by this gives the masses per tonne.

| *Calculated*, kg per tonne | Stoichiometric limit | **A. Reference** | B. No second bed | C. Scaled to Example 4 output |
|---|---:|---:|---:|---:|
| Phenol in | 456.1 | **515.0** | 535.4 | 543.2 |
| Diisobutene in | 543.9 | **578.9** | 620.1 | 610.7 |
| **Total in** | 1,000.0 | **1,093.9** | 1,155.5 | 1,153.9 |
| 4-tert-Octylphenol | 1,000.0 | **1,000.0** | 1,000.0 | 1,000.0 |
| Butylphenol | 0 | **93.9** | 100.6 | 99.0 |
| Dioctylphenol | 0 | **0** | 54.9 | 0 |
| Loss that the data do not explain | 0 | **0** | 0 | 54.8 |
| **Total out** | 1,000.0 | **1,093.9** | 1,155.5 | 1,153.8 |
| Closure error, in − out | 0.0 | **0.0** | 0.0 | 0.1 (rounding) |

- **Closure is by construction**, because the feeds are computed from the products. It checks the arithmetic, not the plant.
- **Case A is a limit.** It recovers all unreacted feed and turns all dioctylphenol into product. The analysis leaves 0.05% unassigned, about 0.5 kg/t.
- **Case C** starts from the 458 kg/h of diisobutene and 750 kg/h of product in Example 4. Phenol and butylphenol are scaled by the same factor as diisobutene,
  1.055 (**ASSUMED**). The 54.8 kg is a remainder and not a measured residue.

### Does the data fit the continuous run?

| Octylphenol from 458 kg/h of diisobutene (*calculated*) | kg/h |
|---|---:|
| R1 alone, 88.5% conversion | 654 |
| R1 and R2, unreacted diisobutene not returned | 700 |
| **Reported in Example 4** | **750** |
| R1 and R2, all diisobutene returned (case A) | 791 |

The reported output lies between the last two limits, at 95% of case A. This supports the flask data. The patent does not say whether 458 kg/h is fresh feed or includes
the recycle. If it includes the recycle, 700 kg/h would be the limit and the run would beat it by 7%.

### Independent check: the BASF run

Every C₄ or C₈ group in the products comes from diisobutene, so counting C₈ units is a carbon balance on the olefin. Feeds and products are
for 100 h [4, 6:25–49]: 1,000 parts/h of phenol and 700 parts/h of diisobutene, with no recycle described. Divide parts by molar mass to get kmol, reading one part as 1 kg.

| Per 100 h | Parts | kmol | C₈ units each | C₈ units, kmol | Phenol units, kmol |
|---|---:|---:|---:|---:|---:|
| **Fed:** diisobutene | 70,000 | 623.8 | 1 | **623.8** | |
| **Fed:** phenol | 100,000 | 1,062.6 | | | **1,062.6** |
| 4-tert-Octylphenol | 116,100 | 562.7 | 1 | 562.7 | 562.7 |
| 2-tert-Octylphenol | 3,400 | 16.5 | 1 | 16.5 | 16.5 |
| Butylphenol | 1,750 | 11.6 | ½ | 5.8 | 11.6 |
| **Found in products** | | | | **585.0** | **590.8** |

| *Calculated* result | Value | Patent states |
|---|---:|---:|
| Diisobutene in products: 585.0 / 623.8 | 93.8% | 91% converted |
| Phenol in products: 590.8 / 1,062.6 | 55.6% | 54% converted |
| Yield of 4-tert-octylphenol on diisobutene: 562.7 / 623.8 | 90.2% | 86% |
| Diisobutene fed per tonne of product: 70,000 / 116.1 | 603 kg | |

At 91% conversion only 0.91 × 623.8 = 567.7 kmol of C₈ units could be in the products. The table finds 585.0, or **3.1% more**.
The hourly feed leaves out the first charge of 700 parts of diisobutene. Counting all of it as fed (**ASSUMED**) lowers the excess to 2.0%. The rest is **OPEN**.
Dioctylphenol is not reported and would widen the gap. Use this run as a rough check only.

### Internal streams, case A

| Stream | kg/t | Basis |
|---|---:|---|
| Diisobutene entering R1 | 654 | 578.9 / 0.885 |
| Diisobutene returned from K1 | 75 | Difference |
| Phenol entering R1 | 1,086 | 1.98 mol/mol, from the Example 4 feeds |
| Phenol left after R1 | 586 | 1,086 − 499.8 used |
| Dioctylphenol made in R1 | 51 | 4.75 / 92.65 |
| Dioctylphenol entering R2, with its recycle | 90 | 51.3 / 0.567, from [Conversion in R2](#conversion-in-r2) |

### Conversion in R2

**The patent's R2 data contradict themselves.** It prints conversions of 99.2, 99.4 and 64.0% for Examples 1b to 3b, yet 30–34% of the
phenol-free product is still dioctylphenol [3, Table 2]. We therefore calculate the conversion from the charge and the composition.

- **Charge:** 377 g of dioctylphenol, 377 / 318.537 = 1.1835 mol, which carries 2 × 1.1835 = **2.3671 mol of C₈ units**. The 446 g of phenol is 4.0 mol per mol.
- **C₈ units per 100 g of phenol-free product:** s = b/(2 × 150.218) + o/206.324 + 2d/318.537, with b, o and d in wt%.
- **Mass of phenol-free product:** M = 100 × 2.3671 / s.
- **Conversion of dioctylphenol:** X = 1 − (M × d/100) / 377.

| Example [3, Table 2] | b, wt% | o, wt% | d, wt% | s, mol | M, g | Dioctylphenol left, g | **X** | Printed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1b, 110 °C, 1.5 bar | 0.99 | 67.6 | 30.0 | 0.5193 | 455.8 | 136.7 | **63.7%** | 99.2% |
| 2b, 110 °C, 2.5 bar | 2.09 | 64.1 | 32.8 | 0.5236 | 452.1 | 148.3 | **60.7%** | 99.4% |
| 3b, 130 °C, 2.3 bar | 3.7 | 55.8 | 34.4 | 0.4988 | 474.6 | 163.3 | **56.7%** | 64.0% |

**ASSUMED:** all C₈ units end up in the three listed compounds. The compositions add up to 98.6, 99.0 and 93.9%. If the missing part were octylphenol isomers, X would be
64.2, 61.0 and 59.1%, so the contradiction remains.

**We use 56.7%**, the 130 °C value, as the conversion per pass. The feed to R2 is then 51.3 / 0.567 = 90 kg/t, of which 39 kg/t is recycle.
Example 3b also makes 3.7 g of butylphenol per 55.8 g of octylphenol. For the 66.4 kg/t of octylphenol from R2 in case A, that is about 4 kg/t of butylphenol, which case A leaves out.

## Sensitivity

**Selectivity.** Three first-stage runs, with the method of the reference balance. All dioctylphenol is converted in R2 and all unreacted feed is returned.

| Run [3, Tables 1 and 3] | Conditions | Butylphenol, wt% | Octylphenol, wt% | Dioctylphenol, wt% | Not listed, wt% |
|---|---|---:|---:|---:|---:|
| 2a | 110 °C, 2.5 bar, water | 3.9 | 86.8 | 4.5 | 4.8 |
| **3a** | **130 °C, 2.3 bar, water** | **8.7** | **86.5** | **4.75** | **0.05** |
| D₁ | 130 °C, 2.1 bar, no water | 28.6 | 68.8 | 2.5 | 0.1 |

The last column is 100 minus the other three. Per 100 kg of phenol-free product:

| *Calculated*, kmol | b | o | d | Phenol used, b + o + 2d | Diisobutene used, b/2 + o + 2d | Product G = 206.324 (o + 2d), kg |
|---|---:|---:|---:|---:|---:|---:|
| 2a | 0.0260 | 0.4207 | 0.0141 | 0.4749 | 0.4619 | 92.63 |
| **3a** | **0.0579** | **0.4192** | **0.0149** | **0.5070** | **0.4780** | **92.65** |
| D₁ | 0.1904 | 0.3335 | 0.0078 | 0.5395 | 0.4443 | 72.04 |

Per tonne of product, each value is multiplied by 1,000/G: phenol × 94.111, diisobutene × 112.213, and the wt% for the by-products.

| *Calculated*, kg/t | Phenol | Diisobutene | Butylphenol | Not identified |
|---|---:|---:|---:|---:|
| 2a | 482.5 | 559.6 | 42.1 | **51.8** |
| **3a** | **515.0** | **578.9** | **93.9** | 0.5 |
| D₁ | 704.9 | 692.2 | 397.0 | 1.4 |

Example for 2a: 0.4749 × 94.111 × 1,000 / 92.63 = 482.5 kg of phenol. Unrounded values were used, so the last digit can differ.
Feeds minus product and butylphenol is zero in each row. The unidentified mass is **outside** that balance, and its feed use is **OPEN**.

Run 2a looks better, but its identified and unidentified by-products add up to 93.9 kg/t, against 94.4 in 3a.
**A lower temperature is therefore not a proven gain.**

**Phenol excess**, at the conversion and selectivity of 3a (**ASSUMED** constant; more phenol should in fact reduce dialkylation):

| Phenol to diisobutene, mol/mol | Phenol entering R1, kg/t | Phenol to recover, kg/t |
|---:|---:|---:|
| 1.5 | 823 | 323 |
| **1.98** | **1,086** | **586** |
| 3 | 1,646 | 1,146 |
| 4 | 2,195 | 1,695 |

Fresh phenol stays at 515 kg/t. The excess sets the size of K2 and its steam, not the feed use.

## Heat, utilities and resin

No measured heat of reaction was found in an open source. A 2016 paper calculates it [8]; we have read only the abstract.

| Estimate | kJ/mol | GJ/t |
|---|---:|---:|
| Enthalpies of formation, liquid, 25 °C | −62 | 0.30 |
| #1171 estimate for isobutene, low end | −78 | 0.38 |
| #1171 estimate for isobutene, high end | −97 | 0.47 |

**First line, *calculated*:** the Joback group method gives −290.6 kJ/mol for the gas [9]. Subtracting the 70.7 of vaporisation [10] gives −361.3 for liquid octylphenol.
The feeds are −153.5 for liquid phenol (−165.0 for the solid [11] plus 11.5 of fusion [7]) and −145.6 for liquid 2,4,4-trimethyl-1-pentene [12].
The method ignores crowding between the methyl groups, which would make the heat smaller. Error: at least ±10 kJ/mol (**ASSUMED**).

**Use 0.3–0.5 GJ/t for a first cooler size**: 50–90 kW at 625 kg/h (*calculated*).

### Can R1 run without cooling?

Example 4 gives the feeds and the outlet temperature, but **no conversion and no inlet temperature**. This estimate therefore borrows both the conversion and the heat:

- Diisobutene fed: 458 / 112.213 = 4.082 kmol/h. Total feed: 760 + 458 + 23 = 1,241 kg/h [3, Example 4].
- **Conversion: 88.5%, taken from the stirred flask of Example 3a (ASSUMED).** That gives 3.61 kmol/h converted.
- Heat capacity 2.2 kJ/(kg K), the same heat for every mole of diisobutene whatever it forms, and no heat loss (all **ASSUMED**).
- Rise = 4.082 × conversion × heat × 1,000 / (1,241 × 2.2). Inlet = 130 °C − rise.

| Conversion (**ASSUMED**) | Rise and inlet at −62 kJ/mol | Rise and inlet at −97 kJ/mol |
|---|---|---|
| **88.5%, as in Example 3a** | **82 °C, inlet 48 °C** | **128 °C, inlet 2 °C** |
| 100%, upper limit | 93 °C, inlet 37 °C | 145 °C, inlet −15 °C |

**These are indicative values for an adiabatic bed, not measured rises.** A lower conversion lowers them in proportion.
Phenol melts at about 41 °C [7]; the freezing point of the feed mixture is **OPEN**. The estimate shows that the choice between a single pass and a cooled loop depends on the heat of reaction and
the real conversion. It does not settle it. The patent does not mention a loop in Example 4.

### Utilities and resin

| Demand | Value |
|---|---|
| Resin in R1 | 93 kg per t/h of product (*calculated*: 70 kg for 750 kg/h [3, Example 4]) |
| Resin in R2, resin life | **OPEN** |
| Steam or hot oil, cooling water, electricity, nitrogen | **OPEN** |

## Waste and co-products

| Stream | Evidence | Amount |
|---|---|---|
| Butylphenol | Leaves with the phenol of K2 [3, 4:35–38] | 94 kg/t in case A. Burned, with no credit (**ASSUMED**). Sale as 4-tert-butylphenol needs an isomer analysis, **OPEN** |
| Forerun and evaporator residue | [3, 4:38–47 and Figure 1] | **OPEN**; at most the 55 kg/t of case C if all of that loss is here |
| Spent resin | Goes straight to incineration in the EU fixed-bed route [1, p. 10] | **OPEN** |
| Waste water | Swiss batch plant: 200 L per 30 t of raw material, or 7 L/t [1, p. 26] | **OPEN** for the continuous route |
| Vents | The same plant sent reactor air to an incinerator [1, p. 27] | **OPEN** |

One EU site measured 10.8 mg/L of product in its untreated effluent [1, p. 26]. The EU limit for inland surface water is 0.1 µg/L as an annual
average [13, Annex II, No 25], about 100,000 times lower. Waste water needs its own treatment step in any design.

## Hazards and regulation

**Not assessed.** Points a later design must cover:

- **Endocrine disruption, EU.** 4-tert-Octylphenol is on the REACH Candidate List as a substance of very high concern because of its
  endocrine-disrupting properties in the environment, Article 57(f) [14, pp. 2 and 4]. It was the first substance identified on that ground [15].
- **Authorisation and restriction.** In August 2022 the substance itself needed no authorisation and had no REACH restriction [14, p. 4]. The status in 2026 is **OPEN**, because
  ECHA and EUR-Lex refused our requests. Its ethoxylates have a separate Candidate List entry [15], and their authorisation status was not checked at the source.
- **Water law.** It is a priority substance in EU water policy, but not a priority *hazardous* one; nonylphenol is [13, Annex I, Nos 24 and 25].
- **Classification.** Skin irritation, serious eye damage, very toxic to aquatic life with long-lasting effects, M-factor 10 [14, p. 5].
- **Feeds.** Phenol is toxic and corrosive. Diisobutene is a highly flammable liquid. Quantities held and legal thresholds are **OPEN**.
- **Freezing.** Phenol sets near 41 °C and the product near 80 °C, so lines need heating.
- **Loss of temperature control** in R1. The cleavage reaction grows with temperature, and #1171 cites a resin limit of about 150 °C.

## Library crosswalk

Checked against `main` on 2026-12-30.

| Link | Library record | State |
|---|---|---|
| Phenol | `acetone-1` | Existing folder, phenol is a co-product. 2.6 kt/a needed at 5 kt/a |
| Isobutene | `isobutene-1`, `isobutene-tba-1` | Existing folders. Not a direct feed |
| **Diisobutene** | None | **Gap.** 2.9 kt/a needed. `isobutene-tba-1` purges C₈ dimers, but only as a small mixed waste. Possible home: [#1351](https://github.com/ChemE-as-Code/process-library/issues/1351), higher olefins |
| User: phenolic resins | [#1143](1143-phenolic-resins.md) | Brief only; it selects unsubstituted phenol. `formaldehyde-1` exists for the other feed |
| User: tyre rubber | [#1231](1231-rubber-compounding.md) | Brief only |
| User: ethoxylates | [#1252](1252-surfactant-manufacture.md); `ethylene-oxide-1` | Brief; existing folder |
| By-product butylphenol | [#1171](1171-acylation-and-alkylation.md) | Brief only |

## Recommendation

**Keep 4-tert-octylphenol as a candidate for a Tier 1 concept entry. Do not start a flowsheet with utilities (Tier 2) yet.** The feeds and reactor products are well enough
known. The separation is not. Because of its regulatory status, a later entry should show releases to water openly.

Data needed first:

1. A diisobutene process or a sourced purchased-feed record.
2. The treatment of the K2 overhead: isomers of the butylphenol, and whether it is sold, recycled or burned.
3. A measured or published heat of reaction, with the conversion and inlet temperature of a fixed bed. The paper in [8] is the first place to look for the heat.
4. Vapour pressures of octylphenol, its ortho isomer, butylphenol and dioctylphenol, for K2 to K4.
5. A plant record with residue, resin life, steam and waste water. The Kenton permit files are the first place to look.
6. The present EU status, read at ECHA by a person.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright unless it carries a
notice; none was seen. Patent expiry and freedom to operate were not checked. The encyclopedia chapters named in the issue were not opened and supply no values.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | Environment Agency (UK), [*Environmental Risk Assessment: 4-tert-octylphenol*](https://assets.publishing.service.gov.uk/media/5a7c78c6e5274a559005a192/scho0405biyz-e-e.pdf), 2005. Printed page = PDF page − 12 | Product, routes, EU scale, releases | All rights reserved; facts only. The report asks those who cite it to contact the Agency first (p. 2) |
| 2 | US EPA, [*2024 Chemical Data Reporting, public database*](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip): manufacture-import and national volume files. 1 lb = 0.45359237 kg | US volumes and sites | US Government work, public domain |
| 3 | Chemische Werke Hüls, [US 4,461,916](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4461916), *Process for the production of p-tert-octyl phenol by catalytic alkylation of phenol*, 1984. Read on the page images | Process, balance | US patent text |
| 4 | BASF, [US 4,198,531](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4198531), *Manufacture of p-alkylphenols*, 1980. Read on the page images | Suspension variant, yield check, other alkylphenols | US patent text |
| 5 | Risk & Policy Analysts for Defra, [*Risk Reduction Strategy for 4-tert-Octylphenol*](https://assets.publishing.service.gov.uk/media/5a7ae2a440f0b66a2fc037d6/op-rrs-aad-report.pdf), final report | EU producers and output, 2005–2006 | Terms not checked; facts only |
| 6 | SI Group, [notice of 25 September 2024](https://siigroup.com/news/si-group-announces-plans-to-close-manufacturing-site-in-singapore) | Singapore closure | Company website; facts only |
| 7 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors | Atomic masses; melting point and heat of fusion of phenol | MIT |
| 8 | Krymkin and others, *Theory and Practice of Alkyl Phenol Synthesis. tert-Octylphenols*, Ind. Eng. Chem. Res. 55 (2016) 9829–9839, [doi:10.1021/acs.iecr.6b02067](https://doi.org/10.1021/acs.iecr.6b02067) | Lead only. Abstract seen in a search result; no value used | Licensed |
| 9 | Joback and Reid, *Estimation of pure-component properties from group-contributions*, Chem. Eng. Commun. 57 (1987) 233–243, [doi:10.1080/00986448708960487](https://doi.org/10.1080/00986448708960487), as implemented in [7] | Estimated enthalpy of formation. Paper not opened | Method; own calculation |
| 10 | NIST Chemistry WebBook, [4-(1,1,3,3-tetramethylbutyl)phenol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C140669&Units=SI&Mask=4), Verevkin 1999 | Heat of vaporisation | Compilation copyright claimed; single value cited |
| 11 | NIST Chemistry WebBook, [phenol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108952&Units=SI&Mask=2), Cox 1961 | Enthalpy of formation, solid | As above |
| 12 | NIST Chemistry WebBook, [2,4,4-trimethyl-1-pentene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C107391&Units=SI&Mask=2), Rockenfeller and Rossini 1961 | Enthalpy of formation, liquid | As above |
| 13 | [Directive 2013/39/EU](https://www.legislation.gov.uk/eudr/2013/39/pdfs/eudr_20130039_adopted_en.pdf), OJ L 226, pp. 1–17, copy at legislation.gov.uk | Priority substance, water limit | EU legislation; reuse with source |
| 14 | LUBW and Ökopol, [*SVHC-Datenblatt 4-(1,1,3,3-Tetramethylbutyl)phenol*](https://www.reach.baden-wuerttemberg.de/documents/11233/367355/220826_41133Tetramethylbutylphenol.pdf/4dea10ef-b744-4429-9f46-1ec61036069b), 26 August 2022 (German) | REACH status, classification | Terms not checked; facts only |
| 15 | Umweltbundesamt, [*Octylphenol und seine Ethoxylate*](https://www.umweltbundesamt.de/octylphenol-seine-ethoxylate) (German) | REACH identification, ethoxylates | Terms not checked; facts only |

**Not reached:** Google Patents (503), ECHA (403) and EUR-Lex (empty reply). None was retried; the patents were read at the US Patent and Trademark Office instead.
