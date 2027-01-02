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
Reason: a single-line study basis (commercial comparison in D-016); not an owner requirement. A design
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

## D-013 The Aspen Plus cross-check (2026-12-19)
An Aspen Plus V14 model of the simulated part (`process/aspen/polybutadiene-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds what D-012 simulates and no polymer: the pumps P-101 and P-201, the overhead condenser E-201, the decanter V-202 and the sieve dryer V-302 (SEP blocks with the specified splits of the flowsheet), the preheater E-202, the shortcut column C-301 (DSTWU with the D-012 recoveries, design specs on the key fractions) and the cooler E-301; Peng-Robinson (PENG-ROB) on both sides. The overhead S13 is the boundary feed, as in DWSIM.

Hand edits to the draft: aliases `C4H6-4` for butadiene (268.8 K probed at 101.3 kPa; 268.7 K measured; `C4H6-1` boils at 281 K, `-2` at 299.9 K, `-3` at 282.9 K: other isomers), `N-HEXANE` (342.0 K) and `C15H24O-D1` for BHT (538.8 K; 538 K measured; `C15H24O-D2` boils at 587 K). The polymer BR is in no databank and carries no flow in the simulated part, so it has a hand-written `PROP-DATA` of its molecular weight only (54.092, per repeat unit; core#584, as tdi-1). The feeds S1 and S2 are written as mass fractions as the case gives them (the draft converts them to mole fractions, which the cross-check rejects: core#579; both are pure, so the numbers are unchanged). The model ends with no error in the input; the run has 1 block message (C-301, below).

Temperatures and pressures are authored by the case; what the check tests is the splits' energy balance, the heat duties and the column. Of 103 values compared, 5 duties are beyond the listing threshold; temperatures agree within 0.23 K, flows within 0.01 % and fractions within 3.4e-05. Listed differences (ADR 0113); none is a **convention**:
- Q4 (E-201, S13 to S4): 6 813 against 8 051 kW (-15.4 %). **Property data**, cause not found (found and settled in D-015: **model choice**, Aspen's two-phase flash). A hand calculation (thermo 0.6.1, Peng-Robinson without binary parameters, 348.15 K to 313.15 K, same composition and flow) gives 6 513 kW, 4.6 % below Aspen and 24 % below DWSIM, so DWSIM's value is the suspect one. Critical (E-201 is sized from it). Sizing takes DWSIM's 8.05 MW, the more demanding. Open item, issue #1959.
- Q6 and Q7 (C-301 reboiler and condenser): 1 174 against 1 057 kW (+11.0 %) and 289 against 125 kW (+131.3 %). **Model choice**: Aspen's DSTWU gives a minimum reflux ratio of 7.40 for the D-012 recoveries (top 318.3 K, bottom 400.5 K, feed quality -0.237, i.e. a subcooled liquid) and the design reflux ratio is 5.6, below it; Aspen runs at 2 times the minimum (14.8). The extra 164 kW appears in both duties. **Critical finding**: the design reflux is below Aspen's minimum. A hand Underwood calculation (thermo 0.6.1, Peng-Robinson K-values at 350 and 370 K, q = 1.27) gives 1.8 to 3.2, below the design value, so the two minimums differ by a factor of 2 to 4; the cause is not found. Sizing takes Aspen's C-301 duties (the more demanding). Open item, issue #1958.
- Q1 (P-101) -8.4 % (8.5 against 9.3 kW) and Q5 (P-201) -8.0 % (11.8 against 12.8 kW): **property data** (the pump work follows the liquid density of butadiene and hexane in each databank); not critical (the pumps are sized by flow and head; the power differs by 1 kW); sizing takes DWSIM's, the larger.
- Everything else agrees: Q8 (E-301) -1.7 %, Q13 +0.1 %, the splits and the stream temperatures within 0.23 K.

Open: the C-301 reflux (#1958) and E-201's duty (#1959; settled in D-015). The tracker is #1942.

Update (2026-12-19, D-014): C-301 is now a rigorous column (24 stages, reflux ratio 32); the C-301 duties and the minimum-reflux question above are settled there, the DSTWU block is gone from the Aspen model, and Q6 and Q7 agree within 0.6 %.
## D-014 C-301 as a rigorous column (2026-12-19)

ADR 0118: the design models every column stage by stage; the shortcut C-301 of D-009 and D-012 (DWSIM's Underwood minimum 4.31, design reflux 5.6 = 1.3 x; Aspen's DSTWU minimum 7.40, D-013) seeded it. `cheme process rigorous-spec` proposed 16 stages (1.1 x Gilliland's 12.86 stages, plus the condenser), the feed on stage 8 (Kirkbride, 5.9 of 15 stages above the feed), reflux ratio 5.6 and the bottoms flow 500.653 kmol/h (distillate 3.019 kmol/h). The ends are the reflux ratio and the bottoms flow of the shortcut run; the key fractions are results, checked against the flowsheet's (BD in the bottoms 0.0002, HEX in the distillate 0.10, D-009).

The seed misses the purities by a wide margin: at 16 stages and R = 5.6 the distillate holds 0.38 butadiene (flowsheet 0.90) and the bottoms 0.0033 (0.0002). More stages do not help at the shortcut's reflux (24 stages: 0.41; 40 stages at R = 8: 0.56), the reflux does: with 24 stages and the feed on stage 12, R = 15 gives 0.75, R = 25 0.87, R = 30 0.895, R = 31 0.898 and **R = 32 meets both**. Final: **24 stages (1.5 x the seed; condenser and reboiler included), feed stage 12, reflux ratio 32, bottoms 500.653 kmol/h**. The purities reached: distillate x(BD) 0.9012, x(HEX) 0.0988 (limit 0.10), bottoms x(BD) 1.6e-04 (limit 2e-04). The bottoms flow fixes the distillate at 3.019 kmol/h, so the butadiene recovery must be about complete and the purity exact; that is why the reflux has to be high. More stages with a lower reflux were tried (16 stages need R = 45 for the same result); stages are cheaper than reflux, so 24 stages at R = 32 is kept. Pressures 450/470 kPa(a) and the feed (S20, 373.15 K, subcooled) are unchanged.

Duties, rigorous against the shortcut run (D-012): condenser (Q7) 626 against 125 kW (+402 %), reboiler (Q6) 1 500 against 1 057 kW (+42 %). Neither minimum is confirmed as the design driver: the stage-by-stage column needs R = 32, four times Aspen's minimum 7.40 and seven times DWSIM's 4.31, for the specified purities with the product flow fixed (the two shortcut minimums and the hand Underwood of D-013 are all far below it, so they cannot settle the reflux; the rigorous column does). The design reflux is above both minimums. The sizing values of D-013 (Aspen's DSTWU duties, 1 174 and 289 kW) are replaced by the rigorous duties above.

The Aspen Plus RADFRAC with the same stages, feed stage, reflux ratio and bottoms flow (`process/aspen/polybutadiene-1.inp`: the DSTWU block and its two design specifications of D-013 replaced by a RADFRAC block as drafted by `cheme process aspen-input`; `.bkp` rebuilt; the mapping `process/simulation.aspen-plus.yaml` unchanged, the column's duty paths are the same) runs without a message and agrees with DWSIM: reboiler (Q6) 1 509 against 1 500 kW (+0.6 %), condenser (Q7) 623 against 626 kW (-0.6 %), top 318.06 against 318.16 K, bottom 400.53 against 400.30 K, distillate x(HEX) 0.0950 against 0.0988 and x(BD) 0.9049 against 0.9012, bottoms x(BD) 1.58e-04 against 1.63e-04 (both inside the flowsheet's limits of 0.10 and 2e-04). Both simulators meet the purities with R = 32, so the open question of #1958 (which minimum reflux, DWSIM's 4.31 or Aspen's 7.40, holds) is settled the way ADR 0118 intends: neither limits the design, the rigorous column needs 32. Aspen's shortcut was Aspen's model choice (DSTWU takes 2 x its minimum for the stage count); D-013's C-301 differences (Q6 +11 %, Q7 +131 %) no longer exist. What remains of the cross-check, unchanged from D-013: Q4 (E-201) -15.4 %, property data, open item #1959, and the two pumps (Q1 -8.4 %, Q5 -8.0 %, property data, not critical).

## D-015 E-201's duty: three-phase condensation (2026-12-24)
Decision: E-201 is sized on DWSIM's 8.05 MW (Q4, S13 to S4); the Aspen Plus value (6.81 MW) and the hand value (6.51 MW) are two-phase results and are not used. Classification (ADR 0113): **model choice** (the Aspen model and the hand calculation flash vapour-liquid and let the 32 mol% water dissolve in the hexane liquid; the real condensate is two liquids), with a small **DWSIM limitation** at the inlet (below). Not a convention, not property data.

Reason (reproduced 2026-12-24 with the DWSIM worker, Peng-Robinson, S13 at 348.15 K, 120 kPa(a), 13.23 kg/s, mole fractions BD 0.00379, HEX 0.6739, H2O 0.3223; outlet 313.15 K, 110 kPa(a)): DWSIM gives the same 8 050.9 kW as the run record. Its outlet holds two liquid phases (an organic liquid of 0.678, x(HEX) 0.994, and a water phase of 0.322, x(H2O) 1.0000, no vapour), which is what the decanter V-202 downstream separates. `thermo` 0.6.1 with Peng-Robinson at the same states: a two-phase flash (VLE) without binary parameters gives one liquid with the water dissolved in it and 6 513 kW (the hand value of D-013, Aspen's 6 813 kW is of the same kind); a three-phase flash (VLLE) gives 7 676 kW without binary parameters and 7 711 kW with DWSIM's own k(HEX,H2O) of 0.5; with k = 0.5 and two phases only the outlet stays half vapour (3 659 kW), so a two-phase flash is wrong in either way. The 1.2 MW between VLE and VLLE is the missing enthalpy of the water phase separating from the hexane (water's latent heat 40.7 kJ/mol at its boiling point, hexane's 28.9 kJ/mol; the sum of the latent heats at 313 K plus the vapour's sensible heat to 348 K comes to about 8 MW for this mix).

The inlet: DWSIM's flash of S13 is all vapour at 348.15 K, but with Peng-Robinson the stream is at the water dew point (the VLLE flash of `thermo` gives a dew point of 350.5 K with k = 0.5, 349 to 350 K without; D-007's IAPWS estimate is 349 K), so at 348.15 K it holds 2 to 4 % condensate (vapour fraction 0.960). DWSIM goes from all liquid at 330 K to all vapour at 335 K (its hexane dew point is 334.3 K) and does not look for the water phase in the vapour region. Taking the inlet as vapour, as DWSIM does, `thermo` gives 8 069 kW (k = 0.5) against DWSIM's 8 051 kW (0.2 %); with the equilibrium inlet 7 711 kW. So the 8.05 MW is the duty for a dry S13 and about 4 % above the equilibrium value; it is the more demanding value (ADR 0113) and S13 is an ASSUMED boundary state, so it stays as the sizing value. A fresh `cheme process simulate` after core#607 changes nothing (S13 is a boundary feed, C-301 is rigorous since D-014).

Verified in Aspen Plus (2026-12-24, batch engine of V14, `process/aspen/e201-phase-study/e201-phases.inp`: the plant model's components, Peng-Robinson and S13, E-201 as a HEATER at 313.15 K and 10 kPa pressure drop):

| E-201 flash | duty | outlet |
|---|---|---|
| two-phase (`NPHASE=2`, as the plant's Aspen model) | 6 812 kW | one liquid |
| three-phase (`NPHASE=3`), inlet as the stream flash gives it | 7 996 kW | two liquids, first liquid 0.695 of the liquid |
| inlet first flashed three-phase at 348.15 K and 120 kPa(a), then three-phase | 396 kW + 7 600 kW | inlet vapour fraction 0.956 |

So Aspen's recorded 6.81 MW is the two-phase result (reproduced to 1 kW), Aspen three-phase from the same inlet gives 8.00 MW against DWSIM's 8.05 MW (-0.7 %), and the condensation from the equilibrium inlet is 7.60 MW (`thermo` 7.68 to 7.71 MW), the 4.4 % of S13 that Aspen's three-phase flash finds condensed at its own state being worth 0.40 MW. The decision stands: 8.05 MW sizes E-201, 6 % above the equilibrium duty. The difference in the cross-check record (Q4 -15.4 %) stays listed as model choice: the plant's Aspen model is drafted by `cheme process aspen-input`, which writes no `NPHASE=3`. Open: the DWSIM worker's missing three-phase check in the vapour region (core#586). No flowsheet, equipment, README or LCA number changes.

## D-016 Commercial evidence and product boundary (2026-12-31)

Retain D-001 and D-002 as a concept for high-cis-1,4 polybutadiene. The polymer plant
ends at dried bales (S28). Compounding, vulcanisation and tyre manufacture are outside
the boundary. The 96 to 98 % cis range in D-001 is patent context. Conversion measures
monomer consumption and cannot establish the fraction of cis linkages.

Sources and site records are in [deployments/polybutadiene.yaml](../../deployments/polybutadiene.yaml).
ARLANXEO’s 2026 butadiene and butyl rubber brochure (pp. 4, 7) identifies Buna CB 24
as high-cis neodymium BR at Dormagen, Orange and Triunfo. Orange and Triunfo also make
Buna CB 728 T, an Nd grade in the solution-polymerised plastics range. This supports
the main conversion route at those sites only. Transferring that evidence to CB 24
or inferring a solvent from the catalyst would go beyond the brochure.

The ASSUMED 60 kt/a is smaller than the Jurong Island nameplate of 140,000 tonnes a year
reported by European Rubber Journal (28 August 2015) at start-up. The report identifies
Nd-BR but leaves the polymerisation medium unspecified. OPEN are the three ARLANXEO
site capacities, comparable single-line rates, the CB 24 process medium and confirmation
of n-hexane, the reactor cascade and the stripping and drying train at any recorded site.
The commercial evidence supplies no stream or utility measurements to revise the balance.

## D-017 C-301 reflux and recovery check (#3097, 2027-01-02)

**Keep D-014.** The old R = 5.6 fails. The current rigorous column already
corrects it. The equipment note and scope descriptions still described D-012.

S20 leaves E-202 at 373.15 K and 500 kPa(a). At the stage 12 pressure
459.6 kPa(a) (ASSUMED linear profile), an isenthalpic flash gives 373.16 K,
zero vapour and a 398.42 K bubble point. The enthalpy quality
q = (Hdew − Hfeed)/(Hdew − Hbubble) is 1.235. The model uses Hfeed directly.

The 173 kg/h in S3 divided by 43,315 kg/h in S20 is a **mass** fraction.
At D/F = 0.004 mol/mol even pure BD could recover only 71.5%. D-009's
96.445% recovery at 90 mol% BD calls for D/F = 0.96445 × 0.00559264 / 0.90
= 0.005993. The rigorous run has D/F = (z − xB)/(xD − xB) = 0.006026
from the S20, S21 and S3 BD fractions in process/simulation-run.json.
With B = 500.653 kmol/h this gives D = 3.035 kmol/h and recovery 97.1%.
This corrects the use of the shortcut's 3.019 in D-014 for the final run.
The propagated split remains the nominal target. Its rounded fractions
give 0.899953 and 0.000200017 BD. Check compliance on simulator outlets.

Run `cheme run scripts/c301_column.py` (ADR 0118). DWSIM was unavailable
locally. The independent binary MESH calculation omits 0.24 mol ppm water
and uses thermo's Peng-Robinson bubble equilibria and enthalpies. ChemSep PR
in thermo has no specific BD/n-hexane pair. Its zero interaction fallback is
ASSUMED for these two nonpolar hydrocarbons, checked here against D-014.
Hold the above molar split and solve for the least reflux satisfying both
purities and recovery, with the feed halfway down each column.

| Stages including condenser and reboiler | Feed | Required R |
|---:|---:|---:|
| 24 | 12 | 31.70 |
| 48 | 24 | 20.46 |
| 96 | 48 | 16.72 |
| 144 | 72 | 16.32 |
| 192 | 96 | 16.30 |
| 288 | 144 | 16.32 |

At 24 stages R = 5.6 gives xD = 0.414 and xB = 0.00312. At R = 32
these are 0.90089 and 0.000165, with 1,507 kW reboiling and 626 kW
condensing. Keep the recorded DWSIM duties Q6/Q7 (1,500/626 kW) and
utilities. The long-column limit is about 16.3 for this feed location.
R = 32 is 1.96 times that limit and only 1% above the 24-stage threshold.
An ASSUMED 48-stage alternative at R = 21 (1.29 times the limit) gives
0.90366 and 0.000148 with 1,298/416 kW. Adopting it would change both
simulator designs and double the stage count to save about 210 kW per
duty. No such change is needed to meet the specifications.

D-012's 4.31 was an Underwood estimate for key fractions. To see the
sensitivity to feed state, intersect the binary constant-overflow lines
z = qx + (1 − q)y and (R + 1)y = Rx + 0.90. At R = 4.31 and q = 1.235
the implied pinch is x = 0.0435, y = 0.2048 (effective relative volatility
5.66). At q = 1 it would require x = z and relative volatility about 38.
Subcooling can therefore explain a low shortcut estimate without changing
the keys. A single q and relative volatility cannot represent the changing internal
flows and equilibrium of this subcooled feed across an 82 K column span.
The same feed and keys fail at 5.6 even with the feasible split. The old
shortcut's intermediate K values, quality and root are unavailable, so
the exact numerical origin of 4.31 remains OPEN.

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
- L-7 The nominal recovery split approximates the purity limits at flowsheet precision (D-017).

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
