# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
High-impact polystyrene (HIPS) by continuous bulk polymerisation of styrene with dissolved
polybutadiene, issue ChemE-as-Code/process-library#1515, coverage entry not ranked yet (ADR
0073). Concept stage: design basis, balanced BFD/PFD with the feeds, the purge and the recycle solved by design
specifications, an independent balance script, equipment, line and instrument lists, a hand screening of the
reactors' runaway and a preliminary gate-to-gate LCI. No P&IDs, layout, HAZOP, TEA or datasheets.
The decisions were made by an AI agent (Claude Opus 5.6) under the maintainer's brief and are
unreviewed. Values marked ASSUMED are choices of this study, not licensor or plant data.

The plant type is that of `processes/polystyrene-1` (general-purpose polystyrene, GPPS). Its
structure and method for the diluent, purge, devolatilisation, heat supply and pelletising are
reused here with reference to its decisions; that folder is not changed.

## Source register

Facts are restated in our own words; no table, figure or passage is copied. "Read" means the
passage named was read in this work.

| id | source | locator and what it gives | access |
|---|---|---|---|
| SRC-1 | European Commission JRC (2007) Reference Document on Best Available Techniques in the Production of Polymers (POL BREF), https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf | Section 4.1.2 (p. 70): HIPS a two-phase polymer, rubber particles of 0.5 to 10 um with polystyrene inclusions. Section 4.2.1 (pp. 72-74): about 710 kJ/kg released; antioxidant needed with rubber; mineral oil 0 to 8 %; low/medium-cis and high-cis polybutadiene; up to 15 % rubber in the product. Section 4.2.3 (pp. 78-80, Tables 4.6, 4.7): 35 kg bales ground to chips of 1 to 2 cm, dissolved in styrene under strong agitation (up to 120 t); stirred tanks (atmospheric or below) and/or plug-flow reactors (up to 1 MPa) of 3 to 50 m3 at 110 to 180 C, no catalyst or peroxides, up to 10 % ethylbenzene, 60 to 90 % conversion; one or two devolatilisers at 220 to 260 C below 40 mbar; monomer recycle with a purge. Section 4.3.2 (p. 86, Table 4.12) and section 13.3 (pp. 262-264, Table 13.7), per t of HIPS: styrene 0.915 (up to 1.020) t, rubber 0.07 (0.12) t, mineral oil 0.02 (0.06) t, additives 0.005 t, energy 1.48 (1.80) GJ, process water 0.519 t, nitrogen 0.010 t, cooling water 50 (100) t, VOC 85 g (up to 1000), wastewater 0.8 t, hazardous 0.5 and non-hazardous waste 3 kg | read 2026-12-24 in the Internet Archive's copy of that URL (the JRC site was down); EU publication, reuse with acknowledgement, facts only |
| SRC-2 | US 4 451 612 A, J. C. Wang, M. R. Stepanian (Mobil Oil), priority 1980-09-22, published 1984-05-29, https://patents.google.com/patent/US4451612A/en | Description and Example 1: 8.0 parts of diene rubber, 1.0 of mineral oil, 0.30 of two antioxidants and 90.7 of styrene per 100, with 10 parts of ethylbenzene, no initiator; dissolving 3 to 4 h; a prepolymeriser with cooling coils at 260 F (400 K) holding 34 wt% solids, 117 gal at 24 gal/h; a tower second stage, 119 gal, up to about 160 C; heating to 220 to 230 C; one flash at 10 to 50 mm Hg; monomer and solvent condensed for re-use | read (Google Patents); patent, facts only |
| SRC-3 | US 3 945 976 A, J. L. McCurdy, N. Stein (Standard Oil), priority 1968-09-30, published 1976-03-23, https://patents.google.com/patent/US3945976A/en | Rubber in quarter-inch cubes dissolved at 95 F (308 K) in about 8 h; feeds of 6.5 wt% polybutadiene, 3 to 4 wt% mineral oil and 0.4 wt% antioxidant; three stirred plug-flow reactors, 10 to 35, 35 to 60 and more than 95 wt% polymer at their outlets; devolatilisation at 25 mm Hg and 437 F; below 0.5 % residual monomer | read (Google Patents); patent, facts only |
| SRC-4 | `chemicals` 1.5.2 and `thermo` 0.6.1 through processes/polystyrene-1 (its SRC-4 names the method behind each value) | heat capacities, heats of vaporization, critical temperatures, vapour pressures of styrene and ethylbenzene | open-source packages, single values, not open data (library ADR 0037) |
| SRC-5 | processes/styrene-1, polybutadiene-1, polystyrene-1, asu-1, di-tert-butyl-dicarbonate-1 (this library) | the feeds and their composition; the heat capacities ASSUMED there for rubber, antioxidant and mineral oil; GPPS for comparison | library |
| SRC-6 | Polystyrene and Styrene Copolymers, Ullmann's Encyclopedia of Industrial Chemistry, https://doi.org/10.1002/14356007.a21_615.pub2, sections 1.2 and 1.3.2 | the issue's pointer to the route | not read in this work; licensed, no value or text taken |

