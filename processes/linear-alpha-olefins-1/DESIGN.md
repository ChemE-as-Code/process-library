# Design decisions

Linear alpha-olefins (1-hexene, 1-octene, 1-decene and the other cuts) by the full-range
oligomerisation of ethylene on a nickel catalyst, issues #1131 and #1351 of the library. Concept
stage: route and boundary, design basis, balanced BFD/PFD, a DWSIM model of the whole plant with a
Schulz-Flory reaction, a balance script, preliminary cradle-to-gate LCI. One entry per decision:
what was decided, why, what was rejected, what it assumes. The numbers live in the YAML files
(`process/*.yaml`, `lca/lca.yaml`) and `scripts/`; this file keeps the reasons. Run of 2026-12-13
with cheme-as-code 1.17 (the library's pin).

**Clean-room build.** Everything comes from open sources (patents read on Google Patents, one open
review, the `chemicals` and `thermo` packages). Facts are restated in our own words; no table,
figure or text is copied. Encyclopedia chapters and licensed databases were not used.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Shell Oil, US 4,020,121 A (1977) "Oligomerization reaction system", https://patents.google.com/patent/US4020121A/en | nickel chelate catalyst with a phosphino-carboxylic acid ligand in 1,4-butanediol, biphasic reaction with a product phase, flash of dissolved ethylene, recycle (D-001, D-006, D-009) |
| SRC-2 | Keim, W. (2013) Angew. Chem. Int. Ed. 52, 12492, doi 10.1002/anie.201305308 | history and chemistry of SHOP: Schulz-Flory distribution, nickel with P-O chelate ligands, polar solvent, first plant of about 300 kt/a (D-001, D-002, D-004) |
| SRC-3 | Forestiere, Olivier-Bourbigou, Saussine (2009) Oil Gas Sci. Technol. 64, 649, doi 10.2516/ogst/2009027 | homogeneous oligomerisation catalysts and chain-growth statistics, alternatives to SHOP (D-001, D-004) |
| SRC-4 | Wikipedia, Shell higher olefin process | operating window 80 to 120 C and 70 to 140 bar (D-004, D-010); a pointer, not a primary source |
| SRC-5 | `chemicals` 1.5.2 and `thermo` (Bell et al.) through `cheme chemistry thermo` | ideal-gas formation data, critical constants, molar masses (D-004, D-011) |
| SRC-6 | Ullmann's and Kirk-Othmer chapters on olefins | **not read** (licensed); pointers only |

Library entries reused: ethylene-1 (the feed), btx-1 (allocation text and the structure of its
lca/), acrolein-1 (conventions of the balance script, DWSIM specs and `pac/` migration),
1-4-butanediol-1 (the solvent make-up).

## D-001 Route and boundary (2026-12-13)
Decision: full-range ethylene oligomerisation of the SHOP type (SRC-1, SRC-2): nickel with a P-O
chelate ligand, dissolved in 1,4-butanediol, ethylene at 8.2 MPa(a) and 363 K, a Schulz-Flory
product distribution. The flowsheet is: ethylene compression, reaction (one lumped stage), product
cooling, ethylene recovery by two flashes with compression of the gas back to the reactor, and a
six-column direct-sequence fractionation. Boundary: ethylene, power, steam and cooling water in;
seven olefin cuts out. The catalyst and solvent loop and its phase separation sit inside the
reactor block (D-009). Ethylene storage and product tanks are outside.
Rejected: the Ziegler chain-growth route with aluminium alkyls (stoichiometric, higher-pressure,
catalyst destroyed in a hydrolysis step: more material to model and no open design data read); the
on-purpose Cr trimerisation and tetramerisation (1-hexene and 1-octene at high selectivity, but
the library asks for the full range with 1-decene and the coproducts, and the on-purpose route
is a candidate for a separate entry). Stop at fractionation before SHOP isomerisation and
metathesis to retain the seven alpha-olefin cuts (D-019).
Assumptions: none of the numbers of the route are given by a licensor; see D-004.

## D-002 Capacity (2026-12-13)
Decision: 200 kt/a of olefins in 8000 h/a (25 000 kg/h), ASSUMED. One train below the 300 kt/a
first SHOP plant (SRC-2); not a client figure.
Reason: sets the equipment size; the LCA is per kg and independent of it.

## D-003 Ethylene feed (2026-12-13)
Decision: polymer-grade ethylene at 2500 kPa(a) and 298 K by pipeline from ethylene-1, ASSUMED pure
(no ethane, methane, water or oxygenates). The LCA links the feed to ethylene-1's dataset.
Rejected: a guard bed for catalyst poisons (not modelled at this stage).

## D-004 Reaction model and distribution (2026-12-13)
Decision: chain growth by Schulz-Flory statistics with a constant growth ratio K = 0.75, mole
ratio of the olefin with n+2 carbon atoms to that with n (ASSUMED within the 0.7 to 0.8 typical of
SHOP-type catalysts, SRC-2, SRC-3). The mass share of the olefin with j ethylene units is
proportional to j * K^(j-2) (all values in `scripts/lao_balance.py`). One lumped reaction per even
carbon number (`process/reactions.yaml`) with conversions of the inlet ethylene that sum to 0.75
per pass, ASSUMED; the olefins C4 and heavier do not react again (no co-oligomerisation, no
isomerisation). The C20+ tail is lumped into 1-eicosene. Reaction at 363.15 K and 8200 kPa(a)
(inside the 80 to 120 C and 70 to 140 bar window of SRC-4), pressure drop 200 kPa, heat removed by
cooling water.
Consequence: the idealised distribution puts about 31 % of the mass in C12 to C18, below the 40 to
50 % Keim reports for commercial plants (SRC-2). It is a model, not agreement with a plant: a
different K moves the cuts, which is why K is ASSUMED. The C4 and C6 recycle through the reactor
as inert.

## D-005 Idealisations of conversion and purity (2026-12-13)
Decision: every ethylene molecule leaves as an olefin (no vent, no purge, no by-products, no
ethane, no polyethylene wax); every olefin is the pure 1-alkene (no internal or branched isomers,
a few per cent in practice). Product purities in the model are thus higher than a real plant's
and a comonomer grade is not checked.

## D-006 Ethylene recovery (2026-12-13)
Decision: the reactor product at 340 K is let down to 1100 kPa(a) (V-101), the gas goes to the
recycle compressor, the liquid is let down to 350 kPa(a), heated to 330 K (E-103, LP steam) and
flashed again (V-102); that gas is compressed to 1100 kPa(a) (K-103) and joined with the first
flash gas, and K-102 compresses the mixture to 8500 kPa(a). Ethylene S3 is the torn stream of the
simulation. The liquid to fractionation retains 2.8 mol% ethylene.
Rejected: a single flash at low pressure (more compression work and loss of ethylene to the
columns).

## D-007 Fractionation (2026-12-13)
Decision: six shortcut columns (Fenske-Underwood-Gilliland, total condenser) in direct sequence,
light key to the top: C4/C6, C6/C8, C8/C10, C10/C12, C14/C16 and C18/C20; the C12-C14 cut and
the C16-C18 cut are taken as the tops of C-205 and C-206 and the C20+ as the bottoms of C-206.
Key recoveries are specified (0.3 mol% of the heavy key in the distillate and 0.02 to 0.05 mol% of
the light key in the bottoms for C-201 to C-204; 2 mol% and 1 mol% for the cuts of C-205 and C-206).
The reflux ratios are 0.30, 2.02, 1.6, 1.9, 0.81 and 2.08 (C-201 to C-206), about 1.3 times the
minimum (ASSUMED). Pressures fall from 700 kPa
at C-201 to 3 kPa at C-206 so that the bottoms stay below 523 K (the HP steam reboilers).
Result: 1-hexene 99.6, 1-octene 99.5 and 1-decene 99.5 mol%.
Rejected: indirect sequence and heat-pumped columns; no heat integration at the concept stage
(the C-201 bottoms leave at 501 K).

## D-008 Ethylene in the C4 cut (2026-12-13)
Decision: left as it is, the C4 cut carries 10.5 mol% (about 4 wt%) dissolved ethylene. A shortcut
column has no partial condenser or vent and the model gives no other way to split a
non-condensable. It is declared as an LCA emission exclusion (not an emission, not zero).
Open item: a partial condenser or a deethenizer, recycling the ethylene to the reactor.

## D-009 Catalyst, solvent and the loop inside the reactor (2026-12-13)
Decision: the nickel catalyst, ligand, borohydride activator and the butanediol solvent circulate
inside the reactor block and are not flowsheet components. Their make-up is a consumable of the
LCA, ASSUMED: 0.5 kg of solvent and 0.02 kg of nickel per tonne of olefin. The ligand and the
activator are not counted separately (below the cut-off, ASSUMED). The plant has no effluent,
purge or vent (D-005): the emission list is empty, with declared exclusions for fugitive
emissions, the C4-cut ethylene (D-008), the solvent purge and storage.

## D-010 Utilities and machines (2026-12-13)
Decision, all ASSUMED: cooling water 298 to 308 K; HP steam 6000 kPa(a) (548.7 K) for the
reboilers; LP steam 500 kPa(a) for E-103; electric drives; compressor isentropic efficiency 0.75,
pump efficiency 0.65, drive efficiency 0.95; 100 to 200 kPa pressure drop per unit. The compression
is a single stage per machine, so K-101 and K-102 are large (965 and 839 kW): an intercooled train
would save power (open item).

## D-011 Simulation method (2026-12-13)
Decision: DWSIM 9.0.5 (Docker image cheme-dwsim:9.0.5), Peng-Robinson. It is not qualified for the
dense gas-liquid state at 8.5 MPa, so the numbers are screening estimates. The mixer M-104 after the
reactor (the vapour and liquid outlet ports of R-101) shows an energy imbalance of 1.95 MW of a
dense-phase artefact of the equation of state; it is accepted and documented, not used for the
design. The stream values come from `cheme process simulate --fill`; the equipment duties from
that run.

## D-012 Independent balance (2026-12-13)
Decision: `scripts/lao_balance.py` derives the Schulz-Flory shares, the conversions of
`process/reactions.yaml`, the fresh ethylene flow and the ideal-gas reaction heat (19.0 MW), and
prints the cut flows the DWSIM run reproduces (balance-output contract, ADR 0027); the flowsheet's
S1 cites it. The reaction heat in DWSIM is 20.6 MW (real-gas basis), 8 % higher.

## D-013 LCA scope (2026-12-13)
Decision: cradle-to-gate, per kg of the 1-hexene cut (S19). The ethylene links to ethylene-1's
dataset, steam to the shared heat entry, electricity and cooling water to the shared mapping, the
solvent to 1-4-butanediol-1 and nickel to the shared nickel entry. The result is a partial
carbon footprint until the Atlas build supplies the background (see `lca/results.md`).

## D-014 Allocation (2026-12-13)
Decision: mass, over the seven cuts (C4, C6, C8, C10, C12-C14, C16-C18, C20+), one reaction and one
fractionation train: no subdivision, and exergy or energy do not separate liquid hydrocarbons
of similar exergy and heating value. The WBCSD price rule needs prices; none were sourced
(`deviation` in `lca/lca.yaml`). 1-Hexene takes 11.2 % of the burden.

## D-015 The Aspen Plus cross-check (2026-12-19)
An Aspen Plus V14 model of the whole flowsheet (`process/aspen/linear-alpha-olefins-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds the compressors K-101, K-102 and K-103, the mixers, the coolers and heater, the conversion reactor R-101 (nine oligomerisation reactions, conversions as fractions of the inlet ethylene, as in D-004) with its adiabatic flash, the valves, the flashes V-101 and V-102, the pump P-201 and the six DSTWU columns C-201 to C-206 with the D-007 recoveries (design specs restate the key mole fractions); the ethylene recycle S3 is the tear stream. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: the alias of each olefin. The draft wrote the bare formulas (`C4H8` ... `C20H40`), which the databank does not know (the first run failed with MW missing for every olefin, and core#578 warns that isomer formulas can resolve to the wrong compound). They are now `1-BUTENE`, `1-HEXENE`, `1-OCTENE`, `1-DECENE`, `1-DODECENE`, `1-TETRADECENE`, `1-HEXADECENE`, `1-OCTADECENE` and `1-EICOSENE`: the linear alpha-olefins of `process/materials.yaml`. The model ends with no error and no warning in the input; the run has 1 block message (C-201, below).

Temperatures and pressures are authored by the case, so the check tests the reactor-effluent split, the recycle, the columns and the energy balance. Of 369 values compared, 4 duties are beyond the listing threshold; temperatures agree within 1.8 K, flows within 1.8 % and fractions within 0.004 (the C-205 and C-206 key fractions within 1e-4). Listed differences (ADR 0113); none is a **convention**:
- Q4 (E-102): DWSIM 2 563 kW against Aspen 603 kW (-76.5 %). Resolved in D-018 (#1956).
- Q10 (C-201 condenser): 479 against 389 kW (+23.3 %), and Q9 (C-201 reboiler) 3 060 against 3 014 kW (+1.5 %). **Model choice**: Aspen's DSTWU gives a minimum reflux ratio of 0.386 for the D-007 recoveries (top 294.5 K, bottom 498.9 K, 10.7 minimum stages) and the design reflux ratio is 0.30, below it. Aspen then runs at 2 times the minimum (0.77), which is the whole of the condenser difference. **Critical finding**: the D-007 reflux "about 1.3 times the minimum" is below the minimum in Aspen. The cause (the ethylene dissolved in the C4 cut, D-008, as a non-key component, is the candidate) is not found. Sizing takes Aspen's C-201 duties (the more demanding). Open item, issue #1955.
- Q11 (C-202 reboiler): 301 against 226 kW (+33.0 %). **Model choice** with **property data**: a small net duty (the feed S18 arrives 1.8 K cooler from C-201) between two large terms (condenser 791 against 753 kW, +5.1 %); cause not traced further. C-202's reflux ratio 2.02 is above Aspen's minimum (1.42). Critical (reboiler); sizing takes Aspen's 301 kW, the more demanding.
- The other columns' duties (Q13 to Q20) agree within 5 % (-4.8 % to +4.5 %), the compressors and the other exchangers within 4 %, and the key fractions of C-201 to C-206 within 1e-4. The recycle S3 differs by -0.6 % in flow and +0.003 in ethylene fraction.

Open at this review: the C-201 reflux (#1955). The tracker is #1942.

Update (2026-12-19, D-016): C-205 is a rigorous column now (its -4.8 % and -2.9 % above are gone); C-201 to C-204 and C-206 stay shortcut columns.
## D-016 C-205 as a rigorous column; C-201 to C-204 and C-206 stay shortcut columns in DWSIM, rigorous in Aspen (D-017) (2026-12-19)

ADR 0118: the six shortcut columns of D-007 seeded rigorous ones (`cheme process rigorous-spec`). One is converted; DWSIM's rigorous column does not converge for the others, so they stay shortcut columns (the ADR's exception).

**C-205 (C12-C14/C16+ cut), converted.** Seed: 22 stages (1.1 x Gilliland's 18.19, plus the condenser), feed stage 11 (Kirkbride), reflux ratio 0.81 (the shortcut's, 1.3 x DWSIM's minimum 0.623) and the bottoms 36.7308 kmol/h (distillate 24.627 kmol/h). The keys (C14 in the bottoms 0.01, C16 in the distillate 0.02, D-007) are results; the seed misses them: C14 in the bottoms (S26) 0.049, C16 in the distillate (S25) 0.078. With 30 stages, feed stage 15 and reflux 1.2 they are 0.0017 and 0.0076; 26/13 and 28/14 at reflux 1.0 do not converge. Final: **24 stages, feed stage 12, reflux ratio 1.2 (1.9 x DWSIM's minimum), bottoms 36.7308 kmol/h**: C14 in the bottoms 0.0036 (limit 0.01), C16 in the distillate 0.0105 (limit 0.02). Duties against the shortcut run: condenser (Q18) 862 against 707 kW (+22 %), reboiler (Q17) 646 against 486 kW (+33 %). The shortcut's design reflux 0.81 is therefore too low for the specified split at a fixed product flow; the rigorous column needs 1.2.

**C-201 (C4/C6), C-202, C-203, C-204 and C-206 stay shortcut columns.** DWSIM's `DistillationColumn` does not converge in any set-up tried:
- **C-201** (seed 22/8 at reflux 0.3, DWSIM's minimum 0.231; Aspen's DSTWU minimum 0.386, issue #1955; bottoms 138.085 kmol/h): 22/8 at 0.5 (1.3 x Aspen's minimum) and 0.3; 30/11 at 0.6 and 1; 14/5 at 0.5; 40/14 at 2: "Solver reached the maximum number of iterations without converging". The feed carries about 10 mol% dissolved ethylene (D-008), which a total condenser at 700 kPa(a) cannot hold as liquid; as for cyclohexylamine-1 C-201, a partial condenser with a vapour product (a flowsheet change) is the probable remedy; not tried here.
- **C-202** (seed 36/15 at 2.02, minimum 1.574; bottoms 104.939 kmol/h): 36/15 at 2.02: maximum iterations; 42/17 at 2.5: "Failed to fulfill mass balance for Ethylene" at a relative error of 0.39 (ethylene is a trace in this feed).
- **C-203** (seed 32/13 at 1.6, minimum 1.253; bottoms 80.0351 kmol/h): 32/13 at 1.6 and 2.5; 40/16 at 2; 45/18 at 2: maximum iterations.
- **C-204** (seed 35/14 at 1.9, minimum 1.483; bottoms 61.3575 kmol/h): 35/14 at 1.9 and 1.4; 26/11 at 1.9; 40/16 at 2.5; 45/18 at 3; 50/20 at 2: maximum iterations (also with the rigorous C-205 behind it).
- **C-206** (seed 24/14 at 2.08, minimum 1.602; bottoms 23.0176 kmol/h): 24/14 at 2.08 and 1.5; 24/8 at 2.08; 30/17 at 3; 40/22 at 3: mass-balance failures for trace components (1-octene 1 to 2 %, 1-decene 0.25 to 14 %).
They stay the shortcut columns of D-007, unchanged. The reflux question of #1955 (C-201: design 0.30 below Aspen's minimum 0.386) is therefore not settled by a rigorous run; the shortcut duties of D-015 stand.

**Aspen Plus.** C-205 is a RADFRAC with the same stages, feed stage, reflux ratio and bottoms flow (`process/aspen/linear-alpha-olefins-1.inp`: the DSTWU block and its two design specifications replaced by the drafted RADFRAC block; the other five stay DSTWU; `.bkp` rebuilt; the mapping `process/simulation.aspen-plus.yaml` unchanged). The model's one error message is C-201's DSTWU (reflux below the minimum) of D-015. Aspen and DWSIM agree on the rigorous column: reboiler (Q17) 643 against 646 kW (-0.4 %), condenser (Q18) 863 against 862 kW (+0.1 %); the keys are met in both (C14 in the bottoms 0.0041 against 0.0036, C16 in the distillate 0.0116 against 0.0105; limits 0.01 and 0.02). D-015's -4.8 % and -2.9 % for this column (Aspen's DSTWU against DWSIM's shortcut, **model choice**) are gone. Everything else is as in D-015: C-201 (Q10 +23 %, Q11 +33 %, the open item #1955), C-202 to C-204 and C-206 within +5.1 % and -2.7 %, and Q4 (-76.5 %, as in D-015).

## D-017 C-201 to C-204 and C-206 rigorous in Aspen RADFRAC; C-201 with a partial condenser and a vent; DWSIM keeps the shortcuts (2026-12-19)

ADR 0118 and 0119: the five columns of D-016 that stay shortcut columns in DWSIM take their rigorous designs from Aspen RADFRAC. DWSIM's `DistillationColumn` does not converge for them (D-016: C-201 maximum iterations at 22/8 to 40/14; C-202 maximum iterations and a trace-ethylene balance error of 0.39, core#591; C-203 and C-204 maximum iterations at 32/13 to 50/20; C-206 trace-component balance errors, 1-octene and 1-decene). The DWSIM model keeps the shortcuts of D-007 unchanged; sizing takes the more demanding value (ADR 0113). `process/aspen/linear-alpha-olefins-1.inp` now carries all six columns as RADFRAC (the five DSTWU blocks and their ten design specifications replaced; the mapping unchanged); the five new blocks run with MAXOL = 200 outer iterations, and the pinned bottoms flows are the seeds' (the chain C-201 to C-206 is not a loop; C-201's is varied, see below). Key fractions from the Aspen run, against the flowsheet's:

| Column | Seed (stages / feed / reflux) | Design | Keys in the plant run | Reboiler / condenser, Aspen (shortcut) kW |
|---|---|---|---|---|
| C-201 (C4/C6, 700/750 kPa(a)) | 22 / 8 / 0.3 | **22 / 8 / 2**, partial condenser, vent | C4 in the bottoms 4e-8 (2e-4), C6 in the distillate 0.0028 (0.003) | 3 440 (3 014, +14 %) / 810 (389, +108 %) |
| C-202 (C6/C8, 200/230) | 36 / 15 / 2.02 | **36 / 15 / 6** | C6 in the bottoms 1.9e-9 (5e-4), C8 in the distillate 0.0022 (0.003) | 1 266 (226, +459 %) / 1 754 (753, +133 %) |
| C-203 (C8/C10, 100/130) | 32 / 13 / 1.6 | **32 / 13 / 3** | C8 in the bottoms 6e-7 (5e-4), C10 in the distillate 0.0022 (0.003) | 1 030 (693, +49 %) / 960 (625, +54 %) |
| C-204 (C10/C12, 40/60) | 35 / 14 / 1.9 | **35 / 14 / 3.5** | C10 in the bottoms 5e-7 (5e-4), C12 in the distillate 0.0022 (0.003) | 835 (482, +73 %) / 985 (635, +55 %) |
| C-206 (C18/C20, 3/10) | 24 / 14 / 2.08 | **30 / 17 / 3** | C18 in the bottoms 0.0020 (0.01), C20 in the distillate 0.0069 (0.02) | 864 (606, +43 %) / 1 068 (808, +32 %) |

The stages and feed stages are the seeds' except for C-206, whose seed stages were raised from 24 / 14 to 30 / 17 for margin (the seed meets the keys at reflux 3 with 0.0054 and 0.012). All five seeds miss the keys in Aspen at the shortcut's reflux (C-202 at 2.02: C6 in the bottoms 0.07; C-203 at 1.6: 0.036; C-204 at 1.9: 0.042; C-206 at 2.08: 0.029; C-201 at 0.3: 0.021); the reflux that holds the keys is about 5 (C-202, 36 stages: 4 misses, 5 meets), 2.5 (C-203), 3 (C-204: 2.5 misses) and 3 (C-206). The reflux of the design is raised to 6, 3, 3.5, 3, 2 (margins). The pinned bottoms flows hold because the keys are mass-balance limited; none was relaxed.

**C-201 and its vent (Aspen only).** The distillate carries dissolved ethylene (5 kmol/h of the feed's 188 kmol/h), which a total condenser at 700 kPa(a) holds only subcooled to about 293 K (the shortcut's S17 is at 293.5 K with 10.5 mol% ethylene). In RADFRAC the condenser is `PARTIAL-V-L` with a vapour-to-total-distillate ratio of 0.12 and the flowsheet line gets the outlet `VENT`; the condenser then runs at 308.5 K (cooling water). **Vent: 5.93 kmol/h (263 kg/h) of vapour at 308.5 K and 700 kPa(a): ethylene 2.48 kmol/h (42 mol%), 1-butene 3.45 kmol/h (58 mol%), hexene 1e-3 kmol/h.** It carries half of the feed's ethylene; the liquid distillate S17 keeps 2.54 kmol/h of ethylene (5.9 mol%) and 40.8 kmol/h of 1-butene (-10.2 % in flow against the shortcut's S17, C4 +0.047 in mole fraction: **model choice**, the vent). The bottoms flow of C-201 is varied (C6 in the distillate 0.0028, between 133 and 142 kmol/h: 138.1) because the pinned 138.085 kmol/h leaves C6 at 0.0036 in the plant run; a vent recovery would return the 1-butene. At 22 stages the column solves cleanly from reflux 2 up (reflux 1.25 meets the keys but Aspen reports dried-up stages; 1.5 and 1 miss them), so 2 is the design.

**Differences to DWSIM and sizing.** All differences to the shortcuts are **model choice** (shortcuts with a reflux below the rigorous requirement, and for C-201 a total condenser against a partial one). #1955 (C-201: design reflux 0.30 below Aspen's DSTWU minimum 0.386) is settled by it: the rigorous column needs about 2. The C-202 reboiler differs the most (+459 %): the shortcut's 226 kW is the energy of a feed that arrives at its bubble point at 750 kPa(a) and flashes into the 200 kPa(a) column, which the shortcut's energy balance leaves out. Sizing and costing take Aspen's duties (higher for all five columns) and the stages and feed stages of the RADFRAC designs. C-205 (rigorous in both simulators, D-016) is unchanged (Q17 -0.7 %, Q18 +0.0 %). Rerunning the rigorous designs needs an AspenTech licence; the DWSIM model alone reproduces the shortcuts.

## D-018 Use Aspen Plus for E-102 cooling duty (2026-12-27)

Use 603 kW removed (Q4, Aspen Plus, D-015) for sizing and cooling water.
At 38 006 kg/h, S6 cools from 363.15 to 340 K as pressure falls from
8.2 to 8.1 MPa(a). Run `uv run scripts/e102_duty.py` for the thermo 0.6.1
Peng-Robinson enthalpy check with ideal-gas heat capacities and zero binary
interaction parameters. Assuming a linear pressure drop with temperature,
the flash gives one liquid phase at 340, 345, 350, 355 and 363.15 K.
Peng-Robinson gives 601 kW and the Soave-Redlich-Kwong check reported in
#1956 gives 611 kW. All three duties agree within 2 %.

DWSIM's 2 563 kW implies a mean heat capacity of 10.5 kJ/(kg K) against
about 2.5 from both equations of state. The excess E-102 duty (about 1 959 kW)
nearly matches DWSIM's M-104 energy imbalance (1 956 kW, D-011).
Reject this duty as a simulator
error. ADR 0113 selects the more demanding of usable results, as in
cyclohexanone-1 D-013 for C-204. Keep E-102 in DWSIM to determine S7.
A given Q4 preserves the Aspen value on simulation refill. The internal
cause remains with ChemE-as-Code/core#586.

## D-019 Commercial route and product boundary (2026-12-31)

The [deployment records](../../deployments/linear-alpha-olefins.yaml) link Shell’s Geismar
fourth unit to SHOP. [CaRLa’s SHOP reaction schemes](https://www.carla-hd.de/wp-content/uploads/2018/07/Higher-Olefins.pdf#page=1)
identify nickel-catalysed ethylene oligomerisation and distinguish it from subsequent
isomerisation and metathesis. The match covers the main conversion. The specific catalyst
formulation, solvent, K and separation train at Geismar remain OPEN.

[Shell’s NEODENE product range](https://www.shell.com/business-customers/chemicals/our-products/shell-performance-olefins/neodene-linear-alpha-and-internal-olefins.html)
includes SHOP 1-hexene and 1-octene for polyethylene and 1-decene for lubricant intermediates.
Keep all seven cuts at the fractionator outlets. Isomerisation moves terminal double bonds
and metathesis redistributes chain lengths to make internal olefins. Including those steps
would change the products and allocation basis. D-001’s former restriction to C12+ and
description of a propylene origin were unsupported. Actual cut routing, recoveries and
whether Geismar sells all seven cuts remain OPEN.

The ASSUMED 200 kt/a total is just under half the 425 kt/a alpha-olefin increment at
Geismar. Cedar Bayou’s 250 kt/a counts only selective 1-hexene (model C6 output
22.5 kt/a). The same chromium trimerisation route at Mesaieed and Al Jubail also
targets only 1-hexene among the three. Capacities there and the individual C6, C8 and C10
products of Cedar Bayou’s separate full-range units remain OPEN in these records.
The sample establishes neither market shares nor plant yields. Retain the concept basis
and mass allocation. Re-rating the columns against a measured distribution remains OPEN
pending plant data and an Aspen rerun.

## Open items
- Partial condenser or deethenizer on C-201 (D-008).
- Intercooled compression and heat integration of the column bottoms (D-007, D-010).
- Co-oligomerisation of recycled C4 and C6 and isomerisation, which move the distribution (D-004).
- A distribution fit to a published plant, not an assumed K (D-004).
- A qualified property method for the reactor and flash section (D-011).
- Sourced prices to test the allocation (D-014); sourced catalyst and solvent make-up (D-009).
- C-201 design reflux 0.30 is below Aspen's minimum 0.386 (D-015, #1955).
- Hazard decision (hazards, safety) and P&IDs: not started.
