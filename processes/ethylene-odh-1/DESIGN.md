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
| SRC-1 | US 12 829 514 B2 (Clariant International Ltd, Linde GmbH), https://patents.google.com/patent/US12829514B2/en, and WO 2022/194793 A1 of the same family, https://patents.google.com/patent/WO2022194793A1/en | example 5 and Table 3: about 1700 h in a molten-salt-cooled pilot tube with a three-layer bed; feed ethane:oxygen:steam 59:24:17 by moles, inlet 3.81 bar(a), salt 316 C, GHSV 1088 1/h, 2.13 kg of active mass; ethane conversion about 52.5 %, selectivity to ethylene about 82.5 %, to acetic acid about 12 %; FIG. 2 plots the conversion and the selectivities to ethylene, acetic acid, CO and CO2 over the run (read off the PDF of the WO publication, about 0.2 points of reading error); description: reaction enthalpy ethane to ethylene -105 kJ/mol; claims: steam 10 to 50 vol%, 2 to 6 bar(a) preferred | read; patent, facts only | D-004, D-005 |
| SRC-2 | US 12 780 763 B2 (Clariant International Ltd, Linde GmbH), https://patents.google.com/patent/US12780763B2/en | Table 3: a run of the same pilot at 49.6 % conversion with selectivities 82.0 (ethylene), 12.9 (acetic acid), 3.6 (CO) and 1.5 % (CO2) | read; patent, facts only | comparison with SRC-1's CO and CO2 only (D-004) |
| SRC-3 | Weis et al. (2026) Impact of Reaction Conditions on Product Distribution in ODH of Ethane over MoVNbTeOx Catalysts, Ind. Eng. Chem. Res. 65(40):21525, doi:10.1021/acs.iecr.6c02345 | methane and acetylene selectivities each below 0.1 % above 20 % conversion; steam to ethane of about 0.32 and more avoids deactivation; acetylene and oxygen removed in a gas clean-up reactor | read; CC BY | D-004, D-007 |
| SRC-4 | Weis et al. (2026) Hybrid Modeling of Multi-Tubular Reactors for ODH of Ethane over MoVNbTeOx Catalysts, Ind. Eng. Chem. Res. 65(48):24965, doi:10.1021/acs.iecr.6c04872 | industrial reference case: conversion 33.18 %, oxygen conversion 63.15 %, selectivities 81.20 / 12.28 / 4.07 / 2.46 % (ethylene, acetic acid, CO, CO2), 7.9 mol% residual oxygen, 300 C, 3.0 bar | read; CC BY | rejected as the design point (D-004); benchmark (D-015) |
| SRC-5 | EP 4 778 909 A1 (Linde GmbH), https://patents.google.com/patent/EP4778909A1/en | raw gas treatment behind the compression at 5 to 50, in particular 25 to 35 bar(a); inlet 200 C and above, in particular 230 C; outlet at most 350 to 370 C; GHSV 1000 to 15 000 1/h; ethylene loss below 2 % down to below 0.5 %; CO to oxygen counted per oxygen ATOM, where 1 is stoichiometric: at least 0.5, better 1.1 or 1.25, at most 3.2; per O2 molecule the numbers double; temperature rise 40 to 150 K; ethyne in the ethylene below 2, in particular below 1 vol-ppm; oxygen removed before the demethaniser, where it would enrich; CO2 by amine and caustic; C3 to C6 by-products | read; patent, facts only | D-007 to D-009 |
| SRC-6 | US 12 454 500 B2 (Linde GmbH), https://patents.google.com/patent/US12454500B2/en | THE SAME RUN as SRC-1 (feed 59:24:17, 3.81 bar(a), GHSV 1088 1/h, about 1700 h, the same conversion and selectivities). Table 1, 167 to 215 h: salt 314.0 C, conversion 52.3 %, residual oxygen 0.70 mol% of the dry product gas, measured behind the condensation, and 0.46 mol% of the moist gas, calculated. Table 2, 1240 to 1340 h: 318.9 C, 0.408 and 0.417 mol O2 per mol ethane, 0.54 and 0.65 mol% | read; patent, facts only | conversion, salt temperature and residual oxygen of D-004 |
| SRC-7 | US 12 735 372 B2 (Linde GmbH), https://patents.google.com/patent/US12735372B2/en | 43 345 tubes for a 250 kt/a case of its own | read; patent, facts only | order of magnitude (D-005) |
| SRC-8 | WO 2017/072086 A1, https://patents.google.com/patent/WO2017072086A1/en | acetic acid extracted from the condensate with ethyl acetate (or MTBE), the solvent distilled off and recycled; propane kept out of the feed because it gives C3 acids; 50 to 55 % conversion | read; patent, facts only | D-003, D-006 |
| SRC-9 | WO 2018/153831 A1 (Shell), https://patents.google.com/patent/WO2018153831A1/en | oxygen, CO and acetylene removed at 200 to 260 C over a copper-zinc oxide catalyst; then amine and caustic, drying, cryogenic distillation, ethane recycle | read; patent, facts only | D-007 to D-009 |
| SRC-10 | US 10 975 015 B2 (Linde GmbH), https://patents.google.com/patent/US10975015B2/en | compression to 15 to 25 bar, amine wash; the water partial pressure shifts the ratio of acetic acid to ethylene | read; patent, facts only | D-007, D-008 |
| SRC-11 | Coward, H. F., Jones, G. W. (1952) US Bureau of Mines Bulletin 503, https://www.osti.gov/biblio/7355338 | p. 56: ethane in oxygen flammable from 3.05 to 66.0 vol% (ambient conditions, 2 cm tube, upward) | read; US government work | D-014 |
| SRC-12 | Zabetakis, M. G. (1965) US Bureau of Mines Bulletin 627, https://digital.library.unt.edu/ark:/67531/metadc1444558/ | ethane in air to about 12.5 vol% at 25 C (Fig. 29, read off); least oxygen for flame propagation in ethane, nitrogen and air at 26 C: 12.60 - 1.36 log10 P, P in psia (eq. 44); least oxygen in air and nitrogen at 26 C and atmospheric pressure, read off the tips of the curves: ethylene about 10 % (Fig. 54), CO about 6 % (Fig. 126); benzene 11.4 % at 25 C, 10.1 % at 150 C; acetylene in air ignites from 305 C; the upper limit of a paraffin rises by 0.0721 % of its 25 C value per K (section on temperature) | read; US government work | D-014 |
| SRC-13 | the `chemicals` 1.5.2 and `thermo` 0.6.1 packages | ideal-gas formation enthalpies, entropies and heat capacities, heats of vaporisation at the normal boiling point and liquid heat capacities (CRC tables), IAPWS-95 vapour pressure and enthalpies of water and steam; Peng-Robinson with ChemSep's binary parameters; UNIFAC-LLE | single values, not open data (library ADR 0037) | materials.yaml, scripts/ |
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
Result: 99.97 mol% (335 ppm ethane, 12 ppm methane), 0.3 ppm acetylene, 1.0 ppm CO2. Oxygen: the
treated gas holds 0.4 ppm; the model sends all of it overhead in T-401, so the product shows none.

