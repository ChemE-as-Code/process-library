# Design decisions

Ethyleneamines (ethylenediamine, piperazine, diethylenetriamine, aminoethylethanolamine and a
TETA-rich heavy cut) by reductive amination of monoethanolamine, issue
ChemE-as-Code/process-library#1435. Concept stage: route and boundary, design basis, balanced
BFD/PFD, energy balance, reactor-hazard screen, preliminary gate-to-gate LCI. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the
YAML files (`process/*.yaml`, `lca/lca.yaml`) and `scripts/balance.py`; this file keeps the
reasons. Run of 2026-12-10 (core 1.14.0 at 067587fa, pyDEXPI 2.2.0, chemicals 1.5.2, thermo
0.6.1).

This is a clean-room build from open sources only (patents on Google Patents, an open-access
paper, PubChem, open-source property packages). The encyclopedia chapter the issue names was not
read and nothing in this folder is taken from it.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | what it gave (locator) | read | used for |
|---|---|---|---|---|
| SRC-1 | King, S. W. (Union Carbide Chemicals and Plastics Technology), US 5 750 790 A, Reductive amination catalysts (priority 1993-12-22, granted 1998-05-12), https://patents.google.com/patent/US5750790A/en | Examples 1-42 (Table I): MEA and ammonia premixed at 10.00 mol/mol, 1814 psig, 160/170/180 C, 50 g of catalyst in a downflow tubular reactor with hydrogen; MEA space velocity, MEA conversion and the crude amine composition (wt% EDA, PIP, DETA, AEEA, AEP, HEP, TETA, others) per catalyst; catalysts A-G comparative, the transitional-alumina ones inventive. Example 41 (catalyst N, 170 C, 11.46 mol/(kg h)): 44.08 % conversion, 70.86/5.73/10.50/9.61/0.68/0.28/1.10/1.23 wt%. General description: 10-50 mol% hydrogen in the feed | read (Google Patents, both halves of the page) | D-004, D-005 (base case) |
| SRC-2 | Gibson, C. A.; Winters, J. R. (Union Carbide), US 4 400 539 A, Process for the manufacture of ethylenediamine (filed 1981-09-30, granted 1983-08-23), https://patents.google.com/patent/US4400539A/en | MEA amination over supported Ni-Re (boron-promoted) at 120-225 C (preferably 150-215), 1500-3000 psi (about 2250 psia), 3-8 min, hydrogen 1-30 mol% (preferably 2-15), the catalyst bed kept free of liquid; work-up: ammonia and hydrogen flashed off and recycled, water distilled, piperazine recovered, unconverted MEA distilled to at least 99 wt% and recycled, heavier products refined | read (Google Patents, first 100 000 characters) | D-001, D-005, D-006, D-008 |
| SRC-3 | Ma, L.; Yan, L.; Lu, A.-H.; Ding, Y. (2018) RSC Advances 8, 8152-8163, doi:10.1039/c7ra12891f (PMC9078520) | trickle bed, 170 C, 8 MPa, MEA:NH3 1:10, LHSV 0.5 1/h; Table 4: conversions and selectivities (EDA, AEEA, PIP, DETA, others) of their Ni-Re/Al2O3 catalysts, two patent catalysts and a pilot run (175 C, 17.5 MPa: 50.4 % conversion, 82.1 % EDA, 4.4 AEEA, 5.1 PIP, 7.7 DETA); the reaction network (dehydrogenation, condensation, hydrogenation; PIP mainly from AEEA); supercritical ammonia raises the selectivity to primary diamines; Ni-Re deactivates within a day (54 to 38 % conversion in 28 h) | read (PMC full text); journal licence not stated on the page; facts only | D-001, D-004 (cross-check), I-04 |
| SRC-4 | Luyken, H. (BASF), US 11 492 324 B2, Method for the production of ethyleneamines (priority 2017-10-27, granted 2022-11-08), https://patents.google.com/patent/US11492324 | the routes (MEA, EDC, C1, MEG); MEA amination on a fixed-bed transition-metal catalyst at 150-250 bar, 160-210 C, NH3:MEA 6-20 (preferably 8-15), 40-60 % conversion, 0.3-0.6 kg/(kg h), hydrogen 0.05-0.5 wt%; reactor output 50-90 wt% ammonia; ammonia and hydrogen removed in a first stage above 10 bar (preferably above 15, more preferably above 20) with bottoms below 250 C (preferably below 220, most preferably below 200); EDA dewatering column at 4 bar or more (most preferably 7-9), bottoms at 160 C or more, bottom water below 1.0 wt% (most preferably below 0.5); Example 2 at 8.5 bar | read (Google Patents, first 100 000 characters) | D-005, D-006, D-007 |
| SRC-5 | Luyken, H. et al. (BASF), US 9 828 329 B2, Method for the distillative purification of EDA (priority 2014-03-13, granted 2017-11-28), https://patents.google.com/patent/US9828329 | EDA and water form an azeotrope of 82 % EDA boiling about 2 K above EDA at atmospheric pressure; its EDA content rises with pressure and it no longer exists above 4.8 bar; dewatering column above 4.8 to 20 bar (Example 2 at 5.4 bar) | read (Google Patents, first 100 000 characters) | D-007 |
| SRC-6 | Petraitis, D. M. et al. (Union Carbide Chemicals and Plastics Technology), US 8 188 318 B2, Method of manufacturing ethyleneamines (priority 2008-10-06, granted 2012-05-29), https://patents.google.com/patent/US8188318B2/en | both routes described: the EDC route (ethylene dichloride with ammonia, up to about 140 C and 2000 psig, auto-catalytic, neutralised with caustic to free amines and salt; evaporation and crystallisation of the salt, refining) and the MEA route (Ni-Re, 120-225 C, 1000-4000 psi, at least 10 mol ammonia per mol, hydrogen 0.0001-30 mol%); a typical RA product of about 70 wt% EDA and 10 wt% DETA; an EDC reactor composition of its Example 1 (49.6 wt% EDA, 24.3 DETA, 21 heavies) without the feed ratio and conversion behind it | read (Google Patents, first 100 000 characters) | D-001 (route comparison) |
| SRC-7 | US 4 123 462 A (Union Carbide), Amination process using nickel-rhenium catalysts, https://patents.google.com/patent/US4123462A/en; US 6 534 441 B1 (Union Carbide), Nickel-rhenium catalyst for use in reductive amination processes, https://patents.google.com/patent/US6534441B1/en | general conditions: 125-350 C (preferably 150-225), 500-5000 psig, 2-30 times the stoichiometric ammonia, 4:1-25:1 for MEA; Ni-Re batch screening (Example 2, Table 2: conversion and EDA/DEDA ratio only); selectivity to the linear amines falls as conversion rises | read (Google Patents, first halves; their result tables not reached) | D-004, D-005, D-010 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) in core's environment | ideal-gas formation enthalpies, kJ/mol: NH3 -45.558 (ATcT), H2O -241.822 (ATcT), MEA -210.18 (API TDB), EDA -18.0 (CRC), PIP 24.30 (NIST WebBook), DETA -5.86, AEEA -191.0, AEP 25.1, TETA 3.35 (Yaws-type collection), HEP -133.24 (Joback); ideal-gas entropies; ideal-gas heat capacities (HEOS fits, Joback); vapour pressures (HEOS fits, Wagner, Landolt-type correlations); critical constants and acentric factors; the Peng-Robinson mixture equation of state with the ChemSep PR interaction parameters it ships (H2-NH3 zero, NH3-H2O -0.255) | queried 2026-12-10; single values, facts only, with the package named; not open data (library ADR 0037); the underlying works were not read | materials, reactions, scripts/balance.py |
| SRC-9 | PubChem (PUG REST and PUG View), 2026-12-10 | CIDs, formulas, InChIKeys, ChEBI cross-references of EDA (3301), PIP (4837), DETA (8111), TETA (5565), AEEA (8112), AEP (8795), HEP (7677); GHS classifications as notified (hazard statements, D-010) | read | registry, D-010 |
| SRC-11 | NIST Chemistry WebBook, 1-piperazineethanol (CAS 103-76-4), https://webbook.nist.gov/cgi/cbook.cgi?ID=C103764&Mask=4 | normal boiling point 519.2 K (after Weast and Grasselli, CRC Handbook of Data on Organic Compounds, 1989); suppliers' sheets give 246 C | read (fetched 2026-12-10) | materials, D-008 |
| SRC-12 | Harmonised CLP classification of AEEA (Regulation (EC) No 1272/2008 Annex VI, index 603-194-00-0), as listed by the NextSDS substance page https://nextsds.com/substances/111-41-1-2-2-aminoethylamino-ethanol-aeea-603-194-00-0 (a third-party mirror of ECHA's harmonised C&L; ECHA's own pages refused automated fetches) | Repr. 1B H360, Skin Corr. 1B H314, Skin Sens. 1 H317 | read 2026-12-10; to confirm on ECHA (I-08) | D-010 |
| SRC-10 | processes/ethanolamines-1, ammonia-1, hydrogen-1 (this library) | MEA 99.7 wt% (product MEAP); anhydrous liquid ammonia (NH3); hydrogen 99.9 mol% at 2850 kPa(a) (H2); ethanolamines-1's ammonia column, flash stripper and recompression arrangement | library | D-003, D-006 |

