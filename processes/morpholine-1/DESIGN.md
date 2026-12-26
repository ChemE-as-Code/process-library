# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Morpholine from diethylene glycol and ammonia, issue ChemE-as-Code/process-library#1437, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, a stage-by-stage check of the water column, reactor-hazard screen, equipment list and
a preliminary gate-to-gate LCI. Out of scope here: N-alkylmorpholines, P&IDs, layout, HAZOP, cost,
datasheets.

Clean-room build (2026-12-24): built only from open sources (patents, public databases, the
open-source `chemicals` and `thermo` packages); no encyclopedia, handbook or other licensed text
was read or used. Core 1.17.0 with the `props` extra (chemicals 1.5.2, thermo 0.6.1), DWSIM 9.0.5.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access | used for |
|---|---|---|---|---|
| SRC-1 | US 4,739,051 A (BASF, 1988), https://patents.google.com/patent/US4739051A/en | Example 1: 1 l of Cu/Ni/Al 4:1:6 (atomic) catalyst, 8 bar, 210 C, 4 m3(S.T.P.) of gas with 50 vol% each of hydrogen and ammonia "continuously circulated" (no time unit given), 0.2 l/h of diethylene glycol; the condensate less ammonia and water holds 93 wt% morpholine, 3 wt% methylglycol, 4 wt% intermediates. Description: 170-250 C, mostly below 30 bar; for example 10-100 mol ammonia per mol diol, 100-1000 volumes of gas (effective) per volume of catalyst and hour, 20-70 vol% ammonia; less than 2 % unconverted diol; the intermediates (morpholinyldiglycol and relatives) go back with the fresh diol and are ultimately converted, selectivity about 95 %; the dissolved ammonia is distilled off and returned to the recycle gas; too much nickel makes methylglycol | read (Google Patents) | reactor, recycles, C-101 (D-001, D-004 to D-006) |
| SRC-2 | US 8,293,075 B2 and US 8,246,793 B2 (BASF, 2012), https://patents.google.com/patent/US8293075B2/en, https://patents.google.com/patent/US8246793B2/en | work-up of crude morpholine: an ammonia column (16 bar), a water column at atmospheric pressure with 56 theoretical plates and water-free bottoms, vacuum columns; product at least 99.5 wt% with less than 0.5 wt% 2-methoxyethanol and at most 0.05 wt% water | read (Google Patents) | separation train, C-102's stages, grade (D-007) |
| SRC-3 | US 4,647,663 A (1987), https://patents.google.com/patent/US4647663A/en | aminoethoxyethanol to morpholine; Table 2, run 2: 2.4 area % left over copper chromite at 220 C and 250 psig | read (Google Patents) | R5 (D-005) |
| SRC-4 | WO 2011/067199 A1 (BASF, 2011), https://patents.google.com/patent/WO2011067199A1/en | the liquid-phase route at 200 bar with 65-70 % conversion; methoxyethanol formed from the glycol by decarbonylation | read (Google Patents) | R4, rejected route (D-001, D-004) |
| SRC-5 | CN 102002019 A (2011), https://patents.google.com/patent/CN102002019A/en | Example 1: a plant crude (29.87 % water, 60.31 % morpholine, 0.46 % 2-methoxyethanol, N-alkylmorpholines) at 1.03 g/min with 0.43 g/min of direct steam, atmospheric, reflux 3: bottoms 3.68 % water, 0.06 % 2-methoxyethanol, 90.27 % morpholine at 115 C | read (Google Patents, machine translation) | test of the column model (D-008) |
| SRC-6 | US 11,518,749 B2 (BASF, 2022), https://patents.google.com/patent/US11518749B2/en | removal of 2-methoxyethanol from morpholine in a further column, bottoms burnt | read (Google Patents) | alternative (D-007) |
| SRC-7 | US 5,151,160 A (1992), https://patents.google.com/patent/US5151160A/en | 2-methoxyethanol and water boil as an azeotrope at 99.9 C with 78 % water (taken as wt%) | read (Google Patents) | NRTL fit (D-008) |
| SRC-8 | US DoD UFC 3-240-13FN, industrial water treatment | vapour/liquid distribution ratio of morpholine in boilers, about 0.4 at atmospheric pressure | seen in a search summary only, not read | plausibility only (D-008) |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT) | ideal-gas data, vapour pressures, heats of vaporization, liquid heat capacities; two NRTL parameters of water/morpholine and one Peng-Robinson parameter of ammonia/water from the ChemSep tables thermo ships | queried 2026-12-24; single values named, no table copied (library ADR 0037) | materials, reactions, scripts (D-006 to D-009) |
| SRC-10 | R. Sander (2023), Atmos. Chem. Phys. 23, 10901, doi:10.5194/acp-23-10901-2023 | morpholine's Henry's-law solubility 1.9e2 mol/(m3 Pa) at 298 K, temperature coefficient 7800 K | read (henrys-law.org) | plausibility (D-008) |
| SRC-11 | PubChem | morpholine CID 8083, CAS 110-91-8, CHEBI:34856, InChIKey YNAVUWVOSKDBBP-UHFFFAOYSA-N; aminodiglycol CID 13578; 2-(2-morpholinoethoxy)ethanol CID 458464 | read | registry, materials |

