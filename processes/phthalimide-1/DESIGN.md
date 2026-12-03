# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Phthalimide by continuous reaction of molten phthalic anhydride with ammonia in an ejector and a
heated tube, issue ChemE-as-Code/process-library#161. The folder held a Tier 0 manifest-only
entry (README, process.yaml, a hand-written stoichiometric LCI dataset). This change upgrades it
in place to a concept-stage Tier 2 entry: design basis, balanced BFD/PFD solved by core, energy
balance, hazards and a preliminary gate-to-gate LCI regenerated from the flowsheet. Out of scope
here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0 with the core pin v1.13.0. Core models
what the route needs: a conversion step with its duty from a declared heat of reaction (core
ADR 0059), component separators with a specified split and a design specification (ADR 0070).
Templates: `phthalic-anhydride-1` (feed, conversion model, hand duties), `polyamide-66-1` (melt
reactions, hot oil, `scripts/balance.py` under library ADR 0027), `vinyl-acetate-1` (PR layout).
Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work. The `chemicals`, `thermo` and `CoolProp` Python packages were queried for single
values (library ADR 0037); the works behind them were not read and are named.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | BASF AG (1983) US 4,419,519, Continuous preparation of phthalimide, https://patents.google.com/patent/US4419519A/en | description: ammonia 1 to 1.1 mol per mol of anhydride (preferably 1 to 1.02); stage a, a mixer, preferably an ejector, at 135 to 300 C (preferably 240 to 270 C), 1 to 50 bar (preferably 2 to 10), 0.01 to 10 s, where 50 to 80 wt% of the anhydride reacts; stage b, a tube at 235 to 300 C (preferably 245 to 270 C), 1 to 30 m, 1 to 30 s; the melt separated from the vapours in a receiver, cooled on a drum or belt and flaked; the off-gas absorbed in water and the precipitated phthalimide isolated; the reaction is exothermic; technical anhydride (90 to 95 %) may be used; jacketed tube, ammonia line, stock vessel and pump. Example 1: 400 parts/h anhydride and 46 of ammonia, both at 260 C (ammonia at 4 bar), ejector at 3.5 bar, a 25 mm tube of 30 m at 265 C, 316 parts/h of melt (0.4 % anhydride) and 79 from the off-gas (99.6 %), 99.4 % of theory. Example 2: 715 parts/h anhydride and 82.5 of ammonia (260 C, 6 bar), ejector at 4.95 bar, a 100 mm tube of 10 m packed over 8 m at 265 C, 7.8 s, 1.27 m/s; 567 parts/h of melt and 142 from the off-gas, both 99.8 %, 99.8 % of theory; the off-gas after the receiver holds 0.2 % ammonia and 0.2 % anhydride (Example 1: 0.4 % each) | read (full text, Google Patents); facts only | D-001, D-004 to D-007 |
| SRC-2 | BASF AG (1977) US 4,001,273, Continuous manufacture of phthalimide, https://patents.google.com/patent/US4001273A/en | the countercurrent column variant: the melt down a column against ammonia, the off-gas washed with the anhydride melt; Example 1 at 1 mol per mol | read for the Tier 0 entry (route context), not re-read | D-001 |
| SRC-3 | Chemcess, Phthalimide: properties, reactions, production and uses, https://chemcess.com/?p=28683 (a secondary summary whose reference is Ullmann's, Phthalic Acid and Derivatives, doi:10.1002/14356007.a20_181.pub2, not read) | section 3: continuous processes are used industrially; the vertical packed tube at 250 to 280 C with excess ammonia, 98 % yield, 99 % purity, product by sublimation; the countercurrent column from about 150 C at the top to 270 C at the bottom, the melt flaked, the exhaust scrubbed; the urea route (130 to 160 C without solvent, CO2 and water released, more than 90 %; in solvents 95 to 100 %); o-xylene ammoxidation less common; LD50 oral above 5000 mg/kg, flash point 214 C, ignition 530 C | read (web page, 2026-12-02); facts only | D-001, D-009, benchmarks |
| SRC-4 | Ribeiro da Silva, M. A. V. et al. (2006) J. Therm. Anal. Calorim. 83, 533-539, doi:10.1007/s10973-005-7448-3 | phthalimide crystal: dHf(298.15 K) = -318.0 +/- 1.7 kJ/mol (static bomb calorimetry); sublimation 106.3 kJ/mol at 298.15 K | the paper was not read and could not be opened (paywalled; the independent reviewer of PR #586 could not open it either): the -318.0 kJ/mol is taken from the paper's abstract as library catalogues and a web search return it, the sublimation value from NIST WebBook (SRC-5); both to be confirmed against the paper | D-004, D-008 |
| SRC-5 | NIST Chemistry WebBook, SRD 69, phthalimide (C85416), phase change data, https://webbook.nist.gov/cgi/cbook.cgi?ID=C85416&Mask=4 | melting point 511.15 K (Cowley and Partington 1936); fusion 28.6 kJ/mol at 507.2 K by DSC (Cantor 1978); sublimation 106.3 +/- 1.3 kJ/mol (SRC-4) | read; US government data, facts only | materials, D-008 |
| SRC-6 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell, MIT), queried | phthalic anhydride: gas dHf -371.4 kJ/mol (CRC), solid -460.1 (CRC), melting point 404.55 K (OPEN_NTBKM), boiling point 558.45 K (CRC_ORG), heat of vaporization (DIPPR_PERRY_8E, 56.8 kJ/mol at 533 K), ideal-gas heat capacity (LASTOVKA_SHAW, an estimation), liquid heat capacity (DADGOSTAR_SHAW, an estimation; 258.0 J/(mol K) at 535.65 K), solid 160 J/(mol K) (CRCSTD); phthalimide: solid heat capacity (LASTOVKA_S), liquid (DADGOSTAR_SHAW; 271.4 at 535.65 K), ideal gas (JOBACK), vapour pressure (BOILING_CRITICAL on a Joback boiling point, 18.6 kPa at 538 K: an estimation); ammonia and water: ATcT gas dHf, Poling ideal-gas cp (`cheme chemistry thermo`) | queried; single facts (library ADR 0037) | materials, D-005, D-008 |
| SRC-7 | CoolProp 8.0.0 (MIT), queried | ammonia (Gao et al. 2020 equation of state) and water (IAPWS-95) enthalpies: liquid ammonia at 240.15 K, saturated vapour at 750 kPa(a) (289.04 K), gas at 513 and 533 K; water liquid at 298 and 313 K, saturated vapour at 373 K, gas at 533 and 538 K | queried; single facts | D-008, scripts/balance.py |
| SRC-8 | PubChem CID 6809, phthalimide, Solubility (HSDB, citing the Merck Index 1989, p. 1170), https://pubchem.ncbi.nlm.nih.gov/compound/6809 | 0.036 g/100 mL at 25 C, 0.07 g at 40 C, about 0.4 g at the boiling point | read (PUG View, 2026-12-02); facts only | D-006 |
| SRC-9 | processes/phthalic-anhydride-1 and processes/ammonia-1 (this library) | the products PAN (melt, 99.99 wt%, 433.15 K, 300 kPa(a)) and NH3 (refrigerated liquid, 99.98 mol%, 240.15 K, 110 kPa(a)) | library | D-003, D-011 |
| SRC-10 | processes/phthalimide-1 at ef715ff0 (the Tier 0 entry) | its dataset's yield, ratio, energy defaults and effluent residues | library | D-012 |