Not used: the encyclopedia article cited in the issue (licensed; not read in this clean-room
build), the cost-study and market-report pages a web search returned (commercial).

## D-001 Route and boundary (2026-12-10)
Decision: reductive amination of monoethanolamine (MEA) with ammonia and hydrogen over a
fixed-bed nickel-rhenium catalyst as the base case. Boundary: MEA, ammonia and make-up hydrogen in;
EDA, piperazine (PIP), DETA, AEEA and a TETA-rich heavy cut out as products; the reaction water to
treatment and a loop purge to the site's fuel gas or flare as wastes; steam, cooling water and
power as utilities.
Why: the issue asks for the better-sourced route. The MEA route has, in open sources, a complete
and self-consistent reactor basis (SRC-1: feed ratio, pressure, temperature, space velocity,
conversion and the full amine split in one example, among 42), an independent open-access
cross-check (SRC-3: same ratio, similar conversion, EDA selectivity 63-82 %), the work-up sequence
(SRC-2, SRC-4) and the dewatering's azeotrope limit (SRC-5). It links to the library's
ethanolamines-1 (MEA), ammonia-1 and hydrogen-1, and it makes no salt.
Rejected as the base case: ethylene dichloride (EDC) with aqueous ammonia and caustic
neutralisation, still the larger share of capacity (SRC-4, SRC-6 name it). The open sources read
give its conditions (about 140 C, 2000 psig, auto-catalytic) and one reactor composition (SRC-6,
Example 1: 49.6 wt% EDA, 24.3 DETA, 21 heavies), but not the ammonia ratio, the EDC conversion,
the yield to vinyl chloride or the amine hydrochloride/brine balance behind it; a closed balance
would rest on assumptions for its key numbers, and its salt brine (about 2 kg NaCl per kg of
amines by stoichiometry) needs a treatment route the library does not have. The EDC route makes
more DETA and higher amines, the MEA route more EDA and PIP; an EDC entry stays a candidate
(I-06). The ethylene oxide-ammonia route to ethyleneamines (named in the issue) is not used: no
open process data were found for it. Transamination of EDA to DETA (SRC-6) is not included.