Searched and not found openly (2026-12-24): a rate law of styrene polymerisation in the presence
of rubber with its source read here, the electricity of rubber grinding and dissolving, a plant's
split of electricity and heat, a measured heat capacity of the HIPS melt, a residual-monomer
specification of a HIPS grade.

## D-001 Route and boundary (2026-12-24)
Decision: continuous bulk polymerisation initiated by heat, in the train SRC-1 (section 4.2.3)
and SRC-2 describe: rubber grinder X-101, batch dissolvers with a feed tank D-101, a high-shear
stirred prepolymeriser R-101 through phase inversion, three plug-flow towers R-102, heating and
two vacuum stages (E-101, V-101, V-102), condensation and recycle with a purge (E-103, V-103,
T-201), underwater pelletising (P-201, X-301). Gate to gate, from the feeds and utilities to the
pellets at the silos, the off-spec polymer, the purge, the vent and the water purge.
Reason: SRC-1 names this route for HIPS; three quarters of it is polystyrene-1's plant, so what
is new is the rubber section and the prepolymeriser.
Rejected:
- bulk-suspension (prepolymerisation in bulk, finishing in water): named by the issue as still
  used; a batch process with a water phase, suspending agents and bead drying, and no open plant
  quantities were read. **Not covered.**
- transparent styrene-butadiene block copolymers by anionic polymerisation: another chemistry
  and product. **Not covered.**
- blending rubber into finished polystyrene: SRC-1 calls it the early, much less effective way.
- peroxide initiation (SRC-1: none or peroxides): it helps grafting, which is not modelled; both
  patents' examples run without it.
- a second dataset or case in polystyrene-1: the product, feeds and first section differ.

## D-002 Capacity, product and operating hours (2026-12-24)
Decision: 60 kt/a of pellets (S18) in 8000 h, 7.5 t/h, ASSUMED: one line whose reactors stay
inside SRC-1's 3 to 50 m3 for HIPS (GPPS: 5 to 120 m3), hence smaller than polystyrene-1's 100
kt/a. The product holds 7 wt% polybutadiene (SRC-1: 0.07 t/t).
Result: 90.64 wt% polystyrene, 7.00 % polybutadiene, 2.00 % mineral oil, 0.30 % antioxidant and
568 ppm of volatiles sum to 100 %.
Assumptions: a medium-impact composition; no grade, impact strength or melt flow rate is claimed.

## D-003 Feeds (2026-12-24)
Decision: styrene is styrene-1's product as polystyrene-1 takes it (99.85 wt%, rest
ethylbenzene). The rubber is polybutadiene-1's high-cis grade, one of the two kinds SRC-1 names,
counted here as pure polybutadiene; the bale's 0.6 wt% of water, hexane and antioxidant is
counted in the LCI link (D-011), not in this balance, where it would add about 1.6 kg/h of water
and hexane. White mineral oil 2 wt% (SRC-1: 0.02 t/t), lumped as C28H58. Antioxidant 0.3 wt%
(SRC-2: 0.30 parts per 100; SRC-3: 0.4 wt%), BHT as the stand-in.
Result: 6859.1 kg/h of styrene feed, 526.6 of rubber, 150.5 of oil, 22.6 of antioxidant.
Rejected: styrene-butadiene rubber: also used (SRC-2, SRC-3), but the library has no producer.
Assumptions: the grade of a real antioxidant (higher molar mass, less volatile than BHT); zinc
stearate, chain transfer agent and dye left out (SRC-1: additives 0.005 t/t in all).

