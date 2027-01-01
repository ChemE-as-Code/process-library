# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
PMMA moulding compound by continuous bulk (mass) copolymerisation of methyl methacrylate,
issue ChemE-as-Code/process-library#1217. Concept stage: design basis, balanced BFD/PFD with the
recycle and the feeds solved by design specifications, a DWSIM model of the monomer recovery, an
independent balance script, an equipment list, a hand screening of the continuous reactors'
runaway and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA,
datasheets.

Starting point (2026-12-13): library `main` with the core pin 0168cdd (v1.17.0). The methyl
methacrylate comes from `processes/methyl-methacrylate-1`. Templates: `polystyrene-1` (the same
topology: bulk polymerisation, vacuum devolatilisation, monomer recycle with a purge) and
`acrolein-1` (a DWSIM simulation that states its scope). Requires cheme-as-code 1.17 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied (no table, figure or passage). "Read"
means the passage named was read in this work (Google Patents' machine text, search excerpts
where stated, the tables packaged in the `chemicals` Python package).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 3,968,059 A, K. Shimada et al. (Mitsubishi Rayon), priority JP 1974-02-04, granted 1976-07-06: Process for producing methyl methacrylate polymers, https://patents.google.com/patent/US3968059A/en | Examples 1 to 5: two stirred reactors at 150 and 170 C, 45 and 65 wt% polymer, residence 3.6 and 6.0 h, 88 parts MMA and 12 parts methyl acrylate, 0.3 parts t-butyl mercaptan, 0.0014 parts di-tert-butyl peroxide, devolatilising extruder at 250 C and 160 mmHg; Examples 6 to 9: vents at 160 mmHg / 250 C and 60 mmHg / 270 C; claims: at most 20 wt% comonomer (methyl, ethyl or butyl acrylate), separation at 200 to 290 C and 5 to 500 mmHg, oligomer removal from the recycled volatiles by partial condensation, low boilers 5 to 20 wt% of the volatiles, dimers below about 2 wt%, a purge of about 2 wt% of the polymer at 60 % conversion | read (Google Patents), patent, facts only | D-001, D-004, D-005, D-007, D-008 |
| SRC-2 | US 5,637,662 A, P. Relvini, F. Airaghi (Atochem Industriale), priority 1990-05-18, granted 1997-06-10: Process for the continuous bulk production of acrylic polymers, https://patents.google.com/patent/US5637662A/en | description and claims: MMA with up to 25 wt% of another C1 to C8 alkyl (meth)acrylate, reactor 120 to 160 C and up to 0.5 MPa, peroxide 0.001 to 0.1 wt%, molecular-weight modifier 0.1 to 1 wt%, devolatiliser 200 to 250 C and atmospheric to 1 kPa, volatiles condensed and recycled; Examples 1 to 3: 74 to 78.5 parts MMA with 1.5 to 6 parts methyl acrylate, dodecanethiol 0.2 parts, 120 C, 60 to 65 wt% polymer, devolatiliser 230 to 240 C and 3 kPa, residual volatiles below 0.3 % | read (Google Patents), patent, facts only; it adds a solvent (20 pbw) that this design does not use | D-004, D-005, D-007 |
| SRC-3 | US 9,938,225 B2, J.-L. Dubois, J.-F. Croizy (Arkema), priority 2008-05-30, granted 2018-04-10: Biomass-derived methyl methacrylate and corresponding manufacturing method, https://patents.google.com/patent/US9938225B2/en | Example 6: MMA with 0.38 % n-dodecyl mercaptan and 0.02 % of a peroxide, a stirred 1 L reactor at 160 C and 1 MPa, 2 L/h, about 50 mol% conversion, a degassing extruder, 99.5 % PMMA with 0.5 % monomer (the first 100 000 characters of the page were read; the extruder's temperature is not stated) | read (Google Patents), patent, facts only | D-004, D-007 |
| SRC-4 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment), each value with the method that gives it: normal boiling point and critical constants of `chemicals`; molar volume and heat of vaporization at Tb by DIPPR_PERRY_8E, liquid heat capacity at 298.15 K by CRCSTD (the CRC standard-state table), vapour pressure by DIPPR_PERRY_8E, ideal-gas heat capacity by JOBACK (Joback and Reid 1987), all of `thermo` | MMA and MA, CAS 80-62-6 and 96-33-3 | package output, single facts with the package named (library ADR 0037); no table or coefficient set copied | process/materials.yaml, scripts/pmma_balance.py, D-006 |
| SRC-5 | Mitsubishi Chemical, Methyl methacrylate product data, https://www.m-chemical.co.jp/en/products/departments/mcc/mma_pmma/product/1201253_9386.html | liquid heat capacity 1.89 J/(g K); heat of polymerisation 54.4 kJ/mol | read in a search excerpt only (not the page) | D-005, D-006 (cross-check of SRC-4's 1.91) |
| SRC-6 | Heats of polymerisation: Composites Part A (2017), Kinetics and temperature evolution during the bulk polymerization of methyl methacrylate for vacuum-assisted resin transfer molding (57.8 kJ/mol), https://www.sciencedirect.com/science/article/abs/pii/S1359835X17303809; arXiv 1311.5448 (DSC of methacrylate polymerisation, 54.2 +/- 2.7 kJ/mol), https://arxiv.org/pdf/1311.5448; NIST J. Res. 44 (1950) 221, Heats of polymerization (methyl acrylate 18.7 kcal/mol, about 78 kJ/mol), https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf | the values only | read in search excerpts, not the documents (the NIST PDF exceeded the fetch limit) | D-005 |
| SRC-7 | Wikipedia, Poly(methyl methacrylate), https://en.wikipedia.org/wiki/Poly(methyl_methacrylate) | CAS 9011-14-7; density 1.17 to 1.20 g/cm3; glass transition about 105 C | read in a search excerpt | process/materials.yaml, D-006 |
| SRC-8 | processes/methyl-methacrylate-1, acrylic-acid-1, methanol-1, asu-1 (this library) | the MMA feed (its product `product:MMAP`, pure stabilised MMA); the acrylic acid and methanol of the methyl acrylate proxy | library, internal | D-003, D-011 |
| SRC-9 | DWSIM 9.0.5 (the `cheme-dwsim:9.0.5` image), Peng-Robinson package, compound database | MMA (CAS 80-62-6) and ethyl acetate found; methyl acrylate (CAS 96-33-3) not in its database (listed 2026-12-13) | software output | D-012 |