## D-002 Capacity, products and operating hours (2026-12-10)
Decision: 6760 kg/h of fresh MEA (the capacity basis), giving 6.26 t/h of amines (about 50 kt/a
in 8000 h): 4.43 t/h EDA, 0.36 PIP, 0.66 DETA, 0.63 AEEA and 0.17 heavy amines. ASSUMED: a
mid-size single train and a normalisation basis for the inventory, not a commercial plant or a
market figure. All five amines are products; the reaction water and the purge are wastes.

## D-003 Feeds (2026-12-10)
Decision: MEA from ethanolamines-1 (99.7 wt%, taken as pure: its 0.13 wt% water and 0.19 wt% DEA
are not modelled), liquid ammonia from ammonia-1 at 2000 kPa(a) and 298 K, hydrogen from
hydrogen-1 at 2850 kPa(a) (99.9 mol%, taken as pure). The DEA in the MEA would aminate to
piperazine and AEEA-like products (SRC-2 limits DEA in the amination feed); at 0.19 wt% it is
inside the model's accuracy.

## D-004 Reaction model and split (2026-12-10)
Decision: R101 is a conversion step given by its selectivities (process/reactions.yaml): 44.08 %
of the MEA converted per pass, the amines formed in the composition of SRC-1's Example 41,
converted to mol per mol of MEA converted with the stoichiometry of seven reactions (R1 EDA, R2
AEEA, R3 PIP, R4 DETA, R5 AEP, R6 HEP, R7 TETA). Example 41 was chosen because it is an inventive
catalyst at the middle temperature (170 C) with a conversion inside SRC-4's preferred 40-60 %, and
its EDA share (71 wt%) matches SRC-6's typical RA product (about 70 wt% EDA, 10 wt% DETA).
Interpretation, ASSUMED: the patent's "crude product composition" is read as the amines formed,
without ammonia, water and unconverted MEA (its components sum to 100 % and none of those three is
listed); its 1.23 wt% "others" (unidentified) are carried as TETA, the heavy linear amine (so TETA
stands for TETA and the heavier amines). The hydrogen-borrowing mechanism (SRC-3) consumes no
hydrogen; hydrogenolysis and alkylated by-products (methane, ethylamine, N-methyl-EDA, which
SRC-4 removes in a separate column) are not modelled.
Cross-check (not used): SRC-3's pilot run (175 C, 17.5 MPa, 50.4 % conversion) gives a higher EDA
selectivity (82 % of the MEA converted, against 67 % here) and less AEEA; its own catalysts at
8 MPa give less EDA. The patent's split lies inside that spread.

