# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
n-Butanol and isobutanol (oxo butanols) from propylene, a continuous Tier 2 entry of the library,
issue ChemE-as-Code/process-library#878 (butanols). Concept stage: design basis, balanced
BFD/PFD solved by core and DWSIM, duties, equipment list and a preliminary gate-to-gate LCI. Out
of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-13): library `main` with cheme-as-code at the pinned core 0168cdd.
Closest processes: 2-ethylhexanol-1 (its oxo section and hydrogenation), n-butyraldehyde-1 (the
oxo section as a plant of its own; the aqueous Ruhrchemie variant), tert-butanol-1.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work or in the library process named (whose source register holds the same work).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 148 830 A, R. L. Pruett, J. A. Smith (Union Carbide), priority 1975: Hydroformylation of olefins, https://patents.google.com/patent/US4148830A/en | homogeneous Rh with excess triphenylphosphine at low pressure; the aldehyde vaporised off the catalyst solution; CO partial pressure preferably not above about 35 psia (241 kPa), generally not above about 50 psia (345 kPa); n/iso of an example 9.1 : 1 | read (Google Patents); patent, facts only | D-001, D-003, L-1 |
| SRC-2 | US 4 247 486 A, Union Carbide, priority 1977: cyclic hydroformylation process, https://patents.google.com/patent/US4247486A/en | gas recycle carrying the aldehyde out as vapour, condensed, the cycle gas returned; an example n/iso of about 11.6 by weight | read (Google Patents), as in n-butyraldehyde-1 and 2-ethylhexanol-1; patent, facts only | D-003 |
| SRC-3 | US 4 762 817 A, Union Carbide, 1988: aldehyde hydrogenation over Cu/ZnO with Ni and K promoters, https://patents.google.com/patent/US4762817A/en | vapour phase, mixed butyraldehyde 9 : 1 n/iso, about 0.8 MPa, H2 : aldehyde 13 : 1 mol, 125 C inlet and 196-201 C outlet; 1.6 wt% aldehyde left in its example 1, over 99 % conversion in the high-conversion comparison | read in 2-ethylhexanol-1 (its D-005); patent, facts only | D-004 |
| SRC-4 | US 7 935 850 B2, R. F. Caers, E. T. A. Van Driessche (ExxonMobil Chemical Patents Inc.), priority 2004-03-22: Process for hydroformylation of propylene, https://patents.google.com/patent/US7935850 | Table 1, a calculated material balance of a low-pressure Rh oxo plant with gas recycle and vent to fuel: propylene feed 0.642 and 0.683 kg, vent 0.078 and 0.120 kg per kg of aldehyde at 99.5 and 95.0 mol% propylene | read (Google Patents), as in n-butyraldehyde-1; patent, facts only | D-009 (benchmark) |
| SRC-5 | Wikipedia, Hydroformylation, https://en.wikipedia.org/wiki/Hydroformylation (it cites Baerns et al., Technische Chemie, 2006, not read) | less than 1 ppb rhodium lost over a catalyst charge's life in the Ruhrchemie/Rhone-Poulenc process | read; CC BY-SA text, facts only; **a secondary source**, and for another process (aqueous): used only as an upper bound for the order of magnitude | D-009 (rhodium consumable) |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | formation enthalpies, heats of vaporization, heat capacities, boiling points of the components (propylene, propane, CO, hydrogen, nitrogen, n-/isobutanal, n-/isobutanol, n-hexyl acetate as the heavies' stand-in); heats of reaction of the six reactions | open-source packages queried in this work; single values, facts only, with the package named (library ADR 0037) | materials, reactions, scripts/balance.py, D-009 |
| SRC-7 | DWSIM 9.0.5 (GPL-3.0), in cheme-as-code's Docker image | NRTL package and its compound data, shortcut column (Fenske-Underwood-Gilliland) | open-source software, run here | D-006, D-007 |
| SRC-8 | processes/2-ethylhexanol-1, n-butyraldehyde-1, propylene-pdh-1, hydrogen-1 (this library) | the oxo and hydrogenation designs, the propylene and hydrogen grades, the shared estimate proxy synthesis-gas-h2-co-1-1 | library | D-001, D-002, D-008 |

## D-001 What to build: a butanols plant, not a hydrogenation unit (2026-12-13)

The brief asked to read 2-ethylhexanol-1 and decide between (a) an isobutyraldehyde
hydrogenation unit fed by the iso-aldehyde of the 2-EH plant and (b) a full butanols plant.
2-ethylhexanol-1 takes its n-butanal into the aldol step and its isobutanal leaves the n/iso
column as a 99.9 wt% overhead co-product that is not converted to anything; n-butyraldehyde-1
makes the same split as a product of its own. The library has no n-butanol process, although
n-butanol is wanted by the acrylate esters, and no isobutanol. A hydrogenation unit fed from
2-EH would give isobutanol only and would have to import a stream another process treats as a
co-product (a link the library does not express as a feed). Decided: **(b) a butanols plant,
`oxo-butanols-1`**, from propylene: hydroformylation to the mixed butyraldehydes,
hydrogenation of both, distillation to n-butanol (the main product, 100 kt/a) and isobutanol
(co-product). Rejected: the aqueous Ruhrchemie route of n-butyraldehyde-1 (it gives 99:1 n/iso
and almost no isobutanol, so it is not an isobutanol route); the brief asks for the low-pressure
Rh/phosphine route, which also keeps the iso-aldehyde (10:1).

