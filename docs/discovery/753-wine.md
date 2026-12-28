# Wine from grapes, red and white routes

**Unreviewed discovery brief for [#753](https://github.com/ChemE-as-Code/process-library/issues/753)**
under #174. No process ID is reserved. Calculation maturity and review are *not assessed*.
Numbers in brackets refer to the source register. **ASSUMED** marks a choice made here,
**OPEN** a missing input. *Calculated* values follow from the inputs shown next to them.

## Decision

| Item | Proposal |
| --- | --- |
| First model | Dry still white wine: press, clarify the juice, ferment the juice alone, stabilise cold |
| Second model | Dry still red wine, fermented on the skins, as a separate route |
| Functional unit | 1 m³ of finished bulk wine at 20 °C, 990 kg at 0.990 kg/L (density **ASSUMED**), 11.7 % vol ethanol (calculated) |
| Balance basis | 1,000 kg of grapes at the winery gate |
| Scale class | More than 10,000 t of white grapes per vintage, because the residue figures used depend on size. Design capacity, site and variety are **OPEN** |
| Pomace and lees | Tracked by mass, moisture and tartrate for [#734](734-tartaric-acid.md). They leave as recycled residues without burden |

World production is estimated at 227 million hL for 2025 [1, p. 2]. That is a market figure, not a
plant size.

White comes first for three reasons. Its juice is separated before fermentation, so the
fermenter holds one liquid and the sugar fed can be calculated. Its residues leave in separate
streams. It also uses the cold steps (juice settling, cool fermentation) that decide the
refrigeration load. The disadvantage is that its pomace is unfermented and
carries sugar; red pomace has already given up its sugar and may suit a distillery better.

## Boundary

| | Inside | Outside |
| --- | --- | --- |
| Feed | Grapes at the winery gate, destemming, crushing | Viticulture, harvest, transport |
| Process | Pressing, juice clarification, fermentation, racking, fining, **cold stabilisation (included)**, filtration, bulk storage | Barrel ageing, sparkling wine, sweet wine, dealcoholisation |
| Product | Finished bulk wine in the tank | Bottling, packaging, distribution |
| Residues | Stalks, pomace, juice lees, yeast lees, fining lees and tartar, up to the gate | Distillation, tartrate recovery (#734), composting |
| Services | Refrigeration, cleaning water, wastewater to the gate | Making of yeast, bentonite, SO₂ and cleaning agents |

"Pomace" is used here for pressed skins and seeds; several sources call it marc.

## The two routes

| Step | White | Red |
| --- | --- | --- |
| 1 | Destem and crush | Destem and crush |
| 2 | **Press before fermentation.** Pomace leaves unfermented [2, p. 23] | **Ferment on the skins** |
| 3 | Settle, float or centrifuge the juice; juice lees leave [2, p. 24–25] | **Press after fermentation.** Pomace leaves fermented and holds wine [2, p. 23] |
| 4 | Ferment the clear juice | No juice lees are removed [2, p. 24] |
| 5 | Rack off yeast lees, fine with bentonite | Rack off yeast lees; bentonite use is effectively zero [2, p. 32] |
| 6 | Cold stabilise, filter, store | Cold stabilise, filter, store |
| Skin contact during fermentation | None | Whole fermentation in one measured set [3, §2.1]; duration **OPEN** |
| Fermentation temperature | 16–17 °C in [3, §2.1]; 15–20 °C in trials in 58 m³ tanks [4, pp. 9–11] | 22–23 °C [3, §2.1] |
| Malolactic fermentation | Left out, **ASSUMED** | Usual second step; not in the balance, **OPEN** |

## Fermentation

C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂

Glucose and fructose have the same formula. The theoretical yield is 0.5114 kg of ethanol and
0.4886 kg of CO₂ per kg of sugar (calculated, molar masses from [5]).

**Yield used: 0.454 kg/kg, 88.7 % of theory.** Three laboratories fermenting synthetic must with
230 g/L of sugar found a median of 0.057–0.058 % vol per g/L of sugar consumed
[6, results, Figure 1A]. The midpoint times 789.2 g/L, the density of ethanol at 20 °C (**ASSUMED**),
gives 0.454. Another study reports 0.441 kg/kg for *S. cerevisiae* under nitrogen
[7, Table 2]. Both are laboratory results; a plant yield is **OPEN**.

The other 0.113 kg/kg goes to glycerol, yeast, acids and unmeasured losses. Glycerol alone
is 0.024–0.027 kg/kg [6, Figure 1B]. **ASSUMED**: all of it stays in the liquid, and CO₂ forms only with ethanol.

**CO₂ is biogenic.** Its carbon comes from grape sugar. It is reported as a biogenic emission,
separate from fossil CO₂, and is not a product here. CO₂ bought for blanketing is a different flow, **OPEN**.

## Mass balance per 1,000 kg of grapes

### Inputs

| Input | White | Red | Basis |
| --- | --- | --- | --- |
| Stalks | 3.5 % | 3.5 % | Wineries above 250 t [2, Table 2, p. 10] |
| Pomace | 12 % | 11 % | White above 941 t, red above 4,454 t [2, Table 2] |
| Liquid in the pomace | Juice, removed before fermentation | 53.4 % of pomace mass, fermented with the rest | Red: mean moisture of four samples [18, Table 1]; dissolved solids in it neglected, **ASSUMED** |
| Juice lees | 4 % | none | Above 10,000 t, juice recovered [2, Table 2] |
| Yeast lees | 0.5 % | 0.7 % | Wine recovered [2, Table 2] |
| Sugar in the juice | 210 g/L | 225 g/L | Values the survey itself assumed [2, p. 33] |
| Juice density | 1.09 kg/L | 1.09 kg/L | [2, p. 16]; applied to red, **ASSUMED** |
| Sugar left in the wine | 2 g/L | 2 g/L, also in the wine held by pomace and lees | **ASSUMED** |
| Yeast and ammonium phosphate | 0.2 and 0.1 g/L of juice | same | From 0.15 and 0.075 g per 0.75 L in a winery's 2020 records [8, Table 5] |
| Bentonite | 0.66 kg/t | none | [2, p. 18], added as a 5 % slurry [9, p. 52] |
| Fining lees | 5 % of the wine, plus the bentonite | none | [9, p. 52] gives 5 % by volume; applied by mass, no wine recovered, **ASSUMED** |
| Tartar crystals | 1.14 g/L on 0.7 m³ | **OPEN** | Solubility difference, see cold stabilisation |
| Filtration and transfer loss | 2 % | 2 % | **ASSUMED**, inside the 0.5–5 % in [9, p. 52], which also covers packaging |

**Liquid that ferments.** The two routes differ, because red pomace is pressed after fermentation:

- White: 1,000 − 35 stalks − 120 pomace − 40 juice lees = 805 kg, or 739 L. The juice in the pomace never ferments.
- Red: 1,000 − 35 stalks − 51.3 dry pomace = 913.7 kg, or 838 L. This includes the liquid that later leaves
  in the pomace. After fermentation, 58.7 kg of it is wine held by the 110 kg of wet pomace.

### Result

| kg per 1,000 kg grapes | White | Red (screening) |
| --- | ---: | ---: |
| **In** | | |
| Grapes | 1,000.0 | 1,000.0 |
| Yeast and ammonium phosphate | 0.2 | 0.3 |
| Bentonite with its slurry water | 13.2 | – |
| *Total in* | *1,013.4* | *1,000.3* |
| **Out** | | |
| **Finished bulk wine** | **694.5** | **751.9** |
| Stalks | 35.0 | 35.0 |
| Pomace, wet | 120.0 | 110.0 |
| Juice lees | 40.0 | – |
| Yeast lees | 5.0 | 7.0 |
| Fining lees | 37.3 | – |
| Tartar crystals (potassium bitartrate) | 0.8 | **OPEN**, in the wine |
| CO₂, biogenic | 66.6 | 81.0 |
| Wine lost in filtration and transfers | 14.2 | 15.3 |
| *Total out* | *1,013.4* | *1,000.3* |

**Closure residual:** below 0.05 kg in both columns before rounding. It closes because the wine is found by
difference; the check on it is the next table. SO₂ is **OPEN** and left out. Evaporated
ethanol and water are also **OPEN** and sit in the wine figure.

| Calculated | White | Red |
| --- | ---: | ---: |
| Liquid fermented, L | 739 | 838 |
| Sugar fed to fermentation, kg | 155.1 | 188.6 |
| Sugar consumed, kg | 153.6 | 186.9 |
| Ethanol formed, kg | 69.7 | 84.8 |
| of which held in the pomace, kg | – | 6.0 |
| Ethanol in the finished wine, % vol | 11.7 | 12.8 |
| Finished wine, L | 702 | 759 |
| Grapes per m³ of finished wine, t | 1.43 | 1.32 |

- **Grape sugar:** the white juice before clarification holds 163 kg. If all the water in the pomace is juice (**ASSUMED**),
  another 18 kg stays there. The grapes are then about 18 % sugar by mass.
- **Red ethanol:** taken as spread evenly over wine, yeast lees and the liquid in the pomace, **ASSUMED**.

### Check against reported yields

| Litres of wine per tonne of grapes | White | Red |
| --- | ---: | ---: |
| This balance, after fermentation and before fining | 741 | 775 |
| Australian national mean and range, same point [9, p. 52] | 687 (651–733) | 714 (689–733) |
| This balance, finished | 702 | 759 |
| Finished wine at a large winery, estimate [9, Table 1] | 700 | 700 |

The finished white figure agrees. Both figures after fermentation lie above the reported range, red
by more, so the residue shares are probably low for an average winery. A separate
data set uses 1.31 t of grapes per m³ of wine [10, Tables 13–15].

**Quality of the residue data.** [2] is a survey of 42 wineries in the 2001/02 vintage. Only six
routinely recorded all their wastes, and most of the rest estimated them [2, p. 9]. Large
wineries knew more, because they weigh material sent for processing [2, p. 17]. These are survey
averages, not plant measurements. Small wineries report far more pomace, 25 % for white below
600 t, which the authors think is overestimated [2, p. 16].

## Heat to remove and refrigeration

The reaction releases about 100 kJ per mol of sugar [4, p. 12]. For the white route at 15 °C:

| MJ per 1,000 kg grapes | Value | Inputs |
| --- | ---: | --- |
| **Fermentation heat released** | **85.3** | 153.6 kg of sugar ÷ 180.16 g/mol × 100 kJ/mol; 115 kJ per L of juice |
| Carried off by CO₂ and vapour | −4.4 | 6 kJ/L at 15 °C [4, p. 13] × 739 L |
| Taken up as juice warms from 10 to 15 °C | −14.9 | 805 kg × 3.7 kJ/(kg·K) [11, p. 8] × 5 K |
| **Fermentation heat to remove** | **66** | Sum |
| Chilling pressed juice from 20 to 10 °C | 31 | 845 kg × 3.7 × 10 K; temperatures **ASSUMED** |
| Cooling wine from 15 to 0 °C for stabilisation | 49 | 754 L × 4.3 kJ/(L·K) [4, p. 13] × 15 K; no heat recovery, **ASSUMED** |
| **Total cooling** | **146** | Without heat gains from the surroundings |

For red, the 186.9 kg of sugar consumed releases 104 MJ, or 124 kJ per L of liquid fermented. That includes the
heat from the liquid later held in the pomace. The red cooling duty is **OPEN**.

At a coefficient of performance of 2, which [4, p. 13] uses to include brine losses, 146 MJ needs
about 20 kWh of electricity, or 29 kWh per m³ of wine. That is a lower bound: heat gains
of tanks and brine lines and months of cool storage are **OPEN**.

**Cold stabilisation is included.** Chilling makes potassium bitartrate crystallise in the tank
instead of the bottle. In 12 % vol ethanol its solubility is 2.25 g/L at 15 °C and 1.11 g/L at 0 °C
[12, Table 1]. The 1.14 g/L difference gives 0.8 kg of crystals per 1,000 kg of grapes, if the
wine is saturated at 15 °C (**ASSUMED**). Wine colloids slow crystallisation [12], so the real amount is
**OPEN**. Electrodialysis and crystallisation inhibitors avoid the cold step [13, p. 2] and are later variants.

## Energy, water and additives

The electricity, water and fuel rows are site data supplied by wineries. They can include bottling, so
they are checks for bulk wine, not model inputs.

| Item | Value | Source and limits |
| --- | --- | --- |
| Electricity, whole site | 149 kWh/m³ large, 229 medium, 306 small | Medians of member records, 2018/19 to 2020/21 [10, Tables 13–15] |
| Water, whole site | 3.1 m³/m³ large (2.48 + 0.62 mains) | [10, Table 15] |
| Electricity, one Portuguese winery | 66 kWh/m³ | 325,482 kWh for 4,898 m³ bottled in 2020 [8, Table 3]. It bought most of its wine as must |
| Refrigeration share of electricity | up to 50–70 % | [13, p. 1]. Applied to 149 kWh/m³: 75–105 kWh/m³ |
| Fuel | 1.7 L LPG/m³, large | [10, Table 15] |
| Wastewater | 1.65 m³ per t of grapes | Secondary figure [14, introduction]; 2.4 m³ per m³ of wine here |
| Wastewater strength | COD up to 296 g/L | Review maximum [15, §3.1]; a design value is **OPEN** |
| Sulfur dioxide, dose | **OPEN** | EU limit on total SO₂ in the wine below 5 g/L sugar: 200 mg/L white, 150 mg/L red [16, Annex I B]. At the limit, 0.14 kg stays in the white wine per 1,000 kg of grapes |
| Yeast | 0.15 kg per 1,000 kg grapes | From [8, Table 5] |
| Bentonite | 0.66 kg per 1,000 kg white grapes | [2, p. 18] |
| Filter aid, cleaning agents, other fining agents | **OPEN** | Values in [10] come partly from older models |

Three printed figures are **not used**. [10] gives wastewater as about 3.4 kg per m³ of wine, which does not
fit 3.1 m³ of water. It gives bought CO₂ in tonnes for large sites but in kilograms for the others.
[17, Table 3] gives 4.04 g of SO₂ per 0.75 L of red wine, many times the EU limit.

## Pomace and lees for #734

| Per 1,000 kg white grapes | Wet mass, kg | Moisture | Dry mass, kg | Total tartrate, as tartaric acid |
| --- | ---: | --- | ---: | --- |
| Pomace, unfermented | 120 | 63 %, mean of four white samples, 52–70 % [18, Table 1] | 45 | **OPEN**; only titratable acidity was measured, see below |
| Juice lees | 40 | **OPEN** | **OPEN** | **OPEN** |
| Yeast lees, wine recovered | 5 | 40–80 % for laboratory-spun sediment [19, §3.2] | 1–3 | See below |
| Fining lees | 37 | Almost all wine by assumption; 0.7 kg is bentonite | **OPEN** | **OPEN** |
| Tartar crystals | 0.8 | Dry basis | 0.8 | 0.6 kg |
| Stalks | 35 | 57–77 % [15, Table 3] | 8–15 | **OPEN** |

For red, the pomace is 110 kg at 53 % moisture (mean of four samples, 51–58 % [18, Table 1]), or
51 kg dry. It holds wine instead of juice. The 7 kg of yeast lees have no measured moisture here.

- **Pomace tartrate is OPEN in both routes.** [18, Table 1] reports titratable acidity, expressed as tartaric acid:
  2.9–4.7 % of dry mass for white and 3.1–3.6 % for red. On the dry masses here that is 1.3–2.1 kg and
  1.6–1.8 kg of tartaric acid **equivalents** per 1,000 kg of grapes (calculated).
- **These equivalents are not a tartrate content, nor a limit on it.** Titration counts all acids, including
  malic, which raises the result. It counts bitartrate at half its tartaric acid and misses neutral salts
  such as calcium tartrate, which lowers it. Total tartrate can lie on either side, so the
  equivalents must not feed #734.
- **Wetter lees.** Wineries that do not recover wine report 1.25 % yeast lees above 168 t of white
  grapes and 2.7 % for red [2, p. 31]. The dry matter is similar, the extra mass is wine.
- **A cross-check on lees.** The winery in [8, Table 4] recorded 56 g of lees per 0.75 L, or 52 kg for the 702 L
  here. Yeast and fining lees above add up to 42 kg.

### Total tartrate available

A US government review quotes 4.2–11 g/L of tartrate in musts and 0.4–3.7 g/L in the wines made from them, so
60–90 % is lost to press cake and lees [20, lines 262–265]. On about 0.86 m³ of juice per
1,000 kg of grapes (775 L pressed plus 86 L in the pomace, calculated), that is 3.6–9.5 kg in the
grapes and **2.2–8.5 kg in all residues together**. The split between pomace, lees
and crystals is **OPEN**.

### Agreement with the #734 brief

**The lees figures do not agree, and the difference is not resolved.**

| Tartaric acid in lees | Share of dry mass |
| --- | ---: |
| [#734 brief](734-tartaric-acid.md), moist dregs from a 1963 patent: 54 % water, 14.2 % potassium bitartrate, 0.8 % calcium tartrate | 25.6 %, or 11.8 % of wet mass (calculated) |
| Extracts of 28 Greek lees sediments, 2022 [19, Table 4] | 0–5 %, mostly 1.4–2.4 % |

The 2022 values are what a laboratory extraction dissolved, so they may miss solid bitartrate.
They also include lees sampled before fermentation ended. The patent's dregs had already lost
their alcohol, and could be a richer mixture with tank crust.

Until a total-tartrate analysis exists, neither number should be used for a linked model:

- At 11.8 % of wet mass, the 5 kg of yeast lees would hold 0.6 kg of tartaric acid. The 10.3 t of moist
  dregs that #734 needs per tonne of acid in calcium tartrate would take about 2,100 t of grapes.
- From the total above, the 1,209 kg of tartaric acid in that feed is present in the residues of
  140–550 t of grapes. Collecting only yeast lees therefore misses most of it.

The hand-over between the briefs should be **kg of total tartaric acid per tonne of wet residue,
with moisture, ethanol and calcium stated**. #734 takes lees with the alcohol already removed, so a
distillation step lies between the two boundaries and belongs to neither yet.

## Treatment of pomace and lees in the inventory

**Proposal: residues sent to recovery, not co-products.** Under the
[system model](../system-model.md), section 3, material sent to recycling leaves without burden and earns no
credit. The wine carries the whole winery, and #734 receives lees free of upstream burden but carries
their transport, distillation and treatment.

- **Reason:** the economics are mixed. In [2, p. 13] some wineries were paid for residues, others
  had them collected free or paid for transport. Pomace was most often dumped or piled, and
  extraction came second [2, Table 5, p. 12]. In the EU, producers must dispose of these by-products under
  set conditions, and wine may not be made from them [21, Annex VIII, Part II, D].
- **What would change it:** a steady positive price at the winery gate. Pomace is more than 1 % of
  the output mass, so it would count as a co-product under section 2. Allocation would be economic if the price
  ratio of wine to pomace is above 5, which is likely but **OPEN**.
- **Residues without a recovery route**, such as dumped pomace or wastewater, stay with the wine as waste treatment.

## Seasonal batch operation

Grapes arrive once a year. One industrial winery in Italy had eight weeks of raised power demand
around harvest. Its peak was four times the average of the other weeks, and it rented extra
chillers for about two months [22, pp. 475–476].

- **Library basis:** [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) describes a dedicated train and
  accepts time-averaged flows for a Tier 0/1 batch entry, with the batch operation stated in `basis`. This suits the inventory per m³.
- **Equipment:** averages must not size the plant. Presses, fermenters and refrigeration follow the
  harvest peak, storage follows the annual volume.
- **Conflict to settle:** the ADR assumes batches all year. A winery has one short campaign, and its
  tanks later serve as storage. How to state this is **OPEN**.

## Library overlap

| Entry | Link |
| --- | --- |
| `bioethanol-sugarcane-1` | Same reaction with yeast recycle, at higher temperature; a source of model structure, not of wine data |
| #734 tartaric acid | Takes lees and tartar, after alcohol removal |
| #735 [tartrate salts](735-tartrate-salts.md) | Uses the same bitartrate |

## Open items

- **Tartrate:** total tartaric acid, moisture, ethanol and calcium for each residue from one winery. This blocks the link to #734.
- **Yield:** weighed grapes, wine and residues from one large white winery over a vintage. The balance now rests on a survey.
- **Juice lees:** moisture and sugar. They are the second-largest solid residue of the white route.
- **Ethanol:** plant yield, evaporation with CO₂, and alcohol left in lees.
- **Refrigeration:** metered use split into juice chilling, fermentation, stabilisation and storage.
- **Water:** use and wastewater load without bottling, with cleaning agents.
- **Additives:** SO₂ dose and losses, filter aid.
- **Red route:** skin contact time, pumping over, malolactic fermentation, crystals.
- **Inventory:** residue prices, and grapes as an upstream dataset.
- **Safety:** not assessed. Start with CO₂ in cellars and tanks, SO₂, confined spaces, ammonia
  refrigerant and ethanol vapour.

## Next deliverable

A white-wine stream table for one named or fully specified winery, from grapes to bulk wine, with separate closures for
water, sugar, ethanol and total tartaric acid. It needs one vintage of weighed residue data with a
total-tartrate analysis of pomace and each lees stream. That table then replaces the feed assumption in #734.

## Source register

All listed sources except [23] were read in the cited passages. Facts are restated in our own words; no
table, figure or text is copied. "Facts only" means no open licence was found.

1. OIV, [State of the world wine sector in 2025, press release](https://www.oiv.int/sites/default/files/2026-05/OIV_EN_Press_release_State-of_the_World-Wine_Sector_1.pdf), 12 May 2026. Facts only.
2. T. Bacic, [Recovery of valuable products from lees](https://www.wineaustralia.com/getmedia/a5fe1546-389d-45ef-bc85-e651097b1e79/UM-01-01), University of Melbourne, project UM 01/01, 2003. Winery survey. Facts only.
3. P. Sancho-Galán et al., [winemaking lees](https://doi.org/10.3390/agronomy10070996), *Agronomy* 10, 996, 2020. CC BY 4.0.
4. AWRI, [Winery B case study report 1](https://www.awri.com.au/wp-content/uploads/WineryB-CaseStudyReport1.pdf), fermentation cooling trials. Printed page numbers. Facts only.
5. `chemicals` 1.5.2 (MIT), molar masses.
6. P. Romano et al., [protocol for *S. cerevisiae* wine strains](https://pmc.ncbi.nlm.nih.gov/articles/PMC8963721/), *Frontiers in Microbiology* 13, 2022. CC BY.
7. [Oxygen and the alcohol content of wine](https://doi.org/10.1007/s00253-014-6321-3), *Applied Microbiology and Biotechnology*, 2015. CC BY.
8. M. C. Zampieri Macome, [Life cycle assessment of a Vinho Verde winery](https://bibliotecadigital.ipb.pt/server/api/core/bitstreams/3307fbf9-03a8-4516-ae41-420196e046cd/content), thesis, Escola Superior Agrária de Bragança, 2022. Winery records for 2020. Its pomace and stalk figures are from literature and are not used. Facts only.
9. G. Cowey, [How much wine to expect per tonne of grapes](https://www.awri.com.au/wp-content/uploads/2021/10/s2259.pdf), *Grapegrower & Winemaker* 693, 52–53, 2021. Facts only.
10. K. Hirlam, [LCA of the Australian wine industry](https://www.wineaustralia.com/getcontentasset/5996a3e5-3cbd-40d8-bbb9-8d632f443652/2a6464f5-7547-4f96-aacf-a0c3da1718f8/awr-2201-lca-final-report.pdf?language=en-AU), AWR 2201, 2023. Only winery activity data are used, no background-database values or impact results. Facts only.
11. AWRI, [Improving winery refrigeration efficiency](https://www.awri.com.au/wp-content/uploads/ImprovingRefrigerationEfficiency.pdf), 2012. Copyright AWRI; facts only.
12. AWRI, [Potassium instability](https://www.awri.com.au/?p=1092), web page. Its Table 1 uses data of Berg and Keefer, 1958, not read here. Facts only.
13. AWRI, [Winery refrigeration case study](https://www.awri.com.au/wp-content/uploads/2014/06/Winery-refrigeration-case-study.pdf), 2017. Facts only.
14. [Membrane filtration of red wine lees](https://doi.org/10.3390/membranes12040353), *Membranes* 12, 353, 2022. CC BY 4.0. Its wastewater figure cites an earlier study.
15. [Winery residues in integrated biorefineries](https://doi.org/10.3390/molecules27154709), review, *Molecules* 27, 4709, 2022. CC BY 4.0.
16. [Regulation (EU) 2019/934](https://eur-lex.europa.eu/eli/reg_del/2019/934/oj), original text of 2019 read; later amendments not checked. Reuse permitted with acknowledgement.
17. [LCA of red and white wine in Brazil](https://doi.org/10.3390/resources13070088), *Resources* 13, 88, 2024. CC BY 4.0. No value used.
18. [Composition of grape pomaces in Virginia](https://doi.org/10.3390/foods8120667), *Foods* 8, 667, 2019. CC BY 4.0. Eight samples from three wineries.
19. [Microwave extraction of wine lees](https://doi.org/10.3390/molecules27072189), *Molecules* 27, 2189, 2022. CC BY 4.0.
20. USDA Agricultural Marketing Service, [technical report on potassium acid tartrate](https://www.ams.usda.gov/sites/default/files/media/Potassium%20Acid%20Tartrate%20TR%20Final%2001%2011%2017.pdf), 2017. US government report; it quotes Nagel et al., 1972, not read here.
21. [Regulation (EU) No 1308/2013](https://eur-lex.europa.eu/eli/reg/2013/1308/oj), original text of 2013 read; later amendments not checked. Reuse permitted with acknowledgement.
22. M. Bietresato et al., [power demand of a wine plant](https://doi.org/10.22616/ERDev.2023.22.TF103), *Engineering for Rural Development*, 2023, 473–478. Metered data. Facts only.
23. [Ullmann's Encyclopedia chapter](https://doi.org/10.1002/14356007.u28_u02). Proprietary, pointer from the issue, not read and not used for any value.
