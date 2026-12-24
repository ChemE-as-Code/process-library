# Design decisions

Isophorone diamine (IPDA, 3-aminomethyl-3,5,5-trimethylcyclohexylamine) from isophorone,
hydrogen cyanide, ammonia and hydrogen by way of isophorone nitrile (IPN), library issue
ChemE-as-Code/process-library#1440. Concept stage: route and boundary, design basis, a PFD with
closed mass and element balances, preliminary gate-to-gate LCI. One entry per decision: what was
decided, why, what was rejected, what it assumes. The numbers live in the YAML files; this file
keeps the reasons. Run of 2026-12-24 (cheme-as-code 1.17.0, DWSIM 9.0.5).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents and
single values from open packages. No licensed encyclopedia chapter was read. Facts are restated in
our own words; no table, figure or text is copied.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | US 5 254 711 A (BASF, priority 1992-02-07), continuous preparation of 3-cyano-3,5,5-trimethylcyclohexanone; Example 1 and description, https://patents.google.com/patent/US5254711A/en | stage 1: base case |
| SRC-2 | US 8 884 063 B2 (BASF, priority 2006-12-22), process for preparing IPDA; Examples 2 to 4 and description, https://patents.google.com/patent/US8884063B2/en | stage 2: base case |
| SRC-3 | US 8 877 976 B2 (Evonik), IPDA from IPN with cyanide present; description, Example 2, https://patents.google.com/patent/US8877976B2/en | by-products, cyanide in the nitrile, adiabatic temperature rise |
| SRC-4 | US 10 343 975 B2 (Evonik), IPDA purification in two columns, https://patents.google.com/patent/US10343975B2/en | diamine distillation: pressures, temperatures, reflux, loss |
| SRC-5 | US 12 829 525 B2 (BASF, 2026), IPDA purification; description, Example 6, https://patents.google.com/patent/US12829525B2/en | ammonia recovery pressures, sump limit, product limits, reflux 1.8, heat demand |
| SRC-6 | US 7 652 165 B2 (BASF), neutralisation of the crude nitrile, https://patents.google.com/patent/US7652165B2/en | why the base is neutralised before distillation; a sump point of the nitrile |
| SRC-7 | US 5 235 089 A (Hampshire), nitrile over a lithium cyanide catalyst, https://patents.google.com/patent/US5235089A/en; US 5 091 554 A (Degussa), over lithium hydroxide, https://patents.google.com/patent/US5091554A/en | by-products, caustic scrubbing of the vents; alternatives to sodium methoxide |
| SRC-8 | US 5 679 860 A (Degussa), https://patents.google.com/patent/US5679860A/en; US 6 011 179 A, https://patents.google.com/patent/US6011179A/en | rejected low-pressure hydrogenation in methanol |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), single values (library ADR 0037) | boiling and melting points, formation enthalpies, heat capacities, vapour pressures |
| SRC-10 | CoolProp, reference equations of state of ammonia and water | ammonia enthalpies, vapour pressure and density in scripts/balance.py |
| SRC-11 | R. Sander, Compilation of Henry's law constants (version 5.0.0), Atmos. Chem. Phys. 23 (2023) 10901, doi 10.5194/acp-23-10901-2023, as ammonium-hydroxide-1 records it: 0.59 mol/(m3 Pa) for ammonia at 298.15 K, temperature coefficient 4200 K. From https://www.henrys-law.org: hydrogen cyanide 0.11 and 5000 K, methylamine 0.89 with the 2600 K of another entry | check of the ammonia Henry's constant (D-006); C-203's condenser (D-007) |

## D-001 Route and boundary (2026-12-24)
Decision: two stages. (1) Isophorone + HCN -> IPN over sodium methoxide in excess isophorone.
(2) IPN + NH3 -> imine over titanium dioxide, then + 3 H2 -> IPDA over cobalt, in excess liquid
ammonia at 23 MPa. The boundary holds both reactions, the isophorone recycle, the hydrogen loop,
the ammonia recovery and the purification. Isophorone diisocyanate is out of scope.
Reason: SRC-1 and SRC-2 are continuous examples of one company with feed rates, conditions and
product analyses, so each stage has its own source and the two connect at distilled IPN.
Rejected: hydrogenation in methanol at 6 MPa (SRC-8: 92 to 96 % yield, lower than SRC-2's, and a
solvent loop); lithium bases for stage 1 (SRC-7: 89 to 96 % yield, a scarcer catalyst); storing or
buying IPN (it would cut the chain the issue asks for).

