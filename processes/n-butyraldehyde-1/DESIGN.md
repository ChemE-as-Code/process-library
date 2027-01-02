# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
n-Butyraldehyde (n-butanal) by propylene hydroformylation and n/iso-butanal distillation, issue
ChemE-as-Code/process-library#1735, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core and DWSIM, duties, equipment list and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-12): library `main` at 0da9aeaa with cheme-as-code 1.17.0. The oxo
section is the one of `processes/2-ethylhexanol-1` (its DESIGN.md D-001, D-003, D-004 and
D-009, issue #511), taken with its sources, splits and conversions unchanged; what is new here
is the boundary (D-001), the product (D-005) and the column model (D-008).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work or in 2-ethylhexanol-1's (its source register, whose rows SRC-1 to SRC-7 are the
same works). The ids keep 2-ethylhexanol-1's numbering; its SRC-4 (registry identifiers) is not
needed here, and SRC-8 to SRC-11 are new.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 684 750 A, G. Kessen, B. Cornils, W. Gick, E. Wiebus, J. Hibbel, H. Bach, W. Zgorzelski (Ruhrchemie AG), priority DE 3530839, 1985-08-29: Process for the production of 2-ethyl-hexanol, https://patents.google.com/patent/US4684750A/en | example: propene with an aqueous solution of about 400 mg Rh per litre and trisulfonated triphenylphosphine, 115-125 C, 50 bar CO/H2 1:1, about 30 min; crude 5.0 wt% isobutanal, 94.0 % n-butanal, 1.0 % higher boilers; n/iso column of 100 theoretical plates, "50 to 80 kPa" (absolute or gauge not stated), head 60-70 C, bottom 90-100 C, overhead 99.9 % isobutanal and 0.1 % n-butanal, bottoms 0.2 % isobutanal, 98.8 % n-butanal and 1.0 % butanols, aldols and higher boilers (re-read 2026-12-12) | read (Google Patents); patent, facts only | D-001, D-004, D-005 |
| SRC-2 | US 4 523 036 A, B. Cornils et al. (Ruhrchemie AG), priority DE 3234701, 1982-09-18: Process for the preparation of aldehydes, https://patents.google.com/patent/US4523036 | 125 C, 5000 kPa; Rh 50-800 ppm in the aqueous solution; CO:H2 preferably 1:1; the crude separated uncooled and its dissolved olefin stripped by synthesis gas in countercurrent and returned; the cycle gas recycled by a compressor, part vented; the reaction heat heats the aldehyde distillation | read in #511 (Google Patents); patent, facts only | D-004, D-007 |
| SRC-3 | US 4 148 830 A, R. L. Pruett, J. A. Smith (Union Carbide), priority 1975-03-07: Hydroformylation of olefins, https://patents.google.com/patent/US4148830A/en | homogeneous Rh with excess triphenylphosphine at low pressure, the products vaporised off the catalyst solution | read in #511; patent, facts only | D-001 (rejected alternative) |
| SRC-5 | processes/propylene-pdh-1, processes/2-ethylhexanol-1, processes/trimethylolpropane-1 (this library) | the propylene grade (chemical grade with 0.5 mol% propane); the oxo section's design; the consumer's n-butanal feed (pure n-butanal, 0.610 kg/kg of TMP) | library | D-001, D-003, D-009 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | the formation enthalpies, heats of vaporization and heat capacities of 2-ethylhexanol-1's SRC-6 for the components of this plant (propylene, propane, CO, hydrogen, nitrogen, n- and isobutanal, water, butyl butyrate); liquid densities of n-butanal at 391 K (703 kg/m3) and propylene at 298 K (506 kg/m3); the isobutanal vapour pressure behind D-005's head pressure | open-source packages queried in #511; single values, facts only, with their source; not open data (library ADR 0037) | materials, reactions, scripts/balance.py |
| SRC-7 | Ullmann's Encyclopedia of Industrial Chemistry, "Butanals"; Cornils and Kuntz's reviews of the Ruhrchemie/Rhone-Poulenc process | - | not read (licensed); leads for the per-pass conversion, the rhodium losses and the merchant n-butanal grade | route lead only |
| SRC-8 | DWSIM 9.0.5 (GPL-3.0), in cheme-as-code's Docker image | its NRTL package and compound data (n-butanal, 2-methylpropanal, n-hexyl acetate), its shortcut column (Fenske-Underwood-Gilliland) | open-source software, run here | D-005, D-008 |
| SRC-9 | US 7 935 850 B2, R. F. Caers, E. T. A. Van Driessche (ExxonMobil Chemical Patents Inc.), priority 2004-03-22: Process for hydroformylation of propylene, https://patents.google.com/patent/US7935850 | Table 1, a calculated material balance of a low-pressure Rh oxo plant with gas recycle and vent to fuel: propylene feed 0.642 and 0.683 kg, vent 0.078 and 0.120 kg per kg of n- plus isobutyraldehyde at 99.5 and 95.0 mol% propylene; syngas H2/CO 1.18 with 2 mol% methane and CO2; the loss mainly the propane purge, which takes propylene with it | read 2026-12-12 (Google Patents); patent, facts only | D-009 (benchmark) |
| SRC-10 | Wikipedia, Hydroformylation, https://en.wikipedia.org/wiki/Hydroformylation, section on the Ruhrchemie/Rhone-Poulenc process (it cites Baerns et al., Technische Chemie, Wiley-VCH 2006, and Wiebus and Cornils, Chem. Ing. Tech. 66 (1994) 916, neither read) | less than 1 ppb rhodium lost over a catalyst charge's life; TPPTS in about 50-fold excess; n/iso 96 : 4 | read 2026-12-12; CC BY-SA text, facts only; **a secondary source**: the textbook it cites for the loss was not read | D-009 (rhodium consumable) |
| SRC-11 | B. Bibouche, D. Peral, D. Stehl, V. Soederholm, R. Schomaecker, R. von Klitzing, D. Vogt (2018) Multiphasic aqueous hydroformylation of 1-alkenes with micelle-like polymer particles as phase transfer agents, RSC Advances 8, 23332-23338, https://doi.org/10.1039/C8RA04022B | introduction: the Ruhrchemie/Rhone-Poulenc process separates the products at a Rh leaching in the ppb range (citing its refs. 2 and 3) | read 2026-12-12 (open access, CC BY-NC 3.0); secondary, a fact only | D-009 (corroborates SRC-10's order of magnitude) |

## D-001 Route, boundary and why a process of its own (2026-12-12)

Issue #1735 asks for an LCI dataset of n-butanal, the main feed of trimethylolpropane-1 (0.610 kg
per kg of TMP), and says no new route is needed: 2-ethylhexanol-1 already makes n-butanal in its
n/iso column before the aldol step. The library offers, in order of preference:

1. **A second flowsheet case of 2-ethylhexanol-1 with its own dataset** (ADR 0034,
   `cheme assess lca --write --case <case>`). Rejected because it cannot express the product: in
   core 1.17.0 a design case's dataset keeps the study's reference product, functional unit and
   basis and changes only the stream states (core `case_dataset.py`, ADR 0045 of core: "the
   reference product, the functional unit, the basis and the documentation are the study's");
   a flowsheet case (`cases:`) carries no topology of its own, so a case cannot send C-102's
   bottoms to a product terminal instead of the aldol step. Its dataset would still be "1 kg of
   2-ethylhexanol", and its title "2-Ethylhexanol ..., case <case>". ammonium-nitrate-1's and
   carbon-capture-1's files in `lca/datasets/` are hand-written Tier 1 datasets, not cases;
   co2-electrolysis-bpm-1's two skid cases make the same product.
2. **A small process of its own, the oxo section only** (chosen): this folder. It reuses
   2-ethylhexanol-1's sourced design basis unchanged (feeds, reactor, conversions, splits,
   purge, specifications, enthalpy data), so the n-butanal here is the n-butanal there, and
   adds what a product of its own needs: a product terminal, the column simulated in DWSIM
   (D-008) and the LCI with its allocation (D-009).
3. **A new library mechanism** (an intermediate-product export of a process, a per-case
   functional unit): not needed, and it would need an ADR.

Route (as 2-ethylhexanol-1 D-001): the oxo route with the aqueous biphasic rhodium catalyst of
Ruhrchemie (SRC-1, SRC-2), CH2=CHCH3 + CO + H2 -> n-butanal (and isobutanal); the n/iso split in
one 100-plate column. The boundary is the plant gate: propylene and synthesis gas in, utilities
from the site, the off-gas to the site's fuel gas, the decanted water to the site's treatment,
n-butanal and isobutanal to storage.

Rejected, as in 2-ethylhexanol-1: the low-pressure homogeneous Rh/triphenylphosphine oxo (Union
Carbide, SRC-3), the alternative named in the issue as "LP oxo", which vaporises the products
off the catalyst solution; its open patent gives no full train with a product split, and taking
it would make this n-butanal differ from 2-ethylhexanol-1's for no sourced reason. The cobalt
high-pressure oxo: no open source with process data read.

The two plants stay separate projects with one design basis: a change to the oxo section of
2-ethylhexanol-1 (its D-004) should be made here too. They are not one site: each buys its own
propylene and synthesis gas, so their inventories add without double counting.

## D-002 Capacity and operating hours (2026-12-12)

120 kt/a of n-butanal into C-102 in 8000 h (15.0 t/h), ASSUMED: a normalisation basis for the
inventory, of the order of 2-ethylhexanol-1's oxo section (17.2 t/h), not an owner figure. The
rate specification `rate` sets the propylene for it; the product carries 15.0 t/h of n-butanal
in 15.2 t/h of product (D-005).

## D-003 Feeds (2026-12-12)

As 2-ethylhexanol-1 D-003: propylene from propylene-pdh-1 at chemical grade with 0.5 mol%
propane, pumped liquid at 5.2 MPa(a); synthesis gas H2/CO about 1:1, 2 % hydrogen-rich, with
1 mol% inerts (nitrogen standing for methane, CO2 and argon), ASSUMED; no library process makes
this grade, so it is an LCI gap (D-009). Demineralised water replaces the water the crude takes
out of the catalyst phase. No hydrogen and no caustic: those are 2-ethylhexanol-1's downstream
steps.

## D-004 Hydroformylation and the oxo loop (2026-12-12)

2-ethylhexanol-1 D-004 unchanged: R-101 at 5 MPa(a) and 393 K; per pass 90.0 % of the inlet
propylene to aldehydes (ASSUMED), split 94.0 : 5.0 between n- and isobutanal as SRC-1's crude;
0.5 % of the propylene to propane (ASSUMED); the heavies, 1.0 wt% of the crude, as butyl
butyrate in a second step of the vessel (R102). The crude is separated uncooled (V-101, 4950
kPa(a)), pumped (P-101) to the stripper C-101, where the fresh synthesis gas strips 99.5 % of
the dissolved propylene and propane back to R-101; 5 % of the cycle gas is purged (X101).
Every split is ASSUMED, the values of 2-ethylhexanol-1's flowsheet. The design specifications
`syngas` (1.5 mol CO per mol propylene in R-101's feed) and `water` (1.0 wt% water in the
stripped crude) are the same. Result: 221.7 kmol/h of aldehydes formed (n/iso 18.8 : 1 by
mole), 99.3 % of the propylene fed; the rest leaves as propane and dissolved propylene with the
purge and C-102's vent.

## D-005 n/iso column and the product (2026-12-12)

C-102 has 100 theoretical plates (SRC-1) and takes isobutanal overhead at SRC-1's 99.9 wt%
(0.1 wt% n-butanal) and leaves n-butanal below with SRC-1's 0.2 wt% isobutanal. The bottoms are
the product: **n-butanal 98.7 wt% with 0.2 wt% isobutanal and 1.1 wt% heavies** (SRC-1: 98.8,
0.2 and 1.0 wt%; the model's heavies are 1.0 wt% of the crude, a little more of the bottoms
without the isobutanal and the water). This is the stream 2-ethylhexanol-1 sends to its aldol
step, which is what #1735 asks for. No rerun column: a merchant grade of 99.5 wt% or more would
need one (a trial in DWSIM, n-butanal overhead at 110 kPa(a) and reflux 0.5, gave a 2.4 MW
reboiler on MP steam, 0.16 kWh/kg), but no open source read gives the grade a consumer buys,
and the library's consumer, trimethylolpropane-1, takes its n-butanal from US 3 183 274 A,
whose example uses 98 % butyraldehyde (its SRC-1). The heavies stay in the product and are
counted in it; the consumer link counts the n-butanal alone (D-009).