Searched and not found openly (2026-12-13): a plant's specific energy and utility split for PMMA
moulding compound (the POL BREF has no PMMA chapter, the LVOC BREF none for the polymer), a rate
law and gel-effect model of the bulk polymerisation with its source read here, a measured heat
capacity of the PMMA melt between 400 and 550 K, the phase equilibrium of MMA over the PMMA melt
(Flory-Huggins parameters), the reactivity ratios of MMA and MA as read in an open source, a
residual-monomer specification of a moulding grade.

## D-001 Route and boundary (2026-12-13)

**Decided.** Continuous bulk (mass) free-radical copolymerisation of MMA with a small share of
methyl acrylate, followed by devolatilisation in an extruder with monomer recovery and recycle and
strand pelletising, for the moulding compound (pellets) rather than cast sheet. Boundary: MMA and
MA at the battery limit to pellets in the silos; the monomer recovery inside; initiator and chain
transfer agent as consumables of the LCI.

**Why.** US 3,968,059 A, US 5,637,662 A and US 9,938,225 B2 (SRC-1 to SRC-3) describe this route
as a continuous process with a stirred reactor, a devolatilising extruder and recycle of the
condensed volatiles. Rejected: suspension polymerisation (beads, a different grade and a water
effluent), cast sheet (batch cell casting, a product, not a moulding compound), a solvent
(US 5,637,662 A adds 20 parts of an acetate; it spares viscosity but needs a solvent loop, left
out), a tubular or plug-flow reactor (US 6,362,296 B1 and others, not read).

