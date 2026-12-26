# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
4- and 2-chloronitrobenzene by mixed-acid nitration of chlorobenzene, issue
ChemE-as-Code/process-library#1525, the coverage item `chloronitrobenzenes`. Concept stage: design
basis, balanced BFD/PFD, equipment list and a preliminary gate-to-gate LCI. Out of scope here:
3-chloronitrobenzene and 1-chloro-2,4-dinitrobenzene as products, P&IDs, layout, HAZOP, TEA,
datasheets, a nitrator, crystalliser or column design.

Starting point (2026-12-25): library `main` (945aea21) with the core pin b20bbccd (1.17.0).
Pattern: `nitrobenzene-1` (adiabatic nitration with the acid reconcentrated). Requires
cheme-as-code 1.17 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work. All accessed 2026-12-25.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 6,586,645 B2 (Bayer, 2003), adiabatic nitration of chlorobenzene, https://patents.google.com/patent/US6586645B2/en | Example 1: 186 kg/h of 81 % sulfuric acid, 13.3 kg/h of 70.6 % nitric acid, 19.7 kg/h of chlorobenzene (7 to 8 % chloronitrobenzene in it), 40 C on mixing, about 180 s, 92 to 94 C out, heated to about 120 C and separated within 90 s; crude 8.97 chlorobenzene, 34.14 ortho, 0.87 meta, 55.83 para, 0.19 % dinitro. Claim 4: 1 to 1.3 mol chlorobenzene per mol nitric acid. Description: evaporator at 80 to 150 mbar and 145 to 165 C, cascade with tantalum, condenser sprayed with chlorobenzene | read; patent, facts only | D-001, D-004, D-005, D-009 |
| SRC-2 | US 6,794,549 B2 (Bayer), the same with phosphoric acid, https://patents.google.com/patent/US6794549B2/en | Example 3 (comparison, sulfuric acid only): 646.2 g of 81 % acid, 53.8 g of 65 % nitric acid, 68.7 g chlorobenzene, 40 to 94 C in 135 s, para/ortho 1.62; description: usual para/ortho about 1.95, phosphoric acid raises the ortho share | read; patent, facts only | D-004, D-009 (check) |
| SRC-3 | US 3,368,365 A (Phillips Petroleum, 1968), isomer separation by crystallisation and fractionation, https://patents.google.com/patent/US3368365A/en | eutectic at 14 C with 33.5 % para and 66.5 % ortho; para crystalliser, 200-tray column, second column, ortho crystalliser; para product 99.0 para/0.9 ortho/0.1 meta, ortho product 99.2 ortho/0.7 para/0.1 dinitro; purge 52 meta/47 para/1 ortho; column bottoms 14.7 para/81.5 ortho/3.7 dinitro; a batch still for the dinitro compound, which it calls explosive; about twice the para product circulates as crystals in the purifier | read (machine-made text); patent, facts only | D-001, D-008, D-009, D-010 |
| SRC-4 | Acceptance monitoring report of the chlorobenzene, nitrochlorobenzene and chloroethane projects of Zhejiang Runtu, provincial environmental monitoring centre (in Chinese), https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web1756/site/attach/-1/1707200831273347924.pdf | section 2.2.1: 30 kt/a of para, ortho and meta isomer; section 2.3.4.2, Table 2.6: per year (hourly rate x 7200 h) 21 742.56 t of 99 % chlorobenzene, 12 314.88 t of 98 % nitric acid, 156.96 t of 98 % sulfuric acid, 413.28 t of 30 % caustic soda; conversion up to 99.6 % (reactant not named); nitrous gases returned as dilute nitric acid; four isothermal stages, spent acid from 72 to 98 %; distillation first, then crystallisation | read (own translation); public report, facts only | D-001, D-004, D-011 (benchmark) |
| SRC-5 | Zeleznik (1991), J. Phys. Chem. Ref. Data 20, 1157, doi:10.1063/1.555899 | Table 7: heat capacity of the acid, partial enthalpy of its water (16.6 and 18.9 kJ/mol at 350 K, x 0.397 and 0.456), water activity | read; single values, facts only | D-005, D-009 |
| SRC-6 | `thermo` 0.6.1 and `chemicals` 1.5.2 (core's environment) | vapour pressures, melting points, heats of fusion and vaporisation, heat capacities, formation enthalpies | open-source packages; single values (library ADR 0037) | materials, D-008, D-009 |
| SRC-7 | PubChem CID 6945, 8489, 7474 (the isomers), 6952 (4-chloro-2,6-dinitrophenol) | identifiers; GHS classification of the para isomer (toxic by mouth, skin and inhalation, suspected mutagen) and its solubility in water | read; US government database | registry, D-006, D-010 |
| SRC-8 | processes/nitric-acid-1, sulfuric-acid-1, chlor-alkali-1 (this library) | strengths of the products | library, internal | D-003, D-011 |
| SRC-9 | US 5,090,965 A (melt crystallisation of chloronitrobenzenes) and DE 97013 C (distillation and crystallisation in turn), Google Patents | 99.0 % para after two crystallisation stages; para as light and ortho as heavy fraction | read; patents, facts only | D-001, D-008 (order of the volatilities) |
| SRC-10 | Ullmann's Encyclopedia of Industrial Chemistry, "Nitro Compounds, Aromatic" | - | licensed; **not used, no value taken**; route pointer of the issue only | nothing |

Not found openly: a measured relative volatility or vapour-liquid equilibrium of the isomers, a
plant's steam, power or water consumption, the nitrophenols formed from chlorobenzene, the
solubility of the isomers in the acid and in the wash waters, prices, a world capacity.

## D-001 Route and boundary (2026-12-25)
Decision: adiabatic nitration of a chlorobenzene excess with mixed acid in a tube nitrator (SRC-1);
spent acid reconcentrated under vacuum and returned; acid, alkaline and neutral wash; chlorobenzene
distilled off and returned; para isomer crystallised from the melt, its mother liquor distilled to
the ortho side of the eutectic, ortho isomer crystallised, three intermediate cuts returned (SRC-3).

| alternative | for | against, here |
|---|---|---|
| isothermal nitration in a stirred cascade (SRC-4) | in operation; colder | the heat goes to cooling water; the acid falls to 72 % and is raised to 98 %, more evaporation |
| phosphoric acid in the mixed acid (SRC-2) | more ortho isomer | another acid to concentrate; the para isomer is the main product here |
| distillation first, then crystallisation (SRC-4) | crystallisers see narrower cuts | the crude is already on the para side of the eutectic (62 % para), so crystallising first takes part of the para isomer past the columns. **Compare at the next stage** |
| distillation alone | no solids | about 20 % difference in volatility and the meta isomer between (D-008) |
| **3-chloronitrobenzene by chlorination of nitrobenzene** | the route to the meta isomer as a product | another process: named here, **not covered** (issue #1525) |
| **1-chloro-2,4-dinitrobenzene by further nitration** | same feed | another product and hazard: **not covered** (issue #1525) |

Boundary: from chlorobenzene, nitric acid, make-up sulfuric acid and caustic soda at the battery
limit to both molten isomers; effluents, meta-rich cut, dinitro residue and off-gas to treatment
outside. Flaking, storage and the destruction of the wastes are outside.

## D-002 Capacity and hours (2026-12-25)
2500 kg/h of para isomer, 20 kt/a at 8000 h/a, **ASSUMED**; for scale, SRC-4's plant makes 30 kt/a of
all isomers. SP-rate solves the nitric acid for it. The ortho isomer follows from the isomer
ratio: 1523 kg/h, 12.2 kt/a.

## D-003 Feeds (2026-12-25)
- Chlorobenzene taken as pure. No library process makes it.
- Nitric acid 60 wt%, the grade of nitric-acid-1, instead of SRC-1's 70.6 %. The extra water,
  about 400 kg/h, is evaporated from the circulating acid.
- Sulfuric acid 98.5 wt% (sulfuric-acid-1) only as make-up; caustic soda 50 wt% (chlor-alkali-1);
  demineralised water for the washes.

## D-004 Reactions (2026-12-25)
Decision: a conversion step on **one source's isomer shares, SRC-1 Example 1**, not kinetics.

| of the chloronitrobenzenes | wt% | |
|---|---|---|
| para / ortho / meta | 61.46 / 37.58 / 0.96 | SRC-1, its crude without the rest; para/ortho 1.635 |
| dinitrochlorobenzene | 0.21 | SRC-1 |
| nitrophenols, as 4-chloro-2,6-dinitrophenol | 0.05 | **ASSUMED**: no open figure for chlorobenzene |

99.6 % of the nitric acid converts: the upper figure of SRC-4's isothermal plant, which does not
name the reactant; applying it to the nitric acid is **ASSUMED**. SRC-1 does not state it. The rest
leaves with the evaporator vapour. SRC-1 fed chlorobenzene that already held 7 to 8 %
chloronitrobenzene of unstated isomers, which enters its shares.
SRC-2's comparison run gives para/ortho 1.62 at nearly the same conditions and calls 1.95 usual. At
1.95 the ortho product would fall to about 1280 kg/h for the same para isomer.

## D-005 Nitration loop (2026-12-25)
- Feeds in SRC-1's ratios: 1.09 mol chlorobenzene per mol nitric acid (SP-excess) and 4.71 wt%
  nitric acid in the mixed acid (SP-acid, which fixes the circulation). The mixed acid holds 75.6
  wt% sulfuric acid, as the example's feeds give.
- 40 C on mixing, 365.4 K (92 C) out, inside the example's 92 to 94 C; the effluent is heated to
  393 K by the circulating acid and separated.
- Evaporator at 10 kPa(a) and 421 K: 78.2 to 82.0 wt%. SRC-1 names 80 to 150 mbar and 145 to 165 C;
  SRC-5's water activity, extrapolated from 350 K, gives 10.1 kPa for 82 wt% acid at 421 K.
- Splits ASSUMED: all organics to the crude, which entrains about 0.5 wt% of spent acid. The isomers
  dissolved in the spent acid would return through the condensate and are not modelled. The
  entrained acid sets the make-up, 4.4 g per kg of product.
- Off-gas: only the nitric oxide of the nitrophenol reaction with some chlorobenzene. Nitrous gases
  from nitric acid decomposing at 393 K are not modelled.

## D-006 Washes (2026-12-25)
Three washes at about 340 K, above the crude's freezing point (317.9 K, ideal): the evaporator
condensate takes the acid, 1.0 wt% caustic soda the nitrophenols, 600 kg/h of demineralised water
the salts; the last water dilutes the caustic. Amounts and splits **ASSUMED**: waters leave with
about 0.1 wt% chloronitrobenzenes and 0.05 wt% chlorobenzene. PubChem gives the para isomer 225 mg/l
at 293 K; more is taken for the hot, not fully settled water.
Effluents: 1600 kg/h acidic (1.1 wt% sulfuric, 0.4 % nitric acid) and 615 kg/h alkaline (0.33 wt%
nitrophenols). The alkaline one is toxic to a biological plant and needs a destruction step first;
that step is not designed.

## D-007 Chlorobenzene column (2026-12-25)
Vacuum, 12 kPa(a) at the top, 443 K at the bottom; 99.8 % of the chlorobenzene and all water
overhead, reflux 1, ASSUMED. The decanted chlorobenzene (285 kg/h) returns undried.

## D-008 Isomer separation (2026-12-25)
Decision: SRC-3's scheme, its product, purge and column-end compositions used to set the component
splits. Recoveries follow from them and are checked against the eutectic (33.5 % para in para +
ortho, SRC-3), which no single crystallisation passes:

| | para crystalliser | ortho crystalliser |
|---|---|---|
| product, wt% | 99.0 para, 0.9 ortho, 0.1 meta | 99.2 ortho, 0.7 para, 0.1 dinitro |
| para in para + ortho of the mother liquor (ASSUMED; eutectic 0.335) | 0.40 | 0.26 |
| recovery per pass, % | 68.6 | 49.5 |
| most the eutectic allows, % | 76.2 | 64.8 |

- **C-201** takes both mother liquors: para, meta and light ends overhead (86 % para in para +
  ortho), ortho and dinitro at the bottom (15 % para). All meta overhead, ASSUMED.
- **C-202** takes the meta isomer out as a cut of 52 % meta and 47 % para, 71 kg/h, the only large
  outlet of the meta isomer. SRC-3 sends this purge to an isomerisation; here it is **incinerated**,
  17.7 g per kg of product. The rest returns to the para crystalliser (1461 kg/h).
- **C-203**, a batch still in a plant and a yearly average here, takes 6.5 % of the ortho cut and
  holds it near 3 % dinitro. Its residue, 14 kg/h, keeps 50 % ortho and para isomer as a
  diluent (ASSUMED).
- The ortho mother liquor (2184 kg/h) returns to C-201.

The mother liquors are not checked against measured solid-liquid equilibrium with the meta isomer
and the dinitro compound, only against an ideal liquidus. At SRC-3's eutectic composition that gives
290 and 289 K instead of 287 K.

## D-009 Energy (2026-12-25)
scripts/balance.py, per hour of the design case; its balance over the plant closes to 0.01 kW.

| kW | |
|---|---|
| MP steam: acid evaporator / C-101 / C-201 / C-202 / C-203 | 1982 / 239 / 2242 / 365 / 32 |
| LP steam: wash water / crystal melting | 31 / 305 |
| cooling water / chilled water | 5657 / 364 |
| power: acid pump / evaporator vacuum / other pumps and vacuum (ASSUMED) | 4 / 30 / 60 |

- **Heat of nitration** 156.9 kJ/mol, from the temperature rise of SRC-1 Example 1 with SRC-5's heat
  capacities; SRC-2 Example 3 gives 151.1, formation enthalpies of the pure liquids 150.1. 1139 kW.
  Since it is calibrated on the example, the outlet temperature is no independent check.
- **Isomer columns**: 1.3 times Underwood's minimum reflux on ideal volatilities, para/ortho 1.21 and
  meta/ortho 1.30 (SRC-6 vapour pressures; no measured value found). Reflux 11.5 in C-201 and 47 in
  C-202; ideal minimum 18 and 27 stages, against 200 trays in SRC-3's first column. With 1.10 for
  para/ortho, MP steam rises from 4858 to 6981 kW, 1.44 times. **The largest uncertainty here.**
- Crystallisers: twice the product is grown as crystals and melted once more (SRC-3 for the para
  isomer, ASSUMED for the ortho).
- Heat not recovered: 1.41 MW of the circulating acid at 389 K (E-102) and 0.22 MW of the para
  crystalliser's feed. Preheating feeds and wash water with it is a next-stage option.
- Steam at 1500 and 600 kPa(a), cooling water at 25/35 C, chilled water at 7 C, ASSUMED. No casing
  losses.

## D-010 Hazards and equipment list (2026-12-25)
One or more tags per PFD step; mixers and splitters are modelling nodes. For the HAZOP:
- **Runaway**: loss of acid flow, or chlorobenzene and nitric acid collecting unmixed; the hot,
  heated effluent must be separated within 90 s (SRC-1).
- **Dinitrochlorobenzene**: explosive (SRC-3). C-203 may never run dry; its residue is held molten
  and diluted. C-201's bottom at 447 K holds about 3 % of it with the isomers; no decomposition
  data were read.
- **Nitrophenolate salts** can explode when dry: no caustic carry-over into C-101 (hence the
  neutral wash). An engineering judgement, as in nitrobenzene-1; no source read here.
- **Toxicity**: the para isomer is toxic by mouth, skin and inhalation (SRC-7).
- Everything from the crude to the products freezes above ambient temperature or near it: lines
  heated.

## D-011 Preliminary gate-to-gate LCI (2026-12-25)
`lca/lca.yaml`, written by `cheme assess lca --write`. Per kg of both products: chlorobenzene 0.730
kg, nitric acid 0.685 kg of 60 wt% solution (0.411 kg as 100 %), sulfuric acid 4.4 g, caustic soda
solution 3.1 g, water 0.149 kg, steam 1.291 kWh, electricity 0.023 kWh, cooling water 1.406 kWh,
chilled water 0.090 kWh; meta-rich cut 17.7 g, residue 3.5 g, effluents 0.398 and 0.153 kg.
- **Allocation by mass**, 62.1 % para and 37.9 % ortho (`docs/system-model.md`). Step 1, subdivision:
  none, one reaction makes both and the crystallisers and columns share their recycles. Step 2, a
  physical relationship: none applies; being isomers they have the same carbon and nearly the same
  heating value, so energy would give the same shares. Step 3 needs prices: **no open, dated price was
  sourced**, so the price ratio is not computed and is ASSUMED below 5, where the rule gives mass.
- Links (`lca/mappings.yaml`): chlorobenzene to the shared entry, whose open variant is a **Tier 0
  estimate**; it carries most of the feed burden. Nitric acid to nitric-acid-1 by mass of 60 wt%
  solution, sulfuric acid to sulfuric-acid-1, caustic soda to chlor-alkali-1. The meta-rich cut (46
  wt% carbon) and the residue (41 wt%) to incineration at 45 % carbon; their hydrogen chloride
  scrubbing is not counted.
- Both effluents go to the shared wastewater entry, which **leaves out the destruction of the
  nitrophenolates and the neutralisation**. The off-gas (0.27 kg/h) stays a reported gap.
- Fugitive losses, tank breathing and vacuum vents are not estimated (declared exclusions).
- Benchmarks (`benchmarks/chlorinated-organics.yaml`), per kg of all chloronitrobenzenes as SRC-4
  counts them, so with the meta-rich cut: chlorobenzene 0.7175 and nitric acid 0.404 kg/kg, against
  0.7175 and 0.4023 from SRC-4. **All as pure component**: SRC-4's masses are read as those of the 99 %
  chlorobenzene and 98 % acid and multiplied by these concentrations (21 742.56 x 0.99 / 30 000 and
  12 314.88 x 0.98 / 30 000). One plant gives one value per feed, so each reference is a zero-width
  range, not widened; no second open plant figure was found (two web searches,
  Chinese and English, 2026-12-25). The stoichiometric floors are 0.714 and 0.400.
  - Chlorobenzene agrees to four digits. Nitric acid is 0.4 % above: the unconverted 0.4 % leaves with
    the evaporator vapour here, while SRC-4's plant returns nitric acid made from its nitrous gases.
    Both are recorded as explained values, since any value differs from a single point.
  - This is a weak check. SRC-4's masses are hourly rates times 7200 h over the nominal capacity, not
    metered; this design took its conversion from SRC-4; and all figures are within 1.1 % of the
    floors, which leaves little room for storage, start-up or cleaning losses.

## D-012 Not covered (2026-12-25)
3-Chloronitrobenzene as a product and 1-chloro-2,4-dinitrobenzene (D-001): that part of issue #1525
stays open.

## Method and dependency table

| quantity | method | provenance |
|---|---|---|
| nitric acid, chlorobenzene, sulfuric acid, caustic soda | `specs:` rate, excess, acid, caustic | calculated (cheme) |
| recycles S16 (acid), S31 (chlorobenzene), S24 (wash water), S41 (para-rich cut), S50 (ortho mother liquor) | `tears:` | calculated (cheme) |
| R101 outlet composition | conversion step | calculated (cheme) |
| separators | `recovery:` (set for SRC-3's compositions, or ASSUMED) | calculated (cheme) |
| Q1 to Q21, P1 and the temperatures of mixers, nitrator, washes and column ends | scripts/balance.py | assumed (script) |
| P2, P3 | ASSUMED lumps | assumed |

## Core limits hit
- **L-1** A mixer with a heat of solution (M101) has no energy balance in core.
- **L-2** No property package covers sulfuric acid with nitric acid and organics: the nitration loop
  is component splits, its enthalpies come from scripts/balance.py.
- **L-3** A `recovery:` separator has no energy model, and no check against a eutectic.
- **L-4** Nitric oxide stands for all nitrous gases.

## Open inputs
Measured volatilities of the isomers and tray numbers; solid-liquid equilibrium with meta isomer and
dinitro compound; crystallisation first against distillation first; use of the meta-rich cut
(isomerisation or sale instead of incineration); solubility of the isomers in the acid; nitrophenols
and nitrous gases formed; wash design and nitrophenolate treatment; a plant's utility figures;
thermal stability of the column bottoms; prices for the allocation test; materials of construction.
