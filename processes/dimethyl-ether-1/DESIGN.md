# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Dimethyl ether (DME) by gas-phase dehydration of methanol, issue
ChemE-as-Code/process-library#951, a continuous Tier 2 entry of the library and node M4 of the
Port of Rotterdam set (tracker #1887). Concept stage: design basis, a balanced BFD/PFD solved by
DWSIM through core, duties, an equipment list and a preliminary gate-to-gate LCI. Out of scope:
P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-17): library `main` at d4046a6b with the core pin b20bbccd
(cheme-as-code 1.17.0), DWSIM 9.0.5 in its container. Built from open sources only; no
encyclopedia or licensed-database values. Every number below is either taken from a source of the
register (with its locator), calculated (by DWSIM or by `scripts/equilibrium.py`), or marked
ASSUMED with its reason.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Tan, M.; Ibarra-Gonzalez, P.; Nikolic, I.; Ramirez Ramirez, A. (2024) Representative model of the Port of Rotterdam input data. 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0. The dataset of the paper Tan, M. et al. Understanding the level of integration in existing chemical clusters: case study in the Port of Rotterdam. Circular Economy and Sustainability 5(1):125-146 (online 2024), doi:10.1007/s43615-024-00410-5 | node M4 (Dimethyl ether): input link from M1 (90.086 kt/a, vapour at 1 bar and 64.3 C, mass fractions methanol 0.998072, water 0.001452, ethanol 0.000475); product PS-DME (64.546 kt/a, 10 bar, 40 C, DME 0.999911, methanol 8.93e-5 by mass); WS-PRG1 purge 0.128 kt/a; WS-WATER 25.412 kt/a at 40 C with 0.000453 methanol by mass; energy flows in TJ/a: MP steam 775.76, LP steam -20.09, LLP steam -11.43, electricity 24.78, cooling water 753.38, chilled water 130.23 | read (open data, CC BY 4.0, NOTICE.md); individual values only, Aspen Plus results of the authors, not plant data | D-002, D-003, D-006, D-010, benchmarks |
| SRC-2 | DCMR Milieudienst Rijnmond (2022) draft decision on the environmental permit of the DME plant at Rotterdam-Europoort (Nouryon Performance Formulations B.V.), ter inzage legging til-2022-1030, bijlage 1033682, https://repository.officiele-overheidspublicaties.nl/Bijlagen/TerInzageLegging/2022/til-2022-1030/1/bijlage/1033682.pdf | Blad 10 (sheet 10 of 18): the 2012 revision permit expanded production to 50 kt/a, a methanol pipeline (2013) and wastewater treatment (2014) were permitted; Blad 14: the plant produces 50 kt/a of DME from methanol; Blad 15: no process furnaces, heating with steam from the neighbouring Exxon system, only an emergency flare, about 20 kt/a of wastewater with methanol and DME traces treated on site, and the section on the BAT conclusions for energy efficiency: average heat demand 3.2 MW as steam supplied by Exxon, energy use 1,400,000 kWh electricity, 9,000 Nm3 gas, 72,000 GJ heat, 93 % of it heat (no year given for these figures) | read (public government document); facts only | D-002, D-007, D-010, benchmarks |
| SRC-3 | Toyo Engineering (2012) TOYO DME Technology brochure, https://toyo-eng.com/wordpress/wp-content/uploads/2022/12/TOYO_DME.pdf | p. 2: alumina-based catalyst, vaporised methanol feed, 1.0 to 2.0 MPa(g), inlet 220 to 250 C, outlet 300 to 350 C, methanol conversion to DME 75 to 80 % in the reactor; DME and methanol columns, methanol recycled; p. 2: four licensed dehydration plants in China, 10 to 210 kt/a, started 2003 to 2008 (the brochure does not say adiabatic or fixed bed: that is our reading of its inlet and outlet temperatures, D-001) | read (licensor brochure, public); facts only | D-001, D-004, D-005 |
| SRC-4 | US 4,560,807 A (Mitsubishi Chemical, 1985): Process for the production of dimethyl ether useful as a propellant, https://patents.google.com/patent/US4560807A/en | gamma-alumina catalyst, 2 to 50 kg/cm2(G), example at 11 kg/cm2(G); effluent partly condensed (10 to 90 wt%) ahead of the first column; DME column at 10 kg/cm2(G) with reflux ratio 2.0, methane and ethane in its overhead; methanol column at atmospheric pressure with reflux ratio 2.0, methanol taken as a side stream and methyl formate overhead; ethyl methyl ether, methyl formate and formal named as impurities that build up | read (Google Patents); facts only | D-001, D-005, D-006 |
| SRC-5 | EP 0 270 852 B1 (RWE-DEA, 1992): Process for the preparation of pure dimethyl ether, https://patents.google.com/patent/EP0270852B1/en | gamma-alumina with 0.0001 to 0.5 wt% SiO2; 140 to 500 C and 1 to 50 bar, examples at 270 to 290 C and 10 bar; DME column at 5 to 10 bar; reports its odourless product at below 10 ppm methanol (basis not stated; a reported property, not a limit); CO2, N2 and light hydrocarbons in the overhead gas; methyl formate, hydrocarbons and other traces in the crude DME | read (Google Patents); facts only | D-004, D-005, D-006 |
| SRC-6 | Nouryon (2025) Dimethyl ether technical bulletin (personal care), https://www.nouryon.com/globalassets/inriver/resources/technical-bulletin-personalcare-dimethyl-ether-global-en.pdf | purity at least 99.99 wt%; vapour pressure 4.1 bar(g) at 20 C | read (producer's public bulletin); facts only | design basis, D-006 |
| SRC-7 | Cabrera-Gallardo et al. (2026) A narrative review of dimethyl ether production technologies with a focus on landfill biogas potential as feedstock. Methane 5, 16, doi:10.3390/methane5020016 | route comparison: indirect route (through methanol) at 220 to 400 C and 1 to 30 bar; direct route from synthesis gas at 250 to 300 C and 2 to 20 bar with a bifunctional catalyst | read (open access, CC BY 4.0); facts only | D-001 |
| SRC-8 | PubChem, dimethyl ether (CID 8254) and methanol (CID 887); the `chemicals` 1.5.2 package (ideal-gas heat capacities, formation enthalpies and Gibbs energies) | compound identity, CAS 115-10-6 and 67-56-1; GHS classification of DME (CID 8254: H220 extremely flammable gas, H280 gas under pressure); ideal-gas data for the equilibrium script | open data / MIT-licensed package | D-004, D-008, D-009 |
| SRC-9 | processes/methanol-1 of this library | product grade AA methanol (99.95 wt% methanol, 0.05 wt% water) and its LCI dataset | library data, CC BY 4.0 | D-003, D-011 |
| SRC-10 | Ohno et al. (2006) New direct synthesis technology for DME (dimethyl ether) and its application technology. JFE Technical Report No. 8, pp. 34-40, https://www.jfe-steel.co.jp/en/research/report/008/pdf/008-06.pdf | p. 34: a 100 t/d demonstration plant for direct synthesis from synthesis gas, built by Nov. 2003, run Dec. 2003 to Jan. 2004 and June to Aug. 2004, product purity 99.6 %; p. 35: slurry-bed reactor at 260 C and 5 MPa | read (company technical report, public); facts only | D-001 |