## D-002 Capacity, product and operating hours (2026-12-13)

**Decided.** 60 kt/a of pellets in 8000 h, 7.5 t/h (ASSUMED, one line). The product is a
copolymer of 95 wt% MMA and 5 wt% methyl acrylate units without additives, colourants, impact
modifier or lubricant. Stabilisers and compounding are outside the boundary. The assumed
throughput sets the equipment sizing basis. See D-014 for the site comparison.

## D-003 Feed (2026-12-13)

**Decided.** MMA is the product of `methyl-methacrylate-1` (SRC-8), taken as pure in the balance;
its MEHQ (tens of ppm) is neither in the balance nor removed (the radical initiator overcomes it
at these doses, ASSUMED). MA is bought, stabilised, and taken as pure. Both from storage at 298 K
and pumped to 800 kPa(a). The storage is not inert-blanketed: phenolic inhibitors need dissolved
oxygen (D-010).

## D-004 Comonomer, initiator and chain transfer agent (2026-12-13)

**Decided.** 5 wt% methyl acrylate in the fresh monomer, so 5.0 wt% MA units in the polymer (both
monomers convert by the same fraction, so the polymer takes the fresh feed's ratio). The two unit
types are separate components (PMMA, PMA, per repeat unit). Initiator di-tert-butyl peroxide at
0.003 parts per 100 of monomer and the chain transfer agent n-dodecyl mercaptan at 0.3 parts
(ASSUMED).

**Why.** SRC-1 allows up to 20 wt% of a comonomer (methyl, ethyl or butyl acrylate) and uses 12 %;
SRC-2's examples use 1.9 to 7.5 wt% of the monomer, the lower share of a moulding compound (the
acrylate units stop the polymer from unzipping when it is processed hot; stated from general
knowledge, not read from a source here). SRC-1 uses 0.0014 parts of the peroxide and 0.3 parts of
t-butyl mercaptan, SRC-2 0.003 and 0.2 parts of dodecanethiol, SRC-3 0.38 % dodecyl mercaptan.
The dodecyl mercaptan stays in the polymer as end groups (it is consumed by chain transfer); it
and the initiator are in `lca/lca.yaml` as consumables, not in the flowsheet: 0.3 wt% of the
monomer is below the balance's tolerance, which the product's mass (7.5 t/h) carries without them.
**Neglected:** the reactivity ratios (the methyl acrylate converts more slowly than the
methacrylate in a batch, which would enrich the recycle in MA and need a different fresh ratio;
the same conversion is ASSUMED), the initiator's decomposition products and the thermal initiation
of MMA.

## D-005 Reactors: conversion, temperature, pressure and heat (2026-12-13)

**Decided.** Two stirred reactors in series, liquid-full: R-101 at 423 K and 500 kPa(a) to 45 wt%
polymer (conversion 0.45 of its feed), R-102 at 443 K and 700 kPa(a) to 65 wt% (0.364 of its
feed, 0.65 over the train), the first and second stage of SRC-1's Examples 1 to 5 (150 and 170 C,
45 and 65 wt%). The pressures are above the monomers' vapour pressures at those temperatures (MMA
368 and 560 kPa, MA 627 and 945 kPa as pure liquids, `thermo` 0.6.1 DIPPR; the mixture's lies
between, and the polymer lowers it), so no vapour forms. The heat of polymerisation is 57.8 kJ/mol
of MMA and 78.2 kJ/mol of MA (SRC-6, ASSUMED, at 298.15 K; MMA's literature spread is 54 to 58),
removed by oil coils whose heat goes to cooling water: Q1 and Q2 are core's conversion duties (183
and 348 kW with the agitators' power). R-101 is the cooler of the two (the cold feed absorbs a
part), R-102's heat is the polymerisation of 20 percentage points of conversion.

