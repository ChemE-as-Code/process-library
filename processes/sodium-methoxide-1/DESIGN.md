# Design decisions

Sodium methoxide (sodium methylate) as a 30 wt% solution in methanol, library issue
ChemE-as-Code/process-library#1737. Concept stage: route and boundary, design basis, a PFD whose
methanol/water part is solved by DWSIM and whose salt-bearing reaction column is a specified
split in a balance script, closed mass and element balances, preliminary gate-to-gate LCI. One
entry per decision: what was decided, why, what was rejected, what it assumes. The numbers live
in the YAML files (`process/*.yaml`, `lca/lca.yaml`), the simulation run
(`process/simulation-run.json`) and `scripts/balance.py`; this file keeps the reasons. Run of
2026-12-16 (cheme-as-code 1.17.0, DWSIM 9.0.5).

**Open sources only.** Everything here comes from patents read on Google Patents, the open
`chemicals`/`thermo` packages and the library's own registry. The local copies of Ullmann's
Encyclopedia were searched for the route (SRC-5): the only mentions are one line on transporting
the 25 % solution and the use of the product as a base; nothing from them is used. Facts are
restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | BASF AG, US 6,759,560 B2 (2004), method for producing alkali methylates, https://patents.google.com/patent/US6759560B2/en | Google Patents prints no column or line numbers, so by section: plates 5 and 15 to 30: summary of the invention and claim 1; pressure 0.5 to 40 bar and 3 to 10 bar: the paragraph on operating pressure and claim 12; methanol 10 to 70 % at the bottom: the paragraph on reduced column dimensions and claim 8; methanol 10 to 50 times the water: the paragraph on the methanol amount and claim 6; Examples 1 and 3 | full text (Google Patents) | reaction column without reflux, methanol vapour from the bottom, 30 % product; Example 1: 50 % caustic soda at 75 C, methanol with about 20 ppm water, bottoms 30 wt% sodium methoxide with about 410 ppm NaOH and 60 ppm water, overhead 3.93 wt% water at 75 C, rectifier of 29 theoretical plates at reflux 1.3 with the recycled methanol at about 30 ppm water and the water with about 1 wt% methanol; Example 3: bottom at 71 C; at least 5 plates (preferably 15 to 30), pressure 0.5 to 40 bar (preferably 1 to 15); methanol 10 to 70 % fed at the bottom (D-004 to D-006) |
| SRC-2 | E. I. du Pont de Nemours, US 2,877,274 A (1959), production of sodium methoxide, https://patents.google.com/patent/US2877274A/en | description, Example I (Google Patents prints no column or line numbers; the ranges of plates and distillate water are read from the description and Example I as the page gives them, locator not narrower) | full text (Google Patents) | the same reaction in one column at atmospheric pressure: 50 % caustic soda and gaseous methanol, at least 10 theoretical plates, distillate 5 to 10 wt% water in methanol, 20 to 30 % product, top about 76 C and bottom about 87 C; about 20 lb of methanol per lb of water introduced (D-001, D-005) |
| SRC-3 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), Python API | ChemSep NRTL parameters of methanol/water, vapour pressures, heats of vaporization, liquid heat capacities | used | scripts/balance.py (D-008, D-009) |
| SRC-4 | the library's registry (chemicals/chemicals.yaml) | sodium-methoxide (CID 10942334), sodium-hydroxide (CID 14798) | used | identities, molar masses |
| SRC-5 | Ullmann's Encyclopedia of Industrial Chemistry, local copies (Alcohols, Aliphatic, DOI 10.1002/14356007.a01_279; Methanol, DOI 10.1002/14356007.a16_465) | passing mentions only | searched, **not used** | no value is taken from it |

## D-001 Route and boundary (2026-12-16)
Decision: sodium methoxide from caustic soda (50 wt%) and methanol in a reaction column, with the
reaction water stripped overhead by methanol vapour and removed from the methanol in a
rectifier; the product is the 30 wt% solution in methanol that the issue's four consumers
(biodiesel-1, dmf-1, formic-acid-1, thiamine-1) take. Boundary: caustic soda and methanol at the
battery limit in, product solution to storage and waste water out, utilities (LP steam, cooling
water, power) as terminals.
Reason: this is the route of the two patents read (SRC-1, SRC-2) and a continuous one that needs no
metallic sodium. The methanol/water separation that dries the product is where a simulator earns
its keep (D-009).
Rejected: sodium metal in methanol (a solid feed and hydrogen as co-product; no open process
data were read, and DWSIM refuses solids); the azeotropic dehydration of an earlier prior art with
an auxiliary liquid or pervaporation (named in SRC-1 as inferior, no data); a batch process.
Assumes: the product is sold as the 30 wt% solution, not as the powder (spray drying and the
solid are not covered).

