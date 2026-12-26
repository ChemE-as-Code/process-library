# Design decisions

Acetic anhydride by the ketene route, issue ChemE-as-Code/process-library#131. Concept stage:
route and boundary, design basis, balanced BFD/PFD, preliminary gate-to-gate LCI. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the
YAML files (`process/*.yaml`, `lca/lca.yaml`) and `scripts/ac2o_balance.py`; this file keeps the
reasons. Run of 2026-10-28 (library commit 11d50ef, cheme-as-code 0.8.0, pyDEXPI 2.1.0).

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Hoechst AG, US 4,455,439 (1984) "Process for the preparation of ketene", https://patents.google.com/patent/US4455439A/en | Example and Comparison Example; description (prior art) | full text read (Google Patents) | cracking at 700 C, furnace outlet 358 mbar, 3.6 t/h acid; conversion 84 %, ketene 92 % of acid reacted (77 % of acid fed); condensate 38 wt% acetic acid; condensers on cooling water then -10 C brine, crude ketene at -5 C / 266 mbar; gas velocity 30-80 m/s; TEP catalyst and NH3 injection after the coil (no rates given); by-products CH4, CO2, CO, ethylene, allene (no amounts); nickel-free coil alloys |
| SRC-2 | Celanese, US 8,653,303 B2 (2014) "Processes for preparing acetic anhydride", https://patents.google.com/patent/US8653303B2/en | sections on ketene, Primary Reaction, Conversion of Unreacted Ketene; Tables 1-3 | full text read (Google Patents) | TEP 0.1-0.5 wt% of the feed; absorber top 3-100 kPa, overhead 35-55 C; reaction heat stated as -63 kJ/mol; crude anhydride preferably >= 85 wt%, acid 0.1-20 wt%; vent ketene 0.1-10 wt%; liquid circulation about 100 kg per kg ketene; decomposition gas burned for fuel, e.g. in the cracking furnaces |
| SRC-3 | Padmanabhan, N., Deshpande, P.K., Kuloor, N.R. (1968) "Catalytic cracking of acetic acid to acetic anhydride", I&EC Process Des. Dev. 7(4) 511-516 | abstract (IISc ePrints record) | abstract only | TEP a better catalyst than silica gel; best ketene yield at 750 C and 100 mmHg; first-order kinetics measured (not used: no rate law taken) |
| SRC-4 | Ullmann's Encyclopedia, "Acetic Anhydride and Mixed Fatty Acid Anhydrides", doi:10.1002/14356007.a01_065 | - | not read (licensed) | route reference lead only (issue #131) |
| SRC-5 | `chemicals` / `thermo` packages (Bell et al.), via `cheme chemistry thermo` and `cheme run` | ATcT/CRC formation enthalpies, TRC ideal-gas Cp, liquid Cp, Hvap, vapour pressure correlations | used | materials.yaml data, heats of reaction, script enthalpies, scripts/check_open_data.py (D-015: per-source ketene heats of formation, Wagner and Peng-Robinson vapour pressures, liquid Cp integrals) |
| SRC-6 | DWSIM 9.0.5.0 with cheme 1.17.0's translation (Peng-Robinson), run by `cheme process simulate --check` | firebox, acid column, formation-data check (ChemSep ketene -61.1 kJ/mol) | used, nothing filled | process/simulation.yaml, D-015 |

Not used: Intratec's acetic anhydride cost-report page (commercial; only its public summary was
seen) and a 2008 dilute-acid recovery abstract (Chemical Industry and Engineering, Tianjin), which
confirm extraction plus azeotropic dehydration (butyl acetate entrainer) as the usual recovery but
give no number we use.

