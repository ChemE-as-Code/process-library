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
PubChem, the IARC monograph and the US Bureau of Mines bulletin (both read in the original PDF)
and the open `chemicals`/`thermo` packages. The encyclopedia chapters on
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
| SRC-6 | IARC Working Group (2021) Acrolein, Crotonaldehyde, and Arecoline, IARC Monographs volume 128 (Lyon: IARC), https://www.inchem.org/documents/iarc/iarcmono/v128iarc.pdf (the NCBI Bookshelf copy, NBK589593, refused the automated fetch) | acrolein, sections 1.1.4 (printed p. 46), 1.2.1, 1.2.2 and the evaluation | read in the original PDF (2026-12-12) | commercial acrolein 90 to 98 % pure with up to 3 wt% water, typically stabilised with 0.1 to 0.25 % hydroquinone (section 1.1.4); propene oxidation over bismuth molybdate catalysts as the dominant commercial route, with acrylic acid, acetaldehyde and carbon oxides as by-products (1.2.1); much of the output used captively for methionine (1.2.2); exothermic polymerisation with traces of acids or strong bases even when inhibited; acrolein classified Group 2A (D-001, D-011, D-013) |
| SRC-7 | PubChem compound records (GHS classification as aggregated from ECHA C&L notifications) | CIDs 7847 (acrolein), 177 (acetaldehyde), 785 (hydroquinone), 8252 (propylene) | as used for dl-methionine-1 D-016 (2026-12-10) and re-checked by name | D-013 hazards |
| SRC-8 | Zabetakis, M. G. (1965) Flammability characteristics of combustible gases and vapors, US Bureau of Mines Bulletin 627 (US government work, public domain), https://stacks.cdc.gov/view/cdc/235822 | Table 8 (propylene's limits in air and O2); Figure 55 (printed p. 51: limits of propylene-N2-air and propylene-CO2-air at 26 C and atmospheric pressure) | read in the original PDF (2026-12-12); the figure is a graph, read by us | propylene flammable from 2.0 to 11 vol% in air; with added N2 the flammable region closes at about 42 % N2 and 3.2 % propylene, i.e. about 55 % air and a limiting O2 of about 11.5 vol% (our reading of the graph, ±0.5); at 6 % propylene the N2 limit lies at about 26 % added N2 (D-013) |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Bell et al.), through `cheme chemistry thermo` and their Python API | ideal-gas formation data, critical constants, liquid heat capacities, heats of vaporisation, IAPWS-95 water | used | materials.yaml data; heats of reaction; script duties and saturation checks (ADR 0037: single values with the package and method named) |
| SRC-10 | (withdrawn: Szargut's element exergies served the exergy allocation of the steam export, which D-015 removed) | - | - | - |
| SRC-11 | Ullmann's Encyclopedia, "Acrolein and Methacrolein"; Kirk-Othmer, "Acrolein and derivatives" | - | **not read** (licensed; clean-room build) | pointers only |
| SRC-12 | Directive 2010/75/EU on industrial emissions (Industrial Emissions Directive), Article 50, https://www.legislation.gov.uk/eudr/2010/75/article/50 (the EUR-Lex page returned no content to the automated fetch) | Art. 50(2), 50(3) | read (2026-12-12) | waste incineration: gas at least 850 C for at least two seconds after the last injection of combustion air, 1100 C for hazardous waste with more than 1 % halogenated organics (as chlorine); auxiliary burners, fired with gas among other fuels, keep that temperature (D-016) |
| SRC-13 | US 40 CFR 264.343(a)(1), hazardous waste incinerator performance standards, https://www.law.cornell.edu/cfr/text/40/264.343 | (a)(1) | read (2026-12-12) | destruction and removal efficiency of 99.99 % for each principal organic hazardous constituent, taken as the incinerator's destruction (D-016) |

Library entries reused: acrylic-acid-1 (propylene oxidation, reactor cooling, the conventions
of its lca/), aniline-1 (a reactor's steam let down to the plant's reboilers, D-015),
propylene-pdh-1 (the propylene), dl-methionine-1
(the consumer, its hazard decision as the model for D-013).

## D-001 Route and boundary (2026-12-12)
Decision: the single-stage catalytic oxidation of propylene with air over a Bi-Mo mixed oxide,
the route the issue names and the one industry uses: propylene, air, steam and recycled
off-gas to a salt-cooled multitubular fixed-bed reactor that raises HP steam; cooling and acid
quench; absorption of the acrolein in water; desorption and rectification; the off-gas partly
recycled as the inert diluent and partly burnt in a regenerative thermal oxidiser (SRC-1,
SRC-4, SRC-5, SRC-6). Boundary: propylene, air, process steam, LP steam (make-up, D-015), natural
gas for the acid-water incinerator (D-016), power and cooling water in; acrolein product,
lean-water purge and the two flue gases out. Inhibited acrolein storage and loading are outside
(D-013); the wastewater plant is outside (an LCI treatment, D-014). The acid-water incinerator
X-502 is inside since D-016 (first drafted as an outside LCI treatment).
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
raised as saturated steam at 2500 kPa(a) (about 19.3 t/h from boiler feed water at 378 K) and
let down to the recovery's reboilers (D-015).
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
Decision on acrylic acid (decided 2026-12-12 with the user, closes I-02): a by-product, not
recovered; the acid water is incinerated. The plant serves a methionine site, which has no use
for acrylic acid, and 530 kg/h (about 4 kt/a, 5 % of the propylene converted) in a dilute
aqueous stream is too little for a recovery train of its own: an extraction and a dehydration
train like acrylic-acid-1's for 4 % of that plant's 100 kt/a. Named variant, not modelled:
on a site with an acrylic acid plant the acid water goes to that plant's recovery instead, which
removes most of the incineration load and makes the acrylic acid a co-product. The acid water is
burnt in the plant's own liquid-waste incinerator X-502 (D-016); it was first left as an LCI gap.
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
against the lean water and stripped in C-401 with a steam reboiler (D-015): 99.95 % of the acrolein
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
a 25 % allowance for reflux and bottoms pumps. Accuracy: the reboilers' heat (1.83 kWh/kg) is
not validated against an open plant figure (none found, benchmarks/oxygenates.yaml). The script
also splits the reboilers' heat between the reactor's let-down steam and the LP make-up (D-015).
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
Decision: the reboilers heated at the LP level, 450 kPa(a) (420.8 K saturated): the reactor's
HP steam (2500 kPa(a), 497.1 K, IAPWS-95) let down, with LP steam from the site as the make-up
(D-015); cooling water 25/35 C; electric drives for the air compressor (isentropic 0.80, motor
0.95), the recycle blower (0.75, 0.95), the incinerator's air fan (0.70, 0.95, D-016) and the pumps; all ASSUMED levels as acrylic-acid-1.
Duties (kW), from the flowsheet's design case:

| stream | duty | kW | from |
|---|---|---|---|
| Q1 | air compressor K-101, electric | 861.8 | DWSIM |
| Q2 | recycle blower K-102, electric | 347.0 | DWSIM |
| Q3 | reactor R-101 to the salt and HP steam (to E-101) | 12639.9 | DWSIM |
| Q4 | quench cooler E-201 | 7778.4 | DWSIM |
| Q5 | lean/rich interchanger E-401 | 24682.6 | scripts/acrolein_balance.py |
| Q6 | desorber reboiler C-401, the reactor's let-down steam | 8852.6 | scripts/acrolein_balance.py |
| Q7 | desorber condenser C-401 | 2921.4 | scripts/acrolein_balance.py |
| Q8 | lean water cooler E-402 | 7466.4 | scripts/acrolein_balance.py |
| Q9 | acrolein column reboiler C-402, the rest of the reactor's steam (Q3 - Q6) | 3787.3 | scripts/acrolein_balance.py |
| Q10 | acrolein column condenser C-402 | 4770.1 | scripts/acrolein_balance.py |
| Q11 | water-loop pumps | 117.1 | scripts/acrolein_balance.py |
| Q12 | acrolein column reboiler C-402, LP steam make-up from the site | 1070.3 | scripts/acrolein_balance.py |
| Q13 | combustion air fan K-501 of the incinerator X-502, electric | 53.6 | DWSIM |

Per kg of product: power 0.184 kWh (0.177 before the incinerator's fan, D-016), reboiler heat 1.83 kWh (6.6 MJ), of it LP steam imported
0.143 kWh (0.51 MJ, about 0.24 kg) and the reactor's own steam 1.69 kWh; cooling water 3.06 kWh;
diluent steam 0.426 kg; natural gas 0.0538 kg (D-016). No steam is exported (D-015).

## D-011 Polymerisation inhibitor (2026-12-12)
Decision: hydroquinone is the inhibitor, dosed to the quench circulation, the rectifier reflux
and bought as a consumable: 0.15 wt% of the product (90 t/a), ASSUMED inside the 0.1 to 0.25 %
hydroquinone typically used to stabilise commercial acrolein (SRC-6, section 1.1.4, read in the
original), ASSUMED to cover the column dosing as well. No library entry makes hydroquinone and
no shared technosphere entry fits it: an LCI gap (D-014). An ADR 0039 estimate proxy was checked
(2026-12-12) and rejected: such a proxy is a list of library inputs on a mass basis summing to
1 kg per kg (stoichiometric) and has no outputs, so it cannot carry a co-product, and ADR 0039
leaves proxies with co-products undecided. Every open route has one: the diisopropylbenzene
(Hock) route from benzene and propylene (hda-1 or btx-1, propylene-pdh-1) with oxygen yields
about 1.05 kg of acetone per kg of hydroquinone (2.05 kg of reactants per kg), and the phenol
route with hydrogen peroxide yields catechol and water. Charging all the inputs to hydroquinone
would double-count the acetone's burden, and splitting them inside the proxy is an allocation
ADR 0039 does not provide (it would need an ADR). The gap is small: 1.5 g per kg of product. It is not a flowsheet component (its mass is below the balance tolerance); it is
taken to leave with the product, so the consumable has no disposal. lca/lca.yaml consumable
hydroquinone-inhibitor.

Revised 2026-12-12 (library ADR 0050): an estimate proxy may now state its route's co-products,
and the build allocates its inputs by the hierarchy of docs/system-model.md. The shared proxy
hydroquinone takes the Hock route (benzene from btx-1, propylene from propylene-pdh-1, oxygen
from asu-1, by C6H6 + 2 C3H6 + 2 O2 -> C6H6O2 + 2 C3H6O; US 4,801,758 A for the oxidation with
oxygen and the acid cleavage to hydroquinone and acetone) with 1.055 kg of acetone per kg as a
co-product, allocated by mass because no open prices are recorded (0.487 of the inputs to the
hydroquinone). The consumable links it by its registry slug. Not counted: the route's losses,
solvent, utilities and purification, so the estimate is low; and the oxidation is counted with
ASU oxygen, which a plant oxidising with air would not buy. The gap is closed; the exchange is
marked an estimate.

## D-012 Simulation scope and property method (2026-12-12)
Decision: DWSIM (cheme process simulate, process/simulation.yaml) solves the gas section (RXN,
QCH, ABS, TOX) with the off-gas recycle torn at S12; the recovery section REC is excluded and
keeps its propagated flows, design temperatures and the script's duties (D-008). Property
package Peng-Robinson as the recorded substitute: the method selection recommends PSRK or an
equation of state with modified Huron-Vidal mixing for this polar mixture without interaction
parameters, which the DWSIM route does not run; NRTL, tried first, left both reactors' energy
closure unsupported. The simulated part is a gas loop of about 90 mol% N2 at 150 to 230 kPa(a);
the quench and absorber are specified splits, so PR's weak liquid-phase VLE enters only the
quench cooler's condensation duty and the liquid temperatures. Proposed by the agent and
accepted by the user on 2026-12-12: decided. Neither package is qualified for this mixture
(the library's methods.yml benchmarks DWSIM's PR for N2, O2 and Ar only), which stays a stated
limit of the gas section's duties. Results: converged; energy closure of the plant within
0.01 kW. The steam system U101 (D-015) is excluded as well: an energy balance only.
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
  in air (2.0 to 11 vol%, SRC-8 Table 8), and 10.8 mol% O2, below the limiting oxygen
  concentration of about 11.5 vol% with N2 at 26 C and atmospheric pressure (SRC-8 Figure 55,
  our reading of the graph); at 6 % propylene the graph's N2 limit lies near 26 % added N2 (about
  14 % O2), against the feed's equivalent of about 42 % added inert, so the feed lies outside the
  ambient flammable region. At the reactor inlet temperature and pressure the region widens and
  the limit falls, so the margin is small and must not be taken as inerting. Basic engineering must set
  the mixing order of propylene, air and the steam-diluted recycle gas, the O2 analysers and trips on the feed, flame arrestors and the
  relief of the mixer and the reactor head (I-03). The recycle gas (5 mol% O2, 0.4 mol%
  propylene, 0.5 mol% CO) is below the lower flammable limit.
- Acetaldehyde (C-402 lights to X-501): extremely flammable (H224), suspected carcinogen (H351).
- Hydroquinone (inhibitor): harmful, sensitising and suspected mutagen (SRC-7); handled as a
  solution.
- CO in the recycle gas (0.5 mol%) and the reactor's 2.5 MPa steam system with its let-down to
  the 450 kPa(a) reboiler header (relief of the LP side sized for a let-down valve failing open,
  D-015) add toxic and pressure hazards. The HAZOP and containment design are basic-engineering work (I-03).

## D-014 Preliminary LCI (2026-12-12)
Decision: lca/lca.yaml with functional unit 1 kg of product ACRP (stream S23), design case,
`boundary: cradle-to-gate` so that the purchased inputs stay open gaps (acrylic-acid-1's
convention). In the Atlas build lca/mappings.yaml links the propylene to propylene-pdh-1, the
diluent steam to utility-steam-ng-boiler's 11 bar(a) steam, the LP steam make-up as heat from
steam and the incinerator's natural gas to the shared natural-gas entry (by mass as methane,
D-016); hydroquinone and the catalyst are gaps there. Power, cooling water and the wastewater
treatment are gaps in the local inventory; the Atlas build links them by its default
(prefer_atlas) to the Atlas utilities (iron-steel-1's power, utility-cooling-tower,
utility-wwtp).
Checked on 2026-12-12: lci/mappings.yaml has no technosphere or treatment entry for hydroquinone
or a Mo-Bi oxide catalyst, and no library process makes them; none is mapped to a guess, and no
ADR 0039 estimate proxy is sound for either (D-011 for hydroquinone; the catalyst's metal
contents are unknown and the library has no producer or background entry of a molybdenum or
bismuth compound). Revised 2026-12-12: hydroquinone links the shared estimate proxy (D-011,
library ADR 0050). The catalyst stays a gap: the shared vocabulary now has MoO3 and cobalt oxide,
but ecoinvent 3.11 cut-off has no bismuth or iron compound (its public correspondence file), and
bismuth, a critical raw material and a main metal of the catalyst, is never cut; a proxy of the
molybdenum, cobalt and carrier alone would leave it out. Revised 2026-12-27 (library #1782): the
catalyst links the shared screening proxy bismuth-molybdate-coated-catalyst. The tube charge of
SRC-1's Example A (1.0 m at 37 and 1.7 m at 42 wt% active material) gives 40.1 wt% active
material, and SRC-2's preferred atomic ratio (Mo 15, Co 6.37, Bi 1.3, Fe 1.35, K 0.071) its metals:
per kg of catalyst 0.284 kg MoO3, 0.063 kg CoO, 0.036 kg Bi and 0.014 kg Fe2O3, the rest a ceramic
carrier. ASSUMED that SRC-2's composition stands for SRC-1's; the amount stays ASSUMED. The gap texts
in lca/lca.yaml describe core's own study, which links no background. The acid water, first a gap here, is
burnt in the foreground (D-016). One
product: since D-015 no steam is exported, so nothing is allocated (the earlier exergy
allocation of the HP steam export, 92.5 % to acrolein, and its script are withdrawn).
Fossil CO2: 0.213 kg/kg from the reactor and the oxidiser and 0.312 kg/kg from the incinerator
(D-016), 0.525 kg/kg in all; the local result (lca/results.md) is a partial screening footprint
that holds only this CO2 (and the incinerator's methane slip).
Catalyst: a consumable with an ASSUMED charge, 29.5 m3 of coated catalyst (SRC-1 Example A's
20.8 m3 for 40 960 m3(STP)/h, scaled to this reactor's 58 050 m3(STP)/h), at 1.2 t/m3 and replaced
every 4 years (no open catalyst life read): about 9 t/a, its metal contents estimated (I-07).
Emission exclusions: fugitive leaks, the column vents (to X-501 in a real plant), storage
breathing, the oxidiser's and the incinerator's NOx and CO, the catalyst change.
Consumer link: dl-methionine-1 counts pure acrolein (its D-003); its lca/mappings.yaml links its
feed:ACRF to this dataset's product:ACRP with `content: {component: ACR, fraction: 0.971145}`
(ADR 0043), so the build takes 1.0297 kg of product per kg of acrolein.

## D-015 Heat integration: the reactor's steam heats the reboilers (2026-12-12)
Decision (with the user, closes I-05): the HP steam the reactor's salt coolers raise (E-101,
2500 kPa(a), Q3 = 12.64 MW) is let down through a let-down station with a desuperheater to the
450 kPa(a) reboiler header and heats the desorber C-401 (Q6, 8.85 MW) and the acrolein column
C-402 (Q9, 3.79 MW); LP steam from the site makes up the rest of C-402's reboiler (Q12,
1.07 MW). The reboilers need 13.71 MW against the reactor's 12.64 MW, so there is no surplus
to export; the design exports no steam. The flowsheet carries this as the step U101 (block RXN,
excluded from DWSIM: an energy balance only) with Q3 in and Q6 and Q9 out; scripts/acrolein_balance.py
reads Q3 and splits C-402's reboiler duty into Q9 and Q12, and stops if the reactor's steam does
not cover C-401's reboiler.
Basis, ASSUMED: heat for heat, i.e. the let-down is isenthalpic, the desuperheater's water and
the condensate return to the steam drum, and losses (blowdown, traps, radiation) are neglected;
the steam drum's feed water preheat is inside E-101. Per kg of product the LP steam import falls
from 1.83 to 0.143 kWh and the 1.69 kWh of HP steam export disappears.
Why: the steam the reactor raises at 2500 kPa(a) is worth more than LP steam, but a 60 kt/a
plant on a methionine site has no assured HP consumer, and the export would sit beside an LP
import of about the same heat (D-010 as first drafted). Using it in the plant cuts the steam
traffic over the battery limit from 3.5 to 0.14 kWh/kg and removes the co-product, and with it the allocation (D-014).
Effect on the LCA: the local screening result counts only direct CO2 (0.213 kg/kg, before
0.197 kg/kg after exergy allocation; the difference is the 7.5 % the steam export carried). The
Atlas reference impact, which counts direct emissions of the foreground and of the Atlas
producers it links (not the background heat from steam), rises from 1.148 to 1.241 kg CO2-eq/kg
for the same reason. The avoided LP steam is a background saving these figures do not show:
1.69 kWh/kg of condensing heat is about 2.9 kg of 450 kPa(a) steam (IAPWS-97 latent heat
2120 kJ/kg, SRC-9), indicatively about 0.5 kg CO2-eq per kg of acrolein at the direct emissions
of the library's natural-gas boiler (utility-steam-ng-boiler, 0.175 kg CO2-eq per kg of steam in
the Atlas build); our arithmetic, not part of the dataset.
Rejected: export of the HP steam with LP import (the first draft: an exergy allocation of the
steam, 7.5 % of the burdens, and no use on the site assured); a back-pressure turbine on the air
compressor K-101 instead of the let-down valve (it could drive K-101's 0.82 MW shaft from the
pressure drop; more equipment; a named variant, not designed: it would cut the electricity and
raise the LP make-up by the shaft work taken out of the steam).