## D-002 Capacity, boundary and products (2026-12-13)

100 kt/a of n-butanol (12.5 t/h in 8000 h) is the ASSUMED normalisation basis, as the other
oxo plants of the library. The boundary is the plant gate: propylene, synthesis gas and make-up
hydrogen in; MP steam, power and cooling water; n-butanol (S31) and isobutanol (S28) to storage,
the off-gas (S33) to the site's fuel gas, the aldehyde lights (S25) and heavies (S32) as fuel. No
water enters or leaves (the low-pressure route has no aqueous phase and the hydrogenation water
of side reactions is neglected, L-4). The functional unit is 1 kg n-butanol (S31).

## D-003 Hydroformylation and the oxo loop (2026-12-13)

Reactor R-101 at 1800 kPa, outlet 368.15 K: CH2=CHCH3 + CO + H2 to n- and isobutanal over the
Rh/triphenylphosphine catalyst of SRC-1, with the cycle gas stripping the aldehyde out as vapour
(SRC-2). The aldehyde is condensed at 313.15 K (V-101) and the gas recycled by K-101; the liquid
is degassed at 600 kPa in C-101 (the dissolved gas returns through K-102). Per-pass propylene
conversion 40 % (ASSUMED; the patents state no figure; 0.30 gave a loop that did not converge
at the chosen purges), n/iso 10:1 (ASSUMED, between SRC-1's 9.1:1 and SRC-2's about 11.6:1 by
weight), propane formation 0.5 % and n-butanal isomerisation to heavies (1 mol% of the
aldehyde: ASSUMED, a stand-in for the aldol heavies). Purge of the cycle gas 1.5 % (ASSUMED, to
keep the propane and nitrogen from building up). The synthesis gas feed is set by the design
specification CO per propylene fed 0.97 (a CO-fraction specification was infeasible, 0.93 too:
tried and rejected); the CO partial pressure in the reactor feed is then about 278 kPa, above the
35 psia SRC-1 prefers and under its "generally not above about 50 psia" (L-1).

## D-004 Hydrogenation (2026-12-13)

