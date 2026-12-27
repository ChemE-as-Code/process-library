# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Concept stage, unreviewed (issue ChemE-as-Code/process-library#1908). All facts and numbers are
in our own words with the source named; estimates are marked ASSUMED.

## Sources

| id | source | locator | access | used for |
|---|---|---|---|---|
| SRC-1 | Tan M., Ibarra-Gonzalez P., Nikolic I., Ramirez Ramirez A. (2024): Representative model of the Port of Rotterdam input data, 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (CC BY 4.0; paper doi:10.1007/s43615-024-00410-5); tracker #1887 | node P8 (acetone from isopropanol): its summary of inputs, outputs and utilities | open, CC BY 4.0 (`NOTICE.md`) | capacity, product grade, the per-kg cross-check of feed, steam and power (D-002, D-010); its firing and flue gas as a comparison only (D-007) |
| SRC-2 | US 4,472,593 A (Shell Oil, 1984), conversion of isopropanol to acetone | description and examples (copper and brass catalysts, 200 to 500 degC, selectivities; test conditions: 85/15 wt isopropanol/water feed, hydrogen co-fed, about 80 psi) | Google Patents | catalyst family, temperature window, the 99.4 wt% selectivity of its brass catalyst at 70 wt% conversion and 400 degC, the Table I range of its Cu-Zn-Cr catalysts, propylene as the by-product (D-004, D-005) |
| SRC-3 | US 2,586,694 A (Standard Oil Development, 1952), vapour-phase dehydrogenation of isopropanol over zinc oxide | description (pressure near 1 to 2 atm, mesityl oxide as the main condensation by-product over zinc oxide) | Google Patents | low reactor pressure, heavies named as an open item, the selectivity caveat for zinc oxide (D-004, D-005) |
| SRC-4 | Tohaneanu M.C., Plesu V., Iancu P., Bumbac G., Ruiz A.E.B., Bonet Ruiz J. (2014): Simulation and process integration of clean acetone plant, Chem. Eng. Trans. 39, 469-474, doi:10.3303/CET1439079 | sections 2 to 6 | open access (AIDIC) | reactor 598 to 623 K at 235 kPa, single-pass conversion 90 % as usual, flash at 288 K, water absorber, direct column sequence with the azeotrope recycled and the bottoms water returned to the absorber, cumene route as the main route (D-001, D-005, D-006, D-008, D-010) |
| SRC-5 | library processes `isopropanol-1` (feed, its product grade) and `acetone-1` (cumene route) | their process.yaml, flowsheet.yaml, lca dataset | this repository | feed grade, consumer and market context (D-003, D-010) |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | methods queried: formation enthalpies ATCT_G (Active Thermochemical Tables); standard entropies CRC (CRC Handbook of Chemistry and Physics) and YAWS for propylene (Yaws' handbook); ideal-gas heat capacities fitted to thermo's TRCIG (TRC tables: isopropanol, acetone, propylene, methane) and HEOS_FIT (hydrogen, water, nitrogen, oxygen, CO2); heat of vaporisation DIPPR_PERRY_8E for isopropanol (Perry's Chemical Engineers' Handbook, 8th ed., drawing on DIPPR 801) and HEOS_FIT for acetone and water; vapour pressures WAGNER_MCGARRY (isopropanol), HEOS_FIT (acetone) and IAPWS_PSAT (water); modified UNIFAC (Dortmund) groups and DOUFIP2016 interaction parameters; IAPWS steam. Values per component in `process/materials.yaml`; the rest called at run time by `scripts/balance.py` | open-source packages queried 2026-12; single values, facts only, not open data (library ADR 0037); the underlying works (ATcT, CRC Handbook, Yaws, TRC, Perry's 8th ed. / DIPPR 801, the Wagner/McGarry correlations, the UNIFAC Dortmund publications) were not read here | heats of reaction, equilibrium conversion, all duties and temperatures of `scripts/balance.py` (D-004 to D-009) |

Not used: Ullmann's, Kirk-Othmer and other licensed encyclopedias or databases; no ecoinvent or
other licensed LCI values.

## D-001 Route: gas-phase dehydrogenation of isopropanol over a solid catalyst (2026-12-17)
Decision: (CH3)2CHOH -> (CH3)2CO + H2 in the vapour phase over a copper- or zinc-based catalyst
in fired tubes, the hydrogen recovered as a co-product. Process id `acetone-ipa-1`, next to
`acetone-1` (cumene/phenol co-product route).
Reason: issue #1908 asks for this route; it is the second industrial route after cumene
peroxidation (SRC-4 names the cumene route as the main one worldwide), it makes acetone without
phenol and gives hydrogen, and node P8 of SRC-1 is an open plant-level reference for it.
Rejected: liquid-phase dehydrogenation (lower temperature, slurry catalyst; no open plant data
found); oxidative dehydrogenation with air (exothermic, but the hydrogen is lost as water).
Assumptions: the catalyst is not chosen (copper/brass or zinc oxide, SRC-2/SRC-3); its life,
regeneration and fill are not modelled (O-1).

## D-002 Capacity and product grade (2026-12-17)
Decision: 50 kt/a of acetone, 6250 kg/h in 8000 h/a (ASSUMED operating time); product 99.6 wt%
acetone with 0.36 wt% water and 0.04 wt% isopropanol, cooled to 308 K for storage (ASSUMED).
Reason: SRC-1 node P8 makes 50.23 kt/a of a 99.54 wt% product and SRC-4 simulates a 50,000 t/a
plant, so the size matches both open references. The grade follows from C-201's split (D-008),
set to reproduce P8's product.
Rejected: a larger world-scale size (no open data to anchor it).
Assumptions: no commercial specification was read; 8000 h is a usual figure, not sourced.

## D-003 Feed: dry isopropanol from isopropanol-1 (2026-12-17)
Decision: the fresh feed is the 99.96 wt% isopropanol of `isopropanol-1` (cyclohexane trace left
out), 6487 kg/h, pumped from storage at 313 K; mixed with the azeotrope recycled from C-202,
vaporised in E-102 with LP steam, heated to 573 K in the feed/effluent exchanger E-101 (50 K
below the reactor outlet, ASSUMED) and to 598 K in the convection coil E-103.
Reason: the library has a dry-IPA supplier, so the LCA link is a real dataset; the water of the
recycled azeotrope (about 5.6 mol% in the reactor feed) is carried anyway.
Rejected: the azeotropic feed (0.65 mol fraction IPA) that SRC-4 uses and the 87 wt% IPA/water
feed of P8 (SRC-1, a deviation): both need a supplier of the azeotrope the library does not
have; the extra water would add vaporiser and column duty.
Assumptions: `isopropanol-1`'s grade is taken as is; another agent is changing its flowsheet,
which is not touched here.

## D-004 Reactions, conversion and selectivity (2026-12-17)
Decision: conversion specifications keyed on isopropanol: 90 % converted per pass, 99.4 % of it
to acetone (DH, 0.8946) and 0.6 % to propylene and water (DHY, 0.0054); the selectivity is
ASSUMED at this conversion (see below). Heats of reaction from
ATcT formation enthalpies (SRC-6) on the ideal-gas basis at 298.15 K: DH +56.73 kJ/mol
(SRC-4 gives 56 MJ/kmol, agreement), DHY +51.35 kJ/mol.
Reason: 90 % is the single-pass conversion SRC-4 names as usual (their own model reaches 80 %);
the equilibrium at 623 K and 235 kPa(a), computed in `scripts/balance.py` from the same formation
data, allows 96 %, so 90 % is feasible. 99.4 % is the selectivity SRC-2 reports for a conventional
brass catalyst, measured at only 70 wt% conversion, 400 degC and LHSV 4.4, with an 85/15 wt
isopropanol/water feed, hydrogen co-fed and about 80 psi, and given on a weight basis; the
flowsheet uses it as a molar split of the isopropanol converted. Propylene is the by-product
SRC-2 names.
Rejected: a kinetic model (the LHHW rate of SRC-4 cites a 1970 thesis we did not read).
Assumptions: SRC-2's 99.4 % carries over to 90 % conversion, 325 to 350 degC, a dry feed
without hydrogen co-feed and the unchosen catalyst (ASSUMED). Selectivity usually falls as the
conversion rises: SRC-2's own Cu-Zn-Cr examples (Table I) give 93.3 to 99.1 wt% at 88 to 97 wt%
conversion (for example 99.1 wt% at 90.1 % and 420 degC, 96.8 wt% at 91.7 % and 400 degC), so
99.4 % is the optimistic end: at 99.1 wt% the isopropanol use would be about 0.3 % higher, at
96.8 wt% about 3 % and at 93.3 wt% about 6 %. Over zinc
oxide SRC-3 names mesityl oxide as the main by-product, so 99.4 % is more optimistic still if
zinc oxide were chosen. Mesityl oxide, diacetone alcohol and other condensation products are not
modelled (O-2).

## D-005 Reactor and its heat (2026-12-17)
Decision: R-101 is a multitubular fixed-bed reactor in the radiant section of the fired heater
H-101: inlet 598 K, outlet 623 K, 260 to 235 kPa(a). The endothermic duty Q4 = 1894.5 kW is
calculated by `scripts/balance.py` from the stream enthalpies (ideal gas, formation enthalpies
included) and compared by core's conversion-step duty on the same data.
Reason: the 598/623 K temperatures and the 235 kPa(a) outlet from SRC-4, inside the 250 to 450
degC window of SRC-2 and near the low pressure SRC-3 favours; the 260 kPa(a) inlet is the outlet
plus the ASSUMED bed drop. The heat supply is the library's own choice: direct firing (catalyst
tubes in the radiant section) replaces the heating oil of SRC-4 (fewer loops; P8 also burns
natural gas).
Rejected: a hot-oil loop (one more fluid and heater, no change to the fuel balance).
Assumptions: pressure drops (ASSUMED: 25 kPa over the bed, 10 to 30 kPa per exchanger).

## D-006 Recovery: chilling, flash, water absorber, hydrogen as delivered (2026-12-17)
Decision: the effluent gives 800 kW back in E-101, is cooled to 313 K with cooling water (E-104)
and to 288 K with chilled water (E-105) and flashed in V-101 at 205 kPa(a); the gas is washed in
T-101 with 1.2 mol of lean water per mol of gas (ASSUMED), 10 theoretical stages (ASSUMED) and a
chilled-water intercooler holding 291 K (ASSUMED; adiabatic, the water would warm to 312 K).
V-101's split is an equilibrium flash (modified UNIFAC, SRC-6); T-101's is a Kremser estimate
leaving 0.3 % of the acetone in the gas. The hydrogen co-product, 262 kg/h at 98.5 mol% H2 (with
propylene and water vapour), goes to a site hydrogen header at 200 kPa(a) without compression.
Reason: SRC-4 flashes at 288 K and absorbs with water; chilled water is needed to reach 288 K.
Rejected: compressing the hydrogen (P8 delivers about 15 bar, a deviation): the user and its
pressure are unknown, so no compressor is guessed; PSA purification likewise.
Assumptions: hydrogen and propylene insoluble in the liquids; the hydrogen user (O-4).

## D-007 Fired heater H-101 (2026-12-17)
Decision: natural gas, taken as methane, burnt with dry air at 3 mol% O2 in the wet flue gas
(about 18 % excess air, 2.37 mol O2 per mol of methane, ASSUMED, a usual heater level); no air
preheat; casing loss 1.5 % of the fired heat (ASSUMED). The radiant section supplies Q4 (the
flue gas leaves it at about 704 K, above the 623 K reactor outlet), the convection coil E-103 the
feed superheat (123 kW, feed 573 to 598 K). E-103 is the coldest flue-gas sink, so the stack is
its feed inlet plus a 30 K approach: 603 K (ASSUMED approach; `scripts/balance.py` sets it). The
fuel (173 kg/h, 2407 kW LHV, heater efficiency 83.8 % on LHV) follows from the heater's energy
balance, the loss Q5 is core's residual (36 kW).
Reason: a closed energy balance on the fuel with open data only, with a stack temperature the
modelled coils can reach.
Rejected: P8's stack at 453 K (SRC-1, stream WS-FG1): P8 reaches it by raising MP and HP steam
from its flue gas, which this design does not model; without such a coil the flue gas cannot be
cooled below the feed entering E-103. P8's firing (about 11 MW with large excess air, 12.3 wt%
O2 in its flue gas, and MP/HP steam export, SRC-1) is a deviation for the same reason; our
heater fires about 4.6 times less. A steam-raising or air-preheat coil would recover about 190
kW and save about 8 % of the fuel (O-7).
Assumptions: NOx, CO and fugitive emissions not estimated (excluded in `lca/lca.yaml`).

