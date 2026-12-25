# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values
are in `process/flowsheet.yaml` (design case) and `scripts/balance.py`; this file keeps the
reasons. Every value marked ASSUMED is an engineering choice of this concept study.

Library issue ChemE-as-Code/process-library#1531.

## Sources and read status

All read on 2026-12-25.

| Id | Source | Read | Used for |
|---|---|---|---|
| SRC-1 | European Commission (2007), LVIC-S BREF, section 2.3.6.2, p. 64 to 67 (read as the Internet Archive's copy of the EIPPCB PDF; the EIPPCB site returned no PDF) | those pages | route, plant sizes, soda ash and CO2 per t, vented CO2, use of the purge |
| SRC-2 | EP 0 005 981 A1 (Google Patents text) | full text, not its tables or drawings | liquor and solution compositions, 75 and 85 °C, 8 psig, pure CO2, uptake rate, ranges of the saturated liquor |
| SRC-3 | US 3,870,784 A (Google Patents text, machine-read, some numbers lost) | full text, not the drawings | Example III as an independent check: soda ash and CO2 per kg, cake moisture, product analysis; dryer conditions; ammonia-plant CO2 as a supply |
| SRC-4 | US 1,865,832 A (Google Patents text) | full text | 46 to 76 °C for coarse crystals; needs sodium sulfate and chloride in the liquor, so not the basis here |
| SRC-5 | "Thermal decomposition of solid sodium bicarbonate", J. Chem. Soc., Faraday Trans. 1, 1986, 82, 3709, doi:10.1039/f19868203709 | abstract only, as quoted by a web search | first-order rate in nitrogen below 390 K |
| SRC-6 | Commission Regulation (EU) No 231/2012, E 500(ii) | that entry | assay and loss on drying of the food grade |
| SRC-7 | `chemicals` 1.5.2 (CRC tables) and `thermo` 0.6.1 | - | formation enthalpies, entropies, heat capacities |
| SRC-8 | CODATA Key Values for Thermodynamics, codata.info, table of key values | the entries of Na+, HCO3- and CO3-- | enthalpies of the dissolved ions |
| - | Ullmann's Encyclopedia, Sodium Carbonates, doi:10.1002/14356007.a24_299 | named by the issue as a pointer | not read here, no number of it is used |

## D-001 Route and boundary (2026-12-25)

**Decision.** Dissolve soda ash in recycled mother liquor, filter the solution, carbonate it with
concentrated carbon dioxide under cooling, centrifuge and wash the crystals, dry them with warm air
and size them. The boundary runs from delivered soda ash and uncompressed CO2 gas to the sized
product at the screen, unpacked.

**Reason.** SRC-1 names a solution made from soda ash as one of the two common ways. Going through a
clear solution removes insolubles before anything crystallises.

**Alternatives.**

| Route | Why not here |
|---|---|
| Crude Solvay bicarbonate, decomposed in solution by steam | the second way of SRC-1; tied to a soda ash plant; out of scope of this entry |
| Trona or nahcolite | other feeds and purification; out of scope |
| Lime kiln gas (about 40 % CO2) | usual beside a soda ash plant (SRC-1), but loses about half the CO2 and needs a column; the issue asks for concentrated CO2 |
| Dry carbonation of solid soda ash | light product, no purification |

**Overlap.** `soda-ash-1` holds crude bicarbonate as an intermediate only. The Tier-0 activity
`sodium-bicarbonate-soda-ash-carbon-dioxide` stays as it is.

## D-002 Capacity and product (2026-12-25)

**Decision.** 50 kt/a (6.25 t/h in 8000 h, both ASSUMED). SRC-1 lists EU plants of 5 to 125 kt/a, two
of them with 50.

**Product.** 99.7 wt% NaHCO3, 0.20 % Na2CO3, 0.02 % NaCl, 0.1 % water. The assay is 99.8 % on the dry
basis against at least 99 % for E 500(ii), and the loss on drying limit is 0.25 % (SRC-6). SRC-3
reports 99.8 % NaHCO3 and 0.1 % Na2CO3. This covers assay and water only. Heavy metals, pH, ammonia,
particle size and the pharmaceutical, feed and flue-gas grades are not designed (I-04).

## D-003 Feeds (2026-12-25)

- **Soda ash:** the light ash of `soda-ash-1`, 99.5 wt% Na2CO3 and 0.5 wt% NaCl. That entry states no
  insolubles, so the filter F-101 removes none in the balance.
- **CO2:** the regenerator gas that `ammonia-1` vents: 97.9 wt% CO2, 2.1 % water; its other gases are
  in the ppm range and left out. SRC-3 names ammonia-plant gas as a suitable supply, but with 0.5 to
  1.5 % hydrogen; such a gas needs a larger vent (`safety/hazards.md`). A pressure of 110 kPa(a) at
  the battery limit is ASSUMED.
- **Not chosen:** the calciner gas of `soda-ash-1`, which that plant uses itself; captured CO2 of
  `carbon-capture-1`, delivered at 15.3 MPa; fermentation CO2, a possible biogenic variant (I-05).

## D-004 Carbonation and crystal yield (2026-12-25)

**Decision.** The conditions of the example of SRC-2: a solution of 12 wt% Na2CO3 at 85 °C goes to a
stirred crystalliser at 75 °C and 8 psig (157 kPa(a)), where the crystals stand in a saturated
liquor of 8 parts Na2CO3, 12 parts NaHCO3 and 80 parts water.

**Yield.** The crystals follow from that solubility: 6.7 wt% of the slurry, against 8 parts of solids
in the example. Per pass, a third of the carbonate reacts. The liquor goes round 13.8 times per kg
of product.

**Checks.**
- SRC-2 also states ranges of the saturated liquor at 60 and 80 °C. Interpolated to 75 °C and 8 % Na2CO3
  they give 12.6 % NaHCO3, 5 % above the 12 % used.
- Extrapolated to 85 °C and 12 % Na2CO3 they give 11.9 %. The solution holds 11.3 %, so it is just
  unsaturated: 85 °C is needed, and a cooler tank would lose bicarbonate on the filter.

**CO2 uptake.** 95 % of the CO2 fed, ASSUMED. SRC-2 claims nearly all with pure gas. The CO2 taken up
is 0.267 kg per kg product (SRC-3, Example III: 0.270). The other 5 % leaves with water vapour at
75 °C in the vent. With kiln gas SRC-1 counts 0.55 kg CO2 used and 0.13 to 0.29 kg vented.

**Size.** The example's uptake, 1.06 kmol CO2 per m3 and hour, gives 36 m3 of slurry and 27 min
(example: 30 min). A scale-up from 0.7 m3 at constant uptake is ASSUMED.

**Doubt about the example.** Its numbers do not close: 71 kg/h of soda ash would give 113 kg/h, the
yield is called 90 %, and the cake holds about 85 kg/h. Only its compositions, temperatures,
pressure and gas rate are used. Its bulk density (377 kg/m3) is low, so coarse, dense crystals are
not claimed.

**Rejected.** SRC-3's spray absorber at 57 °C on 8 to 10 % CO2: made for dilute gas. A lower
crystalliser temperature raises the yield per pass but gives finer crystals (SRC-2, SRC-4).

## D-005 Chloride purge, wash and recycle (2026-12-25)

**Decision.** The liquor is held at 2 wt% NaCl (ASSUMED) by purging 1.12 % of the filtrate,
0.157 kg per kg product.

**Reason.** All other liquor returns, so the chloride of the ash leaves only with the purge and the
product. The limit is a trade-off: 1 % would double the purge, 4 % would halve it.

**Result.** The purge takes 3.7 % of the carbonate sodium. Soda ash use is 0.658 kg/kg. Per kg, that
is 0.631 for the stoichiometry of pure bicarbonate, 0.024 lost in the purge and 0.003 for the
ash's own chloride. SRC-1 says about 0.7, SRC-3's Example III gives 0.68.

**Convergence.** The recycle is a tear solved with four component balances and the 12 % solution as
the fifth equation. The residual, and the change on one more round of the loop, are below
1e-6 kg/h. Na, C, Cl, H, O and total mass close over the plant; the script tests this on each run.

**Cake.** 4 wt% moisture (SRC-3: 3.1 %), 0.10 kg wash water per kg of crystals and 80 % of the liquor's
salts removed, all ASSUMED. The bicarbonate the wash dissolves is ignored.

**Destination.** Wastewater treatment. Beside a soda ash plant the purge would go to the brine
purification (SRC-1); this plant stands beside an ammonia plant.

**Limits.** The salting out by 2 % NaCl is ignored: the salt replaces water in the liquor of SRC-2.
Other ash impurities (sulfate, iron, calcium) are not tracked.

## D-006 Drying below the decomposition range (2026-12-25)

**Decision.** Air at 130 °C in cocurrent flow, crystals leaving at 60 °C, air at 65 °C (ASSUMED). SRC-3
blows 232 °C cocurrent and allows the product 70 °C.

**Why 60 °C.**
- *Rate.* SRC-5's abstract gives about 64 kJ/mol and 10^5 1/s in nitrogen. That is 0.28 % decomposed in
  5 min and 1.1 % in 20 min at 60 °C, 2.2 % in 20 min at 70 °C, 12 % at 100 °C. It was measured from
  87 °C up, so 60 °C is an extrapolation.
- *Equilibrium.* From the formation data of SRC-7, 0.26 kPa of CO2 would stop the decomposition at the
  exhaust's humidity. The exhaust holds 0.023 kPa. Equilibrium does not protect the product here;
  short contact and low temperature do. SRC-3 recycles CO2 to the dryer for this reason (I-03).

**Taken.** 0.2 % of the bicarbonate decomposes (ASSUMED), which fits a contact time of a few minutes. It
adds 0.12 % Na2CO3 to the product and 0.5 g CO2 per kg to the exhaust. At 1 % decomposed the product
would hold about 0.7 % Na2CO3 and still pass the 99 % assay.

**Result.** 0.040 kWh of steam heat per kg for 0.04 kg of water, with 5 % loss.

## D-007 Energy (2026-12-25)

| Per kg of product | This design | Tier-0 estimate |
|---|---|---|
| Steam heat, kWh | 0.162 (dissolving 0.122, drying 0.040) | 0.35 |
| Electricity, kWh | 0.046 | 0.15 |
| Heat to cooling water, kWh | 0.270 | not counted |

**Steam.** Less than half the Tier-0 figure, which is itself ASSUMED without a source. Most of it
heats the large recycle by 10 K. The heat of dissolution gives back about a quarter. A
regenerative exchanger as in SRC-3 would save more but scales; it is not used.

**Electricity.** A third of the Tier-0 figure. K-101 (0.0036 kWh/kg) and the pumps are calculated from
ASSUMED heads and efficiencies. The agitator (2 kW/m3), centrifuge (10 kWh/t) and finishing
(10 kWh/t) are ASSUMED and make up 68 %. Lighting, bagging, conveying of soda ash and cooling water
pumps are left out. The true figure is more likely higher than lower.

No open source with a plant's steam or power was found, so neither estimate is confirmed (I-01).

**Heat of carbonation.** Solid soda ash to solid bicarbonate releases 91.6 kJ per mol CO2, 545 kJ/kg
(SRC-7). It is calculated in three steps: dissolution, reaction in solution and crystallisation, with
ions at infinite dilution (SRC-8). R-201 removes 690 kW from them, 887 kW from cooling the solution by 10 K, and
the drives. SRC-3 states about 400 Btu/lb, 930 kJ/kg, for the soda ash route, without its basis. The
thermochemical value is used; with SRC-3's the cooling duty would be about 0.11 kWh/kg higher.

**ASSUMED.** Liquor heat capacity 3.5 kJ/(kg K) and density 1180 kg/m3; the brine's vapour pressure
taken as that of water; 5 % loss on steam duties.

No simulator was run: neither DWSIM nor Aspen Plus (L-1).

## D-008 LCA: functional unit, links, CO2 (2026-12-25)

**Functional unit.** 1 kg of product at the screen, unpacked. One product, no allocation.

**Links.**
- Soda ash to `soda-ash-1`, kg for kg: same composition.
- CO2 to the shared entry `carbon-dioxide`, by-product gas of an ammonia plant, as in the Tier-0
  estimate and `urea-1`. It is free of burden but for its transfer in the open background. Its water is
  counted as CO2 (2 % too much). A CO2 captured for the purpose would carry its own burden (I-05).
- Steam as heat; water to the shared deionised `water`, which is conservative.
- Purge to the shared `wastewater` entry. That is an activated-sludge service and the purge is a brine
  without organics, so the link is a screening one. Its salt load is not described.

**CO2 emitted.** 0.0146 kg per kg product, fossil: 0.0140 from the vent (ammonia plant, natural gas) and
0.0005 from the dryer, half of that from the ash's carbon (limestone and coke).

**CO2 bound.** No credit. The product holds 0.52 kg CO2 per kg, half from the CO2 feed, and gives it up
in most uses, outside this boundary. The purge holds 0.015 kg/kg as carbonate, which neutralisation
would release; not counted.

## D-009 Plot plan (2026-12-25)

A notional 64 m x 44 m plot (`layout/site-plan.yaml`) with the wet and the dry area on either side of a
pipe rack. The plot, positions, separations and outline dimensions are all ASSUMED: they show an
arrangement and size nothing. No 3D model is built.

## Brief and next step

This entry is the defined brief and a balanced block and process flow diagram. The next bounded step
is a predictive liquor model (I-02), then a sourced energy benchmark (I-01). Acceptance by a person is
open (I-06).

`cheme maturity` reports calculation maturity `none`: the balances close, but the stream values are
ASSUMED or from the script and not counted as sourced. `process.yaml` claims `concept`, unreviewed.

## Limits

- **L-1.** No electrolyte model. The liquor is one published composition; it does not respond to a change
  of temperature, CO2 pressure or chloride. That 157 kPa(a) is enough CO2 pressure rests on the example.
- **L-2.** No crystal size: neither nucleation nor growth is modelled.
- **L-3.** The CO2 uptake is ASSUMED, so the vented CO2 is indicative.
- **L-4.** Dust behind the bag filter F-301 and from sizing is not estimated.
- **L-5.** The crystals leave at 60 °C; cooling before the silo is outside the boundary.

## Open items

- **I-01.** An open source for the steam and power of a refined bicarbonate plant.
- **I-02.** An activity model of Na2CO3-NaHCO3-NaCl-H2O-CO2, checked against measured
  solubility.
- **I-03.** CO2 recycle to the dryer, contact time and dryer type.
- **I-04.** Specifications of the other grades: particle size, heavy metals, pharmacopoeia.
- **I-05.** Variants: kiln gas beside `soda-ash-1` with the purge returned to its brine; biogenic or captured
  CO2.
- **I-06.** Review and acceptance of the brief by a person.
