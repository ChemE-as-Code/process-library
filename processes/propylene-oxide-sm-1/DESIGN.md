# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values are
in `process/flowsheet.yaml` (design case) and `process/design-basis.yaml`; this file keeps the
reasons. Every value marked ASSUMED is an engineering choice of this concept study.

Library issue ChemE-as-Code/process-library#1520. This entry covers the PO/SM route only. The
issue's other two routes, PO/TBA (from isobutane) and the cumene hydroperoxide route without a
co-product, are not covered here.

## Sources

"Read" says what was read for this entry on 2026-12-23. Nothing else is cited.

| id | source | read | used for |
|---|---|---|---|
| SRC-1 | US 4,066,706 A, ethylbenzene oxidation | full text, examples 1 and 3 | oxidation (D-003) |
| SRC-2 | US 5,883,268 A, work-up of the peroxidate | full text | concentration and wash sequence (D-004) |
| SRC-3 | US 5,723,637 A, epoxidation over a titanium catalyst | full text, examples 1 and 2 | epoxidation ratio, conversion (D-005) |
| SRC-4 | US 6,211,388 B1, epoxidation over Ti-MCM-41 | full text, example 1 | selectivity (D-005) |
| SRC-5 | US 5,210,354 A, PO/SM with a molybdenum catalyst | full text, stream data | acetophenone made, stream comparison (D-005, D-011) |
| SRC-6 | US 6,437,207 B1, dehydration of 1-phenylethanol | full text, example 1 | dehydration (D-008) |
| SRC-7 | US 5,663,458 A, hydrogenation of acetophenone | full text, examples 1 and 2 | hydrogenation (D-009) |
| SRC-8 | LVOC BREF: Falcke et al. (2017), JRC, EUR 28882 EN, doi:10.2760/77304 | chapter 5 (styrene), from an archived copy | process description, consumption ranges (D-011) |
| SRC-9 | MIDDEN: Yong and Keys (2021), Decarbonisation options for large volume organic chemicals production, LyondellBasell Rotterdam, PBL and TNO, https://publications.tno.nl/publication/34638347/XNBvJD/yong-2021-decarbonisation.pdf | process and energy sections, table 6 | heats of reaction, consumption figures (D-011, D-012) |
| SRC-10 | Rotterdam dataset: Tan et al. (2024), 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (`NOTICE.md`) | node P6 (PO/SM) | scale and comparison only (D-002, D-011). An Aspen Plus model, not plant data |
| SRC-11 | the `chemicals` 1.5.2 and `thermo` 0.6.1 packages | by CAS number | properties (D-012) |

The patents were read on Google Patents. No Ullmann or licensed-database number is used.

## D-001 Route: air oxidation, titanium-catalysed epoxidation, alumina dehydration (2026-12-23)

**Decision.**
1. Ethylbenzene is oxidised with air to ethylbenzene hydroperoxide (R-101).
2. The hydroperoxide is concentrated under vacuum and washed with caustic (C-201, V-201).
3. It epoxidises propylene over titanium on silica (R-301). Propylene is recycled (C-301, C-302,
   K-301, E-301) and propylene oxide purified (C-303, C-304).
4. Ethylbenzene is recovered and recycled (C-401), 1-phenylethanol and acetophenone are distilled
   off the heavies (C-402).
5. 1-Phenylethanol is dehydrated to styrene over alumina (R-501), styrene is distilled (C-501).
6. The acetophenone is hydrogenated to 1-phenylethanol and returned (C-502, R-601).

**Reason.** The BREF describes these steps, and names both homogeneous molybdenum and titanium on
silica for the epoxidation. The solid catalyst avoids a molybdenum waste for which no open
consumption figure was read.

**Rejected.**
- *Homogeneous molybdenum* (SRC-5, and the plant of SRC-9): needs a catalyst make-up and a second
  caustic wash. Its stream data are used as a comparison (D-011).
- *Liquid-phase dehydration with an acid* (SRC-5, SRC-8): makes more heavies.

