# Sorbic acid and potassium sorbate: ketene and crotonaldehyde to two food-grade products

[Issue #813](https://github.com/ChemE-as-Code/process-library/issues/813) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review:
**not assessed**.

**Recommendation: model sorbic acid as the reference product and potassium sorbate as a
neutralisation, crystallisation and drying block on the same train.** Ketene and crotonaldehyde add to a
polyester, hydrochloric acid cleaves it to crude sorbic acid, and the crude is crystallised
from water. One kilogram of sorbic acid then needs about 0.404 kg of ketene and 0.735 kg of
crotonaldehyde, and about 49 kg of hot dissolution water. One kilogram of potassium sorbate
needs about 0.761 kg of that sorbic acid and 0.382 kg of potassium hydroxide, and evaporates
about 1.01 kg of water.

The balance rests on one continuous worked example of a 1973 Wacker patent [1]. The two
numbers to replace first are the crystallisation water (it carries the largest duty in the
whole brief and no plant source confirms it) and the real plant capacity, which stayed
**OPEN** after the search described below.

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN**
marks what we could not source. Numbers in brackets point to the [sources](#sources).
Molar masses are summed from the formula with the IUPAC 2021 abridged standard atomic weights,
the derivation `chemicals/chemicals.yaml` already uses: ketene 42.037, crotonaldehyde 70.091,
sorbic acid 112.128, potassium hydroxide 56.105, potassium carbonate 138.204, potassium
sorbate 150.218, water 18.015, hydrogen chloride 36.458, potassium chloride 74.548 g/mol.
112.128 and 150.218 agree with the 112,12 and 150,22 of the food-additive specification [10].

## The two products and the boundary between them

| Item | Decision or gap |
| --- | --- |
| Functional unit, acid | **Choice** — 1 kg of dried sorbic acid at the product gate (E 200: not less than 99 % on the anhydrous basis, water not more than 0.5 % by Karl Fischer, sulphated ash not more than 0.2 %, melting range 133–135 °C) [10]. |
| Functional unit, salt | **Choice** — 1 kg of dried potassium sorbate at the product gate (E 202: not less than 99 % on the dried basis, loss on drying not more than 1.0 % at 105 °C for 3 h, acidity or alkalinity not more than about 1.0 % as sorbic acid or K₂CO₃) [10]. |
| Conversion between them | *Calculated* — 150.218/112.128 = **1.3397 kg of potassium sorbate per kg of sorbic acid** at full conversion; 0.7464 kg of acid per kg of salt. At the 98.1 % salt-step yield used below (from [6]) the two rates are 1.3142 and 0.7609 kg/kg. |
| Where the acid product gate sits | **Choice** — after crystallisation from water, filtration and drying. A plant that sells both products takes the dried acid to the salt section as a **feed**, so the salt dataset is a second process that consumes the first. The split between sold acid and converted acid is a design input, not a yield. |
| Where the salt gate sits | **Choice** — after spray drying, with granulation and sifting named but not modelled (the producer's own flow chart ends in drying, classifying and packaging for both grades, powder and granules [9]). |
| Inside the acid boundary | **Choice** — ketene absorption in catalysed crotonaldehyde, vacuum recovery and recycle of unreacted crotonaldehyde, hydrochloric-acid cleavage, the acid recirculation loop, centrifuge and water rinse, dissolution and neutralisation of the residual acid, crystallisation, filtration, drying. |
| Inside the salt boundary | **Choice** — dissolution of the acid in aqueous potassium hydroxide, carbon treatment and filtration, then **crystallisation of the potassium sorbate in the spray drier**, where evaporation of the droplets both crystallises and dries the salt ([see below](#how-the-salt-crystallises)). No separate salt crystalliser, centrifuge or salt mother liquor. |
| Outside both | **Choice** — ketene generation, crotonaldehyde manufacture, potassium hydroxide manufacture, hydrochloric acid make-up manufacture, effluent treatment, granulation binders, packaging. Ketene generation is the first candidate to pull inside (see [overlap](#overlap-with-the-library)); nothing in this brief is sized for it. |
| Scale | **ASSUMED**, for arithmetic only — 10 kt/a of sorbic acid at 8 000 h/a (1.25 t/h). **OPEN** — real capacity, campaign or continuous operation, and the acid/salt split. The producer named in the issue states neither capacity nor lot rate; its lot size is defined as the filling of one or two silo trucks [9]. |

## Routes

| Route | Evidence | Verdict |
| --- | --- | --- |
| **Ketene + crotonaldehyde → polyester → hydrochloric-acid cleavage** | A continuous worked example with every stream rate per hour and a stated yield of 92.8 % on ketene [1, col. 6 l. 18 – col. 7 l. 20]; three later patents of another producer give the same sequence batchwise with crude-acid analyses [3, 4, 5]; a third producer's patent repeats it with its own charges [8]; the producer named in the issue states that its sorbic acid is made from ketene and crotonaldehyde [9]. | **Selected.** The only route for which an open source gives a closed set of stream rates. |
| Ketene + crotonaldehyde → polyester → **thermal cleavage in a high-boiling solvent**, distillation, crystallisation, mother-liquor recycle | Batch examples: 420 g ketene into 800 g crotonaldehyde with 1 200 g of a 220–250 °C petroleum fraction **that already holds about 5 wt% hexadienoic acids** and 10 g zinc isobutyrate at 25–38 °C; the polyester heated with caustic soda at 170–180 °C, another 3 000 g of the petroleum fraction added and the mixture distilled under vacuum, giving 890 g of sorbic acid melting at 133–134 °C, and "an average yield of about 90 %" when the acid-bearing mother liquor is recycled as the reaction medium [2, col. 2 l. 55 – col. 3 l. 3]. | **Variant, not selected.** *Calculated* from its own masses, the isolated product is 890/112.128 = 7.937 mol against 420/42.037 = 9.991 mol of ketene, i.e. an **apparent 79.4 % on ketene** and 86.9 % on the 640 g of crotonaldehyde consumed. Neither is a single-pass reaction yield, because the solvent brings hexadienoic acids in and the filtrate takes some out ([see below](#why-the-thermal-route-yield-is-only-apparent)); the "about 90 %" is the average over repeated recycles. It carries a petroleum-fraction inventory of 1 200 + 3 000 = 4 200 g per batch, **4.72 kg per kg of isolated acid** (a circulating charge, not a consumption), through a food plant, and a 170–300 °C cracking duty, and no source read here gives its solvent make-up or residue rate. |
| Alkaline saponification of the polyester | Named as prior art, with the warning that the yield depends on which catalyst made the polyester: an acid or zinc-carboxylate catalyst gives high yields on acid cleavage and low ones on alkaline cleavage [1, col. 1 l. 27–48]. | **Rejected** for the reference case; it would also tie the acid and salt sections together, which is the opposite of the split this issue asks for. |
| Isomerisation of the skipped-diene isomer; oxidation of the dienal; condensation of crotonaldehyde with malonic acid | Named only in the Ullmann cross-reference recorded on the issue (historical or non-commercial; the dienal route was dropped because of isomeric acids that are hard to remove). That article was **not read for this brief** and no value from it appears here. | **Rejected**, no open process data. |
| **Salt: sorbic acid + aqueous KOH, then spray drying** | 200 parts of 30 % potassium hydroxide with 119.5 parts of crystalline sorbic acid give a ~50 % solution at pH 9.7 (measured after dilution to 20 %); carbon, filter press, atomisation at 7 atm gauge in a 12 m tower, 86 kg/h of solution against 1 700 m³(NTP)/h of air at 155 °C in and 95 °C out, product water below 0.1 % [7, col. 3 l. 22–60]. The storage rule is explicit: the solution must be above the equivalence point (about pH 9.2 at 20 % strength; use 9.5–9.8 at 20 %, 10.0–10.5 at 50 %), and the dried salt must hold less than 0.2 % water, or it discolours and smells within weeks [7, col. 1 l. 45–60; col. 2 l. 8–22; comparative examples col. 3 l. 61 – col. 4 l. 36]. | **Selected.** One reagent, no second solvent, and a drying rule tied to a measurable product property. |
| Salt: sorbic acid + K₂CO₃ in heptane with azeotropic water removal | 1 125 mL (~770 g) heptane, 130 mL water, 106 g sorbic acid, 62.5 g anhydrous K₂CO₃ over 30 min at room temperature, reflux 77–96 °C for 2 h with the water decanted, giving 138 g of flake crystals about 1 000 × 100 µm [11, col. 3 l. 25–47]. | **Rejected.** *Calculated*: 62.5 g K₂CO₃ = 0.452 mol carries 0.905 mol of potassium against 0.945 mol of sorbic acid, so the potassium-limited theoretical yield is 135.9 g — **below the 138 g reported as dry crystalline product**, which means the dried solid cannot be pure potassium sorbate. Besides that, it puts 5.6 kg of heptane per kg of product into a food plant. |
| Salt: K₂CO₃ in water, carbon, NaOH to pH 11, spray drying, sorbitol-bound granulation, vibrating fluid bed | 1 000 parts crude sorbic acid with 400 parts K₂CO₃ as a 55 % solution; 55 parts activated carbon at 85 °C for 35 min to about pH 8; pH raised to 11 with sodium hydroxide; filtration; spray drying with hot air at 230 °C; granulation with a sorbitol-bearing binder at 15 % of the powder weight; steam-heated vibrating fluid bed at 95 °C, 30 s; sifting above 80 mesh [8, col. 5 l. 20–55]. | **Variant for the granule grade only.** *Calculated*: even at 100 % crude purity, 2 × 400/138.204 = 5.79 mol of potassium covers only 65 % of the 8.92 mol of sorbic acid charged (68 % at a 96 % crude assay), so the sodium hydroxide that follows is not a pH trim — the salt would be mixed potassium/sodium. Sodium sorbate is the unstable salt [7, col. 1 l. 15–19], so this cannot be the reference case for E 202. |

### Why the reference case takes the acid-cleavage route

The selected patent's own comparative examples make the catalyst the decision: without the
tetraalkyl titanate, the same sequence gives markedly lower yields on ketene (Examples 17 to
21 [1, col. 8 l. 20–40]; the machine text of that table is garbled, so no value from it is used here).
Its conditions: 60–102 °C and preferably 70–90 °C with a tetraalkyl titanate at 0.1–1 wt% and
an acid co-catalyst at not more than 0.05 wt%, both on the crotonaldehyde, and a crotonaldehyde
excess of at most 35 % of theory [1, col. 2 l. 24–33, l. 62–67; col. 3 l. 33–34]; cleavage with
20.2–25 % hydrochloric acid, a 1–5 h reheat at 70–90 °C, and a water rinse of the raw acid to a
residual 0.2–0.5 % hydrochloric acid which is then neutralised [1, col. 2 l. 34–46].

Feed purity is a design variable, not a detail: with crotonaldehyde at 99.3 wt% the polyester
yield is 77 % on ketene and the acid yield 84.7 % on the polyester; at 96.0 wt% (3.1 %
paraldehyde) 76.0 % and 84.1 %; at 90.0 wt% (9.4 % paraldehyde) 70 % and 84.0 %; at 94.5 wt%
with 0.6 % α-vinylcrotonaldehyde 72.5 % and 82.5 %, and the product transmittance falls from
80.9 % to 61.0 % across that set [5, col. 4 l. 44 – col. 6 l. 5]. The same patent sets the
supply ratio of crotonaldehyde to ketene at 1–3 mol/mol, preferably 1.3–2.5, with recovered
crotonaldehyde recycled [5, col. 3 l. 54–58]. *Calculated* from that set: the best case
is 0.77 × 0.847 = **65.2 % overall on ketene**, against the selected example's 92.8 % — the two
bracket the feed demand, and the brief reports both.

### Why the thermal-route yield is only apparent

The 890 g of Example 1 [2] is a gross isolated mass. *Calculated* against the 420 g of ketene, whose
theoretical product is 1 120.3 g:

- **Acids charged with the solvent.** At about 5 wt%, the first 1 200 g holds about 60 g of
  hexadienoic acids. If the further 3 000 g of "the above-mentioned" fraction has the same
  composition, which the text does not settle, the total is about 210 g. That is 5.4 % or 18.7 % of
  the theoretical product. The petroleum itself is then 4 140 or 3 990 g, 4.65 or 4.48 kg per kg of
  isolated acid, against 4.72 for the fraction as charged.
- **Effect on the yield.** If all the charged acid ended up in the 890 g, new product would be only
  830 or 680 g, **74.1 % or 60.7 %** on ketene. Acid left in the filtrate works the other way, and
  Example 1 does not give that amount. The charged acids are also a mixture of isomers, not all
  sorbic acid. The net single-pass yield of Example 1 is therefore **OPEN**.
- **Example 2 shows the size of the correction.** There 420 g of ketene gives 880 g (apparent
  78.6 %) in 3 000 g of a 6 % sorbic acid solution in a glycol ether, and the filtrate holds 8–10 %
  of sorbic and other hexadienoic acids [2, col. 3 l. 4–24]. **ASSUMED** that all 2 820 g of ether
  returns in the filtrate, 180 g of acid goes in and 245–313 g comes out, so the net make is
  945–1 013 g, or 84–90 % on ketene as **total hexadienoic acids**, not as sorbic acid.

## Stoichiometry and theoretical demand

The acid step is an addition; nothing leaves it:

    C2H2O + C4H6O -> C6H8O2        42.037 + 70.091 = 112.128

so per kg of sorbic acid the theoretical demand is 42.037/112.128 = **0.3749 kg of ketene** and
70.091/112.128 = **0.6251 kg of crotonaldehyde**, summing to exactly 1.000 kg. The cleavage
regenerates the hydrochloric acid it uses (the patent recirculates it unpurified [1, col. 2
l. 36–41]), so acid appears in the balance only as make-up and as what leaves with the cake.

The salt step:

    C6H8O2 + KOH -> C6H7O2K + H2O  112.128 + 56.105 = 150.218 + 18.015 = 168.233

per kg of potassium sorbate: 0.7464 kg of sorbic acid, 0.3735 kg of KOH (100 % basis),
0.1199 kg of water formed. The carbonate variant for comparison: ½ K₂CO₃ per acid, i.e.
0.4600 kg K₂CO₃ and 0.1465 kg CO₂ released per kg of salt.

## Screening balance, acid section — per kg of sorbic acid

Basis: the continuous Example 1 of [1], whose hourly weight parts are divided by its 208 parts
of pure sorbic acid. Reagent and water rates are the patent's; the two effluent lines are by
difference, so they are consequences of the table, not independent data. Lines marked "— of it"
split the line above them and are not added into the totals; the totals carry one more digit
than the components, which round to 52.7817.

| Stream | Patent's parts per hour [1] | Calculation | kg per kg sorbic acid |
| --- | ---: | --- | ---: |
| Ketene in | 84 | 84/208 | 0.4038 |
| Crotonaldehyde mixture in, net of recovery (191.0 fed − 36 recovered) | 155.0 | 155.0/208 | 0.7452 |
| — of it crotonaldehyde | 152.9 | 152.9/208 | 0.7351 |
| — of it catalyst and stabiliser (1.89 tetra-n-butyl titanate, 0.0095 hexafluorophosphoric acid, 0.1 di-tert-butyl-p-cresol, the last inside the patent's 189 parts of crotonaldehyde) | 2.0 | 2.0/208 | 0.0096 |
| Make-up 25 wt% hydrochloric acid in | 22.5 | 22.5/208 | 0.1082 |
| Rinse water in (3 × 155 parts at 18 °C) | 465 | 465/208 | 2.2356 |
| Hot dissolution water in | 10 250 | 10250/208 | 49.2788 |
| Caustic potash in (100 % basis) | 2.11 | 2.11/208 | 0.0101 |
| **Total in** | **10 978.61** | 10978.61/208 | **52.7818** |
| Sorbic acid out (product) | 208 | basis | 1.0000 |
| Polyester-section vent and unaccounted | 0.5 | see closure below | 0.0024 |
| Acid rinsate out | 463.7 | 238.5 + 22.5 + 465 − 262.3 | 2.2293 |
| Crystalliser mother liquor and resins out | 10 306.41 | 262.3 + 10 250 + 2.11 − 208 | 49.5500 |
| **Total out** | **10 978.61** | | **52.7818** |

**Activated and spent carbon: excluded from this table.** Example 1 of [1] uses no carbon; its
resins leave with the mother liquor. If a plant adds a carbon treatment before crystallisation, the
0.033 kg/kg dose of [13] would add 0.033 kg/kg of carbon in and the same dry mass of spent carbon out,
plus the resins it adsorbs, which would move out of the mother-liquor line. That case is not balanced
here.

**Closure.** The table closes to 0.000 kg/kg because two streams are differences. The one
independent check is the polyester section, where the patent states both sides: in 191.0 parts
of the crotonaldehyde/catalyst mixture plus 84 parts of ketene = 275.0, out 36 parts of
recovered crotonaldehyde plus 238.5 parts of polyester = 274.5 — a **gap of 0.5 parts, 0.18 %**
of the section feed, which is the reactor vent (the patent says the vent leaving the Raschig-ring
column is practically free of ketene and crotonaldehyde [1, col. 6 l. 35–37]). Within 1 %.

**Yield check, reproduced.** 84 parts of ketene = 1.998 kmol/1000, whose theoretical sorbic acid
is 224.06 parts; 208/224.06 = **92.8 %**, the patent's stated figure. 152.9 parts of crotonaldehyde
consumed = 2.1815 kmol/1000 against 208/112.128 = 1.855; 1.855/2.1815 = **85.0 %**, again the
patent's figure [1, col. 7 l. 17–20]. The 30.9 parts of organic feed that do not become product
decompose exactly: 224.06 − 208 = 16.06 parts of ketene-equivalent lost, (2.1815 − 1.9983) ×
70.091 = 12.84 parts of crotonaldehyde consumed beyond the ketene, and 2.0 parts of catalyst
and stabiliser; 16.06 + 12.84 + 2.0 = 30.9, which is 84 + 152.9 + 2.0 − 208 to the last digit.
Per kg of product that is 0.077 kg of lost sorbic-acid-equivalent and 0.062 kg of
crotonaldehyde-derived residue.

**What the two effluents carry.**

- *Acid rinsate*, 2.23 kg/kg. It takes the hydrochloric acid that the cake does not keep:
  of the 5.625 parts of HCl in the make-up acid, the rinsed cake holds 262.3 × 0.25 % = 0.656
  parts, so **4.97 parts (0.0239 kg/kg)** leave with the rinse water, i.e. a dilute hydrochloric
  acid of 4.97/463.7 = **about 1.07 wt% HCl**, plus the tar it washes off the cake. **OPEN** — its organic load; the
  closest open figure is the comparable batch crude, whose dried tar content falls from 4 % to
  3 % on rinsing with twice its weight of water [3, col. 5 l. 24–34].
- *Crystalliser mother liquor*, 49.6 kg/kg, which is where the purification loss sits.
  *Calculated*: the rinsed cake, 1.2611 kg/kg at a moisture of 0.25/2.7 = 9.26 % (the patent
  gives the residual acid as 0.25 % present as a 2.7 % hydrochloric acid [1, col. 7 l. 5–7]),
  is 1.1442 kg of dry crude. At the end of the crystallisation the liquor still holds sorbic
  acid at its water solubility, 1.56 g/L at 20 °C [12] (**ASSUMED** 20 °C end temperature and
  a liquor density of 1 kg/L; the patent does not state either), so 49.55 × 1.56/1000 =
  **0.077 kg/kg stays dissolved**. Dry crude minus product minus that loss leaves
  1.1442 − 1.000 − 0.077 = **0.067 kg/kg of resinous residue**, implying a crude assay of
  (1.000 + 0.077)/1.1442 = **94.1 %** — consistent with the 96–97 % implied by the 3–4 % tar of
  the comparable batch crude [3, col. 5 l. 24–34]. The liquor also carries the 0.0064 kg/kg of
  potassium chloride formed when the cake's residual acid is neutralised.
- *Separate water lines*, as the balance needs them: **liquor** (dissolution) 49.28, **wash**
  (cake rinse) 2.24, **recycle** none (the hydrochloric acid loop is internal and does not leave
  the boundary), **fresh water** 51.52 kg per kg of product in total. **OPEN** — whether a plant
  recycles the mother liquor to the dissolution step, which is the obvious first improvement and
  would change both the water figure and the 0.077 kg/kg solubility loss.

**Neutralisation of the residual acid: an unresolved reading.** The example adds 2.11 parts of
caustic potash against 0.656 parts of HCl in the cake. *Calculated*, the stoichiometric need is
0.656/36.458 × 56.105 = 1.009 parts, so the example uses **2.09 times** the theoretical amount,
while the patent's own claim 9 sets the neutralising agent at 99.5–99.9 % of theory [1, claim 9].
**OPEN** — whether the cake acid is higher than the stated 0.25 %, whether the caustic also
neutralises acid dissolved in the 10 250 parts of water, or whether the example simply runs
alkaline. The potassium chloride figure above uses the acid, not the caustic, and so is a lower
bound.

**Dissolution water, cross-checked.** 1.1442 kg of dry crude in 49.28 + 1.26 = 50.54 kg of
solution is 2.26 wt%, against a water solubility of sorbic acid of about 3 % at 100 °C [13,
col. 1 l. 32–34]; the example's water rate therefore sits at about three quarters of saturation
at its 98 °C, which is what a crystalliser charge should do. The rate is credible — and it is
also the design problem, see the next section.

## Purification and drying duty

| Duty | Basis | Value |
| --- | --- | --- |
| Heating the crystallisation charge, acid | *Calculated*: 49.28 kg/kg of water from the 18 °C of the rinse water [1, col. 7 l. 3] to 98 °C [1, col. 7 l. 13–14], **ASSUMED** cp 4.19 kJ/kg·K and no heat recovery | **16.5 MJ per kg of sorbic acid** (≈ 7.9 kg of steam at an **ASSUMED** 2.1 MJ/kg) |
| … with heat recovery against the mother liquor | **ASSUMED** 70 % recovery | ≈ 5.0 MJ/kg |
| Salt-liquor recrystallisation instead of water | 250 g of 98.2 % crude dissolved in 1 L of 30 wt% sodium acetate at 70–80 °C gives 225 g at 99.7 % [13, col. 3 l. 41–48], i.e. 4.4 L of liquor per kg; **ASSUMED** cp 3.5 kJ/kg·K and a 60 K swing | ≈ **0.9 MJ/kg** — an order of magnitude less than water crystallisation, which is why that patent exists; it criticises the entrainer-distillation alternative for exactly this energy reason [13, col. 1 l. 14–21] |
| Drying the acid cake | **OPEN.** No source read here states the acid cake's moisture after the crystalliser filter or its drying duty. The comparable batch work dries "in vacuo" without numbers [3, col. 5 l. 43–45] |
| Evaporating water in the salt drier | *Calculated* from the salt balance below | **1.014 kg of water per kg of potassium sorbate** |
| Spray-drier heat, salt | *Calculated* from the example [7, col. 3 l. 36–42]: 1 700 m³(NTP)/h of air, **ASSUMED** 1.293 kg/m³ and cp 1.01 kJ/kg·K, heated from an **ASSUMED** 20 °C to the stated 155 °C, against 43.1 kg/h of potassium sorbate in the 86 kg/h of ~50 % solution | **7.0 MJ per kg of potassium sorbate** at the heater |
| … consistency of that example | *Calculated*: the air gives 2 198 × 1.01 × (155 − 95) = 133 MJ/h between tower inlet and outlet, against 42.9 kg/h of water at an **ASSUMED** 2.26 MJ/kg = 97 MJ/h of latent heat — the air carries 37 % more than evaporation needs, which covers heating the solids and the losses down to the 76 °C measured before the fan. The example is self-consistent | — |
| Carbon consumption, treating crude acid (not in the acid balance; the salt balance uses the lower dose of an example whose acid is not called crude) | 0.5 kg of active carbon per 15 kg of sorbic acid in a continuous sliding bed at equilibrium [13, col. 5 l. 22–24] = **0.033 kg/kg**; batch figures agree in order: 6 parts per 125 of crude [3, col. 5 l. 35–38] and 55 parts per 1 000 of crude [8, col. 5 l. 29–30] | 0.033–0.055 kg/kg |

At the **ASSUMED** 10 kt/a and 8 000 h/a, the dissolution water alone is 61.6 t/h. Any Tier 1
dataset will stand or fall on whether that water is recirculated.

## Screening balance, salt section — per kg of potassium sorbate

Basis: 98.1 % yield over neutralisation, drying and recovery (*Calculated* from [6, col. 6
l. 50 – col. 7 l. 17]: 50 g of a purified wet cake at 70 wt% = 35 g of sorbic acid give 46 g of
potassium sorbate, against a theoretical 46.9 g). Potassium hydroxide at 1.0035 mol per mol of
acid (*Calculated* from [7, col. 3 l. 24–30]: 200 parts of 30 % KOH = 1.0694 mol against
119.5 parts of sorbic acid = 1.0657 mol — the 0.35 % excess is what puts the solution above the
equivalence point), fed as a 30 wt% solution as in that example.

| Stream | Calculation | kg per kg potassium sorbate |
| --- | --- | ---: |
| Sorbic acid in | (1/0.981) × 112.128/150.218 | 0.7609 |
| Potassium hydroxide in, 100 % basis | 1.0035 × (1/0.981) × 56.105/150.218 | 0.3821 |
| — water with it, as a 30 wt% solution | 0.3821 × 0.70/0.30 | 0.8915 |
| Activated carbon in, dry | 0.016 × 0.7609, **ASSUMED** dose, see below | 0.0122 |
| **Total in** | | **2.0466** |
| Potassium sorbate out (product) | basis | 1.0000 |
| Potassium sorbate lost with fines and filter residue, dry | 1/0.981 − 1 | 0.0194 |
| Free potassium hydroxide reporting to the product | 0.0035 × (1/0.981) × 56.105/150.218 | 0.0013 |
| Water evaporated in the drier (solution water 0.8915 + water of reaction 0.1222) | 1.0194 × 18.015/150.218 + 0.8915 | 1.0137 |
| Spent carbon out, dry and without what it holds | equal to the carbon in | 0.0122 |
| **Total out** | | **2.0466** |

Closure: exact, 0.000 kg/kg; the step has one reaction, one reagent and one vapour stream. The
yield is taken from an example and the carbon dose is assumed; the carbon passes through unchanged, so
it cannot affect the closure. The free alkali is 0.13 % of the product, inside the
E 202 limit of about 1.0 % as sorbic acid or K₂CO₃ [10] — but **OPEN**: that limit also has to
cover carbonate picked up from air, and no source read here measures it.

**Activated and spent carbon.** The selected salt example adds only "a small amount" of carbon
[7, Example 1], so the dose is **ASSUMED** from another example that treats a potassium sorbate
solution: 20 kg per 1 250 kg of sorbic acid, 0.016 kg/kg [8, Contrast Embodiment 1, col. 8
l. 17–27]. The 0.055 kg/kg used on *crude* acid in the same patent would make it 0.0418 kg per kg of
salt, in and out. The spent-carbon line is the dry carbon alone. Potassium sorbate held in the
filter cake is already inside the 0.0194 kg/kg loss line and is not counted twice. **OPEN** — the
adsorbed organics, the cake moisture (which would lower the drier's evaporation by the same amount)
and whether the carbon is regenerated, incinerated or landfilled.

Two notes on the drier feed. First, the solution going to the drier is ~50 wt% in this
arrangement (*Calculated* from [7, col. 3 l. 24–30]: 160.1 parts of salt in 319.5 parts of
solution = 50.1 %), and the patent's ceiling is the solubility of the salt, about 56 % at room
temperature [7, col. 1 l. 65–67]. Second, feeding the library's 50 wt% caustic instead of 30 %
does **not** cut the drier load: it would make a 67 wt% liquor, above that ceiling, so the water
saved has to be added back. The evaporation load is set by the 50 % feed concentration, not by
the caustic strength.

Per kg of potassium sorbate, carrying the acid balance through: **0.307 kg of ketene, 0.559 kg
of crotonaldehyde and 37.5 kg of dissolution water**.

### How the salt crystallises

The salt is crystallised by evaporation, inside the spray drier. Neutralisation and filtration
leave a clear, slightly alkaline solution with no solid salt in it. Atomised into hot air, each
droplet loses water until it passes saturation, crystallises, and dries to a crystalline powder
below 0.2 % water, which is what the patent claims [7, col. 1 l. 30–35; claims 1 and 3].

*Calculated* per kg of product, using the ~56 % room-temperature solubility [7, col. 1 l. 65–69]:

| Step in the droplet | Calculation | Water evaporated, kg/kg |
| --- | --- | ---: |
| Feed (~50 %) concentrated to saturation | 1.0137 − 0.8009 | 0.2128 |
| Crystallisation and drying, from saturation to dry salt | 1.0194 × 0.44/0.56 | 0.8009 |
| **Total**, as in the balance | | **1.0137** |

About 79 % of the evaporation therefore happens while the salt crystallises. The split is
approximate: the droplet is warmer than room temperature, and no solubility at drier temperature
was sourced. **OPEN** — that solubility curve, the heat of crystallisation and the particle size.

- **No salt mother liquor.** All dissolved solids leave with the powder, so this crystallisation
  does not purify. Impurities have to be removed before it, by the acid crystallisation and the
  carbon treatment, and the excess potassium hydroxide stays in the product.
- **Alternatives not selected.** Evaporating the bulk aqueous solution to crystals is reported to
  give a salt that discolours in storage, and precipitation with an organic solvent, with or
  without azeotropic water removal, to be costly and complicated [7, col. 1 l. 21–29]. The heptane
  route in the table above [11] is of the second kind. A separate crystalliser would add a mother
  liquor, a purge and a centrifuge that this balance does not contain.

## Upstream, and what it would cost to pull ketene inside

| Feed | Library status | Note |
| --- | --- | --- |
| Ketene | No process. `acetic-anhydride-1` (#131) cracks acetic acid to ketene and is the natural shared unit; `diketene-1` (#1489) is a brief whose decision record already names sorbic acid (#813) as a competitor for ketene and gives it **no share** of that generator. | So the reference case buys ketene (or builds its own cracker), and a captive link is a later decision that needs the generator sized for it. *Calculated* acid demand if it is pulled inside: 0.4038 kg of ketene per kg of acid needs 0.577 kg of acetic acid stoichiometrically, or **0.749 kg/kg** at the 77 % ketene yield on acid fed that `acetic-anhydride-1` takes from its own source. A Chinese-origin US patent charges 700 parts of glacial acetic acid per 200 parts of ketene gas [8, col. 3 l. 55–59], i.e. 3.5 kg/kg — **OPEN** whether that charge is the once-through feed or the cracker circulation. Crude ketene would also carry anhydride and inerts into the crotonaldehyde reactor. |
| Crotonaldehyde | No process; candidate issue #934 is open. | Made by aldol condensation of acetaldehyde, so `acetaldehyde-1` (Wacker oxidation, Tier 2) is the entry point: *Calculated* 2 × 44.053/70.091 = 1.257 kg of acetaldehyde per kg of crotonaldehyde at full conversion, i.e. 0.924 kg per kg of sorbic acid — **ASSUMED** 100 %, no aldol selectivity sourced. `acetaldehyde-1`'s own crotonaldehyde side draw (71.3 kg/t, a 40 wt% organics/50 wt% water mixture with chlorinated aldehydes, routed to incineration) is **not** a feed source: wrong composition, wrong purity, and the selected route needs ≥95 wt% crotonaldehyde with α-vinylcrotonaldehyde below 0.5 % and paraldehyde below 5 % [5, col. 3 l. 12–19, l. 20–27]. `n-butyraldehyde-1` is adjacent but not upstream: it makes n-butanal by propylene hydroformylation, not by hydrogenating crotonaldehyde, so it neither supplies nor consumes anything here. |
| Potassium hydroxide | `potassium-hydroxide-1`, a design brief (#1575) for a 50 wt% product. | Would be diluted to the 30 wt% of the salt balance, or fed at 50 % with make-up water (see above). |
| Hydrochloric acid | `chlor-alkali-1` (Tier 2) makes chlorine, not hydrochloric acid; `hydrogen-chloride` exists in the registry. | Only make-up is needed, 0.108 kg/kg of 25 % acid. |
| Activated carbon, potassium carbonate, potassium chloride, ethanol, water | In `chemicals/chemicals.yaml`. | — |
| Sorbic acid, potassium sorbate, crotonaldehyde, zinc isobutyrate, tetra-n-butyl titanate | **Not** in the registry. | Would be added with the process. |

## Overlap with the library

| Check | Finding |
| --- | --- |
| `coverage.yaml` | No sorbic acid, sorbate or preservative entry of any kind. Adding one is for the PR that creates the process, not for this brief (ADR 0073: a new entry is unranked). |
| `acetic-anhydride-1` | Its ketene generator — fired cracking with triethyl phosphate, ammonia quench, staged condensers — is the unit to reuse if the boundary later includes ketene. Reuse the sequence, not its duty, which is sized for 50 kt/a of anhydride. |
| `diketene-1` | Brief for methyl acetoacetate via captive diketene; explicitly refuses this process a share of its generator. The two are competing ketene consumers and should stay separate datasets. |
| `acetaldehyde-1` | Possible great-grandparent through crotonaldehyde; its own crotonaldehyde stream is a waste side draw, not a product (see above). |
| `potassium-hydroxide-1` | The salt section's only reagent; a brief, so the link waits on it becoming a process. |
| `chloroacetic-acid-1`, `acetic-acid-1` | Acetic acid producers; relevant only through ketene, and only if the boundary moves. |
| Related issues | #934 (crotonaldehyde), #1489 (diketene, the other ketene consumer), #131 (acetic anhydride), #174 (tracker). No child issues created. |

## Hazards, effluents and regulation

**Not assessed.** No hazard study, HAZOP or emission inventory was done for this brief, and
nothing here should be read as an assurance. What the sources do give:

- US occupational limits, 29 CFR 1910.1000 Table Z-1 [14]: ketene 0.5 ppm (0.9 mg/m³),
  crotonaldehyde 2 ppm (6 mg/m³), hydrogen chloride a ceiling of 5 ppm (7 mg/m³).
- Crotonaldehyde is the subject of IARC Monographs volume 128, the source `acrolein-1` already
  cites; its classification is not restated here.
- The selected route runs a hot concentrated hydrochloric acid loop (20.2–25 wt%, 80–85 °C
  [1]), which sets the materials of construction and is the reason the patent rinses and
  neutralises the cake [1, col. 2 l. 42–46].
- Both products oxidise. The acid slurry and the salt solution must be held under low oxygen —
  one patent holds the gas phase at 4 vol% oxygen or less, preferably 1 % or less (claim 1 and
  the abstract), and reports colour valencies of the dried salt of 97.8 % against 96.2 %, and of
  94.5 % against 91.2 % after six months, for slurries held under 0 % and 5 % oxygen
  [6, col. 6 l. 6–36]. The dried salt must hold under 0.2 %
  water or it lumps, yellows and smells within weeks [7, comparative examples].
- **OPEN**: the spent carbon's loading and disposal, wastewater load (the rinsate's COD, the mother liquor's organics), the fate of the
  resinous residue (0.067 kg per kg of acid), vented crotonaldehyde and ketene, and whether the
  mother liquor is recycled or discharged.

## Two source inconsistencies, recorded

1. [6, col. 5 l. 56–65] states that 50 g of a purified wet cake at 80 wt% sorbic acid, i.e. 40 g
   of acid, gave **88 g** of potassium sorbate on drying; the theoretical maximum is
   40 × 150.218/112.128 = 53.6 g. That reference example's product mass cannot be a dry solid,
   so the salt yield in this brief is taken from its second reference example instead
   (46 g from 35 g, 98.1 %), which is arithmetically possible.
2. [3, col. 5 l. 35–45] purifies "125 parts of the obtained crude sorbic acid" into 106 parts of
   product. If those 125 parts are the wet cake (20 % moisture, 3 % tar dry), they hold only
   about 97 parts of acid and 106 parts of product is impossible; read as dry parts, the
   purification recovery is 106/120.8 = **87.7 %**. The brief uses the latter reading and marks
   it **OPEN**.

Neither patent is wrong about its chemistry; both are ambiguous about the basis of a mass, which
is exactly what a dataset cannot be.

## What a Tier 1 entry still needs

- **A plant, not an example.** Every rate above comes from one 1973 worked example at
  laboratory-to-pilot scale in weight parts per hour. No capacity, no operating hours, no
  turndown, no campaign structure. The producer pack named in the issue confirms the route and
  the finishing sequence but states no quantity at all [9].
- **The crystallisation decision.** Water (49 kg/kg, 16.5 MJ/kg, 0.077 kg/kg dissolved loss) or
  a salt liquor (4.4 L/kg, ~0.9 MJ/kg [13]) or distillation with an entrainer. This single
  choice moves the energy and water inventory by an order of magnitude and no open source says
  which one a modern plant uses.
- **Mother-liquor recycle**, and with it the real purification yield; without it the 92.8 % on
  ketene and the 87.7 % purification recovery cannot both be true at the gate.
- **Crotonaldehyde and ketene specifications and sources**, including the recycle
  crotonaldehyde's paraldehyde content, which [5] ties directly to yield and colour.
- **Solubility and crystallisation data.** Open mole-fraction solubilities exist for sorbic acid
  in ethanol, methanol, 2-propanol, 1-butanol and four other pure organic solvents from 285 to
  323 K, with a melting temperature of 405.3 K and an enthalpy of fusion of 18.76 kJ/mol [15] —
  but the design needs **water** and **salt-liquor** solubility curves, which that set does not
  cover; the only aqueous points used here are 1.56 g/L at 20 °C [12] and about 3 % at 100 °C
  [13].
- **The salt's crystallisation data**: potassium sorbate solubility in water against temperature, heat
  of crystallisation and particle size from the drier.
- **The carbon step**: a sourced dose for purified acid, the spent carbon's loading and moisture, and
  its fate.
- **Drying duties** for the acid cake, and a measured drier exhaust for the salt.
- **Effluent characterisation** and the fate of the resin residue.
- **Property model**: a water/electrolyte system with a sparingly soluble organic acid and its
  potassium salt, plus concentrated hydrochloric acid. No validated property set selected.

## Sources

Everything above is restated in our own words or calculated from stated values; no table,
figure or passage is reproduced.

1. [US 3 759 988 A, G. Künstle and H. Spes (Wacker-Chemie), filed 1970-03-13, issued
   1973-09-18, "Process for continuously producing sorbic acid by converting ketene with
   crotonaldehyde"](https://patents.google.com/patent/US3759988A/en). Full text and the page
   scan read; line numbers verified against the printed margin markers. **Used for numbers:**
   the continuous Example 1 (col. 6 l. 18 – col. 7 l. 20) and the process windows (col. 2–3).
   *Reuse:* USPTO terms — US patent text and drawings are typically not under copyright.
2. [US 3 499 029 A, H. Fernholz and H. Neu (Farbwerke Hoechst), filed 1965-01-28, issued
   1970-03-03, "Process for the manufacture of sorbic acid"](https://patents.google.com/patent/US3499029A/en).
   Full text and scan read. **Used for numbers:** Examples 1 and 2 (thermolysis variant, including the acid content of the
   solvent and filtrate) and the
   reaction windows. *Reuse:* as [1].
3. [US 6 437 182 B1, M. Kouno and A. Yamashita (Daicel), issued 2002-08-20, "Process for the
   preparation of sorbic acid"](https://patents.google.com/patent/US6437182B1/en). Full text and
   scan read. **Used for numbers:** Example 1 (col. 5 l. 9–45), crude-acid analyses, the 30–60 °C
   filtration window. *Reuse:* as [1].
4. [US 6 509 498 B1, M. Kouno and A. Yamashita (Daicel), issued 2003-01-21, "Process for the
   preparation of sorbic acid or salts thereof"](https://patents.google.com/patent/US6509498B1/en).
   Full text and scan read. **Used for numbers:** Example 1 and Comparative Example 1 (col. 5
   l. 7 – col. 6 l. 38), carbon dose, pH and temperature windows. *Reuse:* as [1].
5. [US 6 590 122 B1, N. Kamei, M. Kouno and A. Yamashita (Daicel), issued 2003-07-08, "Processes
   for producing polyesters and producing sorbic acid"](https://patents.google.com/patent/US6590122B1/en).
   Full text and scan read. **Used for numbers:** Examples 1–2 and Comparative Examples 1–2
   (col. 4 l. 44 – col. 6 l. 5), the crotonaldehyde purity limits and the molar supply ratio.
   *Reuse:* as [1].
6. [US 6 495 717 B1, N. Kamei, M. Kouno and A. Yamashita (Daicel), issued 2002-12-17, "Process
   for producing sorbic acid or salts thereof"](https://patents.google.com/patent/US6495717B1/en).
   Full text and scan read. **Used for numbers:** Reference Example 2 (col. 6 l. 50 – col. 7
   l. 17) for the salt yield, and Example 1 with Comparative Example 1 (col. 6 l. 6–36) for the
   colour valencies; the 4 vol% and 1 vol% oxygen limits are from claim 1 and the abstract. Reference Example 1's
   product mass is not used, see the inconsistency note. *Reuse:* as [1].
7. [US 3 173 948 A, O. Probst and H. Oehme (Farbwerke Hoechst), filed 1963-01-29, issued
   1965-03-16, "Crystalline potassium sorbate and preparation thereof from a basic aqueous
   solution"](https://patents.google.com/patent/US3173948A/en). Full text and scan read.
   **Used for numbers:** Example 1 and Comparative Example 3 (col. 3 l. 22 – col. 4 l. 36), the
   pH window, the 0.2 % moisture rule and the ~56 % solubility ceiling (col. 1–2). *Reuse:* as [1].
8. [US 10 016 734 B2, H. Wang et al. (Ningbo Wanglong Tech), filed 2016-09-12, issued
   2018-07-10, "Method of producing potassium sorbate particles"](https://patents.google.com/patent/US10016734B2/en).
   Full text and scan read. **Used for numbers:** Embodiments 1 and 6 (col. 3 l. 53 – col. 5
   l. 55) as a present-day comparison, Contrast Embodiment 1 (col. 8 l. 17–27) for the carbon dose, and the granulation and fluid-bed conditions. Its
   Chinese priority document was not used. *Reuse:* as [1] (US publication).
9. [Celanese / Nutrinova, "Nutrinova® Sorbates — Quality Information Pack", version March 2020](https://www.celanese.com/-/media/Food-Ingredients/Files/Brochures/Sorbates-Food-and-Pharma-Quality-information-pack.pdf),
   read through the Internet Archive copy (the live file was not served to an automated
   request). **Qualitative only, no numbers taken:** that the sorbic acid is made synthetically
   from ketene and crotonaldehyde and the potassium sorbate by neutralising it with potassium
   hydroxide (§3.1), the production sequence of the flow chart (§3.2: solvent recovery, cleavage
   of polyester, purification and crystallisation, drying, classifying, packaging, with a
   granule and a powder grade), the raw-material list (§5.10) and the production site. *Reuse:*
   vendor document, all rights reserved — cited as fact, nothing copied, no value used.
10. [Commission Regulation (EU) No 231/2012 laying down specifications for food additives, Annex,
    entries E 200 and E 202](https://www.legislation.gov.uk/eur/2012/231/adopted), adopted text
    read in the UK-hosted copy of the OJ. **Used for numbers:** formulae, molecular weights,
    assay, water/loss on drying, melting range and the acidity/alkalinity limit, restated in our
    own words. *Reuse:* EU law, Decision 2011/833/EU.
11. [US 3 141 904 A, E. R. Lashley and R. C. Myerly (Union Carbide), filed 1961-08-29, issued
    1964-07-21, "Production of crystalline potassium sorbate from sorbic acid and potassium
    carbonate"](https://patents.google.com/patent/US3141904A/en). Full text and scan read.
    **Used for numbers:** Example I (col. 3 l. 25–47), cited only to reject the route. *Reuse:*
    as [1].
12. ECHA registered-substance dossier for hexa-2,4-dienoic acid (CAS 110-44-1), water solubility
    1 560 mg/L at 20 °C by OECD 105 (shake flask), located through the
    [PubChem record for sorbic acid](https://pubchem.ncbi.nlm.nih.gov/compound/643460).
    **Used for one number**, the 20 °C aqueous solubility. *Reuse:* ECHA legal notice —
    reuse with acknowledgement, no substantial part of the database. The Merck Index values in
    the same PubChem section are a copyrighted compilation and are **not** used.
13. [US 3 997 598 A, H. Fernholz, H.-J. Schmidt and F. Wunder (Hoechst), filed 1974-06-20, issued
    1976-12-14, "Process for purifying sorbic acid"](https://patents.google.com/patent/US3997598A/en).
    Full text and scan read. **Used for numbers:** the ~3 % aqueous solubility at 100 °C (col. 1
    l. 32–34), Examples 1, 2 and 11 (col. 3 l. 27–48; col. 5 l. 10–24) and the crystal-size
    statement (col. 3 l. 1–14). Its 20/80 °C salt-solubility table is garbled in the machine
    text into two unmatched columns and **no value from that table is used**. *Reuse:* as [1].
14. [29 CFR 1910.1000 Table Z-1](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml),
    read as govinfo XML and confirmed against the eCFR API. **Used for numbers:** the three
    permissible exposure limits. *Reuse:* US government work.
15. [NIST ThermoML Archive, data file for J. Chem. Thermodynamics 2015, doi:10.1016/j.jct.2015.02.004,
    "Solubility and solution thermodynamics of sorbic acid in eight pure organic solvents"](https://trc.nist.gov/ThermoML/10.1016/j.jct.2015.02.004.json).
    JSON read. **Used for numbers:** the melting temperature (405.3 K), the enthalpy of fusion
    (18.76 kJ/mol) and the existence and range of the mole-fraction solubility sets; no aqueous
    data. *Reuse:* NIST ThermoML Archive, open. The underlying journal article is paywalled and
    was not read.

Set aside, no values used: a Chinese industry report and a Chinese provincial environmental
assessment with a material-balance section were found but carry no open licence; a Chinese
trade article's capacity figures were likewise not used, which is why the capacity above stays
**ASSUMED**. The USDA National Organic Program technical evaluation of potassium sorbate (a
third-party contractor report) was read and confirms the route qualitatively; no number from it
is used. The Ullmann's articles cross-referenced on the issue were not read for this brief.