Pressures: SRC-1 gives "50 to 80 kPa" and a head of 60-70 C. Isobutanal boils at 60-70 C at
about 89-123 kPa (thermo's vapour pressures, SRC-6, checked 2026-12-12), so the pressure cannot be the head's
absolute pressure together with those temperatures; it may be a gauge pressure or the column's
pressure drop. The temperatures are taken as the governing fact: head 100 kPa(a) (337 K in
DWSIM), bottom 170 kPa(a) (0.7 kPa per theoretical plate, ASSUMED; 366 K in DWSIM, inside
SRC-1's 90-100 C). The column therefore needs no vacuum pump; its vent goes to the fuel gas
header at 150 kPa(a). (2-ethylhexanol-1 D-004 takes 50 kPa(a) at a 338 K head; that pair is
inconsistent by the same vapour pressures, which is a point for its own review.)

Reflux: DWSIM's shortcut gives a minimum reflux of 63.6 and 36.5 minimum stages for these
purities (D-008); at 1.1 times the minimum, 70 (ASSUMED factor, as 2-ethylhexanol-1), it needs
84 theoretical stages, inside SRC-1's 100. **Superseded: the design reflux is 110 at 94 stages, from
the rigorous column (D-012 to D-014).** (2-ethylhexanol-1's Underwood estimate at a constant
relative volatility of 1.43 at 338 K gives 45.5; DWSIM's volatility over the column's 337-366 K
is lower.)

The crude's dissolved gases leave through C-102's vent and its water, carried overhead, is
decanted from the reflux drum: only the organic phase is refluxed (as 2-ethylhexanol-1). The
model takes both out ahead of the simulated column in the component split C102V (L-5), the vent
and the water cooled to 313 K in the overhead (Q4).

Amendment (2026-12-12, owner's decision on the review of the first version): the product grade
stays 98.7 wt%. It is the integrated feed grade of the library's consumers of n-butanal (the
aldol step of 2-ethylhexanol-1, and trimethylolpropane-1, which links this product at its
n-butanal content, D-009), and no open source read gives a merchant specification. A merchant
grade of 99.5 wt% or more, with a rerun column taking the n-butanal overhead from the heavies, is
a named variant that is not modelled; the DWSIM trial above gives the order of its steam. The
pressures stay the temperature-consistent 100/170 kPa(a) chosen above; the same inconsistency of
SRC-1's pressure in 2-ethylhexanol-1 is raised in its follow-up issue (D-009).

## D-006 Product coolers (2026-12-12)

The isobutanal distillate (E-102) and the n-butanal bottoms (E-103) are cooled to 313 K for
storage on cooling water (ASSUMED temperature, as 2-ethylhexanol-1's products).

## D-007 Heat and power: every energy flow (2026-12-12)

The oxo section's energy comes from `scripts/balance.py` (balance-output contract, library ADR
0027), 2-ethylhexanol-1's script reduced to this plant, on the same basis: formation enthalpies
at 298.15 K, constant liquid and ideal-gas heat capacities and heats of vaporization (SRC-6). The
column and the coolers come from DWSIM (D-008).

| stream | duty, kW | what |
|---|---|---|
| Q8 | 9921.0 | C-102's reboiler E-104 (Aspen RADFRAC, D-014; 4802.0 from DWSIM's shortcut column before D-014) |
| Q1, Q17 | 7644.7, 30.8 | all of R-101's heat (hydroformylation, heavies) to that reboiler through its cooling register (SRC-2) |
| Q19 | 2245.5 | the part of the reboiler that R-101's heat does not cover, on MP steam (D-014) |
| Q18 | 0.0 | the rest of R-101's heat to its trim cooler on cooling water: none in the design case (2842.7 before D-014) |
| Q5 | 10025.0 | C-102's condenser (Aspen RADFRAC, D-014; 6564.8 from DWSIM's shortcut column before D-014) |
| Q4 | 12.4 | C-102's vent and decanted water cooled to 313 K in its overhead |
| Q6, Q7 | 11.9, 506.4 | the isobutanal and n-butanal coolers (DWSIM) |
| P1 | 17.8 | K-101 (isentropic 0.75, drive 0.95, ASSUMED) |
| P6 | 2.4 | the crude pump P-101, 4950 to 5100 kPa(a) (efficiency 0.60, ASSUMED) |
| P3 | 55.9 | the propylene feed pump from 1800 kPa(a) at the battery limit (ASSUMED) to 5200 kPa(a), 30.9 kW, and 25 kW for the reflux, product and effluent pumps (ASSUMED allowance) |

Per kg of n-butanal product: 0.148 kWh of MP steam, 0.695 kWh to cooling water, 0.0050 kWh of
electricity (no steam and 0.656 kWh to cooling water until 2027-01-01, D-014). R-101's heat, 7.68
MW at 393 K, is below C-102's reboiler need of 9.92 MW at 366 K: all of it goes there and MP steam
covers the rest. The water's boil-up and condensation in C-102 (about 0.1 MW, L-5) is in neither
simulator's column: it would add about 0.1 MW to the steam (0.007 kWh/kg) and to the cooling
water, not counted.

Update 2027-01-01 (core v1.18.0 pin): the DWSIM run was recorded again with unchanged inputs. Q1
4829.8 became 4802.0 kW, Q6 35.0 became 11.9 kW and Q7 511.0 became 506.4 kW, and
scripts/balance.py's Q18 (R-101's heat less Q1) 2814.9 became 2842.7 kW; cooling water stays
0.656 kWh/kg. The core pin before (c84e4d2) gives the same values: the record of
2026-12-12 predates DWSIM worker changes that left its fingerprint unchanged. Q6 is now 2 % below
Aspen's 12.2 kW (the -65 % of D-010's cross-check is gone) and Q7 1.4 % above Aspen's 499.3 kW.
This is the model before D-014 (the feed at 200 kPa(a), reflux 70, no steam), whose Q1 was the whole
reboiler duty; the table above is the design since.

## D-008 The DWSIM model (2026-12-12)

**Amended by D-014 (2027-01-01):** the simulated part now begins with the liquid S23 at the
stripper's pressure and the let-down valve VLV102, and the shortcut column runs at reflux 110; the
text below is the first model (feed S17 at 200 kPa(a), reflux 70).

`process/simulation.yaml`: DWSIM 9.0.5 simulates C-102 as a shortcut column (keys isobutanal and
n-butanal, the product purities of D-005 as mole fractions, reflux 70, total condenser) and the
coolers E-102 and E-103. The feed is the degassed and dried crude S17 with propagate's flow and
composition at the stripper's temperature. The oxo section (M101 to K101), C102V and M501 are
excluded: no property package of core covers the aqueous Rh crude with dissolved gases at
5 MPa (L-2), and C102V has three outlets. The run converged (`process/simulation-run.json`);
the plant's energy closure is 9e-7 kW.

- **Property package.** NRTL, with DWSIM's own parameters where it has them and Raoult's law
  otherwise. The recorded facts (polar, parameters not known, no liquid-liquid split, low
  pressure) make core recommend UNIFAC, which the DWSIM route does not run; NRTL is the closest
  package it runs. The two butanals are isomers of one functional group, so their mixture is
  close to ideal; the column's reflux and duties rest on their vapour pressures. Amendment
  (2026-12-12): the owner accepted NRTL as the substitute for UNIFAC; it is recorded as
  `method_selection.substitution` in `process/simulation.yaml` with this reason and its known
  limitation (no check of the n/iso pair against measured VLE, which the minimum reflux of 63.6
  carries), so core reports it as an accepted substitution (`process-sim-method-substituted`)
  instead of the warning.
