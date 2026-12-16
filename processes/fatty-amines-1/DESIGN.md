# Design decisions

Primary fatty amine by the nitrile route, candidate issue ChemE-as-Code/process-library#1436.
Built from the sourced concept draft of 2026-12-10 (cheme-as-code 1.3.0 then) and ported into the
public library on 2026-12-16 with cheme-as-code 1.17.0. One entry per decision: what, why, what
was rejected, what it assumes. Numbers live in `process/*.yaml`; this file keeps the reasons.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Amines, Aliphatic, DOI 10.1002/14356007.a02_001.pub3 | Sec. 7 Fatty Amines: 7.1 (chain-length mixtures, Table 3, p. 32), 7.2 Production (pp. 34-37), 7.5 (market, p. 40) | re-read in the article text on 2026-12-16 | the nitrile route and its conditions: nitriles at 160-430 C and 0.03-0.7 MPa with optional dehydrating catalysts; primary amines at 80-140 C and 1-4 MPa over Ni or Co with ammonia as suppressant; secondary amines at 150-210 C and 5-20 MPa with ammonia vented, yield >90 %; glyceride route; alcohol routes; nitrile-route capacity |

Nothing in the article gives a stream table, a conversion or a selectivity of the nitrile or the primary
amine step, a heat of reaction, a plant capacity or any distillation data.