Not found open: a plant's specific consumptions, energy use, catalyst life, a measured
water/morpholine VLE data set, a morpholine LCA.

## D-001 Route and boundary (2026-12-24)
Decision: gas-phase amination of diethylene glycol with ammonia over copper-nickel on alumina
under hydrogen, one train: loop gas (ammonia, hydrogen) with compressor and purge, adiabatic
fixed bed, condensation, ammonia column, atmospheric water column, vacuum morpholine column,
recycle of the glycol and the intermediates. Boundary: from liquid glycol, liquid ammonia,
hydrogen and demineralised water at the battery limit to morpholine to storage, the washed
purge gas to the flare, the reaction water to treatment and a residue to incineration.
Reason: SRC-1 gives an open per-pass product split at low pressure, and SRC-2 an open work-up.
Rejected: the liquid-phase route at about 200 bar (SRC-4: 65-70 % conversion per pass, so a
larger glycol recycle, and aminodiglycol as a co-product); dehydration of diethanolamine with
strong acid (a salt by-product, another feed).

## D-002 Capacity and product (2026-12-24)
Decision: 1600 kg/h of fresh glycol, which gives 1261 kg/h of morpholine product, 10 kt/a in
8000 h. Functional unit 1 kg of product at 99.6 wt%.
Assumptions: ASSUMED, a normalisation basis for the inventory, not a plant claim.

## D-003 Feeds (2026-12-24)
Decision: diethylene glycol as made by ethylene-glycol-1 (its co-product), anhydrous liquid
ammonia (ammonia-1), hydrogen (hydrogen-1, 99.9 mol%), all taken as pure; demineralised water for
the scrubber.
Assumptions: battery-limit pressures and 298 K ASSUMED; water and triethylene glycol in the
glycol not modelled.

## D-004 Reactor (2026-12-24)
Decision: R-101 follows SRC-1, Example 1: 210 C and 8 bar (taken as absolute) at the outlet, a gas
of equal parts ammonia and hydrogen, over the source's catalyst load of 0.2 l of glycol per l and
h. At the inlet 42.35 mol each of ammonia and hydrogen per mol of glycol, ASSUMED (two design
specifications on the fresh feeds; see below). Conversions on the fresh glycol from the source's
product split: 93 wt% morpholine, 3 wt% 2-methoxyethanol, 4 wt% intermediates, with 98 % of the
glycol converted.
- The feed ratios are ASSUMED. Example 1 circulates "4 m3 (S.T.P.)" of the 50/50 gas and gives no
  time unit for it, so it does not state a ratio of gas to glycol. Read as 4 m3 per hour, it would
  be 42.35 mol each per mol of glycol (scripts/balance.py); this reading is ours. It is plausible,
  not proven: 42.35 lies within the source's general 10-100 mol ammonia per mol diol, and 4
  m3(S.T.P.)/h over 1 l of catalyst is about 900 effective volumes per volume and hour at 8 bar and
  210 C, within the source's 100-1000 (if that range means the volume at reaction conditions). No
  independent source for the ratio was found (O-7). The loop gas, K-101's power (P2) and the loop's
  heat exchange scale roughly with it; the stoichiometric feeds do not.
- The main reaction (C4H10O3 + NH3 -> C4H9NO + 2 H2O) takes no hydrogen net: what the
  dehydrogenation gives, the hydrogenation takes back. The hydrogen keeps the catalyst active.
- 2-Methoxyethanol: SRC-4 describes a decarbonylation of the glycol. The carbon monoxide is
  ASSUMED methanated over the nickel, the only net hydrogen use of the reactor (2 mol per mol)
  and the source of the methane in the loop. If the carbon monoxide survived instead, the reactor
  would make hydrogen, and the purge would hold carbon monoxide.
- The bed is adiabatic: 110 kW of reaction heat warm the large gas flow by 8 K, within the 10-20 K
  span SRC-1 wants, so the inlet is 475 K (scripts/balance.py).