- **Heavies surrogate.** DWSIM has no butyl butyrate: n-hexyl acetate stands in (its isomer,
  C8H16O2, normal boiling point 444.7 K against 438.1 K). It stays in the bottoms either way.
- The coolers' outlet temperatures and the column's pressures are ASSUMED (D-005, D-006).

## D-009 LCI and allocation (2026-12-12)

Preliminary gate-to-gate inventory from the design case (`lca/lca.yaml`), per kg of n-butanal
product (98.7 wt%). Mass allocation between n-butanal and isobutanal (95.14 : 4.86): the
isomeric aldehydes of one hydroformylation, which here, unlike in 2-ethylhexanol-1, pass the
same steps. The library hierarchy (docs/system-model.md section 2) gives no physical
relationship (both liquids at 313 K, neither a fuel); the WBCSD price rule needs prices that are
not sourced, so mass is taken and the deviation recorded in `lca.yaml`, as 2-ethylhexanol-1 and
trimethylolpropane-1 do. The isobutanal is a co-product sold to storage, as in 2-ethylhexanol-1
(where neopentyl-glycol-1 takes it).

In the Atlas build: the propylene to propylene-pdh-1 and the make-up water as deionised water
(`lca/mappings.yaml`); electricity, cooling water and the decanted water's treatment through
the shared proxies. Gaps: the synthesis gas (no library producer of the 1:1 grade) and the
off-gas to the site's fuel gas, the same gaps as 2-ethylhexanol-1. (Amended 2026-12-12, at
the end of this decision: energy allocation with the off-gas as a co-product, and the synthesis
gas to an estimate proxy.)

