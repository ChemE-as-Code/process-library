# Design decisions

Acrolein by the single-stage catalytic partial oxidation of propylene, issue
ChemE-as-Code/process-library#826 (priority P1: the acrolein feed of dl-methionine-1, 0.388 kg
per kg of methionine, had no library producer). Concept stage: route and boundary, design
basis, balanced BFD/PFD, DWSIM model of the gas section, recovery duties from a balance script,
hazard decision, preliminary gate-to-gate LCI. One entry per decision: what was decided, why,
what was rejected, what it assumes. The numbers live in the YAML files (`process/*.yaml`,
`lca/lca.yaml`) and `scripts/`; this file keeps the reasons. Run of 2026-12-12 with
cheme-as-code 1.17.0 (the library's pin).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents,
PubChem, the IARC monograph (as summarised by a search result: the NCBI page refused the
automated fetch) and the open `chemicals`/`thermo` packages. The encyclopedia chapters on
acrolein (Ullmann's, Kirk-Othmer; licensed) were not read and nothing in this folder is taken
from them. Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | BASF, US 5,821,390 A (1998) "Catalytic gas-phase oxidation of propene to acrolein", https://patents.google.com/patent/US5821390A/en | description; Examples A and B | first 100 000 characters (Google Patents) | single-stage multitubular reactor with salt cooling; feed 5.4 vol% propene, O2/propene 1.7 to 2.3 (preferred), 1 to 3 bar; Example A: predetermined 95 mol% conversion with 90 mol% acrolein selectivity; 15 700 tubes of 25 mm with 2.7 m of catalyst for 40 960 m3(STP)/h; space velocity 1500 to 2500 1/h preferred (D-004, D-005, D-014) |
| SRC-2 | Dow Chemical, US 4,129,600 A (1978) "Method for making acrolein and catalyst therefor", https://patents.google.com/patent/US4129600A/en | Tables I to III | tables and Example 4 (Google Patents) | Mo-Co-Fe-Bi-K oxide catalysts at 294 to 340 C; at 87.6 % conversion or more: acrolein selectivity 88.7 to 93.1 %, acrylic acid 3.6 to 7.0 %, carbon oxides 1.1 to 7.0 % (D-005); the benchmark yield range (benchmarks/oxygenates.yaml) |
| SRC-3 | Mitsubishi Petrochemical, US 4,873,368 A (1989) "Process for producing acrylic acid", https://patents.google.com/patent/US4873368A/en | first-stage description, Example 2 | as for acrylic-acid-1 | first-stage feed 7 to 15 % propylene with steam; the gas cooled after the bed to at most 280 C, preferably 260 C, so that acrolein does not burn by itself (D-004, D-005) |
| SRC-4 | Sumitomo Chemical, US 3,433,840 A (1969) "Process for recovering acrolein by quenching, absorption and plural distillation", https://patents.google.com/patent/US3433840A/en | description, claims | description and claims (Google Patents) | quench at 40 to 80 C removing the acids; acrolein absorbed in water at 0 to 30 C with 50 to 200 (preferably 90 to 150) mol water per mol acrolein; stripping and distillation; acetaldehyde as a by-product (D-006 to D-008) |
| SRC-5 | Novus International, US 9,115,067 B1 (2015) "Process for the manufacture of acrolein", https://patents.google.com/patent/US9115067B1/en | description, Example 3 (Table IV) | first 100 000 characters (Google Patents) | quench overhead about 50 C; absorber, stripper and refining column with an acetaldehyde vent and an acrolein side draw of 97.2 to 97.6 % acrolein with 0.09 to 0.33 % acetaldehyde; laboratory reflux about 6.4 by mass; CO in the recycle gas (D-006, D-008) |
| SRC-6 | IARC Working Group (2021) Acrolein, IARC Monographs volume 128, section 1, https://www.ncbi.nlm.nih.gov/books/NBK589593/ | section 1.2 | as quoted by a search result (2026-12-12); the page itself refused the automated fetch | commercial acrolein typically stabilised with 0.1 to 0.25 % hydroquinone, which also protects it against hydrolysis; exothermic polymerisation with traces of acids or strong bases even when inhibited; acrolein classified Group 2A (D-011, D-013) |
| SRC-7 | PubChem compound records (GHS classification as aggregated from ECHA C&L notifications) | CIDs 7847 (acrolein), 177 (acetaldehyde), 785 (hydroquinone), 8252 (propylene) | as used for dl-methionine-1 D-016 (2026-12-10) and re-checked by name | D-013 hazards |
| SRC-8 | Zabetakis, M. G. (1965) Flammability characteristics of combustible gases and vapors, US Bureau of Mines Bulletin 627 (US government work) | limiting oxygen concentrations | value as commonly reproduced (about 11.5 vol% O2 for propylene with N2 at ambient conditions), not re-read in the original in this run (I-06) | D-013 |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Bell et al.), through `cheme chemistry thermo` and their Python API | ideal-gas formation data, critical constants, liquid heat capacities, heats of vaporisation, IAPWS-95 water | used | materials.yaml data; heats of reaction; script duties and saturation checks; exergy (ADR 0037: single values with the package and method named) |
| SRC-10 | Szargut, J.; Morris, D. R.; Steward, F. R. (1988) Exergy analysis of thermal, chemical, and metallurgical processes | standard chemical exergies of C, H2, O2 | values as used by methanol-1 and acrylic-acid-1 | scripts/allocation_exergy.py (D-014) |
| SRC-11 | Ullmann's Encyclopedia, "Acrolein and Methacrolein"; Kirk-Othmer, "Acrolein and derivatives" | - | **not read** (licensed; clean-room build) | pointers only |

Library entries reused: acrylic-acid-1 (propylene oxidation, reactor cooling, steam export,
exergy allocation, the conventions of its lca/), propylene-pdh-1 (the propylene), dl-methionine-1
(the consumer, its hazard decision as the model for D-013).

## D-001 Route and boundary (2026-12-12)
Decision: the single-stage catalytic oxidation of propylene with air over a Bi-Mo mixed oxide,
the route the issue names and the one industry uses: propylene, air, steam and recycled
off-gas to a salt-cooled multitubular fixed-bed reactor that raises HP steam; cooling and acid
quench; absorption of the acrolein in water; desorption and rectification; the off-gas partly
recycled as the inert diluent and partly burnt in a regenerative thermal oxidiser (SRC-1,
SRC-4, SRC-5). Boundary: propylene, air, process steam, LP steam, power and cooling water in;
acrolein product, HP steam, acid water, lean-water purge and flue gas out. Inhibited acrolein
storage and loading are outside (D-013); the acid-water incinerator and the wastewater plant are
outside (LCI treatments, D-014).
Rejected: the historical condensation of acetaldehyde with formaldehyde (not practised at scale,
no open plant data read); glycerol dehydration (a bio-based variant, a separate entry if
wanted); integration with a downstream MMP plant that takes the crude acrolein gas directly
(dl-methionine-1 takes liquid acrolein, its D-003).

## D-002 Capacity and product (2026-12-12)
Decision: 60 kt/a of commercial-grade acrolein in 8000 h/a (7500 kg/h), ASSUMED: the acrolein
of one 150 kt/a methionine plant (dl-methionine-1 takes 7281 kg/h of pure acrolein, about 58 kt/a)
rounded up. Product: 97.1 wt% acrolein, 2.85 wt% water and 0.03 wt% acetaldehyde in the model,
inhibited with hydroquinone; the composition is that of the acrolein side draw near its water
azeotrope (SRC-5: 97.2 to 97.6 % acrolein, 0.09 to 0.33 % acetaldehyde). The consumer link
counts the acrolein content (ADR 0043, D-014).

## D-003 Boundary feeds (2026-12-12)
Decision: polymer-grade propylene as propylene-pdh-1 makes it (99.6 mol% propylene, 0.4 mol%
propane), as vapour at 400 kPa(a) and 25 C (vaporised upstream). The library's propylene
producers were checked: propylene-pdh-1 delivers polymer grade and is the Atlas producer
acrylic-acid-1 links; the steam cracker (ethylene-1) and fcc-1 make propylene as a co-product
(fcc-1 does not split its C3/C4 cut), mto-olefins-1 a mixed olefin slate; the library has no
propylene market (markets/). Chemical-grade propylene would serve the reaction as well; the
propane passes as an inert and is burnt in the oxidiser.

## D-004 Reactor feed and pressures (2026-12-12)
Decision: reactor feed of 6.0 mol% propylene, O2/propylene 1.8 mol/mol and 8 mol% water at
230 kPa(a) and 362 K (the mixed feed), set by four design specifications (process/flowsheet.yaml
specs): the air for the O2 ratio (inside SRC-1's preferred 1.7 to 2.3), the recycle split for the
propylene fraction (between SRC-1's 5.4 % and SRC-3's 7 to 15 %), the process steam for the
water (between SRC-1's 1.6 % and SRC-3's 10 %), the propylene for the capacity. 57.6 % of the
absorber off-gas is recycled through K-102 as the inert diluent; the rest (about 25.6 t/h) is
purged to the oxidiser. Process air dry, argon and CO2 lumped into N2. Pressures ASSUMED: air
compressor and blower to 230 kPa(a), 40 kPa across the tubes (inside SRC-1's 1 to 3 bar),
175 kPa(a) after the quench, 150 kPa(a) at the oxidiser. The diluent steam comes at 1100 kPa(a)
from the site header.
Rejected: steam alone as diluent (no recycle): more steam and more acid water; pure O2
(an air separation unit for a 60 kt/a plant is not justified at this stage).

## D-005 Reactor model: conversion, selectivity and heat (2026-12-12)
Decision: R101 is a conversion step with six parallel reactions on the propylene fed to it
(process/reactions.yaml): 95 % conversion with 90 % selectivity to acrolein (SRC-1, Example A:
85.5 % of the propylene fed), acrylic acid 5 % (inside SRC-2's 3.6 to 7.0 %), acetaldehyde with
CO2 0.8 %, acetic acid with CO2 0.7 %, CO2 2.5 % and CO 1.0 % (carbon oxides 3.5 %, inside SRC-2's
1.1 to 7.0 %). The by-product split is ASSUMED: SRC-4 and SRC-5 name acetaldehyde, acetic acid,
acrylic acid, CO and CO2 without a selectivity for each. The outlet is 533 K, the after-cooling
zone's 260 C (SRC-3); the heats of reaction come from the ideal-gas formation enthalpies of
materials.yaml (SRC-9). DWSIM closes the reactor's energy balance: 12.64 MW to the salt (Q3),
raised as saturated steam at 2500 kPa(a) (about 19.3 t/h from boiler feed water at 378 K).
The reactor converts 95 % per pass; with the recycle 97.8 % of the fresh propylene is converted
and 86.1 % of it reaches the product as acrolein (0.850 kg of feed per kg of product, 0.872 kg of
propylene per kg of acrolein in it).
Rejected: kinetics (none open for a Bi-Mo catalyst at the level needed; core's conversion step
is the honest model at concept); a two-zone salt circuit (SRC-1's subject; the duty is the same).

## D-006 Gas cooling and acid quench; acrylic acid as a by-product (2026-12-12)
Decision: E-201 cools the reaction gas to 50 C with cooling water (7.78 MW, DWSIM) and the quench
column C-201 (V201 in the flowsheet) circulates acid water with hydroquinone: 99.5 % of the
acrylic acid and 95 % of the acetic acid go to the acid water, and its water share leaves the gas
saturated at 50 C and 175 kPa(a) (checked by scripts/acrolein_balance.py); 1 % of the acrolein
and 0.5 % of the acetaldehyde stay dissolved, the rest is stripped back by the hot gas (SRC-4:
quench at 40 to 80 C; SRC-5: about 50 C overhead). The acid water (4.2 t/h, 12.6 wt% acrylic
acid, 1.4 wt% acetic acid, 1.8 wt% acrolein) goes to incineration as a waste.
Decision on acrylic acid: a by-product, not recovered. At 530 kg/h (about 4 kt/a) in a dilute
aqueous stream, recovering it would need an extraction and a dehydration train like
acrylic-acid-1's for 7 % of that plant's output; on a site with an acrylic acid plant the acid
water could go to its recovery instead. Left open for the owner (I-02).
Rejected: no quench (the acids would go to the absorber and the lean-water loop).

## D-007 Acrolein absorption and the off-gas split (2026-12-12)
Decision: C-301 absorbs 99.5 % of the acrolein and 90 % of the acetaldehyde in lean water at
30 C with 150 mol of water per mol of acrolein (a design specification on X401's purge),
the top of SRC-4's preferred 90 to 150 because the absorber runs at the warm end of SRC-4's 0 to
30 C with cooling water at 25/35 C; the permanent gases and propylene are not dissolved; the
off-gas leaves saturated with water at 30 C (checked by the script). ASSUMED recoveries.
Rejected: chilled lean water (needs refrigeration; the recovery at 30 C is enough at concept).

## D-008 Acrolein recovery: desorber, rectifier, lean-water loop (2026-12-12)
Decision: the rich water (2.0 wt% acrolein) is preheated to 365 K in the interchanger E-401
against the lean water and stripped in C-401 with an LP steam reboiler: 99.95 % of the acrolein
and all the acetaldehyde go overhead with about 0.5 mol water per mol acrolein, condensed to a
crude of 85 wt% acrolein at 30 C. C-402 sends 95 % of the acetaldehyde with 1 % of the acrolein
to its vent condenser and the oxidiser, draws the acrolein at 97.1 wt% as a side draw near the
azeotrope, cooled to 25 C, and returns its water bottoms with 0.5 % of the acrolein to C-401
(SRC-5, Example 3). The lean water is cooled in E-401 and E-402 to 30 C; 0.53 % of it is purged
to wastewater treatment so that the water the reaction makes leaves the loop (design
specification lean-water). Columns are component separators with ASSUMED recoveries;
temperatures and pressures are ASSUMED design values (process/flowsheet.yaml).
The duties come from scripts/acrolein_balance.py (ADR 0027 balance-output contract) because no
qualified property package covers acrolein-water here (D-012): liquid enthalpies with constant
heat capacities at 340 K and heats of vaporisation of thermo 0.6.1 (SRC-9); C-401 at reflux 0.5
with its overhead at 335 K, C-402 at reflux 3 on the side draw with its top at 326 K (ASSUMED; the
laboratory column of SRC-5 runs about 6.4 by mass, an upper bound); pumps at 65 % efficiency with
a 25 % allowance for reflux and bottoms pumps. Accuracy: the steam figure (1.83 kWh/kg) is
not validated against an open plant figure (none found, benchmarks/oxygenates.yaml).
Rejected: a rigorous column model (needs the acrolein-water liquid-liquid split and VLE with
sourced parameters, I-04).

## D-009 Thermal oxidiser (2026-12-12)
Decision: the off-gas purge (S13) and the rectifier lights (S22) are burnt in a regenerative
thermal oxidiser X-501 with 99.5 % destruction of propylene, propane, CO and acetaldehyde and
99.9 % of acrolein (the toxic component), ASSUMED. The off-gas's O2 (5 mol%) is enough: no air
is added, the flue gas keeps 2 mol% O2. DWSIM's adiabatic outlet is 752 K from 304 K: the
organics and CO alone release enough heat for the regenerative beds to keep the chamber hot
without support fuel in the design case (support fuel at start-up is not estimated). NOx and the
residual CO of the real unit are not estimated (lca/lca.yaml emission_exclusions).
Rejected: a catalytic oxidiser (acrylic-acid-1's choice) is equally possible; flaring (not a
continuous destruction route for a toxic vent).

## D-010 Utilities and duties (2026-12-12)
Decision: LP steam 450 kPa(a) (420.8 K saturated) to the two reboilers; cooling water 25/35 C;
HP steam 2500 kPa(a) exported (497.1 K, IAPWS-95); electric drives for the air compressor
(isentropic 0.80, motor 0.95), the recycle blower (0.75, 0.95) and the pumps; all ASSUMED
levels as acrylic-acid-1. Duties (kW), from the flowsheet's design case:

| stream | duty | kW | from |
|---|---|---|---|
| Q1 | air compressor K-101, electric | 861.8 | DWSIM |
| Q2 | recycle blower K-102, electric | 347.0 | DWSIM |
| Q3 | reactor R-101 to the salt and HP steam | 12639.9 | DWSIM |
| Q4 | quench cooler E-201 | 7778.4 | DWSIM |
| Q5 | lean/rich interchanger E-401 | 24682.6 | scripts/acrolein_balance.py |
| Q6 | desorber reboiler C-401 | 8852.6 | scripts/acrolein_balance.py |
| Q7 | desorber condenser C-401 | 2921.4 | scripts/acrolein_balance.py |
| Q8 | lean water cooler E-402 | 7466.4 | scripts/acrolein_balance.py |
| Q9 | acrolein column reboiler C-402 | 4857.6 | scripts/acrolein_balance.py |
| Q10 | acrolein column condenser C-402 | 4770.1 | scripts/acrolein_balance.py |
| Q11 | water-loop pumps | 117.1 | scripts/acrolein_balance.py |

Per kg of product: power 0.177 kWh, LP steam 1.83 kWh (6.6 MJ), cooling water 3.06 kWh, HP
steam export 1.69 kWh, diluent steam 0.426 kg. The plant exports about as much steam heat as it
imports at the LP level; heat integration (the HP steam driving the reboilers through a
letdown, a steam-driven air compressor) is not done (I-05).

## D-011 Polymerisation inhibitor (2026-12-12)
Decision: hydroquinone is the inhibitor, dosed to the quench circulation, the rectifier reflux
and the product, and bought as a consumable: 0.15 wt% of the product (90 t/a), the middle of
the 0.1 to 0.25 % that commercial acrolein typically carries (SRC-6), ASSUMED to cover the column
dosing as well. It is not a flowsheet component (its mass is below the balance tolerance); it is
taken to leave with the product, so the consumable has no disposal. lca/lca.yaml consumable
hydroquinone-inhibitor.

## D-012 Simulation scope and property method (2026-12-12)
Decision: DWSIM (cheme process simulate, process/simulation.yaml) solves the gas section (RXN,
QCH, ABS, TOX) with the off-gas recycle torn at S12; the recovery section REC is excluded and
keeps its propagated flows, design temperatures and the script's duties (D-008). Property
package Peng-Robinson as the recorded substitute: the method selection recommends PSRK or an
equation of state with modified Huron-Vidal mixing for this polar mixture without interaction
parameters, which the DWSIM route does not run; NRTL, tried first, left both reactors' energy
closure unsupported. The simulated part is a gas loop of about 90 mol% N2 at 150 to 230 kPa(a);
the quench and absorber are specified splits, so PR's weak liquid-phase VLE enters only the
quench cooler's condensation duty and the liquid temperatures. Agent proposal, for the reviewer
to confirm. Results: converged; energy closure of the plant within 0.01 kW.
Accepted warning: `cheme.process-sim-utility-level [R101, STMX]` reports the reactor's cold feed
(362 K) below the 497 K steam it raises; in the real reactor the feed is heated inside the tubes by
the salt (at about 330 C), which then raises the steam, so the steam level is set by the salt,
not by the feed temperature.
The material balance is propagate's (cheme process propagate --fill: three tears S12, S19, S24,
five design specifications, Wegstein); run order propagate, simulate, propagate.

## D-013 Hazardous substances and the acrolein hazard decision (2026-12-12)
GHS classes as PubChem aggregates them (SRC-7), the main ones:
- Acrolein (product, crude, rich water, R-101 to C-402): highly flammable liquid (H225), fatal if
  swallowed or inhaled (H300, H330), IARC Group 2A (SRC-6); it polymerises exothermically with
  traces of acids or bases even when inhibited (SRC-6). Decision: the plant holds acrolein in
  water-rich streams wherever it can (the absorber and desorber loop carries it at 2 wt%); the
  concentrated acrolein exists only in C-402 and its side draw, kept with hydroquinone in the
  reflux and the product (D-011), free of the acid water (the quench removes the acids before
  the absorber, D-006); the product is cooled to 25 C before storage. Storage, loading and the
  transfer to the methionine plant are outside the boundary; inhibited storage under nitrogen,
  cooled, with a vapour return to the oxidiser is the stated assumption for them. All vents with
  acrolein go to X-501 (99.9 % destruction, D-009).
- Reactor feed flammability: the feed holds 6 mol% propylene, inside propylene's flammable range
  in air, and 10.8 mol% O2, slightly below the limiting oxygen concentration of about 11.5 vol%
  with N2 at ambient conditions (SRC-8); at the reactor inlet temperature and pressure the limit
  is lower, so the margin is small and must not be taken as inerting. Basic engineering must set
  the mixing order of propylene, air and the steam-diluted recycle gas, the O2 analysers and trips on the feed, flame arrestors and the
  relief of the mixer and the reactor head (I-03). The recycle gas (5 mol% O2, 0.4 mol%
  propylene, 0.5 mol% CO) is below the lower flammable limit.
- Acetaldehyde (C-402 lights to X-501): extremely flammable (H224), suspected carcinogen (H351).
- Hydroquinone (inhibitor): harmful, sensitising and suspected mutagen (SRC-7); handled as a
  solution.
- CO in the recycle gas (0.5 mol%) and the reactor's 2.5 MPa steam system add toxic and pressure
  hazards. The HAZOP and containment design are basic-engineering work (I-03).

## D-014 Preliminary LCI (2026-12-12)
Decision: lca/lca.yaml with functional unit 1 kg of product ACRP (stream S23), design case,
`boundary: cradle-to-gate` so that the purchased inputs stay open gaps (acrylic-acid-1's
convention). In the Atlas build lca/mappings.yaml links the propylene to propylene-pdh-1, the
diluent steam to utility-steam-ng-boiler's 11 bar(a) steam and the LP steam as heat from steam;
power, cooling water, the acid-water incineration, the wastewater treatment, hydroquinone and the
catalyst are gaps (no library producer or treatment entry chosen). The HP steam export is a
co-product allocated by exergy (scripts/allocation_exergy.py: 28 617 kJ/kg for the product,
1373 kJ per kWh of steam heat): acrolein carries 92.5 %, the steam 7.5 %. Fossil CO2 from the
oxidiser: 0.213 kg/kg unallocated, 0.197 kg/kg allocated; the local result (lca/results.md) is a
partial screening footprint that holds only this CO2.
Catalyst: a consumable with an ASSUMED charge, 29.5 m3 of coated catalyst (SRC-1 Example A's
20.8 m3 for 40 960 m3(STP)/h, scaled to this reactor's 58 050 m3(STP)/h), at 1.2 t/m3 and replaced
every 4 years (no open catalyst life read): about 9 t/a, its metal contents unknown (I-07).
Emission exclusions: fugitive leaks, the column vents (to X-501 in a real plant), storage
breathing, the oxidiser's NOx and CO, the catalyst change.
Consumer link: dl-methionine-1 counts pure acrolein (its D-003); its lca/mappings.yaml links its
feed:ACRF to this dataset's product:ACRP with `content: {component: ACR, fraction: 0.971145}`
(ADR 0043), so the build takes 1.0297 kg of product per kg of acrolein.

## ASSUMED values (summary)
1. Capacity 60 kt/a, 8000 h/a (D-002). 2. Feed grade and state (D-003). 3. Reactor inlet
propylene 6 %, water 8 %, O2 ratio 1.8 inside the sources' ranges (D-004). 4. Pressures (D-004).
5. By-product split (D-005). 6. Quench recoveries and 50 C (D-006). 7. Absorber recoveries, 30 C
and 150 mol/mol (D-007). 8. Desorber and rectifier recoveries, temperatures, reflux ratios and
pump data (D-008). 9. Oxidiser destruction efficiencies (D-009). 10. Utility levels and drive
efficiencies (D-010). 11. Inhibitor rate (D-011). 12. Catalyst charge, density and life (D-014).
13. Boiler feed water at 378 K for the steam export and the exergy (D-005, D-014). 14. Service
life 25 a.

## Open items
- I-01 Product specification and capacity: owner input (D-002); a purer grade would need a
  second column or an azeotropic dehydration.
- I-02 Acrylic acid recovery from the acid water (D-006): incinerate (modelled) or recover on a
  site with an acrylic acid plant. Owner decision.
- I-03 Reactor feed flammability, mixing order, O2 trips, relief; acrolein containment and
  detection; HAZOP at basic engineering (D-013).
- I-04 Acrolein-water phase behaviour (liquid-liquid split, azeotrope) with sourced parameters,
  then a rigorous model of C-401 and C-402 and a check of the reflux ratios and steam (D-008).
- I-05 Heat integration between the HP steam export and the reboilers (D-010).
- I-06 Re-read SRC-8 (limiting oxygen concentration) and SRC-6 in the original.
- I-07 Catalyst charge, life and composition from an open source; library entries for
  hydroquinone, aqueous organic waste incineration and the catalyst (D-014).