## D-002 Capacity, feeds and product (2026-12-24)
Decision: 20 kt/a of IPDA in 8000 h (2500 kg/h). ASSUMED, a normalisation basis: no open plant
capacity was used. Feeds in the grade and state of their library producers: isophorone-1 (taken as
pure), hydrogen-cyanide-1 (99.5 wt%), sodium-methoxide-1 (30 wt%), ammonia-1, hydrogen-1
(99.9 mol%, 2850 kPa(a)), chlor-alkali-1 (50 wt%). The site is ASSUMED beside the HCN plant.
Result: product 99.85 wt% IPDA. SRC-5 asks for at least 99.8 wt% and at most 500 ppm aminonitrile.

## D-003 Stage 1, cyanide addition (2026-12-24)
Decision: SRC-1's Example 1: 150 C, 2.0 mol of isophorone per mol of HCN, 0.62 mol% sodium
methoxide on HCN, a stirred tank followed by a tube, then 1.05 mol of phosphoric acid per mol of
base. 96.5 % of the HCN gives IPN.
Where the rest goes: the example leaves under 50 ppm HCN in the effluent (here 44 ppm) and reports
residue but not its make-up. ASSUMED: 3.45 % of the HCN to polymer, counted as the tetramer, and
0.6 % of the reacted isophorone (its yield is 99.4 %) to diisophorone, both named by SRC-7.
Differences from the source: 30 wt% methoxide solution instead of 15 wt% (the library's grade);
the pressure of 200 kPa(a) is inside SRC-1's range.
Neutralisation: a free base would split IPN back into HCN during distillation (SRC-6). SRC-6 also
warns that phosphate can crystallise and prefers a sulfonic acid; phosphoric acid is kept because
the base case used it (I-04).

## D-004 Nitrile distillation (2026-12-24)
Decision: three columns. C-101 (20 kPa(a)) takes off methanol, water and 98 % of the residual HCN;
C-102 (3 kPa(a)) returns the excess isophorone; C-103 (0.5 kPa(a)) distils IPN off the dimer, the
polymer and the phosphate. Splits ASSUMED.
C-101: water, the least volatile of the light ends, over isophorone has a relative volatility of 23
at the feed's 423 K (ideal; the ratio is higher at the top). Underwood's minimum for this pair is
1.89 kmol/kmol; the reflux is 3, 1.6 times it. The first version used 1.0 without calculating the
minimum, so the column could not have made its split. The change cost 19 kW of steam. The
overhead needs 16.8 kPa(a) to condense completely at 303 K and has 20 (ideal), a small margin.
scripts/balance.py requires every vacuum column to run at least 10 % above its minimum (ASSUMED).
Reflux 0.3 in C-102 and C-103 against calculated minima
of 0.07 and 0.11 (Underwood). The volatility of IPN over diisophorone, 10, is ASSUMED.
C-103's bottoms: what lowers the residue's boiling point is the nitrile left in it, because the
dimer is ten times less volatile and polymer, salt and acid do not boil. By Raoult's law, with the
salt counted as dissolved (the unfavourable case) and the polymer as its tetramer, the residue at
0.8 kPa(a) boils at 464.9 K with 11.5 kg/h of nitrile (24 mol%, 23 wt%). That is 20.6 K below the
steam of 2000 kPa(a) and under the 473 K sump of SRC-6, so the plant's one steam level stays.
The first version had 1 kPa(a) at the top, 3 kPa(a) and 463 K at the bottom and 5.0 kg/h of nitrile
in the residue. That residue has a bubble pressure of 0.40 kPa(a) at 463 K and would need 529 K at
3 kPa(a), above the steam (485.5 K).
Consequences: a top at 0.5 kPa(a) (the nitrile condenses at 413 K, above its melting point), an
ASSUMED 0.3 kPa over a short structured packing, and 0.46 % instead of 0.2 % of the nitrile lost.
Isophorone and hydrogen cyanide rise by 0.26 % and the residue from 44 to 51 kg/h.
This loss comes on top of SRC-1's yield, which is of distilled IPN.
Rejected: hot oil or higher-pressure steam for 529 K (56 K over SRC-6's sump); keeping the pressure
and leaving nitrile until 3 kPa(a) boils at 465 K (7 % of it lost); an extra thin-film
evaporator for the last 0.2 % (I-09).
Other bottoms: the same check on C-101, C-102 and C-203 (D-007) set S9 to 447.7 K at 24 kPa(a), not
432 K, and S11 to 467.0 K at 4 kPa(a). scripts/balance.py calculates these temperatures and requires
15 K to the steam (ASSUMED).

## D-005 Stage 2, amination and hydrogenation (2026-12-24)
Decision: SRC-2's Example 4: 30.5 mol NH3 and 17.7 mol H2 per mol of IPN, 230 bar, imination at
80 C over titanium dioxide, hydrogenation over cobalt beds with about 200 ppm(wt) sodium hydroxide
on IPN, fed as a 1 % solution. The example's product analysis (98.0 % IPDA, 0.4 % aminonitrile,
0.1 % bicyclic compound) is taken as the molar yield on IPN, ASSUMED.
The other 1.5 %: 0.8 % amino alcohol (SRC-5's crude holds about 0.7 wt%), 0.2 % amidine and 0.5 %
trimethylcyclohexylamine, ASSUMED shares of by-products that SRC-3 names.
Accounting: R-201 converts 95 % of the IPN to the imine (SRC-3's upper preferred limit) and all
by-products are counted on the 5 % that is left. This fixes the totals, not a mechanism.
Beds: adiabatic. SRC-2 holds its beds at 70, 90 and 145 C; here the ammonia carries the heat, as
in SRC-3. Calculated: 342 to 380 K, a rise of 37 K. SRC-3 measured 45 K with 35.4 mol NH3 per mol
of IPN. The calculated rise is lower because ammonia evaporates into the hydrogen; SRC-3's
hydrogen ratio is not known here, so this agreement is only rough. The outlet stays below the last
bed's 145 C, so full conversion is ASSUMED (I-01).
cis/trans: 72:28 in Example 4. SRC-2 gives 74:26 to 78:22 for commercial material; Example 3
reached 75:25 at a lower yield. The model does not distinguish the isomers (I-02).
Catalysts: 5 t each at 0.5 kg IPN per kg and hour (SRC-2: 0.1 to 5), 2 years of life, ASSUMED.

## D-006 Hydrogen loop and ammonia recovery (2026-12-24)
Decision: effluent cooled to 313 K; hydrogen separated at 22.7 MPa and recirculated (SRC-5 describes
this scheme); liquid let down to hydrogen-1's 2850 kPa(a), so that the dissolved hydrogen returns
through the make-up compressor instead of being lost. Purge for 2 mol% nitrogen in the loop, ASSUMED.
Splits of V-201 and V-202: a Peng-Robinson flash with the H2-NH3 and N2-NH3 parameters ammonia-1
fitted to measured solubilities (its D-060), extrapolated here to 313 K and to a liquid with 5 mol%
of organics and water. scripts/balance.py recalculates it and prints it against the flowsheet.
Ammonia: C-201 at 1800 kPa(a) condenses it with cooling water; bottoms at 453 K, under SRC-5's
185 C limit. C-202 at 700 kPa(a) strips the rest, and its vapour is recompressed to C-201. The
splits leave the dissolved ammonia in both bottoms: 6.9 and 0.79 kmol/h, against 6.97 and 0.81
calculated.
Dissolved ammonia: 453 K is above ammonia's critical temperature (405.56 K), so it has no
saturation pressure there and Raoult's law cannot be used for it. scripts/balance.py takes water by
Raoult's law and ammonia by Henry's law. Henry's constant is the infinite-dilution fugacity of the
same Peng-Robinson model, 6.6 MPa in water and 10.1 MPa in the diamine at 453 K, averaged in the
logarithm to 8.0 MPa in the bottoms' mixture (ASSUMED mixing rule). Check: in water at 298 K the
model gives 109 kPa, SRC-11 94 kPa. With either pure solvent's constant the bottoms would hold 5.2
to 9.1 and 0.63 to 1.00 kmol/h (I-07).
Correction: the first version extrapolated the saturation pressure to 453 K (23 MPa) and so left
only 2.03 and 0.32 kmol/h in the bottoms. The corrected splits raise the ammonia make-up by 3 % to
0.108 kg/kg, the stripper's reboiler from 66 to 219 kW, and the ammonia of the waste water from 1.7
to 4.0 wt%. A brine-cooled condenser keeps ammonia out of the vent.
Heat recovery: the effluent preheats the ammonia (E-201) and partly evaporates C-201's feed
(E-202, 0.89 MW). The hydrogenation feed needs no heater: the hot make-up hydrogen brings it to
342 K. Compression in three stages keeps discharges below 415 K.
Rejected: two stages (464 K discharge); condensing the ammonia by refrigeration.

## D-007 Diamine distillation (2026-12-24)
Decision: C-203 at 11 kPa(a) takes water and low boilers overhead to a decanter, with 1.1 kg of
organic reflux per kg of feed (SRC-4); C-204 at 8 kPa(a) distils IPDA at reflux 1.8 (SRC-5).
C-203's reflux on the molar basis of Underwood's equation: 1.1 kg/kg of feed is 3183 kg/h, or 21.8
kmol/h of water-free organics (146 kg/kmol, the make-up of S50), 1.17 kmol per kmol of overhead,
against a calculated minimum of 0.33: 3.5 times. The mass ratio, 9.0 kg per kg of overhead, is not
comparable with the minimum, because the overhead is 95 mol% water; the first version compared it.
Overhead condensation: with 13.4 kg/h of ammonia the overhead needs 15.8 kPa(a) to condense
completely at 313 K, but the condenser has 11. scripts/balance.py calculates the equilibrium with
an aqueous phase (water by Raoult's law; ammonia, methylamine and hydrogen cyanide by Henry's law,
SRC-11) and an organic phase (Raoult's law, vapour pressures by Clausius-Clapeyron from the boiling
point). 1.69 kmol/h (36.4 kg/h) stay vapour: 20.0 kg/h of water, 8.4 of ammonia, 7.0 of amines,
1.0 of methylamine and 0.09 of hydrogen cyanide, or 6 % of the water, 62 % of the ammonia and 91 %
of the cyanide. The first version called the whole overhead liquid.
Decision: V-204 separates this vapour (S57) and a liquid-ring vacuum pump, K-206, delivers it at
110 kPa(a) into the decanter V-203, where 15.8 kPa(a) is enough to hold everything in the liquid.
Its seal liquid is the decanter's aqueous phase, cooled. So the aqueous and the organic phase leave
with the flows they had, now by a route that can work. K-206 takes 9.3 kW at an ASSUMED isothermal
efficiency of 0.3 and its cooler 26 kW, 17 kW of which C-203's condenser no longer takes.
Rejected: burning the vapour with the off-gas (ammonia to NOx, 20 kg/h of water in the header);
colder condensation (chilled water for a 0.6 MW condenser); a higher column pressure (hotter bottoms,
away from SRC-4). Not counted: air leaking in, which raises the vapour load and
carries about 0.05 kg of ammonia per kg of air out of V-203 to the oxidiser (I-08).
Bottoms: S52 boils at 451 K at the ASSUMED 15 kPa(a), not at SRC-4's 441 K, which fits 11 kPa(a),
no pressure drop. The top's dew point with the organic reflux is 382 K, not 368 K. Together with
C-101's and C-103's changes this gives the duties of 608 kW (C-203) and 586 kW (C-204). C-204's bottoms
(460 K, 12 kPa(a)) lie between 8.5 and 15.7 kPa(a), the bubble pressures with the aminonitrile and
the amidine involatile and as volatile as the diamine.
The amino alcohol is the critical impurity: with the two boiling points the relative volatility is
1.52 and the minimum reflux 1.60 at 12 % slip, so 1.8 leaves a margin of only 12 %. A sharper split
needs more reflux. Splits ASSUMED; IPDA loss 0.4 % in all (SRC-4: 0.2 %, SRC-5: 0.3 %).

## D-008 Heats of reaction (2026-12-24)
No open value was found for these compounds; all are ESTIMATES by analogy, with the arithmetic in
process/reactions.yaml. Amination and hydrogenation: -216 kJ/mol with liquid ammonia (-236 with
gaseous), from cyclohexanone to cyclohexylamine and from two alkyl nitriles to amines. The cyanide
addition: -85 kJ/mol, ASSUMED between -111 (isobutene to pivalonitrile) and -42 (Joback).
Effect: R-101 gives 102 kW to cooling water. At -111 kJ/mol it would give about 210 kW; at -42 it
would need about 80 kW of heat. No feed figure depends on it.

## D-009 Properties, duties and utilities (2026-12-24)
No property package of core covers these amines with ammonia, water and hydrogen. Estimation
methods: liquid heat capacities by Dadgostar-Shaw; vapour pressures of IPN and IPDA through two
points each (materials.yaml); critical constants of IPDA by Joback. One HP steam level of
2000 kPa(a) (485.5 K), 18.5 K above the hottest bottoms (C-102, 467 K). Machine power is shaft power.
Independent checks of the main duties:

| duty | this plant | independent figure | difference |
|---|---|---|---|
| whole plant, energy in against out | 5805 kW | 5713 kW | -1.6 % |
| C-201 condenser | 2.72 MW | hand: 443 kmol/h x 1.2 x 18.3 MJ/kmol = 2.70 MW | under 1 % |
| C-203 and C-204 heat | 0.48 kWh/kg IPDA | SRC-5: 0.587 to 0.635; SRC-4: 0.548 per kg of crude (here 0.41) | 19 to 25 % lower |

The distillation heat is therefore probably too low: the patents' figures may include heat losses,
a higher internal reflux or a higher heat of vaporization than the 317 kJ/kg used. At SRC-5's upper
figure the plant's steam would rise by 0.16 kWh/kg, 9 % (I-03).
One possible reason: C-203's reflux is counted as water-free. If it held the 19 wt% water that
S50's ASSUMED split gives, C-203 would need about 340 kW more, and both columns together 0.61
kWh/kg, inside SRC-5's range. The water's solubility in this organic phase is not known.

## D-010 DWSIM run (2026-12-24)
Decision: DWSIM (Peng-Robinson) simulates the hydrogen loop and the make-up compressor, whose
streams hold only hydrogen, nitrogen and ammonia. The rest is excluded: DWSIM has no compounds for
the nitrile, the amines and their by-products, and stage 1 holds a salt, a base and a polymer.
The run filled no value; core's ideal-gas machines and scripts/balance.py give the plant's values.

| quantity | flowsheet | DWSIM | source of the difference |
|---|---|---|---|
| K-201, three stages | 169.7 kW | 171.0 kW | model choice: ideal gas against real gas |
| K-204 circulator | 5.3 kW | 5.7 kW | same; the gas at 23 MPa is less compressible than ideal |
| intercoolers E-204, E-205 | 105.5 kW | 108.4 kW | same |
| make-up suction S37 | 311.6 K | 309.2 K | same |

None is critical; size the machines and coolers on the higher value.

## D-011 Cyanide, wastes and LCI (2026-12-24)
Hydrogen cyanide handling: closed vents of stage 1 go to a dilute caustic scrubber (as SRC-7) and
the light ends, with 0.9 wt% HCN, to incineration. Neither the scrubber nor its liquor is in the
balance (I-05). C-101 and C-102 keep free cyanide out of the ammonia stage.
Cyanide forms again there: IPN splits off HCN (SRC-3), here about 820 ppm(wt) of the IPN, inside
SRC-3's 200 to 5000 ppm. ASSUMED: 95 % is hydrogenated to methylamine and 5 % leaves with the
reaction water, 0.10 kg/h or about 300 ppm(wt). This water is treated with alkaline hydrogen
peroxide before the biological plant (ASSUMED twice the stoichiometric peroxide, an LCI consumable).
LCI: every feed links to its library producer, except phosphoric acid (a shared proxy: the
library's producer makes another grade). Gaps: both catalysts. Not estimated: fugitive emissions,
tank breathing, NOx from burning nitrogen compounds.

## Core limits

- L-1 No shortcut column in `cheme process propagate`: duties from scripts/balance.py.
- L-2 No qualified property method for amines + ammonia + water + hydrogen: values above.
- L-3 A conversion step's adiabatic outlet with vapour-liquid equilibrium is not in core:
  R-201, R-202 and the effluent train from scripts/balance.py.

## Open items

- I-01 Full conversion at a 380 K outlet: kinetics or a last bed heated to 145 C as in SRC-2.
- I-02 cis/trans ratio of 72:28, below the commercial range SRC-2 gives.
- I-03 Distillation heat 19 to 25 % under the patents' figures: rigorous columns with measured
  vapour pressures and a measured heat of vaporization of IPDA, and the water that C-203's organic reflux dissolves.
- I-04 Phosphate crystallising in the nitrile columns; sulfonic acid as the alternative (SRC-6).
- I-05 Caustic scrubber for stage 1's vents, and its liquor.
- I-06 Reaction heat of stage 1 and the 380 K effluent could raise low-pressure steam.
- I-07 Ammonia dissolved in water and diamine at 453 K: a measured solubility instead of the
  Peng-Robinson Henry's constant.
- I-08 K-206: air leakage, its vent, and the hydrogen cyanide passing through the pump; the
  equilibrium of C-203's overhead rests on ideal liquids and an estimated amine vapour pressure.
- I-09 C-103's residue: measured boiling point, viscosity and thermal stability with the polymer and
  the phosphate; a thin-film evaporator to recover part of its nitrile.
