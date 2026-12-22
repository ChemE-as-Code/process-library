# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Library
issue ChemE-as-Code/process-library#1476. Values marked ASSUMED are engineering choices of this
concept study, not client or licensor data.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Lai, I-K. et al. (2007), Chem. Eng. Sci. 62, doi 10.1016/j.ces.2006.10.019 | NRTL coefficients (Table 1), azeotropes (Table 2), kinetics and equilibrium constant (Table 3), steady-state design of the Type II column (Table 4) | abstract and tables via open search results; the paper is not reproduced here | reaction chemistry (D-004), the net split and duties of the reactive column (D-005), the decanter LLE (D-007) |
| SRC-2 | Celanese, US 6,768,021 B2, "Process improvement for continuous ethyl acetate production", https://patents.google.com/patent/US6768021B2/en | abstract and description | description (Google Patents) | reaction zone 70 to 145 C and up to 3 atm, near-equimolar feed, resin catalyst, organic phase recycled to the reaction zone (D-001, D-004) |
| SRC-3 | PubChem (NCBI) | ethyl acetate, ethanol, acetic acid, water | queried | formulas, identifiers (registry entries) |
| SRC-4 | `chemicals` 1.5.2 and `thermo` 0.6.1, through `cheme chemistry thermo` | critical constants, formation enthalpies, heat capacities, vapour pressures | queried | process/materials.yaml |
| SRC-5 | DWSIM 9.0.5 (docker image of cheme-as-code), NRTL package with its own parameter set | - | run | the simulation (D-006) |
| SRC-6 | Ullmann's Encyclopedia, chapter on acetic acid and its derivatives | - | **not read** (licensed; clean-room build, the issue's own-words outline only) | orientation only; no number used |

## D-001 Route and boundary (2026-12-16)
Decision: Fischer esterification of acetic acid with ethanol over a sulfonic acid ion-exchange
resin in a Type II reactive distillation column (SRC-1), with a decanter, a finishing column and
a stripper for the aqueous phase. The boundary is the plant from the fresh glacial acid and the
anhydrous ethanol to the liquid ester to storage and the process water to treatment.
Reason: the open literature gives, for this route, the NRTL parameters of the whole four-component
system, the kinetics, the equilibrium constant and a complete steady-state design (SRC-1), and
a patent with the process conditions (SRC-2). The library holds producers of both feeds
(acetic-acid-1, bioethanol-1 and ethanol-1).
Rejected: the Tishchenko route (acetaldehyde, or ethanol dehydrogenation to the ester): the open
sources reached give thin figures for selectivities, catalyst and the separation train, and no
thermodynamic parameter set for the by-products; a plant on it would be mostly assumptions.
A reactor with equilibrium conversion followed by distillation: the equilibrium constant is about
3.5 at 363 K, so a stoichiometric mixture stops at about 65 % conversion and the recycle of
unreacted acid, with the acid-water separation, is a much larger flowsheet than the reactive column.
Assumptions: the sulfonic resin and its catalyst life are outside the model (D-011).

## D-002 Capacity and product (2026-12-16)
Decision: 100 kt/a at 8000 h/a, 12.5 t/h of ethyl acetate with at least 99.9 wt%, delivered liquid at 40 C.
Reason: a world-scale single train; the sizes quoted openly for ethyl acetate plants range widely
and the issue names none. ASSUMED. The converged model gives 12.54 t/h at 99.93 wt% ester, 0.034 wt% acid and
0.031 wt% ethanol, water below 1 ppm. The acid content, about 340 ppm, is above the below-100-ppm of the cited source: the product is NOT on that specification (D-012).
Assumptions: turndown 60 % (not checked).

## D-003 Feeds and their producers (2026-12-16)
Decision: glacial acetic acid, 99.85 wt% (ASSUMED grade), from acetic-acid-1, and anhydrous
ethanol, 99.5 wt% (ASSUMED fuel grade), from bioethanol-1 (its dataset lists 99.55 wt%) or
ethanol-1, both at 200 kPa(a) and 25 C. The ethanol is fed 0.2 % above the acid on a molar basis, so
that the acid is the limiting reactant and leaves only through the reaction (D-009).
Reason: the two library producers exist; the near-stoichiometric feed is what the reactive column needs.
Assumptions: purities, state and the 0.2 % excess.

