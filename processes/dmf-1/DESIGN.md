# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Numbers live in the YAML (`process/*.yaml`, `lca/lca.yaml`); this file keeps the reasons.
Issue: ChemE-as-Code/process-library#127. Stage: concept (design basis, balanced BFD/PFD,
preliminary gate-to-gate LCI). Run on library commit `11d50ef` (main), cheme-as-code 0.8.0
(pyDEXPI 2.1.0, Python 3.15.0, thermo 0.6.1).

## Source register

All sources were read for the facts named here; nothing is copied (facts restated in our own
words, numbers with their locator). Patents are public documents; facts and numbers from them
are used with citation.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | US 4,098,820 A, UCB SA (1978), "Process for the production of formamides", <https://patents.google.com/patent/US4098820A/en> | Examples 1-6 and the description of the loop reactor; heat of reaction stated in the description | full text (Google Patents) | reactor type, 90 C / 22 bar, 98.5 % DMA conversion, 95 mol% CO yield, NaOMe 0.75-0.79 wt% on amine, DMA:methanol 2.3 by weight (Ex. 1), CO 99.5 %, feed water limits, ~27 kcal/mol heat of reaction, vent of inerts through a pressure controller, methyl formate as side product |
| SRC-2 | US 4,354,041 A, E. I. du Pont (1982), "Method for deactivating catalyst in preparation of dimethylformamide from dimethylamine and carbon monoxide", <https://patents.google.com/patent/US4354041A/en> | Background, Detailed Description, Best Mode, Claims 1-4 | full text | in-situ deactivation (CO + methanol -> methyl formate; methoxide + alkyl formate -> insoluble alkali formate + ether), filtration or centrifugation of the formate, water limit ~0.02-0.03 wt%, water-quench alternative costing up to 2 wt% DMF |
| SRC-3 | US 4,302,598 A, E. I. du Pont (1981), "Recycling catalyst in preparation of dimethylformamide from dimethylamine and carbon monoxide", <https://patents.google.com/patent/US4302598A/en> | Detailed Description, Best Mode | full text | rejected alternative (catalyst recycle in the distillation residue, 5-10 % make-up per cycle); confirms 60-130 C, 0.6-1.4 MPa(g) range |
| SRC-4 | US 4,251,460 A (1981), "Process for production of dimethylformamide", <https://patents.google.com/patent/US4251460A/en> | Example (columns B-F) | full text | order of magnitude only: heavy residue ~1.2 % of the DMF, steam use of the purification (0.48 t/h for 399 kg/h DMF incl. trimethylamine removal) used as a plausibility check of D-010 |
| SRC-5 | NIST Chemistry WebBook, SRD 69, <https://webbook.nist.gov> | DMF (CAS 68-12-2): condensed-phase thermochemistry (Delta_fH liquid -239.4 +/- 1.2 kJ/mol, Vasil'eva et al. 1972), phase change (Tb 426 +/- 1 K, Delta_vapH 46.7 kJ/mol at 298 K); DMA (124-40-3): gas Delta_fH -19 +/- 2 kJ/mol (Issoire and Long 1960), Delta_vapH 26.0 kJ/mol | web pages | heat of reaction (D-005), latent heats (D-010), boiling points (materials.yaml) |
| SRC-6 | Eastman Chemical, Sales Specification T51021 "Dimethylformamide" (2017), <https://www.eastman.com/supplemental/salespecs/71103587.pdf> (via search summary) | specification table | summary only | product specification (D-002): DMF >= 99.90 %, water <= 0.03 %, DMA <= 10 ppm, formic acid <= 3 ppm, methanol <= 50 ppm |
| SRC-7 | Ullmann's Encyclopedia, "Formamides" (doi:10.1002/14356007.a12_001.pub2) and "Amines, Aliphatic" (doi:10.1002/14356007.a02_001.pub2) | not read (licensed) | identity only (issue #127 notes) | route background lead; to be audited with section/page locators before basic engineering |

