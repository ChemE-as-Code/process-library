# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Acrylate esters (methyl, ethyl, n-butyl and 2-ethylhexyl acrylate) by acid-catalysed esterification
of acrylic acid with the alcohol, issue ChemE-as-Code/process-library#1104, a continuous
concept-stage entry of the library: design basis, balanced BFD/PFD with core's conversion reactor,
component separators, a mixer, a splitter and two converged recycles, equipment list and a
cradle-to-gate LCI per case. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets, kinetics
and rigorous VLE.

Starting point (2026-12-13): library `main` with the core pin 0168cddc (cheme 1.17.0). Models of
structure and depth: `acrylic-acid-1` (the acid feed and the inhibitor practice), `cumene-1`,
`vinyl-acetate-1` and `methyl-methacrylate-1` (esterification and recycle trains).

## Source register

Facts are restated in our own words; nothing is copied. Patents are used for the facts of their
examples only (operating conditions, ratios, yields, column duties), not for text or drawings.

| id | source | used for |
|---|---|---|
| SRC-1 | US 4 464 229 A (Nippon Shokubai): process for the production of acrylic esters in a liquid-phase resin bed, with a train of a dehydration column, decanter, alcohol recovery, light-ends column, rectifier and a thin-film evaporator on the residue, https://patents.google.com/patent/US4464229A/en | the route and the train (D-001, D-004, D-006 to D-009); bed 60 to 90 degC (80 degC in the examples), alcohol to acid ratio 0.5 to 1.0 in the total feed, overall acid yield 97.5 to 97.8 %, hydroquinone 0.05 wt% on the acid |
| SRC-2 | US 4 280 010 A (Hoechst): process for the preparation of acrylic esters, n-butyl acrylate with a sulfonic or sulfuric acid catalyst, https://patents.google.com/patent/US4280010A/en | the butyl acrylate case: acid conversion 91 %, yield 96.6 to 96.9 %, the thin-film evaporator on the residue at 120 to 180 degC (D-005, D-009) |
| SRC-3 | US 4 280 009 A (Hoechst): preparation of acrylic and methacrylic esters, 2-ethylhexyl and butyl acrylate columns, https://patents.google.com/patent/US4280009A/en | the reflux ratios of the recovery column (3) and the rectifier (0.5), 2-ethylhexyl acrylate yield 96 % on the acid (D-006 to D-008) |
| SRC-4 | US 6 846 948 B2 (Atofina): preparation of butyl acrylate with the by-product butyl 3-butoxypropionate, https://patents.google.com/patent/US6846948B2/en | the nature of the heavy by-products (Michael adducts of the alcohol and the acid to the double bond), D-005 and L-2 |
| SRC-5 | `thermo` and `chemicals` 1.5.2 (open-source packages): CRC, YAWS, ATcT and NIST values for formation enthalpies, ideal-gas heat capacities, liquid heat capacities, heats of vaporisation, molar masses and boiling points of the stable components; Joback estimates (the package's method) for the dimer and 4-methoxyphenol | materials.yaml, reactions.yaml and scripts/ester_balance.py (D-005, D-010) |
| SRC-6 | acrylic-acid-1 of this library (its DESIGN.md D-009): inhibitor and MEHQ practice, product at 99.92 wt% | the acid feed and the stabiliser (D-003, D-009) |
| SRC-7 | `deployments/acrylate-esters.yaml` of this library: eleven sourced records of real acrylate ester units, each with the pages opened | which esters are made with which catalyst at industrial scale, and which share a plant (D-015) |

## D-001 Route, boundary and one plant with four cases (2026-12-13)
Decision: the four esters are made by the same route, the liquid-phase esterification of glacial
acrylic acid with the alcohol over a strongly acidic sulfonic ion-exchange resin in a fixed bed at
353 K, with water removed overhead in a dehydration column, an alcohol recovery column and the
ester purified in a light-ends column and a rectifier (SRC-1). One flowsheet with four CASES
(`butyl`, the default, `methyl`, `ethyl`, `ethylhexyl`): the equipment is the same, the columns
run at the pressure of each ester (D-006), and each case has its own alcohol feed, idle (zero) in
the others. The LCA gives each case's dataset (`cheme assess lca --write --case <case>`).
Reason: the library supports per-case datasets; the four products share the chemistry and the
train, and one plant making one ester at a time (a multi-product campaign plant, ASSUMED for all
four esters, see D-015) is the honest design, not four plants.
Rejected: four separate processes (four copies of one model); reactive distillation with an
entrainer (cyclohexane/azeotropic route, the main alternative of the patents) as the base design:
only the resin-bed route with a dehydration column is modelled, the entrainer variant is not.
Assumptions: the plant's four cases are not simultaneous; the bed and the columns are sized for
the largest flow (2-ethylhexyl acrylate, D-012).
Amendment (2026-12-31): the text first said that industry runs one campaign plant for the four
esters. No source supports that; D-015 gives what the sources show.

## D-002 Capacity, product and operating hours (2026-12-13)
Decision: the acrylic acid feed is the plant's capacity, fixed at 79.2 kmol/h (5707 kg/h) in every
case, so each ester is made at about the same molar rate (77.2 to 77.4 kmol/h): 9918 kg/h
n-butyl acrylate (79 kt/a in 8000 h), 6642 kg/h methyl, 7740 kg/h ethyl and 14 235 kg/h
2-ethylhexyl acrylate. Operating time 8000 h/a ASSUMED.
Reason: the esters are priced and sold per tonne but the plant is limited by the bed and the
columns, which see the same molar loads. Butyl acrylate is the largest of the four and the base
case. The capacity is a given input, not a design specification, so every case closes on the same
acid feed.
Rejected: fixing the ester rate per case (needs four design specs on the acid feed that core
cannot hold across cases, see L-1).
Assumptions: the capacity is ASSUMED, not a plant datum.

## D-003 Feeds (2026-12-13)
Decision: pure glacial acrylic acid (the 0.06 wt% acetic acid and 200 ppm MEHQ of acrylic-acid-1
neglected) at 303 K and pure alcohols (methanol of methanol-1, ethanol of ethanol-1,
2-ethylhexanol of 2-ethylhexanol-1, n-butanol of the shared entry of lci/mappings.yaml, which no
library process makes). The acid is the nominal feed of every case; the alcohol of the case is
fed to hold 0.9 mol per mol of acid at the bed's inlet (D-004).
Reason: a concept model without trace components of the feeds; their effect on the LCI is smaller
than the proxies' uncertainty.
Rejected: waiting for a library n-butanol process (the brief says not to).
Assumptions: purities ASSUMED 100 %.
Amendment (2026-12-13): oxo-butanols-1 joined the library in the same pull request, so feed:ALCB
now links to its n-butanol (product:NBOL, 99.3 wt%, lca/mappings.yaml) instead of the shared
n-butanol entry, as the other alcohols link to their library producers. The 0.3 wt% isobutanol
and 0.4 wt% heavies of that product are neglected like the other feeds' traces.

## D-004 Reaction conditions and the bed (2026-12-13)
Decision: one fixed-bed reactor R-101, isothermal at 353 K and 300 kPa(a), liquid phase. The
bed's feed S3 carries the acid in excess: 0.9 mol alcohol per mol acid at the inlet, SRC-1 claims
0.5 to 1.0 in the total feed. The per-pass conversion of the alcohol, a conversion step of core
keyed on the alcohol, is ASSUMED at 0.80 (methanol), 0.78 (ethanol, n-butanol) and 0.74
(2-ethylhexanol) of the equilibrium-limited reaction, the equilibrium itself not computed. The
bed's duty is core's, from the heats of reaction.
Reason: the unconverted alcohol and acid return in the recycles (D-007), so the overall yield is
set by the by-products (D-005), not by this conversion; the values are in the range the
examples of SRC-1 and SRC-2 report (acid conversions of 91 to 98 % in the whole train).
Rejected: a kinetic resin model (no open kinetics read for these alcohols at the resin's capacity).
Assumptions: conversions ASSUMED; heats of reaction from the package values, see L-3.

## D-005 By-products and yields (2026-12-13)
Decision: all heavy by-products (acrylic acid dimer and the Michael adducts of alcohol and acid
to the double bond, SRC-4) are lumped as acrylic acid dimer (DAA), formed by `2 AA -> DAA` at 1.5 %
of the acid entering the bed. The overall yield of acid to ester comes out at 97.7 % (butyl), 97.4
% (methyl), 97.6 % (ethyl) and 97.5 % (2-ethylhexyl), against 97.5 to 97.8 % (SRC-1) and 96.6 to
96.9 % (SRC-2). Ethers (dibutyl ether, diethyl ether, dimethyl ether), olefins and alkoxy
propionates are not modelled (L-2).
Reason: the dimer accumulates in the bottoms and leaves in the evaporator's residue (D-009), the
sink the patents describe; it sets the yield loss and the heavy waste.
Rejected: a separate alkoxypropionate by-product per alcohol (needs per-alcohol selectivity not
read in an open source).
Assumptions: the dimer fraction is calibrated to the reported yields and is ASSUMED.

## D-006 Dehydration column C-101 and the columns' pressures (2026-12-13)
Decision: C-101 takes the water, the alcohol and the ester overhead; the acid and the heavies
leave in its bottoms (to the splitter, D-009). The component recoveries to the top (ASSUMED)
are 0.995 water, 0.97 methanol, 0.93 ethanol, 0.80 n-butanol, 0.35 2-ethylhexanol, 0.97 methyl, 0.95
ethyl, 0.85 butyl, 0.70 2-ethylhexyl acrylate and 0.0002 acid. Reflux ratio 1 ASSUMED. The columns
run at atmospheric pressure for methyl and ethyl acrylate, at 40, 20 and 10 kPa(a) (C-101, C-102
and C-103/C-104) for butyl acrylate and 13, 8 and 4 kPa(a) for 2-ethylhexyl acrylate, so that the
reboilers stay below the temperature where the ester and the acid polymerise (about 120 degC).
Reason: the recoveries put the water and the light fraction overhead and keep the acid in the
loop; the vacuum for the heavier esters follows the practice of SRC-1 to SRC-3.
Rejected: one pressure for all cases (2-ethylhexyl acrylate boils at 216 degC at atmosphere).
Assumptions: recoveries and pressures ASSUMED; the pressures enter the duties through the top
temperatures of the script (D-010), not through a VLE model (L-4).

## D-007 Decanter D-101, alcohol recovery C-102 and the recycles (2026-12-13)
Decision: the overhead of C-101 splits in the decanter D-101: the aqueous phase goes to C-102,
which returns the alcohol and the azeotrope (S14, S15) and sends the water to treatment (S16, the
wastewater); the organic phase goes to the light-ends column C-103, whose overhead (alcohol,
water, light ester) returns to the bed (S17) and whose bottoms go to the rectifier C-104. The
decanter recoveries to the organic phase are ASSUMED (0.08 water, 0.25 methanol, 0.45 ethanol,
0.85 n-butanol, 0.995 2-ethylhexanol, 0.96 to 0.9995 of the esters, 0.5 of the acid). C-102 runs
at reflux ratio 3 (SRC-3). The recycle loop (bed feed S3, the decanter recycle S15) is torn and
converged by core's Broyden method (10 to 11 iterations, residual below 1e-8 kg/h).
Reason: the loop recovers the alcohol and the acid, so the plant's losses are only the wastewater
(about 0.14 kg per kg ester, with 0.04 wt% alcohol) and the heavy ends.
Rejected: a rigorous liquid-liquid split (no NRTL parameters read for the alcohol-ester-water
systems; the decanter is a component separator, L-4).
Assumptions: all recoveries ASSUMED.

## D-008 Light-ends column C-103 and the rectifier C-104 (2026-12-13)
Decision: C-103 takes the water, the alcohol and a small part of the ester overhead (the
recoveries 0.999 water, 0.9995 alcohol, 0.02 to 0.06 ester, ASSUMED); C-104 takes the product
ester overhead as a distillate at 99.95 wt% or more, with reflux ratio 0.5 (SRC-3, column 12),
and returns its bottoms to the evaporator. The 2-ethylhexyl case is the one that does not reach
99.99 wt%: 0.04 wt% 2-ethylhexanol remains (boiling close to the ester under vacuum).
Reason: the product specification of the design basis follows from these recoveries.
Rejected: a polishing column for 2-ethylhexanol (a more detailed train, open input).
Assumptions: ASSUMED recoveries; no commercial specification quoted (open input).

## D-009 Heavy ends, evaporator and inhibitor (2026-12-13)
Decision: the bottoms of C-101 are split (SP101): 90 % returns to the bed (the acid, the dimer
and the catalyst-bed recycle), 10 % goes with the rectifier's bottoms to the thin-film evaporator
E-102 at 408 K (120 to 180 degC, SRC-2) whose distillate returns to the bed and whose residue (S11,
127 to 160 kg/h: dimer 82 mol %, acid 9 %, ester 6 %, MEHQ 2 %) is incinerated. The process
inhibitor is MEHQ at 0.05 wt% of the acid to C-101 (SRC-1 names hydroquinone at this level and
lists MEHQ and phenothiazine as alternatives; the one inhibitor of this design is MEHQ, as in
acrylic-acid-1), the product stabiliser 15 ppm MEHQ (ASSUMED). Oxygen from a lean-air sparge is
not modelled (L-4).
Reason: the evaporator keeps the dimer, the heavy adducts and the inhibitor's polymer from
building up in the loop; the slip fraction sets the dimer level.
Rejected: cracking the dimer back to acid (an open option, not modelled).
Assumptions: slip 10 %, residue recovery as in the flowsheet; both ASSUMED.

## D-010 Utilities and the balance script (2026-12-13)
Decision: DWSIM (Peng-Robinson, `cheme process simulate`, scope in process/simulation.yaml)
gives the bed's feed preheater E-101: 90.8, 61.8, 71.7 and 137.9 kW in the butyl, methyl, ethyl
and ethylhexyl cases, from the propagated feed S3 with property surrogates for the compounds
DWSIM lacks (acrylates by the nearest esters of its database, 2-ethylhexanol by 1-octanol, the
dimer by n-hexyl acetate, MEHQ by p-cresol); the script's liquid-heat-capacity value was 101.2,
62.8, 74.5 and 163.7 kW (1 to 16 % higher, the surrogates' heat capacities against thermo's own
data). The E-101 duty therefore rests on SURROGATE
properties (no acrylate, 2-ethylhexyl acrylate or dimer is in DWSIM's compound database, and
Peng-Robinson is not qualified for these liquids): it is a +/-15 % estimate, no better than the
script's, and was replaced, not validated, by the simulation. scripts/ester_balance.py computes the other duties core does not give: the reboilers and condensers of the four
columns (the latent heat of the overhead from thermo at the top temperature of each case,
ASSUMED, reflux ratios 1, 3, 2, 0.5; the condenser to 313 K), the evaporator and the lumped
pump and vacuum power (0.006 kWh/kg ester, ASSUMED order of magnitude). It reads the flows from
the flowsheet so a change of a recovery changes the duties; the bed's cooling Q3 is core's (conversion step).
Utilities: LP steam at 450 kPa(a) to the heater, four reboilers and the evaporator, cooling water
at 298 to 308 K, grid electricity (the library default, no voltage). The butyl case takes 0.84 kWh
steam heat, 0.87 kWh of cooling duty and 0.006 kWh electricity per kg of ester.
Reason: the process values are sums of vapour and liquid enthalpy changes on ideal-gas and
pure-liquid data, without heats of mixing.
Rejected: a rigorous DWSIM simulation of the whole flowsheet (L-5).
Assumptions: reflux ratios, top temperatures, the lumped power ASSUMED.

## D-011 LCI and its limits (2026-12-13)
Decision: a cradle-to-gate LCI per kg of ester (lca/lca.yaml, case `butyl`; the other cases by
`--case`). Foreground: the case's feeds, the utilities and the two wastes of the flowsheet.
Background by lca/mappings.yaml: the acid to acrylic-acid-1, methanol to methanol-1, ethanol to
ethanol-1, 2-ethylhexanol to 2-ethylhexanol-1, n-butanol to oxo-butanols-1 (amended 2026-12-13, see D-003), MEHQ to
the shared 4-methoxyphenol entry, steam as heat from steam, electricity by the library default,
cooling water and wastewater by their shared entries, the heavy ends to incineration (c45 level).
The ester is the only product (no co-product): mass allocation is trivial. Excluded: fugitive
leaks, column vents, storage and resin changes (emission_exclusions), construction (no inventory).
Reason: the burden is dominated by the acid and the alcohol (about 0.58 kg of each per kg of
butyl acrylate); the plant itself contributes through steam heat.
Rejected: ecoinvent, GaBi and Carbon Minds values (never used; none were read).
Assumptions: the Atlas build links the producers' datasets, so this result carries their maturity.

## D-012 Equipment sizing basis (2026-12-13)
Decision: the equipment list (19 items) is the PFD's, with the duties of the flowsheet for the
butyl case and the loads of the 2-ethylhexyl case where they are larger; no sizing beyond that.
Reason: concept stage; datasheets belong to the next stage.
Rejected: sizing the columns by a stage calculation (needs VLE, L-4).
Assumptions: the biggest case of each item governs.

## D-013 The Aspen Plus cross-check (2026-12-18)
An Aspen Plus V14 model of the simulated part, the bed's feed preheater E-101
(`process/aspen/acrylate-esters-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`),
was drafted by `cheme process aspen-input` for the butyl case, built with the batch engine and
compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It is one
HEATER (outlet 353.15 K, 50 kPa pressure drop) on the propagated feed S3; everything else stays
outside, as in L-5. Peng-Robinson (PENG-ROB) on both sides.
Only the butyl case is cross-checked. S3's flow and composition are `calculated` (the tear of
`propagate`) and so are not written into the Aspen model: it keeps the butyl feed it was
drafted with, and the methyl, ethyl and ethylhexyl cases cannot be compared with it (core#582).
Hand edits to the draft: the bare formulas of the eight compounds named in its review note are
shared by isomers, so each alias was checked by its normal boiling point and the suffixed one
chosen where Aspen names isomers: acrylic acid `C3H4O2-1` (414.0 K), n-butanol `C4H10O-1` (390.0 K), ethanol
`C2H6O-2` (350.1 K), 2-ethylhexanol `C8H18O-3` (457.6 K), methyl acrylate `C4H6O2-2` (353.8 K)
and n-butyl acrylate by its databank name `N-BUTYL-ACRYLATE` (420.3 K; the bare `C7H12O2`
boils at 500 K, another compound). Ethyl acrylate `C5H8O2` (372.3 K), 2-ethylhexyl acrylate
`C11H20O2` (487.8 K), MEHQ `C7H8O2` (517.3 K) and methanol are the intended compounds. The
dimer DAA (2-carboxyethyl acrylate) has no certain identity in Aspen: the bare `C6H8O4`
resolves to a compound that boils at 477 K and stands for it, as n-hexyl acetate does in DWSIM.
With these Aspen ends with no error and no warning.
Property data compared: the real compounds in Aspen against DWSIM's surrogates (D-010: n-butyl
acetate for butyl acrylate, n-hexyl acetate for the dimer, p-cresol for MEHQ, 1-octanol for
2-ethylhexanol, methyl propionate and methyl methacrylate for the other acrylates); the
pure-component constants of Peng-Robinson are Aspen's databank values and DWSIM's own.
Listed difference (ADR 0113): Q2 (E-101 duty), 97.85 against 90.85 kW (+7.7 %), **property
data** (the liquid heat capacities of the real compounds against the surrogates'), not
**model choice** (one heater, the same outlet temperature and pressure drop) and not
**convention**. The cause is identified: a hand estimate of the feed's liquid heat capacity
(acrylic acid and n-butanol about 85 mol% of it, about 2.3 kJ/kg/K for the mixture) gives about
98 kW at the 8 K rise, and the balance script's thermo values gave 101.2 kW (D-010), both nearer
Aspen than DWSIM. Critical (changes the heater's sizing by 7.7 %): sizing takes Aspen's 97.9 kW,
the more demanding of the two simulators (the script's 101.2 kW is higher still). S4's flow and
composition agree to 1e-8. Open: issue #1949 (`needs:human`); the tracker is #1942.
Amendment (2026-12-26): the other three cases were run in Aspen with inputs that carry each case's S3 by hand
(D-014); the sizing value is the highest of the three values, which for the butyl case is the script's 101.2 kW.

## D-014 E-101 duty in the four cases: Aspen, DWSIM and the script (2026-12-26)
Decision (issue #1949, ADR 0113): the preheater E-101 is sized on the highest of the three
values of each case: Aspen Plus V14, DWSIM (flowsheet Q2) and the balance script (D-010).
The Aspen inputs of the methyl, ethyl and ethylhexyl cases
(`process/aspen/acrylate-esters-1-<case>.inp`, `.bkp`) are hand-made from the butyl input,
because S3 is a calculated tear that the mapping cannot write (core#582): one HEATER E101 on
S3 as the flowsheet gives it for the case (flow, 6-digit mole fractions, 345.15 K, 400 kPa),
outlet 353.15 K with 50 kPa pressure drop, Peng-Robinson, the real compounds of Aspen's
databank with the aliases of D-013 (methyl acrylate, ethyl acrylate, 2-ethylhexyl acrylate,
methanol, ethanol, 2-ethylhexanol, the dimer as in D-013). RATIO_* are ratio specifications of
the alcohol feeds, not operating cases, so they have no run. Each run ended without error or
warning. The `process/simulation.aspen-plus.yaml` mapping still covers the butyl case only; the
three cases are not part of `cheme process crosscheck aspen-plus`.

| case | Aspen (kW) | DWSIM, Q2 (kW) | script (kW) | Aspen vs DWSIM | sizing value (kW) |
|---|---:|---:|---:|---:|---|
| butyl | 97.85 | 90.85 | 101.2 | +7.7 % | 101.2 (script) |
| methyl | 68.76 | 61.80 | 62.8 | +11.3 % | 68.8 (Aspen) |
| ethyl | 79.18 | 71.74 | 74.5 | +10.4 % | 79.2 (Aspen) |
| ethylhexyl | 143.75 | 137.86 | 163.7 | +4.3 % | 163.7 (script) |

Classification (ADR 0113): **property data**. The three values differ by the liquid heat
capacities of their compounds (DWSIM's surrogates, D-010, against the real compounds in Aspen
and thermo's own data and Joback estimates in the script); the model (one liquid HEATER, same
outlet temperature and pressure drop) is the same. Hand check by Aspen's own result: the
heat capacity implied by each duty (duty over mass flow over the 8 K rise) is 2.46 (methyl),
2.44 (ethyl), 2.30 (butyl) and 2.16 kJ/kg/K (ethylhexyl), in the range of liquid organic
acids, alcohols and esters (2 to 2.6 kJ/kg/K, general knowledge, no coefficient set used); the
script's 163.7 kW implies 2.45 kJ/kg/K for the ethylhexyl mixture, 14 % above Aspen's, which
probably comes from its Joback estimate for the dimer and the ester, so the script is the most
conservative value in the butyl and ethylhexyl cases, Aspen in the two light cases.
Critical? No change of sizing: the plant's E-101 is sized on its largest case, ethylhexyl,
and its largest value, the script's 163.7 kW, is the 164 kW of the equipment list; the butyl
note (101 kW) is the script's too. Aspen's values are below it in both. No design record changes.
Flowsheet: the calculated Q2 cells stay DWSIM's (origin simulated); Aspen values are not written
into them.
Rejected: replacing DWSIM's surrogates by user-defined compounds (Joback data). It would
improve the model, but it is not needed to settle the sizing and is not done here.
Assumptions: the feed S3 of each case is the flowsheet's (propagated) one, rounded to six digits.

## D-015 Industrial evidence for the route and the campaign plant (2026-12-31)
Decision (issue #1104): the route, the boundary and all numbers of the four cases stay as they
are. The resin bed is a design choice from a patent for all four esters, not a route shown here to
run in an identified plant, and one campaign plant for all four stays ASSUMED. The evidence is in
`deployments/acrylate-esters.yaml` (SRC-7); no plant there carries `same_route_as`.

| ester | resin catalysis at industrial scale | what the plants opened show |
|---|---|---|
| methyl | likely, not stated: OPEN | Satellite, Jiaxing (80 kt/a): fixed-bed catalytic esterification, with spent ion-exchange resin among the wastes; the report does not say that the resin is the catalyst. Arkema Clear Lake: catalyst not stated |
| ethyl | likely, not stated: OPEN | Satellite, Jiaxing (70 kt/a): the same train and report. Sasol, Sasolburg: catalyst not stated |
| n-butyl (base case) | contradictory: OPEN | Pinghu Petrochemical (300 kt/a): dissolved sulfonic acid in stirred reactors. Hongxin, Zibo: one filing of the operator says resin, a later and more detailed one p-toluenesulfonic acid |
| 2-ethylhexyl | not found: OPEN | BASF Freeport: sulfuric acid. Yilong, Pinghu (50 kt/a): benzenesulfonic acid, batch |

SRC-1 itself exemplifies the resin bed for acrylic acid with methanol and with ethanol only. Its
use for n-butyl and 2-ethylhexyl acrylate in this design is an extension: SRC-2 and SRC-3, from
which this design takes yields, the evaporator and reflux ratios for these esters, both work with a
dissolved sulfuric or organic sulfonic acid, not with a resin bed.
Campaign plant: sources show units shared by two esters, not by all four.
Methyl and ethyl acrylate: Satellite's two units are built to switch (each ran on one ester at
acceptance), Shenyang Paraffin Chemical shared one unit. n-Butyl and 2-ethylhexyl acrylate: Bohai
Petrochemical's unit can switch, Shenyang shared a second unit. Shenyang, which made all four, did
so in two units. Sasol has one plant per ester.
Boundary: confirmed for the resin route (acid and alcohol in, ester, wastewater and heavy ends
out). It does not represent a plant with a dissolved acid catalyst, which adds the catalyst
make-up, its extraction or neutralisation with caustic, and salts of the acid in the wastewater;
the n-butyl and 2-ethylhexyl datasets must not be read as the average or usual industrial plant.
Reason: no source shows an error in a flow, yield or duty of the flowsheet, so no number changes.
The Satellite train (acid column with the acid returned to the bed, alcohol recovery, light-ends
column, vacuum rectifier) agrees with the order of the train here; it removes the alcohol by
extraction with water where this design has a decanter.
Rejected: marking Satellite as the same route from the fixed bed and the spent resin (an
inference, not a statement); marking Hongxin on one of two contradictory filings; splitting the
folder into a light-ester and a heavy-ester process now (the two swing pairs suggest it, but it
needs a sourced dissolved-acid design for the heavy pair, a separate entry).
Assumptions: one plant for four esters; the resin bed for n-butyl and 2-ethylhexyl acrylate.
Not reached, so OPEN: the IARC monographs on NCBI Bookshelf (captcha), the Intratec previews,
ScienceDirect and the DREAL Grand Est page on Arkema Carling (the server refused robots.txt),
and the environmental report of Shandong Lanwan's methyl acrylate unit (HTTP 404).

## Method and dependency table

| what | tool | notes |
|---|---|---|
| feeds, recycles, column splits, bed | `cheme process propagate --fill --case <case>` | conversion step, component separators, mixer, splitter, two tears, four design specs |
| duties, inhibitor flows, top temperatures | scripts/ester_balance.py | liquid and latent heats from thermo; BALANCE_OUTPUT contract (ADR 0027) |
| simulation | `cheme process simulate --fill --case <case>` (DWSIM 9.0.5, Peng-Robinson) | scope: the preheater E101 only; the rest excluded (L-5) |
| LCA | `cheme assess lca --write [--case <case>]` | per-case datasets in lca/datasets/ |

## Core limits hit (each a candidate core issue)
- L-1 Design specifications are not case-keyed in a way that lets one acid-feed spec serve four
  cases: each alcohol has its own feed and spec, idle in the other cases (D-002).
- L-2 No selectivity model: the by-products are one lumped dimer; ethers, olefins and alkoxy
  propionates are not formed (D-005).
- L-3 The heats of reaction scatter with the package's formation enthalpies of the esters
  (methyl acrylate -43.5 kJ/mol, ethyl -30.9, butyl -11.6, 2-ethylhexyl -15.9): the real heat of
  esterification is about -10 to -20 kJ/mol; the bed's duty is a few kW, within the +/-30 % band
  of the whole.
- L-4 No VLE or liquid-liquid model for the alcohol-ester-water systems: the columns and the
  decanter are component separators with ASSUMED recoveries, so the temperatures and reflux
  ratios are inputs.
- L-5 DWSIM covers the preheater only. The feed mixer has nine inlets (a DWSIM mixer takes six),
  the bed is liquid-phase (DWSIM converts a vapour-phase key only, and a liquid reactor needs a
  second, empty vapour outlet stream that `cheme process propagate` does not solve, so the
  cumene-1 pattern cannot be combined with propagate-written flows here), and the columns and
  the decanter would need a qualified model for the water-alcohol-ester systems (no sourced
  interaction parameters). The excluded sections keep their propagated flows and their duties
  from the balance script. Candidate core improvements: a mixer with more inlets, liquid-phase
  conversion in the reactor, a reactor's empty vapour outlet in propagate.
- L-6 (resolved) The library named a product by exchange key, so the methyl, ethyl and
  2-ethylhexyl case datasets would have been exported as n-butyl acrylate. Library ADR 0061 lets a
  process.yaml flow carry `case:`: process.yaml gives `product:PRODUCT` its chemical per case, and
  each `lca/datasets/` file names its own ester. The study's dataset (case butyl) stays the
  default producer of n-butyl acrylate.

## Open inputs
- A source that states the esterification catalyst of an operating plant as an ion-exchange resin,
  per ester; the capacity of a resin-bed plant for n-butyl or 2-ethylhexyl acrylate (D-015).
- A source for one campaign plant making all four esters (D-015).
- Commercial ester specifications (water, acid, inhibitor) to compare with the model's purities.
- An equilibrium or kinetic model of the resin bed, and the by-product selectivities per alcohol.
- A sized vacuum system and the oxygen sparge; the fate of the vents.
- The E-101 duty of the four cases is settled by D-014 (issue #1949); open only: DWSIM's surrogates
  are not replaced by user-defined compounds, and the three hand-made Aspen cases are outside the
  mapping until core#582.