## D-004 Reaction and its representation (2026-12-16)
Decision: CH3COOH + C2H5OH <=> CH3COOC2H5 + H2O, liquid phase, equilibrium constant about 3.5
(mole fractions, 363 K, from the pseudo-homogeneous kinetics of SRC-1 Table 3). The reaction zone is a
DWSIM conversion reactor R-101 (adiabatic, 363.15 K feed, 30 kPa drop) with a conversion of the acid of 99.95 %.
Reason: DWSIM converts liquid-phase reactions only by conversion (no kinetic or equilibrium
reactor for them here), and has no reactive distillation column. In the real column the water
leaves overhead and shifts the equilibrium, so a conversion of the acid of 99.95 % is a property of
the column, not of the resin bed (SRC-1 specifies the acid in the product below 100 ppm). The
conversion is ASSUMED. The heat of reaction is from the ideal-gas formation enthalpies
(-18.7 MJ/kmol; the liquid-phase heat is far smaller), and DWSIM takes its own enthalpies for the duty (L-3).
Rejected: an equilibrium reactor (it would stop at 65 %, which is not what the column does) and
a kinetic reactor (no resin load or catalyst life figures for this plant).
Assumptions: conversion 99.95 %; the reactor stands for the column's reaction zone.

## D-005 Reactive column and decanter as a specified split (2026-12-16)
Decision: the reactive column's rectifying section, condenser and decanter are one flowsheet step X-101 that is
not solved by DWSIM. Its two outlets are the crude ethyl acetate (column bottoms, S7) and the
aqueous phase of the decanter (S8), split from the reactor effluent plus the stripper overhead by the
net recoveries to the aqueous phase of SRC-1 Table 4 (ethanol 75.2 %, ethyl acetate 1.9 %, water 99.94 %; the
published ester column's net flows applied to this plant's total feed) and scripts/balance.py.
The reboiler and condenser duties (15.3 and 17.0 MW) are those of the published column scaled by the
product rate (factor 3.0). The unconverted acid (0.05 % of the feed acid) is assigned to the crude ester, not the aqueous
phase: with the acid in the stripper feed the rigorous stripper did not converge, so the product
carries about 340 ppm of acid (SRC-1 specifies below 100 ppm; ASSUMED simplification, L-2).
Reason: in DWSIM 9.0.5 the reactive column cannot be built and a rigorous
non-reactive column with a decanter loop on this heteroazeotropic system did not converge (C-101
with a total or no condenser and the decanter loop: mass-balance error on ethanol; the full loop ran
4 min 19 s without converging), so the strongest part of the nonlinearity is
taken out of DWSIM and kept as a specified split whose numbers have a source.
Assumptions: the net recoveries and the duties scaled by the product rate; the approximation hides the
internal profiles, so the column's stage count, feed, reflux and catalyst loading are not designed here.

