# Photographic film and paper (silver halide materials)

**First model proposed for [#1616](https://github.com/ChemE-as-Code/process-library/issues/1616)**: **colour negative film on a bought-in cellulose triacetate support**, from silver nitrate, potassium halides, gelatin and dispersed couplers to slit, perforated and packed film. The emulsion plant, the coating line with its dryer, converting, and the recovery of a silver-bearing ash from rinse water and coated scrap, which is burned on site with its base, are inside. Casting the support is outside, but its solvent load is sized below. Resin-coated colour paper, black-and-white materials and polyester-based film are named variants.

This is an unreviewed brief. No process ID is reserved, maturity is unassessed, and product, capacity and boundary await agreement. Numbers in parentheses such as (1) point to the source register, which states the reuse basis of each source. US patents are cited by column and line. Values without a source are marked **ASSUMED** or left **OPEN**.

## Choice of product

| Candidate | Silver on the web, g/m² | Decision |
| --- | --- | --- |
| **Colour negative film, triacetate support** | 5–8 (2) p. N4, Table 2 | **Reference.** One patent gives a complete 14-layer recipe with silver, coupler and gelatin per layer (1), so the balance needs no invented recipe. It has the highest silver loading of the family |
| Colour paper, resin-coated | about 0.61, from 2 oz per 1000 sq ft (2) p. N4 | **Variant A.** About a twelfth of the silver. The best open coating data are for this product (6), but no complete silver recipe was read |
| Black-and-white film | 5–7 (2) Table 2 | Variant B: same plant, fewer layers, no couplers |
| X-ray and graphic-arts film | 4–6 and 3–5 (2) Table 2 | Variant C: usually a polyester base, which would link to `pet-1` through a film-stretching step the library lacks |
| Holographic plates and film | not collected | Outside; [#1030](https://github.com/ChemE-as-Code/process-library/issues/1030) |

**Functional unit:** 1000 m² of finished, packed film, holding 7.47 kg of silver. Area is the natural unit, because the recipe, the coating speed and the drying load are all set per square metre. Report kilograms of contained silver beside it, since the variants differ twelvefold.

## Boundary

| | Items |
| --- | --- |
| **In** | silver nitrate, potassium bromide and iodide, gelatin, dispersed couplers and other organics, hardener, black colloidal silver dispersion, subbed triacetate support, demineralised water, packaging |
| **Inside** | solution make-up, precipitation, desalting, sensitisation, chill storage, remelting and conditioning, multilayer coating, chill setting, drying, slitting and perforating, packing, settling of a silver sludge from rinse water, burning of that sludge and of the coated scrap with its base |
| **Out** | packed film; nitrate-bearing permeate; desilvered rinse water; silver-bearing ash (the silver concentrate); furnace flue gas |
| **Outside** | casting of the support; dye and coupler synthesis; gelatin manufacture; refining of the ash and its conversion to silver nitrate ([#798](https://github.com/ChemE-as-Code/process-library/issues/798)); exposure and all wet processing |

**Why the support plant is outside.** It shares no chemical, solvent or recovery loop with the emulsion and coating plant. It is a solvent-casting plant that could serve other films, and its polymer is already the subject of [#731](https://github.com/ChemE-as-Code/process-library/issues/731). Including it would also hide the silver question behind a dichloromethane question: the solvent handled is about 14 times the mass of the dry coating (see [the support](#the-support-sized-but-outside)). The cost of this choice is that a cradle-to-gate result is incomplete until the support has its own producer.

**Coated scrap is burned inside the boundary.** This is a choice for the first model, not a sourced plant practice. Scrap from coating starts, edges and converting goes to an on-site furnace with the triacetate still attached, together with the dried rinse-water sludge. The base is destroyed there, so neither coated scrap nor a stripped scrap base leaves the site: the silver leaves as ash to #798 and the rest as flue gas. Shipping unburned scrap to a refiner is an alternative that would move the furnace and its losses to #798.

**Wet processing stays outside.** Developing, bleaching and fixing happen at another site, on the customer's schedule. The US effluent rule for photography covers that step only: 40 CFR 459 applies to developing or printing and not to manufacture (13).

## Route alternatives

| Step | Reference | Alternatives |
| --- | --- | --- |
| Precipitation | Double-jet, batch, silver potential controlled | Single-jet; ammoniacal; continuous. No open yield or energy comparison was found |
| Desalting | Ultrafiltration in a loop on the kettle | Coagulation of a pH-sensitive gelatin and decanting of the salts, named as an equal option in (3) col 3, l. 61–68. It trades membranes for acid, base and more wash water |
| Coating | Slide or curtain coating, several layers per pass | One layer per pass: more chilling, drying and handling |
| Setting and drying | Chill, then conditioned air | Warm air with a low wet bulb, which sets and dries together (8); microwave pre-concentration (7) |
| Rinse-water silver | Enzyme digestion, then acid settling | Centrifuging, which takes out only about 77 % (4) col 1, l. 13–15 |
| Coated scrap | Burning on site with the base; ash to #798 | Shipping coated scrap to a refiner; a wet route that takes the silver off the film, as in (17), which would leave a film residue to dispose of |

## Blocks in manufacturing order

| Block | What happens and what drives it | Reported conditions |
| --- | --- | --- |
| 1 Solution make-up | Separate kettles for silver nitrate, halide and gelatin, (3) col 1, l. 18–25 | Nitrate solution near 50 wt%: 31.104 kg AgNO₃ in 30.6 kg water at 58.9 °C, (5) col 17, l. 28–32 |
| 2 Precipitation | Silver nitrate and halide jets meet in gelatin solution. The driver is potential control, not heat | 71.1 °C, 36 min, 21.205 kg KBr and 0.778 kg KI on the nitrate above, (5) col 17, l. 19–36 |
| 3 Desalting | Most of the potassium nitrate leaves in the permeate; gelatin, grains and the residual salt stay | Cooled to 37.8 °C, 20 000 molecular-weight membrane, (5) col 17, l. 49–54. Washing typically ends at 95 % salt removal, (9) col 9, l. 26–29 |
| 4 Sensitisation | Dyes, then gold and sulfur compounds, in milligram amounts per mole of silver, then a timed hold | Dyes added near 43 °C, 15 min at 60 °C, cooled to 40 °C and 35 °C, chill set, (1) col 32, l. 62 to col 33, l. 17 |
| 5 Remelt and conditioning | Melt, add coupler dispersions, extra gelatin and coating aids; hardener is added late | Hardener 1.8 % of total gelatin, (1) col 33, l. 56–58 |
| 6 Coating | Many wet layers laid at once | Seven layers, 86 cm³/m² in total, at 355 cm/s (213 m/min) on resin-coated paper, (6) col 10, l. 53 to col 11, l. 20 |
| 7 Chill setting | The gelatin gels, so layers cannot flow in the dryer | Air at −10 to 10 °C, (7) col 3, l. 34–36; 25 s at 2 °C on triacetate, (7) col 7, l. 39–41 |
| 8 Drying | Constant-rate, then falling-rate. The wet film sits near the wet-bulb temperature, which must stay below the gel melting point | 15–45 °C, 10–50 % RH, 10–40 m³ of air per m² and minute, (7) col 3, l. 37–40; rate changes when the gelatin content passes 16–17 %, (10) col 4, l. 5–8 |
| 9 Humidity conditioning | The web is brought to its winding moisture | 20–40 °C, 50–70 % RH, (7) col 3, l. 41–43 |
| 10 Converting and packing | Slit, perforate, spool, pack, in the dark | **OPEN**: no open yield or power figure was found |
| 11a Rinse-water silver capture | Protease at 50 °C and pH 8, acid to pH 3.5, settle 24 h | 130 ppm in, under 1 ppm out, sludge at 23 % silver and 60 % gelatin on dry weight, (4) col 4, l. 17–39 |
| 11b Burning | The sludge, as in (4), and the coated scrap with its base burn to a silver-bearing ash | **OPEN** for scrap: no furnace condition or ash assay was found |

Blocks 2 to 10 run in the dark or under safelight. For a model that means batch emulsion making, storage between batches and the coater, and no visual inspection; it does not change the balance.

**A printing problem in (5).** The patent prints a constant reactor volume of 608 litres (col 17, l. 47–48), but everything charged to the batch weighs only 184 kg, col 17, l. 26–35. The volume cannot be right as printed. It is not used here; the masses are.

## The recipe

The first multilayer example of (1), col 34, l. 1 to col 35, l. 7, summed here by function:

| Component | g/m² | Basis |
| --- | ---: | --- |
| Silver in halide emulsions, 10 layers | 7.319 | sum of the stated laydowns |
| Black colloidal silver, antihalation layer | 0.150 | col 35, l. 4–5 |
| Gelatin, 14 layers | 16.964 | sum |
| Couplers, UV absorbers and other listed organics | 4.990 | sum |
| Hardener, 1.8 % of gelatin | 0.305 | col 33, l. 56–58 |
| **Total silver** | **7.469** | inside the 5–8 g/m² of (2) |

The silver-weighted mean iodide content is 4.15 mol%, so the halide is AgBr₀.₉₅₈₅I₀.₀₄₁₅ and weighs 12.873 g/m². The recipe adds up to a dry coating of **35.28 g/m², of which 21.2 % is silver**. The balance below adds 0.34 g/m² of residual potassium nitrate, which the recipe does not list, and reaches **35.62 g/m² at 21.0 % silver**.

**ASSUMED:** the emulsion laydowns are grams of silver. The passage says only grams of component per square metre. Read as grams of silver halide, total silver would be 4.31 g/m², below the 5–8 g/m² of (2), so the silver reading is the consistent one. Coupler solvents, surfactants and matting agents are added in the example without amounts and are missing from this total.

## Calculated balance, per 1000 m² of finished film

Precipitation, with x the iodide fraction: AgNO₃ + (1−x) KBr + x KI → AgBr₁₋ₓIₓ + KNO₃.

**ASSUMED:** 10 % of the coated area is lost in coating starts, edges and converting, so 1111 m² is coated; 1 % of emulsion silver stays in kettles, pipes and membranes and is rinsed out; halide is charged at stoichiometry; washing removes 95 % of the potassium nitrate formed, the typical end point in (9) col 9, l. 26–29, and the other 5 % follows the emulsion, 1 % of it into rinse water and the rest into the coating; emulsions carry 78.6 g of gelatin per mole of silver, calculated from (5) col 17, l. 26–55; silver recovery has two separate efficiencies, given under [Silver](#silver); colloidal silver is bought as a dispersion. Atomic masses are from (12). The table stops at the inlet of silver recovery, so rinse water and scrap appear before settling and burning. Water, the support, the recovery reagents, the ash and the flue gas are kept out of it.

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| Silver nitrate | 12.936 | |
| Potassium bromide | 8.686 | |
| Potassium iodide | 0.525 | |
| Colloidal silver | 0.167 | |
| Gelatin | 18.909 | |
| Couplers and other organics | 5.544 | |
| Hardener | 0.339 | |
| Dry coating on finished film, with 0.343 kg KNO₃ | | 35.625 |
| Dry coating on scrap, with 0.038 kg KNO₃ | | 3.958 |
| Potassium nitrate in the permeate | | 7.314 |
| Potassium nitrate in rinse water | | 0.004 |
| Silver halide in rinse water | | 0.144 |
| Gelatin in rinse water | | 0.060 |
| **Total** | **47.106** | **47.105** |

The totals agree to rounding. This confirms the arithmetic, not plant performance.

### Potassium nitrate

| Stream | kg KNO₃ | kg N |
| --- | ---: | ---: |
| Formed in precipitation | 7.699 | 1.067 |
| Permeate, 95 % | 7.314 | 1.013 |
| Retentate, 5 % | 0.385 | 0.053 |
| of which to rinse water | 0.004 | 0.001 |
| of which in the coating on finished film | 0.343 | 0.048 |
| of which in the coating on scrap | 0.038 | 0.005 |

The coated salt is a consequence of the 95 % end point, not a measured film composition. Whether a colour negative film tolerates 0.34 g/m² is **OPEN**. Washing to 99 % would take ln 100 = 4.6 volumes, or 246 kg of water instead of 161 kg, and would cut the retained salt to 0.077 kg.

### Silver

| Stream | kg Ag | Share of silver charged |
| --- | ---: | ---: |
| Charged, nitrate plus colloidal | 8.381 | 100 % |
| In finished film | 7.469 | 89.1 % |
| In coated scrap | 0.830 | 9.9 % |
| In rinse water, before capture | 0.0821 | 1.0 % |
| of which settled into sludge | 0.0815 | 1.0 % |
| of which left in the desilvered rinse water | 0.0006 | under 0.01 % |
| Into the furnace, scrap plus sludge | 0.911 | 10.9 % |
| Recovered in the ash, to #798 | 0.893 | 10.7 % |
| Lost in the furnace | 0.018 | 0.2 % |
| **Net silver demand**, charged less recovered | **7.488** | |

The two recovery steps have their own efficiencies:

| Step | Applied to | Efficiency | Basis |
| --- | --- | ---: | --- |
| Rinse-water capture, 11a | 82.1 g in rinse water | 99.2 % | **ASSUMED** to match the patent benchmark in (4): 130 ppm in and 1 ppm out, its upper limit, with the water volume unchanged. This leaves 0.6 g in the water |
| Burning and ash collection, 11b | 911 g in scrap and sludge | 98 % | **ASSUMED**; no source. It loses 18.2 g, as fly ash or unrecovered residue |

The rinse-water silver therefore reaches the ash at 97.2 % overall, and scrap silver at 98 %. The total loss is 18.9 g, nearly all of it at the furnace and not in the water. The 1 ppm outlet is one patent's result, not a measured performance of this plant.

### Water, web and air

| Quantity | Value | How it follows |
| --- | ---: | --- |
| Precipitation water | 54 kg | 4.14 kg per kg AgNO₃, from the three solutions of (5) col 17, l. 26–35 |
| Diafiltration water | 161 kg | 95 % salt removal at constant volume needs ln 20 = 3.0 volumes; the kettle volume is **ASSUMED** equal to the precipitation water |
| Rinse water to silver recovery | about 0.63 t | 0.082 kg Ag at the 130 ppm of (4) |
| Wet coating | 236 kg | **ASSUMED** 8 wt% gelatin; (7) col 4, l. 51–54 gives 3–10 wt% for the protective layer |
| **Water evaporated** | **196 kg** | wet coating less dry coating with its salt; 149 kg at 10 wt% gelatin, 337 kg at 5 wt% |
| Support used | 181 kg, 18 kg of it in scrap | 125 µm at 1300 kg/m³, both **ASSUMED**; (7) col 7, l. 37 used 135 µm |
| Drying air | about 59 t | inlet at 35 °C dry bulb and 19 °C wet bulb, (10) col 7, Table 1, leaving half-way to saturation (**ASSUMED**): 3.3 g of water per kg of air |

**Scale.** 5 million m² a year is **ASSUMED**. That charges 42 t of silver a year and discharges 5.1 t of nitrate nitrogen in the permeate and rinse water. For comparison, the USGS figures of 1030 million colour rolls at 0.041 m² each put US use in 2000 at about 42 million m² (2) p. N4. No current plant capacity with open terms was found.

## What the balance shows

- **Silver demand is set by the recipe; silver throughput is set by the scrap.** With the two efficiencies above, raising web waste from 5 % to 20 % lifts the silver charged from 7.94 to 9.43 kg but the net demand only from 7.48 to 7.51 kg. The waste rate therefore decides the working capital and the load on #798, not the footprint of the silver.
- **The furnace yield matters more than the waste rate.** Dropping it from 98 % to 90 % raises the total silver lost from 19 to 92 g, about five times. It is the first silver number to source.
- **Scrap, not wash water, carries the recoverable silver**: ten times as much under these assumptions. The rinse stream matters for its permit instead. Untreated it holds 82 g of silver; centrifuging at 77 % would leave 19 g in the water, and the enzyme route 0.6 g if it reaches the patent benchmark. At a capture of only 98 % the water would carry 1.6 g, or 2.6 ppm. These are losses to water only; the furnace loss comes on top.
- **The 1 % hold-up is a guess about size, not about place.** Three tests on one emulsion found 1485–1710 g of silver missing per batch, and about half of it was in one side of the ultrafiltration unit, (3) col 8, l. 17–52. The batch size is not stated, so no percentage follows. The same patent says yields are typically close to 100 %, col 2, l. 28–31.
- **The permeate is a nitrate stream, not a silver stream.** Every mole of silver releases one mole of nitrate, 7.70 kg of KNO₃ in all. At 95 % removal 7.31 kg of it, or 1.01 kg of nitrogen, leaves in the permeate, and no recovery step in this boundary removes it. The other 0.38 kg stays with the emulsion and ends up almost entirely in the coating.
- **Drying is an air-conditioning problem.** Evaporation needs only 0.48 GJ. Recirculating 59 t of air, cooling it from 27 °C to its 9 °C dew point and reheating it to 35 °C takes about 1.6 GJ of cooling and 1.6 GJ of heating before any heat recovery. The wet-bulb limit causes this, because hotter and wetter air would melt the gel. A desiccant or heat-pump loop is the first energy option to study.
- **Gelatin concentration is the main energy lever.** Going from 5 to 10 wt% more than halves the water to evaporate. Viscosity at the coating die sets the limit.
- **The dryer limits the line.** Example 3 of (7) removes about 73 g/m² in 4.8 min on triacetate. At that average rate this film needs about 12 min, or 1.2 km of web path at an **ASSUMED** 100 m/min. Real lines must use faster impingement drying or several passes; the split is **OPEN**.

## The support, sized but outside

| Item | Value | Source |
| --- | --- | --- |
| Dope | 20.9 % triacetate, 3.1 % triphenyl phosphate, 62.3–64.6 % dichloromethane, rest methanol and butanol | (11) col 7, l. 42–46 |
| Film at stripping | 72 wt% solvent content as the patent reports it, then dried on pins | (11) col 7, l. 47–49 |
| Web drying | 121–138 °C in an enclosed chamber | (14) p. 138 |
| Solvent recovery | about 95 % of the vapour goes to condensation and distillation; the other 5 % enters the building and is vented. Over 90 % of site emissions come from the roll coater | (14) p. 140 |
| **Dichloromethane handled** | **469–486 kg per 1000 m² of finished film** | calculated on 181 kg of support |
| **Loss at 95 % recovery** | **about 24 kg**; 5 kg at an **ASSUMED** 99 % | calculated; about 120 t a year at the assumed scale |

At 95 % recovery the support emits more dichloromethane than this film holds silver, by a factor of three. A support entry is therefore needed before any cradle-to-gate claim, and its recovery yield is the number to source. EPA notes that carbon adsorbers, scrubbers and condensers were all in use but that no reliable efficiencies were available, (14) p. 141.

**Do not reuse the consumption figures of (14) p. 138 as printed.** It equates 9 million pounds a year with about 4 Mg. The conversion gives 4080 Mg, so the metric value is a thousand times too small; the same applies to the second plant (1.9 million pounds is 860 Mg).

## Variant A: resin-coated colour paper

The emulsion plant, coater and dryer are the same units with silver chloride emulsions and a sodium or potassium chloride feed. At 0.61 g/m² the silver charge falls about twelvefold and so does the nitrate. The water does not: the seven-layer example lays down 86 cm³/m² (6), against 212 g/m² calculated here for film. **Paper is thus a drying case and film a silver case.** The support is a fourdrinier paper with extruded polyethylene on both sides, which links to `kraft-pulp-1` and `ldpe-1`; the paper machine and the extrusion coater are gaps. A full recipe is **OPEN**.

## Overlap with the library

`coverage.yaml` has no photographic, gelatin, silver nitrate or cellulose acetate entry, and no process in `processes/` makes or uses a silver halide. There is no route to merge with.

| Interface | Need per 1000 m² | Library status |
| --- | ---: | --- |
| Silver nitrate | 12.9 kg | **Gap.** `lci/mappings.yaml` has `silver` as the element; the nitrate could be built from it and `nitric-acid-1`. #798 covers refining |
| Potassium bromide | 8.7 kg | **Gap** as a process; a named variant in the [bromide brief](1588-bromide-bromate-salts.md) for [#1588](https://github.com/ChemE-as-Code/process-library/issues/1588), from `bromine-1` and `potassium-hydroxide-1` |
| Potassium iodide | 0.5 kg | **Gap**; `iodine-1` is upstream |
| Gelatin, photographic grade | 18.9 kg | **Gap**: [#1017](https://github.com/ChemE-as-Code/process-library/issues/1017). By mass the largest purchased chemical |
| Sensitising dyes, couplers | 5.5 kg of organics | **Gap**: [#1091](https://github.com/ChemE-as-Code/process-library/issues/1091) for the dyes; no issue was named for the couplers |
| Triacetate support | 181 kg | **Gap**: #731 covers the polymer, nothing covers film casting |
| Dichloromethane, for the support | make-up only | `lci/mappings.yaml` has it; no process sells it |
| Demineralised water | at least 0.4 t, plus rinse | `demineralised-water-1` |
| Cooling at or below 9 °C | about 1.6 GJ | `utility-chiller`, `utility-ice-water` |
| Reheat | about 1.6 GJ before recovery | `utility-steam-ng-boiler` |
| Desilvered rinse water and permeate | 1.01 kg of nitrate N | `utility-wwtp`; check its nitrogen removal and its silver tolerance |
| Scrap and sludge burning, inside the boundary | 22 kg of coated scrap with its base, and about 0.35 kg of dry sludge at the 23 % silver of (4) | `waste-incineration-1` is the nearest; it does not keep a silver-rich ash separate |

**Reusable operations the library lacks:** double-jet precipitation, diafiltration of a colloid, multilayer web coating, chill setting, and a web dryer with conditioned recirculating air. The last two would serve other coated webs too.

## Hazards, emissions and rules

| Stream or substance | Position | Source |
| --- | --- | --- |
| Silver nitrate | Oxidiser, UN 1493, class 5.1, packing group II; reportable quantity 1 lb (0.454 kg) | (15) 49 CFR 172.101; 40 CFR 117.3 |
| Silver in air | 0.01 mg/m³ as silver, metal and soluble compounds, 8 h | (15) 29 CFR 1910.1000, Table Z-1 |
| Silver-bearing waste | Toxicity characteristic D011 at 5.0 mg/L in the leachate; test the ash that leaves, and scrap or sludge if either is shipped instead | (15) 40 CFR 261.24 |
| Rinse water, before capture | Silver, about 0.2 % gelatin and 0.1 % salt; acid settling, then neutralising before discharge | (4) col 3, l. 1–3 |
| Permeate | Potassium nitrate, traces of ripeners and low-molecular gelatin | calculated; (3) col 3, l. 55–61 |
| Coated scrap | Silver halide, gelatin and couplers on triacetate. Burned on site with its base, so it is an internal stream and not an outlet | 22 kg per 1000 m², of which 18 kg is base; calculated |
| Furnace ash | Carries the recovered silver to #798 | 0.893 kg of silver per 1000 m², calculated |
| Furnace flue gas | Up to 0.68 kg of bromine and iodine from the silver halide, silver-bearing dust, nitrogen oxides, and phosphorus oxides if the base holds triphenyl phosphate. Gas cleaning and its permit are **OPEN** | calculated, per 1000 m²; (11) for the plasticiser |
| Dichloromethane, support plant | OSHA limit 25 ppm over 8 h and 125 ppm over 15 min. EPA found an unreasonable risk for triacetate film production | (15) 29 CFR 1910.1052; (16) p. 497 |

**Not assessed:** process safety of the emulsion plant, including the ammoniacal variant and silver nitrate in contact with gelatin and organics; toxicity of the dyes, couplers and hardener; environmental fate of the discharged silver; combustion safety and emission rules of the scrap furnace.

**Dichloromethane needs a legal check before a US support plant is modelled.** 40 CFR 751.107 bans every industrial use that 751.109(a) does not list, after 28 April 2026. The list includes plastic and rubber products manufacturing, which is where the EPA evaluation files triacetate film, but it does not name film. Our reading is that casting continues under the workplace programme with its 2 ppm limit; that is **OPEN** until someone confirms it.

## Weakest numbers

| Number | Why it is weak | What would fix it |
| --- | --- | --- |
| Web waste, 10 % | **ASSUMED**; drives silver throughput and support use | A plant yield, or a converting layout with edge trim |
| Furnace silver yield, 98 % | **ASSUMED**; one patent claims about 99 % from litho film, (17) col 7, l. 19–23, but by a wet route on other scrap | An assay balance on burned, unprocessed scrap |
| Rinse-water capture, 99.2 % | **ASSUMED** from one patent example at its 1 ppm limit; it sets the silver in the water but hardly moves the total loss | Silver assays of a plant's settled rinse water |
| Emulsion hold-up, 1 % | **ASSUMED**; the location is sourced, the size is not | A batch size for (3) |
| Gelatin in the coating liquid, 8 wt% | **ASSUMED** inside a range given for one layer only | Wet laydowns of a full film recipe |
| Drying-air approach, 50 % | **ASSUMED**; the air flow scales with it | A dryer zone balance |
| Salt removal, 95 % | A typical end point from one patent, applied to all the salt formed; it sets the nitrate split and the salt in the film | A residual-salt or conductivity specification for a coated emulsion |
| Recipe | One patent example, chosen for completeness; not a commercial formula | A second full recipe |

## Open questions

1. Is colour negative film the right reference, or should the larger-area product, colour paper, come first?
2. Does the support stay outside? If not, film casting should be its own entry with this one as a customer.
3. How many coating passes does a 14-layer film need, and how is the dryer split between them?
4. This brief burns scrap on site. Do real plants do so, or do they ship it to a refiner? Shipping would move the furnace, its flue gas and its silver loss to #798.
5. Is the permeate treated on site for nitrate, and does the coagulation route change its volume much?
6. What are the electricity use of fans, chillers and clean-room air? No open metered value was found.
7. What are the capacity and location of the plant?

## Next deliverable

A block flow diagram with a component balance on silver, gelatin, nitrate and water, with the silver-bearing ash, the furnace flue gas, the desilvered rinse water and the nitrate permeate shown as separate outlets. Agree the reference product, the support boundary and the capacity first. A balanced PFD should wait for a sourced dryer basis and a web yield. No 3D step follows from this brief.

## Source register

**Numerical sources**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 1 | [US 6,811,963, Color photographic material with improved sensitivity](https://patents.google.com/patent/US6811963B2/en). Example 1 read | Full layer recipe, sensitisation schedule, hardener | Patent note |
| 2 | H. E. Hilliard, [Silver recycling in the United States in 2000](https://pubs.usgs.gov/circ/c1196n/), USGS Circular 1196-N, 2003, pp. N3–N4 and Table 2 | Silver per square metre by product, US film area | U.S. federal government work, public domain |
| 3 | [US 5,284,726, Method to determine silver loss in a photographic emulsion manufacturing process](https://patents.google.com/patent/US5284726A/en), 1994. Description and examples read | Emulsion plant sequence, location and size of silver losses | Patent note |
| 4 | [US 3,982,932, Recovery of silver from gelatinous photographic wastes](https://patents.google.com/patent/US3982932A/en). Read | Rinse-water silver content and its recovery | Patent note |
| 5 | [US 4,334,012, Silver halide precipitation process with deletion of materials](https://patents.google.com/patent/US4334012A/en). Examples 1 and 2 read | Precipitation charge, temperatures, ultrafiltration | Patent note |
| 6 | [US 4,001,024, Method of multi-layer coating](https://patents.google.com/patent/US4001024A/en). Examples 2 to 5 read | Wet coverage per layer and web speed on paper | Patent note |
| 7 | [US 4,149,322, Drying concentration of photographic emulsion coating by microwave irradiation](https://patents.google.com/patent/US4149322A/en). Conventional drying passages and Example 3 read | Chilling and drying conditions, a dried triacetate example | Patent note |
| 8 | Eastman Kodak, [US 2,269,169, Process for coating supports](https://patents.google.com/patent/US2269169A/en). Read; p. 3, right column, gives air at 80 °F dry bulb and 60 °F wet bulb | Setting by evaporation in warm air | Patent note |
| 9 | [US 5,248,418, 2-stage ultrafiltration system for photographic emulsions](https://patents.google.com/patent/US5248418A/en). Operating description read | End point of washing | Patent note |
| 10 | [US 4,301,238, Method for the manufacture of silver halide photographic material](https://patents.google.com/patent/US4301238A/en). Description and Example 1 read | Drying-air dry and wet bulb, constant-rate limit | Patent note |
| 11 | [US 5,152,947, Process for producing cellulose triacetate film](https://patents.google.com/patent/US5152947A/en). Examples 1 and 2 read | Dope composition, solvent at stripping | Patent note |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) | Atomic masses | [MIT](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt) |
| 13 | U.S. Government, [40 CFR 459](https://www.ecfr.gov/current/title-40/part-459), photographic point source category | Scope of the effluent rule | U.S. federal regulation, public domain |
| 14 | U.S. EPA, [Locating and Estimating Air Emissions from Sources of Methylene Chloride](https://www.epa.gov/sites/production/files/2020-11/documents/methylene_chloride.pdf), EPA-454/R-93-006, 1993, printed pp. 138–141 | Film casting, solvent recovery, emission points | U.S. federal government work, public domain |
| 15 | U.S. Government, eCFR, version of 2 January 2026: [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) and [1910.1052](https://www.ecfr.gov/current/title-29/section-1910.1052); [40 CFR 117.3](https://www.ecfr.gov/current/title-40/section-117.3), [261.24](https://www.ecfr.gov/current/title-40/section-261.24) and [751 subpart B](https://www.ecfr.gov/current/title-40/part-751/subpart-B); [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101) | Limits, classifications, dichloromethane rule | U.S. federal regulation, public domain |
| 16 | U.S. EPA, [Risk Evaluation for Methylene Chloride](https://19january2021snapshot.epa.gov/sites/static/files/2020-06/documents/1_mecl_risk_evaluation_final.pdf), June 2020, p. 497 | Risk finding for triacetate film production | U.S. federal government work, public domain |
| 17 | [US 4,759,914, Method for recovering silver from waste photographic film and paper](https://patents.google.com/patent/US4759914A/en). Recovery passages read | A claimed recovery yield | Patent note |

**Qualitative sources and pointers (no numerical value taken)**

| No. | Source | Used for | Licence or reuse basis |
| --- | --- | --- | --- |
| 18 | [Photography, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a20_001) | The scope pointer of #1616; not accessed for this brief | All rights reserved |

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read of any patent above. Only facts are used, in our own words, with the column and line given. This concerns copyright, not freedom to operate. Line numbers were counted from the margin markers of the page scans.

Library records consulted: `coverage.yaml`, `chemicals/chemicals.yaml`, `lci/mappings.yaml`, the list of `processes/` and `docs/discovery/`. Psychrometric values were calculated with the Magnus vapour-pressure equation at 101.325 kPa; 2.45 MJ/kg is **ASSUMED** for the heat of evaporation.
