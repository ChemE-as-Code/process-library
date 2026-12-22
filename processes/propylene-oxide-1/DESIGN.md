# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Propylene oxide by the HPPO route, issue ChemE-as-Code/process-library#604, a continuous Tier 2
entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core, duties,
equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP,
TEA, datasheets.

Starting point (2026-12-03): library `main` at e4cb2127 with the core pin v1.13.0, and the
Tier 0 entry of this folder (`process.yaml`, `README.md`, a hand-written stoichiometric LCI
dataset of the **chlorohydrin route with lime**; PRs #385 and its review fixes). This change
keeps the entry's id, coverage rank (36), family and registry slug, and **changes its route to
HPPO** (D-001). The chlorohydrin dataset is removed and its KPIs with it; the git history keeps
both for a later chlorohydrin entry. Templates: `tert-butanol-1` and `adipic-acid-1` (upgrades in
place, balance-output script), `vinyl-acetate-1` (structure, the vent to thermal treatment as a
gap). Requires cheme-as-code 1.13 (plant.yaml). On 2026-12-17 issue #1896 added the heat
integration of the methanol columns and the missing consumers (D-011).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 6,878,836 B2, Degussa AG and Uhde GmbH (priority 2003-06-18, granted 2005-04-12): Process for the epoxidation of propene, https://patents.google.com/patent/US6878836B2/en | description: titanium silicalite (MFI, 1 to 5 mm extrudates) in a fixed bed, propene, H2O2 and methanol passed over it downflow; 30 to 80, preferably 40 to 60 degC, 0.5 to 5, preferably 1.5 to 3.5 MPa; H2O2 of 30 to 70 wt%; methanol to H2O2 solution 0.5 to 20 by weight; propene to H2O2 1.1 to 30 mol/mol, technical propene with 1 to 15 vol% propane; LHSV 1 to 20 1/h; H2O2 conversion above 90, preferably 95 %; ammonia to set the pH; regeneration with methanol at 100 to 200 degC for 0.5 to 48 h after at least 300 h; work-up: depressurising, pre-separation (propene, propylene oxide and some methanol overhead; methanol, water and high boilers at the bottom), hydrogenation, distillation to a methanol of more than 90, preferably 97 wt%. Examples 1 to 4: 300 ml tube reactor (10 mm, 4 m), 2 mm extrudates, 2.5 MPa, coolant 41 degC rising to 50 degC, 0.35 kg/h of 43 wt% propene, 43 wt% methanol, 8.4 wt% H2O2 (60 wt% H2O2 with 1100 ppm NH3, pH 4.5); after regeneration at 150 degC (Example 4): 95.8 % H2O2 conversion, 90 % selectivity to propylene oxide on the H2O2 converted, methoxypropanols 2.1 and propylene glycol 0.9 mol% of the propylene oxide | read (Google Patents, via a fetch summary of the full text, 2026-12-03); patent, facts only | D-003 to D-005, D-010 |
| SRC-2 | US 7,141,683 B2, Degussa AG and Uhde GmbH (priority 2002-05-02, granted 2006): Process for the epoxidation of olefins, https://patents.google.com/patent/US7141683B2/en | description: reaction at 40 to 65 degC, H2O2 conversion above 95 %; the depressurised gas recompressed and recycled, its propylene oxide recovered by partial condensation; a pre-evaporator of at most 5 theoretical stages at 1.5 to 8 bar, reflux at most 1.5 or none, with 10 to 60 % of the methanol, more than 95 (preferably 99) % of the propylene oxide overhead and more than 90 (preferably 99) % of the water at the bottom, with the compositions of its feed, overhead and bottoms; a C3 stripper on the condensate; extractive distillation of the propylene oxide with water (25 to 100 stages, reflux 1 to 4, the crude a third and the water two thirds up the column), its bottoms methanol and water; a methanol column; hydrogenation of the solvent bottoms over Ru/C at 80 to 180 degC. Comparative example: tube reactor at 25 bar with 21.5 wt% propene, 57 wt% methanol, 9.4 wt% H2O2 (40 wt% H2O2), 96 % conversion at 96 % selectivity at the start, 95 % at 90 % after 500 h; crude propylene oxide above 99.5 %; the extractive distillation's bottoms below 20 % water; methanol column of 35 stages at reflux 2 and 2 bar(a), distillate above 95 % methanol. Example 2: hydrogenation feed of 72 wt% methanol and 26 wt% water with 0.26 wt% 1-methoxy-2-propanol, 0.19 wt% 2-methoxy-1-propanol, 0.21 wt% propylene glycol and 0.28 wt% H2O2 | read (Google Patents, via a fetch summary of the full text, 2026-12-03); patent, facts only | D-005 to D-007, benchmarks |
| SRC-3 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, section 2.1.2.8 | the routes to propylene oxide in the EU: co-production with styrene, the chlorohydrin process (one Member State), epoxidation with hydrogen peroxide; the chlorohydrin process's effluent (about 40 t/t) and salt (about 2 t/t) | read by the Tier 0 entry (2026-11-05), not re-read | D-001 |
| SRC-4 | Saygin, D. et al. (2009) IEA Information Paper, Chemical and Petrochemical Sector, Tables 1 and 13 | propylene oxide, route not named: Western European average 1.0 GJ/t electricity and 18.0 GJ/t steam, best practice about 20 % lower | read by the Tier 0 entry (2026-11-05), not re-read | benchmark only |
| SRC-5 | Wikipedia, Propylene oxide (accessed 2026-12-03) | routes (chlorohydrin, the hydroperoxide routes with tert-butanol, 1-phenylethanol or cumyl alcohol as co-products, HPPO with water only in principle); about half of 2005's production by chlorohydrin; 60 to 70 % to polyether polyols, about 20 % to propylene glycol; boiling point 35 degC, flash point -37 degC, explosive limits 2.3 to 36 vol% in air, IARC group 2B | read (fetch summary), CC BY-SA text, facts only | D-001, D-009 |
| SRC-6 | processes/hydrogen-peroxide-1, methanol-1, propylene-pdh-1, asu-1, tert-butanol-1, vinyl-acetate-1 (this library) | hydrogen-peroxide-1 makes 50 wt% H2O2 (anthraquinone); methanol-1 Grade AA methanol; propylene-pdh-1 polymer-grade propylene; asu-1 gaseous nitrogen at 9 bar(a); tert-butanol-1's D-001 on a future PO/TBA entry; vinyl-acetate-1's vent to thermal treatment as a gap | library, internal | D-001, D-003, D-007, D-010 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid formation enthalpies (CRC, WebBook, ATcT) and the Joback estimate for 1-methoxy-2-propanol; liquid heat capacities (HeatCapacityLiquid: HEOS_FIT, the 2023 fit for H2O2, ZABRANSKY_SPLINE_C for propylene glycol, DADGOSTAR_SHAW for 1-methoxy-2-propanol); heats of vaporization (EnthalpyVaporization: HEOS_FIT, DIPPR_PERRY_8E for propylene glycol, MORGAN_KOBAYASHI for 1-methoxy-2-propanol); ideal-gas heat capacities; vapour pressures; liquid volumes; modified UNIFAC (Dortmund) groups and the DOUFIP2016 interaction parameters | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC, NIST WebBook, Yaws, the TRC tables, Zabransky et al., the HEOS correlations, Perry's 8th ed. drawing on DIPPR 801, the Dortmund UNIFAC tables) were not read here | materials, reactions, scripts/balance.py, D-004, D-008 |
| SRC-8 | Russo, V. et al. (2013) Chemical and technical aspects of propene oxide production via hydrogen peroxide (HPPO process), Ind. Eng. Chem. Res. 52, 1168-1178; Ghanta, M. et al. (2013) ACS Sustainable Chem. Eng. 1, 268-277 (H2O2- and TBHP-based PO compared); S&P Global PEP reports on propylene oxide | - | not read (licensed, or not found open); named for the next stage (kinetics, plant consumptions) | leads only |
| SRC-9 | US 8,134,018 B2, BASF SE and The Dow Chemical Company (priority 2005-01-18, granted 2012-03-13): Process for the epoxidation of an olefin with improved energy balance, https://patents.google.com/patent/US8134018B2/en | description and claims: the methanol of an HPPO work-up separated in two columns at two pressures, the first at 2 to 8 (preferably 2.5 to 6) bar, the second, a dividing-wall column, at 8 to 14 (preferably 9 to 13) bar heated by 16 bar steam; the second column's condenser is the first's reboiler; the first column's bottoms (40 to 70 wt% methanol, preferably 100 to 140, more preferably 110 to 130 degC) are heated by the second's bottoms to 110 to 180 degC (more preferably 130 to 175, still more preferably 140 to 170) before the second column; the first column's top vapour heats the evaporators and reboilers of the other work-up stages; the second column's reflux 1 to 5 (preferably 2 to 4); a saving of 40 to 70 (preferably 50 to 60) % of the energy against a one-pressure distillation. Examples, in kW per t/h of methanol (the patent does not say which methanol flow): the coupled column pair alone about 676; 428 or 383 for the whole work-up when the first column's top vapour also heats the other stages, 904 or 1068 when those stages take grid steam instead (the same coupled column pair in all four) | read (Google Patents, via a fetch summary of the full text, 2026-12-17); patent, facts only | D-011, benchmarks |

## D-001 Route and boundary (2026-12-03)

Decided: the variant `hppo` of `coverage.yaml`: propylene epoxidised with aqueous hydrogen
peroxide over titanium silicalite TS-1 in methanol, C3H6 + H2O2 -> C3H6O + H2O, with the
reactor of SRC-1 and the work-up of SRC-2 (the Degussa/Uhde process, now Evonik and thyssenkrupp
Uhde). The boundary is the plant gate: propylene, 50 wt% H2O2 and methanol from their
producers, water and nitrogen from the site, the effluent to the site's treatment and the vent
to its flare.

**Why the route changes from the Tier 0 entry's chlorohydrin process.** The Tier 0 entry
modelled chlorohydrin with lime: a legacy route that the LVOC BREF names in one Member State
only and does not consider further, with about 40 t of effluent and 2 t of chloride salt per
t (SRC-3). The brief for this upgrade asked whether HPPO is the better concept; it is, for four
reasons:
- it is the newest commercial route (plants since the late 2000s, not sourced here) and makes no
  co-product, so the dataset needs no allocation (unlike PO/SM and PO/TBA);
- every feed has a library producer to link: `hydrogen-peroxide-1` (the same 50 wt% grade),
  `propylene-pdh-1`, `methanol-1`, and `asu-1` for the nitrogen (SRC-6), where the chlorohydrin
  route had a propylene gap and an unlinked lime residue;
- its open sources are good enough for a balance: two patents of the same applicants give the
  reactor's conversion, selectivity and by-products, the feed ratios and the work-up's splits
  and column conditions (SRC-1, SRC-2);
- the chlorohydrin process could not be taken beyond Tier 0 from open data: the Tier 0 entry
  found no energy figure for the route itself (its README).
The folder id `propylene-oxide-1` stays (it is the Atlas URL and never changes, CONTRIBUTING),
as does the coverage rank. No library plant consumed propylene oxide at the upgrade, so no link
changed. (Since 2026-12-03 `propylene-glycol-1` links this dataset for its propylene oxide.)

Rejected:
- **Keeping the chlorohydrin route** and adding a flowsheet: no open source gives its
  hypochlorination and saponification conditions in enough detail, its energy is not known
  for the route (Tier 0 README), and it is being phased out (SRC-3). Its Tier 0 dataset is in the
  git history if a chlorohydrin entry is wanted later; it would be a second producer
  (`propylene-oxide-2`), not this folder.
- **PO/SM (styrene monomer co-product)**: two products of similar mass (about 2.2 t styrene per
  t PO, not sourced here), so the dataset would rest on an allocation choice; ethylbenzene has
  no library producer. A later entry, after an ethylbenzene entry.
- **PO/TBA (isobutane peroxidation)**: tert-butanol as co-product; tert-butanol-1's D-001
  records that such an entry must be a second producer in the tert-butanol market, never
  linking tert-butanol-1. Also needs an allocation.
- **Cumene hydroperoxide (Sumitomo)**: cumyl alcohol is hydrogenated back to cumene in a loop;
  no open source with its conditions was found here.
- **HPPO with BASF/Dow's process** (the other commercial HPPO): the same chemistry; the
  Degussa/Uhde patents were chosen because their examples carry the numbers this balance needs.
- **Direct oxidation with H2 and O2, or electrochemical routes**: not commercial.

## D-002 Capacity, product and operating hours (2026-12-03)

100 kt/a of propylene oxide in 8000 h (12.5 t/h), ASSUMED: the order of a single-train plant
of the first HPPO generation; no open source read here sizes one. The product is the
extractive distillation's distillate, 99.985 wt% propylene oxide with about 50 ppm(wt)
methanol and 100 ppm(wt) water (C-102's split, D-006), cooled to 303 K and stored under
nitrogen. No commercial specification was read: the purity is the split's, the methanol below
the 100 ppm target of the purification patent family of SRC-2.

## D-003 Feeds (2026-12-03)

- **Propylene** from `propylene-pdh-1`, taken as pure (S1). SRC-1 accepts technical propene with
  1 to 15 vol% propane, which would accumulate in the propylene loop and need a purge; the
  polymer grade avoids it, so no propane component is carried. 0.750 kg/kg.
- **Hydrogen peroxide 50 wt%** from `hydrogen-peroxide-1` (S2), the grade that plant makes.
  SRC-1 uses 60 wt%, SRC-2 40 wt%; 50 wt% lies between, so the reactor's water and the methanol
  ratio are within the examples' spread (D-005). 1.358 kg of solution per kg. The ammonia that
  sets its pH (SRC-1: 1100 ppm) is cut off with its amount (D-010).
- **Methanol make-up** from `methanol-1`, taken as pure (S3): what the methoxypropanols consume
  (0.0116 kg/kg) and what leaves with the effluent and the product, 0.0196 kg/kg in all.
- **Demineralised water** (S12), the extractant of C-102 (D-006), and **nitrogen** (S25, S26),
  the dilution of the oxygen vents (D-007), from the site.

## D-004 Reaction model: four conversions on H2O2 (2026-12-03)

R101 is a conversion step with four reactions sharing the key H2O2, each converting a fixed
fraction of the H2O2 entering (core: parallel conversions of the key's inlet). They reproduce
SRC-1 Example 4 (after regeneration with methanol at 150 degC):

| reaction | fraction of the H2O2 fed | from |
|---|---|---|
| EPO, C3H6 + H2O2 -> C3H6O + H2O | 0.8622 | 95.8 % conversion x 90 % selectivity |
| MPF, + CH3OH -> methoxypropanol + H2O | 0.01811 | 2.1 mol% of the propylene oxide |
| PGF, -> propylene glycol | 0.00776 | 0.9 mol% of the propylene oxide |
| DEC, 2 H2O2 -> 2 H2O + O2 | 0.06993 | the rest of the 95.8 % converted, ASSUMED |

- SRC-1 states the selectivity on the H2O2 converted. The ring-opened by-products come from
  propylene oxide formed first, so the propylene oxide that survives is the 90 %; the
  methoxypropanols and the glycol are counted on top of it.
- **ASSUMED: the remaining 7.0 % of the H2O2 decomposes to water and oxygen.** SRC-1 does not
  say where it goes. In a real plant part of it forms hydroperoxides
  (methoxyhydroperoxypropanols), which the work-up hydrogenates to the glycol ethers and
  glycol (SRC-2); counting all of it as oxygen puts the most oxygen into the vent (the safety
  case) and the least by-product into the effluent. The oxygen also sets the vent nitrogen
  (D-007).
- The 4.2 % of the H2O2 not converted passes to the work-up (D-006).
- SRC-2's comparative example gives 96 %/96 % at the start of a run and 95 %/90 % after 500 h;
  SRC-1 Example 4 sits at the end-of-run value, a conservative average over a catalyst cycle
  (the benchmark KPI uses SRC-2's span).
- Methoxypropanol (MP) stands for both isomers, 1-methoxy-2-propanol and
  2-methoxy-1-propanol (SRC-2 Example 2 has them at about 58:42).
- Heats of reaction on the liquid basis at 298.15 K from SRC-7's liquid formation enthalpies:
  EPO -225.3, MPF -323.2 (the 1-methoxy-2-propanol value is a Joback estimate less an estimated
  heat of vaporization), PGF -317.2, DEC -196.05 kJ per mol of extent (oxygen as a gas).
- No kinetics: SRC-1 holds the conversion by raising the coolant temperature slowly over the
  run (0.025 K/h or less); a rate law is the next stage's (SRC-8).

## D-005 Reactor and its feed (2026-12-03)

- **Feed ratios** (design specifications): 1.85 mol propylene per mol H2O2 and 57 wt% methanol at
  the reactor inlet, the ratios of SRC-2's example feed (0.511 mol propene and 0.276 mol H2O2
  per 100 g; SRC-1's examples run at about 4.1). With 50 wt% H2O2 the feed holds 22.1 wt%
  propylene, 57.0 wt% methanol, 11.3 wt% water and 9.6 wt% H2O2 (SRC-2: 21.5, 57, about 12 and
  9.4). The fresh propylene and the methanol make-up are what the specifications vary; the
  recycles carry the rest.
- **Conditions.** 2.6 MPa(a) at the inlet, 2.5 MPa(a) at the outlet (SRC-1's examples); the feed
  mixes to 308.1 K (scripts/balance.py), the outlet is 323.15 K, ASSUMED between SRC-1's coolant
  of 41 to 50 degC and its bed maximum of 60 degC. One liquid phase at that pressure.
- **Reactor.** A multitubular fixed bed cooled on the shell by a tempered-water loop at 40 degC
  or more (SRC-1: coolant at least 40 degC), which rejects 13.5 MW (Q1) to cooling water.
  **Updated on 2026-12-17 (D-011):** 13.7 MW, with the heat of the tempered-water pump P3
  (255 kW).
  Catalyst about 23 m3 at an LHSV of 5 1/h, ASSUMED in SRC-1's 1 to 20. The catalyst is
  regenerated in place with hot methanol every 300 h or more (SRC-1); a spare reactor or a
  second train carries the plant meanwhile (not modelled).

## D-006 Work-up: pre-evaporator, extractive distillation, decomposer, methanol column (2026-12-03)

The sequence is SRC-2's; every column is a component separator (`recovery:`) with ASSUMED
shares inside SRC-2's ranges, its duties from scripts/balance.py (D-008, L-1).
- **C-101, pre-evaporator** at 300 kPa(a), no reflux (SRC-2 allows none), with its partial
  condenser on cooling water to 313 K and the C3 stripper lumped in: three outlets. The C3 gas
  takes every propylene and oxygen and 0.1 % of the propylene oxide (S8); the condensate takes
  99.7 % of the propylene oxide, 40 % of the methanol and 1 % of the water (S10); the bottoms
  take the rest, the H2O2 and the by-products (S11, 378 K). The compositions of feed, overhead
  and bottoms fall inside the ranges SRC-2 gives for each (feed 11.5 wt% propylene, 14.2 wt%
  propylene oxide; condensate 38 wt% propylene oxide, 61 wt% methanol; bottoms 67 wt% methanol,
  31 wt% water).
- **C-102, extractive distillation with water** at 180 kPa(a) top (so that it condenses on
  cooling water at 324 K), reflux 2 (ASSUMED in SRC-2's 1 to 4): 99.9 % of the propylene oxide
  overhead with about 50 ppm(wt) methanol and 100 ppm(wt) water. The extraction water (3.40 t/h,
  0.272 kg/kg) is a design specification: 15 wt% water in the bottoms, ASSUMED below SRC-2's
  "less than 20 %"; SRC-2 gives no solvent ratio. The bottoms (methanol and water) join C-101's.
- **R-301, peroxide decomposer.** The joined bottoms carry 10.5 kmol/h of H2O2 (0.52 wt%), which
  must not reach the methanol column's reboiler. It is decomposed completely over a fixed bed
  (DEC at conversion 1.0, ASSUMED; catalyst not chosen), held at its inlet's 372 K by cooling
  (0.29 MW, Q8); V-301 releases the oxygen to the vent header with dilution nitrogen (D-007).
  **Rejected: hydrogenation as in SRC-2** (Ru/C, 80 to 180 degC, 3 to 5 MPa hydrogen), which
  also reduces the hydroperoxides and aldehydes and raises the product's quality: it needs a
  hydrogen feed and a high-pressure step that the concept's balance would not change much; a
  next-stage choice, recorded in the open inputs.
- **C-301, methanol column** at 200 kPa(a) and reflux 2, SRC-2's example column: 99.8 % of the
  methanol and 8 % of the water overhead, so the recycle is 97.2 wt% methanol (SRC-1:
  preferably 97 wt%; SRC-2: more than 95 %); every propylene oxide overhead back to the reactor;
  the methoxypropanols and the glycol at the bottom (395 K). The distillate is cooled to 313 K
  (E-301) and pumped back to the reactor (S5, a tear). **Superseded on 2026-12-17 by D-011**
  for the column's pressures and heat: the same split in two columns, C-301A at 600 and C-301B
  at 1200 kPa(a); the recovery shares above are kept.
- **Effluent.** C-301B's bottoms, 17.0 t/h (1.360 kg/kg) with 2.4 wt% methoxypropanols, 0.87 wt%
  propylene glycol and 0.59 wt% methanol, cooled in E-304 (D-011) and E-302 to 313 K and sent
  to biological treatment. Recovering the glycol ethers and glycol (sold, or the glycol as a
  product) is left open: a next-stage option that would make them co-products.

## D-007 Propylene recovery, vents and nitrogen (2026-12-03)

- **K-101 and D-102.** The C3 gas (97.2 wt% propylene, 2.7 wt% oxygen) is compressed in one
  stage from 300 to 1800 kPa(a) (75 % isentropic efficiency, ASSUMED; two stages with an
  intercooler in a plant) and condensed on cooling water at 313 K, where propylene's vapour
  pressure is 16.4 bar (SRC-7). The liquid returns to the reactor (S4, a tear). At equilibrium
  the uncondensed gas would carry about ten mol of propylene per mol of oxygen; SRC-2 recovers it
  by absorption, here lumped into D-102 as a 0.5 % loss of the propylene (ASSUMED), which leaves
  4.0 g of propylene per kg of product in the vent. **Corrected on 2026-12-17 (D-011):** with
  the dilution nitrogen entering upstream (below), the propylene's dew point in the gas at 1.8
  MPa is 301 K, under cooling water: D-102 does not condense, it absorbs the propylene into the
  cold methanol recycle (S5) at 313 K. The script's equilibrium-stage check (8 stages) leaves
  0.11 % of the propylene in the gas, so the 0.5 % split stays as a conservative figure and no
  refrigeration is needed for the propylene.
- **Oxygen and nitrogen.** The decomposition makes 8.7 kmol/h of oxygen in R101 and 5.2 kmol/h
  in R-301. Mixed with propylene or methanol vapour it is flammable: two design specifications
  add nitrogen until both vents hold 8 mol% oxygen (S25 at D-102, S26 into V-301). That takes
  0.357 kg of nitrogen per kg (asu-1's 9 bar gas, boosted to 19 bar for D-102 with its power in
  P1).
- **Where the nitrogen enters D-102.** The C3 gas S8 holds 3.5 mol% oxygen (8.7 kmol/h with
  239.8 kmol/h of propylene). D-102 keeps 99.5 % of the propylene, so as it condenses and is
  absorbed the gas left behind grows richer in oxygen: without nitrogen it would end at about
  **88 mol% oxygen and 12 mol% propylene at 1.8 MPa**, deep inside propylene's flammable range
  in oxygen. Diluting only the vent would let the gas cross that range inside the condenser and
  absorber. **The nitrogen (S25) must therefore enter upstream of the condensation: at K-101's
  discharge or D-102's inlet, with the compressed C3 gas.** The gas then starts at about 2.5
  mol% oxygen and rises to 8 mol% at the vent, never above it. In the flowsheet S25 is a
  second inlet of the lumped D-102 and all of it leaves with the vent, so the amount is the same
  wherever it enters upstream; the script's D-102 duty counts it entering at 298 K.
- **The 8 mol% target is a thin margin.** The limiting oxygen concentration with nitrogen is
  about 11.5 vol% for propylene and about 10 vol% for methanol in the common tables (NFPA 69;
  Crowl and Louvar), both not read here and both at ambient conditions. It falls with pressure
  (D-102 runs at 1.8 MPa) and temperature (V-301 at 372 K). So 8 mol% leaves only about 2 points
  against methanol at ambient conditions, and less at the plant's conditions. The next stage sets
  the target from the LOC at the actual pressure and temperature; a lower target means more
  nitrogen (open input).
- **Methanol in V-301's vent, left out (ASSUMED).** The oxygen released at 372 K from a liquid of
  about 73 wt% methanol leaves saturated with methanol vapour, so V-301's real vent is
  methanol-rich. The balance assumes a vent condenser on V-301 that returns the methanol to
  C-301's feed; its duty and the methanol that passes it are not modelled, and the methanol's
  vapour counts toward the flammable mixture that the nitrogen must keep below the LOC.
  **Updated on 2026-12-17 (D-011):** both vents now pass a brine-cooled vent chiller to 268 K
  (E-105 on D-102's, E-306 after V-301's cooling-water vent condenser, Q17); the methanol left
  at saturation (about 33 kg/h, 2.6 g/kg of product) is estimated and goes to the flare. The
  methanol the vent condenser itself returns is still open: it depends on V-301's flash (open
  inputs).
- **Vent.** The two vents join (S23, 0.397 kg/kg: 90 wt% nitrogen, 9 wt% oxygen, 1.0 wt%
  propylene, at 268 K after the vent chillers) and go to the site's flare (a gap in the LCI,
  D-010).

## D-008 Heat and power: every energy flow (2026-12-03)

R101's duty (Q1) and R-301's (Q8) are core's conversion-step duties on the liquid basis (core
ADR 0059): the declared heats of reaction times the extents and the sensible heat of the streams
on the components' `liquid_heat_capacity` at 320 K (the gases' at their ideal-gas value, L-4).
`scripts/balance.py` checks Q1 with temperature-dependent heat capacities (13 729.6 kW against
core's 13 723.7 kW, 0.04 % apart; both hold the coolant pump's own 255 kW, P3, since 2026-12-17).
Every other duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027).
Updated on 2026-12-17 for the heat integration and the added consumers of D-011:

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 13723.7 | R-101's coolant, core (above): 14.52 MW released, the feed warmed from 308.1 to 323.15 K, and P3's heat |
| Q2 | 11532.6 | C-101's reboiler E-103: the top vapour at its dew point (354.0 K) and the bottoms at 378.2 K against the feed at 323.15 K; heated by C-301A's top vapour at 391.6 K (D-011) |
| Q3 | 8659.1 | C-101's partial condenser: the top vapour to the C3 gas and the condensate at 313.15 K |
| P1 | 619.0 | K-101, one ideal-gas stage 300 to 1800 kPa(a) at 75 % (543.1 kW, discharge 419.9 K), and the nitrogen booster 900 to 1900 kPa(a) |
| Q4 | 1394.5 | D-102: the compressed gas and the dilution nitrogen cooled to 313.15 K and the propylene absorbed into the methanol recycle (1417.1 kW), less the heat the methanol evaporated into the vent takes from the absorber (E-105 returns it, Q15), so that D102 closes on its streams (D-007, D-011) |
| Q5 | 5843.4 | C-102's reboiler E-104, from the column's balance with its condenser and the extraction water; heated by C-301A's top vapour (D-011) |
| Q6 | 4778.6 | C-102's condenser, reflux 2, the distillate condensed at 324.1 K |
| Q7 | 154.8 | E-201: the product from 324.1 to 303.15 K |
| Q8 | 285.256 | R-301's cooling, core: the decomposition of 10.5 kmol/h of H2O2 at 372.2 K |
| Q9 | 22103.8 | C-301B's reboiler on MP steam (1600 kPa(a), 474.5 K), at 1200 kPa(a) and reflux 2, its feed C-301A's bottoms preheated in E-304 (D-011) |
| Q10 | 2119.8 | C-301A's trim condenser: its top vapour (19 495.7 kW at reflux 2, 391.6 K) less Q2 and Q5 (D-011) |
| Q11 | 4103.2 | E-301: the joined distillates of C-301A and C-301B from 406.3 to 313.15 K |
| Q12 | 1944.7 | E-302: the effluent from 412.5 K (after E-304) to 313.15 K |
| P2 | 130.8 | pumps of the feeds, the recycles, C-301A's bottoms and distillate, the refluxes of C-102, C-301A and C-301B and the product (the effluent leaves under C-301B's pressure), efficiency 0.65 (ASSUMED) |
| P3 | 255.0 | R-101's tempered-water circulation: Q1 at a 5 K rise and 250 kPa head (both ASSUMED), efficiency 0.65 (D-011) |
| Q15 | 62.9 | E-105, D-102's vent chiller: the vent from 313.15 to 268.15 K on brine, the methanol condensed to saturation (D-011) |
| Q16 | 148.6 | E-306, V-301's vent chiller: the vent from its cooling-water vent condenser at 313.15 K to 268.15 K on brine (D-011) |
| Q17 | 36.6 | V-301's vent condenser on cooling water: the vent (oxygen, nitrogen and its saturation methanol at 313.15 K) from 372.18 to 313.15 K; what more it condenses depends on V-301's flash (open). S19 leaves V-301 at 369.6 K: the methanol evaporated into the vent and the nitrogen's heating cool it, so V301 closes on its streams (D-011) |

