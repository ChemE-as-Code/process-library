# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/*.yaml` with their provenance; this file keeps the reasons. Issue:
process-library#911. Concept stage, unreviewed. MCA is monochloroacetic acid, DCA dichloroacetic
acid.

## Source register

Only open sources are used: patents (read on Google Patents, 2026-12-23), one trade-journal
article, one contractor's web page, a public-domain table and open Python packages. The issue names an
Ullmann article; it was not read and nothing is taken from it. No licensed database was used.

| id | source | used for |
|---|---|---|
| SRC-1 | US 10,494,325 B2 (PCC MCAA, 2019), <https://patents.google.com/patent/US10494325B2/en> | chlorination conditions (100 to 130 degC, 0 to 1 bar gauge, examples at 118 to 120.5 degC), about 4 mol% catalyst, full conversion of the chlorine, off-gas condensed at 35 degC or below, HCl left in the crude, vacuum column for the catalyst (D-004, D-006) |
| SRC-2 | US 10,538,474 B2 (PCC MCAA, 2020), <https://patents.google.com/patent/US10538474B2/en> | crude composition (Example 1), hydrolysis of the acid chlorides with a small excess of water, nature and amount of the heavies, two vacuum distillations, the DCA most uses accept (D-004, D-006, D-007, D-009) |
| SRC-3 | US 9,505,693 B2 (Akzo Nobel, 2016), <https://patents.google.com/patent/US9505693B2/en> | hydrodechlorination in a trickle bed: catalyst, temperature, pressure, hydrogen ratio, loading and DCA conversion of Example 2; MCA and DCA cannot be distilled apart (D-007) |
| SRC-4 | US 10,155,714 B2, <https://patents.google.com/patent/US10155714B2/en> | cross-check of the heavies and of the hydrogenation conditions (D-007) |
| SRC-5 | US 5,414,116 A (Elf Atochem, 1995), <https://patents.google.com/patent/US5414116A/en> | over-reduction of MCA to acetic acid, "reversion" 1.4 to 3.4 (D-007) |
| SRC-6 | US 4,281,184 A (1981), <https://patents.google.com/patent/US4281184A/en> | acetyl chloride from acetic anhydride and the off-gas below 35 degC, cold acetic acid scrubbing, gas composition at 35 degC (D-004, D-005) |
| SRC-7 | WO 2013/057125 A1, <https://patents.google.com/patent/WO2013057125A1/en> | light-ends and heavy-ends columns after the hydrogenation (D-009) |
| SRC-8 | CN 104058947 A (2014), <https://patents.google.com/patent/CN104058947A/en> | light ends recycled to the chlorination; 2 to 5 % of the MCA over-hydrogenated (D-007, D-009) |
| SRC-9 | Bell, C. et al.: chemicals 1.5.2 and thermo 0.6.1 (MIT), <https://github.com/CalebBell/chemicals> | formation enthalpies, heat capacities, vapour pressures, heats of vaporization, single values with the package named (library ADR 0037) (D-010) |
| SRC-10 | Wagman, D. D. et al. (1982), The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11 Suppl. 2, <https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf> | heats of solution of HCl, as benzyl-chloride-1 uses them (D-008) |
| SRC-11 | Luo Yan, China Chemical Industry News (weekly) 2018 no. 13, 2 July 2018, <https://www.chemnews.com.cn/c/2018-07-02/583614.shtml> (Chinese) | consumptions of the anhydride and the sulfur route per tonne, benchmark only (D-012) |
| SRC-12 | Dalian Tianbang engineering, web page of its anhydride-route package, 2016, <http://www.xn--rss440k.cn/engineeringc.php?type=jstg&id=17> (Chinese) | consumptions and steam per tonne, cross-check only (D-012) |
| SRC-13 | the library's acetic-acid-1, acetic-anhydride-1, chlor-alkali-1 and hydrogen-1 | feed compositions and states, LCI links (D-003, D-011) |

## D-001 Route and boundary (2026-12-23)

