# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Concept stage, unreviewed (issue ChemE-as-Code/process-library#736). All facts and numbers are
in our own words with the source named; estimates are marked ASSUMED.

## Sources

| id | source | locator | access | used for |
|---|---|---|---|---|
| SRC-1 | US 4,476,333 A (Deutsche Texaco, 1984), continuous production of secondary butyl alcohol | description; Examples I to III (150 degC, 70 bar, 1.2 litres of resin) | Google Patents | hydration conditions, conversion, selectivity, recycle gas, water separation, C4 column pressure and reflux, water left in the crude alcohol (D-003 to D-005) |
| SRC-2 | US 5,723,679 A (1998), methyl ethyl ketone from secondary butyl alcohol over a copper silica catalyst | description, Examples, claim 1 (210 to 350 degC, 1 to 5 atm) | Google Patents | catalyst family, temperature and pressure window, the selectivity of a commercial catalyst (95 %) and of its own (D-006) |
| SRC-3 | US 2,647,861 A (Standard Oil Development, 1953), purification of ketones by distillation | Table I (a crude ketone), Table III (water in the azeotrope against pressure), Figures 1 and 2 | Google Patents | crude ketone analysis, dewatering by the pressure azeotrope with a decanter, check of the calculated azeotrope (D-006, D-009) |
| SRC-4 | Block T.J., Gamboa Palacios S., Van Dril A.W.N. (2020), Decarbonisation options for Large Volume Organic Chemical Production, Shell Pernis, PBL and TNO (MIDDEN), publication 4274 | pp. 17 to 19 (routes, 92 % of the 2006 capacity), Table 5 (energy), Table 6 (yields), Table 7 (capacities) | open PDF, [pbl.nl](https://pbl.nl/downloads/pbl-2020-decarbonisation-options-for-large-volume-organic-chemical-production-shell-pernis-4274pdf) | capacity, route share, the energy comparison (D-001, D-002, D-012); the works it cites were not read here |
| SRC-5 | library processes `mtbe-1`, `tert-butanol-1`, `butadiene-1`, `acetone-ipa-1`, `hydrazine-1` | their DESIGN.md, lca datasets | this repository | raffinate subdivision, allocation, the consumer (D-012) |
| SRC-6 | library estimate `butanone-from-1-butene-wacker-oxidation` | `lci/open/chemicals-feeds-w7.yaml` | this repository | comparison (D-012) |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | formation enthalpies ATCT_G, CRC and WEBBOOK; entropies CRC and YAWS; heat capacities TRCIG and HEOS_FIT; critical data, vapour pressures and heats of vaporization as the packages choose them; Peng-Robinson; modified UNIFAC (Dortmund) with the DOUFIP2016 parameters | open-source packages queried 2026-12; single values, facts only, not open data (library ADR 0037); the underlying works were not read here | equilibria, duties, temperatures, azeotropes (D-004 to D-011) |

Not used: Ullmann's, Kirk-Othmer and other licensed encyclopedias or databases; no ecoinvent or
other licensed LCI values.

## D-001 Route: 2-butanol made on site by direct hydration, then dehydrogenation (2026-12-24)
Decision: butanone by gas-phase dehydrogenation of 2-butanol, the 2-butanol **made on site** by
direct hydration of the n-butenes of a C4 raffinate-2 on an acidic resin, and fed undistilled.
Reason: issue #736 prefers on-site 2-butanol if open sources support it. SRC-1 gives a complete
mass balance of the hydration and the recovery of an alcohol dry enough for the dehydrogenation, so
it does. The library has no 2-butanol producer, so a purchased feed would be an LCI gap. SRC-4
reports (citing an encyclopedia not read here) that about 92 % of the world's 2006 butanone
capacity dehydrogenated 2-butanol.
Rejected: purchased 2-butanol (see above). Hydration with sulfuric acid, which SRC-4 describes at
Pernis: its acid reconcentration dominates the steam use, and no open mass balance was found.
Direct oxidation of n-butenes (the route of the library's open estimate SRC-6): another process.
Assumptions: the route share says nothing about how the 2-butanol is hydrated; no open source with
the split between direct and sulfuric acid hydration was found.

Consumption check: 2-butanol in the crude alcohol S20 is 1.068 kg per kg of product, above the
stoichiometric 1.028 kg/kg (74.12 / 72.11). Hydrogen made and exported is 0.0282 kg/kg, against
0.0280 kg/kg by stoichiometry (2.016 / 72.11); the condensation to C8 ketones adds a little.

## D-002 Capacity and product grade (2026-12-24)
Decision: 90 kt/a, 11 250 kg/h in 8000 h/a; 99.78 wt% butanone with 0.19 wt% 2-butanol and
0.03 wt% water, cooled to 308 K.
Reason: 90 kt/a is the butanone capacity SRC-4 gives for Pernis (Table 7).
Assumptions: 8000 h (ASSUMED); the grade follows from the ASSUMED splits of C-201 and C-202 (D-009);
no commercial specification was read.

## D-003 Feed: raffinate-2 (2026-12-24)
Decision: raffinate-2 with 87 wt% n-butenes and 13 wt% butanes, the feed of SRC-1's Example I. It
is one stream, booked as three terminals (converted n-butenes S1, passing n-butenes S2, butanes S3)
for the LCI (D-012). The n-butenes are one component on the data of trans-2-butene, the isomer
with the least exothermic hydration, so that the reactor's heat is not overstated (1-butene
would give 11 kJ/mol more).
Assumptions: no isobutene or butadiene in the feed (ASSUMED: isobutene would go to tert-butanol,
butadiene would foul the resin). A real raffinate-2 is often leaner in n-butenes, which would
raise the recycle, the purge and the compressor's power.

## D-004 Hydration reactor R-101 (2026-12-24)
Decision: one fixed bed of strongly acidic macroporous cation-exchange resin, upflow, adiabatic;
outlet 423 K and 7000 kPa(a). 18.38 % of the entering n-butenes react per pass and 52.8 % over the
plant; 99.15 % of them to 2-butanol, 0.85 % to di-sec-butyl ether. The water make-up holds 17 wt% water
in the alcohol leaving the reactor.
Reason: the mass balance of SRC-1's Example I: 3.6 mol/h of n-butenes in, 1.7 out and 1.9 mol/h of
2-butanol with 0.7 to 1.4 g of ether per 140 g; mixed gas at the reactor of 78 to 81 % n-butenes,
taken in the middle; 15 to 23 wt% water in the alcohol.
Equilibrium check (`scripts/balance.py`): with K = 0.0123 1/bar over the equilibrated n-butenes at
423 K (formation data of SRC-7), Peng-Robinson fugacity coefficients and liquid water at
saturation, the effluent's reaction quotient is 0.81 of K: feasible, and close to the limit. At the
ends of the 78 to 81 % range the ratio is 0.47 and 1.16, so the calculation, whose error is of
that size (zero interaction parameters), confirms the source's order but cannot prove the margin.
Resin: 162.5 kmol/h of 2-butanol at the example's 1.6 mol per litre and hour needs about 100 m3.
Assumptions: laboratory results hold at plant scale (ASSUMED); adiabatic bed: the inlet of 417 K
follows from the energy balance. Its heat leaves with S9, so `cheme assess lca` warns
(`boundary-utility-unassigned`, R101) without a missing utility behind it. Resin life not found.

## D-005 2-Butanol recovery and C4 recycle (2026-12-24)
Decision: the effluent is let down to 3050 kPa(a), liquefied in E-102 by the evaporating feed of
the C4 column and trimmed to 373 K; V-101 separates 90 % of the water with 0.7 wt% 2-butanol
(SRC-1, Example III: 100 degC, 30 bar, about 90 %, 0.6 to 0.8 % organics). C-101 at 800 kPa(a)
with reflux 0.3 (SRC-1) leaves a crude alcohol with 0.03 wt% water (SRC-1: 0.01 to 0.05 %). The C4 gas
is compressed to 7200 kPa(a) (75 % isentropic, 95 % drive, ASSUMED); 20.1 % of it is purged as
raffinate-3, which closes the butanes.
Reason: this recovery is the subject of SRC-1; it saves the drying of the alcohol by azeotropic
distillation.
Findings: the compressor's outlet is at 471 K, so the mixed feed is 4 K too warm and E-101 cools
it. The compressor takes 1.27 MW, 92 % of the plant's electricity.
Rejected: condensing the C4 and pumping it: less power, but the C4 would then have to be heated from
313 K with MP steam; not optimised here (O-5).
Assumptions: C-101's split. No mixing heat between water and C4.

## D-006 Dehydrogenation R-201 (2026-12-24)
Decision: copper on silica in heated tubes, 543 K in, 573 K out, 220 to 200 kPa(a); 85 % of the
2-butanol converted per pass, 97 % of it to butanone, 1 % to n-butenes and water, 2 % to C8
ketones (written as 5-methyl-3-heptanone, on the ideal-gas data of its isomer 2-octanone, ASSUMED).
Heat of reaction +54.3 kJ/mol at 298 K.
Reason: temperature and pressure lie inside SRC-2's 210 to 350 degC and 1 to 5 atm. 85 % is near the
crude ketone of SRC-3 (79.9 wt% butanone beside 14.8 wt% 2-butanol). 97 % lies between the 95 %
SRC-2 gives for a commercial catalyst and the more than 99 % it claims for its own; SRC-3's crude
holds 1.8 wt% higher ketones. The effluent S30 calculated here has 80.1 wt% butanone, 14.5 wt%
2-butanol, 0.4 wt% water and 1.4 wt% C8 ketones.
Equilibrium check (`scripts/balance.py`): K = exp(-dG/RT) = 9.73 bar at 573.15 K from the formation
enthalpies, entropies and heat capacities of `process/materials.yaml`. With pure 2-butanol, x
converted per mole and total pressure P, K = P x^2 / (1 - x^2); including the butanone already in
the feed at P = 2.00 bar, x = 0.910. The design's 0.85 is below it.
Rejected: SRC-2's own conversions (94 % at 240 degC): they exceed the about 84 % this equilibrium
allows at 240 degC and 1 bar, so they were not used.
Assumptions: conversion and selectivity (ASSUMED). At 95 % selectivity instead of 97 % the use of
n-butenes and 2-butanol rises by about 2 %.

## D-007 Heater H-201 (2026-12-24)
Decision: natural gas as methane, 3 mol% O2 in the wet flue gas, casing loss 1.5 % of the fired
heat, stack 30 K above the coldest coil's inlet, no air preheat (all ASSUMED, as `acetone-ipa-1`).
The radiant section supplies R-201's 2.81 MW, the convection coil E-203 the superheat (0.19 MW).
The fuel, 250 kg/h or 3.47 MW LHV, follows from the energy balance; efficiency 86.3 %.
Reason: a closed fuel balance on open data. The flue gas leaves the radiant section at about 660 K,
above the tubes' 573 K.
Rejected: burning the hydrogen in this heater. It carries 12.3 MW (LHV), 3.6 times the fuel
needed, so most of it would leave the plant anyway. A site without a hydrogen user can still do it.

## D-008 Hydrogen recovery (2026-12-24)
Decision: the effluent is cooled to 313 K with cooling water and to 283 K with chilled water and
flashed at 160 kPa(a); the gas is washed in T-201 with 25 % of the crude 2-butanol, chilled to 283 K.
The hydrogen-rich gas (477.4 kg/h, 98.4 mol% H2) leaves as a **co-product** at 150 kPa(a), not
compressed. The decanter's vent of C-201 joins it.
Reason: washing with the plant's own feed adds no water, so the butanone taken up needs no
separation from water. V-201's split is a flash (modified UNIFAC); T-201's is a Kremser estimate
with 8 theoretical stages (ASSUMED) and K-values at the rich alcohol's 298 K, the warm end, which
understates the recovery.
Found and changed: with 15 % of the crude alcohol the absorber warmed by 44 K; at 25 % it warms by
15 K and leaves 1.6 % of the butanone in the gas.
Assumptions: the washing scheme is the library's own (ASSUMED); hydrogen insoluble in the liquids;
the gas leaves saturated with 2-butanol (12.8 wt% of the co-product), which is the main 2-butanol
loss, 0.0055 kg/kg.

## D-009 Purification: dewatering, butanone column, 2-butanol column (2026-12-24)
Decision:
- **C-201** (400/420 kPa(a)) takes the water overhead as the butanone/water azeotrope. Condensed and
  cooled to 313 K it splits in V-202; the ketone-rich layer is the reflux, the water-rich layer is
  stripped in C-204 and its overhead pumped back to V-202 (D-013). The n-butenes leave as V-202's vent.
- **C-202** (110/140 kPa(a)) takes butanone overhead.
- **C-203** (500/520 kPa(a)) returns 98.5 % of the 2-butanol; the ether and the C8 ketones leave as
  heavy ends to the site boiler as fuel.
Thermodynamic basis: modified UNIFAC (Dortmund), ideal vapour.

| system | this basis | SRC-3 |
|---|---|---|
| butanone/water azeotrope, atmospheric | 11.6 wt% water, 74.3 degC | 11.0 wt%, 73.4 degC |
| butanone/water azeotrope, 125 degC | 18.1 wt% water at 500 kPa(a), 128.5 degC | 18.3 wt% |
| butanone/water azeotrope at 400 kPa(a) | 17.0 wt% water, 119.7 degC | - |
| butanone/water layers at 313 K | 89.4 and 25.3 wt% butanone | - |
| 2-butanol/di-sec-butyl ether | azeotrope at 84 mol% 2-butanol at 101 kPa(a), 97 % at 250, none at 510 | - |

At 101 kPa(a) the azeotrope is about as wet as the ketone-rich layer (10.6 wt% water), so it
hardly splits; at 400 kPa(a) it is well inside the two-liquid region. This is SRC-3's reason for the
pressure. The 2-butanol recycle column works at 500 kPa(a) for the same kind of reason: at low
pressure the ether would come overhead with the alcohol and build up.

Vent of V-202 (S37): the n-butenes of the crude ketone leave saturated with what the two layers
give at 313.15 K, 19.23 kPa of butanone and 7.04 kPa of water (x gamma Psat, the same over either
layer). At 380 kPa(a) that is 5.06 mol% butanone and 1.85 mol% water, 37.4 kg/h of vent.
Found and changed (2026-12-26): the vent's butanone and water were ASSUMED recoveries that stood for
42.0 and 5.5 kPa, 2.2 and 0.8 times the equilibrium. The recoveries now come from
`scripts/balance.py`; the dry ketone's water split is unchanged. The vent loses 3.2 kg/h less
butanone, so the feeds fall by 0.03 % and the hydrogen co-product from 480.7 to 477.4 kg/h.
Neglected: n-butenes dissolved in the two layers and their effect on the activities; the vapour is
ideal.

Reflux against the minimum (`scripts/check_columns.py`, which works the reflux back from the duties):

| column | reflux | minimum | ratio | theoretical stages |
|---|---|---|---|---|
| C-101 | 0.300 | 0.233 | 1.29 | 33 |
| C-201 (kmol overhead vapour per kmol of net distillate: stripped water and vent) | 53.7 | 41.3 | 1.30 | 17 |
| C-202 | 2.812 | 2.163 | 1.30 | 54 |
| C-203 | 4.523 | 3.479 | 1.30 | 53 |
| C-204 (kmol boil-up per kmol of stripped water; no external reflux, least 0) | 0.335 | 0.258 | 1.30 | 3 (8 specified) |

Reason: SRC-3's principle and sequence, with its atmospheric tower for the water-rich layer.
Rejected: extractive distillation or a drying agent (one more substance).
Assumptions: the recoveries (ASSUMED); reflux 1.3 times the minimum (ASSUMED) except C-101, whose
0.3 is SRC-1's; pseudo-binary columns with constant molar overflow, no tray efficiency. An
isopropanol or tert-butanol content above about 5 % would suppress the split in V-202 (SRC-3); the
feed here has neither.

## D-010 Balance method: no DWSIM run (2026-12-24)
Decision: the material balance is solved by core (`cheme process propagate --fill`); what core has no
model for comes from `scripts/balance.py` under the library's ADR 0027. No process simulation was
run and none is claimed.
Reason: DWSIM was not available where this entry was made. No property package of core covers
near-critical C4 with 2-butanol and water as well as the liquids of the purification.
Basis: Peng-Robinson with zero interaction parameters (ASSUMED) for the C4 phase of the hydration
section with free water apart; ideal gas less the heat of vaporization elsewhere.
Checks: R201's duty Q12 against core's own conversion duty; mass, component and element balances by
`cheme validate`.

## D-011 Utilities (2026-12-24)
Decision: LP steam 450 kPa(a) (421 K), MP steam 2500 kPa(a) (497 K), cooling water 298/308 K,
chilled water 279/285 K (levels ASSUMED). C-203's bottoms boil at 474 K, too hot for steam at
1600 kPa(a) (474.5 K), which sets the MP level.

| per kg of butanone | amount |
|---|---|
| MP steam (Q4, Q22) | 0.387 kWh |
| LP steam (Q9, Q17, Q19, Q24) | 0.881 kWh |
| natural gas (S60) | 0.308 kWh LHV |
| electricity (P1 to P9) | 0.123 kWh |
| demineralised water (S5) | 0.265 kg |
| cooling water | 1.405 kWh |
| chilled water | 0.050 kWh |

Assumptions: pumps at 65 % efficiency; the chilled-water plant and the cooling tower are outside the
battery limit. No heat integration beyond E-102, E-202 and E-206 (O-5).

## D-012 LCA, allocation, market and comparisons (2026-12-24)
Decision: cradle-to-gate, 1 kg of butanone.
- **Raffinate**: subdivision as in `mtbe-1` and `tert-butanol-1`. The converted n-butenes carry the
  burden per kg of `butadiene-1`'s raffinate-1; the passing n-butenes and the butanes leave with
  the raffinate-3 outside the system.
- **Hydrogen**: co-product, allocated by energy content (`docs/system-model.md` section 2, step 2):
  31.45 MJ/kg for butanone and 93.12 MJ/kg for the gas give butanone 88.8 % and hydrogen 11.2 %
  (by mass the gas would carry 4.1 %).
- **Heavy ends**: burnt with heat recovery, cut-off without credit (ADR 0054).
- **Market**: `market:butanone:GLO` takes the 92 % of SRC-4 as the share of this route, the rest is a
  gap. `hydrazine-1` links it through its `feed:MEKF` (`{chemical: butanone}`), unchanged.

Comparison with the library's open estimate SRC-6 (direct oxidation of 1-butene, **another route**,
yield and energy ASSUMED), per kg of butanone:

| | butanone-1, unallocated | open estimate |
|---|---|---|
| C4 olefin | 0.816 kg n-butenes (converted) | 0.865 kg 1-butene |
| oxygen | none | 0.247 kg |
| hydrogen exported | 0.0282 kg | none |
| steam heat | 1.27 kWh | 2.0 kWh (ASSUMED) |
| electricity | 0.123 kWh | 0.1 kWh (ASSUMED) |
| fuel (LHV) | 0.308 kWh | none |
| GWP100 in the open variant of the Atlas LCI | 1.49 kg CO2-eq (after allocation) | 2.56 kg CO2-eq |

Most of the difference in GWP is the olefin: SRC-6 takes 1-butene from ethylene dimerisation (2.25
kg CO2-eq/kg), this entry a cracker raffinate (1.47 kg CO2-eq/kg, by mass allocation). It is not a
statement that one route is better. In the default build `feed:MEKF` of `hydrazine-1` resolves to
`market:butanone:GLO` and through it to this entry; in the open variant the shared `butanone` entry of
`lci/mappings.yaml` keeps the estimate, as for the library's other substances with both. The
market carries no burden for its 8 % gap, so it reads 1.37 kg CO2-eq, too low by that share.
`hydrazine-1` uses 0.079 kg of butanone per kg of product, so changing its source from the estimate to
this entry would lower its 4.90 kg CO2-eq by about 0.08.