Vapour-phase hydrogenation of both aldehydes over Cu/ZnO (SRC-3): evaporator E-201 at 398.15 K,
reactor R-201 outlet 473.15 K at 900 kPa, hydrogen per butanal 14.3 mol (the patent's 13:1 plus
the margin of the cycle; a design specification on S18), 99 % per-pass conversion of both
aldehydes (ASSUMED within the patent's over 99 %), ester and ether by-products neglected beyond
the 0.5 % heavies. The hydrogen cycle is a tear stream (S17) with a purge of 3 % (ASSUMED);
V-201 condenses the crude at 313.15 K. Make-up hydrogen is the product of hydrogen-1.

## D-005 Distillation (2026-12-13)

Three columns, each a DWSIM shortcut column at 1.1 times the minimum reflux (the model refuses
a lower reflux): C-201 takes the aldehyde lights and the unconverted aldehydes off (reflux 0.23,
110 kPa; the n-butanal in the bottoms at 2e-5 to keep the isobutanol clean); C-202 splits
isobutanol (distillate, 99.5 wt%) from n-butanol (bottoms; reflux 27.2, 71.7 theoretical stages,
since the boiling points differ by 10 K and the relative volatility is near 1.4); C-203 takes the
n-butanol overhead from the heavies (reflux 0.604). Purities: n-butanol 99.3 wt% (0.3 wt%
isobutanol, 0.4 wt% heavies), isobutanol 99.5 wt%. A merchant-grade n-butanol (99.8 wt%) would
need a tighter C-203 and is a variant for the next stage. The aldehyde lights are burnt, not
recycled: the loss is about 1 % of the propylene (L-3).

## D-006 Property model and the DWSIM run (2026-12-13)

NRTL in DWSIM 9.0.5 (SRC-7) for all three columns and the coolers; no UNIFAC substitution was
tried and the choice is recorded in `process/simulation.yaml`. The heavies stand in as
n-hexyl acetate (ASSUMED: a component of boiling point and polarity between butanol and the
aldol heavies; it is a placeholder, not a prediction). The oxo and hydrogenation steps and the
mixers/compressors are excluded from the DWSIM run (no kinetics, vapour-phase conversion
reactors; mixing and compression by scripts/balance.py). C-203's distillate
heavy-key-in-distillate fraction 0.002088 was tuned in a scratch scan so that DWSIM's outlet mole
fractions sum to 0.99999 (the build refuses sums above 0.001 off): that value follows the
solver's noise and is not a design variable (L-6).

## D-007 Energy: every duty and power (2026-12-13)

scripts/balance.py computes, for every step, the duty from formation enthalpies, heats of
vaporization and heat capacities of SRC-6 (adiabatic mixers and degasser, isentropic
compressors (efficiency as in scripts/balance.py), duty as the enthalpy difference) and writes the
BALANCE_OUTPUT of ADR 0027; every closure is 0 kW. Column duties come from DWSIM. S4 is at 282 K
because liquid propylene evaporates in the reactor feed mixer (the real plant would feed it
through a vaporiser: a heat duty to add at the next stage); K-102 is a single stage (361 K
discharge); the reactor heat (Q1 4252 kW) and E-201/V-201 duties are not heat-integrated
(L-5): no credit for the reaction heat is taken.

## D-008 Feeds and background links (2026-12-13)

Propylene: chemical grade from propylene-pdh-1 (product:propylene). Hydrogen: hydrogen-1
(product:H2). Synthesis gas: no library producer of an H2/CO gas of about 1.2, so the shared
estimate proxy synthesis-gas-h2-co-1-1 (a stoichiometric CH4 + CO2 estimate with the reforming
heat as fired natural gas; a lower bound, library ADR 0039). Steam as heat from the steam-heat
background. Electricity and cooling water through the shared proxies in lci/mappings.yaml.

## D-009 LCI, allocation and rhodium (2026-12-13)

The inventory per kg of n-butanol is generated by `cheme assess lca --write` from
`lca/lca.yaml` (never edited by hand). Allocation by energy (LHV) between n-butanol, isobutanol
and the off-gas exported to the fuel gas: shares 0.8509 : 0.0830 : 0.0661 (LHV 33.13, 33.03 and
53.01 MJ/kg from SRC-6 formation enthalpies); this follows the library's rule for exported fuel
(docs/system-model.md) and the cut-off system model. The aldehyde lights and heavies are burnt
(energy recovery with no credit). Rhodium: a consumable of 0.1092 per year at the < 1 ppb upper
bound (SRC-5, secondary, for the aqueous process; ASSUMED here), linked to rhodium;
triphenylphosphine make-up is a cut-off without a source. Benchmarks (benchmarks/oxygenates.yaml):
propylene per kg butanols 0.602 against a reference range 0.6245 to 0.6644 derived from SRC-4's
Table 1 by our arithmetic (x 72.106/74.123, the molar-mass ratio of butanol to aldehyde basis);
the plant is 3.6 % below the range: the patent balance carries more vent and a lower yield than
ours, and ours assumes no propane loss with the purge beyond 1.5 % (out_of_range_reason recorded).
Hydrogen per kg butanols has no open reference (`no_open_reference`).

## D-010 Key figures per kg of n-butanol product (2026-12-13)

Propylene 0.660 kg, synthesis gas 0.464 kg, make-up hydrogen 0.041 kg; co-products isobutanol
0.098 kg, off-gas 0.0485 kg; lights 0.011 kg, heavies 0.0082 kg; MP steam 1.010 kWh, cooling water
1.82 kWh, power 0.0373 kWh. Overall yield to the two butanol products 94.5 mol% of the propylene
(96.6 % including the aldehyde lights and heavies as C4 units). The numbers come from
process/flowsheet.yaml (calculated) and are not a second source.

## D-011 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/oxo-butanols-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113): the three shortcut columns C-201 to C-203 (DSTWU, the recoveries varied by design specifications to DWSIM's key mole fractions, the reflux ratios of D-006) and the coolers E-202 and E-203. The oxo and hydrogenation steps, the mixers and compressors stay outside, as in D-006.

Hand edits to the draft: aliases for five components, each found by its normal boiling point in a one-component flash (n-butanal `C4H8O-1`, isobutanal `C4H8O-2`, n-butanol `C4H10O-1`, isobutanol `C4H10O-3`, n-butyl butyrate `C8H16O2-D1` at 438.0 K; the bare `C8H16O2` boils at 558 K), and the databank `APV140 VLE-IG` added to the databank list so that Aspen retrieves its NRTL binary parameters (without it the batch engine warned that all NRTL pairs were zero). The model has no warning; Aspen's two block messages are results, below. The heavies are n-butyl butyrate in Aspen and n-hexyl acetate in DWSIM (D-006): a **property data** difference (a stand-in, boiling about 438 K against 444 K), recorded once, and the likely reason S32 (C-203 bottoms) is 6.6 K warmer in Aspen (414.8 against 408.3 K).

Listed differences (ADR 0113), all in columns of the same type (shortcut against shortcut), so none is a **model choice** between shortcut and rigorous; the formulations of the two shortcut methods differ, which may add to the first item:
- **Minimum reflux:** C-201 2.885 against DWSIM's 0.207, C-202 29.91 against 24.73 (+21 %), C-203 below zero (Aspen resets to 0.1) against 0.549. The design refluxes (1.1 x DWSIM's minimum: 0.23, 27.2, 0.604) are therefore below Aspen's minimum in C-201 and C-202 (Aspen's messages UDL01.18; it uses 2 x minimum for the stage count) and above it in C-203. **Property data** (relative volatility of the pairs, Aspen's retrieved NRTL set against DWSIM's own); the size of C-201's gap (a factor of 14) is not explained by the volatility of the pair alone and is not isolated. **Critical** (reflux, stages, duties): sizing value the more demanding, C-202 R = 1.1 x 29.91 = 32.9; C-201 open.
- **Duties:** Q7 C-201 reboiler 1143.5 against 934.4 kW (+22 %), Q8 C-201 condenser 104.7 against 19.6 kW (+434 %, small), Q9 5458.3 against 5152.5 (+5.9 %), Q10 5421.6 against 5064.9 (+7.0 %), Q11 77.2 against 71.6 (+7.8 %), Q12 3169.1 against 2898.7 (+9.3 %), Q13 3289.8 against 3024.6 (+8.8 %), Q14 867.4 against 796.1 kW (+8.9 %). **Property data** (heats of vaporization and liquid enthalpies of the C4 alcohols, which Aspen computes with its own correlations at the same specified reflux). **Critical** for the reboilers and condensers (steam and cooling-water duty); sizing value: Aspen's, the larger of each pair.
- Temperatures (largest +0.4 K apart apart from S32), flows (-1.5 % at most) and compositions otherwise agree, except S25 (C-201 distillate), whose n-butanol mole fraction is 0.0145 lower in Aspen: a consequence of the minimum-reflux question above.