## D-001 Route and boundary (2026-12-02)

**Decided.** Keep the Tier 0 entry's route, coverage variant `tube-reactor`: molten phthalic
anhydride and gaseous ammonia at about 1 mol per mol, both at 260 C, mixed in an ejector and
reacted in a jacketed tube at 265 C and about 5 bar (SRC-1); the melt separated in a receiver
and flaked; the phthalimide that the reaction water carries off as vapour recovered by quenching
the off-gas in water, centrifuging, washing and drying, and added to the flakes. Continuous,
as both BASF patents and SRC-3 describe industrial practice.

Boundary: from the anhydride melt (phthalic-anhydride-1) and the refrigerated ammonia
(ammonia-1) at the battery limit to the flakes in the product hopper; bagging, storage and the
site's utilities outside; the filtrate to the site's wastewater treatment.

**Why.** Of the routes in coverage.yaml this is the one with an open, quantified source: SRC-1's
two examples give feeds, temperatures, pressures, residence time, the melt/off-gas split and
the purity of both products, enough to solve a balance without guessing the chemistry. The
Tier 0 entry's choice was sound and is kept.

**Rejected.**
- `countercurrent-column` (SRC-2, SRC-3): a column with the melt running down against ammonia
  and the off-gas washed with anhydride melt. It avoids the water quench, but its open example
  is a single run whose phthalimide leaves partly as flakes and partly in a washed off-gas sent
  on to another product, so its yield and ammonia use depend on how that share is counted; not
  enough to model it.
