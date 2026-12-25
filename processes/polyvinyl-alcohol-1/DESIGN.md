# Design decisions

Polyvinyl alcohol from vinyl acetate, library issue ChemE-as-Code/process-library#1153 (the
polyvinyl alcohol part; polyvinyl butyral is not covered). Concept stage: route and boundary,
design basis, a balanced flowsheet with BFD and PFD, column checks, preliminary LCI. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the YAML
files and in `scripts/balance.py`; this file keeps the reasons. Run of 2026-12-24 (cheme-as-code
1.17, no process simulator).

**Open sources only.** Everything comes from patents read on Google Patents, two open papers, the
open `chemicals`/`thermo` packages and the library's own files. No encyclopedia was used. Facts
are restated in our own words; no table, figure or text is copied. What no source gives is marked
ASSUMED.

## Source register

Google Patents prints no column or line numbers, so locators name the example or the topic of the
paragraph.

| id | source | locator and facts used | read | used in |
|---|---|---|---|---|
| SRC-1 | US 3,278,505 A, https://patents.google.com/patent/US3278505A/en | Example 1: 1035 parts vinyl acetate, 257 methanol, 0.245 azo initiator, two zones of 1.74 h, 50 % conversion, about 60 C at reflux. Description: 20 to 35 parts of methanol per 100 for medium viscosity, conversion usually up to about 50 %; methanol-vapour stripping column 62.5 C top, 70 C bottom; alcoholysis at 25 to 60 C; pressed cake 40 to 50 % solids; drying at 82 to 85 C under nitrogen; wash 4 to 7 parts per part of dry cake | the first 100 000 characters of the page | D-001, D-004 to D-007 |
| SRC-2 | US 6,054,530 A, https://patents.google.com/patent/US6054530A/en | Example 5 and the feed of the alcoholysis: 40 % polyvinyl acetate leaving the polymerisation, 38 wt% paste to the alcoholysis; vent condensate 67 % vinyl acetate and 33 % methanol | examples | D-005 |
| SRC-3 | US 4,948,857 A, https://patents.google.com/patent/US4948857A/en | description and examples: residual vinyl acetate below 0.07 wt% after stripping with methanol vapour, overhead recycled; slab 44 C for 12.5 min; reaction stopped with acetic acid in methanol; 35 to 65 C | the parts named | D-005, D-006 |
| SRC-4 | US 3,487,061 A, https://patents.google.com/patent/US3487061A/en | Example 1: 43.7 % polyvinyl acetate in methanol, about 0.6 % sodium methoxide, 25 C, about 98.5 % alcoholysis, neutralised with acetic acid, three methanol washes, dried at 75 to 80 C | Example 1 | D-003, D-006, D-007 |
| SRC-5 | US 12,065,517 B2, https://patents.google.com/patent/US12065517B2/en | Example 1: 30 % polyvinyl acetate, 0.01 mol caustic soda per mol, 40 C, 1 h, 93 mol% hydrolysed, dried at 105 C for 3 h, 0.89 % methanol and 1.32 % methyl acetate left | Example 1 | D-006, D-007 |
| SRC-6 | CA 1,211,893 A, https://patents.google.com/patent/CA1211893A/en | description: sodium methoxide at 0.57 to 0.76 %, water in the feed at most 1000 ppm, slab casting at or below 50 C, solids up to about 35 % on belt lines | description | D-005, D-006 |
| SRC-7 | National Bureau of Standards, J. Res. 44 (1950) 221, https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf | PDF page 3: heat of polymerisation of vinyl acetate 21.3 kcal/mol at 76.8 C (Tong and Kenyon 1947) | the page | D-004 |
| SRC-8 | Gustin and Laganier, Understanding vinyl acetate polymerization accidents, IChemE Symposium Series 144, https://www.icheme.org/media/10280/xiv-paper-30.pdf | 1036 J/g, measured 970 to 1221 J/g; stores of recycled monomer without inhibitor are the accident case; pressure of a bulk polymerisation above 40 bar possible; flash point -7 C; nitrogen blanket | the parts named | D-004, D-012 |
| SRC-9 | US 3,541,069 A and US 4,529,775 A, https://patents.google.com/patent/US3541069A/en and https://patents.google.com/patent/US4529775A/en | cake 45 to 55 % polymer, 0.4 % methyl acetate in the washed cake; alcoholysis at 45 to 60 C in 5 to 20 min, mother liquor 60 to 65 % methanol and 35 to 40 % methyl acetate, rotary dryer to at least 98 % solids | descriptions | D-006, D-007, D-008 |
| SRC-10 | Caleb Bell and contributors, `chemicals` 1.5.2 and `thermo` 0.6.1 (MIT), https://github.com/CalebBell/thermo | vapour pressures, heats of vaporization, heat capacities, formation enthalpies, ChemSep NRTL parameters of methanol/water, UNIFAC | used | D-006, D-008, D-009 |
| SRC-11 | azeotropes at 1 atm: US 4,543,164 A, https://patents.google.com/patent/US4543164A/en (methyl acetate/methanol 81.3 wt%, 54.0 C; methyl acetate/water 95 wt%, 56.1 C); University of Edinburgh azeotrope table, https://www.homepages.ed.ac.uk/jwp/Chemeng/azeotrope/MM.html (vinyl acetate/methanol 63.4 wt%, 58.50 C) | the patent's description; of the table only the line shown by a web search was seen, the page itself was not opened | see locator | D-005, D-008 |
| SRC-12 | US 5,292,804 A, US 2,671,052 A and US 5,770,770 A, https://patents.google.com/patent/US5292804A/en, https://patents.google.com/patent/US2671052A/en, https://patents.google.com/patent/US5770770A/en | recovery section: extractive distillation of methyl acetate with water is the prevailing method, with methanol to water 1:3 to 3.2 in a cited Soviet certificate; 50 to 75 wt% water in the column's liquid at 99 % recovery (another feed); methyl acetate hydrolysis has a small equilibrium constant and conventionally needs four towers | descriptions | D-008 |