Open: the reflux and duty questions are issue #1946 (`needs:human`, `needs:aspen`; tracker #1942), with a rigorous Aspen column for C-201 as the first step.

Update (2026-12-19, D-012): C-201 and C-203 are rigorous columns now (D-012 above); the minimum-reflux items for them are replaced by the rigorous result, C-202 stays a shortcut.

Update 2026-12-20, the Aspen results of D-011 to D-013 ran with an ideal liquid: they came from a COM run of the `.bkp`, and a COM run does not retrieve the NRTL binary parameters that the batch engine takes from `APV140 VLE-IG` (the sentence above that Aspen "retrieves" them held for the batch engine only; in the COM runs every binary parameter was zero). The input now carries the 8 retrieved pairs of the C4 aldehydes, alcohols and butyl butyrate (16 `BPVAL` rows copied from `PROPERTY-REP PARAMS`, as `PROP-DATA NRTL-1`); the batch engine gives exactly the same results with and without them, the COM run matches the engine (flows, temperatures and enthalpies within 1.3e-4), and the cross-check was recorded again (112 values). The DSTWU minimum refluxes above (C-201 2.885, C-202 29.91) reproduce in the batch engine, which always had the parameters (2.887 and 29.911 on the draft of 2026-12-18), so the first item of the list stands as a statement about the shortcut methods; the rigorous results of D-012 and D-013 do not, see their updates. Duties against DWSIM now (RADFRAC C-201, C-203 against DWSIM's rigorous columns, C-202 against the shortcut): Q7 1 360 against 1 165 kW (+16.8 %), Q8 262 against 250 kW (+5.0 %), Q9 7 102 against 5 154 kW (+37.8 %), Q10 7 110 against 5 065 kW (+40.4 %), Q11 +6.4 %, Q12 4 948 against 4 568 kW (+8.3 %), Q13 5 067 against 4 717 kW (+7.4 %), Q14 +12.7 %; S32 443.7 against 423.0 K (the heavies' stand-in, as above).

## D-012 C-201 and C-203 as rigorous columns; C-202 stays a shortcut column in DWSIM, rigorous in Aspen (D-013) (2026-12-19)

ADR 0118: the shortcut columns of D-006 seeded rigorous ones (`cheme process rigorous-spec`). Two are converted; C-202 stays a shortcut column.