Decision: continuous chlorination of acetic acid in the liquid with acid chlorides as catalyst,
hydrodechlorination of the DCA on palladium, and vacuum distillation. The boundary runs from acetic
acid, acetic anhydride, chlorine, hydrogen and demineralised water to the 75 wt% MCA solution
and 32 wt% hydrochloric acid at the plant gate.

Reason: SRC-11 calls the continuous anhydride-catalysed chlorination with hydrogenation on
palladium the main process worldwide; SRC-1 to SRC-3 give consistent open examples of
its sections.

Variants not covered: melt or solution crystallisation instead of the hydrogenation (the DCA
then leaves with a mother liquor); the hydrolysis of trichloroethylene; sulfur as catalyst; the
sale of DCA or trichloroacetic acid; reactive distillation (US 7,135,597 B2).

## D-002 Capacity, product and operating hours (2026-12-23)

Decision: 30 kt/a of 100 % MCA (3.75 t/h in 8000 h) sold as 40 kt/a of 75 wt% solution (5 t/h),
all ASSUMED. The functional unit is 1 kg of solution.

Reason: glycine-1 buys the 75 wt% solution, 2.2 t/h at 323 K and 300 kPa(a); the same strength
and state let its feed link kg for kg. The size is a normalisation basis larger than that need.
Consumptions in this file are per kg of 100 % MCA unless they say "of solution" (factor 0.75).

Rejected: molten or flaked acid as the product (it would need a hand-scaled link).

## D-003 Feeds (2026-12-23)

Decision: the feeds are the products of the library's producers at their states: acetic acid with
0.069 wt% water, anhydride of 99.5 wt%, chlorine with 0.81 wt% oxygen, hydrogen taken as pure
(its 0.1 mol% nitrogen left out; the 5 % loop purge would remove it). Demineralised water at 298 K.

Reason: the LCI links count the same material. The chlorine's oxygen is the only inert and leaves
with the tail gas.

## D-004 Chlorination (2026-12-23)

Decision: R-101 at 392 K and 130 kPa(a), a boiling bubble column cooled by its own vapour in E-101.
The chlorine feed is set so that the crude holds 68 wt% MCA; per kmol of chlorine converted
0.9134 kmol of MCA and 0.0433 kmol of DCA remain; 99.9 % of the chlorine reacts. The crude then
holds 23.5 wt% acetic acid, 4.3 wt% DCA and 4 mol% acid chlorides.

Reason: SRC-2 Example 1 reports 68 wt% MCA with 4.5 wt% DCA; temperature, pressure, catalyst share
and full chlorine conversion follow SRC-1. The gas leaves at 308 K with the acid chloride and
acetic acid of SRC-6's analysis at 35 degC and leaves 0.4 wt% of HCl in the crude (SRC-1);
scripts/balance.py checks these three shares.

Assumptions: the product distribution is one example's, not kinetics. All acid chlorides
(acetyl and chloroacetyl chloride) count as acetyl chloride: this shifts a little chlorine
between lumps but conserves every element. Trichloroacetic acid is not modelled; SRC-3 and SRC-5
report traces to small amounts, which the hydrogenation also converts.

Rejected: a kinetic reactor model (no open rate data with their catalyst dependence read, I-01).

## D-005 Off-gas scrubbing and catalyst make-up (2026-12-23)

Decision: the whole fresh acetic acid, with the make-up acetic anhydride in it, washes the off-gas in
C-101 at 293 K. The anhydride reacts completely with HCl to acetyl chloride and acetic acid; all
acid chloride returns with the liquor; the gas leaves saturated with acetic acid. The anhydride
feed is set for 4 mol% acid chlorides in the crude.

Reason: SRC-6 describes this column and finds no acetyl chloride in the gas after it. Chilled
water replaces the brine other plants use; 293 K is 3 K above the melting point of acetic
acid, a freezing risk the pumparound must manage (I-05). In V-102 the water of the acetic acid
feed and of the light ends destroys acid chloride, which the anhydride make-up replaces: 0.0137 kg
of anhydride per kg of MCA, inside the 0.01 to 0.03 t/t SRC-8 gives for plants with a catalyst column.

Assumptions: complete reactions; HCl dissolved in the liquor left out. The model has two steps
for C-101: the reaction (C101) and the phase contact (C101S), which carries the cooler's duty.