## D-005 Reactor and the feed (2026-12-10)
Decision: an adiabatic fixed bed (R-101) at 443.15 K inlet (SRC-1's 170 C) and 12 610 kPa(a) at
the outlet (SRC-1's 1814 psig), 10 mol ammonia per mol MEA at the inlet (design specification
`ratio`, SRC-1), 4 mol% hydrogen (design specification `hydrogen`; ASSUMED inside SRC-2's 2-15
mol% and about 0.4 wt%, inside SRC-4's 0.05-0.5 wt%; SRC-1's general description gives 10-50 mol%, a
difference recorded, not resolved). The bed holds 250.8 kmol/h of MEA: about 22 t of catalyst at
SRC-1's 11.46 mol/(kg h), or 25-50 t at SRC-4's 0.3-0.6 kg/(kg h); not sized further (L-3). The
reaction is mildly exothermic (210 kW at 298 K; R1 only -4.1 kJ/mol), so the adiabatic rise is
7.7 K (scripts/balance.py, Peng-Robinson). The feed is heated against the effluent in E-101 (13.4
MW, cold-end approach 20 K ASSUMED) and trimmed on MP steam (E-102, 0.82 MW). Pumps P-101/P-102
take the liquid ammonia and MEA to 12 950 kPa(a); K-102 boosts the recycle gas.
Rejected: a cooled multitubular reactor (not needed at this heat release).

## D-006 Hydrogen and ammonia recovery (2026-12-10)
Decision: the effluent cooled to 313 K (E-103) flashes in V-101 at 12 400 kPa(a): 67 % of the
hydrogen and 0.6 % of the ammonia go to the recycle gas (Peng-Robinson flash with the ChemSep
interaction parameters; the rest of the hydrogen is dissolved in the liquid ammonia), 2 % of the
gas purged (X-101, ASSUMED; there are no inerts in the model, the purge stands for the methane and
nitrogen a real loop sheds). The liquid is let down to C-101 at 2000 kPa(a) (SRC-4: above 10 bar,
preferably above 15, more preferably above 20: 2000 kPa(a) is on the last limit), which takes 98.8 % of the ammonia overhead with the dissolved hydrogen; the
reflux drum V-102 at 313 K vents 95 % of the hydrogen with 6.4 % of the ammonia (Peng-Robinson),
recompressed by K-104 in two stages into the feed; the liquid ammonia (38.5 t/h) is recycled. The
1.2 % of ammonia left in C-101's bottoms (2.8 wt%) sets their bubble point at 474 K (200.9 C),
at SRC-4's most-preferred 200 C and below its preferred 220 C (a higher recovery pushes it to 515 K, beyond what HP steam at 4000 kPa(a)
can boil). C-102 at 450 kPa(a) strips the rest on the bottoms' own heat (no reboiler: with one the
model needed negative heat), with a third of the water, and K-103 recompresses the vapour into
C-101 (the arrangement of ethanolamines-1, SRC-10). C-101's reflux 0.5 is ASSUMED.
Rejected: a single ammonia column taking all the ammonia (bottoms 515 K, see above); sending the
V-102 vent to the purge (it would lose about 35 kg/h of hydrogen).