Searched on 2026-12-24 and not found openly: the steam and power consumption of a polyvinyl
alcohol plant, its monomer consumption, and dated prices of polyvinyl alcohol and methyl acetate.

## D-001 Route and boundary (2026-12-24)
Decision: free-radical solution polymerisation of vinyl acetate in methanol; stripping of the
unreacted monomer with methanol vapour and its recycle; methanolysis with sodium methoxide on a
belt; milling, neutralisation, two-stage washing, centrifuging and drying; recovery of the
methanol, with methyl acetate as co-product. Boundary: cradle-to-gate; vinyl acetate, methanol,
sodium methoxide solution, acetic acid and water in; dried powder to the silos.
Reason: the continuous process of SRC-1 and the later patents; the polymer solution goes from one
reaction to the next without changing the solvent, which is also the alcoholysis reagent.
Rejected: emulsion or suspension polymerisation (a drying and re-dissolving step more);
polyvinyl butyral in the same entry (a separate process with n-butyraldehyde: left to the issue).

## D-002 Capacity (2026-12-24)
Decision: 50 kt/a of powder in 8000 h/a, 6250 kg/h, one line. ASSUMED: no open capacity was read.

## D-003 Degree of hydrolysis, and what the grade represents (2026-12-24)
Decision: 98.5 mol%, everywhere: the conversion of METH, the product's composition, the design
basis and the LCI. The polymer is carried as two lumps, vinyl acetate units (PVAC) and vinyl
alcohol units (PVOH); 98.5 % of the units in the product are PVOH.
Reason: the fully hydrolysed grade of SRC-4's Example 1, closest to the registry's definition of
`polyvinyl-alcohol` (the repeat unit of the fully hydrolysed polymer).

