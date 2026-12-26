# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
N-Methyldiethanolamine (MDEA) from methylamine and ethylene oxide, issue
ChemE-as-Code/process-library#1449, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, column checks, equipment list and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets; the other
alkanolamines (DMEA, DEIPA and the like).

Requires cheme-as-code 1.17 (plant.yaml). Core solves the material balance (design specification,
three tears, a stirred tank on rate laws, component separators); `scripts/balance.py` derives the
reaction model from the patent and gives the temperatures and duties; `scripts/check_columns.py`
checks the reflux ratios. No process simulator was run (L-1).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | RU 2 380 354 C1 (Khimtek Engineering, priority 2008-05-06, granted 2010-01-27): method of producing N-methyldiethanolamine, https://patents.google.com/patent/RU2380354C1/en | description, claim and the table of Examples 1 to 10: water-free; a mixing reactor and a desorber at the same pressure; 1.5 to 2.0 mol methylamine per mol ethylene oxide, all recovered MMEA fed besides; 80 to 95 % of the ethylene oxide converted at 71 to 85 C, the rest at 125 to 145 C while the methylamine boils off and is condensed and returned. Example 8: ethylene oxide load 1.7 kg/(h L), 1.7 mol/mol, 85 C and 140 C, 10 atm, conversion 83 %, MMEA/MDEA/ethoxylated MDEA 63/35/1.3 wt% after the mixing reactor, MDEA/ethoxylated MDEA 94.6/5.4 wt% at the end, 1.08 kg/h of product per litre of both vessels | read (Google Patents; the table from the page image); patent, facts only | D-001, D-004, D-005 |
| SRC-2 | RU 1 783 771 C (GIPKh, filed 1990-09-17, published 1994-05-15), https://patents.google.com/patent/RU1783771C/en | description and the tables of its 12 examples: mixing reactor and desorber (at most 10 to 12 % methylamine left), then a methylamine, an MMEA and an MDEA column; vacuum down to 40 mmHg, bottoms 180 to 200 C, MMEA overhead near 95 C, MDEA near 165 C; MMEA as the ring liquid of the vacuum pumps, then recycled; a plant of 10 kt/a named; distilled yield of MDEA on ethylene oxide 86 to 95.6 % in its seven desorber runs that leave no ethylene oxide and at most 12.5 % methylamine; the older tubular process (130 C, 40 atm) 82 % | read (Google Patents; the tables from the page images); patent, facts only | D-002, D-005, D-006, the independent check of D-004, the benchmark |
| SRC-3 | US 8 674 140 B2 (BASF SE), https://patents.google.com/patent/US8674140B2/en | the water-free MDEA example: tubular reactor, 25 bar, 90 to 140 C, methylamine to ethylene oxide 1.7, below 1 ppm ethylene oxide at the outlet; methylamine column with 15 theoretical plates at 4 bar, bottoms about 225 C; the MDEA distilled in a dividing-wall column with 50 plates, bottoms not above 200 C | read (Google Patents); patent, facts only | D-001, D-006, D-009 |
| SRC-4 | JP 2000-204065 A (Mitsubishi Gas Chemical), Google Patents | water promotes the reaction; without it 77.8 % conversion after 1 h at 70 C with 9.1 mol methylamine per mol ethylene oxide, and at 120 C selectivities of 89.7 % to MMEA and 4.4 % to MDEA | read; patent, facts only | D-001, the kinetic check of L-4 |
| SRC-5 | US 7 977 513 B2 and US 8 415 502 B2 (Mitsubishi Heavy Industries); CN 116283617 B, Google Patents | water-promoted routes at 0.05 to 0.35 mol ethylene oxide per mol amine, for the mono adduct; the Chinese patent's background lists four MDEA routes and calls methylamine with ethylene oxide the most used | read; patents, facts only | D-001 |
| SRC-6 | US 4 119 670 A, Google Patents | ethylene oxide and ammonia release 23 to 26 kcal per mol of ethylene oxide (96 to 109 kJ/mol) | read; patent, facts only | D-007 (sensitivity) |
| SRC-7 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | ideal-gas formation enthalpies, kJ/mol: ethylene oxide -52.68 and methylamine -20.91 (ATcT), MMEA -198.00 (Yaws), MDEA -379.99 (API TDB); heats of vaporization at 298 K: 24.72, 23.93, 57.67; liquid heat capacities, molar volumes, boiling points, vapour pressures | open-source packages queried 2026-12-24; single values with their source, not open data (library ADR 0037); the underlying works were not read | materials, reactions, both scripts |
| SRC-8 | NIST Chemistry WebBook, N-methyldiethanolamine | heat of vaporization 71.5 kJ/mol at 422 K and 73.0 at 405 K | read; single facts | D-007 |
| SRC-9 | PubChem CID 109756, 8016, 7767 | identities of ethoxylated MDEA (CAS 68213-98-9), MMEA and MDEA | read | materials |
| SRC-10 | processes/methylamines-1, ethylene-oxide-1, ethanolamines-1, natural-gas-processing-1 and the Tier 0 activity `n-methyldiethanolamine-from-methylamine-ethylene-oxide` (lci/open/chemicals-feeds-w7.yaml) | product states; hazards of ethylene oxide (ethanolamines-1 D-009) | library, internal | D-003, D-009, D-010 |
| SRC-11 | Ullmann's Encyclopedia of Industrial Chemistry; Kirk-Othmer; a Russian paper on optimising the MDEA synthesis (cyberleninka, page did not load) | - | not read; nothing here rests on them | leads only |