Cross-check of consumption: 0.816 kg of n-butenes against the stoichiometric 0.778 kg/kg (56.11 /
72.11), 95 % of the theoretical yield over both steps.

Energy against SRC-4 (Table 5, per tonne of its own product): 12 GJ of steam and 0.65 GJ of
electricity for 2-butanol by the sulfuric acid route, and 6 GJ of steam, 0.05 GJ of electricity
and 0.86 GJ of fuel for butanone from 2-butanol. Here the whole chain takes 4.6 GJ of steam, 0.44 GJ
of electricity and 1.11 GJ of fuel per tonne. Two reasons: no sulfuric acid to reconcentrate, and
this is a concept balance with ASSUMED splits and no losses, so it should be read as a lower
bound. The part from 2-butanol to butanone alone takes 3.7 GJ of steam against SRC-4's 6.

## D-013 Water stripper C-204 and the return of its overhead (2026-12-24)
Decision: C-204 is a step of its own in the balance. The water-rich layer of V-202 (S46, 86 kg/h,
7.8 mol% butanone, 313 K, 380 kPa(a)) is let down to the top stage of a stripper at 110 kPa(a) with
an LP-steam reboiler and **no external reflux**. The overhead is condensed and cooled to 313 K in
E-210, collected in the atmospheric drum V-203 and pumped by P-202 to 450 kPa(a), into V-202 (S47,
28 kg/h, 45 mol% butanone). The stripped water S40 (58 kg/h) holds 0.117 wt% butanone.