**`pvc-1`.** It buys 0.53 g per kg of PVC of suspending agents: two *partially* hydrolysed
polyvinyl alcohols and a cellulose ether, lumped. This grade is not those. A partially
hydrolysed grade keeps more acetate: at 72 mol% (an illustration, not `pvc-1`'s specification)
a kg of polymer needs 1.54 kg of vinyl acetate instead of 1.93, 0.41 kg of methanol instead of
0.71 and gives 0.96 kg of methyl acetate instead of 1.63. Such grades also have another molar mass
and are made with less catalyst or a stopped reaction. The link is therefore a proxy that
overstates the raw materials before allocation by about a quarter; at 0.53 g/kg it is accepted.
The Tier 0 estimate it stands beside is fully hydrolysed too. In the built LCI database
`pvc-1` `feed:PVAF` links, with Atlas links preferred, to the market of polyvinyl alcohol (this plant
as its only supplier); the open-background variant keeps the shared entry's Tier 0 estimate.

**Against the stoichiometry of full hydrolysis**, kg per kg of product:

| | full hydrolysis | this plant | why |
|---|---|---|---|
| vinyl acetate | 1.954 | 1.900 | 1.927 per kg of 98.5 mol% polymer; the powder is 98.17 wt% polymer (1.892); purge 0.006 and monomer left in the paste 0.002 |
| methanol | 0.727 | 0.678 fresh, 0.730 with the catalyst's | methanolysis 0.694; in the methyl acetate 0.017, in the powder 0.013, purge 0.004, vent 0.002. The catalyst solution brings 0.042 and the neutralisation frees 0.011 |
| methyl acetate | 1.682 | 1.603 in 1.697 of wet product | 1.633 per kg of polymer times 0.9817 |

## D-004 Polymerisation (2026-12-24)
Decision: two stirred reactors in series at 333 K, boiling at atmospheric pressure under reflux;
35 parts of methanol per 100 of monomer; conversion 30 % and 50 % in total; residence 1.7 h each;
azobisisobutyronitrile at 0.024 parts per 100 of monomer.
Reason: Example 1 of SRC-1 (50 %, 1.74 h per zone, 0.0237 parts), with the methanol at the top of
its 20 to 35 range so that the second reactor stays stirrable (37 wt% polymer) and the overhead of
the stripper is close to what it can be (D-005). Stopping at 50 % limits branching and viscosity.
Heat of polymerisation: -89.1 kJ/mol at 349.95 K (SRC-7); SRC-8's 1036 J/g is 89.2 kJ/mol. It gives
Q1 = 1681 and Q2 = 1348 kW, less the heating of the cold feed in R-101, removed by the
reflux condensers.
Assumes: conversions are inputs. There is no rate law and no molar mass (L-1). Chain transfer and
side products are left out; acetaldehyde appears only from the residual monomer (D-006).

## D-005 Stripping and the monomer recycle (2026-12-24)
Decision: C-101 strips the paste with methanol vapour to 0.05 wt% vinyl acetate; liquid methanol
dilutes it to 38 wt% polymer (SRC-2). The overhead (58 wt% vinyl acetate, 41 % methanol) is
condensed and returns, less a small purge, to the reactor feed, so it carries the reactors'
methanol. No separation of the vinyl acetate/methanol azeotrope (63.4 wt%, 331.65 K) is needed:
the overhead lies on its methanol side and the reactors want the mixture. 0.3 % of the condensate
is purged to incineration, ASSUMED, against the build-up of volatile impurities.
Reason: residual monomer below the 0.07 wt% of SRC-3; monomer that stays consumes catalyst.
Check (`scripts/columns_check.py`): with the vapour the balance supplies, S06 at 383 kmol/h, eight
equilibrium stages reach 8.0 kg/h of monomer in the paste (design 15.6; seven leave 25.3). That
vapour is only 1.045 times the least, 367 kmol/h. **A very thin margin**: a detailed design would
use more vapour, at about 0.03 kWh of steam per kg for every 5 %. The script stops with an error if
no converged stage count up to 40 meets the target. A rigorous model of the column is open (I-7).
The sodium acetate that comes back with the recovered methanol leaves with the blowdown of the
vaporiser E-102, to the methanol recovery. Water in the paste is 0.09 wt%, below the 1000 ppm limit
of SRC-6 by only a tenth (I-3).

## D-006 Methanolysis and neutralisation (2026-12-24)
Decision: 0.015 mol of sodium methoxide per mol of acetate units (0.94 wt% on the
polyvinyl acetate, 0.36 wt% on the paste), 313 K at the inlet, adiabatic, 98.5 % conversion;
milling, then acetic acid equimolar to the catalyst.
Reason: SRC-5 uses 0.01 mol/mol for 93 mol%; SRC-3 allows 0.2 to 4 wt% of caustic soda on the
polymer, in which this dose, 0.70 wt% as caustic soda, lies; SRC-4 and SRC-6 state 0.6 to 0.76 % of
methoxide (basis not settled here). Temperatures there run from 25 to 65 C.
Heat: -6.7 kJ/mol, from formation enthalpies of the low-molecular analogue isopropyl acetate +
methanol -> isopropanol + methyl acetate (SRC-10). The belt warms by 12.7 K, to 326 K (53 C), a
few kelvin above the casting limit of SRC-6 and inside the 65 C of SRC-3; the heat of
swelling and gelling is left out. Residual monomer reacts to methyl acetate and acetaldehyde (-50.5
kJ/mol, 0.003 MW). Neutralisation -55.8 kJ/mol, ASSUMED.
Rejected: caustic soda (its water saponifies: sodium acetate instead of methyl acetate).

## D-007 Washing and drying (2026-12-24)
Decision: two counter-current reslurry and centrifuge stages with 1.4 kg of clean methanol per kg
of polymer, cakes of 50 wt% polymer (SRC-9: 45 to 55 %); rotary dryer with polymer to 378 K, closed
nitrogen loop with a condenser at 313 K; 1.5 wt% volatiles in the powder (SRC-5: 2.2 %, SRC-9: at
most 2 %). 0.2 % of the evaporated solvent leaves with the nitrogen purge, ASSUMED.
Reason: washing with methanol moves the methyl acetate and most of the sodium acetate to the mother
liquor; the powder keeps 0.33 wt% sodium acetate. SRC-1's 4 to 7 parts are for one wash; two
stages use less.

## D-008 Methanol recovery and the methyl acetate (2026-12-24)
**Methyl acetate is a co-product**, sold water-wet: 1.697 kg per kg of powder, 94.4 wt% methyl
acetate, 4.5 % water, 1.0 % methanol, 0.08 % acetaldehyde.
Reason: 1.6 kg per kg of polymer cannot be dropped, and as a co-product its flow, composition and
burden stay visible.
Rejected: hydrolysis to acetic acid and methanol, the usual alternative, which feeds a vinyl
acetate plant. The equilibrium constant is small, and the conventional layout needs four towers (SRC-12);
no open conversion and energy data good enough for a balance were read. It would bring back about
1.3 kg of acetic acid and 0.7 kg of methanol per kg of polymer, close the methanol balance
and add steam. The design basis would have to change with it (I-1).

**The azeotrope.** Methyl acetate/methanol boils at 327.15 K with 81.3 wt% methyl acetate, so no
simple column separates the mother liquor (30 wt% methyl acetate) into both:
1. C-201 takes the azeotrope side overhead at 75 wt% methyl acetate, short of the azeotrope, and
   methanol with 30 ppm methyl acetate at the bottom, with the sodium acetate.
2. C-301 is an extractive distillation with 6.0 kg of water per kg of methanol, fed below the
   top. Water holds the methanol back; the overhead is the wet methyl acetate, near its azeotrope
   with water (95 wt%, 329.25 K), which is why it is sold wet.
3. C-302 splits methanol from water; the water returns to C-301. 8 % of it is purged with the
   sodium acetate (8.6 wt%, 0.275 kg per kg) to the waste water plant, made up by 0.327 kg.

SRC-12's certificate uses about 3 kg of water per kg of methanol. Here that failed the 1.0 wt%
methanol specification in the model, so the ratio is twice as high; the steam of C-302 is the price
(I-2). The oxygen demand of the acetate in the waste water is about 67 g per kg (0.78 g per g).

**Model.** NRTL. Vinyl acetate/methanol and methyl acetate/methanol are fitted to the cited
azeotropes and reproduce them. Methyl acetate/water has no exact two-parameter solution: least
squares give 96.4 wt% at 327.5 K for a cited 95.0 wt% at 329.25 K. Methanol/water uses the ChemSep
parameters; the other pairs are ideal.

**Columns** (`scripts/columns_check.py`: equilibrium stages, constant molar overflow, 101.325 kPa;
stages include condenser and reboiler):

| column | lowest reflux | design reflux | ratio | stages | remark |
|---|---|---|---|---|---|
| C-201 | 1.41 | 1.7 | 1.21 | 30 | feed on 12 |
| C-301 | 0.42 | 0.7 | 1.66 | 18 | above 0.98 the reflux dilutes the water and the methanol specification fails; 84 to 96 wt% water in the extractive section |
| C-302 | 1.86 | 2.3 | 1.24 | 28 | feed on 18 |

C-301 repeated with UNIFAC gives 94.8 wt% methyl acetate, 4.9 % water and 0.3 % methanol: the
split does not hang on the compromise in the fit.

## D-009 Energy and utilities (2026-12-24)
Decision: LP steam 450 kPa(a), cooling water 298/308 K, no heat integration. Heat capacities of the
volatile components from SRC-10 near 330 K; polymers 1.5 kJ/(kg K) and salts ASSUMED. Pressures
ASSUMED.

| user | steam, kW | kWh/kg |
|---|---|---|
| E-102, methanol vapour | 3772 | 0.603 |
| D-201, dryer | 2419 | 0.387 |
| C-201 reboiler | 6143 | 0.983 |
| C-301 reboiler | 3386 | 0.542 |
| C-302 reboiler | 4566 | 0.731 |
| **sum** | **20285** | **3.246** |

Cooling is 23.7 MW, 3.80 kWh/kg. Power is 1200 kW, 0.192 kWh/kg, **ASSUMED** allowances: agitators
and paste pumps 150, belt and mill 150, centrifuges 300, dryer blowers 500, pumps 100 kW.

**Against the Tier 0 estimate** (`polyvinyl-alcohol-from-vinyl-acetate`, 3.0 kWh of steam and 0.3
kWh of power per kg, both assumed there): steam is 8 % higher and now follows from duties, 70 %
of it in the three columns; power is 36 % lower and is as much an assumption as before.
The agreement on steam is no validation, since one of the two figures is a guess and no measured
plant figure was found. Heat integration (C-302's condenser at 338 K cannot heat the other columns at
atmospheric pressure; pressure staging and the C-302 bottoms, Q14, against feeds could) is left open
(I-2). The larger difference is the allocation: Tier 0 puts everything on the polymer and lets the
methyl acetate go free (cut-off), this entry gives it 62.9 % by mass (D-010).

C-101 (heated by the methanol vapour itself) and the belt R-201 are adiabatic, so they have no utility
stream; `cheme assess lca` warns about both, and the balance closes without one.

## D-010 LCA and allocation (2026-12-24)
Decision: 1 kg of powder; mass allocation, 37.1 % to the polymer and 62.9 % to the wet methyl
acetate. Stated as a deviation in `lca/lca.yaml`: the library's rule needs a price ratio, and no
open dated price was found.
Reason: the reaction makes both together, so nothing can be subdivided. Per kg, a polymer and a
commodity solvent are ASSUMED to be within the factor of 5 below which the rule gives mass.
Consequence: **the allocation decides the result.** Unallocated, the polymer would carry 2.7 times
as much; economic allocation would lie between if the polymer is the dearer of the two per kg. `results.md` prints the unallocated case.
Links: `vinyl-acetate-1`, `methanol-1`, `sodium-methoxide-1`, `acetic-acid-1`,
`demineralised-water-1`; steam, electricity, cooling water and waste water by the shared entries;
the initiator (45.4 t/a) by a generic organic chemical; purge and vent by their carbon content.
Not counted, and recorded as such: fugitive and breathing emissions, dust, nitrogen, the
inhibitor of the monomer, plant construction. The shared waste water entry is for an average
effluent, so the treatment of this one is understated.

## D-011 No process simulator (2026-12-24)
DWSIM was **not run**. Polymer and salts are in every loop, and the checks of D-008 cover the three
polymer-free columns. A DWSIM model of C-301 and C-302 would be an independent check (I-2).
`scripts/balance.py` solves the plant and writes the flowsheet's numbers; core's
`cheme process propagate` computes the two polymerisation duties independently.

## D-012 Hazards (2026-12-24)
Concept-stage statement, no HAZOP.
- **Runaway polymerisation.** 1036 J/g (SRC-8). If all monomer present reacted adiabatically, the
  temperature would rise, with the heat capacities of D-009 and no evaporation, by about 350 K in the
  reactor feed, 260 K in the contents of R-101, 190 K in R-102 and 260 K in the recycled
  condensate. Boiling methanol and monomer temper this only while the condensers and the vapour path
  work. Loss of cooling or agitation, or an initiator overdose, therefore needs: reflux
  condensers on a secured cooling supply, an inhibitor shot with an independent way to mix it,
  initiator trip, and relief sized for two-phase flow. None is designed here.
- **Recycled monomer without inhibitor.** The vapour leaves its inhibitor behind; SRC-8 names such
  stores as the accident case, and bulk pressures above 40 bar as possible. V-103 and T-101 are kept
  cold (313 K and below), small and under nitrogen, with temperature alarm and inhibitor dosing;
  the recycle is not stored in a shutdown.
- **Flammables.** Vinyl acetate (flash point -7 C), methanol and methyl acetate everywhere, and
  acetaldehyde in traces: nitrogen on all tanks, belt, mill, centrifuges and dryer.
- **Dryer.** Solvent-wet combustible powder: closed nitrogen loop with oxygen monitoring.
- **Toxic and corrosive.** Methanol; sodium methoxide solution, which reacts with water.

## Limitations
- L-1: no rate law, viscosity or molar mass; the grade is defined by its hydrolysis only.
- L-2: polymer and salts do not take part in the phase equilibria; the stages of C-101 are optimistic
  for a viscous paste (I-7).
- L-3: all splits of the centrifuges, dryer and vaporiser are specified, not predicted.
- L-4: atmospheric pressure throughout the columns, no pressure drop.
- L-5: no off-grade product, start-up losses or tank emissions.

## Open items
| id | what | why it matters |
|---|---|---|
| I-1 | hydrolysis of the methyl acetate and return of the acetic acid to a vinyl acetate plant | the main alternative; changes the allocation |
| I-2 | independent simulation of C-201 to C-302, less extraction water, heat integration | 70 % of the steam |
| I-3 | water in the recovered methanol | close to the catalyst's limit |
| I-4 | open prices of polyvinyl alcohol and methyl acetate | the allocation rule |
| I-5 | an open plant figure for steam, power and monomer | no benchmark today |
| I-6 | a partially hydrolysed grade as a second case | what `pvc-1` buys |
| I-7 | rigorous model of the stripper C-101: column internals and stage efficiency on the viscous paste, non-ideal vapour-liquid equilibrium of vinyl acetate and methanol with the dissolved polymer | 8 ideal stages and a vapour margin of only 1.045 decide the residual monomer and the stripping steam |
