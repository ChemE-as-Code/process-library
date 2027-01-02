# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Granulated
ammonium nitrate (AN), issue ChemE-as-Code/process-library#3133, a continuous Tier 2 entry of the
library. Concept stage: design basis, balanced BFD/PFD solved by core, duties, hazards at concept
level and a preliminary gate-to-gate LCI. Out of scope: P&IDs, layout, HAZOP, equipment list, TEA.

**Reused from `ammonium-nitrate-1`** (its DESIGN.md D-003 to D-006, not repeated here): the feeds,
the heat of reaction, the pressure neutraliser, the vacuum evaporator to 95 wt%, the process steam
and condensate treatment, and the scrubber liquor's neutralisation. Stream ids S01 to S18 and S30
to S36 and the tags of that equipment are the same. **New here**: everything after the 95 wt%
solution.

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work (January 2027).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | European Commission, JRC (2007) LVIC-AAF BREF, chapter 9, in the Spanish ministry's edition, https://ca.prtr-es.miteco.gob.es/Data/images//LVIC-AAF-FINAL.pdf | 9.2.5.2 and 9.2.6 (p. 296): granulation and cooling; Table 9.3 (p. 297): electricity and steam; Table 9.4 (p. 298): emissions of granulation plants; 9.4.3 (p. 303): little or no extra energy for drying, because the solution is hot; 9.4.5 (p. 306): warm cooler air reused in the dryer, autothermal for nearly all CAN grades, applicable to CAN production (straight AN not named; its source is Uhde); Table 9.10 (p. 307): cyclones and a scrubber for granulation and drying; 9.5 (p. 308-309): BAT | read (PDF text); EU document, facts only. The JRC host of the English edition answered with a "temporarily unavailable" page; ammonium-nitrate-1 read that edition | D-001, D-007, D-008, benchmarks |
| SRC-2 | EFMA (2000) BAT Booklet No. 6, https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_6_final.pdf | 2.2: up to 8 % water for some granulation processes, ammonia replaced before solidification; 2.3.2, 2.3.3 (p. 13-15): granulators, dust collection; 2.4, 2.5: cooling, coating; 4.1: 25 to 60 kWh/t and 0 to 50 kg/t steam; 4.3: unabated emissions; 6: hazards; 8.1.1, 8.1.2 (p. 23): achievable levels | read (PDF text); facts only | D-001 to D-009, benchmarks |
| SRC-3 | US 4,645,656 A (Pouilliart and Van Hecke, 1987), https://patents.google.com/patent/US4645656A/en | heat of neutralisation, about 104 MJ/kmol | taken over from ammonium-nitrate-1 (its SRC-3), not read again | D-004 |
| SRC-4 | Pacific Environmental Services for US EPA (1996) Background Report, AP-42 section 8.3, https://www.epa.gov/sites/default/files/2020-09/documents/final_background_document_for_ammonium_nitrate_section_8.3_pdf.pdf | 2.2: rotary drum granulators spray a 99.0 to 99.8 % AN melt on seed particles, in conflict with SRC-5's strength for drums (D-001); product temperature 66 to 124 degC, clays and diatomaceous earth as coatings; Table 2.3-1: rotary drum granulator 146 kg/Mg of dust and 29.7 kg/Mg of ammonia uncontrolled, 0.22 kg/Mg of dust controlled; its cooler 8.1 uncontrolled, 0.08 controlled; coating 2.0 and 0.02 | read (PDF text); US government work, facts only | D-001, D-007, D-010 |
| SRC-5 | Franzrahe and Niehues (Uhde), IFA Technical Conference, Chennai, 2002, https://www.fertilizer.org/wp-content/uploads/2023/01/2002_tech_franzrahe.pdf | 2.2.1: high recycle processes, the drum among them, at 1.5 to 2 and 94 to 96.5 % solution, low recycle processes on 98 to 99.5 % melt. Sections 4 to 5.2 describe **Uhde's pugmill plant**, mainly for CAN: 4: cooler air to the dryer (autothermal for nearly all CAN grades), over 95 % of the dust recycled dry by the cyclones, scrubber with nitric acid on process condensate, its bleed concentrated and recycled; 4.1: solid additives, AN below 150 degC; 5.2: magnesium nitrate unsuited to high recycle | read (PDF text); openly downloadable, a licensor's paper, facts only | D-001, D-005, D-007, D-008 |
| SRC-6 | Kamermann and Erben (Uhde), IFA Technical Symposium, Vilnius, 2006, slides, https://www.fertilizer.org/wp-content/uploads/2023/01/2006_tech_vilnius_kamermann_slides.pdf | PDF p. 5: high recycle processes, the drum among them, at a recycle ratio of at least 1.5. The rest describes **Uhde's pugmill**, presented as best suited to CAN: melt below 160 degC at 95 to 96 %, granulation below 120 degC, cooling air conditioned with low-pressure steam, autothermal or nearly autothermal CAN production | read; facts only | D-005, D-007, D-008 |
| SRC-7 | US 5,154,752 A, https://patents.google.com/patent/US5154752A/en | AN granulated with iron or magnesium sulfate (0.1 to 1.0 wt%) at 100 to 125 degC; product 33.5 % N with 0.2 to 0.25 % water; screen analyses: 15.1 % above 4 mm, 41.1 % (without) and 65.8 % (with iron sulfate) between 2 and 4 mm | read (Google Patents); facts only | D-001, D-007 |
| SRC-8 | Laurent (Kemira), IFA Technical Conference, Chennai, 2002, https://www.fertilizer.org/wp-content/uploads/2023/01/2002_tech_laurent.pdf | Table 4: crystal transitions at 125.2 degC (13.25 kcal/kg) and 84.2 degC (4.03 kcal/kg) | taken over from ammonium-nitrate-1 (its SRC-8), not read again | scripts/balance.py |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT) | heat capacities, heat of fusion, heats of vaporization, vapour pressures | open-source packages, single values with the package named (library ADR 0037) | materials, scripts/balance.py |
| OPEN | US EPA AP-42 section 8.3 itself (www3.epa.gov) | - | refused (HTTP 403), not retried; its background report SRC-4 has the factors | - |

