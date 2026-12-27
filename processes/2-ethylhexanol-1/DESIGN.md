# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
2-Ethylhexanol by propylene hydroformylation, aldol condensation and hydrogenation, issue
ChemE-as-Code/process-library#511, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-11-19): library `main` at c04ed69 with the core pin b97a833 (v1.13.0).
Core solves loops with design specifications and component separators (core ADR 0070)
together with tear streams (ADR 0060); this entry uses both, so the whole material balance is
calculated by `cheme process propagate` from the feeds' compositions, the reactions and the
specified splits. Templates: `vinyl-acetate-1` (a continuous loop with specifications and a
balance-output script) and `oxalyl-chloride-1` (structure, source register). Requires
cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, PubChem, ChEBI, the data packaged in `chemicals` and
`thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 684 750 A, G. Kessen, B. Cornils, W. Gick, E. Wiebus, J. Hibbel, H. Bach, W. Zgorzelski (Ruhrchemie AG), priority DE 3530839, 1985-08-29, granted 1987-08-04: Process for the production of 2-ethyl-hexanol, https://patents.google.com/patent/US4684750A/en | example: propene and an aqueous solution of about 400 mg Rh per litre with trisulfonated triphenylphosphine, 1 : 8.75 by volume per hour, 115-125 C, 50 bar CO/H2 1:1, about 30 min; crude 5.0 wt% isobutanal, 94.0 % n-butanal, 1.0 % higher boilers; n/iso column of 100 theoretical plates at 50-80 kPa, head 60-70 C, bottom 90-100 C, overhead 99.9 % isobutanal, bottoms 0.2 % isobutanal and 98.8 % n-butanal; aldolisation of 1000 parts bottoms with 10 parts 20 % NaOH at 130-150 C for about 3 min, phase separation at about 60 C, the aqueous phase (about 1-2 % NaOH) returned, the organic phase above 93 % 2-ethylhexenal; hydrogenation over about 60 % Cu on silica at 140-160 C and LHSV 0.4 in the gas phase (claimed 0.05-0.5 MPa), then over Ni (55-60 %) at 120-140 C, 2-2.5 MPa and 0.8-1.1 1/h in the liquid phase, conversion and selectivity above 99 % and virtually quantitative; three columns (light ends, pure product overhead, after-run); yield 97.74 % of theory on n-butanal. General ranges: aldolisation 80-170 C, 0.1-0.7 MPa, 0.2-5 min, 0.5-5 % NaOH | read (Google Patents); patent, facts only | D-001, D-004 to D-007, benchmark |
| SRC-2 | US 4 523 036 A, B. Cornils, J. Hibbel, B. Lieder, J. Much, V. Schmidt, E. Wiebus, W. Konkol (Ruhrchemie AG), priority DE 3234701, 1982-09-18, granted 1985-06-11: Process for the preparation of aldehydes, https://patents.google.com/patent/US4523036 | 125 C and 5000 kPa; Rh 50-800 ppm in the aqueous solution, 10-100 mol of the sulfonated phosphine per g-atom Rh, CO:H2 preferably 1:1; crude separated uncooled from the catalyst phase keeps much less dissolved propylene (about 0.4 kg per kg of crude) than cooled, and the dissolved olefin is stripped by synthesis gas in countercurrent and returned; the cycle gas recycled by a compressor, part vented; water added for the water lost; the reaction heat raises process steam or heats the aldehyde distillation; 10:1 aqueous to organic, 0.5-1.5 wt% high boilers | read (Google Patents); patent, facts only | D-004, D-009 |
| SRC-3 | US 4 148 830 A, R. L. Pruett, J. A. Smith (Union Carbide), priority 1975-03-07, granted 1979-04-10: Hydroformylation of olefins, https://patents.google.com/patent/US4148830A/en | homogeneous Rh with excess triphenylphosphine at 50-145 C, H2 + CO below about 450 psia, H2:CO 3:2 to 20:1, at least 2 (preferably 10) mol free phosphine per mol Rh; continuous examples (Ex. 12: 97 C, n/iso 9.1:1; Ex. 13: 110 C, 82 psig, the products flashed and vaporised off the catalyst solution, 720 h without rhodium loss; its stated n/iso 0.5:1 is inconsistent with the rest and not used) | read (Google Patents, first 100 000 characters); patent, facts only | D-001 (rejected alternative) |
| SRC-4 | PubChem (PUG REST) CIDs 7720, 6561, 263; ChEBI (OLS search) | formulas, InChIKeys and IUPAC names of 2-ethylhexan-1-ol, 2-methylpropanal, butan-1-ol; CHEBI:16011, 48943, 28885 | read | registry |
| SRC-5 | processes/propylene-pdh-1, hydrogen-1, chlor-alkali-1, acrylic-acid-1 (this library) | the feeds' grades: propylene taken at chemical grade with 0.5 mol% propane (as acrylic-acid-1); hydrogen 99.9 mol% with nitrogen at 2850 kPa(a); caustic soda 50 wt% | library, internal | D-003, D-010 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | formation enthalpies at 298.15 K, kJ/mol: gas propylene 20.37, propane -104.39, CO -110.525 (ATcT); liquid n-butanal -239.2, isobutanal -247.3, 2-ethylhexanol -432.8, n-butanol -327.3, isobutanol -334.7 (CRC; their gas values -204.8, -215.7, -365.3, -274.9, -283.8 give the heats of vaporization), 2-ethylhexenal -261.3 (NIST WebBook), water -285.825 (ATcT); butyl butyrate gas -524.9 (Yaws); critical constants and acentric factors (2-ethylhexenal Tc 636 K, omega 0.454; butyl butyrate 612.1 K, 0.4852) for the Pitzer heats of vaporization 49.63 and 48.39 kJ/mol; liquid heat capacities, kJ/(kmol K) (n-butanal 163.7 CRCSTD; water 75.4, n-butanol 218.5, isobutanol 229.5, 2-ethylhexanol 385 near 350 K, thermo's HEOS and Zabransky fits; NaOH liquid 87.5 at 350 K, WEBBOOK_SHOMATE; no measured value packaged for 2-ethylhexenal, butyl butyrate and isobutanal: thermo's Dadgostar-Shaw estimates at 350 K, 266.5 and 302.7, for the first two, and isobutanal at n-butanal's 163.7, ASSUMED, the Dadgostar-Shaw estimate giving both butanals the same value); NaOH formation enthalpy -416.88 kJ/mol (chemicals' liquid value Hfl, used for the dissolved caustic; NaOH reacts in no step, so it cancels); ideal-gas heat capacities (means over 298-450 K: HEOS fits, TRCIG, WEBBOOK_SHOMATE for NaOH 55.8, Joback); vapour pressures (Wagner-McGarry for the butanals and 2-ethylhexanol, Landolt for 2-ethylhexenal, Ambrose-Walton for butyl butyrate): the iso/n relative volatility 1.43 at 338 K, the bubble points of 2-ethylhexanol at 20, 30 and 60 kPa(a) and butyl butyrate's 397 K at 30 kPa(a); liquid propylene density 506 kg/m3 at 298 K (HEOS); n-butanal's liquid density 703 kg/m3 at 391 K and 5 MPa (DIPPR Perry 8E with COSTALD) | open-source packages queried 2026-11-19; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC Handbook, NIST WebBook, Yaws, Zabransky et al., Landolt-Boernstein, Joback) were not read here | materials, reactions, scripts/balance.py, C-102's reflux |
| SRC-7 | Ullmann's Encyclopedia of Industrial Chemistry, "2-Ethylhexanol" and "Butanals"; Cornils and Kuntz's reviews of the Ruhrchemie/Rhone-Poulenc process | - | not read (licensed); known leads for the per-pass conversion, the gas composition, the rhodium losses and the by-products | route lead only |
| SRC-8 | Wikipedia, Hydroformylation, https://en.wikipedia.org/wiki/Hydroformylation | the Ruhrchemie/Rhone-Poulenc process: less than 1 ppb of rhodium lost over a catalyst charge's life, citing Baerns et al., Technische Chemie (2006) | read 2026-12-12 (as n-butyraldehyde-1's SRC-10); a secondary source, the textbook it cites not read; CC BY-SA, a fact only | D-010 amendment (rhodium upper bound) |
| SRC-9 | B. Bibouche, D. Peral, D. Stehl, V. Soederholm, R. Schomaecker, R. von Klitzing, D. Vogt (2018) Multiphasic aqueous hydroformylation of 1-alkenes with micelle-like polymer particles as phase transfer agents, RSC Advances 8, 23332-23338, https://doi.org/10.1039/C8RA04022B | introduction: the Ruhrchemie/Rhone-Poulenc process's Rh leaching is in the ppb range (citing its refs. 2 and 3) | read 2026-12-12 (open access, CC BY-NC 3.0); secondary, a fact only | D-010 amendment (corroborates the order of magnitude) |
| SRC-10 | DWSIM 9.0.5 (GPL-3.0), in cheme-as-code's Docker image, as n-butyraldehyde-1's SRC-8; processes/n-butyraldehyde-1 of this library (its D-008 and process/simulation-run.json) | DWSIM's NRTL package, its compound data for 1-octanol, octanal, n-hexyl acetate, hydrogen, nitrogen, water and the butanals, its heater, cooler, compressor, mixer and shortcut column (Fenske-Underwood-Gilliland); the minimum reflux 63.6 and minimum stages 36.5 of the n/iso-butanal column at this plant's feed composition and purities | open-source software, run 2026-12-16; the sister entry is library, internal | D-011 to D-013 |

## D-001 Route and boundary (2026-11-19)

Decided: the oxo route with the aqueous biphasic rhodium catalyst of Ruhrchemie (SRC-1, SRC-2):
CH2=CHCH3 + CO + H2 -> n-butanal (and isobutanal), with the aqueous Rh/TPPTS catalyst phase
decanted from the crude and returned to the reactor; the n/iso split in one 100-plate column;
aldol condensation of n-butanal with aqueous caustic to 2-ethyl-2-hexenal and water; its
hydrogenation in a gas-phase stage over copper and a liquid-phase stage over nickel; three
distillation columns. The boundary is the plant gate: propylene, synthesis gas, hydrogen and
caustic soda in, utilities from the site, the off-gas, light ends and heavies to the site's
fuel, the effluent to the site's treatment.

Rejected:
- **Low-pressure homogeneous Rh/triphenylphosphine oxo** (Union Carbide, SRC-3): the main
  alternative, with the products vaporised off the catalyst solution. It needs a gas-recycle or
  liquid-recycle evaporator to keep the rhodium in the plant, and its open patent gives no full
  train to 2-ethylhexanol; SRC-1 gives the whole chain from propylene to the alcohol with one
  set of conditions and the overall yield, which is what a library entry can be built and
  checked on. Recorded as the alternative.
- **Cobalt-catalysed high-pressure oxo** (the older process): no open source with process
  data was read here; it runs at much higher pressure with lower n/iso selectivity and a cobalt
  recovery step.
- **Aldol condensation and hydrogenation in one step** (a bifunctional catalyst) and the
  **Guerbet condensation of n-butanol**: not read in an open source with process data here; not
  the industrial route of the sources.
- **A separate n-butanol product** from the light ends and a second hydrogenation of the
  isobutanal to isobutanol: options of the next stage; here the light ends go to fuel and the
  isobutanal is sold as such (D-007, D-010).

## D-002 Capacity, product and operating hours (2026-11-19)

120 kt/a of 2-ethylhexanol in 8000 h (15 t/h), ASSUMED: a normalisation basis for the
inventory, of the order of a single oxo-alcohol train, not an owner figure. The product is
C-402's distillate cooled to 313 K: 99.98 wt% 2-ethylhexanol as the ASSUMED splits give it
(SRC-1 says "high purity" without a figure).

## D-003 Feeds (2026-11-19)

Propylene from the library's propylene-pdh-1, taken at chemical grade with 0.5 mol% propane as
acrylic-acid-1 takes it (SRC-5); pumped liquid at 5.2 MPa(a). Synthesis gas H2/CO about 1:1
(SRC-1, SRC-2), 2 % hydrogen-rich so that the hydrogen the propane formation takes does not
accumulate CO in the loop, with 1 mol% inerts (nitrogen standing for methane, CO2 and argon),
ASSUMED; no library process makes this grade (acetylene-1's synthesis gas is about 2:1 H2/CO),
so it is an LCI gap (D-010). Hydrogen 99.9 mol% from hydrogen-1 at its delivery pressure. Caustic
soda 50 wt% from chlor-alkali-1 (SRC-1 doses 20 wt%; the dilution in the recycled aqueous phase
makes the difference immaterial). Demineralised water replaces the water the crude takes out of
the catalyst phase. The feeds' flows are solved by core's design specifications (D-004 to
D-006).

## D-004 Hydroformylation, the oxo loop and the n/iso split (2026-11-19)

R-101 runs at 5 MPa(a) and 393 K (SRC-1: 50 bar, 115-125 C). It is a conversion reactor: per
pass 90.0 % of the inlet propylene goes to aldehydes, ASSUMED (no open source read gives the
per-pass conversion), split 94.0 : 5.0 between n- and isobutanal as in SRC-1's crude; 0.5 % of
the propylene is hydrogenated to propane, ASSUMED. A second conversion step of the same vessel
(R102) forms the heavies, 1.0 wt% of the crude as SRC-1 has it, as the Tishchenko ester of
n-butanal (butyl butyrate standing for the aldols, trimers and esters; process/materials.yaml).

The aqueous catalyst phase stays in R-101/V-101 (L-3); its water losses with the crude are
replaced (S4). The crude is separated uncooled (SRC-2) and its dissolved propylene and propane
are stripped by the fresh synthesis gas in C-101 (SRC-2) and returned. V-101 runs at 4950
kPa(a), below R-101 (5000); the crude pump P-101 lifts its liquid to C-101's head (5050 kPa(a),
the bottom at 5080, the synthesis gas fed at 5100), from where the strip gas flows on to
R-101. V-101 and C-101 have no duty: their outlets take the temperature that closes their
energy balance, 391 and 373 K (the aldehydes and water they evaporate into the gas, D-009). All
pressures ASSUMED. The splits are ASSUMED:

| step | split | why |
|---|---|---|
| V101 | to the gas: 20 % of the propylene and propane, 97-99 % of CO, hydrogen and inerts, 2-2.5 % of the aldehydes and water | SRC-2: much propylene stays dissolved in the uncooled crude |
| C101 | to the strip gas: 99.5 % of the propylene and propane, all CO, hydrogen and inerts, 1-1.5 % of the aldehydes and water | SRC-2's stripping column |
| X101 | 5 % of the cycle gas purged to the fuel gas | holds the inerts and propane (about 29 and 16 wt% of the cycle gas) |
| C102 | vent: the dissolved gases; overhead: 96.2 % of the isobutanal, 0.005 % of the n-butanal; decanter: all water | SRC-1: overhead 99.9 wt% isobutanal, bottoms 0.2 wt% isobutanal (both reproduced) |

Two design specifications hold the oxo section: the synthesis gas for 1.5 mol CO per mol
propylene in R-101's feed (ASSUMED, an excess of CO over the propylene converted) and the water
make-up for 1.0 wt% water in the stripped crude (ASSUMED). The rate specification sets the
propylene feed for the product. With these, 98.0 % of the propylene fed ends in the aldehydes;
the rest leaves with the purge and C-102's vent (propane formed and fed, propylene dissolved).

C-102 runs at 50-80 kPa(a) with 100 theoretical plates (SRC-1). The relative volatility of
isobutanal to n-butanal at 338 K is 1.43 (thermo's vapour pressures, SRC-6); Underwood's
minimum reflux for the propagated feed (5.1 mol% isobutanal of the aldehydes) and SRC-1's
overhead is 45.5; 100 plates are 2.7 times Fenske's minimum (about 37), so a reflux of
1.1 times the minimum, 50, is taken (ASSUMED; the 1.1 holds only at the head's volatility, over the
column's span it is 1.03, D-013; Gilliland's correlation puts such a column near
the minimum). Only the organic phase of the overhead is refluxed: the water is condensed once
and decanted (S16). The reboiler this gives, 5.2 MW, is covered by R-101's heat (D-009). The
column runs under vacuum: a liquid-ring pump (P-102) takes the vent to 150 kPa(a).

Amendment (2026-12-12, #1764): the column's pressure follows its temperatures. SRC-1's "50 to
80 kPa" cannot be the head's absolute pressure at its 60-70 C head: isobutanal boils at 60-70 C
at about 89-123 kPa (thermo's vapour pressures, SRC-6; the check of n-butyraldehyde-1 D-005).
The temperatures are taken as the governing fact, as n-butyraldehyde-1 does: **head 100 kPa(a)
(338 K), bottom 170 kPa(a)** (0.7 kPa per theoretical plate, ASSUMED); the bottoms stay at
368 K, SRC-1's 90-100 C, within 2 K of n-butanal's bubble point there (366 K in
n-butyraldehyde-1's DWSIM). The column needs no vacuum: the liquid-ring vacuum pump P-102
becomes a small vent compressor K-102 (100 to 150 kPa(a), 0.4 kW instead of 17.1 kW, D-009).
The relative volatility at the unchanged 338 K head, the reflux and the duties stay as they
were. The per-pass conversion, the stripping and the 5 % purge stay ASSUMED: no open source
was found that gives them for the Ruhrchemie/Rhone-Poulenc loop (Wiebus and Cornils, Chem.
Ing. Tech. 66 (1994) 916, and Cornils and Kuntz's reviews have no open copy; SRC-7). A
propylene KPI per kg of butanals is not bound here: this plant exports no n-butanal, and the
same oxo basis is bound to US 7 935 850 B2's balance in n-butyraldehyde-1 (its D-009, an
`explained` deviation: 0.591 kg/kg against 0.642-0.683, which the purge does not close).

Amendment (2026-12-16, D-013): the reflux of 50 above is questioned, first on the plant's own data. By thermo's vapour pressures the volatility falls from 1.43 at the head to 1.376 at the bottom, and Underwood's minimum is 48.4 at the column's mean volatility and 52.0 at the bottom volatility, so 50 is 1.03 times the minimum, not 1.1, and below it at the bottom. DWSIM's shortcut column (NRTL, the package of D-011, from n-butyraldehyde-1's run, for a dried, degassed feed) corroborates it with a minimum reflux of 63.6. The 5.2 MW reboiler and 5.3 MW condenser of D-009 are not achievable at 50; the design value stays in the flowsheet until the question is settled (ADR 0113).

## D-005 Aldol condensation (2026-11-19)

As SRC-1: the n-butanal (C-102's bottoms) is mixed by a mixing pump with the recycled aqueous
caustic and the make-up, reacts in a mixing section at 413 K and 500 kPa(a) for about 3 min,
is cooled to 333 K and decanted. The aqueous phase holds 1.5 wt% NaOH (SRC-1: 1-2 wt%), a
design specification on the caustic make-up; 90 % of it returns, 10 % is purged (X201,
ASSUMED). The make-up this gives, 1.7 kg of NaOH per tonne of n-butanal, is near SRC-1's
example (10 parts of 20 % NaOH per 1000 parts, 2 kg per tonne), a check that the purge
carries the reaction water at the source's strength.

R201 converts 97.9 % of the n-butanal to 2-ethylhexenal and 0.4 % to heavies, ASSUMED so that
the plant's yield on the n-butanal fed to the aldolisation is SRC-1's 97.74 % of theory (the
model gives 97.73 %). The organic phase then holds 95.0 wt% 2-ethylhexenal (SRC-1: above 93 %),
1.9 % n-butanal, 1.7 % heavies, 1.3 % water (V201: 99 % of the water, all the NaOH, 1 % of the
n-butanal and 0.05 % of the 2-ethylhexenal to the aqueous phase, ASSUMED). The isobutanal left
in the n-butanal (0.2 wt%) is not condensed in the model (its cross-aldol is not modelled, L-4)
and is hydrogenated to isobutanol.

## D-006 Hydrogenation (2026-11-19)

As SRC-1, in two stages. The organic phase is vaporised into the hydrogen cycle gas (E-301) and
hydrogenated in the gas phase over copper at 423-433 K and 400 kPa(a) (R-301, inside SRC-1's
140-160 C and 0.05-0.5 MPa). A design specification holds 90 mol% hydrogen in its vapour feed
(ASSUMED): 2-ethylhexenal is then at 7.3 mol%, 29 kPa, below its vapour pressure at 423 K
(about 50 kPa, SRC-6), so the feed stays a vapour. The product is condensed (E-302), the gas
recycled by K-301 with 1 % purged (ASSUMED). The liquid is pumped to 2.3 MPa(a), takes the fresh
hydrogen and is finished over nickel in a trickle bed at 393-395 K (R-302, inside 120-140 C and
2-2.5 MPa); the excess hydrogen is let down into the first stage (V-302), so that all the fresh
hydrogen enters at the high-pressure stage. Each stage converts 99 % of the aldehydes entering
it (SRC-1: above 99 % and virtually quantitative, ASSUMED values); 2-ethylhexanal, the
intermediate, is not a component (L-4). Fresh hydrogen: 0.034 kg/kg, 1.05 times the
stoichiometric need of the aldehydes hydrogenated.

## D-007 Distillation and the by-products (2026-11-19)

Three columns as SRC-1: C-401 takes the water (decanted to the effluent) and the light ends
(n- and isobutanol, 0.05 % of the 2-ethylhexanol) overhead; C-402 takes the pure product
overhead at 20 kPa(a) (97 % of its 2-ethylhexanol per pass, the heavies 0.2 %); C-403 returns
the after-run (96 % of the 2-ethylhexanol, 5 % of the heavies) to C-402 and leaves the heavies
with 7 wt% 2-ethylhexanol. All splits ASSUMED. Butyl butyrate stands for the heavies: its own
boiling point (438 K) is below 2-ethylhexanol's, but its splits follow the heavies it stands
for, not its own volatility (L-4); so does C-403's bottoms temperature, 453 K (ASSUMED), above
butyl butyrate's own bubble point at 30 kPa(a) (397 K, SRC-6): the heavies cooled from 453 K
in Q16 are the real heavies, about 9 kW more than the pseudo-component from its bubble point.
C-401 refluxes its light ends; its water is condensed once and decanted. C-401 to C-403 run
under vacuum on liquid-ring pumps (P-401). The light ends (0.023 kg/kg) and the heavies
(0.018 kg/kg) go to the site's liquid fuel, the isobutanal (0.059 kg/kg, 99.9 wt%) is a
co-product.

## D-008 Hazards (2026-11-19)

Screening statements for the next stage, not a HAZOP:
- **Carbon monoxide** (toxic, flammable) at 5 MPa in R-101, V-101, C-101 and K-101, and in the
  off-gas: CO detection, closed vents to the fuel gas, no confined spaces without monitoring.
- **Hydrogen and propylene** (extremely flammable, wide limits): the oxo loop at 5 MPa and the
  hydrogenation at 0.4 and 2.3 MPa; hazardous-area classification, relief to a flare.
- **Reaction heat**: hydroformylation releases about 149 kJ/mol; of R-101's 8.7 MW, 5.2 MW go
  to C-102's reboiler through the cooling register and 3.5 MW to the trim cooler on cooling
  water. A loss of the column's duty is a loss of most of the reactor's cooling: the trim
  cooler must take R-101's whole heat then (its sizing is a next-stage item). The gas-phase
  hydrogenation releases 171.5 kJ/mol of 2-ethylhexenal in a cooled multitubular bed (4.9 MW of
  LP steam): a loss of the shell's water or of hydrogen dilution gives a hot spot; temperature
  trips on the bed. The aldol step is mildly exothermic (68.7 kJ/mol) and self-heating; its
  feed must not be preheated above SRC-1's 150 C.
- **Caustic soda** 50 wt% (corrosive) and the alkaline aldol purge.
- **2-Ethylhexenal and the butanals** are flammable liquids; the rhodium catalyst phase is kept
  in a closed loop (its losses are an open input, D-010).
No thermal screening by core applies: the reactors are continuous conversion steps without
kinetics (L-1).

## D-009 Heat and power: every energy flow (2026-11-19, revised 2026-11-20)

Every duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027) on one
basis: formation enthalpies at 298.15 K (liquid for the organics and water, ideal gas for the
light gases), constant liquid and ideal-gas heat capacities and heats of vaporization at
298.15 K (SRC-6), so the reactors' duties hold their heats of reaction. The light gases are
gaseous in every stream, the dissolved ones too (L-2); only the liquid propylene feed S1 holds
its propylene and propane as liquids, which take up their heat of vaporization in M101 (so
S5's 309 K is notional; R-101's heat, S5 - S7, does not depend on it). Core writes no duty
here: the reactors' streams change phase (a gas fed to a liquid product, L-2) and no property
package covers the liquids. The script also gives the outlet temperatures of the adiabatic
mixers, of V-101 and C-101 (no duty, D-004) and of the compressors, and checks that every
step's energy balance closes within 1 kW with its energy streams; only the compressors' drive
losses and the pumps' work leave as heat (the streams do not carry them).

| stream | duty, kW | what |
|---|---|---|
| Q1 + Q17 | 8662.6 + 34.9 | R-101's heat (reactions, the feed warmed to 393 K), all of it, to C-102's reboiler through its cooling register (SRC-2); until 2026-12-24 5170.8 + 34.9, the whole reboiler at reflux 50 (D-015) |
| Q18 | 0.0 | the rest of R-101's heat to its trim cooler on cooling water: none at C-102's design reflux (3491.8 until 2026-12-24, D-015) |
| Q19 | 1558.7 | the part of C-102's reboiler (10 256 kW) that R-101's heat does not cover, on MP steam (D-015) |
| Q3 | 1171.9 | LP steam 300 kPa(a) raised in R-301 to R-302's feed heater (313 to 395 K, less the stage's small reaction heat) |
| Q4 | 3734.6 | R-301's surplus LP steam, exported (0.249 kWh/kg) |
| Q5 | 10360.7 | C-102's condenser at reflux 100 (D-015; 5310.2 at reflux 50 until 2026-12-24): the organic overhead boiled up at R + 1, the decanted water condensed once, the overhead and vent cooled to 313 K |
| Q6, Q7 | 52.1, 2524.9 | R-201's surplus heat and the aldol product cooled to 333 K |
| Q8 | 3252.4 | E-301 on MP steam: the organic phase vaporised into the cycle gas |
| Q9 | 4449.0 | E-302: the first stage's product condensed to 313 K |
| Q10, Q11 | 909.6, 388.9 | C-401 reboiler (MP steam), condenser at reflux 3 (ASSUMED) of the light ends, the decanted water condensed once |
| Q12, Q13, Q14 | 2922.1, 3303.0, 1182.7 | C-402 reboiler, condenser at reflux 1 (ASSUMED), product cooler |
| Q15, Q16 | 98.3, 120.0 | C-403 reboiler and condenser at reflux 1 (ASSUMED), the heavies cooled from 453 K (D-007) |
| P1, P2, P3 | 20.1, 250.2, 150.0 | K-101, K-301 (isentropic 0.75, drive 0.95), the pumps (ASSUMED allowance) |
| P6 | 2.7 | the crude pump P-101, 4950 to 5100 kPa(a) (efficiency 0.60, ASSUMED; the crude's density as n-butanal's, SRC-6) |
| P4, P5 | 0.4, 45.0 | C-102's vent compressor K-102: the vent from its head (100 kPa(a), D-004 amendment) to 150 kPa(a) at isentropic efficiency 0.75; the liquid-ring vacuum pumps of C-401 to C-403, 15 kW per column for the air leaking in and the vapour it carries (ASSUMED). Until 2026-12-12 P4 was a vacuum pump from 50 kPa(a), 17.1 kW |

(C-102's reboiler and condenser, 10.3 MW each, rest on the Aspen RADFRAC design at reflux 100, D-015, which
replaced the reflux of 50 of D-004 that D-013 found to have no margin; E-302, E-401 and the columns' liquid
heat capacity are open or settled differently from the balance's, D-012.)

R-101's heat, 8.7 MW at 393 K, is below C-102's reboiler at its design reflux (10.3 MW, bottoms 366 K, D-015): the
reboiler takes all of it and 1.6 MW of MP steam (Q19), and R-101's trim cooler has no duty. (At the
reflux of 50 of D-004 the reboiler was 5.2 MW and the surplus went to cooling water.) Raising steam from it, as SRC-2 names,
would give steam below about 150 kPa(a) at a reactor of 393 K, of little use on a generic
site; it is an option of the next stage, and cooling water is the conservative choice for the
inventory. Steam levels: MP 1500 kPa(a) (471 K) for E-301 and the reboilers of C-401 to C-403
(bottoms up to 453 K); R-301's shell raises LP steam at 300 kPa(a) (407 K), which serves
R-302's feed heater (to 395 K, a 12 K approach); the rest is exported. Per kg of
2-ethylhexanol: 0.583 kWh of MP steam imported, 0.249 kWh of LP steam exported, 1.49 kWh to
cooling water and 0.031 kWh of electricity (0.032 before the D-004 amendment).

## D-010 LCI and allocation (2026-11-19)

Preliminary gate-to-gate inventory from the design case (lca/lca.yaml). Mass allocation between
2-ethylhexanol and isobutanal (94.46 : 5.54), the two products of one hydroformylation; the
exported LP steam carries no burden and no credit (conservative, as phthalic-anhydride-1). In
the Atlas build: propylene to propylene-pdh-1, hydrogen to hydrogen-1, caustic soda to
chlor-alkali-1, the make-up water as deionised water, the MP steam as heat; electricity,
cooling water and the effluent through the shared proxies. Gaps: the synthesis gas (no library
producer of the 1:1 grade), the off-gas, the light ends and the heavies to the site's fuel.
(Amended 2026-12-12, below: energy allocation with the off-gas as a co-product, the synthesis
gas to an estimate proxy, rhodium as a consumable.)

Consumer (2026-12-10): neopentyl-glycol-1 is the first library process that takes the isobutanal
co-product; its isobutyraldehyde feed links to this dataset's product:IBAL, kg for kg. Nothing
in this design changes with it.

Open inputs (not inventoried, not cut off): the rhodium lost from the catalyst phase (R-101
holds about 40 kg) and the TPPTS make-up, and the copper and nickel catalysts' replacement. No
open source read here gives their rates; a precious-metal catalyst is never cut off.

Amendment (2026-12-12, #1764 and the oxo-chain gaps):

- **Rhodium** is counted as a consumable, as n-butyraldehyde-1 (its D-009) counts it: the upper
  bound "less than 1 ppb of rhodium lost over a catalyst charge's life" (Wikipedia,
  Hydroformylation; a secondary source, citing Baerns et al., Technische Chemie, 2006, which
  was not read; an open-access paper, Bibouche et al., RSC Advances 8 (2018) 23332, says only
  that the process's Rh leaching is "in the ppb range", also secondary), with its basis ASSUMED
  as kg of rhodium per kg of aldehyde made: 1e-9 x (17217.5 + 879.8) kg/h (S17 and S15) x
  8000 h = 0.1448 kg/a, linked to the shared rhodium entry. No primary open source with a loss
  per kg of aldehyde was found (patents of the process give the rhodium concentration and the
  recovery, not the loss). The rhodium recovered from a spent charge is not credited.
- **TPPTS** make-up: an unsourced catalyst cut-off (lca/lca.yaml `cutoff:`), as in
  n-butyraldehyde-1. The copper and nickel catalysts stay open inputs.
- **Synthesis gas** is linked to the shared estimate proxy synthesis-gas-h2-co-1-1 (library
  ADR 0039; lci/mappings.yaml): 0.267 kg methane and 0.733 kg CO2 per kg by CH4 + CO2 ->
  2 CO + 2 H2, the CO2 carbon-capture-1's conditioned by-product CO2 of an ammonia plant.
  **What the proxy counts** (amended later on 2026-12-12, see the next amendment): the reactants
  and the reforming heat, 4.1185 MJ per kg of gas at the standard reaction enthalpy (+247.32
  kJ/mol), as fired heat from natural gas (`heat-natural-gas-furnace`, the background's
  industrial furnace with its own efficiency and combustion CO2). At this plant's 0.530 kg/kg
  (0.493 kg/kg after allocation) that is 2.03 MJ of heat, at least 0.041 kg of methane fired and
  0.11 kg of fossil CO2 per kg of 2-ethylhexanol. **Not counted**: furnace losses beyond the
  background's, unrecovered sensible heat, the gas plant's compression, CO2 removal and recycle.
  The link stays an estimate marked as one (TeR 4) and a lower bound; the gas's 1 mol%
  inerts are counted as synthesis gas (ASSUMED). A library producer of the 1:1 grade
  (`synthesis-gas/h2-co-1-1`) would take precedence; acetylene-1's H2-rich gas is another grade
  and is refused.
- **Off-gas** (S49: the oxo purge, C-102's vent and the hydrogenation purge, LHV 25.4 MJ/kg) goes
  to the site's fuel gas header: an exported fuel, so a co-product (registry `oxo-off-gas`),
  allocated by energy in the cut-off build and credited only in the substitution variant
  (docs/system-model.md section 2). Nothing in the plant burns it (the plant has no fired
  heater: its heat is R-101's, R-301's and the site's MP steam), so "burnt on site replacing
  fuel" does not apply. The allocation becomes energy (LHV, from SRC-6's formation enthalpies)
  between 2-ethylhexanol (37.56 MJ/kg), isobutanal (31.81 MJ/kg) and the off-gas: 0.9294,
  0.0462 and 0.0244 (mass was 0.9446 and 0.0554 between the two products). The exported LP
  steam keeps its zero share (no heating value; the conservative bound). The light ends and
  heavies to the site's liquid fuel stay gaps: they are liquids whose fate (sale as crude
  butanol, or fuel) is a next-stage decision.

Amendment (2026-12-12, open points of the oxo chain):

- **Reforming heat counted.** The shared syngas proxy now takes 4.1185 MJ of fired natural-gas
  heat per kg of gas (`use: heat-natural-gas-furnace`), allowed by ADR 0039 for its `basis:
  non-mass` proxy. The furnace efficiency and the combustion CO2 come from the background
  activity (ASSUMED to hold for a reformer furnace). An own stated efficiency would need a
  proxy with an elementary CO2 output, which the schema has not got (an ADR), or a library
  fired-heater utility. The heat is a background input, so the Atlas-foreground reference
  impact does not change; a background-linked install counts it (n-butyraldehyde-1 D-009 gives
  the same reasoning).
- **Purge and per-pass conversion: searched again, not found.** The 90 % per-pass conversion,
  0.5 % to propane and 5 % purge of D-004 stay ASSUMED. Read 2026-12-12 (Google Patents), facts
  only:
  - US 4 593 126 A and US 4 801 754 A (Ruhrchemie, aqueous process) give throughput and
    space-time yield at a constant propylene partial pressure, with no conversion fraction and
    no vent.
  - US 4 593 127 A (Union Carbide, homogeneous low-pressure process) gives simulated vent
    compositions and overall propylene efficiencies of 85 to 96 %, with no purge fraction and
    no per-pass conversion.

  Open reviews of aqueous biphasic hydroformylation found by search are qualitative. This
  plant's 98.0 % of the propylene to aldehydes lies above that range; the review item of D-004
  stands.
- **Rhodium: searched again, not found.** No open patent or paper read gives a rhodium loss per
  kg of aldehyde for the aqueous process:
  - US 4 593 126 A and US 4 801 754 A give only the rhodium in the catalyst solution.
  - US 6 863 872 B2 (Celanese) concerns a homogeneous crude.

  SRC-8 and SRC-9 stay the secondary sources of the upper bound.

## D-011 The DWSIM cross-check model (2026-12-16)

`process/simulation.yaml` is a cross-check of the balance of D-009 (core ADR 0110 and 0113), run by
`cheme process simulate`: DWSIM 9.0.5 simulates the units it can and its results are compared with
the flowsheet's. It fills no plant value and changes no design value (the existing streams are
given, assumed or calculated by propagate and are never overwritten), so the flowsheet stays as
D-004 to D-009 have it. The run converged (`process/simulation-run.json`); the plant's energy
closure is 2e-4 kW.

**Read every DWSIM number below with its surrogates: DWSIM holds no 2-ethylhexanol.** The duties
in `process/simulation-run.json` (a generated file that names the components EH, EPA and BUBU and
never says what they stand for) are DWSIM's **1-octanol** for EH, **octanal** for EPA (2-ethylhexenal)
and **n-hexyl acetate** for BUBU. "DWSIM's duty for E-401" means a duty of 1-octanol.

Where the file sits: core ADR 0110 wants a cross-check in `process/simulation.<label>.yaml` with a
`cheme/simulation-crosscheck/v1` record made by `cheme process crosscheck`. Core 1.17.0 has no
`crosscheck` subcommand, so the plant's own slot (`process/simulation.yaml` and
`process/simulation-run.json`) was used instead, and `--fill` was never run (only `--check`).

- **Property package.** The Carlson selection (the facts are in `method_selection.facts`): polar
  (aldehydes, alcohols, water), no electrolyte in the simulated part, about 5 bar(a) at most (M301's
  liquid feed S25), one pseudo-component (BUBU, which stands for the heavies, 1.5 mol% of S44; the fact `has_pseudocomponents` was `false`, inherited
  from n-butyraldehyde-1, and is `true` since the review of 2026-12-16; the sister entry has the same
  error and is not edited here), no sourced binary parameters, no liquid-liquid split in
  the simulated part (the crude holds 1.2 wt% water in 2-ethylhexanol; the plant's decanters are in
  the excluded part), no vapour association. That recommends the UNIFAC family, which the DWSIM route
  does not run; NRTL with DWSIM's own parameters (Raoult's law for a pair it holds none for) is the
  closest package it runs and the one n-butyraldehyde-1 (accepted by the owner on 2026-12-12) and
  oxo-butanols-1 record for the same chemistry. UNIQUAC is not run either. It is recorded as
  `method_selection.substitution`, proposed by the agent and not reviewed. The binaries the model
  would rely on are water/2-ethylhexanol, water/2-ethylhexenal and the pairs of the aldehyde with the
  alcohols; no parameter for any of them is recorded or sourced here, and which pairs DWSIM's NRTL set
  covers was not checked, so `interaction_parameters_available` is false. The duties rest on the pure
  components' enthalpy and vapour-pressure correlations of DWSIM's compound database, not on activity
  coefficients: that is why the substitution is tolerable here and would not be for a separation.
- **Surrogates.** DWSIM has no 2-ethylhexanol, 2-ethyl-2-hexenal or butyl butyrate. 1-Octanol stands
  in for 2-ethylhexanol (its isomer, same molar mass, boiling point 468 K against 459 K), octanal for
  2-ethylhexenal (molar mass 128.2 against 126.2: the hydrogen fraction of S26 and S27 reads 0.9011
  against the specified 0.90 for that reason alone) and n-hexyl acetate for butyl butyrate (its
  isomer, as in n-butyraldehyde-1; octanal's normal boiling point is 447.15 K, chemicals 1.5.2 CAS
  124-13-0, against 448.15 K). Their heat capacities and heats of vaporization are the surrogates',
  not the compounds'. The substitution is a reasonable property proxy, not a defect of the
  cross-check: measured liquid heat capacities of the isomers differ by 7 % (D-012), and the
  classification of the differences as property data stands. It must be stated wherever a DWSIM
  duty is quoted, and it is: D-012's table, E-302 and E-401 in the equipment list, the design basis.
- **Simulated** (the propagated streams are the feeds): M301, E301 (Q8), E302 (Q9), K301 (P2), M302, M402 and
  E401 (Q14). The specs repeat the design's temperatures, pressure drops and efficiencies, each with its
  source.
- **Excluded, with the reason.** The oxo reactor section (M101, R101, R102, V101, X101, C101): an
  aqueous rhodium catalyst phase with dissolved synthesis gas at 5 MPa, outside any activity-coefficient
  package (L-2). K-101 and P-101 have their own reason: K-101's inlet S10 is a dry gas (C3H6, C3H8,
  CO, H2, N2) and P-101 pumps a crude, so the aqueous catalyst phase does not apply to them; their
  streams are at 4950 to 5100 kPa(a), ten times the declared `pressure_value: 5 bar(a)`, where NRTL
  with CO and H2 (no Henry constants, no equation of state for the gas) is out of range. K-101's power
  P1 = 20.1 kW is a sized ASSUMED value exactly like K-301's 250 kW, which the model checks (+0.2 %);
  K-101 is therefore a critical unit whose power is **not cross-checked** (D-012). C-102: a step with four outlets (vent, isobutanal, decanted water, n-butanal) where the
  route's shortcut column takes two, with a decanter on the overhead (no liquid-liquid split on this
  route); splitting the step would change the flowsheet, which a cross-check does not do, so the column's
  minimum reflux is checked on the plant's own volatilities, with n-butyraldehyde-1's DWSIM run of
  the same column as corroboration (D-013). The aldol section (M201,
  R201, E201, V201, X201): the caustic is an electrolyte, which the route refuses, and V-201 is a
  decanter. R-301 and R-302: R-301 has two energy streams (Q3 to R-302 and the exported LP steam Q4) and
  R-302 takes Q3, and the route refuses a second energy stream; V-301, V-302 and X-301 are splits specified
  by the design, so repeating them checks nothing. C-401 (three outlets and a decanter), C-402 (a second
  energy stream, the vacuum pump P5, beside the reboiler), C-403 and the collectors M501 and M502. C-403
  can run but gives nonsense: butyl butyrate (normal boiling point 438.1 K, chemicals 1.5.2; its surrogate
  445 K) boils below 2-ethylhexanol (459.35 K) while the design's heavies cut is a bottoms product (L-4),
  so the designated heavy key is lighter than the light key whichever molecule is used; with the
  surrogate as the heavy key a trial (not kept) returned a minimum reflux of -1.6 and minus eight
  minimum stages (recorded in D-012, because C-403 is a critical unit, Q15 and Q16). A model that runs
  and is wrong is excluded.
- **A first run with Peng-Robinson was not kept.** It entered 2-ethylhexanol and 2-ethylhexenal as DWSIM
  user-defined compounds from thermo 0.6.1's constants (core ADR 0106; the route allows user-defined
  compounds only with a cubic equation of state). Its E-401 duty was 2454 kW against the balance's 1183
  kW: the discarded run gave the HIGHER E-401 duty, so discarding it was not the convenient choice
  (it would have sized E-401 above the balance). **The cause is not the vapour pressure.** The
  record first said the excess "was mostly a condensation" of the C-402 distillate (409 K at 20 kPa(a)),
  which the cubic equation's vapour pressure of 2-ethylhexanol put in the two-phase region; but cooling
  the distillate from 405 K as a subcooled liquid still cost 2420 kW, so that condensation explains
  34 kW, 2.7 % of the 1271 kW excess, and 97 % is unexplained by it. The cause is almost certainly
  the cubic equation's **liquid enthalpy** of a user-defined compound (an ideal-gas heat capacity
  polynomial, here an estimate, plus the equation's departure function, with no volume translation and
  no fit to the liquid's measured heat capacity); a cubic equation of state is the wrong model for
  polar liquid alcohols' liquid-phase enthalpy. This was inferred from the arithmetic above, not isolated
  by a further run: correcting the vapour pressure alone would give about 2420 kW again. Was ADR 0106
  section 4's first route considered, a user-defined compound taking `molar_mass`, `critical`,
  `normal_boiling_point`, `ideal_gas` and `vapour_pressure` from `materials.yaml` with their sources
  before thermo's fallback? materials.yaml records none of them for 2-ethylhexanol (no
  `vapour_pressure`, no `ideal_gas`), the plant had thermo's Wagner-McGarry vapour pressure in hand
  (D-012 item 3 quotes it) and **did not try sourced constants**; it went to surrogates instead. The
  discard still stands: sourced constants would fix the vapour pressure and the ideal-gas polynomial,
  not the cubic equation's liquid-phase departure, which is where the excess lies; and an activity
  model with measured liquid heat capacities is the better route, which is what the
  settlement in D-012 needs. That is a judgement, not a run: the sourced-constant route stays an option
  for a later cross-check. For the record the PR run's E-302 duty was 3945 kW.

## D-012 What the cross-check found: differences and open questions (2026-12-16, ADR 0113)

DWSIM against `scripts/balance.py` (the flowsheet's values), `cheme process simulate --check`. Listing
threshold (the route's defaults; ADR 0110 lists 5 % and 5 K in a record): 1 K in a temperature, 1 % in a
pressure, 0.001 in a mole fraction, 0.5 % in a flow, **and 1 % relative in a duty** (hard-coded in core's
`simulation/run.py`; the only threshold that governs the two open property-data differences below); a value
below it is not listed. Source of each difference as ADR 0113 sorts them; a unit is critical when its
equipment is sized or costed from the value (the equipment list gives E-301, E-302, E-401, K-301, K-101 and
the columns C-102, C-401 to C-403 their duty or power).

**Every DWSIM figure below is a figure of the SURROGATE in the second column of the table, not of the
compound the row names: DWSIM holds no 2-ethylhexanol (D-011).**

| value | balance | DWSIM (computed with) | difference | source | critical |
|---|---|---|---|---|---|
| Q8, E-301 vaporiser | 3252.4 kW | 3259.2 kW (octanal for 2-ethylhexenal) | +0.2 % | below the threshold | - |
| P2, K-301 compressor | 250.2 kW | 250.6 kW (the cycle gas) | +0.2 % | below the threshold | - |
| Q9, E-302 condenser | 4449.0 kW | 4151.5 kW (**1-octanol** for 2-ethylhexanol, octanal, n-hexyl acetate) | -297 kW, -6.7 % | property data | yes |
| Q14, E-401 product cooler | 1182.7 kW | 985.6 kW (**1-octanol** for 2-ethylhexanol) | -197 kW, -16.7 % | property data | yes |
| S26 temperature (M301) | 341.2 K | 331.9 K | -9.4 K | model choice | no (but see item 2) |
| S44 temperature (M402) | 439.6 K | 427.7 K | -11.9 K | error of state, item 3 | no |
| S36, S44, S46 pressures | 2300, 40, 300 kPa(a) | 2400, 30, 20 kPa(a) | | convention | no |
| S26, S27 x(H2) | 0.900 | 0.9011 | +0.0011 | convention | no |
| C-403 minimum reflux, minimum stages | not in the balance | -1.6, -8 (n-hexyl acetate as the heavy key; trial, not kept) | impossible values | model choice (model refused) | yes (Q15, Q16 sized) |
| P1, K-101 compressor | 20.1 kW | not simulated (5 MPa, outside NRTL) | not cross-checked | - | yes |

1. **Q14 and Q9 (property data; E-401 and E-302 are critical): settled against thermo's evaluated heat
   capacity of 2-ethylhexanol; E-401 is sized for 1.24 MW and E-302 for 4.52 MW.** The cause is **DWSIM's
   liquid-heat-capacity correlation for 1-octanol, the surrogate, against thermo's measured fit for
   2-ethylhexanol** (the earlier record attributed the 321 kJ/(kmol K) to 2-ethylhexanol in DWSIM, which
   holds none: that was wrong). The balance cools liquid 2-ethylhexanol at a constant 385 kJ/(kmol K)
   (D-009, thermo's Zabransky fit at 350 K).
   **Basis of every figure below (one set, carried through all files):** thermo 0.6.1 with chemicals
   1.5.2 (core's environment, SRC-6); `Chemical(...).HeatCapacityLiquid` integrated by quadrature over
   313.15 to 409.15 K (96 K, the S45 to S46 cooling) at 115.21 kmol/h (the flow that gives the balance's
   Q14 = 1182.7 kW at 385); the earlier record's 1243 kW and 405 kJ/(kmol K) are withdrawn, as they
   could not be reproduced from any range or flow (the review and a recomputation give the figures here).
   Decomposition of the E-401 gap by hand integration:

   | heat capacity used | mean, kJ/(kmol K) | duty, kW |
   |---|---|---|
   | 2-ethylhexanol, thermo ZABRANSKY_SPLINE_C (CAS 104-76-7), extrapolated above 353.1 K | 402.5 | 1236.6 |
   | 1-octanol, thermo ZABRANSKY_SPLINE_C (CAS 111-87-5), within its range to 550.6 K | 375.3 | 1153.1 |
   | the balance's constant (Cp at 350 K) | 385 | 1182.8 (flowsheet Q14 1182.7) |
   | DWSIM, 1-octanol, effective over the range | 321 | 985.6 |

   Against the measured 2-ethylhexanol, DWSIM is 251 kW low: **83.5 kW is the surrogate** (1-octanol's
   measured fit is 7 % below 2-ethylhexanol's, the isomers of one molar mass) and **167.5 kW is DWSIM's
   own correlation** for 1-octanol (it sits 15 % below even thermo's measured 1-octanol, and at the value of
   thermo's estimation correlation, Rowlinson-Poling, 988 kW for 2-ethylhexanol). The balance's constant
   is itself 53.8 kW below the measured 2-ethylhexanol, which leaves the 197 kW the table shows.
   **What the balance's 385 misses:** it is the heat capacity at 350 K, but the heat capacity rises with
   temperature (334.7 at 313 K, 389.6 at 353.1 K), so the mean over a cooling from 409 K is higher.
   **The fit's range:** both Zabransky forms of thermo for 2-ethylhexanol are valid from 153.3 to
   353.1 K only (the previous record said the range was not checked). Over 313.15 to 353.1 K the mean is
   361.3 kJ/(kmol K) with either form; above 353.1 K thermo extrapolates, and the extrapolations bracket
   the duty: the spline (linear above its end) 1236.6 kW, the quasi-polynomial form 1209.0 kW,
   1-octanol's valid fit scaled to 2-ethylhexanol at 350 K (ratio 1.0505) 1211.3 kW, and a floor of the
   constant 353.1 K value (a heat capacity that stops rising, which the data's trend does not support)
   1160.7 kW. **The measured fit therefore settles the difference against both DWSIM (its effective
   mean, 321, is below the measured fit's lowest value in the range, 334.7 at 313 K) and the balance's constant** (385 sits below
   three of the four brackets); the best estimate is about 1.21 MW and the extrapolated spline's 1.24 MW is the
   largest.
   **Decision (ADR 0113, a property-data difference is settled with published data): E-401 is sized for
   the largest data-based duty, 1237 kW ("1.24 MW", 4.6 % above the balance's 1.18 MW)**; 1.18 MW is not
   accepted, because it lies below three of the four data-based figures and above only the floor. A
   measured heat capacity of 2-ethylhexanol above 353 K (none read here) would fix the extrapolation; with
   the best estimate the duty would be 1.21 MW (2.4 % above 1.18). The flowsheet keeps the balance's
   values (ADR 0110: a cross-check fills no plant value), and so the 1.24 MW is an equipment sizing and not
   a flowsheet value.
   **E-302 (4.52 MW): the same liquid heat capacity is not the cause.** The earlier record said E-302's
   297 kW "has the same cause for the most part"; that is withdrawn. In the balance's 298 K enthalpy basis
   (D-009) the condensate is the vapour cooled with the ideal-gas heat capacity to 298 K, condensed at
   298 K and the liquid warmed 15 K, so the liquid heat capacity acts on 2-ethylhexanol over 298.15 to
   313.15 K only: replacing 385 by 321 or 402.5 moves Q9 by +30 or -8 kW (4479 or 4441 kW against 4449).
   The data-based check of the 2-ethylhexanol term of S28 (114.24 kmol/h, 433.15 K vapour to 313.15 K
   liquid; ideal gas, one component, a hand estimate) is: heat of vaporization at 298 K 68.51 kJ/mol (CRC, as
   Gharagheizi's 68.50), ideal-gas heat capacity mean over 298.15 to 433.15 K 237.7 (Joback) or 243.5
   (Lastovka-Shaw) kJ/(kmol K) (estimates, no measured value exists), liquid heat capacity 325.7 over
   298.15 to 313.15 K (Zabransky, in range). The term is 95.7 to 96.5 MJ/kmol against the balance's 94.4, so
   Q9 is **+43 to +68 kW (+1 to 1.5 %) above the balance: 4.49 to 4.52 MW; E-302 is sized for 4.52 MW**.
   The 297 kW gap to DWSIM is not the surrogate either: by the same hand estimate with thermo's data for
   1-octanol (72.3 kJ/mol DIPPR, 235.9 TRCIG, 315.9 Zabransky) the surrogate's term would be 99.4 MJ/kmol,
   160 kW ABOVE the balance's, so DWSIM's own correlations for 1-octanol (heat of vaporization and
   ideal-gas heat capacity) give a lower condensation enthalpy than thermo's data for the same molecule.
   The split inside DWSIM was not isolated (it would need a run with DWSIM's per-property output), and
   water and the lighter organics of S28 were not re-evaluated. The classification stays **property data**
   (DWSIM's compound database against thermo's evaluated data), now with E-302's cause named as
   DWSIM's 1-octanol enthalpy of condensation, not the liquid heat capacity.
   The heat of vaporization at 298 K the balance uses (67.5 kJ/mol, CRC, as packaged) is within 1.5 % of
   thermo's data-based 68.5 (its estimation methods give 48 to 58).
   **The heat capacity behind C-401 to C-403 (and C-402) is open in the same way, not settled here:** in
   the balance the condensers' latent heat is the vapour less the liquid enthalpy at the head
   temperature (so it carries the constant 385 against the ideal-gas mean) and the reboilers take the
   liquid enthalpies of S44, S45 and S47 on it. DWSIM could not simulate these columns (D-011); the
   settled range (+2 to +5 % on the heat capacity above) says how far the liquid-enthalpy part moves, and
   the latent term needs the balance's heat capacities made temperature-dependent (a change of
   `scripts/balance.py` and the flowsheet, outside a cross-check). The equipment list marks C-401, C-402
   and C-403 OPEN for that reason.
2. **S26 temperature (model choice; not critical).** The balance mixes M301 as liquid organics and
   gaseous hydrogen with no phase equilibrium. DWSIM evaporates water and 2-ethylhexenal into the
   hydrogen, and the mix leaves 1.3 K below the coolest inlet (333.1 K) and 9.4 K below the balance's.
   **The cross-check confirms E-301's duty (+0.2 %), not its area**: the equipment list quotes "341 to 423 K"
   as E-301's terminal temperatures, and an inlet temperature is an LMTD and area input even when the
   duty agrees, so S26's 9.4 K is a difference E-301's surface depends on, and an area-relevant item for
   the next stage; no value changes here (M301 itself is a mixing point). The balance stays.
3. **S44, S45 and S43 (an error of state of the published balance; not critical for a duty; OPEN).** The
   three streams are listed as liquids above their own bubble points by thermo's vapour pressures
   (Wagner-McGarry for 2-ethylhexanol, thermo 0.6.1; the mixtures by Raoult's law with butyl butyrate; a
   cross-check of the flowsheet by thermo, not by DWSIM, except for S44):

   | stream | listed | thermo's bubble point | listed above it by |
   |---|---|---|---|
   | S44, C-402's feed | 439.57 K, 40 kPa(a), liquid | 427.3 K (pure 2-ethylhexanol; 426.9 K as mixed) | 12.6 K |
   | S43, C-403's after-run | 420.15 K, 30 kPa(a), liquid; source "bubble point at 30 kPa(a)" | 419.05 K (pure; 418.3 K as mixed) | 1.1 to 1.8 K |
   | S45, C-402's distillate | 409.15 K, 20 kPa(a), liquid; source "bubble point at the top, 20 kPa(a)" | 408.08 K | 1.07 K |

   S44 is a plain error: at 40 kPa(a) 2-ethylhexanol boils at 427.3 K (60.4 kPa at 440 K), so the feed of
   C-402, made by mixing S42 (440 K, at its bubble point at 60 kPa(a)) with the after-run, is partly
   vaporised at about 427 K, which is what DWSIM gives at its 30 kPa outlet. S45 and S43 are the same kind,
   by about 1 K: stated at a bubble point, they are by thermo that much above it, so they are not
   saturated liquids by thermo either (which also undercuts D-011's former dismissal of the discarded run, in
   which the distillate "a saturated liquid in the design" was not saturated by thermo's vapour pressure).
   C-402's duties come from the enthalpy of the feed and an adiabatic flash conserves it, so Q12 and Q13
   are not changed by S44's state; E-401's duty changes by about 14 kW (S45's cooling starts 1.07 K
   lower), 1.1 %, inside the settled bracket of item 1. Not corrected (ADR 0110: a cross-check fills no
   plant value); each is a review item for the streams' states, C-402's feed nozzle and the next stage.
4. **Pressures and the hydrogen fraction (convention).** A DWSIM mixer's outlet takes the lowest inlet
   pressure and a cooler with no pump has none to lift; the design's S36 (2300), S44 (40) and S46 (300
   kPa(a), the product pump's) include lifts and drops the steps do not model. The hydrogen fraction differs
   by the surrogate's molar mass (D-011). Recorded once, nothing more.
5. **C-403 (model choice; critical: Q15 and Q16 are sized; the model was refused).** The designated heavy
   key, butyl butyrate (normal boiling point 438.1 K, chemicals 1.5.2), boils below the light key,
   2-ethylhexanol (459.35 K), whichever molecule is used (the surrogate n-hexyl acetate, 445 K, also
   does): the shortcut column with it as heavy key returned a minimum reflux of **-1.6** and **minus eight**
   minimum stages (a trial, not kept), impossible values. "A model that runs and is wrong" is the
   reason it is excluded, and the numbers belong here because C-403 is critical. The column's duties
   (98.3 and 120.0 kW) are the balance's alone and carry D-012 item 1's heat capacity (open).
6. **K-101 (critical; not cross-checked).** K-101's power, P1 = 20.1 kW, is a sized ASSUMED value (D-009) like
   K-301's 250 kW, which DWSIM reproduces to 0.2 %. K-101's inlet S10 is a dry gas at 4950 kPa(a), ten times the pressure the method selection declares, where NRTL with CO and H2 is out
   of range, so the model was not run on it (D-011). P-101 is excluded for the same reason.

## D-013 C-102's reflux has no margin on the plant's own data and is below DWSIM's minimum (2026-12-16, ADR 0113)

**Settled 2026-12-24 by D-015** (an Aspen RADFRAC design of C-102: reflux 100, duties 10.3 / 10.4 MW; the flowsheet, `scripts/balance.py` and the equipment list now carry them). The text below is the finding as it stood on 2026-12-16; its "keep reflux 50" and "to be sized for 70" sentences are superseded.

**The design assumes a reflux of 50 for C-102 as 1.1 times Underwood's minimum. On the plant's own
thermo vapour pressures, with no DWSIM at all, the minimum is 48 to 52 over the column's temperature span,
so 50 is 1.03 times the minimum over the mean volatility and BELOW the minimum at the column's bottom
volatility. DWSIM's shortcut column (NRTL) corroborates this with a minimum reflux of 63.6 for the same
purities and pressures (for a dried, degassed feed, see below). A reflux at or below the minimum cannot be
run with any number of plates: the design's 50 is not a feasible point, and the published duties (reboiler
5.21 MW, condenser 5.31 MW, Q1, Q17, Q5) are not achievable at it. The reflux assumption is questioned
and the plant is not final.**

- **The plant's own data lead.** The balance's 45.5 (scripts/balance.py: binary Underwood at a constant
  relative volatility of 1.43, thermo's vapour pressures at the 338 K head, x_F = 0.051, x_D = 0.999) holds
  only at the head's volatility, and D-004's "1.1 times it, 50" with it. By the same thermo vapour
  pressures (recomputed 2026-12-16) the volatility of isobutanal to n-butanal falls to 1.4341 at 338 K,
  1.4085 at 350 K, 1.3881 at 360 K and 1.3763 at the 366 K bottom. Binary Underwood on the plant's own
  x_F and x_D then gives R_min = 45.55 at 1.43, 49.0 at 1.40, **52.0 at 1.376** (the bottom volatility),
  52.9 at 1.37, and **48.4 at the geometric-mean volatility of the column, 1.4046**. Reflux 50 is therefore
  **1.03 times** the minimum over the mean volatility (D-004's 1.1 holds only at the head's 1.43, where
  it is 1.10), and **at the column's own bottom volatility the minimum, 52.0, exceeds 50 outright**.
  The finding stands on the plant's own data.
- **Corroboration by DWSIM (n-butyraldehyde-1's run).** The 63.6 is the committed result of that
  owner-accepted model (`processes/n-butyraldehyde-1/process/simulation-run.json`: minimum reflux 63.6127,
  minimum stages 36.4815, 83.891 stages at reflux 70, the same column with head 100 kPa(a), bottom
  170 kPa(a), overhead 99.9 wt% isobutanal, bottoms 0.2 wt% isobutanal and the same key specifications). This
  plant's feed to the column, S13 without the water and the dissolved gases and renormalised, is n-butanal
  0.944056, isobutanal 0.050747, butyl butyrate 0.0051777 by mole against the sister's 0.944074,
  0.0507478, 0.00517773: equal to four significant figures. A run of the sister's model on this plant's
  composition (an uncommitted scratch copy, because C-102 is excluded here, D-011) moved the minimum only
  in the 6th digit. The feed flow does not enter a minimum reflux. DWSIM's data correspond to an effective
  volatility of about 1.31; the difference between the two data sets (the vapour pressures of the two
  butanals) is **property data**, and the reflux assumption itself, a constant volatility over a 28 K
  span, is a **model choice**.
- **The feed is not the same duty.** In n-butyraldehyde-1 the water and the dissolved gases leave AHEAD of
  the column; here C-102 itself does the degassing and the decanting, and its real feed S13 carries
  3.9 mol% water and 0.33 mol% propylene and propane. The 63.6 is for a dried, degassed feed, so "the same
  column" does not mean the same duty: the water and the gases change the vapour load and the overhead
  decanter's duty, which no minimum reflux of a binary-like split shows. The 63.6 corroborates the
  sign of the finding (50 is too low), not the size of C-102's duty.
- C-102 is a critical unit (reboiler and condenser sized, 100 plates). **OPEN QUESTION: C-102 is to be sized
  against the more demanding result.** On the own-data leg alone, 1.1 times the minimum (D-004's factor)
  is a reflux of 53 (at 48.4) to 57 (at 52.0, the bottom volatility), a condenser of about 6.0 MW and a
  reboiler of about 5.9 MW at 57 by hand scaling; on DWSIM's 63.6 it is 70 (1.1 times), a condenser of
  about 7.4 MW and a reboiler of about 7.3 MW (hand scaling of the boil-up with (R + 1), not a run). The
  more demanding, 70, is the sizing figure under ADR 0113, with the numbers named: the design's 50, the
  own-data minimum 48 to 52 (reflux 53 to 57 at 1.1) and DWSIM's 63.6 (reflux 70). R-101's heat (8.7 MW)
  still covers the reboiler, with the trim cooler's share down from 3.5 to about 1.4 MW at 70. The
  flowsheet, scripts/balance.py and the duties of D-009 keep reflux 50 until the question is settled (ADR
  0110: a cross-check fills no plant value); **they must not be read as the design's feasible point**.
  It is settled by measured vapour-liquid equilibrium of isobutanal and n-butanal over 338 to 366 K (none
  read here) fitted into the model, or by a rigorous 100-stage column on such data. The plant is not final
  while it stands.
- C-401, C-402 and C-403 assume refluxes of 3, 1 and 1 (D-007, ASSUMED); none could be compared with a
  minimum under this package (D-011), so their feasibility is unchecked, not confirmed. Their duties also
  rest on the liquid heat capacity of D-012 item 1, which is open for them.

## D-014 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the same flowsheet (`process/aspen/2-ethylhexanol-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input` and solved in the batch engine; `cheme process crosscheck aspen-plus --record` compares it with DWSIM's run (ADR 0110, 0113). It covers what DWSIM models: the S25 to S26/S27 mixer and heater (M-301, E-301), E-302, K-301, M-302, M-402 and E-401. Every reactor, decanter and column is outside it, as in D-011 (their outlets are the model's feeds).

Hand edits to the draft: the aliases of six components, each found by its normal boiling point in a one-component flash in Aspen, because the bare formula either is shared by isomers or names another compound: the C4 isomers NBAL C4H8O-1, IBAL C4H8O-2, NBOL C4H10O-1, IBOL C4H10O-3, 2-ethylhexanol C8H18O-3 (457.6 K; the bare C8H18O is a 379.8 K ether) and n-butyl butyrate C8H16O2-D1 (438.0 K; the bare C8H16O2 boils at 558 K). NaOH's alias HNAO (not in any databank) became NAOH, and the databank APV140 VLE-IG was added to the databank list so that Aspen retrieves its NRTL binary parameters (without it the batch engine warned that all NRTL pairs were zero). EPA C8H14O kept its drafted formula name (448.4 K, as in the plant).

Property method and parameters: NRTL on both sides, and the comparison uses Aspen's own retrieved binary parameters (databanks `PURE40`, `AQUEOUS`, `SOLIDS`, `INORGANIC`), not DWSIM's set; the plant has no `interaction_parameters` to write. Aspen ends with one warning, understood: NaOH's Antoine parameters give an unreasonable vapour pressure at its normal boiling point, which does not matter, as no stream of the modelled steps holds NaOH (it is in the model only because every material of the plant is a component). NRTL has no parameters for permanent gases such as the hydrogen/nitrogen of S32, S35 and S38 (D-011 records that DWSIM's NRTL set has none for such pairs either and uses Raoult's law).

Result: 105 values compared (7 stream flows, 98 fractions), largest differences +0.0 % in flow and 1.2e-05 in a mole fraction (S36 H2). No difference is listed beyond the thresholds. The modelled steps are mixers, heaters and one compressor with their outlet temperatures and pressures authored, so the check shows that the two simulators agree on mass balance and composition; it says little about property data.

Classification (ADR 0113): the NaOH warning and the gas pairs are **convention** (a dissolved salt treated as a molecular component and an NRTL limit for permanent gases; neither changes a value). There is **no property-data or model-choice difference** to settle, and none is critical: nothing here changes sizing or a product specification, and the more demanding value for sizing stays the plant's. The open question of this plant, C-102's reflux (D-013), is not answered by this cross-check, because the columns are outside the model; it stays open as D-013 records it.

Update 2026-12-20, Aspen run with an ideal liquid: the Aspen results recorded on 2026-12-18 came from a COM run of the `.bkp`, and a COM run does not retrieve the NRTL binary parameters that the batch engine takes from `APV140 VLE-IG`; every binary parameter was zero, an ideal liquid, in all of them (the sentence above that the comparison "uses Aspen's own retrieved binary parameters" held for the batch engine only). The input now carries the 14 retrieved pairs (28 directed `BPVAL` rows, copied from `PROPERTY-REP PARAMS`) as `PROP-DATA NRTL-1`, and the `.bkp` was rebuilt and the cross-check recorded again. The batch engine gives exactly the same stream results with and without the written-out rows, and the COM run now matches the engine (stream temperatures, vapour fractions and enthalpies within 4e-5 relative). The deviations against DWSIM did not change at the precision recorded (105 values, largest 0.0 % in flow and 1.2e-05 in a mole fraction, S36 H2): the modelled steps are mixers, heaters and one compressor with authored outlet conditions, and the only phase split among them (E-302's outlet S29, vapour fraction 0.9028 with an ideal liquid, 0.9041 with the retrieved parameters) is a gas-rich flash that moves no listed value. Classification (ADR 0113) unchanged: convention only, no property-data difference, no sizing consequence.

## D-015 C-102 as an Aspen RADFRAC design: reflux 100, 94 stages, a steam top-up for the reboiler (2026-12-24, ADR 0113, 0118, 0119, issue #1945)

**Decision: C-102 is designed as a rigorous column in Aspen Plus RADFRAC with 94 stages, feed stage 78 and a reflux ratio of 100 on the distillate (total condenser, 100 / 170 kPa(a)); the flowsheet, `scripts/balance.py` and the equipment list take its duties (reboiler 10.26 MW, condenser 10.36 MW) in place of the reflux of 50 of D-004. R-101's heat (8.70 MW) covers 8.70 MW of the reboiler and MP steam the other 1.56 MW (new energy stream Q19); R-101's trim cooler (Q18) has no duty at this reflux. This settles D-013.**

- **Why a separate model.** C-102 is outside this plant's DWSIM and Aspen cross-check models (D-011, D-014): it has a decanter, a vent and 3.9 mol% water and 0.33 mol% propylene and propane in its feed, which neither simulator's model of this plant carries. The design column is therefore the one of n-butyraldehyde-1 (D-012, D-013 there; the same crude to four significant figures, S13 without the water and the dissolved gases: n-butanal 0.944074, isobutanal 0.050748, butyl butyrate 0.005178 by mole) at this plant's flow: feed S15 + S17 of the flowsheet, 249.69 kmol/h, 18 097 kg/h, bottoms 237.489 kmol/h (the flowsheet's S17), at S13's state, **373.4 K and 5080 kPa(a), a liquid**, let down to the feed stage by the column (the study input `process/aspen/2-ethylhexanol-1-c102.inp`, `.bkp` made by the batch engine with the user name removed; the same with an ideal liquid in `2-ethylhexanol-1-c102-ideal.inp`). It is not part of the cross-check mapping and not run through COM. The water and the gases leave ahead of it, as in n-butyraldehyde-1's C102V (L-5 there); their share of the duty is taken from `scripts/balance.py` (below).
- **Seed.** 94 stages and feed stage 78 are n-butyraldehyde-1's (`cheme process rigorous-spec` there: 1.1 x Gilliland's 83.9 stages plus the condenser, Kirkbride's feed stage); the keys and the feed composition are the same, so this plant's seed is not recomputed (`rigorous-spec` needs a shortcut column in a simulation model, which this plant has none for C-102).
- **Volatility basis** (n-butyraldehyde-1 D-013): Aspen's vapour pressures and NRTL pair are trusted; the ideal liquid is the less favourable basis and is the sizing check. With this plant's liquid feed the reflux the keys need (n-butanal in the distillate at most 0.001, isobutanal in the bottoms at most 0.002; the flowsheet's S15 and S17 are 0.000989 and 0.0020275) is: NRTL 70 misses (0.022 n-butanal in the distillate), 80 misses (2.2e-3), **85 holds** (1.3e-8); ideal liquid 80 misses (1.1e-2), 85 misses (3.5e-3), **90 holds** (2.9e-9). **Reflux 100 = 1.11 x the worst case (90)** and holds on both: n-butanal in the distillate 2.7e-9 (NRTL) and 4.9e-10 (ideal), isobutanal in the bottoms 0.00199, isobutanal recovery to the distillate 0.9626 (the flowsheet's 0.962); top and bottom temperatures 336.76 / 365.24 K, as the flowsheet's 338 K head. Reflux 110 (n-butyraldehyde-1's) was not needed: that column's feed is a vapour in its model (n-butyraldehyde-1 D-013), which asks for more reflux than a liquid feed.
- **Duties.** Aspen's column on the dry feed: reboiler 10 208 kW and condenser 10 327 kW at reflux 100 (NRTL; 10 207 / 10 327 on the ideal liquid). `scripts/balance.py` now boils up at the design reflux (`C102_REFLUX = 100`), with the water and the vent: **reboiler 10 256 kW, condenser 10 361 kW** (+0.5 % and +0.3 % on Aspen's; the difference is the water's boil-up and the vent's cooling, which Aspen's dry column does not have, and the balance's enthalpy basis). The balance's values are the flowsheet's (closure 0 kW, `scripts/check_balance_scripts.py` passes). R-101's heat is 8 697.5 kW (Q1 8 662.6 + Q17 34.9), so Q19 = 1 558.7 kW of MP steam, a new energy stream (MPS.c102 to C102.mp, the block port OXO.mp), and Q18 = 0.0. The effect on the plant per kg of 2-ethylhexanol: MP steam 0.479 to 0.583 kWh, cooling water 1.39 to 1.49 kWh (LCA regenerated; the steam is the one added burden).
- **Classification (ADR 0113).** The earlier values this replaces were not DWSIM runs of this plant's C-102 but the sister's: reflux 70 = 1.1 x DWSIM's minimum of 63.6 (reboiler about 7.3 MW, condenser about 7.4 MW by hand scaling, D-013) and the balance's reflux 50 (5.2 / 5.3 MW). Against the RADFRAC design: **model choice** (a shortcut column at 1.1 x its minimum against a stage-by-stage column that needs 1.1 to 1.2 x the minimum of the less favourable basis, the reflux 100 against Aspen's DSTWU minimum of 70.55 being 1.4 x) and **property data** (DWSIM's flat volatility, n-butyraldehyde-1 D-013, puts its minimum 10 % below Aspen's). The more demanding result is taken for sizing and balance, as ADR 0113 requires, and it is Aspen's (+40 % reboiler, +40 % condenser on the 7.3 / 7.4 MW of D-013; +97 % / +95 % on the balance's 5.2 / 5.3 MW).
- **Limits (ASSUMED or open).** The feed state follows the flowsheet (373.4 K liquid at 5080 kPa(a), let down to the feed stage, where the column flashes it); the decanter, the water's azeotrope with the aldehydes (no water-isobutanal pair in the databank) and the 3.9 mol% water are not in the rigorous column; the water's and the vent's duties are the balance's. The stage count (94, within SRC-1's 100 theoretical plates) is the sister's seed, not optimised for this feed. A COM run and a DWSIM column are not available for it. The column was not re-sized for the larger duties (C-102's dimensions are not set at this stage).

## Core features used and limits

Used: design specifications with component separators and tear streams (core ADRs 0060, 0070:
five specifications and six tears solved together), conversion steps, the balance-output
contract of library ADR 0027, `process build`, `assess lca`.

- **L-1** No kinetics or reactor model: the conversions are specifications (D-004 to D-006),
  so neither the n/iso selectivity of the Rh/TPPTS catalyst nor the hydrogenation's approach
  to completion is predicted; no thermal screening applies to continuous conversion steps.
- **L-2** No property package of core covers the aldehyde, alcohol and water liquids, the
  caustic or the oxo gas at 5 MPa; the duties come from scripts/balance.py on constant heat
  capacities, and core's conversion-step duty does not apply where a component is fed as a gas
  and leaves as a liquid. The dissolved gases' heat of solution, the caustic's heat of
  dilution and the gases' solubility (the V101 and C101 splits) are not modelled.
- **L-3** The aqueous catalyst phase is not a stream: core has no circulating catalyst
  inventory with its water balance, so R-101/V-101 hold it internally and only its make-up
  water is a feed.
- **L-4** By-products are lumped: butyl butyrate stands for all heavies (with ASSUMED splits
  and C-403's bottoms temperature that do not follow its own boiling point), 2-ethylhexanal, the cross-aldol of isobutanal,
  sodium butyrate from the Cannizzaro reaction and the acetals are not modelled.
- **L-5** The columns are component splits, not stage-by-stage models: C-102's reflux comes
  from Underwood's minimum at a constant volatility and a factor, not from a rigorous 100-plate
  column. The DWSIM cross-check (D-011 to D-013) could not simulate any of the four columns on
  this route (four outlets, decanters, a second energy stream, the heavies' pseudo-component);
  the plant's own volatilities put C-102's minimum reflux at 48 to 52, against the assumed 50, and
  the one DWSIM minimum, from n-butyraldehyde-1's run for a dried, degassed feed, is 63.6 (D-013).
