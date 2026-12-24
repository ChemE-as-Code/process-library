# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Low-density polyethylene (LDPE) homopolymer by high-pressure radical polymerisation of ethylene
in a tubular reactor, issue ChemE-as-Code/process-library#1513: a continuous Tier 2 entry of the
library and the producer of the polyethylene variant `ldpe-high-pressure` in `coverage.yaml`.
Concept stage: design basis, BFD/PFD with the material balance solved by core (propagate), a
balance script for the compressors and the reactor's heat balance, an equipment list, a
preliminary LCI and a hand screen of the decomposition hazard. Out of scope here: P&IDs, layout,
HAZOP, relief design, TEA, datasheets.

Starting point (2026-12-24): `polyethylene-1` (HDPE, slurry loops) and `lldpe-1` (gas phase), whose
polymer rule and folder structure this entry follows. Requires cheme-as-code 1.17.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf (server not reachable on 2026-12-24; read in the Internet Archive's copy of 2020-05-03) | sections 3.2.1.1, 3.2.2, 3.2.2.1, 3.2.2.2 (process, conversion rule, tubular reactor), Table 3.4 p. 42 (200-350 MPa, 140-340 degC, tubes of 25-100 mm, initiator 0.2-0.5 g/kg, up to 300 kt/a), Table 3.9 p. 62 (27 LDPE plants), Table 12.8 p. 217 (extruder and silo venting), Table 13.2 p. 259 (BAT-associated levels) | open (EU publication), read | D-001 to D-008, D-010, D-011 |
| SRC-2 | US 9,908,954 B2 (2018) High-pressure polymerization process in a tubular reactor, https://patents.google.com/patent/US9908954B2/en | description and Example 1: 31.3 % conversion, 1125 m tube, 340 MPa design pressure; 2-5.5 m2 of tube wall per t/h; first separator at 15-50 MPa with 20-40 wt% of gas in the melt; injection at 120-220 degC | open (patent), read | D-003, D-004, D-006 |
| SRC-3 | US 10,835,882 B2 (2020) Apparatus and process for high pressure polymerization of ethylene, https://patents.google.com/patent/US10835882B2/en | description: 110-160 MPa between the hyper compressor's stages; preferred conversion 30-40 % | open (patent), read | D-003, D-004 |
| SRC-4 | US 10,494,457 B2 (2019) High pressure, free radical polymerizations, https://patents.google.com/patent/US10494457B2/en | table of chain-transfer constants after Mortimer (1360 atm, 130 degC): propionaldehyde 0.33; 10 % conversion of the agent per pass | open (patent), read | D-005 |
| SRC-5 | Azmi, A., Aziz, N. (2017) Chem. Eng. Trans. 56, 751-756, doi 10.3303/CET1756126 | Mn 21 900 g/mol of a tubular LDPE (after Asteasuain et al.), specific volume relation of the polymer, jacket at 180 degC, wall coefficient | open access, read | D-002, D-004, D-005, D-008, D-009 |
| SRC-6 | US 4,996,026 A (1991) Separation system for pressure relief processes in high pressure polymerization reactors, https://patents.google.com/patent/US4996026A/en | description: the two decomposition routes, 85-95 % by the methane route, up to about 1550 degC | open (patent), read | D-009 |
| SRC-7 | Smukala, J., Span, R., Wagner, W. (2000) J. Phys. Chem. Ref. Data 29, 1053-1121, doi 10.1063/1.1329318 | reference equation of state of ethylene, to 450 K and 300 MPa, as CoolProp 8.0.0 implements it | paper not read; the package is MIT | D-003, D-004, D-008, D-009 |
| SRC-8 | Heat of ethylene polymerisation, -107.6 +/- 2.5 kJ/mol (Ostrovskii et al. 1969) | one value | secondary (public polyethylene article, as polyethylene-1 cites it), not read in the original | D-004 |
| SRC-9 | Franklin Associates for the American Chemistry Council (2020) Cradle-to-Gate Life Cycle Analysis of LDPE Resin, https://www.americanchemistry.com/content/download/8060/file/Cradle-to-Gate-Life-Cycle-Analysis-of-Low-Density-Polyethylene-LDPE-Resin.pdf | Table 12, pp. 37-38: 996 kg ethylene, 947 kWh electricity, 10.1 kg nitrogen per t; about half of the output from autoclaves | open, read | D-010, D-011 |
| SRC-10 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies and ideal-gas heat capacities, a single fact each | open | D-007, D-009 |
| SRC-11 | processes/ethylene-1, asu-1, demineralised-water-1, polyethylene-1, lldpe-1 (this library) | ethylene-1's product (99.95 mol%, 1900 kPa(a)); the polymer rule | library | D-001, D-003, D-005, D-010 |
| SRC-12 | US EPA AP-42, section 13.5 Industrial Flares | the usual basis of a 98 % destruction efficiency | **not read** in this work | D-007 |
| SRC-13 | Plastics Europe (2026) Eco-profile of Polyolefins (HDPE, LDPE, LLDPE, PP) | - | **not obtained** (the site refused automated access; not in the archive); no LDPE value of it is used | D-011 |
| SRC-14 | Ullmann's Encyclopedia, Polyethylene; licensor brochures | - | not read (licensed or vendor material) | - |

## D-001 Route and boundary (2026-12-24)

Decided: LDPE **homopolymer** by radical polymerisation at 250 MPa in a jacketed **tubular
reactor**, started by organic peroxides, with primary, hyper (secondary) and booster compressors,
high- and low-pressure separators, both ethylene recycles, a purge to a flare, extrusion with
underwater pelletising and air-swept silos (SRC-1 section 3.2.2). Boundary: ethylene from
`ethylene-1`, propionaldehyde, peroxides, nitrogen, demineralised water, air and utilities at the
battery limit; pellets at the product silos and LP steam at the battery limit.

Why: the high-pressure route is the only one of the variant `ldpe-high-pressure`; SRC-1 puts the
largest single lines and the higher conversion per pass (up to 36 % against about 20 % in a
vessel) on the tubular side.

Rejected and out of scope: the **autoclave** reactor (a different heat balance, residence time
distribution and product; it needs its own flowsheet) and **polar copolymers** such as ethylene
vinyl acetate (issue #1120: comonomer recovery, corrosion and another product). No result here
applies to them.

## D-002 Capacity and product grade (2026-12-24)

Decided: 300 kt/a of pellets, the largest tubular line SRC-1 lists (Table 3.4), in 8000 h/a
(ASSUMED), 37.5 t/h. The grade is a general-purpose homopolymer with a number-average molar mass
of 21 900 g/mol, a published value for tubular LDPE (SRC-5). Density, melt index, molar mass
distribution and branching are not modelled.

## D-003 Ethylene feed and compression (2026-12-24)

Decided: polymer-grade ethylene as `ethylene-1` delivers it (99.95 mol% ethylene, the rest taken as
ethane, 1900 kPa(a)). The primary compressor K-101 takes the fresh feed, the propionaldehyde and
the low-pressure recycle to 27 MPa in two stages; the hyper compressor K-102 takes that flow and
the high-pressure recycle, 127.3 t/h, to 110 MPa and 250 MPa (SRC-3: 110 to 160 MPa between the
stages). The booster K-201 returns the low-pressure gas from 140 to 1900 kPa(a) in three stages.
Stage discharges stay at or below 130 degC (`scripts/balance.py`), ahead of the reactor's first
injection.

Solved: 1009.2 kg of ethylene per t of pellets, 1011.9 kg/t with the propionaldehyde.

## D-004 Tubular reactor: conversion, heat balance, tube (2026-12-24)

Decided: 250 MPa at the inlet (SRC-1: 200 to 350 MPa) and 215 MPa at the outlet (35 MPa of
pressure loss ASSUMED); the feed is preheated to 423 K, four peroxide injections follow, each
after cooling to 483 K, and the mixture leaves at 513 K. **31 % of the ethylene is converted per
pass** (ASSUMED, near the 31.3 % of SRC-2's Example 1; SRC-1: up to 36 %). It is an input, not a
prediction: there are no kinetics (L-1).

The heat balance (`scripts/balance.py`) lets each zone react adiabatically to one common peak
temperature and cools it in the jacket. The common peak is solved for the given conversion:

| zone | starts at, degC | feed converted, % | jacket duty, kW |
|---|---|---|---|
| 1 | 150 | 10.8 | 7 927 |
| 2 | 210 | 6.3 | 7 893 |
| 3 | 210 | 6.2 | 7 860 |
| 4 | 210 | 6.2 | 5 009 |

The peaks are 288.6 degC, below the 340 degC at the top of SRC-1's window; the mixture leaves with
29.5 wt% of polymer. Of 40 073 kW released at 298 K the jackets take 28 689 kW, preheating returns
4 630 kW, and the net 24 058 kW leaves with cooling water; gas and polymer carry the rest. The
script counts the polymer's 0.27 wt% of propionaldehyde units as ethylene units, which overstates
the heat released by the same 0.27 %.

How far this closes, and what the closure proves:

- The reactor's own residual is 0 kW. That follows from the method, since the zones and the
  overall balance use the same enthalpies; it only shows that the zones add up.
- An envelope around the whole monomer loop uses the feeds, shaft powers, duties, purge, wax and
  melt. It closes within **5.7 kW, 0.014 %** of the heat of polymerisation. This checks the flows
  and duties against each other, not the property data.
- Against a source: the balance gives 12.7 K of adiabatic rise per per cent converted; SRC-1's rule
  (0.075 % per K, section 3.2.2.1) gives 13.3 K. With these peaks the rule predicts 28.1 %
  converted instead of 29.5 %, a difference of 5 %.

Tube: 80 mm inner diameter (SRC-1: 25 to 100 mm) and 4.5 m2 of wall per t/h of feed (ASSUMED in
SRC-2's 2 to 5.5) give 573 m2, 2 280 m (SRC-1: 1 000 to 2 500 m), 11.5 m3, 14 m/s and 163 s. The
jackets would need a mean coefficient of 784 W/(m2 K) over the whole wall, below the wall
coefficient of about 1 050 W/(m2 K) in SRC-5. That is a plausibility check, not a rating: fouling
and the tube wall's resistance are not calculated, and the pressure loss is not either.

The let-down valve heats the mixture (reverse Joule-Thomson effect): 513 to 560 K from 215 to
28 MPa. The product cooler E-101 brings it to 523 K.

## D-005 Polymer representation, chain transfer and initiator (2026-12-24)

Decided: as in `polyethylene-1`, the polymer is carried per structural unit: PEU (ethylene unit)
and PAEND (one propionaldehyde per chain, whose hydrogen ends one chain and whose radical starts
the next). Mn is then the polymer mass over PAEND, and a design specification sets the
propionaldehyde feed for 21 900 g/mol: 2.7 kg/t. The agent's conversion, 11.5 % per pass, is
1 - (1 - 0.31)^0.33 with the transfer constant 0.33 (SRC-4, measured at 130 degC and 1360 atm,
taken as constant: ASSUMED); SRC-4 states 10 %.

Every chain is made by transfer to the agent (ASSUMED). Transfer to monomer and polymer, and the
peroxide fragments, also make or join chains and are left out, so the real demand for the agent at
this molar mass is lower.

The peroxides, 0.35 kg/t (the middle of SRC-1's 0.2 to 0.5), and their isoparaffinic carrier,
1 kg/t (ASSUMED, no open figure read), are consumables of the LCI outside the material balance.
Rejected: oxygen as the only initiator (SRC-1 section 3.2.1.1: lower conversion than with
peroxides, and a higher starting temperature, 180 against 140 degC, section 3.2.2.2).

## D-006 Separators, recycles, purge, wax and finishing (2026-12-24)

Decided, after SRC-1 section 3.2.2, with component splits that are all ASSUMED:

- V-101 at 28 MPa and 523 K: 15 % of the gas stays in the melt, 26 wt% of it (SRC-2: 20 to 40 wt%).
  The gas goes through the waste-heat boiler and the water coolers, loses its wax (0.1 % of the
  polymer, 1.0 kg/t, to incineration) and returns to K-102.
- V-201 at 150 kPa(a): 0.24 % of its gas stays in the melt, 0.8 kg/t of polymer.
- The purge from the low-pressure recycle holds 4 mol% of ethane at K-102's suction. It is 2.3 % of
  that recycle, 303 kg/h or 8.1 kg/t, and is the plant's main monomer loss. A real site may return
  it to the cracker; that would lower the monomer and the flare's CO2.
- X-301: 0.2 % of the polymer leaves as lumps, purges and fines (2.0 kg/t, to incineration). With
  the wax this is 3.0 kg/t, the top of SRC-1's 1.8 to 3 kg/t. 100 kg/t of pellet water make-up
  leaves as blowdown.
- T-401: 0.2 kg of air per kg of pellets sweeps out the last gas, which goes to atmosphere.

Hydrocarbons to air are 1.02 kg/t, nearly all from the silos (D-011).

## D-007 Flare (2026-12-24)

Decided: the purge burns in an elevated flare with 98 % destruction (ASSUMED; the usual value,
SRC-12 not read) and air drawn in to 8 mol% O2 in the flue gas (ASSUMED). It gives 926 kg/h of
fossil CO2, 24.7 kg/t, and an adiabatic flame temperature of 1 808 K on ideal-gas data without
dissociation. NOx, CO, soot and pilot gas are not estimated.

## D-008 Energy, utilities, equation of state and method (2026-12-24)

**Method.** `cheme process propagate --fill` solves the material balance: four design
specifications (capacity, molar mass, ethane, flare air) and one tear. `scripts/balance.py` gives
the compressors, coolers, let-downs, the reactor, the finishing section and the flare
temperatures. **No process simulator was run** and there are no simulator files. The cubic
equations DWSIM offers do not suit ethylene at 27 to 250 MPa: at 313 K and 250 MPa Peng-Robinson
gives 651 kg/m3 against 602 kg/m3 (+8 %) by the reference equation, and none of its packages
carries the polymer.

**Equation of state: Smukala, Span and Wagner (2000)** for ethylene, through CoolProp. Limits:

- It is valid to 450 K and 300 MPa. The reactor from its first zone on (peaks 562 K), the let-down
  and the hot separators (517 to 560 K) are **extrapolated** in temperature (L-2).
- It is a pure-ethylene equation. Ethane (4 mol%) and propionaldehyde (0.3 mol%) are counted by
  mass as ethylene.
- Gas and polymer mix ideally; no heat or volume of mixing, no phase equilibrium. The splits of
  D-006 are given, not calculated.
- The polymer has heat capacities of 2.3 (solid) and 2.6 kJ/(kg K) (melt), a heat of fusion of
  132 kJ/kg (45 % crystallinity), all ASSUMED, and the pressure term of SRC-5's volume relation.

**Known warning.** `cheme validate` reports `cheme.process-duty` for R101: 24 058 kW in the
flowsheet against 29 225 kW by core. Core's model uses constant or ideal-gas heat capacities and
no pressure effect, which does not hold at 215 to 250 MPa; the script's value is kept on purpose.

**Electricity, per t of pellets:**

| consumer | kWh/t | basis |
|---|---|---|
| hyper compressor K-102 | 507.5 | equation of state, isentropic efficiency 0.85, drive 0.95 (ASSUMED) |
| primary compressor K-101 | 99.5 | as above, 0.82 |
| booster K-201 | 33.5 | as above, 0.80 |
| **compression** | **640.5** | |
| **extrusion and pelletising** X-301 | **68.0** | 60 kWh/t from SRC-1 Table 12.8, 300 kW ASSUMED |
| silos T-401 | 20.0 | venting 10 kWh/t (Table 12.8), conveying 10 ASSUMED |
| jacket water pumps | 13.8 | 20 K rise, 1 MPa, pump efficiency 0.75, ASSUMED |
| **total** | **742.3** | |

This is 7 to 18 % below SRC-1's 800 to 900 kWh/t for BAT tubular plants (D-011). Left out are site
utilities, chilled water, the hyper compressor's ring leakage, start-ups and grade changes. The
total follows the ASSUMED efficiencies almost in proportion: 0.80 instead of 0.85 for K-102 alone
adds about 32 kWh/t.

**Heat.** The recycle gas cools from 523 to 423 K against LP steam at 400 kPa(a) (144 degC): 159.3
kWh/t or 0.574 GJ/t, inside the 0 to 0.72 GJ/t of steam credit in SRC-1 Table 13.2. The jackets'
heat goes to cooling water; making steam from it as well is left open. Cooling water takes 1 544
kWh/t. Boiler feed water and blowdown are not counted.

## D-009 Ethylene decomposition and emergency relief: a hand screen (2026-12-24)

**This is a screen, not a relief design.** It sizes no device, no vent stack and no trip, and
nothing here may be used to accept a design.

Hazard: above its stable range, or at a hot spot (too much peroxide, a compressor or valve fault,
friction, a fouled wall), compressed ethylene decomposes by itself, without air, to carbon and
methane (`C2H4 -> C + CH4`) and in part to carbon and hydrogen (`C2H4 -> 2 C + 2 H2`). SRC-6 gives
85 to 95 % for the methane route and up to about 1 550 degC.

**Basis** (`scripts/decomposition_screen.py`), the same for the inventory and the pressure: the
closed tube, 11.46 m3, filled uniformly at 520 K (the mean of D-004's tube) and 232.5 MPa, with
14.75 wt% of polymer. Ethylene and melt each take their own volume (ideal mixing; the melt's from
SRC-5 without a pressure dependence, ASSUMED): 5.28 t of ethylene in 10.48 m3 and 0.91 t of melt
in 0.98 m3, 6.19 t in all. The melt is inert. The products are ideal gases and solid carbon.

| quantity | all to methane | 87.5 % to methane |
|---|---|---|
| heat released, kJ per kg of ethylene | 4 530 | 4 198 |
| adiabatic, constant pressure, degC | 1 466 | 1 391 |
| the same with the polymer heated as ballast, degC | 1 362 | 1 288 |
| adiabatic, constant volume, degC | 1 478 | 1 412 |
| the same with the polymer heated as ballast, degC | 1 367 | 1 301 |
| heat of the whole inventory, GJ | 23.9 | 22.1 |
| carbon, t | 2.3 | 2.5 |
| gas after decomposition, Nm3 | 4 215 | 4 742 |

The constant-volume pressure depends on the volume the gas is assumed to have, so the screen states
it for three volumes. Ideal gas, MPa, without / with the polymer heated as ballast:

| gas volume assumed | all to methane | 87.5 % to methane |
|---|---|---|
| whole tube, 11.46 m3 (melt and carbon take no room) | 239 / 224 | 259 / 242 |
| tube less melt, 10.48 m3 | 261 / 245 | 283 / 264 |
| tube less melt and solid carbon (2 000 kg/m3, ASSUMED), 9.35 and 9.21 m3 | 293 / 274 | 322 / 301 |

The third row is the one consistent with the products assumed; the first two show what leaving
volumes out does. With the whole tube at the 288.6 degC peak instead, the inventory is 6.01 t (5.12 t
of ethylene), the temperatures are 21 to 27 K higher and the pressures 1 to 2 % lower.

**These pressures are indications, neither a lower nor an upper bound.** The products are far
too dense for the ideal-gas law, and no equation of state valid for them at these temperatures was
used. Incomplete decomposition, heat to the wall and outflow would lower the pressure; the feed
that continues, 35 kg/s until the hyper compressor trips, would raise it. The size of these effects
is not calculated. The screen only says that the ideal-gas figure is of the order of the operating
pressure or above it, at a far higher temperature; it gives no pressure to design for.

The temperatures lie below SRC-6's upper value of about 1 550 degC. The heat per kg is about 1.2
times the heat of polymerisation, and it is released with no jacket able to follow.

What the screen says for the next stage:

- The reactor needs fast-acting relief along the tube, started by temperature and pressure, with
  the hyper compressor and the peroxide pumps tripped and the reactor isolated from the
  separators and recycles. SRC-1 describes emergency reliefs that vent the reactor to atmosphere.
- The release is hot, carries soot and burns or explodes in air, so it does **not** go to the
  flare X-401, which takes the routine purge only. Dispersion, blast, quenching (SRC-6's subject)
  and noise need their own study.
- Even without decomposition, one full release is about 5 t of ethylene. No open frequency was
  read, so the LCI counts none (`emergency-vent` in `lca/lca.yaml`).

Not covered: real-gas pressure, decomposition of the polymer, pressure rise rate, propagation speed, relief area, back
pressure, decomposition in the separators or compressors, tube wall temperature. A relief design
needs measured decomposition limits and kinetics and an independent review.

## D-010 Preliminary LCI and the library links (2026-12-24)

Decided: a gate-to-gate inventory from the flowsheet, per kg of pellets, written by `cheme assess
lca --write`. Links (`lca/mappings.yaml`): ethylene to `ethylene-1`, nitrogen to `asu-1`, pellet
water to `demineralised-water-1`; electricity, cooling water and wastewater through the shared
vocabulary; wax and polymer waste to incineration.

Proxies, each a gap in core's own result: propionaldehyde, peroxides, their carrier and the
additives (0.5 kg/t, ASSUMED) are counted as the generic organic chemical, since no library producer
exists. Nitrogen is 10.1 kg/t (SRC-9, an average that includes autoclave units).

**Allocation**: the exported LP steam is a co-product, and the burdens are split by exergy (library
ADR 0056, `docs/system-model.md`): 99.65 % to the pellets, 0.35 % to the steam. The steam's exergy
is core's Carnot factor of its carrier; the pellets' is 46 500 kJ/kg, estimated from ethylene's
standard exergy and the Gibbs energy of polymerisation (ASSUMED entropy). `lca/README.md` states the
rule. The dataset itself is unallocated.

Polymer dust is 17 g/t (SRC-1 Table 13.2, ASSUMED to be reached), added as an estimate because the
flowsheet's vents carry none. Not estimated: fugitives, flare NOx/CO/soot, cylinder oil, pilot gas,
non-routine releases.

## D-011 Benchmarks (2026-12-24)

Four indicators in `benchmarks/polyolefins.yaml`, all unallocated:

| indicator | this design | reference | result |
|---|---|---|---|
| ethylene, kg/t | 1 009.2 | 1 005 to 1 044 (SRC-1 Table 3.9, top-half average to 4th-quartile average); BAT 1 006 | in range |
| electricity, kWh/t | 742.3 | 800 to 900 (SRC-1 Table 13.2, BAT tubular); 947 (SRC-9) | **7 % below**, reason recorded (D-008) |
| direct energy, kWh/t | 742.3 | 720 to 1 650 (SRC-1 Table 3.9) | in range |
| hydrocarbons to air, kg/t | 1.02 | 0.7 to 1.1 (SRC-1 Table 13.2, BAT new plants) | in range, but **without fugitives**, which the source includes |

That the 800 to 900 kWh/t is electricity is our reading: the table's primary energy is 2.5 times
its direct energy, the source's factor for electricity. The purge and wastes are ASSUMED near open
ranges, so the monomer and VOC agreements are weak evidence. The 2026 eco-profile (SRC-13) could
not be read; its LDPE table should be added when someone can open it.

## Limits

- **L-1** Conversions are given, not predicted: no kinetics, no molar mass distribution, no
  branching. Peak temperatures follow from the assumed conversion and four equal peaks.
- **L-2** Ethylene properties above 450 K are extrapolated; ethane and propionaldehyde are counted
  as ethylene; gas and polymer mix ideally.
- **L-3** Separator splits, purge level, wax, waste and residual gas are ASSUMED, not calculated.
- **L-4** The tube is a concept size: pressure loss, fouling, wall thickness and unsteady operation
  are not covered.
- **L-5** D-009 is a hand screen; no relief, dispersion or explosion study exists.
- **L-6** One design case, no turndown, no grade changes, no sensitivity study. Not reviewed.