## D-002 Capacity: 300 kt/a of propylene oxide (2026-12-23)

**Decision.** 37.5 t/h of propylene oxide in 8000 h/a, ASSUMED. The styrene, 81.1 t/h or
649 kt/a, follows from the chemistry; it is not a second specification.

**Reason.** Node P6 of the Rotterdam dataset is of this size (295.6 kt/a). The amounts per kg do
not depend on it.

## D-003 Oxidation and off-gas (2026-12-23)

**Decision.**
- 10.8 % of the ethylbenzene is converted per pass, ASSUMED inside SRC-1's preferred 7 to 12 %.
- Of the ethylbenzene converted, 88 % becomes hydroperoxide (SRC-1, example 1), 5.9 % acetophenone
  (6.7 mol per 100 mol hydroperoxide, same example), 1.0 % organic acids (SRC-8) and the rest,
  5.1 %, 1-phenylethanol (ASSUMED).
- The acids are all taken as benzoic acid, with one mol of CO2 each.
- 413 K is the mean of SRC-1's zones (146 to 132 °C) at about 230 kPa(a) (its 33 psia).
- Air is set for 4 mol% oxygen in the off-gas, ASSUMED. SRC-1 leaves about 1 % and node P6 4.97 wt%
  (about 4.4 mol%). What this margin means is in D-013.
- The off-gas is cooled against the cold feed, on cooling water and on chilled water (283 K), and
  passes a carbon adsorber. 0.01 % of the ethylbenzene is lost with it, ASSUMED. The water it
  carries is saturation at 283 K. A catalytic oxidiser destroys 98 % of what is left, ASSUMED. SRC-8
  names chilled condensers, adsorbers and a catalytic oxidiser for this stream.
- Heat to the oxidiser: 75.3 kJ per mol of hydroperoxide (SRC-1, example 3, with direct contact of
  feed and vapour). The condenser duty closes the balance.
- Split between cooling water (Q2, 19.4 MW) and chilled water (Q3, 2.2 MW), at 313 K: the gas is
  saturated with ethylbenzene there, but not with water. Saturation would need more than twice the
  69.5 kmol/h that reaches V-101's gas side (S7 and S8), so the gas carries all of it, at 47 % of
  saturation. The water condenses only in the chiller, 45 kmol/h of it. S8 is given at 313 K, as
  decanted with the condensate of the cooling-water stage; its reheat is inside the balance.

**Corrected on 2026-12-24.** The first version took the gas at 313 K as saturated with water, more
than the oxidation makes. This put 1.05 MW too much on chilled water and too little on cooling water.

**Check.** The effluent has 9.5 mol% hydroperoxide on the liquid, the value SRC-1 reports.

## D-004 Concentration and caustic wash (2026-12-23)

**Decision.**
- C-201 takes 76 % of the ethylbenzene overhead at 17 kPa(a) (SRC-2 flashes at about 130 mmHg),
  which leaves 35 wt% hydroperoxide, the feed strength of SRC-3, SRC-4 and SRC-5.
- The bottoms are at 369 K. This is hotter than the 80 °C of SRC-2 (D-013).
- The acids are neutralised with 10 % excess of 50 wt% caustic, ASSUMED. The wash water gives a
  spent caustic of 0.61 kg per kg of propylene oxide. SRC-9 reports about 220 kt/a of caustic waste
  water at Maasvlakte; with that plant's propylene oxide this is about 0.57 kg/kg.
- One wash stands for SRC-2's sequence of carbonate wash, water wash and stripping.
- The spent caustic has 5.3 wt% sodium benzoate and goes to waste water treatment, ASSUMED. Plants
  may burn it.

## D-005 Epoxidation (2026-12-23)

**Decision.** 11 mol propylene per mol hydroperoxide (SRC-3, example 2), 373 K at the outlet and
4 MPa (SRC-8: 35 to 40 bar, 100 °C). The hydroperoxide ends as:

| product | share | source |
|---|---|---|
| propylene oxide and 1-phenylethanol | 0.885 | 99.2 % conversion (SRC-3, SRC-4) x 89.2 % selectivity (SRC-4) |
| acetophenone and water | 0.068 | about 0.06 made in the epoxidation of SRC-5, plus the 0.008 the bed leaves, ASSUMED to end the same way |
| 1-phenylethanol and oxygen | 0.020 | ASSUMED |
| heavies, as the adduct of propylene oxide and 1-phenylethanol | 0.027 | the rest, ASSUMED |

**Assumptions.** SRC-4's selectivity is from a batch test with Ti-MCM-41 and SRC-3's conversion from a
fixed bed; combining them is ASSUMED. No hydroperoxide is left in the model, so none reaches the
columns; in a real plant what is left decomposes there (D-013).

**Check against SRC-5** (epoxidation effluent, wt%, a molybdenum plant): see D-011.

## D-006 Propylene recovery at two pressures (2026-12-23)

**Decision.** C-301 at 1800 kPa(a) takes 88 % of the propylene overhead, which condenses on cooling
water without compression. C-302 at 400 kPa(a) takes the rest, which K-301 compresses to the same
condenser. Its top is at 278 K, too cold for cooling water, so its reflux is condensate of E-301,
and K-301 also carries that loop (P2).

**Reason.** Taking all the propylene at 400 kPa(a) would send eight times as much gas through K-301.
All of it at 1800 kPa(a) would need a much hotter bottom, with propylene oxide in it.

**Vent.** The oxygen made in R-301 (7.4 kmol/h) can only leave from E-301's drum. The drum is at
313.15 K and 1700 kPa(a), only 52 kPa above the vapour pressure of propylene (1648 kPa). Its vapour
therefore holds just 2.1 mol% oxygen, and venting it would lose 14 t/h of propylene.

- *Vent condenser.* E-302, a reflux condenser on the drum, cools the vapour to 300.15 K on chilled
  water (ASSUMED). Its condensate runs back into the drum. The vent leaves with 23.6 mol% oxygen and
  1.0 t/h of propylene, 0.32 % of what enters E-301.
- *Dissolved oxygen.* The condensate holds 0.18 mol% oxygen, so 35 % of the oxygen entering E-301
  leaves with the vent and 65 % goes round with the propylene recycle (S18).
- *Method.* Peng-Robinson for propylene and oxygen, interaction parameter 0, ASSUMED: none was found
  in the packages. With 0.1 instead, the vent has 23.4 mol% oxygen and the condensate 0.15.
  `scripts/balance.py` calculates the split and stops when the flowsheet's fractions differ from it by
  more than 0.5 %. The propylene oxide and water in the vent are left out: they are below 0.01 % of
  the drum vapour's propylene for the oxide, and traces for the water.
- *Why 300 K.* Colder saves propylene but makes the vent richer in oxygen (48 mol% at 283 K). 300 K
  keeps it near node P6's vent (21.3 wt% oxygen, about 26 mol%). Its safety is open (D-013).
- *Sensitivity.* The drum has little margin: above about 314 K at this pressure the propylene no
  longer condenses, so warm cooling water needs a higher pressure (I-8).

The vent goes to on-site fuel, ASSUMED.

**Corrected on 2026-12-23.** The first version put 0.3 % of the propylene and all the oxygen in a vent
at 313 K. At that temperature and pressure the vapour cannot hold 25 mol% oxygen.

## D-007 Propylene oxide purification as one step (2026-12-23)

**Decision.** C-303 takes the propylene oxide and all the water overhead. C-304 gives 99.99 wt%
propylene oxide at 99 % recovery, ASSUMED, with a reflux ratio of 5, ASSUMED.

**What it stands for.** SRC-9 reports six extractive distillation columns. Their solvent, its make-up
and the light by-products they remove (aldehydes and others) are not modelled (L-1). The purity is
therefore an outcome of assumed splits, not a prediction.