- `urea` (SRC-3): phthalic anhydride with urea at 130 to 160 C, releasing CO2 and water. A batch
  laboratory and small-scale route; it spends urea (itself made from ammonia and CO2) and
  releases its CO2, and no open source gives an industrial example.
- Batch melt processes (ammonia into a charge of anhydride): prior art in both BASF patents,
  replaced by the continuous ones.
- o-Xylene ammoxidation (SRC-3: less common): gives phthalonitrile or phthalimide mixtures; no
  open conditions.

## D-002 Capacity and product (2026-12-02)

**Decided.** 10 000 t/a of product in 8000 h (1250 kg/h), ASSUMED: a normalisation basis for the
inventory; no plant capacity was found in the open sources. The product is the mix of flakes
and recovered phthalimide, 99.8 wt% phthalimide with 0.2 wt% anhydride (SRC-1, Example 2); its
colour, ash and moisture are not modelled.

## D-003 Feeds (2026-12-02)

**Decided.** The anhydride is phthalic-anhydride-1's melt (433.15 K, 300 kPa(a), 99.99 wt%),
taken as pure; SRC-1 allows technical anhydride of 90 to 95 %, which would add its impurities to
the effluent and the product and is not modelled. The ammonia is ammonia-1's refrigerated
liquid (240.15 K, 110 kPa(a)), taken as pure; it is pumped to 800 kPa(a) and evaporated.

## D-004 Reaction: conversion, ratio, tubes (2026-12-02)

