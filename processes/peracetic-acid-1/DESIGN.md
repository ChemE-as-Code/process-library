# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/flowsheet.yaml` and `scripts/balance.py`; this file keeps the reasons. Every
estimate is marked ASSUMED here and in the YAML; the list of them is near the end.

## D-001 Route and boundary: continuous dosing and ageing of one equilibrium grade (2026-12-24)
Decision: acetic acid and hydrogen peroxide react over about 1 wt% sulfuric acid to a solution near
its equilibrium, which is the product. The plant is **continuous**: four liquids dosed through a static
mixer, ageing in stirred, cooled, vented tanks in series, a cartridge filter and a stirred, cooled
product tank.
Reason: the equilibrium route is the one that gives the commercial disinfectant and bleaching
solutions, and it needs no separation. US 9,573,893 B2 describes the continuous mixing of the
reagents through a static mixer. A steady flow keeps the unreacted charge small.
Rejected: a batch of mixed and rested tanks, which works as well (39 h instead of 62 h at the same
approach, so less volume) but would need a recipe and more tank operations (ADR 0035, hence no
`process/recipe.yaml`). Distillation to a stronger, acid-free product: NOAA's CAMEO Chemicals
warns that peracids may explode during distillation, even under reduced pressure. Solvent
extraction and the oxidation of acetaldehyde: other products with other co-products. Formulated
disinfectants are issue #952.

## D-002 Grade, capacity and what counts as product (2026-12-24)
Decision: 5 kt/a of solution (625 kg/h, 8000 h/a) with 14.4 wt% peracetic acid as dispatched, the
grade sold as 15 %. The equilibrium content of 14.5 wt% is the analysis of US 9,573,893 B2 Example 8;
the plant dispatches at 99.1 % of it (D-005). The other contents follow from the recipe and the
stoichiometry. All of the solution is product: the acetic acid, the hydrogen peroxide and the catalyst
in it are not losses.
Reason: the example states the whole charge, the catalyst, the stabilisers and the analysis.

| wt% | leaving R-104 | dispatched (S14) | at equilibrium | patent analysis | design target, limits (ASSUMED) |
|---|---|---|---|---|---|
| peracetic acid | 14.07 | 14.36 | 14.50 | 14.5 | 14.3 to 15.75 |
| hydrogen peroxide | 21.88 | 21.75 | 21.70 | 21.4 | 21.34 to 22.66 |
| acetic acid | 17.27 | 17.04 | 16.93 | not stated | none |