## D-008 Purification: two columns, interchanger, purge (2026-12-17)
Decision: direct sequence as in SRC-4. C-201 (110/130 kPa(a)) takes acetone overhead: 99.9 % of
the acetone, 0.32 % of the isopropanol and 0.85 % of the water (ASSUMED split to reproduce P8's
product grade). C-202 (110/130 kPa(a)) takes the isopropanol/water azeotrope overhead (all the
acetone left, 99.5 % of the isopropanol, 4.7 % of the water; ASSUMED, about 85 wt% IPA against an
87.6 wt% azeotrope by modified UNIFAC) back to the reactor. Reboiler and condenser duties come
from `scripts/balance.py` at 1.3 times the minimum reflux (ASSUMED factor; pinch-based minimum
with modified UNIFAC: C-201 Rmin 4.01, reflux 5.22; C-202 Rmin 0.47, reflux 0.61). C-202's
bottoms heats C-201's feed in E-202 (10 K approach, ASSUMED), is cooled in E-203 (inlet at least
5 K above the cooling-water return, ASSUMED), 5 % is purged as wastewater (ASSUMED) and 95 %
returns with demineralised make-up as lean water, chilled to 288 K in E-204.
Reason: SRC-4's sequence; the purge keeps heavies and salts out of the absorber loop.
Rejected: a rigorous column model (no DWSIM run at this stage, L-1).
Assumptions: the splits and the reflux factor; C-201 takes 5.7 MW of steam, 72 % of the plant's.