**C-201 (butanals off).** Seed: 22 stages (1.1 x Gilliland's 18.87, plus the condenser), feed stage 6 (Kirkbride), reflux ratio 0.23 (1.1 x DWSIM's minimum 0.207; Aspen's DSTWU minimum is 2.885, D-011) and the bottoms 186.492 kmol/h (distillate 1.921 kmol/h). The keys (n-butanal in the bottoms 2e-05, isobutanol in the distillate 0.02, D-006) are results. At the seed's 22 stages and a reflux of 3.6 (1.25 x Aspen's minimum) they are missed by a wide margin (n-butanal 2.5e-03 in the bottoms, isobutanol 0.096 in the distillate); with 30 stages and reflux 6 they are 5.7e-04 and 0.054, with 30 stages and reflux 15 3.1e-05 and 0.026. The distillate is 1.92 kmol/h of 186 kmol/h, so its isobutanol is set by the bottoms flow to within 0.02 kmol/h: the flow was raised by 0.03 kmol/h to 186.52 (0.016 %). Final: **36 stages, feed stage 10, reflux ratio 15, bottoms 186.52 kmol/h**: n-butanal in the bottoms (S26) 1.06e-05 (limit 2e-05), isobutanol in the distillate (S25) 0.0184 (limit 0.02). Reflux 8 and 5 do not meet them (n-butanal 1.2e-04 and 6.8e-04). Duties against the shortcut: reboiler (Q7) 1 165 against 934 kW (+25 %), condenser (Q8) 250 against 20 kW (the shortcut's condenser omits the distillate's condensation, core#586). The rigorous reflux is far above both minimums (0.207 DWSIM, 2.885 Aspen): the shortcut minimums do not limit the design; the reflux of 15 follows from the 2e-05 n-butanal in a column whose distillate is 1 % of the feed.

**C-203 (n-butanol/heavies).** Seed: 27 stages, feed stage 15, reflux ratio 0.604 (1.1 x DWSIM's minimum 0.549; Aspen's is below zero and resets to 0.1), bottoms 0.88235 kmol/h (distillate 169.04 kmol/h). DWSIM does not converge for the seed (27/15 at 0.71, 1.5, 2, 4; 40/22 at 1.5), mostly at the 0.1 % tolerance of the n-hexyl acetate balance. It converges at **34 stages, feed stage 19, reflux ratio 1.5** (3 converges as well, with 7 395 kW; 34/19 at 1 and 2 do not). Keys: n-butanol in the bottoms (S32) 0.0017 (limit 0.4), heavies in the distillate (S30) 3.2e-06 (limit 0.0021): both are met with a large margin, so the column separates sharper than the loose D-006 specifications need, and a smaller reflux would do if the solver converged for it. Duties against the shortcut: reboiler (Q12) 4 568 against 2 899 kW (+58 %), condenser (Q13) 4 717 against 3 025 kW (+56 %). Reflux 1.5 is 2.7 x DWSIM's minimum and well above Aspen's.

**C-202 (isobutanol/n-butanol), stays a shortcut (ADR 0118's exception).** Seed: 80 stages (1.1 x 71.74 + 1), feed stage 56, reflux ratio 27.2 (Aspen's minimum 29.91 is above it; the rigorous column was set with 1.25 x 29.91 = 37), bottoms 169.918 kmol/h. DWSIM's `DistillationColumn` stops with "Failed to fulfill mass balance for Butanal" at a relative error of 0.23 to 0.28 (tolerance 0.001) in every set-up tried: 80/56 at 32, 37 and 45; 100/70 and 60/42 at 37; also with the shortcut or the rigorous C-201 upstream, and with n-butanal in the rigorous C-201's bottoms as low as 1.8e-08. The butanal is a trace in this feed (about 1e-05 by mole): the solver's balance on a component that small does not close, so this is not a question of stages or reflux. C-202 stays the shortcut column of D-006 (reflux 27.2, DWSIM's minimum 24.84), unchanged. **Open for a person:** Aspen's DSTWU minimum for the pair (29.91) is above the design reflux; the rigorous run that would settle it did not converge in DWSIM, and a RADFRAC for C-202 alone was not built (the ADR keeps both simulators in step). D-013 settles it with the Aspen RADFRAC design.

**Aspen Plus.** C-201 and C-203 are RADFRAC blocks with the same stages, feed stage, reflux ratio and bottoms flow (`process/aspen/oxo-butanols-1.inp`: the two DSTWU blocks and their four design specifications replaced by the drafted RADFRAC blocks; C-202 still DSTWU; `.bkp` rebuilt; the mapping unchanged). The model has no warning; its one error message is C-202's DSTWU one of D-011 (reflux 27.2 less than the minimum 29.92). Differences (ADR 0113), RADFRAC against DWSIM's rigorous column: C-201 reboiler Q7 1 308 against 1 165 kW (+12.3 %) and condenser Q8 270 against 250 kW (+7.9 %); C-203 Q12 4 951 against 4 568 kW (+8.4 %) and Q13 5 070 against 4 717 kW (+7.5 %); C-202 (shortcut in both) Q9 +6.0 %, Q10 +7.1 %, Q11 +6.1 %, E-202 Q14 +12.5 %. **Property data**: Aspen computes more heat at the same reflux (heats of vaporization and liquid enthalpy of the C4 alcohols; the same +6 to +9 % as in D-011 for the unchanged C-202), and a different volatility for the key pairs. The latter matters for C-201: at DWSIM's tuned design (36 stages, R = 15) Aspen's column does **not** meet the keys: isobutanol in the distillate 0.0434 (limit 0.02, DWSIM 0.0184) and n-butanal in the bottoms 3.8e-04 (limit 2e-05, DWSIM 1.06e-05). This is the critical difference of #1946 in a rigorous form: Aspen's volatility for the n-butanal/isobutanol pair is lower, consistent with its minimum reflux 14 times DWSIM's. C-201's reflux (and stages or bottoms flow) for the specified keys is therefore not settled: Aspen needs more than 15 and 36 stages. Sizing takes the more demanding of the two (Aspen's duties above for C-201 and C-203; both are above DWSIM's) until the owner decides which volatility to trust (an independent source for the pair, as #1945). C-203: Aspen's bottoms are purer (n-butanol 7.8e-05 against 1.7e-03, heavies 0.9999 against 0.9983, S32 at 444.8 K against 422.96 K), both meet the specification; the temperature difference follows from the bottoms composition. The rest (flows within 0.1 %, other temperatures within 0.8 K) agrees.

Update 2026-12-20, C-201 and C-203 against the retrieved parameters: **the critical finding of this entry about C-201 was an ideal-liquid artefact.** With the NRTL binary parameters in the input, Aspen's RADFRAC at DWSIM's tuned design (36 stages, feed stage 10, reflux 15, bottoms 186.52 kmol/h) **meets the keys**: isobutanol in the distillate (S25) 0.01817 against the limit 0.02 (DWSIM 0.0184; 0.0434 with the ideal liquid) and n-butanal in the bottoms (S26) 3.2e-06 against 2e-05 (DWSIM 1.06e-05; 3.7e-04 with the ideal liquid). Aspen's volatility of the n-butanal/isobutanol pair is therefore not lower than DWSIM's in any way that matters for the design: the property-data difference is gone for C-201, and so is the statement that its reflux and stages are not settled; no change of C-201's design is needed. C-203 (34 stages, feed stage 19, reflux 1.5, bottoms 0.00024510 kmol/s) also holds its keys: n-butanol in the bottoms (S32) 0.00597 (limit 0.4; 7.8e-05 before) and heavies in the distillate (S30) 3.1e-05 (limit 0.0021; 9e-11 before), so its bottoms are less pure than the ideal-liquid run said (S32 0.994 butyl butyrate against DWSIM's 0.9983 of hexyl acetate, 443.7 against 423.0 K): still **property data** (the stand-in heavy), not critical. The statement above that "Aspen needs more than 15 and 36 stages" and that sizing takes Aspen's duties for the C-201 key question is withdrawn; Aspen's duties are still the larger ones (+17 % and +5 % for C-201, +8 % for C-203, property data: heats of vaporization and liquid enthalpies) and sizing keeps taking them.