## D-001 Route and boundary (2026-10-28)
Decision: the ketene route as the issue prescribes: acetic acid cracked to ketene and water
(fired tubular furnace, vacuum, triethyl phosphate), NH3 neutralisation, condensation of water
and unconverted acid as dilute acid, reactive absorption of ketene in acetic acid
(CH2CO + CH3COOH -> Ac2O), two-column distillation, recovery of the dilute acid and recycle.
Boundary: glacial acetic acid, TEP, ammonia, natural gas and air in; anhydride, residue,
wastewater, flue gas, utilities out. The absorber vent gas is burned in the cracking furnace
inside the boundary (SRC-2 names this use), so its CO2 is a foreground emission.
Rejected: methyl acetate carbonylation (Tennessee Eastman / BP route; the other industrial
route, issue #131 asks not to blend their data); the acetaldehyde oxidation route (obsolete).
Not compared quantitatively in this run: no route-evidence file (`process/reaction-evidence.yaml`)
yet; the route is fixed by the issue.

## D-002 Capacity and product (2026-10-28)
Decision: 50 kt/a acetic anhydride at 8000 h/a (6250 kg/h), 99.5 wt% anhydride with 0.5 wt%
acetic acid. ASSUMED: a mid-size single-train plant, chosen, not a client or published plant
figure; the product purity is a margin above a common commercial minimum, to be fixed against a
customer specification (I-01).

## D-003 Acetic acid as a boundary feed (2026-10-28)
Decision: fresh glacial acid at 303 K / 300 kPa(a), taken as pure. It is usually made by
methanol carbonylation; the library has methanol-1 (methanol) but no acetic acid process, so the
LCI gives a gap with that description. ASSUMED purity (water, formic and propionic acid traces
not modelled).

## D-004 Units and recycles (2026-10-28)
Decision: two recycles: recovered glacial acid (S21) to the cracker feed and the acid column
distillate (S25) to the absorbers. Fresh acid is split (SP101) between the cracker and the
absorbers: the absorbers take the acid consumed by ketene absorption plus the acid leaving with
the product. Vent to the furnace burners; no flare in the normal balance.

## D-005 Cracking model (2026-10-28)
Decision: conversion reactor R101 with the SRC-1 example values: acetic acid conversion 0.84
per pass, 0.92 kmol ketene per kmol acid converted, at 700 C and 36 kPa(a) at the coil outlet.
The remaining 8 % of the converted acid is split equally (ASSUMED) between acid decomposition
(CH3COOH -> CH4 + CO2) and ketene decomposition (2 CH2CO -> C2H4 + 2 CO); SRC-1 names these
products without amounts. The ketene yield is taken as the net yield after the condensers
(SRC-1 measures ketene and condensate after them), so the back-reaction of ketene with water in
the condensers is inside the 92 %; the model's dilute acid (39.5 wt% acid) is close to SRC-1's
38 wt%. TEP 0.2 wt% of the cracker feed (SRC-2 range 0.1-0.5 wt%); NH3 2 mol per mol P
(ASSUMED: enough for diammonium phosphate). TEP and NH3 are carried as inert components to the
dilute acid and the wastewater: in reality TEP decomposes to phosphoric acid (and ethylene) and
forms ammonium phosphates; the lumping keeps the element balance and is a simplification. Coke
and allene are not modelled (coke burnt off in decoking, LCI cutoff).
Rejected: a kinetic model from SRC-3 (abstract only, constants not read) and any invented rate
law. Sourced conversion model at the concept stage, not kinetics.

## D-006 Independent balance and condensation (2026-10-28)
Decision: `scripts/ac2o_balance.py` (run with `cheme run`) solves the balance from the product
backwards and gives every value cheme cannot calculate: feed flows, separator, column and
acid-recovery outlets, recycle streams, temperatures, pressures and duties, entered as ASSUMED
with the script as source. Enthalpies on formation basis: ideal gas (materials.yaml data) for
vapours, liquid formation enthalpies (CRC via `chemicals`) plus `thermo` liquid heat capacities
for liquids; acetic acid vaporisation in E-101 at the latent heat to the associated vapour
(about 24 kJ/mol), the dimer dissociation (to the ideal monomer gas) falling to the furnace. The
condenser train (E-102) cools the cracked gas to -5 C at 27 kPa(a) (SRC-1); the ketene gas is
taken dry (ASSUMED). The brine share is the sensible cooling below 35 C plus 20 % of the
condensation heat: an estimate from the water and acid partial pressures at 35 C and 30 kPa(a)
(about 18 % of the gas is still condensable vapour there). cheme recalculates the reactors,
mixers and pass-through steps from the same specifications and agrees with the script
(e.g. flue gas CO2 0.105929 mole fraction in both).

## D-007 Absorption (2026-10-28)
Decision: T-301 as a conversion reactor: 99 % of the ketene is absorbed (1 % leaves with the
vent, within SRC-2's 0.1-10 wt% of the vent), 99 % of the absorbed ketene forms anhydride and 1 %
heavy ends, lumped as dehydroacetic acid (4 CH2CO -> C8H8O4): all ASSUMED. Crude 88 wt%
anhydride (SRC-2: >= 85 wt% preferred), 45 C and 25-27 kPa(a) (SRC-2: 35-55 C). Acid and
anhydride vapour in the vent is neglected (ASSUMED; SRC-2 reports 10-60 wt% in an unscrubbed
vent, so a scrubber or the liquid-ring seal fluid must return it; I-03). Circulation pumps:
100 kg liquid per kg ketene (SRC-2), 300 kPa rise, efficiency 0.65. Vent liquid-ring pump
25 -> 120 kPa(a), isothermal efficiency 0.35 (ASSUMED). The heat of absorption follows from
formation enthalpies (about -92 kJ/mol on the liquid basis); SRC-2 states -63 kJ/mol: a
conflict left open (I-04); the cooling-water duty is the larger, conservative value.

## D-008 Distillation (2026-10-28)
Decision: C-201 takes acetic acid overhead (98 wt%, recycled to the absorbers) at reflux ratio
3; C-202 takes the product overhead at reflux ratio 1 and leaves a residue of 50 wt% anhydride
and 50 wt% heavy ends. Both atmospheric, reboilers on MP steam. Duties from (R+1)·D·latent heat
and the enthalpy balance of each column, product cooled to 40 C in the condenser duty. All
ASSUMED; no stage design (relative volatility of acid/anhydride and anhydride stability under
vacuum to be checked at basic engineering).

## D-009 Dilute acid recovery (2026-10-28)
Decision: one lumped step C-401 for solvent extraction plus azeotropic dehydration: 99 % of the
dilute acid's acid recovered at 99.8 wt% and recycled, the rest to the wastewater with the
catalyst residues. LP steam 3.0 MJ per kg water in the dilute acid (ASSUMED: of the order of
water's latent heat plus entrainer evaporation; extraction first lowers it). Solvent make-up is
a cutoff of about 1 kg/h (ASSUMED). This is the largest unsourced energy number of the plant
(I-02).

## D-010 Furnace firebox (2026-10-28)
Decision: firebox H101 burns natural gas (taken as methane) and the vent gas completely with
15 % excess air; stack 443 K, radiation loss 2 % of the fired LHV (ASSUMED). The natural gas
follows from the coil duty: about 30 % of the fired heat comes from the vent gas; LHV
efficiency 0.915 results (high for a fired heater; a hotter stack raises the gas demand, I-05).
NOx, CO and unburnt hydrocarbons are not estimated (I-05).

## D-011 Utilities (2026-10-28)
Decision: cooling water 25/35 C, brine -10 C (SRC-1), LP steam 450 kPa(a), MP steam
1500 kPa(a), electric drives; ASSUMED levels. Small pumps (feed, reflux, distillate, transfer;
about 25 kW together) are not in the flowsheet's power feed: an LCI cutoff.

## D-012 Core findings met in this run (2026-10-28)
- `cheme validate` (0.8.0) `_reactor_rules` rebinds the name `declared` (the reaction table) to
  a list inside the selectivity check, so every reactor step after the first step with a
  `selectivity:` loses its reactions ("the key KET is a reactant of none of its reactions").
  Worked around: T301 gives per-reaction conversions (0.9801 and 0.0099 of the inlet ketene),
  which give the same extents as the intended selectivity. To report to core.
- `cheme process propagate` writes zero mole fractions for every template component of a
  reactor or mixer outlet, so the outlet template must hold all inlet components (flue_gas holds
  the unburnt fuel components at 0).
- The block balance of CRK reports extents fitted over all seven reactions of its steps (a
  non-unique fit, e.g. DECARB 0); the step extents are the meaningful ones.
- No property package covers acetic acid, ketene, anhydride or water, so
  `cheme process energy` finds no balance evaluable and `props --fill`/`simulate` cannot run
  for the whole plant (D-015: `simulate --check` now runs for 3 of 16 steps, nothing filled);
  energy closure is in the script only (gated step).
- `cheme assess lca --write` writes a total of the characterised foreground only (the direct
  CO2) beside 11 gaps; process.yaml keeps `lca.source: none` so the catalog does not publish it
  as a footprint (as hda-1, D-011 there).

## D-013 Lists (2026-10-28)
Decision: equipment list of the PFD items (11) and one line per physical PFD stream (23).
Vacuum equipment full vacuum / 3.5 barg; design temperature + 25 K; SS316L for acid, ketene
and anhydride service; nickel-free alloy for the cracking coil (SRC-1). Line DN from velocity
(vacuum gas 20 m/s, cracked gas 30 m/s, liquids 1.5 m/s). All ASSUMED.

## D-014 Preliminary LCI: gate-to-gate foreground, every background a gap (2026-10-28)
Decision: `lca/lca.yaml` with functional unit 1 kg acetic anhydride (product AC2O), design
case; every foreground exchange from the flowsheet. No background linked: every feed, utility
and waste treatment is `missing:` with the activity it should connect to (11 gaps); no per-process
mapping overrides (`lca/mappings.yaml` lists the candidates). Single product, no allocation
(the residue and wastewater are wastes). Direct CO2 of the firebox is a foreground emission,
origin fossil (ASSUMED: acetic acid from natural-gas methanol; bio-based acid would make the
vent carbon biogenic). Furnace pollutants and fugitive emissions are declared exclusions, not
zeros. No construction inventory.
Library LCI build (`uv run scripts/build_lci.py --library . --out build/lci-check --strict`,
2026-10-28): no error for this process, 10 gaps reported (feed:AA, TEP, NH3, NG, LPS, MPS,
product:RESIDUE, BRINE, emission:C2H4, KET); its only warning is the scratch environment's
missing core extra (cut-off check), shared by every process. Two things were changed for it:
steam has no `inventory_key` in process.yaml (the slug `steam` is per kg, the inventory per kWh:
a unit error otherwise), and the zero-amount CO, C2H4 and ketene emissions are elementary, not
`free` (a free emission must be curated in the shared `pass_through`). product:CW and product:WW
are linked by the shared vocabulary through their registry slugs (cooling-water, wastewater) in
the Atlas build, although `lca/lca.yaml` keeps them `missing:`.

## D-015 Check against open data, and the DWSIM model (2026-12-16)

**Decided.** (1) `scripts/check_open_data.py` (run with `cheme run`; it fills and writes nothing)
recomputes the entry's enthalpy bookkeeping, minimum reflux, stream states and two neglected vapour
terms from `process/flowsheet.yaml`, `process/materials.yaml` and open `thermo`/`chemicals` data;
every figure below names its basis. (2) `process/simulation.yaml` is a DWSIM 9.0.5 model
(Peng-Robinson) of **3 of 16 steps (M103, H101, C201) and 5.63 of 15.52 MW (36 %)** of the
energy-stream duties (Q2 + Q8 + Q9 of Q1-Q13, heat and power together). It is the plant's
**primary** simulation slot, not ADR 0110's labelled cross-check: `cheme process crosscheck` does
not exist in the pinned core, `--fill` must never be run against it, no run record
(`process/simulation-run.json`) exists, and no ADR 0110 compliance is claimed. The model fills no
value: `process/flowsheet.yaml` is unchanged except its fingerprints. Where a check and the design
disagree both numbers are recorded below (ADR 0113) and the design is left alone. Not run in CI:
the script needs the `props` extra (issue #1878); the line is in README.md.

**What did not survive.**

- **C-201 acid column: the reflux ratio 3 (D-008) is below the minimum reflux on every basis.**
  Underwood, keys acetic acid / anhydride, distillate S25, bottoms S18, feed S16 (318 K, subcooled,
  q 1.4); columns at 101.3 kPa top and 110 kPa bottom (ASSUMED); ideal solution (ASSUMED). Relative
  volatility 2.04-2.12 on the Peng-Robinson vapour pressures of materials.yaml's critical data (the
  package's own) and 1.82-1.90 on thermo's fitted correlations (Wagner). Rmin = 3.5-3.9 (package,
  actual q) and 4.8-5.2 (package, q = 1); 4.6-5.1 (correlated, actual q) and 6.0-6.5 (correlated,
  q = 1), at the top, bottoms and feed alpha and their geometric mean ("end to end"): the design
  reflux is 15 % (least severe: package, top alpha, actual q) to 54 % (correlated, bottoms alpha,
  q = 1) below minimum, in all 16 combinations. Fenske minimum stages 12-15. The published
  condenser Q9 = 398 kW holds (R + 1) D lambda = 360 kW (D 13.4 kmol/h, lambda 24.1 kJ/mol at
  391 K, thermo) plus the distillate cooling; at 1.2 x Rmin (correlated, end to end) the
  condensing duty is 612 kW (actual q, R 5.8) to 762 kW (q = 1, R 7.5), 1.7-2.1 times the
  design's, so the reboiler Q8 = 686 kW would be about 940-1090 kW. DWSIM (PR, 30, 60 and 100 stages
  give the same) at the design's R = 3 and bottoms flow reaches 40.9 mol % anhydride in the
  distillate (design 1.2) and 11.7 mol % acid in the bottoms (design 0.84); it needs R about 8.3
  for the design's split (reboiler about 1.75 MW, condenser about 1.38 MW, 60 stages; scratch
  runs at R 5, 6, 7, 8, 8.5, 9, not committed). Cause: a reflux chosen as a round number, not
  computed. Consequence: the acid column's MP steam (Q8) and cooling (Q9) are low by a factor of
  1.4 to 2.5, and the acid recycle S25 at 98 wt % is not reached at R = 3.
- **Ketene's heat of formation sets two duties, and the entry's value is one of six.**
  materials.yaml uses -48.57 kJ/mol (chemicals, ATcT). chemicals also gives -47.5 (CRC), -47.7
  (Yaws), -46.8 (Joback), -44.6 (TRC) and -76.91 (WEBBOOK); DWSIM's ChemSep data have -61.1
  (reported by cheme's `cheme.process-sim-formation-data` for H101). Five agree to within 4
  kJ/mol. The coil duty Q2 = 4543.8 kW and the absorber duty Q5 = 1485.7 kW move together with it:
  WEBBOOK -76.91 gives Q2 4031 kW (-11 %) and Q5 1004 kW (-32 %); ChemSep -61.1 gives about
  -227 kW (-5 %) and -213 kW (-14 %); the five consistent values stay within +1.6 % and +4.5 %.
  Open item I-04 is explained, not settled: US 8,653,303's -63 kJ/mol (SRC-2) is reproduced to
  0.4 kJ/mol (-63.39, gas-phase accounting) by the WEBBOOK ketene value and by no other, so the
  patent's figure sits on the outlier; the entry keeps -91.7 (all gas) / -92.25 kJ/mol (ketene gas,
  liquid acid and anhydride). The phase basis is harmless for the absorber: the acid's latent heat
  to the ideal monomer gas (51.4 kJ/mol) and the anhydride's (51.9) cancel.
- **Smaller defects, none changed.** (a) S9 (cracked gas after the ammonia, 960 K) and Q3 + Q4
  (2688.8 kW) disagree: Q3 + Q4 reproduce to -1.3 kW if the gas enters at S7's 973 K, but from
  S9's 960 K the condenser train would carry 2652.8 kW (+36.0 kW, 1.3 %); the ammonia (0.1 kmol/h
  at 298 K) cannot cool the gas by 13 K. (b) The electric duties Q6 (P-301, 32.0 kW) and Q7 (K-301,
  33.3 kW) enter no stream enthalpy and no cooling duty: the whole-plant balance (formation basis,
  feeds + steam + power - products - cooling - 2 % radiation) is open by +65.8 kW, which is
  Q6 + Q7 = 65.3 kW and about 0.5 kW of the ammonia's formation term. The pump work heats the
  circulating crude (Q5 should be about 32 kW higher) and the liquid-ring pump's work leaves in
  its seal liquid, which has no cooler. (c) S20 (residue, 450 K, 120 kPa(a)) is a vapour on an
  ideal-solution estimate: bubble point 434.8 K at 120 kPa (correlated; 434.4 package), bubble
  pressure 177 kPa at 450 K; the duty effect is below 1 kW. (d) The absorber vent S15 neglects the
  acid and anhydride vapour (D-007, I-03): Raoult over the crude at 318 K and 25 kPa gives 0.51
  kmol/h acid + 0.90 kmol/h anhydride = 122 kg/h on the vent's 303 kg/h (29 % of the wet vent, inside
  SRC-2's 10-60 wt %), 1.5 % of the product anhydride; DWSIM (PR, V301 alone, scratch) gives 66
  kg/h of condensables more. (e) The ketene gas S11 is taken dry (D-006); over the dilute acid at
  268 K and 27 kPa it carries 0.95 kmol/h water (p(H2O) 0.35 kPa), 1.5 % of the ketene.

**What survived.** The coil duty Q2 reproduces to 0.0 kW from the actual phases (real acid vapour
in, ideal gas out; reaction at 298 K 2511 kW + product gas 298 to 973 K 1625 kW - feed ideal gas
367 to 298 K 107 kW + dissociation of the acid vapour's dimers 514 kW = 22.9 kJ/mol). There is no
double counting: applying the liquid-basis reaction enthalpy (193.2 kJ/mol CRACK, against the gas-phase
141.8) on top of the vaporiser E-101 would give 5512 kW (+968 kW, +21 %), which is not what is
published. E-101 (731.0 kW), T-301 (-0.3 kW), C-201 (+1.2 kW), C-202 (-1.2 kW) and C-401
(-0.2 kW) reboiler minus condenser against their own streams' enthalpy change, the firebox (+0.4
kW against S33 - S32 - 2 % loss, LHV efficiency 0.915 on 4967 kW fired) and E-102 (from 973 K) all
close. These use the same data as the balance script: they test its arithmetic and its
stream/duty bookkeeping, not its data. C-202's reflux 1 is more than 30 times its minimum (Rmin 0.01-0.03,
alpha anhydride/heavy ends 38-71 on estimated heavy-end vapour pressures; the heavy ends DHA have no
measured vapour pressure here), so a duty about 2 times what it needs; no defect. Reachability: the
ideal acid/anhydride alpha stays 1.8-2.1 over the whole range, so the C-201 split is reachable at a
reflux above Rmin and about 15 stages (no azeotrope data read, ASSUMED ideal). C-401 as plain
distillation of the dilute acid would need Fenske Nmin 18.6 at the ideal alpha 1.83 (and more with
the real near-pure-acid pinch), which is why the entry assumes extraction plus azeotropic
dehydration (a lumped step, no model here); its 3.0 MJ/kg of water is 1.33 times the latent heat of
the wastewater's water, information only. The vaporiser outlet S6 (367.0 K at 45 kPa) is 0.6 K above
the dew point of the acid (correlated; 3.4 K on the package basis).

