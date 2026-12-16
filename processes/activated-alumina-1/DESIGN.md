# Design decisions

Activated alumina balls by flash dehydration of Bayer hydroxide, candidate issue
ChemE-as-Code/process-library#1433. Status: concept level, unreviewed, built from one article
that gives no flows, capacities or conversions for this route (built 2026-12-10, cheme-as-code
1.14.0; brought to the library conventions and cross-checked against a patent 2026-12-16, 1.17.0). One entry per decision: what was decided, why, what was rejected,
what it assumes. The numbers live in `process/*.yaml`; this file keeps the reasons. Facts are
restated in our own words; no table, figure or passage is copied.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, "Aluminum Oxide", DOI 10.1002/14356007.a01_557.pub2 | Sec. 6.2 and 6.2.1 pp. 51-53, Table 11 p. 52, Fig. 26-27; Sec. 1.5 pp. 5-6; Sec. 3.1.7 pp. 25-26 | thermal dehydration of the hydroxides in 520-1070 K; Bayer hydroxide as the chief source; soda below 0.07 wt% for some grades; powders by heating at 200-350 m2/g and 3-12 wt% loss on ignition; rapid dehydration in hot gas (1050-1300 K, seconds) to nearly amorphous rho-alumina, fine grinding, pan agglomeration with water, rehydration to bayerite that hardens the balls, reactivation at 675-775 K, balls 5-20 mm and 320-380 m2/g; gel product activated to about 6 wt% loss on ignition; stationary calciner about 3.1 GJ/t as a full-calcination anchor |
| SRC-2 | Rhone-Poulenc Chimie, US 5,210,063 (granted 1993), open patent | key passages checked against the patent text (quoted sentences for every figure listed here); not read in full; supporting context only, no value of the flowsheet is taken from it, all remain ASSUMED (D-004, D-007) | cross-check of the route: Bayer hydrate (hydrargillite) dehydrated in a hot gas stream at about 400-1200 C for a fraction of a second to a few seconds; spheres of 1-10 mm formed by pelleting, extrusion or rotary pelletising; maturing at 80-120 C (about 100 C preferred) for 1-24 h, often with injected water vapour, which rehydrates the alumina to at least 5 % boehmite; thermal activation at about 100-500 C (rotary furnace 2-12 h, or drying then calcining at 250-500 C); loss on ignition about 2-6 %; BET surface 250-400 m2/g |


Differences of the patent from this concept, kept visible: the patent matures at 353-393 K and
names boehmite (with bayerite) as the rehydration product, this concept cures at 330 K and
writes the product as Al(OH)3 (gibbsite and bayerite share the formula; boehmite AlO(OH) is not
carried, so its water balance is approximate); the patent states a rehydration rate of the
alumina of at least 30 % after maturing (its examples show 19-28 % of bayerite plus boehmite in
the matured spheres), this concept assumes an extent of 0.60 (D-004); the patent activates up to 773 K, in line with the
725 K of D-007. The patent's loss on ignition (2-6 %) contains the 6 wt% chosen in D-004 (at its upper end).

Not used: Table 11 (scrambled in the text copy: its columns are not reliably assigned), the
powder heating range of 575-1825 K (the article prints it so, rechecked against the passage
2026-12-16; the 575-1473 K printed next to it is the temperature range of the loss-on-ignition
determination, not of the heating; the upper heating limit is far above the 675-775 K of ball
reactivation and is not used), kinetic or phase facts that the article states only as derived or uncertain.

## Key sensitivity: the cure extent decides the largest duty
The rehydration extent of the cure (0.60, ASSUMED, D-004) is the most consequential assumption of
this entry. US 5,210,063 states a rehydration rate of at least 30 %. At the same loss on ignition
of 6 wt% the hydroxide feed is unchanged (3594 kg/h), but the activator steam is 696 kg/h at an
extent of 0.60 and 398 kg/h at 0.30, and the dryer's free water 312 against 611 kg/h. The
activator's reaction heat falls from about 0.67 to 0.38 MW, so the 1100 kW fired duty of the
rotary activator (ACT), the entry's largest and the one that sizes it, is plausibly up to about
0.3 MW too high. Read that duty as an upper value with a band of roughly 0.8 to 1.1 MW, not as a
result; the unit is sizing-critical and should be re-derived once the cure extent is measured.

