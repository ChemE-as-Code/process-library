# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Epoxidized soybean oil (ESBO) by epoxidation with performic acid formed in situ, issue
ChemE-as-Code/process-library#1475. Concept stage: design basis, batch recipe, balanced BFD/PFD,
thermal screening and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA,
datasheets. Built on cheme-as-code core 1.17.0 (b20bbcc). C=C is a carbon-carbon double bond.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage used was read on
2026-12-23 or 2026-12-24; what was seen only as an abstract or in a search result says so.

| id | source | access and terms | used for |
|---|---|---|---|
| SRC-1 | Olivieri, de Quadros Jr., Giudici, "Epoxidation Reaction of Soybean Oil: Experimental Study and Comprehensive Kinetic Modeling", [repository copy, University of Sao Paulo](https://repositorio.usp.br/bitstreams/de4b3a78-271f-4f74-b690-63c5c33f7fde) | open repository copy, read in full; reuse terms not stated, so facts only | tests 01 to 08 and 17, rate parameters, heat transfer coefficient, 6.5 % industrial target (D-003, D-005, D-006, D-010, D-011) |
| SRC-2 | Santacesaria, Turco, Russo, Tesser, Di Serio, [CAMURE-11 and ISMR-10 abstract, 2021](https://aidic.it/camure11-ismr10/programma/129Turco.pdf) | open abstract, read; the journal version (10.1021/acs.iecr.0c04530) not read | 55 kcal/mol of heat, dosing in about an hour (D-006) |
| SRC-3 | [US 4,584,390 A](https://patents.google.com/patent/US4584390A/en), continuous epoxidation in a cascade | open patent, read | the continuous alternative, consumptions, temperature window, quality classes (D-001, D-005, D-010) |
| SRC-4 | A calorimetric study of cottonseed oil with peroxyformic acid, probably [hal-02138616](https://hal-normandie-univ.archives-ouvertes.fr/hal-02138616) | **abstract text in a search result only**; the page was not opened, the citation is not confirmed | -230 kJ/mol for the epoxidation, -90 kJ/mol for the ring opening (D-006) |
| SRC-5 | [US 9,034,965 B2](https://patents.google.com/patent/US9034965B2/en) | open patent, read | a batch procedure: slow dosing at 333 K, water washes, vacuum stripping (D-001, D-003, D-007) |
| SRC-6 | [US 6,734,315 B1](https://patents.google.com/patent/US6734315B1/en) | open patent, read | prior-art work-up; in-situ peracid safer than preformed (D-001, D-007) |
| SRC-7 | [US 2,801,253 A](https://patents.google.com/patent/US2801253A/en) | open patent, read | acetic acid route; formic acid boils too close to water to be recovered easily (D-001, D-008) |
| SRC-8 | [21 CFR 172.723](https://www.ecfr.gov/current/title-21/section-172.723) | public regulation, read | oxirane oxygen 7.0 to 8.0 %, iodine value at most 3.0 for food use (D-010) |
| SRC-9 | Leveneur, Estel, Crua 2015, [10.1007/s10973-015-4793-8](https://doi.org/10.1007/s10973-015-4793-8) | **abstract only** | TD24 of a neighbouring system (oleic acid, acetic acid), advice against a batch reactor (D-011) |
| SRC-10 | open Python packages `chemicals` 1.5.2 and `thermo` | open source | molar masses, formation enthalpies, heat capacities, densities |

## D-001 Route and boundary (2026-12-23)
Decision: refined soybean oil is epoxidized with performic acid formed in situ from formic acid and
hydrogen peroxide, without solvent or mineral acid, in a stirred semi-batch reactor; then settling,
one dilute caustic wash, vacuum drying. The effluents are neutralised and 99 % of their peroxide is
destroyed in T-401. Boundary: from the feeds at storage to the dried oil at storage and the effluent
leaving T-401 (S26). Peroxide polishing of S26 and the biological treatment after it lie outside, and
the polishing is required (D-008).

| route | open evidence | for | against | verdict |
|---|---|---|---|---|
| performic acid in situ, semi-batch | SRC-1 (tests and rates), SRC-5, SRC-6 | no mineral acid needed; open rates and measured quality | exothermic; excess peroxide; acid lost | **chosen** |
| performic acid in situ, continuous cross-counter-flow cascade | SRC-3 | 1.1 to 1.2 mol of peroxide per C=C, steady cooling | four stirred stages with settlers, stage data only as results | best alternative; needs a stage model |
| peracetic acid in situ | SRC-7 | acetic acid can be recovered | slower, needs a strong acid catalyst that opens rings; its rates were not searched for in depth | rejected |
| preformed peracid | SRC-6 | fast, less water | an inventory of concentrated peracid | rejected on safety |

Reason: it is the one route with open tests that give both rates and product quality.
Reusable operations: the lumped peracid reaction set, the peroxide destruction and the batch recipe
fit other vegetable oils and fatty acid esters after a new fit of the constants.

## D-002 Capacity (2026-12-23)
Decision: 5000 t/a in 7920 h/a (330 days), ASSUMED. No open plant size was read. It is a size one
dedicated batch train reaches; the per-kg inventory hardly depends on it.

## D-003 Dedicated train, batch recipe (2026-12-23)
Decision: a dedicated train (library ADR 0035), no cleaning between batches: 7782.6 kg of product per
batch, one every 12.33 h, 642 a year (`process/recipe.yaml`, `cheme process recipe`). R-101 charges,
heats, doses (6 h), reacts (3 h), cools and settles, and sets the cycle; V-201 and D-301 have slack.
R-101 holds 11.0 m3 in 16 m3, 69 % full. Its jacket and coils (60 m2, U 300 W/(m2 K), ASSUMED)
remove 540 kW on cooling water at a mean 303 K; the peak is 470 kW.
Reason: 6 h is what the cooling allows at this size with some margin. SRC-5 doses over 4 to 6 h.
SRC-1 fitted U of 219 to 283 W/(m2 K) in glass; 300 for steel and coils is an assumption, and at 250
the 450 kW removed would fall short of the peak.
Rejected: dosing in about 1 h as SRC-2 reports, which needs several times the cooling area.
Assumptions: all durations other than dosing, reaction, heating and cooling.

## D-004 Surrogate oil (2026-12-23)
Decision: the oil is an equimolar mixture of triolein and trilinolein, C57H101O6 with 4.5 C=C, counted
per C=C (`process/materials.yaml`). The figures follow from that one formula:

| property | value | arithmetic |
|---|---|---|
| double bonds | 5.10 mol/kg | 1000 / 196.095 |
| iodine value | 129.4 | 253.81 x 100 / 196.095 |
| oxirane oxygen at full epoxidation | 7.54 wt% | 15.999 / 212.094 |

Reason: SRC-1's oil has an iodine value of 129 and SRC-3's of 130.
Assumptions: no saturated chains, linolenic acid, free fatty acids, phosphatides or water (L-1).

## D-005 Reaction conditions and rates (2026-12-24)
Decision: 333 K, 0.218 mol formic acid and 1.388 mol hydrogen peroxide per mol of C=C (the ratios of
SRC-1's test 17), 6 h dosing, 3 h post-reaction. Peroxide enters at 50 wt% and formic acid at 85 wt%,
the grades hydrogen-peroxide-1 and formic-acid-1 sell; SRC-1 used 60 wt% peroxide. Its extra water
dilutes the aqueous phase; the lumped model counts that by concentration only.

Rates: five reactions on concentrations in one liquid. SRC-1 supplies the activation energies, the
equilibrium of performic acid and its decomposition. `scripts/kinetics.py` fits the other three
constants (and one heat transfer coefficient) to SRC-1's tests 01 to 08 and 17, and fails if
`process/reactions.yaml` drifts from the fit by more than 2 %.

| | oxirane oxygen, wt% | iodine value |
|---|---|---|
| test 17 at 4 h, measured | 7.05 | 0.08 |
| test 17 at 4 h, fitted | 6.95 | 1.55 |
| tests 01 to 08, fitted minus measured | -0.12 to +1.11 | -5.5 to +16.1 |

The fit is a lump and not a mechanism: it is about 1.1 points too optimistic on the two low-acid
tests 05 and 07, and its heat transfer coefficient (574 W/(m2 K)) is twice what SRC-1 reports, so it
absorbs error in the heat (D-006). The product quality carries at least half a point of oxirane
oxygen of uncertainty.

The tests hold the constant of performic acid formation only loosely: a third less of it, with the
others refitted, worsens the sum of squares by 1 %. The first version of the fit stopped at such a
point, and where it stopped depended on the processor's rounding (its derivatives were taken over a
step smaller than the integration error). It now takes them over a step far above that error, and
reaches the same constants within 0.1 % from start values up to 30 % apart (in the logarithm).

Peroxide balance, per mol fed: 0.706 goes to epoxidation, 0.017 is lost by performic acid
decomposing to CO2, 0.003 decomposes to oxygen, 0.007 leaves as performic acid and 0.267 is left
over. That is 1.56 mol fed per mol of oxirane in the product. Peroxide decomposition in R-101 is
ASSUMED at 5e-7 1/s at 333 K; ten times as much raises the oxygen of the vent S7 from 2.2 to
22 kg per batch and the iodine value from 2.4 to 2.7, past the specification (D-010).

Conditions tried with the same model: at 323 K, 0.15 mol formic acid and 5 h + 6 h the product
reaches 6.93 wt% at an iodine value of 2.9, the best found; accumulation rises to 0.40. At 1.2 mol
peroxide (323 K, 5 h + 6 h) it is 6.69 wt% and 2.9. 333 K was kept for the smaller accumulation and
the wider temperature difference to cooling water.

## D-006 Heats of reaction (2026-12-23)
Decision: -230 kJ per mol of C=C for performic acid formation plus epoxidation, -90 kJ/mol for ring
opening, both ASSUMED; the performic acid steps from SRC-1; peroxide decomposition from formation
enthalpies (SRC-10).
Reason: SRC-2 gives 55 kcal/mol (230 kJ/mol; the basis of the mol is not stated) and SRC-4, an
abstract, the same number. As an independent check, cyclohexene to its oxide by hydrogen peroxide is
-225 kJ/mol from formation enthalpies. SRC-1 uses -174.7 kJ/mol for the epoxidation step and an
endothermic ring opening: less heat, so not used for cooling or hazards.
Effect: 186 kW year average (Q2), 0.30 kWh per kg of product.

## D-007 Settling, wash and drying (2026-12-24)
Decision: specified splits, all ASSUMED: 5 % of the water and peroxide and 8 % of the acids stay in
the oil after settling and 0.1 % of the oil leaves with the acid water; one wash with 0.25 kg water
per kg of oil and a small caustic excess, 3 % of it staying in the oil and 0.3 % of the oil lost;
drying at 383 K and 10 kPa(a) to 0.02 wt% water. 1.007 kg/h of NaOH meets 0.0225 kmol/h of formic
acid, 12 % excess; performic acid is not neutralised in the model.
Reason: SRC-5 and SRC-6 describe this order of steps and both warn of difficult separations (SRC-5
names a centrifuge). No liquid-liquid data were read. Oil lost in all: 0.4 %.

## D-008 Spent acid water and effluent treatment (2026-12-24)
Decision: no recovery. The acid water (238 kg/h: 14.8 wt% hydrogen peroxide, 5.0 wt% formic acid,
0.7 wt% performic acid), the wash water and the condensate go to T-401, where caustic soda
neutralises the acid (99.9 %) and destroys the bulk of the peroxide (99 %, ASSUMED) and the performic
acid. The effluent S26 (401 kg/h) holds 4.7 wt% sodium formate, 0.6 wt% dispersed oil, 0.09 wt%
peroxide and 0.036 wt% NaOH. The oxygen, 17.3 kg/h, and 1.3 kg/h of CO2 go to air.

**S26 must not go to a biological plant as it is.** It still carries about 920 mg/kg of hydrogen
peroxide, 0.37 kg/h or 2.9 t/a, and peroxide is a biocide: it must be gone before biological
treatment. The battery limit is therefore drawn between the two:

| step | where | in this design |
|---|---|---|
| neutralisation, bulk destruction of the peroxide (99 %) | T-401, inside | in the balance (S20 to S26) |
| peroxide polishing of S26, and a trim of its alkaline pH | downstream, by the receiving site | **required, not modelled**: a condition of accepting S26 |
| biological treatment | downstream, after the polishing | the LCI's link for S26 (D-012) |

S26 goes forward only once its peroxide, measured, is below the limit the receiving plant sets (an open
input: none was read, so none is stated). Method and size are the receiving site's: a catalyst or an
enzyme, giving at most 0.17 kg/h more oxygen, or a reducing agent. As an indication, sodium sulfite at
the stoichiometric 3.71 kg per kg of peroxide is 1.37 kg/h, 2.2 g per kg of product.
Reason: formic acid boils too close to water for a cheap recovery (SRC-7). The 99 % is an assumption
without a rate behind it; a second, higher conversion in T-401 would make the peroxide vanish on paper
only, so the residue is carried to the boundary and stated.
Rejected: reusing the acid water in the next batch. It would save up to a quarter of the peroxide, as
SRC-3's counter-flow does, but it brings back water and metals. It is the first improvement to
study.
Assumptions: caustic alone destroys 99 % of the peroxide in the residence time; a catalyst may be
needed. If it destroys less, the load on the polishing grows in proportion.

## D-009 Duties and utilities (2026-12-24)
Decision: R-101's and T-401's duties and the heat-up and cool-down are the models' (Q1, Q2, Q3, Q8,
written by `cheme process propagate`). Q4 to Q7 are hand arithmetic, written in each stream's
`source`; the powers are ASSUMED. Steam 44 kW, cooling water 265 kW, electricity 24 kW, year
averages. Agitator heat is not added to the cooling duty (16.5 kW, 4 % of the peak).
Not done: heat recovery from the dried oil (25 kW) to the washed oil, which would halve the steam.
E-302 is tight: water at 10 kPa(a) condenses at 319 K, against cooling water at 298 to 308 K.

## D-010 Product specification (2026-12-24)
Decision: oxirane oxygen at least 6.5 wt% and iodine value at most 2.5, the top quality class SRC-3
defines; SRC-1 names 6.5 wt% as the industrial target. The model gives:

| property | value | arithmetic on S19 |
|---|---|---|
| oxirane oxygen | 6.60 wt% | 0.8750 x 15.999 / 212.094 |
| iodine value | 2.4 | 0.01869 x 253.81 x 100 / 196.095 |
| C=C converted | 97.9 % | 1 - UOIL / (UOIL + EOIL + HYFO), in mol |
| oxirane rings opened | 8.9 % of all C=C | HYFO / (UOIL + EOIL + HYFO) |

Both margins, 0.1 each, are smaller than the error of the fit (D-005): the model says the
specification can be met at these conditions, not that it is met with any reserve.

**The modelled product does not meet 21 CFR 172.723** (at least 7.0 wt%), so no food-contact use is
claimed. SRC-1 measured 7.05 wt% in the laboratory, so the route can reach it; this model cannot show
it at any condition tried (D-005).

## D-011 Hazards and thermal screening (2026-12-24)
`cheme process reactor-hazards`, every reaction counted, including the decomposition of all the
peroxide:

| quantity | value |
|---|---|
| adiabatic temperature rise | 397 K |
| largest accumulation of the dosed peroxide | 32 % (end of dosing) |
| MTSR | 439 K, 5.1 h into the dosing |
| MTT | 373 K, the boiling point of water, ASSUMED |
| reaction gas released at the MTSR | 23,780 m3/h at 439 K, 48 times the assumed vent of 500 m3/h |
| reaction gas in normal operation (CO2, O2) | at most 4.5 m3/h at 333 K, at the end of dosing |

Normal dry vent flow of R-101, at 333 K and 101.3 kPa(a). The first row is calculated by
`cheme process recipe`, the sweep is ASSUMED (D-012) and added by hand; the flowsheet's vent S7 holds
the reaction gas only:

| part | flow |
|---|---|
| gas generated by the reactions, peak | 4.5 m3/h |
| nitrogen sweep, 10 Nm3/h x 333.15 / 273.15 | 12.2 m3/h |
| **combined, dry, peak** | **16.7 m3/h**, 3 % of the assumed vent of 500 m3/h |

Not in the 16.7 m3/h:
- the initial inerting purge, 48 Nm3 per batch (3 volumes of the 16 m3 vessel). It is over before the
  charge, so it does not coincide with the reaction gas; its rate is not set and must be checked
  against the vent when it is;
- the water, formic acid and performic acid vapour the gas carries at 333 K. It is not estimated, so
  the wet flow to the scrubbed stack is higher than 16.7 m3/h.

**Finding, open:** a cooling failure during the dosing takes the batch past the boiling point of
its water. The screening does not model evaporation; by hand, 66 K of overshoot at 28 MJ/K would boil
off some 0.8 t of water. The warnings `cheme.reactor-hazard-mtsr` and
`cheme.reactor-hazard-vent` are kept.

Sensitivity (scratch copies; k is the three fitted constants together):

| case | accumulation | MTSR, K | gas release / vent |
|---|---|---|---|
| base | 0.32 | 439 | 48 |
| k/2 | 0.37 | 470 | 394 |
| k/4 | 0.46 | 512 | 4260 |
| dosing over 12 h | 0.30 | 416 | 6.8 |
| peroxide decomposition x 10 | 0.31 | 439 | 52 |

Slower chemistry is the more dangerous case, and the fit may be too fast (D-005). Longer dosing helps
but does not bring the MTSR below the MTT.

No TD24 of this mixture was found and none is estimated. **A published TD24 of a neighbouring system
(oleic acid and acetic acid, SRC-9, abstract) is about 293 K, below this reactor's temperature.** It
does not transfer directly, but it means decomposition cannot be ruled out at 333 K. SRC-1 lost two of
its tests to runaways above 423 K.

Required before any use of this design:
1. reaction calorimetry at the plant's ratios (heat, accumulation), and DSC and ARC of the final mixture
   and of the acid water (TD24), with metal contamination;
2. a dosing interlock on temperature, cooling flow, agitator, sweep and the peroxide dosed, so that
   dosing stops when the reaction does not follow it;
3. an emergency relief sized for two-phase flow on those data. The vent above is for normal
   operation only.

Other hazards:
- **Peroxide and performic acid** decompose with iron, copper, alkali or dirt, giving heat and oxygen.
  Passivated steel, clean dosing lines, no trapped liquid between valves. Performic acid is never
  isolated.
- **Oxygen-rich head spaces.** The vent of T-401 is 93 wt% oxygen, dry. It is diluted with air and
  never joined to a vent with organics. R-101 is swept with nitrogen, since its oil is combustible.
- **T-401.** The acid water's peroxide carries about 425 kJ/kg, an adiabatic rise near 106 K, and one
  batch holds about 6.4 kmol of oxygen. It is fed slowly into caustic, never the reverse.
- **Caustic in R-101** would decompose the peroxide: the wash is a separate vessel and has no line back.
- **D-301** heats oil with traces of peroxide (0.009 wt%) to 383 K: the peroxide after washing is to be
  checked before heating.
- Formic acid and caustic soda are corrosive and burn skin.

## D-012 Life cycle inventory (2026-12-24)
Decision: a gate-to-gate foreground per kg of product (`lca/`). Links: oil to the shared open entry
`soybean-oil-refined`; peroxide, formic acid, caustic soda and nitrogen to hydrogen-peroxide-1,
formic-acid-1, chlor-alkali-1 and asu-1; steam as heat. Every solution is fed at its producer's
strength, so a kg here is a kg there and no `content` or scaling is needed. Process water,
electricity and cooling water keep the library's defaults or are gaps.
The effluent S26 is linked to the library's wastewater service (utility-wwtp, activated sludge), which
stands for the biological step only, after the required peroxide polishing (D-008). The polishing lies
outside the boundary and that service does not contain it: it is a declared cut-off
(`peroxide-polishing` in `lca/lca.yaml`), sized as sodium sulfite at 0.13 % of the input mass. The
service's influent is municipal; S26's organic load is far above it, so the link is a lower bound.
**The oil's burden excludes land-use change**: a lower bound, 2 to 4 kg CO2e per kg of oil more with
it, at a mass allocation of 20.6 % to the oil. That omission can outweigh everything this plant adds.
CO2 from performic acid (6.9 g/kg) is fossil, since formic-acid-1 starts from fossil carbon.
Nitrogen is 185 kg per batch, ASSUMED: 148 Nm3, of which 48 Nm3 purge R-101 before the charge and
100 Nm3 sweep it (10 Nm3/h over 10 h; vent flow in D-011). Filter aid, cleaning and packaging
are not counted.
No market is added: no entry of the library consumes ESBO yet.
Benchmarks: peroxide and formic acid per kg of oil against SRC-3's examples
(`benchmarks/biodiesel.yaml`). Both lie above the reference.

## D-013 Family and inventory classification (2027-01-02)

Use the `biodiesel` family for chemically modified oils and fats and ISIC 2029 for the
dataset. Epoxidation modifies a mixture of triglycerides (D-005). The resulting oil
remains a mixture, so the former basic chemicals family (20.14) and dataset class
(2011) were a poor fit. Commission Regulation (EU) 2016/1872, Annex, places chemically
modified vegetable oils under PRODCOM 20.59.20.00. This supports NACE Rev. 2 20.59
irrespective of the oil's use as a plasticizer. We use the corresponding ISIC Rev.4
2029 (ADR 0084, sources in `taxonomy/families.yaml`).

## Model gaps and limits

- **L-1** Saturated chains, linolenic acid, free fatty acids and minor lipids are not carried.
- **L-2** One liquid phase, no mass transfer, no property package. The reacting two-phase system was
  not simulated, and no simulator result is claimed.
- **L-3** Ring opening has one product, a hydroxy formate; diols, dimers and their viscosity are left out.
- **L-4** Settling, washing and drying are assumed splits (D-007).
- **L-5** Heats rest partly on abstracts (D-006); evaporation in a runaway is not modelled (D-011).
- **L-6** Losses in the filter, filter aid, heat losses and vapour in the vents are not counted.

## Open inputs

Calorimetry and TD24 (D-011); liquid-liquid data and settling tests (D-007); a two-phase kinetic model
with free fatty acids (L-1, L-2); recycle of the acid water, the rate of peroxide destruction in T-401
and the receiving plant's peroxide limit (D-008); the confirmed citation and full
text of SRC-4 (D-006).