## D-009 Utilities and drivers (2026-12-17)
Decision: LP steam 450 kPa(a) (421 K saturation, IAPWS); cooling water 298/308 K; chilled water
279/285 K; electric pumps P-101, P-201, P-202 and the reflux pumps at 0.65 efficiency (ASSUMED,
all levels ASSUMED). Per kg of acetone: 1.261 kWh LP steam, 0.0277 kg natural gas (0.385 kWh LHV), 1.172 kWh to cooling water, 0.076 kWh to chilled water, 0.0007 kWh electricity.
Reason: usual site utility levels; the reboilers at 364 and 380 K need no more than LP steam.
Assumptions: the chilled-water plant and the cooling tower are outside the battery limit (their
power is in the utilities' own datasets); no heat integration beyond E-101 and E-202.

## D-010 LCA, co-product allocation and market (2026-12-17)
Decision: cradle-to-gate, 1 kg of acetone; the hydrogen co-product is a second output, allocated
by energy content (LHV, `docs/system-model.md`: physical relation preferred over mass when the
outputs are fuels and chemicals of very different energy): acetone 28.45 MJ/kg (liquid,
computed from SRC-6), hydrogen grade 104.0 MJ/kg (gas, computed from its composition), which
gives acetone about 86.7 % and hydrogen 13.3 % of the burdens (mass would give hydrogen 4.0 %,
recorded as a comparison). The curated entry is in `lci/mappings.yaml`. The feed links to
`isopropanol-1`'s dataset; the outputs link to no supply (ADR 0042). In `markets/acetone.yaml`
this route is a second supplier with an ASSUMED 5 % share against 95 % for `acetone-1`, because
SRC-4 names the cumene route as the main one; no production statistic by route was found.
Cross-check with P8 (SRC-1) in `benchmarks/oxygenates.yaml`: isopropanol 1.0375 vs 1.0308 kg/kg
(P8's higher selectivity), LP steam 1.261 vs 1.767 kWh/kg of gross LP steam use (dry feed; P8 splits steam levels;
1.520 net of the LP steam P8 raises itself),
electricity 0.0007 vs 0.0456 kWh/kg (no hydrogen compressor, no own refrigeration here).
Assumptions: the 5 % share (O-5); allocation by LHV is a choice, mass is shown alongside.

## Deviations from the Rotterdam node P8 (SRC-1)

Same: capacity (50 kt/a), product grade (99.5 to 99.6 wt%), natural gas as fuel. Different:
dry isopropanol instead of 87 wt% aqueous feed (D-003); hydrogen not compressed (D-006); no
MP/HP steam export, stack at 603 K instead of 453 K and about 4.6 times less fuel
(D-007); chilled water instead of an R134a refrigeration duty (D-006, D-009); per-kg results
above (D-010).

## ASSUMED values (summary)

Operating time 8000 h; feed temperature and grade; feed/effluent approach 50 K; pressure drops;
selectivity carried over to 90 % conversion, the conditions and the catalyst; flash and absorber temperatures (sourced 288 K),
absorber water ratio, stages and intercooler; hydrogen delivery pressure; 3 mol% O2, casing loss
1.5 %, no air preheat, 30 K stack approach over E-103's inlet, methane as fuel; C-201 and C-202 splits; reflux factor 1.3; E-202 and
E-203 approaches; purge 5 %; utility levels; pump efficiency; market share 5 %. Heat demand
resting on ASSUMED splits and the reflux factor: the two reboilers, 6.1 MW of the 10.3 MW of steam and fired heat (about 60 %); vaporiser, reactor and superheat duties are calculated from
SRC-6 data with sourced conditions.

## Open items

- O-1 Catalyst not chosen; life, regeneration, fill and its LCI (cut off) open.
- O-2 Heavies (mesityl oxide, diacetone alcohol) and their purge not modelled.
- O-3 No rigorous column or absorber model (DWSIM): splits and reflux are ASSUMED.
- O-4 Hydrogen user, pressure and purity requirement unknown; no compressor or PSA.
- O-5 Market share of the route ASSUMED (5 %); a sourced statistic would replace it.
- O-6 The acetone consumers bisphenol-a-1, isophorone-1, methyl-methacrylate-1,
  carbon-tetrabromide-1 and cyanocobalamin-1 pin `acetone-1` (`dataset:` in their
  lca/mappings.yaml) and were not edited. In the default build (no location) they keep
  acetone-1. In an install for a region their pins yield to `market:acetone:GLO` (ADR 0059
  decision 5; GLO ends every region chain), so about 5 % of their acetone then comes from this
  route at the ASSUMED share (O-5). None of the pins is marked `regional: {fixed: ...}`; a
  consumer that needs the cumene plant's acetone (for example an integrated phenol/acetone
  supply) would need that, with a reason from its own sources.
- O-7 No flue-gas heat recovery below E-103 (no steam raising, no air preheat): the stack stays
  at 603 K (D-007). A coil would save about 8 % of the fuel; if it raised steam, the steam would
  be a third co-product to allocate.

## Limits

- L-1 Component-split separators; energy balance by a script on open property packages, not a
  rigorous simulation.
- L-2 Ideal-gas reactor and heater enthalpies; liquid enthalpies without excess enthalpy.
- L-3 No emissions estimate beyond combustion CO2 and the stoichiometric flue gas.