**Decided.** One reaction, C8H4O3 + NH3 -> C8H5NO2 + H2O, as a conversion step R101 that
converts 0.99624 of the anhydride, with 1.00349 mol of ammonia per mol of anhydride: both
computed by us from SRC-1 Example 2 (process/reactions.yaml header). The ejector's share of the
reaction (50 to 80 wt% in SRC-1) is lumped into R101; M101 only mixes. The reactor is two
jacketed tubes of 100 mm and 10 m in parallel, packed over 8 m, each at 0.88 of Example 2's
throughput (equipment list), so the conditions of the example carry over without a scale-up
step (ASSUMED that a 100 mm pilot tube stands for the plant's).

**Why Example 2 and not the midpoint of both examples (as the Tier 0 dataset took).** Example 2
is the larger, packed tube, closer to a plant, and its product purity is the one both products
share; Example 1 (25 mm, empty) converts less (0.9901 on the same basis). The Tier 0 dataset
took the yield "as obtained" (99.6 % midpoint) and counted the product as pure; here the
product's 0.2 wt% anhydride is in the balance, and the conversion is that of the pure
phthalimide.

**Heat of reaction.** -54.6 kJ/mol at 533.15 K on the phases in the tube (anhydride and
phthalimide liquid, ammonia and water vapour), derived from formation enthalpies (SRC-4, SRC-6,
SRC-7) and the phthalimide's fusion (SRC-5) (D-008; process/reactions.yaml). SRC-1 says only
that the reaction is exothermic. The value carries a band of about +/-10 %: building the liquid
anhydride from its solid (CRC dHf -460.1 kJ/mol, its heat capacity and a fusion enthalpy)
instead of from its gas less the DIPPR heat of vaporization gives about -50 kJ/mol, and the
organics' heat capacities are estimation methods. The phthalimide crystal's -318.0 kJ/mol rests
on SRC-4, which could not be opened (source register). Over that band R101's 124.9 kW moves by
about 12 kW, which lands on the tempered-oil cooler Q1 (cooling water) and does not change the
hot oil or steam the LCI counts.

## D-005 Receiver and flaking (2026-12-02)

**Decided.** The tube's outlet is let down into the receiver V101 at about 120 kPa(a) (ASSUMED;
SRC-1 does not give the receiver's pressure), held at the tube's 538 K on a hot-oil jacket. The
receiver's split is SRC-1 Example 2's: 0.79972 of the phthalimide to the melt (Example 1: 0.800),
and 0.42222 of the unconverted anhydride, which makes the melt's 0.2 wt%; the water and the
excess ammonia leave as vapour.

**Check.** At 120 kPa(a) the off-gas holds 16.6 mol% phthalimide, a partial pressure of
19.9 kPa, against thermo's estimated vapour pressure of 18.6 kPa at 538 K (SRC-6, an
estimation from a Joback boiling point): the patent's 20 % off-gas share is about what
equilibrium gives near atmospheric pressure, so the ASSUMED pressure is consistent with it. At
the tube's 480 kPa(a) far less would evaporate.

**Flaking.** The melt (melting point 511 K) is solidified and cooled to 323 K on a drum flaker
X101 on cooling water (SRC-1: a cooling drum or belt).

## D-006 Recovery of the phthalimide from the off-gas (2026-12-02)

**Decided.** The receiver's vapour is quenched in circulating water at 313 K (C-201, ASSUMED),
whose liquor cooler E-201 removes the heat; the phthalimide crystallises. A centrifuge F-201
separates and washes the cake with 0.10 kg of demineralised water per kg of anhydride fed
(0.5 kg per kg of dry cake, ASSUMED) to a cake of 15 wt% water (ASSUMED), and a contact dryer
D-201 on LP steam dries it; the dried phthalimide joins the flakes (M301). The patent counts
both as product (SRC-1).

- The filtrate dissolves phthalimide at 0.7 g per kg of water (SRC-8 at 40 C, read per 100 g of
  water): 0.066 % of the cake's phthalimide.
- The anhydride's share in the cake (0.1830 of the off-gas's) is set so that the recovered
  product holds Example 2's 0.2 wt%; the rest goes to the filtrate, where it is counted as
  anhydride although it hydrolyses to phthalic acid and forms ammonium salts with the excess
  ammonia (its heat not counted).
- All the excess ammonia goes to the filtrate (ASSUMED absorbed); the vent's share is an open
  input (D-010). SRC-1 measures 0.2 to 0.4 % ammonia in the off-gas before the absorption; the
  model's off-gas has 0.26 wt% (and 0.68 wt% anhydride against the patent's 0.2 %: the model
  takes the products' purities as binding, which leaves more anhydride in the vapour).
- The dryer's vapour (water only) is vented through a dust filter; the product's residual
  moisture is taken as none.

## D-007 Pressures and temperatures (2026-12-02)

Feeds at 533.15 K into the ejector, ammonia at 600 kPa(a), ejector at 495 kPa(a), tube at
538.15 K: SRC-1 Example 2. Pump discharges (700 and 800 kPa(a)), the tube's outlet at 480 kPa(a)
and the ammonia evaporation at 750 kPa(a) (289 K) are ASSUMED. Quench 313.15 K, flakes 323.15 K,
dryer vapour 373.15 K and product 353.15 K are ASSUMED; the centrifuge outlets (307.66 K) and the
product (329.16 K) are the script's adiabatic mixing.

## D-008 Energy balance and utilities (2026-12-02)