## D-001 Route and boundary (2026-10-28)
Decision: one-step continuous carbonylation of anhydrous dimethylamine (DMA) with CO in
methanol, homogeneous sodium methoxide catalyst (SRC-1), in-situ catalyst deactivation to
sodium formate (SRC-2), filtration of the salt, distillation (methanol/DMA recovery with
recycle, then vacuum finishing of DMF). Gate-to-gate boundary: DMA, CO and the catalyst
solution enter as boundary feeds; DMF to storage, vent gas, filter cake, methanol purge and
heavy residue leave it. Utilities (power, MP and LP steam, cooling water) are boundary
terminals.
Reason: the route the case notes name; the one-step route needs one reactor and no separate
methyl formate synthesis; SRC-1 and SRC-2 give a consistent, open set of conditions.
Rejected: (a) two-step route via methyl formate (methanol carbonylation, then aminolysis with
DMA): one more reactor and a methyl formate loop; issue #127 asks to compare it, which stays
open (no sourced comparison of yields done here). (b) Catalyst recycle in the residue
(SRC-3): saves catalyst but carries the salt and water risk through the distillation; kept as
an alternative. (c) Water quench of the catalyst: costs up to 2 % DMF (SRC-2).
Links: DMA from processes/methylamines-1 (issue #166, not yet in the library); CO from a
syngas CO separation (cold box) downstream of hydrogen-1 or a gasifier (no library process
yet); the catalyst's methanol from processes/methanol-1. Solvent recovery of used DMF is not
new DMF manufacture and is outside this case.

## D-002 Capacity, operating hours and product (2026-10-28)
Decision: 50 000 t/a DMF at 8000 h/a = 6250 kg/h (ASSUMED); product to the Eastman
industrial-grade specification (SRC-6); design target 30 ppm(wt) methanol in the product.
Reason: no traceable published plant basis was found (issue #127 says capacity is missing);
50 kt/a is a study size, not a claim about a real plant. The LCI is per kg, so the choice
affects scale-dependent items only (power of fixed-size drives).
Open: the model carries no water, formic acid, DMA traces or colour; meeting those limits is a
basic-engineering question (water control in the feeds, D-004).

## D-003 Product state
DMF liquid at 313 K and 300 kPa(a) to storage.

## D-004 Feeds (2026-10-28)
Decision: DMA anhydrous (modelled pure; SRC-1 asks for < 100 ppm water in the amine), liquid at
500 kPa(a) and 298 K; CO 99.5 mol% (SRC-1 examples) with 0.3 mol% N2 and 0.2 mol% H2
(ASSUMED split of the impurities), at 300 kPa(a), 303 K (ASSUMED battery-limit pressure of a CO
cold box), compressed on site. Water and CO2 in the CO must be below a few ppm (SRC-1); not
modelled.
Reason: the catalyst is destroyed by water and CO2 (SRC-1, SRC-2); dry feeds are a
precondition of the route.

## D-005 Reactor and reaction model basis (2026-10-28)
Decision: liquid-phase loop reactor with external circulation cooler and gas induction
(SRC-1), 363.15 K and 2200 kPa(a) (given: SRC-1 Example 1). Conversion reactor:
DMF_SYN with 98.5 % DMA conversion per pass (given, SRC-1 Ex. 1); CO fed so that 95 mol% of it
ends in DMF (given, SRC-1 Ex. 1); NaOMe 0.75 wt% of the DMA to the reactor (SRC-1 Ex. 1, 2, 6:
0.75-0.79 %); DMA:methanol 2.3 by weight in the reactor feed (SRC-1 Ex. 1).
Heat of reaction: -109.9 kJ/mol for DMA(g) + CO(g) -> DMF(l) from SRC-5 formation enthalpies;
SRC-1 states about 27 kcal/mol (113 kJ/mol): agreement within 3 %.
Model basis: sourced conversion, not kinetics and not equilibrium. The 5 % of the CO not
converted to DMF is vented (in reality partly as methyl formate, which reacts on with DMA;
methyl formate is not modelled: ASSUMED). No rate law is invented. `cheme maturity` reports
this reactor as "specified conversion".

## D-006 Balance method and its limits (2026-10-28)
Decision: the separator, filter-feed and column outlets and all duties come from the short-cut
balance `scripts/dmf_balance.py` (run with `cheme run`), entered as ASSUMED; cheme propagates
the mixer, compressor, reactor, filter and splitter. The mass balance closes in every block
and step (`cheme process streams`).
Reason: no benchmarked property package covers DMF, methanol, DMA and sodium salts
(`cheme process props --coverage`: only the CO feed gas, `syngas-pr-vapor`). Polar VLE and
liquid-reactor energy are the open items of core (issue #127 dependency note). The CO
compressor's enthalpies are calculated (S2, S4) and its energy balance closes (residual 3.6 kW
of 207 kW, within tolerance). Every other energy balance is not evaluable: this is the gated
step, not a design error.

## D-007 Catalyst feed and deactivation (2026-10-28)
Decision: catalyst bought as 30 wt% sodium methoxide in methanol (ASSUMED strength) and used
once through; at the end of the reaction it is converted in situ under CO pressure to sodium
formate and dimethyl ether (net CAT_DEACT: CH3ONa + CH3OH + CO -> HCOONa + CH3OCH3, SRC-2
mechanism), complete conversion ASSUMED. Heat of CAT_DEACT neglected (no sourced formation
enthalpy of solid sodium methoxide recorded; extent 0.55 kmol/h, against 86.5 kmol/h of
DMF_SYN).
Consequence: 4.8 kg NaOMe per t DMF; the catalyst solution brings more methanol than the plant
consumes, so a methanol purge is needed (D-009).

## D-008 Vent and salt removal (2026-10-28)
Decision: V-102 takes all CO, N2, H2 and DME to the vent with 3 mol% methanol, 0.2 mol% DMA,
0.2 mol% DMF (ASSUMED from vapour pressures at 363 K and the methanol mole fraction of the
liquid; a vent condenser would lower them). Nothing dissolved flashes later (ASSUMED; a
let-down flash of dissolved CO is an open item). The vent goes to a thermal oxidiser outside
the boundary. F-101 keeps 99 % of the sodium formate; the wet cake holds 25 wt% liquor
(ASSUMED); the cake goes to disposal.

## D-009 Distillation (2026-10-28)
Decision: C-201 at atmospheric pressure takes all DMA and methanol overhead, except the
product's 30 ppm methanol, and 0.1 % of the DMF (ASSUMED sharp split, reflux ratio 1.0);
the distillate is recycled to the feed drum except a purge of 2.6 % (calculated so that the
methanol balance closes: catalyst methanol in = methanol consumed and lost). C-202 under vacuum
(20 kPa(a) top, bottoms about 390 K) takes DMF overhead and 1 % of its DMF feed with the salt
fines to a heavy residue (ASSUMED; SRC-4 example ~1.2 %), reflux ratio 0.5 (ASSUMED).
Reason: methanol (338 K) and DMA (280 K) are far lighter than DMF (426 K): an easy split; the
finishing column only removes heavies and salt. Vacuum keeps DMF below its normal boiling
point in the presence of traces of base.
Rejected: catalyst-containing distillation (SRC-3).

## D-010 Utilities and duties (2026-10-28)
Decision: cooling water 298/308 K; MP steam 1100 kPa(a) (457.6 K) for C-201 (bottoms 426 K);
LP steam 450 kPa(a) (420.8 K) for C-202; electric drives. Duties from scripts/dmf_balance.py:
reactor cooler 2429 kW (heat of reaction less feed heating, liquid cp 2.2 kJ/(kg K) ASSUMED);
CO compressor 207 kW (two intercooled stages, isentropic efficiency 0.75, ASSUMED); feed pump
7.6 kW; C-201 reboiler 1299 kW, condenser 1088 kW; C-202 reboiler 1393 kW, condenser and
product cooler 1783 kW (latent heats SRC-5, DMF 43-44 kJ/mol near its boiling range ASSUMED);
loop pump 30 kW, column pumps 5 kW, vacuum system and pumps 20 kW (ASSUMED).
Check: steam for purification is 2.7 MW for 6.25 t/h DMF = 1.6 GJ/t; SRC-4's purification
uses about 1.2 t steam per t DMF (~2.5 GJ/t) including trimethylamine removal: same order.
All duties are +/-30 % or worse.

## D-011 Core findings met in this run (2026-10-28)
- A `Pumping` step stops `cheme process build` (cheme 0.8.0, Python 3.15: `step_method`
  iterates the `Union` annotation of `Pumping.method`). P101 is declared `GeneratingFlow`
  (Pumping's parent class); propagate then does not pass it through, so S6 is given ASSUMED
  equal to S5.
- `cheme process propagate` writes S10's mole fractions rounded to 6 significant digits; they
  sum to 1.0000011 and pyDEXPI warns (`pydexpi_composition_fractions`) on BFD/PFD. Calculated
  values are not edited by hand; to be fixed in core (renormalise or more digits).
- The flowsheet categories have no liquid-waste class: the heavy residue (RESID) is declared
  `solid_waste` (a waste to treatment); the methanol purge is `by_product`.

## D-012 Preliminary gate-to-gate LCI (2026-10-28)
Decision: functional unit 1 kg DMF (product:DMFP, stream S16) at the gate, cut-off system
model, no allocation (DMF is the only product; the methanol purge is treated as a waste, see
below). Every foreground exchange comes from a flowsheet stream or energy stream
(`lca/inventory.csv` names them). No background is linked: each feed, utility and waste
treatment is `missing:` in `lca/lca.yaml`, with the background activity it should connect to
later. The result class is therefore "partial screening" with 11 gaps and no impact number.
Exchanges per kg DMF (lca/inventory.csv, design case):

| exchange | amount | streams | provenance |
|---|---|---|---|
| dimethylamine | 0.6244 kg | S1 | ASSUMED (balance, D-006) |
| carbon monoxide 99.5 mol% | 0.4074 kg | S2 | ASSUMED (D-004, D-005) |
| NaOMe 30 wt% in methanol | 0.01584 kg | S3 | ASSUMED (D-007) |
| electricity | 0.0431 kWh | Q1, Q3, Q4, Q8, Q11 | ASSUMED (D-010) |
| MP steam 1100 kPa(a), as heat | 0.2078 kWh | Q6 | ASSUMED (D-010) |
| LP steam 450 kPa(a), as heat | 0.2229 kWh | Q9 | ASSUMED (D-010) |
| heat to cooling water | 0.8811 kWh | Q2, Q5, Q7, Q10 | ASSUMED (D-010) |
| vent gas to thermal oxidation | 0.02214 kg | S8 | ASSUMED (D-008) |
| sodium formate cake to hazardous-waste incineration | 0.00790 kg | S10 | calculated (F-101) |
| methanol purge to incineration (or recovery) | 0.00737 kg | S13 | calculated (SPL) |
| heavy residue to hazardous-waste incineration | 0.01016 kg | S17 | ASSUMED (D-009) |

Balance check against the flowsheet (`cheme assess lca --balance`): mass in 6547.30 kg/h, out
6547.29 kg/h; C, H, N, Na and O close within 0.01 %; fossil carbon in 3200.1 kg C/h, 3081.0 in
the product, 119.1 in the wastes and vent. Stoichiometric minimum: 0.617 kg DMA and 0.383 kg CO
per kg DMF; the inventory is 1.2 % and 6.3 % above it (yield losses, CO excess).
Plausibility of the steam: 0.43 kWh (1.55 MJ) per kg against about 2.5 MJ/kg in SRC-4 (which
includes trimethylamine removal).
Why the purge is a waste: as `recyclable` under cut-off it would leave burden-free; no
recovery is arranged, so it is counted as solvent waste to incineration (gap) until one is.
Not in the inventory (open): direct emissions to air from the thermal oxidation of the vent
(CO2 about 0.03 kg/kg DMF from its carbon; NOx), fugitive and storage-tank emissions of DMF,
methanol and DMA (no equipment count or tank list yet; `emission_estimates:` need sourced
factors), wastewater (none in the model: dry route, D-004), catalyst-solution transport,
construction. Atlas build (`scripts/build_lci.py --strict`): dmf-1 builds with 7 reported gaps
(DMA, CO, CAT, VENT, CAKE, PURGE, RESID); the utilities follow the shared utility vocabulary
through `process.yaml` slugs (electricity, cooling-water, steam with the `steam-heat` unit
override in `lca/mappings.yaml`). The impurity entries of `process.yaml` carry no inventory
key, so the CO feed is not linked to hydrogen.

## D-013 Hand check of the published figures on open data (2026-12-16)
Decision: `scripts/check_columns.py` and `scripts/check_energy.py` (run with `cheme run`, extra
`props`: thermo and chemicals; they print, fill nothing and are not balance-output scripts; both are
declared check scripts, which library CI runs when this entry changes and fails if one no longer
runs, without comparing its numbers with this table: library ADR 0069) test the design's own
numbers against arithmetic on open data and the flowsheet's streams. Three bases
(`scripts/check_common.py`): A open vapour-pressure correlations of chemicals/thermo with an ideal
liquid; B Peng-Robinson vapour pressures (what a PR package gives; DWSIM's PR is the same
equation, so B is the package's own and no independent check); C basis A with UNIFAC (original,
group contribution; an estimate, poor for water). Nothing is copied from a database into the
library; the correlations are read at run time. Nothing in the flowsheet is changed: where the
check and the design disagree both numbers are recorded here (ADR 0113 practice) and the design
stays.

| claim | published | hand check, basis | verdict |
|---|---|---|---|
| C-201 reflux ratio 1.0 (D-009) | R = 1.0 | Underwood Rmin 0.07-0.27 (top 0.115/0.079/0.065, bottoms 0.194/0.158/0.267, end-to-end 0.149/0.111/0.130 on A/B/C); McCabe-Thiele pinch (methanol/DMF binary) 0.147/0.105/0.167; margin R/Rmin 3.7 (C, bottoms) to 15 | survives; worst case 0.27 |
| C-201 stage count | none stated | Fenske N_min 5.1-5.6 (alpha methanol/DMF end-to-end 17.9/23.5/19.8); Gilliland-Molokanov 7.5-8.3 stages at R = 1.0 | nothing to check; the split is reachable |
| C-201 split (all DMA and methanol overhead, 0.1 % of the DMF, 30 ppm methanol in the bottoms) | specified | no azeotrope between methanol and DMF or DMA and DMF (alpha 10.6-39 and 19-4400 over the whole range on A and C); DMA/methanol alpha 6.9-16 on A, but UNIFAC (C) predicts alpha crossing 1 (min 0.78), i.e. a possible azeotrope that no data here confirm; it does not matter, both go overhead | reachable; the DMA/methanol point is open |
| C-202 reflux ratio 0.5 | R = 0.5 | the only separation is DMF from non-volatile sodium formate (and methanol goes with the product): the VLE minimum reflux is 0, no Underwood root exists | not a VLE demand; an entrainment wash chosen by the designer, and the duties Q9, Q10 rest on it |
| C-202 temperatures | top 379 K at 20 kPa, bottoms 390 K | DMF bubble point at 20 kPa 373.3 K (A), 380.9 K (B); 390 K implies a bottoms pressure of 35.7 kPa (A) or 27.6 kPa (B), i.e. a 16 or 8 kPa column drop | consistent on B, a large drop on A; open |
| C-201 energy: Q6 - Q7 | 1299 - 1088 = 211 kW | streams (363.15 K in, 313.15 K and 426 K out, open cp) require 182 kW | residual +29 kW, 2.2 % of Q6 |
| C-201 condenser Q7 | 1088 kW | (R+1) D = 108.7 kmol/h x 35.2 kJ/mol at 334.2 K + subcooling = 1090 kW; reboiler then 1272 kW against 1299 | survives (-0.2 %, +2.1 %) |
| S15 temperature | 426.0 K at 120 kPa (DMF normal boiling point) | bubble point of the bottoms at 120 kPa 431.3 K (A) | 5 K low, about 22 kW of reboiler duty; small |
| C-202 energy: Q9 - Q10 | 1393 - 1783 = -390 kW | streams (426 K in, 313.15 K and 390 K out) require -432 kW | residual +42 kW, 3.0 % of Q9 |
| C-202 condenser Q10 and reboiler Q9 | 1783 and 1393 kW | first principles, 1.5 D at 42.8 (A) or 42.3 (B) kJ/mol: Q10 1745 or 1759 kW, reboiler 1313 or 1326 kW | Q10 +2 %, Q9 +5 %; within the +/-30 % of D-010 |
| R-101 cooler Q5 (D-005, D-010) | 2429 kW from -109.9 kJ/mol | the same enthalpy bookkeeping with DMA as a gas reproduces it (2427 kW); with DMA as the liquid it is in S6 (2400 kPa, 309 K, 62 mol% DMA) and the heats of formation of chemicals (-87.7 kJ/mol for DMA(l) + CO -> DMF(l)): 1827 kW | **does not survive as stated: 602 kW (25 %) lower** |
| heat of reaction vs patent | -109.9 (NIST) against about 113 (US 4,098,820) | chemicals' set gives -112.9 for DMA(g) and -87.7 for DMA(l); the DMA(g)-DMF(l) value agrees with the patent, so the patent's figure is a gas-DMA basis and says nothing against 88 for the liquid feed the flowsheet has | the 3 % agreement of D-005 is a like-for-like gas basis, not a check of the reactor heat |
| K-101 shaft Q1 | 207 kW | open ideal-gas cp, two equal stages from 303.15 K and 313.15 K: 204 kW; DWSIM PR 204.3 kW | survives (+1.3 %) |
| K-101 cooling Q2 | 207 kW (= Q1) | DWSIM 200.6 kW; hand: Q1 less the 7.4 kW the CO leaves with | Q2 is 3 % high; Q2 = Q1 neglects the sensible heat of the gas |
| P-101 power Q3 | 7.6 kW | 7.7 kW with dP = 2400 - 450 kPa and the open density 674 kg/m3 (the script integrates 150 to 2300 kPa at 750 kg/m3) | survives |
| vent organics (D-008) | methanol 3 mol%, DMA 0.2, DMF 0.2 | ideal vapour at 363.15 K, 2200 kPa: methanol 4.4 (A) / 3.6 (C), DMA 0.54 / 0.15, DMF 0.38 / 0.36 | within a factor 1.5 to 3 for the traces; methanol 20-45 % above (vent methanol 4.5 kg/h as designed, about 6.6 kg/h at 4.4 mol%), DMF 80-90 % above (0.2 against 0.4 mol%) |
| methanol balance, purge 2.615 % (D-009) | closes | in 69.29 kg/h (S3), out vent 4.53 + cake 2.59 + purge 44.37 + product 0.19 + CAT_DEACT 17.61: difference -0.002 kg/h | survives |
| steam for purification | 2692 kW, 1.55 MJ/kg DMF | arithmetic of Q6 + Q9 | survives (as D-010) |

Two documentation findings. (1) `process/design-basis.yaml` still says the model carries 100 ppm
methanol in the product and calls the 50 ppm specification open (design_target and an assumption);
the flowsheet (S16), `scripts/dmf_balance.py` and D-009 carry 30 ppm, which meets it. Left as
written; the flowsheet governs. (2) The DMF/water question: this entry has no water, no aqueous
cut and makes no claim of recovering DMF from one, so the water-column check does not apply. The
dry model does leave one open water question (section 6 of `check_energy.py`): water is an
intermediate boiler between methanol and DMF (alpha water/DMF 4.9-5.4 on A at the C-201 ends; C
gives 15 at the top), so C-201 would send most of any water overhead into the closed methanol
recycle (97.4 % returned). At the water limits the design basis itself records (DMA 100 ppm, CO
5 ppm: 0.40 kg/h) a Fenske total-reflux estimate puts 90 % of it overhead and the loop at 8x
amplification, 570 ppm in the reactor feed (S6); to stay at 100 ppm the overhead may take at
most about 30 %. The estimate is a bound on ASSUMED ingress and unvalidated activity
coefficients, not a result: it asks for measured DMF/water/methanol vapour-liquid data and a
water balance, and the product specification (300 ppm water) leaves room for the water to leave
with the DMF.
Consequences: Q5 is the one published number that does not survive its own thermochemistry; with
the liquid-DMA basis R-101's cooling water duty falls by 602 kW, the circulation cooler E-101 and
the cooling-water total (Q2 + Q5 + Q7 + Q10 = 5507 kW) shrink by 11 %, and the LCA's cooling heat
by the same. Nothing was refilled. A sourced reactor calorimetry (or the enthalpy of the actual
liquid-phase reaction) decides it; until then both numbers stand.

## D-014 DWSIM covers the CO compressor only (2026-12-16)
Decision: `process/simulation.yaml` is the plant's primary simulation slot (not ADR 0110's
labelled cross-check `process/simulation.<label>.yaml`; `cheme process crosscheck` does not exist
in the pinned core, so ADR 0110 compliance is not claimed). It models **1 of 9 flowsheet steps
(K101) and 414 of 8469 kW (4.9 %)** of the summed energy-stream duties (Q1, Q2 of the eleven, a
duty counted on both sides of a heat-transfer unit: a unit-activity measure). It **fills no
value**: `cheme process simulate --fill` must never be run against it, the flowsheet is
unchanged by this work, and no run record exists (a `--check` reports
`cheme.process-sim-run-missing` as info). Property package Peng-Robinson: the step handles
only CO, N2 and H2 (non-polar gases, 3 to 23 bar); no activity-coefficient model is used because
no polar liquid is in the model.
Excluded, each tried alone, the simulator's own message:
- M-101 (feed drum) and P-101 (pump): `compound NAOME (CAS 124-41-4) is not in the DWSIM database`.
- V-102 (flash) and F-101 (filter): `component NAFORM is a solid (phase: solid): the simulation has
  no solid phase`.
- R-101 (reactor): `2 material stream(s) in, 1 out; the unit takes 1 in` (liquid and CO are two
  inlets), and both salts.
- C-201 and C-202 (5563 kW of reboiler and condenser duty): `C201 (distillation_column) has more
  than one reboiler energy stream (Q6, Q8) -- keep one energy stream per duty` (C-202: Q9, Q11) and
  the NAFORM refusal on their feeds. A DWSIM column takes stages, feed stages and a condenser; it
  is not what is missing. The pump power streams Q8 and Q11 sit on the column steps and
  moving them would change the flowsheet. Beyond the refusals, PR places DMF's normal boiling
  point at 432.4 K (426.0 K measured, vapour pressure 26 % low at 363 K) and raises the
  methanol/DMF volatility by 31 % over the open correlations, so a PR column here would not be
  evidence (check_columns.py).
- SPL (purge splitter): runs, but reproduces a specified fraction; left out as no check.
Result against the design (ADR 0113 practice, both numbers, no value changed): K101 shaft
power 204.3 kW against the assumed 207 kW (-1.3 %); cooling 200.6 kW against 207 kW (-3.1 %). The
model-choice reason is the script's constant k = 1.4 and both stages drawn at 313.15 K, and Q2
taken equal to Q1 (D-013). Both deviations raise `cheme.process-sim-deviation` warnings in
`--check`, which exits 1 for that reason; this is the recorded state, not an error.
A step simulated by DWSIM does not make the plant simulated: 95 % of the duty and every
separation and the reactor remain short-cut estimates (D-006).

## Missing shared registry and vocabulary entries (for the consolidated PR)
`chemicals/chemicals.yaml`: n,n-dimethylformamide (main product, CAS 68-12-2), dimethylamine
(124-40-3), carbon-monoxide (630-08-0), methanol (67-56-1; also missing for methanol-1),
sodium-methoxide (124-41-4, as a 30 wt% methanol solution grade), sodium-formate (141-53-7),
dimethyl-ether (115-10-6). `lci/mappings.yaml` technosphere: dimethylamine, carbon monoxide,
sodium methoxide solution, hazardous solid-waste incineration, hazardous liquid-waste
incineration, spent-solvent incineration or recovery, thermal oxidation of a vent gas.
`taxonomy`: `nitrogen-organics` is used (amides are not named in its note; check). CPC 2.1
code of DMF for `lca.yaml` `dataset.classification.cpc` (not checked, left out).

## Method and dependency table

| step | status | needs |
|---|---|---|
| mass and component balances | closed by cheme (all blocks and steps) | - |
| element balances of the reactions | checked by cheme validate (DMF_SYN, CAT_DEACT) | - |
| CO compressor energy | closed (syngas-pr-vapor) | - |
| reactor, flash, column, filter energy | not evaluable | core: polar/activity-coefficient package for DMF-methanol-DMA (+ salts), liquid-reactor energy verification |
| predictive simulation (DWSIM) | CO compressor only, 1 of 9 steps, 4.9 % of the duty, fills nothing (D-014); hand checks of the rest on open data (D-013) | for the rest: a qualified method selection for the polar system (NRTL/UNIQUAC with sourced BIPs for DMF-methanol, DMF-DMA, methanol-DMA), DWSIM compounds for the sodium salts or a flowsheet without them, one energy stream per column duty |
| reactor kinetics | not available | sourced gas-liquid rate data; SRC-1 productivity (kg/h per L) only |
| route comparison (methyl formate route) | open | sourced yields of both steps |
