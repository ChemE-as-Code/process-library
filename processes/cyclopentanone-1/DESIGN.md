# Cyclopentanone from adipic acid

## D-01 — Route and design basis

Issue #1491 fills the five-carbon ketone gap under #306 and #174. In the supplied issue
index #1058 covers ketones broadly and #941 and #576 concern the six-carbon family.
Neither cyclohexanone-1 nor the adiponitrile-1 boundary supplies cyclopentanone.
The dominant cyclopentene route needs a C5 source, hydration or acetate conversion and
alcohol dehydrogenation. Direct N₂O oxidation needs dense-phase equipment and an oxidant
supply. Neither is included. The melt route reuses the dry acid supply without a C5 plant.
Ester cyclisation and nitrile by-product hydrolysis would require distinct feeds.

All design choices and property estimates below are **ASSUMED** unless attributed.
Generic continuous site, 8,000 h/y, 10 kmol/h acid for transparent scaling. Treat
adipic-acid-1 crystals as pure at 298 K, neglecting the upstream 0.13% impurity.
M101 melts them at 443 K. R101 is an agitated atmospheric melt with continuous vapour
withdrawal at 563 K, near the middle of the laboratory interval in [1]. The candidate
promoter is barium hydroxide. Active salt, inventory, retention, life, makeup and disposal
are unresolved gaps outside the balance. No catalyst supply is credited.

C6H10O4 → C5H8O + CO2 + H2O. Formula masses use rounded atomic weights (C 12.011,
H 1.008, O 15.999, with rounding to maintain closure). A single pass converts 90%
with unit selectivity as a screening case. There is no recycle. The residual 10% leaves
as heavy acid equivalent for treatment. Side products and kinetics including residence
time are unknown. At full conversion and recovery divide 146.142, 44.009 and 18.015
by 84.118 for the acid, fossil CO₂ and reaction water per kg ketone respectively.
S5 emits the CO₂ to air, with complete condensable capture as an optimistic limit.
The inventory counts one kg of S12 including residual water. It omits construction,
transport, startup, leaks, adsorbent replacement and downstream use. Review hot acid
corrosion, barium carryover, flammable vapour containment and vent treatment before
selecting materials or specifying equipment.

## D-02 — Water removal and product

E101 cools to 303 K. V101 sends 95% of water and 2% of ketone to wastewater.
Regenerable adsorption in D101 removes 80% of remaining water as condensate.
C101 rejects 90% of feed water in wet heads with equal mass ketone. This represents
an ASSUMED 50 wt% water azeotrope limit at 101.325 kPa. The cooled bottoms contain
740.46 kg/h ketone and 0.162 kg/h water, above the 99.9 wt% binary target.
Annual liquid output is about 5.93 kt. Trace organic and metal specifications are open.

At 1–5% decanter ketone loss the product ketone changes from 748.0 to 717.7 kg/h.
If only 90% of water decants, dryer and column water loads double and final moisture
rises to about 439 ppm. At 30–70 wt% water overhead the base water cut costs
3.40–0.63 kg/h ketone, using water cut times (1-w)/w. Route these heads and the heavy purge to incineration (30% and 45% carbon proxies) for
solvent treatment. Generic wastewater proxies may understate the burden.

The [separation check](scripts/check_reflux.py) also combines the ASSUMED splits.
At 90% water removal in V101, 5% ketone loss and 30 wt% water in the heads,
S12 contains 712.40 kg/h ketone and 455 ppm water by mass. At 95%, 1% and
70 wt% respectively it contains 748.87 kg/h ketone and 216 ppm water.
The base case gives 740.46 kg/h and 219 ppm. All three meet the binary target
if the dryer and column maintain their fractional water cuts. These cases test
material accounting only. They do not establish equilibrium or dryer capacity.

DWSIM was absent from PATH. The shortcut in scripts/check_reflux.py uses a saturated
liquid feed pinch after preheating, constant molar overflow and a total condenser.
For feed water mole fraction x and equilibrium vapour y, Rmin = (xD-y)/(y-x).
At local water volatility ratios 100, 150 and 200 it gives Rmin 0.644, 0.368 and
0.231 respectively, below R = 2.0. These intentionally broad trial values describe
only the dilute feed pinch. A separate azeotropic pinch could invalidate the split.
Next obtain measured tie lines and isobaric VLE, fit NRTL and rerun a rigorous
heterogeneous column and decanter before fixing stage count or recovery.

## D-03 — Preliminary heat budget

Electric resistance heating at 623 K exceeds the reactor temperature by 60 K.
M101 uses 188 kW for 1,461.42 kg/h times (1.6 kJ/kg/K × 145 K + 230 kJ/kg fusion).
R101 allows 600 kW for liquid heating (1.8 kJ/kg/K × 120 K on all acid, 88 kW)
and 9 kmol/h times 205 MJ/kmol (100 reaction, 35 ketone and 41 water vaporisation,
29 vapour sensible allowance, 512.5 kW rounded). These are trial enthalpies.
A ±50 MJ/kmol change in reaction heat changes input by ±125 kW.
E101 rejects about 340 kW from 190 kW latent plus cooling the vapour mixture
by 260 K at about 1.58 kJ/kg/K. D101 budgets 10 kW for regeneration and auxiliaries.
C101 allows 110 kW including roughly 41 kW feed heating (2 kJ/kg/K over 100 K),
about 4 kW vaporisation (three times heads at 1.4 MJ/kg) and contingency for
boilup, losses and drives. Cooling provision matches both downstream inputs.
These allowances lack a rigorous enthalpy closure. Grid input is 1.226 kWh/kg,
cooling 0.621 kWh/kg at 298.15 K supply. No direct fuel or steam is imported.

## Evidence and limits

1. Brewster, VanderWerf and McEwen, [Unitized Experiments in Organic Chemistry](https://www.sciencemadness.org/library/books/unitized_experiments_in_ochem.pdf#page=78),
   Van Nostrand, experiment 19, printed pp. 67–68. Public scan read 2026-12-24,
   edition unconfirmed. The laboratory procedure supports 285–295 °C, the promoter
   and phase separation. It asks for yield measurement and supplies no continuous yield.
2. [US4895985A](https://patents.google.com/patent/US4895985A/en), p. 2, fluid-bed
   discussion and example excerpt reviewed 2026-12-24. Gas-phase operation
   confirmed in the online Description and fluidised-bed example on 2026-12-26. Different phase and catalyst
   contact preclude transplanting the yield. Neither source benchmarks industrial
   power or acid use for this train.
3. [Ketones, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a15_077.pub2),
   pub2, §4.1 pp. 13–15. Issue author's discovery pointer only, not reread.
   Route prevalence follows the issue. No design inputs taken from this chapter.

References are for factual attribution only. No rights to redistribute source content
are presumed. The next deliverable is a reviewed separation and energy balance.