**Enthalpy table.** No property package of core covers phthalic anhydride or phthalimide (L-1).
`scripts/balance.py` holds one table of molar enthalpies on the elements at 298.15 K and
computes every duty core does not: phthalimide from its crystal (SRC-4) with its solid heat
capacity, fusion (SRC-5) and liquid heat capacity, its gas from the sublimation enthalpy;
the anhydride's liquid from its gas less the heat of vaporization; ammonia and water from
CoolProp (SRC-7). Two checks: the anhydride's liquid lies 25.1 kJ/mol above its solid at
298.15 K, about its fusion enthalpy; the phthalimide's implied heat of vaporization is 70.3
kJ/mol at 538 K. The heat capacities of the organics are estimation methods (SRC-6): the
duties are concept estimates.

**R101.** Core writes the tubes' duty from the declared heat of reaction (-54 574 kJ/kmol at
533.15 K) and the outlet's sensible heat over 5 K: 124.9 kW released; the script's table gives
the same within 0.01 kW. The patent's tube is jacketed; heat at 538 K can heat the feeds only to
below 538 K, so the design uses two oil circuits:

- a **tempered-oil circuit** (about 508/528 K, ASSUMED) cools the tubes' jacket, preheats the
  anhydride and the ammonia to 513.15 K (Q2 46.7 kW, Q3 22.6 kW) and gives the rest, 55.6 kW, to
  cooling water in its oil cooler (Q1, written by core as R101's duty less Q2 and Q3);
- a **hot-oil circuit** (593/573 K, a natural-gas-fired heater, ASSUMED) gives the feeds' last
  20 K (Q9 12.7 kW, Q10 2.1 kW) and the receiver's heat (Q4 48.5 kW: 33.5 kW to evaporate the
  phthalimide and anhydride of the off-gas and 15 kW of heat losses of the jacketed receiver,
  melt lines and tracing, ASSUMED). The hot-oil heater also heats both circuits at start-up.

An earlier draft of this entry ran one oil circuit at 593/573 K over the tubes and the users,
which netted the reaction heat against the heaters and the receiver (7.7 kW net); it was
rejected because the tubes at 538 K cannot heat oil to 573 K.

**Ammonia evaporation.** E-102 evaporates the ammonia (57.6 kW) on the quench liquor at about
313 K instead of steam, which also takes that heat off the cooling water: the quench's 190.6 kW
plus its pump's 4 kW less 57.6 kW leave 137.0 kW for the liquor cooler (Q6).

**Others.** Flaker Q7 141.5 kW (cooling water), dryer Q8 34.5 kW (LP steam 400 kPa(a)).
Electric power is an ASSUMED allowance per drive (P1 to P6: melt pump 1 kW, ammonia pump
0.5 kW, flaker 4 kW, quench circulation 4 kW, centrifuge 11 kW, dryer 5 kW; 25.5 kW in all),
the pumps' hydraulic power being below 0.1 kW; no open figure was found to check them. The
tempered oil's 55.6 kW could raise the dryer's LP steam (528 K oil, 417 K steam); not taken, so
the LP steam stays an import (conservative, an option for the next stage).

| per kg of product | kWh |
|---|---|
| hot oil (Q4, Q9, Q10) | 0.0506 |
| LP steam (Q8) | 0.0276 |
| electricity (P1 to P6) | 0.0204 |
| to cooling water (Q1, Q6, Q7) | 0.2672 |
| reaction heat recovered to the feeds (Q2, Q3) | 0.0553 |

## D-009 Hazards (2026-12-02)

- **Thermal.** The imidation releases 54.6 kJ/mol. Converted completely without cooling, the
  tube's feed would rise by about 178 K (on the products' heat capacity, about 307 J/(mol K) per
  mol of phthalimide and water); as 50 to 80 % reacts in the ejector already (SRC-1), the tube's
  share gives about 36 to 89 K on loss of the jacket's cooling, from 538 K to about 575 to 627 K,
  still below the tube's hot oil but with a vapour pressure rise of the anhydride (65 kPa at
  538 K, SRC-6) in a closed tube. No decomposition onset of the melt was found (open input).
  Core's screening does not run for this step (L-3); the estimate above is by hand. Next stage:
  the jacket's temperature control, a high-temperature trip on the ammonia feed, relief of the
  tube and receiver.
