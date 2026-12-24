# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Ethylene and acetic acid by oxidative dehydrogenation (ODH) of ethane with oxygen, issue
ChemE-as-Code/process-library#1479, a variant of the coverage item `ethylene` (rank 4). Concept
stage: design basis, balanced BFD/PFD with a sourced reactor model and a converged ethane recycle,
shortcut duties with a DWSIM cross-check, equipment list and a preliminary gate-to-gate LCI. Out of
scope here: P&IDs, layout, HAZOP, TEA, datasheets.

All decisions date from 2026-12-24 and were taken by an agent in an unattended run; no engineer has
reviewed them. Library `main` at 9b144d043, core pinned at b20bbccd.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work (Google Patents machine text; Europe PMC full text of the two papers).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 12 829 514 B2 (Clariant International Ltd, Linde GmbH), https://patents.google.com/patent/US12829514B2/en | example 5 and Table 3: about 1700 h in a molten-salt-cooled pilot tube with a three-layer bed; feed ethane:oxygen:steam 59:24:17 by moles, inlet 3.81 bar(a), salt 316 C, GHSV 1088 1/h, 2.13 kg of active mass; ethane conversion about 52.5 %, selectivity to ethylene about 82.5 %, to acetic acid about 12 %; description: reaction enthalpy ethane to ethylene -105 kJ/mol; claims: steam 10 to 50 vol%, 2 to 6 bar(a) preferred | read; patent, facts only | D-004, D-005 |
| SRC-2 | US 12 780 763 B2 (Clariant International Ltd, Linde GmbH), https://patents.google.com/patent/US12780763B2/en | Table 3: a run of the same pilot at 49.6 % conversion with selectivities 82.0 (ethylene), 12.9 (acetic acid), 3.6 (CO) and 1.5 % (CO2) | read; patent, facts only | the CO to CO2 ratio (D-004) |
| SRC-3 | Weis et al. (2026) Impact of Reaction Conditions on Product Distribution in ODH of Ethane over MoVNbTeOx Catalysts, Ind. Eng. Chem. Res. 65(40):21525, doi:10.1021/acs.iecr.6c02345 | methane and acetylene selectivities each below 0.1 % above 20 % conversion; steam to ethane of about 0.32 and more avoids deactivation; acetylene and oxygen removed in a gas clean-up reactor | read; CC BY | D-004, D-007 |
| SRC-4 | Weis et al. (2026) Hybrid Modeling of Multi-Tubular Reactors for ODH of Ethane over MoVNbTeOx Catalysts, Ind. Eng. Chem. Res. 65(48):24965, doi:10.1021/acs.iecr.6c04872 | industrial reference case: conversion 33.18 %, oxygen conversion 63.15 %, selectivities 81.20 / 12.28 / 4.07 / 2.46 % (ethylene, acetic acid, CO, CO2), 7.9 mol% residual oxygen, 300 C, 3.0 bar | read; CC BY | rejected as the design point (D-004); benchmark (D-015) |
| SRC-5 | EP 4 778 909 A1 (Linde GmbH), https://patents.google.com/patent/EP4778909A1/en | raw gas treatment behind the compression at 5 to 50, in particular 25 to 35 bar(a); inlet 200 C and above, in particular 230 C; outlet at most 350 to 370 C; GHSV 1000 to 15 000 1/h; ethylene loss below 2 % down to below 0.5 %; CO to O2 at least the stoichiometric ratio 0.5; ethyne in the ethylene below 2, in particular below 1 vol-ppm; oxygen removed before the demethaniser, where it would enrich; CO2 by amine and caustic; C3 to C6 by-products | read; patent, facts only | D-007 to D-009 |
| SRC-6 | US 12 454 500 B2 (Linde GmbH), https://patents.google.com/patent/US12454500B2/en | the same pilot at about 52.5 % conversion and 0.408 mol O2 per mol ethane: residual oxygen 0.54 to 0.70 % of the dry product gas | read; patent, facts only | check of the residual oxygen (D-004) |
| SRC-7 | US 12 735 372 B2 (Linde GmbH), https://patents.google.com/patent/US12735372B2/en | 43 345 tubes for a 250 kt/a case of its own | read; patent, facts only | order of magnitude (D-005) |
| SRC-8 | WO 2017/072086 A1, https://patents.google.com/patent/WO2017072086A1/en | acetic acid extracted from the condensate with ethyl acetate (or MTBE), the solvent distilled off and recycled; propane kept out of the feed because it gives C3 acids; 50 to 55 % conversion | read; patent, facts only | D-003, D-006 |
| SRC-9 | WO 2018/153831 A1 (Shell), https://patents.google.com/patent/WO2018153831A1/en | oxygen, CO and acetylene removed at 200 to 260 C over a copper-zinc oxide catalyst; then amine and caustic, drying, cryogenic distillation, ethane recycle | read; patent, facts only | D-007 to D-009 |
| SRC-10 | US 10 975 015 B2 (Linde GmbH), https://patents.google.com/patent/US10975015B2/en | compression to 15 to 25 bar, amine wash; the water partial pressure shifts the ratio of acetic acid to ethylene | read; patent, facts only | D-007, D-008 |
| SRC-11 | Coward, H. F., Jones, G. W. (1952) US Bureau of Mines Bulletin 503, https://www.osti.gov/biblio/7355338 | p. 56: ethane in oxygen flammable from 3.05 to 66.0 vol% (ambient conditions, 2 cm tube, upward) | read; US government work | D-014 |
| SRC-12 | Zabetakis, M. G. (1965) US Bureau of Mines Bulletin 627, https://digital.library.unt.edu/ark:/67531/metadc1444558/ | ethane in air to about 12.5 vol% at 25 C (Fig. 29, read off); least oxygen for flame propagation in ethane, nitrogen and air at 26 C: 12.60 - 1.36 log10 P, P in psia (eq. 44); the upper limit of a paraffin rises by 0.0721 % of its 25 C value per K (section on temperature) | read; US government work | D-014 |
| SRC-13 | the `chemicals` 1.5.2 and `thermo` 0.6.1 packages | ideal-gas formation enthalpies, entropies and heat capacities, heats of vaporisation at the normal boiling point and liquid heat capacities (CRC tables), IAPWS-95 vapour pressure of water; Peng-Robinson with ChemSep's binary parameters; UNIFAC-LLE | single values, not open data (library ADR 0037) | materials.yaml, scripts/ |
| SRC-14 | processes/asu-1, ethylene-1, mto-olefins-1, demineralised-water-1 (this library) | GOX at 99.7 mol% O2; compressor efficiency 0.78, refrigeration at 60 % of the Carnot COP, 3 mol NaOH per mol CO2 | library, internal | D-003, D-008, D-010 |
| SRC-15 | Baroi, Gaffney, Fushimi (2017) Process economics and safety considerations for the ODH of ethane using the M1 catalyst, Catalysis Today 298:138, doi:10.1016/j.cattod.2017.05.041 (accepted manuscript OSTI 1361427) | Table 3: 1.86 kg of ethane per kg of ethylene for a staged process with oxygen | read; facts only | benchmark (D-015) |