## D-016 Acid-water incinerator in the foreground (2026-12-12)
Decision: the quench's acid water (S10: 4.2 t/h, 0.561 kg per kg of product, 84 wt% water,
12.6 wt% acrylic acid, 1.8 wt% acrolein, 1.4 wt% acetic acid) is burnt in the plant's own
liquid-waste incinerator X-502 (block INC), not left as an outside treatment gap. Why: the library
has no treatment entry that fits an aqueous organic waste (checked 2026-12-12: lci/mappings.yaml's
treatment entries are cooling water, wastewater, wastewater treatment and inert-waste landfill;
waste-incineration-1 burns municipal solid waste), and the incinerator's burden is mostly its own
support fuel and the CO2 of the organics, which a foreground energy balance gives.
- Conditions: the gas at 850 C for 2 s after the last combustion air, the minimum of the
  Industrial Emissions Directive for waste incineration (SRC-12, Art. 50(2)); the acid water holds
  no halogenated organics, so its 1100 C does not apply. Natural gas in an auxiliary burner keeps
  the temperature (Art. 50(3) names gas among the allowed fuels). 6 mol% O2 in the wet flue gas,
  ASSUMED (excess air for burnout). Destruction 99.99 % of each organic and of the methane,
  ASSUMED from the US hazardous-waste incinerator standard (SRC-13); the rest leaves in the flue
  gas (INC_* reactions in process/reactions.yaml, `phase: mixed` so that DWSIM converts the
  liquid as well).