**Design target.** The solution is dispatched with **at least 14.3 wt% peracetic acid**. The value is
ASSUMED: the maintainer set it for this concept (#1448). It is no supplier's guaranteed minimum and no
legal limit (A-11, I-09).
The other limits are those of a declared 15.0 wt% peracetic acid and 22.0 wt% hydrogen peroxide under the
standard certified limits of the US pesticide rules, 40 CFR 158.350(b)(2): 5 % of the nominal content at
1 to 20 wt%, 3 % above 20 wt%. The rule would allow 14.25 wt% peracetic acid, so the target is slightly
stricter. The rule is a real acceptance limit, but only for a product registered in the US with these
nominal contents and no limits of its own. This concept has no registration, market or customer, so
**applying it here is ASSUMED** too. The rule holds from production to the date of use.
The solution leaving R-104 misses the target by 0.23 wt%, the dispatched one meets it by 0.06 wt%.
The day in T-201 is therefore part of making the grade, not only storage. The margin is small: it is
less than the unresolved doubt about the equilibrium itself (D-004), and no analytical error is
taken off it. In the patent's storage test the same recipe still holds 14.5 wt% in week 26 and only
12.8 wt% in week 86, so the content falls below 14.3 wt% somewhere between.

**What the suppliers state.** These are descriptions of products, not limits this design may claim to meet:

| wt% | Lab Alley, "Specification" | Lab Alley, "Typical Result" | Evonik, PERACLEAN 15 | National Peroxide MSDS |
|---|---|---|---|---|
| peracetic acid | 15.0 | 14.3 to 15.8 | 14 to 16 | about 15 |
| hydrogen peroxide | 22.0 | 21.3 to 22.7 | 21 to 23.5 | about 23 |
| acetic acid | 16.0 | none given | not stated | about 17 |

Lab Alley's specification is a single value without a tolerance. Its range is headed typical result:
14.3 wt% is what the product usually shows, not a guaranteed minimum. That it equals the design target
does not make the target a supplier's limit. Evonik does not say whether its
range is typical or guaranteed. The dispatched solution lies within both ranges, which shows that it is
like the grade on sale, no more. It is below the 15.0 wt% nominal content, and so is its equilibrium: a
buyer who takes 15.0 wt% as a minimum needs a stronger charge.
The concentrations are inside the limits of the US transport entry for type F, UN 3109: at most 17 %
peracetic acid and 26 % hydrogen peroxide (49 CFR 173.225). Whether this formulation meets the entry
is for a classification test.
Rejected: a 5 % grade, whose sulfuric acid example (Example 10) needs 15 wt% catalyst.
Assumptions: capacity and operating time ASSUMED; no open plant capacity was read. The 14.3 wt%
design target and the other limits are ASSUMED.

## D-003 Feeds and dosing order (2026-12-24)
Decision: the example's charge, component by component, from the library's own grades: 50 wt%
hydrogen peroxide instead of 49.4 wt%, 98.5 wt% sulfuric acid instead of 98 wt%, and the dilution
water reduced to keep the total water the same. The water of the 50 wt% peroxide is in the
balance. Stabilisers: 1-hydroxyethane-1,1-diphosphonic acid (HEDP) and pyridine-2,6-dicarboxylic
(dipicolinic) acid at the example's amounts, dissolved in the dilution water.
The stabilised water meets the peroxide first, then the acetic acid, and the sulfuric acid last.
Reason: the reagents link to the library's producers kg for kg. The stabilisers bind the metal
ions that would decompose the peroxide, so they go in first (ASSUMED order). The patent prefers, for
charging a vessel, acetic acid first and the peroxide into it, to stay away from mixtures prone to
self-accelerating decomposition. In line all four streams meet within the mixer at the final ratio,
and the peroxide meets the acetic acid already diluted with the water; whether that is as safe during
start-up, stop and a failed dosing flow is for the HAZOP (I-01).
Assumptions: acetic acid counted as pure; stabilisers counted as pure solids, although HEDP is
usually sold as a solution (ASSUMED).

## D-004 Equilibrium: analysed composition against a published constant (2026-12-24)
Decision: the flowsheet takes the analysed 14.5 wt% as the equilibrium the tanks approach (D-005).
`scripts/balance.py` also calculates the equilibrium of the same charge and reports the difference.
The constant is K = [peracetic acid][water] / ([acetic acid][hydrogen peroxide]). The reaction
does not change the number of moles, so K is the same on moles, mole fractions and concentrations.
Dul'neva and Moskvin (2005, abstract) give 2.10 at 20 C, 1.46 at 40 C and 1.07 at 60 C and
-13.7 kJ/mol; their three constants give the same heat by van 't Hoff.

| 20 C | peracetic acid, wt% |
|---|---|
| analysed (patent) | 14.5 |
| calculated with K = 2.10 | 12.8 (12 % less) |

The analysed composition implies an apparent K of 2.70. The gap is not resolved: K is a concentration
quotient without activity coefficients, the abstract does not tie its constants to one sulfuric acid
content, and the patent says only "room temperature" for this example. A mix at a lower temperature
would hold more. A plant that reached only 12.8 wt% would miss the design target of 14.3 wt% (D-002) and need a stronger
charge (I-02).
Per kg of peracetic acid formed: 0.790 kg of acetic acid and 0.447 kg of hydrogen peroxide
consumed, 0.237 kg of water formed.

## D-005 Ageing temperature, time and volume (2026-12-24)
Decision: 20 C, four equal stirred tanks in series, 62 h in total, 34 m3 of liquid, about 9.9 m3 per
tank at 85 % fill. The last tank leaves at 97 % of the equilibrium peracetic acid.
Reason: the patent's Example 1 (the same peroxide and acetic acid contents, 1.0 wt% sulfuric acid,
20 C) reaches 88 % of equilibrium in 18 h, extrapolated from the first 8 h; the patent says that
method underestimates the time by a factor of about 1.3, which is applied. The approach is first
order, so k = 0.0906 1/h, and four stirred tanks need 61.9 h against 38.7 h in plug flow. At 20 C
nothing is extrapolated in temperature, and a warmer tank would give less peracetic acid (D-004) and
faster decomposition.
Decision, product tank: T-201 holds one day of product (13.1 m3 of liquid, 15.4 m3), stirred and
chilled at 20 C. It is fed and drawn continuously, so it counts as one more stirred tank in series and
brings the approach to 1 - 0.03 / (1 + k x 24 h) = 99.1 %. Plug flow would give 99.7 %.
Why the hold is needed: the design target of 14.3 wt% (D-002, ASSUMED) is 98.6 % of
the equilibrium. The ageing tanks stop at 97 %. At the design rate T-201 reaches the target with a hold of 13.0 h, so
it must not be drawn below about 54 % of its working volume. The full day is an ASSUMED round value
above that; it does not follow from a supplier's figure. Without T-201 the ageing tanks would have to
reach 98.6 % themselves: 84.7 h in four tanks instead of 61.9 h.