Searched and not found openly: a plant or licensor figure of the route's power, steam or CO2; the
life of the catalyst; flammability limits of ethane, oxygen and steam at 200 to 320 C and 3 to 4
bar; tie lines of water, acetic acid and ethyl acetate free of licence limits. The Ullmann article
named in the issue was used for no number.

## D-001 Route and boundary
Decision: ODH of ethane with nearly pure oxygen and steam as the only added diluent over a MoVNbTe
mixed oxide (M1 type) in a molten-salt-cooled multitubular reactor, with acetic acid recovered as a
co-product and unconverted ethane recycled. Boundary: ethane, oxygen, water and utilities at the
battery limit to polymer-grade ethylene, glacial acetic acid and surplus HP steam.
Reason: it is the variant the open patents with one consistent pilot run describe (SRC-1).
Rejected: air as the oxidant (nitrogen would have to pass the cold section and the ethane recycle);
CO2 as a soft oxidant or chemical looping (no comparable open run); a dry feed at 386 C with 92 %
ethylene selectivity (US 10 017 432 B2, example 1: laboratory, no acetic acid, and against SRC-3's
steam for catalyst stability).

## D-002 Capacity and product specifications
Decision: 400 kt/a of ethylene in 8000 h/a, 50.0 t/h (ASSUMED: world scale for a first plant, not a
client figure). Ethylene at least 99.9 mol% with acetylene at most 1 ppm(mol) (SRC-5), CO2 and
oxygen at most 5 ppm(mol) each (ASSUMED; no open polymer-grade specification read).
Result: 99.97 mol% (332 ppm ethane, 12 ppm methane), 0.3 ppm acetylene, 1.3 ppm CO2. Oxygen: the
treated gas holds 0.85 ppm; the model sends all of it overhead in T-401, so the product shows none.

## D-003 Feeds
Decision: ethane 99.0 mol% with 1.0 mol% methane, free of propane (ASSUMED; SRC-8 keeps propane out
because it gives C3 acids); oxygen 99.7 mol% with argon, asu-1's GOX; demineralised water. A real
ethane with 1 to 3 % propane needs a depropaniser ahead of the plant: not included.