## D-006 Property package (2026-12-16)
Decision: DWSIM's NRTL (activity coefficients, ideal vapour) for the whole flowsheet.
Reason: the mixture is polar, has a heteroazeotrope and known binary parameters; the method selection
(ADR 0113) recommends NRTL with a Hayden-O'Connell vapour (NRTL-HOC), which the DWSIM route does not run,
so NRTL with an ideal vapour is the executable substitution and stays visible in
process/simulation.yaml. Known weak spots: acetic acid dimerises in the vapour, which raises its apparent
volatility near atmospheric pressure (the acid in the overhead and the acid-water separation are off); the
flash is VLE only, so the decanter's liquid-liquid split is not in DWSIM (D-007); the parameters are DWSIM's
own set, not checked against SRC-1 Table 1, so the VLE of the columns may differ from the published design;
DWSIM's own NRTL parameters were compared with SRC-1 Table 1 (the data file of DWSIM 9.0.5, cal/mol, tau = dg/RT; where the file holds more than one set for a pair, the first was used) and they DIFFER: ethyl acetate/water, the pair of the heteroazeotrope, gives ln(gamma-infinity) of ethyl acetate in water 4.66 with SRC-1 against 3.13 with DWSIM (a factor of about 4.6 in the activity coefficient, so DWSIM's ester is more soluble in water), and acetic acid/water 0.63 and 1.01 against 0.18 and 0.13; ethanol/water (1.83, 0.92 against 1.70, 0.97), ethanol/ethyl acetate (0.81, 0.78 against 0.86, 0.85) and ethanol/acetic acid agree within about 0.15 in ln gamma. All stream compositions, stage requirements and column duties of C-102 and C-103 therefore come from DWSIM's set, not from Lai's, and the ester/water separation in particular is not that of the published design. The effect of the ideal vapour (acetic acid association, which changes the vapour enthalpy and the relative volatilities in exactly the columns whose duties are published) was not quantified: no Hayden-O'Connell run is possible here, so it is unquantified, not small. NRTL is not qualified by core for this mixture, and the energy closure of the plant is reported as unsupported for a
reacting unit (R-101) with this package.
Rejected: UNIQUAC and Peng-Robinson (no better for the heteroazeotrope; no executable HOC route).

## D-007 Decanter (2026-12-16)
Decision: the decanter at 40 C is a specified component split of X-101. The recoveries applied are the net flows of
SRC-1 Table 4, computed in scripts/balance.py as `RECOVERY_AQ` (D-005). The acid is assigned entirely to the crude
ester (organic) phase, which is what produces the residual acid of D-012; it is not sent to the aqueous phase.
Reason: DWSIM has no liquid-liquid flash in this route, so the split cannot be computed inside the simulation.
No independent liquid-liquid calculation stands behind the split. There was one - scripts/decanter_lle.py, an NRTL
two-liquid flash - and it was REMOVED on 2026-12-16, for two reasons. First, it carried the whole binary coefficient
set of SRC-1 Table 1 (six pairs, five coefficients each) and the three azeotropes of its Table 2, transcribed into
the file; ADR 0037 forbids copying a table or a coefficient set into any file of the library, whatever its use, and
the script's own docstring described itself as a transcription. Second, it was an input of no flowsheet value and no
`source:` cited it, so deleting it changes no number here. A replacement check may be built, but only on interaction
parameters read at run time from an open package's own database (processes/thf-1/scripts/thf_balance.py does this
with `IPDB.get_ip_asymmetric_matrix`), with no coefficients in the file.
Consequence: the split rests on SRC-1 Table 4 alone and is unverified against an independent liquid-liquid
calculation. Recorded as an open item (I-06).

## D-008 Columns (2026-12-16)
Decision: the finishing column C-102 (105/120 kPa(a), 25 stages, feed stage 13, total condenser, reflux
ratio 3.5, rigorous) takes the ester as bottoms with the specified product rate of 142.4 kmol/h and sends the light ends
and some ester to the feed drum; the stripper C-103 (105/120 kPa(a), 10 stages, feed stage 4, total
condenser, reflux ratio 0.5, bottoms flow set to 145 kmol/h) returns ethanol and ester to X-101 and leaves the process water with
0.14 mol% ethanol. Stage counts, feed stages, reflux ratios and pressures are ASSUMED.
Reason: the converged solutions are the ones DWSIM reaches; the stripper's low reflux and
the product-rate spec of C-102 were chosen because other specs did not converge (a purity spec on C-102 leaves the ester recycle
unbounded, D-009; stripper flow/reflux/stage combinations hit the iteration limit).
Assumptions: all column specs; the finishing column spec is a flow, so the purity is a result.

## D-009 Loop closure (2026-12-16)
Decision: the feed drum M-101 and X-101 are excluded from the DWSIM model, with the assumed outflows S3, S7, S8 and the duties
Q2, Q5 computed by scripts/balance.py from the DWSIM streams S10 (finishing column overhead) and S13 (stripper overhead).
The script and `cheme process simulate --fill` were run alternately to a fixed point; the last
three iterations changed the recycle S10 (1.12 t/h) by 0.1 % each, the plant mass
balance closes to 0.01 % (15 160 kg/h in, 15 158.5 kg/h out) and the feed drum's own balance to 0.007 %.
Reason: marginal inventory of the recycled reactants: the recycle has no restoring feedback, so a
purity-based spec on C-102 drifted (S10 grew linearly with the iterations) and the product rate is the spec that closes it
(cumene-1 uses the same device for its excluded feed drum).
Assumptions: the hand iteration is a modelling aid, not a result; re-run balance.py and the simulation after any change.

