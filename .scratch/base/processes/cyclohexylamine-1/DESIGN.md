# Design decisions

Cyclohexylamine by aniline hydrogenation, candidate issue ChemE-as-Code/process-library#1438.
Built from the sourced concept draft of 2026-12-10 (cheme-as-code 1.3.0 then) and ported into the
public library on 2026-12-16 with cheme-as-code 1.17.0. One entry per decision: what, why, what
was rejected, what it assumes. Numbers live in `process/*.yaml`; this file keeps the reasons.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Amines, Aliphatic, DOI 10.1002/14356007.a02_001.pub3 | Sec. 5 Cycloalkylamines, Cyclohexylamine, pp. 20-21 (also p. 23 for dicyclohexylamine) | re-read in the article text on 2026-12-16 | routes, 6 MPa / 230 C / Raney cobalt, yield >96 %, alternative routes and pressures, purity >99.5 %, azeotrope with water (44.2 % amine, 96.4 C), boiling point 134.5 C, market about 100 kt/a, materials of construction, storage under nitrogen |

Nothing in the article gives a stream table, a conversion per pass, a heat of reaction, a
capacity of a plant or any distillation data for this product.

## D-001 Route and boundary (2026-12-10)
Decision: aniline hydrogenation (C6H5NH2 + 3 H2 -> C6H11NH2) at 6 MPa and 230 C over Raney cobalt
treated with CaO and Na2CO3, the one route of the article with a stated yield (above 96 %) and
conditions (Sec. 5, p. 20). Boundary: aniline and hydrogen in; cyclohexylamine, dicyclohexylamine,
purge gas and utilities out.
Rejected (noted only): cyclohexanol amination with at least 3 mol ammonia and circulating hydrogen
over supported cobalt at 20 MPa and 220 C (p. 21; no yield stated); cyclohexanone amination at
0.1-20 MPa (p. 21); phenol amination/hydrogenation over Rh or Ni (p. 21); noble-metal catalysts
at lower temperature or pressure (p. 20-21); Ru-xantphos, Cu/Ni/Al2O3, Ni catalysts for the
alcohol route. They are the library's route variants if the issue asks for them.

## D-002 Capacity (2026-12-10)
Decision: 20 kt/a at 8000 h/a (2500 kg/h). ASSUMED: the article only gives a world market of about
100 kt/a (p. 21); a fifth of it is a single mid-size train. Not a plant figure.

## D-003 Feeds (2026-12-10)
Decision: aniline and hydrogen as pure boundary feeds at 300 and 3000 kPa(a), 303 K. ASSUMED.
Aniline would come from aniline-1 of this library.

## D-004 Reactor model (2026-12-10)
Decision: a cheme conversion reactor with two reactions: hydrogenation to cyclohexylamine and a
lumped step 2 C6H7N + 6 H2 -> C12H23N + NH3 for dicyclohexylamine, which the article names as the
by-product (p. 23) with its condensation 2 C6H11NH2 -> (C6H11)2NH + NH3. The lump is a
bookkeeping choice, not a mechanism. Temperature and pressure (503 K, 6 MPa) and the >96 % yield
are the article's; the pressure is read as absolute (the article does not say). ASSUMED: per-pass
aniline conversion 0.98 and selectivity 0.965 (so the overall yield with the aniline recycle is
0.965, meeting ">96 %"). The article gives yield, not conversion or selectivity separately.

## D-005 Hydrogen ratio and loop (2026-12-10)
Decision: 6 mol hydrogen per mol aniline at the reactor inlet (twice the stoichiometric 3);
the loop pressure drop 0.3 MPa on the feed side, 0.1 MPa across reactor and cooler (ASSUMED
all). The article states circulating hydrogen only for the alcohol route; it is assumed here
for the aniline route.

## D-006 High-pressure separator and recycle (2026-12-10)
Decision (values superseded by D-011): separator at 313 K: all hydrogen in the gas, 95 % of the ammonia in the gas, 5 % in the
liquid, no amine vapour in the gas and no dissolved hydrogen in the liquid (ASSUMED sharp
split; no solubility or VLE data). 10 % of the gas is purged (ASSUMED) so that ammonia, formed
with the by-product, does not accumulate: at steady state the recycle gas holds about 3.5 mol%
ammonia. Ammonia in the recycle may harm the catalyst or help selectivity; the article says
nothing (O-03).