Assumptions: the feed ratios (above); the 98 % is the source's limit ("less than 2 %" left); the 4 wt% of intermediates
split 1:3 into aminodiglycol and morpholinyl compounds, the latter lumped as
2-(2-morpholinoethoxy)ethanol (MDEG); a laboratory bed's once-through split holds with recycled
intermediates, 7 mol% methane and some water in the feed. No kinetics: the bed (7.3 m3) is scaled
from the source's glycol load.

## D-005 Aminodiglycol is an intermediate, recycled (2026-12-24)
Decision: 2-(2-aminoethoxy)ethanol is not sold. With the unconverted glycol and the
morpholinyl compounds it leaves with C-103's bottoms and returns to the reactor; its conversion
there is 97 % per pass (after SRC-3, another catalyst) and the morpholinyl compounds' 50 %
(ASSUMED).
Reason: it is the open-chain step on the way to the ring, and at 98 % conversion it is about 1 wt%
of the organics, too little for a column and a product of its own; SRC-1 recycles the
intermediates. As a co-product it belongs to the high-pressure, partial-conversion route
(D-001). There is therefore one product and no allocation.
Result: 95.7 mol% of the fresh glycol becomes product morpholine, against the source's
selectivity of about 95 % with recycle. The agreement is partly built in: the split comes from
the same patent; the recycle and the losses do not.

## D-006 Loop gas, purge and ammonia recovery (2026-12-24)
Decision: the effluent is condensed to 313 K; V-101 (750 kPa(a)) returns the gas. The split of
V-101 is a flash (scripts/balance.py): ammonia over water by Peng-Robinson, over the organics by
Raoult's law, averaged by the liquid's composition; the flowsheet's rounded split agrees with it
within 0.007 of each component's fraction. 0.5 % of the gas is purged (ASSUMED), which holds the
methane at 7 mol% of the loop; A-101, cooled, washes 99 % of the purge's ammonia out with 150
kg/h of water (ASSUMED). C-101 at 800 kPa(a) distils the dissolved ammonia off with a partial
condenser at 318 K; the vapour goes straight to K-101's suction.
Ammonia: 14.53 kmol/h fed for 14.42 in the product; 0.11 lost (residue 0.061, purge 0.031, water
0.013, morpholine in the water 0.007).
Hydrogen: 4.28 kmol/h fed: 3.25 leave with the purge, 1.03 with the side reaction to
2-methoxyethanol and methane. The hydrogen dissolved in the crude (0.07 kmol/h, ASSUMED split)
returns with C-101's vapour, so solubility loses none.
Reflux: C-101's pinch reflux at the feed is about 0.06 (scripts/columns.py, the organics taken as
water); 0.2 is chosen (ASSUMED).
Rejected: an adiabatic scrubber with less water (its liquor would boil at that ammonia content,
a first run of this design); condensing the ammonia at C-101's top (needs about 1.7 MPa(a) for
cooling water, a hotter bottom and an evaporator afterwards).
Assumptions: a loop pressure drop of 180 kPa, ASSUMED; it sets K-101's 312 kW and thereby almost
all the electricity.

## D-007 Water removal and morpholine distillation (2026-12-24)
Decision: C-102 at atmospheric pressure, 56 theoretical stages (SRC-2), feed on stage 14, reflux
4.0: all the water overhead with 88 % of the 2-methoxyethanol and 0.05 % of the morpholine. C-103
at 10 kPa(a), 8 theoretical stages and reflux 0.5 (ASSUMED): 99.5 % of the morpholine overhead,
the glycol and the intermediates at the bottom, of which 10 % are purged (ASSUMED).
Basis (scripts/columns.py): at reflux 4.0 the stage-by-stage column takes 89.9 % of the
2-methoxyethanol and 0.008 % of the morpholine overhead, so the flowsheet's split is on the safe
side. The minimum reflux, taken as the lowest that makes that split with 200 stages, is 3.0 (1.35
for water over morpholine alone); on the 56 stages the lowest is 3.4. C-103: Underwood's minimum
reflux is 0.014 and Fenske's minimum 2.8 stages, at a relative volatility of 63 of morpholine
over aminodiglycol.
Product: 99.61 wt% morpholine, 0.37 wt% 2-methoxyethanol, 0.011 wt% water, within the grade of
SRC-2 (99.5; 0.5; 0.05). The 2-methoxyethanol boils 4 K below morpholine and has to leave with the
water; its removal, not the water, sets C-102's reflux and so most of the steam. At reflux 3 the
model takes 86.5 % overhead and the grade is still met, with less margin.
Rejected: direct steam into C-102 (SRC-5) and a further column for the 2-methoxyethanol (SRC-6):
more steam or more equipment than the grade needs here.
Assumptions: sharp splits of the heavies; the light by-products of a real crude
(N-alkylmorpholines, SRC-5) are not modelled (O-2).

