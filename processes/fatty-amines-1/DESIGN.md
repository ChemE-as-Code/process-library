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
Flowsheet changes the simulation made necessary: D-012 (reaction phase), D-013 (let-down flash drum V-202,
product FG) and the column, D-014.
Differences from the hand balance (D-005 to D-008), all in the simulated part: the loop gas holds
about 6 mol% ammonia, not 40 %: ammonia condenses in the 30 bar separator at 313 K (the liquid holds
about 9 mol%), so the hand assumption of 99.5 % of the ammonia in the gas does not hold; the
suppressant effect on the secondary amine, which the article describes, depends on the ammonia
concentration in the reactor and the 5 % secondary amine selectivity of D-007 is therefore less well
supported (the ammonia make-up or the loop temperature would have to rise); the purge is 8 kg/h (hand
balance 43), the flash gas 31 kg/h; primary amine product 3757 kg/h (target 3750) with 0.2 wt% ammonia;
secondary amine 189 kg/h with 0.5 wt% primary amine. Duties of the simulated part: hydrogenation heat
1095 kW (to cooling water as placeholder, D-009; D-016 corrects an earlier 1522 kW), preheater 45 kW, effluent cooler 249 kW, column
reboiler 743 kW (hot oil; bottoms at 545 K), condenser 407 kW, power 18 kW; hot utility 788 kW, cold 1752 kW. The nitrile section has no
duties (not simulated; O-05 stays open for it).
Screening-level only: every column result (key splits, reflux, stages, duties, temperatures) rests on
estimated or refitted pure-component vapour pressures of the user-defined compounds (dodecylamine, didodecylamine; the latter also with an estimated normal boiling point) and on
Peng-Robinson without interaction parameters. It is a screening balance, not design data, and no
separation here may be sized from it.
Known weak spots: no kij, ammonia and hydrogen solubility in the amines, the estimated vapour pressures,
the chain-length mixture (C12 only), the sharp key specs, the amine column's overhead temperature
(425 K at 5 kPa(a), consistent with the fitted dodecylamine vapour pressure; an earlier run published a nonsensical 76 K, see D-016), and the not simulated nitrile section.

## D-012 Reaction phase of the conversion reactors (2026-12-16)
Decision: PRIM and SEC are declared `phase: mixed` (the conversion applies to the nitrile in the whole
reactor inlet), as in cyclohexylamine-1 (its D-012).
Chemistry: a nitrile hydrogenation over a nickel or cobalt catalyst at 120 C and 3.2 MPa is a
gas-liquid-solid reaction. The nitrile is a high boiler and is practically all liquid at
the inlet; the hydrogen is in the gas and dissolved in the liquid. The reaction therefore takes place in
the liquid on the catalyst, with hydrogen supplied from the gas, and for the nitrile `liquid` and
`mixed` describe nearly the same inlet. I chose `mixed` for consistency with cyclohexylamine-1 and did
not isolate whether the choice matters here: a run with `liquid` did not converge at the amine column,
so it gives no usable comparison. The real limit is hydrogen mass transfer and solubility, which the
conversion model ignores. The nitrile conversion 1.0 and the 0.95 / 0.05 split (D-007) stay ASSUMED.
Open question O-07: kinetics, hydrogen solubility and the ammonia effect on selectivity.

## D-013 Let-down flash drum V-202 and the off-gas product FG (2026-12-16)
Decision: a flash drum V-202 at 50 kPa(a) after the let-down valve; gas to a new off-gas product FG, liquid
to the amine column.
Reason: the 30 bar liquid carries dissolved hydrogen and about 9 mol% ammonia; letting it down releases
them, and a real plant degasses before a vacuum column. Flash gas 31 kg/h (96 wt% ammonia, 4 wt%
hydrogen). I did not test the column without the drum.
Boundary: FG and PURGE are off-gas products of `process.yaml` (`product:FG`, `product:PURGE`), so a later
LCI includes both as flows leaving the plant. No `lca/` exists yet (`lca.source: none`); when built,
each needs an assigned fate (ammonia recovery, fuel-gas credit or flare), not omission.