## D-013 C-202 rigorous in Aspen RADFRAC; DWSIM keeps the shortcut (2026-12-19)

ADR 0118 and 0119: C-202 takes its rigorous design from Aspen RADFRAC, because DWSIM's `DistillationColumn` fails its n-butanal balance (D-012: the trace compound of core#591, 80/56 at reflux 32, 37 and 45, 100/70 and 60/42 at 37, with the shortcut or the rigorous C-201 upstream). The DWSIM model keeps the shortcut column of D-006 and fills the plant's streams unchanged; sizing takes the more demanding value (ADR 0113). The trace is no problem for RADFRAC: its component balance closes (n-butanal 1e-5 in the feed).

**Aspen RADFRAC design** (`process/aspen/oxo-butanols-1.inp`: the DSTWU block and its two design specifications replaced by RADFRAC; the mapping unchanged): **120 stages, feed stage 84, reflux ratio 45**, total condenser, 100 / 140 kPa(a), bottoms 169.941 kmol/h (the shortcut run's). Seed of `cheme process rigorous-spec`: 80 stages, feed 56, reflux 27.2. The seed does not hold the keys in Aspen: on C-202's feed alone at the seed's stages, reflux 27.2 leaves isobutanol in the bottoms at 0.026 and n-butanol in the distillate at 0.24, reflux 37 at 0.0088 and 0.064; with 100 / 70 at reflux 37, 0.0073 and 0.049, and at 60 they are met. The separation needs a reflux of about 42 at 120 stages (reflux 40 misses, 42 meets), so 45 is the design; 140 stages meet the keys at reflux 40 (n-butanol 1.8e-3) but 37 does not. Keys in the plant run, against the flowsheet's: isobutanol in the bottoms (S29) 0.0026 (limit 0.003), n-butanol in the distillate (S27) 1e-12 (limit 0.005). The purities were not relaxed.

**Duties against the shortcut (DWSIM).** Reboiler (Q9) 8 873 kW (shortcut 5 154 kW, +72.2 %), condenser (Q10) 8 837 kW (5 065 kW, +74.5 %). The difference is **model choice**: a shortcut at reflux 27.2 against a stage-by-stage column at 45. Aspen's own minimum reflux (29.91, D-011) was above the shortcut's design reflux 27.2, and the rigorous column needs 42 or more: the design reflux of the shortcut is below what the separation requires, so the open question of D-012 is settled, not a property-data effect. Aspen warns that C-202's feed pressure (125 kPa(a)) is below the stage pressure at the feed stage (about 128 kPa(a)): convention, the case authors the feed pressure and Aspen flashes the feed at the stage pressure. Sizing and costing take Aspen's duties and the RADFRAC stages and feed stage. The rigorous design needs an AspenTech licence to rerun; the DWSIM model alone reproduces the shortcut.

Update 2026-12-20, C-202 re-tuned with the retrieved parameters: the design above (120 stages, feed stage 84, reflux 45) was tuned against the ideal liquid. With the NRTL binary parameters in the input it still met the keys (isobutanol in the bottoms 0.00249, n-butanol in the distillate 1.6e-11) but with a reflux the separation no longer needs, so it was re-tuned (never relaxing a purity): at 120 stages and feed stage 84 reflux 33 misses (isobutanol in the bottoms 0.0033, n-butanol in the distillate 0.0085), **34 meets** (0.0027 and 0.0024), 35 and 40 hold with margin; the seed's 80 stages and feed stage 56 do not meet them even at reflux 37 (isobutanol 0.0039, n-butanol 0.0146; 27.2: 0.0133 and 0.111). The new design is **120 stages, feed stage 84, reflux ratio 36** (1.06 x the 34 that is just enough), total condenser, 100 / 140 kPa(a), bottoms 169.941 kmol/h unchanged. Keys in the plant run: isobutanol in the bottoms (S29) 0.002487 (limit 0.003; unchanged, it is fixed by the bottoms flow), n-butanol in the distillate (S27) 2.6e-10 (limit 0.005). Duties: reboiler (Q9) 7 102 kW and condenser (Q10) 7 110 kW against 5 154 and 5 065 kW of DWSIM's shortcut, +37.8 % and +40.4 % (they were 8 873 / 8 837 kW, +72 % and +74 %, at reflux 45). The difference stays **model choice** (a shortcut at reflux 27.2 against a stage-by-stage column), and the conclusion of this entry holds: the shortcut's reflux of 27.2 is below what the separation needs in Aspen (34, and the seed's stage count does not do it at all), but by a smaller margin than the ideal liquid said; Aspen's minimum of 29.91 (D-011) stays above 27.2. Sizing and costing take Aspen's new duties, the 120 stages and feed stage 84. The Aspen warning about the feed pressure (125 against about 128 kPa(a) at the feed stage) is unchanged: convention.