## D-008 Property model of water and morpholine (2026-12-24)
Decision: C-102 is calculated with NRTL: water/morpholine from one published parameter set
(ChemSep, in thermo), water/2-methoxyethanol fitted to the azeotrope of SRC-7,
2-methoxyethanol/morpholine and the heavies ideal (ASSUMED), ideal vapour.
Evidence (scripts/columns.py prints it):
- no azeotrope: the relative volatility of water over morpholine stays between 2.1 and 5.2 at 1
  atm. SRC-2's atmospheric water column with water-free bottoms needs the same;
- morpholine dilute in boiling water: K relative to water 0.44; the distribution ratio reported
  for boilers is about 0.4 (SRC-8, not read directly) and Henry's-law data extrapolated from 298 K
  give 0.53 (SRC-10);
- SRC-5, Example 1: for the reported 3.68 % water in the bottoms the model gives 0.060 %
  2-methoxyethanol with 12 stages and 0.035 % with 18 (reported 0.06 %) and 118 C (reported 115
  C). The source does not state its stage number, so this shows consistency, not a proof.
Limit: no measured VLE data set was read; a confirmation is open (O-1).

## D-009 Heat and power (2026-12-24)
Decision: every duty and power, and the temperatures of the mixed and exchanged streams, come
from scripts/balance.py on one basis: ideal gas at 298.15 K, liquids as the gas less the heat of
vaporization plus a constant liquid heat capacity. The plant's energy balance closes within 1 kW
of 3.8 MW.
- E-102 heats the loop gas to 463 K, 20 K below the effluent; E-101 superheats it with HP steam to
  507 K; the glycol is sprayed in behind E-101 and evaporates (the mixture is 29 K above its dew
  point). Spraying it ahead of E-101 would leave the gas below its dew point.
- Reactor heat 110 kW, not removed: it warms the gas (D-004).
- Per kg of product: HP steam 0.49, MP steam 0.49, LP steam 1.63 kWh; cooling water 3.04 kWh;
  electricity 0.26 kWh. C-102 takes 63 % of the steam.
Assumptions: no mixing or solution heat; efficiencies 0.65 (pumps), 0.75 (compressor), 0.95
(drives); 15 kW for column and vacuum pumps; steam at 4000, 1500 and 500 kPa(a); cooling water
25/35 C. Heat integration only by E-102. Duties +/-30 % at best.

## D-010 Hazards (2026-12-24)
Decision: screened with `cheme process reactor-hazards`: the amination alone (all glycol) warms
the bed adiabatically by 7 K; the ether cleavage with methanation (R4) by 35 K, MTSR 510 K, below
the limit of 523 K taken from the upper end of SRC-1's range (ASSUMED as the process limit). The
large gas flow is the moderator: a loss of gas flow with glycol still fed is the case to protect
against. The screen has no decomposition temperature (TD24): no calorimetry was found.
Other hazards, for a HAZOP: hydrogen and ammonia (toxic) at 0.8 to 1.1 MPa; morpholine
(flammable, corrosive to skin); 2-methoxyethanol (toxic for reproduction) in the reaction water;
morpholine with nitrite or nitrogen oxides forms N-nitrosomorpholine, a carcinogen, so nitrite
inhibitors and NOx-bearing gases stay away from it; the reduced catalyst is pyrophoric.

## D-011 Preliminary gate-to-gate LCI (2026-12-24)
Decision: per kg of morpholine product, one product, no allocation (D-005). In the Atlas LCI
lca/mappings.yaml links the glycol to ethylene-glycol-1 (product DEG), the ammonia to ammonia-1,
the hydrogen to hydrogen-1, the steam as heat, the scrubber water to deionised water; the purge
gas (39.6 wt% carbon, mostly hydrogen by volume) to thermal oxidation and the residue (51.3 wt%
carbon) to incineration, each at the nearest carbon level (ADR 0054); the reaction water to
treatment by mass. Electricity and cooling water by the shared mapping.
Known understatement: the reaction water holds 4.8 wt% 2-methoxyethanol, far more organic load
than the average waste water of that entry; its aeration energy and fossil CO2 (about 0.05 kg per
kg of product if all its carbon is oxidised) are not counted (O-4).
Gap: the catalyst (no open life or recipe quantity); cut off: fugitive losses, tank breathing,
catalyst reduction and replacement.