## D-010 Utilities (2026-12-16)
Decision: cooling water 25/35 C, LP steam 450 kPa(a), electric pumps (ASSUMED levels).
Result (design case): LP steam 16.9 MW (the reactive column 15.3 MW, the feed heater 0.75 MW, the finishing and stripping
reboilers 0.87 MW), cooling water 17.9 MW, power 2 kW (two pumps), that is 1.35 kWh steam heat, 1.43 kWh cooling duty and
0.00016 kWh power per kg of ester. The reactive column's duties (Q2 15.3 MW, Q5 17.0 MW) are NOT simulated: they are scaled from the published design (D-005, `provenance: assumed`). Q2 is 90.5 % of the plant's 16.9 MW of LP steam and Q5 95 % of its 17.9 MW of cooling duty, so the headline 1.35 kWh/kg of steam (and the 1.43 kWh/kg of cooling) is substantially an assumption, not a simulation result; only the feed heater and the two small columns (about 1.6 MW of steam) are calculated by DWSIM, and those with the property-package limits of D-006.

## D-011 Preliminary LCI (2026-12-16)
Decision: a gate-to-gate inventory per kg of ester (lca/lca.yaml): 0.683 kg acetic acid, 0.526 kg ethanol,
1.35 kWh steam heat, 1.43 kWh cooling water, 0.21 kg wastewater, power negligible; mappings link acetic-acid-1, bioethanol-1 and the shared
utility entries. No background values are copied; gaps stay gaps. The resin and its disposal are a gap. Single
product, no allocation. Fugitive emissions, tanks and non-routine releases are excluded and recorded.

## D-012 Acid content of the product: an open gap (2026-12-16)
Decision (option b, the figure is not adjusted): the design as modelled delivers about 340 ppm
(0.034 wt%) acetic acid in the ethyl acetate, against the below 100 ppm of the cited source
(SRC-1). The plant as modelled therefore does NOT make ester on that specification, and no
text of this design may say it does. It is an open gap.
Reason: the unconverted acid (0.05 % of the feed acid, 0.071 kmol/h) is heavier than the ester
and follows it to the bottoms of the finishing column; assigning it to the crude ester in X-101
(D-005) is the consistent modelling choice, since there is no step that removes it. Moving it to
the aqueous phase or the stripper to make the figure pass would be fitting the design to the
specification, and no chemistry supports it (a water wash was not designed).
What would close it: a conversion of the acid of at least 99.985 % in the reactive column
(a tighter split of X-101, i.e. more reaction-zone stages or catalyst), a heavy-ends draw or a
short column on the finishing column's bottoms, or a wash of the product; more stages in the
finishing column would not help.

## D-013 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the whole simulated flowsheet (`process/aspen/ethyl-acetate-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). The two pumps, the heater E-101, the adiabatic conversion reactor R-101 (RSTOIC, conversion 99.95 %), C-102 and C-103 (RadFrac, same stages, feeds, pressures, reflux ratios and bottoms or product rates as DWSIM) and the cooler E-103 are modelled; M-101 and X-101 stay outside, as in D-009.

Hand edits to the draft: aliases for the three components whose bare formula Aspen does not find (ethanol `C2H6O-2`, acetic acid `C2H4O2-1`, ethyl acetate `C4H8O2-3`, each checked by its normal boiling point), and the databank `APV140 VLE-IG` added to the databank list so that Aspen retrieves its NRTL binary parameters (without it the batch engine warned that all NRTL pairs were zero). With both edits Aspen ends with no error and no warning. The pumps' driver efficiency is not carried (a draft note): the compared duty is the shaft power on both sides.

