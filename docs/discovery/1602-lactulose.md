# Lactulose

**First model proposed for [#1602](https://github.com/ChemE-as-Code/process-library/issues/1602)**: **lactulose concentrate**, the pharmaceutical syrup, made from purchased lactose by base-catalysed isomerisation with sodium hydroxide at limited conversion, with the unconverted lactose crystallised out and recycled. Crystalline lactulose is a named variant that sits downstream of a deeper purification. The complexing-agent routes (sodium aluminate, boric acid, borax) are alternatives with their own recovery loop.

This is an unreviewed brief. No process ID is reserved, maturity is unassessed, and grade, capacity and boundary await agreement. Numbers in parentheses such as (1) point to the source register, which states the reuse basis of each source. US patents are cited by column and line. Values without a source are marked **ASSUMED** or left **OPEN**.

## Choice of product: the concentrate, not the crystals

Both forms are sold, and both are registered. The US drug master file list (6) carries lactulose under three subjects — "solution", "concentrate" and "crystals" — and the two finished dosage forms differ by one number that decides the whole purification train.

| Product | Related sugars allowed | Source |
| --- | --- | --- |
| Lactulose Solution USP, 10 g per 15 mL | under 1.6 g galactose, under 1.2 g lactose and at most 0.1 g fructose per 10 g lactulose, that is **16 %, 12 % and 1 % on lactulose** | (7) label text, Description |
| Crystalline lactulose for reconstitution | **galactose and lactose together under 3 %** on lactulose; pH 3.0–7.0 | (8) label text, Description |

**The concentrate is the reference** for three reasons. It is the form the isomerisation plant naturally makes: every route below ends in a syrup, and the crystals are a further operation on an already purified syrup. It is the form most of the registered API is sold as — the oldest and still active drug master files describe a 50 % syrup (6). And its specification is five times looser on related sugars, so it does not need the extra separation that the crystals do.

**How the two differ in the plant.** To reach a concentrate the isomerisate must lose its salt and its degradation acids, and most of its unconverted lactose; galactose stays in the product up to 16 % on lactulose. To reach crystals the syrup must first be lifted to above 95 % lactulose on dry substance (19), which needs either a bromine oxidation of the reducing sugars followed by a five-bed exchange train (17) or a chromatographic separation (11, 13). That second purification brings a **second recycle**: the lactose and galactose it removes come back as a dilute raffinate, not as the clean crystalline lactose crop of the concentrate plant. Crystallisation then runs at 54–69 % per cycle (20), so a mother-liquor loop is added on top.

Crystalline lactulose is therefore **Variant A** below, taking a purified concentrate as its feed, and the two can share a site.

## Routes

| Route | Decision | Evidence and consequence |
| --- | --- | --- |
| NaOH under 0.54 % on lactose, 70–130 °C, minutes; lactose crystallised and recycled | **Reference case** | 21.4 % lactulose on lactose per pass at a galactose/lactulose ratio of 0.15 (1) col 2, l. 46–58. No foreign ion enters but sodium. Low per-pass yield, so the recycle and the evaporator are large |
| Alkali sulfite, 0.1 mol/kg lactose, boiling, 20 min | Variant of the same | The only patent with a complete charge and product analysis (2) col 3, l. 36–54, and the only measured colour (2) col 3, l. 5–19. Sulfite is not recycled and adds to the salt load |
| MgO with sodium hydrosulphite, 0.1 % each, 100 °C, 10 min | Variant of the same | 35–40 % lactulose on lactose, syrup 50 % lactulose with 4–5 % galactose (3) col 2, l. 8–16. Magnesium and sodium both leave on the resin |
| NaOH 1–30 % on lactose, then chromatographic separation | Not selected for the concentrate | 10 % NaOH gives 53 % lactulose but **31.7 % galactose** on solids, G/L about 0.60 (13) col 6, l. 38 to col 7, l. 18. That misses the 16 % label limit by a factor of four and only a chromatograph recovers it |
| Sodium aluminate, 0.5–2 mol/mol lactose, 25–50 °C, 6–16 h, agent calcined back | Alternative | Conversion 55–65 % at 83–85 % selectivity, or 90–95 % at 68–75 % (5) col 2, l. 20–23 and l. 59–62. Al(OH)₃ must be filtered and calcined at 750–900 °C; the earlier version (4) neutralised with sulfuric acid and made sodium sulfate, which (5) col 1, l. 46–50 calls the reason it changed to CO₂ |
| Boric acid 1:1 on lactose with a tertiary amine, pH 11 | Alternative | 83 % lactulose at 40 °C in 96 h, 87 % at 70 °C in 4 h, with under 5 % monosaccharides (9) Tables 1 and 2. Boric acid is a reprotoxic 1B substance of very high concern (22, 23); it must be taken down to 1–5 ppm in the syrup (10) col 4, l. 46–47 |
| Borax with the sodium recycled by electrodialysis or ion exchange | Alternative | 54.7 % conversion at 95 °C in 3 h, calculated from the charge in (11) col 2, l. 60–65. Avoids the aluminium solid but keeps boron in the circuit |
| Cellobiose 2-epimerase on lactose, no alkali | **Watch, not yet modelled** | The thermodynamic equilibrium is about 30.5 % lactose, 55 % lactulose and 14.5 % epilactose on total sugars; an engineered enzyme reaches 64 % lactulose with only 4.6 % epilactose from 400 g/L lactose in 1 h at 80 °C, at 256 g L⁻¹ h⁻¹ (30). The same paper, from authors at a lactulose maker, says the common industrial process is still high-temperature alkaline isomerisation, and that the enzyme route is a first step. **No operating plant is named in any source read** |
| β-Galactosidase transgalactosylation from lactose and fructose | **Out of scope** | Galacto-oligosaccharides compete: 46 g/L of them against 28 g/L of lactulose at the best condition reported (31). The product would not be a pharmacopoeial concentrate |

**One entry or several?** Model the concentrate first. Add the crystals as a second case of the same entry, since they share the reactor and the first purification. Give the aluminate and borate routes their own design cases only if a reviewer wants the comparison — they change the effluent, not the product.

**Child issues.** None is proposed here. The feed is the subject of [#1059](https://github.com/ChemE-as-Code/process-library/issues/1059) (lactose recovery) and [#750](https://github.com/ChemE-as-Code/process-library/issues/750) (whey fractionation); [#706](https://github.com/ChemE-as-Code/process-library/issues/706) (lactitol) starts from the same purchased lactose and should share whatever feed definition is agreed here.

## Reported conditions, reference route

| Item | Reported | Source |
| --- | --- | --- |
| Caustic dose | under 0.54 %, preferably 0.27–0.54 wt% on lactose | (1) col 1, l. 67 to col 2, l. 3; claim 1, col 6, l. 33–37 |
| Caustic strength as dosed | 2–10 wt%; stronger gives local alkalinity and extra evaporation | (1) col 4, l. 19–24 |
| Temperature | 70–130 °C, continuous operation possible; mixing below 70 °C before heating | (1) col 4, l. 11–27 |
| Lactose concentration | 25–33 wt% in the examples | (1) col 5, l. 17–19 and l. 33–36 |
| Performance against dose | 0.27 % → 14.3 % and G/L 0.10; 0.54 % → 21.4 % and G/L 0.15; Ca(OH)₂ 1.0 % → 21.3 % at G/L 0.25; Na₂CO₃ 1.0 % → 12.0 % at G/L 0.17 | (1) col 2, l. 46–58 |
| Ceiling on dose | the stated maximum rises only from 21.4 % at 0.54 % to 28.5 % at 1.50 % NaOH | (1) col 3, l. 38–52 |
| Reactor realisation | plate pasteuriser to 95 °C, then a 3 min holding tank, then a plate cooler to 30 °C | (1) col 6, l. 7–22 |
| Work-up | cation then anion resin; concentrate to 60–70 % solids and crystallise lactose, three times | (1) col 5, l. 17–31 |
| Why crystallise the lactose | lime-complex precipitation and methanol extraction were both tried; the patent reports crystallising the lactose out as the cheapest of the three | (1) col 4, l. 40–50 |
| Product of Example 1 | 38.8 kg of syrup at 69 % solids, 80 % lactulose and 12 % galactose on solids, from 100 kg of lactose | (1) col 5, l. 17–31 |
| Lactose recovery, sulfite variant | about 70 kg recovered per 100 kg of lactose monohydrate charged | (2) col 2, l. 20–22 |
| Colour, sulfite variant | colour index ε₅₆₀ of 0.0, against 0.84–2.44 for the alkali comparisons | (2) col 3, l. 5–19 |
| Evaporation, aluminate route | 3.0–3.5 kPa at 40 °C to 67.8–71.4 °Brix | (5) col 4, l. 13–15 |

**What Table I actually reports.** The column headed "conversion" in (1) is not lactose conversion: it is the lactulose made as a percentage of the lactose charged. Example 1 proves it. Its 38.8 kg of syrup at 69 % solids and 80 % lactulose hold **21.42 kg of lactulose per 100 kg of lactose**, against the 21.4 % in Table I at the same 0.54 % dose, and **3.21 kg of galactose**, which is exactly 0.15 times the lactulose, the G/L of that row. Reading the figure as lactose conversion would understate the lactose that has to be recycled, and the later patent (13) col 2, l. 30–47, which dismisses this route as yielding only some 20 %, makes that mistake in the other direction by ignoring the recycle.

**The sulfite example, recalculated.** (2) charges 250 g of lactose monohydrate and recovers 176.3 g of it, with a syrup of 54.5 g of solids holding 38.7 g lactulose, 8.2 g galactose, 3.8 g lactose and 3.8 g unidentified sugars. On the 237.50 g of anhydrous lactose that is a **lactose conversion of 27.9 %**, a **lactulose selectivity of 58.4 %** on lactose consumed and a yield of 16.3 % on lactose charged, close to the 16 kg per 100 kg the patent claims. The syrup is 71.0 % lactulose and 15.0 % galactose on 69.9 % dry substance. Carbon does not close: **24.3 % of the carbon in the consumed lactose is in none of the four reported products** and must have left as acids and colour on the ion exchanger. This is the single most useful figure in the whole set, because no patent quantifies that loss directly.

## Proposed basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of lactulose concentrate at 69 % dry substance, holding 552 kg of lactulose | Dry substance and composition from (1) Example 1; the unit itself is an **ASSUMED** choice |
| Product composition, on dry substance | lactulose 80.0 %, galactose 12.0 %, other 8.0 % | (1) col 5, l. 28–31 |
| Split of the 8 % "other" | lactose 4.0 %, epilactose 2.0 %, other monosaccharides 2.0 % | **ASSUMED** — (1) does not resolve it — but see the check below |
| Related-sugar check | galactose 15.0 %, lactose 5.0 % and epilactose 2.5 % on lactulose, against limits of 16 %, 12 % and 8 % | Calculated against (7) and the monograph limits restated in (30) |
| Capacity | 5 kt/a of concentrate, about 2.8 kt/a of contained lactulose | **ASSUMED**, for scale only. (30) puts world output at a few thousand tonnes a year; no plant capacity with open terms was found, and no tariff code separates lactulose from other chemically pure sugars |
| Operation | continuous reaction, batch crystallisation, 330 d/a | **ASSUMED**, after the plate-pasteuriser reactor of (1) col 6, l. 7–22 |
| Site | Europe, unspecified | **ASSUMED**. The FDA establishment file (6) does list an API site for lactulose at Linz, Austria |
| Feed | α-lactose monohydrate, at least 99 %, purchased dry | Purity from (13) col 3, l. 28–32; the monohydrate form is **ASSUMED** |
| Caustic | 50 wt% purchased, diluted on site to at most 10 wt% before dosing | Strength of `chlor-alkali-1`; the 10 wt% ceiling from (1) col 4, l. 19–24 |
| Reactor | 30 wt% lactose, 90 °C, about 5 min, 0.54 % NaOH on lactose | **ASSUMED** point inside the windows of (1) |
| Lactose crystallisers | three in series, each fed at 70 % dry substance and cooled to 10 °C, equal crops, no centrifuge wash | **ASSUMED**. (1) col 5, l. 17–31 gives only the 60–70 % solids window and that the crystallisation is repeated three times; it gives **no crystallisation temperature, no crop split and no wash rate**, and 10 °C is taken from the chilled-water range of this brief, not from a source |
| Evaporators | main evaporator in a triple effect, the three re-concentrations in single effect, 2.4 MJ/kg of water throughout | **ASSUMED**. The only sourced constraint is the 40–50 °C vacuum of (5) col 4, l. 13–15 |

**The assumed product composition is confirmed by measurement, except in galactose.** Three named commercial syrups analysed by HPLC (32) hold, on lactulose, 4.9–5.7 % lactose, 1.9–2.6 % epilactose and 0.7–0.9 % fructose. The split assumed above gives 5.0 % lactose and 2.5 % epilactose — inside both ranges, which is a real check on a figure that had to be guessed. The galactose is the exception: the measured syrups carry 9.3–10.6 %, against the 15.0 % of this case. Commercial practice therefore sits nearer the 0.27 % caustic dose of (1), which gives G/L 0.10, than the 0.54 % taken here. **The reference case is at the aggressive end of the route, and the consequence is quantified below.**

**Specification limits, restated from (30)**, which is itself an open-access paper and not the monograph: on lactulose, lactose at most 12 %, galactose 16 %, epilactose 8 %, tagatose 4 % and fructose 1 %. These agree with the label limits of (7). The monographs themselves (21) are paywalled and no number is taken from them.

**Inside the boundary:** lactose dissolution, caustic dilution and dosing, the isomerisation reactor and its cooler, evaporation, the lactose crystalliser, centrifuge and redissolution recycle, the cation and anion exchange beds and their regeneration, the final evaporator, and filling. For Variant A also the purification to above 95 % lactulose, the crystalliser, the centrifuge and the dryer.

**Outside the boundary:** milk and whey handling, lactose manufacture ([#1059](https://github.com/ChemE-as-Code/process-library/issues/1059)), caustic, acid and resin manufacture, dilution of the concentrate into the finished dosage form, and packaging beyond the bulk container.

## Calculated balance, reference case

Lactose and lactulose are isomers, so the isomerisation moves no mass. Everything interesting is in the side reactions, the recycle and the water. The scheme below lumps them in a way that closes on atoms: the alkaline degradation products of a hexose — galactose, fructose, tagatose and the isosaccharinic acids — are all **C₆H₁₂O₆ isomers**, so one lactose and one water give exactly two of them.

- R1, isomerisation: C₁₂H₂₂O₁₁ → C₁₂H₂₂O₁₁ (lactulose)
- R2, epimerisation: C₁₂H₂₂O₁₁ → C₁₂H₂₂O₁₁ (epilactose)
- R3, hydrolysis and degradation: C₁₂H₂₂O₁₁ + H₂O → 2 C₆H₁₂O₆ (galactose, neutral monosaccharides, degradation acids)

**Design point.** Per-pass lactulose yield 21.42 % on lactose charged and G/L 0.15, from (1) col 2, l. 46–58 and col 5, l. 17–31. **ASSUMED:** galactose is half of the C₆ made, because hydrolysis liberates one galactose against one glucose-derived unit; the acids are removed quantitatively on the anion bed; the recovered lactose crystals are recycled without loss; ion-exchange regeneration takes 2.0 equivalents of regenerant per equivalent exchanged; the combined regenerant effluent is at 4 wt% dissolved solids. Atomic masses are from (25).

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| α-Lactose monohydrate | 790.23 | |
| Sodium hydroxide, catalyst | 13.92 | |
| Hydrochloric acid, cation regenerant | 25.37 | |
| Sodium hydroxide, anion regenerant | 30.64 | |
| Demineralised water, net | 3127.08 | |
| Lactulose, in the concentrate | | 552.00 |
| Galactose, in the concentrate | | 82.80 |
| Lactose, in the concentrate | | 27.60 |
| Epilactose, in the concentrate | | 13.80 |
| Other monosaccharides, in the concentrate | | 13.80 |
| Water, in the concentrate | | 310.00 |
| Sodium chloride, in the regenerant effluent | | 40.67 |
| Sodium salts of the degradation acids | | 77.42 |
| Sodium hydroxide, excess in the effluent | | 1.40 |
| Water, in the regenerant effluent | | 2867.75 |
| **Total** | **3987.23** | **3987.23** |

| Element | C | H | O | Na | Cl |
| --- | ---: | ---: | ---: | ---: | ---: |
| In = out, kg | 316.10 | 404.79 | 3216.06 | 25.61 | 24.67 |

Mass and all five elements close to 0.00 kg on unrounded values. Closure confirms the arithmetic, not plant performance.

### Streams that do not cross the gate

| Quantity | Value | How it follows |
| --- | ---: | --- |
| Lactose through the reactor per cycle, fresh plus recycle | 2577 kg | 552 kg of lactulose at the 21.42 % per-pass yield |
| Lactose consumed per pass | 723 kg, a **28.1 % lactose conversion** | R1 + R2 + R3 above |
| Lactose crystallised and recycled | 1826 kg anhydrous, **1922 kg of monohydrate crystals** carrying 96 kg of water of crystallisation, 2.43 times the fresh feed | by difference on the reactor throughput, the crystals at 5.00 wt% water on crystal mass |
| Overall lactulose yield on fresh lactose | **73.5 %** | 552 kg from 751 kg of anhydrous lactose |
| Degradation acids removed on the anion bed | 69.0 kg, 0.383 kmol | R3 less the galactose and the neutral monosaccharides kept in the product |
| Water into the reactor, 30 wt% on lactose | 6013 kg | the lactose throughput at the assumed reactor strength |
| Water evaporated per tonne of concentrate, all four duties | **5599 kg** | the stage table below |

### Evaporation, stage by stage

(1) col 5, l. 17–31 concentrates to 60–70 % solids and crystallises the lactose **three times**. One
evaporation from the reactor strength to 70 % dry substance therefore does not cover the circuit:
each crop of crystals takes solids out of the liquor, so the liquor falls below 70 % and has to be
re-concentrated before the next cooling, and the last mother liquor has to be brought up to the
product's 69 %. **ASSUMED** for the staging: the ion-exchange beds sit on the dilute stream, ahead
of the first evaporator, as in (1); the three crops are equal; each crystalliser is fed at 70 % dry
substance; the crystals leave as α-lactose monohydrate, whose water of crystallisation is **5.00 wt%
of the crystal mass, which is 5.26 wt% of the anhydrous lactose in it** (18.02 of 360.31 g/mol, against
18.02 on 342.30), and it is the second figure that applies here because the crops are counted as
anhydrous lactose; and the centrifuge is not washed, so no wash water enters.

| Duty | Liquor in → out | Water evaporated, kg |
| --- | --- | ---: |
| E1, main evaporator | 29.5 % → 70 % dry substance | 4926 |
| E2, after the first crop | 64.6 % → 70 % | 229 |
| E3, after the second crop | 62.3 % → 70 % | 229 |
| E4, final evaporator on the product liquor | 56.8 % → 69 % | 215 |
| **Total per tonne of concentrate** | | **5599** |

The three crops carry 96 kg of water away as monohydrate — 5.26 % of the 1826 kg of anhydrous lactose
in them, equally 5.00 % of the 1922 kg they weigh as crystals — which returns to the circuit when they are
redissolved; the product keeps 310 kg; and 5599 kg leave as vapour. Those three add up to the 6005 kg
of water that leaves the reactor, so the water closes over the whole recovery train and not only over
E1. **The main evaporator is 88 % of the duty and the three re-concentrations 12 %** — counting E1
alone would understate the circuit by about one eighth, not by the factor the three crystallisations
might suggest, because each later stage works on a liquor several times smaller than the first.

Energy follows the staging. At the **ASSUMED** 2.4 MJ/kg of water, a single effect throughout is
13.4 GJ/t of concentrate. Only E1 is large enough to carry a multiple-effect train: in a triple
effect it needs 3.9 GJ/t, while E2 to E4 are small, viscous, and held under the 40–50 °C vacuum of
(5) col 4, l. 13–15, so they are taken as single-effect here and cost 1.6 GJ/t between them. The
reference case is therefore **5.6 GJ/t of concentrate, 10.1 GJ per tonne of contained lactulose**.
Putting every duty in a triple effect would give 4.5 GJ/t and 8.1 GJ/t respectively; that is the
floor, and whether the small duties can reach it is [open question 4](#open-questions).

## What the balance shows

- **The galactose limit, not the yield, sets the caustic dose.** The label allows 16 g of galactose per 100 g of lactulose (7). At 0.54 % NaOH the route makes 15 g, which leaves almost no margin; at 1.0 % NaOH (1) Table II gains only four points of yield, and at 10 % NaOH the ratio is 0.60 (13), four times the limit. That is the whole reason the hard-caustic route needs a chromatograph and the mild one does not — and the reason a complexing agent is attractive: it buys conversion without buying galactose.
- **Tightening the galactose costs evaporation, not yield.** Dropping to the 0.27 % dose would bring the syrup to the measured commercial G/L of 0.10, but the per-pass lactulose yield falls to 14.3 % (1) Table I and the reactor throughput rises from 2577 to 3860 kg of lactose. Run through the same four duties, the **evaporation rises by half, from 5.60 to 8.54 t of water for the same 552 kg of contained lactulose** (E1 alone, 4.93 to 7.36 t). On the same staging rule the energy rises from 5.55 to **8.71 GJ per 552 kg of contained lactulose** — 5.89 GJ for E1 in a triple effect plus 2.82 GJ for the three single-effect re-concentrations, the latter now a third of the total because the re-concentrations grow with the recycle while E1 is divided by three. It does not rise to 8.5: that is the water tonnage, not an energy. Both cases are stated per 552 kg of lactulose rather than per tonne of concentrate, because at the lower dose the syrup carries less galactose and the same lactulose comes as 960 kg of 69 % concentrate instead of 1000 kg. The overall yield on fresh lactose barely moves, because the lactose is recycled either way. This is the central trade-off of the route and it should be a design case, not a fixed choice.
- **The separation works because the two sugars differ twelvefold in solubility.** At 30 °C lactose dissolves to 0.25 g per g of water (33) while lactulose reaches 76 wt% of the solution, about 3.2 g per g of water (34) — a ratio of 12.8. That is what lets a simple cooling crystallisation pull the lactose out and leave the lactulose behind, and it is why no distillation or extraction is needed anywhere in this plant.
- **The recycle, not the reaction, is the plant.** The lactose crystalliser and centrifuge handle 1922 kg of crystals for every 790 kg of lactose bought, and the reactor sees 2577 kg of lactose per tonne of product. Low per-pass conversion is a deliberate choice, and it is paid for in equipment size, not in yield: 73.5 % overall on fresh lactose.
- **Evaporation dominates the energy.** 5.6 t of water per tonne of concentrate must leave the circuit each pass, across the main evaporator and the three re-concentrations the triple crystallisation of (1) forces. At an **ASSUMED** 2.4 MJ/kg that is 13.4 GJ/t in a single effect throughout, **5.6 GJ/t of concentrate and 10.1 GJ per tonne of contained lactulose** with the main duty in a triple effect, and 4.5 GJ/t at best if the small duties could be staged too. Returning the condensate to redissolve the recycled lactose saves water but **no steam**: the water still has to leave the circuit on every pass. Multiple effect or mechanical vapour recompression is the first thing to study, and the 40–50 °C vacuum of (5) col 4, l. 13–15 is a constraint on how it can be done, because hot alkaline sugar browns.
- **The effluent is organic, not saline.** 69 kg of degradation acids per tonne of concentrate leave as their sodium salts, about **74 kg of COD per tonne of concentrate, 133 kg per tonne of contained lactulose** at the 1.067 g O₂/g of a hexose. Against that the inorganic load is small: 41 kg of sodium chloride. The acids are sugar fragments and should be readily biodegradable, which makes `anaerobic-wastewater-pretreatment-1` a better first partner than `utility-wwtp` alone.
- **The acid lump is supported, not invented.** The scheme puts 9.1 % of the carbon of the consumed lactose into acids and colour. The recalculated sulfite example of (2) loses 24.3 % the same way under a harsher, boiling, 20 min regime. The reference case being the milder of the two, a lower figure is what one would expect, but the two are not independent of the assumption that galactose is half the C₆ made.
- **Water demand is set by the resin, not the reaction.** The net demineralised water, 3.1 t/t, is almost all regenerant dilution and rinse at the **ASSUMED** 4 % effluent strength. The reaction itself consumes 8 kg. A real figure for rinse water would change this number more than any reaction parameter would.

## Variant A: crystalline lactulose

| Step | Reported | Source |
| --- | --- | --- |
| Purification before crystallising | bromine oxidation with calcium carbonate, then five beds ending in a bisulphite-form anion resin at 5 °C; or a boron-selective resin at 1–3 bed volumes per hour | (17) col 2, l. 17–24 and col 3, l. 13–28; (19) col 2, l. 14–27 |
| Purity reached | from 74–82 % to **above 95 % lactulose on dry substance**; 97.3 % in one example | (19) col 2, l. 15–28; col 5, l. 9–26 |
| Crystallisation from water | concentrate to 65–70 % lactulose, seed at 13–35 °C, cool to 10–15 °C, hold 24–36 h | (20) col 2, l. 40–65; col 3, l. 29 to col 4, l. 32 |
| Yield and purity | **54.5 %, 61.7 % and 68.5 %** per cycle on 1000 kg charges, at 98.3 % to above 99 % | (20) col 3, l. 29 to col 4, l. 32 |
| Crystallisation from ethanol | 96 % ethanol at about 15 parts on the dried residue, reflux then 15–20 °C; 35–40 % of the lactulose in the syrup, 98–99 % pure; **ethanol loss 5–10 %**, lactulose loss 3–5 % | (3) col 2, l. 20–50 |
| Trihydrate | seed 3 g/kg, cool 15 °C to 5 °C over 7 days, fluid-bed dry 4 h at 30 °C; 99.7 % trihydrate | (15) col 7, l. 21–52 |
| Anhydrate | dry the trihydrate at 45–75 °C and 3.3–13 kPa, 0.2–0.6 °C/min; at atmospheric pressure the crystals melt to jelly, at 0.5 kPa the powder deliquesces | (16) col 3, l. 15–67 |

**Which solid?** The trihydrate C₁₂H₂₂O₁₁·3H₂O is 86.36 wt% lactulose and 13.64 wt% water by its formula, which matches the 85.8 % assay and 14.0 % Karl Fischer water of (15) col 7, l. 40–52. One tonne of anhydrate therefore needs 1158 kg of trihydrate and 158 kg of water must be driven off under vacuum. (15) col 2, l. 12–25 states that the anhydrous crystals that preceded it deliquesce and brown in store, and that hydrated crystals were unknown before 1991 — so **which form the earlier water and ethanol crystallisations make is OPEN**, and a modern plant should be assumed to make the trihydrate and dry it.

**Why the boundary differs.** Purification to above 95 % on dry substance removes the galactose that the concentrate is allowed to keep. The 83 kg of galactose per tonne of concentrate therefore has to leave somewhere else — in the bromine route it is oxidised and taken out on the resin, adding to the acid load; in the chromatographic route it leaves in a dilute raffinate that must be evaporated or discharged. **No open source gives the yield or the effluent of that step**, so the crystal variant cannot yet be balanced. Taking (3) col 2, l. 43–48 at face value, a mother-liquor recycle holds the lactulose loss to 3–5 %, so about 1.04 t of contained lactulose in the purified syrup per tonne of crystals — but 1.8 t has to pass the crystalliser each cycle at the 55 % reported there.

## Overlap with the library

`coverage.yaml` has no entry for lactulose, lactose or any dairy sugar, and `chemicals/chemicals.yaml` holds none of them. No process in `processes/` makes or consumes a disaccharide.

| Interface | Need, reference case per t of concentrate | Library status |
| --- | ---: | --- |
| α-Lactose monohydrate | 790 kg | **Gap.** No process, no registry entry and no `lci/mappings.yaml` proxy. [#1059](https://github.com/ChemE-as-Code/process-library/issues/1059) and [#750](https://github.com/ChemE-as-Code/process-library/issues/750) are the route in |
| Sodium hydroxide, catalyst and anion regenerant | 44.6 kg at 100 %, 89 kg as 50 wt% | `chlor-alkali-1` |
| Hydrochloric acid, cation regenerant | 25.4 kg at 100 %, 85 kg as 30 wt% | `hydrogen-chloride-1`; `lci/mappings.yaml` has `hydrochloric-acid-30` |
| Demineralised water | 3.1 t | `demineralised-water-1`, which is itself ion exchange — the same regenerant question appears twice |
| Steam for evaporation | 5.6 GJ/t over the four duties, the main one in a triple effect | `utility-steam-ng-boiler` |
| Effluent, 74 kg COD and 120 kg of dissolved solids per t | | `anaerobic-wastewater-pretreatment-1` then `utility-wwtp` |
| Chilled water for the crystallisers, 5–15 °C | **OPEN** | `utility-chiller`, `utility-ice-water` |
| Bromine, crystal variant | **OPEN** | `bromine-1` exists; (17) col 3, l. 13–18 charges 28.4 kg of Br₂ per 500 kg of syrup |
| Sodium sulfite, sulfite variant | 0.1 mol/kg lactose | `sodium-sulfite-1` |
| Sulfuric acid, aluminate route (4) | **OPEN** | `sulfuric-acid-1` |
| Carbon dioxide, aluminate route (5) | **OPEN** | `lci/mappings.yaml` has `carbon-dioxide-liquid`; no process sells it |
| Activated carbon, if decolourisation is used | **OPEN** | `activated-carbon-1`. None of the patents read specifies a carbon step |
| Boric acid or borax, complexing routes | **OPEN**, make-up only; no patent gives it | `lci/mappings.yaml` already has `boric-acid`, `borax` and a `boron` flow, so a borate case could be costed as soon as a make-up figure exists |
| Sodium aluminate, complexing route | **OPEN** | **Gap**: no `sodium-aluminate` mapping. `aluminium-hydroxide` is mapped, which covers the recovered cake but not the fresh reagent |
| Ethanol, crystal variant from alcohol | loss 5–10 % of the charge (3) | `bioethanol-1`, `ethanol-1` |

**Precedents to reuse rather than reinvent.** `lactic-acid-1` already models a sugar feed with a four-effect evaporator, an acidulation and an ion-exchange-like purification; `l-lysine-1` models a sugar feed with evaporation to a concentrate; `bioethanol-1` and `cellulosic-ethanol-1` hold the library's multiple-effect evaporator practice. The unit this plant needs that the library does not have is a **sugar crystalliser with a crystal recycle**, and `propylene-glycol-1` or `adipic-acid-1` are not substitutes for it.

## Hazards and regulatory position

| Topic | Open evidence | Design consequence |
| --- | --- | --- |
| Lactulose itself | Not a listed hazardous material: a search of the whole CFR returns no occurrence of lactulose (26), and lactose appears in 49 CFR only as a phlegmatiser in special provision 125, not in the table. Notified to the EU inventory as not meeting the classification criteria (22, via 27) | No transport class, no process hazard from the product |
| Caustic and acid | 50 wt% NaOH and 30 wt% HCl in regeneration | Standard corrosive handling; segregate the two regenerant lines |
| Hot alkaline sugar | Above the mild dose, (2) col 2, l. 30–34 reports that both discolouration and acid formation clearly rise; the product decomposes on heat-drying above pH 7.0 (18) col 3, l. 1–5 | Hold the evaporators under vacuum at 40–50 °C (5), and keep the finished concentrate acid, pH 3.0–7.0 per (8) |
| Boric acid, borate variant | Repr. 1B, H360FD under the harmonised classification (23); on the candidate list of substances of very high concern since 2010 (22) | Would need worker-exposure control and communication duties, and the product must reach 1–5 ppm (10) col 4, l. 46–47. No EU-wide effluent limit for boron exists; the drinking-water parametric value is 1.5 mg/L (24), so a national discharge consent would govern |
| Ethanol, crystal variant from alcohol | 4.5 L of 96 % ethanol per 0.5 kg of syrup, at reflux (3) col 3, l. 35–44 | A flammable-solvent area and a recovery column, which the aqueous crystallisation of (20) avoids entirely — the reason to prefer it |
| Aluminate variant | Calcination of the aluminium hydroxide cake at 750–900 °C (4, 5) | A furnace and its fuel on a food-grade site; it is why (5) col 1, l. 30–35 judges the earlier aluminate work unsuitable for industrial use |

Lactulose is **not** a novel food in the EU: the catalogue records it as not novel, so no pre-market authorisation applies (28). It carries an authorised health claim at 10 g in a single portion (29). There is **no JECFA specification, no Codex INS number and no EU feed-additive authorisation** — all confirmed absent.

## Weakest numbers

1. **Galactose is half of the C₆ made.** ASSUMED. It sets the acid load, the COD and the carbon that the balance does not put in the product. No patent resolves the split.
2. **The caustic dose, 0.54 % on lactose.** The galactose it makes is at the top of the allowed range, and measured commercial syrups sit lower. The 0.27 % case is as defensible and costs half as much again in evaporation. The split of the remaining 8 % of the solids is ASSUMED, but it agrees with measured syrups (32).
3. **The regenerant assumptions, 2.0 equivalents and 4 % effluent.** ASSUMED. Together they fix the single largest stream in the balance, the 3.1 t of water.
4. **2.4 MJ/kg of evaporation, and which duties can be staged.** ASSUMED. The energy result scales directly with both: 13.4 GJ/t if nothing is staged, 5.6 GJ/t as taken here, 4.5 GJ/t if the three re-concentrations could be staged with the main duty. The stage split itself rests on an assumed 70 % feed to each crystalliser, equal crops and no centrifuge wash; a wash would add to every one of the four duties.
5. **Capacity, 5 kt/a.** ASSUMED. No plant size from a source with open terms was found; the patents name no tonnage and no tariff code separates lactulose from other chemically pure sugars.
6. **Everything about the crystal variant's purification step.** No yield, no effluent, no utility figure was found for the bromine or chromatographic upgrade.
7. **The lactose left in the concentrate, 4 % on dry substance.** It rests on the measured syrups of (32) alone. The binary solubility correlation of (33) puts the mother liquor's capacity at 11 % on dry substance, and no mixed-sugar solubility was found to bridge the two, so the crystallisers' stage count and exit temperature cannot yet be designed — only taken from (1).

**Property model.** Start with specified splits and a reaction set on stated yields; there is no vapour-liquid problem here but a solid-liquid one, and the data for it are **only partly open**. The binary saturation correlation of (33), *c*(g lactose per g water) = exp(2.389 + 0.028·*T*[°C])/100, with its mutarotation equilibrium and density fit, and the seeded growth and nucleation rates of (35), give the lactose crystalliser its kinetics and an upper bound on its mother liquor — but, as the check above shows, a binary correlation is the wrong tool for a liquor whose water is shared with 663 kg of other sugars, so **the residual lactose has to be set from measured syrups (32) until a mixed-sugar solubility is found**. Lactulose solubility is available only as two points, 76.4 wt% at 30 °C rising to 86 wt% at 90 °C (34), which is enough to show that lactulose stays dissolved but not enough to design the Variant A crystalliser. An electrolyte model is needed only for the regeneration side.

**The crystalliser assumption is not supported by the binary correlation, and does not need to be.** The last mother liquor of the staging above holds the 690 kg of product solids in 525 kg of water. The binary lactose–water correlation of (33) allows 0.144 g of lactose per g of water at 10 °C, that is **76 kg dissolved, 11.0 % on dry substance** — nearly three times the 27.6 kg the case leaves. Sitting below the binary saturation line is not evidence that a crystallisation can get there; it is the opposite, because a liquor that is already undersaturated has no driving force left and will give up no more crystals. To reach 27.6 kg in 525 kg of water, 0.053 g/g, the correlation would need −26 °C, which no crystalliser on this plant reaches. **The correlation therefore cannot be used as a check here**: it is fitted to lactose and water alone, while this liquor is 57 % dissolved solids, of which 663 kg out of 690 are lactulose, galactose and the other sugars sharing the same water. In a syrup that crowded, lactose solubility expressed per unit of water falls far below the binary value, and by how much is **OPEN** — no mixed-sugar solubility data was found. What does support the 4 % is measurement: the three commercial syrups of (32) carry 4.9–5.7 % lactose on lactulose, against the 5.0 % assumed here, so the figure is reached in practice; the three successive crystallisations of (1) are what it takes, and the binary correlation is only an upper bound on each stage. The same 525 kg of water would hold some 1.7 t of lactulose at the 30 °C binary solubility of (34), against the 552 kg present, so lactulose stays dissolved with a wide margin even after the same crowding correction — which is why the concentrate does not set solid, and why Variant A needs a further concentration and a seed to make it do so.

## Open questions

1. Concentrate or crystals as the first entry — the brief proposes the concentrate; a reviewer may prefer the crystals because they are the cleaner functional unit.
2. Is the purchased lactose the monohydrate or a spray-dried anhydrous grade, and at what price and purity?
3. What is the actual rinse and regenerant consumption of the two beds? This is the largest unsourced stream.
4. How many effects does the evaporator have, and is mechanical vapour recompression used? The browning limit at 40–50 °C constrains the answer, and the three small re-concentrations between the crystallisation stages — 12 % of the water but, as taken here, 29 % of the steam — may not justify a train of their own.
5. Can the lactose crystalliser really run without a purge, or do the neutral sugars build up until one is needed? And at what temperature and dry substance does each of the three stages run — (1) fixes neither, and they set both the residual lactose and the chilled-water duty.
6. Is the degradation-acid effluent sent to anaerobic treatment, and is its biogas worth counting?
7. Should the aluminate or borate route be modelled at all, given that both trade a cleaner reaction for a metal or boron loop?
8. Which caustic dose is the reference, 0.27 % or 0.54 % on lactose? The brief takes the higher one and quantifies the cost of the lower; a reviewer should decide which is the base case.
9. Is the enzymatic route worth a design case now, given that its best reported result (30) already beats the alkaline route on selectivity but no plant is named?

## Next deliverable

A block flow diagram and component balance of the concentrate case, with the lactose recycle shown explicitly and the evaporator drawn as a multiple-effect train. Agree the product form, the capacity and the feed grade first. The one thing still to source before a balanced PFD is **the ion-exchange regenerant and rinse demand**, which is the largest stream in the balance and the only one with no evidence behind it at all; lactose solubility, mutarotation and crystal growth are available under an open licence (33, 35), so the crystalliser can be modelled rather than specified. There is **no techno-economic or life-cycle study of lactulose manufacture in any source read, open or paywalled**, so there is no benchmark for energy or effluent for this product. No 3D work is proposed.

## Source register

**Numerical sources**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 1 | Morinaga Milk Industry, [US 3,816,174, Process for preparing a lactulose syrup](https://patents.google.com/patent/US3816174A/en), 1974. Read as the USPTO page scan, which carries the printed column and line numbers | Reference route, design point, product composition | Patent note |
| 2 | Laevosan-Gesellschaft, [US 3,707,534, Method for production of lactulose concentrate](https://patents.google.com/patent/US3707534A/en), 1972. Read | Sulfite variant, the complete charge and analysis, colour, lactose recovery | Patent note |
| 3 | SIRAC SpA, [US 4,536,221, Process for preparing lactulose from lactose](https://patents.google.com/patent/US4536221A/en), 1985. Read | MgO variant, ethanol crystallisation, solvent and product losses | Patent note |
| 4 | SIRAC Srl, [US 4,957,564, Process for preparing lactulose from lactose by epimerization with sodium aluminate](https://patents.google.com/patent/US4957564A/en), 1990. Read | Aluminate route, recovery by calcination | Patent note |
| 5 | Inalco SpA, [US 6,214,124 B1, Process for the preparation of a lactulose syrup by lactose isomerization](https://patents.google.com/patent/US6214124B1/en), 2001. Read | Aluminate route with CO₂, conversion and selectivity bands, evaporation conditions | Patent note |
| 6 | U.S. FDA, [list of drug master files](https://www.fda.gov/drugs/drug-master-files-dmfs/list-drug-master-files-dmfs) and the [drug establishment registration file](https://www.accessdata.fda.gov/cder/drls_reg.zip) | The three product subjects on sale, and that an API site exists at Linz | U.S. federal government work, public domain |
| 7 | [Lactulose Solution USP label, DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e75c335b-f19e-42e2-a24f-d891a52d3d34), Description | Related-sugar limits of the solution | U.S. federal government work, public domain |
| 8 | [Crystalline lactulose label, DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=535dd1ea-b567-49f7-9a84-8ea91e78c466), Description | Related-sugar limit and pH of the crystals | U.S. federal government work, public domain |
| 9 | U.S. Department of Agriculture (Hicks), [US 4,273,922, Ketose sugars from aldose sugars](https://patents.google.com/patent/US4273922A/en), 1981. Read | Boric acid route, yield against pH, reagent recycle | Patent note |
| 10 | U.S. Department of Agriculture, [US 5,895,814, Continuous process for the production of lactulose from lactose using boric acid](https://patents.google.com/patent/US5895814A/en), 1999. Read | Boric acid recovery by crystallisation, residual boron target | Patent note |
| 11 | Duphar International Research, [US 5,071,530, Method of manufacturing lactulose](https://patents.google.com/patent/US5071530A/en), 1991. Read | Borax route, sodium recycle, chromatographic column size | Patent note |
| 13 | Ault Foods (printed as Snow Brand), [US 5,034,064, Process for preparing lactulose powder](https://patents.google.com/patent/US5034064A/en), 1991. Read | Hard-caustic case and its galactose penalty, lactose feed purity, chromatography | Patent note |
| 15 | Morinaga Milk Industry, [US 5,304,251, Crystalline lactulose trihydrate and a method for its manufacture](https://patents.google.com/patent/US5304251A/en), 1994. Read | Trihydrate, its assay and water, the crystallisation programme | Patent note |
| 16 | Morinaga Milk Industry, [US 5,644,050, Method for manufacturing lactulose anhydride](https://patents.google.com/patent/US5644050A/en), 1997. Read | Drying the trihydrate to the anhydrate | Patent note |
| 17 | SIRAC SpA, [US 4,555,271, Process for the preparation of a high-purity lactulose syrup](https://patents.google.com/patent/US4555271A/en), 1985. Read | Bromine oxidation and the five-bed train, crystallisation from ethanol | Patent note |
| 18 | Morinaga Milk Industry, [US 3,716,408, Process for preparing lactulose powder](https://patents.google.com/patent/US3716408A/en), 1973. Read | pH ceiling on heat-drying, a post-crystallisation syrup analysis | Patent note |
| 19 | SIRAC Srl, [US 4,978,397, Process for preparing high-purity lactulose syrup](https://patents.google.com/patent/US4978397A/en), 1990. Read | Purity needed before crystallising, resin throughput, the impurity list | Patent note |
| 20 | SIRAC Srl, [US 5,003,061, Method for preparing high-purity crystalline lactulose](https://patents.google.com/patent/US5003061A/en), 1991. Read | Aqueous crystallisation, the three plant-scale yields | Patent note |
| 23 | European Commission, [Regulation (EC) No 790/2009](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32009R0790), the entry inserting index 005-007-00-2 | Harmonised classification of boric acid | © European Union, reuse with attribution, Decision 2011/833/EU |
| 24 | European Parliament and Council, [Directive (EU) 2020/2184](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32020L2184), Annex I Part B | Boron parametric value in drinking water | © European Union, reuse with attribution |
| 25 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table` | Atomic masses | [MIT](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt) |
| 26 | U.S. Government, [eCFR search service](https://www.ecfr.gov/api/search/v1/count?query=lactulose) and [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101) | That lactulose appears nowhere in the CFR and lactose is not a listed hazardous material | U.S. federal regulation, public domain |
| 29 | European Commission, [Regulation (EU) No 432/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02012R0432-20210517), Annex | The authorised claim and its 10 g portion | © European Union, reuse with attribution |
| 30 | A. Toplak, H. J. Wijma and others, *Engineering cellobiose 2-epimerase for selective lactulose production*, Bioresource Technology 447:134241, 2026, [doi:10.1016/j.biortech.2026.134241](https://doi.org/10.1016/j.biortech.2026.134241). Introduction, Tables 1 and 3 | The enzymatic equilibrium and the best engineered result; the monograph limits restated; the standing of the alkaline route and the order of world output | CC BY 4.0 |
| 31 | M. de Sousa and others, Bioprocess and Biosystems Engineering 49(6):1651, 2026, [doi:10.1007/s00449-026-03349-z](https://doi.org/10.1007/s00449-026-03349-z), section 3 | Transgalactosylation yields and the competing oligosaccharides | CC BY 4.0 |
| 32 | A. Nelofar and others, Indian Journal of Pharmaceutical Sciences 72(2), 2010, [doi:10.4103/0250-474x.65027](https://doi.org/10.4103/0250-474x.65027), Table 4 | Measured related-sugar content of three commercial syrups | CC BY |
| 33 | S. Trespi and M. Mazzotti, Crystal Growth & Design 26(3):1315, 2026, [doi:10.1021/acs.cgd.5c01487](https://doi.org/10.1021/acs.cgd.5c01487), equations 5, 15 and 16 | Lactose solubility, mutarotation equilibrium and solution density | CC BY 4.0 |
| 34 | V. Vičič, R. Pandel Mikuš and B. Ferjančič, Journal of Food Science and Technology 61(11):2036, 2024, [doi:10.1007/s13197-024-05997-z](https://doi.org/10.1007/s13197-024-05997-z), properties section | Lactulose solubility and melting point | CC BY 4.0 |
| 35 | R. Halfwerk and others, Journal of Food Engineering 345:111412, 2023, [doi:10.1016/j.jfoodeng.2023.111412](https://doi.org/10.1016/j.jfoodeng.2023.111412), equations 19–21 and Tables 2–3 | Seeded growth and nucleation rates of α-lactose monohydrate | CC BY 4.0 |

**Qualitative sources and pointers (no numerical value taken)**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 12 | [Lactose and Derivatives, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a15_107.pub2) | The scope pointer of #1602; not accessed for this brief | All rights reserved |
| 14 | Research Corporation, [US 3,505,309, Process for lactulose](https://patents.google.com/patent/US3505309A/en), 1970 | Borate on a borate-form resin, laboratory scale only | Patent note |
| 21 | Ph. Eur. monographs 01230 *Lactulose* and 00924 *Lactulose, liquid*; USP–NF *Lactulose Concentrate* and *Lactulose Solution* | Named as the governing specifications. **No limit from them is used**: their texts are paywalled | © EDQM and © USP, all rights reserved |
| 22 | [ECHA candidate list](https://echa.europa.eu/candidate-list-table) and classification inventory | That boric acid is a candidate-list substance of very high concern since 2010, and that lactulose is notified as not classified | © European Chemicals Agency; not an open licence, so only the regulatory fact is restated |
| 27 | [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/11333), which mirrors the ECHA inventory entry | Route to (22) while the agency site was unavailable | PubChem compilation, U.S. public domain; underlying content © ECHA |
| 28 | European Commission, [novel food catalogue entry for lactulose](https://ec.europa.eu/food/food-feed-portal/screen/novel-food-catalogue/search/details/POL-NF-00451) | That lactulose is not a novel food | © European Union, reuse with attribution |

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read of any patent above. Only facts are used, in our own words, with the column and line given. This concerns copyright, not freedom to operate.

Negative findings recorded for completeness, all from the sources above: there is no JECFA specification, no Codex INS number or general-standard listing, no WHO International Pharmacopoeia monograph, no EU feed-additive authorisation and no FDA GRAS notice for lactulose, and no tariff line or trade statistic separates it from other chemically pure sugars. No plant capacity from a source with open terms was found.

Library records consulted: `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/mappings.yaml` and the folders of `chlor-alkali-1`, `hydrogen-chloride-1`, `demineralised-water-1`, `bromine-1`, `sodium-sulfite-1`, `lactic-acid-1` and `l-lysine-1`. Data under CC BY 4.0.
