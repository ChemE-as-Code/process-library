# Pantothenic acid: calcium D-pantothenate by chemical synthesis

[Issue #1376](https://github.com/ChemE-as-Code/process-library/issues/1376) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: an entry can be built, at concept stage, for the chemical route.** Every
reaction step of that route has a published example with charges and a yield, so the reacting
species can be traced from the feeds to the salt. That is not a closed gate-to-gate balance, and
none is claimed here: only the condensation step is balanced below. The water, the acids, the
solvents and the liquors of the earlier steps are not quantified in the sources read, and no
source gives a duty, a steam rate or an electricity demand, so both the overall closure and the
utilities wait on work a person has to commission. The fermentation route is documented only down
to a pilot fermenter and a laboratory column, and the product it makes there is not the authorised
98 % additive.

- **Product: calcium D-pantothenate, solid, minimum 98 % on dry basis.** Free pantothenic acid is
  not the saleable form and is not an authorised EU feed additive [6], [7].
- **Reference quantity: 1,000 kg of that additive**, worth **901.7 kg of pantothenic acid**
  (*calculated*). Its active component is **980 kg of the salt**; what the other 20 kg is, is
  **OPEN**, so every balance below runs on the 980 kg, not on the tonne of product.
- **Route:** isobutyraldehyde and formaldehyde → hydroxypivaldehyde → DL-pantolactone →
  resolution to D-pantolactone → condensation with calcium β-alaninate.
- **Scale of the market:** about **6,000 t** of D-pantothenic acid and its salts in 2001, some
  80 % of it animal feed [1, col. 1]. A current figure is **OPEN**.

**ASSUMED** marks our own choices, *calculated* marks arithmetic done here, and **OPEN** marks
what we could not source. Numbers in brackets point to the [source register](#source-register).

## Decision

Take **calcium D-pantothenate made by the chemical route** as the reference case.

Three facts decide it.

1. **The free acid is not a product.** Calcium D-pantothenate is the commercially most important
   form of D-pantothenic acid; against the acid itself and the monovalent pantothenates it is more
   stable and less hygroscopic [1, col. 1]. The EU feed additive register carries the calcium salt
   (3a841) and D-panthenol (3a842), not the acid [6], [7].
2. **Only the D-enantiomer counts.** The dextrorotatory salt is biologically active, the
   levorotatory one is not, and the racemate has about half the potency of the D-form [5, col. 1].
   DL-calcium pantothenate is therefore a different product, not a grade of this one, and the EU
   entry names the D-salt.
3. **The authorised additive is made by chemical synthesis.** Both the 2014 authorisation and its
   2025 renewal characterise 3a841 as "produced by chemical synthesis" [6], [7]. Fermentation is a
   real alternative with a published pilot run [1], but the material it delivers in that patent is
   a blended feed supplement, not the 98 % substance (see [the fermentation
   alternative](#the-fermentation-alternative)).

## Products: the acid, the calcium salt and the provitamin

| | Free pantothenic acid | **Calcium D-pantothenate (selected)** | D-panthenol |
| --- | --- | --- | --- |
| Identity | C<sub>9</sub>H<sub>17</sub>NO<sub>5</sub>, CAS 79-83-4 | Ca[C<sub>9</sub>H<sub>16</sub>NO<sub>5</sub>]<sub>2</sub>, CAS 137-08-6 [6] | C<sub>9</sub>H<sub>19</sub>NO<sub>4</sub>, CAS 81-13-0 [6] |
| Molar mass, kg/kmol | 219.237 (*calculated*) | 476.536 (*calculated*) | 205.254 (*calculated*) |
| Stereochemistry | D only is active [5, col. 1] | D only; the racemate is a different product [5, col. 1] | D |
| Form | Not sold as such; the salt is preferred for stability and lower hygroscopicity [1, col. 1] | **Solid** [6] | **Liquid** [6] |
| Assay | — | **min. 98 % on dry basis** [6], [7] | min. 98 % on anhydrous basis, water < 1 % [6], [7] |
| Named impurity limit | — | **max. 0.5 % 3-aminopropionic acid** (β-alanine) [6], [7] | max. 0.5 % 3-aminopropanol [6] |
| Assay method | — | Potentiometric titration with perchloric acid and identification by specific optical rotation, Ph. Eur. monograph 0470 [6], [7] | Titration with perchloric acid and potassium hydrogen phthalate, with optical rotation and infrared, Ph. Eur. 0761 [6] |
| EU feed additive | none | **3a841**, all animal species, authorised to 19 November 2035 [7] | 3a842, drinking water only, to 19 November 2035 [7] |

The Ph. Eur. monographs are named by the regulation but were **not read**: they are not open
documents. The numerical limits of monograph 0470 (optical rotation range, loss on drying, heavy
metals, pH) are therefore **OPEN**, as is any merchant specification above 98 %, any food or
pharmacopoeial grade, and the particle size and bulk density of the solid.

### The reference quantity and its conversions

**1,000 kg of the additive**, dry, assay at the 98 % floor: **980 kg of calcium D-pantothenate**
and 20 kg of other matter, of which at most 5 kg may be β-alanine [6]. What the rest of those
20 kg is, and where it comes from, is **OPEN**: the sources read name only the two limits, not a
composition. The balances below therefore run on the 980 kg and say nothing about the other 20 kg.
A real plant would have to account for them before a tonne of product could be balanced.

| Conversion | Value, *calculated* |
| --- | ---: |
| Pantothenic acid per kg of calcium salt, 2 × 219.237 / 476.536 | **0.920 kg** |
| Calcium salt per kg of pantothenic acid, 476.536 / (2 × 219.237) | **1.087 kg** |
| Calcium in the salt, 40.078 / 476.536 | 8.41 wt% |
| Pantothenic acid in 1,000 kg of 98 % additive | **901.7 kg** |
| Pantothenic acid per kg of D-panthenol, 219.237 / 205.254 (molar) | 1.068 kg |

Any yield, price or footprint per tonne must name which of these three endpoints it means.

## Routes and demonstrated scale

| Route | Endpoint | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| Hydroxypivaldehyde + HCN → DL-pantolactone; resolution; condensation with calcium β-alaninate | Calcium D-pantothenate | Laboratory in every step read: 260 parts of hydroxypivaldehyde [3], 130 g of DL-pantolactone per resolution [4, Example 7], 4.6 mol of pantolactone in the condensation [2, Step 5]. Commercial deployment is attested only indirectly, through the EU authorisation of a chemically synthesised additive [6], [7]. | **Reference case** |
| The same, stopping at the racemate | DL-calcium pantothenate | 4.6168 mol of DL-pantolactone, assay yield 95.3 % [2, Step 5] | Not selected: about half the potency [5, col. 1], and not the authorised substance |
| Direct fusion of pantolactone with β-alanine at about 150 °C | Pantothenic acid | Reported as only 17 % complete, with decomposition above 200 °C [5, col. 1] | Not selected |
| Reaction of β-alanine, calcium hydroxide and the lactone in an aliphatic alcohol | Calcium pantothenate | A last step of three to six days [5, col. 1] | Not selected |
| Glucose fermentation by an engineered *B. subtilis*, then anion exchange, neutralisation with lime and drying | A feed supplement at 23–43 wt% D-pantothenate [1, Examples 2 to 4] | **2,000 L pilot fermenter**, 32 g/L in the broth after 48 h [1, Example 1]; downstream on 600 mL of resin [1, Examples 2 to 4] | Alternative, see below |
| Enzymatic resolution of DL-pantolactone (lactone hydrolases) | D-pantolactone | Not read: the patent found is a 27-page scan without a text layer, and its examples were not opened | **OPEN** |

**Why the resolution is the expensive step.** Classical practice makes a derivative of the
synthetic racemate with an optically active base, such as an alkaloid, and separates the isomers
from it [5, col. 2]. The cost per unit of active mass is higher for the D-salt than for the
racemate because the L-lactone must be made and then unmade [5, col. 1].

## Process and boundary

**Inside the gate:** the aldol addition, the cyanohydrin reaction and its hydrolysis, solvent
recovery, the resolution with its racemisation loop and resolving-agent recovery, the β-alanine
train from acrylonitrile, the double decomposition to the calcium salt, the azeotropic drying, the
condensation in methanol, filtration of sodium chloride, methanol removal and drying.

**Outside:** isobutyraldehyde, formaldehyde, hydrogen cyanide or sodium cyanide, acrylonitrile,
ammonia, caustic soda, calcium chloride, hydrochloric acid, methanol, isoamyl alcohol and the
resolving agent; utilities; salt and liquor treatment; packaging and use.

| Item | Value and source |
| --- | --- |
| Aldol | Isobutyraldehyde, formalin and triethylamine 1.1 : 1 : 0.04 mol, two loop reactors at 363 K, about 1 h (`neopentyl-glycol-1`, from US 4 855 515 A) |
| Cyanohydrin | 10–20 °C, pH 8.2–9.2, HCN in 10 % excess, generated in situ from 30 % sodium cyanide and 37 % hydrochloric acid; the example runs at 18 °C and pH 8.7 with a 70 min addition [3, cols. 1–3] |
| Lactonisation | Excess concentrated (37 %) hydrochloric acid, 100–105 °C for 20–30 min, then partial neutralisation to pH 4 with ammonia [3, cols. 2–3] |
| Lactone recovery | Azeotropic distillation of water with isoamyl alcohol at about 10 mmHg, filtration of the salts, rectification at about 14 mmHg to 98 % pantolactone [3, col. 4] |
| Resolution | Sodium D,L-pantoate at pH 8.8 plus 0.52 mol of (−)-3-aminomethylpinane hydrochloride per mol of lactone; the D-pantoate salt crystallises, the lactone is regenerated with sulfuric acid and recrystallised from diisopropyl ether [4, Example 7] |
| Racemisation | The recovered L-pantolactone is heated with 50 % caustic soda at 133 °C for 2 h until the rotation disappears, and the alkaline DL-pantoate solution goes to the next batch [4, Example 7] |
| Resolving agent | 96 % of the base is recovered as its hydrochloride and reused; losses about 3.1 % per separation, DL-pantolactone losses about 3.3 %, constant over nine repetitions [4, cols. 9–10] |
| β-Alanine | Acrylonitrile into 28–30 % aqueous ammonia at 100–110 °C, 2 h addition and 1 h more; the nitrile is distilled at 40–60 °C and 40 mmHg, 62 % on acrylonitrile [2, Step 1] |
| Hydrolysis | 10 % excess of 50 % caustic soda, addition at up to 80 °C, then 95 °C for 1 h; ammonia and most of the water are driven off [2, Step 2] |
| Calcium salt | 0.5 mol of calcium chloride per mol of sodium β-alaninate in denatured ethanol, 60–65 °C for 1 h; the water leaves as its ethanol azeotrope at 78.2 °C and the solid is taken up in methanol and filtered free of sodium chloride [2, Steps 3 and 4] |
| Condensation | D-pantolactone as a 70 % methanol solution into the anhydrous calcium β-alaninate, 55–65 °C for 6–12 h; assay yield **95.3 %** on both starting materials [2, Step 5] |
| Finishing | Cooling, filtration of sodium chloride, methanol removal, drying [2, col. 5] |

The 95.3 % is an assay yield on a racemic batch. Reading it as the D-yield is **ASSUMED**; the two
enantiomers react alike, but no example on D-pantolactone was found.

## Reactions

1. (CH<sub>3</sub>)<sub>2</sub>CHCHO + CH<sub>2</sub>O → HOCH<sub>2</sub>C(CH<sub>3</sub>)<sub>2</sub>CHO (aldol, to hydroxypivaldehyde)
2. HOCH<sub>2</sub>C(CH<sub>3</sub>)<sub>2</sub>CHO + HCN → C<sub>6</sub>H<sub>11</sub>NO<sub>2</sub> (the cyanohydrin) [3]
3. C<sub>6</sub>H<sub>11</sub>NO<sub>2</sub> + H<sub>2</sub>O + HCl → C<sub>6</sub>H<sub>10</sub>O<sub>3</sub> + NH<sub>4</sub>Cl (the cyanohydrin to DL-pantolactone) [3]
4. CH<sub>2</sub>=CHCN + NH<sub>3</sub> → H<sub>2</sub>NCH<sub>2</sub>CH<sub>2</sub>CN [2]
5. H<sub>2</sub>NCH<sub>2</sub>CH<sub>2</sub>CN + NaOH + H<sub>2</sub>O → H<sub>2</sub>NCH<sub>2</sub>CH<sub>2</sub>COONa + NH<sub>3</sub> [2]
6. 2 H<sub>2</sub>NCH<sub>2</sub>CH<sub>2</sub>COONa + CaCl<sub>2</sub> → Ca(C<sub>3</sub>H<sub>6</sub>NO<sub>2</sub>)<sub>2</sub> + 2 NaCl [2]
7. Ca(C<sub>3</sub>H<sub>6</sub>NO<sub>2</sub>)<sub>2</sub> + 2 C<sub>6</sub>H<sub>10</sub>O<sub>3</sub> → Ca[C<sub>9</sub>H<sub>16</sub>NO<sub>5</sub>]<sub>2</sub> [2]

Reaction 7 adds the lactone to the amine and releases nothing: 130.143 + 89.094 = 219.237, so
pantothenic acid is the sum of its two halves.

Reaction 3 is written with its **net** water. Hydrolysing the nitrile to the acid takes two moles
and closing the lactone gives one back, so one mole of water is consumed per mole of pantolactone;
the patent runs the step in a large excess of water and hydrochloric acid, and neither that excess
nor the acid left over is quantified here.

Molar masses in kg/kmol (*calculated* from the atomic weights): calcium D-pantothenate 476.536,
pantothenic acid 219.237, pantolactone 130.143, β-alanine 89.094, calcium β-alaninate 216.250,
hydroxypivaldehyde 102.133, isobutyraldehyde 72.107, formaldehyde 30.026, acrylonitrile 53.064,
hydrogen cyanide 27.026, ammonia 17.031, sodium hydroxide 39.997, calcium chloride 110.978,
sodium chloride 58.440, ammonium chloride 53.489.

## Balance: 980 kg of contained calcium D-pantothenate

**Basis: 980.0 kg of calcium D-pantothenate, 2.05651 kmol** (*calculated*) — the active component
of 1,000 kg of additive at the 98 % floor, **not** the tonne of saleable product.

The two are not interchangeable. The other 20 kg of that tonne is unidentified: at most 5 kg of it
may be β-alanine [6], and the rest is **OPEN**. Whether those 20 kg arrive with the feeds counted
here, are added later, or are water the drier left behind is therefore **OPEN** too, so no figure
below may be read as a demand per tonne of product. **Only the condensation step is balanced.**
The overall gate-to-gate closure around the plant is **OPEN**: the water, hydrochloric and
sulfuric acids, solvents, wash liquors and the drying losses of the earlier steps are not
quantified in the sources read.

### The condensation step, closed

1. Pantolactone at stoichiometry: 2 × 2.05651 = 4.11302 kmol
2. At the 95.3 % assay yield [2]: 4.31586 kmol fed, 561.68 kg, and the same kmol of β-alanine,
   fed as 2.15793 kmol of the calcium salt, 466.65 kg
3. Unconverted, 4.7 % of each feed: **0.20284 kmol of pantolactone**, 26.40 kg, and
   **0.10142 kmol of calcium β-alaninate**, 21.93 kg. The calcium salt carries two β-alanine
   units, so those 0.10142 kmol are the 0.20284 kmol of β-alanine equivalents that match the
   lactone mole for mole.

| Stream, kg per 980 kg of calcium D-pantothenate | In | Out |
| --- | ---: | ---: |
| D-pantolactone | 561.68 | |
| Calcium β-alaninate | 466.65 | |
| Calcium D-pantothenate made | | 980.00 |
| Pantolactone to the liquor | | 26.40 |
| Calcium β-alaninate to the liquor | | 21.93 |
| **Total** | **1,028.33** | **1,028.33** |

**Closure residual: 0.00 kg, for this step alone.** Methanol is a solvent on both sides and is
left out. **ASSUMED:** everything not converted leaves in the liquor and nothing is recovered. The
liquor volume, its methanol content and the solvent loss are **OPEN**. The salt made here is the
active component; what else the dried, packed additive carries is **OPEN**, so this table does not
close around the product.

### Back through the chain

These are demands of the reacting species only, each carried back through one published yield.
They do not balance: the acids, water, solvents and salt liquors of each step are missing, so the
rows below are a cascade, not a closure.

| Step | Factor and source | Demand per 980 kg of calcium D-pantothenate, *calculated* |
| --- | --- | ---: |
| Resolution with racemisation recycle | 62 g of fresh DL-pantolactone per 54.5 g of pure D-pantolactone at steady state [4, Example 7] | **638.97 kg** DL-pantolactone |
| Pantolactone from hydroxypivaldehyde | 92 % on hydroxypivaldehyde [3, col. 4] | **545.06 kg** hydroxypivaldehyde |
| Cyanide | stoichiometric plus the 10 % excess [3] | 144.23 kg HCN consumed, **158.65 kg** fed |
| Aldol | 90.6 % on isobutyraldehyde and 87 % on formaldehyde (`neopentyl-glycol-1`) | **424.74 kg** isobutyraldehyde, **184.18 kg** formaldehyde (368 kg of 50 % formalin) |
| β-Alanine from acrylonitrile | 62 % [2, Step 1] | **369.38 kg** acrylonitrile, 73.50 kg ammonia consumed |
| Hydrolysis | 10 % excess caustic [2, Step 2] | **189.88 kg** sodium hydroxide; 73.50 kg ammonia released |
| Double decomposition | 0.5 mol calcium chloride per mol [2, Step 3] | **239.48 kg** calcium chloride; 252.22 kg sodium chloride made |

So one tonne of the **contained salt** takes roughly **0.43 t of isobutyraldehyde, 0.19 t of
formaldehyde, 0.16 t of hydrogen cyanide, 0.38 t of acrylonitrile, 0.19 t of caustic soda and
0.24 t of calcium chloride**, and makes at least **0.26 t of sodium chloride** and, if all the
nitrogen of the cyanohydrin ends there, **0.29 t of ammonium chloride** (*calculated*, ASSUMED).
A tonne of the saleable additive carries 0.98 t of that salt, so it needs at least these amounts
scaled by 0.98; whether its remaining 20 kg brings any further feed is **OPEN**.

Two cautions. The 62 % of the acrylonitrile step is a laboratory preparation reproduced from a
1955 collection [2, Step 1]; an industrial β-alanine plant should do better, and a sourced
industrial yield is **OPEN**. The aldol yields are those of `neopentyl-glycol-1`, which measures
them on the glycol made two steps later, so using them for hydroxypivaldehyde is **ASSUMED** and
conservative.

The hydrochloric acid of the cyanohydrin and the lactonisation, the sulfuric acid and the ether of
the resolution, the resolving agent make-up at 3.1 % per separation [4], the isoamyl alcohol and
methanol losses, the water fed and evaporated, and every utility are **OPEN**.

## The fermentation alternative

One patent carries the route from a glucose medium to a dried feed supplement [1].

| Item | Value |
| --- | --- |
| Fermenter | 2,000 L, stirred and aerated; 500 L of medium plus 25 L of preculture [1, Example 1] |
| Organism | A pantothenate-overproducing *B. subtilis* with the panBCD operon and panE overexpressed [1, Example 1] |
| Conditions | Glucose-limited fed batch, 39 °C, pH 6.85 held with gaseous ammonia, air 700 L/min, dissolved oxygen above 15 %, 48 h [1, Example 1] |
| Feed | 182 L of a 745.5 g/L glucose solution over 43 h [1, Table 3] |
| Titre | 32 g/L of pantothenate in the pasteurised broth [1, Example 1] |
| Glucose, *calculated* | 12.40 kg in the medium plus 135.68 kg in the feed = 148.08 kg |
| Broth, *calculated* | 707 L, so 22.62 kg of pantothenate, **0.153 kg per kg of glucose** |
| Per tonne of calcium salt, *calculated* | about **6,020 kg of glucose** |

**ASSUMED** in those three lines: no evaporation and no volume from the ammonia or the base, so
the broth is the sum of what was charged; and "pantothenate" read as the free acid. The yeast
extract of the medium, 12 g/L, is a second carbon and nitrogen source and is not counted. The
patent gives no air compression power, no cooling duty and no cell mass, so the utilities and the
biomass are **OPEN**.

**Downstream** [1, Examples 2 to 4]: the broth is pasteurised at 70 °C for 30 min, ultrafiltered,
and run over a strongly basic anion exchange resin; the pantothenate is eluted with 10–20 % acetic
acid, the eluate is brought to pH 7 with a calcium hydroxide suspension and dried. Recovery of the
pantothenate loaded, *calculated* from the charges and the product assays, is 82.0 % in Example 2
and 86.7 % in Example 3, but only 46.0 % in Example 4, which put 1,453 mL of broth on the same
600 mL of resin; that the column was overloaded there is our inference.

**This product is not the 98 % additive.** The dried solids assay 23.3 to 42.8 wt%
D-pantothenate with 9.3 to 17.2 wt% calcium [1, Examples 2 to 4], against 8.41 wt% calcium in the
pure salt (*calculated*), because the acetic acid eluent is neutralised to calcium acetate that
stays in the product. The patent is explicit that it aims at a free-flowing animal feed
supplement. Reaching 3a841 from a broth would need a further purification that we have not
sourced, and the EU entry characterises the authorised additive as chemically synthesised [6],
[7], so fermentation-derived material would have to be assessed on its own.

## Library interfaces

Checked 2026-12-31 in the local tree.

| Item | Finding |
| --- | --- |
| `n-butyraldehyde-1` | Sells **isobutyraldehyde at 99.9 wt%**, 0.051 kg per kg of n-butyraldehyde, as an allocated co-product. The reference case would need 425 kg/t of additive. |
| `formaldehyde-1` | Sells **formalin at 50 wt%**, the strength the aldol of `neopentyl-glycol-1` uses. |
| `hydrogen-cyanide-1` | Sells liquid, acid-stabilised **99.5 wt% HCN**. The patent makes HCN in situ from sodium cyanide and hydrochloric acid [3]; buying HCN avoids the sodium chloride of that route but needs its own safety case. |
| `acrylonitrile-1` | Sells acrylonitrile and recovers HCN as a by-product of the ammoxidation, so one site could supply both cyanide and the β-alanine feed. |
| `sodium-cyanide-1` | Makes and neutralises its own HCN; a second way to the cyanohydrin reagent of [3]. |
| `ammonia-1`, `chlor-alkali-1` | Ammonia for step 4 and 50 wt% caustic soda for step 5. |
| `methanol-1` | The condensation solvent [2]. |
| `neopentyl-glycol-1` | Runs **the same aldol**, isobutyraldehyde with formalin over triethylamine, and makes hydroxypivaldehyde as an internal intermediate that it does not sell. A pantothenate plant would run its own aldol or buy the aldehyde from outside the library. The Cannizzaro and Tishchenko by-products that entry describes would appear here too. |
| `hydrated-lime-1` | Calcium hydroxide, the neutralising base of the fermentation route [1]. |
| `lactic-acid-1` | Buys a glucose syrup and ferments it; the nearest precedent for the sugar feed of the fermentation alternative. No library process sells glucose. |
| `chemicals/chemicals.yaml` | No slug for pantothenic acid, calcium pantothenate, pantolactone, β-alanine, hydroxypivaldehyde or calcium chloride as a bought feed. Several would have to be added. |
| `lci/mappings.yaml` | Nothing for any pantothenate. |
| `niacin-1`, `thiamine-1`, `cyanocobalamin-1`, `cocarboxylase-1` | The vitamin neighbours already in the library; this would be the fifth. |
| `dl-methionine-1`, `l-lysine-1` | Feed additives by a cyanide route and by fermentation respectively; the two patterns this brief chooses between. |
| [Compound feed brief #980](980-compound-feed.md) | Puts the mineral and vitamin blend at 0.036 of the feed, the downstream user of this product. |

No existing process buys pantothenate. Calcium chloride would be a new purchased feed.

## Deployment evidence

Kept apart from whether the route works.

| Claim | Evidence | Strength |
| --- | --- | --- |
| Calcium D-pantothenate is made commercially by chemical synthesis | EU authorisation 3a841 characterises the additive as produced by chemical synthesis; first authorised 19 June 2014 [6], renewed 29 October 2025 to 19 November 2035 [7] | Strong for the route class, silent on plants, capacities and owners |
| Producers exist and keep the authorisation alive | The renewal rests on EFSA opinions of 26 June 2024 and 28 January 2025 [7]; the titles of those opinions name applications from BASF SE and from DSM. **We could not read either opinion**: the article hosts refused our requests | Weak. The titles are a lead, not a reading |
| The specific equipment and scale of the reference case | None found. Every example read is laboratory glassware | **Unverified**, as the issue states |
| Fermentative pantothenate | A 2,000 L pilot fermenter in a 2010 DSM patent [1]; no commercial plant named | Pilot only |
| Volume | About 6,000 t of D-pantothenic acid and its salts in 2001, some 80 % to feed [1, col. 1] | Dated. Current output **OPEN** |

## Open points

- A plant-scale description of any step: the sources read are a 1974, two 1975–76 and a 1976
  filing, all on the bench, plus a 2005 pilot fermentation.
- **What the other 20 kg of a tonne of additive is.** Only the two limits of the authorisation are
  sourced, so the product cannot yet be specified stream by stream.
- **An overall gate-to-gate closure.** One step is balanced here. Closing the plant needs the
  water, hydrochloric and sulfuric acids, the ether, isoamyl alcohol and methanol inventories, the
  wash and mother liquors and the drying losses, none of which the sources quantify.
- Utilities everywhere: the azeotropic dryings, the two vacuum rectifications, the 12 h
  condensation, drying, and the fermenter's air and cooling.
- The Ph. Eur. 0470 limits, a merchant specification, and the food and pharmaceutical grades.
- An industrial β-alanine yield, to replace the 62 % of a laboratory preparation. β-Alanine is
  itself a traded chemical; buying it instead of making it would change the boundary and is worth
  pricing.
- The resolution at scale: whether diastereomeric salts or an enzyme is current practice, the
  recovery of the resolving agent, and the energy of the racemisation loop.
- The fate of the ammonium chloride and sodium chloride liquors, and whether the chloride can be
  avoided by making the calcium β-alaninate from lime instead of calcium chloride.
- Whether to model the aldol inside the boundary or to buy hydroxypivaldehyde. The second is
  simpler but we found no merchant source for it.
- A decision for a person: one entry for the calcium salt, or a second for D-panthenol, which
  shares the pantolactone chain and is authorised separately [7].
- Hazards were not assessed. Hydrogen cyanide, sodium cyanide, acrylonitrile,
  β-aminopropionitrile, methanol and hot concentrated hydrochloric acid each need their own study.

## Source register

All read on 2026-12-31. The patents were read as page scans from the US Patent and Trademark
Office, rendered to images; column and line numbers are those printed on the scans.

1. F. Eisele, DSM IP Assets B.V., *Process for preparation of calcium-D-pantothenate*,
   [US 7,718,205 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7718205),
   18 May 2010. Read: front page, columns 1 to 8, Tables 1 to 3 and Examples 1 to 4.
2. J. F. Verbeeck, Thompson-Hayward Chemical Co., *Process for the production of the calcium salt
   of pantothenic acid*,
   [US 3,935,256](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3935256),
   27 January 1976. Read: front page and columns 1 to 6, the example Steps 1 to 5.
3. P. Couderc and S. Hilmoine, Société Chimique des Charbonnages, *Preparation of D,L-pantolactone*,
   [US 4,082,775](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4082775),
   4 April 1978. Read: front page and columns 1 to 4, including the example and the three
   parameter tables.
4. W. Hoffmann, W. Himmele, J. Paust, K. von Fraunberg, H. Siegel and S. Pfohl, BASF AG,
   *Resolution of racemic pantolactone*,
   [US 3,996,246](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3996246),
   7 December 1976. Read: front page and columns 7 to 10, Examples 3 to 7 and the claims.
5. R. D. Lekberg, *Preparation of calcium pantothenate*,
   [US 4,052,451](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4052451),
   4 October 1977. Read: front page and columns 1 and 2, used only for the background on the
   earlier routes and on the activity of the two enantiomers.
6. Commission Implementing Regulation (EU) No 669/2014 of 18 June 2014 concerning the
   authorisation of calcium D-pantothenate and D-panthenol as feed additives for all animal
   species. Read as the English text held by
   [FAOLEX](https://faolex.fao.org/docs/pdf/eur135051.pdf): recitals and the annex entries 3a841
   and 3a842.
7. Commission Implementing Regulation (EU) 2025/2171 of 29 October 2025 renewing the authorisation
   of calcium D-pantothenate (vitamin B5) and D-panthenol and repealing Regulation (EU)
   No 669/2014,
   [ELI: data.europa.eu/eli/reg_impl/2025/2171/oj](http://data.europa.eu/eli/reg_impl/2025/2171/oj).
   Read as the Spanish Official Journal text reproduced by the Spanish
   [Boletín Oficial del Estado](https://www.boe.es/doue/2025/2171/L00001-00005.pdf): recitals and
   the annex. The English text was not reached, see below.

**Not reached, so not used.** EUR-Lex answered our requests for the English text of (EU) 2025/2171
with an empty body. The two EFSA renewal opinions behind it, DOI
[10.2903/j.efsa.2024.8901](https://doi.org/10.2903/j.efsa.2024.8901) and its companion for the
BASF application, were refused by both their publisher and PubMed Central, the first with a 403
and the second with a browser check. Those opinions would carry the additive's characterisation,
particle size, stability and manufacturing description, and should be read before an entry is
built. The European Pharmacopoeia monographs 0470 and 0761 are not openly published.

**Encyclopedia record, a lead only, no values used:** Kirk-Othmer, *Pantothenic Acid*.