## D-007 Distillation (2026-12-10)
Decision (splits superseded by D-011; pressures kept for column 1): column 1 (110 kPa(a)): ammonia, 99.9 % of the cyclohexylamine and 0.1 % of the aniline
overhead as the product; column 2 (120 kPa(a), reboiler MP steam): 99.5 % of the aniline and
0.5 % of the dicyclohexylamine overhead, recycled to the feed, the rest of the dicyclohexylamine
and aniline as bottoms. All splits, pressures and temperatures are ASSUMED sharp values with no
VLE; the product model purity is therefore a consequence (99.9 wt% cyclohexylamine, 0.1 wt%
ammonia), above the article's >99.5 %. The ammonia left in the product may need a stripper
(O-02); the article lists ammonia and water as contaminants of the commercial product.

## D-008 By-products (2026-12-10)
Decision: dicyclohexylamine (about 83 kg/h) leaves as a saleable by-product (category by_product);
the article gives it as a by-product (p. 23). The purge gas leaves as off gas. No process water
or wastewater arises in the model.

## D-009 Reactor heat (2026-12-10)
Decision: the hydrogenation heat goes to cooling water as a placeholder energy stream without a
duty; raising steam from it is the likely design (open, O-05). The article only calls the
hydrogenation exothermic implicitly; no heat of reaction is recorded.

## D-010 Utilities (2026-12-10)
Decision: HP steam 4000 kPa(a) (523.5 K saturation, IAPWS-IF97) for the feed preheater, MP steam
1500 kPa(a) (471.4 K) for the reboilers, cooling water 25/35 C, electric drives. ASSUMED levels.
No duty is given (O-05).

