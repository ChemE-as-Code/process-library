# Toluene disproportionation

## D-001 Scope and sources

A stand-alone toluene unit can take the reformate coproduct of btx-1.
Co-feeding C9 aromatics would change the benzene yield, hydrogen demand
and heavy purge. There is no co-feed assay or matched reactor run in
the evidence used here. The design therefore covers plain disproportionation
with some secondary methyl transfer. Pygas treatment and extraction are
upstream. Xylene isomerisation and para-xylene recovery are downstream.

- [US 3,281,483 A](https://patents.google.com/patent/US3281483A/en),
  relevant description, equilibrium discussion and operating ranges read.
  It supports hydrogen mordenite, hydrogen co-feed, benzene and xylenes
  with minor heavier products, and the 400 °C equilibrium comparison below.
  Its broad claims do not specify this design case.
- Tan et al., [Rotterdam input data](https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545),
  CC BY 4.0. Issue #1906's description of A1 read for context only.
  The underlying workbook was not read. No node values were imported or
  assigned to this unit because A1 includes other aromatics processing.
- Library files read for feed grades (btx-1 process manifest and
  pygas-hydrotreating-1 description of hydrogen-1 S17) and component
  identities, phase-change points and molar masses (the latter entry's
  materials file, chemicals 1.5.2). No pygas assay enters this model.

## D-002 Reactor and scale

All design choices and estimates below are **ASSUMED** unless attributed.
100 kmol/h fresh toluene gives a convenient percentage basis and fits
within btx-1's nominal output. Model its 99.88 wt% cut as pure. At
8000 h/a the train delivers about 73.23 kt/a of combined products.
The assumed accounting life is 25 years.

Use a vapour bed at 400 °C and 25 bar absolute inlet. The adiabatic
temperature change is neglected for the nearly thermoneutral methyl
transfer approximation. Hydrogen at 2 mol/mol reactor toluene provides
a protective atmosphere. Both this ratio and the 25 bar absolute inlet
pressure (about 348 psig) fall within the broad ranges of US3281483A
but below its preferred ranges of 5–25 mol/mol and 500–1000 psig.

The cold separator recycles 99% of both gas
species, internal to the heating, bed and cooling section. Thus 500 kmol/h
H2 circulates including 5 kmol/h make-up. PSA gas at 99.9 mol% from
hydrogen-1 supplies exactly the purge including nitrogen. No net chemical
hydrogen uptake is assumed. Cracking, saturation and coke formation could
materially increase make-up.

For 40% single-pass conversion, total toluene is 100/0.40 = 250 kmol/h.
S3 returns 0.60 × 250 = 150 kmol/h, closing the mixer. Of converted
toluene, 98.5% follows 2 T → B + X and 1.5% follows the net secondary
path 3 T → 2 B + trimethylbenzene. The small heavy yield gives C104
a bottoms stream. The combined equation conserves 700 kmol C atoms
and 800 kmol H atoms per hour before adding spectator gas. Molecular
weight rounding leaves 0.0503 kg/h excess output. The script checks
each step and the overall boundary to 0.1 kg/h.

US3281483A's equilibrium calculation at 400 °C leaves 43.7% toluene,
so 40% conversion is below the approximate 56.3% limit for the
aromatics-only system. Normalising its xylene fractions by their sum
gives 24.1% para, 51.4% meta and 24.5% ortho. The assumed 24/52/24
split differs by less than one percentage point for each isomer.
This comparison neglects fugacity corrections and the minor C9 pathway.

## D-003 Separation assumptions

The model uses 313.15 K cooled liquids and 110 kPa absolute fractionation.
The pump raises the charge to 2650 kPa, allowing heater and bed losses
before the 2200 kPa cold separator. S14 combines net gas and liquid
before letdown. C101 strips noncondensables to fuel. Its overhead
cannot be treated as a total condenser in the minimum reflux screen.
A nominal 250 kW stripping allowance is provisional pending a gas
solubility calculation and vent-loss estimate.

- C102 reflux ratio 10 for the dilute benzene cut, screened minimum 2.18.
- C103 reflux ratio 3 for toluene recovery, screened minimum 1.06.
- C104 reflux ratio 3 for mixed xylenes, screened minimum 0.90.

The margins allow for volatility uncertainty. The ideal Raoult screen
uses subcooled feeds. Sharp component splits give 100 wt% model benzene
and 100 wt% summed xylenes. These are limiting purities. Check finite
stages, cross-contamination, ethylbenzene buildup and required recycle
bleed before specifying sale grades.

## D-004 Inventory and allocation

Joint reaction and recycle preclude subdivision with these data. Both
products are liquid chemicals delivered in similar states. Apply
docs/system-model.md §2 step 3 provisionally, assuming a price ratio
at most five because both are bulk BTX cuts. No comparable regional
price pair was sourced. Retest when dated prices are available.
Mass shares are 42.88% benzene and 57.12% xylenes. The C9 and gas
residues go to site energy recovery without credit (ADR 0054).
Verify that disposition before excluding them from saleable output.
Catalyst life, regeneration, fugitive emissions and flaring remain
unquantified. The study leaves background gaps visible. The Atlas
mapping adds feed suppliers and standard utility proxies.

The benzene/xylenes mass ratio is 0.751. Per kg of combined products
the unit takes 1.00656 kg toluene, 0.001117 kg PSA gas (0.001101 kg
H2), 1.36335 kWh steam heat, 0.22172 kWh absorbed fired heat and
0.01261 kWh electricity. It rejects 1.59768 kWh to cooling water.
At an illustrative 85% furnace efficiency the fuel input would be
0.26084 kWh/kg on a lower heating value basis.

## D-005 Plot reservation

The concept plot reserves two rows across a central rack with access
from the outer edges. Column envelopes include space for local auxiliaries.
Equipment dimensions are rounded space allowances only. The heater sits
at the west end to separate firing from the compressor and drum.
All distances and spacing targets are ASSUMED. Site constraints, actual
equipment dimensions, fire and explosion studies and the owner's spacing
requirements remain open. No safety clearance is established by this plot.

## D-006 Reboiler steam

The script estimates reboiler heat as distillate times (1 + reflux ratio)
times 31, 33 and 36 MJ/kmol for the three successive cuts. These are
rounded ASSUMED latent heats increasing with boiling point. MP steam
at 1.5 MPa condenses near 471 K above the screened hottest bottom
(446 K). The model omits net sensible heating of the column feeds,
effectively assuming heat exchange with hot products. Verify this
optimistic simplification with a temperature profile.

## D-007 Charge heat recovery

Recover 75% of charge heating against hot effluent as a screening
target. Use average heat capacities of 175 and 29 kJ/kmol/K for
toluene and gas, 33 MJ/kmol vaporisation and 360 K temperature rise.

## D-008 Utility calculation

Use D-006 and D-007 for steam and fired heat respectively.
Recycle work uses isothermal compression from 22 to 25 bar at 313 K
and 70% efficiency plus a lumped 50 kW pump allowance. Equal inlet
and outlet temperatures and negligible reaction heat make total
cooling approximately the sum of heat and work supplied. Cooling
water runs from 25 to 35 °C. Confirm exchanger approaches, pump heads
and catalyst pressure drop before relying on these duties.