**Why not more.** SRC-2 reaches 65 to 80 % in one reactor at 120 C with a solvent; without a solvent
the viscosity above about 65 wt% polymer makes the stirred reactor and its heat removal the
limit, which SRC-1 stops at. **Assumes.** The reactor volumes (25 and 35 m3) are ASSUMED residence
times of 2 and 3 h (half of SRC-1's pilot 3.6 and 6 h) without a rate law (L-1).

## D-006 Heat capacities (2026-12-13)

**Decided.** Constant liquid heat capacities at 298.15 K (MMA 191.2 and MA 158.8 J/(mol K), SRC-4;
the manufacturer's 1.89 J/(g K), SRC-5, agrees within 1 %), the polymers' taken equal to their
monomers' per repeat unit (ASSUMED; the glassy solid's is lower, the melt's higher). Core's
conversion model uses one value per component (L-2); between 300 and 545 K the true values rise,
so the sensible heats are underestimated by roughly 15 to 25 %.

## D-007 Devolatilisation, condensation, vent, recycle and purge (2026-12-13)

**Decided.** The solution is heated to 523 K in E-101 and enters a twin-screw extruder with two
vents: 21 kPa(a) (160 mmHg) at 523 K, where 92 % of the monomer flashes, and 8 kPa(a) (60 mmHg) at
543 K, where 93 % of the rest goes; about 0.30 wt% (3000 ppm) is left in the pellets. The vent
pressures and the barrel temperatures are those of SRC-1 (250 and 270 C; 160 and 60 mmHg); the
residual is that of SRC-2 (below 0.3 %) and SRC-3 (0.5 %); the recoveries are ASSUMED to meet it,
the same for MMA and MA (MA is more volatile, which the flash would favour). The second vent's
vapour is raised to 21 kPa(a) by a booster, mixed with the first's and condensed to 313 K on
cooling water in E-103 at 21 kPa(a); the receiver V-103 separates a vent of 0.02 % of the
monomer (ASSUMED, as polystyrene-1; DWSIM finds no vapour at 313 K and 21 kPa(a), so the figure
stands for the entrained vapour with the leak air, which no model here holds), the condensate goes
to the recycle tank T-201 and back to the reactor feed with a purge of 2 wt% of the pellets, 150
kg/h, 3.7 % of the condensate. The purge is a design specification (`purge`), solved together with
the recycle tear. **Why.** SRC-1 states a purge of about 2 wt% of the polymer at 60 % conversion
for 5 % impurities in the volatiles and 0.1 % in the fresh monomer: the low boilers (methyl
isobutyrate, methyl hydroxyisobutyrate, water) and the dimers that the polymerisation and the hot
extruder make would otherwise build up. **Not modelled (L-4):** these impurities, the dimers and
oligomers, and SRC-1's oligomer knock-out by partial condensation (its purpose is to keep the
recycle clean enough for a low-colour polymer); the recycle is therefore taken as pure monomer
here, which is optimistic.

## D-008 Heat supply and the condenser (2026-12-13)

**Decided.** Hot oil at 573/553 K (ASSUMED, 30 K above the second vent) from a natural-gas-fired
heater heats E-101 and the extruder barrel: Q3 = 505.6 kW (`scripts/pmma_balance.py`): the solution
from 443 to 523 K, the melt on to 543 K, the monomer of the two vents evaporated at the vent
temperature (Kirchhoff path from the normal boiling point with the ideal-gas heat capacity, since
Watson's correlation is undefined above MMA's critical temperature of 540.3 K, which the second
vent exceeds), less 80 % of the extruder's 500 kW of work, ASSUMED to end in the melt. The condenser
duty Q4 (759.4 kW) and the booster's outlet temperature (586 K, 528 K after mixing) are DWSIM's (D-012); the
script's ideal-gas path gives 784 kW (3 % higher: the mixture's heat of vaporization and PR's
liquid enthalpy differ). The plant's energy balance (script) is left open by 244.5 kW, the power
that ends in no modelled sink (the extruder's remaining 100 kW, drive losses, vacuum pumps,
conveying); nothing is unexplained.

