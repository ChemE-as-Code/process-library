# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Phthalonitrile by vapour-phase ammoxidation of o-xylene, issue ChemE-as-Code/process-library#1506,
the coverage item `phthalonitrile`. Concept stage: design basis, balanced BFD/PFD with a sourced
reactor slate, equipment list and a preliminary gate-to-gate LCI. Out of scope here: the phthalic
anhydride route, P&IDs, layout, HAZOP, TEA, datasheets, a reactor or column design.

Starting point (2026-12-24): library `main` (9b144d04) with the core pin b20bbccd (1.17.0).
Pattern: `acrylonitrile-1` (fluid-bed ammoxidation with specs, component separators and a thermal
oxidiser). Requires cheme-as-code 1.17 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. All accessed 2026-12-24.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | EP 0 222 249 B1 (BASF), preparation of o-phthalonitrile by ammoxidation, https://patents.google.com/patent/EP0222249B1/en | Example 1: 60 mm x 1000 mm quartz fluid-bed reactor, 750 ml of catalyst of 0.05 to 0.3 mm (5.0 V2O5, 5.9 Sb2O3, 0.24 K2O, 0.56 BaO wt% on gamma-alumina), 470 C, gas of 3.25 vol% o-xylene, 13 vol% O2, 83.75 vol% NH3; gas washed in two towers with ammonia water to 70 C, the crystal suspension filtered; 2687 parts o-xylene give 2581 parts phthalonitrile and 195 parts o-tolunitrile; the 195 parts passed again give 170 parts phthalonitrile; 84.8 mol% overall. Description: fixed or fluidised bed, atmospheric to 1.5 atm gauge, dilution with inert gas or use of air, 1.8 to 5 vol% o-xylene, O2 about 1.5 times and NH3 1.2 to 20 times the theoretical amount | read; patent, facts only | D-001, D-004, D-005: **the one basis of the reactor** |
| SRC-2 | US 3 637 797 (BASF), ammoxidation of alkylbenzenes in a fluidised bed, https://patents.google.com/patent/US3637797A/en | Example 1: o-xylene, 2.9/14.5/82.6 vol% o-xylene/O2/NH3 (O2 5.0 mol per mol), 460 C, 78.8 mol%, solid of 98.5 %; Example 8: 700 mm x 5000 mm pilot reactor, 475 C, recycled gas of 70 % NH3 and 30 % N2 with oxygen added, CO2 scrubber, 2.32 kg/h of o-tolunitrile and o-xylene returned, dry product of 98.3 %, 82.4 mol%; description: 430 to 480 C for o-phthalonitrile, ammonia burns as a side reaction (no amount) | read; patent, facts only | D-002, D-004 to D-006, benchmark |
| SRC-3 | US 4 287 162 (Suntech), ammonia recovery from ammoxidation off-gas, https://patents.google.com/patent/US4287162A/en | absorption at 50 to 115 C in a mixed ammonium phosphate/borate solution from a p-xylene ammoxidation off-gas, tail gas of N2, CO2 and water essentially free of ammonia, stripper, then an ammonia column with water from the bottom; Example 1: 3.53 mol/l NH3 lean, 4.60 rich; Example 2: ammonia product 0.9934 NH3, 0.0055 H2O, 0.0006 N2, 0.0005 CO2 mole fraction | read; patent, facts only | D-006 |
| SRC-4 | US 5 747 411 (BASF), https://patents.google.com/patent/US5747411A/en | 470 C fluid bed, 3 to 3.2 vol% o-xylene, 12 % O2, 85 % NH3: conversion 95.3 to 95.7 %, yield 64.6 to 65.0 %; coke at high o-xylene feed rates | read; facts only | D-004 (spread) |
| SRC-5 | US 4 062 885, US 4 439 371, CN 1193007 C, CN 101851179 B, CN 112920080 B, US 4 985 581 (Google Patents) | US 4 062 885 Ex. 1: 420 C, 95 % conversion, 87.4 %, by-products 6 to 7 wt% CO2, 2 to 3 % o-tolunitrile, 0.5 to 1 % phthalimide; US 4 439 371: selectivity falls from 94 to 46 % as NH3 per o-xylene falls from 35 to 15; CN 1193007 C: 1/17/39 mol o-xylene/ammonia/air, 703 K, 93.4 % (laboratory); CN 101851179 B: 370 to 380 C, 92 %; US 4 985 581: HCN and CO2 rise above 500 C | read (the CN texts in machine translation); facts only | D-001, D-004 (spread) |
| SRC-6 | NIOSH Pocket Guide, o-xylene (npgd0668) and ammonia (npgd0028), https://www.cdc.gov/niosh/npg/ | flammability limits in air, vol%: o-xylene 0.9 to 6.7, ammonia 15 to 28 | read; US government work | D-004 |
| SRC-7 | NIST Chemistry WebBook, phthalonitrile, phthalimide | phthalonitrile: gas formation enthalpy 367.5 +/- 1.9, sublimation 86.9 kJ/mol; phthalimide: sublimation 106.3 kJ/mol | read; single values, facts only | D-004, D-005 |
| SRC-8 | Sander, R. (2023) Compilation of Henry's law constants (version 5.0.0) for water as solvent, Atmos. Chem. Phys. 23, 10901, doi:10.5194/acp-23-10901-2023 | ammonia: temperature dependence 4200 K, i.e. 34.9 kJ/mol | read; CC BY 4.0 | D-005, D-006 |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (core's environment), and core's `acid_base.yml` | formation enthalpies, heat capacities, vapour pressures, heats of vaporisation; Joback estimates where no evaluated value exists; ionisation enthalpies of ammonium (51.95 kJ/mol) and dihydrogen phosphate (3.6 kJ/mol) | open-source packages; single values (library ADR 0037) | materials, duties |
| SRC-10 | PubChem CID 7042 (phthalonitrile) | formula, InChIKey, CAS, ChEBI cross-reference | read | registry |
| SRC-11 | processes/p-xylene-1, ammonia-1 (this library) | o-xylene co-product, liquid ammonia | library, internal | D-003, D-011 |
| SRC-12 | Ullmann's Encyclopedia of Industrial Chemistry, "Phthalic Acid and Derivatives", doi:10.1002/14356007.a20_181.pub3 | - | licensed; **not read, no value taken**; route pointer of the issue only | nothing |

