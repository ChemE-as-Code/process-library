# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Mono-, di- and triethanolamine from ethylene oxide and aqueous ammonia, issue
ChemE-as-Code/process-library#589, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` with the core pin v1.13.0. Core solves a loop with
design specifications and component separators (core ADR 0070) together with tear streams
(ADR 0060), gives a conversion step by its selectivities (series and parallel reactions in one
step), and writes a liquid conversion step's duty on Hess's path (ADR 0059). This entry uses all
of them, so the whole material balance and the reactor's heat are calculated by `cheme process
propagate`. Templates: `vinyl-acetate-1` (structure, source register, balance-output script),
`methylamines-1` (three amines from ammonia, mass allocation). Requires cheme-as-code 1.13
(plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia, PubChem, the data packaged in `chemicals`
and `thermo`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 5 545 757 A (BASF AG, priority DE 44 10 610, 1994-03-26, granted 1996-08-13): Production of ethanolamines, https://patents.google.com/patent/US5545757A/en | description: aqueous ammonia of 60-99.99 wt% (preferably 70-95), molar ratio ammonia to ethylene oxide 1-100 (preferably 4-25), 110-160 C, 50-120 bar, 1-40 min; the reaction mixture kept liquid and single-phase, maximum temperature not above about 150-160 C, product discolouration above 170 C; at 7.6 mol/mol with the ethylene oxide fed at one point the amines are 52.6 wt% MEA, 33.9 wt% DEA and 13.5 wt% TEA, with the ethylene oxide split in two 58.7/30.6/10.7; at 9.6 mol/mol with one feed point 58.7 wt% MEA. Example 1: ammonia solution of 87 wt% NH3, ethylene oxide at 20 C, jacketed tube 1500 m long and 125 mm wide at 90 bar, peak 147 C with one feed point; the excess ammonia and the water removed by distillation or decompression, which the patent calls energy-intensive | read (Google Patents); patent, facts only | D-001, D-004, D-005 |
| SRC-2 | US 9 120 720 B2 (Scientific Design, priority 2013-12-30, granted 2015-09-01): Process for making ethanolamines, https://patents.google.com/patent/US9120720B2/en | ammonia solution of 20-60 % ammonia, NH3:EO 4-12 (preferably 10-12), 30-75 C, 1.0-2.0 MPa, tubular reactors, ethylene oxide conversion nearly complete; the effluent heated to 80-120 C into an ammonia stripper at about 0.45-0.65 MPa (bottoms 80-130 C) taking more than 90 % of the ammonia overhead to an absorber at 0.1-0.6 MPa; two evaporators (0.8-1.2 MPa with 170-190 C bottoms, 0.25-0.5 MPa with 140-160 C), the second's vapour heating the stripper; concentrated amines 35-55 wt%, then drying and refining columns (no conditions given); the split set by the ammonia ratio | read (Google Patents); patent, facts only | D-001, D-005, D-006 |
| SRC-3 | Wikipedia, Ethylene oxide, https://en.wikipedia.org/wiki/Ethylene_oxide; Ethanolamine, https://en.wikipedia.org/wiki/Ethanolamine | ethylene oxide: explosive limits 3-100 %, autoignition 429 C, flash point -20 C, boiling point 10.4 C, H220, H230, H301, H314, H331, H335, H336, H340, H350, H360FD, H372; exothermic decomposition of the vapour; polymerisation catalysed by acids and bases; ethanolamines from ethylene oxide and ammonia, the split by stoichiometry, vacuum distillation; MEA: flash point 85 C (closed cup), melting point 10.3 C, H302, H312, H314, H332, H335, H412, CO2 and H2S scrubbing | read (first 100 000 characters of the ethylene oxide page); CC BY-SA, facts only | D-001, D-009 |
| SRC-4 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT): ideal-gas formation enthalpies (ATcT for ethylene oxide and ammonia, API TDB for MEA, CRC for DEA and TEA), the NIST WebBook liquid formation enthalpy of TEA (-664.2 kJ/mol) as packaged, heats of vaporization (HEOS fits; Morgan-Kobayashi for TEA), liquid heat capacities (HEOS fits; Zabransky spline for TEA), ideal-gas heat capacities (HEOS fits) and vapour pressures (HEOS fits, IAPWS for water, the WebBook Antoine for TEA) | formation enthalpies, kJ/mol (ideal gas): ethylene oxide -52.68, ammonia -45.56, MEA -210.18, DEA -397.10, TEA -558.3; heats of vaporization at 298.15 K: ethylene oxide 24.72, ammonia 19.85, water 43.99, MEA 61.55, DEA 84.04 kJ/mol; the liquid heat capacities and the column bubble points of D-005 to D-007 | open-source packages queried 2026-12-02; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, API TDB, the CRC Handbook, the NIST WebBook, the HEOS reference equations, Zabransky et al.) were not read here. The packaged WebBook liquid enthalpy of MEA (-507.5 kJ/mol) is not used: it would make MEA's heat of vaporization 297 kJ/mol, so it is evidently a wrong entry | materials, reactions, scripts/balance.py, the column temperatures |
| SRC-5 | PubChem (PUG REST), ChEBI (OLS search) | ethylene oxide CID 6354, CHEBI:27561; MEA CID 700, CHEBI:16000; DEA CID 8113, CHEBI:28123; TEA CID 7618, CHEBI:28621; formulas and InChIKeys | read | registry |
| SRC-6 | processes/ammonia-1, ethylene-glycol-1, carbon-capture-1, natural-gas-processing-1 (this library) | ammonia-1's product NH3, anhydrous liquid; ethylene-glycol-1 is a glycols-only EO/EG plant whose ethylene oxide is hydrated in place (no EO product in its chemistry or flowsheet); carbon-capture-1 conditions a high-purity CO2 with TEG (no amine); natural-gas-processing-1 uses MDEA (a different amine, its gap names methylamine and ethylene oxide) | library, internal | D-003, D-010 |
| SRC-7 | US 6 696 610 B2 (BASF SE, priority 2001-09-05): Continuous preparation of monoethanolamine, diethanolamine and triethanolamine, https://patents.google.com/patent/US6696610B2/en | background: a known continuous tubular-reactor process needs an ammonia to ethylene oxide molar feed ratio of 10:1 to reach 60 wt% MEA in the ethanolamines (its own invention, a reactive distillation at 1.3:1, is not used here) | read (Google Patents); patent, facts only | D-004 (independent check of the split) |
| SRC-9 | Ullmann's Encyclopedia of Industrial Chemistry, Ethanolamines and Propanolamines; Kirk-Othmer, Alkanolamines; the kinetic studies of the ethylene oxide-ammonia reaction (Ferrero et al. and later) | - | not read (licensed or not found open); known leads for kinetics, by-products and plant energy | route lead only |

## D-001 Route and boundary (2026-12-02)

Decided: the uncatalysed reaction of ethylene oxide with excess aqueous ammonia in a liquid-full
tubular reactor, at the high ammonia concentration and pressure of BASF's US 5 545 757 A
(SRC-1): 87 wt% ammonia in water, 7.6 mol ammonia per mol of ethylene oxide, 9000 kPa(a). The
reactions run in series, each ethylene oxide adding to the nitrogen of the amine present:
EO + NH3 -> MEA, EO + MEA -> DEA, EO + DEA -> TEA. Work-up: the ammonia distilled off at
pressure and recycled as liquid, the rest stripped at low pressure (SRC-2's stripper pressure)
and recompressed into the pressure column, the water distilled off under vacuum and recycled,
and three vacuum columns for MEA, DEA and TEA. The boundary is the plant gate: ethylene oxide
from outside the library (D-003), ammonia from ammonia-1, demineralised make-up water and
utilities from the site, the column residue and the ammonia vent to the site's treatment.

Rejected:
- **Dilute aqueous ammonia** (20-60 % ammonia, 30-75 C, 1-2 MPa, SRC-2): it removes the heat as
  sensible heat of a large water flow and runs at low pressure, but the water (70-85 % of the
  stripper bottoms) must be evaporated in a multi-effect train, and SRC-2 gives no amine split
  for its ratio. SRC-1 is the open source that ties a ratio to a split, so its process is the
  one the balance can rest on. SRC-2's stripper pressure is used for C-102.
- **Anhydrous ammonia over a solid catalyst** (ion exchangers or zeolites, to raise DEA or MEA
  selectivity): SRC-1 prefers no catalyst; no open process data for a catalysed plant was read.
- **Split ethylene oxide feed** (SRC-1's second feed point, which gives more MEA at the same
  ratio): a design variant; the single feed point is the one with a stated split at a stated
  ratio and keeps the reactor one step (D-004).
- **A DEA recycle to make more TEA, or an MEA recycle to make more DEA**: plants do this to move
  the slate; it would need a sourced split for a recycle-fed reactor. Recorded as an option.

## D-002 Capacity, products and operating hours (2026-12-02)

9787.5 kg/h of ethylene oxide (222.2 kmol/h), which at the split of D-004 makes 12.5 t/h of
ethanolamines: 100 kt/a in 8000 h, ASSUMED, a normalisation basis for the inventory, of the
order of a world-scale single train (not an owner figure). 12.47 t/h leave as products: MEA
6.58 t/h at 99.7 wt% (0.13 wt% water), DEA 4.23 t/h at 99.5 wt%, TEA 1.66 t/h at 99.2 wt%, as
the ASSUMED splits give them (D-007). Commercial TEA is also sold as an 85 % grade with DEA;
that grade is not made here.

## D-003 Feeds (2026-12-02)

**Ethylene oxide is a boundary feed.** The library's ethylene-glycol-1 is a glycols-only EO/EG
plant: its ethylene oxide is absorbed in water and hydrated in place, and neither its chemistry
nor its flowsheet has an ethylene oxide product (SRC-6). Linking to it would need a new product
stream (a high-purity EO column and its LCI), which is a change of that entry, not of this one;
it is left unchanged here. The ethylene oxide is therefore an Atlas gap with the activity it
should connect to named (D-010). No estimate proxy (library ADR 0039) is added in this entry:
it is a shared-vocabulary change of its own PR, and the proxy would have to say how the EO/EG
plant's burdens split between EO and glycols. It is high-purity liquid ethylene oxide at 293 K
(SRC-1 Example 1), from storage under nitrogen at 500 kPa(a) (ASSUMED); its traces of water and
aldehydes are not modelled.

**Ammonia** is ammonia-1's product, anhydrous liquid ammonia, here at 298.15 K and 2000 kPa(a)
from the site's storage (ASSUMED). **Make-up water**: demineralised, 8.6 kg/h, the water that
leaves with the MEA (D-006).

Their flows are not given: core's design specifications solve them (D-004).

## D-004 Reactor feed, split and the design specifications (2026-12-02)

The reactor feed is SRC-1's: ammonia as an 87 wt% solution in water (Example 1) at 7.6 mol of
ammonia per mol of ethylene oxide, the ethylene oxide fed at one point. Two specifications
(`specs:`, core ADR 0070) make the flowsheet reach it: the fresh ammonia S1 for 7.6 mol/mol in
the reactor feed S5, and the make-up water S3 for 87 wt% ammonia in the aqueous ammonia S4. They
are solved together with the three tears (D-005, D-006). The ethylene oxide S2 is the capacity
basis (D-002).

**The split.** SRC-1 states that at 7.6 mol/mol with one feed point the amines are 52.6 wt% MEA,
33.9 wt% DEA and 13.5 wt% TEA. Per 100 kg of amines that is 0.8611 kmol MEA, 0.3224 kmol DEA
and 0.0905 kmol TEA, made from 1.7774 kmol of ethylene oxide; R101 is a conversion step given by
these selectivities per kmol of ethylene oxide converted (MEA 0.48446382, DEA 0.18140414, TEA
0.05090930) with the conversion complete (SRC-2: nearly complete; SRC-1's long tube). Core
derives the extents of the three series reactions from them (159.25, 51.61 and 11.31 kmol/h).
The ethylene oxide per kg of ethanolamines follows: 0.783 kg/kg.

**How the split depends on the ratio** (for the record, not a flowsheet value). A consecutive
model with competing second-order reactions of ethylene oxide with ammonia, MEA and DEA in a
plug flow, its two rate constants relative to ammonia's fitted to SRC-1's split at 7.6 mol/mol
(k2/k1 = 8.34, k3/k1 = 7.40, per mole; scripts/balance.py), gives:

| NH3:EO, mol/mol | MEA | DEA | TEA (wt% of the amines) |
|---|---|---|---|
| 3.0 | 29.6 | 35.5 | 34.9 |
| 5.0 | 42.0 | 36.4 | 21.6 |
| 7.6 (design) | 52.6 | 33.9 | 13.5 |
| 9.6 | 58.3 | 31.6 | 10.1 |
| 12.0 | 63.6 | 28.9 | 7.5 |
| 20.0 | 74.2 | 22.2 | 3.6 |

At 9.6 mol/mol it predicts 58.3 wt% MEA, where SRC-1 states 58.7 wt%: the patent's two
statements are consistent with one consecutive scheme, and the design point is not an outlier.
An independent source agrees too: US 6 696 610 B2 (SRC-7) states that a tubular-reactor process
needs 10 mol/mol for 60 wt% MEA, and the model gives 59.3 wt% (31.1 DEA, 9.6 TEA) at 10 mol/mol.
DEA peaks near 36 % at 4-5 mol/mol. A higher ratio gives more MEA but more ammonia to recycle
(C-101's duty scales with it); 7.6 is SRC-1's own example point, between SRC-2's 4-12.

**The reactor.** Liquid-full tube at 9000 kPa(a) (SRC-1 Example 1: 90 bar), 319 K in (the
mixture of the aqueous ammonia and the ethylene oxide, scripts/balance.py) and 413 K out
(ASSUMED: 140 C, below SRC-1's peak of 147 C in Example 1 and its 150 C limit). The reaction
releases 7.93 MW; 5.78 MW heat the feed to the outlet temperature, and 2.15 MW go to the cooling
water jacket (Q1, written by propagate, D-008). Without cooling the outlet would reach about
450 K, above the limit: the jacket is needed (SRC-1 cools 1400 m of its 1500 m tube). By-products
are not modelled: ethylene glycol from ethylene oxide and water (little at this water content
and ammonia excess; SRC-1 names none) and the higher ethoxylates of TEA, for which the residue
of C-203 stands (D-007). The reactor is not sized: no kinetics with absolute rates was read
(L-3).

## D-005 Ammonia recovery and recycle (2026-12-02)

The effluent (61 wt% ammonia) is let down from 9000 to 1800 kPa(a) into the ammonia column
C-101. The overhead is ammonia, condensed with cooling water at 318.5 K (its saturation at 1800
kPa(a), thermo) and recycled as liquid to the aqueous ammonia tank T-101; reflux 0.5 (ASSUMED).
The separators are component splits (`recovery:`, ASSUMED design specifications):

| step | split (share of each component's inlet) | basis |
|---|---|---|
| C101 | ammonia 88 %, water 0.05 % overhead; the rest to the bottoms | the bottoms keep 12 % of the ammonia (17 wt%), so that they boil near 443 K at 1850 kPa(a): water alone boils at 480 K there; SRC-1's 170 C (443 K) discolouration limit is stated for the reaction, and is taken over to the column bottoms as an ASSUMED guide, not a sourced column limit; the bottoms temperature is ASSUMED, no property package of core covers ammonia-water-amine equilibria (L-2), and Raoult's law cannot hold supercritical ammonia (405.6 K) |
| X101 | 0.05 % of the overhead vented | the reflux drum's vent carries the inerts (dissolved in the ammonia and the ethylene oxide, not modelled) with some ammonia to the site's scrubber; it is also what lets ammonia leave the loop. ASSUMED |
| C102 | ammonia 100 %, water 10 % overhead | the rest of the ammonia stripped at 450 kPa(a) (SRC-2: 0.45-0.65 MPa); the overhead's dew point 358 K and the bottoms' bubble point about 440 K (thermo's vapour pressures, Raoult's law) |

C-102's overhead cannot be condensed with cooling water at 450 kPa(a) (ammonia's saturation
there is about 275 K); SRC-2 absorbs its stripper overhead in water at 0.1-0.6 MPa, which suits
its dilute solution but would dilute the 87 wt% feed. Here the vapour (4.03 t/h, 88 wt% ammonia)
is recompressed by K-101 to 1850 kPa(a) and returned to C-101 (D-008: 450 kW). The recycle
ammonia S9, the recompressed vapour S12 and the recycle water S14 are torn (core ADR 0060) and
converge in one Broyden step with the two specifications.

## D-006 Water removal (2026-12-02)

C-103 distils the water off the stripper bottoms at 20 kPa(a) top (water condensing at 334 K,
cooling water usable), reflux 0.3 (ASSUMED), and returns it to T-101 with 0.3 % of the MEA
(0.46 wt% MEA in the recycle water). The bottoms leave at about 410 K at 23 kPa(a) (bubble point,
thermo's vapour pressures and Raoult's law) with 0.2 % of the water, which ends in the MEA
(0.13 wt%). That water is the plant's only water loss, and the make-up S3 replaces it (D-004:
the specification on 87 wt%). The water is a closed loop: no reaction consumes or forms it in
the model, and there is no aqueous effluent. SRC-2's multi-effect evaporators are not needed at
the 13 wt% water of SRC-1's solution. C-103's reboiler (410 K) cannot take heat from C-101's
condenser (318.5 K) or, without a temperature difference, from R-101's jacket (413 K).

## D-007 Vacuum distillation (2026-12-02)

Three columns in series, each taking the lightest amine overhead (the direct sequence), at the
pressures that keep the bottoms near or below 477 K. Splits ASSUMED; temperatures are bubble
points from thermo's vapour pressures with Raoult's law (the amines are similar amino alcohols,
so the ideal mixture is a fair first estimate):

| column | top / bottoms, kPa(a) | top / bottoms, K | split | product |
|---|---|---|---|---|
| C-201 MEA | 5 / 7 | 366 / 460 | MEA 99.8 %, water all, DEA 0.3 % overhead | MEA 99.68 wt%, DEA 0.19, water 0.13 |
| C-202 DEA | 0.5 / 1.5 | 395 / 477 | MEA all, DEA 99.7 %, TEA 0.5 % overhead | DEA 99.49 wt%, MEA 0.31, TEA 0.20 |
| C-203 TEA | 0.2 / 0.7 | 433 / 462 | DEA all, TEA 98 % overhead | TEA 99.24 wt%, DEA 0.76 |

Relative volatilities at 450 K are about 30 for MEA over DEA and 11 for DEA over TEA (thermo), so
low reflux ratios suffice (D-008). The DEA and TEA columns run at very low pressure and the
bottoms of C-202 near 477 K, above the 443 K (170 C) at which SRC-1 notes discolouration in the
reaction (its limit is for the reactor, not a sourced column limit; the residence time in a
reboiler is much shorter); plants use
short residence times (falling-film or wiped-film reboilers, short-path evaporation for TEA).
The 2 % of the TEA left in C-203's residue (34 kg/h) stands for the heavy ends (higher
ethoxylates, colour bodies), which are not modelled; ASSUMED, to incineration. Products: MEA
subcooled to 313 K; DEA (melting point 301 K) and TEA (294 K) to heated storage at 333 K.

## D-008 Heat and power: every energy flow (2026-12-02)

R-101's duty is written by `cheme process propagate` on Hess's path for a liquid conversion step
(core ADR 0059): the inlet brought to 298.15 K, the three heats of reaction there, the outlet
brought to 413 K, at the constant liquid heat capacities of process/materials.yaml. The heats
of reaction are on the liquid basis (process/reactions.yaml): the ideal-gas formation enthalpies
less the heats of vaporization at 298.15 K (SRC-4), TEA from its liquid formation enthalpy:
R1 -128.9, R2 -132.0, R3 -105.7 kJ/mol, about 128 kJ per mol of ethylene oxide on average. The
heat of solution of ammonia in water is left out (no heat of mixing in core, L-2). The liquid heat
capacity of ammonia, which rises steeply towards its critical point, is taken as 110 kJ/(kmol K)
(85 at 320 K and 145 at 400 K for the pure liquid, ASSUMED): Q1 is sensitive to it (about 0.4 MW
for 10 kJ/(kmol K)).

Every other duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027): a
liquid's enthalpy from 298.15 K at the constant heat capacities; a vapour's as the liquid brought
to its condensation temperature, the heat of vaporization there (thermo) and the ideal-gas heat
capacity above it; a condenser as (reflux + 1) times the distillate condensed at the top
temperature, plus its subcooling to the product's temperature; a reboiler from its column's
balance. Reflux ratios ASSUMED (C-101 0.5, C-103 0.3, C-201 0.5, C-202 0.8, C-203 0.5).

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 2149.2 | propagate: R-101's reaction heat less the feed's heating, to cooling water |
| Q2 | 6713.3 | MP steam, C-101's reboiler |
| Q3 | 11658.7 | C-101's ammonia condenser |
| Q4 | 494.6 | MP steam, C-102's reboiler |
| Q5 | 2809.0 | MP steam, C-103's reboiler |
| Q6 | 3635.9 | C-103's condenser |
| Q7 | 2503.9 | HP steam, C-201's reboiler |
| Q8 | 2802.3 | C-201's condenser and MEA rundown |
| Q9 | 1347.3 | HP steam, C-202's reboiler |
| Q10 | 1739.5 | C-202's condenser and DEA rundown |
| Q11 | 370.9 | HP steam, C-203's reboiler |
| Q12 | 543.2 | C-203's condenser and TEA rundown |
| P1 | 171.9 | P-101: 33.1 t/h from 1800 to 9200 kPa(a), 640 kg/m3, efficiency 0.65, drive 0.95 |
| P2 | 43.5 | P-102: ethylene oxide from 500 to 9200 kPa(a), 880 kg/m3 |
| P3 | 449.7 | K-101: 4.03 t/h from 450 to 1850 kPa(a), isentropic efficiency 0.75, discharge 526 K |
| P4 | 240.0 | vacuum pumps (40-50 kW per column) and the column pumps (60 kW), ASSUMED |

The script also derives the temperatures the flowsheet does not set as design choices (L-4): the
aqueous ammonia S4 (321.0 K, the four inlets mixed with P-101's work), the reactor feed S5
(319.1 K) and K-101's discharge S12 (526.1 K). Per kg of ethanolamines: 0.803 kWh of MP steam
(1500 kPa(a)), 0.338 kWh of HP steam (4000 kPa(a): the amine columns' bottoms at 460-477 K are
too hot for MP steam), 1.81 kWh to cooling water and 0.073 kWh of electricity. The ammonia
recycle dominates: C-101 takes 67 % of the MP steam and 52 % of the cooling, which is SRC-1's
remark that the excess ammonia costs energy. R-101's heat (413 K) is not recovered: no user is
cold enough at the concept stage (C-103's reboiler is at 410 K); a heat-integration study is a
next-stage item.

## D-009 Hazards (2026-12-02)

- **Ethylene oxide.** Toxic (H331, H301), carcinogenic and mutagenic (H350, H340), extremely
  flammable (H220), explosive limits 3-100 % with no oxygen needed above the upper limit, and its
  vapour decomposes explosively when ignited (H230) (SRC-3). Storage and the feed line to R-101
  are under nitrogen blanket and pressure; the EO pumps P-102 sealless; leak detection and
  water deluge are the usual safeguards (to be set at the next stage, not sourced here).
- **Runaway with ammonia.** The reaction releases about 128 kJ per mol of ethylene oxide; the
  adiabatic rise of the design feed would take it from 319 K to about 450 K, above SRC-1's
  150-160 C limit, and the reaction speeds up with temperature. The excess ammonia and the
  cooled tube hold the peak below 150 C (SRC-1). The causes to examine: loss of cooling water to
  the jacket; loss of the ammonia solution flow with ethylene oxide still fed (the ratio falls,
  the heat per kg of mixture rises and the slate shifts to TEA); ethylene oxide accumulating at
  a cold inlet and reacting at once when the tube warms up (SRC-1 heats the first 100 m). For the
  next stage: a ratio trip of the ethylene oxide on the ammonia solution's flow, a high-
  temperature trip along the tube, pressure relief sized for the runaway (which needs kinetics,
  L-3), and a two-phase check: SRC-1 keeps the mixture single-phase by the pressure; ammonia at
  413 K is above its critical temperature, so the 9000 kPa(a) must hold the mixture liquid (to
  be checked with a property package, L-2). The margin is thin: a rough flash in the review of
  PR #594 puts the outlet mixture's bubble pressure at about 8.8 MPa at 413 K, against the
  9.0 MPa(a) of the design, and at about 14 MPa at 450 K (the adiabatic outlet). A loss of
  cooling therefore boils the tube's contents well before the relief of a 9.0 MPa system would
  hold them. Next-stage options: a higher operating pressure (SRC-1 allows up to 120 bar, which
  restores a margin at the design outlet) and a loss-of-cooling relief case sized for the
  two-phase runaway (needs kinetics, L-3). Ethylene oxide must never be stored or pumped where
  ammonia or amines can flow back into it: amines catalyse its polymerisation and its reaction
  (check valves and a block on the EO line, as a design rule to confirm).
- **Ammonia.** Toxic and corrosive gas, 26 t/h recycled as liquid at 1800 kPa(a) and 318 K and
  4 t/h as vapour; inventory in T-101, C-101's reflux drum and the lines; vents to the scrubber.
- **Ethanolamines.** Corrosive (H314), MEA's flash point 85 C (SRC-3); the columns run hot under
  vacuum, so air ingress, not leaks, is the main column hazard; the residue is handled hot.

## D-010 Preliminary gate-to-gate LCI and the allocation (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case (`cheme assess lca --write`). **DEA and
TEA are co-products**: the three ethanolamines leave one reactor, whose split one variable (the
ratio) sets for all three at once, and one separation train, so subdivision is not possible
(library docs/system-model.md, step 1); no physical relationship of step 2 applies (they are not
fuels and leave the train in the same state). Step 3 is the WBCSD rule: economic allocation if
the highest to lowest price per kg exceeds 5, mass otherwise. No open, dated prices of MEA, DEA
and TEA were sourced, so the ratio is not shown; they are usually of the same order, so mass is
the expected outcome. **Mass allocation** is used, stated as a deviation in lca.yaml for the
missing prices: MEA 52.8 %, DEA 33.9 %, TEA 13.3 % of the product mass. Every input then counts
the same per kg of each amine: 0.785 kg ethylene oxide, 0.218 kg ammonia and the utilities of
the table below. Stoichiometrically TEA needs more ethylene oxide per kg (0.886) than MEA
(0.721); mass allocation averages that. An allocation by the ethylene oxide each amine contains
would be the alternative physical basis (MEA 0.721, DEA 0.838, TEA 0.886 kg EO per kg); it is not
an option of the library's hierarchy and is left as a sensitivity for the next stage.

In the Atlas LCI (`scripts/build_lci.py`), lca/mappings.yaml links the ammonia to ammonia-1, the
MP and HP steam as heat and the make-up water to deionised water; the shared lci/mappings.yaml
links electricity (medium voltage) and cooling water. The Atlas gaps: **the ethylene oxide**
(D-003: no library producer exports it), the residue's incineration and the vent's scrubbing.
process.yaml names the residue's TEA and the vent's ammonia in notes, without an inventory key:
with the key, the build takes the exchange's substance and links the vent to the ammonia market
as if it were an input (checked in a build of this change; filed as library issue #596, outputs
linked to supply markets as purchased inputs), so the two wastes stay unlinked until a treatment
entry exists and #596 is fixed.
The core study links no background, so every exchange is listed as missing with the activity it
should connect to. No emissions to air are modelled: the vent goes to a scrubber, the vacuum
pumps' exhaust too (both declared as exclusions or gaps).

Per kg of ethanolamines (each, after mass allocation): ethylene oxide 0.785 kg, ammonia 0.218 kg,
make-up water 0.69 g, MP steam 0.803 kWh, HP steam 0.338 kWh, electricity 0.073 kWh, cooling
1.81 kWh; residue 2.7 g, vent 1.0 g.

**Consumers in the library.** MEA is the reference solvent of post-combustion CO2 capture, but
no library plant consumed it on main when this entry was made (searched 2026-12-02: every
`lca/lca.yaml`, `mappings.yaml` and dataset); natural-gas-processing-1 and ammonia-1 use
(activated) MDEA, a different amine made from methylamine and ethylene oxide, which this entry
does not make. So no consumer was linked in this change. Amended 2026-12-03 (issue #638):
carbon-capture-1's MEA post-combustion capture now links its MEA make-up (1.6 g per kg of CO2)
to `product:MEAP`.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S3 and every flow and composition | propagate: specs, R101's selectivities, separators, tears | reactions, splits, the targets |
| Q1 | propagate: R101's conversion duty on the liquid basis | the reactor's streams, the heats of reaction, the heat capacities |
| Q2 to Q12, P1 to P4, the temperatures of S4, S5, S12 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again: Q1 follows S5) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with two design specifications on feed flows, one a molar ratio (`quantity: ratio`)
  and one a mass fraction (ADR 0070)
- `recovery:` component separators on six steps (ADR 0070)
- `tears:` on three streams, converged with the specifications (ADR 0060)
- `selectivity:` on a conversion step with three series reactions, complete conversion
- a liquid conversion step's duty on Hess's path through `energy_port` (ADR 0059)

## Core limits hit (each a candidate core issue)

- **L-1** No column model for continuous distillation: the six columns are component splits,
  their duties estimated in the script from ASSUMED reflux ratios (as vinyl-acetate-1 L-1).
- **L-2** No property package covers ammonia, water and the ethanolamines (strongly non-ideal,
  ammonia supercritical at the reactor outlet and in C-101's bottoms): the column temperatures
  of C-101 rest on an assumption, those of the other columns on Raoult's law, the liquid duties
  on constant heat capacities, and core has no heat of mixing for the ammonia-water solution.
- **L-3** No reactor model without kinetics: R-101 cannot be sized or screened for runaway
  (`reactor-hazards` needs a rate law); the consecutive model's relative rate constants fix the
  split, not the rate.
- **L-4** Mixer and compressor outlet temperatures are not derived by propagate (no energy
  balance on a mixer, no compressor model): the script gives S4, S5 and S12 (as vinyl-acetate-1
  L-4).

These are the limits vinyl-acetate-1 and other entries record (L-1, L-2, L-4 there); none is new
to core, so no core issue is opened for them in this change.

## Open inputs

- Open prices of MEA, DEA and TEA for the WBCSD allocation test (D-010).
- An ethylene oxide producer in the library, or an estimate proxy (D-003).
- Kinetics with absolute rates for the reactor's size and runaway screening (L-3).
- An ammonia-water-amine property package for C-101 and the reactor's phase (L-2).
- By-products: glycols, higher ethoxylates; the heavy-ends rate (D-004, D-007).