## D-001 Route, representative component and boundary (2026-12-10)
Decision: the nitrile route from a fatty acid, because the article calls it still the most
important source of fatty amines (p. 34), with the primary amine as the product. The fatty acid is
lauric acid, C12 (the article's coconut-oil cut is about half C12 and 18 % C14, Table 3, p. 32),
as a single representative component; the real feed and product are chain-length mixtures that need
pseudo-components (O-04). Boundary: lauric acid, ammonia, hydrogen in; dodecylamine, a secondary
amine by-product, reaction water, purge gas out.
Rejected (noted only): (a) secondary amines by hydrogenation with ammonia vented at 150-210 C and
5-20 MPa (yield >90 %, p. 35); (b) fatty alkyl dimethylamines from fatty alcohols and dimethylamine
over Cu catalysts at about 230 C and atmospheric pressure (p. 36; the article says this route is
used almost exclusively for methyl-substituted tertiary amines and is expected to surpass the
nitrile route in capacity, p. 40; no stream data); (c) glyceride or methyl ester to nitrile at
220-300 C with glycerol as co-product, yield above 80 % (p. 36-37); (d) alpha-olefin routes; (e)
N-alkyl-1,3-propanediamines via acrylonitrile (p. 37).

## D-002 Capacity (2026-12-10)
Decision: 30 kt/a primary amine at 8000 h/a (3750 kg/h). ASSUMED: the article gives only about
260 kt/a of world nitrile-route capacity (p. 40); about one ninth is a mid-size train.

## D-003 Feeds (2026-12-10)
Decision: lauric acid (molten, 333 K), ammonia and hydrogen as pure boundary feeds. ASSUMED.

## D-004 Nitrile reactor (2026-12-10)
Decision: a cheme conversion reactor, acid + NH3 -> nitrile + 2 H2O (the amide intermediate is
not modelled), per-pass acid conversion 0.99 (ASSUMED; the article gives none). The unconverted
acid is distilled off and recycled.

## D-005 Nitrile section loop (2026-12-10)
Decision: 280 C and 0.33 MPa (inside the article's 160-430 C and 0.03-0.7 MPa, chosen);
ammonia 3 mol per mol acid at the reactor inlet; the effluent cooled to 313 K; all water, 1 % of
the ammonia leaving the reactor and no organics go to the aqueous phase; all the remaining ammonia
is gas and is recycled without purge (no inert enters); no organic vapour in the gas, no ammonia in
the organic phase. All ASSUMED sharp splits. The ammoniacal water leaves as wastewater (ammonia
stripping outside the boundary).

## D-006 Nitrile column (2026-12-10)
Decision: vacuum column (10-15 kPa(a), pressures ASSUMED): 99.9 % of the nitrile and 0.1 % of
the acid overhead to the hydrogenation, the rest recycled to the nitrile reactor. Temperatures are
rough ASSUMED values without VLE.

## D-007 Hydrogenation (2026-12-10)
Decision: a cheme conversion reactor, nitrile + 2 H2 -> primary amine and 2 nitrile + 4 H2 ->
secondary amine + NH3 (lumped from the condensation of two primary amine molecules that the
article describes). 120 C and 3.2 MPa (inside the article's 80-140 C and 1-4 MPa, chosen). ASSUMED:
nitrile conversion 1.0 and primary amine selectivity 0.95 (ammonia suppresses secondary amine, the
article gives no figure); hydrogen 5 and ammonia 2 mol per mol nitrile at the inlet; separator at
313 K with all hydrogen and 99.5 % of the ammonia in the gas; 5 % of the gas purged; make-up
hydrogen and ammonia fill the loop (the recycle gas then holds about 40 mol% ammonia).

## D-008 Amine column (2026-12-10)
Decision: vacuum column (5-8 kPa(a), ASSUMED): the ammonia dissolved in the liquid and 99.9 % of
the primary amine overhead as the product (99.9 wt% dodecylamine, 0.1 wt% ammonia in the model), the
secondary amine and traces of the acid as bottoms. The secondary amine is a by-product stream
(about 192 kg/h, with the 0.1 % of primary amine). Sharp splits, no VLE.

## D-009 Reactor heat (2026-12-10)
Decision: the nitrile reactor takes its heat from hot oil, the hydrogenation reactor gives its heat
to cooling water, both as energy streams without a duty (steam raising from the hydrogenation heat
is the likely design). The sign of the nitrile reaction heat is not stated by the article.

## D-010 Utilities (2026-12-10)
Decision: hot oil 603/583 K (nitrile reactor, preheater, both reboilers), MP steam 1500 kPa(a)
(471.4 K, IAPWS-IF97) for the hydrogenation preheater, cooling water 25/35 C, electric drives. ASSUMED.

## D-011 DWSIM for the hydrogenation loop and the amine column (2026-12-16)
Decision: blocks HYD, SEP and AMN are simulated with `cheme process simulate` (DWSIM 9.0.5,
Peng-Robinson, `process/simulation.yaml`); their stream values and duties are `calculated`. The
nitrile section (blocks NIT and NPUR: nitrile reactor, three-phase separator, ammonia recycle,
nitrile column, acid recycle) is excluded (`exclude: [NIT, NPUR]`) and stays on `cheme process
propagate` with the assumed splits of D-004 to D-006; its outlet S14 is the boundary feed of the
simulated part.
Why that scope: the nitrile section has a water/organic liquid-liquid split (V-101), which DWSIM's
flash does not represent (VLE only), a three-loop structure on an assumed ammonia/acid ratio, and
fatty acid with water (association not covered by Peng-Robinson). The hydrogenation loop has no
water and DWSIM covers its units.
Package: Peng-Robinson, the executable substitute of PR-MHV2 that the selection recommends for a
polar mixture at 33 bar(a); no interaction parameters; not qualified by core for these mixtures
(ADR 0113).
Compounds: lauronitrile (dodecanenitrile), lauric acid, ammonia, hydrogen, water are in DWSIM; dodecylamine
and didodecylamine are not, so they are user-defined compounds (ADR 0106): critical constants,
Joback ideal-gas heat capacity (estimated) and formation data from chemicals/thermo. Dodecylamine:
two-constant vapour-pressure fit (max 3.3 %) to the Landolt-Boernstein Antoine set of thermo.
Didodecylamine: no vapour-pressure data in the open sets; an Ambrose-Walton two-constant fit is an
ESTIMATE (ASSUMED) and so is its normal boiling point (673.7 K).
Flowsheet changes the simulation required: reactions PRIM and SEC are `phase: mixed`; a flash drum
V-202 at 50 kPa(a) after the let-down valve with the flash gas (31 kg/h, 96 wt% ammonia) to a new
off-gas product FG (the 30 bar liquid carries 9 mol% ammonia; DWSIM's column bubble point fails on a
distillate with that much ammonia, and a real plant would degas first).
Column: shortcut column, keys dodecylamine/didodecylamine, 1 mol% primary amine in the bottoms and
0.01 mol% secondary amine in the distillate (both ASSUMED), reflux 0.1 (1.3 x the minimum 0.076),
5/8 kPa(a), 17.8 stages from DWSIM's estimate. A rigorous column did not converge; a first spec
(0.1 mol% in the bottoms) gave a bottoms composition sum of 0.997, above the 0.001 the flowsheet
accepts; the chosen specs give 1.00006 (a shortcut-column effect, warned by core).
Differences from the hand balance (D-005 to D-008), all in the simulated part: the loop gas holds
about 6 mol% ammonia, not 40 %: ammonia condenses in the 30 bar separator at 313 K (the liquid holds
about 9 mol%), so the hand assumption of 99.5 % of the ammonia in the gas does not hold; the
suppressant effect on the secondary amine, which the article describes, depends on the ammonia
concentration in the reactor and the 5 % secondary amine selectivity of D-007 is therefore less well
supported (the ammonia make-up or the loop temperature would have to rise); the purge is 8 kg/h (hand
balance 43), the flash gas 31 kg/h; primary amine product 3757 kg/h (target 3750) with 0.2 wt% ammonia;
secondary amine 189 kg/h with 0.5 wt% primary amine. Duties of the simulated part: hydrogenation heat
1522 kW (to cooling water as placeholder, D-009), preheater 45 kW, effluent cooler 249 kW, column
reboiler 782 kW (hot oil; bottoms at 545 K), condenser 1175 kW, power 18 kW. The nitrile section has no
duties (not simulated; O-05 stays open for it).
Known weak spots: no kij, ammonia and hydrogen solubility in the amines, the estimated vapour pressures,
the chain-length mixture (C12 only), the sharp key specs, the amine column's overhead temperature
(76 C at 5 kPa(a) is lowered by the ammonia in it), and the not simulated nitrile section.

## ASSUMED values (count 19)
Capacity and hours; feed purities and states; acid conversion 0.99; nitrile conversion 1.0; primary
selectivity 0.95; ammonia ratio 3 (nitrile) and 2 (hydrogenation); hydrogen ratio 5; NH3 to water
1 %; NH3 in the hydrogenation liquid 0.5 %; purge 5 %; column 1 splits (nitrile 99.9 %, acid 0.1 %);
column 2 splits (amine 99.9 %, ammonia all); reactor temperatures and pressures chosen inside the
article's ranges; every separator and column temperature and pressure; utility levels; the lumped
secondary amine reaction; the C12 representative component; the water phase carrying no organics.
Dossier flags: the nitrile route was 'stated'; the reaction heats (flagged `derived`) are not used;
the stated ranges and the capacity were re-read in the article text.

## Open items
(O-06 is closed by the registry entries of 2026-12-16; O-05 is closed for the hydrogenation loop and the amine column by D-011 and stays open for the nitrile section.)
- O-01 Plant data of a fatty nitrile and amine plant (conversions, selectivities, catalyst life,
  batch versus continuous, ammonia loop): patents, BREF-type documents, other Ullmann articles
  (Fatty Acids; Surfactants).
- O-02 VLE of fatty acid, nitrile, amine, ammonia, water (DECHEMA, Dortmund Data Bank) and a
  real column design.
- O-03 Heats of reaction, rate laws, amide intermediate and heavy by-products.
- O-04 Chain-length distributions (article Table 3) as pseudo-components for coco, tallow and soya cuts.
- O-05 Energy balance: no duty, no enthalpies, no property method (no cheme package covers these
  components); `cheme process energy` reports "not evaluable".
- O-06 Registry entries for lauric acid, lauronitrile, dodecylamine and didodecylamine are missing in
  `chemicals/chemicals.yaml`; `process.yaml` lists only ammonia, hydrogen and the wastewater. The
  coordinator must add them before this draft is built into the catalog.
