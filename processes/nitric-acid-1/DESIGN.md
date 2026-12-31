# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The
numbers live in the YAML (`process/design-basis.yaml`, `process/flowsheet.yaml`,
`process/reactions.yaml`, `lca/lca.yaml`); `cheme process streams` prints the stream table and
balances. Issue: ChemE-as-Code/process-library#119. Run of 2026-10-27, started from library
main `79a7cd4`, cheme-as-code 0.8.0 (pyDEXPI 2.1.0), thermo 0.6.1, chemicals 1.5.2,
CoolProp 8.0.0. Agent-generated, not reviewed.

## Source register

| # | source | locator | access / read | reuse terms | used for |
|---|---|---|---|---|---|
| S1 | IPCC (2006) 2006 IPCC Guidelines for National GHG Inventories, Vol. 3 Ch. 3 Chemical Industry Emissions, https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf | section 3.3; Table 3.3 "Default factors for nitric acid production", printed p. 3.23; Table 3.2 (abatement approaches) p. 3.20 | open PDF, section 3.3 and Table 3.3 read (text extracted 2026-10-27) | facts and numbers cited, no table copied | N2O formed (medium-pressure combustion plants, 7 kg N2O/t HNO3, +/-20 %) and N2O emitted with tail-gas N2O destruction (2.5 kg N2O/t HNO3, +/-10 %): D-005, D-009 |
| S2 | European Commission JRC (2007) LVIC-AAF BREF, Chapter 3 Nitric acid, https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2022-03/LVIC-AAF.pdf | section 3.2 from printed p. 96 (PDF p. 124): oxidation, absorption, mono/dual-pressure; sections 3.3/3.4 consumption, emissions, techniques | not re-read in this run (locator from the issue's literature note); no number taken from it | facts only | qualitative process description (unit sequence, dual-pressure scheme, tertiary abatement as a technique): D-001, D-003, D-009. Its consumption and emission ranges are the next check (open input O-1) |
| S3 | `cheme chemistry library nitric_acid` (core reaction library; cites Ullmann's article on nitric acid) | entry nitric_acid | packaged | stoichiometry only | reactions NH3_OX, NH3_N2, NO_OX (D-005) |
| S4 | skill `tech-heavy-chem-nitric-acid-and-fertilizers` (Speight 2002, Part 2; Ray and Das 2020, Ch 10) | gauze 750-920 degC, about 7 bar, 2-10 % Rh; absorption product about 65 %, azeotrope 68.4 % | packaged skill | facts | plausibility of the gauze temperature and the product strength below the azeotrope (D-002, D-005) |
| S5 | `thermo` 0.6.1 / `chemicals` 1.5.2 of core's environment (the versions core pins), queried with their default methods: ideal-gas heat capacities from `HeatCapacityGas`, method `TRCIG` for NO, NO2 and HNO3 (coefficients of the TRC Thermodynamic Tables, Thermodynamics Research Center, as thermo bundles them; not read here) and `HEOS_FIT` for NH3, N2, O2, Ar, H2O and N2O (thermo's fits to the ideal-gas part of the CoolProp reference equations of state; the published equations not read here); gas formation enthalpies from `chemicals` `Hfg`, method `ATCT_G` for all nine components (Active Thermochemical Tables, Argonne National Laboratory, as chemicals bundles them; not read here); CoolProp 8.0.0 (its reference equation of state for pure NH3; the published equation not read here) | as called in `scripts/hno3_balance.py` (`CPG`, `HFG`, the NH3 evaporation); values computed at run time, none typed into the library | open-source package queried; single values, facts only; the underlying works not read | facts only; not open data (library ADR 0037): the packages' MIT licence covers their code, not the coefficients they bundle | enthalpies and machine discharge temperatures of the balance (D-010) |
| S6 | NIST-JANAF / NBS standard formation enthalpies of liquid water (-285.83 kJ/mol) and liquid HNO3 (-174.1 kJ/mol) | standard values at 298.15 K | well-known reference values, typed in the script | facts | liquid enthalpies in the cooler-condenser and absorber duties (D-010) |
| S7 | European Commission, LVIC-AAF BREF, final text of December 2006 (the text before S2's publication), https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf (the S2 address answered with a service notice on 2026-12-31) | Table 3.5, printed p. 101; section 3.4.7, pp. 127-129; section 3.4.9, pp. 132-133 | read 2026-12-31 | facts only | Pt loss 0.13 g/t HNO3 of an M/H plant; two Fe-zeolite layers with NH3 between them at 420-480 degC; SCR catalyst volume: D-029 |
| S8 | Umweltbundesamt (Austria), State-of-the-art for the Production of Nitric Acid, Monographien M-150 (2001), https://www.umweltbundesamt.at/fileadmin/site/publikationen/m150.pdf | Table 1, p. 27; pp. 42-46 with Tables 8 and 9 | read 2026-12-31 | facts only | catalyst loss 0.10-0.16 g/t HNO3 at 3-7 bar; SCR charges of two plants and life: D-029 |
| S9 | US 7,485,276 B2 (Uhde), removal of NOx and N2O from nitric acid tail gas, https://patents.google.com/patent/US7485276 | columns 3 to 6 (catalyst, examples at 10 000 1/h) and claims 14, 15 | page images of the USPTO copy read 2026-12-31 | patent: facts only | Fe-ZSM-5 composition and space velocity: D-029 |
| S10 | US 11,925,900 B2, reducing NOx and N2O in nitric acid tail gas | columns 2, 3 and 6 (space velocity 5 000 to 50 000 1/h; vanadium catalysts below 400 degC) | page images of the USPTO copy read 2026-12-31 | patent: facts only | range of the space velocity, choice of the SCR catalyst: D-029 |
| S11 | Chowdhury (KBR), Sustainable N2O abatement technology for nitric acid plants, Nitrogen + Syngas 2022, https://kbr.com/en/document/14481 | p. 5: Fe/zeolite tertiary catalyst expected to stay active for 5 to 7 years | read 2026-12-31 | conference paper: facts only | catalyst life: D-029 |

No licensor design or licensed-database value is used; the one vendor statement is S11's catalyst life. Nothing above is copied (tables,
figures, text); the flowsheet and its drawings are our own.

## Basis table (sourced / proposed / missing)

| item | value | status |
|---|---|---|
| product grade | 60.0 wt% HNO3, NOx-free after bleaching | proposed (D-002; case note "~60 wt%") |
| contained-acid capacity | 1000 t/d HNO3 (100 %), 41 667 kg/h | proposed (D-002) |
| solution rate | 1666.7 t/d, 69 444 kg/h | derived from the two above |
| operating hours | 8000 h/a | proposed |
| NH3 feed | liquid, pure, 1600 kPa(a), 288 K | proposed (D-004); purity specification missing |
| air | 1 mol% humidity, 288 K | proposed (D-004) |
| burner NO selectivity | 0.955 | proposed, not sourced (D-005) |
| N2O formed | 7 kg/t HNO3 | sourced, S1 Table 3.3 (an inventory default, not plant data) |
| N2O emitted, abated | 2.5 kg/t HNO3 | sourced, S1 Table 3.3 |
| tail-gas NOx before / after SCR | 500 / 50 ppmv as NO | proposed (D-008, D-009); permit missing |
| cooling water | 298/308 K | proposed (D-011) |
| steam export | 4000 kPa(a), 673 K, BFW 378 K | proposed (D-011) |
| site, permit limits, prices | — | missing |

## Method and dependency table

| step | method here | core capability | status |
|---|---|---|---|
| burner R101 | conversion reactor (cheme propagate), conversions D-005 | conversion reactor: supported | done; a specification, not predictive |
| cooler-condenser E105 | conversion reactor, conversions from the script (D-007) | supported (conversion) | done |
| weak-acid separator V101, absorber C101, bleacher C102 | outlets specified from the script (D-007, D-008); reactions named, cheme checks extents | no aqueous HNO3 VLE/electrolyte package, no reactive-absorption model | gated: core's property-package qualification (open), core's electrolyte support (closed 2026-10-27 for NaCl-H2O only: "no acids"; not in the installed 0.8.0 either) |
| tertiary reactor R102 | conversion reactor (D-009) | supported | done |
| exchangers, machines | gas-phase part: DWSIM (D-016); acid section: pass-through propagate, duties from the script | stream enthalpies: no package covers H2O/NO/NO2/HNO3 (`props --coverage`) | gas-phase part simulated (unqualified package); acid section closed by the script (D-010) |
| BFD/PFD | `cheme process build` | supported; Pumping step crashes the build (D-012) | done with a workaround |
| LCI | `cheme assess lca --inventory --write` | supported | done, backgrounds unmapped (D-014) |
| DWSIM simulation | `process/simulation.yaml`, gas-phase part only (D-015, D-016) | runs (cheme 1.2.1, DWSIM 9.0.5; PR unqualified for this mixture); HNO3 with water refused, shaft-coupled machines and two-inlet reactors not mapped | gas-phase part converged and filled 2026-11-01 (D-016) |

## D-001 Route and boundary (2026-10-27)
Decision: weak nitric acid by the dual-pressure Ostwald process: ammonia evaporation, air
compression, catalytic ammonia oxidation over Pt/Rh gauze at medium pressure, heat recovery to
HP steam, cooler-condenser, NOx compression, absorption in water at high pressure, bleaching
with secondary air, tertiary tail-gas treatment (N2O decomposition and SCR) and a tail-gas
expander on the compressor train. Boundary: liquid ammonia, ambient air and demineralised water
in; 60 wt% acid, treated tail gas and exported HP steam out; power, LP steam and cooling water as
utilities. Ammonia and acid storage, the boiler-feed-water system (deaerator, BFW pumps),
cooling tower and water treatment are outside.
Reason: the issue's first job and case note; dual pressure is the usual choice for weak acid
at large capacity (S2 section 3.2 describes mono- and dual-pressure plants).
Rejected: mono-pressure (medium or high) plants (another comparison basis, S1 assigns high-pressure
plants a higher N2O default); atmospheric-pressure combustion; concentrated acid (>68 %, needs
extractive distillation, outside the issue's initial boundary).
Assumptions: the pressure levels of D-003.

## D-002 Capacity and product (2026-10-27)
Decision: 1000 t/d of contained HNO3 (100 % basis) as 60.0 wt% acid (1666.7 t/d solution),
8000 h/a. The functional unit of the LCI is 1 kg contained HNO3.
Reason: the issue asks for product strength and contained-acid throughput frozen separately;
60 wt% follows the case note and stays below the 68.4 % azeotrope (S4). 1000 t/d is a common
single-train size for dual-pressure plants, ASSUMED, not a client figure.
Rejected: a solution-tonnes basis (not comparable across strengths).

## D-003 Pressure scheme (2026-10-27)
Decision: air compressor discharge 520 kPa(a), burner outlet 490 kPa(a); NOx compressor to
1150 kPa(a), absorber 1130 kPa(a), tail gas 1100 kPa(a) at the top; expander to 105 kPa(a).
Pressure drops per item ASSUMED (5-20 kPa per exchanger, 30 kPa over R-102). Bleacher at
oxidation pressure, its gas returned to the NOx compressor suction.
Reason: typical dual-pressure levels (combustion about 0.4-0.6 MPa, absorption about 1.0-1.2 MPa);
ASSUMED within the window of the reaction library entry (100-1200 kPa(a), S3).

## D-004 Feeds (2026-10-27)
Decision: liquid ammonia at 1600 kPa(a), 288 K, modelled pure (purity, water and oil
specification are open inputs); ambient air at 288 K, 101.325 kPa(a), 1 mol% water (about 60 %
relative humidity), dry composition with CO2 lumped into N2 (no carbon in the model); process
water demineralised at 1300 kPa(a), 303 K.
Reason: concept basis; leaving out CO2 removes a carbon species that is inert here (0.04 %).

## D-005 Burner model (2026-10-27)
Decision: adiabatic Pt/Rh gauze, 10.0 mol% NH3 in the feed, complete NH3 conversion, conversion
model with three parallel reactions: NH3_OX 0.955 (NO selectivity ASSUMED), NH3_N2O set so that
7 kg N2O/t HNO3 form (S1 Table 3.3, medium-pressure combustion plants: a dual-pressure plant burns
at medium pressure), NH3_N2 the remainder (0.026). Gauze outlet 1144 K from the adiabatic
balance (within S4's 750-920 degC).
Reason: no sourced selectivity was read in this run; a specification model is the declared basis
(cheme maturity: conversion, unsourced). The N2O formation uses an inventory default because the
issue asks to keep N2O formation apart from removal; it is not a gauze performance claim.
Rejected: equilibrium or kinetic gauze models (the selectivity is kinetic, catalyst- and
age-dependent; no rate law was sourced).
Assumptions: NH3 slip nil; Pt/Rh loss not modelled (open input O-3); the flammability of the
ammonia-air mixture makes the 10 % a controlled ratio (human judgement, not checked here).

## D-006 Components (2026-10-27)
Decision: NH3, N2, O2, Ar, H2O, NO, NO2, N2O, HNO3; N2O4 lumped into NO2; dissolved NOx in the
acid expressed as NO2. "NO" is quoted in every YAML file (unquoted it parses as false).
Reason: enough for nitrogen, oxygen and hydrogen balances across HNO3, NOx, N2O and N2, as the
issue requires.

## D-007 Cooler-condenser and weak acid (2026-10-27)
Decision: the process gas is cooled to 313 K in E-105; along it NO is oxidised and a 42 wt% weak
acid condenses; the gas leaves V-101 with 0.9 mol% water and NO2/(NO+NO2) = 0.5. E-105 is a
conversion reactor (NO_ABS 0.2981 and NO_OX 0.35095 of the NO entering, from the script); V-101
separates gas and acid (values from the script). The weak acid is pumped (P-101) to the absorber.
Reason: a specification model; strength, water content and oxidation degree are ASSUMED typical
values, not calculated (no HNO3-water VLE in core).

## D-008 Absorber and bleacher: specification model (2026-10-27)
Decision: C-101 is a specification model: the raw acid is 60 wt% HNO3 with 0.5 wt% dissolved
NOx (as NO2); the tail gas carries 500 ppmv NOx (all as NO), 3.0 mol% O2 and 0.4 mol% H2O. The
secondary air (15.3 % of the air) is set by the 3 % O2 and strips all dissolved NOx in C-102;
the bleacher gas returns to the NOx compressor. Process water follows from the water balance.
The overall reactions NO_ABS and NO2_ABS explain the extents (cheme checks them).
Reason: a conversion-only absorber does not establish predictive acid absorption (issue note);
core has no reactive-absorption or aqueous HNO3 model (the electrolyte issue closed for NaCl only).
This is the "sourced conceptual absorber" level the issue allows; the specifications are
ASSUMED, not sourced. No tray count, height or residence time is claimed.

## D-009 Tail-gas treatment and the unabated comparison (2026-10-27)
Decision: design case with tertiary treatment in R-102 at 703 K: N2O decomposed from the 7 kg/t
formed to the IPCC default 2.5 kg N2O/t HNO3 for plants with tail-gas N2O destruction (S1 Table
3.3), i.e. a conversion of 1 - 2.5/7 = 0.643, and SCR of 90 % of the NO with NH3 (no slip,
ASSUMED), NH3 vaporised on LP steam (E-108) above the tail-gas pressure. The tail gas is heated by
E-106 and E-103 and expanded in X-101.
Unabated alternative (same plant without N2O destruction, everything else equal): the N2O formed
leaves the stack, 7.0 g N2O/kg HNO3 instead of 2.5 (stream S27 carries the formed N2O to R-102:
291.7 kg/h; S29 104.2 kg/h). With the packaged IPCC AR6 GWP100 (273) the direct N2O is
1.91 kg CO2-eq/kg HNO3 unabated against 0.68 abated.
Reason: the issue asks for an unmitigated vs N2O-abatement comparison without silently importing
an abatement efficiency: the destruction here is not a catalyst performance but the ratio of two
published inventory defaults. S1 notes tertiary measures can exceed 99 % removal; plant-specific
performance needs measurements or a vendor guarantee (open input O-4).
Rejected: a second flowsheet case: step conversions are not per case in the flowsheet schema; the
comparison is derived from the formed and emitted N2O of the one balanced case.

## D-010 Independent heat and material balance (2026-10-27)
Decision: `scripts/hno3_balance.py` (run with `cheme run`) solves the fixed point of NH3 feed,
secondary air and the NOx recycle for D-002 to D-009 and the duties from ideal-gas enthalpies
(S5), liquid water and acid with formation enthalpies (S6), an ASSUMED heat of mixing of
-17 kJ/mol HNO3 (60 wt%) and -22 kJ/mol (42 wt%) and an ASSUMED acid heat capacity of
2.7 kJ/(kg K). Its values enter the flowsheet as `assumed` with the script as source; cheme
calculates the reactor outlets itself and propagates flows through machines, mixers and splitters,
and they agree with the script. Mass closes exactly; the script's energy balance closes to 6.7 kW
(the pump work) of 62 MW.
Reason: core cannot evaluate enthalpies for this mixture (`cheme process energy`: not evaluable).
Accuracy not stated; the heat of mixing and acid heat capacity move only the cooling-water duties.

## D-011 Utilities and machine train (2026-10-27)
Decision: cooling water 298/308 K; HP steam 4000 kPa(a), 673 K raised in E-102 and preheated in
E-104 (29.5 MW heat, about 38 t/h from BFW at 378 K), all exported; LP steam 450 kPa(a) only for
E-108. One train: X-101 (14.3 MW) drives K-101 (12.1 MW) and part of K-102 (6.4 MW); an electric
motor supplies the deficit (4.2 MW); drive and gear losses neglected. Isentropic efficiencies
ASSUMED: K-101 0.85, K-102 0.80, X-101 0.85, P-101 0.65. The NH3 evaporator E-101 (4.0 MW) takes
its heat from the absorber's chilled-water loop (energy stream C-101 -> E-101).
Reason: keeps steam export and compressor power separate, as the issue asks.
Rejected: a steam-turbine drive on the train (the common alternative: less steam export, no
power import); it is the main sensitivity of the LCI (about 4.2 MW of shaft from steam instead
of the grid).

## D-012 Core findings and workarounds (2026-10-27)
- Energy and phase properties: no property package covers the streams (`cheme process props
  --coverage`); the energy balance of every block is not evaluable in core (open).
- Aqueous nitric acid and reactive absorption: not supported; the core electrolyte issue was closed on 2026-10-27
  with NaCl-H2O Pitzer only ("no acids") and is not in the installed cheme 0.8.0.
- `cheme process build` (0.8.0, Python 3.15) crashes on a `Pumping` step: pyDEXPI's `method`
  annotation of Pumping is a union (`PumpingMethod | Undefined | None`) and `step_method` iterates
  it ("'typing.Union' object is not iterable"). Workaround: P-101 is a `TransportingFluids` step.
  To be reported to core.
- `process/simulation.yaml` only declares R-101 and R-102 adiabatic (boundary check), no
  simulation model. Superseded on 2026-10-30 by D-015 (a DWSIM input for the gas-phase part).
- `cheme maturity` prints V-101 (`SeparatingByFlash`) as "equilibrium-stage, predictive,
  sourced" although its outlets are script specifications (D-007) and no property package
  covers HNO3-water: the model basis is inferred from the step class without a model or package
  (review 2026-10-27-pfd-lci-review#4). Overstated in the printout only; the level (none) is
  unaffected. To be reported to core.

## D-013 Equipment list at concept stage (2026-10-27)
Decision: the 18 items the PFD needs, design pressure = highest operating + 10 % (at least
+2 bar), design temperature + 25 K, ASSUMED; materials first indications (austenitic stainless
304L for acid and wet nitrous gas below the azeotrope, heat-resistant alloy at the gauze and
boiler inlet), to be confirmed. No line or instrument list yet (no P&ID; lines come with the
P&IDs).

## D-014 Preliminary LCI: cradle-to-gate scope, backgrounds open (2026-10-27)
Decision: functional unit 1 kg contained HNO3 (1.667 kg of 60 wt% acid); every foreground
exchange from the balanced flowsheet (feeds NH3, air, process water; power, LP steam; products
acid, stack gas with its components, HP steam, heat to cooling water). Every background is left
unmapped (`missing:` with the activity it should connect to). The study boundary is
cradle-to-gate with every background open, so only the foreground is quantified; the generated
`dataset.yaml` calls itself "gate-to-gate foreground of the plant", which is the same thing seen
from the dataset (an unallocated foreground inventory). The exported HP steam is a co-product,
allocated by shares 1/0 (all burdens to the acid, the steam leaves without burden or credit;
system model cutoff, revised 2026-10-27 after the library's strict LCI export refused
substitution, PR #191 CI). This is a recorded deviation (`allocation.deviation`) from the
library hierarchy (energy or exergy for exported steam): the acid has no energy content, no
property package gives the acid's exergy (D-012), and the steam is counted in kWh so the WBCSD
price ratio does not apply. Substitution (avoided site steam, unmapped) stays as a comparison.
Catalysts (review 2026-10-27-pfd-lci-review#1): the Pt/Rh gauze loss is a consumable,
never cut, without a background, ASSUMED 0.15 g/t HNO3 gross loss (50 kg/a, Pt/Rh 90/10, no
catchment credit) until O-3 gives a sourced value; gauze fabrication and refining, the
N2O-decomposition and the SCR catalysts are `cutoff:` entries (amounts unknown then; D-029 gives them).
The Pt consumable has no composition in core's dataset, so the element balance became
"not assessable" (mass balance still closes); to be raised with cheme-as-code. Direct emissions are
elementary flows to air (high stack); N2O is characterised by the packaged IPCC AR6 GWP100, NO
and the zero NH3/NO2/HNO3 are not characterised by it (gaps in the climate category; since
counted by core as outside the method, not as gaps, lca/results.md). Equipment
leaks are excluded until a P&ID count exists; no tank, combustion unit or wastewater is inside
the boundary. Construction, catalysts and Pt loss are not in the inventory (open inputs O-3, O-5).
Result (`cheme assess lca --coverage`): partial screening carbon footprint; 0.68 kg CO2-eq/kg
HNO3 is the plant's direct N2O emission only, not the product's footprint (ammonia, power and
the other backgrounds are open); 10 gaps (9 before the Pt consumable, the HPS substitution gap
no longer counted under shares). Balance (`--balance`): mass and the
Ar, H, N, O element balances close (< 0.01 %); the reported energy closure (57.9 %) counts only
delivered utilities, not the reaction enthalpy (D-010 closes the energy). (Since: 6 gaps, the
uncharacterised emissions no longer counted as gaps by core; energy closure 57.6 % after D-016
moved CW to 47009 and HP steam to 29480 kWh/h; lca/manifest.json, 2026-11-19.)
Reason: the run's scope: a preliminary inventory, no background data and nothing from licensed
databases.

## D-015 DWSIM simulation inputs: boundary of the simulated part (2026-10-30)
Decision: `process/simulation.yaml` is now a complete DWSIM input for the gas-phase part of the
plant, so that `cheme process simulate` can run it where DWSIM is installed. It has not been run:
the authoring machine has neither DWSIM nor Docker, so no stream value comes from it and nothing
was filled (`--fill` not run). (Run since: D-016, 2026-11-01.) Checked offline with the cheme the library CI pins (core v1.2.1,
8042b716; first written against 1.1.0, core c2a45135, and core main 1.2.0, same results): the
file translates into a DWSIM model for case `design` (13 units, 8 compounds, no recycle;
`cheme maturity`: `predictive.simulation-spec` ok), `cheme validate` 0 errors.

Simulated (13 steps): ammonia split S-101, evaporator E-101, SCR ammonia vaporiser E-108, air
compressor K-101, air split S-102, mixer M-101, burner R-101 (adiabatic conversion reactor,
reactions.yaml conversions, D-005), waste-heat boiler E-102, tail-gas heater E-103 (both sides),
economiser E-104, NOx junction M-102, tail-gas exchanger E-106 (both sides) and NOx gas cooler
E-107. Every spec repeats a design choice already in D-003 to D-011 or in
`scripts/hno3_balance.py` (outlet temperatures, efficiencies, pressure levels), ASSUMED as the
choice it repeats. Two lumpings, ASSUMED: the let-down from the 1600 kPa(a) liquid ammonia is put
on E-101 (to 600 kPa(a)) and on E-108 (to 1300 kPa(a)), since the flowsheet has no valve steps;
DWSIM mixes at the lowest inlet pressure, so the 10 kPa the concept balance gave M-101 is put on
R-101 (30 kPa in all, D-003). M-102 has no next simulated item, so its outlet S20 will be at
465 kPa(a) against 460 assumed (a deviation warning, not an input change).

Left out (`exclude`), and why:

- the cooler-condenser E-105, the weak-acid separator V-101 and pump P-101, the absorber C-101
  and the bleacher C-102: they form, carry or absorb aqueous nitric acid. The DWSIM route has no
  electrolyte package and refuses HNO3 with water outright (`cheme.process-sim-electrolyte`,
  checked: the full flowsheet does not translate), and the absorption is a reactive absorption
  with no model in core (D-008; core #315). E-105 holds the NO oxidation (NO_OX) and the
  weak-acid formation (NO_ABS) in one step, so the NO oxidation cannot be simulated without the
  acid; it stays a specification (D-007).
- the absorber is not a `component_separator` (the core ADR 0019 / 0024 pattern of a specified
  split). Checked against core 1.1.0: that unit takes one material inlet and two outlets and
  keeps every component's flow; C-101 has three inlets (nitrous gas, weak acid, process water)
  and forms HNO3 from NO, NO2, O2 and water, so no set of recoveries represents it, and its HNO3
  would trip the electrolyte refusal anyway. C-102 has two inlets. Representing the absorption
  as a specified unit would need either a flowsheet split into a mixer, a conversion reactor and
  a component separator (still refused while HNO3 meets water in DWSIM) or a core unit for a
  specified reactive separator; neither is done here (follow-up F-1).
- the tertiary reactor R-102: two material inlets (tail gas S27 and SCR ammonia S05), the DWSIM
  conversion reactor takes one; the flowsheet has no mixer for the ammonia injection (F-2). Its
  `mode: adiabatic` stays in the file for the boundary check.
- the NOx compressor K-102 and the tail-gas expander X-101: the machine train is drawn as energy
  streams between units (Q01 X-101 -> K-101, Q02 X-101 -> K-102, Q03 motor -> K-102). Core 1.1.0
  (and core main 1.2.0, same code) refuses an energy stream between two simulated units and a
  unit with two energy streams in one direction (`cheme.process-sim-unmapped`), so X-101 can never
  be simulated with this flowsheet and K-102 neither; K-101 is simulated with X-101 left out (its
  power goes to Q01). The specs of K-102 and X-101 are written and translate once the train is
  decoupled (checked on a scratch copy with Q01 and Q02 removed: 15 units, no error); F-3.

Streams from the excluded steps into the simulated part (S16, S19, S21, S25) are feeds with their
flowsheet values; streams into them (S05, S14, S20, S23, S27) are simulated outlets.

Against the scope asked for this change (absorber as a specified `component_separator`, NO
oxidation and the tail-gas expander simulated), three parts are not met, each checked on a
scratch copy of this process with cheme 1.1.0, core main 1.2.0 and core v1.2.1 (same result):
the absorber as a `component_separator` is refused twice (`cheme.process-sim-unmapped`: three
material inlets, the unit takes one; `cheme.process-sim-electrolyte`: HNO3 with water); E-105
taken into the simulation is refused (`cheme.process-sim-electrolyte`), so the NO oxidation is
not simulated; X-101 with K-101 left out instead is still refused (`cheme.process-sim-unmapped`:
two energy streams Q01, Q02 out of the expander). The refusal of HNO3 applies to the whole model
as soon as HNO3 and water are among its compounds, whichever unit carries them, so no unit
choice in this file gets the absorber in. Meeting the asked scope needs the flowsheet changes
or the core units of F-1 to F-3, which are left for review (below).

Property package: Peng-Robinson. The recorded selection (polar, no interaction parameters,
1150 kPa) recommends PSRK or PR/RKS with modified Huron-Vidal mixing; the route runs none of them
and methods.yml names Peng-Robinson as their substitute. The substitution is not recorded as
accepted: that is a reviewer's call, so `cheme.process-sim-method-not-recommended` stays a
warning (and `predictive.property-package` fails) until a person accepts it. Known weak spots of
the gas-phase model: NO2 dimerisation to N2O4 is not modelled (D-006 lumps it into NO2), which
matters most in the cold, high-pressure NOx gas (E-106, E-107); water condenses in E-107 (water
partial pressure about 10.3 kPa against 7.4 kPa saturation at 313 K, CoolProp), and the model
keeps the condensate in the one outlet as water without NO2 dissolving or acid forming; the
absorber tail gas S25 (0.4 mol% water at 1100 kPa(a), 303 K) is slightly above its dew point
(4.4 against 4.25 kPa), so DWSIM may show a trace of liquid in that feed (D-008's water content
is a round ASSUMED figure).

Consequence for `cheme maturity`: `predictive.simulation-spec` now passes; `predictive.coverage`
fails (eight steps excluded) and stays failing until F-1 to F-3. V-101 is no longer reported as
"equilibrium-stage, predictive, sourced" (the overstatement of D-012): excluded, it shows as
stream values, specified.
Spec provenance: D-003 states only the pressure levels (520/490, 1150/1130/1100, 105 kPa(a)) and
ranges (5-20 kPa per exchanger, 30 kPa over R-102); the intermediate pressures and per-item drops
in simulation.yaml are the constants of scripts/hno3_balance.py and are cited as such. The script
takes 20 kPa over R-102 (P_E103C 1070 -> P_R102 1050), not D-003's 30 kPa; the X-101 inlet (1040)
follows the script. Left open for review (no change to the balance numbers here).
`vapor_association_expected` is recorded true (NO2/N2O4 is physically expected) although the
association is not modelled; at 1150 kPa the method recommendation does not change.
Rejected: changing the flowsheet (valves, an injection mixer, decoupled machine energy streams)
in this change: it would alter the BFD/PFD and the utility accounting the LCI uses, and is a
design decision for review, not a simulation input.
Follow-ups: F-1 aqueous HNO3 and reactive absorption in core (core #315; a specified reactive
separator unit as an interim); F-2 an ammonia-injection mixer step ahead of R-102 in the
flowsheet; F-3 a shaft-coupled machine train in core's DWSIM translation, or per-machine energy
streams in the flowsheet with the shaft balance stated outside; then run `cheme process simulate
--check` and, after review, `--fill`.

## D-016 First DWSIM run of the gas-phase part (2026-11-01)
Decision: the gas-phase model of D-015 is run with `cheme process simulate` (core v1.2.1, DWSIM
9.0.5 in the core Docker image `cheme-dwsim:9.0.5`, Peng-Robinson) and its results are filled:
the outlet streams and duties of the 13 simulated steps are now `calculated` (origin
`simulated`) in `process/flowsheet.yaml`, and the run is recorded in
`process/simulation-run.json`. The run converged on the first attempt (no recycle, one solver
pass, no solver message) with the specs of D-015 unchanged; no spec, guess or exclusion was
added. Energy closure: R-101 on the formation basis 3e-5 kW (tolerance 9.9 kW), plant 9e-5 kW
(tolerance 402 kW).

Stream values removed before `--fill`, so that the simulation writes them (they were pasted from
`scripts/hno3_balance.py` or propagated, and would otherwise stay and be reported as
deviations): outlet temperatures of K-101 (S07, S08, S09), M-101 (S10), R-101 (S11), E-103 hot
side (S13), M-102 (S20) and E-106 hot side (S22); the intermediate pressures that D-003 does not
state (S10, S12, S13, S14, S20, S22, S26, S27; script constants, D-015); every propagated flow
and composition of the simulated outlets; and the duties Q01 (K-101), Q05 (E-102), Q06 (E-104),
Q08 (E-107), Q11 (E-101), Q12 (E-108). Kept as ASSUMED: the feeds, the design choices that are
also specs (outlet temperatures of E-101, E-108, E-102, E-104, E-107, the E-103 and E-106 cold
outlets; the pressure levels of D-003, D-009, D-011), and every value of the excluded part. The
flows and compositions downstream of the excluded part that `cheme process propagate` writes
(S15, S21, S28) were propagated again from the simulated values (numbers unchanged to the
fifth digit). BFD/PFD rebuilt and the LCI outputs rewritten (`cheme assess lca --write`).

Simulation against the concept balance (`scripts/hno3_balance.py`, D-010; the values the
flowsheet held before this run):

| item | balance script | DWSIM (PR) | deviation |
|---|---|---|---|
| S07 K-101 discharge temperature | 487.82 K | 487.78 K | -0.04 K |
| Q01 K-101 power | 12055.9 kW | 12056.6 kW | +0.01 % |
| S10 burner inlet temperature | 463.04 K | 462.14 K | -0.9 K |
| S10 burner inlet pressure | 510 kPa(a) | 520 kPa(a) | +2.0 % (a) |
| S11 burner outlet temperature | 1143.72 K | 1144.07 K | +0.35 K |
| Q05 E-102 waste-heat boiler | 23574.0 kW | 23590.3 kW | +0.07 % |
| E-103 tail-gas heater (no energy stream) | 15224.9 kW | 15315.7 kW | +0.60 % (b) |
| S13 E-103 process-gas outlet | 551.21 K | 549.95 K | -1.3 K |
| Q06 E-104 economiser | 5939.8 kW | 5890.0 kW | -0.84 % |
| HP steam export (Q05 + Q06) | 29513.8 kW | 29480.3 kW | -0.11 % |
| S20 NOx compressor suction pressure | 460 kPa(a) | 465 kPa(a) | +1.1 % (a) |
| E-106 tail-gas exchanger (no energy stream) | 4610.6 kW | 4710.5 kW | +2.2 % (b) |
| S22 E-106 NOx-gas outlet | 345.11 K | 344.58 K | -0.5 K |
| Q08 E-107 NOx gas cooler | 1768.1 kW | 2035.7 kW | +15.1 % (c) |
| Q11 E-101 NH3 evaporator | 4003.3 kW | 4113.0 kW | +2.7 % (d) |
| Q12 E-108 SCR NH3 vaporiser | 16.2 kW | 16.7 kW | +3.0 % (d) |
| mass flows of all simulated streams | | | 0.00 % |

Reasons for the deviations:

- (a) model convention, not a balance difference: DWSIM mixes at the lowest inlet pressure, so the
  10 kPa the script gives M-101 sits on R-101 (S11 is 490 kPa(a) in both) and M-102's outlet is
  at the separator-gas pressure 465 kPa(a) (both foreseen in D-015).
- (b) the script uses ideal-gas enthalpies (D-010); Peng-Robinson adds the pressure dependence of
  the heat capacity at 1.1 MPa(a) on the tail-gas side. E-106 also evaporates the trace of liquid
  water DWSIM finds in the absorber tail gas S25 (D-015: S25 is slightly above its dew point;
  `sim-exchanger-zones` reports the phase change). Not separated further in this run.
- (c) water would condense in E-107 at these conditions, and the script does not condense it.
  The run record does not report the vapour fraction of S23, so this is inferred from S22's
  composition, not read from DWSIM: y_H2O 0.00916 x 1130 kPa(a) = 10.4 kPa against about 7.4 kPa
  saturation at 313 K. Rough estimate, ASSUMED
  (round numbers, not a DWSIM output): S22 carries about 6750 kmol/h with 0.92 mol% water; at
  1130 kPa(a) and 313 K the saturated gas holds about 0.65 mol% (7.4 kPa, D-015), so about
  18 kmol/h condense, about 0.21 MW at about 43 kJ/mol, most of the 0.27 MW difference; the rest
  is again the real-gas heat capacity. The condensate stays in the one outlet S23 as pure water:
  in the plant it would take up NO2 and form weak acid, which neither model represents (D-015).
  The script's E-107 duty is the less complete figure; the absorber's cooling duty, which the
  script closes against it (D-010), is not re-balanced here.
- (d) property methods: the script takes liquid and vapour ammonia from CoolProp (a reference
  equation of state for ammonia); DWSIM takes them from Peng-Robinson, which is not qualified for
  liquid ammonia (below). The CoolProp figures are the better ones; the 2.7 % on E-101 is a
  property-method difference, not a balance error. The let-down lumped into E-101 and E-108
  (D-015) does not change the duty (an isenthalpic valve ahead of the evaporator gives the same
  total).

Property package, qualification status: unqualified for this mixture. Core's
`thermodynamics/methods.yml` benchmarks Peng-Robinson only for N2/O2/Ar (air separation) and NRTL
only for ethanol/water; nothing for NH3, H2O, NO, NO2 or N2O together with air (core #315).
`cheme process props --coverage` confirms that no package of core covers any stream here, and
`cheme maturity` fails `predictive.property-regime` and `predictive.property-package` (the
substitution of PR for PSRK / PR-MHV of D-015 is still not accepted by a reviewer). The
simulated values are therefore a consistency check of the concept balance with a second,
independent property method, not a qualified prediction. Formation enthalpies: DWSIM's (ChemSep)
differ from the ATcT values core falls back on by up to 839 kJ/kmol (NO); the burner reaction
heat differs by 88 kW, within the data tolerance (444 kW); no `dHf_298` is declared in
`process/materials.yaml` yet.

Findings left open (no change in this run):

- `cheme.process-sim-utility-level` (warning) on E-104: the economiser heats boiler feed water
  (378 K, D-011), but its energy stream Q06 goes to the HP steam terminal HPS, which declares
  673 K; the check therefore reports a level E-104's 453 K outlet cannot reach, and
  `predictive.exchangers` fails. A boiler-feed-water terminal (or one HP steam system terminal
  with the BFW inlet) would fix the declaration; it changes the flowsheet, the PFD and the LCI
  utility accounting, so it is left for review.
- no `min_approach` declared for E-103 (least approach 90 K) and E-106 (30 K) (info).
- the shaft balance: Q01 (K-101) is now simulated (12056.6 kW) while Q02 and Q03 stay the
  script's values computed with 12055.9 kW; 0.7 kW, below the balance tolerance.
- the absorber cooling duty Q09 and the CW total stay the script's. Q09 is coupled to Q11, not
  only to E-107: the script sets Q09 = absorber heat 14627.2 kW less its E-101 duty 4003.3 kW
  (10623.9 kW). With the simulated Q11 (4113.0 kW) the C-101 duties now add up to 14736.9 kW,
  about 110 kW (0.75 %) above the stated absorber heat, so CW is about 110 kWh/h high. This is
  within the balance tolerance and is left until the absorber is re-balanced (C-101 is in the
  excluded part). The LCI cooling-water output
  moves from 46741 to 47009 kWh/h (+0.6 %) through E-107 only; HP steam export from 29514 to
  29480 kWh/h (-0.1 %).

Checks run: `cheme process simulate --check` (converged; afterwards no stale value and no
deviation), `cheme process propagate --check`, `cheme validate` 0 errors / 0 warnings,
`cheme fmt`, `cheme assess lca --check` (current after `--write`), `cheme maturity` (above).
Reason: D-015 prepared the inputs on a machine without DWSIM; this is the run it left open.
Rejected: tuning specs, or treating the simulated values as better than the script's where the
simulation is the weaker model (ammonia enthalpies, the undrained E-107 outlet); the script stays
the balance of the excluded acid section. By convention the flowsheet (and through it the LCI:
feed:LPS from Q12, CW from Q08) carries the run's outputs for every simulated step, including
Q08, Q11 and Q12; the script figures stay in the table above as the reference, and for the
ammonia duties they are the better values.
Note: the header comment of `process/simulation.yaml` was edited after the run (no spec changed),
so its file hash differs from the input fingerprint in `process/simulation-run.json`; the
semantic model fingerprint is unchanged (`cheme validate` reports no stale run).
Follow-ups: the open items above, and F-1 to F-3 of D-015 for the excluded part.

## D-017 First P&IDs: sheet split, numbering, line sizes (2026-11-05)
Decision: six P&ID sheets drafted from the PFD, one per section of the flowsheet with the
burner and the absorber kept apart from their machines:
P-01 ammonia and air supply (E-101, K-101), P-02 burner and steam raising (M-101, R-101, E-102),
P-03 heat recovery and condenser (E-103, E-104, E-105, V-101, P-101A/B), P-04 NOx gas compression
(K-102, E-106, E-107), P-05 absorption and bleaching (C-101, C-102), P-06 tail gas and expander
(E-108, R-102, X-101). E-108 is drawn on P-06 with the SCR dosing it feeds. Every sheet is
hand-maintained; `scripts/draft_P-0n.py` (with `scripts/pid_common.py`, authoring API) wrote the
first revision and is provenance only, as in hda-1.
Numbering: equipment tags of the PFD; lines `<fluid code>-<n><nn>` and instruments `<letters>-<n><nn>`
with n the sheet the item starts on (codes in the header of `piping/line-list.yaml`); a line on two
sheets keeps its number and is listed once.
Line sizes: `scripts/line_sizing.py` (run with `cheme run`) sizes every PFD stream by velocity on
the design case, ASSUMED first-pass values: gas 20 m/s below 1000 kPa(a) and 15 m/s above (ideal
gas), the burner gas 30 m/s, liquids 1.5 m/s (1.0 m/s on letdown) at round ASSUMED densities
(liquid NH3 617, 42 % acid 1260, 60 % acid 1360 kg/m3); utilities at 2-2.5 m/s (water) and
30 m/s (steam); relief, blow-off and vent lines are placeholders. The air intake (DN1800) and the
stack line (DN2000) are ducts in practice.
Drawing: the sheets meet the drawing standard of the `drawing-clean` gate with no accepted
finding (no crossing at all: the sheet split and the connector edges were chosen for it);
off-page connectors sit on the sheet edges, process inflows left and outflows right, except the
tail gas leaving P-04 to the right and entering P-03 from the top, and the process water and
chilled water of P-05, which enter from the top so that the six absorber connections on the left
keep their spacing.
Reason: the PFD blocks are a first guess for the split (skill `pid-draft`); one sheet for the
absorber and the NOx compressor together forms a closed loop on the sheet (K-102 -> C-101 -> C-102
-> bleacher gas back to K-102) that cannot be drawn without crossings, so K-102 has its own sheet.
Supersedes the last sentence of D-013 (no line or instrument list yet).
Rejected: a utilities sheet (the interfaces are few and drawn as battery-limit connectors on each
sheet; the cooling-water, chilled-water, steam and BFW systems are outside the boundary, D-001).

## D-018 Machines, spares and relief on the first P&IDs (2026-11-05)
Decision:
- The machine train (K-101, K-102, X-101, motor; D-011) is one vendor package: machine
  protection, lube oil, seals and the surge maps are the package's; the plant sees one train trip
  (C&E I-602) and the two anti-surge controllers (amended by D-024: the plant's own K-102
  full-recycle time trip I-401 is a second cause of that one train trip; amended by D-025: the
  XV-610 uncommanded-closure trip I-603 is a third). K-101 has inlet guide vanes (FV-107, the load
  setter) and an anti-surge blow-off to atmosphere through a silencer (UV-110, SL-114): air is not
  worth recycling. K-102 has an anti-surge recycle (UV-401) taken before E-106 (a hot bypass),
  suited to start-up and trips; continuous turndown recycle should be cooled (open point).
- The expander has an inlet trip valve XV-610 (train trip, against overspeed) and the absorber
  pressure valve PV-611 in front of it (D-019). An expander bypass for start-up is not drawn yet
  (open point with the train vendor).
- The weak-acid pump is spared: P-101A (the PFD's P-101) and P-101B, one running.
- Relief (`piping/special-items.yaml`): one valve per pressure system, set at the lowest design
  pressure of the system (D-013), ASSUMED until the MAWPs are known: PSV-105 on the evaporator
  (17 barg, to the ammonia relief header), PSV-111 on the K-101 discharge for the air side of the
  low-pressure system up to the gauze (6 barg, air to atmosphere; narrowed by D-021, which adds
  PSV-316 for the nitrous gas side and PSV-616 for E-108; superseded by D-022 item 1: PSV-111
  now protects the K-101 discharge up to CV105 only), PSV-404 on the
  K-102 discharge for the whole high-pressure system to the X-101 inlet (12 barg, nitrous gas to a
  NOx vent stack, never to grade), PSV-215 on the HP steam (44 barg). These systems have no
  isolation valve inside them other than check valves and the trip valves at their ends. The
  relief study (cases, loads, orifices, the K-101 settle-out pressure against the 6 barg set) is open.
Reason: usual practice for a dual-pressure plant on one train (skill `control-loops`, gas movers);
ammonia and nitrous gas are toxic, so their relief goes to a header or vent stack.
Rejected: a PSV per item (the systems have no isolation valves; a valve per item would be
unprotected by nothing it adds).

## D-019 Control and safeguarding design of the first P&IDs (2026-11-05)
Decision (all PROPOSED, for the HAZOP; files: `control/loops.yaml`, `control/cause-effect.yaml`,
`control/sequences.yaml`, `control/philosophy.md`):
- Air leads, ammonia follows: the load is set on the air (FIC-107); the ammonia vapour is ratioed
  to the primary air (FFIC-201 with FI-202 as the wild flow, design ratio 0.0656 kg/kg = 10.0 mol%
  NH3, D-005; setpoint clamp 0.07 kg/kg ASSUMED).
- The ammonia-air mixture is protected by trips independent of the ratio loop: FFZ-205 (ratio
  high-high on its own NH3 flow element, with FZ-206 on its own air flow element), FZ-206 (air
  low-low), TZ-207 (gauze temperature low-low: flame-out with NH3 slip, ammonium nitrate in the cold
  end; and high-high), and the train trip; each closes two ammonia trip valves XV-203 and XV-204
  (in series, through US-209 and TZ-207 on the drawing; the C&E gives the full effects) and the
  liquid ammonia XV-101. The NH3 analyser AI-210 is a cross-check only (composition analysers are
  avoided in safety functions). The trip point of I-201 is not stated: it needs the lower
  flammability limit of NH3 in air at 520 kPa(a) and 462 K (open input O-7).
- Other trips: I-101 E-101 level high-high (liquid carry-over), I-301 V-101 level low-low (stops
  P-101A/B), I-501 C-101 sump level low-low (XV-507 against gas blow-by from 1130 to 500 kPa(a)
  into C-102), I-601 R-102 inlet temperature low-low (stops the SCR ammonia, XV-602). No trip acts
  on a control valve, and no trip shares a sensor with a loop. Some trips share a sensor with
  another trip (amended by D-024, D-025): TZ-207 is the cause of I-203 (low-low) and I-204
  (high-high), FZ-206 is shared by I-201, I-202 and I-401, and ZSC-610 by I-401 and I-603;
  their independence is a HAZOP / LOPA question (O-9). Delays, latching and reset ASSUMED; SILs and
  voting are the HAZOP / LOPA's.
- R-102 inlet temperature by a bypass of the E-103 tail-gas side (TIC-301, TV-301): the hot gas
  flow through E-103 stays constant. The absorber pressure by back-pressure control at the X-101
  inlet (PIC-611), the acid strength by the process water (FIC-505) and the tail-gas O2 by the
  secondary air (FIC-509), trimmed by the operator from AI-514 and AI-512; the SCR ammonia on flow
  (FIC-603), trimmed from the stack NOx AI-614. Analyser cascades are left for detail design.
- Fail positions (drawn F.C./F.O. on the sheets): closed for every ammonia valve (XV-101, LV-102,
  FV-201, XV-203, XV-204, XV-602, FV-603), the chilled-water PV-104 (the evaporator pressure falls,
  lean), the level valves between pressure levels (LV-305, LV-506, LV-510, XV-507), TV-301 (all
  tail gas through E-103, away from the SCR low-temperature limit), TV-604 and XV-610; open for the
  air guide vanes FV-107 (full air dilutes the mixture), the anti-surge valves UV-110 and UV-401,
  the process water FV-505 and secondary air FV-509 (absorption kept, the safe side) and PV-611
  (no pressuring of the HP system against PSV-404).
- Setpoints that are a design-case value quote the stream (S03, S05, S06, S09, S24, S27, S28); the
  levels (50-60 %), surge margins (10 %) and start-up rates are ASSUMED.
Reason: the ammonia-air ratio and burner safety are the hazards the tech skill
(`tech-heavy-chem-nitric-acid-and-fertilizers`) names first; the layers follow skill
`control-safeguarding-and-interlocks` (basic control, alarm, trip, relief).
Rejected: a ratio trip from the analyser (less reliable than flow measurements); throttling the
hot nitrous gas around E-103 (an alloy valve at 793 K).

## D-020 Utility interfaces and packages on the first P&IDs (2026-11-05)
Decision: the E-102 steam side is a boiler package (steam drum, circulation, BFW level control,
drum and superheater relief); the sheets show its interfaces (BFW from E-104, HP steam to export,
PSV-215). The chilled-water loop between the C-101 upper coils and the E-101 tubes (D-011) has its
circulation pump and expansion in a chilled-water package, not drawn; the cold supply CHS-111 runs
E-101 -> C-101 coils and the warm return CHR-112 C-101 coils -> E-101 (codes as corrected by D-021). C-101 coil connections are ASSUMED: cooling water on the lower trays
(CWS-506/CWR-507), chilled water on the upper trays. The C-102 acid cooling (Q10, 1.6 MW) has no
exchanger in the equipment list yet and is not drawn. A heat source for E-101 at start-up, before
the absorber makes heat, is open.
Reason: keep the first issue to the equipment of the PFD; packages and utilities come with their
vendors (S2-type open inputs).

## D-021 Corrections from the engineering review of PR #368 (2026-11-05)
Decision (all PROPOSED; drawn on the sheets unless said deferred):
1. Start-up air path (SEQ-START-BURNER). With no expander bypass the only path from K-101 to the
   stack runs through X-101, so step S1 now opens XV-610 and puts PIC-611 in auto at a reduced
   absorber pressure (600 kPa(a), ASSUMED) before the air is raised, and UIC-401 in auto is a
   permissive. An expander bypass (start-up, expander trip, holding the absorber pressure) is
   deferred to the train vendor: open point O-9.
2. E-108 relief and temperature. PSV-616 (17 barg, to the ammonia relief header) on NV-601
   upstream of XV-602 for a blocked outlet with LP steam on and for fire; E-108 design temperature
   raised from 75 to 175 degC (LP steam saturated at about 148 degC + 25 K, ASSUMED). A steam
   shutoff on I-601/I-602 is deferred, not added: TV-604 is a control valve (no trip acts on a
   control valve, D-019) and a separate steam block valve with its own trip is for the HAZOP to
   decide against the PSV (O-9).
3. Relief of the low-pressure system. The cases are listed per device in
   `piping/special-items.yaml`. PSV-111 keeps only the K-101 discharge up to the check valve
   CV105 (blocked outlet of K-101); its take-off was moved upstream of CV105 in D-022. PSV-316
   (6 barg, NX-304 on P-03, to the NOx vent stack) protects everything downstream of CV105 (the
   air piping PA-105 after CV105, PA-106, M-101, R-101) and the nitrous gas side from the gauze to
   the K-102 suction, C-102 included through BG-503, against: E-102 tube rupture
   (44 barg steam side against 6 barg, the 10/13 rule is not met, so it is credible), E-104 tube
   rupture (BFW 44 barg), E-103 tube leak (12 barg tail gas, 12 > 6 x 13/10), gas blow-by from
   C-101 into C-102 (I-501 is the trip, PSV-316 the relief), back flow from the HP system past a
   passing CV401 on a K-102 trip, and fire on V-101. No relief is counted through the gauze or a
   control valve. Whether the E-102 rupture needs a second device close to E-102 (rupture
   dynamics) and the loads are for the relief study (O-8).
4. Chilled-water codes corrected: CHS-111 is the cold supply E-101 -> C-101 coils, CHR-112 the
   warm return C-101 coils -> E-101 (through PV-104); sheets, lists and connector texts follow.
5. Every drawn line carries its number and DN label; the P-06 connector of NL-103 names its
   source (storage via P-01).
6. Low findings: I-301 and I-601 latch with manual reset like every other trip; the measuring
   lines of PI-503, LIC-510 and TI-208 leave their vessels level with the bubble; P-101A/B
   discharge from the side nozzle of the pump symbol; title blocks give 6 sheets and one plant
   section name per PFD block. Thermal relief of liquid ammonia blocked in between fail-closed
   valves (NL-101 between XV-101 and LV-102; NL-103 between the P-01 battery limit and E-108) is
   deferred to the relief study and the HAZOP (O-8, O-9), not drawn.
Reason: findings of the independent review of PR #368, each reproduced by two reviewers.

## D-022 Second review round of PR #368: PSV-111 boundary, start-up order, E-108 rupture (2026-11-05)
Decision (PROPOSED):
1. PSV-111 takes off between K-101 and the check valve CV105 (P-01), so CV105 separates it from
   the nitrous gas side; it protects the K-101 discharge up to CV105 only, against a blocked
   outlet. Everything downstream of CV105 (PA-105, PA-106 to C-102, M-101, R-101) belongs to the
   PSV-316 system, set at the same 6 barg, so a nitrous gas case is relieved by PSV-316 to the NOx
   vent stack. A passing CV105 that would let nitrous gas back to PSV-111 (air to atmosphere) is
   a HAZOP question (O-9); routing PSV-111 to the NOx vent stack is the alternative if the HAZOP
   does not accept the check valve as the boundary.
2. SEQ-START-BURNER reordered: S1 sets PIC-611 (X-101 inlet pressure, 600 kPa(a) ASSUMED) in
   auto with XV-610 closed and PIC-611 in manual as permissives; S2 opens XV-610 and raises the
   air, and FZ-206 above its trip point is the S2 -> S3 transition. I-202 is no start permissive:
   it is bypassed automatically during S1-S2 (timer 15 min, ASSUMED; C&E bypass field) and is in
   the abort only once S2 is complete (timer and abort gating restated in D-023 item 2). K-102 runs on full hot recycle at most 15 min from train
   start (ASSUMED, vendor); the S1/S2 timeouts cannot hold a limit counted from train start, so
   D-023 adds the trip I-401 that does (corrected in D-023). S6 ramps PIC-611 back to its design
   1040 kPa(a) and completes only there. The abort now also trips on I-101 and I-602 and closes
   XV-101; the scope lists K-102, X-101, C-101 and R-102.
3. E-108 tube rupture (NH3 at up to 17 barg into the LP steam shell, LP header about 3.5 barg):
   the 17 barg design pressure is taken for both sides of E-108 (ASSUMED), so the 10/13 rule is
   met for the exchanger. NH3 entering the LP steam header (back through TV-604) and the condensate
   return (through ST605) on a rupture is not protected yet: a check valve on LS-604, NH3
   detection on CD-605 with an isolation valve, or a shell-side relief are the options for the
   relief study and the HAZOP (O-8, O-9). Not drawn in this issue.
Reason: findings of the round-3 independent review of PR #368, each confirmed by two reviewers.

## D-023 Round-4 review of PR #368: K-102 recycle limit, start-up bypasses, low-flow ratio (2026-11-06)
Decision (PROPOSED):
1. K-102 full hot recycle limit. The limit (15 min from train start, ASSUMED, vendor) is held by
   a new trip I-401 (C&E, sheet P-04): the train running with XV-610 closed or FZ-206 below its
   low-low point for 15 min (on-delay, ASSUMED) trips the train through US-612, and I-602
   follows. The only forward path is through PV-611 and X-101 (no expander bypass, D-021), so
   full recycle lasts until the gas passes PV-611, which FZ-206 above its trip point proves (end
   of S2). The timer starts when the train starts against a closed XV-610, so it counts from train
   start, not from the sequence start, and it also covers a loss of forward flow in operation
   (timer, inputs, permissives and the hot restart restated in D-024 items 1 and 2).
   SEQ-START-BURNER gets the permissive "train started less than 4 min ago" and shorter timeouts
   (S1 3 min, S2 8 min; 4 + 3 + 8 = 15, ASSUMED), so a normal start stays inside the limit and the
   trip is the backstop. TI-402 gets a high alarm (setting the vendor's) that warns the operator;
   it is not part of the trip. Rejected: relying on the operator and the S1/S2 timeouts (they
   count from the sequence start, and a timeout aborts only the ammonia, not the train); a
   temperature trip on TI-402 (it needs a setting only the vendor can give, and the stated
   limit is a time).
2. One convention for the start-up bypasses of SEQ-START-BURNER. I-202 (no air before S2) and
   I-203 (cold gauze before S5) are both bypassed automatically from the sequence start; a
   bypassed trip reads as not tripped (restated in D-024 item 3: the bypass masks the cause at
   the trip's latch only); the operator resets their latches under the bypass in S1
   (S1 completes only with both reset), so a latch from an earlier trip cannot fire when the
   bypass ends; neither is a reset condition of the sequence (an I-203 latched on a cold gauze
   no longer blocks the restart); each enters the abort once its bypass is removed (step complete
   or bypass timer). I-202 timer 11 min from the sequence start (S1 + S2 timeouts), I-203 timer
   5 min from the opening of XV-203/XV-204 in S5 (ASSUMED, burner vendor), S5 timeout 5 min to
   match. The C&E I-203 bypass now names S5 (the step that removes it), not S4.
3. I-201 at low flows: FFZ-205 evaluates the ratio only above an NH3 flow cutoff (2 % of the
   design NH3 flow S03, ASSUMED); below it the ratio reads 0 (no ammonia, not tripped), so I-201
   is defined and reset in S1-S2 with no air. Above the cutoff, air below the FZ-206 measuring
   range or a bad-quality signal reads as ratio high-high, so a low air never makes the ratio
   look lean (C&E logic field). Failure of the NH3 input and of FZ-206 for the other trips:
   D-024 item 5.
4. Cross-references: the PA-105 line-list note gives the flow order (T107, T108/PSV-111, CV105,
   T106); the D-018 relief bullet points to D-022; O-9 names S2 for X-101 on cold air; the P-01
   and P-02 relief notes cite D-022; the PSV-316 relief case names FV-509 on PA-106, which
   isolates nothing (C-102 stays connected through BG-503).
Reason: findings of the round-4 independent review of PR #368; items 1 and 2 were each
confirmed by two reviewers (the PIC-611 dead-spool point of item 1 was rated plausible, not
confirmed: I-401 counts until forward flow, so it holds either way; the I-202 latch point of
item 2 fails safe, a nuisance abort), items 3 and 4 were checked against the files here.

## D-024 Verification of the round-4 fixes of PR #368: I-401 timer, burner relight, bypasses, trip inputs (2026-11-06)
Decision (PROPOSED; amends D-018, D-019 and D-023 where they point here):
1. I-401 timer. An on-delay restarts from zero whenever its condition clears, so it neither held
   a limit "from train start" nor survived a flicker of FZ-206 about its trip point in S2.
   I-401 is now a retentive timer: it accumulates the time the train runs with XV-610 closed
   or FZ-206 below its low-low point and trips at 15 min (ASSUMED, O-9). A short return of
   forward flow only pauses it; it resets to zero only after 10 min of unbroken forward flow
   (ASSUMED: K-102 back at its forward-flow temperature, train vendor's, O-9) or a train stop
   of at least 60 min (amended by D-025: a shorter stop keeps the accumulated time).
   The limit is the time on full recycle since K-102 last ran at its forward-flow temperature
   or cooled down stopped; at a train start against a closed XV-610 after forward-flow
   operation or a cool-down that is the time since train start.
2. Starts and restarts. SEQ-START-BURNER is only for a train just started against a closed
   XV-610. It has two permissives: the train-start time of US-612 below 4 min and the I-401
   accumulated time below 4 min, which are the same at such a start. The new
   SEQ-RESTART-BURNER relights the burner on a running train that still has forward flow
   (after an abort in S3-S6 or a burner trip in operation): XV-610 stays open and PIC-611 in
   auto, so K-102 never goes back to full recycle. It runs a purge at the light-off air rate and
   pressure, then ignition, ammonia and load up (R1-R4, the same light-off as S4-S6). A train
   without forward flow (an abort in S1-S2, F-AIR) is stopped and started again before
   SEQ-START-BURNER, and I-401 trips it if the operator does not stop it (after F-AIR, I-603
   trips it, D-025). The stop does not reset the I-401 time before its cool-down time, so the
   I-401 permissive of SEQ-START-BURNER blocks the burner start of a train restarted with a
   high carried time (D-025), not the train start; such a train is kept stopped for the
   cool-down before a new train start (amended by D-026). After F-AIR in operation (forward
   flow unbroken for at least 10 min, the I-401 timer reset) I-603 trips the train within
   seconds, so the carried I-401 time is small and the permissive does not force a cool-down;
   the cool-down applies when the I-401 time is high, as after minutes on full recycle in
   S1-S2, also after an F-AIR within the first 10 min of forward flow (S3, S4) (D-026). The cool-down time, a train-start inhibit and the other
   restart rules of a hot train are the train vendor's (O-9).
   Rejected: closing XV-610 on a running train to re-run SEQ-START-BURNER. That would put a
   hot K-102 back on full recycle for no purpose.
3. Start-up bypass definition. A bypass of I-202 or I-203 masks the cause at the input of that
   trip's own latch only. While it is on, the latch cannot be set and can be reset although the
   cause is still there (no air, a cold gauze). A latch already set is not hidden, so "I-202 /
   I-203 reset" in S1, and "I-203 reset" in R1, proves the latch is reset (I-202 is not
   bypassed in SEQ-RESTART-BURNER, item 4; D-025). The shared input FZ-206 and its low-low
   state are not bypassed, so I-201 and I-401 keep their FZ-206 leg in S2. "A bypassed trip
   reads as not tripped" (D-023) is withdrawn. The philosophy names this as the one exception
   to "reset after the cause is cleared".
4. Bypass removal. Both start-up bypasses are also removed automatically when their sequence
   aborts (C&E bypass fields), and I-203's when its sequence ends. Every step timeout aborts,
   so the I-203 bypass cannot last longer than the sum of the step timeouts up to the ammonia
   step: 51 min in SEQ-START-BURNER, 50 min in SEQ-RESTART-BURNER (R1 30 min, ASSUMED with
   its basis in D-025, + R2 15 + R3 5 min). It is never applied outside
   these two sequences. The I-202 bypass applies only in SEQ-START-BURNER; in
   SEQ-RESTART-BURNER I-202 is a permissive.
5. Trip inputs fail safe. An NH3 input of FFZ-205 below its range or of bad quality trips I-201
   at any flow (NAMUR NE 43 levels, ASSUMED), so the NH3 cutoff is only taken from a healthy
   signal. FZ-206 below its range or of bad quality reads low-low for I-202 and I-401 and ratio
   high-high for I-201. Failures inside the range are not seen by the trips: an NH3 signal
   stuck low or a FZ-206 stuck high. They get deviation alarms against the control transmitters
   on the same lines (FFZ-205 against FFIC-201, FZ-206 against FI-202; bands ASSUMED,
   control/loops.yaml). A stuck-high FZ-206 is also backed up by the ZSC-610 leg of I-401, and
   a stuck-low NH3 signal by I-204 and AI-210. Voting is the HAZOP / LOPA's (O-9).
6. I-401 inputs drawn. A closed-position switch ZSC-610 on XV-610 (P-06) and FZ-206 (P-02) go
   into US-612; I-401 moves to sheet P-06, where its logic is. Cross-sheet trip signals are
   given by the sheet notes and the C&E, as the train trip to US-209 already is: the P-02 note
   names FZ-206 to US-612, and the P-06 note names I-401 and its inputs. On P-06 the XV-610
   F.C. mark and the PV-611 tag moved to clear the ZSC-610 measuring line.
7. TI-402 high alarm. It is an alarm entry of the UIC-401 loop (control/loops.yaml, setting the
   vendor's, O-9) with its operator response, and UIC-401 lists I-401. The P-04 note names
   I-401 as the limit and the TAH as its warning (amended by D-025), as the AI-210 precedent
   shows its alarm in loops.yaml and not by its tag.
8. F-AIR. On loss of instrument air XV-610 fails closed with the motor running. The package
   protection does not see that, so I-401 (or the operator) trips the train, and F-AIR now
   lists I-401 (amended by D-025: I-603 trips it first and holds XV-610 closed).
Reason: the verification of the round-4 fixes found that the records claimed more than the
logic did: the timer from train start, the bypass meaning, the abort without bypass removal,
the undrawn inputs and the undefined alarm. Each fix makes the protection work as stated, not
only the text.

## D-025 Review of the D-024 fixes of PR #368: hot restart, XV-610 after air loss, wording (2026-11-06)
Decision (PROPOSED; amends D-018, D-019 and D-024 where they point here):
1. I-401 over a train stop. Resetting the timer on any train stop gave a hot K-102 a fresh
   15 min after each stop and restart (an S2 abort at about 11 min, then a new start: about
   26 min in all). The timer now resets on a stop only when the train has stayed stopped for
   60 min (ASSUMED: K-102 cooled down, train vendor's, O-9); a shorter stop keeps the
   accumulated time, and a train restarted hot trips when it reaches 15 min. The I-401
   permissive of SEQ-START-BURNER (accumulated time below 4 min) thereby blocks the burner
   start of a train restarted with a high carried time, and the limit holds across a stop and
   restart as stated (amended by D-026: it does not block the train start, and after F-AIR in
   operation after at least 10 min of unbroken forward flow, which I-603 trips within seconds,
   the carried time is small and the permissive does not force a cool-down).
2. XV-610 after loss of instrument air. XV-610 fails closed on air loss but its solenoid stays
   energised, so it would reopen by itself when the air returns, with PIC-611 possibly wound up
   and PV-611 open, before any sequence or permissive. Accepting that was rejected: it breaks
   the S2 rule that XV-610 opens only with PIC-611 in control. New trip I-603 (P-06): ZSC-610
   shows XV-610 closed while US-612 commands it open, with the train running, for 30 s
   (ASSUMED, longer than the valve takes to leave its seat; valve vendor, O-9), trips the
   train; I-602 follows and keeps XV-610 closed until reset, so the stop and new start that
   F-AIR and D-024 item 2 prescribe are enforced (amended by D-026: once XV-610 has left its
   seat the trip acts after a 2 s confirmation, the 30 s is for the opening stroke only). It uses the drawn ZSC-610 signal into US-612; nothing
   new is drawn. ZSC-610 is shared with I-401 (O-9); a broken ZSC-610 wire defeats I-603, and
   I-401 with its FZ-206 leg remains behind it. I-603 is a permissive and an abort cause of
   both burner sequences, like I-401.
3. Reset exception. The philosophy and D-024 item 3 now say the I-202 latch is reset under its
   bypass in S1 of SEQ-START-BURNER only, and the I-203 latch in S1 or R1; in
   SEQ-RESTART-BURNER I-202 has no bypass and is a permissive (C&E).
4. Sensor sharing. D-019 now says that no trip shares a sensor with a loop, and names the
   sensors shared between trips: TZ-207 (I-203, I-204), FZ-206 (I-201, I-202, I-401) and
   ZSC-610 (I-401, I-603).
5. R1 timeout of SEQ-RESTART-BURNER, 30 min, ASSUMED: the PIC-611 ramp from 1040 to
   600 kPa(a) at the ASSUMED 20 kPa/min takes about 22 min, the purge 5 min after it, plus a
   few minutes for the air step; the ramp is the train vendor's (O-9).
6. P-04 note. It credited the TI-402 TAH with limiting the K-102 hot recycle; it now says the
   recycle is limited by I-401 and the TAH warns before it.
Reason: the review of the D-024 fixes found a limit that a stop and restart escaped, a trip
valve that could reopen with no command, and text that disagreed with the C&E.

## D-026 Review of the D-025 fixes of PR #368: I-603 timing, hot train start (2026-11-06)
Decision (PROPOSED; amends D-024 item 2 and D-025 items 1 and 2 where they point here):
1. I-603 timing. As an on-delay of 30 s on "XV-610 closed while commanded open", I-603 let
   XV-610 reopen by itself after an air dip or a solenoid drop-out shorter than 30 s, with
   PV-611 failed open and PIC-611 wound up: the case D-025 item 2 was written to stop. The
   30 s basis covers only the opening stroke in S2. I-603 now has two branches in the US-612
   logic, both on the drawn ZSC-610 signal (nothing new drawn, no new instrument): once
   ZSC-610 has shown XV-610 off its closed seat after the open command, XV-610 back on its
   seat trips the train after a 2 s confirmation (ASSUMED: against contact bounce at the seat
   early in the opening stroke, a loose terminal or vibration, which would otherwise trip the
   train spuriously on one closed-position switch; shorter than XV-610 takes to leave its seat
   again when air returns, and far inside the 15 min before K-102 could overheat on full
   recycle; the XV-610 valve vendor's, O-9); XV-610 not off its seat 30 s after the open
   command (a valve that fails to open) trips it after the delay (ASSUMED, the XV-610 valve
   vendor's, O-9). An air dip during that opening window only delays an opening the operator
   has commanded with PIC-611 in auto. Left for the HAZOP (O-9): a dip too short to bring
   XV-610 onto its seat, which ZSC-610 (a closed-position switch only) does not see.
2. Owner of the I-603 delays (30 s opening stroke, 2 s confirmation): the XV-610 valve vendor
   (stroke), in the C&E, the instrument list, the philosophy and O-9 alike.
3. Hot train start. The I-401 permissive blocks only SEQ-START-BURNER, not the train start. A
   train restarted within the 60 min cool-down with a high carried I-401 time (near or above
   the 4 min of the permissive) cannot clear it while running (the time only grows against
   the closed XV-610; the forward flow that would reset it needs S2) and ends in an I-401
   trip; the 15 min limit holds, so this is operability, not safety. The records now say so,
   and that the operator keeps such a train stopped for the cool-down before a new train
   start. After F-AIR in forward-flow operation (forward flow unbroken for at least 10 min, the
   I-401 timer reset) I-603 trips the train within seconds of XV-610 reaching its seat, so the
   carried I-401 time is small, the permissive holds after a new train start and
   SEQ-START-BURNER runs with no cool-down; the same holds after an abort in S1-S2 with little
   time on full recycle. An F-AIR within the first 10 min of forward flow (S3, S4) still
   carries the S1-S2 full-recycle time, and the permissive may then force the cool-down. A train-start inhibit of a hot train is not
   added here: it is the train vendor's start logic (O-9).
Reason: the review of the D-025 fixes found a reopening race inside the I-603 delay, two owners
named for the same ASSUMED delay, and wording that read as if the burner start could be held
with the train running. The final review found that the branch without delay tripped the train
on any momentary false "closed" of the one switch (hence the 2 s confirmation), that the records
claimed a cool-down after F-AIR that the I-401 basis does not need, and abort notes that tied the
I-401 permissive to the train start.

## D-027 Aspen Plus cross-check of the DWSIM model (2026-12-15)
Decision: the design case is solved a second time in Aspen Plus V14 as a cross-check (core ADR 0110, ADR 0112), not as the plant's simulator. Every stream value stays the DWSIM run's.
- Model: `process/aspen/nitric-acid-1.inp`, drafted by `cheme process aspen-input` from the same translated model DWSIM gets (core ADR 0109, ADR 0112), and `process/aspen/nitric-acid-1.bkp`, written from it by Aspen's batch engine (`aspen nitric-acid-1.inp /mmbackup`), with the user name removed from its header. Property method PENG-ROB with Aspen's own binary parameters (EOS-LIT). The burner as `RSTOIC`, the two-stream exchangers as heater pairs joined by heat streams; absorption, oxidation and the expander train stay with the excluded steps, so Aspen's flowsheet holds no cycle and needs no tear. Drafted, not reviewed by an engineer: it is a check on the DWSIM model, and the record names it as such.
- `process/simulation.aspen-plus.yaml` writes the feeds, leaves out the steps DWSIM leaves out (the same `exclude:`, whose outlets are boundary feeds with the plant's values), and reads back every value the design case does not author. `cheme process crosscheck aspen-plus --record` writes `process/simulation-run.aspen-plus.json` and `.md` (145 values).
- Result: converged, and close to DWSIM throughout: temperatures within 0.45 K, flows and pressures agree, duties within 0.4 %, compositions within 5e-7. No value beyond the listing thresholds (5 %, 5 K, 0.01). Aspen reports two simulation warnings in the batch run; the run still converged.

## D-028 Classification of the Aspen cross-check differences (2026-12-16)
Decision: the cross-check (D-027) lists no difference, at its first thresholds or at the share rule for small fractions (ADR 0113). Nothing needs settling.
- Primary simulator: DWSIM 9.0.5 fills the plant's values. It reruns without a licence, in CI and for any reader, and the plant's specs and decisions were written for it. This is a choice of reproducibility, not a claim that DWSIM is the more accurate of the two (ADR 0113).

## D-029 Tail-gas catalysts and Pt/Rh loss in the LCI (2026-12-31)
Decision (library issue #310): the two tail-gas catalysts of R-102 get a composition, a charge and a
life from open sources. They stay `cutoff:` entries, now with an amount per year.

- Type and composition: two layers of iron zeolite in one vessel with NH3 between them, as S7
  section 3.4.7 describes for 420-480 degC; R-102 runs at 430 degC (703 K, D-009). S9: Fe-ZSM-5 (MFI),
  extruded with an aluminosilicate binder such as kaolin, more than 70 wt% zeolite, iron
  preferably 0.1-10 wt% of the zeolite. A vanadium catalyst (V2O5-WO3/TiO2), the usual SCR type, is
  rejected for this vessel: S9 and S10 use it below 400 degC. If a later design puts the SCR in
  a cooler vessel, its vanadium and tungsten may not be cut and the entry becomes a consumable.
- Gas flow: S27, 169 784 kg/h at 28.25 kg/kmol = 134 700 Nm3/h (3 230 Nm3/t HNO3).
- N2O layer: 10 000 1/h (S9, about 92 % conversion at 475 degC; S10 gives 5 000-50 000 1/h):
  13.5 m3, 9 430 kg.
- SCR layer: 12 860 1/h, from S7 section 3.4.9 (3.75 m3 for 48 235 m3/h, NOx 2000 to 150 ppm;
  catalyst type not stated, ASSUMED to hold for iron zeolite): 10.5 m3, 7 330 kg. Check: scaling
  the two charges of S8 (3 400 kg for 110 000 Nm3/h, 2 500 kg for 65 000 Nm3/h) by gas flow gives
  4 200-5 200 kg of its catalyst, the same order.
- Bulk density 700 kg/m3: ASSUMED for extrudates, no open figure for this catalyst found.
- Life: 6 a, the middle of 5-7 a (S11), for both layers. S8 gives 10 a and more for SCR catalysts
  in cooler service, so 6 a is on the high side for consumption.

| catalyst | charge, kg | per year, kg/a | per t HNO3, g |
|---|---|---|---|
| N2O decomposition | 9 430 | 1 572 | 4.7 |
| SCR | 7 330 | 1 222 | 3.7 |

Together 8.4 g per t HNO3 against about 5.7 t of inputs: 0.00015 %, far below the 1 % mass
criterion even at 5 000 1/h. Iron, silicon and aluminium are not on the never-cut list.

Pt/Rh loss: the ASSUMED 0.15 g/t HNO3 of D-014 is kept. S8 Table 1 gives 0.10-0.16 g/t for
ammonia oxidation at 3-7 bar; S7 Table 3.5 gives 0.13 g/t for a 4.6/12 bar plant.
Searched without a result: a catalyst volume of a built N2O reactor. S7 p. 129 says that the
cost and life of the catalyst are not available. The Fe-zeolite ageing paper Catal. Sci. Technol.
2022, issue 24 (d2cy01486f) and Platinum Metals Review 43 (2) 62 (Pt losses) refused the fetch.
Result: the direct N2O result (0.68 kg CO2-eq/kg HNO3) does not change.

## Open inputs
- O-8 (relief study): loads and orifices of all PSVs; the governing case of PSV-316 (E-102 tube rupture) and whether it needs a device close to E-102; K-101 shut-off pressure against the 6 barg set of PSV-111; thermal relief of blocked-in liquid NH3 (NL-101 between XV-101 and LV-102, NL-103) (D-021); E-108 tube rupture: NH3 into the LP steam header and condensate return (D-022).
- O-9 (HAZOP / vendors): expander bypass for start-up and expander trip (train vendor); X-101 on cold air from SEQ-START-BURNER S2 (the air path opens there) until the gauze is lit; LP steam shutoff to E-108 on I-601/I-602 against PSV-616; NH3 detection and isolation on the E-108 condensate (D-022); CV105 as the boundary between PSV-111 (air to atmosphere) and the PSV-316 system, or PSV-111 to the NOx vent stack (D-022); K-102 full hot recycle time: the I-401 retentive timer (15 min) and its reset after unbroken forward flow (10 min) or a train stop of 60 min (cool-down), the train-start permissive (4 min), a train-start inhibit and the other restart rules of a hot train (restart inhibit, cool-down) and the TI-402 high alarm setting (D-022, D-023, D-024, D-025, D-026); the I-603 opening-stroke delay (30 s) and its closed-position confirmation (2 s, against contact bounce and vibration of ZSC-610) against the XV-610 stroke, the XV-610 valve vendor's (D-025, D-026); an instrument-air dip too short to bring XV-610 onto its seat, not seen by ZSC-610 and so by I-603, with PV-611 failing open (D-026); the SEQ-RESTART-BURNER R1 timeout (30 min) (D-025); FFZ-205 NH3 flow cutoff of I-201 (2 %) and the start-up bypass timers of I-202 (11 min) and I-203 (5 min) (D-023); FZ-206 shared by I-201, I-202 and I-401, TZ-207 by I-203 and I-204, ZSC-610 by I-401 and I-603 (D-025), the FZ-206 in-range failures, and the deviation alarm bands FZ-206/FI-202 and FFZ-205/FFIC-201 (D-023, D-024); the light-off at 600 kPa(a) in SEQ-RESTART-BURNER (PIC-611 ramp down at load, D-024); sensor voting and SIL of I-101 to I-603 (D-019, D-021, D-025).
- O-7: lower flammability limit of NH3 in air (and with the water vapour of the feed) at the burner inlet conditions, 520 kPa(a) and 462 K, with its source: the trip point of I-201 and the clamp of FFIC-201 (D-019).
- O-1: check D-005, D-008, D-011 against the BREF consumption and emission ranges (S2 sections 3.3, 3.4) with exact locators: NH3 per t HNO3 (here 0.285 t/t), steam export, power, cooling water, tail-gas NOx.
- O-2: a sourced NO selectivity for medium-pressure gauzes (with catalyst age), replacing 0.955.
- O-3 (loss closed by D-029: 0.15 g/t lies in the published range): Pt/Rh recovery by catchment gauzes and at refining, gauze charge and campaign length.
- O-4 (type, charge and life estimated from open sources in D-029): a vendor's catalyst volume, bulk density, life and guaranteed performance for R-102; permit limits for NOx and N2O.
- O-5: construction and consumables (catalysts) for the LCI; equipment weights.
- O-6 (closed): Atlas export of lca/dataset.yaml (library work outside this folder): the strict `scripts/build_lci.py` needed a chemicals-registry entry for ammonia (feed:NH3), `lci/mappings.yaml` entries for emission:NO, emission:HNO3 and consumable:pt-rh-gauze-loss, and a per-kWh steam-heat mapping for feed:LPS (the `steam` slug is per kg). All exist now: `ammonia` in chemicals/chemicals.yaml (linked through `inventory_key: "feed:NH3"` in process.yaml), and `ammonia`, `steam-heat`, `pt-rh-gauze` and the nitric oxide and nitric acid air flows in lci/mappings.yaml, used by lca/mappings.yaml.
- O-10 (numbered O-6 until 2026-11-19, a duplicate ID): ammonia purity, air filter, site conditions, steam-turbine vs motor drive (D-011).

## Chemicals registry items missing (for the consolidated library PR)
`nitric-oxide` or `nitrogen-oxides` (emission), and a 60 wt% aqueous grade of `nitric-acid`
(reference product of this process). Present since and used: `ammonia` (feed:NH3), `nitric-acid`
(product:ACID), `nitrous-oxide` (in the treated tail gas, not a separate chemistry entry). Present
and used from the start: air, water, steam, electricity, cooling-water, nitrogen.