**What DWSIM carries, and the quoted reason for each exclusion** (each step tried on its own, cheme
1.17.0, DWSIM 9.0.5.0). Simulated: M103, H101 (conversion reactor, outlet 443 K: 4640.9 kW against
Q2 4543.8 kW; the difference is the design's 2 % radiation loss, 99.3 kW, less 2.4 kW from ChemSep's
ketene), C201 (rigorous, 60 stages ASSUMED, design reflux and bottoms flow). Left out:
M101, E101, M102, V102 (and R101, E102, C401): triethyl phosphate, "compound TEP (CAS 78-40-0) is not
in the DWSIM database; give its DWSIM name under components: ... or let it be registered from its
constants (simulator_compound: user-defined ...)"; with the opt-in, "compound TEP (CAS 78-40-0) is
user-defined but lacks ideal gas cp (neither process/materials.yaml nor chemicals/thermo gives it)".
R101: "DWSIM takes a conversion per reaction; this step gives a selectivity". E102: "E102 (cooler)
has more than one energy energy stream (Q3, Q4) -- keep one energy stream per duty". T301: "T301
(conversion_reactor) has more than one energy energy stream (Q5, Q6) -- keep one energy stream per
duty". C401: "C401 (class SeparatingByThermalProcess) maps to no unit operation -- give specs.C401.unit"
(a component_separator would only repeat the 99 % recovery). K301: runs, adiabatic (640.8 K, 39.6
kW) against the design's near-isothermal liquid-ring pump (333 K, 33.3 kW): no check. SP101: runs,
reproduces its split: no check. M301: runs (289.2 K against the 300 K estimate on the design's
inputs) but would only pass C201's infeasible distillate on. V301: runs alone, but with C201
simulated "C201: Solver reached the maximum number of iterations without converging." C202: runs,
but its feed S18 (413 K, 110 kPa(a)) is within 1.5 K of its bubble point and DWSIM treats it as
vapour (reboiler 787 kW; with the feed at 405 K in a scratch copy 1598 kW), a feed-phase artefact.
The stated aim of cross-checking the ketene route's furnace and quench is limited by this: the
cracking coil, the condenser train and the dilute-acid recovery are exactly the steps TEP and the
two-energy-stream rule exclude, so the furnace duty and the quench rest on scripts/check_open_data.py
(same data as the balance script), not on a second simulator. DHA (520-45-6, the lumped heavy
ends) is not in the DWSIM database either; it is registered as a user-defined compound from
ESTIMATED constants (process/materials.yaml `critical`, `simulator_compound`): Tc, Pc by Joback
(chemicals), omega 0.396 by Edmister from Tb, Tc, Pc; heat capacity (Joback), vapour pressure
(Antoine fit) and Vc, Zc from thermo estimates. It enters only the feed of C201 (0.2 mol %).

