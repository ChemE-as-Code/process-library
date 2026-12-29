# Off-site regeneration of spent hydrotreating catalyst

[Issue #960](https://github.com/ChemE-as-Code/process-library/issues/960) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Maturity is not assessed and no process ID is reserved.

**Recommended first case: spent CoMo-on-alumina catalyst from distillate hydrotreating, regenerated
off site by stripping and controlled burning in air.** Rejuvenation is a variant, not part of the
reference case.

Letters in brackets refer to the source register at the end. ASSUMED marks our own choices, "calculated"
our own arithmetic, and OPEN means that no usable source was found. Tonnes are metric.

## Why this case

- `hydrotreating-1` uses a CoMo catalyst and names off-site regeneration as an unmapped gap.
- A patent gives metals, carbon and sulfur for one spent CoMo catalyst, and carbon and sulfur after
  burning [A]. A second patent, from Eurecat, gives a comparable set for an oily one [B].
- NiMo on alumina is the nearest extension. Residue catalysts carry vanadium and nickel deposits that burning
  does not remove; they are excluded.

| | Regeneration (reference) | Rejuvenation (variant) |
| --- | --- | --- |
| What it does | Burns off coke and sulfur | Treats the regenerated catalyst with an additive in water, then dries it |
| Activity against fresh, Eurecat [C] | 85–95 % for Type I catalyst, 50–70 % for Type II | Above 100 % for Type I, above 90 % for Type II |

These are supplier figures without test conditions. "Type II" is the more active, later catalyst
generation, and it loses more activity in simple regeneration.

## Off-site and in-reactor regeneration

| | Off site (this brief) | In the reactor (**excluded**) |
| --- | --- | --- |
| Where | Catalyst is unloaded and shipped to a service plant | Catalyst stays in the hydrotreater, which is off line |
| Activity recovered for hydrotreating catalyst, 1998 [D] | 75–95 % | 50–60 % |
| Temperature control | Thin moving layer or fluidised bed | Fixed bed; channelling and hot spots are more likely [D] |
| Fines and support balls | Screened out | Stay in the bed |
| SO2 | Scrubber of the service plant | The refinery needs its own scrubbing [D] |

In 1998, 90–95 % of the catalyst regenerated in the US and Europe was treated off site [D]. A current share is OPEN.

## Scale evidence

- **Named site: Eurecat France, La Voulte-sur-Rhône.** The French inspectorate reports about 7,000 t of
  catalyst regenerated per year [E]; the company gives the same figure [F]. It is a throughput
  for all catalyst types, not a permitted capacity. The permitted capacity is OPEN.
- **Evonik** states a regeneration capacity above 20,000 t/a in total, for sites in North America, Europe and Asia [G].
  Capacity per site is OPEN.
- **US waste data for 1999:** 17,086 short tons (15,500 t) of listed spent catalyst went from refineries to reclamation
  or regeneration, 55 % of the total managed [H]. The two routes are not separated.

These sources prove an industrial service. They do not give the operating conditions for each catalyst grade.

## Reference case

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | **1 t of regenerated catalyst**, packed, dry, 0.2 wt% C and 0.2 wt% S | Chosen; residuals from [A] |
| Balance basis | 1 t of spent catalyst **as received**, support balls already removed | Chosen |
| Scale | 5,000 t/a as received, 8,000 h/a | ASSUMED |
| Free oil and moisture | 5 wt% and 2 wt% as received | ASSUMED |
| Dry, oil-free spent catalyst | MoO3 23.1, CoO 4.2, C 12.4, S 14.5 wt% | [A], Example 1 |
| Hydrogen in coke | H/C 0.5 (atomic) | ASSUMED |
| Rest of the solid | Alumina and minor components, by difference | Calculated |

The free oil can be much higher: the sample in [B] held 19.3 wt% hydrocarbons. After stripping it held 11.9 wt% C and 12.4 wt% S,
close to the feed used here.

### Boundary

| | Proposed limit |
| --- | --- |
| Start | Spent catalyst in closed containers at the regeneration plant |
| Inside | Sampling and sorting, screening, oil stripping, burning, cooling, final screening, packing, vapour incinerator, dust filter, SO2 scrubber |
| End | Regenerated oxide catalyst, packed for return |
| Other feeds | Air, natural gas, electricity, caustic soda, water, nitrogen, packaging |
| Leaving | Rejected catalyst, fines, support balls, treated off-gas, scrubber liquor |
| Outside | Unloading from the reactor, transport, resulfiding, reactor loading, metal reclamation ([brief 1495](1495-spent-hydroprocessing-catalyst-reclamation.md)) |

## Process steps

1. **Sort.** Sample each container; measure C, S, metals, arsenic, surface area, strength and particle length.
   Evonik decides container by container [G].
2. **Screen.** Remove fines and support balls. Support can be washed and reused [D].
3. **Strip the oil** before burning. Free oil in hot, oxygen-rich gas can ignite or explode [B].
   The trade article gives 175–205 °C for this step [D]; [B] gives 100–500 °C, depending on the oil.
   Vapours go to an incinerator near 800 °C [B].
4. **Burn in stages.** Sulfides and coke are oxidised in a controlled air flow.
5. **Cool, screen, test and pack.**
6. **Clean the gas:** dust removal, then an SO2 scrubber, as described for one supplier [D].

| Equipment | Used by | Comment |
| --- | --- | --- |
| Rotating louvred oven, thin catalyst layer | Eurecat, 1998 [D] | **Reference choice**, because the named site is Eurecat's; today's equipment there was not confirmed |
| Porous steel belt with heating zones | Evonik [G] | Low attrition; each zone has its own temperature control |
| Two ebullated beds with cooling coils | Tricat, 1998 [D] | Held at 850–950 °F (454–510 °C); best heat removal, more attrition expected |

### Temperature limit

**Hard limit 550 °C, even locally** [A]: above it the pore structure is damaged. [B] sets 600 °C as its absolute limit
and prefers 350–550 °C. We propose a bed temperature of 450–500 °C and an alarm at 520 °C (ASSUMED; 520 °C is
an advantageous upper value in [A]). The right limit depends on the grade and has to come from a laboratory burn.

Residence time in the plant is OPEN. Laboratory values: 2 h at 520 °C in air left 0.2 wt% C and 0.2 wt% S [A]. For the
catalyst of [B], 29 min at 500 °C was enough to reach 0.5 wt% C in a thin sample with excess air.

## Mass balance

Per 1,000 kg as received, all calculated. Losses are **ASSUMED**: 5 % of the lot rejected at sorting, 2 % fines
at the first screen, 1 % fines at the last screen.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Spent catalyst as received | 1,000.0 | Rejected at sorting | 50.0 |
| Oxygen for burning | 516.4 | Fines, first screen | 19.0 |
| Oxygen for the oil incinerator | 159.3 | Moisture | 18.6 |
| | | CO2 from coke | 388.2 |
| | | SO2 | 248.0 |
| | | Water from coke hydrogen | 40.3 |
| | | CO2 from oil | 146.0 |
| | | Water from oil | 59.8 |
| | | Fines, last screen | 7.1 |
| | | **Regenerated catalyst** | **698.6** |
| **Total** | **1,675.7** | **Total** | **1,675.6** |

The residual is 0.1 kg, from rounding. This closure is a check of the arithmetic only: alumina was found by difference.

- **What is burnt:** 931.0 kg go to stripping: 18.6 kg water, 46.6 kg oil and 865.8 kg dry catalyst.
- **Carbon:** 107.4 kg in; 106.0 kg to CO2 and 1.4 kg left on the solid.
- **Sulfur:** 125.5 kg in; 124.1 kg to SO2 and 1.4 kg left on the solid.
- **Reactions:** C + O2 → CO2; 4 H + O2 → 2 H2O; MoS2 + 3.5 O2 → MoO3 + 2 SO2; CoS + 1.5 O2 → CoO + SO2.
  The metals are treated as fully sulfided, which takes 12.1 of the 14.5 wt% sulfur. The other 2.4 wt% is treated as
  sulfur in the coke. SO3, CO, sulfate and nitrogen in the coke are neglected.
- **Oil** is written as CH2 without sulfur, and burns completely (ASSUMED).

**Yield: 0.70 t of regenerated catalyst per tonne received, or 1.43 t received per tonne of product.** Most of the
missing mass is coke, sulfur, oil and water, not lost catalyst.

| Per tonne of **regenerated** catalyst | Reference | Library catalyst |
| --- | ---: | ---: |
| Spent catalyst as received, kg | 1,431 | 1,404 |
| CO2 from coke, kg | 556 | 545 |
| CO2 from oil, kg | 209 | 205 |
| SO2 before the scrubber, kg | 355 | 210 |
| Heat of burning, GJ | 8.4 | 7.1 |

The second column tests the metals content. It uses the regenerated oxide composition of the `hydrotreating-1` proxy
(14 wt% MoO3, 3.5 wt% CoO), with the same carbon and 2.4 wt% coke sulfur. **Sulfur is the sensitive number**, because
most of it is bound to the metals. The reference is a metal-rich grade: its product would hold 28 wt% MoO3. If the metals in
[A] were instead reported on the oxide, the product mass falls by 2 % and the SO2 per tonne received does not change.

## Heat and air

All calculated, per 1,000 kg as received. Heats of formation are from [I]. That of CoS is ASSUMED at −83 kJ/mol. Coke is treated as
graphite plus hydrogen, with water leaving as vapour.

| Heat source | GJ |
| --- | ---: |
| Carbon | 3.47 |
| Molybdenum sulfide | 1.48 |
| Hydrogen in coke | 0.54 |
| Cobalt sulfide | 0.22 |
| Sulfur in coke | 0.18 |
| **Total** | **5.89** |

- **Air needed for the reactions:** 2,230 kg, or 1,730 Nm³.
- **Heat removal decides the gas flow, not oxygen.** Carrying 5.89 GJ away with a gas temperature rise of 100 K takes about 54 t of
  gas (41,000 Nm³, heat capacity 1.1 kJ/kg K, ASSUMED), 24 times the reaction air. Without cooling the solid would go far past
  550 °C. Cooling coils, heat loss or gas recycle reduce the flow; the split is OPEN.
- **At 5,000 t/a** burning releases about 1.0 MW on average, against 26,000 Nm³/h of gas for a 100 K rise.
- **Oil incinerator:** the oil brings about 2.0 GJ (43 MJ/kg, ASSUMED) and needs 690 kg of air.
- **Fuel and electricity per tonne: OPEN.** Eurecat shows site averages for 2023 of 537 kWh of gas and 94 kWh of electricity
  per hour of unit operation [F]. They cover all units and cannot be turned into a value per tonne without the unit hours.

### SO2 scrubber

Evonik's flow scheme sends the exhaust to a scrubber [G]. Its reagent is not given. We propose caustic soda (ASSUMED).
At 98 % capture (ASSUMED) and 2 mol NaOH per mol SO2, calculated:

| | Per t received | Per t regenerated |
| --- | ---: | ---: |
| NaOH, as 100 % | 304 kg | 434 kg |
| Dry sodium sulfate, after full oxidation of the liquor | 539 kg | 771 kg |
| SO2 to the stack | 5.0 kg | 7.1 kg |

CO2 uptake and excess caustic are left out, so real demand is higher. This is likely to be a main purchased input. Lime with
gypsum as by-product should be compared. Actual capture, emission limits and liquor treatment are OPEN.

## Unrecoverable fractions

| Fraction | Reference amount per t received | Destination |
| --- | ---: | --- |
| Lots poisoned by arsenic or metals, or with sintered or weak particles | 50 kg (ASSUMED) | Metal reclamation, [brief 1495](1495-spent-hydroprocessing-catalyst-reclamation.md) |
| Fines and broken particles before burning | 19 kg (ASSUMED) | Usually metal reclamation [D] |
| Fines after burning | 7 kg (ASSUMED) | Metal reclamation; dry nickel or cobalt oxide dust |
| Support balls | Outside the balance, reported separately | Washed and reused, or disposal |
| Coke, sulfur, oil | 107 kg C, 126 kg S, 47 kg oil | Off-gas and scrubber liquor |

- Catalyst that cannot be brought back to at least **75 % of its original activity** goes to reclamation or disposal [D]. This is a
  1998 trade figure; buyers may set other limits for a less demanding unit.
- Burning does not remove arsenic, silicon, vanadium or nickel deposits. Limits per element are OPEN.
- Measured reject and fines rates are OPEN. The La Voulte site reports 584 t of waste in 2023, 81 % of it to material recovery
  [F]. That covers the whole site, so it is a rough order of magnitude and not a reject rate.

## Rejuvenation variant

One worked example [A]: regenerated catalyst is soaked with a water solution of 2-hydroxy-4-methylthiobutanoic acid, held at
70 °C for 8 h and dried under nitrogen at 140 °C. Scaled to 1 t of regenerated catalyst, calculated:

- 125 kg of additive and 377 kg of water, including the water in the commercial solution.
- Evaporating the water takes at least 0.85 GJ (2.26 MJ/kg).
- Laboratory activity rose to 155, with the same regenerated catalyst without additive at 100. This is **not** activity against fresh.
- The product held 4.4 wt% C and 2.4 wt% S. The additive alone would give about 4.4 and 2.4 wt%, so it largely stays on the
  catalyst and is not a waste stream.

Commercial additives, doses and drying off-gas are OPEN. The variant should get its own functional unit, because the product is not the same.

## Library links

Files read on 2026-12-29.

| Entry | What it has | Meaning here |
| --- | --- | --- |
| [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | 69 t/a of CoMo catalyst (46 t/Mt, D-011). Disposal is "not mapped"; coke burn-off is assigned to the regenerator | First user. One pass of all of it would return about 64 t/a (calculated with the losses above) |
| [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1) | 91.84 t/a of pretreat and cracking catalyst together (57.4 t/Mt, D-011), same gap | Later link. The NiMo share is not given, and zeolite needs its own temperature limit |
| [Brief 1495](1495-spent-hydroprocessing-catalyst-reclamation.md) | Metal reclamation | Takes the rejects and fines from here; not repeated |
| `coverage.yaml` | Both users are listed; no entry for catalyst regeneration | Add one only with a process folder |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Caustic soda | Scrubber reagent |

- **Change of basis.** The refinery entries count fresh oxide catalyst. For the library catalyst, 1 t of oxide returns as about 1.21 t of dry,
  oil-free spent catalyst (calculated). A dataset per kg must say which one it means.
- **No one-to-one credit.** Regenerated catalyst lasted 50–90 % as long as fresh in 1998 [D]. A credit for fresh catalyst needs activity
  and life for the same duty. The CO2 savings claimed by suppliers are not used here.
- **No double counting.** The CO2 and SO2 of burning belong to this service, not to the refinery entry.

## Hazards

- **Self-heating.** `hydrotreating-1` already treats sulfided catalyst and iron sulfide scale as pyrophoric. EPA also names pyrophoric
  behaviour as a storage risk [H]. Keep containers closed and under nitrogen; watch temperature and SO2.
- **Runaway burning.** Oil left on the catalyst or too much oxygen can cause ignition or explosion [B]. Interlock air with bed temperature.
- **SO2.** 248 kg per tonne received. Loss of the scrubber must stop the burn.
- **Dust.** Cobalt, nickel and molybdenum oxides: enclosed handling, filters and exposure monitoring. The La Voulte site is an
  upper-tier Seveso site, and its presentation lists powdered nickel compounds among the regulated substances [E, F].
- **Arsenic and benzene** may be present in the feed [H]; vapours and dust need checking.
- **Waste status.** In the US, spent hydrotreating catalyst from refineries is hazardous waste K171, listed as ignitable and toxic; inert support
  is not included [J]. The status after regeneration, EU waste codes and the transport class are OPEN.

## Missing data

| For Tier 1 | For Tier 2 |
| --- | --- |
| Paired feed and product analyses for industrial lots | Burning kinetics for coke and sulfides, by grade |
| Reject and fines rates | Oxygen and temperature profile, residence time |
| Fuel and electricity per tonne | Heat balance with gas recycle and cooling |
| Scrubber reagent, capture and liquor route | Dust load, attrition, SO3 and CO formation |
| Activity and second-cycle life against fresh | Stripper model with measured oil content |

**Next deliverable after review:** a block flow diagram with a Tier 1 balance, using analyses from one real lot. Priority: sulfur
content, reject rate and energy per tonne. Acceptance and the project fields stay with the maintainers.

## Source register

Read on 2026-12-29. Only facts are used; no text, table or figure is copied. Public access to a patent is not a licence to operate.

- **[A]** [US 8,278,234 B2](https://patents.google.com/patent/US8278234B2/en), description of the first step (temperature limits) and Example 1.
  Laboratory work on one commercial spent catalyst. Read in part. Patent publication; facts only.
- **[B]** [US 8,772,191 B2](https://patents.google.com/patent/US8772191B2/en), Eurecat, background, description of the second step and Example 1
  (comparative). Read in part. Patent publication; facts only.
- **[C]** Eurecat, [Catalyst regeneration and rejuvenation](https://www.eurecat.com/catalyst-regeneration-catalyst-rejuvenation/), sections on
  activity recovery and rejuvenation. Supplier claims. Copyright page; facts only.
- **[D]** T. Chang, [Regeneration industry helps refiners control costs, limit liabilities](https://www.ogj.com/general-interest/companies/article/17225368/regeneration-industry-helps-refiners-control-costs-limit-liabilities),
  Oil & Gas Journal, 12 October 1998, sections "Refiners' alternatives", "Ex situ regeneration" and "Technologies". About 28 years old. Copyright; facts only.
- **[E]** DREAL Auvergne-Rhône-Alpes, [inspection report on Eurecat France](https://georisques.gouv.fr/webappReport/ws/installations/inspection/Met2vaINTc4o7vguxEhf7JkMSCBeoFAP),
  28 March 2025, pp. 1–2. In French. Reuse terms not checked; facts only.
- **[F]** Eurecat, [presentation to the site monitoring commission](https://www.auvergne-rhone-alpes.developpement-durable.gouv.fr/IMG/pdf/presentation_eurecat_css_2024.pdf),
  28 November 2024, slides 7, 8, 18 and 20. In French. Slide 20 values are chart labels. Reuse terms not checked; facts only.
- **[G]** Evonik, [Catalyst Regeneration](https://www.evonik.com/content/dam/evonik/documents/marketing-material/Evonik-Catalyst%20Regeneration.pdf.coredownload.pdf),
  April 2021, pp. 1–2. Supplier leaflet. Copyright; facts only.
- **[H]** US EPA, [background document on dual-purpose hydroprocessing catalysts](https://archive.epa.gov/epawaste/hazard/web/pdf/backdoc.pdf) (2002),
  PDF p. 42 (Table 7-2) and p. 45. Read in part. US government work.
- **[I]** [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/), heats of formation of CO2, SO2, water vapour, MoO3, MoS2 and CoO. Single facts only.
- **[J]** US Code of Federal Regulations, [40 CFR 261.32](https://www.law.cornell.edu/cfr/text/40/261.32), entry K171, read in the Cornell copy. US government work.

**Not read, no values used**

- [Off-Site Regeneration of Hydroprocessing Catalysts](https://ogst.ifpenergiesnouvelles.fr/10.2516/ogst:1995021) (1995). The site refused
  access. The best next source for conditions and transport rules.
- A second [DREAL report on the La Voulte furnaces](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/uZwcSydhmA1tuUxBPIYGVHwDpIqV2mMI). The server
  returned an error. A search extract mentions soda washing of SO2, which would support the reagent chosen above.
- Kirk-Othmer, *Catalyst Deactivation and Regeneration*, named on the issue. Licensed.