- Energy balance (scripts/acrolein_balance.py, adiabatic, formation-enthalpy basis of
  process/materials.yaml, thermo's ideal-gas and liquid heat capacities and heats of vaporisation,
  SRC-9): the acid water enters as liquid at 50 C, the natural gas (taken as methane) and the air
  at 25 C; the two unknowns, natural gas and air, solve the energy balance to 850 C and the O2
  balance to 6 %. The organics give 3.54 MW (lower heating value); evaporating 3.5 t/h of water
  and heating 22.6 t/h of flue gas to 850 C needs 5.61 MW more from 404 kg/h of natural gas
  (0.0538 kg per kg of product) with 18.0 t/h of air. DWSIM's adiabatic X502 (process/simulation.yaml)
  checks it: 1127 K against the 1123 K aimed at; the difference is the fan's 10 K on the air,
  which the script neglects (ASSUMED). The fan K-501 (110 kPa(a), 0.70 isentropic, 0.95 motor,
  ASSUMED) takes 53.6 kW (Q13).
- Emissions: fossil CO2 0.312 kg per kg of product (0.148 from the natural gas, 0.164 from the
  acid water's organics, all from propylene); methane, acrylic acid, acetic acid, acrolein and
  acetaldehyde slip at 0.01 %. NOx, CO and products of incomplete combustion are not estimated
  (lca/lca.yaml emission_exclusions incinerator-pollutants). Heat recovery (a waste-heat boiler
  on the 850 C flue gas) and flue-gas cleaning are not designed; heat recovery would raise steam
  and is a named variant, not modelled.
- LCI: the natural gas (feed:NGF) is linked in the Atlas build like the library's other fuels,
  the shared natural-gas entry by mass as methane (lca/mappings.yaml, `atlas: false` so that it
  is not taken for hda-1's fuel gas, which shares the slug methane); the combustion air is free;
  the acid water is no longer an exchange.
Effect: the local screening footprint (direct emissions only) rises from 0.213 to 0.525 kg
CO2-eq per kg; the Atlas reference impact (foreground and linked Atlas producers' direct
emissions) from 1.241 to 1.558 kg CO2-eq per kg (+0.312 the incinerator's CO2, +0.0055 the fan's
power through iron-steel-1's power link), and dl-methionine-1's, which links this product, from
0.848 to 0.975 kg CO2-eq per kg (library main of 2026-12-12 with the shared chilled-water entry). The natural gas's supply chain is background and not in these
figures.
Rejected: a shared treatment entry (none fits, above); recovering the acrylic acid (D-006);
burning the acid water in the regenerative oxidiser X-501 (a vapour-phase unit; atomising 4.2 t/h
of water would need the same support fuel and a different oxidiser).

## D-017 The Aspen Plus cross-check (2026-12-18)
An Aspen Plus V14 model of the simulated gas section (`process/aspen/acrolein-1.inp`, `.bkp`,
mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built
with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`,
ADR 0110, 0113). It carries the compressors K101, K102 and K501, the mixers, the reactor R101
and the incinerator reactors X501 and X502 (RSTOIC with the conversions of the DWSIM model),
the quench cooler E201, the specified splits V201 and C301, the off-gas split X301 and the
recycle tear S12 (Broyden). The recovery section REC and the steam system stay outside, as in
D-012. Peng-Robinson (PENG-ROB) on both sides, as in D-012.
Hand edits to the draft: three aliases whose bare formula Aspen does not resolve or resolves
to the wrong compound, each checked by its normal boiling point: acetaldehyde `C2H4O-1`
(293.9 K), acetic acid `C2H4O2-1` (392.0 K) and acrylic acid `C3H4O2-1` (414.0 K; the bare
`C3H4O2` is a compound that boils at 344.8 K). Acrolein (`C3H4O`, 327.4 K) and propylene
(`C3H6-2`, 225.2 K) are the intended compounds. The draft's note on RSTOIC (conversions in
parallel unless `SERIES=YES`) was reviewed: the parallel application reproduces DWSIM's
reactor outlet to 1e-6, so it is left as drafted. With the three aliases Aspen ends with no
error and one warning: the recycle compressor K102's feed (S12, saturated gas at 306 K) is
below its dew point and Aspen flashes it in two phases, as DWSIM does.
Property data compared: standard Peng-Robinson on both sides; Aspen's pure-component constants
and binary parameters from its databank, DWSIM's from its own. Neither is qualified for this
mixture (D-012).
Result: the two models agree. All 17 material streams within 0.01 % in flow, 0.2 K in
temperature (S31 -1.9 K) and 3e-6 in mole fraction; the energy streams Q1, Q2, Q13 within
0.1 %, Q3 (R101) +0.2 %, Q4 (E201 quench cooler) +0.9 %. The only listed difference is S32
(flue gas of the incinerator X502): 1120 against 1127 K (-7.1 K), **property data** (heat
capacities and formation enthalpies of CO2, H2O and N2 at about 1100 K of the two packages
in an adiabatic combustion), **convention** (enthalpy basis) in part; not critical (no
sizing value of the plant depends on it beyond the oxidiser's material limit, for which the
more demanding 1127 K stays). S7 and S8 (reactor and cooler outlets) have no plant value to
compare. No difference is critical and none stays open.

## ASSUMED values (summary)
1. Capacity 60 kt/a, 8000 h/a (D-002). 2. Feed grade and state (D-003). 3. Reactor inlet
propylene 6 %, water 8 %, O2 ratio 1.8 inside the sources' ranges (D-004). 4. Pressures (D-004).
5. By-product split (D-005). 6. Quench recoveries and 50 C (D-006). 7. Absorber recoveries, 30 C
and 150 mol/mol (D-007). 8. Desorber and rectifier recoveries, temperatures, reflux ratios and
pump data (D-008). 9. Oxidiser destruction efficiencies (D-009). 10. Utility levels and drive
efficiencies (D-010). 11. Inhibitor rate (D-011). 12. Catalyst charge, density and life (D-014).
13. Boiler feed water at 378 K for the steam raised (D-005). 14. Service life 25 a. 15. The
steam let-down heat for heat, without losses (D-015). 16. The incinerator's 6 mol% O2, 99.99 %
destruction, fan data and the fan's heat neglected in the script (D-016).

## Open items
- I-01 Product specification and capacity: owner input (D-002); a purer grade would need a
  second column or an azeotropic dehydration.
- I-02 Closed 2026-12-12: the acid water is incinerated; recovery on a site with an acrylic acid
  plant is a named variant, not modelled (D-006).
- I-03 Reactor feed flammability, mixing order, O2 trips, relief; acrolein containment and
  detection; HAZOP at basic engineering (D-013).
- I-04 Acrolein-water phase behaviour (liquid-liquid split, azeotrope) with sourced parameters,
  then a rigorous model of C-401 and C-402 and a check of the reflux ratios and steam (D-008).
- I-05 Closed 2026-12-12: the reactor's steam heats the reboilers (D-015). Open within it: the
  steam system's losses and a back-pressure turbine on K-101 as a variant.
- I-06 Closed 2026-12-12: SRC-6 and SRC-8 read in the original PDFs (source register, D-013).
- I-07 Catalyst charge and life from an open source, and the composition of the very catalyst of
  SRC-1 (DE-A 29 09 597, not read). Its background is closed 2026-12-27 by a component proxy with
  bismuth and iron (D-014, library #1782).
  Hydroquinone closed 2026-12-12 by the shared estimate proxy (D-011). The acid water's
  treatment is closed by the foreground incinerator (D-016).
- I-08 The incinerator's heat recovery (a waste-heat boiler would cover part of the LP steam
  make-up), flue-gas cleaning, NOx and CO, and its start-up fuel; the regenerative oxidiser's
  start-up fuel (D-009, D-016).