## D-001 Route and boundary
Decision: base case is the rapid (flash) dehydration route to ball-shaped activated alumina:
flash calciner and cyclone, powder cooler, mill, pan agglomerator, cure (rehydration), dryer,
rotary activator. Why: of the four activated-alumina routes in the article it is the only one
with a named sequence, temperatures and an explicit rehydration chemistry (rho-alumina plus water
gives bayerite), which a balance can follow; the article calls its balls superior to the granular
product. Boundary: dried Bayer hydroxide and water in; activated balls, vent steam out; fired
heat, electricity and cooling air as utilities. Other routes, noted only: granules from Bayer
plant crust (roll compaction or crushing, then activation, the oldest commercial form, now
less used); gel precipitation (aluminium sulfate or alum with ammonia, or sodium aluminate with
acid or CO2, then wash, dry, mill, ball-form, activate at 675-875 K); Ziegler-process boehmite
(extruded, activated at 775-875 K); direct powder activation in rotary, tunnel or fluidised-bed
calciners.

## D-002 Capacity (ASSUMED)
Decision: 20 kt/a at 8000 h/a (2500 kg/h). The article gives no capacity for activated alumina.
A smaller plant than a 50 kt/a commodity default was chosen because it is a specialty
adsorbent; the value is chosen, not sourced.

## D-003 Feed (ASSUMED, partly sourced)
Decision: dried Bayer aluminium hydroxide with 0.07 wt% Na2O on the feed (an upper limit of the article for some grades, used as the value; the soda
limit for some grades; the typical Bayer hydroxide of 99.5 percent purity has other impurities that
are not carried), the rest Al(OH)3, at 298.15 K. The hydroxide is a boundary feed; alumina-1 of
this library makes it as the precipitated, washed hydrate before its calciner. The soda is an inert
passenger that ends in the product (about 0.1 wt%).

## D-004 Dehydration, rehydration and loss on ignition (ASSUMED)
Decision: the transition aluminas keep hydroxyl, so their loss on ignition is carried as residual
Al(OH)3 and the two phases are lumped as two components. Flash calciner conversion of Al(OH)3:
0.80 (assumed; the article says only that the product is nearly amorphous and partly dehydrated).
Cure: 0.60 of the alumina formed rehydrates to Al(OH)3 (assumed; the article says only that
rehydration crystallises bayerite and hardens the balls). Activator conversion 0.8227: chosen so
that the product has a loss on ignition of 6 wt% (the article gives about 6 percent for gel
product activated at 675-875 K and 3-12 wt% for powders; 6 is a mid choice). Gibbsite and bayerite
share one component (same formula); amorphous rho, chi and gamma are one component Al2O3. The
heats of reaction (186 MJ per kmol extent, about 62 MJ per kmol of water driven off) are textbook
order-of-magnitude values, ASSUMED, not from the article or from a property package.

Why 330 K and 0.60 are kept, and what they decide. The cure temperature of 330 K is a placeholder
with no source: the patent's 353-393 K is the better-supported value. The mass balance does not
depend on it (the cure is a conversion at a set extent); only the sensible heat does, about 0.04
MW for 3.5 t/h of wet balls raised by 40 K, and the cure carries no duty here, so the duty list
(D-008) is short by that order. The extent 0.60 is twice the patent's lower bound of 30 % and
is not supported by its examples; it is kept because it is the draft's balance that closes and the
article gives no number. It is the main assumption behind the activator duty: with the same loss
on ignition of 6 wt% the hydroxide feed does not change (3594 kg/h), but an extent of 0.30 needs an
activator conversion of 0.726 instead of 0.8227, the activator steam falls from 696 to 398 kg/h
(its reaction heat from about 0.67 to 0.38 MW at 62 MJ per kmol of water) and the dryer removes
611 instead of 312 kg/h of free water. The 1100 kW of the activator (D-008) is therefore likely
too high by up to about 0.3 MW if the patent's lower rate applies; a measured cure extent would
settle it (I-02).

## D-005 Forming (ASSUMED)
Decision: 0.35 kg of water per kg of powder to the pan agglomerator. It exceeds the 0.23 kg of
water the cure consumes (597 kg/h), so about 0.12 kg per kg of powder (312 kg/h) stays as free water that
the dryer removes. The article gives no water ratio; the agglomerator is modelled as a mixer
(its class `Mixing` is the one cheme propagates), the rehydration happens in the cure step.

## D-006 Balance and calculation
Mass, component and element balances close on every block and step. The outlets of the flash
calciner, cure and activator (conversion reactors) and of the agglomerator are calculated by
cheme process propagate; the feed rate (3594 kg/h) follows from the product rate through the
assumed conversions by `scripts/alumina_balance.py` (run with `cheme run`; it follows the
balance-output contract of ADR 0027, so `scripts/check_balance_scripts.py` re-runs it and
compares it with the flowsheet streams that cite it, as ASSUMED values). Overall: 4503.9 kg/h in
(hydroxide 3594.3, water 909.6), out 2500 product, 995.4 steam of the flash calciner, 312.3 dryer
vapour, 696.1 activator steam.