## D-007 Water removal (2026-12-10)
Decision: C-103 at 850 kPa(a) top (SRC-4 Example 2, 8.5 bar, inside its most-preferred 7-9 bar; its limit is 4 bar or more), above the 4.8 bar where the
EDA-water azeotrope no longer exists (SRC-5): 99.5 % of the water overhead (0.06 wt% left in the
crude, below SRC-4's most-preferred 0.5 wt%; its limit is below 1.0 wt%), 0.1 % of the EDA lost to it (ASSUMED); the reaction water (1.88
t/h, 0.24 wt% EDA) goes to biological treatment. Bottoms 507 K on HP steam; condenser at 446 K on
cooling water (reflux 0.8 ASSUMED) - it could raise low-pressure steam (I-03).

## D-008 Refining (2026-12-10)
Decision: five columns in boiling order, splits ASSUMED, temperatures from Raoult's law with
thermo's vapour pressures (scripts/balance.py):
- C-201 EDA at 110 kPa(a): EDA 99.75 wt% (0.21 wt% water);
- C-202 piperazine at 60 kPa(a), where it condenses at 404 K, above its 379 K melting point
  (tempered-water condenser); PIP 98.9 wt%, molten to flaking or heated storage;
- C-203 MEA at 20 kPa(a): 99.95 % of the MEA recycled hot (SRC-2), with 2 % of the PIP;
- C-204 DETA at 5 kPa(a): DETA 98.4 wt%;
- C-205 AEEA at 1.5 kPa(a): AEEA 91.6 wt% with 6.0 wt% AEP, which boils between DETA and AEEA
  and is split 10/90 between them (a technical AEEA grade; a separate AEP cut is I-02). HEP boils
  at 519.2 K (SRC-11), within 4 K of AEEA (515 K), so the two hardly separate: HEP is split evenly
  between the AEEA (1.4 wt%) and the bottoms (5.3 wt%), ASSUMED and uncertain. The bottoms are
  the heavy-amine product: 87.5 wt% modelled as TETA, of which only about 41 wt% of the cut is TETA
  proper (1.10 of the source's 2.33 wt% lump, D-004) and the rest unidentified heavier amines, with
  7.2 wt% AEEA and 5.3 wt% HEP.
Reflux ratios 1.5, 2.5, 0.8, 3 and 4 are ASSUMED (no stage count or shortcut design yet, L-1).

## D-009 Heat and power: every energy flow (2026-12-10)
Decision: no property package of core covers hydrogen, ammonia, water and the amines (L-2), so
scripts/balance.py gives every duty on its own basis: enthalpies from the Peng-Robinson equation
of state of thermo 0.6.1 (ChemSep PR interaction parameters, zero where none) plus the ideal-gas
formation enthalpies of chemicals 1.5.2, so that R-101's reaction heat sits in the stream
enthalpies; column condensers condense (1 + R) times the distillate and cool it to its rundown
temperature, reboilers close each column's balance; compressors on the Peng-Robinson entropy at
isentropic efficiency 0.75, pumps at 0.65, drives 0.95 (ASSUMED). The plant's energy balance
closes within 54 kW of 30.1 MW of steam (-153 kW of heat at the separators and the let-down,
taken as isothermal, and 218 kW of vacuum and pump work not in the stream enthalpies).
ASSUMED: Peng-Robinson without fitted amine parameters puts the amines' boiling points 10-15 K
off, so the column temperatures use Raoult's law instead; its latent heats are a screening basis.

| stream | duty, kW | what |
|---|---|---|
| Q1 | 13 447 | E-101 feed-effluent (internal) |
| Q2 | 819 | MP steam, E-102 feed trim heater |
| Q3 | 3 388 | cooling water, E-103 with the K-101 and K-104 coolers |
| Q4 | 21 050 | HP steam, C-101 reboiler |
| Q5 | 18 524 | cooling water, C-101 condenser |
| Q7 / Q8 | 2 693 / 2 299 | HP steam / cooling water, C-103 |
| Q9 / Q10 | 2 658 / 2 528 | MP steam / cooling water, C-201 |
| Q11 / Q12 | 193 / 167 | MP steam / tempered water, C-202 |
| Q13 / Q14 | 1 961 / 3 716 | MP steam / cooling water, C-203 |
| Q15 / Q16 | 386 / 406 | MP steam / cooling water, C-204 |
| Q17 / Q18 | 338 / 513 | MP steam / cooling water, C-205 |
| P1 to P6 | 414, 3, 5, 187, 225, 230 | P-101/102, K-101, K-102, K-103, K-104, vacuum and pumps |

Per kg of amines: 3.79 kWh HP steam, 1.02 kWh MP steam, 5.04 kWh to cooling water, 0.170 kWh
electricity. The ammonia column is 70 % of the steam: 41 t/h of ammonia, 6.6 kg per kg of amines,
is evaporated at reflux 0.5 because of the 10:1 ratio. Steam levels: HP (4000 kPa(a), 523.5 K) for
C-101 (474 K) and C-103 (507 K), MP (1500 kPa(a), 471.4 K) for the rest (421-453 K); each at least
10 K below its steam's saturation (scripts/balance.py checks it).

## D-010 Hazards and the reactor screen (2026-12-10)
Decision: `cheme process reactor-hazards` screens R-101: with every reaction taken to completion
on the fresh feed the worst adiabatic rise is 44 K (R5, AEP), MTSR 487 K, below the ASSUMED
maximum technical temperature of 498 K (225 C, the top of the sources' amination windows,
SRC-2, SRC-7: above it deamination and hydrogenolysis, not characterised openly, would speed up).
The Stoessel class is not given: no TD24 (no calorimetry found). The bed holds no boiling liquid
to cap the temperature, so the next stage needs a bed-temperature trip on the feed heater and the
hydrogen (I-04).
Substances (SRC-9, GHS notifications): all the amines are corrosive (H314) and skin sensitisers
(H317); EDA, PIP and AEEA respiratory sensitisers (H334); EDA a flammable liquid (H226), PIP a
flammable solid (H228); reproductive-toxicity notifications for PIP and DETA. AEEA has a
harmonised classification in CLP Annex VI (index 603-194-00-0): Repr. 1B (H360), Skin Corr. 1B
(H314), Skin Sens. 1 (H317) (SRC-12); this plant sells it as a product (S35, 0.64 t/h), so its
customers fall under the CMR rules for it (no consumer use). Whether AEEA is on the REACH SVHC
Candidate List was not verified: ECHA's Candidate List page refused the automated fetch
(I-08). Ammonia and hydrogen at 12.9 MPa(a) in the loop. Hazards are not studied further at the
concept stage.

## D-011 Preliminary gate-to-gate LCI and the allocation (2026-12-10)
Decision: `cheme assess lca --write` per kg of EDA with the five amines as co-products allocated
by mass (70.8/5.8/10.5/10.2/2.7 %); every background `missing` in lca/lca.yaml, linked in the
Atlas LCI through lca/mappings.yaml (MEA to ethanolamines-1, ammonia to ammonia-1, hydrogen to
hydrogen-1, steam as heat) and the shared mappings (electricity, cooling water, wastewater). The
purge's flaring is a gap. The WBCSD price-ratio test could not be run (no open prices, I-05);
mass is the physical basis for one reactor and one train, as ethanolamines-1 does: the utilities
and the ammonia cannot be subdivided between the products. The MEA could be in part, by
stoichiometry (1.016 kg per kg of EDA, 1.17-1.18 per kg of AEEA or DETA, 1.42 per kg of
piperazine, about 1.25 per kg of the heavies); that would put about 5 % less MEA on EDA than mass
allocation, a sensitivity recorded, not applied. CPC Ver. 2.1 34150 (amine-function compounds)
classifies the dataset. Excluded and
recorded: fugitive and storage emissions, vacuum vents, the catalyst's make-up and recovery (no
open life figure).