## D-012 DWSIM: what it covers and what not (2026-12-24)
Decision: DWSIM 9.0.5 with Peng-Robinson runs the gas side of the loop: X-101, the junctions, K-101,
the cold side of E-102 and E-101 (process/simulation.yaml, run in process/simulation-run.json). It
converged. Against scripts/balance.py: K-101 307 kW and 312 kW, E-102 1828 kW and 1799 kW, E-101
625 kW and 619 kW, within 2 %. `cheme process simulate --check` keeps listing the first two as
deviations from the typed duties; the script's values stay, so that all duties share one basis.
Not simulated, and why:
- M-101, the glycol spray, R-101, E-102's hot side, E-103, V-101, C-101, C-102, C-103, X-102:
  their streams hold morpholine as a liquid with water, or MDEG. DWSIM's databases have neither
  morpholine, 2-methoxyethanol nor MDEG, and core admits a compound registered from its constants
  only with a cubic equation of state, not with NRTL. A cubic equation without fitted parameters
  does not describe water/morpholine, so a converged column would mean nothing;
- A-101: ammonia absorbed in water, an electrolyte.
Independent check of the main duties by hand, latent heats only (water 40.7, morpholine 39
kJ/mol, rounded; not the script's functions): C-102's condenser, 5 x 38.3 kmol/h x 40.7 MJ/kmol /
3600 = 2.17 MW, with 0.05 MW of distillate cooling 2.22 MW (script 2.21); C-103's, 1.5 x 14.5 x
39 / 3600 = 0.24 MW with 0.02 MW of cooling 0.26 MW (script 0.27); K-101, ideal gas with a mean
heat capacity of 33 kJ/(kmol K): 1391 kmol/h x 33 x 313.3 x (1.24^0.252 - 1) / 3600 / 0.75 / 0.95 =
312 kW (script 312). The column's split is checked by scripts/columns.py (D-007).

## ASSUMED values (summary)

1. Capacity and 8000 h/a (D-002); pure feeds and their conditions (D-003).
2. 42.35 mol each of ammonia and hydrogen per mol of glycol at the reactor inlet; 98 % glycol conversion; intermediates 1:3; MDEG as their stand-in; methanation (D-004).
3. Conversion of the recycled intermediates (D-005).
4. Purge 0.5 %; dissolved hydrogen 0.01 % and methane 0.03 %; scrubber water and capture (D-006).
5. C-101's split, 800 kPa(a), reflux 0.2; loop pressure drop (D-006).
6. C-103's split, stages, reflux and pressures; residue purge 10 % (D-007).
7. 2-Methoxyethanol/morpholine and the heavies ideal in NRTL (D-008).
8. MDEG's boiling point, heat of vaporization, heat capacity and formation enthalpy, estimates
   (process/materials.yaml, scripts/balance.py).
9. Efficiencies, steam and cooling-water levels, 15 kW of pumps, no mixing heat (D-009).
10. Hazard limit 523 K (D-010); 20 a service life (lca/lca.yaml).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S4, S5, every flow and composition | propagate: specs, conversions, separators, tears | reactions, splits, targets |
| Q1 to Q10, P1 to P3, temperatures of S2, S3, S6, S7, S9, S10, S12, S18, S23, S25, S27, S28 | scripts/balance.py | any stream (rerun the script after propagate) |
| V-101's split | checked by scripts/balance.py | S13, temperature, pressure |
| C-102's split, minimum refluxes | checked by scripts/columns.py | S23, S25 |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core limits hit

- **L-1** DWSIM through core: a user-defined compound only with cubic equations of state, so an
  NRTL column with a compound outside DWSIM's databases cannot run (D-012).
- **L-2** No benchmarked property package for ammonia, water, morpholine and glycols; mixing heats
  are missing from the duties (D-009).
- **L-3** A two-sided exchanger is drawn as two steps joined by an energy stream (E-102).

## Open inputs

- O-1 A measured water/morpholine and 2-methoxyethanol/morpholine VLE data set (D-008).
- O-2 The minor by-products of a real crude (N-alkylmorpholines) and their purge (D-007).
- O-3 Catalyst life, reduction and the fate of the cleaved carbon (CO or methane) (D-004).
- O-4 Treatment of the reaction water: recovery of the 2-methoxyethanol, or its real burden (D-011).
- O-5 Heat integration: C-102's condenser and the effluent below 360 K go to cooling water (D-009).
- O-6 A plant's specific consumptions, to bind the benchmarks.
- O-7 A source for the ammonia and hydrogen ratios at the reactor inlet; a sensitivity case (D-004).