**Reflux of C-303.** 0.8, above 1.3 times the Underwood estimate (0.23 at the minimum for propylene
oxide over ethylbenzene). The library's screen reads water over ethylbenzene as the split and finds
0.58 at the minimum; water is far more volatile over ethylbenzene than Raoult's law says, so 0.8
covers both.

**Product cooling.** The propylene oxide is cooled to 313 K on cooling water and to the storage
temperature of 298.15 K on chilled water in E-303 (0.35 MW, Q32). Cooling water supplied at 298.15 K
cannot reach it: the first version did so with no temperature difference (corrected on 2026-12-23).
Styrene has the same arrangement (D-008).

**Cut to incineration.** The water made leaves C-304 with 1 % of the propylene oxide (23 wt% of the
cut).

## D-008 Ethylbenzene recovery, dehydration and styrene (2026-12-23)

**Decision.**
- C-401 (10 kPa(a)) recovers 99.99 % of the ethylbenzene, so no lights column is needed before the
  styrene column. SRC-8 describes a series of vacuum columns; this is a simplification.
- C-402 (5 kPa(a)) sends 99 % of the 1-phenylethanol and 99.5 % of the acetophenone overhead.
- R-501: 573 K, about 1 bar, alumina, 97.82 % conversion and 98.35 % selectivity (SRC-6, example 1, on a
  commercial PO/SM feed). What does not form styrene is taken as the ether, ASSUMED.
- The effluent heats the feed to 460 K (E-501); H-501 and R-501 are fired.
- C-501 (10 kPa(a)) gives styrene of 99.97 wt% with a reflux ratio of 0.5, ASSUMED above the
  estimated need. C-502 (5 kPa(a)) recovers acetophenone from the ether.

**Not modelled.** Styrene polymer, inhibitors, water dissolved in the styrene, styrene in the water
(L-4).

## D-009 Hydrogenation of acetophenone (2026-12-23)

**Decision.** 453 K, 1 MPa, copper catalyst: 77.05 % conversion, 96.52 % to 1-phenylethanol (SRC-7,
example 1). The patent gives 1.70 % to ethylbenzene; the 1.78 % it leaves open is put there too,
ASSUMED. Styrene left in the feed becomes ethylbenzene. 5 % of the hydrogen is purged, ASSUMED. The
hydrogenate returns to C-401.

**Difference to SRC-8.** The BREF names 2.5 to 3.0 MPa and more than 80 % conversion. The patent is
used because it states the selectivity. Unconverted acetophenone is recycled, so the lower
conversion costs circulation, not yield.

## D-010 LCA: two products, mass allocation (2026-12-23)

**Decision.** Mass allocation between propylene oxide (31.6 %) and styrene (68.4 %), following
`docs/system-model.md` section 2:
1. *Subdivision:* only the last steps of each product could be separated. The oxidation, the
   epoxidation and the ethylbenzene loop make both.
2. *Physical relationship:* the products are neither fuels nor cuts of one separation.
3. *WBCSD rule:* economic allocation above a price ratio of 5, mass below. The registry holds no
   price of either, and none was sourced here. The registry's rule for missing prices is mass. The
   ratio itself is not shown, which `lca/lca.yaml` records as a `deviation`.

**Sensitivity.** Burden per kg relative to the mass basis:

| basis | share of propylene oxide | per kg propylene oxide | per kg styrene |
|---|---|---|---|
| mass (used) | 31.6 % | 1.00 | 1.00 |
| energy (LHV 30.7 and 40.5 MJ/kg) | 25.9 % | 0.82 | 1.08 |
| economic, propylene oxide at 1.5 times the styrene price | 41.0 % | 1.30 | 0.86 |
| economic, propylene oxide at 2 times the styrene price | 48.1 % | 1.52 | 0.76 |

The price ratios are illustrations, not sourced.

