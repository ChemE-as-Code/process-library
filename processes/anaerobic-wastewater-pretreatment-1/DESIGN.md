# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

High-rate anaerobic pretreatment of a concentrated, mainly soluble industrial wastewater, a Tier 2
concept entry of the process library (process-library#1463): design basis, a flowsheet solved by
core with closed mass, element and COD balances, a balance script for what core cannot model, and
an Atlas LCI dataset written from the flowsheet. Out of scope at this stage: P&IDs, layout, HAZOP,
cost, datasheets.

## Source register

Facts are restated in our own words; nothing is copied. All were read on 2026-12-25, in full text
for the passage named unless the row says otherwise. No licensed database and no encyclopedia
article was used.

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Enitan, A. M., Adeyemo, J., Kumari, S. K., Swalaha, F. M., Bux, F. (2015) Characterization of Brewery Wastewater Composition. Int. J. Environ. Ecol. Eng. 9(9), https://zenodo.org/records/1108358 | Table I: means of 14 samples, COD 5340.97 total and 3902.28 soluble, protein 273.47, ammonia N 8.62, orthophosphate 23.71 mg/l, 27.9 C, pH 6.0, alkalinity 500 to 10 000 (mean 2450, standard deviation 3034) mg CaCO3/l; Table II: 79 % COD removal of the brewery's full-scale UASB reactor | influent, removal |
| SRC-2 | Brinkmann, T. et al. (2016) BAT Reference Document for Common Waste Water and Waste Gas Treatment/Management Systems in the Chemical Sector (CWW BREF), EUR 28112 EN, doi 10.2791/37535, read in an archived copy | section 3.3.2.3.5.2, Table 3.107: UASB influent 5 to 15 g COD/l, 4 to 12 h, 4 to 12 kg COD/(m3 d), 75 to 85 % removal; Table 3.109: 20 to 40 C, pH 6.5 to 7.5; the process variants | operating window, COD removal KPI, variants |
| SRC-3 | van Lier, J. B. (2012) Anaerobic treatment: introduction and UASB design basis, lecture CT4485, TU Delft OpenCourseWare, https://ocw.tudelft.nl/wp-content/uploads/8._Anaerobic_Treatment_Intro_UASB_design_base.pdf | slides 6 and 9: 100 kg COD to about 5 kg of sludge; slide 14: a brewery with 2720 to 5780 m3/d, 17 t COD/d, 0.6 t dry matter/d of sludge; slide 23: 35 to 40 kg VSS/m3 in the reactor; slides 24, 25: 15 to 20 kg COD/(m3 d) for soluble wastewater at 35 C; slide 30: gas 2 to 3 m3/(m2 h) | scale, sludge, loading limits |
| SRC-4 | US EPA, AP-42 section 1.4 (1998), section 13.5 (2018) | Table 1.4-1: small uncontrolled boilers, 100 lb NOx and 84 lb CO per 10^6 scf at 1020 Btu/scf; section 13.5: 98 % destruction, Tables 13.5-1 and 13.5-2: 0.068 lb NOx and 0.31 lb CO per 10^6 Btu | boiler and flare emissions |
| SRC-5 | IPCC (2006) Guidelines for National Greenhouse Gas Inventories | Vol. 5 ch. 4 p. 4.4: leakage of digesters 0 to 10 %, 5 % by default; Vol. 2 ch. 2 Table 2.3: biogas 0.1 kg N2O/TJ (0.03 to 0.3) | leakage, N2O |
| SRC-6 | Sander, R. (2015) Compilation of Henry's law constants (version 4.0) for water as solvent, Atmos. Chem. Phys. 15, 4399, doi 10.5194/acp-15-4399-2015 | rounded constants and temperature coefficients of CH4, CO2, H2S | dissolved gases |
| SRC-7 | USGS, PHREEQC database phreeqc.dat | first dissociation of CO2 and H2S at 35 C | pH, dissolved sulfide |
| SRC-8 | Joshi, A. (2019) Performance Evaluation of Up-flow Anaerobic Sludge Blanket Reactor and Aerobic Digestor of Raj Brewery, Bhairahawa, Nepal, thesis, Pulchowk Campus, https://elibrary.tucl.edu.np/items/c82525e8-4439-4a22-8340-3461efb0fdf3 | **abstract only**: 0.14 to 0.16 m3 CH4 per kg COD removed, 48 h, influent 165 to 3950 mg COD/l | methane yield KPI |
| SRC-9 | Review of UASB treatment of brewery and dairy wastewater, Energies 17 (2024) 1504 | upflow velocity 0.5 to 1 m/h; brewery alkalinity 0.27 to 2.45 g CaCO3/l; a share of the methane can leave dissolved | velocity, alkalinity |
| SRC-10 | IPCC (2019) Refinement to the 2006 Guidelines, Vol. 5 ch. 6 | methane potential 0.25 kg CH4 per kg COD; N2O of anaerobic reactors not significant | upper limit, no reactor N2O |

## D-001 Route, scope and boundary (2026-12-25)
Decision: a mesophilic UASB reactor with granular sludge, after equalisation, preacidification,
pH control and heating, with biogas desulfurisation, a biogas boiler for the plant's own heat and
a flare. The effluent goes to aerobic polishing outside the boundary.
Why: UASB is an established high-rate reactor for soluble wastewater of this strength, with an
open full-scale result for the same wastewater (SRC-1) and an open operating window (SRC-2).
Variants, named but not designed: anaerobic contact process, anaerobic filter, fluidised bed
(SRC-2), expanded granular sludge bed and internal circulation reactors (higher loading, smaller
footprint, taller), and anaerobic membrane reactors.
Inside: influent pumps, equalisation, dosing, heating, reactors, gas line, boiler, flare. Outside:
screening, odour control, aerobic polishing, sludge treatment.
Overlap checked, no duplicate: `biogas-1` digests slurry and solid waste in stirred tanks for
51 days to sell biomethane; `wwtp-adm1` is a simulation example of a sewage-sludge digester,
without an inventory; `utility-wwtp`, `wwtp-mle` and `wwtp-a2o` are aerobic plants for weak
wastewater; `cyanocobalamin-1` counts an anaerobic step inside its own screening of an effluent
treatment and offers no service. None is a high-rate pretreatment service.

## D-002 Influent, flow and components (2026-12-25)
Decision: the means of SRC-1 at 125 m3/h (3000 m3/d, ASSUMED, inside the brewery range of SRC-3).
Every kg of COD belongs to a named component, whose COD is that of oxidation to CO2, water,
ammonia and, for sulfide, sulfate:

| component | stands for | kg COD/kg | g/m3 | g COD/m3 |
|---|---|---|---|---|
| SUB, C6H12O6 | soluble organics other than protein | 1.0657 | 3298.8 | 3515.5 |
| PROT, C5H7NO2 | protein, taken as soluble | 1.4144 | 273.5 | 386.8 |
| XS, C6H10O5 | particulate organics | 1.1841 | 1215.0 | 1438.7 |

Their sum is the measured 5341 g/m3. Formed in the plant: acetic acid 1.0657, sodium acetate
0.7801, biomass C5H7NO2 1.4144, methane 3.989, H2S 1.878 kg COD/kg.
Assumes: orthophosphate read as PO4 (SRC-1 does not say); 1000 kg/m3 (the library's convention);
the average influent, no daily or weekly profile; organics fully biogenic.
Limit: the sample means need not belong to one moment, and a real effluent contains ethanol,
sugars, fatty acids and polymers with other COD-to-carbon ratios, which move the biogas's CO2.

## D-003 Equalisation, preacidification, temperature (2026-12-25)
Decision: 6 h of equalisation (750 m3), in which 40 % of SUB ferments to acetic acid; the reactor
at 35 C. Both the time and the share are ASSUMED; 35 C is inside SRC-2's range. Preacidification
shifts no COD and changes the methane very little, but its acid sets part of the caustic dose.
Gas from the tank (CO2, traces of H2S and fatty acids) is not carried: the tank is covered and its
ventilation is outside the balance.

## D-004 Reactor: removal, yield and size (2026-12-25)
Decision: 79 % removal of total COD, the measured value of SRC-1. Biomass is 5 kg VSS per 100 kg
COD fed (SRC-3); 100 g VSS/m3 washes out with the effluent (ASSUMED) and counts as effluent COD;
the rest leaves as excess sludge at 40 g VSS/kg. Acetate converts to 95 % (ASSUMED); one conversion,
76.9 %, common to SUB, XS and PROT, then gives the removal. Core has no anaerobic digestion model
(L-1), so these are fitted conversions, not kinetics.

COD balance, kg/h: fed 667.6 = effluent 140.2 + sludge 29.5 + methane in the biogas 485.4 +
dissolved methane 8.4 + sulfide 4.2.

| check | design | limit or range |
|---|---|---|
| methane formed per kg COD removed | 0.2347 kg | at most 0.25 kg (SRC-10, stoichiometry) |
| methane in the biogas per kg COD removed | 0.322 Nm3 | at most 0.35 Nm3 |
| hydraulic retention time | 12 h | 4 to 12 h (SRC-2) |
| organic loading | 10.7 kg COD/(m3 d) | 4 to 12 (SRC-2); up to 15 to 20 (SRC-3) |
| upflow velocity | 0.58 m/h | 0.5 to 1 m/h (SRC-9) |
| gas loading of the reactor area | 1.48 m3/(m2 h) | below 2 to 3 (SRC-3) |
| COD removal | 79 % | 75 to 85 % (SRC-2) |

Two reactors of 750 m3, 7 m deep (ASSUMED): 1500 m3 = 125 m3/h x 12 h, 214 m2.

**The methane yield is an upper value.** The balance gives methane all COD that is removed and not
found elsewhere. The one full-scale brewery UASB plant with an open figure reports 0.14 to
0.16 m3/kg (SRC-8), about half. That plant was more dilute and lightly loaded, and only its
abstract was read, so the gap is not explained here: unmeasured leaks, dissolved methane,
solids retained as sludge and measurement error are candidates. At half the yield the methane
leaving by leakage would halve too, but heat would run short (D-009).

## D-005 pH, alkalinity and nitrogen (2026-12-25)
Decision: pH 6.8 in the reactor (ASSUMED, inside SRC-2's 6.5 to 7.5), held by 50 wt% caustic soda.
At 35 C and the CO2 pressure of its own biogas this needs 28.2 mol/m3 of bicarbonate. It comes from
the influent's alkalinity, the ammonium formed, the sulfate reduced and the caustic soda. The
influent's alkalinity is taken at 500 g CaCO3/m3, the lowest value SRC-1 measured, because the
mean of 2450 has a larger standard deviation than itself. This makes the dose an upper estimate:

| influent alkalinity, g CaCO3/m3 | 500 (design) | 1000 | 1400 | 1700 | 2450 (mean) |
|---|---|---|---|---|---|
| NaOH at pH 6.8, kg/m3 | 0.71 | 0.43 | 0.19 | 0.01 | 0 |

At the design alkalinity the dose is 0.24 kg/m3 at pH 6.5 and 1.09 at pH 7.0. From about pH 6.9
the dose exceeds the acetic acid available to neutralise (all of it except what the sulfate
reduction uses); the balance turns the excess, 0.24 of the 1.09 kg/m3 at pH 7.0, into bicarbonate
with the reactor's CO2. The design case has no excess, so the flowsheet does not carry this
reaction. `scripts/balance.py` stops on a negative component flow; it finds no valid solution at
pH 7.2 and 7.5, so no dose is stated above pH 7.0. Effluent recycle, which saves alkali, is not
designed.
Nitrogen: the biomass needs more than the influent's ammonium and protein give; 18 g urea/m3
leaves 10 g N/m3 (ASSUMED). Phosphorus is in excess. Trace elements are not quantified. The urea's
carbon is counted as fossil CO2.

## D-006 Sulfur and gas-liquid equilibrium (2026-12-25)
Decision: SRC-1 gives no sulfate; 50 g SO4/m3 is ASSUMED, all reduced to sulfide. CH4, CO2 and H2S
split between biogas (103 kPa(a), saturated with water) and liquid by Henry's law (SRC-6), with the
first dissociations of CO2 and H2S (SRC-7, zero ionic strength). Result: dry biogas with 62.9 % CH4,
36.9 % CO2 and 0.21 % H2S (2100 ppmv).
Assumes: no iron or other metals bind sulfide. More sulfate raises H2S in proportion, takes COD
from the methane and, at high levels, inhibits the sludge; the design holds for low sulfate only.

## D-007 Methane losses (2026-12-25)
Decision: every loss is its own exchange, biogenic.

| loss | g CH4 per m3 | basis |
|---|---|---|
| leakage of raw biogas | 48.7 | 5 % (SRC-5 default); 0 to 97 over its range of 0 to 10 % |
| dissolved, released downstream | 16.8 | 1.5 times the Henry equilibrium, ASSUMED; 11 at equilibrium, 33 at three times |
| boiler slip | 6.7 | 1 %, ASSUMED |
| flare slip | 5.1 | 2 % (SRC-4) |
| total | 77.2 | 7.8 % of the methane formed |

The leakage default is for digesters of solid waste: no measurement of a UASB plant was read.
All dissolved methane is counted as released, though the polishing plant's biomass would oxidise a
part, because `utility-wwtp`'s dataset counts none of it. Nothing recovers it here (a degasser or
stripper would).

## D-008 Gas cleaning, boiler, flare, hazards (2026-12-25)
Decision: leakage is taken before the desulfurisation. An iron hydroxide bed takes 99 % of the H2S
and is changed when half its iron is used (both ASSUMED): 2.8 kg/h as a year average, spent bed to
hazardous-waste landfill (ASSUMED; air regeneration is the usual alternative). The boiler burns
99 % of its methane (ASSUMED) at 15 % excess air, flue gas at 150 C; the enclosed flare 98 % (SRC-4)
at 50 % excess air. SO2 follows from the remaining sulfur. NOx and CO use natural-gas factors as a
proxy for biogas, N2O the IPCC biogas factor for boiler and flare (SRC-4, SRC-5).
The flare burns 26 % of the raw biogas all year. This is a consequence of exporting nothing, not
a recommendation: engine power, steam for the brewery or upgrading would use it and would need an
allocation (D-010).
Hazards for the record, no review yet: hydrogen sulfide (about 2100 ppmv in the raw biogas,
acutely toxic), flammable biogas and air ingress, vacuum and overpressure of the gas space,
confined tanks, caustic soda, and a spent iron sulfide bed that can self-heat in air. The flare
must take the whole biogas flow when the boiler stops.

## D-009 Heat, power and pressures (2026-12-25)
Decision: biogas heats the plant, counted once as the boiler's share of the clean biogas.

| heat, kW | |
|---|---|
| feed from 27.9 to 35 C (126 t/h) | 1032 |
| walls (0.35 W/(m2 K), 10 C outside, ASSUMED) | 12.5 |
| water evaporated into the biogas | 8.4 |
| to the feed heater | 1053 |
| boiler, with 2 % circuit loss (ASSUMED) | 1074 |

The boiler takes 72 % of the clean biogas, 69 % of the raw. Two limits follow. The heat needs
0.23 Nm3 of methane in the raw biogas per kg COD removed; at SRC-8's yield the plant would have to
buy fuel. And below an influent of about 25.5 C the biogas is short at the design yield. An
effluent-to-feed exchanger would remove both limits; it is left out because its fouling and
approach have no source here, and it is the first improvement to study. A start-up fuel is not
designed.
Power, 21.6 kW: influent pumps 4.5 (8 m), feed pumps 7.9 (14 m), both at 60 %; mixers 3.8 (5 W/m3);
biogas blower 1.3 (8 kPa at 50 %); boiler fan, hot-water and dosing pumps, instruments 4.0. Heads,
efficiencies and stream pressures are ASSUMED. Power is bought.

## D-010 Inventory and links (2026-12-25)
Decision: the reference flow is the wastewater treated, `product:high-cod-wastewater`, 1000 kg
= 1 m3, following `utility-wwtp`: the influent's constituents are free inputs. A new registry slug
is used because about 90 plants link their `wastewater` to `utility-wwtp`; a second producer
would make that link ambiguous, and this plant does not replace it.
One output, so no allocation and no credit: the biogas is used on site or flared.

| exchange | link |
|---|---|
| caustic soda, as NaOH | chlor-alkali-1 at 50 wt% (ADR 0043) |
| urea | urea-1 |
| electricity | grid electricity |
| effluent, its water | `utility-wwtp`, a treatment |
| spent bed | hazardous-waste landfill |
| iron hydroxide | **gap**: no producer and no background entry; 23 g/m3 |
| excess sludge | cut-off, no burden and no credit: digestion, incineration with energy recovery, or sale as seed (ASSUMED) |

Limit: `utility-wwtp` treats 0.38 kg COD/m3, this effluent carries 1.12. The link counts kilograms
of water, so it understates the polishing about 2.9-fold in COD (aeration, sludge). Its CO2 is
counted as fossil there, though this effluent's carbon is biogenic. Neither is corrected.
Per kg of COD removed: divide by 4.219.

## Core limits

- **L-1** Core has no anaerobic digestion model, no acid-base or gas-liquid equilibrium for this
  liquid, and no COD balance. Workaround: scripts/balance.py calculates them; the flowsheet
  carries fitted conversions and splits, which core solves and balances by mass and element.
- **L-2** Core's study LCI (`cheme assess lca`) takes a product of the flowsheet as its functional
  unit; the wastewater treated is a feed (as `utility-wwtp` L-1). Workaround:
  scripts/write_dataset.py; there is no `lca/lca.yaml`, so `cheme assess lca --check` does not
  apply to this folder. `scripts/write_dataset.py --check` takes its place.

## Not known, to resolve before a next stage

- A full-scale methane balance: yield, leakage and dissolved methane of a UASB plant on this type
  of wastewater, read in full text.
- The influent's alkalinity, sulfate, trace elements, solids and daily profile.
- Whether effluent heat recovery and effluent recycle remove the bought alkali and the flaring.
- The effluent's polishing at its real strength, and the sludge's route.
- Supplier data for the iron hydroxide (capacity, binder, regeneration) and an inventory for it.
