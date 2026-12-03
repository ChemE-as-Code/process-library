# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
CO2 capture with 30 wt% aqueous MEA from natural-gas combined-cycle flue gas, issue
ChemE-as-Code/process-library#638, a continuous Tier 2 entry of the library. Concept stage: design
basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary gate-to-gate LCI.
Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets, column sizing.

Starting point (2026-12-03): library `main` at 31ba5464 with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md`, the hand-written Tier 1 dataset
`lca/datasets/co2-conditioning-ammonia-stripper-vent.yaml`: compression and TEG drying of an
ammonia plant's CO2 stripper vent after NETL 2023, the coverage variant `high-purity`). This
change keeps the entry's id, coverage rank (39), family and the product's registry grade, adds the
variant `amine-post-combustion` as the folder's engineering project, and **keeps the high-purity
dataset beside it** (D-001). Templates: `propylene-oxide-1` (upgrade in place, balance-output
script), `ammonium-nitrate-1` (a Tier 1 dataset kept beside the generated one),
`direct-air-capture-1` (capture plant, the air's components passed through free),
`power-generation-1` (the flue gas). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. The TCM papers (SRC-2 to SRC-5) are CC BY-NC-ND 4.0: only single numbers are used,
as facts with their location, no table, figure or text.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Schmitt, T. et al. (2022) Cost and Performance Baseline for Fossil Energy Plants Volume 1, Revision 4a, NETL, DOE/NETL-2023/4320, through power-generation-1 | Case B31A Exhibit 5-8 stream 4 (stack gas: 3,927,398 kg/h, 83 degC, 14.8 psia; N2 0.7428, O2 0.1200, Ar 0.0089, CO2 0.0408, H2O 0.0875); the 85 % capacity factor | read by power-generation-1 (its DESIGN.md SRC-1); its S4 taken over | D-002, the flue gas |
| SRC-2 | Faramarzi, L. et al. (2017) Results from MEA testing at the CO2 Technology Centre Mongstad: Verification of baseline results in 2015. Energy Procedia 114, 1128-1145, doi:10.1016/j.egypro.2017.03.1271 (reprint: gassnova.no TCM collection 03) | Table 7 (baseline: 24 m packing, 59,000 Sm3/h flue gas, lean amine 57,000 kg/h, loadings 0.20 / 0.48, stripper bottom 121.0 degC, capture 83.4 %, SRD 3.62 MJ/kg CO2); Table 5 (SRD 3.61-3.66 GJ/t over the test periods); Table 12 (CHP flue gas 3.7 vol% CO2 dry, 29.8 degC; MEA 30 wt% incl. CO2; lean amine 57,434 kg/h at 37.0 degC; stripper overhead 0.91 barg, sump 121.0 degC; reboiler steam 2.04 barg; product CO2 3,325 kg/h); Tables 10, 11 (depleted gas after the water wash: NH3 13 mg/Sm3 dry and 720 g/h, MEA 0.0059 mg/Sm3 dry; product CO2: NH3 24.9 g/h); section 5.1 (product O2 5-12 ppmv, N2 about 180 ppmv); section 5.2 (Sm3 at 15 degC, 101.3 kPa) | read (PDF text, 2026-12-03); CC BY-NC-ND 4.0, numbers only | D-003, D-005, D-006 |
| SRC-3 | Morken, A.K. et al. (2017) Degradation and emission results of amine plant operations from MEA testing at the CO2 Technology Centre Mongstad. Energy Procedia 114, 1245-1262, doi:10.1016/j.egypro.2017.03.1379 | section 4.5 (MEA balance over the campaign's 4941 t of CO2: 1.5 kg/t from the MEA inventory, 1.6 kg/t from the nitrogen balance, concluded "1.6 ± 0.1 kg/ton CO2 captured"; ammonia emission about 67 % and identified degradation products about 16 % of the loss); sections 4.1, 4.2 (HEGly and HEPO dominant; formate up to 3000 mg/L); Table 8 (absorber emissions in normal operation NH3 12.3-21.4 ppmv, MEA 0.004-0.010 ppmv); section 5.1 (NH3 permit 100 ppmv) | read (PDF text, 2026-12-03); CC BY-NC-ND 4.0, numbers only | D-006 |
| SRC-4 | Flø, N.E. et al. (2017) Results from MEA degradation and reclaiming processes at the CO2 Technology Centre Mongstad. Energy Procedia 114, 1307-1324, doi:10.1016/j.egypro.2017.03.1899 | section 2 (thermal, semi-continuous reclaimer at stripper pressure); section 2.1 (4941 t CO2 captured; MEA 30 ± 2 wt%); section 4.3 (227 L of 50 % NaOH, 4299 mol Na+); section 4.4 (about 6 m3 of waste, about 1.3 kg/t CO2 over the campaign, including dilution water); section 5 (0.11 kg MEA/t to the waste); Table 4 (93 % of the degradation products removed); section 1.2 (IEA reference: 3.2 kg waste/t for coal, 0.1-14.9 kg/t) | read (PDF text, 2026-12-03); CC BY-NC-ND 4.0, numbers only | D-006, benchmarks note |
| SRC-5 | Gjernes, E. et al. (2017) Results from 30 wt% MEA performance testing at the CO2 Technology Centre Mongstad. Energy Procedia 114, 1146-1157, doi:10.1016/j.egypro.2017.03.1276 | Table 1 caption (stripper bottom about 0.95 barg); Tables 4 and 5 (SRD 3.9-4.2 MJ/kg without and 3.6-3.9 with anti-foam at 83.5-87.5 % capture); Table 6 (2014 baseline SRD 4.1 at 90 % capture) | read (PDF text decoded from a shifted font encoding, 2026-12-03; the decoded table values were checked for consistency, not against the typeset page); CC BY-NC-ND 4.0, numbers only | D-005 (stripper pressure; sensitivity) |
| SRC-6 | NETL (2013) Cost and Performance Baseline for Fossil Energy Plants Volume 1, Revision 2a, DOE/NETL-2010/1397, Case 14 (NGCC with Fluor Econamine FG Plus) | section 5.1.5 (six-stage centrifugal CO2 compressor to 15.3 MPa); Exhibit 5-17 (CO2 product 182,203 kg/h at 15.27 MPa; reboiler steam 322,243 kg/h at 0.51 MPa); Exhibit 5-18 (CO2 compression 15,200 kWe, amine auxiliaries 9,600 kWe) | read (PDF text, 2026-12-03); US government work | D-007, benchmark notes |
| SRC-7 | DECARBit / CESAR (2011) European best practice guidelines for assessment of CO2 capture technologies (EBTF), D 1.4.3, https://www.sintef.no/globalassets/project/decarbit/d-1-4-3_euro_bp_guid_for_ass_co2_cap_tech_280211.pdf | section 5.3 (NGCC with 30 wt% MEA: regeneration 3.95 GJ/t, removal 90.46 %, stripper 1.8 bar, reboiler steam 4.0 bar, absorber inlet 1.06 bar, lean / rich loading 0.2573 / 0.4655); section 2.10 (CO2 to 110 bar; 0.34 MJ/kg compression guideline) | read (PDF text, 2026-12-03); EU-funded project deliverable, numbers only | D-004, D-005, benchmark notes |
| SRC-8 | IPCC (2005) Special Report on Carbon Dioxide Capture and Storage, Chapter 3, https://www.ipcc.ch/site/assets/uploads/2018/03/srccs_chapter3-1.pdf | section 3.3.2.1 (solvent 0.2-1.6 kg/t; NaOH 0.03-0.13 kg/t; activated carbon 0.03-0.06 kg/t); 3.3.2.2 (MEA around 1.6 kg/t); 3.3.2.3 (regeneration heat 2.7-3.3 GJ/t for the leading processes; NGCC capture electricity 0.21-0.33 GJ/t; compression to 110 bar about 0.4 GJ/t); Figure 3.6 note c (MEA 3.7, KS-1 2.7 MJ/kg at natural-gas plants) | read (PDF text, 2026-12-03); numbers only | benchmarks, D-010 |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT); CoolProp 8.0.0 (MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid heat capacities at 320 K; formation enthalpies (MEA liquid -507.5 kJ/mol WebBook, formic acid liquid -425.0 CRC, NH3 gas -45.558 ATcT); water's vapour pressure (IAPWS-95) and heats of vaporization; MEA's flash point 358.15 K, flammability limits 3.0 / 23.5 vol%, autoignition 683.15 K, vapour pressure 57 Pa at 25 degC; CO2 enthalpy and entropy (Span-Wagner) | open-source packages queried 2026-12-03; single values with the package named (library ADR 0037); the underlying works were not read | materials, reactions, scripts/balance.py, D-008, D-009 |
| SRC-10 | Hughes, S., Zoelle, A. (2023) Cost of Capturing CO2 from Industrial Sources, NETL, DOE/NETL-2023/3907 | Exhibit 5-7: TEG make-up 312 gal/d for 55.5 t/h of CO2 (0.9977 kg/t with PubChem's density, as read by this folder's Tier 1 dataset) | read by the Tier 1 dataset (2026-11-05) | D-007 |
| SRC-11 | processes/power-generation-1, ethanolamines-1, chlor-alkali-1, ethylene-glycol-1, e-methane-1, salicylic-acid-1, e-fuels-1, direct-air-capture-1 (this library) | power-generation-1's S4; ethanolamines-1's product:MEAP (99.7 wt%); chlor-alkali-1's product:NAOH (50 wt%); ethylene-glycol-1's product:TEG; the CO2 consumers' mappings | library, internal | D-002, D-010, D-012 |
| SRC-12 | Biermann, M. et al. (2022) Ind. Eng. Chem. Res. 61, 14305-14323 (Chalmers repository) | section 2.1: coal pilots "mostly in the range of 3.5-3.7 MJ/kg CO2" at about 90 % capture; TCM natural-gas results 4.1 to 3.8 and 3.6 MJ/kg | read (PDF text, 2026-12-03); licence not confirmed, numbers only | D-005 (context, not a benchmark) |

## D-001 Scope: the amine post-combustion variant as the engineering project; the high-purity dataset kept (2026-12-03)

Decided: this folder's engineering project is **post-combustion capture with 30 wt% aqueous MEA
from natural-gas combined-cycle flue gas**, the coverage variant `amine-post-combustion`. The
folder's hand-written Tier 1 dataset of the variant `high-purity` (conditioning of an ammonia
plant's CO2 stripper vent) stays unchanged beside the generated dataset, as
`ammonium-nitrate-1` keeps its CAN dataset.

Reason: the brief asked for a Tier 2 carbon-capture entry and named this route; `coverage.yaml`
lists `amine-post-combustion` as the uncovered variant of rank 39, `power-generation-1` names its
capture plant as this folder's scope (its DESIGN.md), and `ethanolamines-1` makes the solvent.
The high-purity dataset is a different variant, not superseded by this one (its source is a
pure CO2 vent, not a flue gas), and two library plants link it: `e-methane-1` and
`salicylic-acid-1` (their `lca/mappings.yaml`). Removing it would lose coverage and break two
links; relinking them to the MEA dataset would change their CO2 burden several-fold (the MEA
plant's reboiler steam) against their own decisions (e-methane-1 D-003, salicylic-acid-1 D-004).

Rejected:
- **A Tier 2 of the high-purity variant only** (compression and drying of the vent): no
  separation, so little a flowsheet adds over the Tier 1 dataset; the amine variant stays
  uncovered.
- **A new id `carbon-capture-2`** for the MEA plant: the brief upgrades this folder; the folder id
  is generic (`carbon-capture`), and the folder's title now names both datasets.
- **Other solvents** (Cansolv as in NETL's Rev 4a Case B31B, MHI KS-1, piperazine blends): no open
  source read gives their solvent loss, emissions and reclaiming at the level TCM's MEA campaigns
  do; MEA is the open reference solvent (SRC-7 uses it too).
- **Coal-fired flue gas** (NETL's PC cases): no library coal plant; power-generation-1's NGCC gives
  a flue gas with its source and its emissions already counted.

## D-002 Flue gas, capacity and operating hours (2026-12-03)

Decided: the plant treats the **whole stack gas of power-generation-1** (S1 = its S4: 3,927,398
kg/h at 356.15 K and 102 kPa(a), 4.08 mol% CO2, 12.0 % O2, 8.75 % water; SRC-1 Case B31A), and
captures 223.8 t/h of CO2, 1.666 Mt/a in **7446 h/a** (power-generation-1's 85 % capacity
factor). The flowsheet is one train; a real plant of this gas flow needs several absorbers in
parallel (equipment list). Fuel-gas impurities (SO2, NOx) are not in the source's stream and are
not modelled; NETL's natural gas has its odorant's sulfur, which SRC-1 counts at the stack, so a
polishing step for SO2 is not needed at this level.

## D-003 Capture rate (2026-12-03)

Decided: **90 % of the flue gas's CO2** is captured, ASSUMED: the rate of NETL's Case B31B.90 and
of EBTF's reference (SRC-7: 90.46 %). TCM measured its baseline at 83.4 % (SRC-2 Table 7) and its
best anti-foam case at 87.4 % (SRC-5 Table 5). The rate is set through the absorber's CO2 split
(derived by `scripts/balance.py --design`), not by a design specification, because core cannot
vary a component separator's recovery (L-2, core#401).

## D-004 Direct-contact cooler and blower (2026-12-03)

Decided: the flue gas is cooled to **313.15 K** in a direct-contact cooler and leaves
water-saturated at **101.0 kPa(a)** (IAPWS-95 vapour pressure, SRC-9); the condensed water
(38.7 t/h, 0.173 kg per kg of CO2) is bled to treatment. A blower raises it to **108.3 kPa(a)**,
7.3 kPa for the absorber and water wash (ASSUMED; EBTF's absorber inlet is 1.06 bar, SRC-7),
ideal gas at isentropic efficiency 0.85 (ASSUMED): 8.17 MW, discharge 320.4 K. All ASSUMED; TCM
cooled its gas to 29.8 degC (SRC-2 Table 12).

## D-005 Absorber and stripper: TCM's design point (2026-12-03)

Decided, from the 2015 MEA baseline at TCM on natural-gas CHP flue gas (SRC-2):
- **30 wt% MEA in the lean solvent, including its CO2** (Table 12), held by a design
  specification on the condensate bleed (`lean-mea`);
- **lean and rich loadings 0.20 and 0.48 mol CO2/mol MEA** (Table 7): the rich loading is a
  design specification (`rich-loading`) that the MEA make-up solves; the stripper's CO2 split
  0.28 / 0.48 = 0.5833 gives the lean loading;
- **lean solvent to the absorber at 310.15 K** (37.0 degC, Table 12), stripper bottom **394.15 K**
  (121.0 degC, Table 7), overhead **192.3 kPa(a)** (0.91 barg, Table 12), bottom 196.3 kPa(a)
  (0.95 barg, SRC-5);
- the **specific reboiler duty 3.62 GJ per t of CO2** (Table 7), times the CO2 product: Q5 =
  225.0 MW, LP steam at 400 kPa(a) (EBTF's 4.0 bar, SRC-7).

The solvent circulates at 3698 t/h (18 162 kmol/h of MEA): a liquid-to-gas ratio of 0.95 kg/kg,
against TCM's about 0.81 (57,434 kg/h of lean amine for 59,430 Sm3/h of flue gas at about 1.20 kg/Sm3, our division); the NGCC gas carries more CO2 per kg (4.1 against 3.7 mol%).

ASSUMED: the absorber's rich solvent at 321.15 K; the lean/rich exchanger's hot-end approach 10 K
(rich to the stripper at 384.15 K); the condenser and reflux drum at 313.15 K with the CO2 leaving
water-saturated; the depleted gas leaving the water wash at 313.15 K and 101.3 kPa(a),
water-saturated; the heat of absorption -85 kJ/mol CO2 (D-008). The stripper's overhead water
(1.17 mol per mol CO2) follows from the reboiler duty less the heat of desorption and the rich
solvent's heating to the bottom; it sets the condensate S11, of which the loop's surplus (3.6 t/h)
is bled.

**The reboiler duty is applied at 90 % capture although TCM measured it at 83.4 %** on 3.7 vol%
CO2 (dry). At natural-gas flue gas a higher capture costs heat: TCM's 2014 baseline was 4.1 GJ/t
at 90 % (SRC-5 Table 6), EBTF's simulation gives 3.95 GJ/t at 90.46 % (SRC-7), IPCC's MEA value at
natural-gas plants is 3.7 MJ/kg (SRC-8 Fig. 3.6 note c). The dataset's 3.62 is therefore at the
low end and optimistic; at 3.95 GJ/t the steam would be 9 % higher. Kept because it is the one
measured, open, independently verified value for 30 wt% MEA on natural-gas flue gas, and the
benchmark records the position (D-010). Rejected: correcting it to 90 % with a model of our own
(no rate-based absorber in core, L-1).

## D-006 Solvent loss, degradation, reclaimer and emissions (2026-12-03)

Decided:
- **MEA make-up 1.6 kg per t of CO2** (SRC-3 section 4.5, the campaign's concluded loss). It is
  solved by the `rich-loading` specification and lands at 1.600 kg/t because the losses below are
  derived from it.
- **67 % of the loss by oxidative degradation to ammonia** (SRC-3: "approximately 67%"), lumped as
  MEA + 1.5 O2 -> NH3 + 2 HCOOH in R201 (process/reactions.yaml): the nitrogen as ammonia, the
  carbon as formate, a heat-stable salt TCM measured (up to 3000 mg/L, SRC-3 section 4.1). The
  real products are many (HEGly and HEPO dominate, SRC-3 section 4.2); formic acid stands for them
  (ASSUMED). The per-pass conversion (2.16e-4) is derived so that the degraded MEA is 67 % of 1.6
  kg/t.
- **Ammonia: 96.7 % to the depleted gas, 3.3 % to the CO2 product**, SRC-2's measured split (720
  and 24.9 g/h, Tables 10 and 11): 0.289 kg NH3 per t of CO2 to air (26 ppm(mol) in the product).
  SRC-2's own stack figure is lower, 0.217 kg/t (720 g/h over 3325 kg/h), because the 67 % share
  is the campaign's average including periods of higher emission (SRC-3 Table 8: 12.3-21.4 ppmv
  in normal operation, 126.5 ppmv in a mist test); the dataset takes the campaign average.
- **MEA to air at SRC-2's 0.0059 mg/Sm3** (dry, Table 10): 0.076 g per t of CO2.
- **Thermal reclaimer** (SRC-4), lumped as a separator on the whole lean stream: every degradation
  product (formate) and the NaOH leave with the waste, so nothing accumulates in the model (a real
  reclaimer takes a 4-5 % slip stream batchwise and removes 93 % per batch, SRC-4); the rest of the
  MEA loss, 33 % (0.53 kg/t), leaves here as MEA, which lumps SRC-4's measured 0.11 kg/t of MEA in
  the waste with the losses SRC-3 does not identify (ASSUMED); water 1 kg per kg of solids
  (ASSUMED). Waste: 4.36 kg per t of CO2. SRC-4's own figure, 1.3 kg/t, was a demonstration batch
  in a campaign whose degradation products mostly stayed in the solvent and left with the
  discharged inventory; a continuous plant reclaims them.
- **NaOH 0.0348 kg per t of CO2** (SRC-4: 4299 mol Na+ over 4941 t), as 50 wt% caustic: the
  `naoh-dose` specification.

Not modelled (D-010): nitrosamines, nitramines and aldehydes in the depleted gas, the activated
carbon filter (SRC-8: 0.03-0.06 kg/t, a cut-off with its amount), antifoam and corrosion
inhibitor (doses not stated in the sources read).

## D-007 CO2 compression and drying (2026-12-03)

Decided: **six adiabatic stages at equal pressure ratio (2.074)** from 192.3 kPa(a) to 15.3 MPa
(SRC-6: a six-stage centrifugal compressor to 15.3 MPa; the product grade's 153 bara),
intercooled to 313.15 K, isentropic efficiency 0.80 (ASSUMED), CO2 on CoolProp's Span-Wagner
equation (SRC-9), the water and ammonia as ideal gas: 14.5 MW for stages 1 to 4 and 5.14 MW for 5
and 6, **87.9 kWh per t of CO2**. After stage 4 (3557 kPa(a)) the gas is cooled, the water knocked
out to ideal-gas saturation (V-401) and dried with **triethylene glycol to 400 ppm(mol)** (DR-401,
ASSUMED below the grade's 500 ppm); the TEG make-up, **0.9977 kg/t**, is NETL's for an ammonia
plant's CO2 dryer (SRC-10), transferred (ASSUMED), and carried as a consumable. The aftercooler
brings the dense CO2 to 303.15 K. The TEG regenerator's heat is not stated by SRC-10 and is not
modelled (a cut-off entry without an amount, L-3). Rejected: a liquefaction and pump train for the
last stages (no open source with its conditions read).

## D-008 Energy model and duties (2026-12-03)

Decided: `scripts/balance.py` gives every duty except R201's heat of degradation (core's Q2,
0.42 MW): liquids at the constant heat capacities of process/materials.yaml (core's basis), gases
on thermo's ideal-gas heat capacities with water's heat of vaporization, CO2 in the compression
train on CoolProp; CO2 dissolved in the solvent carries the **heat of absorption -85 kJ/mol**
(ASSUMED: of the order of the calorimetric values for 30 wt% MEA at moderate loading; no source
was read for it here, an open input). The heat of absorption only splits the reboiler's
sourced duty between desorption and the overhead's water, and sets the absorber's cooling; it does
not change the steam. Cooling water 298.15 to 308.15 K (ASSUMED). Pumps: V dP over efficiency 0.75
(ASSUMED). Energy closure of the whole plant: 0.62 %, of which 0.58 % is the pumps' work not
followed into the liquids.

Per t of CO2 product:

| item | value |
|---|---|
| LP steam (reboiler, Q5) | 1005.6 kWh = 3.62 GJ |
| electricity | 136.5 kWh: blower 36.5, compressor 87.9, pumps 12.2 |
| cooling water (heat rejected) | 1563 kWh: DCC 337, absorber and wash (with the degradation heat) 412, stripper condenser 353, lean cooler 290, compressor coolers 170 |
| lean/rich exchanger (internal) | 1067 kWh |

No heat integration with the power plant (an extraction of LP steam from the NGCC's crossover
would lower its power output; D-010) and no internal heat recovery beyond the lean/rich exchanger.

## D-009 Hazards and operability (2026-12-03)

- **CO2 release.** Dense-phase CO2 at 15.3 MPa and wet CO2 between the stripper and the dryer: a
  release forms a cold, heavier-than-air cloud that displaces oxygen and is toxic at high
  concentration; it collects in low points, pits and the compressor house. Low-point gas detection,
  ventilation and the compressor's relief to a safe location are next-stage items.
- **Rapid depressurisation of dense-phase CO2** (blowdown, relief, a rupture) cools the fluid and
  the pipe wall towards dry-ice temperatures (CO2's triple point is -56.6 degC at 518 kPa, CoolProp's
  Span-Wagner equation, SRC-9; below it solid CO2 forms): a risk of low-temperature embrittlement of carbon steel and of dry ice blocking
  the relief or blowdown path. The materials' minimum design temperature and the blowdown rate are
  basic-engineering items.
- **Corrosion.** Wet CO2 is corrosive to carbon steel (stainless or clad below the dryer,
  ASSUMED). Hot rich amine and the heat-stable salts of degradation (formate and others, D-006)
  corrode carbon steel where the solvent is hot and CO2-loaded: the lean/rich exchanger's rich
  side, the stripper and the reboiler (stainless steel there, ASSUMED); the reclaimer and the NaOH
  dose hold the heat-stable salts down.
- **No flammable gas streams.** The flue gas, the depleted gas and the CO2 hold no fuel (the NGCC
  burns its gas completely, SRC-1); MEA's flash point is 85 degC (SRC-9), so the hot lean solvent
  (121 degC at the stripper bottom) is above it, but as a 30 wt% aqueous solution under CO2 and
  water vapour; a leak of hot solvent and MEA storage (TK-302, pure MEA, flammable 3.0 to 23.5
  vol%) are the fire cases to study. MEA is corrosive to skin and eyes.
- **Nitrosamines and nitramines**, formed from the flue gas's NOx with the amine and its
  degradation products, are carcinogenic; SRC-3 measured nitrosamines in the solvent. They can
  leave with the depleted gas (not estimated, D-010) and accumulate in the solvent and the
  reclaimer waste; the water wash, NOx control at the source and the reclaimer limit them.
- **Ammonia and amine emissions** to the stack: 0.289 kg NH3/t of CO2, about 23 mg/Sm3 (dry) in the
  depleted gas; SRC-3's permit was 100 ppmv. A water wash and a demister are the measures; aerosol
  (mist) episodes raise the emissions tenfold (SRC-3 Table 8).
- **Ammonia in the CO2 product**: 26 ppm(mol) (3.3 % of the ammonia formed, SRC-2's split, D-006),
  inside the grade's 99.95 mol% but a specification item for the pipeline and its users (the grade
  states no NH3 limit); not removed by the TEG dryer in this design.
- **Oxygen in the flue gas** (12 %) degrades the solvent (D-006) and corrodes; dissolved oxygen
  ends in the CO2 (SRC-2: 5-12 ppmv), not modelled.
- **Reclaimer waste** is hazardous (amines, degradation products including nitrosamines,
  caustic): incineration.
Not done at concept stage: HAZOP, relief sizing, depressurisation and minimum design temperature,
dispersion of a CO2 release.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Decided: `cheme assess lca --write` from the flowsheet's design case, per kg of CO2 product; one
product, no allocation (D-011). Linked (lca/mappings.yaml): MEA to ethanolamines-1
(`product:MEAP`, 99.7 wt%, kg for kg), caustic to chlor-alkali-1 (`product:NAOH`, 50 wt%, by mass
of solution), TEG to ethylene-glycol-1 (`product:TEG`), LP steam as heat delivered (`steam-heat`,
a site boiler, not the NGCC's steam cycle), both condensates to wastewater treatment by mass;
electricity and cooling water by the shared entries. The flue gas enters free (D-011); the
depleted gas's N2, O2, Ar, water and the 10 % of the CO2 not captured are free (the power plant's
emissions); NH3 and MEA are elementary emissions to air (no climate factor; MEA has no biosphere3
identity: a reported gap); formate and NaOH are declared zeros in the depleted gas (free, with
their pass-through decisions in lci/mappings.yaml). Gaps: the reclaimer waste
(no hazardous-waste incineration entry with `treatment: true` in the shared vocabulary).

Energy left out and visible in the dataset: the reclaimer's steam and the TEG regenerator's heat
are cut-off entries without amounts (not stated by the sources, L-3), so the steam is the
stripper's only. The electricity's 136.5 kWh/t counts the plant's own drives; the cooling-water
pumps and fans are in the cooling-water exchange (1.56 kWh of heat per kg). Cut off with amounts:
activated carbon (75 t/a). Excluded: fugitive CO2 and MEA, degradation products other than NH3
in the depleted gas, CO2 dissolved in the condensates, the solvent's first fill.

## D-011 Functional unit and multi-functionality (2026-12-03)

The plant does two things: it removes 90 % of the CO2 from the power plant's flue gas, and it
delivers pipeline CO2. Decided, by the library's convention: **the product is 1 kg of captured
CO2, conditioned to the pipeline** (`product:CO2P`), and the plant carries its whole burden
(`single-output`). The flue gas is the power plant's waste gas and enters without burden
(cut-off, docs/system-model.md section 3); power-generation-1 already counts its whole stack gas
as emitted, so the gas that passes through (the N2, O2, Ar, water and the CO2 not captured) is
free here and not counted twice. The CO2 product's carbon is fossil (`carbon_accounting`:
`ccu_rule: cut-off`); a consumer that releases it counts it as fossil, a storage study adds
transport and storage. CO2 as the product is how direct-air-capture-1 treats captured CO2. The
treatment of the input is **not** that of this folder's high-purity dataset, but the opposite:
that dataset keeps its raw vent gas a reported gap (`feed:CO2-raw`, `atlas: false`), because
ammonia-1 counts the vent as emitted and the co2-cutoff rule (docs/system-model.md section 2
step 4) assumes the source plant gives the CO2 a 0 share instead of emitting it; here the flue
gas is taken free while power-generation-1 still emits 100 % of its CO2. In a system that
combines the two, the captured 90 % is therefore counted twice (once as the power plant's
emission, once as delivered fossil CO2): CCS shows no benefit and CCU double counts; the 10 % not
captured is counted once, by power-generation-1. Keeping `feed:FG` a reported gap, as the vent
dataset does, would be the consistent alternative. No capture credit is given anywhere.

**Open maintainer decision** (both points): whether the flue gas is a free input (as here) or a
reported gap (as the high-purity dataset's vent), and whether to model capture instead as a **treatment service** of
the emitter: the power plant's flue gas would be an output linked to a capture entry marked
`treatment: true` (ADR 0042), the power plant's dataset would then emit only the 10 % not
captured, and the CO2 would leave the capture plant to transport and storage (core's `storage:`
on a product) or as a co-product of the treatment. That framing suits CCS of a power plant; the
supply framing chosen here suits CCU consumers (e-methane-1, salicylic-acid-1, e-fuels-1). The
library has no rule for a capture plant that serves both. Two consequences of the supply framing
to keep in mind: (1) combining power-generation-1's electricity with this CO2 in one system counts
the captured CO2 once as the power plant's emission and once more if the consumer releases it,
which is the cut-off model's known double count of CCU, to be resolved by the system's user; (2)
the shared pass-through entry `CO2` in lci/mappings.yaml, which the build uses for this dataset's
free CO2, was written for atmospheric CO2 returned by an air separation; its effect here is the
same (not exported), and its decision text now names this case too; the declared zeros HCOOH and
NAOH were added beside it, as waste-incineration-1 and bioethanol-1 added theirs. A maintainer may
prefer a pass-through entry of its own for passed-through flue-gas CO2.

## D-012 Consumers of captured CO2 (2026-12-03)

Searched every `processes/*/lca/mappings.yaml`, `lca.yaml` and dataset for CO2 feeds
(2026-12-03):
- `e-methane-1` (`feed:CO2`) and `salicylic-acid-1` (`feed:CO2F`) link this folder's high-purity
  dataset, dense phase at 15.3 MPa. **Kept**: their decisions chose that source, and the path is
  unchanged, so their LCIs are unchanged and current. The MEA dataset is an alternative supplier
  of the same grade; switching is their maintainers' decision.
- `e-fuels-1` takes gaseous CO2 at 0.1 MPa and keeps it a gap on purpose; neither dataset is that
  grade. The MEA design has such a stream (S10, 192 kPa(a) before the compressor) but no dataset
  for it; a case dataset without compression would be the candidate. Its mappings text is updated
  to name both datasets.
- `urea-1` takes the ammonia plant's own raw CO2 at 160 kPa(a); `npk-fertilizers-1` an ammonia
  plant's CO2; `co2-electrolysis-bpm-1` liquid merchant CO2 (another grade). Not linked.
- methanol: `methanol-1` makes methanol from natural gas without a CO2 feed.

## Method and dependency table

| step | method | inputs | outputs |
|---|---|---|---|
| C101, S201, C301, S302, V401, D401 | component separators (core ADR 0070), split fractions from `scripts/balance.py --design` | D-003 to D-007 | stream flows and compositions |
| R201 | conversion step, key MEA (core ADR 0059) | reactions.yaml DEG | S6, Q2 |
| X301, MEA make-up, NaOH | design specifications with the tear S22 (core ADRs 0060, 0070) | SRC-2, SRC-4 | S15, S20, S17 |
| temperatures, duties, powers | `scripts/balance.py` (ADR 0027 contract) | the propagated streams | S4, S13, S16, S18, S19, S21, S23, S29, S31; Q1, Q3 to Q11, P1 to P4 |
| LCI | `cheme assess lca --write` | lca/lca.yaml | lca/dataset.yaml |

## Core features used (core 1.13.0)

Component separators with recovery, a conversion step with its duty, a splitter varied by a
design specification, three design specifications solved with one tear (Broyden, 3 iterations),
an energy stream between two steps (the lean/rich exchanger), the LCA study with free flows,
elementary emissions, consumables, cut-off entries and carbon accounting.

## Core limits hit (each a candidate core issue)

- **L-1: no model for chemical absorption and stripping with an aqueous amine.** The absorber and
  the stripper are component splits derived from loadings, the reboiler duty is a measured SRD,
  and the absorber is three steps (mixer, degradation, split) of one column. A loading-based
  absorber/stripper with a heat of absorption and a specific reboiler duty would let core solve
  the CO2 split for a capture rate and the duty for a lean loading. Opened core#417.
- **L-2: a design specification cannot vary a component separator's recovery** (the capture rate
  as a target). Existing core#401; commented with this case.
- **L-3: no energy for the reclaimer and the TEG regenerator** (no source states them): cut-off
  entries without amounts; core's cut-off check cannot test energy flows by the 1 % mass rule.
- **L-4: no property package for aqueous MEA with CO2** (an electrolyte system): constant heat
  capacities and an assumed heat of absorption in the script. The heat of absorption on a
  component-separator absorber is existing core#405 (HCl), commented with this case.

## Open inputs

- The reboiler duty at 90 % capture (D-005): 3.62 GJ/t measured at 83.4 %; 3.95 to 4.1 at 90 % in
  other open sources.
- The heat of absorption (-85 kJ/mol, ASSUMED, D-008), the absorber's rich temperature and the
  exchanger approach (D-005).
- The reclaimer's operation (continuous slip stream, its steam, its waste water) and the waste's
  route (D-006).
- The steam source (site boiler or NGCC extraction) and the functional unit (D-011): maintainer
  decisions.