**Links** (`lca/mappings.yaml`): ethylbenzene to ethylbenzene-1, propylene to propylene-pdh-1,
hydrogen to hydrogen-1, caustic to chlor-alkali-1; steam, fired heat, chilled water and wash water
to shared entries.

**Residue and fuel gases.** The heavy residue, the propylene vent and the hydrogen purge are burnt
on site. By the library's cut-off rule (ADR 0054) they leave without burden and without credit, and
the fired heat is bought natural gas. Their CO2, about 0.56 kg per kg of propylene oxide before
allocation (residue 0.48, vent 0.08), is therefore not in this dataset (L-5).

## D-011 Results compared with open sources (2026-12-23)

**Balance.** Core solves the flowsheet with the three recycles (ethylbenzene, propylene,
hydrogenate) as tears and six specifications on the feeds; the tears converge to below 0.03 kg/h.
C, H and O close over each reactor and the plant to better than 0.001 % (`scripts/balance.py`).
The energy balance of the plant closes to better than 0.1 %.

**Per kg of propylene oxide, before allocation:**

| | this design |
|---|---|
| ethylbenzene | 2.355 kg |
| propylene | 0.781 kg |
| hydrogen | 5.9 g |
| steam (MP 2.205, LP 2.691) | 4.90 kWh |
| fired heat | 0.822 kWh |
| power | 0.270 kWh |
| cooling water | 7.76 kWh rejected |
| chilled water | 0.120 kWh |

**Comparison.** Energy per t of styrene, before allocation; steam in kWh of heat:

| | this design | LVOC BREF (SRC-8) | MIDDEN (SRC-9) | Rotterdam node P6 (SRC-10, a model) |
|---|---|---|---|---|
| styrene / propylene oxide, t/t | 2.16 | - | about 2.2 | 2.25 |
| ethylbenzene, t/t styrene | 1.089 | 1.10 to 1.20 | 1.15 (1.1 to 1.2) | 1.18 |
| propylene, kg/kg propylene oxide | 0.781 | - | 0.73 (stoichiometric in the source) | 0.849 |
| hydrogen, kg/t styrene | 2.7 | - | 4.2 | 5.4 |
| acetophenone to hydrogenation, kg/t of both products | 128 | 115 (one plant) | - | - |
| steam, kWh/t | 2265 | 3100 to 3900 | 3100 gross | 4680 |
| fired heat, kWh/t | 380 | - | - | - |
| power, kWh/t | 125 | 160 to 200 | 167 | 113 |
| total, kWh/t | 2770 | 2900 to 3800, after about 300 recovered | - | 4790 |

No open figure was found for the cooling water or chilled water, except node P6's cooling duty (about
5330 kWh/t of styrene against 3590 here).

**Styrene to propylene oxide ratio.** One mol of each would give 1.79 t/t. The rest is
1-phenylethanol made in the oxidation, and acetophenone hydrogenated back to it. The 2.16 is 2 %
below the roughly 2.2 t/t that `propylene-oxide-1/DESIGN.md` D-001 quotes for this route and SRC-9
gives, and 4 % below node P6. It follows the selectivities taken: more acetophenone and
1-phenylethanol from the oxidation (SRC-8 allows 5 to 10 % each), or a lower propylene oxide
selectivity, raises it.

**Why ethylbenzene, steam and power are below the ranges.** The model is optimistic:
- one set of good patent selectivities, no styrene polymer, no losses with the waste water;
- one lumped purification instead of six extractive columns, one wash, no stripping;
- no heat losses, tracing, ejector steam, adsorber regeneration or stand-by consumption;
- power counts the process machines only.

The result is a lower estimate, not evidence of a better plant.

**Epoxidation effluent against SRC-5** (wt%, a molybdenum plant):

| | this design | SRC-5 |
|---|---|---|
| propylene | 49.6 | 48 |
| ethylbenzene | 27.9 | 25 |
| 1-phenylethanol | 13.8 | 13 |
| propylene oxide | 6.1 | 6 |
| acetophenone | 1.9 | 2 |

