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
- **L-7** n-Hexyl acetate stands in for the heavies; the purity of n-butanol with the real
  heavies is not known.
- **L-8** The propylene benchmark is 3.6 % below the derived range; the hydrogen has none.
- **L-9** Concept only: no P&IDs, layout, HAZOP, TEA, datasheets.

## Core features used and limits

Design specifications and tear streams of `cheme process propagate` (core ADRs 0060, 0070);
`cheme process simulate` with DWSIM shortcut columns; the balance-script contract of ADR 0027;
`cheme assess lca --write`; `cheme process build`. Not used: dynamic simulation, kinetics.
