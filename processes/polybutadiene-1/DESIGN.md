# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values
marked ASSUMED are engineering choices of this concept study, not owner, licensor or vendor data.
The decisions were made by an AI agent (Claude Sonnet 5.5) for issue #809 under the maintainer's
brief and are unreviewed. Sources are in the table at the end.

## D-001 Route: neodymium solution polymerisation in hexane (2026-12-13)
Decision: high-cis polybutadiene rubber (BR) from 1,3-butadiene by solution polymerisation in
n-hexane with a neodymium Ziegler-Natta catalyst (neodymium versatate, an alkylaluminium hydride
and a chloride donor), short-stop and antioxidant, steam-stripping coagulation, dewatering,
hot-air drying and baling, with the solvent and unreacted monomer recovered and recycled.
Reason: the open sources for the route are patents (US 5,017,539 A, US 6,521,720 B1) with
neodymium examples in hexane, and a recovery patent (US 4,347,098 A) for steam stripping of
rubber solutions; the neodymium catalyst gives the highest cis content (96 to 98 % in the
sources), the grade used in tyres.
Rejected: nickel, cobalt or titanium catalysts (lower cis content or a different grade; the
catalyst is only a consumable here, so the choice does not move the balance); cyclohexane as the
solvent (the same flowsheet; hexane was chosen because the library has an n-hexane background and the
patent examples use it); emulsion BR and lithium (low-cis) solution BR (other products).
Assumptions: cis content is not modelled (L-1).

## D-002 Capacity and operating time (2026-12-13)
Decision: 60 kt/a of BR bales in 8000 h/a, 7.5 t/h (ASSUMED).
Reason: a typical single-line neodymium BR plant; not an owner requirement. A design
specification `rate` varies the butadiene feed S1 until S28 delivers 60 kt/a.

## D-003 Monomer feed and catalyst class (2026-12-13)
Decision: butadiene is taken from butadiene-1 (99.89 wt%, 100 mg/kg TBC), treated as pure
butadiene in the balance and linked in the LCI to that producer (`product:BDP`); the 0.996 kg
per kg of bales is the stoichiometry of 98 % converted, fully recycled monomer plus the volatiles
in the bale. The catalyst is a consumable and not a flowsheet stream (L-2).
Rejected: removal of the TBC inhibitor before the reactor (a caustic wash or an adsorber, not
needed at this level; the library's sources do not state the neodymium catalyst's tolerance).
Assumptions: the monomer is dry and inhibitor-free when it reaches the reactor; the loss of
butadiene to the bale, vent and waste water is only the residual in the streams.

## D-004 Reactor, conversion and catalyst dose (2026-12-13)
Decision: one conversion step R101 for the stirred-reactor cascade: 15 wt% butadiene in hexane at
the inlet (312 K, 700 kPa(a) after the feed pump), 98 % conversion per pass, 373 K and
600 kPa(a) at the outlet, heat of polymerisation -73 MJ/kmol of butadiene (ASSUMED textbook
value of order 70 to 75 kJ/mol, Odian; not verified here). Catalyst dose 0.15 mmol Nd per
100 g of butadiene (US 5,017,539 A example, ASSUMED), Al/Nd 18 (DIBAH) and 1 EASC per Nd (3 Cl per
Nd), ASSUMED: 59 t/a neodymium versatate, 229 t/a DIBAH, 22 t/a EASC (lca/lca.yaml).
Reason: the patent examples use 16 wt% (US 5,017,539 A, batch) and 18.5 wt% (US 6,521,720 B1,
continuous) of monomer in hexane and report near-quantitative conversion; 98 % per pass leaves a
monomer recycle. The reactor heat at 15 wt% is about 2.8 MW, of which the feed's sensible heat
takes about 2 MW; the 0.8 MW left is removed by cooling water (adiabatic rise about 85 K).
Rejected: kinetics and a residence-time model (no sourced rate constants read), a reactor train
with explicit stage temperatures.
Assumptions: conversion, monomer concentration and the catalyst ratios are ASSUMED.

## D-005 Polymer in the balance (2026-12-13)
Decision: the polymer is carried per repeat unit (C4H6, M 54.092 g/mol, cp 102.8 kJ/kmol/K
ASSUMED) as a component BR outside DWSIM, exactly as polystyrene and polyethylene are carried in
the library; the antioxidant is carried as BHT (C15H24O, 220.356 g/mol), non-volatile.
Reason: core and DWSIM have no polymer property data; mass and element balances close per unit.
Rejected: a pseudo-component of the 100 000 g/mol chain (no data), carrying the catalyst.
Assumptions: the heat capacity is an order-of-magnitude value; no chain statistics (L-1).

