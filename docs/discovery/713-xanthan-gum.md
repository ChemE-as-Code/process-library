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

**Answer: the broth water is the whole water balance, and the only question that matters is
whether the beer is diluted before the gum is precipitated. Dilution does not consume water so
much as it multiplies the alcohol inventory and the distillation duty that remove that water
again.**

The fermenter leaves a few per cent of a strongly shear-thinning gum in water — 0.5 to 4 wt%
across the art [12, col. 1, ln. 33–35], 10 to 150 g/L in one account of normal practice
[10, col. 2, ln. 38–41]. Nothing downstream adds
water of consequence; the alcohol brings in 15 wt% water of its own. All of that water has to
leave through the alcohol-recovery stills, because the precipitant and the water are miscible.
So:

1. **Fermentation sets the water entering the loop.** At a titre of 30 g/L [9, col. 7, ln. 16–29]
   the plant carries about 33 m³ of broth per tonne of gum solids.
2. **Any dilution before clarification multiplies that water, and with it the alcohol.** The
   original Kelco route diluted the beer from its usual 1–2 wt% (typically 1.5 wt%) to **not more
   than 1 wt%, preferably about 0.5 wt%**, with cold water after pasteurisation, so that the beer
   could be filtered with a filter aid; it then precipitated with isopropanol **in excess of the
   water present, at about 55 parts alcohol to 45 parts water by weight** [1, col. 2, ln. 62 –
   col. 3, ln. 32]. The alcohol demand is pinned to the water, so a three-fold dilution is a
   three-fold alcohol flow.
3. **Modern recovery avoids the dilution instead.** Later patents either filter the beer hot and
   undiluted at 112–160 °C [2, col. 2, ln. 44–57], add isopropanol itself as the viscosity
   reducer before solids removal at about 0.8 volumes per volume of beer [4, col. 2, ln. 55–63],
   or skip clarification and precipitate straight from the pasteurised beer [9, 10].

What this costs, on our own arithmetic, per tonne of product:

| Route | Water handled | Isopropanol in the loop |
| --- | ---: | ---: |
| Dilute to 0.5 wt% then 55:45 w/w alcohol:water [1] | 180 t of liquor (150 t of dilution water) | 219 t |
| Dilute to 1.0 wt% then 55:45 w/w [1] | 90 t of liquor (60 t of dilution water) | 109 t |
| No dilution, 1.5 vol of 85 wt% IPA per vol of beer [9] | 30 t of beer + 5.6 t with the alcohol | 32 t |
| No dilution, 2.5 vol of 85 wt% IPA per vol of beer [10] | 30 t of beer + 9.3 t with the alcohol | 53 t |

Basis: 1 t of product at an **ASSUMED** 10 wt% water (so 900 kg of gum solids), beer at 30 g/L
[9], beer density **ASSUMED** 1.0 kg/L and 85 wt% aqueous isopropanol **ASSUMED** 0.83 kg/L. The
first two rows apply the 55:45 weight ratio of [1] to the water in the diluted liquor; the last
two scale the patents' own volume ratios.

**A seven-fold difference in the dominant utility consumer turns on one decision.** That decision
is what grade the plant sells: clarity for a food or pharmaceutical grade is bought by removing
cells, and removing cells from a 3 wt% xanthan broth is what forces the dilution.

### Where the water and the alcohol actually leave

Per tonne of product, for the no-dilution case at 1.5 volumes of 85 wt% alcohol [9], with the
press cake taken as **50 % solids with its retained liquid an approximately 58:42 mixture of
alcohol and water** [3, col. 3, ln. 2–5]:

| Stream | Mass | Where it goes |
| --- | ---: | --- |
| Gum solids | 900 kg | product |
| Water with the product | 100 kg | product (**ASSUMED** 10 wt%; the EU limit is 15 % [14]) |
| Alcohol in the press cake | 522 kg | evaporated in the dryer, recovered from the dryer vent |
| Water in the press cake | 378 kg | 278 kg evaporated, 100 kg stays in the product |
| Mother liquor | 31.2 t alcohol + 34.3 t water (48 wt% alcohol) | alcohol recovery stills |
| Stills bottoms | about 34 t of water | effluent, with residual sugar, salts and lysed cells |

Three consequences for a first flowsheet:

- **The dryer is a solvent dryer, not an air dryer.** It raises roughly half a tonne of
  isopropanol vapour per tonne of product. The permit for the US plant confirms this is where the
  solvent goes: the A and B dryers account for 378 of the site's 466 t/y of baseline VOC after
  control, and the A dryers alone would emit **7,380 t/y of VOC uncontrolled** [15, pp. 14, 16–17].
  Our 0.58 t of alcohol per tonne of gum solids and that uncontrolled figure — 0.75 t/t at the
  capacity derived below — agree within 30 %. Drying must therefore be inerted, with condensation or adsorption
  on the vent; the site has used carbon adsorption and now a two-stage recovery scrubber
  designed for at least 98 % recovery [15, pp. 1, 3].
- **The stills carry the whole water balance.** About 34 t of water per tonne of product leaves
  as distillation bottoms. Nothing else of that size leaves the battery limits.
- **The still duty, not the fermenter, is likely to dominate the energy.** Returning the mother
  liquor from about 48 wt% to 85 wt% alcohol means boiling roughly 37 t of distillate per tonne
  of product; at an **ASSUMED** reflux ratio of 1 to 2 and an **ASSUMED** mixture latent heat of
  about 0.9 MJ/kg, that is **67–100 GJ per tonne of product**. This is our own estimate and is
  deliberately crude, but see the plant cross-check below before discounting it.

### Cross-check against a real plant

The Oklahoma DEQ permit memorandum for the Okmulgee plant [15] gives, for the 2015/16 baseline:
concentrated alcohol throughput **168,429,445 gal/yr** and spent alcohol **251,058,740 gal/yr**
through the tank farm (p. 11), and **237,640 gal/day** of stills wastewater (p. 12). Our
derivations from those three numbers:

- Spent minus concentrated is **313,000 m³/yr**; the stills wastewater is **328,000 m³/yr**. The
  two agree within 5 %. That is the water the beer brings into the alcohol loop leaving again as
  stills bottoms — the water balance of the preceding section, closed on a real plant.
- **The ratio of concentrated alcohol to the water it must carry is 1.94 volumes.** This is
  independent of any capacity assumption, because both numbers come from the same permit. It
  falls between the 1.5 volumes of [9] and the 2.5 volumes of [10], and well below the three
  volumes a US government review reports for complete precipitation [16, lines 399–400].
- With an **ASSUMED** 30 g/L beer and all stills water taken as beer water, the baseline implies
  about **9,900 t/y of gum** (8,200 t/y at 25 g/L, 11,500 t/y at 35 g/L). The only public
  nameplate for the site is the **10,000 t/y** of the original 1977 plant, stated in testimony
  [17]. The agreement is a coincidence of a lightly loaded plant and a rough assumption, but it
  does bound the scale.
- Boiler gas at the same baseline is **1,348.32 MMscf/yr at 1,020 Btu/scf** [15, p. 11], i.e.
  about 1.45 PJ/yr, or **126–177 GJ per tonne of gum** over that capacity range. Our stills
  estimate of 67–100 GJ/t is the same order as the whole site's fuel. Alcohol recovery is the
  plant's energy bill. (The site also makes gellan, runs a wastewater plant and burns digester
  biogas, so this is a bound, not an allocation.)
- The precipitation is **not** preceded by a three-fold dilution at this plant: at 1.94 volumes
  of alcohol per volume of water, a dilution to 0.5 wt% would need an alcohol inventory several
  times the permitted throughput.

**OPEN:** how much alcohol is lost rather than recycled. No patent read here gives a recovery
fraction; two only state that the spent alcohol is distilled and reused, without numbers
[11, col. 2, ln. 31–33; 18]. The permit gives design efficiencies for the vent devices (at least 98 % on the new
scrubber, 99.64 % on one condenser, 98 % on the tank-farm scrubber) and a facility VOC cap of
**721.3 t/y** [15, pp. 1, 3, 10], but a site cap is not a per-tonne loss. The only published
recycle number found in an openly licensed source is **93.36 % of the ethanol** in a simulated
21 t/y plant [19], which is far too small to transfer. At the circulating inventories above,
every 1 % of loss is 320–530 kg of isopropanol per tonne of product, so this number governs the
inventory. **It must be sourced or measured before any LCI is published.**

## Operations for the first flowsheet