## D-004 Rubber solution, diluent and purge (2026-12-24)
Decision: two batch dissolvers in turn and a feed tank, carried as their continuous average
(D101). The solution (S7, 10 369 kg/h) holds 5.08 wt% rubber, inside SRC-1's up to 15 %, and 7
wt% ethylbenzene (spec `purge`, ASSUMED as polystyrene-1 D-004; SRC-1 up to 10 %, SRC-2 about 9
%). No ethylbenzene is bought: the purge, 1.250 % of the condensate or 35.6 kg/h, takes out what
the styrene brings. The solution leaves at 308.4 K: the feeds and the recycle mixed, plus 90 % of
the dissolvers' power (scripts/hips_balance.py), the 308 K at which SRC-3 dissolves.
Reason: the diluent keeps the viscosity of a rubber solution manageable; the purge is also the
exit of oligomers, which are not modelled.
Assumptions: heat of dissolution neglected; no polymerisation in the dissolvers (cold, inhibited).

## D-005 Reactors: conversion, conditions and heat (2026-12-24)
Decision: two conversion steps with SRC-1's heat of polymerisation, 710 kJ/kg:
- R101 at 400.15 K (SRC-2) and atmospheric pressure converts 34 % of the styrene: 34.4 wt% of
  polymer and rubber in S8, SRC-2's 34 %. The conversion is chosen for that. The bubble pressure
  is 62.7 kPa by Raoult's law (58.5 to 61.7 with a Flory-Huggins activity, chi 0 to 0.5
  ASSUMED), so it does not boil, unlike polystyrene-1's reactor: coils and jacket cool it.
- R102 converts 64 % of the rest, up to 433.15 K at the last outlet (SRC-2: up to about 160 C),
  liquid-full at 400 kPa(a), above its 157 kPa bubble pressure. S9 holds 70.8 wt% of polymer and
  rubber.
Overall 76.2 % (SRC-1: 60 to 90 %). Heat, kW:

| section | polymerisation | agitation | taken up by the stream | to cooling water |
|---|---|---|---|---|
| R-101 | 599.7 | 90.0 | 464.6 | 225.2 (Q1) |
| R-102 | 745.1 | 60.0 | 167.1 | 638.0 (Q2) |