## D-006 Short-stop, antioxidant and feeds (2026-12-13)
Decision: demineralised short-stop water at 0.02 kg per kg of rubber and a phenolic antioxidant
(BHT as surrogate) at 0.30 wt% of the rubber are mixed into the polymer solution in M201
(3.0 g and 20 g per kg of bales, ASSUMED). The hexane make-up (4.0 g/kg) follows from the
design specification `monomer-concentration` and the losses.
Reason: a stabiliser is needed before the stripper; typical dosing in the order of 0.2 to
0.5 wt% (no open figure read for this process, so the value is ASSUMED).

## D-007 Coagulation and steam stripping (2026-12-13)
Decision: one lumped step X201 at 120 kPa(a) top and about 372 K slurry: 99.95 % of the hexane
and the butadiene go overhead with 19.13 % of the water fed (so that the overhead carries 0.10 kg
water per kg hexane, about twice the hexane-water heterogeneous azeotrope, ASSUMED); 3.0 kg live
LP steam per kg of butadiene (22.4 t/h; US 4,347,098 A's example is 3.7 to 4.1 kg per kg of
polymer, here inside it); the crumb slurry (25.8 t/h) holds 12 wt% rubber and 0.03 wt% hexane on
the rubber.
Rejected: a rigorous stripper (no polymer-water equilibrium data), stripping with heat transfer
(steam coils).
Assumptions: the split and the steam ratio are ASSUMED; the net slurry water recycle is inside
the unit (L-5). The step is declared adiabatic in simulation.yaml: its heat is the steam feed STM.

## D-008 Dewatering, drying and baling (2026-12-13)
Decision: a screen and expander extruder (V301) takes the crumb to 12 wt% water at 0.10 kWh/kg
(ASSUMED), a hot-air oven (X301) dries to 0.25 wt% water and 0.05 wt% hexane (volatile matter
0.3 wt%) with 3.5 MJ per kg of water evaporated (2.26 MJ/kg latent heat at about 65 % thermal
efficiency, ASSUMED) and 0.02 kWh/kg of fans and conveyor, and a baler (B401) at 0.01 kWh/kg
presses 35 kg bales. The dryer vent S26 (water vapour with 15.7 kg/h hexane and traces of
butadiene) goes to atmosphere, the only VOC stream of the flowsheet.
Reason: typical solution-rubber finishing; no open figures for the plant duties.
Assumptions: all three duties and the vent carry-over are ASSUMED. The dryer vent's hexane is a
loss without an abatement unit (a real plant would incinerate or adsorb it): see L-6.

## D-009 Solvent and monomer recovery (2026-12-13)
Decision: the stripper overhead S13 (47.6 t/h) is condensed to 313 K (E201), the water decanted
(V202, specified split: 99.9 % of the water to the aqueous phase, 0.01 % of the hexane), the
organic phase dried over a molecular sieve (V302, 99.95 % of the dissolved water, 0.01 % of the
hexane), pumped, preheated to 373 K and fed to a shortcut monomer column C301 at 450 kPa(a):
the distillate (173 kg/h, 90 mol% butadiene with hexane) and the bottoms (43.1 t/h dry
hexane with 0.02 mol% butadiene, cooled to 313 K in E301) return to the reactor feed M101. The
waste water (21.6 t/h, 2.88 kg/kg) is the decanter water, the sieve regeneration purge and the
squeezed slurry water.
Reason: the water-hexane heterogeneous azeotrope is the standard route for recovering solvent
from a steam-stripped solution polymerisation, and the butadiene needs its own column to hold the
solvent loop dry of it.
Rejected: a rigorous decanter (Peng-Robinson does not predict the water-hexane LLE, D-012),
a full column model, a vent-gas incinerator.
Assumptions: the splits and the column's key specifications (1.3 x the Underwood minimum
reflux that DWSIM finds at 450 kPa(a)) are ASSUMED.