## D-003 Feeds
Decision: ethane 99.0 mol% with 1.0 mol% methane, free of propane (ASSUMED; SRC-8 keeps propane out
because it gives C3 acids); oxygen 99.7 mol% with argon, asu-1's GOX; demineralised water. A real
ethane with 1 to 3 % propane needs a depropaniser ahead of the plant: not included.

## D-004 Reactor operating point and model
Decision: one window of one pilot run, 167 to 215 h on stream, which SRC-6 reports as stable. SRC-1 and
SRC-6 describe the same run, so nothing is taken from another experiment:

| quantity | value | source |
|---|---|---|
| inlet pressure, GHSV | 381 kPa(a), 1088 1/h | SRC-1 Table 3 |
| salt temperature | 314.0 C | SRC-6 Table 1 (SRC-1 names 316 C for the whole run) |
| ethane conversion | 52.3 % | SRC-6 Table 1 |
| carbon selectivity to ethylene, acetic acid, CO, CO2 | 82.26, 12.16, 3.62, 1.91 % | SRC-1 FIG. 2, read as 82.2, 12.15, 3.62 and 1.91 (sum 99.9), closed to 100 % |
| acetylene | 0.05 % | ASSUMED, below SRC-3's 0.1 % |
| steam to ethane | 17:59 | SRC-1 Table 3 |
| residual oxygen of the dry product gas | 0.70 mol% | SRC-6 Table 1, measured |
| oxygen to ethane | 0.3999 | from the oxygen balance over the values above |