## D-006 Catalyst column and hydrolysis (2026-12-23)

Decision: C-102 at 50 kPa(a) returns 95 % of the acid chlorides and 25 % of the acetic acid to V-102
(ASSUMED split); R-102 destroys the rest with water, 0.10 wt% of which stays in excess.

Reason: SRC-1's example runs at 0.5 bar(a) with a similar distillate; at the 20 kPa(a) first
tried the overhead boiled at 308 K, too cold for cooling water. SRC-2 shows that acid chlorides and
anhydrides reaching the palladium make heavies, and that a small excess of water with about 1 h at
120 degC removes them.

## D-007 Hydrodechlorination (2026-12-23)

Decision: R-201, an adiabatic trickle bed of 1 wt% palladium on carbon, inlet 418 K, about
350 kPa(a), hydrogen at 3.72 mol per mol of DCA, 97.5 % of the DCA converted. Per kmol of DCA
converted: 0.5 kmol of acetic acid by over-hydrogenation and 0.05 kmol of heavies.

Reason: MCA and DCA boil 4 K apart, so the DCA must be converted (SRC-3). Catalyst, ratio,
conversion (4.1 to 0.11 wt%) and loading are SRC-3 Example 2. The 0.5 is a reversion of
1.5, near the lower end of SRC-5's 1.4 to 3.4, and equals 2.3 % of the MCA (SRC-8: 2 to 5 %). The
heavies give a residue of 0.0077 kg per kg of MCA, between the 0.0055 and 0.01 of SRC-2's better
examples; both are ASSUMED.

The outlet, 432 K, is the adiabatic temperature with the acids that evaporate into the hydrogen
(scripts/balance.py); SRC-3's example ran at 444 K. The hydrogen loop: 60 % of the HCl flashed in V-201
(ASSUMED), the gas scrubbed with the water of the hydrochloric acid, 5 % purged (ASSUMED).

Catalyst: 13.8 m3 at 360 kg/h per m3 (SRC-3 Example 2), 0.5 t/m3 and a life of 2 years, both
ASSUMED: no open catalyst life was read (I-02).

Product quality: 0.157 wt% DCA in the acid (0.118 wt% in the solution). SRC-2 names 100 to
500 ppm for most uses, so this is a technical grade; glycine-1 does not model the impurity. A
purer grade needs about 99.5 % conversion or a crystallisation (I-02).

## D-008 Hydrochloric acid and tail gas (2026-12-23)

Decision: the HCl of S10 and the weak acid of A-201 leave as 32 wt% hydrochloric acid
(ASSUMED grade), 1.386 kg per kg of MCA. The tail gas (oxygen, 3 kg/h of chlorine, HCl) goes to a
caustic vent scrubber outside the flowsheet; its caustic, 4.8 kg/h of NaOH with 10 % excess
(ASSUMED), is counted in the LCI.

The acid holds 0.79 wt% acetic acid, all that the gas carries at 293 K, 1.7 % of the acetyl fed.
That is a loss and may be too much for some buyers; a colder condenser would halve it (I-05).

Check: 53.2 % of the chlorine fed leaves in the hydrochloric acid, 46.4 % in the product, 0.3 % in the
heavies, 0.1 % in the tail gas. The stoichiometric 0.3859 kg of HCl per kg of MCA becomes 0.443
because every DCA made and reduced, and every MCA over-hydrogenated, gives one more HCl.

## D-009 Distillation, dilution and heavies (2026-12-23)