The enthalpy basis: every component as a liquid at 298.15 K; liquids with thermo's liquid heat
capacity, condensable vapours with their heat of vaporization at their temperature, propylene
in a gas and oxygen and nitrogen on the gas path; no heats of mixing (SRC-7, L-2). The bubble
and dew points (modified UNIFAC, H2O2 and the gases left out) and the adiabatic mixing
temperatures of S6, S16 and S23 are the script's too (core#399 asks for the mixers'). The whole
plant's energy balance (steam, power, heats of reaction, feeds and products against the cooling
and brine duties) closes to 0.56 % (213 kW) in the script; most of the rest is the pumps' work
(P2, 131 kW), which the script does not add to the liquids it pumps. **Corrected on 2026-12-18
(review of #1896):** the first D-011 version gave 0.48 %, with D102 and V301 not closing on their
own streams (the vent chillers' methanol is not in the material balance); Q4 and S19's
temperature now close both steps, which the script asserts.

The electricity counts the plant's drives: K-101 with the nitrogen booster (49.5 kWh/t), the
pumps (10.5 kWh/t) and, since D-011, R-101's tempered-water pump (20.4 kWh/t). The brine of the
vent chillers (16.9 kWh/t of cold) and the cooling water carry their own electricity in their
background datasets (the chiller's compressor, the cooling tower's pumps and fans), as does the
nitrogen from asu-1. The IEA's propylene oxide figures (222 to 278 kWh/t, route not named) stay
about three times higher (benchmark out of range with that reason, D-011).

Per kg of propylene oxide (since D-011): **1.768 kWh MP steam** (6.37 GJ/t, all on C-301B),
2.98 kWh to cooling water (1.10 of it the reactor), 0.0169 kWh to brine, **0.0804 kWh
electricity**. Before D-011 (2026-12-03 to 2026-12-17): 5.13 kWh LP steam (18.5 GJ/t, C-301
alone 73 % of it), 6.33 kWh to cooling water and 0.0589 kWh electricity, with no heat
integration.

## D-009 Hazards and operability (2026-12-03)

- **Hydrogen peroxide.** Decomposes exothermically to oxygen, catalysed by metals, alkali and
  dirt: stainless steel passivated for peroxide service, no copper or iron, pH held by the
  ammonia dosing, and no H2O2 into a reboiler (R-301 destroys it before C-301, D-006). Its
  storage and feed lines need venting for oxygen.
- **Oxygen with flammables.** The decomposition oxygen meets propylene at 300 kPa to 2.6 MPa and
  methanol vapour; the vents are diluted with nitrogen to 8 mol% oxygen (D-007), with a thin
  margin to the LOC at these pressures and temperatures (D-007).
- **Oxygen-enriched gas in D-102 at 1.8 MPa.** As the propylene condenses and is absorbed, the
  uncondensed gas would reach about 88 mol% oxygen and 12 mol% propylene without nitrogen. The
  dilution nitrogen must enter upstream of the condenser and absorber, at K-101's discharge or
  D-102's inlet, never only on the vent (D-007). The next stage needs an oxygen analyser on
  D-102's gas with a trip that stops the C3 gas to D-102 and opens nitrogen purging on high
  oxygen or low nitrogen flow, and the same on the C3 gas S8 and on V-301's vent.
- **Methanol-rich vent of V-301.** The oxygen leaves V-301 at 372 K saturated with methanol; the
  vent condenser assumed in D-007 and the nitrogen keep it below the LOC; it goes to the flare.
- **Thermal.** `cheme process reactor-hazards` screens R101 as a conversion step: if every
  H2O2 in the feed epoxidised adiabatically the rise would be 218.7 K (MTSR 526.8 K from 308.1
  K); the screen's largest case (all of it to the methoxypropanols) is 313.7 K; the
  decomposition alone 95.1 K. Propylene (critical at 364 K) and methanol boil long before, so
  the rise ends in a pressure rise and a gas release with oxygen: the relief case. The MTT and
  TD24 are open (no heats of vaporization at 2.6 MPa given, no calorimetry), so no criticality
  class; SRC-1 keeps the bed below 60 degC with a coolant of at least 40 degC.
- **Propylene oxide.** Extremely flammable (boiling point 35 degC, flash point -37 degC,
  explosive limits 2.3 to 36 vol%), toxic and IARC group 2B (SRC-5): closed handling, stored
  under nitrogen and cooled (D-002).
- **Pressurised propylene** in the reactor loop (2.6 MPa) and D-102 (1.8 MPa): relief on fire
  and loss of cooling (13.7 MW at R-101; at C-301B, whose condenser E-303 is C-301A's reboiler,
  a loss of C-301A's boil-up is a loss of C-301B's cooling, 21.5 MW, D-011) are the next
  stage's cases.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`lca/lca.yaml` takes every exchange of the design case per kg of propylene oxide (`cheme assess
lca --write`, `lca/dataset.yaml`). Propylene oxide is the one product; the by-products leave
in the effluent to treatment, so there is no allocation.
- **Linked** (`lca/mappings.yaml`): feed:PRF to propylene-pdh-1 (`product:propylene`), feed:HPF
  to hydrogen-peroxide-1 (`product:PROD`, by mass of the 50 wt% solution), feed:MEF to methanol-1
  (`product:MEOH`), feed:NIT to asu-1 (`product:GANP`), feed:MPS (feed:LPS before D-011) as
  heat from steam (kWh), feed:DMW as deionised water, and the vent chillers' brine
  (product:BRN, D-011) to the shared chilled-water entry, which picks its -15 C brine level
  (ADR 0049; mapped explicitly, as benzyl-chloride-1, because the default does not reach it).
  Electricity, cooling water and the effluent go through the shared lci/mappings.yaml.
- **Gap:** product:VENT, the nitrogen-diluted vent to the flare, has no shared treatment entry
  (as vinyl-acetate-1's purge); its 4.0 g of propylene per kg would burn to about 12.5 g of CO2
  (stoichiometry), recorded as an emission exclusion. The methanol that passes the vent
  condensers and chillers at saturation, about 2.6 g per kg since D-011, is recorded as an
  emission exclusion with that amount; it would burn to about 3.6 g of CO2 more. It is not in
  the material balance, so the methanol make-up (feed:MEF, 19.6 g/kg) is understated by the
  same 2.6 g/kg (about 33 kg/h, 13 % of S3), under the 1 % mass cut-off.
- **Cut off with amounts:** the TS-1 catalyst (about 4.6 t/a, ASSUMED volume and a three-year
  life), the ammonia for the H2O2's pH (about 150 t/a, 1.5 g/kg, SRC-1's dosing), R-301's
  catalyst (ASSUMED 1 t/a); the regeneration methanol stays inside the loop. Fugitive and
  storage losses are not estimated.

**Tier 0 (chlorohydrin, removed) against Tier 2 (HPPO), per t of propylene oxide.** Different
routes, so the comparison shows what the entry now says, not an error in the old one:

| | Tier 0, chlorohydrin with lime | Tier 2, HPPO (this flowsheet) |
|---|---|---|
| propylene | 0.780 t (gap: no supplier) | 0.750 t (propylene-pdh-1) |
| oxidant | 1.315 t chlorine (chlor-alkali-1), 1.09 t quicklime (lime-1) | 1.358 t of 50 wt% H2O2 (hydrogen-peroxide-1) |
| solvent, nitrogen, water | process water (ASSUMED to close the balance) | 0.020 t methanol, 0.357 t nitrogen, 0.272 t demineralised water |
| electricity | 278 kWh (IEA average, route not named) | 80.4 kWh (58.9 kWh before D-011) |
| steam | 5000 kWh (IEA average, route not named) | 1768 kWh MP steam, heat-integrated (5126 kWh LP steam before D-011) |
| effluent | about 40 t with 1.91 t CaCl2 and 0.15 t dichloropropane | 1.36 t with 44 kg glycol ethers and glycol |

## D-011 Heat integration and the missing consumers (2026-12-17)

Issue #1896: the dataset used 5.13 kWh of LP steam per kg (18.5 GJ/t) with no heat integration,
C-301 alone 73 % of it, 1.6 times the mass-allocated PO/SM figure of the Port of Rotterdam
comparison (as the issue reports it from tracker #1887; a different route, and the data set not
read or registered here, so a pointer, not a value of this entry) and above the IEA's 18.0 GJ/t
(SRC-4); 6.33 kWh/kg to cooling water; 58.9 kWh/t of electricity against the IEA's 222 to 278,
with the vent refrigeration left out. Decided:

- **Two-pressure methanol distillation (SRC-9).** C301 becomes C-301A at 600 kPa(a) and C-301B
  at 1200 kPa(a), both at reflux 2 (ASSUMED; SRC-2's example column, and the low end of SRC-9's
  2 to 4 for the high-pressure column). The split of the old column is kept: both make the same
  distillate, C-301A's bottoms (60.8 wt% methanol at 402.5 K, inside SRC-9's 40 to 70 wt%)
  feed C-301B, whose bottoms are the effluent. The script finds the share of the distillate made
  in C-301A (45.3 %) at which C-301B's condenser (its top at 417.8 K) exactly reboils C-301A
  (E-303, 21.5 MW, approach 15.3 K). E-304 heats C-301A's bottoms against the effluent to 422.6
  K (149 degC, inside SRC-9's preferred 140 to 170 degC; 0.98 MW, the effluent from 460.8 to
  412.5 K). C-301B is the only steam user: MP steam at 1600 kPa(a) (474.5 K, SRC-9's 16 bar;
  approach 13.7 K), 22.1 MW. The pressures sit at the upper end of SRC-9's preferred 2.5 to 6
  bar for the first column and inside its 9 to 13 bar for the second, chosen so that C-301A's
  top vapour (391.6 K) can do the next step.
- **C-301A's top vapour reboils C-101 and C-102** (E-103, 11.5 MW against C-101's bottoms at
  378.2 K, approach 13.3 K; E-104, 5.8 MW against C-102's at 359.8 K), as SRC-9 heats the other
  stages' evaporators with its first column's top vapour. What is left, 2.1 MW, goes to cooling
  water (Q10). All approaches are asserted at 10 K or more in the script.
- **Rejected:** (a) a first variant at 390/1080 kPa(a) with C-101's feed preheated by the
  methanol and the effluent: 2.53 kWh/kg of steam, since C-301A's top vapour was too cold for
  C-101's reboiler; (b) a feed/effluent preheat of C-101 in the chosen variant: C-301A's vapour
  is in surplus (2.1 MW to cooling water), so it would only move cooling; (c) vapour
  recompression of C-301's top: it trades steam for about the same electricity the IEA figure
  lacks here and is not what the open HPPO source describes; (d) a lower reflux (1.5) alone,
  which saves a sixth of one column.
- **Result, per kg of propylene oxide:** steam 5.13 to **1.768 kWh** (18.5 to 6.37 GJ/t; now
  MP steam, LP steam no longer used), 34 % of the non-integrated figure. SRC-9 claims a 40 to
  70 % saving against a one-pressure distillation, the like-for-like comparison. Its examples
  are not that comparison: all four use the coupled two-pressure pair (about 676 kW per t/h of
  methanol for the methanol stage), at 383 to 428 kW per t/h for the whole work-up when the
  first column's top vapour also heats the other stages and 904 to 1068 kW when grid steam does.
  Per t/h of the 49.97 t/h of methanol in the distillate (the patent does not define its
  basis, so this reading is ASSUMED), C-301 alone took 935 kW before and C-301B takes 442 kW now
  while also reboiling C-101 and C-102. Cooling
  water 6.33 to 2.98 kWh/kg (22.8 to 10.7 GJ/t). E-301 now cools the joined distillate from
  406.3 K (4.1 MW, up from 1.8 MW): a further heat source left open.
- **D-102 checked: absorption, not condensation.** With the dilution nitrogen upstream (D-007)
  the propylene's dew point in D-102's gas at 1.8 MPa is 301.1 K, below cooling water; at 313 K
  nothing condenses. D-102 is an absorber on the cold methanol recycle (S5, 313 K): an
  isothermal equilibrium-stage calculation (8 stages, modified UNIFAC, SRC-7) leaves 0.27
  kmol/h, 0.11 % of the propylene, in the gas. The 0.5 % split (D-007) is kept as conservative;
  no refrigeration is needed to recover propylene. Q4 is the gas cooled to 313 K and the
  propylene's heat of absorption taken as its condensation, less the heat of the methanol the
  vent takes up from the solvent (returned by E-105, Q15).
- **Vent refrigeration** (the consumer #1896 names): both vents leave at 313 K saturated with
  methanol (ASSUMED, over nearly pure methanol: an upper bound). E-105 (D-102's vent) and E-306
  (after V-301's cooling-water vent condenser, Q17, 36.6 kW for the gas and its saturation
  methanol from 372 K; what more it condenses stays open) chill them to 268.15 K on -15 degC brine (ASSUMED level; 10 K approach):
  62.9 and 148.6 kW, 16.9 kWh of cold per t. Methanol left in the gas at saturation: 0.18 and
  0.85 kmol/h, about 33 kg/h or 2.6 g per kg of product, to the flare (emission exclusion with
  that amount, D-010; the methanol make-up is understated by the same amount, D-010). The
  chillers' electricity is in the brine's background dataset
  (processes/utility-brine-minus-15), not in feed:POWER.
- **Electricity added:** R-101's tempered-water circulation, P3, 255 kW (20.4 kWh/t): core's Q1
  at a 5 K rise and 250 kPa head (both ASSUMED), efficiency 0.65; its heat leaves in Q1, which
  core now counts (13 723.7 kW). The new pumps of C-301A/B (bottoms, distillate, refluxes) add
  1.1 kWh/t to P2. Electricity 58.9 to **80.4 kWh/t**. The rest of the gap to the IEA's 222 to
  278 kWh/t (route not named, SRC-4) is not a missing consumer of this flowsheet: the cooling
  water's pumps and fans, the chiller, the nitrogen's compression at asu-1 and the steam's
  boiler are counted in their own datasets; the benchmark stays out of range with that reason.
- **Still ASSUMED:** the refluxes of C-301A and C-301B (2), their bottoms pressures (top plus
  20 kPa), the 10 K minimum approach, the brine level and the vent chillers' outlet (268.15 K),
  P3's temperature rise and head, the absorber's 8 stages, the joined distillate liquid at 1220
  kPa(a). The heat-integrated plant needs C-301B running before C-301A, C-101 and C-102 can
  boil: a start-up steam connection to E-103, E-104 and C-301A is a next-stage item.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2, S3, S12, S25, S26 and every flow and composition but the feeds' | propagate: six specs, R101, R301, separators, tears S4 and S5 | reactions.yaml, the splits, the targets |
| Q1, Q8 | propagate: conversion-step duties | the heats of reaction, the liquid heat capacities, the temperatures of S6, S7, S16, S17 |
| Q2 to Q7, Q9 to Q12, Q15 to Q17, P1 to P3, the temperatures of S6, S9, S11, S13, S15 to S17, S19 to S21, S23 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again for Q1 and Q8; P3 and Q1 hold each other, so twice, D-011) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with six design specifications: a feed's flow for an annual product, for a molar
  component ratio within a stream, for mass fractions and for mole fractions (ADR 0070)
- `recovery:` component separators on five steps, one with three outlets (ADR 0070)
- `tears:` on two streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with four parallel liquid-phase reactions on one key, a step's own
  conversion override (R301: `conversion: {DEC: 1.0}`), duties on the liquid basis (ADR 0059)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model: C-101, C-102 and C-301 are component splits, their duties
  from the script at ASSUMED or sourced refluxes; core#400 asks for the condenser and reboiler
  duties of such a split (commented with this case).
- **L-2** No property package covers methanol, water, propylene oxide, the glycols and dissolved
  propylene: the bubble and dew points and the latent and sensible heats stay outside core in
  the script, on modified UNIFAC.
- **L-3** The outlet temperatures of the adiabatic mixers M101, M301 and M102 are not derived by
  propagate (core#399, open).
- **L-4** A continuous liquid conversion step has one outlet and counts every component as a
  liquid: the oxygen formed in R101 and R-301 is carried as a "liquid" with its ideal-gas heat
  capacity and split off by C101 and V301. Opened core#408 (a vent outlet for a continuous
  conversion step, as ADR 0054 gives a batch).
- **L-5** reactor-hazards gives no MTT without heats of vaporization at the reactor's pressure
  and no TD24 without calorimetry; an open input more than a core limit.

## Open inputs

- The fate of the H2O2 converted to none of the reported products (D-004): oxygen or
  hydroperoxides; with it the vent's nitrogen and the effluent's load.
- A rate law and the catalyst's volume, life and regeneration cycle (D-005, SRC-8).
- Hydrogenation of the solvent bottoms instead of the decomposer (D-006).
- The extraction water ratio and C-102's stages; C-101's splits against a column model (D-006).
- D-102's absorber as a column (stages, the methanol it takes from S5) against the
  equilibrium-stage check of D-011, which leaves 0.11 % of the propylene (D-007).
- The vents' oxygen target from the LOC at 1.8 MPa and 372 K, and with it the nitrogen; the
  methanol V-301's cooling-water vent condenser returns (D-007, D-011). V-301 runs at 230 kPa(a)
  and 372 K, above its liquid's bubble point (366.6 K at that pressure, modified UNIFAC): the
  drum would flash methanol and water into the vent, so the vent condenser's load (Q17 counts
  only the gas and its saturation methanol) is understated. Found in the review of #1896, the
  same before it: run V-301 at about 300 kPa(a) or more, or flash S17, and size the condenser.
- The methanol of both vents in the material balance (about 33 kg/h, D-010), with a condensate
  return from the vent chillers, instead of the step-closing Q4 and S19 of D-011.
- C-301A and C-301B as rigorous columns (stages, refluxes, the dividing wall SRC-9 uses for the
  high-pressure column); the joined distillate's 4.1 MW in E-301 and the effluent's 1.9 MW in
  E-302 as further heat sources (D-011).
- Recovery of the glycol ethers and glycol from the effluent (D-006).
- A commercial product specification (D-002); a plant's consumptions for the benchmarks.