## D-014 Amine column: shortcut stands in for a rigorous column (2026-12-16)
A rigorous column was tried and did not converge in DWSIM; a shortcut column (Fenske-Underwood-Gilliland)
stands in its place. That is a model-choice limitation: ADR 0113 prefers the rigorous model for a
critical unit, and its stages, reflux and duties are therefore less reliable than a rigorous result.
Reflux ratio 0.115 is 1.3 x the shortcut minimum 0.088 of the corrected run (D-016; the minimum was 0.076
and the reflux 0.1 before it). The minimum is low because the model gives a large
relative volatility of dodecylamine to didodecylamine (about 40 at 500 K from the fitted vapour
pressures, 0.57 against 0.014 bar), and the didodecylamine value is an estimate. The reflux is ASSUMED
(1.3 x a minimum that rests on that estimate); if the real volatility is lower, the reflux and the 17.5
stages rise. Key specs ASSUMED: 1 mol% primary amine in the bottoms and 0.01 mol% secondary amine in the
distillate; tighter and looser first specs gave bottoms composition sums of 1.0006 and 0.997 (the flowsheet accepts
0.001), and the chosen 1 mol% gives 1.00006; the sum error is a shortcut-column effect, warned by core.

## D-015 Ammonia in the loop: a prediction against an assumption (2026-12-16, ADR 0113)
The hand balance assumed 99.5 % of the ammonia in the gas (40 mol% ammonia in the recycle gas) and a
purge of 43 kg/h; DWSIM predicts about 6 mol% ammonia in the loop gas, a purge of 8 kg/h, and about 9 mol%
ammonia in the separator liquid. The assumption was wrong: at 30 bar and 313 K ammonia condenses. It
undermines the assumed 5 % secondary-amine selectivity (D-007), which rested on a suppressant
concentration that the loop does not hold with this make-up; the selectivity is now unsupported until
the ammonia concentration at the reactor is raised or the selectivity is taken from data. Source class
(ADR 0113): property data (ammonia and hydrogen solubility, Peng-Robinson with no fitted interaction
parameters). Critical units: the high-pressure separator V-201, the hydrogenation reactor R-201
(selectivity), the recycle compressor K-202 and the purge. No Aspen Plus cross-check exists, so these
values are an open question, not settled; the plant is not final.

## D-016 Nitrile formation enthalpy declared; the hydrogenation heat was 28 % too high (2026-12-16)
DWSIM's own database has no formation enthalpy for dodecanenitrile and used 0 for it, so the first
published hydrogenation heat (1522 kW) differed by 429.5 kW from the project's formation enthalpies
(`cheme process simulate --check`, tolerance 15.2 kW). The simulator's missing-data zero had been
published as a duty. Correction: RCN now carries `ideal_gas` (dHf_298 -72600 kJ/kmol, TRC, CAS 2437-25-4;
S_298 YAWS; cp_R fitted to TRCIG) in `process/materials.yaml` and is a user-defined compound
(`simulator_compound: user-defined`, ADR 0106), because DWSIM applies a declared formation enthalpy only
to user-defined compounds; its vapour pressure comes from chemicals/thermo, and the compound occurs only as
a trace in the simulated part (the nitrile section stays on propagate). Re-run: the hydrogenation heat is 1095 kW
(the check now reports a 0.05 kW difference against a 10.9 kW tolerance), so the earlier value was too HIGH
by 427 kW (39 %), not too low. The cold utility falls from 2946 to 1752 kW (reaction heat 1095 + effluent
cooler 249 + condenser 407). The same re-run changed the amine column: reboiler 782 to 743 kW,
condenser 1175 to 407 kW, overhead temperature 76 K (not credible at 5 kPa(a)) to 425 K, minimum reflux 0.076 to
0.088, so reflux 0.1 became 0.115 to keep the 1.3 x minimum basis and the stages 17.8 to 17.5. I did not
isolate why the column changed with the declaration; the new overhead temperature agrees with the fitted
dodecylamine vapour pressure. The remaining formation-data difference (ammonia, 0.05 kW) is within
tolerance. Even now the hydrogenation heat rests on one TRC value for dHf of the nitrile and on DWSIM's
amine data; it is not validated.