Decision: C-301 (10 kPa(a)) takes acetic acid, water and HCl overhead to V-102; C-302 (6 kPa(a))
distils the MCA from the heavies; splits ASSUMED. The bottoms stay near 403 K, heated by LP steam
at 421 K. The residue, 52 wt% MCA (about half in SRC-2's examples), goes to incineration.
C-302 condenses on tempered water, because MCA freezes at 335.7 K. The molten acid is diluted to
75 wt%.

Reflux: 1.3 times Underwood's minimum with all components, at least 0.3 (ASSUMED).

| column | minimum reflux | reflux used |
|---|---|---|
| C-102 | 0.11 | 0.30 |
| C-301 | 0.11 | 0.30 |
| C-302 | 0.00 (from a non-volatile heavy) | 0.30 |

The floor sets all three, so the steam rests on it: each 0.1 of reflux in C-302 adds about 53 kW.
Stages are not set (no column model, L-1). The heat of mixing of the dilution is left out.

## D-010 Heat, power and property basis (2026-12-23)

Q1 (1.0 MW) is core's conversion-step duty and P1 core's compressor duty; every other duty comes
from scripts/balance.py (library ADR 0027) on constant liquid heat capacities, Raoult's law and
ideal gases. HCl's heat of solution is SRC-10's.

| service | kWh per kg MCA |
|---|---|
| LP steam (Q4, Q9, Q11) | 0.263 |
| cooling water (Q1, Q2, Q5, Q7, Q8, Q10, Q12, Q13) | 0.783 |
| chilled water (Q3) | 0.017 |
| electricity (P1; P2: three vacuum pumps of 15 kW, ASSUMED, and liquid pumps) | 0.014 |

**Steam and electricity are lower bounds**: heat losses, tracing against freezing (acetic acid at
290 K, MCA at 336 K), tank heating, ejectors, tempered-water and scrubber pumps and
lighting are not counted (I-03). The chlorinator's 1.0 MW at 392 K goes to cooling water; it could
drive C-301 (I-04).

No DWSIM run: core has no property package for carboxylic acids that associate in the vapour
with acid chlorides and HCl, and refuses electrolytes in the simulation (`cheme process methods`), so
the hydrochloric acid cannot be simulated. No model was forced on the plant.

## D-011 Preliminary gate-to-gate LCI and allocation (2026-12-23)

Links (lca/mappings.yaml): acetic acid to acetic-acid-1, anhydride to acetic-anhydride-1, chlorine
and the vent's caustic to chlor-alkali-1 (the caustic through the shared entry), hydrogen to
hydrogen-1; steam as heat; water, wastes and catalyst to shared entries. The catalyst's
palladium (0.86 mg per kg of solution) and carbon are counted separately, because the shared
Pd/C entry holds 0.5 wt% palladium; the recovered palladium is not credited.

Allocation: all burdens on the MCA, none on the hydrochloric acid. docs/system-model.md section 2 would
compare prices, which the registry does not hold; hydrochloric acid is far cheaper per kg, so
economic allocation would give it a few per cent. 0 is conservative for the MCA and follows
benzoyl-chloride-1, benzyl-chloride-1 and allyl-chloride-1. Substitution credits are not part of
the cut-off database.

Not estimated: fugitive losses, tank breathing, the vacuum pumps' exhaust, traces after the caustic scrubber,
nitrogen, infrastructure. No exchange of this process is an unlinked gap in the Atlas build.

## D-012 Results, cross-checks and the Tier-0 estimate (2026-12-23)

Consumptions, kg per kg of MCA:

| | stoichiometry | this design | SRC-11 anhydride / sulfur | SRC-12 | Tier-0 estimate |
|---|---|---|---|---|---|
| acetic acid | 0.6355 | 0.638 | 0.7 / 0.8 | 0.680 | 0.6355 |
| acetic anhydride | 0 | 0.0137 | 0.07 / 0 | 0.060 | 0 |
| chlorine (Cl2) | 0.7503 | 0.811 | 0.9 / 1.0 | 0.900 | 0.7503 |

- **Acetic acid** is only 0.4 % above stoichiometry because the anhydride brings acetyl groups
  too. Counted together, 0.653 kg of acetic acid equivalent enters and 97.3 % of it ends as MCA:
  1.7 % leaves in the hydrochloric acid, 0.8 % in the heavies, 0.2 % as impurities of the product.
- **Chlorine**: the excess of 0.060 kg is DCA made and reduced again (0.035), MCA
  over-hydrogenated (0.017), the heavies (0.006) and the rest in the tail gas and as DCA (0.002).
- **The design is optimistic.** It lies 6 to 10 % below the plant figures (SRC-11 and SRC-12
  describe the same route). It counts no start-up, cleaning, storage or off-specification losses,
  and rests on the best open examples. SRC-12 also states about 2 t of steam per tonne, against 0.45 t
  here.

Climate change (Atlas build with the open background, IPCC AR6 GWP100, electricity at the default
site): **0.91 kg CO2-eq per kg of solution, 1.21 per kg of 100 % MCA**. Acetic acid gives 52 %,
chlorine 37 %, steam 6 %, the anhydride 2 %, hydrogen 1 %, everything else 2 %. With SRC-11's
anhydride-route consumptions it would be 1.06 and with 2 t of steam per tonne as well 1.25 kg per
kg of solution: a span of the design's optimism, not an uncertainty analysis.

The library's Tier-0 estimate `chloroacetic-acid-acetic-acid-chlorination`
(lci/open/chemicals-feeds-c1.yaml) gives 1.39 per kg of 100 % MCA, 0.18 more. It takes both
feeds at stoichiometry (0.03 less chlorine burden than here, and no anhydride or hydrogen, 0.04) but
ASSUMES 1.0 kWh of steam heat and 0.2 kWh of electricity per kg, against 0.263 and 0.014 here (0.27
more). Its energy may be nearer to a real plant than this design's lower bound.

## D-013 Hazards (2026-12-23)

- **MCA**: toxic by skin contact, inhalation and swallowing, and corrosive; skin exposure can be fatal.
  Closed handling, full protection, a skin-exposure emergency plan. It freezes at 336 K: a frozen line
  that is thawed can release it.
- **Chlorine**: toxic, oxidising gas, 3.1 t/h. Chlorine trip on loss of cooling, on high
  temperature and on chlorine in the off-gas; caustic scrubber with its own supply. It must not meet
  the hydrogen: the two off-gas systems are kept apart (S31 and S28), and their mixture can explode.
- **Hydrogen** at 0.4 MPa with corrosive acid at 432 K: embrittlement and leaks to be studied.
- **Acetyl chloride and acetic anhydride** react violently with water, releasing HCl and heat; water enters only
  after C-102, and V-102 receives it only in traces. A reversed flow of water from R-102 is a
  case for the HAZOP.
- **HCl and hydrochloric acid**: toxic and corrosive; no plain steel in wet service.
- **Heat**: the chlorination releases 1.0 MW, removed by boiling; loss of cooling water is
  the relief case.
- **Materials**: glass-lined steel, tantalum, graphite and fluoropolymers, ASSUMED.

No thermal screening was run: there is no open rate for it (I-01).

## Method and dependency table

| quantity | method | where |
|---|---|---|
| seven feeds | core design specifications (ADR 0070) | flowsheet `specs:` |
| recycles | core tears S13 and S18 (ADR 0060) | flowsheet `tears:` |
| reactors | core conversion steps, patent examples | flowsheet, reactions.yaml |
| Q1, P1, S18's temperature | core (conversion duty, compressor) | flowsheet |
| separators | component splits, ASSUMED; four checked | flowsheet `recovery:`, scripts/balance.py |
| other temperatures and duties | scripts/balance.py | D-006 to D-010 |

## Core limits hit

- L-1: no continuous multicomponent column model for these mixtures: splits, Underwood and an energy
  balance by hand.
- L-2: no property package for associating acids with acid chlorides, nor for aqueous HCl in the
  simulation.
- L-3: propagate gives no adiabatic outlet temperature of mixers and conversion reactors.
- L-4: a continuous absorber has no heat of solution.

## Open items

- I-01: kinetics of the chlorination and of the DCA formation, for R-101's volume and a thermal
  screening.
- I-02: DCA below 500 ppm: conversion, catalyst life and over-hydrogenation from plant or pilot data.
- I-03: the real steam and power demand (SRC-12's 2 t/t) and what it covers.
- I-04: heat of R-101 to C-301 and C-102.
- I-05: colder off-gas condensation against the acetic acid in the hydrochloric acid.
- I-06: open prices of MCA and hydrochloric acid for the allocation.
- I-07: vapour-liquid data of acetic acid, MCA and DCA in place of Raoult's law.
