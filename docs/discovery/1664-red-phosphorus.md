# Red phosphorus, stabilised and coated grades

**First model proposed for [#1664](https://github.com/ChemE-as-Code/process-library/issues/1664)**: thermal conversion of liquid white phosphorus in a closed, heated, rotating drum, then wet grinding, caustic treatment, coating in suspension, filtration, drying under nitrogen, classification and packing. The candidate name `red-phosphorus-1` is not a committed process ID. Parent trackers are #306 and #174.

This is an unreviewed brief: maturity is unassessed, and grade, capacity and geography await agreement. Numbers in parentheses such as (1) point to the source register, which gives the licence of each source. Numbers come only from US patents, US government publications and the MIT-licensed `chemicals` package. Every other value is **ASSUMED** or left open.

**This brief does not establish safe handling or operating conditions.** Temperatures and pressures below are quoted from patents and are not recommended settings.

## Route choice and variants

- **Batch conversion in a closed rotating drum (selected).** The drum holds iron balls, so it converts and grinds in one vessel. A patent describes a commercial version: a ball mill under inert gas converts about half the phosphorus near 250 °C and finishes above about 340 °C, with no active temperature control in the second stage (2). It is selected because the product leaves as powder and little white phosphorus remains.
- **Semi-continuous feed to the same drum (variant).** White phosphorus is metered into a drum preheated to 280–590 °C (preferably 340–390 °C) at the rate that holds the temperature, so little unconverted phosphorus is present at any time (1). The finishing train is the same.
- **Partial conversion with recovery (variant).** A stirred slurry is converted to 10–45% red phosphorus below 280 °C. White phosphorus is then distilled off under vacuum and returned, and the last traces are removed above 295 °C (3). One example turns 170 kg into 36 kg of red phosphorus, 21% per pass, and so returns 3.7 kg of white phosphorus per kg of product. Its residual white phosphorus is 25 ppm without a caustic wash. Continuous slurry reactors have repeatedly blocked with solid red phosphorus at pilot scale (4).
- **Dry continuous bed (variant).** White phosphorus is sprayed onto an agitated bed of red phosphorus at about 300–595 °C, with less than 20 wt% white phosphorus in the bed. The remainder is stripped with inert gas (2).
- **Static batch pot (rejected).** It yields a solid mass that must be chipped out, which makes dust and exposes operators to residual white phosphorus (2, 3).

**Question for review:** should the semi-continuous drum be the reference instead? The only drum data with quantities are for that variant (1). It also avoids heating a full charge of white phosphorus, the main hazard of the batch. The balance below applies its result to the batch drum, which is **ASSUMED**.

## Overlap with the library

No entry in `coverage.yaml` makes red phosphorus.

| Entry or issue | Relation to this brief |
| --- | --- |
| [#1167](https://github.com/ChemE-as-Code/process-library/issues/1167) white phosphorus | The feed. The furnace belongs there; this plant starts at liquid phosphorus. Until it exists, the open estimate `phosphorus-white-electric-furnace` stands in |
| `phosphorus` in `lci/mappings.yaml` | Serves white and red phosphorus with one figure and does not count the conversion. A modelled process would replace it for red phosphorus |
| `iodomethane-1` | Consumes red phosphorus through that proxy. It needs no coated grade |
| `phosphorus-pentoxide-1` | Burns white phosphorus and scrubs the oxide to phosphoric acid. This is the closest precedent for the vent burner; accepting this vent there is untested |
| `phosphoric-acid-1` | Wet process from rock, without a phosphorus burner. It cannot take the vent |
| `phosphoric-acid-purified-1` | Purifies wet-process acid by extraction. No shared step and no burner |
| `phosphorus-pentasulfide-1` | Same feed, different product. Its inert milling and packing are reusable |
| `sodium-hypophosphite-1` ([#1458](https://github.com/ChemE-as-Code/process-library/issues/1458)) | Same caustic chemistry, there as the main reaction and here as clean-up. Its phosphine burner is reusable |
| `hydrated-lime-1` | Possible lime supply for phosphate removal from the wastewater |
| [#997](https://github.com/ChemE-as-Code/process-library/issues/997) flame retardants | Downstream use of the coated grade. Compounding stays outside |
| [#1138](https://github.com/ChemE-as-Code/process-library/issues/1138) phosphorus trichloride | Same feed, no shared step |

**No child issue is proposed.** #1167 already covers the feed, and the variants share the finishing train.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t packed, coated red phosphorus powder at the gate | #1664 |
| Coating | 0.46% aluminium hydroxide and 0.68% hardened epoxy resin, by mass of red phosphorus | Example 1 of 5. Choosing it as the reference grade is **ASSUMED** |
| Residual white phosphorus | At most 50 ppm | **ASSUMED** for the caustic route. It is the preferred limit of the distillation route (3); no buyer specification was found |
| Moisture | 0.1 wt% | **ASSUMED** |
| Particle size | 0.01–0.15 mm | Preferred range in 6; the size distribution for compounding is open |
| Uncoated grade | Leaves after drying and classification, for metal phosphide manufacture | Outlet from #1664. No specification was sourced |
| Feed | Liquid white phosphorus at 60 °C, taken as pure P | **ASSUMED**. The impurity assay is open and may matter: copper compounds speed up oxidation of the product (6) |
| Capacity and geography | Unset | See the scale check below |
| Operating time | 8,000 h/a | **ASSUMED** |
| Included | Phosphorus receipt, conversion, wet grinding, caustic treatment, coating, filtration, washing, nitrogen drying, classification, packing, vent burning to phosphoric acid, wastewater treatment | #1664 |
| Excluded | Phosphorus furnace, coating chemicals and nitrogen production, plastics compounding, phosphide manufacture, matches, distribution and use | #1664, **ASSUMED** split |

**Scale check.** Example 2 of (1) converts 2,000 kg in a 5 m³ drum. Feeding takes 3 h, holding 2 h, cooling 10 h and wet grinding 2 h. These 17 h exclude preheating, filling and emptying, so one such drum makes at most about 0.9 kt/a in 8,000 h. Cooling takes over half of the cycle.

## Reactions

- Conversion: P4 (white, liquid) → 4 P (red). No other element is involved.
- Caustic treatment, idealised: P4 + 3 NaOH + 3 H2O → PH3 + 3 NaH2PO2. Real treatment also gives phosphite and hydrogen; the split is open.
- Coating: Al2(SO4)3·18H2O + 6 NaOH → 2 Al(OH)3 + 3 Na2SO4 + 18 H2O, with the resin hardening on the grains.
- Vent burner: P4 + 5 O2 + 6 H2O → 4 H3PO4 and PH3 + 2 O2 → H3PO4.

## Balance per tonne of product

Because conversion only changes the allotrope, stoichiometry sets no yield. The losses do, and most of them are assumed:

| Term | Value | Status |
| --- | --- | --- |
| Phosphorus vapour to the vent | 0.1% of the feed | **ASSUMED** |
| White phosphorus left in the drum product | 0.2% of the solids | Example 2 of 1 reports 99.8% red phosphorus. Counting the rest as white, and using it for the batch drum, is **ASSUMED** |
| Red phosphorus lost in washing, filtration and dust collection | 1.0% | **ASSUMED**, without recovery |
| Residual white phosphorus after caustic treatment | 50 ppm of the product | **ASSUMED** |
| Caustic for white phosphorus | Stoichiometric | **ASSUMED**. The excess and its neutralisation are open |
| Coating chemicals charged | 5.3 g aluminium sulfate hydrate and 2.0 g resin plus hardener per 250 g of red phosphorus | Example 1 of 5 |
| Water | 5 t, of which about 3 t is slurry water and 2 t wash | **ASSUMED**; the slurry share is near Example 1 of 5 |
| Water in the filter cake | 22.1 wt% | Laboratory vacuum filter, aluminium hydroxide coating, Example 2 of 6 |

Atomic masses are those of `chemicals` (7): P 30.973761, O 15.9994, H 1.00794, Na 22.98977, Al 26.981538 and S 32.065 kg/kmol.

| In | kg | P, kg |
| --- | ---: | ---: |
| White phosphorus | 1,000.67 | 1,000.667 |
| NaOH for white phosphorus | 1.89 | |
| NaOH for the coating | 7.54 | |
| Aluminium sulfate, 18-hydrate | 20.94 | |
| Epoxy resin and hardener | 7.90 | |
| Oxygen used in the burner | 2.30 | |
| Process water | 5,000.00 | |
| **Total** | **6,041.24** | **1,000.667** |

| Out | kg | P, kg |
| --- | ---: | ---: |
| Product: red phosphorus | 987.69 | 987.690 |
| Product: residual white phosphorus | 0.05 | 0.050 |
| Product: aluminium hydroxide | 4.54 | |
| Product: resin | 6.72 | |
| Product: moisture | 1.00 | |
| Red phosphorus in solid residue | 9.98 | 9.977 |
| Coating solids not retained | 1.54 | |
| Sodium hypophosphite in wastewater | 4.15 | 1.462 |
| Sodium sulfate in wastewater | 13.39 | |
| H3PO4 from phosphorus vapour | 3.17 | 1.001 |
| H3PO4 from phosphine | 1.54 | 0.487 |
| Water evaporated in the dryer | 282.41 | |
| Water in wastewater | 4,725.05 | |
| **Total** | **6,041.24** | **1,000.667** |

The unrounded balance closes to **0.000 kg on mass and on phosphorus**; the rounded output rows add to 6,041.23 kg. Overall, 98.7% of the phosphorus reaches the product. This figure follows from the assumed losses and is not a plant yield. Nitrogen passes through and is left out. The wastewater rows are the inlet of its treatment.

**Sensitivity to conversion.** Crude red phosphorus from older static batches holds about 0.5–1.5 wt% white phosphorus (8). With the other terms fixed:

| White phosphorus in the drum product | Feed, kg/t | White phosphorus destroyed, kg/t | Phosphine formed, kg/t |
| ---: | ---: | ---: | ---: |
| 0.2% | 1,000.7 | 1.9 | 0.5 |
| 0.5% | 1,003.7 | 5.0 | 1.4 |
| 1.5% | 1,013.9 | 15.1 | 4.2 |

The feed barely changes, but phosphine to the vent rises about eightfold. Conversion therefore matters more for the clean-up section than for the phosphorus demand.

## Heat of conversion

The National Bureau of Standards lists enthalpies of formation from white phosphorus at 25 °C of −1.8 kcal/mol P for amorphous red and −4.2 kcal/mol P for triclinic red phosphorus (9). That is **243 or 567 MJ released per tonne**. Commercial red phosphorus is usually amorphous (2), so the lower value is the better first estimate, but the real solid may lie between the two. The value for the actual product is open.

- **Full charge.** With the heat capacity of triclinic red phosphorus at 25 °C (0.685 kJ/(kg K), from 9) held constant, converting a whole charge without cooling would raise its temperature by about 360 or 830 K. The balls, drum and rising heat capacity lower this figure, but it shows why an uncontrolled batch is hazardous.
- **Metered feed.** Heating liquid phosphorus from 60 °C and converting it to red phosphorus at 350 °C releases a net 70 to 390 MJ/t, using liquid data from 10 and the same constant heat capacity. This agrees with the statement in (1) that the feed rate can hold the temperature without outside heat. At the lower value the margin is small and could vanish with a better heat capacity.

## Utilities

| Duty | First estimate per tonne | Status |
| --- | --- | --- |
| Drum preheating | Open | Depends on drum and ball mass (3.7 t of balls for a 2 t charge in 1) and on heat recovery between batches |
| Drum cooling, 350 to 25 °C | About 0.22 GJ for the phosphorus alone | Own calculation, heat capacity from 9. Balls and drum add to it |
| Suspension heating | Open | Coating at 60 °C in 5; caustic treatment is heated with steam (8) |
| Drying | About 0.68 GJ to evaporate 282 kg of water | **ASSUMED** 2.4 MJ/kg latent heat. Sensible heat and nitrogen heating are extra. Drying at 100 °C in nitrogen (5) |
| Nitrogen | Open | Needed in the drum, dryer, mill, classifier and packing. `asu-1` is a possible supplier |
| Electricity | Open | Drum drive, filter, nitrogen circulation, classification |
| Vent burner | Air for 2.3 kg of oxygen, plus excess | Support fuel and scrubber water are open |
| Wastewater | About 6 kg Ca(OH)2 if the hypophosphite is fully oxidised and precipitated as hydroxyapatite | **ASSUMED** route, 5 Ca per 3 P. The oxidant and the lime for sulfate are open |

The solid residue holds about 10 kg of red phosphorus per tonne, far more than the wastewater. Returning it to the filter or burning it with the vent should be compared.

## Hazards to carry into the design

- **Runaway conversion.** The rate rises quickly above about 300 °C, and an uncontrolled reaction can end in a phosphorus vapour explosion (2). In the metered drum the pressure reached 7 bar at 350 °C (1). Pressure relief must handle phosphorus vapour that ignites in air.
- **White phosphorus.** It ignites spontaneously in moist air. NIOSH lists strong caustics as incompatible and gives an exposure limit of 0.1 mg/m³ (11). The caustic step uses this reaction on purpose and needs dosing control and gas extraction.
- **Phosphine.** It forms in caustic treatment and also slowly when red phosphorus meets moisture, together with phosphorus acids (5, 6, 8). NIOSH gives a limit of 0.3 ppm and a lower explosive limit of 1.79%, and notes that it may ignite spontaneously (12). Wet cake, wet storage and packed drums all need to be considered. In a 7-day test at 50 °C and 100% humidity, the reference coating gave less than 0.02 mg PH3 per g, against 1.6 mg/g with a similar amount of aluminium hydroxide alone (5). That is a laboratory comparison, not a storage limit.
- **Dust and fire.** US transport rules class red phosphorus as a flammable solid (UN1338, 4.1, packing group III) and molten white phosphorus as spontaneously combustible and toxic (UN2447, 4.2 and 6.1, packing group I) (13). Drying, dry milling and classification handle fine powder, so inert gas is in the boundary. A brief search found no open dust explosion or ignition data for red phosphorus.
- **Residual white phosphorus.** It can ignite the product in air (3), so it is a release criterion for each batch.

## Evidence needed before simulation

1. **Conversion kinetics** against temperature for the drum, and the heat of conversion of commercial product. Without them the safe operating window is unknown.
2. **Product specification** from a buyer: residual white phosphorus, coating, particle size, moisture and acidity. The uncoated grade needs its own.
3. **Caustic treatment**: excess, time, temperature, the split between phosphine, hypophosphite, phosphite and hydrogen, and whether 50 ppm can be reached.
4. **Losses**: fines, filter losses, vent load and residue from an operating plant. The 1.0% and 0.1% used here are placeholders.
5. **Dust data**: minimum ignition energy, ignition temperature, explosion severity and limiting oxygen concentration for the coated and uncoated powder.
6. **Vent host**: whether a phosphoric acid plant or a dedicated burner takes an intermittent vent. If the host stops, the drums need another vent treatment.
7. **Coating supply**: epoxy resin and hardener have no confirmed library supplier. `aluminium-sulfate-1` may supply the sulfate if its grade fits.

**Properties.** Treat red phosphorus as a separate solid from liquid and vapour P4. White phosphorus needs a vapour-pressure curve. The aqueous section needs an electrolyte model for sodium, hypophosphite, phosphite and sulfate. No model has been tested.

**Benchmark.** Example 2 of (1) can check drum loading, cycle and product purity, and Example 1 of (3) the recycle of the partial-conversion variant. No open plant inventory was found.

## Next deliverable

A **block flow diagram** with the drum cycle, the caustic, coating and washing steps, the vent and wastewater routes, and the branch for the uncoated grade. Before it, agree the reference feeding mode, the grade and the capacity. A balanced PFD should wait for items 1–4 above. No 3D work is proposed.

## Source register

**Numerical sources**

1. Hoechst, [US 4,273,752 A, Process for making red phosphorus](https://patents.google.com/patent/US4273752A/en), 1981, description, examples and claims. Patent text, see the note below.
2. [US 4,188,367 A, Manufacture of red phosphorus](https://patents.google.com/patent/US4188367A/en), 1980, background and description. Patent text.
3. Albright and Wilson, [US 5,075,088 A, Production of red phosphorus](https://patents.google.com/patent/US5075088A/en), 1991, description and Example 1. Patent text.
4. [US 3,998,931 A, Process for continuous conversion of liquid white phosphorus to red phosphorus in agitated slurry](https://patents.google.com/patent/US3998931A/en), 1976, account of the scale-up trials. Patent text.
5. Hoechst, [US 4,315,897 A, Stabilized red phosphorus and process for its manufacture](https://patents.google.com/patent/US4315897A/en), 1982, Examples 1 and 11, Tables 1 and 2. The two tables print different resin contents for Example 1 (0.68% and 0.48%); the text and the totals support 0.68%. Patent text.
6. Hoechst, [US 4,210,630 A, Stabilized red phosphorus](https://patents.google.com/patent/US4210630A/en), 1980, description, Example 2 and results table. Patent text.
7. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table`, atomic masses. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).
8. Hoechst, [US 4,853,288 A, Stabilized red phosphorus and process for making it](https://patents.google.com/patent/US4853288A/en), 1989, background section. Patent text.
9. D. D. Wagman et al., [NBS Technical Note 270-3](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf), 1968, Table 19(1), p. 84, read from the scan. US government work, not subject to copyright in the United States (17 U.S.C. 105). Converted here at 4.184 J/cal.
10. R. A. Robie and B. S. Hemingway, [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995, p. 101, white and liquid phosphorus. US government work, public domain in the United States.
11. CDC/NIOSH Pocket Guide, [Phosphorus (yellow)](https://www.cdc.gov/niosh/npg/npgd0507.html). US government work, public domain in the United States.
12. CDC/NIOSH Pocket Guide, [Phosphine](https://www.cdc.gov/niosh/npg/npgd0505.html). As 11.
13. US Code of Federal Regulations, [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table, entries for amorphous and molten white phosphorus, edition of 2026-12-22. US government work, public domain.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was found in these texts. All seven are listed as expired. The machine-read text on Google Patents was used.

**Scope pointers (no values used)**

14. [Phosphorus, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a19_505), original edition, sections 5, 6.2, 7 and 8. #1664 reports it as read. It was not accessed for this brief. All rights reserved.
15. Library records at the time of writing: `coverage.yaml`, `lci/mappings.yaml` and the README and DESIGN files of the processes named above. Data under CC BY 4.0.