**Not run.** Neither Aspen Plus nor DWSIM was run for this entry.

## D-012 Energy balance: scripts/balance.py (2026-12-23)

**Decision.** Temperatures, duties and powers come from `scripts/balance.py` and are cited in the
flowsheet with provenance `assumed`. The balance-output contract (ADR 0027) checks them.

- *Enthalpies:* ideal gas with formation enthalpies, less the heat of vaporisation for liquids
  (SRC-11). The reaction heats are inside the balances, so `process/reactions.yaml` states none.
- *Hydroperoxide:* its formation enthalpy is set so that its formation releases 101 kJ/mol (SRC-9).
  With it the epoxidation releases about 217 kJ/mol; SRC-9 gives 209.
- *Neutralisation in R-201 (Q6):* caustic and sodium benzoate are aqueous ions with the formation
  enthalpies of the CRC table in SRC-11 (Na+ -240.1, OH- -230.0 kJ/mol). The benzoate ion takes the
  liquid acid's formation enthalpy: heat of solution and ionisation are left out, ASSUMED. The
  neutralisation then releases 55.8 kJ/mol, that of H+ and OH-, or 130 kW of Q6's 4.3 MW. The heat of
  diluting the 50 wt% caustic and the salts' sensible heat are left out. The first version gave the
  salts no enthalpy at all while the acid and the water had theirs, which made the neutralisation
  absorb heat and Q6 0.34 MW too small (corrected on 2026-12-24).
- *Heavies adduct:* no data exist in the packages; estimated from the ether, ASSUMED.
- *Phase equilibrium:* Raoult's law, propylene's vapour pressure extrapolated near its critical
  temperature; Peng-Robinson for the oxygen in E-301 and E-302 (D-006).
- *Columns:* 1.3 times the Underwood minimum reflux, at least 0.3; C-303, C-304 and C-501 have
  their own values (D-007, D-008). 25 kW per vacuum system, ASSUMED.
- *Machines:* 75 % isentropic, pumps 65 %, ASSUMED. P4 includes the pump that takes C-502's
  distillate (S44) from 5 kPa(a) to R-601's 1000 kPa(a), 8 kW (added on 2026-12-24).
- *Utilities:* MP steam 1500 kPa(a), LP steam 450 kPa(a), cooling water 25/35 °C, chilled water
  279 K, ASSUMED.
- *Heat integration:* only E-501. R-301 rejects 21 MW to cooling water and the C-201 overhead
  74 MW; both are obvious candidates (I-2).

**Minimum-reflux screen.** `scripts/audit/minimum_reflux_screen.py` finds every column it can
analyse above its estimated minimum (1.4 times or more). It cannot analyse C-402, because the
heavies lump has no vapour-pressure data; the script here estimates 0.08 at the minimum against 0.30
used.

## D-013 Hazards (2026-12-23)

This is a list for the later HAZOP, not a safety assessment. No trip, relief or layout is designed.
Limits marked "not sourced" must be measured or taken from a safety data source before any use.

**Hydroperoxide decomposition.** Ethylbenzene hydroperoxide decomposes exothermically, and the
decomposition speeds itself up with temperature and with contamination.
- *Where:* R-101 (11 wt% at 413 K, a large hold-up), C-201 (35 wt% at 369 K), V-201 and the feed drum
  of R-301.
- *Triggers:* loss of cooling or vacuum, long hold-up in a hot reboiler, acids, caustic at
  temperature, and metals such as iron, copper or the molybdenum and titanium catalysts.
- *Design means to work out:* low hold-up reboiler for C-201, temperature limits with
  independent trips, dilution or dump of the oxidiser with cold ethylbenzene, no catalyst backflow
  from R-301, relief sized for the decomposition.
- *Open:* onset temperature, rate and relief basis are not sourced here (I-3).
- C-201's bottoms are 16 K hotter than SRC-2's 80 °C. A lower pressure would bring them down.