## D-001 Route and boundary (2026-12-17)

Decision: methanol dehydration in the gas phase over gamma-alumina in one adiabatic fixed bed
(2 CH3OH = CH3OCH3 + H2O; the adiabatic fixed bed is our reading of SRC-3's inlet and outlet
temperatures, a rise of about 80 K with no cooling named, not a statement of the brochure),
followed by a DME column under pressure that takes DME overhead and a methanol column near
atmospheric pressure whose overhead methanol is recycled and whose bottoms water leaves to
treatment. Boundary: from liquid methanol at the battery limit to liquid DME to
storage and process water to the site's treatment; storage, loading, flare and the wastewater
treatment are outside.

Reason: this is the route the issue names and the one the licensor brochure (SRC-3), both
patents (SRC-4, SRC-5), the Rotterdam permit (SRC-2: DME from methanol) and the Rotterdam model
(SRC-1: node M4 fed by node M1) describe. It needs methanol only, which the library has
(methanol-1).

Demonstrated scale of the routes (issue #951 asks for it before the reference case is chosen):
methanol dehydration is commercial, at 50 kt/a in Rotterdam (SRC-2, Blad 10 and 14) and in four
licensed plants of 10 to 210 kt/a in China started 2003 to 2008 (SRC-3, p. 2); direct synthesis
from synthesis gas reached a 100 t/d demonstration plant (slurry bed, 260 C, 5 MPa) run in 2003 and
2004 (SRC-10, pp. 34-35). Bio-DME pilots and renewable-DME units named on the issue were not read
for this entry.

Rejected: direct synthesis from synthesis gas over a bifunctional catalyst (SRC-7: 250 to 300 C,
2 to 20 bar; demonstrated at 100 t/d, SRC-10) is the variant of a future entry: it replaces the
methanol plant and this plant together and needs syngas, CO2 removal and a different separation
(DME / CO2 / methanol), so it is a different process, not an option of this one. Liquid-phase dehydration with sulfuric acid
(historic) and catalytic distillation are not modelled.

Assumptions: one product grade (aerosol grade, D-006); no fuel-grade variant.

## D-002 Capacity, product and operating hours (2026-12-17)

Decision: 50 kt/a of DME in 8000 h/a, 6250 kg/h at the plant gate (ASSUMED capacity).

Reason: the Rotterdam plant's permitted capacity is 50 kt/a (SRC-2: Blad 10, the 2012 permit
expanding production to 50 kt/a; Blad 14, it produces 50 kt/a). The Rotterdam model's node M4
makes 64.546 kt/a (SRC-1), a modelled output, not a nameplate; the permit is the real plant's
figure, so it sets the size. 8000 h is the library's usual concept-stage figure (ASSUMED).

