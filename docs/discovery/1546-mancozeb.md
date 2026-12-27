# Mancozeb and the ethylenebis(dithiocarbamate) fungicides · defined brief for #1546

**Recommendation: take technical mancozeb as the reference product, made in water by reacting
ethylenediamine with carbon disulfide and caustic soda to disodium ethylenebis(dithiocarbamate)
(nabam), precipitating the polymeric manganese salt with manganese(II) sulfate, then taking up
zinc from a zinc salt, and finishing by filtration, washing, drying and milling.** Mancozeb is
chosen over maneb and zineb because it is the only member of the family with a current FAO
specification and evaluation [1] and the one that forms the least ethylenethiourea (ETU) in
storage [3]; nabam, maneb, zineb and propineb are variants of the same two- or three-step sequence
and are recorded as such below.

This is a discovery brief for a P3 research candidate (parents #306 and #174). It reserves no
process ID, claims no maturity or review, and authorises no plant design. The boundary ends at
the **technical concentrate (TK) at the plant gate**; wettable powders, dusts and water-dispersible
granules are formulation and stay outside.

Numbers in square brackets point to the source register at the end, which also records each
source's reuse position. **ASSUMED** marks our own choice. Everything else on this page is
calculated here from those sources, and the arithmetic is shown.

## Existing coverage and what this would feed on

- `coverage.yaml` has no fungicide, pesticide or crop-protection entry at all. Searching it for
  *fungicide*, *pesticide*, *agrochemical*, *crop* and *plant protection* returns nothing, so
  there is no route overlap to resolve and no existing entry to extend.
- Both organic feeds already have a library process. `ethyleneamines-1` makes EDA at 99.75 wt%,
  and `carbon-disulfide-1` makes liquid CS2; the issue's statement that the EDA and CS2 feeds have
  no library process is out of date. Caustic soda at 50 wt% comes from `chlor-alkali-1`.
- The manganese feed is the subject of the sibling brief
  [Manganese sulfate (#1629)](1629-manganese-sulfate.md), which proposes feed-grade MnSO4·H2O with
  at least 31 % Mn. That grade would serve here unchanged.
- The zinc feed has no library process. The cross-reference recorded on #1546 points at zinc
  sulfate and zinc chloride from acid leaching of zinc-bearing secondary material, and at #1169
  for primary zinc. Buy the zinc salt in, with a stated grade and hydrate form.
- Hexamethylenetetramine (HMTA), which the current specification requires as the stabiliser [1],
  is also a library gap; `glycine-1` already records it as one.
- Nothing in the library consumes mancozeb, so this would be a terminal product.

## Why mancozeb and not maneb, zineb or nabam

| Member | Metal | What it adds to the sequence | Status here |
|---|---|---|---|
| **Mancozeb** | Mn + Zn | nabam → Mn precipitation → Zn uptake | **reference product** |
| Maneb | Mn | nabam → Mn precipitation; stop before zinc | variant, one step shorter |
| Zineb | Zn | nabam → Zn precipitation; no manganese at all | variant, one step shorter |
| Nabam | 2 Na | the first step alone, sold as a solution | variant; no solid handling, no dryer |
| Propineb | Zn | propylenediamine in place of EDA, otherwise the zineb route | variant; needs a different diamine feed |
| Metiram | Zn + NH4 | a different complex of the same ligand with ammonia | out of scope of this brief |

Two sourced facts decide the order. First, **ETU growth in storage is worst for maneb, then zineb,
then mancozeb, and products carrying both manganese and zinc form the least** [3]; a measured
series went from 0.02–2 % ETU to 0.13–14.5 % after 39 days at 49 °C and 80 % relative humidity,
with maneb reaching up to 14 % [3]. The zinc step is therefore not decoration: it is part of what
makes the product storable, and it is the step whose basis the brief most needs. Second, only
mancozeb has a current FAO specification: the 1980 specifications for mancozeb technical, dusts
and dispersible powders were recommended for withdrawal when the current one was adopted [1].

## Proposed basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of technical concentrate (TK) at the plant gate | proposed |
| Product grade | FAO specification 34/TK (December 2020): declared mancozeb content 850 g/kg, measured average within ±25 g/kg; HMTA at most 20 g/kg; water at most 10 g/kg; a yellowish powder free of added modifying agents other than the diluent and the stabiliser [1] | sourced |
| Declared content, manufacturer | 865 g/kg ±25 g/kg, as declared for the material the evaluation assessed [1] | sourced; above the specification's 850 |
| Metal ratio | the specification fixes the complex at x:y = 1 to 0.092, molecular formula (C4H6MnN2S4)x(Zn)y, relative molecular mass 271.3, CAS 8018-01-7, CIPAC 34 [1] | sourced |
| Stabiliser | HMTA at 20 g/kg, added to prevent ETU formation and counted as a relevant impurity [1] | sourced |
| Capacity | 10 kt/a of technical concentrate over 8000 h/a, so 1.25 t/h | **ASSUMED**; no plant benchmark found |
| Campaign mode | batch or semi-batch precipitation | **ASSUMED**; the continuous-flow variant [5] is a later comparison |
| Geography | not fixed | open; see the regulatory note below |
| EDA feed | 99.75 wt%, as `ethyleneamines-1` delivers it | matches the library |
| CS2 feed | liquid, treated as pure | matches `carbon-disulfide-1` |
| Caustic feed | 50 wt% NaOH, diluted on site to the 25 wt% the route uses [5] | matches `chlor-alkali-1` |
| Manganese feed | MnSO4·H2O, at least 31 % Mn | matches the #1629 proposal |
| Zinc feed | ZnSO4·7H2O, grade open | **ASSUMED** hydrate form; see the zinc balance below |

| Crossing the boundary | Stream | State of knowledge |
|---|---|---|
| In | ethylenediamine, carbon disulfide, caustic soda | stoichiometric rates below; the CS2 excess is sourced [5] |
| In | manganese(II) sulfate monohydrate, zinc sulfate | stoichiometric rates below; the excesses are sourced [5, 8] |
| In | hexamethylenetetramine, and a dispersant and diluent | required by the product specification [1]; quantities open except HMTA's 20 g/kg maximum |
| In | process water, wash water, electricity, cooling, drying medium | wash water and utilities not estimated |
| Out | technical concentrate powder | composition table below |
| Out | precipitation filtrate and cake wash, mainly sodium sulfate (split and quantified below) | treatment and any sodium sulfate recovery open |
| Out | zinc-treatment liquor, a separate and much smaller stream carrying the excess zinc (quantified below) | fate of its residual zinc open |
| Out | vent gas: carbon disulfide, hydrogen sulfide | named and bounded below; no measured rate found |
| Out | dryer exhaust with product dust and ETU | dust containment needed [3]; no rate found |

Inside the boundary are CS2 and caustic make-up, the nabam reactor, the precipitation, the zinc
step, filtration and washing, the dryer, milling, stabiliser and diluent addition, packing, and
the vent system. Outside are the manufacture of the feeds, formulation into WP or WG, and effluent
treatment beyond the battery limit.

## The reference product: what the formula has to mean

Mancozeb is a polymer, not a molecule, and the specification describes it by a metal ratio rather
than by a structure: molecular formula (C4H6MnN2S4)x(Zn)y with **x:y = 1 to 0.092** and a relative
molecular mass of **271.3** [1].

Working from our own sums of the CIAAW abridged standard atomic weights [11], the
ethylenebis(dithiocarbamate) ligand C4H6N2S4 is 210.346 g/mol and maneb is 265.284 g/mol, so pure
maneb holds 54.938/265.284 = **20.71 % Mn**. The specification's ratio then fixes the composition:

- M = 265.284 + 0.092 × 65.38 = **271.299 g/mol**, which is the published 271.3 exactly
- Mn = 54.938/271.299 = **20.25 %**, Zn = 6.015/271.299 = **2.22 %**

So the published relative molecular mass is the plain sum of maneb plus 0.092 zinc atoms, with no
allowance for charge compensation. Two cross-checks bracket it. The same document gives the ratio
three times and not identically — 1 to 0.092 in the specification, 1 to 0.094 in the supporting
information, and 1 to 0.091 in a footnote defining it as the ratio of the Mn(II) complex to the
Zn(II) complex [1] — which spans M = 271.23 to 271.43, Mn 20.24 to 20.26 % and Zn 2.19 to 2.26 %.
The CIPAC assay conversion of the withdrawn 1980 specification, 1.00 % carbon disulfide = 1.78 %
mancozeb [2], implies 1.78 × 2 × 76.131 = 271.03 g/mol, 0.1 % below. **The composition is settled
to about ±0.1 %, and the brief uses y = 0.092.**

Two caveats go with it, and both are real.

1. **The composition is not charge-balanced as written.** One divalent ligand carries 2 charges,
   but 1.092 divalent metal ions carry 2.184. Either the solid holds about 0.09 mol of an extra
   anion per unit, which the published formula and molecular mass do not count, or zinc binds by
   displacing the two N–H protons of the ligand. The second reading costs 0.184 × 1.0080 =
   0.185 g/mol, so it predicts 265.284 − 0.185 + 6.015 = **271.113** against the published
   271.299 — a difference of 0.07 %.
   **That 0.07 % is the charge imbalance made visible**, and it is why the balance below is carried
   on 271.113: the deprotonation reading is the only one that lets the third reaction close on
   mass. This is open point **O-1**.
2. **The withdrawn specification's metal minima do not both fit the current ratio.** Its technical
   material required at least 20 % Mn and 2.0 % Zn of the mancozeb found, and its cover page and
   dusts specification said 2.5 % Zn [2]. At x:y = 1 to 0.092 the zinc content is 2.22 %, which
   clears 2.0 % but **fails 2.5 %**. The current specification sets no metal minimum at all [1],
   so nothing in force today is breached; a design should treat 0.091 ≤ y ≤ 0.094 as the band to
   meet rather than chase the old 2.5 % figure.

## Route and reactions

### The three steps

```
R1  C2H8N2 + 2 CS2 + 2 NaOH  ->  Na2C4H6N2S4 + 2 H2O            nabam, in water
R2  Na2C4H6N2S4 + MnSO4      ->  C4H6MnN2S4 (s) + Na2SO4         maneb, precipitated
R3  C4H6MnN2S4 + 0.092 ZnSO4 + 0.184 NaOH
                             ->  mancozeb + 0.092 Na2SO4 + 0.184 H2O
```

R1 and R2 are each exactly balanced (R1: 60.100 + 152.262 + 79.994 = 256.326 + 36.030 = 292.356;
R2: 256.326 + 150.994 = 265.284 + 142.036 = 407.320). R3 carries the deprotonation convention of
open point O-1: the zinc salt's sulfate leaves with sodium, and the alkali removes the two protons
the zinc displaces. The patent evidence puts the zinc step **after** filtration, as a wash or a
reslurry of the maneb cake rather than a second reactor [5, 8].

Conditions, all sourced:

| Step | Conditions | Source |
|---|---|---|
| R1, stirred batch | 40 °C; CS2 added over 60–70 min, then 25 wt% caustic over 90–100 min | [5], examples |
| R1, claimed window | 20–50 °C for 2–8 h, preferably 20–35 °C for 4–6 h | [4], claims 2 and 5 |
| R1, ammonia variant | below 45 °C, 2 h after the CS2 addition | [7], example 1 |
| R2, batch | about 25 °C, feeds added together over 50 min, 10 min hold, then filter | [8], example 1 |
| R2, continuous | 30–40 °C in a 304 stainless microreactor, 250 mL/min or more per feed | [5], claims 5 and 6 |
| R3 | reslurry of the cake in zinc sulfate solution, stir 10 min, filter | [5], examples |
| Drying | 120 °C to constant weight | [5], examples |

No source read for this brief states a pressure or a pH for either reaction step. The current
specification does fix the pH of a 1 % dilution of the **wettable powder** at 6 to 8 [1], which is
a formulation property, not a reactor condition. Both remain open for the process.

### Stoichiometric balance per tonne of contained mancozeb

This is the balance that closes. At the deprotonated M = 271.113 g/mol of open point O-1, one
tonne of contained mancozeb is 1000/271.113 = **3.68849 kmol**. Ideal reagent demand, with no
excess and no loss:

| kg per t contained mancozeb | In | Out |
|---|---:|---:|
| Ethylenediamine | 221.68 | |
| Carbon disulfide | 561.62 | |
| Caustic soda, as NaOH (2.184 mol) | 322.20 | |
| Manganese(II) sulfate, as MnSO4 | 556.94 | |
| Zinc sulfate, as ZnSO4 (0.092 mol) | 54.78 | |
| Mancozeb | | 1000.00 |
| Sodium sulfate (1.092 mol) | | 572.10 |
| Water of reaction (2.184 mol) | | 145.12 |
| **Total** | **1717.22** | **1717.22** |

The residual is below 0.01 kg, so under 0.001 %, which is rounding. As hydrates the salt demand is
**623.39 kg MnSO4·H2O** and **97.57 kg ZnSO4·7H2O** per tonne of contained mancozeb.

### Composition of one tonne of technical concentrate

The technical concentrate is not pure mancozeb, and the specification says what else is in it: a
diluent and a stabiliser are the only added modifying agents permitted [1]. At the declared
850 g/kg the tonne closes like this, every row but the last taken from the specification or its
evaluation:

| kg per t technical concentrate | Mass | Basis |
|---|---:|---|
| Mancozeb | 850.0 | declared content, 34/TK [1] |
| Hexamethylenetetramine | 20.0 | maximum, 34/TK [1] |
| Water | 10.0 | maximum, 34/TK [1] |
| Unidentified material | 18.0 | the evaluation's batch analyses closed to 98.2–98.9 %, with unknowns of 1.1–1.8 % [1]; the upper end is taken |
| Diluent and dispersant | 102.0 | **by difference**; the specification permits exactly these two and no other added agent [1] |
| **Total** | **1000.0** | |

At the manufacturer's declared 865 g/kg [1] the same rows leave 87.0 kg/t for diluent and
dispersant instead of 102.0.

### Closing the technical tonne, input against output

The output column above is sourced. The input column is not, because the diluent, the dispersant
and the unidentified material have no sourced identity or origin. Four stated assumptions close it
anyway, and each is a thing a later brief can replace with a fact rather than a gap that stops the
arithmetic:

- **T-1 ASSUMED** stoichiometric conversion, no reagent excess and no loss, exactly as in the
  contained-mancozeb table. The sourced excesses and the 80 % yield are applied separately below
  and are deliberately kept out of this table, so that it stays an element balance.
- **T-2 ASSUMED** the 18.0 kg of unidentified material has the same reagent demand per kilogram as
  mancozeb itself. It is the manufacturer's own unidentified fraction of a batch of this chemistry
  [1], so ligand-and-metal material is the nearest defensible stand-in. The reagent feeds therefore
  scale on 850.0 + 18.0 = **868.0 kg of mancozeb-equivalent solids**, a factor of 0.868, not on the
  850.0 kg of assayed mancozeb.
- **T-3 ASSUMED** the HMTA (20.0 kg) and the lumped diluent and dispersant (102.0 kg) are fed as
  received, added after the dryer, and pass through unchanged. Their identity stays open (**O-2**);
  their mass does not, because the specification permits no other added agent [1] and the output
  column fixes the total by difference.
- **T-4 ASSUMED** the 10.0 kg of water in the product is process water retained through drying, so
  it enters here as a 10.0 kg water feed. All other process and wash water is outside this table:
  it enters with the solutions and leaves with the liquors and the dryer vent, and is accounted in
  the liquor section below.

| kg per t technical concentrate | In | Out |
|---|---:|---:|
| Ethylenediamine | 192.42 | |
| Carbon disulfide | 487.48 | |
| Caustic soda, as NaOH | 279.67 | |
| Manganese(II) sulfate, as MnSO4 | 483.42 | |
| Zinc sulfate, as ZnSO4 | 47.55 | |
| Hexamethylenetetramine | 20.00 | |
| Diluent and dispersant, lumped | 102.00 | |
| Process water retained in the product | 10.00 | |
| Technical concentrate (850 mancozeb + 18 unidentified + 20 HMTA + 102 diluent + 10 water) | | 1000.00 |
| Sodium sulfate | | 496.58 |
| Water of reaction | | 125.97 |
| **Total** | **1622.54** | **1622.55** |

The 0.01 kg residual is the rounding of the individual rows, 0.0006 % of the throughput. As
hydrates the salt demand is **541.10 kg MnSO4·H2O** and **84.69 kg ZnSO4·7H2O** per technical
tonne; feeding the hydrates rather than the anhydrous salts adds 57.68 and 37.14 kg of water to
both sides of the table, which leaves with the liquors.

**The contained-mancozeb table above remains the balance of record**, because it rests on
stoichiometry alone. This one rests on T-1 to T-4 as well, and T-2 is the assumption that moves
the reagent rows: on 850.0 kg rather than 868.0 the same rows would read EDA 188.43, CS2 477.37,
NaOH 273.87, MnSO4 473.40 and ZnSO4 46.56, about 2.1 % lower, and the input column would then fall
18.0 kg short of the output column. Which of the two is right is open point **O-2**, and the
difference it makes is now a number rather than a hole.

### Reagent excesses the sources actually use

- **Carbon disulfide 2.2 mol per mol of EDA**, a 10 % excess, in the continuous route's nabam feed
  (300 g EDA = 5 mol, 836 g CS2 = 11 mol, 1600 g of 25 % caustic = 10 mol NaOH, to 3000 mL) [5].
  That raises the CS2 demand to 561.62 × 1.10 = **617.78 kg/t** of contained mancozeb. The Indian
  patent says any excess CS2 is recovered before the metal is added, and puts recovery of 15 % of
  the charge at a cost saving of Rs 4/kg [4].
- **Caustic exactly 2.0 mol per mol of EDA** in the same recipe [5], which leaves nothing for the
  0.184 mol that R3 needs; whether R3's alkali is a separate addition or comes from residual
  caustic in the cake is open.
- **Manganese 1.00 mol per mol of nabam** in the continuous route (845 g MnSO4·H2O = 5.00 mol
  against 5 mol of nabam, made up to 3000 mL, so 1.67 mol/L) [5], and **about 1.10 mol** in the
  batch example (723.2 g of 23 % MnSO4 = 166.3 g against 1115 g of 23 % nabam = 256.5 g, which is
  1.0007 mol of nabam at 256.326 g/mol) [8]. Take 1.0 to 1.1 as the band.
- **Zinc.** The continuous route offers 500 mL of zinc sulfate at 0.294 g/mL, so 147 g per 5 mol
  of nabam, which is 29.4 g of salt per mol [5]. Read as the heptahydrate that is
  29.4/287.541 = **0.102 mol Zn per mol**, an 11 % excess over the y = 0.092 the specification
  fixes, and it matches the patent's own claimed mancozeb-to-zinc-salt mass ratio of 1:0.1 to
  1:0.3 [5]. Read as the anhydrous salt it would be 0.182 mol, nearly double what the product can
  hold. The heptahydrate reading is the self-consistent one, and this brief adopts it; the patent
  does not state the basis, so it is open point **O-3**.

### Yield

Two sourced yields, neither from a plant:

| Product | Yield | Basis | Source |
|---|---:|---|---|
| Mancozeb, technical | 80 %, at 85 % a.i. purity | laboratory, 2–8 h at 20–80 °C | [4] |
| Zineb, from the ammonia route | 83.5 % | on ethylenediamine | [7], example 2 |
| EBDC salts generally, ammonia route | 83–85 % | on ethylenediamine | [7] |
| EBDC salts, sodium route (as that patent describes the prior art) | 70–75 %, with sulfur impurities to 6 % | on ethylenediamine | [7] |

That last row matters: the patent that promotes the ammonia route claims the **caustic route this
brief selects is the lower-yielding one**. It is a 1958 claim by an interested party against the
route every later source uses, so it is not decisive, but a brief that goes further should test
it. At 80 % yield on the EBDC-forming reagents, R1's demand rises to 277.10 kg EDA,
702.02 kg CS2 and 368.84 kg NaOH per tonne of contained mancozeb (R1's 2.000 mol of caustic
at 295.07/0.80; R3's 0.184 mol, 27.14 kg, is not a yield-bearing step and does not scale).

## The liquors, the gases and the solids

### Four different liquid streams, not one

The sources give two volumes and one mixing ratio; four distinct streams come out of them, and
they must not be added together or confused. One feed volume, the precipitation filtrate, the cake
wash and the zinc-treatment liquor:

| Stream | Volume per t contained mancozeb | What is dissolved in it | Derivation |
|---|---:|---|---|
| Combined **feed to the precipitation** (nabam solution plus manganese solution) | 4.43 m3 | — | the continuous route mixes equal volumes, 3000 mL against 3000 mL per 5 mol, so 1.2 L/mol [5] |
| **Precipitation liquor phase**, filtrate and cake moisture together, before any wash | ≈4.43 m3, less the volume the precipitated solid vacates | **523.90 kg Na2SO4**, so **about 118 g/L** | R2 makes 1.000 mol of Na2SO4 per mol of product; the concentration is a property of the phase, not of either part of it |
| **Precipitation filtrate**, the part of that phase that leaves the filter | 4.43 m3 less the cake moisture, which is **not sourced** | 118 g/L, but **less than 523.90 kg**: the moisture the cake retains holds the rest | the split follows the cake moisture (**O-6**) and nothing else, because both parts are the same liquor |
| **Wash filtrate**, from washing the maneb cake | not quantified in any source | the part of the retained sodium sulfate that the wash displaces, diluted to whatever the wash ratio gives | [5, 8] describe washing without amounts |
| **Zinc-treatment liquor**, from the reslurry of the washed cake | 0.369 m3 of zinc solution, plus the moisture the washed cake carries in | 48.20 kg Na2SO4 from R3 **if R3's alkali is dosed here** (see the caustic note above), plus the part of the retained sodium sulfate the wash did **not** displace. Also **5.95 kg of unreacted ZnSO4, 2.41 kg as Zn**, at the 0.102 mol/mol read. Undiluted, that is 131 g/L Na2SO4 and 6.5 g Zn/L; the mixed concentrations are lower and are not sourced (see below) | the zinc step uses 500 mL per 5 mol, so 0.1 L/mol [5]; the zinc excess is 0.102 − 0.092 = 0.010 mol per mol of product |

Three corrections to how these are read. First, the 4.43 m3 is a **feed volume**: the liquor phase
it becomes is smaller by the volume the solid vacates, and the filtrate is smaller again by the
cake moisture. Second, the 523.90 kg of sodium sulfate is in the **liquor phase, not in the
filtrate**, and it divides **exactly once**, into three shares and no more: what leaves with the
precipitation filtrate, what the wash displaces out of the retained cake moisture and sends to the
wash filtrate, and what is still in the washed cake's moisture and so is carried **forward into
the zinc step**. The filtrate's share cannot be stated until the cake moisture is, and the split
of the retained share between the wash filtrate and the zinc step cannot be stated until the wash
efficiency is; the 118 g/L concentration holds across the filtrate and the unwashed retained
moisture, because they are the same liquid. Third, **131 g/L Na2SO4 and 6.5 g Zn/L are nominal
undiluted estimates** for the zinc liquor: they are R3's own 48.20 kg of sodium sulfate and
2.41 kg of excess zinc in the 0.369 m3 of zinc solution alone, with no carried-in moisture and no
volume change on reslurry. The moisture the washed cake carries in adds volume and dilutes both,
and because that moisture is wash liquor rather than precipitation liquor, **how far below the
nominal figures the mixed liquor lands depends on the cake moisture and the wash efficiency and is
left open here** (**O-6**); no lower bound is asserted, and 118 g/L in particular is not one,
because a well-washed cake carries liquor far weaker than that.

For scale only, and on two stated assumptions a later brief should replace with measurements:
**W-1 ASSUMED** the cake retains 0.5 L of liquor per kg of dry solids, on 978.50 kg of maneb per
tonne of contained mancozeb, so 0.489 m3 of retained moisture after each filtration; **W-2
ASSUMED** the wash displaces 95 % of the sodium sulfate dissolved in that retained moisture. The
523.90 kg then divides as 466.0 kg in 3.94 m3 of precipitation filtrate (118 g/L), 55.0 kg to the
wash filtrate, and 2.9 kg carried into the zinc step — 523.9 kg in total, counted once. The zinc
liquor would then be 0.858 m3 carrying 51.1 kg of sodium sulfate (**60 g/L**, against the 131 g/L
nominal) and 2.41 kg of zinc (**2.8 g Zn/L**, against 6.5 g/L nominal). Neither W-1 nor W-2 is
sourced, and the figures move roughly in proportion to them, so they illustrate the size of the
dilution rather than fix it.

The zinc liquor is the stream that carries the excess zinc, so its question is discharge consent on
2.41 kg of zinc per tonne, not volume. The liquors must not be added together, and none may be
credited with the full 572.10 kg of sodium sulfate of the contained-mancozeb balance: that figure
is 523.90 kg from R2, which divides over the three shares above, plus 48.20 kg from R3 in the zinc
liquor. Sodium sulfate's solubility swings sharply with temperature, so whether either liquor is
near saturation, and whether a cold filtrate would deposit the decahydrate in the lines, needs a
sourced solubility curve this brief does not have (**O-4**). The Indian patent says the sodium
sulfate by-product could be recovered and used, without saying how [4]; `viscose-staple-1` is the
library's precedent for a sodium sulfate drain from a CS2 process.

### Carbon disulfide and hydrogen sulfide

Dithiocarbamates revert to the amine and CS2 in acid [3], and Lopatecki and Newton (1952), as
cited by the US EPA, found that **nabam decomposed at pH 5.0 into approximately equimolar amounts
of carbon disulfide and hydrogen sulfide**, with the rate rising as the pH falls [9]. The reactor
and the precipitation must therefore stay alkaline, and the vents must assume both gases. The EPA
documents cite this in a toxicological argument about metabolism in the gut, not about a reactor,
so it establishes the pathway and the equimolar split but not a plant rate.

Bounds follow from the yield, and there are **two different ones, which must not be combined**.
At 80 % yield the ligand fed is 1/0.80 of the ligand in the product, so the **loss is 0.25 mol per
mol of product, not 0.20** — the loss is a quarter of the product, being a fifth of the feed:

- lost ligand = 0.25 × 3.68849 = **0.92212 kmol** per tonne of contained mancozeb
- sulfur in it = 4 × 0.92212 = **3.68849 kmol S**, the ligand C4H6N2S4 carrying four

**Scenario A, the CS2-only upper bound.** Every lost unit releases both dithiocarbamate groups as
CS2 and nothing as H2S:

- CS2 = 2 × 0.92212 × 76.131 = **140.40 kg/t**, H2S = **0**
- sulfur check: 2 × 1.84424 = 3.68849 kmol S, all of it in the CS2

This is the largest CS2 the lost ligand can give, and it is the figure to size a CS2 recovery
against. It is **not** the equimolar case of source [9]: it has no sulfur left over for any H2S at
all, so pairing it with an equimolar H2S rate would count the same sulfur twice.

**Scenario B, the sulfur-balanced equimolar split.** Lopatecki and Newton found approximately
equimolar CS2 and H2S [9]. With n mol of each per lost ligand, sulfur closes at 2n + n = 4, so
n = 4/3 = 1.3333, not 2:

- CS2 = 1.3333 × 0.92212 × 76.131 = **93.60 kg/t**
- H2S = 1.3333 × 0.92212 × 34.076 = **41.90 kg/t**, equal to the CS2 in moles, 1.22949 kmol each
- sulfur check: 2 × 1.22949 + 1.22949 = 3.68849 kmol S, closed

So the equimolar reading gives two thirds of scenario A's CS2 and buys 41.90 kg/t of H2S to
scrub in exchange. Both are bounds and neither is an estimate, because both charge the **whole** yield loss to
decomposition; ETU, oligomer that never precipitates, and dissolved species take a share that no
source read here splits out, and the true CS2 and H2S rates are below both. Each is also far too
large to vent: a real design needs a measured split between recovered CS2, scrubbed H2S, ETU and
dissolved loss (**O-5**).

### Drying, stability and the stabiliser

**Drying is where the brief and the sources conflict.** The continuous route dries at 120 °C to
constant weight [5]. The FAO evaluation reports that mancozeb does not melt under the test
conditions and that decomposition occurs over **169.8 to 216.1 °C** [1], so 120 °C is below
decomposition. But ETU forms well below that: formulations went from 0.02–2 % to as much as 14.5 %
ETU after 39 days at only 49 °C with humidity, and mancozeb converts to ETU almost instantly in
boiling water [3]. Holding a wet cake at 120 °C is hard to reconcile with ETU control. Either the
cake is nearly dry before it sees 120 °C, or the residence time is very short, or the laboratory
condition does not transfer. A brief that goes further must settle the dryer type, the product
temperature and the residence time together (**O-6**), and `thiamine-1` is the precedent for
keeping CS2 steps on tempered hot water rather than steam.

**The stabiliser is now a specification requirement, not an option.** The current evaluation states
that technical mancozeb contains HMTA at 20 g/kg to prevent the formation of ETU, and that it is
the presence of this stabiliser and a dispersant that makes the material a technical concentrate
(TK) rather than a technical material (TC) [1]. The evaluation also records a tension worth
carrying forward: under GHS the maximum for HMTA would be 10 g/kg, and the meeting judged the
higher 20 g/kg not justified on that basis alone, but accepted it because that level is needed to
prevent significant ETU formation [1]. A design therefore has a stabiliser dose it cannot simply
reduce.

The current specification sets **no ETU limit at all** and lists no relevant impurity below
1 g/kg [1]. The 0.5 %-of-mancozeb ETU limit at manufacture comes from the **withdrawn** 1980
specification [2], and the reported plant average of 0.07 % over 76 lots from six sites comes from
work summarised in EHC 78 [3]. Both are useful targets and neither is in force; a design should
state which it is holding to.

The earlier patent line behind HMTA treats nabam with formaldehyde before precipitation and washes
the cake with a zinc salt: formaldehyde 0.05–5.0 wt% and soluble zinc 0.05–5.0 wt% as Zn,
preferably 0.1–2.5 wt% of each, with the explicit finding that **zinc alone can raise ETU in
storage, formaldehyde alone lowers it, and the two together give the lowest** [8]. A worked example
added 40.6 g of 37 % formaldehyde (15.0 g CH2O, 0.50 mol) to 1115 g of 23 % nabam (1.00 mol), held
30 min, and reported 1–2 ppm ETU after a day and 1 ppm after 20 days [8]. That is 0.5 mol of
formaldehyde per mol of nabam, or 55.4 kg CH2O per tonne of contained mancozeb, and the example is
an aqueous flowable formulation rather than a technical powder, so its zinc assay of 1.1 % total is
on the suspension and must not be compared with the product's 2.22 %. Whether a modern technical
concentrate uses formaldehyde in the reactor as well as HMTA in the product is open point **O-7**.
Formaldehyde would come from `formaldehyde-1` at 50 wt%; HMTA is a library gap.

## Physical property data available

Measured values for mancozeb, from the FAO evaluation's property table [1]. They are determined on
material of 86.30 % purity by OECD, EPA and CIPAC methods, which the evaluation names.

| Property | Value | Note |
|---|---|---|
| Appearance | yellowish powder | from the specification's description |
| Melting point | does not melt under the test conditions | |
| Decomposition | 169.8 to 216.1 °C | |
| Solubility in water | 0.017 g/L in unbuffered water at pH 6.8 and 20 °C | |
| Solubility in acetone | 0.008 g/L at 20 °C | |
| Solubility in methanol | 0.030 g/L at 20 °C | |
| Solubility in n-heptane | below 0.001 g/L at 20 °C | |
| Vapour pressure | estimated 5.49 × 10⁻² Pa at 20 °C for the monomer, 4.12 × 10⁻⁴ Pa for the dimer | estimated, not measured |
| log Pow | 1.75 | |

The evaluation adds the warning that matters most for a property model: **some physico-chemical
properties of mancozeb cannot easily be determined, because the compound dissociates on dissolution
in water, so standard methods such as those for hydrolysis do not apply** [1]. Any hydrolysis
half-life quoted for mancozeb should therefore be treated as method-dependent, and none is adopted
here. The same reason explains why the assay itself needs EDTA to solubilise the polymer before
HPLC [1]. Water content must be determined by oven method MT 30.2 rather than Karl Fischer,
because mancozeb reacts with the Karl Fischer reagent and gives erroneous results [1] — a detail
that also bears on any moisture measurement on the dryer.

No equivalent openly reusable property data was found for maneb, zineb, nabam or propineb, and
none is asserted here (**O-8**). What the route depends on, though, is sourced: nabam is made and
handled as a concentrated aqueous solution at 0.427 g/mL [5], while the metal complexes used as
fungicides are insoluble in water [3] and mancozeb's own solubility is 0.017 g/L [1]. That contrast
of better than four orders of magnitude is the separation, and it is why the route is a
precipitation. It also bounds the dissolved product loss: 0.017 g/L across the 4.43 m3 of
precipitation feed is about 75 g per tonne of contained mancozeb, which is negligible, so the
yield loss is chemistry and not solubility.

Molar masses used on this page are our own sums of the CIAAW abridged standard atomic weights [11]:
ligand C4H6N2S4 210.346, nabam 256.326, maneb 265.284, MnSO4 150.994, MnSO4·H2O 169.009, ZnSO4
161.436, ZnSO4·7H2O 287.541, Na2SO4 142.036, EDA 60.100, CS2 76.131, NaOH 39.997, H2O 18.015,
H2S 34.076, and ETU C3H6N2S 102.155, which agrees with the 102.17 reported for ETU in EHC 78 [3].

Particle size is a property the technical specification does not set. The continuous route reports
1–2 µm at 30 °C and 250 mL/min per feed, falling to 400–500 nm at 40 °C and 700 mL/min [5]; the
milling step is what a batch route needs to reach the same place.

## Regulatory status, recorded as fact

Mancozeb's EU approval as an active substance **was not renewed**. Commission Implementing
Regulation (EU) 2020/2087 of 14 December 2020 states in Article 1 that the approval is not
renewed, required Member States to withdraw authorisations by 4 July 2021 (Article 3) and set
4 January 2022 as the latest end of any grace period (Article 4); recital 3 records that the
approval expired on 31 January 2021 [10]. Recital 12 records the grounds: classification as toxic
for reproduction category 1B, the endocrine-disruptor criteria met for humans and most likely for
non-target organisms, and non-dietary exposure above reference values for the representative uses
[10]. Recital 20 notes that a fresh application is not precluded [10]. The regulation does not
mention ETU [10]. The EU approval status of maneb, zineb, nabam, propineb and metiram was **not
verified for this brief** and no claim is made about it (**O-13**).

**This brief does not decide the library's position.** It records the status so that a later
decision — whether to model the process at all, and if so for which geography — is made in the
open. The EU is not the only market: the FAO specification is current and was adopted in December
2020 on data from a manufacturer, which also records that mancozeb is not under patent and that
the formulations are registered and sold in the USA, Canada, Mexico, Brazil, India, China,
Australia, South Africa and the European Union [1], and the Indian patent reports 4128 t of
production against 4000 t of installed capacity in 1994–95 at one national scale [4].

## Library precedents, read only

| Entry | What carries over | What does not |
|---|---|---|
| `viscose-staple-1` | CS2 with caustic in water, H2S routed to treatment, a sodium sulfate drain, zinc controlled in the drains, and a lumped CS2 + 2 H2O → CO2 + 2 H2S side pathway with CS2 recovery | cellulose xanthation, spinning and acid recovery; its CS2 recovery rate is its own assumption |
| `thiamine-1` | a dithiocarbamate made from CS2 and an amine, with the CS2 steps on tempered hot water at 353 K rather than steam because CS2 auto-ignites near 90–100 °C, and the filtration of a sticky dithiocarbamate named as a scale-up risk | the thiazole chemistry, the organic solvents and the batch recipe |
| `manganese-sulfate` brief (#1629) | the manganese feed grade and its contaminant limits | its ore, kiln and crystalliser |
| `ethyleneamines-1`, `carbon-disulfide-1`, `chlor-alkali-1`, `formaldehyde-1` | the four feed specifications | nothing of their process |

`viscose-staple-1` is the closest precedent overall: a CS2-and-caustic aqueous process whose
effluent carries both sodium sulfate and zinc, which is this process's effluent too.

## Open points

1. **O-1** The charge balance of the product. The published formula and molecular mass are the
   plain sum of maneb and 0.092 zinc, which leaves about 0.09 mol of cation charge per unit
   uncompensated; the deprotonation reading the balance uses accounts for it at a cost of 0.07 % in
   molar mass, but is not stated by any source.
2. **O-2** The identity and origin of the diluent and dispersant that make up about 102 kg of each
   technical tonne, and of the 11–18 g/kg the manufacturer's own batch analysis could not identify.
   The technical tonne is closed above on assumptions T-1 to T-4 instead; T-2, which charges the
   unidentified material the same reagent demand per kilogram as mancozeb, moves every reagent row
   by 2.1 % and is the one to settle first.
3. **O-3** Whether the zinc salt in the continuous route's examples is the anhydrous salt or the
   heptahydrate, which changes the zinc excess by a factor of about two.
4. **O-4** The solubility of sodium sulfate over the liquors' temperature range, and whether either
   liquor must be kept warm; also whether the sodium sulfate is recovered or discharged, and where
   the excess zinc in the zinc-treatment liquor goes.
5. **O-5** The measured split of the yield loss between recovered CS2, scrubbed H2S, ETU and
   dissolved species, and the resulting vent load. Both figures above are bounds that charge the
   whole loss to decomposition: 140.40 kg/t CS2 with no H2S if the loss goes to CS2 alone, or
   93.60 kg/t CS2 with 41.90 kg/t H2S on the sulfur-balanced equimolar split of [9]. They are
   alternatives, not a pair.
6. **O-6** Dryer type, product temperature, residence time and the moisture at which the cake enters,
   reconciled against an ETU target; and the cake moisture itself, without which neither the
   precipitation filtrate volume nor its share of the 523.90 kg of sodium sulfate can be stated.
   With it, the **wash efficiency**, which decides how the retained share divides between the wash
   filtrate and the sodium sulfate carried forward into the zinc step, and hence the zinc liquor's
   mixed concentrations below its nominal 131 g/L Na2SO4 and 6.5 g Zn/L. Assumptions W-1 and W-2
   stand in for both above.
7. **O-7** Whether a modern technical concentrate uses formaldehyde in the reactor as well as the
   20 g/kg of HMTA in the product, and the ETU measured before and after.
8. **O-8** Openly reusable property data for maneb, zineb, nabam and propineb; only mancozeb's are
   sourced here.
9. **O-9** pH and pressure for every process step; no source read here states either for the
   reactions.
10. **O-10** The conflict over yield between the caustic route and the ammonia route [7], tested on
    the same basis.
11. **O-11** Capacity, site and operating hours; the ASSUMED 10 kt/a has no benchmark behind it.
12. **O-12** Property model. The components are ionic and the product is an insoluble polymer that
    dissociates on dissolution [1], so this is a precipitation problem, not a VLE one: an
    electrolyte activity model for the Na–Mn–Zn–SO4–EBDC–water system plus a nucleation and growth
    basis for the precipitate. No parameters for the EBDC ion were looked up, and no solubility
    product for maneb or mancozeb was found.
13. **O-13** The EU approval status of the other family members, which this brief does not claim.
14. **O-14** Materials of construction, dust containment at the dryer and packing (EBDCs are skin
    sensitisers and the dust is an irritant [3]), and the occupational limits, which must come from
    the site's regulator.
15. **O-15** Whether the library wants this process at all, given the EU status [10], and if so for
    which geography.

## Next deliverable

A **block flow diagram with a stream register** for the technical concentrate on 1 t of product,
closing the precipitation filtrate, the cake wash and the zinc liquor as three separate streams
that divide R2's sodium sulfate exactly once (W-1 and W-2 above, or measured values in their
place),
with the contained-mancozeb balance above as the backbone, the technical-tonne closure and its
assumptions T-1 to T-4 as the product end, and the sourced excesses (CS2 1.10, Mn 1.0–1.1,
Zn 1.11) as specified inputs rather than predictions. The two vent scenarios should be carried as
two cases, not merged. Points O-2, O-5 and O-6 should have a
sourced or owner-given basis before anything is called a balanced PFD, and O-15 should be answered
before either. Nothing here authorises a process folder, a coverage entry or 3D work.

## Sources

All read on 2026-12-27. Every number on this page is restated or recalculated from these sources
in our own form; no text, table or figure is reproduced. The reuse column records what each source
permits, because the library publishes everything it holds.

| ID | Source | What was read | Reuse |
|---|---|---|---|
| 1 | [FAO specifications and evaluations for agricultural pesticides: mancozeb, 2021 (FAO document cb2801en)](https://www.fao.org/3/cb2801en/cb2801en.pdf), listed on the [FAO new specifications list](https://www.fao.org/agriculture/crops/thematic-sitemap/theme/pests/jmps/ps-new/en/) | MANCOZEB INFORMATION (p. 3 of 39: formula, x:y, relative molecular mass, CAS, CIPAC number); MANCOZEB TECHNICAL CONCENTRATE, specification 34/TK of December 2020 (p. 4 of 39: description, declared content and tolerance, HMTA and water maxima, notes 1 to 3); MANCOZEB WETTABLE POWDER 34/WP (p. 6 of 39: pH of a 1 % dilution); FAO/WHO evaluation report 34/2020 (pp. 10–13 of 39: withdrawal of the 1980 specifications, the TK-versus-TC reasoning, the 865 g/kg declaration, the HMTA and GHS discussion, the assay methods, the dissociation warning); supporting information Table 1 (p. 17 of 39: physico-chemical properties) and Table 2 (p. 18 of 39: mass balances 98.2–98.9 %, unknowns 1.1–1.8 %, relevant impurities). The document gives the number of batches behind those balances as five on p. 11 and as seven in Table 2, so the batch count is not quoted here | openly downloadable from FAO; the file carries no licence statement, so facts and figures are used here in our own words with the citation and nothing is reproduced |
| 2 | [FAO tentative specifications for plant protection products: mancozeb, AGP:CP/85, Rome 1980](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Old_specs/Mancozeb.pdf) | cover page; MANCOZEB TECHNICAL 34/1/ts/9, clauses .2.2 to .3.1 with notes 2 to 5 (pp. 7–8: the 85 % minimum, the Mn and Zn minima, the 1.78 CS2 factor, the 0.5 % ETU statement); the dusts specification 34/2/ts/9 (pp. 9–11: the 2.5 % zinc figure and the 54 °C heat-stability test). **Withdrawn**: source 1 records that the 1980 specifications were recommended for withdrawal | as source 1 |
| 3 | [IPCS Environmental Health Criteria 78, *Dithiocarbamate pesticides, ethylenethiourea and propylenethiourea: a general introduction*, WHO 1988](https://www.inchem.org/documents/ehc/ehc/ehc78.htm) | Part A §1.1–1.3, §2.1–2.2 (the diamine + CS2 + NaOH scheme, polymerisation, ETU during manufacture, the 0.07 % average over 76 lots, insolubility of the metal complexes), §1.7–1.8 (sensitisation and dust); Part B §3 and §5.1 (ETU growth at 49 °C and 80 % RH, the maneb > zineb > mancozeb order, boiling water), Table 8 (ETU identity) | WHO/IPCS, free to read; facts restated in our own words, nothing reproduced |
| 4 | [Indian patent 226219, improved process for the preparation of mancozeb](https://allindianpatents.com/patents/226219-improved-process-for-the-preparation-of-mancozeb) | claims 1 to 5 (nabam at 20–50 °C for 2–8 h, the metal step at 20–80 °C), the 80 % yield at 85 % a.i., CS2 recovery, the sodium sulfate by-product note, the 1994–95 production and capacity figures | published patent disclosure; facts cited, no text reproduced |
| 5 | [CN 111333557 A, continuous-flow synthesis of mancozeb](https://patents.google.com/patent/CN111333557A/en) | the nabam recipe (5 mol EDA, 11 mol CS2, 10 mol NaOH at 25 %, 40 °C, to 3000 mL at 0.427 g/mL), the manganese feed (845 g MnSO4·H2O to 3000 mL), the zinc reslurry (500 mL at 0.294 g/mL), claims 2 and 4 to 8, examples 1 to 5 (temperature, flow, particle size), the work-up and the 120 °C drying | as source 4 |
| 6 | *(withdrawn)* The Pesticide Properties Database of the University of Hertfordshire was consulted in drafting and its values have been **removed**. Its [terms and conditions of use](https://sitem.herts.ac.uk/aeru/ppdb/en/docs/Conditions_of_use.pdf) (version May 2025) state that data "may not be copied, reproduced, republished, posted, broadcast or transmitted in any way" without written permission and a licence in place, and that duplicating the data in an article or repository "would be a breach of copyright". That is incompatible with publishing this library, so no PPDB figure appears above | — | reproduction prohibited; linked, not used |
| 7 | [US 2,855,418 A, heavy metal ethylene-bis-dithiocarbamates](https://patents.google.com/patent/US2855418A/en) | the ammonia route; example 1 (1700 g water, 130 g of 29 % ammonia, 95.5 g ethylenediamine, 160 g CS2, below 45 °C, 2 h), example 2 (zineb, 83.5 % on EDA), example 3 (maneb), and the 83–85 % against 70–75 % comparison with the sodium route | as source 4 |
| 8 | [US 4,344,890 A, aqueous fungicidal formulations and their preparation](https://patents.google.com/patent/US4344890A/en) | claim 1 and the description (formaldehyde and soluble zinc each 0.05–5.0 wt%, the zinc-alone finding, the dihydrate preference); example 1 quantities and its 1–2 ppm ETU; examples 2, 3 and 8 ETU figures | as source 4 |
| 9 | US EPA, *Determination of whether dithiocarbamate pesticides share a common mechanism of toxicity*, memorandum of 19 December 2001 ([dithiocarb.pdf](https://archive.epa.gov/pesticides/reregistration/web/pdf/dithiocarb.pdf), p. 23 of the file) and the [executive summary for the FIFRA Scientific Advisory Panel meeting of 7 September 2001](https://archive.epa.gov/scipoly/sap/meetings/web/pdf/dithiofinal_aug17.pdf) | the finding of Lopatecki and Newton (1952), as both documents cite it, that nabam decomposes at pH 5.0 into approximately equimolar amounts of carbon disulfide and hydrogen sulfide, with the rate rising as the pH falls. The primary 1952 paper was not read | work of the US government, public domain |
| 10 | [Commission Implementing Regulation (EU) 2020/2087 of 14 December 2020 concerning the non-renewal of the approval of the active substance mancozeb, OJ L 423, 15.12.2020, pp. 50–52](https://eur-lex.europa.eu/eli/reg_impl/2020/2087/oj) | recitals 3, 12 and 20; Articles 1 to 5 | EU reuse policy, Commission Decision 2011/833/EU |
| 11 | [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | entries H, C, N, O, Na, S, Mn and Zn, used for every molar mass summed on this page | values used, sums are our own |
| Index | [Fungicides, Agricultural, 2. Individual Fungicides, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.o12_o06), original edition, §5.1 pp. 164–166 and §5.2 pp. 166–168; and [Zinc Compounds](https://doi.org/10.1002/14356007.a28_537.pub2), pub2, §1.2 and §2 pp. 2–4 | indexed through issue #1546 only; not read for this brief and no number taken from either | licensed encyclopedia; pointer only |

The EFSA conclusion on mancozeb and the EU renewal assessment report were sought and could not be
retrieved; the manufacturing process and the full batch-analysis data behind source 1 are held by
FAO as commercially confidential information and are not available [1]. Patent examples report what
the applicant claims, at laboratory scale, and are not a licence to operate; patent status was not
checked beyond source 1's statement that mancozeb is not under patent. Issue review and Project
acceptance remain pending, calculation maturity is not assessed, and nothing on this page
authorises plant design or 3D work.