1. **Medium preparation and sterilisation.** Glucose syrup, an organic or inorganic nitrogen
   source and mineral salts. Worked compositions: glucose 58 g/L with peptone 2, KH₂PO₄ 2 and
   MgSO₄·7H₂O 0.5 g/L [8, col. 11, ln. 11–17]; dextrose 3.0 % with disodium phosphate,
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
   70 °C for 30 min [9, col. 7, ln. 32–33], or in line at about 110 °C for 30 s with added
   caustic potash [10, col. 5, ln. 43–48]. This is the step that delivers "free of viable cells"
   [13, §172.695(c); 14 requires absence in 1 g].
5. **Clarification — the optional step.** Hot filtration with a filter aid, undiluted, at
   112–160 °C [2]; or dilution and cold filtration [1]; or none at all [9, 10]. **This is the
   decision of §"the question this brief was asked".**
6. **Precipitation.** Aqueous isopropanol at 85 wt% is the industrial working fluid — a
   constant-boiling 85:15 mixture [3, col. 3, ln. 13–15] — at 1.5 [9] to 2.5 [10] volumes per
   volume of beer. Potassium chloride before precipitation is reported to cut the alcohol demand
   by about 30 % [16, lines 401–403]. Whether the US plant does this was not established here, and
   the potassium would report to the product ash and to the effluent.
7. **Pressing.** One or two stages. A worked pilot chain: press to 60 wt% liquid, re-slurry in an
   equal weight of 85 wt% alcohol, press again to 45 wt% liquid [9, col. 7, ln. 46–59]; the
   conventional cake is about 50 % solids [3].
8. **Drying and milling.** Below 80 °C [9, col. 4, ln. 16–22]; worked examples use a steam oven
   at 55–60 °C [3, col. 4, ln. 3–7; 5, col. 10, ln. 17–19] or a conical vacuum dryer at
   40–65 °C and 40–100 torr for 3.5 h [9, col. 7, ln. 65 – col. 8, ln. 3]. Drying above 85 °C
   destroys saline solubility [9, col. 8, ln. 63–64]. Milling to a stated mesh; 40 mesh in one
   commercial example [10, col. 5, ln. 51–56].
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
recovery line. The capacity is the only public nameplate for a western plant [17] and is bracketed
by our derivation from [15]. For scale: one Chinese producer states a designed xanthan capacity of
80,000 t/y across two bases, at 95 % utilisation [23]; a companion US government review puts world
production at about 100,000 t in 2014, roughly 65 % of it into food [24].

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
30 g/L [9]; yield **0.60 g of gum per g of glucose consumed**, derived by us from a worked
fermentation that reports gum, cells and residual glucose together — 34.6 g/L of gum and 0.8 g/L
of residual glucose from 58 g/L charged [8, Table 11, Ex. 13]; residual glucose **ASSUMED**
1 g/L.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Glucose (as syrup solids) | 1,530 | Product (900 kg gum + 100 kg water) | 1,000 |
| Process water with the medium | about 28,500 | Stills bottoms to effluent | about 34,000 |
| Nitrogen source, salts, caustic potash | **OPEN** | Fermenter off-gas (CO₂, biogenic) | **OPEN** |
| Air (sterile) | see below | Dryer vent, after recovery | small |
| Isopropanol make-up | **OPEN** (0.3–0.5 t per 1 % loss) | Cells and debris, if clarified | **OPEN** |
| Water with the 85 wt% alcohol | 5,600 | | |

The balance does not close: the nitrogen and salt charges, the cell yield, the carbon dioxide and
the alcohol loss are all open. It is published as a frame, not as a closed balance. The glucose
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
| Glucose | 1.82 kg/kg (yield 0.55) | 1.70 kg/kg of gum solids, derived from [8] |
| Isopropanol circulating | 2.5 kg/kg | **32–53 kg/kg**, from [9, 10] and corroborated by [15] |
| Isopropanol make-up | 0.075 kg/kg at 97 % recovery | 0.32–0.53 kg/kg per 1 % of loss; recovery **OPEN** |
| Steam heat | 5 kWh/kg | our stills estimate alone is 19–28 kWh/kg; site fuel is 35–49 kWh/kg |
| Electricity | 3.5 kWh/kg | **OPEN**; aeration and agitation unsourced |