## D-001 Route and boundary (2026-12-24)

Decided: methylamine and ethylene oxide react without water or catalyst in a cooled stirred reactor
at moderate temperature and pressure; the last of the ethylene oxide reacts in a hotter desorber
at the same pressure, where the excess methylamine boils off; methylamine and MMEA are recovered
and returned in full, and MDEA is distilled under vacuum (SRC-1, with the columns of SRC-2 and
SRC-3). The boundary is the plant gate: methylamine from methylamines-1, ethylene oxide from
ethylene-oxide-1, utilities from the site, the residue to incineration and the vent to the site's
scrubber.

Rejected:
- **Water-promoted reaction** (SRC-4, SRC-5, SRC-3's second example): water speeds the reaction,
  but it has to be evaporated and it makes glycols that boil near the products. The mono-adduct
  recipes run at far higher amine excess, which suits MMEA, not MDEA.
- **Water-free tubular reactor** (SRC-3: 25 bar, 90 to 140 C). A real alternative, safer in one
  respect: it leaves below 1 ppm of ethylene oxide and holds little of it (D-009). SRC-3 gives no
  composition or yield for it, so no balance could rest on it.
- **The older tubular process** at 100 to 130 C and 30 to 50 atm: 82 % yield (SRC-2).
- **Batch, two-step routes** (CN 116283617 B): suited to small volumes.

## D-002 Capacity (2026-12-24)

1000 kg/h of ethylene oxide, which gives 1261 kg/h of MDEA, 10.1 kt/a in 8000 h: ASSUMED, the
size SRC-2 names for a plant, used here as a normalisation basis for the inventory. Not a claim
about an existing plant.

## D-003 Feeds and product (2026-12-24)

Methylamine is methylamines-1's anhydrous product (315 K, 600 kPa(a)) and ethylene oxide is
ethylene-oxide-1's high-purity product (283 K, 400 kPa(a)), both at the state those entries give.
Their traces are not modelled: ammonia and dimethylamine in the methylamine would give other
amino alcohols, and the 15 ppm of water a trace of glycol. The product is 99.7 wt% MDEA
(0.25 wt% MMEA, 0.06 wt% ethoxylated MDEA), a result of the ASSUMED splits of D-006 and not a
sales specification.

## D-004 The reaction model (2026-12-24)

**Basis.** Example 8 of SRC-1. Of the runs with at least 1.5 mol/mol it combines a low share of
heavies with a high load; Example 10 makes fewer heavies (4.2 wt%) but at 2.0 mol/mol, with more
methylamine and MMEA to recycle. Only the facts of Example 8 that the model needs are kept, each
cited by name in `scripts/balance.py`; the patent's table is not reproduced.

**What the example implies.** The heavies are counted as one species, MDEA with one more ethylene
oxide (HE). With all MMEA returned, MMEA is formed as fast as it is used, so the final
94.6/5.4 wt% fixes the extents per kmol of ethylene oxide: 0.4902 (R1), 0.4902 (R2) and
0.0196 (R3). That is 0.786 kg of ethylene oxide per kg of MDEA before distillation losses. The
example's productivity, a separate number, gives 0.787 (`scripts/balance.py` prints both), so the
run is consistent with itself.

**Kinetics.** The share of the mixing reactor (83 % conversion, 63/35/1.3 wt%) leaves one unknown,
the amount of recycled MMEA, which the patent does not state. It is fixed by asking that MMEA and
methylamine compete for ethylene oxide in the desorber in the same ratio as in the reactor, with
the methylamine that the desorber's liquid can hold (Raoult's law). This gives 0.947 kmol of MMEA
recycled per kmol of ethylene oxide, and k2/k1 = 1.00 and k3/k2 = 0.075. The second-order rate
constants in `process/reactions.yaml` follow from the load of 1.7 kg/(h L). R101 is a stirred
tank on these rate laws, so the MMEA loop regulates itself: more MMEA in the recycle makes more
MDEA from it. With fixed selectivities the recycle would be undetermined.