## D-001 Product and route

**Product**: granules of 98.5 wt% NH4NO3, 1.0 wt% magnesium sulfate, 0.2 wt% clay coating and
0.3 wt% water, 34.5 % N: the top of the BREF's range for AN (33.5 to 34.5 % N).

- **Magnesium sulfate** (fed as MgSO4.H2O) helps granulation and stabilises the granules. The
  amount is ASSUMED at the upper end of SRC-7's 0.1 to 1.0 wt%. SRC-7's screen data are for iron
  sulfate; that they hold for magnesium sulfate is ASSUMED. Magnesium
  nitrate was rejected: SRC-5 (5.2) finds it unsuited to high recycle. A limestone or dolomite
  filler was rejected: it dilutes the product towards calcium ammonium nitrate, which
  ammonium-nitrate-1 covers.
- **Coating**: 2 kg of clay per t, ASSUMED. SRC-4 names the material and gives no amount. The
  balance takes it as kaolinite. Its organic binder is cut off (D-010).

**Granulator: a rotary drum** on high dry recycle, chosen over two alternatives:

| | solution | recycle | why |
|---|---|---|---|
| rotary drum (chosen) | 94 to 96.5 wt% (SRC-5) | 1.5 to 2 | the neutraliser's own heat reaches this strength, so no final concentrator and no imported steam; lower temperatures |
| pan | 98 to 99.5 wt% | low | needs the final concentrator on MP steam and a melt near 448 K |
| fluidised bed | 98 to 99.5 wt% | low | as the pan, and a large fluidising air flow; the better choice where a small recycle matters most |

The price of the drum is the large recycle with its dust, conveyors and crusher.

**The sources disagree on the drum's feed.** SRC-5 (2.2.1) lists the drum among the high recycle
processes on 94 to 96.5 % solution. SRC-4 (2.2) says rotary drum granulators spray a **99.0 to
99.8 % melt**. SRC-5 is a pugmill licensor's overview; SRC-4 describes US plants tested around 1980.
We found no plant data that settle it. The entry follows SRC-5: that an AN drum runs on 95 wt%
solution is **ASSUMED**, and it carries the main argument for the drum. Two consequences:

- SRC-4's emission factors are for melt-fed drums. Using them here is a transfer to another feed,
  also ASSUMED (D-007), and no argument for the drum.
- If a drum needs SRC-4's melt, the plant needs ammonium-nitrate-1's final concentrator E-202 on MP
  steam again. The advantage over the pan and the fluidised bed in the table is then gone, and the
  recycle, the drying and the emission levels change too (open input).