## D-017 C-201 rigorous in Aspen RADFRAC; the Aspen Plus model of the simulated part (2026-12-19)

**Column (ADR 0118, 0119).** `cheme process rigorous-spec C201` seeded the amine column from the shortcut run (D-014): **21 stages (1.1 x Gilliland's 17.48 stages, plus the condenser), feed stage 14 (Kirkbride), reflux ratio 0.115, bottoms 0.535874 kmol/h**, 5 / 8 kPa(a). **DWSIM does not solve it.** Seven set-ups fail: the seed, 25 / 16 / 0.3 and 21 / 14 / 0.15 (bottoms 0.6) with "PR EOS: unable to calculate compressibility factor"; 15 / 10 / 0.5, 30 / 20 / 1.0 and 40 / 25 / 2.0 with "mass balance for lauric acid" (relative error 0.974: the 1e-5 trace of lauric acid, core#591); 10 / 6 / 0.2 with the maximum number of iterations (stages / feed stage / reflux ratio). The cause of the first group is the total condenser: at 5 kPa(a) the 2 mol% ammonia and the hydrogen of the feed (S31) cannot stay in a liquid distillate, and the shortcut's S28 (424.6 K with 2.2 mol% ammonia) only shows it (core#573). By ADR 0119 DWSIM keeps the shortcut column of D-014 and Aspen RADFRAC holds the rigorous design, with a **partial condenser (PARTIAL-V-L) and a vapour vent VENT (Aspen only)**: the seed runs unchanged, no stages or reflux raised. Specs: reflux ratio 0.115, bottoms 0.535874 kmol/h, vapour-to-distillate ratio 0.03. Key fractions (limits 0.01 and 0.0001, met without tuning): didodecylamine in the distillate S28 5.4e-6, dodecylamine in the bottoms S29 0.0063. Condenser 490.7 kW, reboiler 727.4 kW (shortcut: 407.2 and 743.4 kW, +20.5 % and -2.1 %), top 396.2 K, bottom 547.9 K. **Vent (Aspen only; give this flow when the flowsheet gets a vent stream):** 0.622 kmol/h (32.5 kg/h) of vapour at 396.2 K and 5 kPa(a): ammonia 78.9 mol%, dodecylamine 20.9 mol% (0.13 kmol/h, 0.6 % of the primary amine), hydrogen 0.2 mol%. The product S28 then holds 0.07 mol% ammonia (0.2 wt% in the shortcut run, D-008 asks 0.1 wt%).

**The Aspen Plus model (new).** `process/aspen/fatty-amines-1.inp` and `.bkp` (user name removed), the mapping `process/simulation.aspen-plus.yaml`, the record `process/simulation-run.aspen-plus.json` and `.md` (ADR 0110). `cheme process aspen-input` drafted it from the flowsheet (core#584 for the compounds, core#583 for the shortcut column, now RADFRAC from the start) and the draft was edited by hand: the whole simulated part of D-011 (K-201, the mixer M-201, E-201, the conversion reactor R-201 (RSTOIC, 95 % and 5 % of the inlet nitrile as in DWSIM), E-202, the 30 bar separator V-201 with the purge splitter SP-201, K-202 with the tear S18, the let-down valve and V-202, C-201); Peng-Robinson (PENG-ROB) as in DWSIM, no interaction parameters. It runs with no error and 1 warning (RCN and DLA are not in a databank, expected). The tear converges. Component sources, checked with a one-component flash at 101.325 kPa:
- LA lauric acid: databank `N-DODECANOIC-ACID` (alias C12H24O2), Tb 570.5 K (materials.yaml 572.15 K).
- DDA dodecylamine: databank `DODECYLAMINE` of PURE40 (alias `C12H27N-D0`), Tb 528.1 K (528.15 K). The bare formula C12H27N resolves to tributylamine; DDA's databank data are Aspen's, not the Landolt-Boernstein refit of D-011.
- RCN lauronitrile (no databank entry; the formula resolves to dicyclohexylamine): user-defined, PROP-DATA: MW 181.323, DHFORM -72.6 MJ/kmol (TRC, materials.yaml), TB 549.25 K, TC 720.09 K, PC 17.43 bar, VC 0.7335 m3/kmol, OMEGA 0.72 (chemicals; the same constants DWSIM holds), ZC 0.2135 (= PC VC / (R TC), for the Rackett liquid volume), CPIG the 5-term polynomial of materials.yaml (TRC fit, 298 to 1000 K), PLXANT `ln P/Pa = 24.2409 - 6971.5/T` (two-constant fit, 3.7 % maximum deviation, to the NIST Webbook Antoine set of thermo, 441 to 555 K). Tb in the model 547.0 K.
- DLA didodecylamine (no databank entry; the formula resolves to tri-n-octylamine): user-defined: MW 353.679, DHFORM -485.22 MJ/kmol (Joback, chemicals, as in DWSIM), TB 673.7 K (the estimate of D-011), TC 827.88 K, PC 8.12 bar, OMEGA 0.732 (YAWS, as DWSIM), VC 1.4145 m3/kmol, ZC 0.1669, CPIG the Joback groups by hand (2 CH3, 22 CH2, 1 NH: -20.1 + 2.360 T - 1.330e-3 T2 + 2.85e-7 T3 J/(mol K), 298 to 1000 K), PLXANT `ln P/Pa = 24.379 - 8558.66/T`, the two-constant fit of materials.yaml. Tb in the model 671.7 K. Every DLA value is an estimate (ASSUMED), as in D-011; no molecular structure or PCES was needed, the data being at hand.
Aspen needs PLXANT, VC and ZC for the user-defined compounds (initial K-values, Rackett volume) or it stops. The write of S16's mass flow (31.145 kg/h) is dropped from the mapping: Aspen stores 0.00865 kg/s to 11 decimals and core's read-back check (relative 1e-9) refuses it; the `.inp` carries the flowsheet's value. The hand-drafted model works around core#583 and core#584; the command itself still fails on them.

**Differences DWSIM against Aspen (ADR 0113)**, with the shortcut column on the DWSIM side. Loop and reactor agree: hydrogenation heat Q11 1 096.9 against 1 095.3 kW (+0.1 %), E-202 +0.8 %, S21 to S22 flows +0.3 %, S24 and S27 flows within 0.1 %, S29 +0.2 % with dodecylamine -0.0037.
- Loop gas S18, S23, S25, S26 flow +7.8 % (H2 +0.0029 in mole fraction) and the flash gas S30 -5.2 % (H2 -0.083, ammonia up): **property data**, the solubility of ammonia and hydrogen in the amines with Peng-Robinson without interaction parameters in both simulators (D-015); the amine data differ (DDA is a databank compound in Aspen, a refit in DWSIM). The loop's recycle follows: K-202 power Q13 5.7 against 5.2 kW (+10.2 %), E-201 Q10 47.1 against 44.6 kW (+5.7 %). Not critical (below 6 kW). Sizing keeps the larger values.
- Column: **model choice** (shortcut with a total condenser against a rigorous column with a vapour vent). Condenser Q15 +20.5 % (491 against 407 kW), the distillate S28 at 396.2 against 424.6 K (-28.4 K) with dodecylamine +0.021 and ammonia -0.021 in mole fraction (the ammonia leaves in the vent), S31 ammonia +0.0026 (property data, as above). Reboiler Q14 -2.1 %, within the threshold. Critical (condenser, hot oil); sizing takes the more demanding value of each (ADR 0113): condenser 491 kW (Aspen), reboiler 743 kW (DWSIM's shortcut).
The rigorous design needs an AspenTech licence to repeat; DWSIM reproduces only the shortcut. Open: a vent stream for the flowsheet once DWSIM can produce it (ADR 0119).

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
- O-07 Reaction phase and kinetics of the nitrile hydrogenation (D-012): the real conversion needs a rate
  law, hydrogen solubility and gas-liquid mass transfer for the real reactor type; the ammonia effect on
  the secondary amine selectivity (D-015) needs data.
- O-06 (closed 2026-12-16) Registry entries for lauric acid, lauronitrile, dodecylamine and didodecylamine are missing in
  `chemicals/chemicals.yaml`; `process.yaml` lists only ammonia, hydrogen and the wastewater. The
  coordinator must add them before this draft is built into the catalog.
