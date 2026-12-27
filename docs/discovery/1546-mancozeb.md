# Mancozeb and the ethylenebis(dithiocarbamate) fungicides · defined brief for #1546

**Recommendation: take technical mancozeb as the reference product, made in water by reacting
ethylenediamine with carbon disulfide and caustic soda to disodium ethylenebis(dithiocarbamate)
(nabam), precipitating the polymeric manganese salt with manganese(II) sulfate, then taking up
zinc from a zinc salt, and finishing by filtration, washing, drying and milling.** Mancozeb is
chosen over maneb and zineb because it is the member with a current FAO specification [1, 2] and
the one that forms the least ethylenethiourea (ETU) in storage [3]; nabam, maneb, zineb and
propineb are variants of the same two- or three-step sequence and are recorded as such below.

This is a discovery brief for a P3 research candidate (parents #306 and #174). It reserves no
process ID, claims no maturity or review, and authorises no plant design. The boundary ends at
**technical mancozeb at the plant gate**; wettable powders, dusts and water-dispersible granules
are formulation and stay outside.

Numbers in square brackets point to the source register at the end. **ASSUMED** marks our own
choice. Everything else on this page is calculated here from those sources, and the arithmetic is
shown.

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
- The zinc feed has no library process. The cross-reference recorded on #1546 points at
  zinc sulfate and zinc chloride from acid leaching of zinc-bearing secondary material, and at
  #1169 for primary zinc. Buy the zinc salt in, with a stated grade and hydrate form.
- Hexamethylenetetramine, the stabiliser the current FAO specification permits [2], is also a
  library gap; `glycine-1` already records it as one.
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
with maneb reaching up to 14 % [3]. The zinc step is therefore not decoration: it is what makes
the product storable, and it is the step whose basis the brief most needs. Second, maneb is
described as liable to spontaneous combustion [6], which makes the maneb-only variant the harder
one to dry safely.

## Proposed basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of technical mancozeb at the plant gate | proposed |
| Product grade | FAO tentative specification 34/1/ts/9: minimum declared 85 % mancozeb, tolerance ±3 percentage units; Mn at least 20 % and Zn at least 2.0 % of the mancozeb found; water at most 1.0 % [1] | sourced |
| ETU at manufacture | at most 0.5 % of the mancozeb content [1]; a reported plant average was 0.07 % over 76 lots from six sites [3] | sourced |
| Stabiliser | hexamethylenetetramine, at most 20 g/kg, permitted by the current specification 34/TK [2] | sourced, quantity open |
| Capacity | 10 kt/a of technical product over 8000 h/a, so 1.25 t/h | **ASSUMED**; no plant benchmark found |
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
| In | manganese(II) sulfate monohydrate, zinc sulfate | stoichiometric rates below; the excesses are sourced [5, 7] |
| In | formaldehyde or hexamethylenetetramine as stabiliser | named [2, 7]; quantity open |
| In | process water, wash water, electricity, cooling, drying medium | wash water and utilities not estimated |
| Out | technical mancozeb powder | 85 % minimum, Mn and Zn as above [1] |
| Out | mother liquor, mainly sodium sulfate (quantified below) | treatment and any sodium sulfate recovery open |
| Out | vent gas: carbon disulfide, hydrogen sulfide | named and bounded below; no measured rate found |
| Out | dryer exhaust with product dust, ETU | dust containment needed [3]; no rate found |

Inside the boundary are CS2 and caustic make-up, the nabam reactor, the precipitation, the zinc
step, filtration and washing, the dryer, milling and packing, plus the vent system. Outside are
the manufacture of the feeds, formulation, and effluent treatment beyond the battery limit.

## The reference product: what the formula has to mean

Mancozeb is a polymer, not a molecule, and both the specification and the databases describe it
by its metal content rather than by a structure. The published formula is
(C4H6MnN2S4)x(Zn)y with a molar mass of 271.3 g/mol [6]; the FAO cover page describes it as a
complex of zinc and maneb containing 20 % Mn and 2.5 % Zn [1].

Working from our own sums of the CIAAW abridged standard atomic weights [11], the ethylenebis-
(dithiocarbamate) ligand C4H6N2S4 is 210.346 g/mol and maneb is 265.284 g/mol, so pure maneb
holds 54.938/265.284 = **20.71 % Mn**. The 20 % minimum therefore demands a nearly stoichiometric
manganese polymer: there is almost no room for a manganese-poor product.

Choosing the zinc index **y = 0.092** per manganese reproduces the published molar mass:

- 265.284 − 2 × 0.092 × 1.0080 + 0.092 × 65.38 = **271.11 g/mol**
- Mn = 54.938/271.11 = **20.26 %**, Zn = 0.092 × 65.38/271.11 = **2.22 %**

Both clear the technical minima of 20 % and 2.0 % [1]. Two independent checks agree. The CIPAC
conversion the specification uses for the assay, 1.00 % carbon disulfide = 1.78 % mancozeb [1],
implies 1.78 × 2 × 76.131 = **271.03 g/mol**, and the database value is 271.3 [6]. The three
figures agree to 0.1 %, so **y = 0.092 and M = 271.11 g/mol is the basis of this brief**.

Two caveats go with it, and both are real.

1. **The nominal 2.5 % Zn does not fit the same formula.** Solving for 2.5 % zinc gives y = 0.104
   and M = 271.87 g/mol, with Mn falling to 20.21 %. The 20 % Mn and 2.5 % Zn on the FAO cover
   page therefore cannot both be exact for this formula; the technical specification's own minima
   (20 % and 2.0 %) are the consistent pair. A design should treat zinc between y = 0.092 and
   y = 0.104 as the band to meet, not a point.
2. **The composition is not charge-balanced as written.** One divalent ligand carries 2 charges,
   but 1.092 divalent metal ions carry 2.184. Either the solid holds about 0.09 mol of an extra
   anion per unit, which neither the published formula nor the molar mass counts, or zinc binds by
   displacing the two N–H protons of the ligand. This brief adopts the deprotonation convention
   above, because it reproduces the published molar mass; the convention is written into the third
   reaction and is flagged as open point **O-1**.

## Route and reactions

### The three steps

```
R1  C2H8N2 + 2 CS2 + 2 NaOH  ->  Na2C4H6N2S4 + 2 H2O            nabam, in water
R2  Na2C4H6N2S4 + MnSO4      ->  C4H6MnN2S4 (s) + Na2SO4         maneb, precipitated
R3  C4H6MnN2S4 + 0.092 ZnSO4 + 0.184 NaOH
                             ->  mancozeb + 0.092 Na2SO4 + 0.184 H2O
```

R1 and R2 are each exactly balanced (R1: 60.100 + 152.262 + 79.994 = 256.326 + 36.030 = 292.356;
R2: 256.326 + 150.994 = 265.284 + 142.036 = 407.320). R3 carries the convention of open point O-1:
the zinc salt's sulfate leaves with sodium, and the alkali removes the two protons the zinc
displaces. The patent evidence puts the zinc step **after** filtration, as a wash or a reslurry of
the maneb cake rather than a second reactor [5, 7].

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

No source read for this brief states a pressure or a pH for any step. Both are open.

### Stoichiometric balance per tonne of contained mancozeb

At M = 271.11 g/mol, one tonne of contained mancozeb is 1000/271.11 = **3.68849 kmol**. Ideal
reagent demand, with no excess and no loss:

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

The balance closes exactly at this precision; the residual is below 0.01 kg, so under 0.001 %,
which is rounding. As hydrates the salt demand is **623.39 kg MnSO4·H2O** and
**97.57 kg ZnSO4·7H2O** per tonne of contained mancozeb.

Per tonne of **technical product at the 85 % minimum** [1], multiply by 0.850: EDA 188.43,
CS2 477.37, NaOH 273.87, MnSO4 473.40 (529.88 as the monohydrate), ZnSO4 46.56 (82.94 as the
heptahydrate), against 850.00 kg of mancozeb, 486.28 kg of sodium sulfate and 123.35 kg of water
of reaction. **The remaining 150 kg of the technical tonne is not described by this balance.** At
most 10 kg is water and at most 20 kg is the stabiliser [1, 2], and at most 4.25 kg is ETU at the
0.5 % limit [1]; the rest — occluded salts, excess metal, oligomer of the wrong chain length,
sulfur species — has no sourced composition. This is open point **O-2** and is the single largest
hole in the balance.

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
  needs, and it matches the patent's own claimed mancozeb-to-zinc-salt mass ratio of 1:0.1 to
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
702.02 kg CS2 and 368.75 kg NaOH per tonne of contained mancozeb.

## The liquor, the gases and the solids

**Mother liquor.** The continuous route mixes equal volumes, 3000 mL of nabam solution against
3000 mL of manganese solution, per 5 mol [5]: 1.2 L per mol, so **4.43 m3 per tonne of contained
mancozeb** before any wash water. The 572.10 kg of sodium sulfate in it is then about
**129 g/L**. Sodium sulfate's solubility swings sharply with temperature, so whether this liquor
is near saturation, and whether a cold filtrate would deposit the decahydrate in the lines, needs
a sourced solubility curve this brief does not have (**O-4**). The Indian patent says the sodium
sulfate by-product could be recovered and used, without saying how [4]; `viscose-staple-1` is the
library's precedent for a sodium sulfate drain from a CS2 process.

**Carbon disulfide and hydrogen sulfide.** Dithiocarbamates revert to the amine and CS2 in acid
[3], and nabam at pH 5.0 was found to split into roughly equal amounts of carbon disulfide and
hydrogen sulfide, faster as the pH falls [9]. The reactor and the precipitation must therefore
stay alkaline, and the vents must assume both gases. An upper bound: if 20 % of the ligand is lost
(the complement of the 80 % yield) and every lost unit released both of its dithiocarbamate groups
as CS2, that is 0.2 × 3.68849 × 152.262 = **112.3 kg CS2 per tonne of contained mancozeb**, with
hydrogen sulfide of the same order on the equal-split finding. That is a bound, not an estimate,
and it is far too large to vent: a real design needs a measured split between recovered CS2,
scrubbed H2S and dissolved loss (**O-5**).

**Drying is where the brief and the sources conflict.** The continuous route dries at 120 °C to
constant weight [5]. Mancozeb melts at 189 °C and degrades at 210 °C, and maneb degrades at
198 °C [6], so 120 °C is below decomposition. But ETU forms on heating: formulations went from
0.02–2 % to as much as 14.5 % ETU after 39 days at only 49 °C with humidity [3], mancozeb converts
to ETU almost instantly in boiling water [3], and the specification's own heat-stability test runs
at 54 ± 2 °C [1]. Holding a wet cake at 120 °C is hard to reconcile with a 0.5 % ETU limit [1],
let alone with the 0.07 % plants reportedly achieved [3]. Either the cake is nearly dry before it
sees 120 °C, or the residence time is very short, or the laboratory condition does not transfer.
A brief that goes further must settle the dryer type, the product temperature and the residence
time together (**O-6**), and `thiamine-1` is the precedent for keeping CS2 steps on tempered hot
water rather than steam.

**Stabilisation.** The current specification permits hexamethylenetetramine up to 20 g/kg,
explicitly as a stabiliser [2]. The patent line behind it treats nabam with formaldehyde before
precipitation and washes the cake with a zinc salt: formaldehyde 0.05–5.0 wt% and soluble zinc
0.05–5.0 wt% as Zn, preferably 0.1–2.5 wt% of each, with the explicit finding that **zinc alone
can raise ETU in storage, formaldehyde alone lowers it, and the two together give the lowest**
[8]. A worked example added 40.6 g of 37 % formaldehyde (15.0 g CH2O, 0.50 mol) to 1115 g of 23 %
nabam (1.00 mol), held 30 min, and reported 1–2 ppm ETU after a day and 1 ppm after 20 days [8].
That is 0.5 mol of formaldehyde per mol of nabam, which is large — 55.4 kg CH2O per tonne of
contained mancozeb — and the example is an aqueous flowable formulation, not technical powder, so
its zinc assay of 1.1 % total is on the suspension and must not be compared with the
specification's 2.0 % on mancozeb. Whether a technical product needs formaldehyde at all, or only
the 20 g/kg of hexamethylenetetramine, is open point **O-7**. Formaldehyde would come from
`formaldehyde-1` at 50 wt%; hexamethylenetetramine is a library gap.

## Physical property data available

Measured values, all from the same public database [6]. They are enough to start a property model
but not to close one.

| Property | Mancozeb | Maneb | Zineb | Nabam |
|---|---|---|---|---|
| CAS | 8018-01-7 | 12427-38-2 | 12122-67-7 | 142-59-6 |
| Formula | (C4H6MnN2S4)x(Zn)y | C4H6MnN2S4 | C4H6N2S4Zn | C4H6N2Na2S4 |
| Molar mass, g/mol (database) | 271.3 | 265.30 | 275.78 | 256.34 |
| Our sum from [11] | 271.11 | 265.284 | 275.726 | 256.326 |
| Appearance | grey to yellow powder | yellow powder | greyish white powder | colourless crystals |
| Melting / degradation, °C | 189 / 210 | decomposes / 198 | decomposes / 157 | decomposes |
| Density, g/mL | 1.98 | 1.99 | not given | not given |
| Vapour pressure, mPa at 20 °C | 0.056 | 0.014 | 0.008 | 1.26 × 10⁻⁷ |
| Water solubility, mg/L at 20 °C, pH 7 | 6.2 | 178 | 10 | 200 000 |
| Hydrolysis DT50 at pH 7, 20 °C, d | 1.3 | 1.0 | 8.6 | not given |

The solubility column is the separation: nabam is freely soluble and the three metal salts are
not, which is exactly why the route is a precipitation. Mancozeb's 6.2 mg/L also bounds the
dissolved product loss in the 4.43 m3 of liquor at about 27 g per tonne, which is negligible — the
yield loss is chemistry, not solubility.

ETU itself is C3H6N2S at 102.17 g/mol, CAS 96-45-7, a white crystalline solid [3]; our sum from
[11] gives 102.155, which agrees.

Particle size is a product property the specification does not set for the technical material. The
continuous route reports 1–2 µm at 30 °C and 250 mL/min per feed, falling to 400–500 nm at 40 °C
and 700 mL/min [5]; the milling step is what a batch route needs to reach the same place.

## Regulatory status, recorded as fact

Mancozeb's EU approval as an active substance **was not renewed**. Commission Implementing
Regulation (EU) 2020/2087 of 14 December 2020 states in Article 1 that the approval is not
renewed, required Member States to withdraw authorisations by 4 July 2021 (Article 3) and set
4 January 2022 as the latest end of any grace period (Article 4); recital 3 records that the
approval expired on 31 January 2021 [10]. Recital 12 records the grounds: classification as toxic
for reproduction category 1B, the endocrine-disruptor criteria met for humans and most likely for
non-target organisms, and non-dietary exposure above reference values for the representative uses
[10]. Recital 20 notes that a fresh application is not precluded [10]. The regulation does not
mention ETU [10]. The same database row reports mancozeb, maneb, zineb and nabam all as not
approved under Regulation (EC) No 1107/2009, with approval expired [6]; propineb and metiram were
not checked for this brief.

**This brief does not decide the library's position.** It records the status so that a later
decision — whether to model the process at all, and if so for which geography — is made in the
open. The EU is not the only market: the FAO specification is current [2], and the Indian patent
reports 4128 t of production against 4000 t of installed capacity in 1994–95 at one national
scale [4].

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

1. **O-1** The charge balance of the product, and whether zinc enters by displacing N–H protons or
   brings an anion the published formula does not count.
2. **O-2** The composition of the 150 kg per technical tonne that is not mancozeb, water,
   stabiliser or ETU.
3. **O-3** Whether the zinc salt in the continuous route's examples is the anhydrous salt or the
   heptahydrate, which changes the zinc excess by a factor of about two.
4. **O-4** The solubility of sodium sulfate over the liquor's temperature range, and whether the
   filtrate must be kept warm; also whether the sodium sulfate is recovered or discharged.
5. **O-5** The measured split of the yield loss between recovered CS2, scrubbed H2S, ETU and
   dissolved species, and the resulting vent load. The 112.3 kg/t figure above is a bound only.
6. **O-6** Dryer type, product temperature, residence time and the moisture at which the cake
   enters, reconciled against the ETU limit; and the handling rules that follow from maneb being
   liable to spontaneous combustion [6].
7. **O-7** Whether technical mancozeb needs formaldehyde as well as hexamethylenetetramine, and
   at what dose, with ETU measured before and after.
8. **O-8** pH and pressure for every step; no source read here states either.
9. **O-9** The conflict over yield between the caustic route and the ammonia route [7], tested on
   the same basis.
10. **O-10** Capacity, site and operating hours; the ASSUMED 10 kt/a has no benchmark behind it.
11. **O-11** Property model. The components are ionic and the product is an insoluble polymer, so
    this is a precipitation problem, not a VLE one: an electrolyte activity model for the
    Na–Mn–Zn–SO4–EBDC–water system plus a nucleation and growth basis for the precipitate. No
    parameters for the EBDC ion were looked up, and no solubility product for maneb or mancozeb was
    found beyond the water solubilities in the table above.
12. **O-12** Materials of construction, dust containment at the dryer and packing (EBDCs are skin
    sensitisers and the dust is an irritant [3]), and the occupational limits, which must come from
    the site's regulator.
13. **O-13** Whether the library wants this process at all, given the EU status [10], and if so for
    which geography.

## Next deliverable

A **block flow diagram with a stream register** for technical mancozeb on 1 t of product, closing
the liquor and the wash water, with the ideal balance above as the backbone and the sourced
excesses (CS2 1.10, Mn 1.0–1.1, Zn 1.11) as specified inputs rather than predictions. Points O-2,
O-5 and O-6 should have a sourced or owner-given basis before anything is called a balanced PFD,
and O-13 should be answered before either. Nothing here authorises a process folder, a coverage
entry or 3D work.

## Sources

All read on 2026-12-27. Every number on this page is restated or recalculated from these sources
in our own form; no text, table or figure is reproduced.

| ID | Source | What was read |
|---|---|---|
| 1 | [FAO tentative specifications for plant protection products: mancozeb, AGP:CP/85, Rome 1980](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Old_specs/Mancozeb.pdf) | cover page; MANCOZEB TECHNICAL, specification 34/1/ts/9, clauses .1, .2.2, .2.3, .2.4 and .3.1 with notes 2 to 5 (pp. 7–8); the dusts specification 34/2/ts/9 (pp. 9–11) for the 2.5 % zinc figure and the heat-stability test |
| 2 | FAO specification 34/TK (December 2020) for mancozeb, as reported in the current FAO specification listing | minimum 850 g/kg and hexamethylenetetramine at most 20 g/kg as stabiliser. **The specification document itself could not be retrieved** (the FAO knowledge repository refused automated access); treat these two figures as needing confirmation against the primary document |
| 3 | [IPCS Environmental Health Criteria 78, *Dithiocarbamate pesticides, ethylenethiourea and propylenethiourea: a general introduction*, WHO 1988](https://www.inchem.org/documents/ehc/ehc/ehc78.htm) | Part A §1.1–1.3, §2.1–2.2 (the diamine + CS2 + NaOH scheme, polymerisation, ETU during manufacture, the 0.07 % average over 76 lots), §1.7–1.8 (sensitisation and dust); Part B §3 and §5.1 (ETU growth at 49 °C and 80 % RH, the maneb > zineb > mancozeb order, boiling water), Table 8 (ETU identity) |
| 4 | [Indian patent 226219, improved process for the preparation of mancozeb](https://allindianpatents.com/patents/226219-improved-process-for-the-preparation-of-mancozeb) | claims 1 to 5 (nabam at 20–50 °C for 2–8 h, the metal step at 20–80 °C), the 80 % yield at 85 % a.i., CS2 recovery, the sodium sulfate by-product note, the 1994–95 production and capacity figures |
| 5 | [CN 111333557 A, continuous-flow synthesis of mancozeb](https://patents.google.com/patent/CN111333557A/en) | the nabam recipe (5 mol EDA, 11 mol CS2, 10 mol NaOH at 25 %, 40 °C, to 3000 mL at 0.427 g/mL), the manganese feed (845 g MnSO4·H2O to 3000 mL), the zinc reslurry (500 mL at 0.294 g/mL), claims 2 and 4 to 8, examples 1 to 5 (temperature, flow, particle size), the work-up and the 120 °C drying |
| 6 | Pesticide Properties Database, University of Hertfordshire: [mancozeb](https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/424.htm), [maneb](https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/426.htm), [zineb](https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/683.htm), [nabam](https://sitem.herts.ac.uk/aeru/ppdb/en/Reports/479.htm) | identity, physical and thermal properties, water and solvent solubility, hydrolysis DT50, EU approval status; maneb's spontaneous-combustion remark |
| 7 | [US 2,855,418 A, heavy metal ethylene-bis-dithiocarbamates](https://patents.google.com/patent/US2855418A/en) | the ammonia route; example 1 (1700 g water, 130 g of 29 % ammonia, 95.5 g ethylenediamine, 160 g CS2, below 45 °C, 2 h), example 2 (zineb, 83.5 % on EDA), example 3 (maneb), and the 83–85 % against 70–75 % comparison with the sodium route |
| 8 | [US 4,344,890 A, aqueous fungicidal formulations and their preparation](https://patents.google.com/patent/US4344890A/en) | claim 1 and the description (formaldehyde and soluble zinc each 0.05–5.0 wt%, the zinc-alone finding, the dihydrate preference); example 1 quantities and its 1–2 ppm ETU; examples 2, 3 and 8 ETU figures |
| 9 | [US EPA, *Common mechanism of action of thiocarbamates and dithiocarbamates* (SAP document, archived)](https://archive.epa.gov/scipoly/sap/meetings/web/pdf/dithiofinal_aug17.pdf) and the [EPA 2001 dithiocarbamate memorandum](https://archive.epa.gov/pesticides/reregistration/web/pdf/dithiocarb.pdf) | the finding that nabam at pH 5.0 gives roughly equal carbon disulfide and hydrogen sulfide, faster as the pH falls |
| 10 | [Commission Implementing Regulation (EU) 2020/2087 of 14 December 2020 concerning the non-renewal of the approval of the active substance mancozeb, OJ L 423, 15.12.2020, pp. 50–52](https://eur-lex.europa.eu/eli/reg_impl/2020/2087/oj) | recitals 3, 12 and 20; Articles 1 to 5 |
| 11 | [CIAAW, abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | entries H, C, N, O, Na, S, Mn and Zn, used for every molar mass summed on this page |
| Index | [Fungicides, Agricultural, 2. Individual Fungicides, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.o12_o06), original edition, §5.1 pp. 164–166 and §5.2 pp. 166–168; and [Zinc Compounds](https://doi.org/10.1002/14356007.a28_537.pub2), pub2, §1.2 and §2 pp. 2–4 | indexed through issue #1546 only; not read for this brief and no number taken from either |

Patent examples report what the applicant claims, at laboratory scale, and are not a licence to
operate; patent status was not checked. Source 2 is reported at second hand and is marked as such.
Issue review and Project acceptance remain pending, calculation maturity is not assessed, and
nothing on this page authorises plant design or 3D work.