The circulating alcohol is understated by more than an order of magnitude, and the energy by
roughly a factor of four to ten. Correcting it is worth a separate issue.

**Supply chain in this library,** for the ASSUMED 10,000 t/y:

| Feed | Supplier | Fit |
| --- | --- | --- |
| Glucose syrup, about 15,300 t/y of solids | `glucose-corn-wet-milling` (open background) | **Partial.** A background activity, not a process folder. The syrup strength and the dextrose equivalent are **OPEN**. |
| Isopropanol make-up | `isopropanol-1` | **Fits on chemistry.** The quantity depends on the loss, which is OPEN. Water content of the purchased grade must suit an 85 wt% working fluid. |
| Potassium hydroxide for pH control | `potassium-hydroxide-1` | **Fits.** Quantity **OPEN**: it is set by the acid groups formed, which no source read quantifies per tonne. |
| Potassium chloride, if used before precipitation | `potassium-chloride-1` | **Fits.** Quantity **OPEN**. |
| Sterile air and oxygen | `asu-1`, `utility-instrument-air` | **Check.** Fermenter air is compressed and sterile-filtered, not instrument air. |
| Steam, cooling water, effluent treatment | `utility-steam-ng-boiler`, `utility-cooling-tower`, `utility-wwtp` | **Fits in kind.** The effluent is a high-strength organic stream; `wwtp-adm1` is the closer model for the anaerobic stage [15, p. 12]. |
| Ethanol, for an EU-style variant | `ethanol-1`, `bioethanol-1` | **Variant only.** Ethanol is reported in the patent literature to need a larger volume of precipitant than isopropanol [18], and US food grade must use isopropanol [13]. |

Neighbouring fermentation folders — `lactic-acid-1`, `l-lysine-1`, `penicillin-g-1` — already
carry seed trains, sterilisation and batch recipes that a xanthan folder should reuse rather than
re-derive.

## Hazards

- **Isopropanol is the dominant hazard and the dominant inventory.** The named plant holds two
  125,000 gal tanks of concentrated alcohol plus 390,000 gal of spent and settling vessels
  [15, p. 2]. A dryer raising half a tonne of alcohol vapour per tonne of product is an inerting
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
2. **The 50 % solids, 58:42 alcohol:water cake** [3] is a 1979 statement about conventional
   practice, used here for the dryer load of a modern line.
3. **Beer titre of 30 g/L** comes from a 2,000 L worked example [9], not a plant.
4. **Yield of 0.60 g/g** is our arithmetic on one table of 30 L fermentations [8].
5. **Capacity and location** are planning assumptions; the derivation from [15] rests on an
   assumed titre and on treating all stills wastewater as beer water.
6. **The stills duty** uses an assumed reflux ratio and a mean latent heat, with no column design.
7. **Agitator power and heat of fermentation** have no source at all.

## Open questions

- Which grade: clarified food or pharmaceutical grade (and therefore dilution and filtration), or
  unclarified oilfield grade? The flowsheet changes by a factor of seven in alcohol duty.
- What is the alcohol recovery, loss and make-up per tonne?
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
shown as an alternative. Fix the grade and the alcohol recovery first. Acceptance of this brief
and any Project update remain with the maintainers. No automatic progression to a process folder
or to 3D.

## Source register

Licence basis: US patents and the Code of Federal Regulations are US government or public-domain
material; Oklahoma DEQ permit memoranda and USDA and USITC publications are public records; EU
regulations and EFSA opinions are not US public domain and are cited as facts in our own words
only; the CC BY papers are reusable with attribution. No table, figure or passage from any source
is reproduced.