| | share of the equilibrium peracetic acid | formed there, kmol/h | reaction heat, kW |
|---|---|---|---|
| R-101 to R-104 | 97 % at the outlet | 1.156 | 4.40 |
| T-201 | 99.1 % at the outlet | 0.0245 | 0.093 |
| after dispatch | 100 % | 0.0113, not in the balance | 0.043, not in the balance |

Every stream carries the composition of its own point: S9 and S11 to S13 at 97 %, S14 to S16 at
99.1 %. Each step has its own conversions in the flowsheet. The rest forms in the customer's
container and releases 0.25 kJ per kg of solution there, or 0.08 K.
Rejected: more catalyst, which speeds up the reaction but stays in the product and corrodes steel.
Assumptions: four tanks, 97 %, one day of ideally mixed product and 85 % fill ASSUMED; the first-order
approach is taken to hold up to 99 %, beyond the patent's first 8 h (ASSUMED);
density 1148 kg/m3 from a supplier's sheet.

## D-006 Decomposition and the oxygen vents (2026-12-24)
Decision: 0.060 g of oxygen per kg of solution leaves through the vents: 27.1 g/h from the ageing tanks
and 10.5 g/h from the product tank.
Reason: in the patent's Table 2 the active oxygen of Example 8 falls from 13.2 wt% in week 1 to 12.2 wt% in
week 86, so in 85 weeks, at room temperature. The mean rate over the time in each vessel (62 h and 24 h) gives these amounts. It is written on
hydrogen peroxide (2 H2O2 -> 2 H2O + O2); a loss of peracetic acid gives the same net change once
the equilibrium has followed.
Assumptions: the loss is steady and all of it is oxygen gas (ASSUMED). Most of the loss was
measured late in the test, so the figure is probably high for a fresh product. The
acid vapour in the vents is left out (I-05). This rate is a loss of strength at room temperature; it says
nothing about stability at a higher temperature (D-009).

## D-007 No simulation; heat balance by script (2026-12-24)
Decision: no unit is simulated in DWSIM and no stream property is calculated. The table lists each unit.

| unit | why it is outside the DWSIM route | what stands in |
|---|---|---|
| T-101, X-101 | stabilisers and sulfuric acid in peroxide solution, no parameters | component balance, heat of dilution of the acid |
| R-101 to R-104, T-201 | reactive peroxide solution with an electrolyte, no property package (`cheme process methods`) | patent analysis, equilibrium check, rate, heat balance |
| P-201, F-201 | the same mixture | pass-through, pump formula |

Duties, with a hand check:

| part | script, kW | by hand |
|---|---|---|
| reaction in R-101 to R-104 | 4.40 | 87.9 kg/h / 76.05 = 1.156 kmol/h; x 13.7 MJ/kmol = 15.8 MJ/h |
| dilution of the sulfuric acid | 1.25 | 6.06 kg/h / 98.07 = 0.0618 kmol/h; x 72.9 MJ/kmol = 4.5 MJ/h |
| feeds from 25 to 20 C | 2.72 | 625 kg/h x 3.13 kJ/(kg K) x 5 K = 9.8 MJ/h |
| agitators | 1.69 | 33.7 m3 x 0.05 kW/m3 |
| dosing pumps | 0.20 | W1 |
| decomposition | 0.05 | 0.00169 kmol/h x 98 MJ/kmol = 0.17 MJ/h |
| **R-101 to R-104, Q1** | **10.3** | 37.1 MJ/h |
| reaction in T-201 | 0.093 | 0.0245 kmol/h x 13.7 MJ/kmol = 0.34 MJ/h |
| decomposition in T-201 | 0.018 | 0.00066 kmol/h x 98 MJ/kmol = 0.06 MJ/h |
| agitator of T-201 | 0.65 | 13.1 m3 x 0.05 kW/m3 |
| transfer pump | 0.15 | W3 |
| **T-201, Q2** | **0.92** | 3.3 MJ/h |

All shaft power ends as heat in the liquid: that of the dosing pumps goes to R-101, that of P-201 to
T-201 (S12 is 0.3 K warmer than S11).
The dilution heat is that of the first dissociation at infinite dilution, HSO4-(aq) from CODATA less
H2SO4(l) from `chemicals` 1.5.2.
Assumptions: round heat capacities by component, chilled water at 7/12 C and feeds at 25 C ASSUMED;
heats of mixing of acetic acid, peroxide and water and the heat gained from the surroundings left
out (I-08). Cooling water at 25 C could not hold 20 C.

## D-008 Pumps, agitators and filter (2026-12-24)
Decision: dosing pumps 400 kPa, transfer pump 300 kPa, both at 30 % efficiency; agitators at
0.05 kW per m3, the one in T-201 included. Together 2.7 kW, most of it agitation. One cartridge filter before the product tank.
Reason: small pumps are inefficient; gentle blending is enough for one liquid phase.
Assumptions: all ASSUMED. The filter cartridges and the fines they hold are not counted.

## D-009 Hazards: self-accelerating decomposition, contamination, venting, storage (2026-12-24)
Decision, as constraints for the next stage:
- **Thermal stability is not established.** No calorimetry or self-accelerating decomposition
  temperature (SADT) of this formulation in these vessels was found. An SADT belongs to one formulation in
  one package. The published ones are listed for orientation and **nothing here is based on them**:
  the patent's 50 C is for a 15.2 wt% grade made with methanesulfonic acid, not sulfuric acid, in an
  uninsulated 17.5 m3 steel tank (Example 6); National Peroxide's 55 C or more is for its own 15 %
  product, the package not named. No safe temperature, margin or vessel size follows from them for
  this plant. It needs its own test before the basic stage (I-03).
- **Temperature.** Ageing and storage at 20 C, the temperature of the patent's rate measurements: an
  operating choice, not a limit shown to be safe. One supplier asks for a shaded, ventilated
  store away from heat (Lab Alley).
- **Loss of cooling.** The heat of mixing and of the reaction to equilibrium alone would warm the
  feeds from 25 C by 10.6 K. This is a heat balance, not a stability criterion: it leaves out the
  decomposition, which speeds up with temperature, the agitators and the surroundings. Whether a loss
  of cooling can lead to a runaway is **open** (I-03), and until it is answered the
  design has to treat it as credible.
- **Inventory.** 34 m3 ageing and 13 m3 of product. The vessel sizes follow from the ageing time and one day of
  product (D-005), not from a safety limit.
- **Severity.** If all active oxygen were lost, the solution would release about 0.8 MJ/kg, a rise of
  about 260 K at constant heat capacity, and 100 L of oxygen per kg. Vianello et al. (2016) measured
  1.7 to 1.9 MJ/kg on a charge of acetic acid and 35 wt% peroxide, with an onset of 108 to 117 C at
  2 K/min in a small cell; another mixture and method, so neither the heat nor the onset is a
  design value here.
- **Contamination.** Metals, metal salts, alkali, reducing agents and organic matter start the
  decomposition (National Peroxide MSDS, Lab Alley sheet). Demineralised water, chelating
  stabilisers, passivated and dedicated equipment, the filter, and no return of drawn product.