Reconciling the oxygen: conversion, selectivities, feed ratio and residual oxygen are one more than the
balance needs, and the oxygen feed is the least exact of them, printed as a whole number. At exactly
59:24 (0.4068) the balance would leave 1.4 mol% of oxygen in the dry gas, twice the measurement. The
ratio that leaves the measured 0.70 % is 0.3999, that is 59:23.6:17, which rounds to the printed
59:24:17; the change is 1.7 % of the oxygen feed. The model's gas behind T-201 holds 0.69 mol% (dry): the
methane and argon of the plant's feeds dilute it a little. The specifications `oxygen` and `steam` hold
the ratios at the mixer outlet with the recycle in it.
Limits of the reconciliation: the residual is a small difference of large numbers, 0.1 point of the
ethylene selectivity burnt to CO instead moves it by about 0.1 mol%. SRC-6 gives 0.408 for a later
window (1240 h), which with this window's yields would leave 1.5 %: the feed analysis and the product
analysis of the pilot disagree by 1 to 2 % of the oxygen, and the balance cannot say which is right.
SRC-6's calculated 0.46 % for the moist gas is not reproduced either (0.36 % here); its method is not
stated, and only the measured dry value is used.
The outlet gas is at 591 K (ASSUMED, 4 K above the salt), 330 kPa(a) (ASSUMED). The feed holds 0.29 mol of
steam per mol of ethane, a little below the about 0.32 that SRC-3 gives for a stable catalyst; the run
itself was stable for 1700 h.
The heat of reaction: 119.1 MW (Q2, core, elements basis); recomputed by scripts/balance.py from the
formation enthalpies, equal within 0.001 % (the plan's limit is 2 %). Ethane to ethylene gives
-105.5 kJ/mol, SRC-1 states -105.
Rejected: the first version of this decision, which took the conversion and two selectivities rounded
from SRC-1's text and the CO to CO2 ratio of SRC-2's run, and so left 1.6 mol% of oxygen, more than twice
the measured value; the industrial reference case of SRC-4 (33 % conversion), consistent in itself, but
with 7.9 mol% of oxygen, whose removal by oxidation would burn a considerable part of the ethylene and
overheat an adiabatic bed.
Not modelled: methane formed (below 0.1 %), C3 to C6 by-products (SRC-5), maleic acid.

## D-005 Feed mixing and heat recovery
Decision: the ethane is heated to 533 K against the reactor effluent (E-101, 18.4 MW, 58 K approach),
then mixed with 433 K steam and, last, with cold oxygen: 495 K at the reactor inlet, well above the
dew point. The tube inlets heat the gas up to reaction temperature with salt heat, which Q2 nets.
The dilution steam is raised in E-102 on the plant's own steam (16.5 MW). Catalyst volume about 146
m3 at SRC-1's GHSV (159 000 Nm3/h). The acetic acid is taken as a monomer in the gas; its
dimerisation at condensation would add to E-201's and T-201's duty (not counted).
Rejected: preheating the finished mixture, a hot flammable gas in an exchanger (D-014).

## D-006 Acetic acid recovery
Decision: water and acid condense at 313 K in T-201, whose top is washed with 5 % of the stripped
process water (3.4 t/h, ASSUMED). The 18.9 wt% acid is extracted with ethyl acetate (SRC-8): 1.3 kg of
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
adiabatic catalytic bed at 503 K inlet that oxidises the acetylene (99.95 %) and 0.2 % of the ethylene
(ASSUMED, inside SRC-5's particular limit of below 0.5 %) and consumes the residual oxygen (99.99 %)
with CO. Two model steps, R201A and R201B, stand for one reactor. The interchanger E-201 heats the feed.
CO to oxygen: CO + 1/2 O2 -> CO2 needs 2 mol of CO per mol of O2. The inlet holds 5.6 mol of CO per mol of
O2 (0.69 mol% O2), 2.8 times the stoichiometric amount. SRC-5 counts per oxygen atom, where 1 is
stoichiometric; in its terms the gas has 2.8, inside its 0.5 to 3.2. Its lower bound of 0.5 is half the
stoichiometric amount: there the rest of the oxygen burns hydrocarbons.
The oxygen bounds the ethylene loss: of the 28.5 kmol/h that enter, the acetylene takes 2.7, 0.2 % of the
ethylene takes 10.8 and the CO the remaining 14.9. A loss of 0.5 % would need 27.1 beside the acetylene's
2.7, more than there is.
Reason: the oxygen must go before the demethaniser, where it would enrich with CO and methane (SRC-5).
Result: the bed warms by 50 K to 553 K (280 C), inside SRC-5's 40 to 150 K and well below its limit of 350
to 370 C; 0.4 ppm of oxygen in the treated gas, 9 ppm in the demethaniser overhead.
Rejected: selective hydrogenation of the acetylene (no hydrogen in the plant, and it leaves the oxygen).

## D-008 CO2 removal and drying
Decision: an amine wash takes the CO2 to about 90 ppm(mol) with 4 GJ of steam per t of CO2 (ASSUMED),
a caustic wash with 10 wt% soda at 3 mol NaOH per mol CO2 (SRC-14, ASSUMED) to about 1 ppm, molecular
sieves dry the gas (regeneration at five times the heat of vaporisation, ASSUMED). The CO2 goes to
atmosphere: 5.38 t/h of process CO2, with 0.02 % of the C2 (ASSUMED). The caustic tower's heat, about
0.01 MW, is left in the liquor. The amine's make-up is a cut-off flow in the LCI.
Not included: use or storage of this nearly pure CO2, the obvious abatement case.

## D-009 Cold separation, recycle and purge
Decision: the gas is chilled to its bubble point (244 K, 2400 kPa(a)) by the vaporising recycle ethane
(7.2 MW) and by propylene (7.2 MW). The demethaniser sends CO, methane and argon overhead at 173 K, the
ethylene refrigerant's level, with 0.70 % of the ethylene: the equilibrium loss at that temperature
(Peng-Robinson). The C2 splitter works at 1900 kPa(a) and returns 0.5 % of its ethylene with the
ethane. Its reflux ratio is 6.1, 1.15 times the minimum 5.30 of DWSIM's shortcut column; the binary
Underwood estimate of scripts/balance.py gives 4.38, and the higher one was taken. Of the ethane
bottoms 0.5 % are purged (ASSUMED) against the C3 to C6 by-products and propane that the model leaves
out. Ethane recycle 59.9 t/h, converged at the tear S37.
Not taken: a turbo-expander on the ethane let-down, further ethylene recovery from the tail gas.

## D-010 Duties and power
Decision: scripts/balance.py, on ideal-gas enthalpies for the hot side and Peng-Robinson for the cold
section: isentropic efficiency 0.78, drives 0.95, refrigeration at 60 % of the Carnot COP with the loads
lifted to the reboilers' level first (SRC-14's conventions, ASSUMED). Product gas compressor 9.7 MW,
refrigeration 18.5 MW: 28.2 MW or 564 kWh per t of ethylene. The script's first-law balance over the
plant closes within 0.7 MW of 218 MW rejected and exported. Pumps, the salt circulation, the boiler fan
and the oxygen compression (in asu-1's inventory) are not in this figure (L-4).

## D-011 Tail gas, steam and CO2 balance
Decision: the demethaniser overhead (80 wt% CO) and the ethane purge burn in F-401 with 3 mol% of oxygen
in the wet flue gas (ASSUMED), flue gas at 423 K, no casing loss (L-4): 8.66 t/h of fired CO2 and 22.6 MW
of steam. All own users (dilution steam, amine, dryers, solvent column,
stripper: 55.7 MW) take steam from the reactor's 119.1 MW and the boiler; the surplus, 85.9 MW, is exported as HP
steam at 4000 kPa(a), 523 K, 65 K below the salt.
Boiler feed water of the exported steam: 1.53 t per MWh, 131 t/h or 2.6 kg per kg of ethylene, if no
condensate returns. Basis (IAPWS-95, scripts/balance.py): saturated steam at 4000 kPa(a), 2800.8 kJ/kg,
from feed water at 378.15 K (105 C, ASSUMED, the library's default for exported steam) and the same
pressure, 443.1 kJ/kg; 3600 / 2357.7 = 1.527 t/MWh. Blowdown would come on top. Whether the steam's users
return the condensate is not known, so this water is not an exchange of the LCI but a declared
exclusion, and not a small one: six times the dilution steam's water.
CO2 of the plant, unallocated: process 0.108 and fired 0.173 kg per kg of ethylene, kept apart in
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
| feed/effluent exchanger Q1 | 18.4 MW | 18.7 MW |
| effluent behind it, S9 | 439.9 K | 438.1 K |
| compressor power Q6 | 9.67 MW | 8.81 MW (real gas: 9 % less) |
| raw gas treatment outlet S17 | 553.5 K | 552.2 K |
| interchanger Q4 | 12.6 MW | 13.6 MW |
| treated gas cooler Q8 | 4.14 MW | 4.06 MW |
| C2 splitter reboiler Q17 | 31.8 MW | 31.5 MW |
| C2 splitter condenser Q16 | 28.0 MW (vapour product) | 32.5 MW (condenses the product too) |

The flowsheet keeps the script's values; the compressor's power is the conservative one.

## D-013 LCI
Decision: preliminary gate-to-gate LCI per kg of ethylene. Exergy allocation over ethylene, acetic acid
and the exported steam, the library's rule for exported steam beside material products
(docs/system-model.md section 2, ADR 0056): 86.8, 8.8 and 4.5 %. Chemical exergies on the ideal gas:
ethylene 48 524, acetic acid 15 350 kJ/kg. By mass, without the steam, ethylene would carry 75.8 % and
the acid 24.2 %: the acid's oxygen is mass without chemical exergy, so the choice moves the acid's
burden by a factor of almost three and has to be stated with any result for the acid.
The oxygen links to asu-1, the ethane to the shared mapping. Gaps on purpose: the MoVNbTe catalyst
(33 t/a, from SRC-1's GHSV with an ASSUMED density and life) and its disposal, because no entry of
lci/mappings.yaml holds niobium and tellurium.
No market change: the route is not in today's production mix, so markets/ethylene.yaml keeps its shares.

## D-014 Flammability from the mixer to the tail gas: an engineering hold
Decision: state what is known and hold (H-1) the design of every section that carries the oxygen until
its actual gas is shown to be safe; the feed composition stays the pilot's.

The reactor feed:
- Without the steam, the feed holds 71.4 mol% ethane in ethane and oxygen. The upper limit of ethane in
  oxygen is 66.0 vol% at ambient conditions (SRC-11): 5.4 points on the rich side.
- With the steam counted as inert, the feed holds 23.6 mol% oxygen. A straight line between the upper
  limits in oxygen (34.0 % O2, no inert) and in air (about 12.5 % ethane, 18.4 % O2, 69 % N2; SRC-12)
  gives about 30 % oxygen at 17 % inert: about 6 points of margin, at ambient conditions, with nitrogen
  in place of steam.
- At temperature the margin goes. SRC-12's rule for paraffins in air, applied to oxygen as an
  indication, raises the upper limit to about 75 % at the reactor inlet (222 C) and 80 % at the salt
  temperature, above the feed's 71 %; pressure raises it further. The mixed feed must be taken as
  flammable at reactor inlet conditions.

Behind the reactor, no mixture is shown to be outside the flammable range either. The normal oxygen
contents are low, which is an indication, not a proof. Least oxygen contents that could be read (SRC-12),
all at 26 C, in air diluted with nitrogen, for one fuel at a time:
- ethane 10.3 % at 330 kPa(a) and 9.1 % at 2650 kPa(a) (eq. 44); ethylene about 10 % and carbon monoxide
  about 6 %, both at atmospheric pressure (read off Fig. 54 and 126).

The gases of this plant are none of these:

| where | T, P | fuels, mol% | O2, normal case |
|---|---|---|---|
| R-101 outlet, E-101 (S8, S9) | 591 to 440 K, 330 to 310 kPa(a) | C2H6 24.9, C2H4 22.6, acetic acid 3.3, CO 2.0, C2H2 0.014 (H2O 45.4) | 0.36 % |
| T-201 gas, K-301 (S10 to S14) | 313 K, in the stages to 366 K, 290 to 2650 kPa(a) | C2H6 47.4, C2H4 43.0, CO 3.8, C2H2 0.026 | 0.68 to 0.69 % |
| E-201, R-201 inlet (S15) | 503 K, 2600 kPa(a) | C2H6 48.5, C2H4 44.0, CO 3.9, C2H2 0.027 | 0.69 % |
| R-201 outlet to T-401 (S17 to S30) | 553 to 244 K, 2560 to 2400 kPa(a) | C2H6 48.7, C2H4 44.0, CO 3.1 | 0.4 ppm |
| T-401 overhead (S31) | 173 K, 2380 kPa(a) | CO 76.2, CH4 13.1, C2H4 7.5 | 9 ppm |

- Not covered by the readings: mixtures of ethylene, ethane, CO and acetylene; ethylene and CO above
  atmospheric pressure; steam as the diluent; temperatures up to 591 K. Heat and, for ethane, pressure
  lower the least oxygen content (SRC-12 measures 11.4 % at 25 C and 10.1 % at 150 C for benzene). The
  figure for ethane, used alone in the first version of this decision, is not the lowest of those read: that of CO is.
- Hot sections can ignite or react without a source: SRC-12 gives 305 C (578 K) for acetylene in air at
  atmospheric pressure, below the reactor outlet's 591 K. No value was read for the mixtures.
- The low contents hold only while both reactors convert. Without conversion in R-101 its feed, with
  23.6 % oxygen, passes on, and drying raises that to 28 %. Without conversion in R-201 the oxygen and the
  unburnt CO collect in the T-401 overhead: 12.5 % O2 in a gas of 70 % CO, about twice the reading for CO;
  that reading is reached when about 40 % of R-201's oxygen conversion is lost (scripts/balance.py, at the
  normal flows). SRC-5 names the same enrichment as a reason to remove the oxygen.
- Air drawn into the ethyl acetate system, the fuel gas line or the CO2 vent is outside this decision; it
  belongs to the HAZOP.

Consequences drawn in the flowsheet: oxygen added last, next to the reactor, into gas already hot, no
exchanger or drum in the mixed gas; the oxygen removed ahead of the cold section.

Hold H-1, to close before basic engineering, for the whole path of the oxygen and not only the mixed
feed. Needed are measured flammable limits, least oxygen contents and ignition temperatures of the
actual mixtures, with the normal and the upset compositions, at the highest temperature and pressure of
each section:
- H-1a M-101 to the tube sheet: ethane, oxygen and steam, 495 K at the inlet and up to the salt's 587 K, 381
  kPa(a); then the mixer, flame arrest and tube-sheet design.
- H-1b R-101 outlet, E-101 and T-201: the wet effluent, 591 to 313 K, 330 to 290 kPa(a), up to the oxygen
  content of a loss of conversion or an uneven flow through the tubes.
- H-1c K-301, V-301 and E-201 with the R-201 inlet: the dry gas with its acetylene and CO, 313 to 503 K, up to
  2650 kPa(a); also the decomposition of acetylene and ethylene without oxygen.
- H-1d R-201 to T-401 and the tail gas: the CO-rich overhead at 173 K and 2380 kPa(a) and warmed to ambient in the
  fuel line, with the oxygen that a partial or full loss of R-201 lets through.

The limits of the oxygen trips (FFZ-106, AZ-115) and the action on AI-215 and AI-405 follow from these
data with a safety margin; until then no oxygen content is stated as safe. The model does not cover
oxygen control failure, start-up or shut-down, which the same tests and the HAZOP must.

## D-015 Benchmarks
Decision: four KPIs in benchmarks/olefins.yaml. Ethane and acetic acid per kg of ethylene have open
references: the selectivities of SRC-4 taken at complete ethane recycle (1.320 and 0.324 kg/kg), and
SRC-15's 1.86 kg/kg of a process study with a poorer yield. The electricity and the direct CO2 per t
have no open reference.

## D-016 Line and instrument lists at concept
Decision: both lists are filled now, as the plan of #1479 asks, as far as a flowsheet without P&IDs
carries them.
- piping/line-list.yaml: one line for each of the 51 material streams that run between two items, with
  service, ends and a first-pass DN from an ASSUMED velocity (gas 20 m/s below 1000 kPa(a), 15 m/s above,
  liquid 1.5 m/s, ideal-gas density). scripts/line_sizes.py calculates the DN and fails when the list
  or its stream coverage differs. Three streams are inside one item and have no line (S16, S25, S46).
- control/instrument-list.yaml: 66 functions, those that the six specifications, the operating point,
  the product limits, the separations and hold H-1 ask for.
Left to the P&IDs, because nothing in the design fixes them yet: utility, salt, amine and refrigerant
lines, pressure classes and materials; local and vessel instruments, relief devices, loops and set
points; trips, which the instrument list only proposes for the HAZOP (control/cause-effect.yaml stays
empty).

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
- H-1 flammability of the mixed feed and of the gases behind the reactor, H-1a to H-1d (D-014).
- The boiler feed water of the exported steam, about 131 t/h, is not in the inventory (D-011).
- Catalyst life and density (D-013); the pilot's oxygen balance, open by 1 to 2 % of the feed (D-004).
- By-products from C3 on and minor acids, which set the purge (D-009) and the acid's quality (D-006).
- Measured tie lines for the extraction; hydrolysis of the solvent (D-006).
- Heat integration and steam turbine drives (D-011).