## D-014 The heavies stand-in and the C-201 volatility (2026-12-24, issue #1946 items 2 and 3)

**Heavies.** One stand-in for both simulators: **n-hexyl acetate** (CAS 142-92-7). DWSIM 9.0.5's database holds it and does not hold n-butyl butyrate (CAS 109-21-7: "not in the DWSIM database", checked in the `cheme-dwsim` image); Aspen's `APV140 PURE40` holds both (alias `C8H16O2-D4` N-HEXYL-ACETATE, `C8H16O2-D1` N-BUTYL-N-BUTYRATE). The DWSIM values fill the plant, so Aspen moved to DWSIM's compound and nothing in DWSIM or in the flowsheet changes. The databank has no NRTL pair for hexyl acetate, so its pairs are ideal in Aspen (the four butyl butyrate rows of `PROP-DATA NRTL-1` are gone from the input); DWSIM estimates its own pair for hexyl acetate/n-butanol (-55.8/806.7, alpha 0.2). The plant's own component list (`process/materials.yaml`, n-butyl butyrate, CAS 109-21-7, with the properties of `scripts/balance.py`) is unchanged: it describes the heavies, the simulators' stand-in is a property surrogate for about 0.5 mol% of the crude (L-7). Effect on the cross-check (ADR 0113): S32 composition now agrees (BUBU +0.0016, it was -0.0043), the duties moved by at most 0.2 % (Q7 1 360, Q9 7 102, Q12 4 949 kW against DWSIM's 1 165, 5 154, 4 568 kW: +16.8 %, +37.8 %, +8.4 %), the flows and other temperatures by 0.3 K at most. The difference that remains is **S32's temperature, 422.96 K (DWSIM) against 450.80 K (Aspen)**: the stand-in is no longer the reason. At S32's composition (hexyl acetate 0.99835, n-butanol 0.00165) and 120 kPa(a) DWSIM's own flash gives a bubble point of 449.7 K (pure hexyl acetate 450.3 K), so DWSIM's reported 422.96 K is inconsistent with its own package (a column-output artefact, cause not found; it feeds nothing but the fuel-gas heavy-ends stream); Aspen's 450.8 K is consistent with it. Classified a DWSIM result to be checked in core, not property data; not critical (no duty or sizing depends on it), the flowsheet value stays.

**C-201 volatility.** The open question of #1946 (which n-butanal/isobutanol volatility to trust) was settled by D-012's update of 2026-12-20: the ideal-liquid Aspen runs were an artefact of the missing binary parameters (ADR 0120), and with them Aspen meets both keys at DWSIM's design. D-014 adds the independent view and the margin. Relative volatility of the pairs of C-201 (mole-fraction basis, 83 to 125 kPa, 350 to 397 K):

| | n-butanal/isobutanol | n-butanal/n-butanol | isobutanol/n-butanol |
|---|---|---|---|
| Antoine fits (NIST WebBook, Seprakova 1959 for n-butanal, extrapolated above 347 K; Biddiscombe et al. 1963 for the butanols) and `thermo`, 350 to 396 K | 3.8 to 2.1 (`thermo` 3.8 to 2.3) | 5.7 to 2.9 (`thermo` 5.7 to 3.2) | 1.51 to 1.40 |
| Aspen, ideal liquid (flash, 350 to 397 K) | 3.82 to 2.20 | 5.73 to 3.11 | 1.50 to 1.42 |
| Aspen, NRTL with the databank pairs (same flashes) | 2.6 to 3.2 | 3.7 to 5.4 | 1.38 to 1.81 |
| DWSIM NRTL (bubble points at 100 / 125 kPa, same liquids) | 3.23 to 2.81 / 2.93 to 2.63 | 4.92 to 4.08 / 4.42 to 3.78 | 1.52 to 1.45 / 1.51 to 1.44 |

