# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Methylchlorosilanes by the direct (Mueller-Rochow) process, issue
ChemE-as-Code/process-library#522, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD with the feeds solved for the rate, equipment list, hazard notes
and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-11-19): library `main` at c04ed69 with the core pin v1.13.0 (b97a833).
Core 1.13 solves conversion steps, component separators from a specified split, feeds for a
target by design specifications (core ADR 0070) and recycles at tear streams (ADR 0060): the
whole mass balance is core's. The heats are a script's, because the reactor has solid
reactants and dimethyldichlorosilane has no formation enthalpy in core's data (L-1, L-2).
Revised 2026-11-20 after the review of PR #564: C-302 at 800 kPa(a) with a refrigerated vent
condenser (D-007), the V-302 flash, bubble and dew points for the columns (D-008, D-009), the
copper make-up for SRC-1's 2 % in the bed (D-004), the hazard screen (D-011, SRC-11).
Templates: `maleic-anhydride-1` (structure, a balance script beside core's models, the steam
export at share 0), `oxalyl-chloride-1` (the source register and the LCI conventions).
Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia and NIST WebBook pages, PubChem). Values
queried from the `chemicals` and `thermo` Python packages are not "read": SRC-7 names each
package method and the underlying work it comes from, which was not read here (library ADR
0037).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 500 724 A (General Electric), filed 1983-07-28, https://patents.google.com/patent/US4500724A/en | description, claims and Examples 1 to 4: fluid, stirred or fixed bed, 250 to 350 C (preferred 260 to 330 C, the examples about 300 C), 1 to 10 atm in a fluid bed; silicon of at least 98 % Si, below 700 um, mean 100 to 150 um preferred; copper 0.5 to 10 % of the silicon, zinc 0.01 to 0.5 part per part of copper, tin 200 to 3000 ppm of the copper; a rate constant after Voorhoeve with adsorption constants 6.8e-3 atm-1 (methyl chloride) and 0.4 atm-1 (silanes); selectivity as the T/D ratio (MeSiCl3 to Me2SiCl2) and the residue (boiling above 70 C); Example 3, a continuous fluid bed for 96 h at about 300 C: T/D 0.07 to 0.10, residue 4 to 5 %, about 2 % copper kept in the bed, Zn/Cu 0.08, Sn/Cu 0.001, the fines (2 to 50 um) recycled; the tables at 300 C: T/D 0.04 to 0.14, residue 0.6 to 6.4 % | read (Google Patents, characters 0 to 100 000 of 128 924); patent, facts only | D-001, D-003, D-004, D-006 |
| SRC-2 | US 2 563 557, rectification of methylchlorosilanes, https://patents.google.com/patent/US2563557 | description and example: four columns; column 1 at about 90 psig so that methyl chloride condenses with ordinary cooling water and its bottoms are free of it; example crude about 4 % methyl chloride, 8 % boiling below 66 C, 12 % MeSiCl3, 67 % Me2SiCl2, 9 % boiling above 70 C; column 2 takes the heavies at the bottom with about 1.6 % Me2SiCl2; column 3 the lights overhead (about 7 % MeSiCl3 in them), its bottoms about 83/17 Me2SiCl2/MeSiCl3; column 4 gives about 90 % MeSiCl3 overhead and 99.5 % Me2SiCl2 at the bottom (at most about 0.5 % MeSiCl3); reflux and plates not stated | read (Google Patents); patent, facts only | D-001, D-007, D-008 |
| SRC-3 | EP 1 957 504 B1 (Dow Corning), https://patents.google.com/patent/EP1957504B1/en | definitions and Examples 1 to 4: MeSiCl3 boils at 66.1 C and Me2SiCl2 at 70.1 C; 200 or more stages are needed to separate them conventionally; relative volatility 1.20 for a 50/50 mixture without an aid (1.31 with benzonitrile, 1.47 with methyl cyanoacetate) and 1.17 for a 10/90 mixture (1.30 with 25 wt% benzonitrile); a simulation at constant reboiler duty gives about twice the distillate with 33 wt% benzonitrile | read (Google Patents); patent, facts only | D-001, D-008 |
| SRC-4 | Wikipedia, Direct process, https://en.wikipedia.org/wiki/Direct_process (2026-11-19) | about 300 C and 2 to 5 bar in a fluidised bed; 90 to 98 % silicon and 30 to 90 % chloromethane conversion; copper as catalyst (about Cu3Si), tin and zinc as promoters; typical products Me2SiCl2 70 to 90 %, MeSiCl3 5 to 15 %, Me3SiCl 2 to 4 %, MeHSiCl2 1 to 4 %, Me2HSiCl 0.1 to 0.5 %; boiling points; about 1.4 Mt/a of Me2SiCl2 | read; CC BY-SA, facts only | D-001, D-003, D-004 |
| SRC-5 | Wikipedia, Dimethyldichlorosilane, https://en.wikipedia.org/wiki/Dimethyldichlorosilane (2026-11-19) | a flammable liquid, density 1.07 g/cm3, flash point -9 C, GHS H225, H315, H319, H335; hydrolyses to silicones and HCl; direct-process products Me2SiCl2 80 to 90 %, MeSiCl3 5 to 15 %, MeHSiCl2 3 to 5 %, Me3SiCl 3 to 5 % | read; CC BY-SA, facts only | D-004, D-011 |
| SRC-6 | US 2017/0305939 A1, method for the direct synthesis of methylchlorosilanes in fluidized-bed reactors, https://patents.google.com/patent/US20170305939A1/en | two fluid-bed reactors, 200 to 450 C (the first 300 to 350 C, the second 250 to 300 C), 1 to 5 bar; copper 0.1 to 10, zinc 0.01 to 1, tin 0.001 to 0.2 parts per 100 parts silicon; silicon d50 180 to 350 um; local temperature rises of up to several 100 K from the exotherm; laboratory Me2SiCl2 selectivities 71 to 78 % | read (Google Patents); patent, facts only | D-001, D-004, D-005 |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment), queried directly | gas formation enthalpies: ATCT_G (methyl chloride -82.62, ethane -83.78, ethylene +52.56 kJ/mol), CRC (MeSiCl3 -528.9, Me3SiCl -352.8, Me4Si -239.1), YAWS (MeHSiCl2 -402.0); none for Me2SiCl2; normal boiling points CRC_ORG; ideal-gas heat capacities: HEOS_FIT (methyl chloride, ethane, ethylene), WEBBOOK_SHOMATE (MeSiCl3, Me4Si, silicon and copper solid), LASTOVKA_SHAW (a group estimate: MeHSiCl2 and the disilane); liquid heat capacities ZABRANSKY_SPLINE_C, DADGOSTAR_SHAW; heats of vaporisation MORGAN_KOBAYASHI (a correlation), DIPPR_PERRY_8E, HEOS_FIT; vapour pressures (methyl chloride 577 kPa at 298 K); methyl chloride's flammable limits 7.6 and 19 vol% (IEC 60079-20-1 (2010) table packaged in `chemicals`); flash points (Serat DIPPR 2017) | open-source packages queried 2026-11-19; single values, facts only, with the package and method; the underlying works (ATcT, the CRC Handbook, Yaws, the NIST WebBook's Shomate fits, CoolProp's sources, Zabransky et al., Perry's 8th ed. / DIPPR 801, IEC 60079-20-1, Serat et al. / DIPPR (2017) for the flash points) were not read here; not open data (library ADR 0037) | materials, D-005, D-007 to D-011 |
| SRC-8 | NIST Chemistry WebBook, SRD 69, dichlorodimethylsilane (C75785), condensed-phase and phase-change data | liquid S 270.4 J/(mol K) and Cp 171.5 J/(mol K) at 298.15 K (Samorukov and Kostryukov 1971); heat of vaporisation 31.5 kJ/mol at 316 K (Jenkins and Chambers 1954); boiling points 342.5 to 345 K; no formation enthalpy listed | read | D-005 (the missing value), cross-check of SRC-7 |
| SRC-9 | PubChem CIDs 5461123 (silicon), 6398 (Me2SiCl2), 6399 (MeSiCl3), 6397 (Me3SiCl), 6376 (MeHSiCl2), 78276 (the disilane), 6324, 6325 | identity (formula, InChIKey, CAS, ChEBI cross-references); the hazard classifications are SRC-11 | read (PUG REST) | materials, registry |
| SRC-11 | PubChem PUG View, GHS Classification of CID 6376 (dichloromethylsilane, MeHSiCl2) and CID 6327 (methyl chloride), https://pubchem.ncbi.nlm.nih.gov/compound/6376 and /6327 | the aggregated GHS hazard statements (from ECHA C&L notifications, NITE-CMC and, for methyl chloride, Regulation (EC) No 1272/2008): MeHSiCl2 H225, H260, H261, H301, H314, H318, H330, H331, H335; methyl chloride H220, H280, H332, H336, H341, H351, H373 (with H340, H360, H361, H370, H372 in some notifications) | read (PUG View JSON, 2026-11-20); facts only | D-011 |
| SRC-12 | US 4 411 740 A (Dow Corning, 1983), separation of chlorosilanes by extractive distillation, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4411740 | background: 200 or more stages for a satisfactory commercial separation, Me2SiCl2 sometimes needed below about 500 ppm MeSiCl3; the Example's run 1 without solvent: a 100-stage bubble-cap column at a condenser pressure of 1 atm and a reflux of 80, 7.23 wt% MeSiCl3 fed at 27 C on stage 50, overhead at 67.8 +- 0.1 C, bottoms with 9500 ppm MeSiCl3 and 97.38 % Me2SiCl2 (distillate rate not stated) | read (USPTO, 2027-01-02); patent, facts only | D-013 |
| SRC-13 | US 8 062 483 B2 (Dow Corning, 2011), the US family member of SRC-3, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8062483 | Examples 1 and 2: SRC-3's relative volatilities (1.20 at 50/50, 1.17 at 10/90 without an aid) were measured by headspace analysis of vials equilibrated at room temperature; Fig. 1 (read off): about 1.17 near pure Me2SiCl2 to about 1.14 at 26 mol% MeSiCl3, temperature not stated | read (USPTO, 2027-01-02); patent, facts only | D-008, D-013 |
| SRC-14 | NIST Chemistry WebBook, SRD 69, phase-change data of C75785 (Me2SiCl2), C75796 (MeSiCl3) and C75774 (Me3SiCl), https://webbook.nist.gov/cgi/cbook.cgi?ID=C75785&Mask=4 | Antoine vapour-pressure fits: Me2SiCl2 300.9 to 345.3 K and MeSiCl3 286.9 to 337.5 K (Jenkins and Chambers 1954), Me3SiCl 274.3 to 326.03 K (Capkova and Fried 1964); the fits `thermo` uses by default for the three (SRC-7) | read (2027-01-02); facts only | D-013 |
| SRC-15 | Qiu, Z. et al. (2005) J. Zhejiang Univ. Sci. 6B(6), 559, doi 10.1631/jzus.2005.B0559: isobaric vapour-liquid equilibrium of MeHSiCl2, MeSiCl3 and Me2SiCl2 | measured boiling points at 101.325 kPa: MeHSiCl2 314.41, MeSiCl3 339.50, Me2SiCl2 343.46 K; boiling temperatures of the mixtures measured, the vapour compositions calculated from them, not analysed | read (publisher's PDF, 2027-01-02); facts only | D-013 |
| SRC-10 | processes/chloromethane-1, maleic-anhydride-1, tert-butyldimethylsilyl-chloride-1 (this library) | the methyl chloride product; the balance-script pattern and the steam export at share 0; the consumer of Me2SiCl2 | library, internal | D-003, D-012 |

Searched and not found openly (2026-11-19): a formation enthalpy of Me2SiCl2 or a heat of
reaction of the direct process with its source; a plant's methyl chloride conversion per pass,
superficial velocity, bed inventory or silicon productivity per unit of contact mass; a plant's
energy use or emissions; the MDPI review of the direct synthesis (AppliedChem 2023,
https://www.mdpi.com/2673-9623/3/1/7) refused the download (HTTP 403) and was not read.

## D-001 Route and boundary (2026-11-19)
Decision: the direct process: ground metallurgical silicon with methyl chloride over a copper
catalyst promoted with zinc and tin, in one fluidised bed fluidised by the methyl chloride
(SRC-1, SRC-4); the methyl chloride recovered in a pressure column on cooling water and
recycled; the crude distilled in three columns into Me2SiCl2, a MeSiCl3 cut, a light silanes cut
and a residue (SRC-2).
Boundary: gate to gate, from liquid methyl chloride, ground silicon, the copper make-up and the
utilities to the three silane products at storage, the wastes to treatment and the exported MP
steam. Milling of lump silicon is counted as an electricity allowance only (D-009).
Reason: the direct process is the base route of the silicones (SRC-4, SRC-5), and its open
sources read here cover the reactor (SRC-1, SRC-6), the product distribution (SRC-4, SRC-5) and
the distillation (SRC-2, SRC-3). Core 1.13 models every step as a conversion step or a
component separator, so the mass balance is core's.
Rejected:
- a stirred or fixed bed (SRC-1 claims both): the fluid bed is SRC-1's preferred continuous mode
  and SRC-4's industrial one; the choice changes the heat removal and the equipment, not the
  balance's form.
- two fluid beds in series (SRC-6: a hotter, more active first reactor feeding its contact mass
  to a cooler, more selective one): SRC-6 gives laboratory selectivities only; recorded as an
  improvement.
- extractive distillation of MeSiCl3/Me2SiCl2 with benzonitrile (SRC-3): raises the relative
  volatility from 1.17 to about 1.30 (at room temperature, SRC-13) and roughly doubles the
  distillate at the same reboiler duty, but adds an aid to recover, and core has no model of it
  (L-4); kept as the main open improvement of C-403's 4.8 MW reboilers (D-013).
- the hydrolysis of Me2SiCl2 to siloxanes with the HCl returned to methyl chloride (the issue's
  optional step): a separate product (silicones) and a separate entry; the HCl loop with
  chloromethane-1 and hydrogen-chloride-1 is a follow-up.
- synthesis of methylchlorosilanes from organometallic reagents: no open source read here.
Assumptions: silicon modelled as pure Si (SRC-1: at least 98 %); its Fe, Al and Ca and the
zinc and tin promoters are not in the balance.

## D-002 Capacity, product and operating hours (2026-11-19)
Decision: 60 000 t/a of Me2SiCl2 (stream S18) in 8000 h, 7500 kg/h, ASSUMED: one fluid-bed
train, about 4 % of SRC-4's world production. Product at least 99.5 wt% Me2SiCl2 with at most
0.5 wt% MeSiCl3 (SRC-2); modelled 99.51 wt%. Liquid at 313 K to storage under dry nitrogen.

## D-003 Methyl chloride feed and conversion per pass (2026-11-19)
Decision: liquid methyl chloride from chloromethane-1's storage (800 kPa(a), 298 K; its vapour
pressure is 577 kPa at 298 K, SRC-7) mixed with the recovered methyl chloride (S2) in V-101,
vaporised at 450 kPa(a) and superheated to 453 K on MP steam (E-101, ASSUMED), the bed's
fluidising gas. Half of the methyl chloride entering the bed converts per pass, ASSUMED inside
SRC-4's 30 to 90 %: the reactions consume 1.92347 mol of methyl chloride per mol of silicon fed
(scripts/balance.py from reactions.yaml), so the bed takes 6.9152 kg of methyl chloride per kg
of silicon, the design specification `mecl`, which solves the fresh methyl chloride S1
(7222 kg/h, 0.963 kg/kg of product). The loop is torn at S2 and converges in 3 Broyden
iterations together with the specifications.

## D-004 Reactor R201: conversion model and crude distribution (2026-11-19)
Decision: a conversion step on the silicon (`reactor: conversion`): 95 % of the silicon fed
converts (ASSUMED inside SRC-4's 90 to 98 %). The crude distribution is ASSUMED, in wt% of the
silanes: Me2SiCl2 84.0, MeSiCl3 7.0, Me3SiCl 3.0, MeHSiCl2 1.5, residue 4.5. It lies inside
SRC-4's ranges; it lies inside SRC-5's too except MeHSiCl2, whose 1.5 % is below SRC-5's 3 to
5 % (it follows SRC-4's 1 to 4 %). Its T/D (0.083) and residue (4.5 %) lie inside SRC-1's
continuous fluid-bed Example 3 (0.07 to 0.10, 4 to 5 %). Me2HSiCl (SRC-4: 0.1 to 0.5 %) and SiCl4 are not
modelled. scripts/balance.py turns the distribution into the shares of the reacted silicon
(0.83679, 0.02471, 0.07100, 0.01676, 0.05074), times 0.95 the conversions of reactions.yaml.
Lumped by-product chemistry, ASSUMED (L-3): the methyl groups a silane does not keep leave as
ethane (with MeSiCl3 and the residue) or ethylene (with MeHSiCl2); Me3SiCl forms with an equal
amount of MeSiCl3; the residue is lumped as the disilane Me2Si2Cl4. The real off-gas holds
methane, hydrogen and other hydrocarbons, and carbon deposits on the contact mass.
Catalyst: SRC-1's 0.5 to 10 % copper is the contact mass's copper relative to its silicon, not
a make-up rate; its continuous Example 3 keeps about 2 % copper in the bed. The copper leaves
only with the purged contact mass (D-006), so the make-up sets the bed's copper: 0.001 kg of
copper per kg of silicon fed (2.07 kg/h, ASSUMED) keeps 2.0 % copper relative to the purged
silicon (1.96 wt% of the spent mass), Example 3's value. Zinc and tin (SRC-1's Example 3: Zn/Cu
0.08, Sn/Cu 0.001) are not modelled (0.008 % and 0.0001 % of the silicon fed).
Conditions: 573 K (SRC-1's examples and SRC-4) and 400 kPa(a) (SRC-4: 2 to 5 bar).
Rejected: SRC-1's rate expression (Voorhoeve, with its adsorption constants) as a kinetic
model: core has no fluid-bed model with a solids inventory (L-3), and SRC-1 gives no rate
constant in absolute units read here.

## D-005 Reactor heat: R-201's cooling coils and the formation enthalpy of Me2SiCl2 (2026-11-19)
Decision: scripts/balance.py closes R-201's energy balance: the feed gas at 453 K and the solids
at 298 K in, every outlet at 573 K, formation enthalpies of SRC-7 and the silicon and copper as
solids (WEBBOOK_SHOMATE heat capacities). Q2 = 4635.9 kW, 239 kJ per mol of silicon reacted, to
cooling coils in the bed raising MP steam at 1500 kPa(a) (471 K; ASSUMED, a 100 K approach to
the bed; the export terminal's minimum approach, 20 K, ASSUMED). Without the coils the outlet would reach about 1250 K (scripts/balance.py): the bed
must be cooled continuously (D-011; SRC-6 notes local rises of several 100 K).
Me2SiCl2's gas formation enthalpy is ASSUMED: -440.9 kJ/mol, the mean of Me3SiCl's (-352.8) and
MeSiCl3's (-528.9, SRC-7), because neither `chemicals` nor the NIST WebBook (SRC-8) lists one
(L-2). The main reaction's heat is then -275.6 kJ/mol. The residue's heat per mol of silicon is
ASSUMED equal to it. The gas heat capacities of Me2SiCl2 and Me3SiCl are interpolated between
MeSiCl3 and Me4Si by the number of methyl groups (ASSUMED, instead of thermo's group estimate).
A 10 % error in Me2SiCl2's formation enthalpy (44 kJ/mol) moves Q2 by about 0.76 MW (16 % of
it, with the residue's heat tied to it): the reactor duty is the least certain number of the
entry.

## D-006 Cyclones and the spent contact mass (2026-11-19)
Decision: cyclones return the fines to the bed (SRC-1 recycles fines of 2 to 50 um); at steady
state the 5 % of the silicon that does not convert and all the copper leave as spent contact
mass and filter dust (CY202, a component separator: every solid to SPENT, 105 kg/h, ASSUMED),
cooled under nitrogen to treatment (D-012). The cooling from the bed's 573 K to 313 K is about
6 kW (scripts/balance.py, the solids' heat capacities of SRC-7), 0.06 % of the cooling water: a
water-jacketed hopper, ASSUMED, left out of the flowsheet's duties and recorded here. The crude
gas carries no solids in the model; a hot scrubber with condensed crude takes the last dust
before E-301 (not modelled).

## D-007 Crude condensation and methyl chloride recovery (2026-11-19, revised 2026-11-20)
Decision: E-301 cools the crude gas from 573 to 313 K on cooling water at 380 kPa(a), and V-302
separates liquid and gas. scripts/balance.py flashes S10 at these conditions with Raoult's law
(SRC-7's vapour pressures, the hydrocarbons non-condensable): 52.5 mol% gas; 28 % of the methyl
chloride (40 kmol/h) dissolves in the crude, and 834 kg/h of silanes (699 kg/h Me2SiCl2) stay in
the gas. Q3, K-303 and C-302's feed enthalpy follow this split. The liquid (10.2 t/h) is pumped
and the gas (6.1 t/h) compressed by K-303 to 840 kPa(a) into C-302 (it stays superheated after
compression: its silanes' partial pressure is far below their vapour pressure at 377 K).
C-302 runs at 800 kPa(a), ASSUMED. SRC-2's first column runs at about 90 psig (722 kPa(a)),
where methyl chloride condenses on cooling water at 306.1 K (SRC-7). But at that pressure a
drum at 306 K holds methyl chloride at its own vapour pressure: no gas can leave it, and the
condenser would approach the cooling-water return by 2.95 K, below the 3 K minimum. At
800 kPa(a) the top vapour's dew point is about 309.4 K and the reflux drum runs at 306.15 K,
3 K above the return (cooling water 298/303 K, ASSUMED). The drum's gas holds the hydrocarbons
with 90.3 mol% methyl chloride (its vapour pressure over the 99.9 % liquid), 38 kmol/h of it.
A refrigerated vent condenser E-304 cools that gas to 253.15 K on brine at 243.15/248.15 K
(ASSUMED) and returns 1.9 t/h of condensed methyl chloride to the column as reflux; the vent
leaves with methyl chloride's vapour pressure at 253.15 K, 15.0 mol% (Q12 248 kW to brine,
scripts/balance.py). Venting straight from a cooling-water drum (722 kPa(a), the drum at 301 to 303 K) would lose
1.4 to 2.4 t/h of methyl chloride (20 to 34 % of the fresh feed) with the hydrocarbons.
C302 (component separator): the methyl chloride distillate takes 99 % of the methyl chloride;
the vent 95 % of the ethane, 97 % of the ethylene (ASSUMED) and 0.51 % of the methyl chloride,
the split that gives the vent's 15.0 mol% (scripts/balance.py prints both); the bottoms (S12)
every silane and 0.49 % of the methyl chloride (to the lights cut, ASSUMED for SRC-2's statement
that the bottoms are free of it). Reflux 1.0 (ASSUMED). The vent, 158 kg/h with 23 wt% methyl
chloride, goes to the site's thermal oxidiser with acid-gas scrubbing (a waste treatment, D-012).
Rejected: venting from the cooling-water drum (the loss above); a higher column pressure
(1000 kPa(a) would cut the brine duty to about a quarter but takes K-303 further from SRC-2's
pressure and its power up); SRC-2's 722 kPa(a) on colder cooling water (a site choice not made
here).

## D-008 Distillation train (2026-11-19; the reflux and stages of C-402 and C-403 replaced by D-013, 2027-01-02)
Decision: three columns after SRC-2's columns 2 to 4, at 200 kPa(a) at their tops (ASSUMED, so
that the condensers run on cooling water), component separators with ASSUMED splits for SRC-2's
cuts. Their temperatures are bubble and dew points by Raoult's law (scripts/balance.py, SRC-7):
- C401 (heavies): the residue (the disilane and 0.15 % of the Me2SiCl2, about 3 wt% of the
  residue) at the bottom (SRC-2's column 2 carries about 1.6 % Me2SiCl2 in its bottoms);
  reflux 0.5.
- C402 (lights): everything boiling below MeSiCl3 overhead with 2 % of the MeSiCl3 and 0.2 % of
  the Me2SiCl2 (SRC-2: about 7 % MeSiCl3 in its column 3 overhead), 2 % of the Me3SiCl to the
  bottoms; reflux 38.8 on 80 stages (D-013; until then 15, ASSUMED). The lights cut (462 kg/h: 57 wt% Me3SiCl, 29 % MeHSiCl2, 8 % methyl
  chloride) is a co-product; its own separation (Me3SiCl forms an azeotrope with SiCl4, not
  modelled) is outside the boundary. With its methyl chloride it condenses from a dew point of
  344.9 K to a bubble point of 314.7 K at 200 kPa(a), 11.6 K above the cooling-water return, so
  the condenser still runs on cooling water; it is subcooled to 308.15 K (bubble pressure
  165 kPa) for storage.
- C403 (MeSiCl3/Me2SiCl2): an overhead of 89 wt% MeSiCl3 (SRC-2: about 90 %) and a bottoms of
  99.51 wt% Me2SiCl2 (SRC-2: 99.5 %), by splits ASSUMED for these purities (MeSiCl3 94 % and
  Me2SiCl2 0.86 % overhead). Reflux 144.5 on 180 stages, overhead vapour 645 kmol/h (D-013).
  Until then the design took SRC-3's relative volatility of 1.17 for a 10/90 mixture: Underwood's
  minimum reflux 78.0, reflux 93.6, 93 theoretical stages. That value holds at room temperature
  (SRC-13), not at the column's 363 to 367 K. Two shells in series, ASSUMED.
Rejected: a benzonitrile extractive column (D-001); stage models from a property package (none
of core's covers the chlorosilanes, L-4; D-013 uses an ideal liquid instead).

## D-009 Utilities and heat: every energy flow (2026-11-19, revised 2026-11-20)
Decision: scripts/balance.py gives each duty and power:
- E-101 (Q1): 2018.8 kW of MP steam, the liquid at 302.1 K vaporised and superheated to 453 K.
- R-201 (Q2): 4635.9 kW raised as MP steam (D-005).
- E-301 (Q3): 1964.8 kW to cooling water, the crude flashed at 313 K (D-007).
- C-302 (Q4, Q5, Q12): condenser 1430.8 kW at the drum's 306.15 K and reflux 1.0; vent
  condenser E-304 248.2 kW to brine; reboiler 1406.3 kW of MP steam at the 422.3 K bottom (the
  crude's bubble point at 800 kPa(a)), Q4 less Q5 and Q12 closing the column's heat balance from
  its feeds (V-302's liquid at 313 K, K-303's gas at 376.8 K) to its outlets.
- C-401 (Q6, Q7): condenser and residue cooler 798.7 kW; reboiler 543.2 kW of MP steam (the
  residue boils at 444.5 K at 200 kPa(a), too hot for LP steam).
- C-402 (Q8, Q9): 1481.8 kW of LP steam, 1473.5 kW to cooling water (D-013).
- C-403 (Q10, Q11): 4751.1 kW of LP steam, 4918.7 kW to cooling water (D-013).
- The condensers take each overhead from its dew to its bubble point (Raoult) at its reflux.
- P1: silicon milling, conveying and lock hoppers at 50 kWh/t of silicon (an allowance,
  ASSUMED; no open figure read) and the feed pump, 106.2 kW; P2: K-303 (92.3 kW shaft at an
  isentropic efficiency of 0.75) and C-302's pumps, 100.6 kW; P3: the train's pumps, 6.8 kW;
  pumps at 400 kPa, 0.60, a liquid density of 1000 kg/m3 (ASSUMED).
- The temperatures S3, S12, S14 and S16 (mixing and bubble points, SRC-7); S2, S11 and S15 are
  set points (D-007, D-008).
- Not in the flowsheet: the spent contact mass's cooling, about 6 kW (D-006); the brine plant's
  own electricity and heat rejection, which belong to the brine utility (D-012).
Per kg of Me2SiCl2: electricity 0.028 kWh, MP steam raised 0.618 kWh and drawn 0.529 kWh, LP
steam 0.831 kWh, cooling water 1.412 kWh, brine 0.033 kWh. C-403 takes 47 % of the steam drawn.
The plant could run E-101 and the MP reboilers on its own steam; the flowsheet keeps the export
and the draw apart so that each terminal has one level and direction, as maleic-anhydride-1
does.
Utilities: MP steam 1500 kPa(a), LP steam 450 kPa(a), cooling water 298/303 K, brine
243/248 K, all ASSUMED. Minimum approaches, ASSUMED: 10 K to the steam heaters and reboilers,
3 K to the cooling-water coolers and condensers (C-302's drum at 306.15 K sets it), 5 K to the
brine (E-304's vent leaves 10 K above the brine supply), and 20 K for the steam raised in
R-201's coils (D-005).

## D-010 Equipment sizes (2026-11-19)
Decision: only what the balance gives (equipment/equipment-list.yaml): R-201's inlet gas, about
0.94 m3/s at 573 K and 400 kPa(a), gives about 2 m of diameter at an ASSUMED superficial velocity
of 0.3 m/s (no open source on it read); the bed inventory and height are not sized (no
productivity per unit of contact mass in absolute units read, L-3). C-402's and C-403's stages
from D-013.

## D-011 Hazards (2026-11-19)
Screening notes for a later HAZOP (no study yet):
- Reactor exotherm: about 239 kJ per mol of silicon; without the cooling coils the gas would
  reach about 1250 K (D-005), and SRC-6 reports local rises of several 100 K. Loss of coolant,
  loss of fluidisation (hot spots, sintering) and a methyl chloride feed failure set the trips:
  bed temperature, coolant flow and the fluidising gas flow.
- Methyl chloride: an extremely flammable gas (7.6 to 19 vol% in air, SRC-7; H220) handled
  liquefied above its 577 kPa vapour pressure at 298 K and as a gas at up to 840 kPa(a) (H280,
  gas under pressure); harmful if inhaled and narcotic (H332, H336), suspected of causing
  cancer and genetic defects (H351, H341) and damaging organs on repeated exposure (H373)
  (SRC-11). C-302's vent carries it through E-304 to the thermal oxidiser; the fugitive and
  storage exclusions of D-012 are to be estimated at basic engineering with these hazards in
  mind (occupational exposure, not only the LCI).
- Chlorosilanes: flammable liquids (Me2SiCl2 flash point -9 C, H225, SRC-5; the others' flash
  points 241 to 260 K, SRC-7) that hydrolyse with water to HCl (SRC-5): the plant is kept dry,
  tanks and hoppers under dry nitrogen, vents through scrubbers; a leak releases HCl.
- MeHSiCl2 (the Si-H silane, 29 wt% of the lights cut S15, also in C-402's overhead and the
  crude): with water it releases a flammable gas, hydrogen, as well as HCl (H260, H261); it is
  fatal or toxic if inhaled (H330, H331), toxic if swallowed (H301) and causes severe burns
  (H314, H318) (SRC-11). Hence: no water or steam in contact with chlorosilane service (a
  reboiler tube leak in C-401 to C-403 or C-302 is a HAZOP cause: hydrogen and HCl in the
  column and its vent), the scrubbers and vent headers sized and protected for hydrogen, the
  lights cut's storage and loading as an acutely toxic, water-reactive liquid.
- Nitrogen for blanketing (the silane tanks, the silicon hoppers, the spent-mass hopper): of the
  order of 10 m3/h (about 12 kg/h, 1.5 g per kg of Me2SiCl2), ASSUMED from the liquid and solid
  volumes the tanks and hoppers discharge (the silanes at SRC-5's 1.07 g/cm3, the silicon at an
  ASSUMED bulk density of 1400 kg/m3); the spent mass's passivation is not quantified. Below
  the cut-off, not in the balance (design basis).
- Silicon dust: combustible dust in the milling, the hoppers and the spent contact mass (cooled
  and passivated under nitrogen, D-006); explosion protection to be set at basic engineering.
- No reactor hazard screening of core applies: `cheme process reactor-hazards` screens batch and
  semi-batch reactors (L-6).

## D-012 Preliminary gate-to-gate LCI (2026-11-19)
Decision: `lca/lca.yaml` with `boundary: cradle-to-gate` so that the purchased inputs stay open
gaps, as maleic-anhydride-1. Allocation: `shares` equal to the mass shares of the three silane
products (Me2SiCl2 0.870875, the MeSiCl3 cut 0.075477, the light silanes cut 0.053648), the
exported MP steam at share 0 (no burden, no credit). The shares are written out instead of
`method: mass` so that the steam can carry share 0 in the same allocation.
Linked in lca/mappings.yaml: the methyl chloride to chloromethane-1's product (kg for kg) and the
MP and LP steam drawn as heat delivered (steam-heat). Gaps in lca/lca.yaml, each naming the
activity it should connect to: silicon (then no library producer; linked since, see the amendment below),
copper, electricity and cooling water (the Atlas build links these two through the shared
lci/mappings.yaml), the brine of E-304 (refrigeration at 243 K from an electric
vapour-compression unit, as acetyl-chloride-1 leaves its brine), and the three waste
treatments: the residue (incineration of a chlorinated organosilicon liquid), the spent contact
mass (copper recovery or landfill) and the vent (the site's thermal oxidiser). No direct emission in normal operation: the vent is a waste treatment,
and fugitives, tank breathing and dust are recorded exclusions.
The consumer tert-butyldimethylsilyl-chloride-1 (feed:SILF) names Me2SiCl2 from the direct
process as its open gap; linking it to this entry is that entry's own change (a follow-up).
Amendment (2026-12-03, process-library#672): the silicon feed:SIF is linked in the Atlas LCI to
the new producer silicon-metal-1 (product:MGSI, refined lump of 99.27 wt% Si) at its Si content
(`content: {component: SI, fraction: 0.992705}`, ADR 0043): this flowsheet counts pure Si, so the
build links 1.0073 kg of silicon metal per kg of Si. The grade fits: SRC-1 asks for at least
98 % Si. The milling to 100 to 150 um stays this plant's electricity allowance (D-009); the
silicon's Fe, Al and Ca (0.73 wt%) are still not in this balance (D-001).

## D-013 C-402 and C-403 stage by stage: both refluxes were below the minimum (2027-01-02, process-library#3130)
The library's minimum-reflux screen (#1885) flagged both columns: C-402's reflux of 15 against a
screened minimum of 31.5, C-403's 93.6 against 129.6. Both defects are real.

Decision: C-402 at reflux 38.8 on 80 stages, the feed on stage 26; C-403 at reflux 144.5 on 180
stages, the feed on stage 70. Both are 1.2 times the minimum found here (ASSUMED factor, as D-008
had). Stages are equilibrium stages with the total condenser (stage 1) and the reboiler counted.
The pressure stays 200 kPa(a), and so do the splits of D-008.

Method: `cheme run scripts/silane_columns.py`, a check script (library ADR 0069). It solves the
component, equilibrium and energy balances of every stage together by Newton's method, with the
feeds and cuts of the flowsheet and the enthalpies of scripts/balance.py. The liquid and the gas
are ideal (K = Psat/P): no property package of core covers the chlorosilanes (L-4), and no
activity-coefficient parameters were made up. The specification is the cut's flow with, for C-402,
2 % of the Me3SiCl in the bottoms and, for C-403, the product's 0.49 wt% MeSiCl3. The minimum is
the reflux that 300 (C-402) or 600 stages (C-403) need with the best feed stage.

Feed state: both feeds are liquids at their bubble point at the column's own 200 kPa(a) (S14 the
condensed overhead of C-401, S16 the bottoms of C-402), so q = 1.00. The screen's known defect, a
subcooled feed, does not apply. For C-403 it erred the other way: S16's stated 366.5 K is the
rounded value of 366.45 K, and the screen read it as a saturated vapour (q = 0). That is why its
129.6 is above the 118 that Underwood gives with q = 1. The 200 kPa(a) it took from a product
stream is the pressure D-008 states.

Relative volatility of MeSiCl3 to Me2SiCl2: 1.116 at 363 K and 1.112 at 366.5 K, the ratio of the
vapour pressures of SRC-14. SRC-3's 1.17 was measured on vials at room temperature (SRC-13). The
same vapour pressures give 1.18 at 298 K, so the two agree: the pair is close to ideal, and the
volatility falls with temperature. D-008 had used a room-temperature value about 65 K too low for
the column. The difference is large because the minimum reflux goes with 1/(alpha - 1).

| | C-402 | C-403 |
|---|---|---|
| former reflux | 15 | 93.6 |
| what it reaches, on 300 or 600 stages | 49 % of the Me3SiCl overhead instead of 98 % | bottoms of 98.0 wt% Me2SiCl2 instead of 99.5 % |
| Underwood's minimum, volatilities from the top's to the bottom's temperature | 30.9 to 35.8 | 113.8 to 118.0 |
| stage-by-stage minimum | 32.3 | 120.4 |
| reflux needed on fewer stages | 42.9 (60), 39.2 (70), 37.1 (80), 35.8 (90) | 147.9 (140), 138.2 (160), 132.6 (180), 129.1 (200) |
| design | 38.8 on 80 stages | 144.5 on 180 stages |
| what it reaches | 98.7 % of the Me3SiCl overhead | 99.7 wt% Me2SiCl2; the cut 91 wt% MeSiCl3 |
| overhead vapour | 179 kmol/h | 645 kmol/h |

The stages are chosen so that the design still meets the specification when one input is less
favourable. The vapour-pressure fits are extrapolated by 20 to 40 K at 200 kPa(a), which is the
main uncertainty. On the design's stages C-402 needs a reflux of 34.8 with the
Landolt-Boernstein Antoine fits (also extrapolated), 36.3 with the Ambrose-Walton
corresponding-states correlation and 37.4 with a pressure drop of 0.25 kPa per stage (ASSUMED).
C-403 needs 144.5, 110.3 and 138.8. The first equals the design's reflux, so C-403 has no margin
left in that case.

Check against a measured column: SRC-12's 100-stage column without solvent (reflux 80, 1 atm) left
0.97 wt% MeSiCl3 in the Me2SiCl2. The model gives 0.68 wt% at a stage efficiency of 100 %, 0.87 at
90 % and 1.18 at 80 %. The distillate rate is not stated and was set to give the measured overhead
temperature, so this supports the volatility but does not prove it. SRC-15's boiling points, 4.0 K
apart at 1 atm, fit the vapour pressures too. SRC-3's and SRC-12's 200 or more stages are for a
product sometimes below 500 ppm MeSiCl3; this design's 0.5 wt% needs fewer.

Effect: C-402's reboiler goes from 601.5 to 1481.8 kW and its condenser from 593.2 to 1473.5 kW;
C-403's from 3088.4 to 4751.1 kW and from 3255.9 to 4918.7 kW. The LP steam goes from 0.492 to
0.831 kWh and the cooling water from 1.072 to 1.412 kWh per kg of Me2SiCl2. No material flow
changes.

What the component separators still simplify: in the model C-402's cut takes 2.7 % of the MeSiCl3
and 0.12 % of the Me2SiCl2, where D-008 has 2 % and 0.2 %. That is about 4 kg/h of MeSiCl3 more
and 6 kg/h of Me2SiCl2 less, and it brings the cut closer to SRC-2's 7 % MeSiCl3 (3.7 against the
flowsheet's 2.8 wt%). The splits stay, as the shift is below 1 % of the MeSiCl3 and hardly changes
C-403's feed.

Rejected: keeping SRC-3's 1.17; fewer stages at a higher reflux (140 stages need 147.9 for C-403).
Open improvement: C-403 at 1 atm. The same 180 stages would need a reflux of 104.8 instead of
132.6, and its overhead at about 340 K would still condense on cooling water. It changes D-008's
pressure basis and the column's diameter, so it is a decision of its own. A wider set of
vapour-pressure data, to 370 K, would settle the margin.

## Method and dependency table

| step | status | basis |
|---|---|---|
| mass, component and element balances | done in cheme | cheme validate / process streams / propagate |
| reactor R201 (conversion on the silicon) | done in cheme, distribution ASSUMED | D-004, core ADR 0059 |
| cyclones and four columns (component separators) | done in cheme, splits ASSUMED for sourced cuts | D-006 to D-008, core ADR 0070 |
| silicon for 60 000 t/a, fresh methyl chloride for the bed's ratio | done in cheme (design specifications) | D-002, D-003, core ADR 0070 |
| methyl chloride loop | done in cheme (tear S2, Broyden) | D-003, core ADR 0060 |
| reaction shares from the crude distribution, methyl chloride per silicon | script | D-003, D-004 |
| reactor heat Q2 (solids, Me2SiCl2's formation enthalpy ASSUMED) | script | D-005 |
| V-302 flash, C-302's vent and E-304 (Raoult) | script | D-007 |
| Q1, Q3 to Q12, P1 to P3, bubble, dew and mixing temperatures | script | D-007 to D-009 |
| C-402 and C-403 minimum reflux, design reflux and stages (stage by stage, ideal liquid) | check script scripts/silane_columns.py | D-013 |
| R-201 diameter | by hand from the gas flow | D-010 |
| LCI inventory | done, most backgrounds unmapped | D-012 |

## Core features used (core 1.13.0)

- `reactor: conversion` with five parallel reactions on one solid key (silicon), two of them
  with two silicon atoms; `phase: solid` components.
- `recovery:` on CY202, C302 (three outlets), C401, C402 and C403 (component separators).
- `specs:` `rate` (annual target on S18, the copper following the silicon `with:` its ratio) and
  `mecl` (a mass ratio of S4's methyl chloride to S5's silicon), solved with the tear S2.
- `tears:` with `convergence` (ADR 0060); `cheme assess lca` with `allocation: shares` and waste
  `treatment`s.
- Not used: `cheme process props` and `simulate` (no package covers the chlorosilanes),
  `reactor-hazards` (batch only), `cheme chemistry thermo` for ideal-gas data (the reactor has
  no energy port, L-1).

## Core limits hit (each a candidate core issue)

- L-1: a conversion step's duty counts every inlet and outlet as an ideal gas: a gas-solid
  reactor with solid reactants (silicon, copper) cannot get its duty from core, so R201 has no
  energy port and its heat is the script's (D-005).
- L-2: no formation enthalpy of Me2SiCl2 in core's data sources (`chemicals` 1.5.2) or in the
  NIST WebBook: the main reaction's heat rests on an ASSUMED interpolation (D-005).
- L-3: no fluid-bed reactor model: no solids inventory, residence time, elutriation or contact-
  mass purge, and no rate law with adsorption terms (SRC-1's Voorhoeve form); the conversion,
  the distribution and the lumped by-product chemistry are inputs (D-004, D-010).
- L-4: no property package or column model for chlorosilanes: the four columns are fixed splits,
  their duties are the balance script's, and the reflux and stages of C-402 and C-403 come from
  our own stage model with an ideal liquid (D-013); the V-302 flash and the
  vent's methyl chloride are the script's Raoult calculations, and the C302 vent split is set to
  match them by hand; an extractive variant (SRC-3) cannot be modelled (D-001, D-007, D-008).
- L-5: a stream's `phase` takes vapor, liquid or two-phase only: the silicon, copper and spent
  contact mass streams (S5, S6, S8) carry no phase.
- L-6: no hazard screening for a continuous reactor (`reactor-hazards` screens batch and
  semi-batch steps); the runaway estimate is the script's adiabatic outlet (D-011).

## Stage gates

`cheme check --no-write --stage concept`: every concept gate passes except `layout-plot-plan`
(no plot plan; out of scope of this entry, as in maleic-anhydride-1). The concept stage is not
signed off.

## Open inputs
A formation enthalpy of Me2SiCl2 (or a measured heat of the direct reaction); a plant's methyl
chloride conversion per pass, superficial velocity, bed inventory and productivity; the real
by-product gas (methane, hydrogen, carbon); the copper, zinc and tin make-up and the contact-mass
purge rate; Me2HSiCl and SiCl4; the hydrocarbons' solubility in the methyl chloride (C302's ASSUMED 5 % of the ethane in the
distillate) and the real vent gas; vapour pressures of MeSiCl3 and Me2SiCl2 measured up to 370 K,
C-403 at 1 atm (D-013), and the benzonitrile extractive alternative; heat integration (the reactor's steam for
E-101 and the reboilers, C-403's condenser); the treatment of the residue (cleavage to
monosilanes) and the spent contact mass (copper recovery); the hydrolysis and HCl loop to
chloromethane-1; the receiving site of the steam; a TEA.