Rejected: 64.5 kt/a (the model's output, not a plant's capacity).

Assumptions: turndown 60 % (not checked).

## D-003 Feed: methanol-1's product (2026-12-17)

Decision: fresh methanol as methanol-1 delivers it, grade AA, 99.95 wt% methanol and 0.05 wt%
water, liquid at 300 kPa(a) and 313 K (S1). Its rate, 8700 kg/h, was set (ASSUMED) to give
6250 kg/h of DME and confirmed by the simulation (6250.4 kg/h).

Reason: the issue asks for the feed from processes/methanol-1 in its product grade; the LCI links
that dataset (D-011).

Deviation from Rotterdam: node M4 takes its methanol from M1 as a vapour at 1 bar and 64.3 C with
0.05 wt% ethanol (SRC-1). This entry takes a liquid, which costs the vaporiser E-101 the latent
heat of the fresh methanol (roughly 2.5 MW of its 4.0 MW, our estimate at about 1 MJ/kg), and models no ethanol (no component for
it, and no purge to take it out).

## D-004 Reaction model: conversion with an equilibrium check (2026-12-17)

Decision: a conversion reactor at 80 % methanol conversion per pass (ASSUMED, the upper end of
the 75 to 80 % of SRC-3), adiabatic, at about 980 kPa(a) inlet with a 30 kPa bed drop
(ASSUMED). No side reactions. The heat of reaction, -24.4 kJ per mol of DME at 298 K, and the
equilibrium constant follow from the ideal-gas data of SRC-8 (process/reactions.yaml).