**Oxidiser off-gas.** Ethylbenzene vapour with oxygen can burn.
- Inside R-101 and before the condenser the vapour is rich in ethylbenzene. After the condenser it
  is lean, so the gas may pass through the flammable range while it cools, if there is enough oxygen.
- The design holds oxygen at 4 mol%, below what is commonly quoted as limiting for hydrocarbons in
  nitrogen (roughly 10 mol% at ambient conditions, lower when hot; not sourced for ethylbenzene).
- Needed: oxygen analysers with a trip of the air, nitrogen purge, and care at start-up, shutdown and
  loss of reaction, when the oxygen rises quickly.
- The carbon adsorber can heat up on air and organics.

**Propylene and oxygen vent of E-301 and E-302.** 81 wt% propylene and 19 wt% oxygen, 23.6 mol%
oxygen, at 300 K and 1700 kPa(a). The oxygen rises from 2.1 mol% in the drum to this value inside E-302,
and goes on rising if the condenser runs colder: the vent needs a low-temperature limit and an oxygen
analyser. The propylene recycle carries 0.18 mol% dissolved oxygen into the epoxidation feed. It is fuel-rich, but its margin to the upper limit in oxygen is not sourced. Whether
it may go to a fuel system undiluted is open; nitrogen or methane dilution may be needed (L-6, I-4).

**Other.**
- Propylene oxide is toxic, a suspected human carcinogen and very flammable, and it polymerises with
  alkalis and some metal salts.
- Styrene polymerises when hot: inhibitor and short residence time in C-501.
- Large inventories of liquid propylene at up to 4.2 MPa(a).
- Hydrogen at 453 K in R-601.

## D-014 Library entries (2026-12-23)

- *Coverage:* the `po-sm` variants of propylene-oxide (rank 36) and styrene (rank 27) name this entry
  in `covered_by`.
- *Registry:* no new chemical. The intermediates (hydroperoxide, 1-phenylethanol, acetophenone)
  do not cross the boundary; no waste slug is claimed for the residue.
- *Consumers:* none is moved. Processes that take propylene oxide or styrene stay on
  propylene-oxide-1 and styrene-1.
- *Benchmarks:* `benchmarks/styrenics.yaml` holds the ethylbenzene, power and styrene-ratio KPIs.

## Limits

- **L-1.** Separations are specified recoveries. The purification of propylene oxide is one step for
  about six columns; feed impurities (propane, benzene, diethylbenzene) and light by-products are
  left out, so there is no propane purge.
- **L-2.** Conversions and selectivities are single patent examples combined with BREF ranges. They do
  not respond to temperature, residence time or catalyst age.
- **L-3.** Ideal thermodynamics. Water with organics, and propylene near its critical point, are
  far from ideal.
- **L-4.** Not modelled: catalysts, inhibitors, extraction solvent, adsorber regeneration, styrene
  polymer, dissolved water and organics in the waste waters, fugitive and storage losses.
- **L-5.** The residue (6.3 t/h, about 60 MW of heating value) could cover the whole fired heat of
  31 MW and part of the steam. The cut-off leaves both its use and its CO2 out.
- **L-6.** The flammability of the E-302 vent is not checked (D-013).

## Open items

- **I-1.** Rigorous columns with a fitted activity-coefficient model, first the extractive propylene
  oxide train (D-007).
- **I-2.** Heat integration, and the residue as fuel for H-501, R-501 and steam (D-012, L-5).
- **I-3.** Decomposition data of the hydroperoxide, and with it C-201's pressure and the relief basis
  (D-013).
- **I-4.** Flammability limits for the oxidiser off-gas and the propylene and oxygen vent (D-013).
- **I-5.** Open, dated prices of propylene oxide and styrene for the allocation test (D-010).
- **I-6.** Catalyst and inhibitor consumption (L-4).
- **I-7.** PO/TBA and the cumene hydroperoxide route, as entries of their own.
- **I-8.** Pressure of E-301 for the warmest cooling water, and measured oxygen solubility in propylene
  (D-006).