## Method and dependency table

| result | how | depends on |
|---|---|---|
| fresh ammonia and make-up hydrogen, recycles | core: `cheme process propagate --fill` (5 tears, 2 specifications) | D-004 to D-008 |
| R101 outlet | core: selectivity conversion step | SRC-1 |
| temperatures not in core, all duties and powers | scripts/balance.py (balance-output contract, ADR 0027) | SRC-8, D-009 |
| V-101 and V-102 splits | Peng-Robinson flash, printed by scripts/balance.py | SRC-8 |
| reactor-hazard screen | core: `cheme process reactor-hazards` | ideal_gas data in materials.yaml, D-010 |
| LCI | core: `cheme assess lca --write` | D-011 |

## ASSUMED

1. Capacity 6760 kg/h of fresh MEA, 8000 h/a (D-002).
2. MEA and hydrogen feeds taken as pure (D-003).
3. The patent's crude composition read as the amines formed; "others" carried as TETA (D-004).
4. No hydrogenolysis or alkylated by-products; no hydrogen consumed (D-004).
5. Hydrogen 4 mol% at the reactor inlet (D-005).
6. Bed pressure drop 100 kPa; E-101 cold-end approach 20 K (D-005).
7. V-101 and V-102 splits from a Peng-Robinson flash without fitted hydrogen-ammonia parameters (D-006).
8. Purge 2 % of the separator gas (D-006).
9. C-101 at 2000 kPa(a), 98.8 % of the ammonia overhead, reflux 0.5 (D-006).
10. C-102 adiabatic, a third of the water overhead (D-006).
11. C-103 at 850 kPa(a), 99.5 % of the water overhead, 0.1 % EDA loss, reflux 0.8 (D-007).
12. Every refining split, pressure and reflux ratio (D-008).
13. Column temperatures by Raoult's law; HEP's vapour pressure by Clausius-Clapeyron through its
    WebBook boiling point; HEP split evenly between AEEA and the heavies (D-008, D-009).