## D-002 Capacity

500 kt/a in 8000 h, 62.5 t/h, ASSUMED: ammonium-nitrate-1's, so the two entries compare. One steady
state; start-up, shutdown and turndown are not modelled.

## D-003 Feeds

As ammonium-nitrate-1 D-003: liquid ammonia of ammonia-1, 60 wt% acid of nitric-acid-1, acid
preheated to 333 K, ammonia 0.05 % in excess at the neutraliser. The 0.04 wt% of ammonia it doses
into its melt is dosed here into the 95 wt% solution (SRC-2 2.2; amount ASSUMED).

## D-004 Reaction

As ammonium-nitrate-1 D-004: complete on the acid, -104 MJ/kmol (SRC-3).

## D-005 Neutraliser and evaporation

As ammonium-nitrate-1 D-005: 400 kPa(a), 453 K, 76 wt%, then a two-stage vacuum evaporator E-201 to
95 wt% at 423 K and 30 kPa(a) on the neutraliser loop (Q04) and the process steam (Q11). 95 wt% is
inside SRC-5's 94 to 96.5 % for high recycle processes, but below SRC-4's 99.0 to 99.8 % for drums
(D-001). SRC-6's 95 to 96 % melt below 160 degC (433 K) is a characteristic of **Uhde's pugmill for
CAN**, not a limit for a drum; taking it as a guide for this AN drum is ASSUMED. The 423 K (150 degC)
here is below it, but at the bound SRC-5 (4.1) gives for the same pugmill, where the AN stays below
150 degC. **E-202, E-205 and the MP steam of ammonium-nitrate-1 are dropped.**

## D-006 Process steam and condensate

As ammonium-nitrate-1 D-006: condensers E-203 and E-204, free ammonia neutralised in R-201, reverse
osmosis C-202. One change: E-203 also warms the cooling air (Q14, D-008). The condensate-acid
specification converges to 1.045 mol per mol instead of 1.05, as it does there (0.2 kg/h of acid).

## D-007 Granulation loop and abatement

- **Recycle 1.75 kg per kg of product** (spec `recycle`): the middle of SRC-5's 1.5 to 2, above
  SRC-6's minimum of 1.5. This is a **literature range, not plant data**. The cyclone dust, 0.15 kg
  per kg, comes on top.
- **G-401** at 388 K (115 degC, ASSUMED), inside SRC-7's 100 to 125 degC for AN. It is also below
  SRC-6's 120 degC, but that is Uhde's pugmill for CAN; its transfer to an AN drum is ASSUMED. The
  heat balance of the mixing gives 388 to 390 K (scripts/balance.py), so 388 K needs no heating or
  cooling.
