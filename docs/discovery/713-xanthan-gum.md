# Xanthan gum

Sourcing brief for [#713](https://github.com/ChemE-as-Code/process-library/issues/713), under
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). P2 candidate, established
commercial product. Calculation maturity and review are **not assessed**. No process ID is
reserved and no design is approved. **ASSUMED** marks a proposed modelling choice, **OPEN** a
missing number or a pending decision. Every balance below is our own arithmetic from the stated
sources.

## Decision

**Reference product: dry, milled food-grade xanthan gum meeting 21 CFR 172.695 [13], made by
aerobic batch fermentation of a glucose syrup with *Xanthomonas campestris*, pasteurisation of
the beer, precipitation with aqueous isopropanol, pressing, drying and milling, with a closed
isopropanol recovery loop.** Oilfield grade is a variant on the same train.

- There is one established commercial route. The US food-additive regulation fixes it for food
  grade: a pure-culture fermentation of a carbohydrate with *X. campestris*, **purified by
  recovery with isopropyl alcohol**, as the sodium, potassium or calcium salt, free of viable
  cells [13, §172.695(a)–(c)]. The EU specification for E 415 is the same route but allows
  ethanol as well as propan-2-ol [14].
- The producers' association reports that **glucose syrup from maize or wheat** is its members'
  main carbon source, and that glucose and sucrose dominate for food grade [16, lines 354–357].
  The feed is therefore a boundary decision shared with the starch-sugar candidates
  ([#729](https://github.com/ChemE-as-Code/process-library/issues/729) and its family); this
  library already carries `glucose-corn-wet-milling` as an open-background activity, so a
  purchased glucose syrup at the gate has a supplier.
- The named US plant (CP Kelco, Okmulgee, Oklahoma) runs exactly this sequence — fermentation,
  precipitation, drying, milling, packaging — with isopropanol recovered in a closed
  distillation system [15, p. 2; 22].
- **Food grade and oilfield grade differ in finishing, not in route.** In 2012, two thirds of the
  Chinese material entering the US by quantity went to oilfield use, at a higher unit value than
  the food and beverage fraction [17, Table IV-6]. The first flowsheet should carry food grade,
  because its specification is public and tighter.

Gellan gum ([#717](https://github.com/ChemE-as-Code/process-library/issues/717)) is the same
unit-operation train with a different organism and the same alcohol recovery problem — the EU
specification for E 418 describes a fermentation purified by recovery with propan-2-ol or ethanol
[14] — and the Okmulgee site makes both on shared lines [22]. A xanthan folder should be built so
that gellan can reuse its recovery section.

## The question this brief was asked: where the water balance is set

**Answer: the broth water is the whole *net* water balance, and what sets its size is whether the
beer is diluted before the gum is precipitated. Dilution does not consume water so much as it
multiplies the alcohol inventory and the distillation duty that remove that water again — by how
much depends on the alcohol-to-water ratio the chosen recovery route demands as well as on the
dilution itself.**

A distinction that governs every number below, and that an earlier version of this brief failed to
make:

- **Net water** crosses the battery limits: it enters with the medium and leaves as stills
  bottoms, in the product and as vapour. It is what an inventory must count.
- **Circulating water** rides the recovered precipitant. The working fluid is aqueous isopropanol
  at about 85 wt%, so every tonne of alcohol returned from the stills brings roughly 0.18 t of
  water back with it. That water was never bought and is never discharged: it goes round the
  precipitation–pressing–distillation loop and is handed back to the precipitator in the
  distillate. **It is a circulating inventory, not a feed and not an effluent**, and counting it
  on both sides of the balance inflates the apparent water demand and the apparent effluent by
  the same amount.

The fermenter leaves a few per cent of a strongly shear-thinning gum in water — 0.5 to 4 wt%
across the art [12, col. 1, ln. 34–38], 10 to 150 g/L in one account of normal practice
[10, col. 2, ln. 38–42]; a filtration patent takes 1.5–4.0 wt% as the filterable window, above
which the beer is too viscous [2, col. 2, ln. 52–57]. Nothing downstream adds net water of
consequence. All of the broth water has to leave through the alcohol-recovery stills, because
the precipitant and the water are miscible. So:

1. **Fermentation sets the water entering the loop.** At a titre of 30 g/L [9, col. 7, ln. 15–20]
   the plant carries about 33 m³ of broth per tonne of gum solids.
2. **Any dilution before clarification multiplies that water, and with it the alcohol.** The
   original Kelco route diluted the beer from its usual 1–2 wt% (typically 1.5 wt%) to **not more
   than 1 wt%, preferably about 0.5 wt%**, with cold water after pasteurisation, so that the beer
   could be filtered with a filter aid; it then precipitated with isopropanol **in excess of the
   water present, at about 55 parts alcohol to 45 parts water by weight** [1, col. 2, ln. 62 –
   col. 3, ln. 32]. The alcohol demand is pinned to the water, so a three-fold dilution is a
   three-fold alcohol flow.
3. **Modern recovery avoids the dilution instead.** Later patents either filter the beer hot and
   undiluted at 112–160 °C [2, col. 2, ln. 43–47], add isopropanol itself as the viscosity
   reducer before solids removal at about 0.8 volumes per volume of beer [4, col. 2, ln. 55–63],
   or skip clarification and precipitate straight from the pasteurised beer [9, 10].

What this costs, on our own arithmetic, per tonne of product:

| Route | Net water, bought and discharged | Water circulating with the recovered alcohol | Isopropanol in the loop |
| --- | ---: | ---: | ---: |
| Dilute to 0.5 wt% then 55:45 w/w alcohol:water [1] | 179 t (29 t of beer water + 150 t of dilution water) | 49 t | 279 t |
| Dilute to 1.0 wt% then 55:45 w/w [1] | 89 t (29 t of beer water + 60 t of dilution water) | 25 t | 139 t |
| No dilution, 1.5 vol of 85 wt% IPA per vol of beer [9, col. 7, ln. 31–35] | 29 t of beer water | 5.6 t | 32 t |
| No dilution, 2.5 vol of 85 wt% IPA per vol of beer [10, col. 5, ln. 48–51] | 29 t of beer water | 9.3 t | 53 t |

Basis: 1 t of product at an **ASSUMED** 10 wt% water (so 900 kg of gum solids), beer at 30 g/L
[9, col. 7, ln. 15–20] — 30 t of beer carrying 29.1 t of water — beer density **ASSUMED**
1.0 kg/L and 85 wt% aqueous isopropanol **ASSUMED** 0.83 kg/L. The last two rows scale the
patents' own volume ratios of the 85 wt% fluid and split it into its alcohol and its water.

The first two rows are ours, and they are solved rather than scaled, because **the 55:45 ratio of
[1] is a ratio of the mixture, and the recycled precipitant brings its own water into that
mixture.** If the alcohol is returned at the 85 wt% working strength of
[3, col. 3, ln. 13–15; 9, col. 7, ln. 31–35; 10, col. 5, ln. 48–51] rather than
dry, each tonne of alcohol arrives with 0.176 t of water that counts on the water side of the
ratio, so the alcohol A per tonne of product follows from
A / (W + 0.176 A) = 55 / 45, i.e. **A = 1.56 W**, where W is the water of the diluted liquor
(179.1 t at 0.5 wt%, 89.1 t at 1.0 wt%). An earlier version of this brief instead set
A = (55/45) W and reported the carried water beside it, which left the stated mixture at about
50 wt% alcohol — below the ratio the patent requires — and understated the alcohol of the diluted
route by a fifth. The third column is the water that then rides that alcohol.

Dry make-up alcohol would relax this: at the limit of a dry precipitant the diluted rows fall back
to 219 t and 109 t. No source read operates the loop dry, and [3, 9, 10] all return the 85 wt%
fluid, so the solved figures are the ones carried here. Note also that the no-dilution rows sit at
a **lower** alcohol strength than [1] demands — 1.5 volumes of 85 wt% fluid on undiluted beer
leaves a 48 wt% alcohol mixture — so the two routes differ in the required ratio as well as in the
water it is applied to.

**The third column is neither a feed nor an effluent.** It leaves with the mother liquor and comes
straight back in the distillate, so it is sized by the loop, not by the water balance — but it is
carried in the alcohol-recovery duty, which is where it costs money.

**The two recovery routes differ nine-fold in the dominant utility consumer**: 279 t of alcohol in
the loop per tonne of product on the diluted route of [1], against 32 t on the undiluted route of
[9]. **That is a comparison of whole routes, not of the dilution on its own**, because the two
also demand different alcohol-to-water ratios, as the paragraph above says: [1] requires a 55:45
mixture, while 1.5 volumes of 85 wt% fluid on an undiluted beer leaves a 48 wt% mixture. On our
own arithmetic the nine-fold splits about six-fold to the dilution and about 1.4-fold to the
ratio — holding [1]'s ratio but applying it to an undiluted beer would call for
1.56 × 29.1 = 45 t of alcohol, a sixth of the 279 t at 0.5 wt% and 1.4 times the 32 t of [9]. That
middle case is a hypothetical of ours that no source operates, and it is quoted only to show how
the nine-fold divides; [1] dilutes precisely so that the beer can be filtered.

**What decides between the two routes is not established by any source read.** The dilution
of [1] exists so that a 1–2 wt% beer can be filtered cold with a filter aid, and it is a 1967
route; the later patents show that clarification does not require it — [2] filters the beer hot
and undiluted, [4] thins it with isopropanol itself before solids removal — and [9, 10] drop
clarification altogether and precipitate from the pasteurised beer. Grade plausibly bears on
whether the cells are removed at all, because an unclarified gum carries them into the product
against the 1.5 % nitrogen limit [14], but **no source read states that a food or pharmaceutical
grade needs the dilution, or that an oilfield grade does not**; the patents at both ends of this
range say nothing about the grade they serve. **OPEN:** whether the spread is a matter of grade,
of vintage, or of the clarification technology available, and which routes current plants run.

### Where the water and the alcohol actually leave

Per tonne of product, for the no-dilution case at 1.5 volumes of 85 wt% alcohol
[9, col. 7, ln. 31–35], with the press cake taken as **50 % solids with its retained liquid an
approximately 58:42 mixture of alcohol and water** [3, col. 3, ln. 2–5]:

| Stream | Mass | Where it goes |
| --- | ---: | --- |
| Gum solids | 900 kg | product |
| Water with the product | 100 kg | product (**ASSUMED** 10 wt%; the EU limit is 15 % [14]) |
| Beer water into the precipitator | 29.1 t | the only net water in the loop |
| Alcohol charged to the precipitator | 31.7 t | 1.5 vol of 85 wt% fluid per vol of beer [9, col. 7, ln. 31–35] |
| Water charged with that alcohol | 5.6 t | **recirculating**: it came back in the distillate |
| Alcohol in the press cake | 522 kg | evaporated in the dryer, recovered from the dryer vent |
| Water in the press cake | 378 kg | 278 kg evaporated, 100 kg stays in the product |
| Mother liquor | 31.2 t alcohol + 34.3 t water (48 wt% alcohol) | alcohol recovery stills |
| Distillate returned to the precipitator | 31.2 t alcohol + 5.3 t water | back round the loop at about 85.5 wt%; the 85 wt% charge is made up with the dryer return |
| Stills bottoms | about 29 t of water | effluent, with residual sugar, salts and lysed cells |

The mother liquor carries 34.3 t of water, but **only about 29 t of it leaves the plant**: 5.3 t
go back out of the still overhead and the dryer returns a further 0.28 t with the recovered
vapour, which together make up the 5.6 t of water in the 85 wt% working fluid. The distillate on
its own is about 85.5 wt% alcohol; it is the distillate plus the dryer return, 31.7 t of alcohol
with 5.6 t of water, that meets the 85 wt% charge the precipitator is given above. The stills
bottoms therefore equal the beer water less the 0.1 t that stays in the product, not the whole
mother-liquor water. An earlier version of this brief put the bottoms at 34 t by counting the
recirculating 5.6 t as both a feed and an effluent; every figure below is on the corrected basis.

Three consequences for a first flowsheet:

- **The dryer is a solvent dryer, not an air dryer.** It raises roughly half a tonne of
  isopropanol vapour per tonne of product, on our arithmetic from the press cake of
  [3, col. 3, ln. 2–5]. The US plant's permit record agrees in kind, not in number: the dryers
  are the site's largest solvent vent and are abated by alcohol recovery rather than released
  [15, qualitative only — see the source register]. Drying must therefore be inerted, with
  condensation or adsorption on the vent.
  **OPEN:** the vent load and the recovery efficiency per tonne. No openly licensed source gives
  either, so the permit's emission inventory and device efficiencies are **not** carried here.
- **The stills carry the whole net water balance.** About 29 t of water per tonne of product
  leaves as distillation bottoms — the beer water, less the 0.1 t that stays in the product.
  Nothing else of that size leaves the battery limits.
- **The still duty, not the fermenter, is likely to dominate the energy.** Returning the mother
  liquor from about 48 wt% to 85 wt% alcohol means boiling roughly 37 t of distillate per tonne
  of product — 31 t of alcohol and the 5.3 t of recirculating water that comes over with it, which
  is why that water costs duty even though it never crosses the battery limits. At an **ASSUMED**
  reflux ratio of 1 to 2 and an **ASSUMED** mixture latent heat of
  about 0.9 MJ/kg, that is **66–99 GJ per tonne of product**. This is our own estimate, it is
  deliberately crude, and no plant figure we may publish confirms it (see below).

### No plant cross-check may be published

**The only plant-scale record found for this route is the Oklahoma DEQ permit memorandum for the
Okmulgee plant [15], and it carries no licence that lets this brief rest a number on it.** The
State of Oklahoma publishes the memorandum on its public permit site under a bare
"Copyright ©State of Oklahoma" notice; neither the agency's pages nor the state portal offers
terms of use, an open-data licence or any statement permitting reuse or adaptation (checked
2026-12-28, see the source register). Under the rule this brief applies to its sources, such a
source may be named and may support a statement restated in our own words, but it **may not supply
a figure a quantity here depends on**. An earlier version of this brief derived a plant alcohol
throughput, an alcohol-to-water volume ratio, a site capacity and a site fuel use from it; **all
of those derivations have been withdrawn, and the quantities they supported are OPEN.**

What survives from [15] is qualitative and is used nowhere as a number: the site ferments,
precipitates, presses, dries and mills; the spent alcohol goes to a distillation system that
returns it to storage; the dryers and the tank farm vent to alcohol-recovery devices; and the
stills bottoms go to an on-site anaerobic reactor and a biological plant. That the plant meters a
single aqueous stills effluent, and separate concentrated and spent alcohol streams round a closed
loop, is the *structure* the balance above assumes — but the structure is not a measurement, and
nothing above is now checked against a plant.

**OPEN, and all of it previously answered from [15]:**

- the alcohol-to-water volume ratio a commercial precipitation actually runs at (the brief now
  carries only the 1.5 volumes of [9, col. 7, ln. 31–35] and the 2.5 volumes of
  [10, col. 5, ln. 48–51], against the three volumes a US government review reports for complete
  precipitation [16, lines 399–400]);
- the throughput and capacity of any operating plant, and therefore any per-tonne figure derived
  from a site total;
- the site's fuel, VOC inventory and vent-device efficiencies, and with them any independent check
  on the 66–99 GJ/t stills estimate.

**A publishable plant cross-check is the single most valuable thing a reader with access could add
to this brief.** US federal records (EPA permitting and emissions records for the same facility,
which are public-domain US government works) are the obvious place to look for the same quantities
on terms this library may publish; that search was not done here.

**OPEN:** how much alcohol is lost rather than recycled. **No source this brief may take a number
from states a loop recovery for isopropanol.** The patents only state that the spent alcohol is
distilled and reused, without a figure [11, col. 2, ln. 31–33; 18, col. 1, ln. 52–61]. The US
plant's permit record states vent-device design efficiencies and a facility emission cap, but it
carries no open licence
(above), a site cap is not a per-tonne loss and a vent-device efficiency is not a loop recovery in
any case, so **nothing from it is carried**. One published process simulation does report a
column recovery, for ethanol rather than isopropanol and on a vegetable-oil-wastewater medium
[19, p. 131] — its scale is not restated here, because the capacity it models is one of that
paper's figures; it is published under CC BY-NC-ND 4.0, whose NonCommercial and NoDerivatives
terms are incompatible with this library's CC BY 4.0, so **its result is not reproduced or relied
on here and the recovery stays OPEN** (see the source register). At the circulating inventories
above, every 1 % of loss is 320–530 kg of isopropanol per tonne of product, so this number governs
the inventory. **It must be sourced or measured before any LCI is published.**

## Operations for the first flowsheet

1. **Medium preparation and sterilisation.** Glucose syrup, an organic or inorganic nitrogen
   source and mineral salts. Worked compositions: glucose 58 g/L with polypeptone 2, KH₂PO₄ 2
   and MgSO₄·7H₂O 0.5 g/L [8, col. 5, ln. 23–29]; dextrose 3.0 % with disodium phosphate,
   ammonium nitrate, magnesium sulfate, a soy protein and trace metals [5, col. 9, ln. 42–50];
   1–5 wt% carbohydrate with 0.07–0.25 wt% inorganic nitrogen, magnesium, citrate, chelated
   calcium and trace iron [6, col. 4, ln. 64 – col. 5, ln. 23]. The highest yields are reported
   at 2–5 % glucose [16, lines 360–361].
2. **Seed train.** Agar, shake flask, then two or more seed fermenters; the final seed is
   typically 5–10 % of the production volume [7, col. 7, ln. 43–47].
3. **Production fermentation.** Aerobic, sterile, batch. About 30 °C, pH held near 7 with
   potassium hydroxide, 48–96 h [1, col. 2, ln. 19–24; 5, col. 9, ln. 51–54; 8, col. 11, ln.
   19–24; 16, lines 373–377]. Aeration 0.2–1.0 vvm [5, col. 9, ln. 54] or 0.1–2, preferably
   0.5–1 vvm [7, col. 8, ln. 5–6]. Agitation is raised through the batch as the broth thickens
   [5, col. 10, ln. 1–11].
4. **Pasteurisation.** In the fermenter at **75 °C for 15 min** [5, col. 10, ln. 14–15], or
   70 °C for 30 min [9, col. 7, ln. 31–32], or in line at about 110 °C for 30 s with added
   caustic potash [10, col. 5, ln. 44–47]. This is the step that delivers "free of viable cells"
   [13, §172.695(c); 14 requires absence in 1 g].
5. **Clarification — the optional step.** Hot filtration with a filter aid, undiluted, at
   112–160 °C [2, col. 2, ln. 43–47; col. 3, ln. 9–12]; or dilution and cold filtration [1]; or
   none at all [9, 10]. **This is the decision of §"the question this brief was asked".**
6. **Precipitation.** Aqueous isopropanol at 85 wt% is the industrial working fluid — a
   constant-boiling 85:15 mixture [3, col. 3, ln. 13–15] — at 1.5 [9, col. 7, ln. 31–35] to
   2.5 [10, col. 5, ln. 48–51] volumes per volume of beer. Potassium chloride before
   precipitation is reported to cut the alcohol demand by about 30 % [16, lines 401–403].
   Whether the US plant does this was not established here, and the potassium would report to the
   product ash and to the effluent.
7. **Pressing.** One or two stages. A worked pilot chain: press to 60 wt% liquid, re-slurry in an
   equal weight of 85 wt% alcohol, press again to 45 wt% liquid [9, col. 7, ln. 46–58]; the
   conventional cake is about 50 % solids [3, col. 3, ln. 2–5].
8. **Drying and milling.** Below 80 °C [9, col. 4, ln. 16–20]; worked examples use a steam oven
   at 55–60 °C [3, col. 4, ln. 3–7; 5, col. 10, ln. 17–19] or a conical vacuum dryer at
   40–65 °C and 40–100 torr for 3.5 h [9, col. 7, ln. 65 – col. 8, ln. 2]. Gum dried above
   85 °C left particles that would not dissolve in brine [9, col. 8, ln. 41–53, a comparative
   example]. Milling to a stated mesh; 40 mesh in one commercial example
   [10, col. 5, ln. 52–55].
9. **Alcohol recovery.** Settling, distillation back to the 85 wt% working strength, and return
   to storage; vent recovery on the dryers and the tank farm [15, pp. 2–3, 11].
10. **Effluent.** Stills bottoms and washings to an anaerobic reactor and a biological plant
    [15, pp. 2, 12].

**Co-products and wastes.** There is no saleable co-product. If the beer is clarified, the
removed solids are cells and debris — about 20 wt% of the broth's solids by one account
[12, col. 5, ln. 1–4] — and are a waste, not a product. If it is not, the cells
stay in the gum, which is why the specifications cap nitrogen at 1.5 % [14] and why the
**ASSUMED** route must check that limit. The spent broth is the stills bottoms: high in organic
load, potassium and residual sugar.

## Basis and product specification

**ASSUMED** basis for a first flowsheet: **10,000 t/y** of dry food-grade gum on a US Gulf-type
site, batch fermentation on a dedicated train with staggered fermenters feeding a continuous
recovery line. The capacity is the only public nameplate for a western plant [17], and no
publishable source confirms what any plant now runs at (see §"No plant cross-check may be
published"). For scale, a US government review puts world production at about 100,000 t in 2014,
roughly 65 % of it into food [24]. **OPEN:** the capacity of any plant operating now. The large
Chinese producers state nameplate capacities in their own annual reports, but a company report is
published all rights reserved and may not carry a figure here, and no openly licensed source read
gives a present-day plant or company capacity.

Product limits, to be agreed with a user. Both lists are regulatory minima, not a grade:

| Property | Value | Origin |
| --- | --- | --- |
| Viscosity, 1 % gum in 1 % KCl, stirred 2 h | at least 600 cP at 75 °F, Brookfield LVF No. 3 spindle, 60 rpm | [13, §172.695(d)(2)] |
| Viscosity ratio 75 °F : 150 °F | 1.02 to 1.45 | [13, §172.695(d)(2)] |
| Residual isopropyl alcohol | not more than 750 ppm | [13, §172.695(d)(1)] |
| Ethanol and propan-2-ol, EU | not more than 500 mg/kg singly or combined | [14] |
| Pyruvic acid | more than 1.5 % (US identity test); not less than 1.5 % (EU) | [13, §172.695(d)(4); 14] |
| Loss on drying | not more than 15 % (105 °C, 2.5 h) | [14] |
| Total ash | not more than 16 % on the anhydrous basis | [14] |
| Nitrogen | not more than 1.5 % | [14] |
| Assay as CO₂ on the dried basis | 4.2 to 5.0 %, i.e. 91 to 108 % xanthan | [14] |
| Viable *X. campestris* | free of viable cells (US); absent in 1 g (EU) | [13, §172.695(c); 14] |
| Lead | not more than 2 mg/kg | [14] |
| Particle size, bulk density, colour, acetyl content | **OPEN** | no open source gives a grade |

**OPEN:** the oilfield specification. API 13A is a licensed standard and was not read; a
drilling-grade product is characterised by its rheology in brine rather than by the food tests
above. Until a source is read, model only the food grade.

## Mass balance per tonne of product (our arithmetic)

Basis as above: 1 t of product, **ASSUMED** 10 wt% water, so 900 kg of gum solids; beer at
30 g/L [9, col. 7, ln. 15–20]; yield **0.60 g of gum per g of glucose consumed**, derived by us
from a worked fermentation that reports gum, cells and residual glucose together — 34.6 g/L of
gum and 0.8 g/L of residual glucose, on a medium charging 58 g/L of glucose
[8, col. 12, ln. 5–8 and ln. 11–17 for Example 13 and its medium; Table 11, which runs from
col. 12, ln. 57 to col. 13, ln. 27, for the result]; residual glucose **ASSUMED** 1 g/L.

| In (across the battery limits) | kg | Out (across the battery limits) | kg |
| --- | ---: | --- | ---: |
| Glucose (as syrup solids) | 1,530 | Product (900 kg gum + 100 kg water) | 1,000 |
| Process water with the medium | about 28,500 | Stills bottoms to effluent | about 29,000 |
| Nitrogen source, salts, caustic potash | **OPEN** | Fermenter off-gas (CO₂, biogenic) | **OPEN** |
| Air (sterile) | see below | Dryer and vent losses, after recovery | small |
| Isopropanol make-up | **OPEN** (0.3–0.5 t per 1 % loss) | Cells and debris, if clarified | **OPEN** |
| Metabolic water from the fermentation | **OPEN**, order 250 | | |

**The 5.6 t of water that rides the 85 wt% alcohol is deliberately absent from both columns.** It
is a circulating inventory inside the recovery loop, and an earlier version of this brief listed
it as a feed while also counting it in the effluent. On the water line the frame now closes to
about 1 %: 28,500 kg charged with the medium, plus the few hundred kilograms the fermentation
makes from glucose, against 29,000 kg of stills bottoms and 100 kg in the product, with a few
hundred kilograms leaving as uncondensed dryer vapour if the vent water is not returned to the
stills.

The balance does not otherwise close: the nitrogen and salt charges, the cell yield, the carbon
dioxide and the alcohol loss are all open. It is published as a frame, not as a closed balance. The glucose
figure is 1.70 kg per kg of gum solids, against the **1.82 kg/kg ASSUMED** in this library's
existing open-background estimate (see below).

**Air and oxygen.** At 30 m³ of broth per tonne of product, an **ASSUMED** 0.5 vvm [7] and an
**ASSUMED** 48 h batch, the fermenter takes about **43,000 m³ of sterile air per tonne of
product**. One patent instead specifies the aeration by its sulfite oxidation value, **1.5 to
3.5 mmol of oxygen per litre per minute** [6, col. 6, ln. 6–9], which is a transfer capability
rather than an uptake. Oxygen transfer into a broth whose apparent viscosity rises through the
batch is the fermenter's design problem; an openly licensed bench study gives a Cooper-type
correlation for kLa against specific power and superficial velocity in xanthan solutions over
0.14–1.11 kW/m³ [20, Table 3], which is a starting point for sizing, not a plant number.
**OPEN:** agitator power at plant scale. No source read states it in kW/m³; the patents give only
rpm and tip speeds [3, col. 6, ln. 42 – col. 7, ln. 8; 5, col. 10, ln. 1–11].

## Batch recipe or continuous average

**Use a batch recipe (ADR [0035](../adr/0035-batch-processes-on-a-dedicated-train.md)) for the
fermentation section and time-averaged flows for recovery.** The fermentation is sterile and
batch: the medium is sterilised, inoculated, run for 48–96 h and then pasteurised in place
[5, col. 10, ln. 14–15]. A continuous version exists in the patent literature, at dilution rates
of 0.04–0.1 h⁻¹, but it reaches only 0.18–0.80 wt% gum [7, col. 8, ln. 12–14 and col. 9, ln.
51–58] — an order of magnitude below batch — so it is not the commercial route. Recovery runs
continuously off staggered fermenters; the US plant's in-line pasteurisation and press line
confirm this [10, col. 5, ln. 43–56; 15]. ADR 0035 fits: one product, a dedicated train,
per-batch flows converted with the batches per year. The train is **not** single-product in
practice — the named site makes xanthan and gellan on the same plant [22] — which is precisely the
multipurpose case ADR 0035 puts out of scope, so the folder must model a dedicated train.

## What this means for the library

`lci/open/chemicals-organics-b3.yaml` already carries a Tier-0 estimate
`xanthan-gum-fermentation-glucose`, every row of it ASSUMED. This brief does not change it — that
is a separate change with its own review — but it shows where it is wrong:

| Row | Tier-0 estimate | This brief |
| --- | --- | --- |
| Glucose | 1.82 kg/kg (yield 0.55) | 1.70 kg/kg of gum solids, derived from [8, Table 11, col. 12, ln. 57 – col. 13, ln. 27] |
| Isopropanol circulating | 2.5 kg/kg | **32–53 kg/kg** undiluted, from [9, 10]; **139–279 kg/kg** on the diluted route of [1] |
| Isopropanol make-up | 0.075 kg/kg at 97 % recovery | 0.32–0.53 kg/kg per 1 % of loss; recovery **OPEN** |
| Steam heat | 5 kWh/kg | our stills estimate alone is 18–28 kWh/kg; no publishable plant figure |
| Electricity | 3.5 kWh/kg | **OPEN**; aeration and agitation unsourced |

The circulating alcohol is understated by more than an order of magnitude. On energy the only
comparison that can be made is on the steam row: 18–28 kWh/kg against the 5 kWh/kg carried is a
factor of **3.7 to 5.5**, and that is the stills alone, before medium sterilisation, fermenter
heating and the dryer are added, so the true factor is larger by an unknown amount. The
electricity row cannot be compared at all, because aeration and agitation are **OPEN** here.
Correcting the estimate is worth a separate issue.

**Supply chain in this library,** for the ASSUMED 10,000 t/y:

| Feed | Supplier | Fit |
| --- | --- | --- |
| Glucose syrup, about 15,300 t/y of solids | `glucose-corn-wet-milling` (open background) | **Partial.** A background activity, not a process folder. The syrup strength and the dextrose equivalent are **OPEN**. |
| Isopropanol make-up | `isopropanol-1` | **Fits on chemistry.** The quantity depends on the loss, which is OPEN. Water content of the purchased grade must suit an 85 wt% working fluid. |
| Potassium hydroxide for pH control | `potassium-hydroxide-1` | **Fits.** Quantity **OPEN**: it is set by the acid groups formed, which no source read quantifies per tonne. |
| Potassium chloride, if used before precipitation | `potassium-chloride-1` | **Fits.** Quantity **OPEN**. |
| Sterile air and oxygen | `asu-1`, `utility-instrument-air` | **Check.** Fermenter air is compressed and sterile-filtered, not instrument air. |
| Steam, cooling water, effluent treatment | `utility-steam-ng-boiler`, `utility-cooling-tower`, `utility-wwtp` | **Fits in kind.** The effluent is a high-strength organic stream; `wwtp-adm1` is the closer model for the anaerobic stage [15, p. 12]. |
| Ethanol, for an EU-style variant | `ethanol-1`, `bioethanol-1` | **Variant only.** US food grade must use isopropanol [13]; the EU specification allows ethanol [14]. The 1967 route says only that methyl or ethyl alcohol needs "slightly higher amounts" than isopropyl [1, col. 3, ln. 30–31], with no figure, so **how much more is OPEN**. An earlier version of this brief attributed that comparison to [18], which does not make it. |

Neighbouring fermentation folders — `lactic-acid-1`, `l-lysine-1`, `penicillin-g-1` — already
carry seed trains, sterilisation and batch recipes that a xanthan folder should reuse rather than
re-derive.

## Hazards

- **Isopropanol is the dominant hazard and the dominant inventory.** The loop above circulates
  32–53 t of alcohol per tonne of product undiluted, and more if the beer is diluted; the US
  plant's permit record describes a tank farm of concentrated, spent and settling vessels around
  such a loop [15, qualitative only — its tankage figures are not carried, see the source
  register]. A dryer raising half a tonne of alcohol vapour per tonne of product is an inerting
  and ignition-source problem throughout precipitation, pressing, drying and milling. Oxygen
  control on the dryer loop, and the dust from milling a dry polymer in an alcohol-wet area, are
  the two obvious study nodes. These are our engineering judgements for a later hazard study.
- **Sterility is a process-safety-adjacent constraint**: the medium must be sterilised and the
  air filtered, and the product must be free of viable cells [13, §172.695(c)].
- **Heat of fermentation** was not found in any source read. It is needed before the fermenter
  cooling is sized. **OPEN.**
- **Effluent.** The stills bottoms are a high-strength organic stream, treated on site in an
  anaerobic reactor and a biological plant [15, pp. 2, 12]. Its organic load, potassium and
  nitrogen per tonne are **OPEN**; the discharge record sits under NPDES permit OK0044504, which
  was not read for this brief.

## Weakest numbers

1. **Alcohol recovery fraction.** Unsourced, and it sets the make-up, the VOC and part of the
   energy. The single most valuable number to find.
2. **The 50 % solids, 58:42 alcohol:water cake** [3, col. 3, ln. 2–5] is a 1979 statement about
   conventional practice, used here for the dryer load of a modern line.
3. **Beer titre of 30 g/L** comes from a 2,000 L worked example [9, col. 7, ln. 15–20], not a
   plant.
4. **Yield of 0.60 g/g** is our arithmetic on one column of one table of 30 L fermentations
   [8, Table 11, col. 12, ln. 57 – col. 13, ln. 27], and the glucose charged comes from the
   medium of that example [8, col. 12, ln. 11–17].
5. **Capacity and location** are planning assumptions, and the plant derivation that used to
   bracket them has been withdrawn on licence grounds. The stills bottoms are equated with the
   beer water by the balance alone, which holds only while no other water enters the loop: a wet
   alcohol-recovery scrubber on the dryer vents would take water, and its make-up would add to the
   bottoms. **OPEN.**
6. **The 1977 nameplate and the import end-use split** come from [17], which the sourcing pass
   read and we could not re-open (the server refused the download on 2026-12-28). Both are
   context, and no balance rests on either.
7. **The stills duty** uses an assumed reflux ratio and a mean latent heat, with no column design.
8. **Agitator power and heat of fermentation** have no source at all.

## Open questions

- Clarify the beer or not, and if clarified, dilute and filter cold [1] or filter hot and
  undiluted [2, 4]? Between the diluted route of [1] and the undiluted route of [9] the alcohol in
  the loop differs by a factor of about nine — a whole-route comparison, about six-fold of it the
  dilution and about 1.4-fold the alcohol-to-water ratio each route demands. Whether the grade
  sold decides the choice is itself **OPEN**: no source read ties the dilution to a grade.
- What is the alcohol recovery, loss and make-up per tonne?
- Is there a plant-scale record of this route — throughput, capacity, alcohol inventory, fuel — on
  terms this library may publish from? EPA's federal records for the same facility are the first
  place to look; the state permit record may not supply a number here.
- How much water does the wet alcohol-recovery scrubber put into the loop? Its make-up is net
  water and would appear in the stills bottoms, on top of the beer water.
- Is potassium chloride used before precipitation, and what does it do to the alcohol demand and
  to the ash and potassium in the product?
- Broth rheology through the batch: the consistency index and flow index against gum
  concentration, and the resulting kLa and power. Only reconstituted-solution data were found
  openly [20, and the measurements collected in the sourcing pass].
- Heat of fermentation, oxygen uptake rate and the cooling duty.
- Does the dryer vent go to condensation, adsorption or a boiler, and what does each cost?
- Steam, power, cooling water and air per tonne — none exists in any openly licensed source.
- Property data: vapour–liquid equilibrium of isopropanol–water near the azeotrope is standard,
  but the effect of dissolved sugars, salts and polymer on the stills feed is not.
- Wastewater load: organic strength, potassium and nitrogen per tonne.

## Next deliverable

One block flow diagram of the no-dilution food-grade route — sterilisation, seed train,
fermentation, in-line pasteurisation, precipitation, two-stage pressing, drying, milling, and the
alcohol recovery loop closing on the precipitator — with the table of
§"Where the water and the alcohol actually leave" as its stream table, and the dilution variant
shown as an alternative. Fix the clarification decision and the alcohol recovery first.
Acceptance of this brief and any Project update remain with the maintainers. No automatic
progression to a process folder or to 3D.

## Source register

**The rule this register applies.** Everything in this library is published under CC BY 4.0, so a
source may only support a number here if its terms permit us to publish a figure derived from it
on those terms. In practice:

- **A numerical source** — one a quantity in this brief rests on — must have a stated basis in the
  table below that allows commercial reuse and adaptation of the *facts* taken from it (US
  government and public-domain material, CC BY, or a published patent disclosure used for its
  technical facts). Facts and quantities themselves are not protected; what the basis establishes
  is that we are not copying anything that is.
- **A source whose licence bars commercial use or derivatives**, or whose terms reserve copying
  (vendor literature, licensed standards, paywalled encyclopaedias and commercial databases), may
  be named and linked and may support a qualitative statement restated in our own words. It may
  **not** supply a figure this brief relies on. Where such a source held the only figure, the
  figure is marked **OPEN** instead of being carried — see the plant cross-check and [15], and the
  alcohol recovery fraction and [19]. A source is checked for a permissions statement at its
  repository of record before being placed in the first table: for a journal article that is the
  Europe PMC record where one exists, with Crossref's licence metadata as corroboration, not as the
  check on its own.
- **No table, figure, drawing or passage from any source is reproduced anywhere in this brief**,
  and every balance, ratio and per-tonne number is our own arithmetic from the cited quantities.

**Patent note.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state
that the text of a US patent is typically not subject to copyright restrictions, except where it
carries a notice under 37 CFR 1.71(d); no such notice was seen in the parts read. Only facts are
used, in our own words. This concerns copyright, not freedom to operate, which was not checked.

**Every patent figure carried here is cited by column and line.** The Google Patents page prints
the description as running text without the column and line numbers, so where an earlier version
of this brief rested a number on that page it gave only a section or an example; those patents
([2], [11], [12], [18]) were re-read from the patent PDF on 2026-12-28 and the locators replaced.
Line numbers are read from the printed margin markers of the scan, not counted from the top of
the column, because headings, tables and blank lines are numbered too.

### Numerical sources

| Key | Source | Read status and use | Reuse basis |
| --- | --- | --- | --- |
| 1 | [US 3,355,447](https://patents.google.com/patent/US3355447A/en), Kelco, 1967 | Columns 1–4 read from the patent PDF. Dilution to ≤1 %, preferably 0.5 %; 55:45 w/w alcohol:water; 170 °F for 20 min; beer 1–2 wt%. | Patent note |
| 2 | [US 4,135,979](https://patents.google.com/patent/US4135979A/en), Merck, 1979 | **Columns 1–4 read from the PDF on 2026-12-28**, replacing an earlier reading of the Google Patents page, which carries no column or line numbers. A beer of at least about 1 wt% gum filtered undiluted at at least about 112 °C, preferably 112–160 °C and most preferably 127–149 °C, held no longer than about 30 min (col. 2, ln. 39–50); for economic operation at least about 1.5 wt% gum, above about 4.0 % too viscous to filter (col. 2, ln. 52–57, and claim 2 at col. 4, ln. 33–35); filter aid used in every worked example (col. 3, ln. 9–12). A note here previously said this patent states no working concentration range; it does, at those lines, and the note has been withdrawn. | Patent note |
| 3 | [US 4,260,741](https://patents.google.com/patent/US4260741A/en), Merck, 1981 | Columns 1, 3, 4 read from the PDF. 2–3 volumes of alcohol; 85:15 constant-boiling mixture; press cake 50 % solids with 58:42 alcohol:water; drying and milling. | Patent note |
| 4 | [US 4,316,012](https://patents.google.com/patent/US4316012A/en), Talres Development, 1982 | Columns 2–4 read from the PDF. Isopropanol as the viscosity reducer at 0.25:1 to 0.95:1, most preferably 0.8:1; final alcohol at least 1.1× the water volume. | Patent note |
| 5 | [US 4,375,512](https://patents.google.com/patent/US4375512A/en), Merck, 1983 | Columns 9–11 read from the PDF. 3 % dextrose medium; 28–33 °C; 0.2–1.0 vvm; pH 6.0–7.5 on KOH; pasteurisation 75 °C/15 min; drying and milling. | Patent note |
| 6 | [US 4,119,546](https://patents.google.com/patent/US4119546A/en), Pfizer, 1978 | Columns 4–7 read from the PDF. 1–5 wt% carbohydrate; nitrogen, magnesium, citrate and trace metals; sulfite oxidation value 1.5–3.5 mmol O₂/(L·min); 30–96 h; broth ≥4,000 cP. | Patent note |
| 7 | [US 4,407,951](https://patents.google.com/patent/US4407951A/en), Standard Oil (Indiana), 1983 | Columns 7–9 read from the PDF. Operating window including 0.1–2 vvm (preferably 0.5–1); continuous operation at 0.18–0.80 wt% gum — the evidence that continuous is not the commercial route. | Patent note |
| 8 | [US 5,595,892](https://patents.google.com/patent/US5595892A/en), Shin-Etsu, 1997 | Columns 5, 11, 12 and 13 read from the PDF. Example 1: the two media, the production one charging 58 g/L of glucose with polypeptone 2, KH₂PO₄ 2 and MgSO₄·7H₂O 0.5 g/L (col. 5, ln. 23–29), cultured in a 30 L fermenter at pH 6.5–7.0 and 30 °C for two days (col. 5, ln. 31–36). Example 13 repeats it with another strain on Media 2, which also charges 58 g/L of glucose (col. 12, ln. 5–8 and ln. 11–17). Its result is one column of **Table 11, which runs from col. 12, ln. 57 to col. 13, ln. 27**: 48 h, 34.6 g/L of gum, 2.1 g/L of cells, 0.8 g/L of residual glucose. The rows of a patent table are set tighter than the numbered line grid of the column, so the table is located here by the lines its heading and its end fall on and the value by its row and column heading, not by a line number. From its columns we derive 0.51–0.70 g of gum per g of glucose consumed, 0.60 at Example 13. | Patent note |
| 9 | [US 6,194,564 B1](https://patents.google.com/patent/US6194564B1/en), Shin-Etsu, 2001 | Columns 3, 4, 7, 8 read from the PDF, line numbers taken from the printed margin markers of the scan. Testing Example 1: a 2,000 L fermentation at 30 g/L (col. 7, ln. 15–20); 70 °C for 30 min, then **480 L of beer with 720 L of aqueous isopropanol of 15 wt% water** (col. 7, ln. 31–35) — the 1.5 vol/vol and the 85 wt% strength that the water balance above rests on; press to 60 then 45 wt% liquid (col. 7, ln. 46–58); vacuum drying 40–65 °C at 40–100 torr for 3.5 h (col. 7, ln. 65 – col. 8, ln. 2); drying not above 80 °C (col. 4, ln. 16–20), with a comparative example dried above 85 °C whose grains would not dissolve in brine (col. 8, ln. 41–53). | Patent note |
| 10 | [US 6,139,895](https://patents.google.com/patent/US6139895A/en), Monsanto, 2000 | Columns 2 and 5 read from the PDF. Beer normally 10–150 g/L and heat treatment 50–100 °C for 5–60 min (col. 2, ln. 38–42); a named plant's in-line example at about 110 °C for 30 s (col. 5, ln. 44–47) and 2.5 volumes of a solution of about 85 wt% isopropanol (col. 5, ln. 48–51); dried to 87–93 % solids and milled through 40 mesh (col. 5, ln. 52–55). | Patent note |
| 11 | [US 5,493,015](https://patents.google.com/patent/US5493015A/en), Shin-Etsu, 1996 | **Columns 1 and 2 read from the PDF on 2026-12-28**, replacing an earlier reading of the Google Patents page. Conventional practice is 1 to 3 times the volume of the broth in isopropanol (col. 1, ln. 29–32); the used isopropanol can be recovered and purified by distillation (col. 2, ln. 31–33) — stated without any recovery figure. | Patent note |
| 12 | [US 4,299,825](https://patents.google.com/patent/US4299825A/en), Celanese, 1981 | **Columns 1 and 5 read from the PDF on 2026-12-28**, replacing an earlier reading of the Google Patents page. A typical raw broth is 0.5–4 wt% polysaccharide with salts, unreacted carbohydrate and cells (col. 1, ln. 34–38); the insoluble solids removed by filtration are about 20 wt% of the solids of the raw broth (col. 5, ln. 1–4). | Patent note |
| 13 | [21 CFR 172.695](https://www.govinfo.gov/content/pkg/CFR-2023-title21-vol3/xml/CFR-2023-title21-vol3-sec172-695.xml) (GPO, rev. 2023-04-01) | Read in full. Route definition, freedom from viable cells, 750 ppm isopropanol, the 1 % gum in 1 % KCl viscosity test, pyruvic acid identity test. | US federal regulation, a US government work in the public domain |
| 14 | Commission Regulation (EU) No 231/2012, Annex, entries E 415 and E 418, as adopted ([consolidated copy](https://www.legislation.gov.uk/eur/2012/231/annex/division/166/adopted)) | Both entries read. E 415 definition and purity criteria used above; E 418 read only to confirm gellan shares the route. | © European Union, reuse with attribution under Commission Decision 2011/833/EU; the copy linked is the UK assimilated-law text, Crown copyright under the Open Government Licence v3.0. Facts restated in our own words; no entry text reproduced |
| 16 | [Xanthan Gum, Handling/Processing, Technical Evaluation Report](https://www.ams.usda.gov/sites/default/files/media/TRXanthanGumHandling042216.pdf), USDA Agricultural Marketing Service / National Organic Program, 22 April 2016, compiled for the NOP by ICF International | Process sections read (lines 94–111, 354–413, 615). Carbon source, 100 h at 25–34 °C near pH 7, pasteurisation 80–130 °C, three volumes of isopropanol, the ~30 % saving from added salt, distillation and reuse. | A US government publication, free to use; its own process statements cite copyrighted reviews, so we cite the report for the fact and reproduce none of its text. **Its Figure 2 must not be reproduced** |
| 17 | [USITC Publication 4411](https://www.usitc.gov/publications/701_731/pub4411.pdf), *Xanthan Gum from Austria and China*, Inv. 731-TA-1202–1203 (Final), July 2013 | Reported by the sourcing pass: the Commission's process description, the US producers, the end-use split of imports (Table IV-6), and the 10,000 t/y figure for the 1977 Okmulgee plant from hearing testimony. All US capacity and production data in it are redacted. **Not re-opened by us**, and the server refused our download on 2026-12-28; both figures taken from it are flagged in §"Weakest numbers". | US government work, public domain |
| 18 | [US 5,679,556](https://patents.google.com/patent/US5679556A/en), Shin-Etsu, 1997 | **Columns 1, 4, 6 and 9 read from the PDF on 2026-12-28**, replacing an earlier reading of the Google Patents page. The precipitant is isopropanol or aqueous isopropanol of **not less than 80 wt%** (col. 4, ln. 35–39), at a broth:solvent weight ratio of 1:1.0 to 1:1.5 (col. 4, ln. 41–44; col. 6, ln. 3–5), with a worked example on a 2,000 L fermentation using 86 wt% isopropanol at 1.1 times the weight of the fermented solution (col. 9, ln. 10–13); the spent non-solvent must be recovered for reuse, with no figure given (col. 1, ln. 52–61). It names ethanol only as an alternative non-solvent and **makes no comparison of the volumes needed**; the claim that ethanol needs more, previously attributed to it here, has been withdrawn. | Patent note |
| 20 | Mohd Sauid, Murugesan, Krishnaiah, Fakhru'l-Razi and Chuah (2013), *Enhancement of oxygen mass transfer and gas holdup using palm oil in stirred tank bioreactors with xanthan solutions as simulated viscous fermentation broths*, *BioMed Research International* 2013:409675, [10.1155/2013/409675](https://doi.org/10.1155/2013/409675) | **Full text read on 2026-12-28 from the Europe PMC JATS copy (PMC3847969).** Table 3: a Cooper-type kLa correlation fitted to xanthan solution with a Rushton turbine, valid for a gassed power input of 0.141 to 1.11 kW/m³. The vessel is a 5 L bench-top bioreactor at 4 L working volume with commercial food-grade gum at 0.25 % w/v, not a live fermentation; only the validity range and the form of the correlation are used, and no table or equation is reproduced. | **CC BY.** The permissions statement in the Europe PMC record (PMC3847969, checked 2026-12-28) reads that the article is open access and distributed under the Creative Commons Attribution License, permitting unrestricted use, distribution and reproduction in any medium provided the original work is properly cited; that statement names no version, and Crossref's licence metadata for the DOI records CC BY 3.0. Either way commercial reuse and adaptation are permitted, so it may carry a number. Attribution: Suhaila Mohd Sauid and co-authors, *BioMed Research International*, Hindawi, 2013 |
| 24 | [Gums, Handling/Processing, Technical Evaluation Report](https://www.ams.usda.gov/sites/default/files/media/GumsTRFinal20180130.pdf), USDA Agricultural Marketing Service, 30 January 2018 | Reported by the sourcing pass: world production about 100,000 t in 2014 with about 65 % into food, and the regulatory history of the additive. **Not re-opened by us.** | As [16] |

### Sources that may not carry a number

| Key | Source | Read status and use | Reuse basis |
| --- | --- | --- | --- |
| 15 | [Oklahoma DEQ Permit Memorandum 2016-1240-C (M-2)](https://applications.deq.ok.gov/permitspublic/storedpermits/6915.pdf), CP Kelco Okmulgee, dated 5 November 2020, 61 pp. | Pages 1–3 and 10–17 read from the PDF. Used **only** for the qualitative description of the site: the unit sequence and the closed alcohol distillation system (p. 2), alcohol-recovery devices on the dryer and tank-farm vents (pp. 1, 3), and the anaerobic plus biological effluent treatment (pp. 2, 12). Its alcohol throughputs, tankage, stills-wastewater rate, boiler gas and VOC inventory are **not carried**: the derivations an earlier version of this brief made from them (plant alcohol:water ratio, site capacity, site fuel per tonne, dryer vent load) have been withdrawn and the quantities marked **OPEN**. | A state environmental agency's permitting record, public under the Oklahoma Uniform Environmental Permitting Act but offered under **no licence**: the agency's pages and the state portal carry a bare "Copyright ©State of Oklahoma" footer and no terms of use, open-data licence or reuse statement (deq.ok.gov → oklahoma.gov/deq.html, oklahoma.gov/about/policy-disclaimers.html, oklahoma.gov/about/copyright-and-protection-acts.html and data.ok.gov, all checked 2026-12-28). Reuse permission could not be established, so under the rule above it **may not supply a figure**: nothing is reproduced and no quantity here rests on it |
| 19 | Bajić, Vučurović, Dodić, Rončević, Grahovac and Dodić (2018), *The biotechnological production of xanthan on vegetable oil industry wastewaters. Part II: Kinetic modelling and process simulation*, *Chem. Ind. Chem. Eng. Q.* **24**(2) 127–137, [10.2298/CICEQ170310004B](https://doi.org/10.2298/CICEQ170310004B) | **The publisher's PDF was opened on 2026-12-28** and the relevant passage located at **p. 131**, in the process-simulation section: it reports a single-column ethanol recovery for reuse in the precipitation, within a SuperPro Designer model of a pilot-scale plant precipitating with ethanol on a vegetable-oil-wastewater medium. **The reported recovery, the column's dimensions, the modelled capacity and the solvent strength are deliberately not repeated here** — only the fact that such a figure exists, so a reader with the licence to use it can find it. An earlier version of this brief compared the modelled capacity with a commercial line as a ratio; that ratio is derived from the paper's own figure, so it too has been withdrawn. | **CC BY-NC-ND 4.0**, as recorded in the Crossref licence metadata for the DOI (checked 2026-12-28); the PDF itself carries no licence statement, neither the journal nor the DOISerbia article page states one, and the article has no PMC copy — the NCBI PMC ID converter answers "Identifier not found in PMC" for the DOI (checked 2026-12-28) — so there is no Europe PMC permissions statement to check against Crossref. NonCommercial and NoDerivatives are both incompatible with CC BY 4.0, so **nothing from it is quoted, adapted or relied on**, and the loop recovery stays **OPEN** |
| 21 | [Kirk-Othmer, commercial gums](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2); [Ullmann's, Polysaccharides §11](https://doi.org/10.1002/14356007.a21_a25.pub2) | **Not accessed.** Known only through the summaries in #713. Pointers for a reader with access; no number in this brief comes from either. | © Wiley, all rights reserved |
| 22 | [CP Kelco, Plant Information — Okmulgee](https://www.cpkelco.com/wp-content/uploads/2020/09/CPK_Website_Okmulgee-Plant-Information-Sheet_10-2020.pdf), PLD-03, 17 September 2020 | Reported by the sourcing pass. Used only for the step sequence (fermentation, precipitation, drying, milling, packaging), the two products of the site and the 1977 commissioning. No quantity in it is used. | © CP Kelco, all rights reserved. Vendor literature: nothing reproduced, and no figure here rests on it |
| 23 | Fufeng Group Limited (HKEX 0546) and the other Chinese producers, annual reports | Reported by the sourcing pass as a nameplate capacity for scale context. **Its figures have been withdrawn from this brief**: a listed company's annual report is published all rights reserved, so under the rule above it may not supply a number, and the capacity of a current plant is **OPEN**. Named only so a reader knows where such figures are published. | © the issuer, all rights reserved; nothing reproduced and no figure here rests on it |
| — | EFSA, re-evaluation of xanthan gum (E 415), 2017 | Read in the sourcing pass; gives commercial batch ranges inside the specification limits of [14]. Not relied on above. | CC BY-ND: the no-derivatives term is incompatible with this library's licence, so it supports nothing here |

Patent legal status and freedom to operate were not checked.