Found and changed: the first version took an overhead of azeotropic composition at an assumed
reflux of 0.5. The vapour over the water-rich layer holds at most 0.64 mol butanone per mol, so
the azeotrope (0.65) is out of reach of a stripper. Atmospheric vapour also cannot flow into a
decanter at 380 kPa(a), and the water that the overhead carries back was missing from the balance.

Calculation (`scripts/balance.py`, checked by `scripts/check_columns.py`; modified UNIFAC as D-009):
- Reflux: the vapour over the feed (0.640) is richer than the overhead (0.455), so the least
  external reflux is zero. The cold feed is the column's liquid; what must exceed a minimum is the
  boil-up.
- Boil-up: the least reboiler duty is 9.3 kW, set by the richest possible overhead; the pinch in the
  column is lower, at 6.0 kW. The design takes 1.3 times the least, 12.1 kW, which is 0.335 kmol of
  boil-up per kmol of stripped water. The leaner overhead that follows only returns more water.
- Purity: stepping with an energy balance on every stage, 0.117 wt% takes 3 theoretical stages
  with the reboiler, and ten times less (117 mg/kg) takes 4 at the same duty. 8 are specified
  (ASSUMED), so the purity does not hang on the stage efficiency.
- Return: P-202 delivers 70 kPa above V-202 (ASSUMED for line and valve). The condensate's vapour
  pressure at 313 K is 26 kPa, about 9 m of NPSH before suction losses.