Not found openly: a plant's steam, power or ammonia consumption per tonne, the split of the burnt
carbon between CO2, CO and HCN, the share of ammonia burnt, catalyst attrition, a heat capacity of
phthalonitrile vapour, prices, a world capacity.

## D-001 Route and boundary (2026-12-24)
Decision: o-xylene, ammonia and air in a fluidised bed over vanadium-antimony oxide on alumina
(SRC-1, SRC-2); effluent heat to steam; quench with the mash filtrate (ammonia water), filtration
and drying; ammonia recovered from the gas by a phosphate absorber and stripper (SRC-3) and
returned; o-tolunitrile condensed by chilling and returned; the rest of the gas burnt.

| alternative | for | against, here |
|---|---|---|
| **oxygen instead of air, with an ammonia gas loop** (SRC-2 Example 8: unreacted ammonia recirculated by a fan, CO2 scrubbed, a small purge) | no nitrogen to separate, so no stripping of the ammonia: it would remove most of this plant's steam (D-009) | needs oxygen and a recycle fan through a dusty, ammonium-carbonate-forming loop; the composition of its purge is not given. **The first thing to compare at the next stage** |
| fixed-bed tubular reactor (SRC-1 allows it; SRC-5's CN patents) | sharper residence time, higher laboratory yields (92 to 93 %) | hot spots in a strongly exothermic reaction with a flammable feed; the task asks for a fluid bed |
| desublimation of the product from the gas | dry product, no mash | cold walls, batch switching condensers; mixed solids with ammonium carbonates; SRC-1 and SRC-2 both quench |
| **phthalic anhydride or phthalimide with ammonia over a dehydration catalyst** | no oxygen, less waste gas, uses `phthalic-anhydride-1` | another process with another inventory: named here, **out of scope** (issue #1506) |
| dehydration of phthalamide with a reagent | small scale | stoichiometric waste |

Boundary: from o-xylene and ammonia at the battery limit and ambient air to dried crystals,
wastewater to treatment and flue gas to the stack. Silo, packing and the sublimed or distilled
grade are outside.

## D-002 Capacity, product and hours (2026-12-24)
1250 kg/h of dried crystals, 10 kt/a at 8000 h/a, **ASSUMED**: no open plant capacity was read.
One grade: 98.3 wt% phthalonitrile (SRC-2 Example 8's pilot product), the rest ASSUMED 1.5 wt%
phthalimide (SRC-5 names it as the by-product) and 0.2 wt% water. SP-RATE solves the o-xylene for it.

## D-003 Feeds (2026-12-24)
- o-Xylene taken as pure; the linked co-product of p-xylene-1 is 99.3 wt%, whose other aromatics
  would mostly burn or give other nitriles (not modelled). Mixed xylenes or p-xylene are never used:
  the para and meta isomers make tere- and isophthalonitrile.
- Ammonia liquid at 298 K, vaporised with steam in E-103. SP-NH3 solves the make-up.
- E-102 vaporises the o-xylene and the returned organics at 438 K, 15 K below the 1000 kPa(a)
  steam. The return carries a little phthalonitrile, whose dew point in the organic vapour alone
  would be above that temperature, so a part of the recycled ammonia sweeps the vaporiser. The
  flowsheet adds all ammonia at M101; the heat is the same.

## D-004 Reactor R-101 (2026-12-24)
Decision: a conversion step with **one source's slate, SRC-1 Example 1**, not kinetics. From its
masses (o-xylene taken as fully converted, as its 84.8 % overall implies):

| of the o-xylene fed | mol% | basis |
|---|---|---|
| phthalonitrile | 79.588 | SRC-1: 2581 parts from 2687 |
| o-tolunitrile | 6.577 | SRC-1: 195 parts |
| phthalimide | 1.133 | ASSUMED: 1.5 wt% of the product |
| burnt | 12.702 | difference; carbon 93 % to CO2, 5 % to CO, 2 % to HCN, ASSUMED |

Returned o-tolunitrile is a key of its own: 79.707 mol% to phthalonitrile (SRC-1: 170 parts from
195), the rest ASSUMED burnt. 2 % of the ammonia fed ASSUMED burnt to nitrogen (SRC-2 names the
reaction, no amount). Overall 84.6 mol% of the o-xylene becomes phthalonitrile, against the
source's 84.8 %: the difference is the o-tolunitrile lost with the tail gas (D-007).

**Departures from the source, all ASSUMED to leave the slate unchanged:**
1. air instead of oxygen: nitrogen dilutes the feed, o-xylene 2.0 instead of 3.25 vol%, ammonia
   51 instead of 84 vol% (SRC-1 allows air and inert gas; its Example 1 used oxygen);
2. oxygen 5.0 mol per mol o-xylene (SRC-2 Example 1) instead of 4.0: the ASSUMED ammonia
   combustion and the burnt o-xylene need 4.4 mol, so 4.0 would run out of oxygen;
3. a plant-size bed at 160 to 175 kPa(a) instead of a 60 mm tube.
Ammonia per o-xylene stays the source's 25.77 mol/mol. SRC-5 (US 4 439 371) says selectivity falls
steeply with this ratio, so it was not lowered to save steam.

Spread of open yields on o-xylene: 64.6 to 65 % (SRC-4), 78.6 to 82.4 % (SRC-2), 84.8 % (SRC-1),
87 to 93 % (SRC-5, laboratory). The entry sits in the upper middle; a plant may do worse.

**Heat.** Formation enthalpies: evaluated values except o-tolunitrile and phthalimide (Joback).
Joback's heat capacities for the three aromatics. Phthalonitrile's 367.9 kJ/mol (`chemicals`) lies
inside SRC-7's 367.5 +/- 1.9. The main reaction releases 1010 kJ/mol at 298 K, the reactor
5122 kW with its burning; 2566 kW of it heats the feed from 354 to 743 K and 2556 kW leaves as steam
(Q4, core's conversion duty). scripts/balance.py recalculates Q4 from the formation enthalpies;
the test holds the two within 1 %.

**Flammability.** At R-101 the feed is 52.8 vol% fuel (2.0 o-xylene, 50.7 ammonia, the rest
returned organics) with 9.8 vol% oxygen. Le Chatelier's rule on SRC-6's limits gives 9.3 to 24.9
vol% for this fuel mixture in air at ambient temperature: the feed is far above the upper limit,
fuel-rich. That is not a safety case: the limits widen at 743 K (not quantified), the air grid
zone, start-up, shutdown, loss of ammonia and any air leak downstream pass through the flammable
range. Air and fuel gas enter the bed apart. Open input for a HAZOP.

Catalyst inventory, bed size, attrition: not sized.

## D-005 Quench, filtration, drying (2026-12-24)
Effluent to 523 K in E-101, then quench to 343 K with the mash filtrate (SRC-1: ammonia water,
70 C). Component splits: 99.8 % of the phthalonitrile and all phthalimide to the mash (ASSUMED);
liquor about 7.6 wt% ammonia and mash about 15 wt% solids (ASSUMED); cake with 20 wt% liquor
(ASSUMED); dryer at 378 K, below the melting point of about 413 K, to 0.2 wt% water (ASSUMED).
The gas leaves saturated with water at an ASSUMED activity of 0.90; SP-QW returns the water needed
for that. Dryer vapour joins the gas, so its ammonia is recovered.
Not modelled: ammonium carbamate and carbonate (CO2 with ammonia in the liquor), hydrolysis of
phthalonitrile in ammonia water, which would add phthalimide and phthalamide (L-3).

## D-006 Ammonia recovery (2026-12-24)
SRC-3's scheme: absorption at 333 K in an ammonium phosphate solution, stripping, an ammonia
column. 99.5 % recovery in absorber and stripper ASSUMED (the source: essentially none left in the
tail gas), 99.99 % of that in the column's overhead, ASSUMED; overhead with 0.54 mol% water (SRC-3:
0.55). Together 99.49 % of the reactor's unconverted ammonia returns (S19 over S9: 265.07 of 266.42
kmol/h). The make-up replaces what does not:

| ammonia, kmol/h | |
|---|---|
| consumed in R-101 (S8 less S9), of which 5.84 burnt (2 % of the feed, D-004) | 25.55 |
| lost with the absorber's tail gas (S18), burnt in H-401 | 1.33 |
| lost with the wastewater (S23) | 0.02 |
| make-up (S4), 458 kg/h or 0.366 kg per kg product | 26.90 |

There is **no ammonia purge**: the inerts (N2, Ar, CO2) leave with the absorber's tail gas, which is
the loop's purge, and the 0.5 % lost there is burnt (D-008).
Stripper heat per kmol of ammonia, 141 MJ:
- desorption 83.3 MJ = 34.9 (SRC-8) + 51.95 - 3.6 (SRC-9): ammonia leaves as gas, the proton goes
  from ammonium to hydrogen phosphate;
- 0.50 kmol of water vapour, ASSUMED: 0.41 carries the water that the absorber condensed, the rest
  strips the column's bottoms; 20.2 MJ;
- solution heating 37.9 MJ: 1.07 mol/l swing (SRC-3 Example 1), 10 K lean/rich approach, 1350 kg/m3
  and 3.0 kJ/(kg K), ASSUMED.
That is 10.4 MW, **the plant's largest energy use**. The source's solution also holds borate; the
desorption heat here is that of phosphate alone. Water of reaction leaves as wastewater from the column.

## D-007 Tail-gas chilling (2026-12-24)
In a once-through air plant every o-tolunitrile molecule not condensed is lost. At 333 K the tail
gas would hold all of it (vapour pressure about 0.5 kPa against 0.3 kPa in the gas), so the gas is
cooled by water to 308 K and by an electric chiller to 278 K (COP 3.5 ASSUMED), above freezing:
3.8 % is lost. Splits from vapour pressures (thermo; o-tolunitrile's is an estimate); 20 % of the
HCN ASSUMED in the condensate, which returns to the quench. The dry gas gives its cold to
the gas ahead of the chiller (E-304). HCN has no outlet from the water loop but the gas, so it
leaves to the oxidiser.

## D-008 Thermal oxidiser (2026-12-24)
Tail gas (87 wt% nitrogen) with ammonia, HCN, CO and o-tolunitrile, plus 0.034 kg natural gas and
0.92 kg air per kg o-xylene. Preheated by a recuperator to 823 K (ASSUMED) the firebox reaches
about 1116 K with 2.8 vol% oxygen (scripts/balance.py, 3 % loss ASSUMED). 99 % destruction and 10 %
of the fuel nitrogen to NO, ASSUMED.
Heat balance: burning releases 798 kW at 298 K; the gas, from 302 K in to 453 K at the stack, gives
up 447 kW. The 3 % loss, 24 kW through the casing (Q15, to the ambient air), comes off that, so
423 kW raises steam (Q6). Core computes Q6 net of Q15; the test closes the balance. Emissions, all **estimated cut flows, not measurements**: NO
3.75 g, HCN 0.05 g, ammonia 0.18 g, CO 0.13 g per kg product. Almost all NO comes from the 0.5 %
ammonia slip of D-006; a denitrification unit is likely needed (open input). Thermal NOx is
excluded (lca.yaml).

## D-009 Energy (2026-12-24)
| kW | |
|---|---|
| steam raised at 1000 kPa(a): R-101 / E-101 / H-401 | 2556 / 1515 / 423 |
| used in C-302 | 10405 |
| lost through the casing of H-401, not recovered | 24 |
| steam bought: C-302 / E-102 / E-103 / D-201 | 5911 / 224 / 148 / 283 |
| cooling water: quench / ammonia recovery / tail gas and chiller | 653 / 11745 / 630 |
| power: K-101 / chiller / pumps, filter, dryer (lump, ASSUMED) | 184 / 51 / 150 |

- **No steam is exported.** All 4495 kW the plant raises is used in the stripper, 43 % of its
  need; 5.25 kWh of steam per kg product is bought.
- Bought steam is a consequence of the air route (D-001). With an ammonia gas loop most of it
  would go. It is an estimate from D-006's ASSUMED figures, not a plant's consumption.
- Steam at 1000 kPa(a) (453 K) ASSUMED, one level: E-102 sets it.
- Power of K-101: ideal gas, isentropic 0.80, motor 0.95, ASSUMED. Cooling water 25/35 C.

## D-010 Equipment list (2026-12-24)
One or more tags per PFD step, columns lumped as in the PFD; mixers, the splitter SPW and M401 are
modelling nodes. Design pressures and temperatures are operating values plus margins, ASSUMED.

## D-011 Preliminary gate-to-gate LCI (2026-12-24)
`lca/lca.yaml`, written by `cheme assess lca --write`. Per kg of product: o-xylene 0.962 kg,
ammonia 0.366 kg, natural gas 0.033 kg, steam 5.25 kWh, electricity 0.31 kWh, cooling 10.42 kWh,
wastewater 1.06 kg, fossil CO2 0.544 kg (0.418 from the reactor, 0.126 from the oxidiser).
- **One product, no co-product, no exported steam: no allocation** (library ADR 0056 and 0070;
  stated in lca/README.md). The o-tolunitrile returns inside the boundary.
- Links: o-xylene to p-xylene-1's o-xylene co-product (`product:OX`, the grade `phthalic-anhydride-1`
  uses too), ammonia to ammonia-1, steam to the shared steam-heat entry, power, cooling water and
  wastewater through process.yaml's slugs. Natural gas goes to the shared gas entry, the catalyst
  to a screening proxy by its components, the o-tolunitrile slip counts as NMVOC
  (`lci/mappings.yaml`). In this folder's own LCI (`lca/gaps.csv`) every background is a gap.
- Catalyst 0.5 kg and phosphate 1 kg per t of product: ASSUMED orders of magnitude, no open figure.
- Benchmarks (`benchmarks/nitrogen-organics.yaml`): o-xylene against SRC-2's yields; for ammonia no
  open plant figure was found.
- Recomputed by the test from yields and losses: o-xylene = 1250 kg/h product through the yields
  and recoveries; ammonia = nitrogen in the products, burnt ammonia and the slip.

## Method and dependency table

| quantity | method | provenance |
|---|---|---|
| o-xylene, air, fuel, ammonia, quench water | `specs:` SP-RATE, SP-NH3, SP-QW | calculated (cheme) |
| recycles S14 (filtrate), S19 (ammonia), S25 (organics), S27 (water) | `tears:` | calculated (cheme) |
| R101, R401 outlets, Q4, Q6 | conversion steps, ideal gas | calculated (cheme) |
| separators | `recovery:` (sourced or ASSUMED splits) | calculated (cheme) |
| Q1, Q2, Q5, Q7 to Q15; S2, S7, S8, S27, S31 temperatures | scripts/balance.py | assumed (script) |
| Q3 | ASSUMED lump | assumed |

## Core limits hit
- **L-1** No property package covers phthalonitrile with ammonia water, or an ammonium phosphate
  solution: quench, stripper and column are component splits.
- **L-2** A `recovery:` separator has no energy model: its duties come from scripts/balance.py.
- **L-3** No reactions in the quench: hydrolysis and carbonate formation are left out.
- **L-4** A mixer of streams in different phases or with a heat of solution has no energy balance.
- **L-5** NO is the only nitrogen oxide; no thermal NOx, no N2O.
- **L-6** Vacuum system, vents and dust filter are not modelled.

## Open inputs
Comparison with the oxygen/ammonia-loop variant (D-001); a plant's yields and utility figures; the
burnt carbon's split and the ammonia burnt; hydrolysis in the quench; phosphate solution vapour
pressures and the stripper design; NOx control; flammability at bed temperature with start-up and
shutdown; dust explosion and toxicity of phthalonitrile; catalyst inventory and attrition; the
product grade buyers of phthalocyanine pigments need; prices.