## D-002 Capacity and product (2026-12-16)
Decision: 50 kt/a of solution in 8000 h/a, 6250 kg/h, 30.0 wt% sodium methoxide, 410 ppm NaOH and
60 ppm water (the example's values), at 313 K and 120 kPa(a) (stream S9). ASSUMED capacity.
Reason: no open capacity was read; the size is of the order of a single-train plant beside a
chlor-alkali and a methanol site and large enough for the consumers of the issue. The composition
is the product of SRC-1's Example 1 and the usual commercial strength.
Rejected: a 25 wt% product (SRC-2's 22.5 %); a world-scale figure (no source).

## D-003 Feeds and their producers (2026-12-16)
- Caustic soda 50 wt% NaOH in water, 348 K (75 C as in SRC-1, kept hot because the solution freezes
  below about 285 K), 250 kPa(a) at the battery limit (S1): chlor-alkali-1 makes it; membrane grade
  (chloride-free) ASSUMED.
- Methanol grade AA, 298 K, 101.3 kPa(a), 20 ppm water by weight (the example's value) (S2):
  methanol-1.
Assumes: no other impurities; carbonate in the caustic soda and the water of a real Grade AA
(up to about 0.1 wt%) would add water to the recycle and are not modelled (I-05).

## D-004 Reaction and stoichiometry (2026-12-16)
Decision: NaOH + CH3OH -> CH3ONa + H2O, one conversion of 99.82 % of the caustic soda
(process/reactions.yaml); the 0.18 % that remains is the 410 ppm NaOH of the product. Per 6250
kg/h of product: 34.72 kmol/h of methoxide formed, 1390.7 kg/h of NaOH fed (2781.5 kg/h of the 50
wt% solution), 625.2 kg/h of water formed, 1112.4 kg/h of methanol consumed. The fresh methanol
(5504.6 kg/h) is the methanol of the product (4372.1), the methanol consumed and the methanol of
the waste water (20.4). The plant's mass and its Na, C, H and O close (`cheme process
streams`: block imbalance 0.5 kg/h of 57 578).
Reason: stoichiometry fixes every flow once the product is fixed. No heat of reaction is given
(I-01).

## D-005 Reaction column R-101 and the rectifier C-201 as specified splits (2026-12-16)
Decision: the reaction column is one step with two outlets whose composition is specified, not
predicted: the bottoms (S8) are the product; the overhead (S7) is methanol with 3.93 wt% water
(the example's value), 51 328 kg/h, so that the recycle is 7.9 kg of methanol per kg of product.
The rectifier's specifications are the sourced ones: 30 ppm water by weight in its distillate,
1 wt% methanol in its bottoms (which fixes the waste water at 2036.1 kg/h and the distillate at
49 292 kg/h), reflux ratio 1.3.
Reason: the patent gives one laboratory example; SRC-2 gives 5 to 10 wt% water in a one-column
overhead, SRC-1 a methanol feed of 35 to 40 times the mass of the water that comes in with the caustic soda
(10 to 50 as the general range); here 54.8 t/h against 1.39 t/h, 39, is inside the preferred band. The circulation is a design choice, not a physical result: more methanol gives a drier
bottoms and a larger recycle (I-02).
Assumes: the example holds at 50 kt/a. 1 wt% methanol in the waste water is the laboratory figure; a
plant would strip it further for the treatment plant (I-04).

## D-006 Pressures, temperatures and vaporisation (2026-12-16)
- Both columns at atmospheric pressure at the top (101.325 kPa(a)), as the sourced examples; the
  reaction column's bottom 125 kPa(a) (about 25 stages at 1 kPa each), the rectifier's bottom 120
  kPa(a). ASSUMED. SRC-1 prefers 3 to 10 bar for the reaction column because it lowers the heat input; not modelled (I-02).
- The methanol feed (fresh and recycled) is pumped to 145 kPa(a) (P-101) and vaporised completely
  in E-101 to 345.1 K at 130 kPa(a) (1 K above saturation), and enters the column bottom as vapour.
  SRC-1 feeds 10 to 70 % of the methanol at the bottom and the rest as liquid under the caustic feed;
  the energy balance of R-101 in scripts/balance.py asks for 97.8 % vapour, within the
  uncertainty of the heats left out (D-008), so everything is vaporised: ASSUMED.
- The overhead S7 enters C-201 at its dew point, 340.12 K (predicted by scripts/balance.py with
  ChemSep NRTL). The patent's 75 C (348.15 K) with 3.93 wt% water is inconsistent at 101.325 kPa(a) (the dew
  point of that composition there is 340.12 K), so the plant does not take it (a predicted value
  against an assumed one: the assumption was wrong). The cause is open: the patent's 75 C and 3.93
  wt% are self-consistent at about 138 kPa(a), inside SRC-1's stated 0.5 to 40 bar range, so the
  wrong number may be this entry's atmospheric top pressure (taken from SRC-2, whose column
  is atmospheric; the composition and temperature come from SRC-1) rather than the patent's
  temperature. The pressure comes from SRC-2, the composition from SRC-1 (I-09).
- The distillate leaves C-201 at its bubble point and is subcooled to 332.7 K in E-201 (5 K, ASSUMED),
  so that the feed pump takes a liquid.
- The product leaves the column at 344.15 K (SRC-1 Example 3: bottom 71 C) and is cooled to 313.15 K in E-102.

## D-007 Why R-101 and E-102 are not simulated (2026-12-16)
Decision: `exclude: [R101, E102]` in process/simulation.yaml; their streams S7, S8 and S9 enter
the simulation as design values from scripts/balance.py, and the steps stay on `cheme process
propagate` (the conversion of D-004) and the balance script.
Reason: R-101 holds caustic soda and sodium methoxide with water and methanol: an electrolyte
(a compound of an alkali metal together with water), which the DWSIM route of this toolchain
refuses (`cheme.process-sim-electrolyte`), as it refuses solids (the methoxide is a solid in
the dry state) and the reactive distillation of a salt. No component was removed, no
concentration changed and no recovery altered to get around it: the simulated streams
(S3 to S6, S10, S11) are methanol and water with 30 to 40 ppm of each other, with no sodium in
them, so the electrolyte check does not apply to them, and the salts stay in the excluded steps.
The loop is therefore open in DWSIM: S6 ends at R-101 and S7 is given; the overhead's flow
and water content are the design values of D-005, not results of the simulation.
Assumes: the recorded split of R-101 is attainable; nothing here predicts that 30 wt% product with
60 ppm water is reached (the example reports it) (I-06).

## D-008 Utilities, energy and what the energy balance leaves out (2026-12-16)
- LP steam 450 kPa(a) (420.8 K) for E-101 and the reboiler of C-201, cooling water 298 to 308 K
  for the condenser, the subcooler and the product cooler, electric power for P-101. ASSUMED levels.
- scripts/balance.py closes an energy balance around R-101 with E-101: the enthalpy of every liquid
  is its components' sensible heat from thermo (the NRTL excess enthalpy of methanol/water is
  counted only in C-201). **Left out, taken as zero (ASSUMED):** the heat of reaction of caustic
  soda with methanol, the heat of solution and of mixing of the caustic soda and of the methoxide
  solution (ASSUMED order of magnitude only: the dissolution of solid NaOH is taken as about 45 kJ/mol,
  about 0.4 MW here, with no source read); no open value was read. E-101's duty is therefore
  uncertain by an amount not bounded here (I-01).
- Total heat, on the tabulated methanol data (the script's duties, the published inventory): 35.5 MW of steam
  (5.68 kWh per kg of product) and 35.0 MW of cooling water (5.60 kWh/kg); DWSIM's duties, kept for
  sizing, are 38.4 MW and 37.1 MW (6.15 and 5.96 kWh/kg); no heat integration: the condenser of C-201 (65 C) cannot heat anything at the
  same pressure; pressure staging (SRC-1) is not modelled (I-02).

## D-009 Simulation: DWSIM, NRTL, and the difference from the balance script (2026-12-16)
Decision: DWSIM 9.0.5 is the primary simulator of the methanol loop and the rectifier (P-101,
E-101, C-201, E-201) with the NRTL package; the reaction column and the product cooler are
excluded (D-007). Reproducible without a licence (ADR 0113). C-201 is DWSIM's rigorous column,
30 stages numbered with the total condenser and the reboiler, feed on stage 23, reflux ratio 1.3,
bottoms flow 2036.11 kg/h.
Method selection (`method_selection.facts` in simulation.yaml): polar mixture (methanol and
water), no electrolyte in the simulated streams, no pseudocomponents, binary interaction
parameters available (ChemSep, also DWSIM's database), pressure 1.45 bar(a) at most, no liquid-liquid
split (fully miscible), no vapour association expected. The Carlson tree gives an activity-coefficient
model for the liquid with an ideal-gas vapour: NRTL, UNIQUAC or Wilson; DWSIM runs NRTL and UNIQUAC
as recommended, so no `substitution:` is recorded. Methanol/water is strongly non-ideal in the liquid
(ChemSep NRTL at 340 K: activity coefficient 2.4 for methanol in water and 1.7 for water in methanol at infinite dilution), which is why an
activity model, not Peng-Robinson, is used. Known weak spot: the ideal-gas vapour, which
leaves out the association of methanol vapour (a small error at 1 bar) and, with DWSIM's
property data, gives liquid heat capacities 40 % above the tabulated data and heats of
vaporization 5.5 % above them (below). Not benchmarked by core for this pair; the results are a
concept balance, not a validated model.
Converged: yes (rigorous column, one pass, no tear); energy closure of the plant 3e-5 kW. This closure is an arithmetic identity of DWSIM's own enthalpies over the simulated subset (every stream in it is a DWSIM result or a fixed input), with the reaction and mixing heats of R-101 (about 0.4 MW on E-101's 18 MW by the estimate of D-008) absent: it is no validation of the model.

**What the first run showed.** The shortcut column (Fenske-Underwood-Gilliland) the first run used
returned its distillate at the bubble point with a vapour share (the feed pump then compressed a
two-phase stream, 337.755 K at the pump inlet and 347.2 K at its outlet) and put 4.0 MW into the
reboiler (23.97 MW) that the distillate subcooler took out again (E-201 4.28 MW). Its numbers are
not shipped. The rigorous column, the same model with a liquid distillate, gives 19.97 MW and
E-201 0.28 MW. Classified: **model choice** (a shortcut column against a rigorous one, the example of ADR 0113's
Context); the remedy is the one performed: the shortcut was replaced by the rigorous model, for the
reason above. The superseded shortcut run also gave the minimum reflux 0.7256 and 26.9 stages;
those two numbers come from that run, which simulation-run.json no longer holds, so they cannot
be re-run from the repository.

**Differences between scripts/balance.py and DWSIM (listing threshold 5 %).** There is no second
simulator in this entry: both runs are DWSIM, and scripts/balance.py is an ADR 0027 balance script
(CI-checked closure of the flowsheet's assumed values), not a simulator, so ADR 0113's cross-check
rule does not govern this comparison. The table follows its format (both values, unit, whether
critical, source of the difference) because it is the useful one. The script solves the same column with ChemSep NRTL and thermo's vapour pressures and enthalpies, the
minimum reflux by the McCabe-Thiele pinch on the true curve and the stages by stepping.

| quantity | script | DWSIM | difference | unit critical? | source |
|---|---|---|---|---|---|
| C-201 condenser duty | 34.68 MW | 36.84 MW | +6.2 % | yes (condenser, cooling water) | property data |
| C-201 reboiler duty | 18.32 MW | 19.97 MW | +9.0 % | yes (reboiler, steam) | property data |
| E-101 duty (all methanol vaporised) | 17.21 MW | 18.47 MW | +7.3 % | yes (vaporiser, steam) | property data |
| E-201 duty | 189 kW | 280 kW | +48 % | no (0.7 % of the cooling duty) | property data |
| P-101 shaft power | 1.29 kW | 1.34 kW | +4 % | no | below the threshold |
| minimum reflux ratio | 0.717 | 0.726 (superseded shortcut run, not re-runnable) | +1.2 % | yes | below the threshold |
| stages at reflux 1.3 | 27 (+ condenser) | 26.9 (superseded shortcut run); 30 numbered, 25 ppm | - | yes | agree within one stage |
| top temperature | 337.63 K | 337.755 K | +0.12 K | no | property data |
| liquid cp of methanol near 333 K | 2.79 kJ/(kg K) (tabulated) | 4.0 | +43 % | no (small terms) | property data: DWSIM's is an estimate |

The cause of the three large differences, isolated with small runs (the flowsheet reduced to the
vaporiser, one feed of pure methanol, the specs unchanged): DWSIM heats 54 796 kg/h of liquid
methanol from 343 K (145 kPa) to vapour at 345.1 K (130 kPa) with 17.62 MW, i.e. a latent heat of
about 36.8 kJ/mol, against 34.87 kJ/mol from thermo at 344 K (+5.6 %); and from 330 K to 336 K,
both liquid, with 0.368 MW, a liquid heat capacity of about 4.0 kJ/(kg K) against 2.8
(+43 %). With the script's methanol heat of vaporization scaled by 1.056 (env var
`LATENT_SCALE_MEOH` of the script) its condenser is 36.62 MW (-0.6 % from DWSIM), its reboiler
19.42 MW (-2.8 %) and E-101 18.13 MW (-1.8 %): the heat of vaporization of methanol explains
the differences, the rest (below 3 %) is liquid heat capacity. Both are enthalpy data of
the two property sets (DWSIM's the biased one), not the model (the same NRTL parameters of ChemSep within a stage and 0.12 K
of boiling point). **Settled against the tabulated data (I-07):** thermo's values are the data and DWSIM's
methanol enthalpies run high. At 333 K the tabulated methods of `thermo` (SRC-3) for the liquid heat
capacity of methanol give 2.79 kJ/(kg K) (VDI_TABULAR 2.792, COOLPROP 2.787, HEOS_FIT 2.787,
ZABRANSKY_SPLINE_SAT 2.786; CRCSTD 2.531); only the corresponding-states estimates ROWLINSON_POLING
(4.03) and ROWLINSON_BONDI (3.96) come near DWSIM's 4.0, and those estimates are known to fail for
hydrogen-bonded alcohols. The heat of vaporization at 344 K is 34.88 kJ/mol (VDI_TABULAR 34.876,
COOLPROP 34.875, DIPPR_PERRY_8E 34.72), 35.22 kJ/mol at the normal boiling point (CRC_HVAP_TB);
DWSIM's 36.8 kJ/mol sits in the band of the estimation methods (MORGAN_KOBAYASHI 36.3, PITZER 36.3,
SIVARAMAN_MAGEE_KOBAYASHI 36.7), about 5.5 % above the data. The script's duties are therefore
the better values. DWSIM's higher duties are retained as the SIZING basis of E-101 (18.47 MW against 17.21 MW), the
C-201 reboiler (19.97 against 18.32 MW) and condenser (36.84 against 34.68 MW), in the `design`
case of the flowsheet; sizing against the more demanding of the two is ADR 0113's margin rule, where
an extra margin is conservative and cheap. The published LCI is the opposite case: a figure other
studies take as a background, where a high number is not conservative but wrong, and, the
property question being settled (above), there is no two-sided uncertainty left to be
conservative about. The inventory is therefore built from the `lci` case of the flowsheet
(lca/lca.yaml `case: lci`): the design case with the duties Q1, Q2, Q3 and Q5 of scripts/balance.py
(CI-checked, cases.lci), the other values being the design case's. Steam is 18.32 + 17.21 = 35.53
MW, 5.68 kWh/kg, against 6.15 kWh/kg on DWSIM's duties (8 % lower); cooling water 5.60 against 5.96 kWh/kg.
No other inventory exchange changed. The pump power P1 stays DWSIM's (1.41 kW against the script's
1.29 kW shaft power, under the threshold).

**Reflux against the minimum.** The design reflux 1.3 (SRC-1) is 1.79 times the minimum of
DWSIM's Underwood model (0.7256) and 1.81 times that of the script's McCabe-Thiele pinch
(0.717, pinch at the feed's dew-point liquid, no tangent pinch); both are feasible and the
published duties are achievable. The minimum is a fact of the feed: a saturated vapour with
93.2 mol% methanol and a distillate of 99.995 mol%.
Stage count: the rigorous column with 29 numbered stages gave 33.5 ppm water in the distillate and 1.04 wt%
methanol in the water (the sourced 30 ppm and 1 wt% just missed), with 30 stages 25 ppm and
1.02 wt%; the script needs 27 equilibrium stages, and SRC-1's laboratory column has 29
theoretical plates. With reflux, bottoms flow and feed stage fixed, the stage count was the only free
variable and was raised until the two purities met the targets, so those purities are the tuning
criterion and not a check on the model.
**Predicted against assumed:** the dew point of the overhead, 340.12 K, against the patent's 348.15 K: the
assumption was wrong (the temperature and composition do not agree at atmospheric pressure), D-006. The 100 % vaporisation (assumed) against
97.8 % that the energy balance asks: inside the uncertainty of D-008.
Filled values are `calculated`; `validation.status` stays `unreviewed`.

## D-010 Preliminary LCI (2026-12-16)
Decision: `lca/lca.yaml` is a gate-to-gate foreground inventory per kg of 30 wt% solution
(`cheme assess lca --write`): caustic soda 0.445 kg, methanol 0.881 kg, steam 5.68 kWh,
power 0.000225 kWh, cooling water 5.60 kWh removed, waste water 0.326 kg. In the Atlas the
caustic soda links chlor-alkali-1 (product:NAOH, 50 wt% per kg of solution), the methanol methanol-1,
the steam the shared steam-heat entry. No allocation (one product). The burdens that the
inventory leaves out (fugitive methanol, the inert-gas vent, storage losses) are listed as
exclusions, not claimed negligible.
Assumes: no catalyst or consumable; the caustic soda is membrane grade.

## D-011 Hazardous substances (2026-12-16)
Sodium methoxide reacts violently with water, is corrosive and self-heating as a solid; the
solution is a flammable, toxic methanol solution that is corrosive to skin and eyes; caustic soda
solution is corrosive. All vessels under dry inert gas and every line free of water (moisture
turns the product back into caustic soda). Classification codes were not looked up in this run
(to be taken from ECHA at the next stage); no HAZOP at the concept stage.

## D-012 Balance and key figures (2026-12-16)
Closed mass balance per block and step (`cheme process streams`), and the element balance of
the reaction (extent 34.7156 kmol/h). Per kg of product: caustic soda 50 wt% 0.445 kg, methanol
0.881 kg (stoichiometric floor 0.178 kg consumed + 0.700 kg in the product), waste water 0.326 kg
(the stoichiometric 0.322 plus the 1 wt% methanol), steam 5.68 kWh, cooling water 5.60 kWh.
`scripts/balance.py` is checked by CI (ADR 0027): 21 flowsheet values cite it by path.

## D-013 Family and benchmarks (2026-12-16)
Family inorganic-chemicals (the taxonomy has no alkoxide or organometallic family). Two benchmark KPIs
(naome-specific-caustic, naome-specific-methanol in benchmarks/inorganic-chemicals.yaml) are recorded
as no_open_reference: no open source gives a plant's specific consumptions of sodium methoxide, and the
no range of real plants is given (docs/benchmarks.md: never invent a range). The stoichiometric
floors (per kg of solution: caustic soda 50 wt% 0.444 kg, 0.222 kg as NaOH; methanol 0.878 kg,
0.178 kg consumed plus the 0.700 kg in the product) follow from this entry's own assumed product
composition and lie within rounding of the dataset (0.445 and 0.881 kg, 0.23 % and 0.31 % apart),
so they discriminate nothing; they are no sanity bound.

## D-014 Consumer links (updated 2026-12-29)
For #1737, dmf-1 and formic-acid-1 (`feed:CAT`) and thiamine-1 (`feed:NAOMEF`) link
to `product:NAOMEP` kg for kg. All three count the full 30 wt% solution in methanol.

The biodiesel-1 link remains open. Its `feed:CATF` counts kg of 25 wt% solution and
keeps the `sodium-methoxide-25` proxy. A kg-for-kg link would supply too much methoxide.
ADR 0043 covers component mass only. Dilution would also need to account for added methanol.

## D-015 The Aspen Plus cross-check (2026-12-23)
An Aspen Plus V14 model of the DWSIM flowsheet (`process/aspen/sodium-methoxide-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`, record `process/simulation-run.aspen-plus.json` and `.md`; ADR 0109, 0110) was drafted by `cheme process aspen-input`; R-101 and E-102 stay out, as in DWSIM. NRTL with an ideal-gas vapour as in DWSIM. The methanol/water pair is written into the model as `PROP-DATA NRTL-1` exactly as the batch engine retrieved it from Aspen's VLE-IG databank (core#593: a COM run of the `.bkp` does not retrieve it), so a COM run gives the same result as the engine. C-201 (30 stages, feed 23) converged; its only warning is that the feed S7 (101.3 kPa(a)) enters below the stage pressure (115.5 kPa(a)), a convention of the case. Of 35 values, every flow and composition agrees within 0.0004 and every temperature within 0.3 K. Listed differences (ADR 0113):
- **Methanol's latent heat, property data.** E-101 (Q1) 18 466 against 17 345 kW (-6.1 %), C-201's condenser (Q3) -5.9 % and reboiler (Q2) -3.7 %, E-201 (Q5) -16.4 %. E-101 takes 0.475 kmol/s of methanol from 329 K liquid to 345 K vapour: 38.9 kJ/mol in DWSIM and 36.5 kJ/mol in Aspen, against about 36.2 kJ/mol from published data (an enthalpy of vaporisation of about 34.9 kJ/mol at 344 K and about 1.2 kJ/mol of liquid heating). Aspen also agrees with `scripts/balance.py` (17.21 MW, -0.8 %). This confirms the cause D-009 suspected: DWSIM's methanol enthalpies run about 7 % high. E-201 also carries the vapour share DWSIM leaves in the distillate S3 (D-006). Critical (LP steam, cooling water): sizing keeps DWSIM's higher duties as the margin (E-101 18.47 MW, the equipment list); the LP steam in the LCA is about 6 % high.
No open item: the cause is found and the sizing value set.

## ASSUMED values (summary)
- 50 kt/a of solution, 8000 h/a (D-002); membrane-grade caustic soda; fresh methanol with 20 ppm
  water (D-003, from the example).
- The reaction column's split: 30 wt% product with 410 ppm NaOH and 60 ppm water, overhead 3.93
  wt% water, bottom 344.15 K: one laboratory example of SRC-1 (D-005, D-006).
- Rectifier: reflux 1.3, 30 ppm water in the distillate, 1 wt% methanol in the water (the example;
  D-005); 30 stages, feed stage 23 (D-009).
- Atmospheric top pressures, 125 kPa(a) at the reaction column's bottom, 120 kPa(a) at the
  rectifier's bottom, 145 kPa(a) pump discharge, 130 kPa(a) vapour line, 1 K of superheat, 5 K of
  subcooling, 313.15 K product (D-006).
- All of the methanol feed vaporised (D-006); heat of reaction and of mixing zero (D-008); the
  caustic soda's heat capacity 3.3 kJ/(kg K) and the methoxide solution's that of methanol per
  kg (script, small terms).
- Utility levels and drive efficiencies: pump 0.65, motor 0.95 (D-008).

## Open items
- I-01: the heat of reaction and of mixing of caustic soda with methanol (not bounded here; the
  dissolution of NaOH alone is of the order of 0.4 MW of E-101's 18 MW); find an open value.
- I-02: heat integration and the higher-pressure reaction column of SRC-1 (3 to 10 bar), where
  the overhead condenser could heat the rectifier's reboiler: not modelled; the 5.68 kWh/kg of steam is an
  upper bound for a plant with such integration.
- I-03: the inert-gas blanket and its vent, and moisture control (D-011).
- I-04: waste water with 1 wt% methanol and alkali traces; a plant would strip it further.
- I-05: carbonate and the real water of the feeds.
- I-06: R-101 is a split taken from one example; no model predicts the product's 60 ppm water.
- I-07: settled (D-009): thermo's tabulated methanol data are the better values; DWSIM's run 5.5 % high on the heat of vaporization. The published LCI uses the script's (tabulated-data) duties.
- I-09: the overhead top pressure (101.325 kPa(a) from SRC-2) against SRC-1's 75 C and 3.93 wt% water, consistent at about 138 kPa(a) (D-006).
- I-08: the sodium-metal route and the powder product are not covered.