## D-004 Reactor operating point and model
Decision: every feed ratio, the inlet pressure, the salt temperature, the conversion and the two main
selectivities come from one run, SRC-1 Table 3: ethane:oxygen:steam 59:24:17, 381 kPa(a), 316 C,
52.5 % conversion, 82.5 % to ethylene, 12 % to acetic acid. The specifications `oxygen` and `steam`
hold the ratios to the ethane at the mixer outlet with the recycle in it. The remaining 5.5 % of the
carbon: 0.05 % to acetylene (ASSUMED within SRC-3's "below 0.1 %"), the rest to CO and CO2 in the
ratio 3.6:1.5 of SRC-2, whose feed composition is not stated: this split is the one part of the model
that is not of the same run. The outlet gas is at 593 K (ASSUMED, 4 K above the salt), 330 kPa(a)
(ASSUMED).
Checks: the residual oxygen is 1.5 mol% of the gas behind the condensation against SRC-6's 0.54 to
0.70 % in a comparable run: the model burns too little, which means that the real run makes a little
more CO, CO2 or water than its rounded selectivities say. The surplus costs CO in the raw gas
treatment, not ethylene. The feed holds 0.29 mol of steam per mol of ethane, a little below the about
0.32 that SRC-3 gives for a stable catalyst; SRC-1's own run was stable for 1700 h.
The heat of reaction: 116.7 MW (Q2, core, elements basis); recomputed by scripts/balance.py from the
formation enthalpies, equal within 0.001 % (the plan's limit is 2 %). Ethane to ethylene gives
-105.5 kJ/mol, SRC-1 states -105.
Rejected: the industrial reference case of SRC-4 (33 % conversion): it leaves 7.9 mol% of oxygen,
whose removal by oxidation would burn a considerable part of the ethylene and overheat an adiabatic
bed; a mixture of conversion from one source and selectivities from another.
Not modelled: methane formed (below 0.1 %), C3 to C6 by-products (SRC-5), maleic acid.

## D-005 Feed mixing and heat recovery
Decision: the ethane is heated to 533 K against the reactor effluent (E-101, 18.3 MW, 60 K approach),
then mixed with 433 K steam and, last, with cold oxygen: 495 K at the reactor inlet, well above the
dew point. The tube inlets heat the gas up to reaction temperature with salt heat, which Q2 nets.
The dilution steam is raised in E-102 on the plant's own steam (16.4 MW). Catalyst volume about 146
m3 at SRC-1's GHSV (158 900 Nm3/h). The acetic acid is taken as a monomer in the gas; its
dimerisation at condensation would add to E-201's and T-201's duty (not counted).
Rejected: preheating the finished mixture, a hot flammable gas in an exchanger (D-014).

## D-006 Acetic acid recovery
Decision: water and acid condense at 313 K in T-201, whose top is washed with 5 % of the stripped
process water (3.4 t/h, ASSUMED). The 18.7 wt% acid is extracted with ethyl acetate (SRC-8): 1.3 kg of
solvent per kg of feed, 10 theoretical stages at 308 K, 99.8 % recovery (99.83 % with UNIFAC-LLE,
scripts/extraction.py). T-302 takes the solvent and the water overhead as the heteroazeotrope and
leaves glacial acid, 99.8 wt%; the raffinate is stripped in T-303.
Reason: distilling the acid from four times its mass of water would vaporise that water, and SRC-8
extracts.
Assumptions and limits: UNIFAC-LLE is a prediction and puts less ethyl acetate into the water than
handbooks give, so T-303's steam (0.08 kg/kg, ASSUMED) and the solvent loss are lower estimates;
hydrolysis of the ester to ethanol, minor acids and the CO2 dissolved in the condensate are not
modelled; T-302's reflux ratio of 0.5 is ASSUMED.

## D-007 Compression and raw gas treatment
Decision: three intercooled stages from 290 to 2650 kPa(a) (inside SRC-5's 25 to 35 bar(a)); then an
adiabatic catalytic bed at 503 K inlet that oxidises the acetylene (99.95 %) and 0.5 % of the ethylene
(the low end of SRC-5's range, ASSUMED) and consumes the residual oxygen (99.99 %) with CO, which is in
excess (2.6 mol CO per mol O2 at the inlet, SRC-5: at least 0.5). Two model steps, R201A and R201B,
stand for one reactor. The outlet is 613 K (340 C), below SRC-5's limit of 350 to 370 C with only 10 K
to spare. The interchanger E-201 heats the feed.
Reason: the oxygen must go before the demethaniser, where it would enrich with CO and methane (SRC-5).
Result: 0.85 ppm of oxygen in the treated gas, 25 ppm in the demethaniser overhead.
Rejected: selective hydrogenation of the acetylene (no hydrogen in the plant, and it leaves the oxygen).

## D-008 CO2 removal and drying
Decision: an amine wash takes the CO2 to about 120 ppm(mol) with 4 GJ of steam per t of CO2 (ASSUMED),
a caustic wash with 10 wt% soda at 3 mol NaOH per mol CO2 (SRC-14, ASSUMED) to about 1 ppm, molecular
sieves dry the gas (regeneration at five times the heat of vaporisation, ASSUMED). The CO2 goes to
atmosphere: 7.00 t/h of process CO2, with 0.02 % of the C2 (ASSUMED). The caustic tower's heat, about
0.01 MW, is left in the liquor. The amine's make-up is a cut-off flow in the LCI.
Not included: use or storage of this nearly pure CO2, the obvious abatement case.

## D-009 Cold separation, recycle and purge
Decision: the gas is chilled to its bubble point (248 K, 2400 kPa(a)) by the vaporising recycle ethane
(7.2 MW) and by propylene (6.8 MW). The demethaniser sends CO, methane and argon overhead at 173 K, the
ethylene refrigerant's level, with 0.56 % of the ethylene: the equilibrium loss at that temperature
(Peng-Robinson). The C2 splitter works at 1900 kPa(a) and returns 0.5 % of its ethylene with the
ethane. Its reflux ratio is 6.1, 1.15 times the minimum 5.32 of DWSIM's shortcut column; the binary
Underwood estimate of scripts/balance.py gives 4.36, and the higher one was taken. Of the ethane
bottoms 0.5 % are purged (ASSUMED) against the C3 to C6 by-products and propane that the model leaves
out. Ethane recycle 59.3 t/h, converged at the tear S37.
Not taken: a turbo-expander on the ethane let-down, further ethylene recovery from the tail gas.

## D-010 Duties and power
Decision: scripts/balance.py, on ideal-gas enthalpies for the hot side and Peng-Robinson for the cold
section: isentropic efficiency 0.78, drives 0.95, refrigeration at 60 % of the Carnot COP with the loads
lifted to the reboilers' level first (SRC-14's conventions, ASSUMED). Product gas compressor 9.7 MW,
refrigeration 17.6 MW: 27.3 MW or 546 kWh per t of ethylene. The script's first-law balance over the
plant closes within 0.8 MW of 216 MW rejected and exported. Pumps, the salt circulation, the boiler fan
and the oxygen compression (in asu-1's inventory) are not in this figure (L-4).

## D-011 Tail gas, steam and CO2 balance
Decision: the demethaniser overhead (76 wt% CO) and the ethane purge burn in F-401 with 3 mol% of oxygen
in the wet flue gas (ASSUMED), flue gas at 423 K, no casing loss (L-4): 7.12 t/h of fired CO2 and 19.4 MW
of steam. All own users (dilution steam, amine, dryers, solvent column,
stripper: 57.2 MW) take steam from the reactor's 116.7 MW and the boiler; the surplus, 78.9 MW, is exported as HP
steam at 4000 kPa(a), 523 K, 65 K below the salt.
CO2 of the plant, unallocated: process 0.140 and fired 0.142 kg per kg of ethylene, kept apart in
scripts/balance.py, lca/lca.yaml and here (the inventory's emission:CO2 is their sum).
Alternative not taken: turbine drives for K-301 and K-701 on the HP steam, which would cancel most of
the power purchase and of the steam export; an energy optimisation is a later step.

## D-012 DWSIM cross-check
Decision: `cheme process simulate --check` with DWSIM 9.0.5 and Peng-Robinson converges for the gas
side and the C2 splitter (process/simulation.yaml lists what is excluded and why). It is a check, not
the source of values, because one DWSIM model cannot carry the plant: core does not translate a
`selectivity:` reactor, the acid section has two liquid phases and an associating acid, the washes are
electrolyte systems. The plant is therefore solved by `cheme process propagate` and scripts/balance.py
under the balance-output contract (library ADR 0027).

| quantity | flowsheet | DWSIM |
|---|---|---|
| feed/effluent exchanger Q1 | 18.3 MW | 18.6 MW |
| effluent behind it, S9 | 442.7 K | 440.8 K |
| compressor power Q6 | 9.71 MW | 8.85 MW (real gas: 9 % less) |
| raw gas treatment outlet S17 | 612.7 K | 610.5 K |
| interchanger Q4 | 12.6 MW | 13.6 MW |
| treated gas cooler Q8 | 9.38 MW | 9.32 MW |
| C2 splitter reboiler Q17 | 31.8 MW | 31.6 MW |
| C2 splitter condenser Q16 | 28.0 MW (vapour product) | 32.5 MW (condenses the product too) |

The flowsheet keeps the script's values; the compressor's power is the conservative one.

## D-013 LCI
Decision: preliminary gate-to-gate LCI per kg of ethylene. Exergy allocation over ethylene, acetic acid
and the exported steam, the library's rule for exported steam beside material products
(docs/system-model.md section 2, ADR 0056): 87.2, 8.7 and 4.1 %. Chemical exergies on the ideal gas:
ethylene 48 524, acetic acid 15 350 kJ/kg. By mass, without the steam, ethylene would carry 76.1 % and
the acid 23.9 %: the acid's oxygen is mass without chemical exergy, so the choice moves the acid's
burden by a factor of almost three and has to be stated with any result for the acid.
The oxygen links to asu-1, the ethane to the shared mapping. Gaps on purpose: the MoVNbTe catalyst
(33 t/a, from SRC-1's GHSV with an ASSUMED density and life) and its disposal, because no entry of
lci/mappings.yaml holds niobium and tellurium.
No market change: the route is not in today's production mix, so markets/ethylene.yaml keeps its shares.

## D-014 Flammability of the reactor feed: an engineering hold
Decision: state the margin and hold (H-1) the design until it is shown; the feed composition stays the
pilot's.
- Without the steam, the feed holds 71.1 mol% ethane in ethane and oxygen. The upper limit of ethane in
  oxygen is 66.0 vol% at ambient conditions (SRC-11): 5.1 points on the rich side.
- With the steam counted as inert, the feed holds 23.9 mol% oxygen. A straight line between the upper
  limits in oxygen (34.0 % O2, no inert) and in air (about 12.5 % ethane, 18.4 % O2, 69 % N2; SRC-12)
  gives about 30 % oxygen at 17 % inert: about 6 points of margin, at ambient conditions, with nitrogen
  in place of steam.
- At temperature the margin goes. SRC-12's rule for paraffins in air, applied to oxygen as an
  indication, raises the upper limit to about 75 % at the reactor inlet (222 C) and 80 % at the salt
  temperature, above the feed's 71 %; pressure raises it further. The mixed feed must be taken as
  flammable at reactor inlet conditions.
- Behind the reactor, the gas is outside the range: 1.5 mol% oxygen at most, against a least oxygen
  content for ethane of about 9 % at 2650 kPa(a) (SRC-12, eq. 44, 26 C); the demethaniser overhead
  holds 25 ppm.
Consequences drawn in the flowsheet: oxygen added last, next to the reactor, into gas already hot, no
exchanger or drum in the mixed gas. Hold H-1, to close before basic engineering: measured limits for
ethane, oxygen and steam at 200 to 320 C and 3 to 4 bar(a), and the mixer, flame arrest and tube-sheet
design that follow. The model does not cover oxygen control failure, start-up or shut-down.

## D-015 Benchmarks
Decision: four KPIs in benchmarks/olefins.yaml. Ethane and acetic acid per kg of ethylene have open
references: the selectivities of SRC-4 taken at complete ethane recycle (1.320 and 0.324 kg/kg), and
SRC-15's 1.86 kg/kg of a process study with a poorer yield. The electricity and the direct CO2 per t
have no open reference.

## Core features used and limits
Used: `selectivity:` conversion steps, `tears:` with `specs:` (four tears, six specifications),
`recovery:`, conversion duties on the elements basis, `cheme process simulate --check`,
`cheme assess lca`.

- L-1: no benchmarked property package of core covers this mixture; `property_method` is a placeholder.
- L-2: `selectivity:` is not translated to DWSIM, so the reactor has no second solution; its element
  balance and heat are checked by scripts/balance.py instead.
- L-3: `cheme process extract` has no parameters for water, acetic acid and ethyl acetate, so the
  extraction is checked with UNIFAC-LLE in scripts/extraction.py.
- L-4: heat losses, pumps, the molten-salt circulation and fans are not counted.

## Open items
- H-1 flammability of the mixed feed (D-014).
- Catalyst life and density (D-013); the CO to CO2 split at the design point (D-004).
- By-products from C3 on and minor acids, which set the purge (D-009) and the acid's quality (D-006).
- Measured tie lines for the extraction; hydrolysis of the solvent (D-006).
- Heat integration and steam turbine drives (D-011).