| Key | Source | Read status and use |
| --- | --- | --- |
| 1 | [US 3,355,447](https://patents.google.com/patent/US3355447A/en), Kelco, 1967 | Columns 1–4 read from the patent PDF. Dilution to ≤1 %, preferably 0.5 %; 55:45 w/w alcohol:water; 170 °F for 20 min; beer 1–2 wt%. |
| 2 | [US 4,135,979](https://patents.google.com/patent/US4135979A/en), Merck, 1979 | Reported by the sourcing pass; cited here for hot undiluted filtration at 112–160 °C and the 1.5–4 wt% working range. **Not re-opened by us.** |
| 3 | [US 4,260,741](https://patents.google.com/patent/US4260741A/en), Merck, 1981 | Columns 1, 3, 4 read from the PDF. 2–3 volumes of alcohol; 85:15 constant-boiling mixture; press cake 50 % solids with 58:42 alcohol:water; drying and milling. |
| 4 | [US 4,316,012](https://patents.google.com/patent/US4316012A/en), Talres Development, 1982 | Columns 2–4 read from the PDF. Isopropanol as the viscosity reducer at 0.25:1 to 0.95:1, most preferably 0.8:1; final alcohol at least 1.1× the water volume. |
| 5 | [US 4,375,512](https://patents.google.com/patent/US4375512A/en), Merck, 1983 | Columns 9–11 read from the PDF. 3 % dextrose medium; 28–33 °C; 0.2–1.0 vvm; pH 6.0–7.5 on KOH; pasteurisation 75 °C/15 min; drying and milling. |
| 6 | [US 4,119,546](https://patents.google.com/patent/US4119546A/en), Pfizer, 1978 | Columns 4–7 read from the PDF. 1–5 wt% carbohydrate; nitrogen, magnesium, citrate and trace metals; sulfite oxidation value 1.5–3.5 mmol O₂/(L·min); 30–96 h; broth ≥4,000 cP. |
| 7 | [US 4,407,951](https://patents.google.com/patent/US4407951A/en), Standard Oil (Indiana), 1983 | Columns 7–9 read from the PDF. Operating window including 0.1–2 vvm (preferably 0.5–1); continuous operation at 0.18–0.80 wt% gum — the evidence that continuous is not the commercial route. |
| 8 | [US 5,595,892](https://patents.google.com/patent/US5595892A/en), Shin-Etsu, 1997 | Example 1 and Table 11 read from the PDF. Medium, 30 °C, pH 6.5–7.0, 48 h; gum, cells and residual glucose together, from which we derive 0.51–0.70 g/g (0.60 at Ex. 13). |
| 9 | [US 6,194,564 B1](https://patents.google.com/patent/US6194564B1/en), Shin-Etsu, 2001 | Columns 3, 4, 7, 8 read from the PDF. 2,000 L worked example at 30 g/L; 70 °C/30 min; 480 L beer with 720 L of 85 wt% alcohol; press to 60 then 45 wt% liquid; vacuum drying 40–65 °C. |
| 10 | [US 6,139,895](https://patents.google.com/patent/US6139895A/en), Monsanto, 2000 | Columns 2 and 5 read from the PDF. Beer normally 10–150 g/L, heat treatment 50–100 °C for 5–60 min; in-line example at 110 °C/30 s and 2.5 volumes of 85 wt% alcohol; dried to 87–93 % solids, milled through 40 mesh. |
| 11 | [US 5,493,015](https://patents.google.com/patent/US5493015A/en), Shin-Etsu, 1996 | Reported by the sourcing pass: conventional practice 1–3 volumes of alcohol; spent alcohol recovered by distillation, stated without numbers. **Not re-opened by us.** |
| 12 | [US 4,299,825](https://patents.google.com/patent/US4299825A/en), Celanese, 1981 | Reported by the sourcing pass: raw broth 0.5–4 wt% at 500–50,000 cP; the insoluble solids about 20 wt% of broth solids. **Not re-opened by us.** |
| 13 | [21 CFR 172.695](https://www.govinfo.gov/content/pkg/CFR-2023-title21-vol3/xml/CFR-2023-title21-vol3-sec172-695.xml) (GPO, rev. 2023-04-01) | Read in full. Route definition, freedom from viable cells, 750 ppm isopropanol, the 1 % gum in 1 % KCl viscosity test, pyruvic acid identity test. |
| 14 | Commission Regulation (EU) No 231/2012, Annex, entries E 415 and E 418, as adopted ([consolidated copy](https://www.legislation.gov.uk/eur/2012/231/annex/division/166/adopted)) | Both entries read. E 415 definition and purity criteria used above; E 418 read only to confirm gellan shares the route. Facts cited in our own words. |
| 15 | [Oklahoma DEQ Permit Memorandum 2016-1240-C (M-2)](https://applications.deq.ok.gov/permitspublic/storedpermits/6915.pdf), CP Kelco Okmulgee, dated 5 November 2020, 61 pp. | Pages 1–3 and 10–17 read from the PDF. Process description, alcohol tankage and throughput, stills wastewater, boiler gas, the VOC inventory by unit and the control efficiencies. All per-tonne figures derived from it are ours. |
| 16 | [Xanthan Gum, Handling/Processing, Technical Evaluation Report](https://www.ams.usda.gov/sites/default/files/media/TRXanthanGumHandling042216.pdf), USDA Agricultural Marketing Service / National Organic Program, 22 April 2016 | Process sections read (lines 94–111, 354–413, 615). Carbon source, 100 h at 25–34 °C near pH 7, pasteurisation 80–130 °C, three volumes of isopropanol, the ~30 % saving from added salt, distillation and reuse. Its process statements cite copyrighted reviews; we cite the report. Its Figure 2 must not be reproduced. |
| 17 | [USITC Publication 4411](https://www.usitc.gov/publications/701_731/pub4411.pdf), *Xanthan Gum from Austria and China*, Inv. 731-TA-1202–1203 (Final), July 2013 | Reported by the sourcing pass: the Commission's process description, the US producers, the end-use split of imports, and the 10,000 t/y figure for the 1977 Okmulgee plant from hearing testimony. All US capacity and production data are redacted. **Not re-opened by us.** |
| 18 | [US 5,679,556](https://patents.google.com/patent/US5679556A/en), Shin-Etsu, 1997 | Reported by the sourcing pass: aqueous isopropanol of not less than 80 wt% preferred, ethanol needing a larger volume; a 2,000 L worked fermentation and precipitation at 1.1 times the weight of the broth. **Not re-opened by us.** |
| 19 | Bajić et al. (2018), *Chem. Ind. Chem. Eng. Q.* 24(2) 127–137, [10.2298/CICEQ170310004B](https://doi.org/10.2298/CICEQ170310004B), CC BY 4.0 | Reported by the sourcing pass: a SuperPro flowsheet of a ~21 t/y plant with 93.36 % ethanol recovery. Cited only as the one openly licensed recycle figure, and only to say it is too small to transfer. |
| 20 | Mohd Sauid et al. (2013), *BioMed Research International* 2013:409675, [10.1155/2013/409675](https://doi.org/10.1155/2013/409675), CC BY | Reported by the sourcing pass: kLa correlation and 0.14–1.11 kW/m³ specific power in xanthan solutions, from a 5 L vessel with a commercial gum, not a live fermentation. |
| 21 | [Kirk-Othmer, commercial gums](https://doi.org/10.1002/0471238961.0721131902010918.a01.pub2); [Ullmann's, Polysaccharides §11](https://doi.org/10.1002/14356007.a21_a25.pub2) | **Not accessed.** Known only through the summaries in #713. Pointers for a reader with access; no number in this brief comes from either. |
| 22 | [CP Kelco, Plant Information — Okmulgee](https://www.cpkelco.com/wp-content/uploads/2020/09/CPK_Website_Okmulgee-Plant-Information-Sheet_10-2020.pdf), PLD-03, 17 September 2020 | Reported by the sourcing pass. Vendor document: used only for the step sequence (fermentation, precipitation, drying, milling, packaging), the two products of the site and the 1977 commissioning. No quantity in it. |
| 23 | Fufeng Group Limited (HKEX 0546), Annual Report 2025 | Reported by the sourcing pass: designed xanthan capacity 80,000 t/y at 95 % utilisation, plants in Inner Mongolia and Xinjiang. Used for scale context only. **Not re-opened by us.** |
| 24 | [Gums, Handling/Processing, Technical Evaluation Report](https://www.ams.usda.gov/sites/default/files/media/GumsTRFinal20180130.pdf), USDA Agricultural Marketing Service, 30 January 2018 | Reported by the sourcing pass: world production about 100,000 t in 2014 with about 65 % into food, and the regulatory history of the additive. **Not re-opened by us.** |

EFSA's 2017 re-evaluation of E 415 (CC BY-ND) was read in the sourcing pass and gives commercial
batch ranges inside the specification limits of [14]; it is not relied on above, because its
process description is qualitative and its licence forbids adaptation.

Facts are restated in our own words with their source, and every balance, ratio and per-tonne
figure is our own calculation from the numbers cited. Patent legal status and freedom to operate
were not checked.