## D-010 Utilities and energy (2026-12-13)
Decision: LP steam at 450 kPa(a) (421 K) for the live steam, the column reboiler and preheater
and the dryer air heater; cooling water 298 to 308 K; electric power for the pumps (DWSIM:
9.3 and 12.8 kW), V301, X301 and B401. LP steam heat 0.505 kWh/kg of bales, electricity
0.132 kWh/kg, cooling water 1.56 kWh/kg.
Reason: the duties of the recovery section are DWSIM's (E201 8.05 MW, E202 1.74 MW, C301 reboiler
1.06 MW, E301 2.68 MW); the polymer-bearing duties are ASSUMED (D-008).
Rejected: heat integration of the overhead condenser's 8 MW against the column preheater
(L-3).

## D-011 Equipment list, LCI and benchmarks (2026-12-13)
Decision: 14 items with ASSUMED design data (highest operating pressure + 10 % or at least
+ 2 bar, + 25 K, carbon steel; stainless in the finishing). lca/lca.yaml is a preliminary
gate-to-gate foreground inventory per kg of bales, linked in the Atlas build to butadiene-1 (the
monomer), demineralised-water-1 (the short-stop water), the shared n-hexane, antioxidant
(`specialty-organic-additive`, ASSUMED), `steam` (live steam, kg) and `steam-heat` (kWh) entries,
and the shared electricity, cooling-water and wastewater entries; the three catalyst consumables
are gaps except DIBAH (triethylaluminium proxy). Benchmarks (benchmarks/polymers.yaml): the
butadiene use against the LBNL report's 1.05 t/t (the dataset's 0.996 is outside, explained), the
total energy against its two estimates 12.8 and 25.9 GJ/t (the dataset's 10.3 is outside,
explained), and electricity and VOC with `no_open_reference`.
Rejected: ecoinvent or other licensed values for any exchange; a 1.05 t/t butadiene use (the
loss is not modelled).
Assumptions: fugitive and reactor breathing losses are declared as emission exclusions.

## D-012 Simulation scope (2026-12-13)
Decision: DWSIM 9.0.5 (Peng-Robinson, `cheme process simulate`) solves the polymer-free sections:
P101, the overhead condenser E201, the decanter V202 and sieve dryer V302 (specified splits, the
recoveries of the flowsheet), P201, the preheater E202, the shortcut column C301 and the cooler
E301. Excluded: R101, M201, X201, V301, X301, B401 and M301 (polymer-bearing, lumped; their
streams are propagated and their duties ASSUMED). The overhead S13 is the boundary stream.
Reason: no polymer in DWSIM; Peng-Robinson with default parameters does not predict water-hexane
liquid-liquid equilibrium (water went overhead in an earlier column run), so the two phase
splits are specified, as polybutadiene's sources describe heterogeneous azeotropic operation.
Rejected: NRTL or UNIQUAC (no sourced parameters in the project), a rigorous decanter.
Assumptions: the simulated duties are an unqualified estimate (the package's methods.yml
benchmarks DWSIM PR for N2, O2 and Ar only); energy closes within DWSIM's tolerance (the specified
splits state -1.4 and -2.0 kW).

## D-013 Check of the C-301 reflux and of a recovery cap: the reflux is short of the rigorous minimum (2026-12-16)

**Decided.** Record only. No value of the flowsheet, the simulation or the equipment list is changed,
`cheme process simulate --fill` was not run against the entry, and nothing is resized. Cause for the
check: a library-wide screen with ideal-solution (Raoult) volatilities flagged C-301, design reflux
5.6, as having a minimum of 24.5 (constant volatility 7.5, saturated-liquid feed). All figures below
are ASSUMED estimates made for this record, with `thermo` 0.6.1 and `chemicals` 1.5.2 (MIT licence;
vapour pressures, Peng-Robinson enthalpies and K-values queried at run time, no coefficient copied)
and DWSIM 9.0.5 (the entry's own package) run on a scratch copy of the entry.

**1. The recovery cap does not apply (a mixed-basis comparison).** The feed S20 is 43 315 kg/h at
0.559 mol% butadiene, that is 2.817 kmol/h or 152.4 kg/h (0.352 wt%). The distillate S3 is
172.98 kg/h at 90.0 mol% butadiene, that is 3.019 kmol/h, of which 2.717 kmol/h butadiene. The
"0.4 %" is the distillate's mass fraction of the feed and the "0.56 %" a mole fraction. On one basis
D/F is 0.60 mol% against z = 0.56 mol% (0.399 wt% against 0.352 wt%), so even a pure butadiene
distillate could carry 107 % (mole) or 114 % (mass) of the butadiene fed. The entry claims 96.4 %
(C301 recovery in process/flowsheet.yaml, from 0.02 mol% butadiene left in the bottoms); the
bottoms carry 0.10 kmol/h. The claim is inside the cap. The recycle's mass balance is also
insensitive to the column: the distillate S3 and the bottoms S4 both return to M101, so butadiene
that C-301 fails to concentrate still goes back to the reactor feed. What a shortfall would defeat
is the purpose given in D-009 (a butadiene-rich cut and a solvent loop held dry of butadiene) and
the sizes of the column, the reboiler (1.06 MW) and the preheater E-202 (1.74 MW) that follow
from it.

**2. Which package, and whether core#566 applies.** Peng-Robinson, a cubic equation of state
(process/simulation.yaml, D-012). The silent NRTL parameter estimation of core#566 concerns
activity-coefficient models and does not apply to this column. What I could not see is whether
DWSIM's Peng-Robinson holds a stored interaction parameter for the pair or uses zero (the worker's
stdout is not kept in the run record). I used zero and tested plus and minus 0.01 (below).

