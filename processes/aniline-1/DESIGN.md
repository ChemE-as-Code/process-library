# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Aniline by gas-phase hydrogenation of nitrobenzene, issue ChemE-as-Code/process-library#148.
Concept stage, agent-drafted 2026-10-28, not reviewed. Numbers live in `process/*.yaml` and
the scripts; this file keeps the decisions and where each fact comes from.

## Run record (2026-10-28)

- Library: branch `case/aniline-1` from main `11d50ef`; cheme 0.8.0 (pyDEXPI 2.1.0), thermo
  0.6.1, chemicals 1.5.2; core main at `7bed468` (GitHub API, read only). Core's property
  coverage was not checked beyond what
  `cheme process props --coverage` and
  `cheme maturity` report today (D-012).
- Scope: design basis, balanced BFD/PFD, preliminary gate-to-gate LCI. Out of scope: P&IDs,
  layout, HAZOP, TEA, datasheets.

## Source register

| id | source | locator | read | reuse | used for |
|---|---|---|---|---|---|
| SRC-1 | US 2008/0234518 A1, Bayer MaterialScience AG, "Process for producing aromatic amines" (granted as US 9,067,864 B2), https://patents.google.com/patent/US20080234518A1/en | description (operating ranges), examples 1-5 | full text of the Google Patents page read in this run (machine summary), first 100 000 characters | patent: facts with citation | reactor type, inlet temperature, pressure, H2/NB and water ratios, catalyst, selectivity, catalyst loading, cycle time, heat recovery by steam raising, recycle and condensation scheme (D-003..D-005, D-011) |
| SRC-2 | US 9,233,910 B2, Bayer Intellectual Property GmbH, "Process for purifying aniline from gas phase hydrogenations", https://patents.google.com/patent/US9233910B2/en | detailed description (condensation temperatures and pressures), examples 1-4 (stream compositions, energy of the columns) | as SRC-1 | patent: facts with citation | by-products (benzene low boiler, diphenylamine high boiler, phenol), product purity 99.90 wt%, stripped water below 100 ppm aniline, residue to combustion, column energy as a plausibility check (D-004, D-007, D-008) |
| SRC-3 | PubChem CID 6115 (aniline), Solubility section (HSDB, citing Yalkowsky et al. 2010; ICSC) https://pubchem.ncbi.nlm.nih.gov/compound/6115 | Solubility | read in this run | facts | aniline in water 36 000 mg/L at 25 C (about 3.5 wt%); 3.4 g/100 mL at 20 C (ICSC) (D-007) |
| SRC-4 | thermo 0.6.1 / chemicals 1.5.2 (Caleb Bell, MIT licence) as packaged in cheme | `cheme chemistry thermo`; VaporPressure, EnthalpyVaporization, HeatCapacityLiquid, IAPWS-95 | used | open software | formation data, heat capacities, vapour pressures, heats of vaporisation, steam properties (D-006, D-013) |
| SRC-5 | Szargut, Morris, Steward (1988) Exergy analysis of thermal, chemical and metallurgical processes, Hemisphere | standard chemical exergy of the elements C, H2, N2 | values known, not re-read in this run | facts | aniline chemical exergy for the allocation (D-013) |
| SRC-6 | Kahl et al., Aniline, Ullmann's Encyclopedia (doi:10.1002/14356007.a02_303.pub2) | - | not read (licensed) | - | route reference lead only; no value taken |
| SRC-7 | hydrogen-1 (this library), process/flowsheet.yaml stream S17 | product stream | read | own data | hydrogen feed state and purity (D-002) |
| SRC-8 | fluids 1.3.1 (Caleb Bell, MIT licence) as packaged with thermo in cheme | `fluids.packed_bed.Ergun`, `fluids.friction_factor` | used 2026-12-17 | open software | bed and tube pressure drops of the recycle loop (D-014) |
| SRC-9 | Tan, Ibarra-Gonzalez, Nikolic, Ramirez Ramirez (2024), "Representative model of the Port of Rotterdam input data" (version 1), 4TU.ResearchData, TU Delft dataset doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (CC BY 4.0, NOTICE.md) | node N8 (aniline): electricity and aniline outputs | read 2026-12-17 | CC BY 4.0: one value with attribution | cross-check of the plant electricity only (D-014); no value enters the balance |
| SRC-10 | European Commission JRC (2017), Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals (LVOC BREF), doi:10.2760/77304 | section 2.1.4.2.4 (aniline) | read 2026-12-17 | facts with citation | route described, no energy or power figure for it (D-014) |
| SRC-11 | US 5,808,157 B (Bayer AG) and US 6,043,394 A (Bayer AG), Google Patents | descriptions | read 2026-12-17 (machine summaries) | patent: facts with citation | circulating-gas operation; no numeric loop pressure drop or circulator power (D-014) |
| SRC-12 | US Environmental Protection Agency (April 1998), Reregistration Eligibility Decision (RED): Diphenylamine, EPA738-R-97-010, https://archive.epa.gov/pesticides/reregistration/web/pdf/2210red.pdf | section III.A (page 5 of the document) | read 2026-12-28 | US federal government work, not under copyright in the United States (17 USC 105): one value with citation | solubility of diphenylamine in water, 0.038-0.042 g/L, temperature not stated (D-016) |