Consumer (2026-12-12): trimethylolpropane-1's n-butyraldehyde feed (`feed:BA`, which counts pure
n-butanal) links to this dataset's `product:NBAL` with `content: {component: NBAL, fraction:
0.987182}` (ADR 0043): 1.013 kg of product per kg of n-butanal counted, the heavies and the
isobutanal bought with it.

Benchmarks (`benchmarks/oxygenates.yaml`): the propylene feed per kg of n- plus isobutanal,
0.591 kg/kg, and the off-gas, 0.031 kg/kg, are bound to the calculated plant balance of a
low-pressure Rh oxo plant (SRC-9): 0.642 to 0.683 kg/kg of propylene and 0.078 to 0.120 kg/kg of vent at 99.5
to 95.0 mol% propylene. Both values lie below the range, explained there: this plant turns
99.3 % of the propylene fed into aldehydes because D-004's stripping and 5 % purge are
ASSUMED, where the reference vents propane with propylene and converts about 94.6 %. The
difference is a review item of D-004 (and of 2-ethylhexanol-1's D-004), not a sourced advantage
of the aqueous process.

Amendment (2026-12-12, purge): the owner asked to replace the ASSUMED 5 % purge with a sourced
one if an open source cited here gives it. None does. SRC-9 gives only the total vent mass per kg
of an LP oxo plant whose gas recycle carries the unconverted propylene, with no purge fraction,
no vent composition and no propylene loss; SRC-2 says only that part of the cycle gas is vented.
A trial on a copy of this folder (propagate only) shows the purge is not what separates the two:
a 20 % purge brings the vent to 0.077 kg/kg (inside SRC-9's range) but moves the propylene only
from 0.591 to 0.595 kg/kg, since the cycle gas holds about 1 mol% propylene, and it vents
synthesis gas instead (0.482 against 0.439 kg/kg). Fitting the purge to SRC-9's vent would
therefore make the vent benchmark agree by construction and leave the propylene gap. The 5 %
purge stays ASSUMED and both benchmark results stay `explained`; the per-pass conversion and the
propylene recovery, which set the gap, are the open review item, raised for both oxo entries in
ChemE-as-Code/process-library#1764 (with SRC-1's column pressure of D-005).

Amendment (2026-12-12, catalyst): the rhodium lost from the catalyst phase is a consumable,
0.1278 kg/a (1.0e-9 kg per kg of product), linked to the shared `rhodium` entry. The value is the
upper bound of the one open statement found, less than 1 ppb of rhodium lost over a catalyst
charge's life (SRC-10); its basis, mass
of rhodium per mass of aldehyde made, is ASSUMED, as the statement names none. R-101 holds about
33 kg. No credit is taken for the rhodium recovered from a spent charge. The TPPTS ligand's
make-up stays unsourced: the same source gives the ligand's excess over rhodium (about 50-fold),
a charge, not a loss, and US 4 523 036 A says only that catalyst damage is acceptable. It is
listed in `lca.yaml` as a catalyst cut-off with that reason (as nitric-acid-1 lists its
unsourced catalysts); it holds no metal but sodium (C, H, O, P, S, Na).

Amendment (2026-12-12, oxo-chain gaps):

- **Rhodium source.** A primary open source for the Ruhrchemie/Rhone-Poulenc rhodium loss per kg
  of aldehyde was searched for and not found: the process's patents read here (SRC-1, SRC-2,
  US 7 935 850 B2) give the rhodium concentration, the catalyst handling and the recovery, not a
  loss; Cornils and Kuntz's reviews and Wiebus and Cornils (1994) have no open copy. The value
  stays, **from a secondary source**: SRC-10 (Wikipedia), whose cited textbook (Baerns et al.,
  2006) was not read; an open-access paper (SRC-11) states only "ppb range", also secondary. The
  upper bound and its ASSUMED basis are unchanged.
- **Synthesis gas** is linked to the shared estimate proxy synthesis-gas-h2-co-1-1 (library ADR
  0039; lci/mappings.yaml): 0.267 kg methane (0.372 m3 of natural gas) and 0.733 kg CO2 per kg
  by CH4 + CO2 -> 2 CO + 2 H2, the net reaction of steam reforming with CO2 import and reverse
  shift (or dry reforming), ASSUMED as the route; the CO2 is carbon-capture-1's conditioned
  by-product CO2 of an ammonia plant. Neither hydrogen-1 (pure H2 and steam) nor methanol-1
  (whose make-up gas is itself a gap) nor e-fuels-1 (no syngas product) exports a syngas, and
  acetylene-1's H2-rich gas is another grade (registry `synthesis-gas/acetylene-pox`, refused for
  this feed's `synthesis-gas/h2-co-1-1`). **What the proxy counts** (amended later on 2026-12-12,
  see the next amendment): the reactants and the reforming heat, 4.1185 MJ per kg of gas at the standard reaction
  enthalpy (+247.32 kJ/mol), as fired heat from natural gas (`heat-natural-gas-furnace`, the
  background's industrial furnace with its own efficiency and combustion CO2, the way the library
  counts its fired heaters). At this plant's 0.430 kg of gas per kg of n-butanal after allocation
  that is 1.77 MJ of heat, at least 0.035 kg of methane fired and 0.097 kg of fossil CO2 per kg
  of n-butanal. **Not counted**: furnace losses beyond the background's, unrecovered sensible
  heat, the gas plant's compression, CO2 removal and recycle. The link stays an estimate marked
  as one (TeR 4) and a lower bound; the feed's 1 mol% inerts are counted as synthesis gas
  (ASSUMED). A library producer of the 1:1 grade would take precedence without a change here.
- **Off-gas** (S22: the oxo purge and C-102's vent, LHV 21.7 MJ/kg) goes to the site's fuel gas
  header: an exported fuel, so a co-product (registry `oxo-off-gas`), allocated by energy in the
  cut-off build and credited only in the substitution variant (docs/system-model.md section 2),
  as in 2-ethylhexanol-1 (its D-010). Nothing in this plant burns it (no fired heater; the
  column takes R-101's heat), so "burnt on site replacing fuel" does not apply. The allocation
  becomes energy (LHV from SRC-6's formation enthalpies) between n-butanal (31.92 MJ/kg),
  isobutanal (31.81 MJ/kg) and the off-gas: 0.9322, 0.0475 and 0.0203 (mass was 0.9514 and
  0.0486); the two isomers split as by mass. The off-gas's substitution credit (avoided natural
  gas) is named in `lca.yaml`, not mapped.
- **C-102's vent** leaves the head at 100 kPa(a) for the fuel gas header at 150 kPa(a) (D-005):
  it needs a small vent compressor, as 2-ethylhexanol-1's K-102 (0.4 kW for its 38 kg/h); here
  the vent S15 is 34 kg/h of propane and propylene, about 0.4 kW by the same estimate (0.00003
  kWh/kg, 0.5 % of the plant's 0.005 kWh/kg), not counted (the model takes the vent out ahead of
  the column, L-5): an omission recorded here, below the inventory's precision.

Amendment (2026-12-12, open points of the oxo chain):

- **Reforming heat counted.** The shared proxy synthesis-gas-h2-co-1-1 had left out the
  reforming heat; it now takes 4.1185 MJ of fired natural-gas heat per kg of gas as an input
  (`use: heat-natural-gas-furnace`). ADR 0039 allows it: a `basis: non-mass` proxy may name any
  background entry in its own unit, and the proxy was already non-mass for the natural gas in
  m3. The furnace efficiency is the background activity's (ASSUMED to hold for a reformer
  furnace with convection-section recovery). Stating our own efficiency would need the fuel
  (natural-gas-m3) plus the combustion CO2 as an elementary flow, and a proxy has no emissions
  in the schema; that would take an ADR. A library fired-heater utility (like
  utility-steam-ng-boiler) would be the other way. The heat is a background input, so the
  Atlas-foreground reference impact of `build_lci --previous` does not change. A
  background-linked install counts it.
- **Purge and per-pass conversion: searched again, not found.** Read 2026-12-12 (Google
  Patents), facts only:
  - US 4 593 126 A (Ruhrchemie, 1984) gives the propylene converted per hour in a 50 L reactor
    at a constant propylene partial pressure, which yields no fraction.
  - US 4 801 754 A (Ruhrchemie, 1986) gives a space-time yield and a catalyst-solution
    withdrawal, with no vent and no conversion.
  - US 4 593 127 A (Union Carbide, 1985) concerns the homogeneous low-pressure process, not
    the aqueous one. Its simulated examples give vent streams of roughly 36 mol% propylene and
    25-31 mol% propane, and overall propylene efficiencies of 85 to 96 %, without a purge
    fraction or a per-pass conversion.

  Web searches for open reviews of aqueous biphasic hydroformylation found only qualitative
  statements. The per-pass conversion (D-004) and the 5 % purge stay ASSUMED, and the
  benchmark notes above stand. Union Carbide's 85-96 % brackets SRC-9's 94.6 %, and this plant's
  99.3 % lies above both: the same review item as before.
- **Rhodium: searched again, not found.** US 4 593 126 A and US 4 801 754 A give the rhodium in
  the catalyst solution only; US 4 801 754 A says that hardly any metal leaves with the product.
  US 6 863 872 B2 (Celanese, 2000) treats rhodium recovery from a homogeneous crude, not the
  aqueous process. SRC-10 and
  SRC-11 stay the secondary sources of the upper bound.

## D-010 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/n-butyraldehyde-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113): the shortcut column C-102 (DSTWU, keys isobutanal and n-butanal, the recoveries varied by design specifications to the product purities of D-005, reflux 70, 100/170 kPa(a)) and the coolers E-102 and E-103. The oxo section, C102V and M501 stay outside, as in D-008.

Hand edits to the draft: the aliases of three components whose bare formula is shared or names another compound, each found by its normal boiling point in a one-component flash: n-butanal `C4H8O-1` (348.0 K), isobutanal `C4H8O-2` (337.0 K) and n-butyl butyrate `C8H16O2-D1` (438.0 K; the bare `C8H16O2` boils at 558 K); and the databank `APV140 VLE-IG` added to the databank list so that Aspen retrieves its NRTL binary parameters (without it the batch engine warned that all NRTL pairs were zero). The model has no warning. Aspen reports one message, UDL01.18, that is the result below: the specified reflux is less than its minimum.

Property data compared: NRTL on both sides, but Aspen's retrieved binary parameters against DWSIM's own where it has them and Raoult's law otherwise (D-008); the n-butanal/isobutanal pair is not checked against measured VLE on either side.

Listed differences (ADR 0113):
- **Minimum reflux 70.55 against 63.6 (+11 %) and minimum stages 40.4 against 36.5; Q1 reboiler 4500.7 against 4829.8 kW (-6.8 %); Q5 condenser 6410.8 against 6564.8 kW (-2.3 %).** Classified **property data**: the two simulators have a different relative volatility of the two butanals over 337 to 366 K (Aspen's is lower). Critical: it changes the reflux and both column duties, because the design reflux of 70 is 0.8 % below Aspen's minimum, not 1.1 times above it (D-005). The duties of Aspen's shortcut at the specified reflux of 70 are not the duties of a column that works, as Aspen takes 2 x its minimum for the stages. Sizing value to use: the more demanding one: R = 1.1 x 70.55 = 77.6 and, scaled with (R+1), about 5350 kW (Q1) and 7270 kW (Q5); the flowsheet keeps 70 and DWSIM's duties until decided.
- **Q6 (E-102, isobutanal cooler) 12.2 against 35.0 kW (-65 %).** **Property data** (liquid and saturation enthalpy of the distillate), not critical: 23 kW of a 6.5 MW column. Q7 (E-103) -2.3 %.
- **Temperatures and flows:** S18 336.77 against 336.85 K and S20 365.24 against 365.56 K; flows and compositions agree (largest +9.5e-08 in a mole fraction), because the specs are the same product purities.

Nothing is a **model choice** (both are shortcut columns with the same keys and specs) or a **convention** difference. Open: the reflux question is issue #1945 (`needs:human`, `needs:aspen`; tracker #1942): it concerns 2-ethylhexanol-1 D-013 too, which has the same column at reflux 50.

Update 2026-12-20, the Aspen results of this entry and of D-012 ran with an ideal liquid: they came from a COM run of the `.bkp`, and a COM run does not retrieve the NRTL binary parameters that the batch engine takes from `APV140 VLE-IG` (the sentence above that Aspen "retrieves" them held for the batch engine only; in the COM runs every binary parameter was zero). The input now carries the retrieved pairs as `PROP-DATA NRTL-1` (n-butanal/isobutanal, n-butanal/water and butyl butyrate/water: 6 `BPVAL` rows copied from `PROPERTY-REP PARAMS`; the databank has no others for these components), the batch engine gives exactly the same results with and without them, the COM run now matches the engine (flows, temperatures and enthalpies within 1e-4), and the cross-check was recorded again. **The deviations against DWSIM did not change at the precision recorded**: reboiler 8 115 kW (8 115 before), condenser 10 025 kW, Q6 12.2 kW (-65 %), Q7 -2.3 %, S18 336.76 against 336.85 K, S20 365.24 against 365.56 K, largest difference in a mole fraction 1e-3 (S18 n-butanal: the shortcut sits at the limit, Aspen's column at 4e-9). At reflux 110 the key fractions follow from the mass balance (isobutanal leaves with the bottoms), not from the relative volatility. The DSTWU figures above (minimum reflux 70.55 against 63.6) reproduce in the batch engine, which always had the parameters (70.5533 on the draft of 2026-12-18). The classes stay as they are (property data for the minimum reflux and Q6; model choice per D-012): no sizing value changes.

## D-011 C-102 stays a shortcut column: DWSIM's rigorous column does not converge (2026-12-19)

ADR 0118 asks for a rigorous C-102. The shortcut seed from `cheme process rigorous-spec` (run of D-008, reflux 70, minimum 63.61): 94 stages (1.1 x Gilliland's 83.89, plus the condenser), feed stage 78 (Kirkbride, 4.48 stages above per stage below), reflux ratio 70, bottoms 209.572 kmol/h (distillate 10.77 kmol/h); Aspen's minimum (70.55, D-010) is above the reflux 70. The rigorous column was set with the reflux at 1.25 x Aspen's minimum (88) and the same stages and feed stage.

DWSIM's `DistillationColumn` does not converge for it. Every attempt stops with DWSIM's "Failed to fulfill mass balance" for n-butanal or isobutanal (relative error 0.2 to 2 %, tolerance 0.1 %): 94/78 at reflux 20, 45, 60, 70, 88, 100 and 300; 110/92, 120/100, 94/40, 94/60, 70/60, 60/50 and 50/40 at 88; 50/40 at 150. Only a 40-stage column at reflux 5 converges, and that is far below the minimum reflux (the purities are not met there). The separation needs a minimum reflux above 60 and about 40 minimum stages, so the column runs a reflux of about 950 kmol/h for a distillate of 11 kmol/h; the column's solver (the model schema has no setting for it) does not close the component balances at that ratio.

Recorded as ADR 0118's exception ("does not converge rigorously in a reasonable setup"): C-102 stays the shortcut column of D-005 and D-008, unchanged (reflux 70, DWSIM's minimum 63.6). The open reflux question of #1945 (Aspen's minimum 70.55 above the design reflux) is therefore NOT settled by a rigorous run; its decision stays with the owner, with the sizing value of D-010 (R = 1.1 x 70.55 = 77.6, or 1.25 x as tried here, 88) meanwhile. D-012 settles it with the Aspen RADFRAC design.

## D-012 C-102 rigorous in Aspen RADFRAC; DWSIM keeps the shortcut (2026-12-19)

ADR 0118 and 0119: C-102 takes its rigorous design from Aspen RADFRAC, because DWSIM's `DistillationColumn` does not converge for it (the 22 attempts of D-011: mass-balance errors for n-butanal and isobutanal). The DWSIM model keeps the shortcut column of D-005 and D-008 unchanged and fills the plant's streams; sizing takes the more demanding value (ADR 0113).

**Aspen RADFRAC design** (the committed `process/aspen/n-butyraldehyde-1.inp`, replacing DSTWU and its two design specifications): **94 stages, feed stage 78, reflux ratio 110** (seed from `cheme process rigorous-spec`: 94 / 78 / 70, bottoms 209.572 kmol/h; the stages and the feed stage are the seed's, the reflux is raised), total condenser, 100 / 170 kPa(a), bottoms 209.572 kmol/h (the shortcut's). Key fractions against the flowsheet's: isobutanal in the bottoms (S20) 0.00194 (limit 0.002), n-butanal in the distillate (S18) 8e-10 (limit 0.001). The reflux is what the rigorous column needs, not the shortcut's 70: at 94 stages 88 misses both keys (n-butanal in the distillate 0.013), 100 holds them in a column on its own but misses n-butanal in the distillate in the plant run (0.0022), 105 holds them; 110 is chosen (1.56 x Aspen's minimum of 70.55, D-010). Purities were not relaxed.

**Duties against the shortcut.** Reboiler 8 115 kW (shortcut 4 830 kW, +68.0 %), condenser 10 025 kW (6 565 kW, +52.7 %). The shortcut's reflux of 70 is below what the rigorous column needs at 94 stages (about 100); the difference is **model choice** (shortcut against stage-by-stage column), not property data: Aspen's minimum reflux of D-010 (70.55) already exceeded the shortcut's 70. Sizing and costing take Aspen's duties (the more demanding), the stages and feed stage of the RADFRAC design. The rigorous design needs an AspenTech licence to rerun; the DWSIM model alone reproduces the shortcut. #1945 (the shortcut's reflux below Aspen's minimum) is settled by this: the design reflux is raised to 110 for sizing. Which volatility to trust (item 1 of #1945) is settled in D-013.

Update 2026-12-20, C-102 against the retrieved parameters: with the NRTL binary parameters now in the input (D-010 update) the RADFRAC design keeps its **94 stages, feed stage 78, reflux ratio 110, bottoms 209.572 kmol/h** and meets the flowsheet's key fractions in the COM run (equal to the batch engine): isobutanal in the bottoms (S20) 0.001943 (limit 0.002; it is fixed by the distillate rate, 0.00194 before), n-butanal in the distillate (S18) 3.6e-9 (limit 0.001; 7.9e-10 with the ideal liquid), temperatures 336.76 / 365.24 K. Duties unchanged: reboiler 8 115 kW (8 115), condenser 10 025 kW (10 025). No re-tuning was needed; the reflux scan above (88 and 100 miss, 105 holds) was made with the ideal liquid and was not repeated, because 110 still holds with the real parameters by a wide margin.

## D-013 Which volatility of n-butanal and isobutanal the design trusts; the margin of C-102's reflux (2026-12-24, ADR 0113, issue #1945 item 1)

**Decision: C-102 keeps the RADFRAC design of D-012 (94 stages, feed stage 78, reflux ratio 110). The design trusts Aspen's pure-component vapour pressures and its NRTL pair; the ideal liquid on the same vapour pressures is the less favourable check and the design holds on it, with a reflux 8 % above what it needs. DWSIM's volatility is not trusted. No flowsheet, equipment-list or balance value changes.**

**The relative volatility, isobutanal over n-butanal** (inputs and scripts in `process/aspen/volatility-study/`; K values at the bubble point, isobutanal mole fraction x in the liquid):

| T (K) | thermo, Raoult | Aspen, ideal liquid | Aspen NRTL, x = 0.05 / 0.5 / 0.95 | DWSIM NRTL (own estimated pair), x = 0.05 / 0.95 |
|---|---|---|---|---|
| 337 to 338 | 1.436 | 1.429 | 1.437 / 1.442 / 1.384 | 1.429 (338 K) / 1.423 (337 K) |
| 345 to 347 | 1.419 | 1.415 | 1.427 / 1.428 / 1.368 | 1.429 (347 K) / 1.421 (345 K) |
| 355 | 1.398 | 1.397 | 1.414 / 1.409 / 1.348 | 1.429 (355 K) / 1.420 (356 K) |
| 366 | 1.376 | 1.377 | 1.397 / 1.388 / 1.325 | 1.431 (367 K) / 1.419 (366 K) |

- **Vapour pressures: three sources agree.** `thermo` (Wagner-McGarry for both) and Aspen's databank give the ratio within 0.5 % over the whole column range, falling from 1.43 at the head to 1.376 at the bottom. The Antoine fits that NIST's WebBook lists for the two butanals (from the 1959 data of Seprakova et al., valid up to 336 K for isobutanal and 347 K for n-butanal; the fits give 1.434 at 336 K and 1.415 at 347 K, extrapolated for the first) agree with `thermo` within 0.4 % between 310 and 336 K, with the same slope. A measured isobaric VLE of the pair exists (Wojtasinski, J. Chem. Eng. Data 8 (1963) 381, derived from isothermal total-pressure data); it could not be read here (no open access), so none of its numbers is used. NIST lists enthalpies of vaporization of the two butanals from it and from other work that differ by 0 to 2 kJ/mol, too scattered to decide the slope.
- **DWSIM's set is the outlier.** DWSIM's NRTL has no pair for the two butanals in its data; it estimates one (A12 = -160.7, A21 = 169.9, alpha 0.2 cal/mol, its "Estimated NRTL IP set"), and its vapour-pressure ratio is flat, 1.42 to 1.43 from 329 to 377 K. At the 366 K bottom that is 3 to 4 % above the three sources above, at the head 0.5 to 1 % below. The slope is what DWSIM gets wrong against three consistent sources, and it is why DWSIM's minimum reflux (63.6) is 10 % below Aspen's (70.55) in D-010. **Classified: property data (DWSIM's vapour pressure of one of the butanals, or its temperature dependence), not a model choice.** The plant's DWSIM shortcut values stay as D-008 recorded them.
- **The liquid pair.** Aspen's NRTL pair for the two butanals (a retrieved set valid 337.35 to 347.85 K, the two normal boiling points, which suggests a fit of isobaric data at 1 atm; the source is not stated in what Aspen prints) raises the volatility where isobutanal is dilute (the feed end, +0.6 %) and lowers it where it is concentrated (the distillate end, -3 % at 337 K), and the Raoult ratio is the less favourable at the bottom of the column. Neither basis is checked against measured VLE here.

**The design on both bases** (Aspen batch engine, RADFRAC, the plant's feed S17 and bottoms rate, 100 / 170 kPa(a); keys: n-butanal in the distillate at most 0.001, isobutanal in the bottoms at most 0.002):

| reflux ratio | reboiler (MW) | NRTL: n-butanal in D / isobutanal in B | ideal liquid: n-butanal in D / isobutanal in B |
|---|---|---|---|
| 88 | 6.13 | 1.3e-2 / 0.0026 (miss) | 2.4e-2 / 0.0032 (miss) |
| 94 | 6.67 | 2.6e-3 / 0.0021 (miss) | 1.1e-2 / 0.0025 (miss) |
| 100 | 7.21 | 1.1e-8 / 0.00194 (holds) | 2.2e-3 / 0.0021 (miss) |
| 102 | 7.39 | | 2.8e-8 / 0.00194 (holds) |
| 105 | 7.66 | 5.4e-9 / 0.00194 | 2.1e-9 / 0.00194 |
| 110 | 8.12 | 3.6e-9 / 0.00194 | 7.9e-10 / 0.00194 |

The reflux the separation needs at 94 stages is between 94 and 100 on Aspen's NRTL and between 100 and 102 on the ideal liquid. 110 is 1.08 x the worst case, and 1.56 x Aspen's DSTWU minimum (D-010); the reboiler and condenser at 110 are the same on both bases (8 115 / 10 025 kW). The step from "misses" to "holds" is sharp because the isobutanal in the bottoms is fixed by the distillate rate and the n-butanal in the distillate falls by orders of magnitude over a few reflux units (a pinch at the bottom). So 110 is kept: it is the smallest round value that holds on the less favourable basis with a margin of at least 8 %.

**Item 1 of #1945 is settled by this and by D-012:** the volatility to trust is Aspen's (vapour pressures corroborated, NRTL pair a data-based refinement that does not worsen the design); the reflux is 110.

**A finding that is not about the volatility: S17's feed state.** The flowsheet declares S17 a liquid at 373.4 K and 200 kPa(a), "let down to C-102's feed plate". At that state the dry crude is a vapour (superheated by about 5 K) in both simulators, so the feed brings the latent heat of the whole stream into the column and the reboiler of D-012 (8 115 kW) is 1.8 MW smaller than for the liquid the stripper delivers. With the feed as the liquid it is (373.4 K at 5 MPa, flashed adiabatically at the feed stage), RADFRAC needs a reboiler of **9 921 kW** at reflux 110 (9 920 on the ideal liquid), the condenser stays 10 025 kW, both keys hold (n-butanal in the distillate 1.8e-9, isobutanal in the bottoms 0.00194), and the ideal liquid already holds at reflux 100 (reboiler 9 017 kW, n-butanal in the distillate 5e-10). The flowsheet's S17 (temperature and pressure) feeds the DWSIM shortcut and the Aspen cross-check mapping, so correcting it is a change of the plant's model that this entry does not make. **Decided 2027-01-01 (D-014): the liquid at the stripper's pressure, let down across a valve, so S17 enters two-phase; C-102 is sized for a reboiler of 9 921 kW at reflux 110, condenser unchanged, which takes 0.148 kWh of MP steam per kg of product where there was none.** As it stood on 2026-12-24: **OPEN for the owner: S17's state (a two-phase stream at about 368 K and 200 kPa(a), or the liquid at the stripper's pressure with a valve step), and with it the sizing value of the reboiler (9.9 MW against D-012's 8.1 MW).** Reflux 110 stays valid for either feed state (it holds on both).

The Aspen runs of this entry are batch-engine runs of committed inputs (not COM runs of the `.bkp`); the plant's `.inp`/`.bkp` and its cross-check record are unchanged.

## D-014 C-102's feed is let down from the stripper's pressure; the column is sized for it, with a steam top-up (2027-01-01, issue #2025)

**Decision (on the owner's instruction in #2025): the dried crude leaves the stripper's section as a
liquid at 373.4 K and 5080 kPa(a) (new stream S23) and is let down across a valve (new step VLV102)
to C-102's feed plate at 200 kPa(a), so the column feed S17 is two-phase. C-102 is sized for that
feed: 94 stages, feed stage 78, reflux ratio 110 (D-012, unchanged), reboiler 9 921 kW, condenser
10 025 kW. The flowsheet, `scripts/balance.py`, the equipment list and the LCI take these duties.**
2-ethylhexanol-1 D-015 designs the same column for the same liquid feed.

- **S17's state.** DWSIM's isenthalpic valve gives **370.7 K** at 200 kPa(a). Checked with an ideal
  liquid on `thermo`'s vapour pressures (`process/aspen/volatility-study/feed_flash.py`): bubble
  point 370.3 K, dew point 373.2 K, after the let-down 370.3 K with 1.6 mol% vapour. The estimate of
  about 368 K in D-013 and in the issue lies below this bubble point and is not used; likewise the
  old S17 (373.4 K) was only about 0.2 K above this dew point, not 5 K. The finding stands either
  way: it was declared a liquid and calculated as a vapour.
- **Duties.** Q8 (reboiler) and Q5 (condenser) are the results of the RADFRAC study input with the
  liquid feed (`process/aspen/volatility-study/c102-nrtl-liquid-feed-r110.inp`, run 2026-12-24,
  D-013), entered as ASSUMED design values with that source, since DWSIM fills the flowsheet and its
  column is only a shortcut. That input has the feed at 5000 kPa(a), the flowsheet 5080 kPa(a): a
  liquid's enthalpy hardly changes over 80 kPa.
- **Steam.** R-101's heat (7 675.5 kW, Q1 and Q17) no longer covers the reboiler: MP steam supplies
  **2 245.5 kW (Q19)** and the trim cooler (Q18) has no duty. Per kg of n-butanal product (15 193.9
  kg/h), before allocation: **MP steam from 0 to 0.148 kWh**, cooling water from 0.656 to 0.695 kWh.
  Both changes are measured from the flowsheet as it stood, which still carried DWSIM's shortcut
  duties at reflux 70 (4 802 and 6 565 kW), so they hold the reflux of D-012 as well as the feed
  state: the vapour feed at reflux 110 (8 115 kW) would already have needed about 440 kW of steam.
  The level of 1500 kPa(a) is 2-ethylhexanol-1's, ASSUMED; the bottoms at 366 K would do with
  low-pressure steam.
- **Flowsheet form.** Core takes one reboiler stream per column, so the reboiler is its own step
  (E104, equipment E-104) that collects Q1, Q17 and Q19 and gives Q8. The reactor's heavies-step
  heat (Q17) now goes to it too, as in 2-ethylhexanol-1.
- **DWSIM, run again on the new feed** (2027-01-01, `process/simulation-run.json`, converged, plant
  energy closure 9e-7 kW): the shortcut column at reflux 110 gives a reboiler of 10 154 kW (+2.3 %
  on Aspen's) and a condenser of 10 263 kW (+2.4 %). Its minimum reflux falls from 63.6 to 45.7 with
  the liquid feed, and its Gilliland stage count at 110 is 46; neither is a design value, because
  the rigorous column sets the stages and the reflux (D-012). `cheme process simulate` reports the
  two duties as deviations from the design values: understood, **model choice** and property data
  (D-013), inside the 5 % of the cross-check. The sizing value is the one the owner decided.
- **Aspen cross-check: OPEN.** No Aspen Plus on the machine of this change. The inputs are updated:
  `process/simulation.aspen-plus.yaml` writes S23's temperature and pressure to the model's feed
  (RADFRAC lets it down itself, so VLV102 is left out there) and compares the reboiler with Q8, and
  the `.inp` has the same pressure. The `.bkp` was not rebuilt; it still stores 200 kPa(a), which the
  mapping overwrites. The record `process/simulation-run.aspen-plus.json` and `.md` is still the run of
  2026-12-20 with the vapour feed, and `cheme process crosscheck aspen-plus --check` reports it as
  stale. To close: `cheme process crosscheck aspen-plus --record` on a machine with Aspen Plus V14.
- **Not optimised.** Reflux 110 was set for the vapour feed; with the liquid feed the keys hold at 100
  even on the ideal liquid (reboiler 9 017 kW, D-013), which would save about 0.9 MW of steam. Kept
  at 110 as decided; the margin is an item for the next stage.

## Core features used and limits

Used: design specifications with component separators and tear streams (core ADRs 0060, 0070),
conversion steps, the balance-output contract of library ADR 0027, `process simulate` with
excluded steps, `process build`, `assess lca`.

- **L-1** No kinetics or reactor model: the conversions are specifications (D-004), so the n/iso
  selectivity of the Rh/TPPTS catalyst is the source's, not predicted; no thermal screening
  applies to continuous conversion steps.
- **L-2** No property package of core covers the aldehyde and water liquids with the oxo gas at
  5 MPa: the oxo section's duties come from `scripts/balance.py` on constant heat capacities,
  and the dissolved gases' heat of solution and solubility (the V101 and C101 splits) are not
  modelled.
- **L-3** The aqueous catalyst phase is not a stream: R-101/V-101 hold it internally and only
  its make-up water is a feed.
- **L-4** The heavies are lumped as butyl butyrate (in DWSIM as n-hexyl acetate); the
  isobutanal's and n-butanal's aldols, the butanols and the acetals are not modelled.
- **L-5** C-102's vent and its decanter are a component split ahead of the simulated column
  (C102V), since the shortcut column has no decanter and NRTL here no liquid-liquid split; the
  water's boil-up in the column is not in its duties (D-007). The DWSIM column is a shortcut
  model; the design duties are the Aspen RADFRAC column's (D-012, D-014). The gases and the water
  are taken out ahead of the let-down valve, so their flashing across it is not modelled.