**Result.** Core's solution repeats the example: 83.0 % conversion in R101, and per kg of pure
MDEA 0.795 kg of ethylene oxide and 0.276 kg of methylamine, against stoichiometric 0.7394 and
0.2606. The excess:

| kmol/h | methylamine | ethylene oxide |
|---|---|---|
| fed | 11.168 | 22.700 |
| in the MDEA sold | 10.553 | 21.107 |
| in the ethoxylated MDEA (residue 0.442, product 0.004) | 0.446 | 1.339 |
| in the MDEA lost with the residue | 0.107 | 0.213 |
| in the MMEA that leaves with the product and vent | 0.042 | 0.042 |
| methylamine vented | 0.020 | 0 |

**Independent check.** The distilled yield of MDEA on ethylene oxide is 93.0 %. SRC-2, another
company's work eighteen years earlier, found 86 to 95.6 % in its comparable runs.

**Balance tolerance.** Each step and block, total and by component, closes within 0.5 kg/h plus
0.2 % of its flow (`tolerance:` in the flowsheet); C, H, N and O over the plant close within
0.1 % (tests/test_mdea_1.py).

## D-005 Reactor, ripening and desorption (2026-12-24)

R-101 runs at 358 K and 1013 kPa(a) with 0.588 m3 of liquid, 7.2 minutes of residence time, and
releases 681 kW. Its content would boil at about 890 kPa(a) (Raoult's law), so it stays liquid
with a margin of only 0.12 MPa; a somewhat higher pressure is a cheap change for the next stage.
526 kW go to cooling water through an external loop, about 0.9 MW per m3 of liquid, too much for a
jacket: at 10 K of cooling the loop turns the content over about every 24 seconds, and its hold-up
is part of the reactor volume.

**Amine feed drum V-101 and P-101's suction** (corrected in review, 2026-12-24). The first draft let
the methylamine condensate (328 K) and the MMEA distillate (359 K, 5.3 kPa(a)) into a drum at
400 kPa(a). The mixture, 341 K, boils there at about 800 kPa(a) (Raoult's law): it would have
flashed and P-101 would have had no liquid. The two distillates also had no pump to lift them to
the drum. Now:
- E-103 condenses the methylamine and subcools it to 313 K, and E-105 cools the MMEA recycle from 359
  to 313 K, both on cooling water (298 to 308 K);
- P-104 lifts C-101's distillate from 400 and P-105 C-102's from 5.3 to 600 kPa(a); the condensate
  arrives at 1013 kPa(a) and the fresh methylamine at 600 kPa(a);
- V-101 runs at 500 kPa(a) under nitrogen, ASSUMED: below every inlet, above the content's bubble
  pressure.

The content is then at 312.5 K and boils at 356 kPa(a), or at 324 K at the drum's pressure. The
pressure is 1.4 times the bubble pressure, about 19 m of suction head before static head and
line losses. `scripts/balance.py` stops below 1.2 times, or when an inlet is not above the
drum's pressure. The fresh methylamine and the condensate, taken alone, boil at 550 to 600 kPa(a)
and would flash slightly on entry, so they enter below the liquid surface, where the MMEA takes
them up; at equilibrium the mixture is all liquid.

Rejected: a drum near 1000 kPa(a) without cooling (a hotter methylamine inventory at twice the
pressure, a pump for the fresh methylamine too, and little margin), and chilled water (not needed).
The heat moves from E-101 to E-103 and E-105, so the cooling water of the plant does not change.

V-102 is one vessel, modelled as two steps. R102 converts the remaining 17 % of the ethylene
oxide adiabatically, which warms the liquid to 403 K; D102 heats it to 413 K and flashes it at the
reactor's pressure. The flash (Raoult's law, so the split of `recovery:` is calculated, not
chosen) sends 75 % of the methylamine overhead with 2.8 % of the MMEA and leaves 6.9 wt%
methylamine in the liquid; SRC-2 asks for at most 10 to 12 %. Ethylene oxide is taken as fully
converted (SRC-3 reaches below 1 ppm); what would escape with the methylamine vapour returns to
R-101. The vapour condenses near 335 K on cooling water; 0.1 % is vented with the inerts to
an acid scrubber, ASSUMED.

## D-006 Columns (2026-12-24)

Splits are ASSUMED design specifications; temperatures are bubble points by Raoult's law.

| column | top / bottom, kPa(a) | top / bottom, K | split | heating, cooling |
|---|---|---|---|---|
| C-101 methylamine | 400 / 410 (SRC-3: 4 bar) | 302 / 491 | methylamine 99.99 %, MMEA 0.02 % overhead | HP steam, chilled water |
| C-102 MMEA | 5.3 / 7.5 (SRC-2: 40 mmHg) | 359 / 436 | MMEA 99.8 %, MDEA 0.3 % overhead | MP steam, cooling water |
| C-103 MDEA | 4 / 5 | 420 / 462 | MDEA 99 %, heavies 1 % overhead | HP steam, cooling water |

SRC-3 expects about 225 C (498 K) at the bottom of the methylamine column, 7 K from the value here;
SRC-2 has MMEA overhead near 95 C (368 K). C-103 leaves 1 % of the MDEA in the residue to stay
below the 200 C (473 K) of SRC-3. C-101's bottom is above that limit, as in SRC-3's own
design; the time at temperature has to be kept short.

**Reflux.** The minimum is calculated by `scripts/check_columns.py`, a declared check script that
CI runs: Underwood with the volatilities at the top, in the feed zone and at the bottom, and the
McCabe-Thiele pinch with the volatility varying along the column. It uses thermo's own vapour
pressures, not the fits of the balance script, and fails below 1.2 times the largest minimum.

| column | largest minimum reflux | design reflux | ratio | minimum stages (Fenske) | stages at design (Gilliland) |
|---|---|---|---|---|---|
| C-101 | 0.46 | 0.7 | 1.5 | 3.2 | 8 |
| C-102 | 0.16 | 0.5 | 3.1 | 3.8 | 8 |
| C-103 | 0.05 | 0.5 | 10 | 2.7 | 5 |

C-101 was first drawn at 0.5; the check showed it only 9 % above the worst-case minimum, because
its feed flashes on entry, so it was raised. SRC-3 gives its columns 15 and 50 to 60 plates: the
real product is made on colour and trace impurities (morpholines, glycol ethers), which are not
modelled here, so the stage counts above are a lower bound and the high ratios of C-102 and C-103
are kept for that.

## D-007 Heat and power (2026-12-24)

**Heat of reaction.** Liquid basis at 298 K: R1 -133.4 and R2 -126.9 kJ/mol from the formation
enthalpies of SRC-7 less the heats of vaporization, with 80 kJ/mol ASSUMED for MDEA at 298 K
(SRC-8 has 73.0 at 405 K; the package's estimate of 115 was discarded). Their mean, -130 kJ per mol
of ethylene oxide, does not depend on MMEA's value. R3 -90.5 is ASSUMED by analogy. No measured
heat for this reaction was found. SRC-6 gives 96 to 109 kJ/mol for ammonia; at 109 the reactor would
release 16 % less, 571 kW, and its cooling duty would fall by the same 110 kW. The higher
value is kept: it is the safe side for cooling and relief.

**Duties** (kW), all from `scripts/balance.py`, since `cheme process propagate` writes no duty
for a stirred tank and core has no column model. For R-101 `cheme process reactors` calculates
526.8 kW from the same data, 0.1 % from the script's value.

| stream | kW | what |
|---|---|---|
| Q1 | 526.4 | R-101 to cooling water |
| Q2 | 144.9 | desorber, MP steam |
| Q3 | 176.3 | methylamine condenser and subcooler, cooling water |
| Q4 | 225.6 | C-101 reboiler, HP steam |
| Q5 | 76.9 | C-101 condenser, chilled water |
| Q6 | 230.5 | C-102 reboiler, MP steam |
| Q7 | 503.8 | C-102 condenser (446.9) and MMEA recycle cooler E-105 (56.9), cooling water |
| Q8 | 302.9 | C-103 reboiler, HP steam |
| Q9 | 411.6 | C-103 condenser and product cooler, cooling water |
| P1 | 1.31 | amine feed pump, 500 to 1213 kPa(a) |
| P2 | 11.37 | ethylene oxide pump and cooling-loop pump |
| P3 | 20.6 | vacuum system and other pumps, 20.0 ASSUMED, and P-104 and P-105, 0.6 |

Per kg of product: 0.717 kWh of steam (0.298 MP, 0.419 HP), 0.026 kWh of electricity, 1.283 kWh to
cooling water, 0.061 kWh to chilled water. MMEA's 1.7 t/h recycle, evaporated in C-102 with
reflux, is the largest separation duty.

**Against the Tier 0 estimate** (SRC-10), whose energy figures were ASSUMED: steam 0.72 against
1.0 kWh/kg, electricity 0.026 against 0.05 kWh/kg, ethylene oxide 0.793 against 0.739 kg/kg and
methylamine 0.275 against 0.261 kg/kg. The energy is lower mainly because the plant is water-free,
the reaction heat preheats the desorber feed and C-101's hot bottoms flash into C-102; real
losses, start-ups and polishing columns are not in it. The raw materials are higher because Tier 0
is pure stoichiometry.

## D-008 Utilities (2026-12-24)

ASSUMED levels: MP steam 1500 kPa(a) (471 K), HP steam 4000 kPa(a) (524 K), cooling water 298 to
308 K, chilled water 280 to 287 K. HP steam is needed for C-101 (491 K) and, with only 9 K left on
MP steam, for C-103 (462 K). C-101's condenser at 302 K cannot run on cooling water; a pressure
near 600 kPa(a) would remove the chilled water but raise the bottoms to about 507 K, so SRC-3's
pressure was kept. R-101's heat (358 K) is too cold for any reboiler here.

## D-009 Hazards (2026-12-24)

Screening notes for the next stage, not a safety study; no HAZOP was done.

- **Accumulation and runaway in R-101.** 17 % of the ethylene oxide fed, 4.5 wt% of the content, is
  unreacted at any time. If cooling fails and both feeds stop, it reacts and heats the content by
  about 46 K to 404 K (core's `cheme process reactor-hazards`: 406 K); the content then boils at about
  2.2 MPa(a), twice the operating pressure. If the ethylene oxide keeps flowing without cooling, the
  heat of the full feed would carry it towards 580 K. So: trip the ethylene oxide on loss of
  loop flow, loop cooling, amine flow or agitation and on high temperature; set the design pressure
  or the relief for the cooling-failure case; keep the temperature high enough for the reaction to
  keep up with the feed, since a cold reactor accumulates more, not less.
- **Unreacted ethylene oxide entering a hotter vessel.** V-102 finishes the reaction 45 to 55 K
  hotter, without cooling except the boiling methylamine. A drop in R-101's conversion moves heat and
  pressure to V-102. This is the price of SRC-1's scheme; SRC-3's tubular reactor avoids
  it. Conversion in R-101 needs a direct measure (loop heat balance) and a trip.
- **Loss of cooling of the recycles.** Without E-103's subcooling and E-105, V-101's content would warm
  to about 342 K and boil at about 810 kPa(a), above the drum's pressure: P-101 cavitates and the
  amine flow to R-101 fails while ethylene oxide may still flow. Besides the trip on amine flow
  above, a high-temperature alarm on V-101 and a drum design pressure or relief for this case.
- **Ethylene oxide itself**: toxic, carcinogenic, flammable from 3 to 100 % in air, its vapour can
  decompose without air, and it polymerises on acids, bases and iron oxides (ethanolamines-1
  D-009). Storage and vapour spaces under nitrogen, no isolated liquid-filled lines, and protection
  against amine flowing back into the ethylene oxide line, where it would start the reaction in
  the feed tank: a positive pressure difference, two different check devices and an automatic
  shut-off.
- **Methylamine**: toxic, corrosive and flammable gas held as liquid at up to 1 MPa; copper alloys are
  unsuitable. V-101, V-103 and C-101 hold the inventory.
- **Vacuum columns** at 436 to 462 K with combustible amines: air leaking in is a fire hazard.

## D-010 Life cycle inventory (2026-12-24)

Gate-to-gate foreground per kg of product (`lca/`). One product, no allocation: MMEA is recycled
in full, and the residue and the vent are wastes. Methylamine is linked to methylamines-1
(`product:MMAP`), ethylene oxide to ethylene-oxide-1 (`product:EOP`), both steam levels to
steam as heat, the residue (0.067 kg/kg, 51 wt% fossil carbon) to incineration at the nearest
level, 45 wt%, and the vent (0.5 g/kg) to wastewater treatment as scrubber liquor. Electricity,
cooling water and chilled water are linked by the shared mapping. The new market for
`n-methyldiethanolamine` gives consumers this process instead of the Tier 0 activity; the first
one is natural-gas-processing-1, whose solvent make-up now links to it. The open background
variant had pinned that input to the Tier 0 activity; its target in the shared
`lci/mappings.yaml` is now the same market. The Tier 0 activity stays in the library.

Not counted: nitrogen for blanketing, the scrubber's acid, fugitive and storage emissions of
ethylene oxide and methylamine, the vacuum exhaust, NOx from the residue's nitrogen, start-up,
equipment. The fugitive ethylene oxide may matter for human toxicity and is an open item.

## Limits and open items

- L-1 No process simulator (DWSIM, Aspen) was run: the balance is core's own, the duties and flashes
  the script's. A rigorous column model needs measured equilibria (L-2).
- L-2 Raoult's law throughout, also for V-101's bubble pressure, where a deviation above it of more than
  40 % would use up the margin of D-005, and nitrogen dissolved in the feed is not counted. No binary
  equilibrium data for methylamine, MMEA and MDEA were found, and no property package of core covers
  them.
- L-3 Ethoxylated MDEA's boiling point, vapour pressure and heat capacity are estimates; it stands
  for all heavies. C-103's bottom temperature depends on them.
- L-4 The rate constants come from one run. SRC-4's water-free laboratory rate at 70 C, with much
  less amino alcohol present to promote the reaction, is some 40 times slower than the constant
  used at 85 C, of which the temperature explains only a factor of two or three. The balance does
  not depend on it, but the reactor volume does: it may be far too small and needs a kinetic study.
- L-5 By-products other than HE are not modelled: morpholines, glycol ethers, colour bodies. With both
  recycles closed they would build up in the MMEA loop, and a small purge may be needed.
- L-6 `cheme assess lca` warns that R102 has no utility (cheme.boundary-utility-unassigned). It is
  adiabatic by design: its heat warms the liquid that D102 takes, so nothing is missing from the
  inventory. Core reads that statement only from a simulation file, which this entry does not have.
- L-7 The splits, vent, vacuum power and pump efficiencies are ASSUMED (D-005 to D-007).