- **Venting.** The producer asks for vented containers and forbids confining the product between
  closed valves. Every vessel is open to a vent, and every line that can be blocked in needs
  relief. US rules ask IBCs to vent during transport and, if of metal, to have an emergency relief for a
  self-accelerating decomposition or a one-hour fire. The emergency vents are **not sized** (I-01).
- **Dosing.** The patent warns of charging sequences that pass through mixtures prone to
  self-accelerating decomposition; a lost water or acetic acid flow could make one here. The four
  flows need ratio control with a trip (I-01).
- **People and surroundings.** Corrosive, oxidising vapour and liquid; toxic to aquatic life. Bunds,
  water for dilution and separation from combustible material.

## D-010 LCI (2026-12-24)
Decision: gate-to-gate per kg of solution; divide by 0.1436 for one kg of peracetic acid contained.
Hydrogen peroxide links to hydrogen-peroxide-1 by mass of the 50 wt% solution, acetic acid to
acetic-acid-1, sulfuric acid to sulfuric-acid-1, water to the shared entry. HEDP and dipicolinic
acid have no library producer and no background entry: they are gaps (0.92 g per kg together), not
guessed. One product, so no allocation.

| per kg of | solution | peracetic acid contained |
|---|---|---|
| hydrogen peroxide 50 wt%, kg | 0.5636 | 3.924 |
| acetic acid, kg | 0.2838 | 1.976 |
| sulfuric acid 98.5 wt%, kg | 0.00985 | 0.0686 |
| demineralised water, kg | 0.1418 | 0.988 |
| HEDP, g | 0.800 | 5.57 |
| dipicolinic acid, g | 0.120 | 0.835 |
| electricity, kWh | 0.00431 | 0.0300 |
| heat to chilled water, kWh | 0.0179 | 0.1249 |

Per kg of peracetic acid contained, all of the solution's burden falls on the peracetic acid, although
the hydrogen peroxide beside it also disinfects and bleaches.
No market is added: no library process consumes peracetic acid yet. A consumer that counts it
without water must link this product with a `content` (ADR 0043).

## Assumed values (ASSUMED), with the decision that holds each

| # | value | decision |
|---|---|---|
| A-01 | capacity 5 kt/a, 8000 h/a | D-002 |
| A-02 | the analysis of one patent example stands for the equilibrium of the plant's product | D-002, D-004 |
| A-03 | acetic acid and stabilisers pure; dosing order | D-003 |
| A-04 | feeds at 25 C, delivery pressures | D-003 |
| A-05 | four tanks, 97 % approach, 85 % fill, one day of ideally mixed product, first-order approach up to 99 % | D-005 |
| A-06 | steady decomposition, all as oxygen gas | D-006 |
| A-07 | component heat capacities; no heat of mixing beyond the sulfuric acid's | D-007 |
| A-08 | chilled water 7/12 C | D-007 |
| A-09 | pump pressures and efficiency, agitator power | D-008 |
| A-10 | 25 a service life | D-010 |
| A-11 | design target of at least 14.3 wt% peracetic acid at dispatch, set by the maintainer; the other limits, 15.75 wt% peracetic acid and 21.34 to 22.66 wt% hydrogen peroxide, from the rule of 40 CFR 158.350 applied to nominal 15.0 and 22.0 wt% | D-002, D-005 |

## Open items

- I-01 Emergency vent size, dosing trips and a HAZOP, from calorimetry of this very composition.
- I-02 The 12 % gap between the analysed grade and the published constant: read the full paper of
  Dul'neva and Moskvin, or measure the equilibrium at 20 C with 1 wt% sulfuric acid.
- I-03 Thermal stability of this formulation: calorimetry and an SADT for the vessels R-101 to R-104 and
  T-201, and from them the temperature limits, the largest vessel and the time to act after a loss of
  cooling.
- I-04 Material of construction: the patent finds steel corroding in diluted sulfuric acid grades.
- I-05 Acetic acid, peracetic acid and peroxide vapour in the vents.
- I-06 Rinse and passivation liquors, filter cartridges, off-specification product.
- I-07 A producer for HEDP and dipicolinic acid.
- I-08 Heats of mixing and heat gain of the tanks; a hot-weather case.
- I-09 The acceptance limits and shelf life of the real market and customer, in place of the assumed target.