## D-009 Pelletising, power and utilities (2026-12-13)

**Decided.** The melt goes through a gear pump to a strand die, a water bath (cooled on cooling
water, Q5 = 1026.8 kW: the melt from 543 to 323 K plus 90 % of the pump's, cutter's and bath
pump's work), a strand pelletiser, an air dryer, conveying and packing. The bath's make-up and the
dust are not in the balance. Powers (ASSUMED, no open specific energy read): R-101 60 kW and R-102
90 kW including the pumps (agitators of viscous charges at about 2 kW/m3), the extruder at 0.067
kWh/kg of melt (500 kW) with the gear pump (100 kW), the vacuum booster 7.5 kW (DWSIM), and 190 kW
for the pelletiser (45), the bath pump (25), the dryer blower (30), conveying (40), packing (10)
and the liquid-ring vacuum pumps (40). Total 0.126 kWh/kg of electricity, 0.067 kWh/kg of hot oil
heat, 0.309 kWh/kg to cooling water (298/308 K, ASSUMED).

## D-010 Hazards of the continuous reactors (2026-12-13)

**Screened by hand, not studied.** The monomer's heat of polymerisation would heat the reactors'
contents adiabatically by 171 K (R-101's syrup, 55 % monomer) and 109 K (R-102's, 35 %) if the
monomer left in them polymerised (`scripts/pmma_balance.py`, with the polymer's heat capacity),
beyond the monomers' boiling points at their pressures. MMA bulk polymerisation shows a gel effect
(Trommsdorff) that raises the rate suddenly at high conversion, and a loss of cooling or agitation
is the runaway case; both reactors need independent cooling, an inhibitor shot or dump, and a relief
to a catch tank, sized in basic engineering. The phenolic inhibitor of MMA and MA needs dissolved
oxygen, so their tanks are air-blanketed, not nitrogen-blanketed, and the vapour spaces stay out of
the flammable range (MMA's flammability limits are not read here). Vapour condensers of MMA
foul with polymer: inhibitor sprayed in at E-103. The thermal runaway of a similar bulk MMA
polymerisation is discussed in the literature (an initiator study read in a search excerpt only,
heats of 55 to 95 kJ/mol); none of it is used. Open: HAZOP, relief sizing, rate law (issue to
be raised).

## D-011 LCA (2026-12-13)

**Decided.** A preliminary gate-to-gate foreground inventory per kg of pellets (`lca/lca.yaml`,
boundary `cradle-to-gate` so that unmapped feeds stay open, as polystyrene-1). The MMA links to
`methyl-methacrylate-1`; the methyl acrylate to a new shared estimate proxy `methyl-acrylate` in
`lci/mappings.yaml` (acrylic acid from `acrylic-acid-1`, 0.8377 kg per kg, and methanol, 0.3722
kg per kg, stoichiometric esterification; it leaves out the esterification's losses, catalyst,
energy and the water's treatment and so is low by an unknown amount); the hot oil's heat to
`heat-natural-gas`; the initiator and the chain transfer agent to the shared
`specialty-organic-additive` (a generic organic chemical by mass, ASSUMED: no library process makes
them); electricity and cooling water by their shared entries; the purge and the vent to
`incineration-c60` and `thermal-oxidation-c60` (60 wt% carbon). The initiator and the mercaptan
carry no composition, so the element balance of the dataset is not assessable for them (info only).

**Amendment (2026-12-13).** acrylate-esters-1 joined the library in the same pull request, and its
methyl case makes methyl acrylate (99.995 wt% with 15 ppm MEHQ) from acrylic-acid-1 and
methanol-1 with the losses, heat and power of a real train. The methyl acrylate now links to that
case's dataset (`lca/mappings.yaml`, kg for kg) instead of the stoichiometric estimate proxy, which
was removed from `lci/mappings.yaml` as pmma-1 was its only user.

## D-012 DWSIM model of the monomer recovery (2026-12-13)

**Decided.** `process/simulation.yaml`: DWSIM 9.0.5 with Peng-Robinson solves the vacuum booster
K101, the mixer M201, the condenser E103 (outlet 313.15 K), the receiver V103 (an isothermal flash at
313.15 K and 21 kPa(a)) and the purge splitter X201 (fraction from the design specification).
The reactors, the preheater, the extruder's vent flashes and the pelletiser are excluded: they hold a
copolymer melt with monomer, for which no property package here has a polymer-solution model, and
the PMMA and PMA lumps are not compounds. The vapours S7 and S9 enter as feeds with their
propagated flows and temperatures. **Results** (`process/simulation-run.json`): booster 7.5 kW
(shaft 6.8 kW at 55 % isentropic and 90 % drive efficiency, ASSUMED), condenser 759.4 kW, mixed
vapour 528 K, no vapour in the receiver at 313 K and 21 kPa(a) (so the vent is not a simulation
result), energy closure 4e-5 kW. **Substitutions.** Methyl acrylate is not in DWSIM's database
(SRC-9): ethyl acetate (normal boiling point 350.2 K against 353.25 K, 88.1 against 86.09 kg/kmol)
stands in for it, so 5 wt% of the monomer is represented approximately; the Peng-Robinson package,
not benchmarked for methacrylates, with zero binary parameters for a near-ideal pair of esters.
The run is a cross-check of the script and of the flowsheet's assumed recoveries, not evidence for
the property model. It leaves two `cheme.process-sim-deviation` warnings: the vent's composition
(the vent's 0.8 kg/h are ASSUMED and the simulated vapour is nil).

## D-013 The Aspen Plus cross-check (2026-12-19)
An Aspen Plus V14 model of the simulated part (`process/aspen/pmma-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds what D-012 simulates and no polymer: the booster compressor K-101, the mixer M-201, the condenser E-103 (outlet 313.15 K), the receiver V-103 (isothermal flash at 313.15 K and 21 kPa(a)) and the purge splitter X-201; Peng-Robinson (PENG-ROB) on both sides. The vapour streams S7 and S9 are the model's feeds, as in DWSIM.

Hand edits to the draft: the aliases. The draft stopped on the polymer units and flagged the formulas of the monomers (core#578 applies): the bare formula `C5H8O2` resolves silently to ethyl acrylate (372.3 K), not methyl methacrylate. Probed at 101.3 kPa by boiling point and by name: methyl methacrylate is `METHYL-METHACRYLATE` (372.5 K; 373.5 K measured) and methyl acrylate `METHYL-ACRYLATE` (353.8 K; 353.7 K measured; the same compound as `C4H6O2-2`). The two polymer units PMMA and PMA carry no flow in the simulated part, so they are in the model with a hand-written `PROP-DATA` of molecular weights only (100.117 and 86.090 per repeat unit; core#584, as tdi-1). The model ends with no error and no warning.

Temperatures, pressures and the condenser outlet are authored by the case, so the check tests the booster, the mixing and the condensation duty. Of 35 values compared, one is listed. Listed differences (ADR 0113):
- S18 (V-103 vent): 0.8 against 0 kg/h (-100 %). **Property data** (or the flash tolerance of DWSIM), cause established in part: a hand calculation with thermo 0.6.1 gives the pure vapour pressures at 313.15 K as 10.5 kPa (methyl methacrylate) and 22.8 kPa (methyl acrylate), so the bubble pressure of the 94:6 mole mixture is about 11 kPa, below the receiver's 21 kPa(a): the stream is a subcooled liquid and Aspen gives no vapour. DWSIM's 0.8 kg/h (0.02 % of the recovered flow, D-012) has no support in this estimate; the cause in DWSIM is not found. Not critical: the vent carries 0.8 kg/h of monomer, no equipment is sized from it, and the vacuum system is sized on the air leak, which neither model carries. The composition of S18 is not read back (it does not exist in Aspen), as the mapping notes.
- Everything else agrees: Q4 (E-103) 758.5 against 759.4 kW (-0.1 %), P3 (K-101) +0.1 %, S10 +0.3 K, S16 +0.03 K, compositions within 3e-07. The nearly exact agreement follows from the case authoring T, P and duty everywhere: the check tests the mixing, the booster and the condenser, not the vapour-liquid equilibrium of the receiver beyond the vent.

Open: none. The tracker is #1942.
## D-014 Feed grade, saleable product and deployment evidence (2026-12-31, #1217)

**Feed.** Accept pure, stabilised MMA from `methyl-methacrylate-1` at the gate
([MMAP stream](../methyl-methacrylate-1/process/flowsheet.yaml), `product:MMAP` in
[lca/mappings.yaml](lca/mappings.yaml)). The balance treats it as pure. MEHQ identity and
dose in D-003 are ASSUMED for this feed. Supplier impurity and inhibitor limits remain OPEN.
The same mapping already links `feed:SC` to the methyl case of `acrylate-esters-1` (D-011).
The ethyl acetate substitution applies only to the DWSIM recovery model.

**Saleable product.** Target unmodified PMMA moulding pellets. The polymer contains
95 wt% MMA and 5 wt% methyl acrylate units (ASSUMED, D-004). The roughly 0.3 wt% residual
monomer in finished pellets is a model result from the assumed vent splits (D-007).
As a commercial comparison, [Petro Rabigh](https://www.petrorabigh.com/en/OurProducts/Polymer/Pages/Poly%20Methyl%20Methacrylate%20PMMA.aspx)
reports a Vicat softening temperature of 109 °C for its MH grade. Its comonomer content
is undisclosed on that page, so this design makes no claim to meet the MH specification.
Commercial release limits for residual monomer and melt flow remain OPEN. Include recovery,
strand pelletising, cooling, drying and transfer to silos. Exclude monomer manufacture,
sheet casting, downstream sheet extrusion and suspension bead production.

**Scale.** The [plant records and operator sources](../../deployments/pmma.yaml) put the
ASSUMED 60 kt/a line 20% above both Jurong Island's 50 kt/a of SUMIPEX resin and Petro
Rabigh's 50 kt/a of PMMA, and 50% above SAMAC Jubail's 40 kt/a of PMMA. These capacities
cover site products across grades. Only Jurong confirms continuous bulk MMA polymerisation.
The exact recipe, reactor train and capacity per line remain OPEN at all three sites.
The [Mitsubishi Rayon Daesan announcement](https://www.m-chemical.co.jp/news/mrc/p11/110224.html) could not be opened and remains OPEN.

## Core features used and limits hit

- Conversion reactors writing their duties (core ADR 0059), component separators with a specified
  recovery, design specifications for a feed and a purge split with a recycle tear (ADR 0070),
  `cheme process simulate` with excluded steps (feeds from excluded steps into the simulated
  part).
- **L-1** No rate law, no gel effect, no molar-mass distribution: reactors are conversion steps.
- **L-2** One constant liquid heat capacity per component.
- **L-3** No polymer-solution phase equilibrium: the extruder's vents are specified splits; core
  has no property package for methacrylates or polymers (`property_method` is a placeholder).
- **L-4** No impurities, dimers or oligomers and no oligomer knock-out in the recycle.
- **L-5** DWSIM's database lacks methyl acrylate (ethyl acetate stands in) and the polymer.

## Open inputs

- A plant's specific energy and utility figures for PMMA moulding compound (a BREF or a paper).
- Reactivity ratios and a rate law with the gel effect; reactor sizing on them.
- Impurity and dimer build-up and the oligomer knock-out of SRC-1; their effect on the purge.
- HAZOP of the reactors, relief sizing, P&IDs, layout, TEA, datasheets (later stages).