Check (`cheme run scripts/equilibrium.py`): the equilibrium constant falls from 29 at 473 K to 7.4
at 623 K. With the simulated inlet (339.2 kmol/h methanol at 493 K), the bed's adiabatic outlet is
616.0 K in DWSIM and 628.7 K on the ideal-gas data of SRC-8; the equilibrium conversion there is
0.848 and 0.842, so 80 % approaches it to 94 to 95 %. Both outlet temperatures sit inside the
300 to 350 C of SRC-3. The difference between them comes from the two enthalpy data sets; it is not
resolved (core reports R-101's energy closure as not evaluated for NRTL). It is worth about
80 kW of the plant-level energy gap stated in D-008.

Reason: no catalyst volume is sized at the concept stage, so a kinetic bed model would change no
balance figure. Published rate laws for gamma-alumina exist, but none was read and checked for
this entry; a kinetic model is an open item.

Rejected: an equilibrium reactor (it would give 84 to 85 %, above the licensor's figure).

Assumptions: no side reactions. The patents name traces without an open selectivity: methane and
ethane in the DME column overhead and methyl formate, ethyl methyl ether and formal as impurities
(SRC-4); CO2 and light hydrocarbons in the overhead gas and methyl formate in the crude DME
(SRC-5). CO and hydrogen from methanol decomposition are our own expectation (ASSUMED), not named
in either patent. None is modelled, so there is no light-ends vent and no purge. The Rotterdam
model has a small purge (0.128 kt/a, SRC-1).

## D-005 Reactor section and heat exchange (2026-12-17)

Decision: feed drum V-101 (fresh plus recycled methanol), pump P-101 to 1000 kPa(a) (ASSUMED,
inside the 1 to 2 MPa(g) of SRC-3 and at the 10 bar of SRC-5's examples), vaporiser E-101 with MP
steam to 418 K (ASSUMED: about 8 K above the dew point at 990 kPa(a)), superheater E-102 against
the reactor effluent to 493 K (220 C, the lower end of SRC-3's inlet range, to keep the adiabatic
outlet below the equilibrium limit), R-101, and the effluent cooler E-103 to 363 K with cooling
water (ASSUMED), which condenses part of the effluent ahead of the DME column (SRC-4: 10 to 90 wt%
condensed). Pressure drops 10 kPa per exchanger side (ASSUMED).

Reason: the simplest train that matches the sources' conditions and closes in DWSIM.

Rejected: a second feed / effluent exchanger (E-100, a feed preheater against the effluent after
E-102). With it the model had three recycle loops and DWSIM did not converge within 900 s; it was
dropped. Its heat recovery is part of the open heat-integration item (D-010).

Assumptions: the minimum approach of E-102 is 10 K (ASSUMED); E-102 recovers 450 kW.

## D-006 Separation: two columns, shortcut models (2026-12-17)

Decision:

- C-201, DME column, 880 kPa(a) condenser and 900 kPa(a) reboiler (ASSUMED, inside SRC-5's 5 to
  10 bar; DME condenses at about 312 K against cooling water). Light key DME, heavy key methanol;
  methanol in the distillate 1.44e-5 mol (10 ppm by mass, ASSUMED as the design specification:
  SRC-5 reports its odourless product at below 10 ppm methanol, basis not stated, and sets no
  limit; the product, 99.999 wt% DME, meets SRC-6's 99.99 wt%); DME in the bottoms 1e-4 mol
  (ASSUMED: it returns with the recycle); reflux ratio 2.0 (SRC-4's example).
- V-201 lets the bottoms down to 160 kPa(a) (ASSUMED).
- C-202, methanol column, 120/150 kPa(a) (ASSUMED, near atmospheric as in SRC-4). Light key
  methanol, heavy key water; methanol in the bottoms 2.5e-4 mol, about 450 ppm by mass, the
  methanol of node M4's process water (SRC-1); water in the distillate 0.005 mol (ASSUMED);
  reflux ratio 1.5 (ASSUMED). SRC-4's atmospheric methanol column runs at reflux 2.0, but it also
  takes the methanol as a side stream and methyl formate overhead, which this column, with no side
  reactions modelled, does not; 1.5 is 1.6 times the Underwood minimum of 0.94 below. Taking 2.0
  would raise the boil-up by the factor 3.0/2.5, so the C-202 reboiler and condenser by about
  350 kW each (our scaling, about +0.06 kWh of LP steam per kg of DME, +5 % on dme-specific-heat).
- E-202 cools the process water to 313 K (40 C, as node M4's water leaves, SRC-1).

Both columns are DWSIM shortcut (Fenske-Underwood-Gilliland) columns. Results: C-201 minimum
reflux 0.23, minimum stages 7.5, about 9.6 theoretical stages at reflux 2.0; C-202 minimum reflux
0.94, minimum stages 9.1, about 16.6 stages at 1.5. Both reflux ratios are above the minimum.

Reason: DWSIM's rigorous column did not converge for C-201 (30 stages, reflux 2.0, first with a
bottoms purity, then with a bottoms flow specification): the split spans about 312 to 430 K
across a wide-boiling three-component mixture. The shortcut model gives the duties and the
product compositions for a concept balance.

Rejected: tuning the rigorous column further (stage count, feed stage, initial profiles); kept as
an open item.

Compositions of C-202's products: DWSIM's shortcut column returns the key specifications but
does not renormalise the other components, so its S12 summed to 1.000023 and S13/S14 to 0.999988.
They were closed by hand on the non-key majority component (S12 methanol 0.994724 to 0.994700543,
S13/S14 water 0.999738 to 0.99975), keeping the key specifications and the flows; the change is at
most 2.3e-5 and the C-202 component balance still closes (process/flowsheet.yaml, comment at S12).
A re-run of `cheme process simulate --fill` writes DWSIM's values again and needs the same step.

Known limitation, C-201 bottoms temperature: the shortcut column gives S10 at 394.1 K, but the
bubble point of its composition at 900 kPa(a) is about 421 K (our independent flash with the
`thermo` package and DO-UNIFAC, which reproduces DWSIM's other saturated outlets S9, S12 and S13
within 0.2 K). The bottoms are therefore about 27 K subcooled, and their enthalpy is low by about
110 to 190 kW (depending on the liquid enthalpy basis). The C-201 reboiler Q3 (MP steam) is
understated and the C-202 reboiler Q6 (LP steam) overstated by about that amount, since the
hotter S11 would flash more (vapour fraction about 0.17 instead of 0.09) ahead of C-202. The total
steam is about unchanged; the split moves to about 0.89 to 0.90 kWh/kg of MP and 0.22 to 0.23
kWh/kg of LP steam (D-007). The flowsheet keeps DWSIM's values; rigorous columns (open item 2)
remove the discrepancy.

## D-007 Utilities and energy (2026-12-17)

Decision: MP steam at 1100 kPa(a) (457 K) for E-101 and the reboiler of C-201, LP steam at
450 kPa(a) (421 K) for the reboiler of C-202, cooling water 298 to 305 K for E-103, both
condensers and E-202, electricity for P-101 (motor efficiency 0.95, pump 0.65). All levels and
efficiencies ASSUMED. Steam is counted as heat delivered (condensate returned).

Result (DWSIM, design case), per kg of DME: MP steam 0.870 kWh, LP steam 0.251 kWh, together
1.120 kWh (4.03 GJ/t); cooling water 1.153 kWh; electricity 0.0009 kWh. E-101 takes 58 % of the
steam, the reboiler of C-202 22 % and that of C-201 20 %. With the C-201 bottoms at their bubble
point (D-006) the total stays, but the split becomes about 0.89 to 0.90 kWh/kg of MP and 0.22 to
0.23 kWh/kg of LP steam, and the reboilers about 22 to 23 % (C-201) and 20 to 21 % (C-202).

What rests on assumptions: every duty is calculated, but from ASSUMED specifications. The C-202
reboiler (22 % of the steam) rests on a distillate water that no source gives and on a reflux
ratio of 1.5 that departs from the 2.0 of SRC-4's methanol column (D-006: 2.0 would add about
350 kW);
the vaporiser (58 %) rests on the ASSUMED choice of no further heat recovery (D-010) and on the
sourced 80 % conversion, which sets the recycle; the C-201 reboiler (20 %) on the patent's reflux
ratio.

Not in the flowsheet: reflux, bottoms and product pumps, the cooling-water circulation (in the
cooling-water utility), instruments, buildings and any refrigeration. The electricity is
therefore a floor, far below both references (D-010).

## D-008 Property package (2026-12-17)

Decision: NRTL with an ideal vapour in DWSIM 9.0.5, DWSIM's own interaction parameters.

Reason: polar components (methanol, water, DME) below 10 bar; core's method selection points to
an activity-coefficient model. The run record (process/simulation-run.json) reports no missing
interaction parameter, but whether DWSIM's NRTL set holds a measured DME-water pair was not
verified; the results are a concept balance, not a validated model. DME and water are only partly
miscible; the column liquids hold enough methanol to stay one phase, and no liquid-liquid split
was checked (ASSUMED).

Plant-level energy balance: the utilities remove about 196 kW net (core's record,
process/simulation-run.json: heat in -200.8 kW, work 5.3 kW), but the reaction heat of the
materials.yaml formation data, with the vaporisation enthalpies, needs about 400 to 445 kW removed
for the same feed S1 and products S9 and S14 (our check). The gap of about 200 to 250 kW, about 3 %
of the utility duties, comes from DWSIM's NRTL enthalpy reference, which core does not verify
(it reports the plant closure as unsupported); about 80 kW of it is the R-101 outlet difference of
D-004. S13 leaves C-202 at or just above its bubble point, so E-202's 268 kW includes some latent
heat (about 60 kW over the about 204 kW of liquid cooling): part of the LP steam of C-202 is
rejected again in E-202. A cross-check of the reactor section with Peng-Robinson, whose reference
core verifies, is an open item (5).

## D-009 Safety notes (2026-12-17)

Not studied at the concept stage. DME is an extremely flammable gas held liquid under pressure (GHS
H220 and H280, SRC-8), stored under its own vapour pressure of 4.1 bar(g) at 20 C (SRC-6);
methanol is flammable and toxic. The relief, flare and vent systems,
area classification and a HAZOP are open items.

## D-010 Comparison with the Rotterdam node M4 and the permit (2026-12-17)

Values of SRC-1 (Tan et al. 2024, 4TU dataset doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545,
node M4) and SRC-2 (permit), per kg of DME (our conversions):

| figure | this entry | node M4 (SRC-1) | permit (SRC-2) |
|---|---|---|---|
| methanol feed, kg/kg | 1.392 | 1.3957 | - |
| process water, kg/kg | 0.392 | 0.394 | about 0.4 (20 kt/a at 50 kt/a) |
| methanol in the process water, ppm by mass | about 445 | 453 | traces |
| methanol in the product, ppm by mass | 10 | 89 | - |
| product | 880 kPa(a), 313 K, liquid | 10 bar, 40 C | - |
| steam heat, kWh/kg | 1.12 | 3.34 (MP, gross; some LP/LLP exported) | 0.40 (72,000 GJ/a at 50 kt/a, a lower bound); the 3.2 MW average gives 0.51 in 8000 h, 0.56 in 8760 h |
| electricity, kWh/kg | 0.0009 | 0.107 (plus 0.56 kWh/kg of chilled water) | 0.028 (whole site) |
| cooling water, kWh/kg | 1.15 | 3.24 | - |

Deviations and why:

- Methanol: 0.3 % below node M4. The feed here carries no ethanol and the plant has no purge; only
  the methanol in the water and the product is lost (the stoichiometric floor is 1.3910 kg/kg;
  the feed figure counts the 0.05 wt% water of the grade AA methanol, which is most of the 0.06 %
  above the floor).
- Steam: this entry sits between the two references, 2.8 times the permit's figure and a third of
  the model's. The plant recovers heat only in E-102; E-101 vaporises the liquid feed with steam
  while E-103 rejects 3.2 MW of effluent heat to cooling water and the C-201 condenser rejects
  2.0 MW at about 312 K. A real plant (no furnace, 3.2 MW of bought steam, SRC-2) vaporises part of
  the feed against the effluent and may boil the methanol column against it. That integration is
  the main open item of this entry; it was not modelled because a second effluent exchanger did
  not converge (D-005). Node M4's higher steam use is a model figure whose heat recovery is not
  documented; it is not adopted.
- Electricity: only P-101 is in the flowsheet (D-007). No chilled water is used: at 880 kPa(a),
  inside the column pressures of SRC-4 and SRC-5, the DME condenses against cooling water. Node
  M4 uses chilled water; the dataset does not say for which unit.
- Product purity: 10 ppm methanol (ASSUMED design specification; SRC-5 reports its odourless
  product at below 10 ppm) against node M4's 89 ppm; both meet 99.99 wt%.

The KPIs of benchmarks/oxygenates.yaml (dme-specific-methanol, -heat, -electricity) are bound to
these references; all three are outside the single-value references with the reasons above.

## D-011 Preliminary gate-to-gate LCI (2026-12-17)

Decision: `cheme assess lca --write` builds the foreground inventory per kg of DME (S9) from the
solved flowsheet. Core's own study links no background: every feed, utility and treatment is
`missing:` with the activity it should link to. The Atlas build links methanol to methanol-1's
dataset and the MP and LP steam as heat from steam (lca/mappings.yaml), power, cooling water and
wastewater through the shared lci/mappings.yaml. Single product, no allocation; the process water
is a waste to treatment.

Gaps (reported, never 0): the gamma-alumina catalyst (no open charge or life found), fugitive
emissions (no P&ID component count), non-routine releases to the flare, and the light-ends vent
that a real plant has (no side reactions modelled, D-004). Storage losses are outside the
boundary.

## D-012 C-201 and C-202 stay shortcut columns in DWSIM, which does not converge them; the rigorous design is RADFRAC in Aspen (D-013) (2026-12-19)

ADR 0118 and 0119, process-library tracker #1963: `cheme process rigorous-spec` seeded both columns from the shortcut run of D-006 (C-201: 12 stages, feed stage 9, reflux 2, bottoms 204.114 kmol/h; C-202: 20 stages, feed stage 7, reflux 1.5, bottoms 135.954 kmol/h). Neither column converges in DWSIM's `DistillationColumn` inside the flowsheet's recycle (S12). D-006 recorded the same for C-201 earlier (30 stages, reflux 2, with a purity and then a flow spec).

Attempts, 13 set-ups (stages / feed stage / reflux, the seed's bottoms flows): 10 with both columns rigorous and 3 with C-201 alone (C-202 kept as the shortcut). **C-201** (DME against methanol and water, 880 / 900 kPa(a)): 12 / 9 / 2 (the seed), 20 / 14 / 2, 30 / 20 / 3, 20 / 12 / 4, and alone 30 / 20 / 3, 40 / 25 / 3, 30 / 22 / 5: "Solver reached the maximum number of iterations without converging" whenever C-201 is the column that is reported; in the runs where the report names C-202 instead, C-201 is not shown to have converged (the run stops at the first failing column). **C-202** (methanol against water, 120 / 150 kPa(a)): 20 / 7 / 1.5 (the seed), 25 / 12 / 2, 30 / 15 / 2, 30 / 14 / 2: maximum iterations; 40 / 20 / 2.5 and 45 / 25 / 3 stop at "Failed to fulfill mass balance for Methanol" (relative error 0.17 to 0.18 %, against the 0.1 % tolerance), the mode of core#591 that no solver or tolerance setting closes. Purities were not relaxed.

Both columns therefore stay shortcut columns in `process/simulation.yaml` (unchanged: C-201 with 10 ppm(wt) methanol in the DME and 1e-4 DME in the bottoms, C-202 with 2.5e-4 methanol in the process water and 0.005 water in the recycle, D-006). **The rigorous design is now in Aspen RADFRAC (D-013, ADR 0119)**: C-201 with 20 stages and C-202 with 28 stages, both meeting the key fractions. The duties of D-006 (C-201 reboiler 1 408 kW and condenser 1 972 kW, C-202 reboiler 1 566 kW and condenser 1 757 kW) stay the DWSIM values of the shortcut columns, which ADR 0118 treats as screening values; D-013 gives the RADFRAC duties and the more demanding value for sizing.

## D-013 C-201 and C-202 rigorous in Aspen RADFRAC; the Aspen Plus model of the plant (2026-12-19)

**Columns (ADR 0118, 0119).** DWSIM keeps the shortcut columns of D-006 (D-012: its rigorous column does not converge on either); Aspen RADFRAC holds the rigorous design of both, with the specifications of D-006 as the targets and the seeds of D-012 as the start. Total condensers, as in the shortcut. The key fractions are the plant's (limits: methanol in the DME 1.44e-5, DME in the bottoms 1e-4, water in the recycled methanol 0.005, methanol in the process water 2.5e-4); all are met, none relaxed.
- **C-201 (DME column): 20 stages, feed stage 12, reflux ratio 2.0 (SRC-4, kept), 880 / 900 kPa(a).** The seed (12 stages, feed 9) does not reach the keys in RADFRAC: 6.3e-3 methanol in the DME (limit 1.44e-5). Trials with the distillate held at the DME made (stages / feed stage, reflux 2.0): 14 / 9 gives 6.4e-4, 16 / 10 gives 1.2e-4, 18 / 11 gives 1.2e-11 but 1.01e-4 DME in the bottoms, so 20 / 12 is the first round count with margin on both. The distillate is varied (SPEC/VARY) until the bottoms hold 1e-4 DME; it settles at 135.69 kmol/h, the DME made (half the methanol fed). Results: methanol in the DME S9 5e-14 (limit 1.44e-5), DME in the bottoms S10 1.0e-4 (limit 1e-4, the specification); top 312.6 K, bottom 419.9 K. **Condenser 1 990 kW, reboiler 1 810 kW** (shortcut: 1 972 and 1 408 kW, +0.9 % and +28.5 %).
- **C-202 (methanol column): 28 stages, feed stage 14, reflux ratio 1.5 (kept), 120 / 150 kPa(a).** The seed (20 stages, feed 7) gives 1.3e-2 methanol in the bottoms and 0.03 water in the distillate. Trials (stages / feed stage): 24 / 11 gives 1.3e-3 and 0.0074, 26 / 13 gives 2.8e-8 and 0.0048, and 28 / 14 is taken for margin. The distillate is pinned at 68.21 kmol/h (the recycle the loop needs: the unconverted methanol, 3e-4 DME and the water that makes 0.005). A SPEC/VARY on the water in the distillate converges in Aspen's batch engine but not in the COM run of the cross-check ("manipulated variable outside its bounds"); the pinned flow converges in both. Results: water in the recycle S12 0.0050 (limit 0.005), methanol in the process water S13 6e-9 (limit 2.5e-4: the key is not binding, since the loop's methanol balance sets the loss), DME in the recycle 3.0e-4; top 342.0 K, bottom 384.6 K. **Condenser 1 660 kW, reboiler 1 370 kW** (shortcut: 1 757 and 1 566 kW, -5.5 % and -12.5 %).
The flowsheet converges with the recycle S12 as the only tear (the effluent loop through E-102 is closed by the heat stream QE102), with no error and no warning.

**The Aspen Plus model (new).** `process/aspen/dimethyl-ether-1.inp` and `.bkp` (user name removed), the mapping `process/simulation.aspen-plus.yaml`, the record `process/simulation-run.aspen-plus.json` and `.md` (ADR 0110). `cheme process aspen-input` drafted it from the flowsheet (the shortcut columns as DSTWU, each with two design specs) and the draft was edited by hand: C-201 and C-202 as RADFRAC. The whole plant is modelled (P-101, E-101, E-102 as two heaters joined by a heat stream, the conversion reactor R-101 as RSTOIC at 80 %, E-103, V-201, E-202). Property method NRTL as in DWSIM (D-008). Sources:
- **Compounds**, each checked with a one-component flash at 101.325 kPa: methanol `CH4O` 337.7 K, water 373.2 K and **DME as `C2H6O-1`, 248.4 K** (materials.yaml 248.3 K). The bare formula `C2H6O` is ambiguous (`C2H6O-2` is ethanol).
- **Binary parameters.** In Aspen's batch engine the databank `VLE-IG` supplies the NRTL parameters of methanol-water only; the pairs with DME have no data (ideal, as in DWSIM's set, where D-008 could not confirm a measured DME-water pair). **The COM run does not retrieve them**: the same input gave zero parameters there, an ideal methanol-water solution (the C-201 bottoms at 429.1 K instead of 419.9 K, 0.9 % of the methanol lost in the process water, another steady state of the recycle). The parameters are therefore written into the input (`PROP-DATA NRTL-1`): a(MEOH,H2O) = -0.693, a(H2O,MEOH) = 2.7322, b = 172.987 and -617.269 K, c = 0.3, valid 298.14 to 373.15 K), **as Aspen's batch engine retrieves them** (copied from `PROPERTY-REP PARAMS` on 2026-12-20; the first version of this model had b = 173.02 and -617.32 K, refitted to Aspen's activity coefficients, which was within 2e-4 K and 0.01 kW of the retrieved values: S10 419.9314 against 419.9316 K in the batch engine, Q3 1 810.38 against 1 810.39 kW, nothing else changed at the recorded precision). With them the batch engine and the COM run give the same solution. The same defect was in the other NRTL plants of the library, whose Aspen results had an ideal liquid until they were corrected the same way (2-ethylhexanol-1, ethyl-acetate-1, n-butyraldehyde-1, oxo-butanols-1, and the explicit parameters of ethylene-glycol-1 and propylene-glycol-1).
Core#580 (DSTWU with NRTL gives a negative minimum stage count; the design-spec loops do not converge) is worked around here, not fixed: the command still drafts DSTWU.

**Differences DWSIM against Aspen (ADR 0113)**, shortcut columns on the DWSIM side. Flows agree within 0.1 % and the compositions within 3e-5, except the methanol of the process water (6e-9 against 2.5e-4, S13 and S14: DWSIM's specification, Aspen's loop balance). The feed pump Q1 is -3.9 %.
- **Model choice** (shortcut against rigorous column). C-201 reboiler Q3 +28.5 % (1 810 against 1 408 kW) and the bottoms S10 at 419.9 against 394.1 K (+25.8 K): the shortcut column's bottoms are subcooled (D-006, bubble point about 421 K by our independent flash), RADFRAC holds the bubble point. Critical (MP steam). C-202 reboiler Q6 -12.5 % (1 370 against 1 566 kW) and condenser Q7 -5.5 %: the shortcut's hotter, overstated feed (D-006) and its 20 equilibrium stages against RADFRAC's 28. E-202 Q8 -20.4 % (213 against 268 kW): Aspen's process water is a saturated liquid with nothing left to condense, DWSIM's carries latent heat (D-008). Not critical (below 300 kW).
- **Property data / energy reference** (D-008). The reactor outlet S6 at 623.6 against 616.0 K (+7.6 K), S7 at 563.2 against 547.7 K (+15.5 K), and E-103 Q5 +13.6 % (3 642 against 3 207 kW) with it. The energy-reference gap of D-008 (DWSIM's NRTL enthalpy basis) shows as a temperature, not as a model error. Critical (cooling water, 436 kW).
- Sizing takes the more demanding value of each (ADR 0113): C-201 condenser 1 990 kW and reboiler 1 810 kW (Aspen), C-202 condenser 1 757 kW and reboiler 1 566 kW (DWSIM's shortcut), E-103 3 642 kW (Aspen), E-101 4 029 kW (DWSIM, Q2 is -3.5 % in Aspen).
The rigorous design needs an AspenTech licence to repeat; DWSIM reproduces only the shortcut.

## ASSUMED values (register)

Capacity 50 kt/a (after SRC-2) and 8000 h/a; turndown 60 %; fresh methanol rate 8700 kg/h;
conversion 80 % (upper end of SRC-3); P-101 outlet 1000 kPa(a), efficiencies 0.65 and 0.95;
E-101 outlet 418 K; E-102 cold outlet 493 K (lower end of SRC-3) and approach 10 K; pressure drops
10 kPa per exchanger side and 30 kPa over the bed; E-103 outlet 363 K; C-201 pressures 880/900
kPa(a) and DME in its bottoms 1e-4; V-201 160 kPa(a); C-202 pressures 120/150 kPa(a), water in its
distillate 0.005 and reflux 1.5 (SRC-4's methanol column: 2.0, D-006); 10 ppm(wt) methanol in the
DME as the design specification (SRC-5 reports below 10 ppm); CO and hydrogen as expected
decomposition traces (not named in the patents); utility levels (MP 1100, LP 450 kPa(a),
cooling water 298 to 305 K); ambient 303 K; no side reactions; no liquid-liquid split; the tear-stream start values.
Taken from sources (not ASSUMED): C-201 reflux 2.0 (SRC-4), methanol in the process water and its
313 K (SRC-1), the feed grade (SRC-9).

## Open items

1. Heat integration (D-010): vaporise the feed against the effluent and the DME condenser; the
   main lever on the steam figure.
2. Rigorous columns in DWSIM (D-006, D-012; the RADFRAC design in Aspen is done, D-013); a converging DWSIM column removes the hand closure of C-202's
   compositions and the subcooled C-201 bottoms (about 110 to 190 kW shifted from the MP to the
   LP steam).
3. Kinetic bed model and catalyst volume, life and charge (D-004, D-011).
4. Side reactions, light-ends vent and purge (D-004).
5. The difference between DWSIM's and the ideal-gas adiabatic outlet (D-004) and the plant-level
   energy gap of about 200 to 250 kW (D-008); a Peng-Robinson cross-check of the reactor section;
   NRTL parameters for DME-water (D-008).
6. Pumps, refrigeration and the other electricity users (D-007).
7. Safety studies (D-009).
8. Direct synthesis from synthesis gas as a separate entry (D-001).
9. The side stream and methyl-formate draw of SRC-4's methanol column, and the reflux ratio of
   C-202 against it (D-006).
