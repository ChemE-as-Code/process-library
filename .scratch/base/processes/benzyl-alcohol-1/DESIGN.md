# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Benzyl alcohol by continuous hydrolysis of benzyl chloride with soda solution, issue
ChemE-as-Code/process-library#154, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` with the core pin 1.13.0. The entry existed as a
Tier 0 manifest-only entry (PR #402, 2026-11-06: README, process.yaml and a hand-written LCI
dataset from EP 0 064 486 A1's Example 1). This upgrade keeps its route, its sources and its
reading of the example, adds the flowsheet that core solves and replaces the hand-written
dataset by the one `cheme assess lca --write` derives from the flowsheet (D-011 compares the
two). Templates: `vinyl-acetate-1` (structure, design specifications, balance-output script),
`biodiesel-1` (liquid conversion steps with heats of reaction and liquid heat capacities,
decanters and washes as component splits). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | EP 0 064 486 A1, R. K. Rantala, G. L. F. Hag (Eka AB), filed 1982-04-19: Method and apparatus for the hydrolysis of alpha-chlorinated toluene compounds, https://data.epo.org/publication-server/rest/v1.2/patents/EP0064486NWA1/document.html | description of Fig. 1: a reactor column with a washing zone (top), a hydrolysis zone and an extraction zone (bottom); benzyl chloride fed at the bottom of the hydrolysis zone, joined by toluene rising from the extraction zone; the hydrolysing solution fed at the top of the hydrolysis zone after being heated against the spent solution in the extraction zone's tubes and in a steam heater; cold water at the top washes, cools and partly dries the organic phase; a collecting tank at atmospheric pressure vents the CO2; a vacuum column takes toluene and unreacted benzyl chloride overhead to the toluene tank (First Product at the bottom); a second vacuum column gives the Second Product overhead and dibenzyl ether at the bottom; general ranges 100-180 C (120-150 preferred), 1-20 atm gauge, 0.8-1.2 parts solvent per part chloride, 5-25 % excess of the agent, 5-15 wt% solution; carbonates and bicarbonates preferred because they form less ether; product grades (First at least 99.0 wt% alcohol, at most 0.003 wt% chlorine, 0.04 wt% benzaldehyde, 0.90 wt% ether; Second at least 99.8 wt%, at most 0.003, 0.03, 0.01 wt%); solubility of benzyl alcohol in water 3.9 wt% at 20 C, in 15.7 wt% NaCl 1 wt% at 18 C. Example 1 (Table 1): 48.3 kg/h benzyl chloride, 48.3 kg/h toluene, 22.3 kg/h Na2CO3 (10 % molar excess, 10.9 wt%), water 183 kg/h to the hydrolysis zone and 60 kg/h to the washing zone, 145 C, 18 bar, conversion 99.90 %, ether 0.55 wt% of the alcohol, 90.7 kg/h crude with toluene to the first column, First Product 41.0 kg/h, Second Product 40.5 kg/h; Example 4 with NaOH: ether 5.80 %. Table 2: 1.19 kg benzyl chloride and 0.551 kg Na2CO3 per kg Second Product (Example 1). Table 3: 0.153 kWh/kg reactor column and 0.802 kWh/kg distillation (0.442 for the first column) per kg Second Product, pumping left out | read 2026-12-02 (EPO publication server: the text, and Tables 1 to 3 from their published images); patent, facts only | D-001 to D-008, D-011, benchmark |
| SRC-2 | US 5,750,801, H.-J. Buysch et al. (Bayer AG), 1998: Process for the continuous preparation of benzyl alcohol, https://patents.google.com/patent/US5750801A/en | prior art: batch and continuous alkaline hydrolysis, EP 0 064 486 among the continuous ones; its own route: continuous hydrolysis with water only (no base, HCl by-product), 94-96 % yield | read for the Tier 0 entry (2026-11-05), not reread; facts only | D-001 (rejected alternative), benchmark |
| SRC-3 | CS 216044 B1 (filed 1979, published 1982): Method of continuous preparation of benzyl alcohol, https://patents.google.com/patent/CS216044B1/en | batchwise production in stirred reactors and continuous in flow reactors; its own continuous cascade of 2-4 stirred vessels with soda solution at 90-150 C, yields 95.0-95.5 % (Examples 1, 2), 95.2 % with chlorobenzene as solvent (Example 4) | read for the Tier 0 entry (machine translation of Google Patents), not reread; facts only | D-001, benchmark |
| SRC-4 | IPCC (2006) Guidelines, Vol. 3, ch. 2, Table 2.1 and section 2.5 | 0.41492 t CO2 per t Na2CO3 on full release | read for the Tier 0 entry; facts only | D-006 cross-check |
| SRC-5 | processes/soda-ash-1, btx-1, chlor-alkali-1, benzoyl-chloride-1, benzyl-bromide-1, benzyl-chloroformate-1 (this library) | the feeds' producers (light soda ash; toluene from reformate extraction; chlorine and caustic); which entries buy or make benzyl chloride, benzotrichloride, benzyl bromide and benzyl alcohol | library, internal | D-001, D-003, D-010 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | formation enthalpies (kJ/mol): benzyl chloride (l) -32.5, benzyl alcohol (l) -160.7 (CRC), water (l) -285.825, CO2 (g) -393.474 (ATcT), Na2CO3 (s) -1130.7 (CRC); aqueous ions Na+ -240.1, Cl- -167.2, CO3 2- -677.1 (CRC, Thermodynamic Properties of Aqueous Ions); liquid heat capacities at 360 K (DADGOSTAR_SHAW, ZABRANSKY_SPLINE_SAT, HEOS_FIT); vapour pressures (HEOS_FIT, IAPWS, VDI_PPDS, WAGNER_MCGARRY, AMBROSE_WALTON) and heats of vaporization (HEOS_FIT, VDI_PPDS, DIPPR_PERRY_8E, MORGAN_KOBAYASHI); normal boiling and melting points (CRC organic table) | open-source packages queried 2026-12-02; single values, facts only, with their source; not open data (library ADR 0037); the underlying handbooks and correlations were not read here | materials, reactions, scripts/balance.py, the splits of V101, C201, C202 |
| SRC-7 | PubChem CID 1140 (toluene), section Solubility, https://pubchem.ncbi.nlm.nih.gov/compound/1140 | toluene in water 526 mg/L at 25 C (from HSDB) | read 2026-12-02 (PUG View); facts only | C101, V201 splits |
| SRC-8 | PubChem CID 7657 (dibenzyl ether, PUG REST), ChEBI (OLS) | formula C14H14O, InChIKey MHDVGSVTJDSBDK-UHFFFAOYSA-N, CHEBI:87411 | read 2026-12-02 | registry |
| SRC-9 | Ullmann's Encyclopedia of Industrial Chemistry, Benzyl Alcohol; Kirk-Othmer | - | not read (licensed): the likely source of plant consumptions and of the share of continuous against batch production | open input |

## D-001 Route and boundary (2026-12-02)

Decided: the continuous countercurrent hydrolysis of benzyl chloride with aqueous sodium
carbonate in a reactor column with toluene as inert solvent, then degassing and two vacuum
columns, as EP 0 064 486 A1 describes it (SRC-1): C6H5CH2Cl + 0.5 Na2CO3 + 0.5 H2O ->
C6H5CH2OH + NaCl + 0.5 CO2, with dibenzyl ether as the by-product. This is the Tier 0 entry's
route, kept: it is the main industrial route (hydrolysis of benzyl chloride with a base, SRC-2,
SRC-3) and the only open source found with a worked example of a whole plant's feeds,
by-product and energy is this one.

**Boundary: benzyl chloride is bought in.** Benzyl chloride comes from the side-chain
chlorination of toluene (toluene from btx-1, chlorine from chlor-alkali-1). That step is not
included here, for three reasons:
- it is a multi-output process in its own right: the chlorination runs on to benzal chloride
  and benzotrichloride and gives HCl, and a plant sells all three chlorides; inside this entry
  it would need an allocation that hides the co-products;
- benzoyl-chloride-1 buys benzotrichloride from the same chlorination (a gap there), so the
  chlorination belongs in its own entry, which would then link both consumers;
- no library entry models side-chain chlorination today (SRC-5): benzyl-bromide-1 brominates
  toluene with light (a bromination, not linked to this), benzoyl-chloride-1 buys
  benzotrichloride, benzyl-chloroformate-1 buys benzyl alcohol. Buying benzyl chloride keeps the
  boundaries of all four consistent: each buys its chlorinated toluene and leaves it a gap.

The boundary is otherwise the plant gate: soda ash (soda-ash-1), toluene make-up (btx-1),
process water, MP steam, cooling and chilled water and power from the site; the effluent to the
site's wastewater treatment, the residue to incineration, the vent to atmosphere.

Rejected:
- **Batch hydrolysis in stirred tanks** (SRC-1: 20-30 h per batch; SRC-3): the patents name
  continuous operation as the line of development, and no open source gives a batch plant's
  consumptions. Which share of today's output is batch is not known (SRC-9 not read).
- **Caustic soda instead of carbonate**: SRC-1's Example 4 (NaOH) forms 5.80 % dibenzyl ether
  against 0.35-0.55 % with carbonate or bicarbonate. Carbonate costs the CO2 (D-006) but keeps
  the yield.
- **The continuous stirred cascade without solvent** (SRC-3, 95.0-95.5 %): lower yield, more
  by-products; kept as the benchmark.
- **Hydrolysis with water only** (SRC-2, HCl as by-product, 60 % conversion per pass with a
  chloride recycle): another applicant's later route without a public energy figure; it would
  change the by-products (hydrochloric acid instead of brine and CO2). A candidate second
  route.
- **Benzaldehyde hydrogenation** and **benzyl alcohol as a by-product of toluene oxidation**:
  smaller routes, no open process data read.

## D-002 Capacity, product and operating hours (2026-12-02)

10 000 t/a of reagent-grade benzyl alcohol in 8000 h (1250 kg/h), ASSUMED: a normalisation
basis for the inventory, not an owner figure. The product is the Second Product of SRC-1: at
least 99.8 wt% with at most 0.003 wt% chlorine and 0.01 wt% dibenzyl ether. The model gives
99.98 wt% with 56 ppm dibenzyl ether, 36 ppm benzyl chloride (10 ppm chlorine) and 118 ppm
toluene (D-008). Benzaldehyde (at most 0.03 wt%) is not modelled.

## D-003 Feeds and their ratios (2026-12-02)

The benzyl chloride is a merchant chemical taken as pure (its benzal chloride, chlorotoluenes and
toluene not modelled). The soda ash (soda-ash-1) is taken as pure sodium carbonate. Every feed
but the toluene follows the benzyl chloride at SRC-1's Example 1 ratios, as followers of the
design specification `rate`:
- soda ash 0.46051 kg per kg of chloride: 10 % molar excess, 1.1 x 0.5 x 105.988 / 126.583
  (the example's 22.3 against 48.3 kg/h is 0.4617, the same within its rounding);
- its solution water 3.76428 kg/kg, for a 10.9 wt% solution (the example's 183 kg/h is 3.789);
- cold wash water 1.24224 kg/kg (60 against 48.3 kg/h).
The water is the site's process water. The toluene is solved separately (D-005).

## D-004 Reactions, conversion and heat (2026-12-02)

R101 is a conversion reactor with two reactions keyed on benzyl chloride (process/reactions.yaml
shows the arithmetic): 99.304 % of the inlet chloride to the alcohol (HYD) and 0.596 % to the
ether (ETH, written per mol of chloride as the overall stoichiometry), together the example's
99.90 % conversion with 0.55 wt% ether on the alcohol produced (SRC-1, Table 1). The
unconverted 0.10 % leaves with the organic phase, goes overhead in the solvent column and
returns with the toluene (D-007).

The heat of HYD, -10.67 kJ per mol of chloride, is calculated from the packaged formation
enthalpies with the salts as aqueous ions and the CO2 as gas (SRC-6). The hydrolysis itself
(chloride to alcohol with hydroxide) is about -65 kJ/mol, but the carbonate's conversion to
hydroxide and CO2 takes most of it back: the zone needs heat, not cooling (D-009). ETH's heat is
taken equal (no liquid formation enthalpy of dibenzyl ether in the package, ASSUMED); it is
0.6 % of the extent.

## D-005 Reactor column: zones, splits and the toluene loop (2026-12-02)

The column is one vessel; core has no reactive countercurrent column, so it is decomposed into
steps (L-3): the extraction zone's tubes (E101/E102, the soda solution heated by the spent brine),
the hydrolysis zone (R101, with the steam heater), the phase separation with the extraction of
the brine by the rising toluene (C101), the washing zone (W101) and the brine with the spent
wash water (M102). The zone runs at 418 K (145 C) and 1900 kPa(a), the example's 18 bar read as
gauge (ASSUMED: the description's ranges are gauge). The splits (`recovery:`) are ASSUMED design
specifications:

| step | split (share of each component's inlet) | checked against |
|---|---|---|
| C101 | to the organic phase: chloride, ether, CO2 all; alcohol 99.6 %; toluene 99.75 %; water and the salts none | the alcohol left in the brine (0.4 %, 5.1 kg/h, 0.063 wt%) keeps the organic phase at the example's First Product (41.0 kg/h, within its rounding); toluene dissolved in the brine at about its solubility in water (0.046 wt% against 526 mg/L, SRC-7) |
| W101 | to the washed organic phase: every organic, the CO2, and 1.92 % of the wash water | the crude to the first column holds 1.16 wt% water: SRC-1's 90.7 kg/h crude less the toluene, alcohol, ether and chloride of the balance leaves about 1.1 kg/h (1.3 wt%) |

The CO2 stays dissolved in the organic phase at the column's pressure until the degassing
(SRC-1 vents it there). The brine's alcohol extraction: SRC-1 states that the toluene extracts
the alcohol dissolved in the spent solution and that the solution is cleaned of organics before
it is drained, without a residual; 0.4 % is our reading of the example's flows. The organic
phase leaves the washing zone at 323 K (ASSUMED): the cold wash water takes 144 kW from it and
reaches 366 K, then joins the brine (D-009).

**Toluene loop.** The specification `toluene` sets the make-up S5 so that 1.0 kg of toluene
enters the column per kg of benzyl chloride (S20 against S1), the example's ratio (inside the
description's 0.8-1.2). The recycled toluene S19 is the tear stream (core ADR 0060); propagate
converges it with both specifications in two iterations. The make-up, 10.1 kg/h (8.1 g/kg),
replaces what leaves: 3.7 kg/h in the brine, 6.2 kg/h in the vent (D-006), 0.15 kg/h in the
product, 0.03 kg/h in the decanter water.

## D-006 Degassing and vent (2026-12-02)

The washed organic phase is let down to 110 kPa(a) in V-101 and its CO2 (258.6 kg/h, 0.207 kg/kg,
half a mole per mole of chloride) is vented (SRC-1). At 323 K the vent would carry its toluene
and water at their partial pressures (about 0.06 and 0.11 mol per mol), 6 % of the vent's mass
in toluene. A vent condenser E-103 on chilled water cools it to 278 K (ASSUMED): toluene
(1.24 kPa) and water (0.87 kPa) saturate it there (thermo 0.6.1 vapour pressures, SRC-6), so the
vent carries 6.2 kg/h of toluene (5.0 g/kg, 0.42 % of the toluene to V-101) and 0.85 kg/h of
water; the condensate returns to the crude. The condenser takes 16.6 kW (Q3, scripts/balance.py).

In the base case the vent goes to atmosphere. Its toluene, about 47 g/Nm3, is far above what a
European permit allows for a VOC vent; an end-of-pipe treatment (activated carbon with the
toluene recovered, or thermal oxidation) is a next-stage item. The LCI counts the toluene as
an emission to air (D-010), the conservative choice until the treatment is chosen.

The vacuum pumps' exhausts are a second toluene source of the same order. Air leaking into the
solvent column leaves its condenser saturated with toluene: 7.9 kPa at 313 K and 20 kPa(a),
0.65 mol per mol of air. At an ASSUMED 3 kg/h of air leakage that is about 6 kg/h of toluene,
as much as the degassing vent's 6.2 kg/h. The leakage is not known at concept stage, so this is
recorded as an emission exclusion with that order of magnitude (`vacuum-vents`, D-010), not as
an emission. An after-condenser on the pump or the same vent treatment would take most of it,
and the toluene make-up would rise by the same amount. The CO2 is
the carbonate's: the reacted part only. The excess carbonate (0.050 kg/kg) leaves in the brine;
if neutralised there, it would release about 0.021 kg/kg more. SRC-4's full-release factor on
all the soda fed gives 0.227 kg/kg, against 0.207 counted.

## D-007 Solvent column and decanter (2026-12-02)

The solvent column C-201 (column 17 of SRC-1) runs at 20 kPa(a) at the top, where toluene
condenses at 335 K on cooling water, and 25 kPa(a) at the bottom, where the First Product boils
at 432 K (thermo 0.6.1 vapour pressure, SRC-6); MP steam heats it. Split (ASSUMED): toluene
99.99 %, water and CO2 all, benzyl chloride 97 % and the alcohol 0.2 % overhead. The chloride
has a relative volatility of about 2.5 to the alcohol at 425 K, so 97 % is a modest column; it
keeps the First Product at 35 ppm chloride (10 ppm chlorine, the grade allows 30). The First
Product is 99.44 wt% alcohol with 0.55 wt% ether (grade: at least 99.0 and at most 0.90 wt%).
The overhead is decanted in V-201 at 313 K: 98 % of the water and 5 % of the overhead's alcohol
to a water phase (34 kg/h, to the effluent), toluene at its solubility (SRC-7); the toluene phase
(99.7 wt% toluene, 0.10 wt% chloride, 0.16 wt% alcohol, 0.05 wt% water) returns to T-201.

## D-008 Product column and residue (2026-12-02)

The product column C-202 (column 31 of SRC-1) runs at 5 kPa(a) at the top, where the alcohol
condenses at 390.2 K, and 7 kPa(a) at the bottom, where the residue (about 55 wt% alcohol, 45 wt%
ether) boils at 408 K (Raoult's law with thermo's vapour pressures, SRC-6). Split (ASSUMED): the
alcohol 99.34 %, the ether 1 % and every lighter component overhead. The bottoms then hold
15.2 kg/h (12.1 g/kg): SRC-1's Example 1 gives 41.0 kg/h First and 40.5 kg/h Second Product,
0.5 kg/h of bottoms with 0.23 kg/h ether, so 0.66 % of the alcohol stays in them, the share
taken here. The residue goes to hazardous-waste incineration in the base case (ASSUMED; SRC-1
leaves the ether's fate open, and a plant may sell it as a solvent or plasticiser).

Yield: the product holds 98.34 % of the theoretical alcohol of the chloride fed (SRC-1's Example
1: 98.2 % on its Table 1 flows). The losses are the ether (0.60 %), the alcohol in the residue
(0.66 %) and in the brine (0.40 %).

## D-009 Heat and power: every energy flow (2026-12-02)

R101's duty Q2, the reactor column's steam, is written by `cheme process propagate` from the
heats of reaction and the liquids' heat capacities (core ADR 0059), net of the feed pumps' power
P1: 262.6 kW (0.210 kWh/kg). It heats the soda solution from the 395.2 K it reaches in the
extraction zone's tubes, the benzyl chloride from 298 K and the toluene from 313 K to 418 K.
Every other duty and power comes from `scripts/balance.py` (balance-output contract, library
ADR 0027):

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 586.9 | the soda solution heated by the spent brine in the extraction zone's tubes, to 10 K below the brine entering them (ASSUMED approach) |
| Q2 | 262.6 | propagate: R101's conversion duty |
| Q3 | 16.6 | vent condenser E-103 to chilled water, the vent from 323 to 278 K (D-006) |
| Q4 | 449.7 | C-201's reboiler, closing its balance with Q5 |
| Q5 | 385.4 | C-201's condenser, reflux 1 (ASSUMED) at 335 K, the distillate subcooled to 313 K |
| Q6 | 339.2 | C-202's reboiler, closing its balance with Q7 (the feed enters at 432 K, hotter than the column) |
| Q7 | 367.0 | C-202's condenser, reflux 1 (ASSUMED) at 390.2 K |
| Q8 | 50.7 | product cooler E-201, 390.2 to 313.15 K |
| P1 | 9.3 | pumps into the reactor column to 2000 kPa(a), efficiency 0.6, drive 0.95 (ASSUMED) |
| P2, P3, P4 | 4.0, 9.5, 7.5 | soda conveying and agitator; C-201 and C-202 liquid-ring vacuum pumps (7.5, 5.5 kW) with their column pumps (2 kW each), ASSUMED |

The enthalpy basis: liquids at the constant heat capacities of process/materials.yaml from
298.15 K (the dissolved salts with almost none, the brine at its water's heat capacity), the heat
of solution of the soda (-26.6 kJ/mol, SRC-6) in the dissolving tank, the condensers at the
heats of vaporization at their temperatures (thermo 0.6.1, SRC-6). The script derives the
temperatures core does not (L-4): the soda solution after dissolving (S6 305.45 K) and after
the tubes (S7 395.23 K), the wash water (S12 366.0 K), the brine before and after the tubes
(S13 405.23 K, S14 336.48 K), the toluene to the column (S20 313.05 K) and the effluent (S25
336.37 K). The flowsheet takes them from the script; propagate's Q2 depends on S7 and S20, so
the script and propagate were run in turn until neither changed.

Per kg of product: 0.841 kWh of MP steam (reactor column 0.210, reboilers 0.631), 0.643 kWh to
cooling water, 0.013 kWh to chilled water, 0.024 kWh of electricity. Cross-check with SRC-1's
Table 3 (pilot, pumping left out): reactor column 0.153 kWh/kg (ours 0.210: our soda solution
reaches 395 K in the tubes, the pilot's approach is not stated), the two columns 0.802 kWh/kg
(ours 0.631; the first column 0.442 against our 0.360). The reflux ratios are not stated by the
source: at reflux 1.5 in both columns the columns' reboilers would match the pilot's within 3 % (0.778 against 0.802 kWh/kg).

## D-010 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case per kg of product (`cheme assess lca
--write`). In the Atlas LCI (`scripts/build_lci.py`) lca/mappings.yaml links the soda ash to
soda-ash-1 (as the Tier 0 dataset did), the toluene make-up to btx-1's reformate extraction (as
benzyl-bromide-1 does), the MP steam as heat (kWh) and the process water to the shared water
entry; the shared lci/mappings.yaml links electricity, cooling water and the effluent's
treatment through its proxies, and the vent's toluene to the shared biosphere entry `TOL`
(Toluene, air, unspecified; UUID from ecoinvent elementary flows 3.9 as shipped with bw2io
0.9.17, added in this change); it has no GWP factor, so it is listed, not counted in the carbon
footprint. The chilled water at 0 C links the shared entry `chilled-water` at the level that
serves it (library ADR 0049): the -15 C glycol brine of `utility-brine-minus-15`, because the
6 C chiller and the 1 C ice water are too warm for it (a 0 C level would charge it less; none
exists). The Atlas gap: the residue's incineration;
the benzyl chloride, a gap until 2026-12-03, links benzyl-chloride-1 (D-013). The vent's other
template components are 0 kg and declared "not a flow" in the study; the Atlas build still lists them as zero-amount gaps, as it does sodium-chlorate-1's. Not inventoried, with their order of magnitude: the vacuum pumps'
exhausts (about 6 kg/h of toluene from the solvent column's, D-006). The core study (`cheme assess lca`,
lca/gaps.csv) links no background at all, so there every feed, utility and waste is listed as
missing with the activity it should connect to. The vented CO2 (0.207 kg/kg, the carbonate's
carbon, mineral, counted as fossil as the Tier 0 dataset and chlor-alkali-1 count it) is the one
characterised emission. One product, no allocation: the residue and the effluent are wastes.

The effluent's salt (0.549 kg NaCl and 0.050 kg Na2CO3 per kg) passes the site's treatment to
surface water; it is recorded as an emission exclusion (`saline-discharge`), because the
effluent is a treated waste here, as benzyl-chloroformate-1 treats its saline liquor. The Tier 0
dataset counted both salts as dissolved solids to water: a difference of modelling, not of
amount.

Consumer link: benzyl-chloroformate-1 links its benzyl alcohol (feed:BNOH) to this entry; the
link now names `lca/dataset.yaml` and `product:BA` (it named the Tier 0 dataset), changed in the
same PR, with its DESIGN.md D-012 and its folder test. No other library entry consumes benzyl
alcohol (benzyl-bromide-1 rejected the route from benzyl alcohol and HBr, its D-001).

## D-011 What changed against the Tier 0 entry (2026-12-02)

Kept: the route, the boundary of the dataset (benzyl chloride bought in, soda ash from
soda-ash-1), the source and its reading (Example 1, the reagent grade as product), the CO2
reasoning, the benchmarks' references. The effluent's salt moved from an emission to water to
an emission exclusion: under the library's system model a waste to treatment without recovery
stays in the system as a technosphere exchange (docs/system-model.md, section 3), here the
wastewater proxy by mass, which does not carry the salt (D-010). Changed: the numbers now come from a balance that core
solves, the energy is split by user and calculated instead of read as one pilot figure, and
the flows the Tier 0 dataset left out (toluene, cooling, chilled water, the vent's toluene) are
in. Per kg of benzyl alcohol:

| exchange | Tier 0 (hand-written dataset) | Tier 2 (flowsheet) | why it changed |
|---|---|---|---|
| benzyl chloride | 1.1926 kg | 1.1901 kg | the Table 1 ratio against the flowsheet's own losses (98.34 % yield against 98.2 %) |
| soda ash | 0.551 kg | 0.548 kg | stoichiometric 10 % excess on the chloride, the source's Table 2 value rounded |
| process water | 6.00 kg | 5.96 kg | same ratios, on the flowsheet's chloride |
| toluene make-up | not counted | 8.1 g | the brine, the vent and the product carry it out (D-005) |
| MP steam | 0.955 kWh (pilot total, carrier read) | 0.841 kWh | reactor column 0.153 -> 0.210 (core's conversion duty), columns 0.802 -> 0.631 (reflux 1, ASSUMED) |
| electricity | 0.333 kWh (core's Tier 0 default) | 0.024 kWh | the pumps and vacuum pumps of the plant (ASSUMED drives) instead of a site-average default |
| cooling water | not counted | 0.643 kWh | the condensers and the product cooler |
| chilled water | not counted | 0.013 kWh | the vent condenser (D-006) |
| CO2 to air | 0.2073 kg | 0.2069 kg | the same stoichiometry on the flowsheet's chloride |
| toluene to air | not counted | 5.0 g | the vent at 278 K (D-006) |
| dibenzyl ether residue | 5.5 g ether + 12.8 g alcohol lost (one residual) | 12.1 g (5.5 ether, 6.6 alcohol) | the losses split by where they go (D-008) |
| effluent | 5.92 kg water (+ NaCl 0.551, Na2CO3 0.052 as emissions) | 6.48 kg brine to treatment (NaCl 0.549, Na2CO3 0.050, alcohol 4.1 g, toluene 3.0 g inside) | the stream as the flowsheet carries it; the salt as an emission exclusion (D-010) |

The Tier 0 dataset (`lca/datasets/benzyl-alcohol-continuous-soda-hydrolysis.yaml`) is removed:
no library process keeps both a flowsheet dataset and a hand-written one (as styrene-1 and
ethylbenzene-1 did on their upgrade); its facts stay this table's left column.

## D-012 Hazards (2026-12-02)

- **Benzyl chloride.** Toxic, corrosive, a lachrymator and a suspected carcinogen; it is pumped
  to 2000 kPa(a) into a column at 418 K. Closed handling, scrubbed tank vents and a
  corrosion-resistant column (hot chloride brine) are next-stage items.
- **Pressure and CO2.** The column holds 1900 kPa(a) to keep the CO2 dissolved; a loss of
  pressure or a hot spot releases it in the column. The degassing tank's vent must carry the
  whole CO2 (259 kg/h, about 130 Nm3/h) when the let-down valve opens fully; relief of the
  column and of V-101 is a next-stage item.
- **Toluene.** Flammable (flash point about 4 C); 1.5 t/h circulate, the vent carries 6.2 kg/h
  in the base case (D-006). Inerting of T-201 and V-101 and the vent treatment are next-stage
  items.
- **Thermal.** The reaction is mildly exothermic (-10.7 kJ/mol of chloride with the carbonate,
  D-004) and the zone needs heat; a runaway is not expected, but core's thermal screening needs
  kinetics (L-5), so it is reasoned, not screened. The hydrolysis with hydroxide alone is
  about -65 kJ/mol: a caustic route (rejected, D-001) would need cooling.

## D-013 Benzyl chloride linked to benzyl-chloride-1 (2026-12-03)

Decided: `feed:BCLF` links the Atlas producer benzyl-chloride-1 (`dataset: {path:
processes/benzyl-chloride-1/lca/dataset.yaml, product: "product:BNCLP"}` in lca/mappings.yaml),
the entry D-001 asked for, as its D-012 planned. Checked before linking:
- **Unit and basis**: both exchanges are kg of liquid benzyl chloride; the producer's dataset is
  per hour, the build scales it per kg of its product. No amount factor is needed.
- **Grade**: the producer's distillate is 99.86 wt% benzyl chloride (0.11 wt% toluene, 0.03 wt%
  benzal chloride; its D-002), above the at least 99.5 % of merchant benzyl chloride. S1 takes
  merchant benzyl chloride as pure (D-003), so this is the grade it stands for; the 0.14 wt% of
  impurities stay unmodelled here, as D-003 says.
- **State**: the producer stores it at 313 K and 300 kPa(a); S1 is taken at 298 K from storage
  and pumped to 2000 kPa(a) by this plant (D-005). Same phase, so no `properties_reason`.
- **Allocation**: the producer's dataset has two products and the acid; its D-009 gives the
  benzyl chloride 0.8923 of the burdens by mass (the benzal chloride 0.1077, the 32 wt%
  hydrochloric acid none), a recorded deviation from the hierarchy that the Atlas build applies.
  This entry takes that share as it is.

What changes: the Atlas LCI (scripts/build_lci.py) no longer reports `feed:BCLF` as a gap, so
benzyl alcohol reaches toluene (btx-1) and chlorine (chlor-alkali-1) through it, and
benzyl-chloroformate-1 through this entry. The core study (`cheme assess lca`) links no
background, so its per-kg results do not change; only the feed's `missing:` text and its
title (the flowsheet's BCLF block, the BFD and PFD rebuilt by `cheme process build`) do.
D-001's boundary stands: the chlorination stays outside this entry, now as a library entry of
its own.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1 (benzyl chloride), S2 to S4 (followers), S5 (toluene make-up), every other flow and composition | propagate: specs `rate` and `toluene`, R101, the six separators, the tear S19 | reactions.yaml, the splits, the targets, the follower ratios |
| Q2 | propagate: R101's conversion duty | R101's streams, their temperatures (S7, S20 from the script) or P1 |
| Q1, Q3 to Q8, P1 to P4, the temperatures of S6, S7, S12, S13, S14, S20, S25 | scripts/balance.py | any stream (rerun the script, then propagate, until neither changes) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with two design specifications, a feed's flow with followers and a ratio target
  (core ADR 0070)
- `recovery:` component separators on six steps (ADR 0070)
- `tears:` on the toluene recycle, converged with the specifications (ADR 0060)
- `reactor: conversion` with two reactions on one key, its duty from the heats of reaction and
  the components' `liquid_heat_capacity`, net of the power its other energy stream brings in
  (ADR 0059)

## Core limits hit (each a candidate core issue)

- **L-1** No column model for a continuous distillation: C-201 and C-202 are component splits,
  their reboiler and condenser duties hand-calculated from ASSUMED reflux ratios in the script
  (core issue #400 covers these duties).
- **L-2** No property package covers these liquids (an aromatic organic phase with water, a
  sodium chloride and carbonate brine): the liquids are at constant heat capacities, the salts
  with almost none, and the vapour-liquid checks (V101's vent, the columns' temperatures) rest on
  thermo outside core.
- **L-3** No model of a countercurrent reactive extraction column, and no liquid-liquid split
  from an activity model in propagate: the column is decomposed into a conversion step, an
  exchanger pair and component separators whose splits are read from the source's flows (core
  issue #46 covers the liquid-liquid extraction adapter).
- **L-4** Temperatures of mixers and of the exchanger pair are not derived by propagate: the
  script solves the dissolving tank, the washing zone, the mixers and the tubes' outlets, and the
  flowsheet takes them from it (core issue #399 covers adiabatic mixers on a liquid basis).
- **L-5** No thermal screening for a continuous conversion reactor without kinetics
  (`reactor-hazards` needs a rate law); D-012 reasons it instead.

## Open inputs

- A plant's consumptions and the share of continuous against batch production (SRC-9 not read).
- The reflux ratios and stages of both columns; the alcohol's residual in the brine.
- The vent's end-of-pipe treatment and the residue's fate (sale or incineration).

## Amendment 2026-12-03: btx-1 upgraded to Tier 2 (process-library#633)

btx-1's hand-written Tier 1 dataset (`lca/datasets/btx-reformate-extraction.yaml`) is replaced
by the dataset of its concept flowsheet. The toluene link in `lca/mappings.yaml` now names
`processes/btx-1/lca/dataset.yaml`, `product:TOLUENE`: the same product of the same route, kg for kg,
still a co-product by mass allocation; its stated grade is 99.86 wt% toluene with traces of benzene, xylenes and non-aromatics, taken as pure here as
before (btx-1 DESIGN.md D-011). This plant's own study does not read the link; `cheme assess
lca --check` is current.
