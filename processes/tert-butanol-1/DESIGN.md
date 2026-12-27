# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
tert-Butanol by direct hydration of isobutene, issue ChemE-as-Code/process-library#155, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0 with the core pin v1.13.0, and the
Tier 0 entry of this folder (`process.yaml`, `README.md`, a hand-written stoichiometric LCI
dataset with core's energy defaults; PR #402). This change keeps that entry's id, route,
registry slug, sources and its consumers' link, and replaces its dataset with one written from a
flowsheet (D-010 lists what changed). Templates: `mtbe-1` (the same C4 raffinate on the same
kind of resin, its subdivision of the raffinate in the LCI, the balance-output script),
`vinyl-acetate-1` (structure and register). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 7 179 948 B2, Oxeno Olefinchemie GmbH (priority 2003-12-19, granted 2007): Process for preparing tert-butanol, https://patents.google.com/patent/US7179948B2/en | description: liquid-phase hydration of isobutene on sulfonic-acid ion-exchange resin (2 to 7 equiv H+/kg, 0.5 to 2 mm, e.g. Amberlyst 35); one to ten, preferably two to four reactors in series at 30 to 120, preferably 35 to 70 degC, under 2 to 4 bar above the mixture's vapour pressure, less than 10 K rise per reactor; the first reactor's product partly circulated (circulation 1 to 4, preferably 2 to 3.5 times the fresh feed), the others single pass; water fed between the reactors to replace what reacted, below the solubility limit; the feed's water 30 to 80 % of the solubility limit, with the correlation ln X_W = 0.0570 X_B - 0.8215 (mass %, X_B tert-butanol, 40 to 90 degC); tert-butanol recycled with a recirculation factor of 0.1 to 1.7; isobutene conversion of the train 50 to 95 %, preferably 70 to 90 %; olefin oligomerisation practically suppressed. FIG. 3: four reactors at 67-70, 53-56, 42-46 and 38-42 degC; their effluent to a column (at or below the last reactor's pressure, at least 1 bar) whose top is the inert C4 with a little isobutene and whose bottoms are mainly tert-butanol and water; part of the bottoms back to the first reactor (stream 18), the rest used as it is or worked up to the azeotrope and/or tert-butanol (stream 17); the C4 overhead's isobutene can go to MTBE. Examples 1 to 10: a 1 cm x 20 cm laboratory bed of Amberlyst 35 at 60 (55) degC and 12 bar, 0.3 kg/h; raffinate I of 8.2 n-butane, 2.3 isobutane, 30.3 1-butene, 14.2 2-butenes and 45.0 isobutene wt%; feeds of 15-33 wt% isobutene and 33-40 wt% tert-butanol; outlet water 0.52 to 1.72 wt% in the examples according to the invention; conversions per pass 4.5 to 6.6 % | read (Google Patents, via fetch summaries of the full text, 2026-12-02); patent, facts only | D-001, D-003 to D-007 |
| SRC-2 | US 4 180 688 A, Nippon Oil Co. (1979): Method for continuously producing tert-butyl alcohol, https://patents.google.com/patent/US4180688A/en | Examples 3, 4, 6, 7: 15 m3 shell-and-tube reactors of sulfonated styrene-divinylbenzene resin, 85 to 91 degC, 20 kg/cm2 G, a butadiene-free steam-cracker C4 with 46.4 wt% isobutylene and water in two liquid phases, no solvent; conversion about 61 % (Ex. 3) and 67 % (Ex. 6) in one reactor; per two reactors in series 2.48 t/h tert-butanol with 17.05 kg/h dimer and 49 kg/h sec-butanol (Ex. 4), 1.90 t/h with 11.4 and 25.4 kg/h (Ex. 7) | read (Google Patents, via a fetch summary, 2026-12-02; the Tier 0 entry read Examples 1 to 7) | D-001, D-004 (upper bound only) |
| SRC-3 | US 4 307 257 A, Sumitomo Chemical (1981): Process for production of tertiary butyl alcohol | Examples 1 to 4, Table 2: selectivity 97.3 to 99.8 % at 70 degC with a homogeneous TBA/water/C4 feed | read by the Tier 0 entry (2026-11-05), not re-read; benchmark only | benchmarks |
| SRC-4 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, section 2.1.2.1.8 | the three routes to tert-butanol (direct hydration, sulfuric acid, PO/TBA co-product); no figures | read by the Tier 0 entry, not re-read | D-001 |
| SRC-5 | processes/butadiene-1, isobutene-1, mtbe-1, propylene-oxide-1, potassium-tert-butoxide-1 (this library) | butadiene-1's raffinate-1 co-product (mass allocation, a crude C4 of about 29 wt% isobutene); isobutene-1 makes high-purity isobutene by cracking MTBE; mtbe-1's subdivision of the raffinate; propylene-oxide-1 is the HPPO route since #604, before that chlorohydrin (neither makes TBA); potassium-tert-butoxide-1 took tert-butanol of the azeotrope grade (11.76 wt% water, which it records from US 5 053 560 A, not read here) and dried it, until 2026-12-03; since then it buys this product as delivered (its D-018, issue #587) | library, internal | D-001, D-003, D-007, D-010 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid heat capacities (HeatCapacityLiquid: ZABRANSKY_SPLINE_C for tert-butanol, HEOS_FIT for water, isobutene and 1-butene; at 320 K 238.8, 75.3, 140.9 and 136.7 kJ/(kmol K)); heats of vaporization (EnthalpyVaporization: DIPPR_PERRY_8E for tert-butanol, 46.88 kJ/mol at 298.15 K; HEOS_FIT for the others); vapour pressures (VaporPressure); liquid densities (VolumeLiquid: 1-butene 571, water 993, tert-butanol 767 kg/m3 at 313 K); tert-butanol's melting point 298.35 K (chemicals Tm); modified UNIFAC (Dortmund) groups and the DOUFIP2016 interaction parameters for the bubble points and the tert-butanol/water binary (its azeotrope at about 12.5 wt% water at 101 kPa against the 11.76 wt% of SRC-5's source: an estimate) | open-source packages queried 2026-12-02; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC, NIST WebBook, Yaws, the TRC tables, Zabransky et al., the HEOS correlations, Perry's Chemical Engineers' Handbook 8th ed. drawing on DIPPR 801, the Dortmund UNIFAC parameter tables) were not read here | materials, reactions, scripts/balance.py, D-006 to D-008 |
| SRC-7 | Ullmann's Encyclopedia, Butanols; Velo, Puigjaner and Recasens (1988) and other kinetic and equilibrium papers on the liquid-phase hydration | - | not read (licensed or not found open); named in #155 | route lead only |

## D-001 Route and boundary (2026-12-02)

Decided: the variant `isobutene-hydration` of `coverage.yaml`: direct hydration of the isobutene
of a C4 raffinate with water over a strongly acidic ion-exchange resin, C4H8 + H2O <=> C4H10O, in
the homogeneous arrangement of SRC-1: fixed beds in series, tert-butanol recycled as solubiliser.
The boundary is the plant gate: raffinate-1 from a C4 supplier (butadiene-1's raffinate-1) and
its unconverted part back as raffinate-2; demineralised water and utilities from the site.

Rejected:
- **PO/TBA, tert-butanol as the co-product of propylene oxide by isobutane peroxidation**
  (`coverage.yaml` variant `po-tba`; SRC-4). Its tert-butanol comes as a co-product of the
  propylene oxide, in a larger mass (not quantified from a source read here), and needs an
  allocation between the two products; it
  belongs in a propylene oxide entry of that route. The library's `propylene-oxide-1` is the
  HPPO route (hydrogen peroxide over titanium silicalite, since process-library#604; SRC-5): it
  makes no tert-butanol either, so there is nothing to keep
  consistent today. When a PO/TBA entry is added, its tert-butanol is a second producer of the
  same registry substance, allocated there and offered beside this one in the `tert-butanol`
  market; it must not link this entry for its own tert-butanol, and this entry's isobutene
  feed stays the C4 raffinate, not the PO/TBA plant's isobutane. The variant stays uncovered.
- **Indirect hydration with sulfuric acid** (SRC-4): the older route, with acid
  reconcentration and its effluents; no open source with its figures was read.
- **Two liquid phases without a solvent at 85-91 degC** (SRC-2, Nippon Oil): plant-scale
  figures exist, but the conversion per reactor is lower (61-67 %) and the by-products higher
  (dimer and sec-butanol, D-004) than in SRC-1's homogeneous, cooler arrangement, which is the
  later and the one SRC-1 describes for raffinate I.
- **A pure isobutene feed from isobutene-1** (the Tier 0 entry's link): isobutene-1 makes its
  isobutene by cracking MTBE made from the same kind of raffinate; hydrating that isobutene is a
  detour no source read here describes, and SRC-1 prefers raffinate I (D-003).

## D-002 Capacity, product and operating hours (2026-12-02)

100 kt/a of tert-butanol (12.5 t/h in 8000 h), ASSUMED: no open source read here sizes a plant
of this kind; the per-kg results do not depend on it. The product is dry tert-butanol, 99.96 wt%
with 0.04 wt% water (C-201's split, D-007); no commercial specification was read, so whether
it meets a given grade is open. The product leaves C-201's bottoms at 363 K and is cooled to
313 K into heated, insulated storage: tert-butanol melts at 298.35 K (SRC-6), so the product
cooler runs on tempered water (D-009) and the tank and lines are kept above the melting point.

The azeotrope grade with water (about 12 wt% water) that `potassium-tert-butoxide-1` took
(SRC-5) is not a second product: the plant could sell part of C-201's distillate as such, but
then the LCI would need an allocation between two grades. Since 2026-12-03 that consumer buys
this dry product as delivered, kg for kg, and dries nothing itself (its D-018, issue #587;
D-010).

## D-003 Feeds and the raffinate's three parts (2026-12-02)

The raffinate is SRC-1's raffinate I, 45.0 wt% isobutene, with the rest as one inert surrogate,
1-butene, for n-butane, isobutane, 1-butene and the 2-butenes (as mtbe-1 models its raffinate;
the n-butenes do not react here, D-004). butadiene-1's crude C4 holds about 29 wt% isobutene,
which gives a raffinate-1 of about half isobutene, close to this. It arrives liquid at 298 K and
is pumped to 1400 kPa(a) (ASSUMED). The raffinate is booked as three feed terminals, joined in
M100: one stream physically, three exchanges for the LCI (D-010):
- IBC (S1), the isobutene the reactors convert: the design specification `rate` sets it for
  100 kt/a;
- IBU (S2), the isobutene that passes the reactors: 0.25 kg per kg of IBC (20 % of the
  isobutene at 80 % conversion, D-004);
- C4I (S3), the inert C4: 55/36 = 1.5278 kg per kg of IBC (55 kg inert per 45 kg isobutene, of
  which 36 kg is converted).

Because the train converts 80 % of all the isobutene it receives and no recycle brings any
isobutene back, the isobutene converted equals S1 exactly (`cheme process streams`). The
demineralised process water (DMW, S5) is solved by the specification `water` (D-005).

Changed from the Tier 0 entry: it modelled a pure isobutene feed linked to isobutene-1, because a
hand-written dataset could not return the raffinate's other C4. The flowsheet now books the
raffinate-2, so the raffinate is linked to its producer as mtbe-1 does.

## D-004 Reaction model: conversion, no by-product (2026-12-02)

R101, the reactor train, converts 80 % of the isobutene it receives (ASSUMED, the middle of the
70 to 90 % SRC-1 prefers for the train, inside its 50 to 95 %); its examples are single
laboratory passes of 4.5 to 6.6 % and give no train figure. No equilibrium constant for the
liquid-phase hydration was read in an open source, so `cheme process reactors` cannot give
ln(Q/K) for the effluent (it asks for one); whether 80 % at the last reactor's 38-42 degC lies
below the equilibrium conversion is an open input. The heat of reaction on the liquid basis is
-35.8 kJ/mol at 298.15 K (process/reactions.yaml: the liquid formation enthalpies of SRC-6;
chemicals' own CRC liquid values give -35.9); the ideal-gas value is -53.1 kJ/mol.

No by-product is modelled: SRC-1 says the oligomerisation of the olefins is practically
suppressed in its arrangement. The Tier 0 entry took Nippon Oil's dimer rate (SRC-2, Example 4:
6.9 g per kg of tert-butanol); that plant ran at 85-91 degC with two liquid phases, and the same
example forms 19.8 g/kg of sec-butanol from the n-butenes. Both are recorded here as an upper
bound, not modelled:
- at 6.9 g/kg of diisobutene the isobutene converted would rise by 0.9 % (0.757 to 0.764 kg/kg);
- the diisobutene would need an exit: with modified UNIFAC (SRC-6) it is more volatile than
  tert-butanol in the dry alcohol (K ratio about 1.8) and in the azeotrope (about 3.6), so it
  would leave C-201 overhead with the recycle and build up; a heavy-ends purge or side draw
  would be needed, which no source read here describes;
- sec-butanol would form from the inert C4, which the LCI books free, and would end in the
  product.
- at the low end of SRC-3's selectivities, 97.3 %, the isobutene converted would be 0.778 kg/kg,
  2.8 % more than the 0.757 here.
SRC-3's laboratory selectivities (97.3 to 99.8 % at 70 degC, homogeneous feed) say some
by-product forms; the benchmark records the gap (benchmarks/oxygenates.yaml).

## D-005 Reactor train, water and recycles (2026-12-02)

Four fixed beds in series, R-101 to R-104, at SRC-1's 67-70, 53-56, 42-46 and 38-42 degC and
1400 kPa(a) (ASSUMED, 2 to 4 bar above the mixture's vapour pressure); R-101 circulates part
of its product through a cooler, R-102 to R-104 run single pass with an intercooler and a water
injection ahead of each. The flowsheet makes the train one conversion step R101: its feed S6 is
the train's total feed (raffinate, both recycles and all the water), a bookkeeping stream, not
one physical stream; its inlet temperature (310.9 K) is the adiabatic mix (scripts/balance.py)
and its outlet the last bed's 313.15 K.

- **Crude recycle.** X101 returns part of C-101's bottoms (97.1 wt% tert-butanol, 2.9 wt%
  water) through the cooler E-101 (to 323 K) to R-101, SRC-1's stream 18. The specification
  `recycle` sets it at 0.25 kg of tert-butanol per kg of raffinate-1 (ASSUMED inside SRC-1's
  recirculation factor of 0.1 to 1.7); X101's fraction comes out 0.287. With C-201's
  near-azeotrope (D-007) the first reactor's hydrocarbon and recycle feed holds 27.9 wt%
  tert-butanol, a little below SRC-1's examples (33 to 40 wt%), and 1.8 wt% water from the
  recycles alone, 83 % of the patent's solubility limit at that tert-butanol content (2.2 wt%):
  at the top of its 30 to 80 %, so no fresh water goes to R-101 and the make-up is fed ahead of
  R-102 to R-104.
- **Water.** The specification `water` sets the make-up S5 for 1.7 wt% water in the last
  reactor's effluent (ASSUMED): the highest outlet water of SRC-1's examples according to the
  invention (0.52 to 1.72 wt%). The effluent holds 56.7 wt% tert-butanol, above the 33-41 wt%
  of the examples, where SRC-1's correlation (extrapolated) would allow about 11 wt% water, so
  1.7 wt% is about 15 % of that limit, below the patent's 30 %: more water in the last beds may
  convert more (the patent's comparison examples convert less with more water, so the
  direction is not settled). A higher effluent water costs steam: at 4.0 wt% (31 % of the
  extrapolated limit), tried during the design with the distillate again at 89 wt%, C-201
  carries 3.3 times the water overhead, its reboiler grows from 6.3 to 9.8 MW and the plant's
  LP steam from 0.945 to 1.30 kWh/kg.
- **Heat.** The reaction releases 1.68 MW; with the feed warming from 310.9 K the train
  removes 1.59 MW to cooling water (Q1, D-008). The last beds at 38-42 degC have only 3 to 7 K
  over the cooling water's 308 K return, so their intercoolers are large or need colder water;
  open.
- **Resin.** Not sized: SRC-1 gives space velocities (LHSV 0.3 to 10 1/h with circulation,
  0.4 to 3 1/h single pass) but no plant figure; about 30 m3 at an LHSV of 2 1/h on the train's
  58 m3/h is used for the cut-off only (D-010).

## D-006 C4 column C-101 (2026-12-02)

C-101 takes every C4 overhead, as SRC-1's column does, at 600 kPa(a) (ASSUMED) so that the
distillate condenses on cooling water at 323.3 K (its bubble point, modified UNIFAC, SRC-6);
the bottoms boil at 411.2 K at 620 kPa(a), 10 K below LP steam's 421 K. Splits (ASSUMED): all
the C4 overhead, 1 % of the water (the raffinate-2 then holds about 400 ppm(wt) water, the
saturation mtbe-1 takes for its washed raffinate) and 0.01 % of the tert-butanol (140 ppm(wt)
in the raffinate-2); the rest at the bottom. Reflux ratio 1.0 (ASSUMED: the C4 and the alcohol
are far apart in volatility; no minimum was computed for this multicomponent, non-ideal split,
L-1). Whether water goes overhead with the C4 as a second liquid phase in the reflux drum
(C4 and water are nearly immiscible) is not checked; SRC-1 puts it at the bottom with the
tert-butanol, and so does this split. The raffinate-2 (14.1 wt% isobutene) goes back to the
supplier at 600 kPa(a) and 323 K; SRC-1 names an MTBE unit for its isobutene.

## D-007 tert-Butanol column C-201 and the azeotrope recycle (2026-12-02)

C-201 runs near atmospheric pressure (top 120, bottom 135 kPa(a), ASSUMED) on LP steam. Its feed
S14, the net crude at 411 K, flashes to about a third vapour at the feed stage (128 kPa(a)).
The crude holds less water than the azeotrope, so the dry alcohol leaves at the bottom (363.0 K)
and the near-azeotrope overhead (357.3 K), which returns to the reactors as solubiliser and
carries the water there. Splits (ASSUMED): 99 % of the water overhead, which leaves 0.04 wt%
water in the product; 23.6 % of the tert-butanol overhead, chosen so that the distillate holds
88.9 wt% tert-butanol, 0.7 wt% short of the azeotrope (88.24 wt%, SRC-5). This share is set by
hand: core cannot vary a recovery share in a design specification (L-3).

Reflux: 1.3 times the minimum (ASSUMED factor). The minimum, 5.6, comes from the tert-butanol/
water binary at the feed's flash: the largest (xD - y)/(y - x) on the equilibrium curve from
the q-line's intersection to the distillate (modified UNIFAC, scripts/balance.py); the pinch
sits at the feed. The reflux is high because the distillate is close to the azeotrope, where
the two volatilities meet. A leaner distillate lowers the reflux but recycles more alcohol
through C-101: a scan during the design of the distillate from 88.9 to 96 wt% tert-butanol gave
LP steam of 0.945 to 0.977 kWh/kg, flat, so the near-azeotrope with the smallest recycle is kept.
The stages are not counted (L-1).

## D-008 Heat and power: every energy flow (2026-12-02)

R101's duty (Q1) is core's conversion-step duty on the liquid basis (core ADR 0059): the
declared heat of reaction times the extent (168.6 kmol/h, -1678.1 kW) and the sensible heat of
the streams on the components' `liquid_heat_capacity` at 320 K (+86.9 kW), 1591.25 kW to
cooling water. `scripts/balance.py` checks it with temperature-dependent heat capacities (1597.7
kW, 0.4 % apart). `cheme process reactors` also prints a duty on the ideal-gas basis
(-2450 kW): that one treats every stream as a gas and is for information only. Every other duty
comes from `scripts/balance.py` (balance-output contract, library ADR 0027):

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 1591.25 | the reactor train's coolers, core (above) |
| Q2 | 5496.1 | C-101's reboiler, from the column's balance with its condenser; it also heats the crude from the feed's 313 K to 411 K |
| Q3 | 3094.9 | C-101's condenser, reflux 1.0 (ASSUMED), the distillate condensed at 323.3 K |
| Q4 | 6320.0 | C-201's reboiler, from the column's balance with the feed S14 at 411 K |
| Q5 | 7182.6 | C-201's condenser, reflux 7.28 (1.3 x 5.60), the distillate condensed at 357.3 K |
| Q6 | 584.5 | E-201: the product from 363.0 to 313.15 K, tempered water |
| Q7 | 594.4 | E-101: the crude recycle from 411.2 to 323.15 K |
| P1 | 32.5 | pumps of the raffinate, the water, C-101's reflux and the crude recycle, efficiency 0.65 (ASSUMED) |
| P2 | 8.3 | pumps of C-201's reflux, the recycle to the reactors and the product |

The enthalpy basis: liquids from 298.15 K with thermo's liquid heat capacity integrated over
each stream's own temperature range, condensation at the condenser's temperature with the
pure components' heats of vaporization, no heats of mixing (SRC-6, L-2). The streams' bubble
points (S8 to S11, S13, S14) are the script's too. Per kg of product: 0.945 kWh LP steam
(3.40 MJ), 0.997 kWh to cooling water, 0.047 kWh to tempered water, 0.0033 kWh of electricity.
No heat integration: the crude at 411 K (E-101, 0.59 MW, and the net crude into C-201) could
preheat C-101's feed, which enters at 313 K, and C-201's condenser at 357 K could warm it too;
both open.

## D-009 Hazards and operability (2026-12-02)

- **Flammability.** Isobutene, the C4 and tert-butanol are highly flammable (tert-butanol's
  flash point about 11 degC, not sourced here). The reactors hold about 40 t/h of C4 and
  alcohol at 14 bar; C-101 boils C4 at 6 bar. Pressure relief on fire and on loss of
  condenser cooling (3.1 MW at C-101, 7.2 MW at C-201) are the governing cases for the next
  stage; core's relief scenarios are not run at the concept stage.
- **Thermal.** `cheme process reactor-hazards` screens R101 as a conversion step: an adiabatic
  rise of 64.9 K, an MTSR of 375.9 K from the feed's 310.9 K if all the cooling fails. The MTT
  and TD24 are open (no heats of vaporization given at 1400 kPa(a), no calorimetry), so no
  criticality class. Pure 1-butene's vapour pressure reaches the reactors' 14 bar at 361 K and
  is 18.8 bar at 376 K (SRC-6), so the C4 would start to boil before the MTSR and the reverse
  reaction (dehydration) gains with temperature: the rise ends in a pressure rise, which makes
  the C4 vapour the relief case. SRC-1
  keeps each bed's rise below 10 K; a high-temperature trip on the beds and the first reactor's
  circulation cooler are the next stage's safeguards. The resin's upper service temperature was
  not read (SRC-1 runs 30 to 120 degC).
- **Freezing.** Dry tert-butanol melts at 298.35 K (SRC-6). A tube wall at the cooling water's
  298.15 K inlet could freeze it, so the product cooler E-201 runs on a closed tempered-water
  loop at 303/313 K (as potassium-tert-butoxide-1 does) and the product tank and lines are
  heated and insulated. C-201's distillate (11 wt% water) and the crude freeze far lower and
  stay on cooling water.
- **Corrosion.** The resin sheds traces of sulfonic acid; stainless steel where the acidic
  leachate reaches (reactor outlets, C-101's bottoms) is the next stage's choice.

## D-010 Preliminary gate-to-gate LCI (2026-12-02)

`lca/lca.yaml` takes every exchange of the design case per kg of dry tert-butanol (`cheme assess
lca --write`, `lca/dataset.yaml`). The raffinate is subdivided as mtbe-1's: the reactors take
only part of its isobutene, and the passing isobutene (0.189 kg/kg) and the inert C4 (1.156
kg/kg) leave as raffinate-2 (1.346 kg/kg) back to the supplier. So the converted isobutene
(feed:IBC) carries the burden; feed:IBU, feed:C4I and product:RAF2 are outside the system
(`free`); tert-butanol is the one product, with no allocation. The tert-butanol (140 ppm) and
water (400 ppm) in the raffinate-2 are charged to the product (conservative). In the Atlas LCI,
lca/mappings.yaml links feed:IBC to butadiene-1's raffinate-1 by mass: that dataset allocates by
mass, so a kg of its raffinate's isobutene carries the burden of a kg of raffinate-1 (mtbe-1
does the same). Unlike mtbe-1, the unconverted isobutene is outside the system here: at 20 %
of the isobutene it is not a small amount (mtbe-1's is 0.5 %), and it returns to the supplier
unchanged. The LP steam is counted as heat (kWh), the process water as deionised water; the
shared lci/mappings.yaml links electricity and both cooling services. The core study links no
background, so lca/gaps.csv lists every input as missing with the activity it should connect
to.

Inputs not in the inventory: the ion-exchange resin (about 30 m3 at 0.5 t/m3, ASSUMED, replaced
yearly, ASSUMED: 15 t/a, 64 ppm of the input mass) and the water to rinse a fresh charge (about
150 t/a, 0.064 %) are cut off with their amounts; no open source read here gives the resin's
life. Fugitive and storage losses and the vents to the flare are declared exclusions (no P&ID
yet).

What changed against the Tier 0 dataset (per kg of tert-butanol):

| exchange | Tier 0 (stoichiometric screening) | Tier 2 (this flowsheet) | why |
|---|---|---|---|
| isobutene | 0.7638 kg, high-purity isobutene of isobutene-1 | 0.7568 kg converted, the isobutene of butadiene-1's raffinate-1 | no dimer (D-004); the raffinate linked directly, its raffinate-2 now booked (D-003) |
| water | 0.2430 kg, water of reaction | 0.2439 kg, process water | the water of reaction plus what leaves with the raffinate-2 and the product |
| electricity | 0.333 kWh, core's Tier 0 default (a dated site average) | 0.0033 kWh, the pumps; 0.0040 kWh with R-101's circulation pump (D-011), a lower bound | calculated; the cooling water's pumps and fans are in its shared proxy |
| heat | 0.556 kWh, core's default heat from fossil fuel | 0.945 kWh, LP steam to two reboilers | calculated from the columns (D-007, D-008) |
| cooling | not counted | 0.997 kWh cooling water, 0.047 kWh tempered water | calculated |
| diisobutene | 6.9 g, to the fuel system, free | none | SRC-1's suppressed oligomerisation; the Tier 0 rate is an upper bound (D-004) |
| product | tert-butanol contained | dry tert-butanol, 99.96 wt% | C-201 dries it (D-007) |

Kept from the Tier 0 entry: the route, the id and slug, its sources (SRC-2 to SRC-4), the link
from potassium-tert-butoxide-1 (now to `lca/dataset.yaml`, product `product:TBAP`, kg for kg;
on the alcohol contained until 2026-12-03, since then of this product as delivered).

Until 2026-12-03 that consumer dried its azeotrope grade itself, so the drying was counted twice
there, an upper bound also recorded in its D-012. The size: C-101's crude (2.9 wt% water) is already drier than
the azeotrope grade (11.76 wt%), so the whole of C-201 is drying the azeotrope grade would not
need: its reboiler, 0.506 kWh of LP steam per kg of tert-butanol, is 0.37 kWh per kg of
potassium tert-butoxide at its 0.734 kg/kg, with about 0.42 kWh to cooling water (C-201's
condenser). Its own sieve unit adds 0.22 kWh of steam and 0.15 kWh of electricity per kg. The
0.37 kWh is about 24 % on top of the consumer's own steam (1.55 kWh/kg). Issue #587 proposed
either an azeotrope-grade product here or a dry feed there, dropping its sieve unit and water
feed. Resolved 2026-12-03 by the second (potassium-tert-butoxide-1 D-018): the consumer buys
this dry product as delivered, its sieve unit and water feed are gone, and the drying is counted
once, here in C-201; nothing in this entry changes.

## D-011 R-101's circulation pump; electricity a lower bound (2026-12-17)

Issue #1904 asked whether the 3.3 kWh/t of electricity (P1 and P2, D-008) misses a consumer.
P1 and P2 already hold every pump the stream table has: the raffinate, the water, both columns'
reflux, the crude and azeotrope recycles and the product (scripts/balance.py). The one machine
the flowsheet cannot show is R-101's product circulation: the train is one conversion step
(D-005), but SRC-1 circulates part of the first reactor's product at 1 to 4, preferably
2 to 3.5, times the fresh feed; this design runs that loop through a cooler (D-005).

Decision: R-101's circulation pump is counted as an electricity consumable of lca/lca.yaml
(`r101-circulation-power`, kWh, mapped to the same grid electricity as feed:POWER in
lca/mappings.yaml). Calculated: 2.75 times the fresh feed (the middle of SRC-1's preferred
range), the fresh feed read as the raffinate S4 (26 277.5 kg/h; the lower reading, since R-101
also takes part of the recycles), 72 263 kg/h at 643 kg/m3 (S6's composition, scripts/balance.py's
liquid densities, volumes additive), lifted 200 kPa (bed, cooler and piping, ASSUMED) at
efficiency 0.65 (D-008): 9.6 kW, 76 900 kWh/a, 0.77 kWh/t. Over SRC-1's 2 to 3.5 it is 7.0 to
12.2 kW (0.56 to 0.98 kWh/t).

Result: electricity 3.26 kWh/t in feed:POWER plus 0.77 = 4.0 kWh/t of tert-butanol, stated as a
lower bound in feed:POWER's notes. Not in it: the cooling and tempered water's pumps and fans
(about 10.4 kWh/t, in the product:CW and product:TW services by the Atlas proxy of 0.01 kWh per
kWh rejected), instrument air, lighting, tank farm and flare. No open source with a plant's
metered power was found (benchmarks/oxygenates.yaml, `tba-specific-electricity`), so the gap to a
real plant stays unknown rather than filled by a guess.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2, S3, S5, X101's fraction and every flow and composition but the feeds' | propagate: specs, R101, separators, tears | reactions.yaml, the splits, the targets |
| Q1 | propagate: conversion-step duty | the reaction heat, the liquid heat capacities, S6's or S7's temperature |
| Q2 to Q7, P1, P2, the temperatures of S6, S8 to S11, S13, S14 | scripts/balance.py | any stream (rerun the script after propagate, then propagate again for Q1) |
| C-201's tert-butanol share (0.236) | chosen by hand for 88.9 wt% overhead (L-3) | the water target, the recycle, the conversion |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with three design specifications: a feed's flow with two followers for an annual
  product, a splitter's fraction for a component ratio, a feed's flow for a mass fraction (ADR
  0070)
- `recovery:` component separators on two steps (ADR 0070)
- `tears:` on two streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with a liquid-phase reaction, its duty on the liquid basis with
  `liquid_heat_capacity` (ADR 0059)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR
- `ideal_gas` data for every component

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model: C-101 and C-201 are component splits, their duties from
  the script at an ASSUMED (C-101) or hand-computed minimum (C-201) reflux; core#400 asks for
  the condenser and reboiler duties of such a split (commented with this case).
- **L-2** No property package covers C4, water and tert-butanol (an azeotrope, two liquid
  phases of C4 and water): the bubble points and the latent and sensible heats stay outside
  core in the script, on modified UNIFAC.
- **L-3** A design specification cannot vary a component separator's recovery share: C-201's
  tert-butanol share overhead is set by hand to put the distillate near the azeotrope
  (core#401, opened with this entry).
- **L-4** No liquid-phase equilibrium constant is given (none read in an open source), so
  `cheme process reactors` cannot check the train's 80 % against the equilibrium; an open input
  more than a core limit.
- **L-5** One conversion step for a train of four beds with water injected between them: core
  could take four steps, but without a per-bed conversion from a source they would add
  assumed numbers, not information; the bookkeeping feed S6 is not a physical stream.
- **L-6** pyDEXPI warns that S6's calculated mole fractions sum to 1.000001 (core writes six
  significant digits); accepted in checks/checks.yaml as other entries do.

## Open inputs

- The train's conversion and the equilibrium at the last bed (D-004, L-4).
- The by-products at the design's temperatures, and a heavy-ends exit if diisobutene forms
  (D-004).
- The water in the last beds against the conversion (D-005).
- The resin's volume, life and poisons (butadiene, nitriles of a real raffinate).
- Heat integration (D-008); the colder cooling for the last beds (D-005).
- A commercial specification for the product (D-002).