No figure, table or text was copied; the values above are restated in our own words and units.
The held-out benchmark of the issue was not searched for.

## Basis table (sourced / proposed / missing)

| item | value | status |
|---|---|---|
| capacity | 25 t/h aniline, 8400 h/a (210 kt/a) | proposed, ASSUMED (D-002) |
| nitrobenzene feed | pure, 313 K, 500 kPa(a) | proposed, ASSUMED; real impurities missing (D-002) |
| hydrogen feed | 99.9 mol% H2, 0.1 % N2, 2850 kPa(a), 313 K | sourced: hydrogen-1 S17 (SRC-7) |
| product | 99.95 wt% aniline, 0.05 wt% water | proposed; 99.90 wt% achieved in SRC-2 examples |
| reactor inlet | 513 K, 439 kPa(a) | proposed inside SRC-1 preferred ranges (200-300 C, 2-20 bar); pressure = separator + calculated loop drop (D-014) |
| loop pressure drop | 54 kPa circulator discharge to suction (43 kPa calculated + 25 % allowance) | calculated from the loop equipment with ASSUMED geometry (D-014); range 36-92 kPa |
| H2/NB at inlet | 60 mol/mol | proposed inside SRC-1 most preferred 50-90 |
| conversion | complete | sourced (SRC-1 examples: NB-free crude until breakthrough) |
| selectivity to aniline | 0.997 | sourced (SRC-1 example 3, average) |
| by-product split | 0.2 % benzene, 0.1 % diphenylamine (of NB) | ASSUMED (D-004) |
| separator / decanter | 333 K / 313 K, solubilities 3.6 wt% aniline in water, 5 wt% water in aniline | 3.6 sourced (SRC-3, 25 C); 5 wt% ASSUMED |
| diphenylamine in the decanter | 0.999 to the organic phase | ASSUMED (D-016); solubility in water sourced (SRC-12), no measured binary data |
| ammonia vent S24 | no flow, no composition | OPEN, pending the converged Aspen rerun (D-015, #2217) |
| columns | pressures, reflux, splits | ASSUMED (D-008) |
| kinetics, catalyst vendor data, utilities prices, site | - | missing |

## Method and dependency table

| calculation | method used | qualified by cheme? | gate |
|---|---|---|---|
| reactor outlet | cheme selectivity reactor (conversion model), element balance | yes (balance); model basis specified, not predictive | none for a concept balance |
| reactor energy | ideal-gas formation data, `cheme process reactors` (duty -0.8 kW: adiabatic) | yes, ideal gas | - |
| mixers, splitter, pass-throughs | `cheme process propagate --fill` | yes | - |
| V-101 vapour-liquid-liquid split | scripts/aniline_balance.py: vapour pressures (thermo) x activities from mutual solubilities | no | polar/activity-coefficient benchmark; `props --coverage`: no package covers aniline |
| decanter, columns | specified splits and duties from enthalpy balances (scripts/aniline_balance.py) | no | same; `cheme process simulate` also refuses P101 (TransportingFluids) |
| stream enthalpies, energy closure in core | not evaluable (no package) | no | same |
| LCI | `cheme assess lca` (gate-to-gate, backgrounds unmapped) | yes | backgrounds to link (D-013) |

## D-001 Route and boundary (2026-10-28)
Decision: Adiabatic gas-phase hydrogenation of nitrobenzene over a palladium fixed bed with a
large hydrogen recycle (the Bayer/Covestro type of process, SRC-1), condensation, three-phase
separation, decanting, dehydration and vacuum distillation of aniline, steam stripping of the
process water. Boundary: nitrobenzene and hydrogen are boundary feeds (nitrobenzene from a
benzene nitration plant, hydrogen from the library process hydrogen-1); products leave at the
battery limit: aniline to storage, purge to the fuel gas header, low boilers and residue to
incineration, process water to biological treatment, net MP steam to the site header.
Reason: the issue names gas-phase hydrogenation; the adiabatic Pd process is fully described in
open patents with operating ranges, selectivity and the work-up, so the concept rests on
sourced facts rather than guesses. The case notes ask for the feeds made by other library
processes to enter at the boundary.
Rejected: fluidised-bed Cu process (BASF type; no open source with operating data read in this
run); multitubular isothermal Cu or Ni fixed bed (same); liquid-phase hydrogenation (the issue
names the gas phase); nitration inside the boundary (separate case).
Assumptions: none beyond those listed in D-002..D-013.

## D-002 Capacity, feeds and product (2026-10-28)
Decision: 25 t/h aniline (600 t/d, 210 kt/a at 8400 h/a); aniline 99.95 wt%, water 0.05 wt%,
313 K, 300 kPa(a). Nitrobenzene pure, liquid, 313 K, 500 kPa(a). Hydrogen as hydrogen-1's product
S17: 99.9 mol% H2, 0.1 % N2, 2850 kPa(a), 313 K, let down into the loop.
Reason: a single-train world-scale size (ASSUMED, not a client figure); SRC-2's examples reach
99.90 wt% pure aniline, our target is a small margin above it. Linking the hydrogen state to
hydrogen-1 makes the interface explicit (issue: "map hydrogen as an explicit supply interface").
Rejected: a capacity from a named plant (no traceable open basis found).
Assumptions: ASSUMED capacity, hours and nitrobenzene purity; the nitration impurities
(dinitrobenzene, nitrophenols, benzene) are an open input: they matter for catalyst life and the
phenol content of the product (SRC-2).

## D-003 Reactor (2026-10-28)
Decision: one adiabatic fixed bed of Pd-V-Pb on alpha-alumina (catalyst PD_AL2O3), inlet 513 K,
530 kPa(a), outlet 729 K, 500 kPa(a) (pressures superseded by D-014: 439 and 423 kPa(a)), no internal cooling; the reaction heat leaves with the
effluent and raises MP steam in E-103 (SRC-1: steam raising from the product gas).
Reason: SRC-1 preferred inlet 200-300 C, pressure 2-10 bar (most preferred), maximum catalyst
temperature 500 C (most preferred): the calculated outlet, 456 C, is inside. One bed keeps the
concept simple; SRC-1 prefers several beds in series with interstage steam raising.
Rejected: reactors in series with fresh nitrobenzene between them (lower recycle, lower peak
temperature; a basic-engineering optimisation).
Assumptions: ASSUMED one bed; no hot spot, ageing or end-of-run breakthrough modelled.

## D-004 Reactions and selectivity (2026-10-28)
Decision: main reaction NB + 3 H2 -> aniline + 2 H2O; by-products lumped as benzene
(NB + 4 H2 -> benzene + NH3 + 2 H2O) and diphenylamine (2 NB + 6 H2 -> DPA + NH3 + 4 H2O).
Complete conversion; per kmol NB converted 0.997 kmol aniline, 0.002 benzene, 0.0005 DPA.
Reason: 0.997 is the average aniline selectivity of SRC-1 example 3, and the crude is free of
nitrobenzene until breakthrough (examples 1-3). SRC-2 names benzene as the typical low boiler
and diphenylamine as the typical high boiler of gas-phase crude aniline, and its crude carries
more low than high boilers, hence the 2:1 split.
Rejected: kinetics (no rate law for this catalyst read in this run; none invented);
cyclohexylamine, cyclohexanol/-one and phenol as separate by-products (no open split).
Assumptions: ASSUMED split of the 0.3 % loss and the reaction paths of the lumps. Heats of
reaction (ideal gas, 298 K) from the formation data: -464.6 MJ/kmol (main), which is about
-553 MJ/kmol from liquid nitrobenzene to liquid aniline and water. ln K at 729 K is about 70:
no equilibrium limit.

## D-005 Hydrogen loop (2026-10-28)
Decision: H2/NB 60 mol/mol at the reactor inlet; the loop gas carries water (about 3 mol per mol
NB at the inlet) and some aniline (5.5 % of the production) back to the reactor; a purge holds
N2 at 5 mol% in the separator gas (purge fraction 0.00097, 70 kg/h). Recycle circulator K-101
400 -> 560 kPa(a) (superseded by D-014: 409 -> 463 kPa(a), from a calculated loop pressure
drop). Liquid nitrobenzene is sprayed into the recycle gas preheated to 556 K in
E-102 and evaporates in it (V-102), giving 513 K.
Reason: SRC-1 most preferred 50-90 mol H2 per mol nitro groups and 4-25 mol water; a recycle of
amine below 15 % (preferably 5 %) of production; N2 may replace part of the hydrogen and helps
selectivity. 60 lowers the circulator power against 90 while keeping the outlet below 500 C.
Rejected: evaporating nitrobenzene into the make-up hydrogen alone (SRC-1's arrangement):
with 3 mol H2 per mol NB its dew point at 5 bar is near 510 K, which would need HP steam.
Assumptions: ASSUMED ratio and inert level; the pressure drops of 2026-10-28 (160 kPa round the
loop) were ASSUMED without a source and are replaced by the calculation of D-014; H2 and N2 not dissolved in the
liquids; all ammonia dissolved in the aqueous phase (in reality part of it stays in the gas
and leaves with the purge or the stripper overhead: open). The simulation has since shown that
the ammonia accumulates; D-015 replaces this assumption with a vent.

## D-006 Balance method (2026-10-28)
Decision: an independent balance script, scripts/aniline_balance.py (run with `cheme run`),
solves the recycle loop, the separator, the decanter loop and the columns, and the duties;
its outlets are entered in process/flowsheet.yaml as `assumed` with the script as source.
cheme calculates the reactor outlet (selectivity reactor), the mixers, the splitter and the
pass-through streams (`cheme process propagate --fill`) and checks every balance.
Reason: core has no qualified property package for aniline, nitrobenzene and water (polar,
liquid-liquid; `cheme process props --coverage`), so it cannot flash or simulate these units
(the issue's gate in core). The script uses the same formation and heat-capacity data as
materials.yaml, so its reactor outlet temperature reproduces cheme's adiabatic duty (-0.8 kW).
Results: mass in 34 908.5, out 34 908.1 kg/h (molar masses of thermo vs elements); C, H, N, O
close to 1e-5 kmol/h; plant energy closes to 99.7 % (residual 152 kW = the pump work, not
converted to heat). Column energy 10.2 MW for 25 t/h (0.41 kWh/kg) is inside the range of
SRC-2's examples scaled to 25 t/h (0.27-0.46 kWh/kg).
Assumptions: ideal gas; liquid enthalpy = ideal gas minus heat of vaporisation (no heat of
mixing); nitrobenzene liquid at 313 K extrapolated with thermo's liquid heat capacity below the
Joback range (327 K).

## D-007 Separator and decanter (2026-10-28)
Decision: V-101 at 333.15 K, 410 kPa(a): vapour partial pressures = pure-component vapour
pressure x activity; water activity 0.993 and aniline activity 0.786 from the mutual
solubilities (Raoult's law for each phase's solvent), benzene by Raoult's law in the organic
phase. D-101 at 313.15 K: organic phase 5 wt% water, aqueous phase 3.6 wt% aniline. The
condensate is cooled from 333 to 313 K on its way (Q12, 0.48 MW).
Reason: SRC-2 condenses in steps at 25-90 C and 2-10 bar; 333 K gives SRC-1's inlet water ratio.
3.6 wt% is the aniline solubility at 25 C (SRC-3).
Assumptions: ASSUMED 5 wt% water in aniline (not sourced in this run) and the activity
approximation; to be replaced by a sourced NRTL/UNIQUAC set once core qualifies one.

## D-008 Work-up columns (2026-10-28)
Decision: C-201 dehydration column (top 60 kPa(a), heteroazeotrope overhead to D-101, low-boiler
draw of all benzene with its own mass of aniline to incineration, dry crude aniline bottoms at
70 kPa(a), 444 K); C-202 aniline column (top 20 kPa(a), 404 K, reflux ratio 0.5; bottoms 50 wt%
diphenylamine to incineration); C-102 process water stripper at 101.3 kPa(a) (azeotrope
overhead to D-101, bottoms 50 ppm(wt) aniline, cooled to 313 K). Condenser duties of C-201 and
C-102 carry a 30 % reflux margin.
Reason: SRC-2 describes the decanting, a water stripper giving an aniline-water azeotrope and a
stripped water below 100 ppm aniline, and residue combustion; pure aniline by distillation
overhead from the high boilers. Vacuum keeps the reboilers on 1500 kPa(a) steam.
Rejected: SRC-2's single combined column with side draws (an optimisation for basic
engineering); alkaline treatment against phenol (phenol not modelled).
Assumptions: ASSUMED pressures, reflux, splits and margins; stages not sized. Since D-015 the
C-102 condenser has a vent for ammonia, and since D-016 the residue carries the diphenylamine of
the organic phase only (45.62 kg/h, 45.67 before).
Correction 2026-12-28: the 50 ppm(wt) is a mass fraction of the bottoms S23 themselves, after the
overhead has left and with the ammonia and diphenylamine they keep. The hand balance had taken it
of the water and ammonia in the C-102 feed, which gave about 59 ppm in S23.

## D-009 Utilities and heat recovery (2026-10-28)
Decision: E-103 raises saturated steam at 1500 kPa(a) (23.5 MW); it feeds the C-201 and C-202
reboilers and, let down, the C-102 reboiler (10.2 MW together); 13.3 MW are exported. Cooling
water 298/308 K for E-104, the decanter cooler, the condensers and the water cooler (30.2 MW
since D-014; 34.4 MW before). Electric drives: K-101 2.31 MW since D-014 (6.48 MW before;
isentropic efficiency 0.75), P-101 2 kW, column pumps and the vacuum pump 150 kW lumped.
Reason: SRC-1 recovers the reaction heat as steam; using it for the reboilers avoids imported
steam. E-102 hot inlet 30 K above its cold outlet.
Rejected: feed/bottoms exchange on C-102 or preheating the C-102 feed with the upper part of
E-104 (open heat-integration items, would cut cooling water and raise export). LP steam raising
in E-104, an open item before D-014, is no longer possible: with the lower loop pressure E-102
takes more heat and E-104's gas inlet (393 K) is at or below the saturation temperature of any
usable LP steam level (about 393 K at 200 kPa(a)).
Assumptions: ASSUMED levels, efficiencies and the 150 kW lump; no start-up heater.

## D-010 Lists (2026-10-28)
Decision: equipment and line lists hold the PFD items only; design pressure = highest operating
+ 10 % (at least + 2 bar), design temperature + 25 K (R-101 525 C for a hot-spot margin);
line sizes from velocity (gas 20 m/s below 10 bar, liquid 1.5 m/s). Loop lines DN1400-DN2200
follow from the H2/NB ratio at 4-5 bar (PG-106 to PG-109 resized at the lower loop pressure of
D-014).
Assumptions: ASSUMED rules; datasheets come at basic engineering.

## D-011 Catalyst inventory (2026-10-28)
Decision: about 22 t catalyst (33.2 t/h NB at SRC-1 example 3's average loading of about 1.5 g
NB per g catalyst and hour), regenerated in situ every 1100-1500 h (SRC-1), replaced every 4
years (ASSUMED), Pd about 0.9 mass% recovered by a refiner.
Assumptions: ASSUMED life and the transfer of the laboratory loading to the plant bed.

## D-012 Maturity claim (2026-10-28)
Decision: process.yaml claims `concept`, the lowest manifest level; `cheme maturity` supports
none: the feed flows are design choices (ASSUMED), and the reactor's selectivity specification
mixes a sourced aniline selectivity with an ASSUMED by-product split, so it stays `assumed`.
The predictive and engineering levels are gated by the missing property package (no package
covers aniline: `props --coverage`), `cheme process simulate` (which also refuses P101's class
TransportingFluids), datasheets and P&IDs. The concept gate fails only on the plot plan
(layout out of scope).
Note for core: `cheme process build` crashes on a step of class Pumping (pyDEXPI 2.1.0 annotates
its `method` as a Union, which `step_method` cannot list); P101 uses TransportingFluids.

## D-013 Preliminary gate-to-gate LCI (2026-10-28)
Decision: lca/lca.yaml, functional unit 1 kg aniline at the gate, boundary gate-to-gate,
system model cut-off. Every technosphere exchange (nitrobenzene, hydrogen, power, cooling water,
purge, residue, process water, catalyst and its disposal) carries `missing:` with the background
activity to link later; no factor and no value from a licensed database is used. Allocation by
exergy between aniline (36 931 kJ/kg, chemical exergy) and the exported MP steam (1279 kJ per
kWh of heat), from scripts/allocation_exergy.py: aniline carries 98.19 %, the steam 1.81 %;
shares 1/0 and no allocation are kept in the comparison. The purge (0.3 % of the output mass,
0.4 % of the aniline's heating value) is classified a waste for thermal treatment, not a
co-product. Fugitive leaks, catalyst regeneration and flaring are declared emission exclusions
as open gaps (not as negligible).
Reason: the library rule for exported steam (energy or exergy, never a credit); hydrogen-1 is
the worked example of an unmapped preliminary LCI (ADR 0022: an unmapped exchange of an
internal process is a reported gap).
Note 2026-11-01: the owner has since marked all 50 processes public, so this one is no longer internal.
Results (unallocated per kg aniline): nitrobenzene 1.329 kg, hydrogen 0.0674 kg, electricity
0.099 kWh (0.265 before D-014), heat to cooling water 1.210 kWh (1.377 before D-014), MP steam
export 0.532 kWh, process water 0.388 kg
(50 ppm aniline, about 0.12 wt% NH3), residue and low boilers 5.2 g, purge 2.8 g, catalyst
0.026 g. cheme: mass balance closed; element balance not assessable (the catalyst consumable
has no composition in the lca schema); its "energy closure 41 %" (32 % before D-014) compares the energy exchanges
only (power in, cooling water and steam out) and does not see the reaction heat, which the
script's plant energy balance closes (D-006).
Library build (`scripts/build_lci.py --strict`, run locally): aniline-1 reports 4 gaps
(feed:NBF, product:FUELGAS, product:RESIDUE, consumable:hydrogenation-catalyst: no registry slug
or mapping) and no warning of its own beyond the cut-off check that needs core installed (as
for every process). Two side effects were removed: (1) by the slug hydrogen the build linked
feed:H2F to chlor-alkali-1, the first Atlas producer, not hydrogen-1: lca/mappings.yaml sets
`atlas: false` until the link to hydrogen-1 is pinned on purpose; (2) with the slug steam the
export made aniline-1 the first Atlas steam producer, refused for hda-1's and soda-ash-1's HP
steam (whose links it displaced): process.yaml lists the steam co-product without an
inventory_key. The Atlas build still maps feed:POWER, product:CW and product:WW by their
registry slugs through the shared vocabulary; this folder's lca.yaml keeps them `missing:`.
Assumptions: the flows are concept estimates; geography generic (GLO).

## D-014 Recycle loop pressure drop calculated, not assumed (2026-12-17)
Decision: the pressure drop of the hydrogen loop is calculated item by item
(scripts/loop_pressure_drop.py) instead of the unsourced 160 kPa of D-005: 43 kPa calculated,
54 kPa with a 25 % allowance. The separator stays at 410 kPa(a) (D-007, so the flash and all
compositions are unchanged); the circulator K-101 now runs 409 -> 463 kPa(a) (ratio 1.13
instead of 1.40) and the reactor feed is at 439 kPa(a). K-101 draws 2.31 MW instead of 6.48 MW;
plant electricity 2.47 MW, 0.099 kWh per kg aniline (0.265 before). With less compression heat
E-102 takes 30.7 MW (26.5 before) and E-104 19.5 MW (23.7 before), both from
scripts/aniline_balance.py: cooling water 30.2 MW (34.4 before). Steam raised, reboilers and
steam export are unchanged, so the exergy allocation (98.19 % aniline) is unchanged. Loop lines
PG-106 to PG-109 are resized by the D-010 velocity rule at the lower pressure (DN1800-DN2200).
Calculated items (kPa, before the allowance): R-101 catalyst bed 11.2 (Ergun, SRC-8), inert
layers 0.6, distributor and collector 0.6; E-102 recycle-gas shell side and discharge line
PG-105 17.9, E-102 effluent tube side and line PG-109 3.5, E-103 and line PG-108 2.0, E-104 and
line PG-110 4.4; V-102 and line PG-106 0.6; line PG-107 0.5; two-phase line PG-111 0.8; V-101
and the suction run PG-112/PG-113/PG-104 (one segment) 1.1.
Basis of each item:
- bed: 1.6 mm mean particle diameter (SRC-1 examples 1 and 3), taken as spheres (sphericity 1
  in Ergun), ASSUMED: SRC-1 allows any grain shape; a solid non-spherical grain of the same size
  would raise the drop, the hollow shapes SRC-1 prefers (rings, saddles) would lower it through
  a higher voidage. Depth 0.5 m (inside SRC-1's most preferred 30-60 cm). Volume about 22 m3
  from SRC-1 example 3's loading of about 1.5 g nitrobenzene per g catalyst and hour, the
  Pd-V-Pb catalyst and loading of D-003 and D-011 (about 22 t), at a bulk density of 1.0 kg/l,
  ASSUMED (SRC-1 gives 9 g Pd per litre as about 0.9 mass %); so 44 m2 of bed cross-section
  (one bed of 7.5 m or, as SRC-1 prefers, several beds), superficial velocity about 1.4 m/s.
  Example 1's first reactor ran at 1.2 g per ml and hour (its second and third at 1.5), which
  would give a 28 m3 bed and about 4 kPa less with the allowance (50 kPa). Voidage 0.38 ASSUMED (random
  spheres). SRC-1 places an inert bed of particles 1.5-100 times the catalyst size ahead of the
  catalyst in the flow direction, and its example 1 has inert layers on both sides: 0.1 m of
  6 mm spheres ahead of and behind the catalyst, ASSUMED;
- exchangers: gas in 25.4 x 2.1 mm tubes at an ASSUMED inlet velocity of 30 m/s; tube count from
  that velocity, tube length from the duty, the log-mean temperature difference and an overall
  coefficient (Dittus-Boelter on the gas side with thermo's gas properties, SRC-4; ASSUMED 5000
  W/m2K boiling water, 3000 W/m2K cooling water, fouling 0.0004 m2K/W), at least one full
  6.1 m pass (the duty alone gives E-103 tubes of 0.9 m and E-104 tubes of 3.3 m, not buildable
  or practical bundles at that tube count; the extra area is accepted: E-103 about 3 300 m2,
  E-104 about 1 800 m2); Darcy friction (SRC-8) plus 1.5 velocity heads per 6.1 m pass. The
  E-102 shell side is ASSUMED at twice the tube-side value (baffled cross flow) and the
  condensing gas in E-104 at 1.5 times its gas-only value;
- lines and vessels: ASSUMED velocity heads at the 20 m/s line velocity of D-010: 4 for each of
  the nine loop lines (the suction run PG-112/PG-113/PG-104 counted as one; PG-111 two-phase,
  the separator gas density times 1.5), 3 for the V-102 spray, 5 for the reactor distributor and
  collector, 5 for V-101 with its mesh pad.
Sensitivity (with the allowance): 36 kPa at 20 m/s tube velocity, 82 kPa at 40 m/s, 43-63 kPa
for a 0.3-0.6 m bed, 92 kPa at 40 m/s and 0.6 m. Over 36-92 kPa, K-101 draws about 1.6-3.8 MW,
plant electricity about 68-159 kWh per t aniline.
Reason: issue #1898 (from the Port of Rotterdam comparison, #1887): about 98 % of the plant's
electricity rested on the ASSUMED 160 kPa, which no source supports. No open source read gives a
loop pressure drop or a plant power figure for this route: SRC-1 and the related Bayer patents
(SRC-11) say only that the circulator overcomes the flow
resistance of the reactors and exchangers and that the reactor construction keeps the pressure
drop low, and SRC-1 example 3 raised the system pressure from 3 to 5 bar(a) over a cycle. The
EU LVOC BREF (SRC-10) describes the route but gives no energy figure for it. A calculation from the
loop's own equipment, with each assumption stated, is therefore the defensible basis.
Cross-check: the TU Delft Rotterdam cluster model (SRC-9, an Aspen Plus model, not plant data)
gives 30.6 TJ/a of electricity for 268.6 kt/a of aniline at its node N8, about 32 kWh/t; this
design is now about 3.1 times that (8.4 times before). The model's loop ratio and pressures are not
published with it, so the remaining gap is not resolved; no value of it enters this design.
Rejected: keeping 160 kPa (unsourced, about three times the calculated value); a reactor inlet
held at 530 kPa(a) with the separator raised to about 485 kPa(a) (it would change the flash and
the loop water and aniline for no modelled benefit; the reactor model is conversion-based);
sizing E-102 for its economic optimum (needs prices, basic engineering).
Assumptions: ASSUMED particle shape, bulk density, tube velocity, tube size, minimum tube
length, outer coefficients, fouling, voidage, inert layers, velocity heads and the 25 %
allowance (fouling, catalyst ageing between regenerations, flow control). The loop design
pressure of 7 barg (D-010) is kept, although the new highest operating pressure (463 kPa(a))
alone would give 6 barg: SRC-1 raises the system pressure over
the catalyst cycle. Exchanger areas in the estimate are not a thermal design (the two sides of
E-102 give 3 800 and 4 500 m2).

## D-015 Ammonia vent after the C-102 condenser (2026-12-28)
Decision: the flowsheet gets a vent after the condenser of the process water stripper C-102:
stream S24 to a new product NH3VENT, in the BFD, the PFD and the stream table. Its flow and
composition are **OPEN**: neither is given, and nothing is put in their place. Its pressure and
temperature are those of the condenser (D-008), ASSUMED.
This departs from the basis of D-004 and D-005. D-004 makes ammonia with both by-products
(11.49 kg/h in scripts/aniline_balance.py) and D-005 let all of it dissolve and leave with the
stripped water.
Reason: the Aspen model of #2217 falsified the dissolved-ammonia assumption. Ammonia is stripped
overhead in C-102, returns to D-101 with the condensate and has no way out, so it accumulates:
about 0.1 mol% in the recycle gas and about 5 mol% in the aqueous loop. The concept review had
raised the same point (R-04 of reviews/2026-10-28-pfd-lci-review.md).
PROVISIONAL, not a design figure: that model drew about 10 kg/h at the vent, in a run that is not
yet trusted at the specification level. The figure is recorded here only; no balance, list or LCA
file uses it. It is at least possible, being below the 11.49 kg/h of ammonia made.
Hand balance: scripts/aniline_balance.py has the matching term. `C102_VENT` holds the component
flows of S24 and enters the C-102 split, the duties of C-102 and the mass, element and energy
closures: ammonia made = vent + stripped water. While it is None the term is left out and S23
carries all the ammonia, which is therefore an **upper bound**, not a prediction. When the rerun
gives the vent, its value goes into `C102_VENT` and S24, and the dependent streams are
transcribed again; no equation changes.
Consequences: `cheme` reports the balances of step C102 and block PUR as not evaluable (S24 has
no flow), so the concept gate `process-balances` is not met until then. That is the true state; a
placeholder of zero would hide it. The LCA counts S24 as 0 kg with a gap that says the amount is
unknown.
Rejected: taking the provisional flow as the design flow; an ammonia purge from the loop gas
instead (the ammonia concentrates at the stripper).
Open: the vent's flow and composition, including the water and aniline it carries; the ammonia
that S22 returns to D-101 and the ammonia left in the loop gas (both left out of the hand
balance; they circulate, except for a trace in the purge S12); the route of the vent (treatment
outside the boundary is the intent, not release to the atmosphere); the size of line OG-124.

## D-016 Diphenylamine split in the decanter (2026-12-28)
Decision: 0.999 of the diphenylamine entering D-101 leaves in the organic phase, **ASSUMED**
(`DPA_TO_ORG` in scripts/aniline_balance.py). The Aspen model is to use the same explicit split.
Reason: the databank of the simulator has no binary parameters for diphenylamine with any other
component. Treated as ideal, about half of it goes to the wastewater, and the residue S21 reads
18-20 kg/h. That is an artefact of the missing pairs. Diphenylamine is hardly soluble in water:
0.038-0.042 g/L (SRC-12). Two estimates of our own frame the split:
- limit, at that solubility: an aqueous phase of about 11.9 m3/h saturated with diphenylamine would
  take 0.5 kg/h of the 22.8 kg/h made, so about 0.978 stays organic and S21 is about 44.7 kg/h;
- expected: the organic phase holds only 0.04 mol% diphenylamine, so at equilibrium (ideal organic
  phase) the water holds a small fraction of its saturation value, and the loss is of the order
  of grams per hour, below 1e-4 of the diphenylamine.
0.999 lies between the two, on the cautious side of the expected value: dissolved aniline raises
the solubility in the water by an amount we have no data for, and the decanter is at 313 K while
SRC-12 states no temperature.
Note on the source: #2247 expected a solubility of the order of 0.2-0.3 g/L. SRC-12 gives about a
sixth of that, and the sourced value is used; the conclusion is the same and stronger. The
pesticide database of the University of Hertfordshire was not used (its terms forbid reproducing
its data).
Consequence in the hand balance: the residue S21 is 45.62 kg/h (45.67 with a complete split) and
the stripped water S23 carries 0.023 kg/h diphenylamine, about 2 ppm(wt). It is ASSUMED to leave
with the bottoms of C-102, none with the overhead.
Rejected: leaving the pairs ideal (above); parameters estimated by a group-contribution method
presented as data.
Open: a measured set of liquid-liquid or vapour-liquid data for diphenylamine with water and with
aniline, under a licence that allows its use, to replace the ASSUMED split.

## D-017 Decisions on the Aspen model and what the rerun still owes (2026-12-28)
Decision: the answers given on #2217, as issue #2247 carries them (the comment on #2217 was not
read in this run), and the deviation of the model from the hand balance that each implies:
1. Ammonia: a vent after the C-102 condenser. The model departs from the "all dissolved" ammonia
   of D-005; the flowsheet follows (D-015).
2. Diphenylamine: an explicit, essentially complete split to the organic phase in the decanter.
   The model departs from its own databank, not from the hand balance (D-016).
3. Product and specification: the product stays at 25 000 kg/h (D-002) and the stripped water at
   50 ppm(wt) aniline (D-008). Only a converged run that meets the 50 ppm specification may
   replace the product figure with its own; a run that misses it is not evidence for any flow.
4. Reboilers: C-102 and C-201 are to be resized in the model, which so departs from the hand
   duties of D-008. The new duties are provisional and belong to the rerun; Q4, Q6 and the
   equipment list keep the hand values until then.
Reason: the converged, specification-meeting run needs a licensed Aspen Plus and the original
model, which #2217 now waits for. What needs no simulator is done here.
Owed by the rerun: the flow and composition of S24, the ammonia in S22 and in the loop gas, the
two reboiler duties, and the product rate at 50 ppm. process/simulation.yaml is unchanged.

## Missing entries of the chemicals registry (for the consolidated PR)
aniline (C6H7N, 62-53-3, main product), nitrobenzene (C6H5NO2, 98-95-3, feedstock), benzene
(71-43-2), diphenylamine (122-39-4), ammonia (7664-41-7) as by-product constituents; an MP
steam grade at 1500 kPa(a) saturated (the registry's `steam/mp-11bara` differs).