**3. The screen's 24.5 is an artefact of its feed state; the minimum is not 24.5.** The feed
S20 is a liquid at 373.15 K, 500 kPa(a). Its bubble point at the column pressure of 450 kPa(a) is
397.5 K (Peng-Robinson), so it is 24 K subcooled and q is about 1.225 (enthalpy basis, Peng-Robinson;
1.276 at 500 kPa(a), the pressure of the stream as DWSIM's shortcut sees it). The feed is 170 times
the distillate, so this heat condenses far more vapour in the column than the distillate amounts to
and moves the pinch strongly. With the screen's ideal volatilities, my own McCabe-Thiele pinch at
q = 1 gives 31 (volatility taken at the pinch temperature, about 6, not 7.5; the screen's 24.5 and
a breakeven volatility of 29.2 are reproduced at 7.5), and at q = 1.225 gives 2.9, where 5.6 would be
ample. Breakeven constant volatility for a minimum of 5.6 at q = 1.225 is 5.5. So Raoult's law with
the true feed state does not flag the column. The sensitivity to q is steep (minimum 16 at q = 1.1,
4.2 at q = 1.2, 1.6 at q = 1.276, Raoult), and the entry has no enthalpy basis for q.

**4. Where DWSIM's 4.31 comes from.** It reproduces as Underwood's constant-volatility method with
volatility 5.08 and q = 1.276 (4.28). The volatility 5.08 is what the shortcut's minimum stage
count of 6.59 implies for the specified splits by Fenske's equation, which is Peng-Robinson near the
feed temperature of 373 K (my Peng-Robinson value there: 5.5). The pinch is not there. At the
column pressure the pinch lies at about 397 K and 2 mol% butadiene, where Peng-Robinson gives a
volatility of 4.4 (against 8.8 at the top, 318 K and 90 mol% butadiene), because the butadiene is
at 0.93 of its critical temperature at the column bottom and the mixture departs from Raoult's law
there. A constant volatility of 5.1 describes neither end.

**5. Peng-Robinson pinch and DWSIM's own rigorous column.** My pinch with Peng-Robinson K-values
at 450 kPa(a), q = 1.225: minimum reflux 13.3 (10.6 and 16.4 for interaction parameters of +0.01
and -0.01). Then the entry's own package, rigorous: a scratch copy of process/simulation.yaml with
C-301 as a stage-by-stage `distillation_column` (condenser 450, reboiler 470 kPa(a), same feed,
distillate fixed at 172.98 kg/h, bottoms 43 142.1 kg/h), stages and feed stage ASSUMED, run with
`--fill` in the scratch copy only. Specification: 90 mol% butadiene in the distillate, 0.02 mol%
in the bottoms.

| stages | feed stage | reflux | butadiene in distillate (mol%) | in bottoms (mol%) |
|---|---|---|---|---|
| 13 | 7 | 5.6 (design) | 36.7 | 0.39 |
| 30 | 25 | 5.6 | 35.3 | 0.40 |
| 40 | 10 | 5.6 | 42.2 | 0.36 |
| 60 | 50 | 5.6 | 41.7 | 0.36 |
| 40 | 4 | 12 | 55.3 | 0.28 |
| 40 | 10 | 14 | 80.7 | 0.10 |
| 80 | 20 | 14 | 81.4 | 0.094 |
| 80 | 20 | 16 | 87.9 | 0.039 |
| 40 | 10 | 18 | 89.3 | 0.027 |
| 80 | 20 | 18 | 91.8 | 0.0035 |
| 40 | 10 | 20 | 90.9 | 0.012 |
| 40 | 10 | 25 | 91.9 | 0.0019 |

At the design reflux of 5.6 the column delivers a bottoms about 18 to 20 times over its
specification and a distillate of about 35 to 42 mol% butadiene, and more stages (up to 60) do not
help. The specification is met at a reflux of about 17 (80 stages) to 19 (40 stages), 3.0 to 3.4
times the design reflux; the minimum is between 12 and 14, which agrees with the pinch of step 5.
Duties at those refluxes: condenser about 0.35 to 0.4 MW (design 0.12), reboiler about 1.2 to 1.3
MW (design 1.06). Reflux 25 in a 40-stage column with the feed on stage 4 failed with "PR EOS:
Unable to calculate compressility factor at given conditions."; feed stage 10 solved.

**Verdict for C-301 (butadiene over hexane): infeasible as specified under the entry's own
package, though not for the reason the screen gives.** Of the three explanations: not a flaw of
the ideal-solution assumption alone (the Raoult minimum with the real feed state is 2.9, which would
pass); not a silently estimated interaction parameter (none is estimated for a cubic equation of
state; zero is assumed); the design reflux was set at 1.3 times a shortcut minimum that carries a
constant volatility from the feed temperature and is unflagged in the output of `cheme process
simulate`, which is the same family of risk as core#566 but a different mechanism. The column's
real minimum depends on one open input: whether the butadiene volatility in hexane at about
397 K and 450 kPa(a) is the Peng-Robinson 4.4 or the Raoult 6. Judgement, not data: Raoult's law
ignores that butadiene is near its critical point at that temperature, so I expect the value to
lie nearer Peng-Robinson. What would settle it is a measured isothermal vapour-liquid equilibrium of
butadiene with n-hexane at 370 to 400 K (or the infinite-dilution K of butadiene in hexane at
about 400 K), or a cheaper run: the same rigorous column with a second package whose butadiene-hexane
parameters are fitted. Not done here. Consequences if confirmed, not applied: reflux, stage count
and the duties of C-301 (equipment-list note, D-009 and D-010 figures) would change; the butadiene
recycle would still close (step 1).
Assumptions: all estimates ASSUMED; the McCabe-Thiele pinch assumes constant molar overflow (the
heats of vaporisation differ by a fifth between the components), so the rigorous run is the figure
to rely on; the stage and feed-stage choices of the scratch runs are mine.

## Limitations

- L-1 No kinetics, molar mass distribution, cis content, Mooney viscosity or branching: the
  reactor is a conversion step; product quality is not in the balance.
- L-2 The catalyst is not a flowsheet stream; its feed, deactivation and the residues in the
  rubber are consumables in the LCI only.
- L-3 No heat integration: the overhead's 8 MW goes to cooling water while 2.8 MW of steam is
  used for the column feed and the reboiler.
- L-4 DWSIM Peng-Robinson is unqualified for this system and cannot predict the water-hexane LLE.
- L-5 The hot slurry-water loop of a real stripping plant is lumped into the live steam figure
  and the waste water.
- L-6 No fugitive, tank, flare or off-spec losses; the dryer vent has no abatement. The 2 g/kg of
  hexane it carries is the plant's VOC and is large against real plants.
- L-7 The S3 mole fractions sum to 1.0000605 (the shortcut column's output, kept as returned).

## Sources

| source | used for |
|---|---|
| US 5,017,539 A | neodymium catalyst system, monomer concentration, catalyst dose (D-001, D-004) |
| US 6,521,720 B1 | continuous example: 18.5 wt% monomer in hexane, temperature rise (D-004) |
| US 4,347,098 A | steam stripping of rubber solutions: steam per kg of polymer, residual solvent, water after separation (D-007, D-008) |
| Odian, Principles of Polymerization, 4th ed. | heat of polymerisation of butadiene, ASSUMED (D-004) |
| chemicals 1.5.2, thermo 0.6.1 (MIT) | formation enthalpies, ideal-gas heat capacities, critical properties, steam saturation (D-005, D-010) |
| Karali, Khanna, Shah (2024), LBNL | benchmark: 1.05 t/t butadiene, 12.8 to 25.9 GJ/t (D-011) |
| 40 CFR 63 subpart U | control requirements for elastomer vents and wastewater, context for L-6 |
| DWSIM 9.0.5 | property package, shortcut column, the recovery section (D-012) |