## D-007 Temperatures and pressures (ASSUMED)
Atmospheric pressure throughout. Flash calciner outlet 650 K (the article gives the hot gas
temperature, 1050-1300 K, not the solids outlet), cooler to 330 K, cure and balls at 330 K,
dryer at 400 K, activator and its product at 725 K (inside the article's 675-775 K reactivation
range). The cooling of the hot product after the activator is outside the boundary.

## D-008 Duties (ASSUMED)
Fired heat: flash calciner 1415 kW, dryer 330 kW, activator 1100 kW (together about 4.1 GJ per t
of product). Estimated as reaction heat at 62 MJ per kmol of water driven off plus sensible heat of
solids (1.1 kJ/kg/K) and steam (1.9 kJ/kg/K) and latent heat of the free water, no heat losses.
The flash calciner figure gives about 2.7 GJ per t of alumina formed, consistent with the
article's 3.1 GJ/t for a full calcination in a modern stationary calciner (Sec. 3.1.7; an anchor,
not the same duty). The powder cooler (254 kW) rejects heat to air; the mill (15 kWh/t, 40 kW) and
agglomerator (15 kW) are guesses. The exothermic cure is not given a duty. The flue gas of the
fuel is not carried: the hot gas of the flash calciner is represented as a heat duty (I-03).

## D-009 Separations (ASSUMED)
The cyclones recover all solids and pass all steam; the dryer removes all free water and no
hydrate water; no dust to the vent, no fines recycle. The real vents need dust removal (outside
the boundary).

## D-010 Simulator: not simulated in DWSIM (2026-12-16)
Decision: stays on `cheme process propagate` (conversion reactors with the assumed extents of
D-004); no `simulation.yaml`, no DWSIM run. Why: every unit is a solids operation (flash
calciner with cyclone, mill, pan agglomerator, cure, dryer, rotary activator); the components are
solids (Al(OH)3, Al2O3, Na2O) with no vapour pressure, and the extents of dehydration and
rehydration are set by the phase transformation (rho-alumina, bayerite, boehmite), which a
Gibbs or conversion reactor in DWSIM does not know; the only fluid is steam leaving with the
solids, a pure-water vent whose duty the balance already fixes. DWSIM has no solids property
data for transition aluminas, no agglomerator and no calcination kinetics. A run would repeat the
assumed conversions of D-004 and the assumed duties of D-008. What would change this: a
reaction model for the Al(OH)3 / alumina phases with measured conversion versus temperature and
residence time (I-02), and a heat-balance of the flash calciner gas (I-03).

## ASSUMED values (short list, with reasons)
1. Capacity 20 kt/a and 8000 h/a (D-002).
2. Feed purity: only Na2O 0.07 wt% as impurity (D-003).
3. Flash calciner conversion 0.80 (D-004).
4. Cure rehydration extent 0.60 (D-004).
5. Product loss on ignition 6 wt%, hence activator conversion 0.8227 (D-004).
6. Binder water 0.35 kg/kg powder (D-005).
7. Heats of reaction 186 MJ/kmol extent (D-004).
8. Stream temperatures: 650, 330, 400, 725 K (D-007).
9. Atmospheric pressure (D-007).
10. Fired-heat duties 1415, 330, 1100 kW (D-008).
11. Cooler duty 254 kW (D-008).
12. Mill 40 kW and agglomerator 15 kW (D-008).
13. Perfect cyclone and dryer separations (D-009).
14. Utility levels of the cooling air (D-008).

## Open items needing sources beyond the article
- I-00 No LCI (`lca.source: none`, deliberately): the duties are assumed (see the key sensitivity above) and the fired-heat fuel has no registry slug, so a footprint would look like a result and be none. An LCI needs a measured or sourced energy balance, a fuel entry, and Atlas links for the hydroxide (alumina-1 before calcination), electricity and cooling air.
- I-01 Axens and BASF literature or patents for throughput, yields, energy and the ball-forming
  and cure conditions (a modelling gap of the route).
- I-02 The extents of dehydration and rehydration from phase data (rho-alumina and bayerite
  contents), instead of the assumed conversions.
- I-03 Hot-gas flow, fuel and flue gas of the flash calciner, and heat recovery.
- I-04 The article's Table 11 and the powder heating range (575-1825 K in our copy) need the
  printed original.
- I-05 materials.yaml has no ideal-gas or critical data (the `props` extra of `cheme` was not
  installed; `cheme chemistry thermo` could not run), so energy balances are not evaluable.
- I-06 The registry has `aluminium-hydroxide` (listed as the feed in process.yaml); fuel (fired
  heat) and cooling air have no registry slug and are not listed. coverage.yaml and the issue-form
  process dropdowns are not changed by this entry.