The cold feed takes 77 % of the prepolymeriser's heat of polymerisation. Q1 and Q2 are core's
(ADR 0059); the script gives the same.
Sizes (ASSUMED residence times): R-101 38 m3 of liquid in 48 m3, 3.5 h (SRC-2: 3 to 3.5 h, its
example 4.9 h); three towers of 18 m3, 4.9 h (SRC-2's example 5.0 h).
Limitation: **grafting, gel content, rubber particle size and phase inversion are not modelled**
(L-1). R-101 is placed so that the solution has passed phase inversion when it leaves, as SRC-2
does, but the flowsheet does not show that it has. Grafting and crosslinking join units already
counted: no effect on the mass or element balance; their heat is neglected.

## D-006 Heat capacities (2026-12-24)
Decision: constant liquid heat capacities, as polystyrene-1 D-006: styrene and polystyrene 1.747,
ethylbenzene 1.726, polybutadiene 1.90, mineral oil 2.0, antioxidant 2.0 kJ/(kg K); the
polymer's, rubber's, oil's and antioxidant's are ASSUMED (process/materials.yaml).
Assumptions: they rise with temperature, so sensible heats up to 503 K are low by roughly 15 to
25 % (polystyrene-1's estimate).

## D-007 Devolatilisation, condensation and vent (2026-12-24)
Decision: 503.15 K (SRC-2: 220 to 230 C; SRC-1: 220 to 260 C), V-101 at 4 kPa(a) and V-102 at 1
kPa(a) (SRC-1: below 40 mbar), as component separators: 97 % of the volatiles to V-101's vapour,
1.12 wt% left, then 95 % of the rest, 568 ppm left (424 ppm styrene; SRC-3: below 0.5 %).
Vapours condensed at 313 K and recycled; the vacuum vent takes 0.02 % of them, 76 g/t, of the
order of SRC-1's 85 g/t of VOC, which is after treatment.
Reason: polystyrene-1's section, 10 K colder because the rubber limits the temperature.
Check: Flory-Huggins at high dilution gives equilibrium residues of 1190 to 1970 ppm in V-101 and
300 to 490 ppm in V-102 (chi 0.5 to 0, ASSUMED): the specified ones lie above, so they are not
excluded, but V-102 has little margin.
Assumptions: the recoveries; no rubber, oil or antioxidant in the vapour. A light oil and BHT
partly evaporate at 503 K and 1 kPa and would build up in the recycle until the purge took them.

## D-008 Heat supply, condenser and the plant's energy balance (2026-12-24)
Decision: hot oil at 553/533 K from a gas-fired heater. Q3 589.4 kW: the solution heated from 433
to 503 K and all volatiles evaporated (V-102's jacket lumped in). Q4 566.8 kW: the vapours cooled
as ideal gas and condensed at 313 K. Method as polystyrene-1 D-008.
Energy balance (liquids at 298.15 K the reference): in 2460.2 kW (electricity 526.0, hot oil
589.4, polymerisation 1344.8), out 2299.3 kW (cooling water 2093.9, products 205.4). The 160.9 kW
left are explained: 231.1 kW of electricity that no modelled sink takes (grinder, vacuum system,
dryer, conveying, packing, drive losses), less 70.2 kW by which Q4's path exceeds Q3's for the
same vapour (D-006).
Assumptions: heat losses neglected; tower heat (about 430 K) not recovered.

## D-009 Finishing, water, waste and electricity (2026-12-24)
Decision: underwater pelletising as polystyrene-1 D-009, Q5 663.9 kW; process water 0.519 kg/kg
(SRC-1), leaving as the water purge; 0.3 % of the melt leaves as off-spec, scrap and sweepings
(S19, 22.6 kg/h), SRC-1's 3 kg/t of non-hazardous waste ASSUMED to be all polymer. Electricity 526
kW, all ASSUMED: grinder and conveying 45, dissolvers and feed pump 35, R-101 90, towers 60,
vacuum 75, gear pump 66, pelletising, drying, conveying and packing 155.
Assumptions: the finishing powers scale from polystyrene-1's; the grinder's has no open source.

## D-010 Hazards of the continuous reactors (2026-12-24)
Decision: a hand screening, as polystyrene-1 D-010. If cooling failed and the remaining styrene
polymerised, R-101's content would rise 230 K (from 400 to 630 K), R-102's outlet 83 K, the
rubber solution itself 348 K. Two differences from polystyrene-1: R-101 does not boil in normal
operation, so it is tempered only once it is hot enough to boil at its relief pressure; and the
dissolvers hold about 40 t each of styrene with rubber at 308 K, a large inventory whose
inhibitor needs oxygen while its blanket is nitrogen.
Findings for basic engineering: relief of R-101 and the towers for viscous two-phase flow to a
catch tank; feed stop and inhibitor injection on high temperature and on loss of cooling or
agitation; inhibitor and oxygen level of the dissolver blanket; dissolver temperature and time
limits; rubber and pellet dust (grinder, conveying) as dust-explosion cases; the hot oil at 553 K
near styrene, whose flash point is 303 K and autoignition temperature 763 K (polystyrene-1 SRC-4).
Assumptions: the rises are ceilings with D-006's heat capacities, no rate law.

## D-011 Registry identity and LCA (2026-12-24)
Decision (identity): a registry entry of its own, `high-impact-polystyrene`, kind mixture, not a
grade of `polystyrene`. docs/registry.md defines a grade as the same substance in a state and
purity, inheriting its substance's formula; this product holds 9 % of rubber and oil that C8H8
does not describe, and it does not replace GPPS kg for kg. As two slugs, polystyrene-1 stays the
only producer of `polystyrene`, so no consumer's link becomes ambiguous. No market: no library
process consumes it and the build asks for none.
Decision (LCI): preliminary, gate to gate per kg of pellets, one product, no allocation
(lca/lca.yaml). Links (lca/mappings.yaml): styrene to styrene-1, rubber to polybutadiene-1 at
its polybutadiene content (`content`, library ADR 0043), hot oil to heat from natural gas,
nitrogen (0.010 kg/kg, SRC-1) to asu-1; electricity, cooling water, process water and mineral oil
through the shared entries; the antioxidant ASSUMED the generic organic chemical. Wastes:

| waste | per kg | decision |
|---|---|---|
| off-spec polymer S19 | 3.0 g | cut-off at the point of material recovery, no credit |
| recycle purge S25 | 4.7 g | incineration, with its fossil carbon |
| vacuum vent S23 | 76 mg | thermal oxidation |
| pelletiser water S20 | 0.519 kg | wastewater treatment |

Assumptions: the mineral oil's shared entry is a proxy by a Group II base oil (its refining to
white oil not counted). Not estimated, declared as exclusions: fugitives, the vents of the
dissolvers, reactors and tanks, dust. Hazardous waste (SRC-1: 0.5 kg/t) is not in the inventory.

## D-012 Comparison with polystyrene-1 and the POL BREF (2026-12-24)

| per t of pellets | this entry | polystyrene-1 | BREF HIPS (SRC-1) |
|---|---|---|---|
| styrene feed, t | 0.915 | 1.006 | 0.915 to 1.020 |
| styrene fed per t of polystyrene made, t | 1.004 | 1.005 | - |
| rubber, t | 0.070 | - | 0.07 to 0.12 |
| electricity, kWh | 70 | 53 | - |
| hot-oil heat, kWh | 79 | 83 | - |
| electricity and heat, GJ | 0.54 | 0.49 | 1.48 to 1.80 |
| cooling water, t (10 K rise) | 24 | 25 | 50 to 100 |

- Monomer: the styrene follows from a product composition set from the BREF's own table, so its
  agreement (0.9145 against 0.915) is close to construction; the losses are this entry's: styrene
  in the purge 3.5, off-spec polymer 2.7 (as polystyrene), residual monomer 0.4 and vent 0.06 kg/t.
- Energy: 0.05 GJ/t above polystyrene-1, by the grinder, dissolvers and stronger agitation on a
  smaller line, less a little heat: 10 K colder devolatilisers and 12 % less recycled monomer per t. The
  BREF's step from GPPS to HIPS is larger, 0.4 GJ/t.
- Both entries are at a third to a half of the BREF. They count the line's drives and the heat
  absorbed; not the heater's losses, utility systems, tracing, start-ups, HVAC or buildings, and
  the BREF does not say how it adds fuel and power. The difference is not resolved here.
- Water and nitrogen are the BREF's by construction. Wastewater 0.519 t against 0.8: cleaning and
  other sources are not in this concept.

## D-013 Line and instrument lists at concept (2026-12-25)
Decision: both lists are filled as far as a flowsheet without P&IDs carries them, as the plan of
#1515 asks.
- piping/line-list.yaml: 21 lines, one for each material stream that runs in a pipe between two items
  or to the battery limit, with service and ends; 18 of them with a first-pass DN. Four streams have no
  line (S3 bales, S6 dosed solid, S10 inside E-101 and V-101, S19 scrap); three lines have no DN
  (S4, S18, S23), because the conveying and leak air that sets it is not modelled.
  scripts/line_sizes.py calculates the DN and fails when the list or its stream coverage differs.
- control/instrument-list.yaml: 53 functions, those that the five specifications, the operating
  point, the product limits and D-010's findings ask for.
Assumptions (velocities, all ASSUMED): vapour under vacuum 40 m/s with ideal-gas density; monomer
and water 1.5 m/s pumped and 0.6 m/s by gravity; mineral oil 0.5 m/s; polymer solutions 0.3, 0.2
and 0.1 m/s from the dissolvers to E-101; melt 0.05 m/s, 0.1 m/s behind the gear pump. The polymer
lines' sizes are indicative: a pressure-drop calculation needs the viscosity (L-2).
Left to the P&IDs, because nothing in the design fixes them yet: utility lines, the pumps the
equipment list does not hold (feed, transfer, condensate, recycle), pressure classes, materials,
insulation and tracing; local instruments, relief devices, loops and set points; trips, which the
instrument list only proposes for the HAZOP (control/cause-effect.yaml stays empty).

## Balance method

`cheme process propagate` solves the flowsheet: five specifications (pellets, rubber, oil,
antioxidant, ethylbenzene) with the recycle torn at S2. `scripts/hips_balance.py` solves the same
plant independently and supplies S7's temperature and Q3 to Q5. C, H, O and total mass close
within 0.001 % (the issue asks for 0.1 %). No simulator was run.

## Limits

| id | limit | effect here |
|---|---|---|
| L-1 | No model of grafting, gel content, particle size, phase inversion or crosslinking (core has none) | no product property (impact strength, gloss, gel, swelling, melt flow) is claimed; agitation and conversion in R-101 are not shown to be sufficient |
| L-2 | No polymerisation rate law read; no viscosity | conversions ASSUMED, volumes from the patents' residence times, agitator powers ASSUMED |
| L-3 | No property package for styrene, ethylbenzene or polymers, no polymer-solvent equilibrium | recoveries specified, only bounded by hand (D-007) |
| L-4 | Constant liquid heat capacities; separators and coolers write no duty | D-006; Q3 to Q5 from the script |

## Open inputs

The grade (rubber type and content, oil, antioxidant, residual monomer); a rate law with rubber
present; the prepolymeriser's agitation and the phase-inversion conversion; the melt's heat
capacity; the electricity of grinding and dissolving; the relief and inhibitor design of D-010;
the site.