**ADR 0113: differences between the hand balance and DWSIM (Peng-Robinson, nothing written to the
flowsheet).**

| quantity | hand balance | DWSIM / check | difference | class | critical |
|---|---|---|---|---|---|
| Q8 C-201 reboiler | 685.7 kW | 871.7 kW at the design reflux 3 (split not met); about 1750 kW at R 8.3 (split met) | +27 %; +155 % | design error, not property data: reflux below the minimum (Underwood Rmin 3.5-6.5, 16 combinations); property data adds a smaller part (PR latent heat of the 98 wt % acid 4 x D x lambda) | yes (MP steam, LCI) |
| Q9 C-201 condenser | 398.1 kW | 502.9 kW at R 3; about 1380 kW at R 8.3 | +26 %; +247 % | same | yes |
| S25 distillate acid | x(AC2O) 0.0119 | 0.409 at R 3 (30, 60 and 100 stages) | | same | yes |
| S18 bottoms acid | x(ACOH) 0.0084 | 0.117 at R 3 | | same | yes |
| Q2 furnace | 4543.8 kW | 4640.9 kW (H101, no radiation loss) | +2.1 % | assumption (the design's 2 % radiation loss, 99.3 kW) and ketene formation data (ChemSep -61.1 against -48.57: -2.2 kW) | no |
| S33, S32 pressure | 101.3 kPa(a) | 103 kPa(a) | | the design's burner pressure is below the 103 kPa air supply (S31) | no |
| S13 temperature | 300 K ASSUMED | 289.2 K (M301 alone, scratch) | -11 K | the estimate was off | no |
| Q5 absorber | 1485.7 kW | 1004-1553 kW by ketene source | -32 % to +4.5 % | property data (ketene heat of formation, six sources) | yes (cooling water, absorber design) |

Open: not settled with data. The plant is not final while the C-201 reflux stays at 3; sizing C-201's
reboiler and condenser against the higher values (1.2 x Rmin at least) is the rule of ADR 0113; the
flowsheet keeps the script's values.

**Known weak spots (ADR 0113).** Peng-Robinson has no vapour association: acetic acid vapour pressure
114.0 kPa at 391.05 K against 101.3 (correlated), alpha +11 %; PR latent heat of the anhydride about
46.6 kJ/mol against 40.2 (thermo) in C-202; the mixtures are ideal solutions in the check (no open
activity coefficient for acid/anhydride read); DHA constants are estimates; the stage count of C201
is assumed (the result does not depend on it at R 3); the check's columns use 101.3/110 kPa
(ASSUMED). The kij of the acid/anhydride pair in DWSIM's Peng-Robinson set were not checked (core#566 concerns NRTL pair estimation; PR kij for user compounds are 0), so DWSIM's C201 is not independent evidence for that split: the reflux finding rests on the Underwood check with open vapour pressures. Status stays unreviewed.

## Open inputs and issues
- I-01 Product specification (purity, colour, permanganate time) and capacity: owner input.
- I-02 Dilute acid recovery: extraction solvent, entrainer, stages and steam demand (D-009) are
  unsourced; the 3.0 MJ/kg water is the largest assumed energy number.
- I-03 Absorber vent acid/anhydride vapour and the vent scrubbing (D-007).
- I-04 Heat of absorption: formation-enthalpy value (-92 kJ/mol) against SRC-2's -63 kJ/mol; D-015: -63 is
  reproduced only by the outlier ketene value of chemicals' WEBBOOK source (-76.91 kJ/mol); ketene's heat of
  formation (six sources, -77 to -45 kJ/mol; DWSIM -61.1) is the open input.
- I-05 Furnace efficiency, stack temperature and combustion emission factors (NOx, CO) from a
  cited guidebook (D-010).
- I-06 Fugitive emissions need P&ID component counts.
- I-07 Cracking by-product split, coke yield and the yield/pressure trade-off (SRC-1, SRC-3)
  need a reaction-evidence file (`process/reaction-evidence.yaml`) before a predictive model.
- Registry entries missing in `chemicals/chemicals.yaml` (consolidated PR): acetic-acid,
  acetic-anhydride, ammonia, triethyl-phosphate, carbon-monoxide, ethylene, ketene; and in
  `lci/mappings.yaml`: acetic acid, triethyl phosphate, refrigeration at -10 C (brine),
  hazardous liquid organic waste incineration. A benchmark entry for the family `oxygenates`
  (`benchmarks/`) is not written (outside this folder).
- I-08 C-201 acid column: reflux 3 is below the Underwood minimum (3.5-6.5); stage design, reflux and the
  C-201 duties (Q8, Q9) open (D-015).
- I-09 Stream states: S9 960 K against the duty counted from 973 K (36 kW), S20 450 K at 120 kPa(a) is a vapour,
  P-301 and K-301 shaft power not in any stream enthalpy (66 kW) (D-015).
- I-10 DWSIM scope: triethyl phosphate has no DWSIM data or ideal-gas heat capacity; the cracking section,
  condenser train, absorber reactor and acid recovery have no DWSIM model (D-015).
