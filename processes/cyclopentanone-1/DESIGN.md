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

[US2623072A, separator 63](https://patents.google.com/patent/US2623072A/en)
reports 13.8 vol% water in the organic layer and 29.6 vol% ketone in the aqueous
layer. Assuming additive volumes and densities of 1.00 and 0.954 kg/L for water
and ketone gives approximately 14.4 and 28.6 wt% respectively. The temperature
is unclear. Applying this tie line at the E101 outlet temperature of 303 K is provisional.

S5 is modelled as pure CO2. Extrapolating the [NIST Antoine fit](https://webbook.nist.gov/cgi/cbook.cgi?ID=C120923&Mask=4#Thermo-Phase)
from its 298.79 K upper limit to 303 K gives a pure ketone vapour pressure
of 100 × 10^(1.08305 − 376.418/(303 − 168.499)) ≈ 1.93 kPa.
At unit ketone activity, neglecting water vapour, saturated CO2 could carry
9 × 1.93/(101.325 − 1.93) × 84.12 ≈ 15 kg/h ketone (2% of production).
Check actual activity and vent recovery before revising the liquid balance.

The lever rule gives S7 = (162.135 − 0.144 × 919.197)/(0.714 − 0.144)
= 52.23 kg/h, including 14.94 kg/h ketone and 23.0% of the incoming water.
S8 carries 124.84 kg/h water. D101 adsorbs 80% with no ketone loss and
returns 99.87 kg/h as wastewater condensate. Verify bed capacity and cycling.
Segregate solvent-rich S7 for treatment. Generic wastewater proxies may understate
its burden. Route wet heads and heavy purge to incineration (30% and 45% carbon proxies).

At 101.325 kPa the azeotrope is ASSUMED to contain 50 wt% water.
Rejecting 90% of S10 water overhead leaves 3,458 ppm in S12, above the
1,000 ppm binary limit. C101 must remove roughly 97.2% or more, so specify
98% as a design target pending VLE validation. S11 then takes 24.47 kg/h
each of water and ketone. S12 delivers 717.66 kg/h ketone and 0.499 kg/h
water (695 ppm), or 718.15 kg/h liquid and 5.75 kt/y. Trace specifications remain open.

The [separation check](scripts/check_reflux.py) pairs S8 water and S7 ketone
mass percentages of (12, 25), (14.4, 28.6) and (17, 32) with 30, 50 and
70 wt% water in the heads at both column cuts. Ketone loss equals overhead
water times (1−w)/w for heads water fraction w. At the patent tie line and
98% removal, product ketone ranges from 685.03 to 731.64 kg/h. The 90%
cases fail. Fractional cuts are imposed without checking off-design capacity.

DWSIM was absent from PATH. The shortcut in scripts/check_reflux.py uses a saturated
liquid feed pinch after preheating, constant molar overflow and a total condenser.
For feed water mole fraction x and equilibrium vapour y, Rmin = (xD-y)/(y-x).
Trial local relative volatilities of 10, 20 and 30 give minimum reflux ratios
of 0.447, 0.104 and 0 (negative bounds clipped), below R = 2. These span
the transition where feed vapour reaches the assumed heads composition.
They test only the feed pinch. A separate azeotropic pinch could invalidate the split.
Next obtain measured tie lines and isobaric VLE, fit NRTL and rerun a rigorous
heterogeneous column and decanter before fixing stage count or recovery.

## D-03 — Preliminary heat budget

Electric resistance heating at 623 K exceeds the reactor temperature by 60 K.
M101 uses 188 kW for 1,461.42 kg/h times (1.6 kJ/kg/K × 145 K + 230 kJ/kg fusion).
R101 allows 600 kW for liquid heating (1.8 kJ/kg/K × 120 K on all acid, 88 kW)
and 9 kmol/h times 205 MJ/kmol (100 reaction, 35 ketone and 41 water vaporisation,
29 vapour sensible allowance, 512.5 kW rounded). These are trial enthalpies.
Open item — reconcile the assumed 100 MJ/kmol reaction heat with the
roughly 45–50 MJ/kmol formation-enthalpy estimate. Match reference phases
and correct to 563 K without counting fusion or vaporisation twice.
A ±50 MJ/kmol change in reaction heat changes input by ±125 kW.
E101 rejects about 340 kW from 190 kW latent plus cooling the vapour mixture
by 260 K at about 1.58 kJ/kg/K. D101 allows 160 kW for
99.87 kg/h desorbed water at an assumed 5.76 MJ/kg including 2.3 MJ/kg
vaporisation and 3.46 MJ/kg for binding, bed heating and losses.
C101 allows 130 kW including 43 kW feed heating (2 kJ/kg/K over 100 K),
57 kW vaporisation (three times heads at 1.4 MJ/kg) and 30 kW margin
for losses and drives. Cooling provision matches both downstream inputs.
Without rigorous enthalpy closure, budget 1,078 kW electricity (1.501 kWh/kg)
and 630 kW cooling (0.877 kWh/kg) at 298.15 K supply. No direct fuel or steam is imported.

## Evidence and limits

1. Brewster, VanderWerf and McEwen, [Unitized Experiments in Organic Chemistry](https://www.sciencemadness.org/library/books/unitized_experiments_in_ochem.pdf#page=78),
   Van Nostrand, experiment 19, printed pp. 67–68. Public scan read 2026-12-24,
   edition unconfirmed. The laboratory procedure supports 285–295 °C, the promoter
   and phase separation. It asks for yield measurement and supplies no continuous yield.
2. [US4895985A](https://patents.google.com/patent/US4895985A/en), p. 2, fluid-bed
   discussion and example excerpt reviewed 2026-12-24. Gas-phase operation
   confirmed in the online Description and fluidised-bed example on 2026-12-26. Examples 1–3 give gas-phase
   yields of 87.3%, 88.4% and 88.1%. Different phase and catalyst
   contact preclude transplanting the yield. Neither source benchmarks industrial
   power or acid use for this train.
3. [Ketones, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a15_077.pub2),
   pub2, §4.1 pp. 13–15. Issue author's discovery pointer only, not reread.
   Route prevalence follows the issue. No design inputs taken from this chapter.

References are for factual attribution only. No rights to redistribute source content
are presumed. The next deliverable is a reviewed separation and energy balance.