## D-011 DWSIM as primary simulator (2026-12-16)
Decision: the flowsheet is simulated with `cheme process simulate` (DWSIM 9.0.5, Peng-Robinson,
`process/simulation.yaml`); every stream value other than the two feeds, and every duty, is a
`calculated` DWSIM result. The hand balance of D-004 to D-008 is superseded (it is kept above as the
first design and as the comparison below).
Package: Peng-Robinson, as the executable substitute of PR-MHV2 that the selection recommends for a
polar mixture at 63 bar(a) (core's method selection, recorded as `method_selection`). One package for
the 63 bar hydrogen loop and the near-atmospheric columns. Not qualified by core for these amines
(ADR 0113): the results are a concept balance. No interaction parameters are set.
Scope: everything is simulated (feed pump and compressor, preheater, conversion reactor in outlet-
temperature mode, effluent cooler, high-pressure flash, gas split and recycle compressor, let-down
valve, a new flash drum V-102, two columns). Nothing is excluded. Recycles torn at S15 (hydrogen) and
S18 (aniline), both converged.
Compounds: aniline, hydrogen and ammonia are in DWSIM; cyclohexylamine and dicyclohexylamine are not,
so they are user-defined compounds (`simulator_compound: user-defined`, ADR 0106): critical
constants, ideal-gas heat capacity (Joback, estimated) and formation data from chemicals/thermo.
Cyclohexylamine: the vapour pressure is a two-constant fit (max 4.8 %) to the Landolt-Boernstein
Antoine set of thermo, extended above 408 K with the scaled Ambrose-Walton estimate (ASSUMED fit,
materials.yaml); the Antoine form itself made DWSIM's shortcut-column bubble point return a nonsense
temperature (42 K). Dicyclohexylamine: no vapour-pressure data in the open sets; an Ambrose-Walton
two-constant fit is an ESTIMATE (ASSUMED; it matters only in the aniline column bottoms).
Changes to the flowsheet that the simulation made necessary are D-012 (reaction phase), D-013 (let-down
flash drum V-102) and the aniline column: it is a rigorous column (16 stages, reflux ratio 0.5, bottoms
83 kg/h) at 8/12 kPa(a), because the shortcut column's bottoms composition summed to 1.0013 (the
flowsheet accepts 0.001) and a 120 kPa(a) column needed a 538 K reboiler, above the MP steam level (the
vacuum bottoms are 447 K, 24 K below MP steam).
Column 1 stays a shortcut column (reflux 0.40 = 1.3 x the minimum 0.31; about 24.5 stages); C-202's
rigorous stages come from the shortcut estimate (minimum 6.4, about 16 stages at 1.3 x 0.36).
Differences from the hand balance (D-004 to D-008): the two feeds are unchanged (aniline 2430 kg/h,
hydrogen 174 kg/h) and the product is 2499.8 kg/h; ammonia stays mostly in the liquid (the recycle gas
holds 0.5 mol% ammonia, not 3.5 %; the hand split put 95 % of it in the gas), so the purge is 15.8
kg/h (hand balance 21.5) and 0.19 wt% ammonia leaves with the product (99.81 wt% cyclohexylamine,
above the article's more than 99.5 %); the purge gas carries 2.3 wt% amine vapour. The heat of
hydrogenation is 1413 kW (to cooling water as placeholder, D-009); duties: preheater 571 kW, effluent
cooler 551 kW, reboilers 558 + 6 kW, condensers 406 + 11 kW, power 83 kW.
Screening-level only: every column result (key splits, reflux, stages, duties, temperatures) rests on
estimated or refitted pure-component vapour pressures of the user-defined compounds (cyclohexylamine, dicyclohexylamine) and on
Peng-Robinson without interaction parameters. It is a screening balance, not design data, and no
separation here may be sized from it.
Known weak spots: no kij, hydrogen and ammonia solubility in the amines (the flash and the
separator), the estimated vapour pressures, the sharp key specs of the shortcut column C-201, no
amine-water behaviour (no water enters), the recycle aniline leaves C-202 at 8 kPa(a) and the mixer
takes the lowest inlet pressure (a recycle pump to 300 kPa is not modelled). The energy balance is
closed by DWSIM (reactor on a formation basis, residual 0.1 kW); the reactor duty to cooling water at
503 K is a placeholder (steam raising likely).

## D-012 Reaction phase of the conversion reactor (2026-12-16)
Decision: HYD and DCHA are declared `phase: mixed` (the conversion applies to the aniline in the
whole reactor inlet, vapour and liquid), not `liquid`.
Chemistry: this is a gas-liquid-solid hydrogenation over a cobalt catalyst at 230 C and 6 MPa. The
hydrogen is in the gas (84 mol% of the inlet) and dissolved in the liquid; the aniline is mostly
liquid but, at 503 K and 61 bar, partly in the vapour (Peng-Robinson puts a share of it there; no
data checks that). In a packed bed at this temperature the two phases are in contact with the
same catalyst and exchange fast compared with the reaction, so aniline is converted wherever it
sits; taking only the liquid share as reacting would make the vapour-liquid split of the inlet a
conversion limit, which nothing in the chemistry supports. That is the reason for `mixed`.
What is not known: the article gives no rate law, reactor type or phase of the rate-determining
step, so whether the reaction goes in the liquid film only, and how the gas-liquid mass transfer
limits it, cannot be decided here. The per-pass conversion 0.98 and the selectivity (D-004) stay
ASSUMED either way; this declaration does not support them. Open question O-07: the real conversion
for a trickle-bed or slurry reactor needs kinetics and mass-transfer data (patents, O-01).

## D-013 Let-down flash drum V-102 and the off-gas product FG (2026-12-16)
Decision: a flash drum V-102 at 110 kPa(a) after the let-down valve; its gas goes to a new off-gas
product FG (fuel gas or ammonia recovery), its liquid to the columns.
Reason: the liquid leaving the 59 bar separator holds dissolved hydrogen (2.9 mol%) and ammonia
(1.5 mol%) at 313 K; letting it down releases them, and a real plant has a drum for it before the
columns. Flash gas about 5.7 kg/h. (The shortcut column's failed bubble point that first seemed to
need the drum turned out to be the Antoine form of the cyclohexylamine vapour pressure, D-011; the
drum is kept on the physical argument alone.)
Boundary: FG and the purge PURGE are off-gas products of `process.yaml` (`product:FG`,
`product:PURGE`), so a later LCI includes both as flows leaving the plant. No `lca/` exists yet
(`lca.source: none`); when it is built, each must be assigned a fate (fuel-gas credit, flare or
ammonia recovery), not left out.

## D-014 Ammonia in the loop: a prediction against an assumption (2026-12-16, ADR 0113)
The hand balance assumed 95 % of the ammonia in the gas at the separator; DWSIM predicts the loop gas at
0.5 mol% ammonia (hand: 3.5 mol%), a purge of 15.8 kg/h (hand: 21.5), 0.19 wt% ammonia in the product
(hand: 0.1) and 15 mol% ammonia in the flash gas of V-102. The assumption was wrong: it was an
unsupported sharp split, and the prediction replaces it. Source class (ADR 0113): property data
(ammonia and hydrogen solubility in the amines; Peng-Robinson with no fitted interaction parameters,
so the prediction itself is not measured data). Critical units (sized or costed from these values):
the high-pressure separator V-101 and the recycle compressor K-101 (gas flow 142 kg/h), the purge, and
the first column C-201 (its ammonia load). No Aspen Plus cross-check exists, so none of these values is
settled; per ADR 0113 equipment sized from them needs the more demanding of two results once a second
result exists, and the plant is not final.

## D-015 Reaction heat against the project's formation enthalpies (2026-12-16)
`cheme process simulate --check` compares DWSIM's reaction heat with the project's formation enthalpies:
for R-101 the difference is -2.856 kW against a data tolerance of 13.9 kW (aniline 400 kJ/kmol and ammonia
340 kJ/kmol between chemicals and DWSIM), so the 1413 kW stands. Cyclohexylamine and dicyclohexylamine
formation data come from chemicals/thermo through the user-defined compounds. Within tolerance, so it is
stated as a limitation, not a correction (contrast fatty-amines-1 D-016, where a missing value was 0).

## D-016 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the whole flowsheet (`process/aspen/cyclohexylamine-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113): the mixer, pump P-101, compressors, the heater, the conversion reactor R-101 (conversions 0.9457 and 0.0343 of aniline in parallel, as in D-004), E-102, V-101, the gas split and recycle, the valve, V-102, the shortcut column C-201 (DSTWU) and the rigorous column C-202 (RADFRAC, 16 stages, reflux 0.5, as in D-007); the tears S15 and S18 converge. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: aniline is `ANILINE` and cyclohexylamine `CYCLOHEXYLAMINE` (the bare formulas `C6H7N` and `C6H13N` are not in the databank as such; boiling points 456.9 and 408.2 K in Peng-Robinson against 457.6 and 407.5 K measured); dicyclohexylamine `C12H23N` is the one compound of that formula (527.3 K against 529 K) and ammonia `H3N`. C-201: `RDV=1.` (partial condenser, all-vapour distillate: the distillate S16 carries 1.1 mol% dissolved ammonia and 0.05 mol% hydrogen, and a total condenser has no bubble point in Aspen, which failed the block; DWSIM's S16 at 407.3 K is the dew point of cyclohexylamine, 407.5 K at 101 kPa, so it is a vapour there too), the reflux ratio `RR=-1.3` (1.3 times Aspen's own minimum, the rule of D-007) because the authored 0.40 is below Aspen's minimum of 0.56 (the block then substitutes twice the minimum on its own), and the design-spec limits narrowed to 0.9 to 0.99999999 (recovery of cyclohexylamine) and 1E-6 to 0.1 (recovery of aniline) so that the secant iteration stays in the valid range. The model ends with no error, 5 warnings (flat spec response in the secant iterations) and one severe error in a spec iteration (the Winn equation at an intermediate recovery); the final pass is clean.

Temperatures, pressures and the column key recoveries are authored by the case; the check tests the enthalpies, the phase splits and the shortcut column. Listed differences (ADR 0113):
- Q8 (C-201 condenser): 196 against 406 kW (-51.7 %), **convention** with **property data**: DWSIM's shortcut column condenses the whole overhead, (R + 1) x D x heat of vaporization at R = 0.40 (hand: 1.4 x 25.4 kmol/h x 38.0 kJ/mol = 375 kW, DWSIM +8 %); Aspen with a vapour distillate condenses only the reflux, R x D x heat of vaporization at its R = 0.73 (hand 196 kW, matches). Critical for the condenser: a total condenser at R = 0.73 needs about 460 kW, which is the sizing value.
- Q7 (C-201 reboiler): 617 against 558 kW (+10.5 %), **model choice** or **property data**, cause not found: it follows from the reflux ratio, Aspen's minimum 0.56 against DWSIM's 0.31 (the plant's 0.40 = 1.3 x 0.31); at equal reflux ratio the energy balances agree (hand: reboiler = condenser + distillate vaporization + feed heating). Aspen's pure-component volatility of cyclohexylamine to aniline is right (4.22 at 410 K and 3.44 at 450 K against 4.42 and 3.45 from the open vapour-pressure correlation, thermo 0.6.1); a hand Underwood for the binary gives a minimum of 0.36, near DWSIM's. So Aspen's 0.56 is not explained by the vapour pressures. Critical (C-201's reflux, stages and duty); sizing takes Aspen's 617 kW, the more demanding. Open: O-08, issue #1952 (`agent-ready`); the tracker is #1942.
- S10, S12, S13, S15 (gas of V-101 and the recycle) +5.2 % in flow, Q6 (K-101) +6.4 %, S11 hydrogen 1.41 against 2.86 mol%, S20 (flash gas of V-102) 3.4 against 5.7 kg/h (-39.6 %, hydrogen -0.034 in mole fraction): **property data**, the solubility of hydrogen in the amine liquid at 5.9 MPa (Aspen dissolves half as much as DWSIM; a measured value was not looked up, which side is right is not settled). Critical for the recycle compressor and the loop's gas flow, not for a product specification; sizing takes Aspen's larger recycle gas and K-101's 4.86 kW.
- S16 (cyclohexylamine product): 410.65 against 407.35 K (+3.3 K), ammonia +0.0023 in mole fraction (1.32 against 1.09 mol%), cyclohexylamine 98.65 against 98.86 mol%: **property data**. The temperature: the open vapour-pressure correlation gives 410.0 K at 110 kPa, so Aspen's is +0.7 K and DWSIM's -2.6 K; ammonia's volatility in the amine (Aspen leaves more ammonia in the liquid S21: +0.0022). Not critical. S17 -2.1 K, S18 -1.8 K follow the column.
- Q4 (P-101): 6.25 against 6.98 kW (-10.4 %), **property data**, cause found: the liquid density of aniline at 305 K, 1068 kg/m3 in Aspen and 957 in DWSIM (flow equal, power proportional to volume), against 1011 kg/m3 from the open correlation (Aspen +5.7 %, DWSIM -5.3 %); not critical, sizing keeps the more demanding 6.98 kW.
- Q3 (E-102) +5.6 % (551 to 582 kW), Q2 (R-101) -2.6 %, Q1 -1.1 %: **property data**, not separated (the reactor effluent S8 differs by +0.3 % in flow and +0.0092 in hydrogen fraction); Q3 takes Aspen's 582 kW. Q5, Q9, Q10 within 1 %.

Open: O-08. The tracker is #1942.

## D-017 C-201 stays a shortcut column in DWSIM, rigorous in Aspen (D-018) (2026-12-19)

ADR 0118 asks for a rigorous C-201. The seed of `cheme process rigorous-spec` (run of D-011, reflux 0.40, DWSIM's minimum 0.3065, Aspen's 0.56 per D-016): 28 stages (1.1 x Gilliland's 24.5, plus the condenser), feed stage 24 (Kirkbride, 21.9 of 27 stages above the feed), reflux ratio 0.40 and the bottoms flow 1.0149 kmol/h (distillate 25.447 kmol/h). The rigorous column was set with the seed and then with the reflux at 1.3 x Aspen's minimum (0.73).

DWSIM's `DistillationColumn` does not converge for it: "Solver reached the maximum number of iterations without converging". Tried (stages / feed stage / reflux ratio): 28/24 at 0.73, 1.5, 3, 10, 0.5 and 0.4; 34/29 at 3; 28/14 at 0.73; 22/18, 18/14, 14/11 and 10/7 at 0.73; 24/20 at 0.6, 1, 2; 20/16 at 0.5; 6/3 at 0.5. Only a few set-ups at a reflux of 0.4 to 0.5 converge for C-201 (24/20 at 0.4, 14/11 and 10/7 at 0.5), and with them C-202 (rigorous since D-011, fed by C-201's bottoms) fails, because the bottoms of these short or low-reflux columns are not the specified composition (more than the 0.0248 cyclohexylamine of D-007), so no stream value comes out to check. The purities cannot be met in a set-up that converges.

Probable cause, not established: the shortcut column's distillate holds 1.1 mol% ammonia and 0.05 mol% hydrogen (S16 of the D-011 run), dissolved in a total condenser's liquid at 110 kPa(a) and 407 K, where their partial pressures exceed what the liquid holds; Aspen's model (D-016) has a partial condenser with a vapour distillate (RDV = 1) for this reason. A partial-condenser column in DWSIM needs a third outlet port (vapour, distillate, bottoms) and a stream for the vapour product, which means changing the flowsheet's mass balance (the off-gas of C-201 would no longer be in S16); that is a design decision, not a conversion. Recorded as ADR 0118's exception ("does not converge rigorously in a reasonable setup"): **C-201 stays the shortcut column of D-007, unchanged** (reflux 0.40), and the difference of D-016 (Q8, Q7, the reflux below Aspen's minimum) is classified **model choice** (shortcut with a total condenser against Aspen's DSTWU with a vapour distillate). Follow-up for a person: model C-201 with a partial condenser and a vapour off-gas stream (condenser: partial, vapor_flow; flowsheet change), then rerun DWSIM and RADFRAC; the plant's issue #1952 stays open for it.

## D-018 C-201 rigorous in Aspen RADFRAC with a partial condenser and a vent; DWSIM keeps the shortcut (2026-12-19)

ADR 0118 and 0119: C-201 takes its rigorous design from Aspen RADFRAC. DWSIM's `DistillationColumn` does not converge for it (D-017: 28/24 to 6/3 at reflux 0.4 to 10, a few set-ups converge at reflux 0.4 to 0.5 whose bottoms miss the 0.0248 cyclohexylamine); with a partial condenser and a vapour outlet of 0.4 kmol/h it converges at 28 stages, feed stage 24, reflux 0.4 (the batch's earlier attempt), but the aniline column behind it hits the iteration limit at reflux 0.5, 0.7 and 1.0, at 36 stages C-201 itself hits it, and at 45 stages it misses aniline's balance by 0.16 % (ADR 0119's evidence). The flowsheet has no vent stream (a shortcut column has two outlets, ADR 0119), so the DWSIM model keeps the shortcut column of D-007 unchanged, and the vent exists in the Aspen model only.

**Aspen RADFRAC design** (`process/aspen/cyclohexylamine-1.inp`: the DSTWU block and its two design specifications replaced by RADFRAC, condenser `PARTIAL-V-L`; the flowsheet line gets the extra outlet `VENT`; the mapping `process/simulation.aspen-plus.yaml` unchanged): **28 stages, feed stage 24, reflux ratio 1**, 110 / 120 kPa(a), bottoms 1.015 kmol/h, vapour-to-total-distillate ratio 0.0157 (the vent). Seed of `cheme process rigorous-spec`: 28 / 24, reflux 0.4, bottoms 1.0149 kmol/h; the stages and feed stage are the seed's, the reflux is raised: at the seed's reflux 0.4 the keys are missed (cyclohexylamine in the bottoms 0.098, aniline in the distillate 3e-3); 0.5 and 0.6 miss them, 0.8 meets them (0.0240 and 1.0e-5), 1 is the design. Keys in the plant run: cyclohexylamine in the bottoms (S17) 0.0226 (limit 0.0248), aniline in the distillate (S16) 8e-7 (limit 2.1e-5); the purities were not relaxed. The bottoms flow is pinned (a mole-fraction specification on the bottoms converged in Aspen's engine but not in its COM run).

**Vent (Aspen only; give this flow when the flowsheet gets a vent stream).** 0.4005 kmol/h (26.6 kg/h) of vapour at 393.6 K and 110 kPa(a): cyclohexylamine 0.241 kmol/h (60 mol%), ammonia 0.153 kmol/h (38 mol%), hydrogen 0.0057 kmol/h (1.4 mol%), aniline negligible. It takes about half of the distillate's ammonia and the cyclohexylamine of about 1 % of the product flow (S16 falls by 1.0 %), so an off-gas recovery would return it. The liquid distillate S16 keeps 0.73 mol% ammonia at its bubble point (393.6 K), against 1.1 mol% in the shortcut's S16.

**Duties against the shortcut (DWSIM).** Reboiler (Q7) 714 kW (shortcut 558 kW, +27.9 %), condenser (Q8) 582 kW (406 kW, +43.3 %); S16 leaves at 393.6 K against the shortcut's 407.4 K (the shortcut sets it at its condenser temperature). The difference is **model choice** (a shortcut with a total condenser at reflux 0.4 against a column with a partial condenser, a vent and a reflux of 1). #1952's open question is answered by it: the design reflux of 0.4 is below what the rigorous column needs in Aspen (about 0.8) and below Aspen's DSTWU minimum of 0.56 (D-016); sizing takes Aspen's duties (the more demanding) and its 28 stages. The feed pressure (110 kPa(a)) is below the pressure of stage 24 (about 118 kPa(a)): Aspen warns, convention (the case authors the feed pressure). The rigorous design needs an AspenTech licence to rerun; the DWSIM model alone reproduces the shortcut.

## ASSUMED values (count 17)
Capacity (2500 kg/h) and 8000 h/a; feed purities and conditions; per-pass conversion 0.98;
selectivity 0.965; hydrogen ratio 6; loop pressure drops; separator temperature; NH3 gas split
95 %; purge fraction 10 %; column 1 splits (CHA 99.9 %, ANI 0.1 %); column 2 splits (ANI
99.5 %, DCHA 0.5 %); column pressures; every temperature other than the reactor's; utility
levels; the pressure basis (absolute) of 6 MPa; the lumped DCHA reaction. Dossier flags: none of
the used values was `derived`, `uncertain` or `check original`; the 6 MPa, 230 C, >96 % yield and
purity values were re-read in the article text.

## Open items
(O-05 and O-06 below are closed by D-011 and the registry entries of 2026-12-16; they are kept as the record.)
- O-01 Plant-scale data for aniline hydrogenation (conversion per pass, selectivity, hydrogen
  ratio, catalyst life, reactor type): patents, BREF-type documents or other Ullmann articles
  (Amines, Aromatic; aniline).
- O-02 VLE and LLE of cyclohexylamine, aniline, dicyclohexylamine, ammonia, water (DECHEMA,
  Dortmund Data Bank), the cyclohexylamine-water azeotrope, and a real column design.
- O-03 Heat of reaction, rate law, effect of ammonia on the catalyst, the dicyclohexylamine split.
- O-04 Water and its handling if the cyclohexanol route is chosen (water forms there; the
  azeotrope at 44.2 wt% amine stated in the article matters).
- O-05 Energy balance: no duty, no enthalpies, no property method (no package of cheme covers
  these amines); `cheme process energy` reports "not evaluable".
- O-07 Reaction phase and kinetics of the aniline hydrogenation (D-012): the real conversion for a
  trickle-bed or slurry reactor needs a rate law, hydrogen solubility and gas-liquid mass transfer data.
- O-06 (closed 2026-12-16) Registry entries for cyclohexylamine, dicyclohexylamine are missing in
  `chemicals/chemicals.yaml`; `process.yaml` chemistry.outputs holds only a purge-gas placeholder (the products are missing there).
  The coordinator must add the entries before this draft is built into the catalog.
- O-08 (D-016, issue #1952) C-201's minimum reflux ratio: 0.31 (DWSIM, the plant's 0.40 = 1.3 x min) against 0.56 (Aspen DSTWU); which is right is not settled, and with it the reflux, the stages and the reboiler duty (sizing keeps Aspen's 617 kW).