Property data compared: NRTL with an ideal vapour on both sides (Hayden-O'Connell is not available in DWSIM, D-006), but the binary parameters are Aspen's own retrieved set, not DWSIM's, and neither is Lai et al.'s Table 1 (D-006). Acetic acid's vapour association is in neither model.

Listed differences, all classified **property data** (ADR 0113), none **model choice** (the unit models, specs and stage counts are the same) and the heat of reaction also **convention** (enthalpy basis):
- S13 (C-103 distillate): 103 kg/h in Aspen against 302 kg/h, ester mole fraction 0.05 against 0.64, water 0.93 against 0.28, 372.3 K against 344.6 K; S14 (bottoms) leaves 1.9 mol% ester in the process water in Aspen against 3e-6: the same bottoms rate is specified, so the stripping of the ester differs with the ester/water and ethanol/water parameters. Critical (ester loss to waste water, recycle composition); sizing keeps DWSIM's value.
- S10 (product): ester 0.9989 against 0.985 mole fraction, water 2e-7 against 0.0068, ethanol 0.0011 against 0.0083, about 99.9 wt% against 99.4 wt%: DWSIM misses the product specification of D-002 and Aspen meets it. Critical (product specification): D-012's finding stays on DWSIM's side until the parameters are settled.
- S6 (R-101 outlet): 402.7 K against 382.1 K for the adiabatic reactor: the heat of reaction and liquid enthalpies differ (D-004 takes DWSIM's from ideal-gas formation enthalpies, L-3). Critical for the resin's temperature margin, whose limit this design does not record (I-05); use Aspen's 402.7 K as the more demanding outlet.
- Q1 (E-101): 543 kW against 748 kW (-27.5 %): liquid heat capacity of the feed mixture. A hand estimate from the liquid heat capacities of `process/materials.yaml` gives about 580 kW, nearer Aspen. Critical for sizing: use DWSIM's 748 kW (more demanding) until settled.
- Q7 (C-103 condenser) +15.9 % (78 against 67 kW) and Q4 (C-103 reboiler) -5.3 %: follow from the S13 split, small in absolute terms, not critical. Q6, Q3, Q8, P1, P2 agree within 4 %; temperatures and flows of the other streams within 1.3 K and 1 %.

Open: the four critical items are one open item, I-07 (issue #1944, `needs:human`), because which parameter set is right needs an independent source (the library's rule on tables, ADR 0037, applies). The tracker is #1942.

Update 2026-12-20, the Aspen results above ran with an ideal liquid: the `.bkp` was solved through COM, and a COM run does not retrieve the NRTL binary parameters that the batch engine takes from `APV140 VLE-IG`, so every binary parameter was zero in the recorded cross-check, although the batch engine had them (the sentence above that Aspen "retrieves" them held for the engine only). The input now carries the retrieved ETOH-EAC and ETOH-H2O pairs (4 `BPVAL` rows, copied from `PROPERTY-REP PARAMS`; Aspen's databank has no parameters for the other pairs, EAC-H2O and the acetic acid pairs are ideal in the engine too) as `PROP-DATA NRTL-1`; the batch engine gives exactly the same results with and without them, the COM run now matches the engine (temperatures, vapour fractions, flows and enthalpies within 2e-4), and the cross-check was recorded again. The deviations against DWSIM, now with a real liquid in Aspen:
- S13 (C-103 distillate): 115 kg/h in Aspen (103 with the ideal liquid) against 302 kg/h, ester mole fraction 0.049 against 0.64 (0.05), water 0.83 against 0.28 (0.93), ethanol 0.12 against 0.08, 359.0 K against 344.6 K (372.3 K); S14 leaves 1.9 mol% ester in the process water (1.9 mol%, DWSIM 3e-6). The picture is the same as before and the class is unchanged, **property data**: the ester/water miscibility gap that DWSIM's set and Aspen's differ on is not in the Aspen set at all (no EAC-H2O parameters), so the ester is stripped differently. Critical (ester loss to waste water, recycle composition); sizing keeps DWSIM's value.
- S10 (product): ester 0.9913 mole fraction against 0.985, ethanol 0.0087 against 0.0083, water 2e-7 against 0.0068: 99.54 wt% ester in Aspen (99.9 wt% with the ideal liquid) against DWSIM's 99.4 wt%. This changes the earlier finding: **Aspen no longer meets the 99.9 wt% specification of D-002 either**, so both simulators miss it, DWSIM by its water and Aspen by its ethanol; the difference between them is property data (the ethanol/ester and water/ester separation), and the miss itself stays D-012's open finding, not an Aspen advantage. Critical (product specification).
- S6 (R-101 outlet): 402.7 K against 382.1 K (402.7 K before): unchanged, as the reactor feed is a single liquid composition; the heat of reaction and liquid enthalpies differ (D-004, L-3), classes **property data** and **convention** (enthalpy basis) as above; Aspen's 402.7 K stays the more demanding outlet.
- Q1 (E-101): 543.7 kW against 748 kW (-27.3 %, was -27.5 %): unchanged, the liquid heat capacity of the feed as before. DWSIM's 748 kW stays the sizing value.
- Q7 (C-103 condenser) +18.7 % (79.9 against 67.3 kW; was +15.9 %), Q4 (C-103 reboiler) -5.1 % (was -5.3 %); Q6 +0.6 % (was +0.4 %), Q3 +1.1 %, Q8 +3.8 %, P1 and P2 within 4.2 %: small in absolute terms, not critical.
No sizing value changes: the more demanding values were already DWSIM's (Q1, S13/S14) or Aspen's temperature S6, which is unchanged. The four critical items remain the one open item I-07.

## Limitations

- L-1 The reactive column is a conversion zone plus a specified split, not a rigorous reactive column; internal profiles,
  column stages, catalyst inventory and hold-up are not designed.
- L-2 The product carries about 340 ppm acid against below 100 ppm in the source (D-012): off specification.
- L-3 NRTL has no heat-of-formation basis verified for reacting units in DWSIM, so the energy balances
  of the plant are not closed; the reaction heat is nearly zero in the liquid and the reboiler duties are from the published design.
- L-4 Vapour phase ideal: no acetic acid dimerisation (D-006). No liquid-liquid flash in DWSIM (D-007).
- L-5 The recycle is closed by hand (D-009); residual 0.1 % per iteration.
- L-6 No inerts, vent system, off-spec handling, start-up or safety study; no equipment sizing.

## ASSUMED values (summary)
1. Capacity 100 kt/a, 8000 h/a, 99.9 wt% product (D-002). 2. Feed grades and the 0.2 % ethanol excess (D-003).
3. Conversion of the acid 99.95 %, the adiabatic reactor with 30 kPa drop, 90 C feed (D-004).
4. Net recoveries of X-101 and its duties scaled from the published column (D-005). 5. Decanter at 40 C (D-007).
6. Column stages, feed stages, refluxes, pressures and the two flow specs (D-008). 7. Crude ester temperature 350 K (D-009).
8. Utility levels and efficiencies (D-010). 9. 25 a service life, no construction inventory (D-011).

## Open items
- I-01 CLOSED 2026-12-16: `coverage.yaml` now carries ethyl-acetate at rank 187, with the matching `docs/coverage.md`
  row. The rank is provisional and renumbers if another branch merges first; the entry's own note says so.
- I-02 A rigorous reactive-distillation column (Aspen or a custom model) and the real decanter would replace D-005.
- I-03 Property package: NRTL-HOC with the parameters of SRC-1 and a check of DWSIM's own set against them (D-006).
- I-04 Heat integration: the 15.3 MW column reboiler and the 17.0 MW condenser; the Tishchenko route as an alternative study.
- I-05 Resin life and replacement figure for the LCI; the vent, the safety concept (flammable solvent) and the HAZOP.
- I-06 The decanter split rests on SRC-1 Table 4 alone. An independent liquid-liquid calculation is wanted, built on
  interaction parameters read at run time from an open package's database, never transcribed into a file (D-007).
- I-07 The Aspen and DWSIM models disagree on the C-103 split (S13, S14), the product purity (S10), the R-101 outlet temperature and the E-101 duty (D-013): which NRTL parameter set is right needs an independent source. Issue #1944.