14. Enthalpies on Peng-Robinson; efficiencies of pumps, compressors and drives (D-009).
15. Vacuum and pump power allowance 230 kW (D-009).
16. Steam levels 4000 and 1500 kPa(a), cooling water 298/308 K (D-009).
17. MTT 498 K (D-010).
18. HEP's ideal-gas entropy taken equal to AEP's (materials.yaml).
19. Mass allocation in place of the price-ratio test (D-011).
20. Products cooled to 313 K (PIP molten at 393 K, heavy amines 333 K) (D-008).

## Core features used (core 1.14.0)

Selectivity conversion steps, component separators with `recovery:`, a splitter, tears with
Wegstein/Broyden and design specifications (ADR 0060, 0070), BFD/PFD generation, the
reactor-hazard screen with an MTT, `process/simulation.yaml` adiabatic modes, the balance-output
contract (library ADR 0027), `cheme assess lca`.

## Core limits hit (each a candidate core issue)

- L-1: no column model (stages, reflux from a shortcut): the splits and refluxes are assumed.
- L-2: no property package for hydrogen, ammonia, water and polar amines: duties come from the
  script's Peng-Robinson basis. Core's ideal-gas reactor check gives a 5 K adiabatic rise where
  the Peng-Robinson basis gives 7.7 K (the dense supercritical phase).
- L-3: no kinetics: the bed and its catalyst inventory are not sized.
- L-4: no adiabatic-mixer or compressor temperature in propagate: the script gives them.

## Open inputs

- I-01: product specifications of EDA, PIP, DETA, AEEA and the heavy amines from a customer or an
  open grade sheet (D-008).
- I-02: AEEA grade: a separate AEP cut or column (D-008).
- I-03: heat integration: C-101 feed-bottoms interchange, C-103's 446 K condenser raising
  low-pressure steam, a two-stage K-103; C-101's reflux from a column design (D-006, D-009).
- I-04: catalyst life and regeneration (SRC-3 shows deactivation within a day for Ni-Re in the
  lab), kinetics, a bed-temperature trip and a TD24 (D-005, D-010).
- I-05: open, dated prices of the five amines for the allocation test (D-011).
- I-06: the ethylene dichloride route as a second entry when open sources give its ammonia ratio,
  conversion and brine balance (D-001).
- I-07: a market for ethyleneamines and a consumer (EDTA chelating agents, #976) in the library.
- I-08: AEEA's REACH SVHC Candidate List status, to check on ECHA's site (D-010).