- Balance: S47 is the fifth tear. The decanter's outlet recoveries are set so that S46 has the
  equilibrium composition at 313 K and S46 less S47 is S40; the check fails if they drift.
- Utilities: LP steam 12.1 kW (Q24), cooling water 7.8 kW (Q25), P-202 5 W (P7). C-201's reboiler
  (2874 kW) and condenser (2148 kW) no longer carry the stripper. The plant's specific consumptions
  do not change in the digits quoted.
Rejected: returning the vapour by a compressor (a machine for 0.7 kmol/h); a stripper just above the
decanter's pressure, which would need no overhead pump: water boils at about 417 K at 400 kPa(a),
4 K below the LP steam, so it would need MP steam, and SRC-3 uses an atmospheric tower; external reflux (it
would add stages for a richer overhead that V-202 separates anyway).
Assumptions: butanone and water only in S46. Traces of 2-butanol would be stripped too (K about 34
in water). n-Butenes dissolved in S46 are neglected; they would leave by V-203's vent, which needs
a safe place (O-8). The pump's 65 % efficiency is optimistic at 34 l/h but immaterial.

## ASSUMED values (summary)

Operating time; feed temperature and purity; laboratory hydration results at plant scale; zero
interaction parameters; compressor, drive and pump efficiencies; C-101's split; dehydrogenation
conversion, selectivity and outlet conditions; C8 ketone data; pressure drops; 3 mol% O2, casing
loss, stack approach; absorber scheme and stages; C-201, C-202 and C-203 splits; reflux and boil-up
factor 1.3; C-204's stages, stripped-water purity and P-202's pressure margin; utility levels;
hydrogen delivery pressure. The four column reboilers with the stripper (12.4 MW of the 17.7 MW of
steam and fired heat) rest on ASSUMED splits.

## Open items

- O-1 Catalyst of R-201 not chosen: volume, life, regeneration and its LCI open.
- O-2 Resin life in R-101 not found; acid leached from the resin and the materials it asks for open.
- O-3 No rigorous column model or simulation (D-010).
- O-4 Hydrogen user, pressure and purity not known.
- O-5 Heat integration: S31 leaves E-202 at 466 K and could vaporise part of the feed; the C4
  recycle could be condensed and pumped.
- O-6 Safety: hydrogen, C4 above its critical pressure and butanone; peroxide formation of
  2-butanol and di-sec-butyl ether in contact with air. No hazard study at this stage.
- O-7 Location and the split between direct and sulfuric acid hydration in the market.
- O-8 Vent of the atmospheric drum V-203: destination, and the n-butenes dissolved in S46 (D-013).

## Limits

- L-1 Component-split separators and a balance script, not a rigorous simulation.
- L-2 One lumped n-butene, one lumped C8 ketone; traces (acetone, tert-butanol, polymers) left out.
- L-3 No emission estimate beyond the heater's combustion CO2 and stoichiometric flue gas.