- **Ammonia.** Toxic and corrosive; refrigerated liquid at 240 K and gas at 600 kPa(a) and 533 K
  in a jacketed line. The ratio control holds 1.0035 mol per mol: excess ammonia goes to the
  quench and the filtrate, too little leaves anhydride in the product. The quench vent's ammonia
  is not quantified (D-010).
- **Melts and dust.** Phthalic anhydride melt (flash point about 425 K, SRC-6) and phthalimide
  melt (flash point 487 K, ignition 803 K, SRC-3) at 533 to 538 K, above both flash points:
  closed, traced lines, nitrogen-blanketed tanks (not modelled). Phthalimide and anhydride dust
  at the flaker, dryer and bagging can form explosive dust clouds (no open dust data read):
  filters and explosion protection are next-stage items. Phthalimide is of low acute toxicity
  (SRC-3: LD50 oral above 5000 mg/kg); phthalic anhydride is an irritant and sensitiser (its SDS
  to be read, open input).
- **Freezing.** The anhydride melt freezes at 404.6 K and phthalimide at 511 K: the receiver and
  the melt line to the flaker are hot-oil jacketed; a hot-oil failure freezes them (operability).
- **Hot oil.** 593 K hot oil and 528 K tempered oil above their flash points (fluid not chosen).

## D-010 Wastes and emissions (2026-12-02)

- Filtrate to the site's biological wastewater treatment with nitrification: 190.5 kg per t of
  product, with 0.84 kg ammonia, 1.79 kg anhydride (as phthalic acid and its salts) and 0.13 kg
  phthalimide per t.
- Dryer vapour: 35.3 kg water per t, vented after the dust filter.
- Not quantified (emission_exclusions in lca/lca.yaml): the quench vent's ammonia and the dust of
  the flaker, the dryer and bagging; the hot-oil heater's combustion (in its background).

## D-011 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` with `cheme assess lca --write`: the dataset `lca/dataset.yaml` is regenerated
from the flowsheet, per kg of product (99.8 wt%), unallocated (single product). In the Atlas
build: `feed:PA` linked to phthalic-anhydride-1 (`product:PAN`), `feed:NH3` to ammonia-1
(`product:NH3`), the hot oil as heat from natural gas, the LP steam as heat (lca/mappings.yaml);
water, power, cooling water and the filtrate by the shared lci/mappings.yaml (the filtrate by
mass: its ammonia and organic load is not counted, a known limitation of the shared entry). The
vent's ammonia, anhydride and phthalimide are zero in the model and remain as gaps (no
characterisation). The C, H, N and O balances close (`cheme assess lca --balance`).

No library process consumes phthalimide yet, and no plant maps it to a proxy, so no consumer is
linked.

## D-012 Tier 0 against Tier 2 (2026-12-02)

What changed against the Tier 0 dataset `phthalimide-pa-ammonia-continuous` (removed: no process
keeps both a flowsheet dataset and a Tier 0 one, as styrene-1 did), per t of product:

| | Tier 0 | Tier 2 | why |
|---|---|---|---|
| phthalic anhydride, t | 1.0107 | 1.0086 | Example 2's conversion with the product's 0.2 wt% anhydride counted, instead of the two examples' midpoint yield "as obtained" with the product counted pure (D-004) |
| ammonia, t | 0.1164 | 0.1164 | Example 2's ratio 1.0035 instead of the midpoint 1.002; the product's anhydride offsets it |
| electricity, kWh | 333.3 | 20.4 | core's Tier 0 site default replaced by the drives' allowances (D-008: pumps, flaker, quench circulation, centrifuge, dryer) |
| fossil heat, kWh | 555.6 | 50.6 hot oil + 27.6 LP steam | the default replaced by the energy balance: the reaction heat preheats the feeds (D-008) |
| cooling water, kWh | not counted | 267.2 | the flaker, the quench and the tempered oil |
| wash water, kg | not counted | 100.9 | the cake wash (D-006) |
| effluent, kg | 122.4 (reaction water) | 190.5 (filtrate) | the wash water added, part of the water leaves with the dryer vapour |
| ammonia to effluent, kg | 0.70 | 0.84 | the ratio |
| anhydride to effluent, kg | 4.04 | 1.79 | the product's anhydride now counted in the product |
| phthalimide to effluent, kg | not counted | 0.13 | its solubility (SRC-8) |
| water vapour to air, kg | not counted | 35.3 | the dryer |

Kept from the Tier 0 entry: the route and its source, the boundary from the melt and the
refrigerated ammonia, the ammonia link to ammonia-1, the benchmarks' references and their
independence rule. The anhydride, a gap at Tier 0, is now linked to phthalic-anhydride-1.

## D-013 Benchmarks (2026-12-02)

`benchmarks/nitrogen-organics.yaml` binds the new dataset by its new keys. The anhydride KPI
stays bound to SRC-3's 98 % tube yield (1.0272 t/t), the only open figure independent of SRC-1:
the dataset's 1.0086 is 1.8 % below it, a different variant (excess ammonia, sublimation) with a
lower yield. SRC-1's own range (1.0085 to 1.0127) is recorded but not bound, as it is the
dataset's source; the dataset sits at its lower end. Ammonia, electricity and heat keep
`no_open_reference`.

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| feeds S1, S4, S14 | design specification `rate` (core ADR 0070) | 10 000 t/a, Example 2's ratio, the wash ratio (D-002, D-004, D-006) |
| S9, Q1 | conversion step R101 (core ADR 0059) | conversion 0.99624, the heat of IMID, Q2 and Q3 (D-004, D-008) |
| S10, S12 | component separator V101 | Example 2's split (D-005) |
| S15, S16, S17, S18 | component separators F201, D201 | solubility, cake moisture, anhydride share (D-006) |
| Q2 to Q10, T of S15, S16, S19 | scripts/balance.py (library ADR 0027) | the enthalpy table (SRC-4 to SRC-7, D-008) |
| P1 to P6 | ASSUMED allowances | D-008 table |

## Core features used (core 1.13.0)

Conversion step with its duty from a declared heat of reaction at a temperature, and with other
energy streams (ADR 0059); component separators with a specified split; a design specification
with followers (ADR 0070); BFD/PFD generation; LCA dataset, balances and mappings.

## Core limits hit (each a candidate core issue)

- **L-1** No property package covers phthalic anhydride or phthalimide (`property_method` a
  placeholder), and core has no enthalpy of a solid or a melt with its fusion: the heaters, the
  receiver, the quench, the flaker and the dryer are the balance script's (library ADR 0027).
- **L-2** A stream's phase has no `solid` value: the flakes, the cake and the product (S11, S16,
  S18, S19) carry no phase.
- **L-3** `cheme process reactor-hazards` screens a conversion step only on ideal-gas data; a
  melt-phase step with a declared heat of reaction and liquid heat capacities (which core's duty
  already uses) gets no dT_ad. The thermal estimate of D-009 is by hand. Core issue
  ChemE-as-Code/core#402.
- **L-4** Propagate derives no temperature of a mixer or a separator with a wash (M301, F201):
  the script's adiabatic mixing gives them.

## Open inputs

- A decomposition onset of phthalimide and anhydride melts (TD24); relief of the tube and
  receiver; the jacket's control and trips (D-009).
- The receiver's real pressure and the off-gas share at plant scale; the quench vent's ammonia
  and dust; the product's moisture.
- Plant data for a phthalimide plant's energy (no open figure found, D-013).
- The SDS of phthalic anhydride and phthalimide; dust explosion data.
- LP steam for the dryer from the tempered oil (D-008).