- **DR-401**: granules leave at 368 K (ASSUMED, inside SRC-4's 66 to 124 degC) with 0.3 wt% water
  (ASSUMED; SRC-7: 0.2 to 0.25 %), the gas at 358 K (ASSUMED). All the free ammonia goes to the gas
  (ASSUMED).
- **SCR-401**: 15.1 % oversize (SRC-7), crushed in CR-401. The product draw is 36.5 % of the
  screened flow. SRC-7 finds 41 to 66 % in size, so some on-size granules return to hold the
  recycle; they are counted with the fines.
- **Dust before abatement**: 154 kg per t, the sum of SRC-4's 146 (drum granulator) and 8.1
  (cooler). Both transfers are ASSUMED: the 146 kg/Mg was measured on drums that SRC-4 describes as
  fed with 99.0 to 99.8 % melt, not 95 wt% solution; the 8.1 is for a rotary cooler, not a
  fluidised bed.
- **CY-401** returns 95 % of it, ASSUMED. SRC-5's over 95 % is for the cyclones of Uhde's pugmill
  plant, whose dust contains filler; no figure for an AN drum's dust was found.
- **S-301** brings the off-gas to **30 mg/Nm3 of dust and 50 mg/Nm3 of ammonia** (dry), SRC-2
  8.1.1's levels for emission points other than prill towers and granulators on molten AN. Those
  have 15 and 10 mg/Nm3. We read a drum on a 95 wt% solution as the former (ASSUMED); this is the
  more cautious reading (higher emissions). A drum on SRC-4's melt would fall under the latter. Result: 97 g of dust and 162 g of ammonia per t, inside
  EFMA's totals of 0.5 and 0.2 kg per t. The ammonia has little margin. The magnesium sulfate is
  soluble, so EFMA's "no insoluble solids" case applies; the clay is added after the scrubbed
  section.
- SRC-4's uncontrolled ammonia from drums, 29.7 kg/Mg, is far above the 0.42 kg/t free ammonia of
  this solution, so it cannot apply to this feed and is not used. A known difference is the feed:
  SRC-4's drums spray a 99.0 to 99.8 % melt, this one a 95 wt% solution. That is a possible reason
  for the higher loss, through a hotter melt or more ammonia added to it, but SRC-4 does not give
  the cause. The ammonia dosing (D-003) therefore stays an open input.
- The liquor, held at 30 wt% AN (ASSUMED) and neutralised in R-301, returns to the evaporator.

## D-008 Heat and power

Enthalpy basis as ammonium-nitrate-1 D-008, with the granules' heat of fusion, solid heat capacity
and crystal transitions (SRC-8, SRC-9).

**Autothermal drying.** The air cools the product in CL-401 (to 313 K, air to 330 K) and then dries
the granules, so one air flow does both. The arrangement is Uhde's pugmill plant's (SRC-5 4; SRC-1
9.4.5 after Uhde). Both sources claim autothermal running for **nearly all CAN grades, not for
straight AN**, and neither for a drum; the transfer to this AN drum is ASSUMED. That no fuel or
imported steam is needed here rests on **this entry's own heat balance** (scripts/balance.py), not
on those sources: the solution brings its sensible heat and its heat of crystallisation. The
balance shows that the heat suffices at the ASSUMED temperatures and moisture, not that the
granules dry in the time they have. The air, 203 000 Nm3/h, is what carries 4.04 MW out of the loop
at 358 K. H-401 warms the air by 5 K on surplus process steam, to lower its relative humidity
(SRC-6 for the practice, in the pugmill plant; its use here and the 5 K ASSUMED).

| stream | what | kW | from |
|---|---|---|---|
| R-101 | heat of reaction | 22 181 | 104 MJ/kmol x 767.8 kmol/h |
| Q03 | R-101 to D-101: process steam boiled at 453 K | 7 189 | script |
| Q04 | R-101's loop to E-201 | 6 909 | core (conversion duty, less Q03) |
| Q11 | process steam (E-203) to E-201 | 4 371 | script |
| Q14 | process steam (E-203) to the air conditioner H-401 | 368 | script |
| Q05 | E-203 surplus to cooling water | 3 054 | script |
| Q01, Q02 | E-204 to the ammonia vaporiser and the acid preheater | 5 440, 1 226 | script |
| Q06 | E-204 to cooling water | 7 562 | script |
| Q09 | E-206 to cooling water | 2 165 | script |
| Q12, Q13 | R-201, R-301 to cooling water | 37 in all | core |
| P1 | fans at 10 kPa, efficiency 0.75 (ASSUMED) | 891 | script |
| P2 | pumps, the neutraliser loop, RO, vacuum pumps (ASSUMED as ammonium-nitrate-1, with the scrubber's circulation) | 269 | script |
| P3 | drums, elevators, screens, crushers (ASSUMED allowances per machine, listed in the script) | 1 080 | script |

The plant's energy balance closes within 0.1 % of the heat of reaction, without the electricity's
heat (L-3). Electricity is 35.8 kWh per t, of which 17.3 are the ASSUMED drives; EFMA's range for
new solid AN plants is 25 to 60. The scrubber cools the gas to 307 K and evaporates 112 kg of
permeate per t less its bleed, so the effluent is smaller than ammonium-nitrate-1's.

**Against ammonium-nitrate-1's prills, per t of product**: no MP steam (41 kWh there), 35.8 against
14.0 kWh of electricity (its product handling is cut off, here the drives are in), 205 against
284 kWh of cooling water, 97 against 85 g of dust, 162 against 57 g of ammonia.

## D-009 Hazards and safeguards (concept level)

ammonium-nitrate-1's D-009 holds here in full: decomposition above the melting point (169 degC),
explosion under confinement or contamination, pH control, impurity limits, saturated steam only,
trips and water drench on the neutraliser, low-flow and high-temperature trips on solution pumps.
The adiabatic rise of the neutraliser is the same 321 K if no water boiled. The melt at 448 K and
its pumps do not exist here. The granulation loop adds the following (our engineering judgement from
the impurity and heating hazards of SRC-2 section 6, to be tested in a HAZOP):

- **Contamination accumulates in the recycle.** Oil, grease, coating agents and plastics return
  with the solids. Organic matter sensitises AN. Coated or swept-up product must not be recycled;
  lubricants must not reach the product; the coating drum sits after the last recycle draw.
- **The crusher and elevators** put friction and impact on hot AN. Trapped metal, hot bearings and
  blockages are ignition sources for a decomposition: metal detection, bearing temperature, motion
  and blockage trips.
- **Deposits** in drums, ducts and cyclones can be heated or confined: no fired air heater (D-008
  needs none), temperature alarms and trips on the dryer, water deluge, regular washing. Copper,
  zinc and their alloys stay out of AN service.
- **Dust** is an oxidiser, not a fuel; mixed with organic matter it is dangerous. The wet scrubber
  avoids filter bags with organic fibres.

No HAZOP has been done. MTT and TD24 need calorimetry.

## D-010 Preliminary LCI

One product, no allocation. In lca/mappings.yaml ammonia is linked to ammonia-1, acid to
nitric-acid-1 and the clay to the shared clay entry (a proxy). Electricity, cooling water and the
effluent use the shared mappings. **Magnesium sulfate is a gap**: no library producer and no shared
entry. The dust (AN and magnesium sulfate) takes the shared size split for a drum granulator behind
a wet scrubber, which its own entry calls very uncertain. Cut off or excluded, with reasons in
lca/lca.yaml: loading, the coating's binder, membranes, N2O from decomposition, vents, coating and
handling dust, leaks.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| flows and compositions but the feeds' | propagate: ten specs, three reactors, separators, tears S31, S42, S47 | reactions, shares, targets |
| Q04, Q12, Q13 | propagate: conversion duties | the heat of reaction, Q03 |
| other duties, P1 to P3, temperatures of S10, S15, S27 to S31, S47 | scripts/balance.py | any stream: rerun, enter, propagate again |
| water shares of D101, E201, DR401; shares of S301; the air ratio | by hand from the script's printout (L-1) | targets or recycles |
| LCA outputs | cheme assess lca --write | the flowsheet, lca.yaml or process.yaml |

## Core limits hit

- **L-1** A design specification cannot vary a separator's recovery, and no specification targets a
  heat balance. The shares and the air ratio are entered by hand (as ammonium-nitrate-1's L-1).
- **L-2** No property model for AN solutions and no solid phase: temperatures of the evaporator,
  granulator and dryer come from the sources or are ASSUMED; the script uses constant heat
  capacities. Solid streams are carried without a phase.
- **L-3** Separators and mixers have no energy balance; the loop's balance is in the script. Heat
  from fans and drives is left out; it would raise the air demand.
- **L-4** No particle size balance: the granulator is a mixer and the screens a splitter. Nucleation,
  layering and the stability of the loop are not modelled.

## Open inputs

- **The drum's feed strength**: 94 to 96.5 % solution (SRC-5) or 99.0 to 99.8 % melt (SRC-4). The
  choice of the drum and the absence of imported steam depend on it (D-001).
- Plant data of an AN drum granulation loop: recycle ratio, screen cuts, drying duty and rate,
  cyclone efficiency, drives. None found in the open; several values are transferred from Uhde's
  pugmill for CAN (D-005, D-007, D-008).
- Dust and ammonia from a drum fed with 95 % solution: SRC-4's 146 and 29.7 kg/Mg are for melt-fed
  drums (D-007).
- The amounts of magnesium sulfate and coating, and the granules' stability against caking,
  transitions and detonation (the EC test). No claim is made that this composition passes it.
- Dust to the gas with magnesium sulfate and modern drum internals; SRC-4's factors are decades old.
- Whether a permit would hold this plant to EFMA's 15 and 10 mg/Nm3 (D-007).
- A producer or background entry for magnesium sulfate.
- The heat of dissolution and hydration of the magnesium sulfate (neglected), the moisture of the
  ambient air (taken dry).
- AP-42 section 8.3 itself and the JRC's English BREF (source register).
- ammonium-nitrate-1's open inputs on the evaporator, condensate and N2O apply here too.