(Ranges over the four liquids; the NRTL runs of Aspen are at their flash temperature, the DWSIM ones at the bubble point of the same liquid, so the rows agree to the effect of temperature, not to the digit.) Reading: Aspen's ideal-liquid alpha reproduces the pure-component vapour pressures, which is how the published Antoine fits independently confirm that run was a correct ideal liquid. Both simulators' NRTL give a **higher** n-butanal/isobutanol volatility in the dilute end (2.6 to 2.8 at 385 to 397 K against 2.2 to 2.5 ideal) and agree with each other within about 0.2 (Aspen 2.64 at 397 K, DWSIM 2.63 at 396 K, 125 kPa): n-butanal is a polar solute in an associating alcohol, activity coefficients above 1 are expected (ASSUMED expectation: no measured n-butanal/butanol VLE was found for this study). Aspen's volatility of the pair is not lower than DWSIM's. The ideal liquid is therefore the **less favourable bound** and NRTL (two simulators, Aspen's pairs from its VLE databank) the trusted basis.

RADFRAC C-201 (Aspen, feed S22, bottoms 186.52 kmol/h, 110/125 kPa(a); keys: n-butanal in the bottoms 2e-05, isobutanol in the distillate 0.02; `process/aspen/volatility-study/c201-scan-*.inp`):

| basis | stages / feed | reflux | n-butanal in bottoms | isobutanol in distillate | reboiler kW | keys |
|---|---|---|---|---|---|---|
| NRTL | 36 / 10 | 15 (design) | 2.8e-06 | 0.0182 | 1 360 | met |
| NRTL | 36 / 10 | 10 | 1.2e-05 | 0.0189 | 1 278 | met |
| NRTL | 36 / 10 | 8 | 2.5e-05 | 0.0200 | 1 245 | n-butanal missed |
| NRTL | 36 / 10 | 5 | 1.2e-04 | 0.0281 | 1 196 | missed |
| NRTL | 30 / 8 | 10 | 4.5e-05 | 0.0190 | 1 278 | n-butanal missed |
| ideal | 36 / 10 | 15 | 3.8e-04 | 0.0434 | 1 308 | missed (the D-012 finding) |
| ideal | 36 / 10 | 30 | 1.9e-05 | 0.0173 | 1 549 | just met |
| ideal | 36 / 10 | 40 | 3.8e-06 | 0.0163 | 1 713 | met |
| ideal | 50 / 14 | 20 | 2.7e-05 | 0.0212 | 1 384 | missed |
| ideal | 50 / 14 | 30 | 1.9e-06 | 0.0190 | 1 548 | met |

**Decision (classified property data, ADR 0113, settled with the trusted basis): C-201 stays 36 stages, feed stage 10, reflux 15, bottoms 186.52 kmol/h.** On NRTL the column needs a reflux of about 9 to 10 at 36 stages (the design is 1.5 times that, n-butanal six times inside its limit, isobutanol 9 % inside, which the bottoms flow fixes, D-012), and 36 stages are needed (30 miss at 10). On the ideal liquid it would need reflux 30 to 40 at 36 stages or 50 stages at 30: not designed to, because two simulators with fitted pairs agree and the pure-component vapour pressures bound the pair from below; an ideal-liquid C-201 would cost a reboiler of 1.7 MW (+26 %). No flowsheet, balance, equipment or LCA value changes (the plant values are DWSIM's); the sizing duties of D-012 (Aspen's, the larger) hold. Open for a person: measured VLE of n-butanal/n-butanol would confirm the activity coefficients (L-9); and DWSIM's S32 temperature above.

## D-015 Alcohol column sizing and heavy ends temperature (2026-12-27, #1946)

Use the rigorous NRTL designs for equipment sizing. The equipment list takes
reboiler and condenser loads from the Aspen column of
[the cross-check](process/simulation-run.aspen-plus.md), rounded to kW.
The flowsheet and its energy balance retain the DWSIM run.

- C-201 retains 36 stages, feed stage 10 and reflux 15. Both simulators meet
  the keys with NRTL. The reflux is about 1.5 times the upper end of the
  9 to 10 required in D-014. Measured n-butanal/butanol VLE remains a
  limitation (L-9) acceptable at concept stage.
- C-202 uses the 2026-12-20 RADFRAC design in D-013 with 120 stages, feed
  stage 84 and reflux 36. The shortcut design at 27.2 misses both keys.
  At the selected stage count and feed location, 33 misses and 34 meets.
- C-203 retains 34 stages, feed stage 19 and reflux 1.5 (D-012). Both
  simulators meet the split and Aspen gives the higher heat loads.

Both models use n-hexyl acetate for the heavies (D-014). Use **450 K** for
S32 at 120 kPa(a). Aspen gives 450.8 K and DWSIM calculates a bubble point
of 449.7 K at the stream composition. Its reported 422.96 K is inconsistent
with that bubble point and remains only as a simulation result.

The decision on #1946 attributes the systematic minimum reflux discrepancy
to the DWSIM shortcut method (ChemE-as-Code/core#585). The rigorous split
checks settle the column choices independently of those shortcut minima.

## Limitations

- **L-1** The oxo loop is sensitive. The CO partial pressure in the reactor feed (about 15
  mol%, 278 kPa) is above the patent's preferred 35 psia and below its upper limit; a lower CO
  ratio makes the propagate loop infeasible with the assumed purges.
- **L-2** Per-pass conversion, n/iso ratio, purges (1.5 % and 3 %), heavies (1 mol%) and the
  99 % hydrogenation conversion are ASSUMED; the patents give examples, not plant values.
- **L-3** The aldehyde lights (1 % yield) are burnt instead of recycled to the reactor.
- **L-4** No water is modelled: no decanter, no hydrogenation water, no acid by-products.
- **L-5** E-201 and V-201 (evaporator and condenser) and the reactor heat are not integrated.
- **L-6** The C-203 specification is tuned to DWSIM's solver (sum of the outlet fractions).
- **L-7** n-Hexyl acetate stands in for the heavies in both simulators (D-014); the purity of
  n-butanol with the real heavies is not known.
- **L-8** The propylene benchmark is 3.6 % below the derived range; the hydrogen has none.
- **L-9** No measured n-butanal/butanol VLE was used for C-201 (D-014). Concept only: no P&IDs, layout, HAZOP, TEA, datasheets.

## Core features used and limits

Design specifications and tear streams of `cheme process propagate` (core ADRs 0060, 0070);
`cheme process simulate` with DWSIM shortcut columns; the balance-script contract of ADR 0027;
`cheme assess lca --write`; `cheme process build`. Not used: dynamic simulation, kinetics.
