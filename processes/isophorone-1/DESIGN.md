# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Isophorone by the liquid-phase self-condensation of acetone with dissolved potassium hydroxide,
a new continuous Tier 2 entry of the library, issue ChemE-as-Code/process-library#1415. Concept
stage: design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

**Clean-room build.** Every number here comes from the open sources of the register below
(patents on Google Patents, open-source property packages); no encyclopedia, handbook or
licensed database was read for it. Facts are restated in our own words; nothing is copied.

Starting point (2026-12-10): library `main` at 162248c7 with the core pin v1.14.0 (067587f).
Templates: `propylene-glycol-1` (structure, design specifications and tears, balance-output
script on modified UNIFAC), `2-ethylhexanol-1` (an aldol condensation with aqueous base, a lumped
heavies compound) and `acetic-anhydride-1` (Atlas manifest, LCI). Requires cheme-as-code 1.14
(plant.yaml).

## Source register

"Read" means the passage named was read in this work (2026-12-10), through Google Patents' text
(OCR for the older patents; values flagged where the OCR was unclear).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Public issue ChemE-as-Code/process-library#1415 | the scope: isophorone from three acetone units; diacetone alcohol, mesityl oxide and hexylene glycol as boundary notes; MIBK in #1350; acetone from acetone-1 | read | D-001 |
| SRC-2 | DE 1 095 818 B, Bergwerksgesellschaft Hibernia AG (filed 1958, published 1960-12-29), Verfahren zur Herstellung von Isophoron, https://patents.google.com/patent/DE1095818B/en | claim 1 and description: 150-250 degC, alkali below 0.1 wt% (about 0.07 %), water below 20 wt%, 10-80 atm (own pressure), 10-120 min, flash, the aqueous phase largely recycled, a distillative workup (vacuum named only in comparative test I(a), the prior art); **comparative test II** (the invention): 80 parts acetone, 20 parts water, 0.04 parts NaOH, 220 degC, about 30 min: **28 % of the acetone converted, of it 78 % to isophorone, 9 % to mesityl oxide, 13 % to higher condensates**; comparative I(a) (prior art, 210 degC, 33 % water, 0.33 % NaOH): 36 % converted, 41/6/53 %; I(b) (180 degC, 1 % NaOH): 16 % converted, 47/31/22 %; the examples' yields partly illegible in the OCR | read (machine translation of the OCR text); patent, facts only | D-004, D-012 |
| SRC-3 | US 3,497,558 A, Gulf Oil Canada Ltd (1970), Autocondensation of acetone, https://patents.google.com/patent/US3497558A/en | 0.001-0.5 wt% KOH or NaOH (0.005-0.1 preferred), fed as 25-50 wt% aqueous hydroxide; 130-235 degC for isophorone (claim 9); **Example I**: 0.06 wt% KOH, 2.0 wt% water, 215-220 degC, 5 min: 7.0 % mesityl oxide, 17.4 % isophorone, 6.4 % higher condensates, 8.8 % water, 60.4 % acetone; Example II (15 min): 8.5/18.4/9.6/9.8/53.7 %; Example IV (continuous, 0.025 wt% KOH, 0.83 wt% water, 30 min): 7.8/14.8/6.0/9.0/62.4 %; mesityl oxide reaches its equilibrium share within minutes and is then consumed | read (OCR, some table values illegible) | D-003, D-004, D-012 |
| SRC-4 | US 8,889,914 B2, Evonik Degussa GmbH (2014), Method for producing isophorone, https://patents.google.com/patent/US8889914B2/en | description and claims 2-7: liquid phase 100-250 degC (180-250 preferred), 5-50 bar (20-50 preferred), NaOH or KOH below 1 wt% (below 0.2 preferred; NaOH 0.015-0.05 wt%), water below 40 wt%; hydrolysis 100-300 degC (210-260), 1-200 bar (20-60), water 30-90 wt%, catalyst 0.05-1 wt%; phase separation 20-70 degC, 20-60 bar; wastewater column 20-60 bar, vapour 200-300 degC, vapour to the hydrolysis; flash of the bottoms below the column's pressure, the water to the reaction; **Example**: crude cooled to 40-60 degC, organic to aqueous 1:4, the aqueous phase about 1 wt% isophorone; the wastewater distillation returns virtually all the isophorone and 75 wt% of the water to the hydrolysis, the flash a further 25 wt% of the water; prior art cited: KOH gives up to 7 % more isophorone than NaOH at the same selectivity (DE 25 20 681), Aristech's oxidic Mg/Al catalysts (gas phase) 30 % conversion at 76 % selectivity, Elf's hydrotalcite (liquid) 38 % at 51 %, Union Carbide's 24 % at 47 % | read | D-001, D-004, D-006 |
| SRC-5 | US 9,035,102 B2, Evonik Degussa GmbH (2015), Hydrolysis of the residues obtained in the production of isophorone to recover isophorone and acetone, https://patents.google.com/patent/US9035102B2/en | the same process stages and ranges as SRC-4; **Example**: residue (after the first hydrolysis) 0.12 kg per kg isophorone; a second hydrolysis of the residue at 240 degC and 36 bar recovers 23 wt% of it as acetone, isophorone, phorone, diacetone alcohol and mesityl oxide, saving 0.04 kg acetone per kg isophorone | read | D-006, D-007 |
| SRC-6 | US 8,884,066 B2, Evonik Degussa GmbH (2014), Process for preparing isophorone in the presence of at least one defoamer in the wastewater column in the workup section, https://patents.google.com/patent/US8884066B2/en | the stages: reaction (tubular reactor, reactive distillation or fixed bed); workup into a) acetone, water and low boilers to the reactor, b) a side stream with coloured substances, c) isophorone, higher condensates and water to the hydrolysis; hydrolysis preferably in a reactive distillation column; phase separation, the organic phase neutralised and distilled; wastewater column with a defoamer (0.01 wt% in the example); organic content of its feed below 5 wt% | read | D-001, D-005 to D-007 |
| SRC-7 | Web search result quoting Evonik's VESTASOL IP technical data sheet (products.evonik.com, document 52000938) | "essentially alpha-isophorone with up to 3 % of the beta-isomer"; acid content at most 0.01 wt% as acetic acid (ASTM D 1613). The sheet itself returned 404 when fetched | search snippet only, not read | D-002 (product note only) |
| SRC-8 | PubChem CID 6544 (isophorone) cross-references, https://pubchem.ncbi.nlm.nih.gov | ChEBI CHEBI:34800, CAS 78-59-1 | read 2026-12-10 | chemicals registry |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's `props` environment, C. Bell, MIT) | liquid formation enthalpies (acetone CRC, water ATcT, mesityl oxide and 2-(1-cyclohexenyl)cyclohexanone WebBook); isophorone's gas formation enthalpy (Yaws) and heat of vaporization at 298.15 K (Morgan-Kobayashi estimate); liquid heat capacities (HEOS_FIT; ZABRANSKY_SPLINE_C for mesityl oxide; DADGOSTAR_SHAW estimates for isophorone and the C12 stand-in); heats of vaporization; vapour pressures (HEOS_FIT, WAGNER_POLING, ANTOINE_WEBBOOK, AMBROSE_WALTON); liquid volumes; modified UNIFAC (Dortmund) groups and DOUFIP2016 parameters; identifiers (InChIKey, PubChem CID) | open-source packages queried 2026-12-10; single values with their source (library ADR 0037); the underlying works not read here | materials, reactions, scripts/balance.py, chemicals registry |
| SRC-10 | processes/acetone-1, propylene-glycol-1, 2-ethylhexanol-1 (this library) | acetone-1 makes acetone (cumene route); the templates named above | library, internal | D-001, D-003, D-011 |
| SRC-11 | Ullmann's Encyclopedia (Acetone; Ketones), Kirk-Othmer, process-economics reports on isophorone | - | not read (licensed); named in issue #1415 as leads | leads only |

## D-001 Route and boundary (2026-12-10)

Decided: the **liquid-phase self-condensation of acetone with dissolved KOH**, with the acetone
recycle, the hydrolysis of the higher condensates, decanting, distillation and the
high-pressure wastewater column whose vapour feeds the hydrolysis: the process stages of
Evonik's patents (SRC-4, SRC-6), with the per-pass yields of the older Hibernia patent (SRC-2).
Boundary: the plant gate. Acetone from its producer (acetone-1, SRC-10), KOH bought in,
the product to storage, the residue to incineration, the alkaline wastewater to the site's
treatment. Diacetone alcohol and mesityl oxide are intermediates inside the plant, not products
(SRC-1); hexylene glycol (diacetone alcohol hydrogenated) and MIBK (mesityl oxide hydrogenated,
issue #1350) are other entries.

Rejected:
- **Vapour-phase condensation over solid bases** (Mg/Al oxides, hydrotalcites, 200-400 degC):
  the open sources give only laboratory conversions and selectivities (SRC-4's prior-art list:
  24 to 38 % conversion at 47 to 76 % selectivity) and no workup; a later entry (isophorone-2) if
  wanted.
- **Mesityl oxide or diacetone alcohol as co-products**: the patents recycle the low boilers
  (SRC-6); selling them is a market choice outside this entry.
- **The side stream of coloured substances** (SRC-6, fraction b): no amounts given; not modelled
  (L-4).

## D-002 Capacity, product and operating hours (2026-12-10)

40 kt/a of isophorone in 8000 h (5 t/h), ASSUMED: a normalisation basis for the inventory, not a
claim about any plant; no open source read here gives a plant capacity. Product: 99.96 wt%
isophorone, 0.04 wt% higher condensates (C-302's split, D-007), cooled to 313 K. The
beta-isomer (commercial grades hold up to about 3 % of it, SRC-7, a search snippet) and the
colour bodies are not modelled; no commercial specification was read.

## D-003 Feeds (2026-12-10)

- **Acetone** from acetone-1, taken as pure. 1.418 kg per kg of isophorone (design specification
  `rate`: 40 kt/a).
- **KOH** counted as 100 % KOH and dissolved in the flash condensate S24, which SRC-4 uses to
  dilute the catalyst (SRC-3 doses 25-50 wt% solutions; the water of such a solution would be a
  small extra feed, not modelled); the design
  specification `catalyst` holds **0.06 wt% KOH in the reactor feed** (SRC-3, Example I; inside
  SRC-2's below 0.1 % and SRC-4's below 1 %). The KOH is not recovered: it leaves with the
  wastewater, so the fresh KOH equals what the wastewater carries (3.7 g per kg of isophorone).
  KOH rather than NaOH because the issue names it and SRC-4 relays that KOH gives up to 7 % more
  isophorone at the same selectivity; the yields used (D-004) are from a NaOH example and are not
  raised for it.

## D-004 Reaction (2026-12-10)

Chemistry: 2 acetone -> diacetone alcohol -> mesityl oxide + water; mesityl oxide + acetone ->
isophorone + water; further acetone -> higher condensates. Modelled reactions (process/
reactions.yaml): IPF (3 acetone -> isophorone + 2 water), MOF (2 acetone -> mesityl oxide +
water), HCF (4 acetone -> C12H18O + 3 water), MOIP (mesityl oxide + acetone -> isophorone +
water). Diacetone alcohol is not a component: it is dehydrated at these temperatures (SRC-3 makes
it below 50 degC).

- **R101: the per-pass figures of SRC-2's comparative test II**: 28 % of the inlet acetone
  converted; of the converted acetone (acetone units) 78 % to isophorone, 9 % to mesityl oxide,
  13 % to higher condensates. As conversions of the inlet acetone: IPF 0.2184, MOF 0.0252, HCF
  0.0364. That example ran with NaOH at one set point, 220 degC for about 30 min, with 20 wt%
  water in the feed (SRC-2's figure; SRC-3's examples use 2 wt% or less). The design matches the
  water (about 20 wt%, D-005) and the outlet (493.15 K), **but R-101 is an adiabatic bed that runs
  from 442 to 493 K**: most of it is colder than SRC-2's 220 degC, so the residence time for 28 %
  is unknown and longer than SRC-2's 30 min (open input).
- **R102: 75 % of the mesityl oxide leaving R101 takes up a third acetone, and all of the
  mesityl oxide converted goes to isophorone, none to higher condensates**: both ASSUMED. The
  patents recycle the mesityl oxide (SRC-6); SRC-3 shows it reaching an equilibrium share within
  minutes and then being consumed to isophorone **and** higher condensates, in a share no open
  source gives. In the steady state R102 consumes as much mesityl oxide as R101 forms (5.39 kmol/h
  each, `cheme process streams`), and that route makes 14.9 % of the isophorone; the 75 % sets the
  recycle load, but the all-to-isophorone assumption lifts the yield. **Sensitivity**
  (scripts/balance.py, `MO_TO_HEAVIES`): each 10 % of the converted mesityl oxide lost to higher
  condensates instead raises the acetone by 0.9 % per kg of isophorone (with the acetone MOIP no
  longer uses and the hydrolysis's 20 % credited; about 1.5 % without those credits); all of it
  lost gives 1.564 kg/kg (+10 %).
- **Adiabatic reactor** at 5.0 MPa(a) (SRC-4: 5-50 bar; the effluent's bubble pressure at 493 K
  is 3.37 MPa(a), its bubble point at 5.0 MPa(a) 521 K, a margin of 28 K; acetone's critical
  temperature, 508 K, is 15 K above the outlet; scripts/balance.py): the reaction heat (1.52 MW) raises the feed from 442 K to
  493 K. Residence time not sized (SRC-2: about 30 min; SRC-3: 5 to 30 min).
- **Heats of reaction** (liquid, 298.15 K, SRC-9): IPF -133.7, MOF -9.6, HCF -152.7, MOIP
  -124.1 kJ/mol. Isophorone's liquid formation enthalpy is an estimate (Yaws gas value less a
  Morgan-Kobayashi heat of vaporization); HC's is its stand-in's (D-008). Uncertain to perhaps
  20 kJ/mol (our judgement).

**Cross-check (independent of the yields used):** the reactor effluent S7 holds 16.3 wt%
isophorone, 2.2 wt% higher condensates and 0.6 wt% mesityl oxide; SRC-3's Examples I, II and IV
(215-220 degC, no recycle, 2 % water) end at 14.8 to 18.4 wt% isophorone, 6 to 10 % higher
condensates and 7 to 8.5 % mesityl oxide. The isophorone agrees; our mesityl oxide is lower
because R102 converts it, and our higher condensates lower because SRC-2's water-rich feed (its
point) suppresses them.

**Overall yield:** 1.418 kg acetone per kg isophorone, 88.9 % of the stoichiometric 1.261 kg/kg,
with all the recycled mesityl oxide to isophorone (the sensitivity above).

## D-005 Acetone recovery (2026-12-10)

C-101 (150 kPa(a) at the head) takes 99.9 % of the acetone, 99 % of the mesityl oxide, 70 % of
the water and 0.2 % of the isophorone overhead to the reactor (SRC-6's fraction a); the rest
goes to the hydrolysis (SRC-6's fraction c). **The water share, 0.70, is chosen so that the
reactor feed holds 19.4 wt% water**, the 80:20 acetone to water of SRC-2's example (0.62 gave
15 %, 0.75 about 23 %, in an earlier iteration). A design specification cannot vary a separator's share (L-5), so it
was set by hand. Reflux ratio 1, ASSUMED.

## D-006 Hydrolysis, phase separation and the wastewater column (2026-12-10)

- **R201**: C-101's bottoms are pumped to 3.8 MPa(a) and mixed with C-401's vapour; the
  hydrolysis runs at 3.6 MPa(a) (SRC-5's 36 bar). The vapour brings more heat than the liquid
  needs, so the mixture boils: R-201 is adiabatic at the bubble point, 511.5 K (SRC-5: 240 degC,
  513 K), two-phase, and needs no steam of its own. **20 % of the higher condensates split back
  to acetone, ASSUMED so that the residue is SRC-5's 0.12 kg per kg of isophorone** (0.121 in the
  balance). The real products (acetone, isophorone, mesityl oxide, phorone) are lumped as
  acetone. Water in the hydrolysis 57 wt% (SRC-4: 30-90 %); KOH 0.13 wt% (SRC-4: 0.05-1 %).
  SRC-6 prefers a reactive distillation column; here a vessel and the cooler E-201.
- **V201** at 323 K and 3.5 MPa(a) (SRC-4: 40-60 degC, at the hydrolysis pressure): the aqueous
  phase takes 97 % of the water, all the KOH, 60 % of the acetone, 10 % of the mesityl oxide and
  1.6 % of the isophorone, which gives it **0.99 wt% isophorone, SRC-4's "about 1 wt%"**; ASSUMED
  split. Our organic-to-aqueous ratio is 1:1.37 by mass, not SRC-4's 1:4: the patent's example
  plant evidently carries more water in the hydrolysis loop; the duties of that loop scale with
  it (open input).
- **C401** at 3.7 MPa(a) (SRC-4: 20-60 bar, vapour 200-300 degC; ours 520 K): all the isophorone,
  acetone and mesityl oxide and **75 % of the water as vapour to the hydrolysis (SRC-4,
  Example)**. A defoamer (SRC-6) is not modelled.
- **F401**: the bottoms flash to 300 kPa(a); **25 % of their water to the reactor**, our reading of
  SRC-4's "a further 25 wt%" (the alternative reading, a quarter of the column's feed water,
  would leave the bottoms almost dry, which the spent KOH rules out). **Cross-check:** an
  adiabatic flash from 520 K to 300 kPa(a) vaporises 23.4 % of the water (scripts/balance.py), so
  the reading is consistent; the 18 kW difference is within the estimate.
- **Wastewater**: 0.301 kg per kg of isophorone with 1.2 wt% KOH; the organics the real
  wastewater carries (SRC-6: below 5 wt% in the column's feed; here all go overhead) are not
  modelled (L-4); its neutralisation is outside the boundary.

## D-007 Purification (2026-12-10)

The organic phase is neutralised before distillation (SRC-6); the acid is not modelled (L-4).
C-301 (110-130 kPa(a)) takes all the acetone, mesityl oxide and water and 0.2 % of the
isophorone overhead to the reactor; C-302 (10-15 kPa(a)) takes 99 % of the isophorone and 0.4 %
of the higher condensates overhead (99.96 wt% isophorone); its bottoms are the residue
(0.121 kg/kg, 92 wt% higher condensates). Splits and refluxes (1 and 0.5) ASSUMED.

## D-008 Components and the higher condensates (2026-12-10)

Acetone, water, mesityl oxide, isophorone and KOH are themselves. **HC lumps every higher
condensate as one C12H18O compound** (four acetone less three water), so the lump's element
balance is exact; its properties are those of the isomer 2-(1-cyclohexenyl)cyclohexanone (CAS
1502-22-3), which the `chemicals` package holds, ASSUMED (no property data of the xylitones or
isoxylitones are in the open packages). Its normal boiling point (538 K) is above isophorone's
(488 K), as the heavies are.

## D-009 Temperatures, heat and power (2026-12-10)

scripts/balance.py (balance-output contract, library ADR 0027): modified UNIFAC (Dortmund)
bubble points with thermo's vapour pressures, ideal vapour; liquid enthalpies from thermo's heat
capacities, vapours adding thermo's heats of vaporization; heats of mixing and the two liquid
phases left out of the bubble points (L-2). Results per kg of isophorone: MP steam 2.11 kWh
(E-101 0.52, C-101 1.58), HP steam 1.24 kWh (C-301 0.20, C-302 0.08, C-401 0.96), together
12.1 GJ/t; cooling water 3.63 kWh; electricity 0.026 kWh (pumps 0.021 by V dP at 0.65
efficiency, the vacuum system an ASSUMED 25 kW). The plant's energy balance closes (scripts/
balance.py: in = out to 0.000 %) **by construction**: every reboiler and cooler duty is the
residual of its unit's balance, so the closure checks the bookkeeping, not the design; F-401's
-18 kW (its 25 % flash share is given, not computed from its heat; the adiabatic flash gives
23.4 %) is the only free residual. Steam levels: MP 1500 kPa(a) (471 K) where the approach allows
(E-101 29 K, C-101 91 K), HP 6000 kPa(a) (549 K) for C-301 (502 K), C-302 (452 K) and C-401
(520 K, 29 K approach), ASSUMED; a hot-oil system is the alternative.

**No heat integration** beyond C-401's vapour into the hydrolysis: the hydrolysate's 4.7 MW
(E-201) and C-101's 11.6 MW condenser go to cooling water while E-101 and the reboilers take
steam. A feed-effluent exchanger on R-101 would only move duty between E-101 and C-101's
reboiler (the hot effluent feeds C-101). **The 12.1 GJ/t is therefore an un-integrated upper
figure, not a design value.** The first heat-integration step is the pairing of E-201 (4.6 MW
released between about 511 and 323 K, now to cooling water) with C-401's reboiler (4.8 MW of HP
steam at about 520 K): the hydrolysate is too cold to boil C-401 directly, so this needs a heat
pump, a lower C-401 pressure or a re-arranged hydrolysis, which is an open input, as are C-101's
condenser and the other pairings.

## D-010 Hazards and operability (2026-12-10)

- **Thermal screening** (`cheme process reactor-hazards`): R-101's design adiabatic rise is 51 K
  at the design conversion (scripts/balance.py). Core's screen takes the whole feed as
  accumulated and fully converted: IPF alone gives an adiabatic rise of 230.0 K and an MTSR of
  672.2 K, HCF 197.1 K. These are worst-case bounds; the real conversion is limited (28 % per
  pass), but the 28 % rests on SRC-2's single 220 degC set point while the adiabatic bed runs
  from 442 to 493 K (D-004), and a reactor under pressure at 493 K with this potential needs the
  MTT and a TD24 from calorimetry (open, L-3). R-102's step adds 10.6 K; R-201 0 K
  (endothermic).
- **Control basis of R-101 (concept, for the next stage):** the outlet temperature is held by
  trimming E-101's feed temperature; the KOH is dosed in ratio to the reactor feed (the catalyst
  sets the rate); a high outlet-temperature trip stops the KOH dosing and the feed heating; R-101
  has relief sized for the runaway and fire cases. The effluent's bubble point at 5.0 MPa(a) is
  521 K, 28 K above the outlet, and acetone's critical temperature 15 K above it: a temperature
  excursion boils the reactor before it reaches the screen's MTSR.
- **Acetone and mesityl oxide** are highly flammable liquids; R-101 holds about 31 t/h of a
  mainly acetone liquid at 493 K and 5.0 MPa(a), close to acetone's critical temperature
  (508 K, SRC-9): a leak flashes. Relief and the layout are next-stage items.
- **Hot caustic under pressure**: R-201, C-401 and the flash run with aqueous KOH at up to 520 K
  and 3.75 MPa(a): caustic stress-corrosion cracking decides the material (open input).
- **Vacuum column C-302**: air ingress into hot isophorone (452 K at the bottom).

## D-011 Preliminary gate-to-gate LCI (2026-12-10)

`lca/lca.yaml` takes every exchange of the design case per kg of isophorone (`cheme assess lca
--write`, `lca/dataset.yaml`). One product; the residue and the wastewater are wastes, so no
allocation.
- **Linked** (`lca/mappings.yaml`): feed:ACEF to acetone-1 (`product:ACETONE`, kg for kg),
  feed:MPS and feed:HPS as heat from steam (kWh; the background does not distinguish pressure
  levels). Electricity, cooling water and the wastewater go through the shared lci/mappings.yaml.
- feed:KOHF (3.7 g per kg, as 100 % KOH) links through its registry slug to the shared
  `potassium-hydroxide` entry (market for potassium hydroxide, KOH 100 %); no library producer.
- **Gap:** product:RES (no shared treatment entry for an
  organic residue, as ethanolamines-1's and propylene-glycol-1's residues).
- **Emission exclusions:** fugitive, storage and vacuum-vent emissions; the organics of the real
  wastewater.
- The neutralising acid (organic phase, wastewater) is outside the model (D-006, D-007).

## D-012 Benchmarks (2026-12-10)

`benchmarks/oxygenates.yaml`:
- `ip-specific-acetone`: 1.418 t per t, against 1.261 to 1.617 t/t, our reading of SRC-2's
  comparative test II: the stoichiometric floor (3 x 58.08 / 138.21) and the consumption at its
  78 % isophorone yield on converted acetone without recycling the mesityl oxide or hydrolysing
  the condensates. Partly dependent: the dataset takes its per-pass yields from the same example;
  the KPI tests what the recycles and the hydrolysis make of them.
- `ip-specific-steam`: 3349 kWh/t (12.1 GJ/t), `no_open_reference`: no open plant figure for the
  steam of an isophorone plant was found.
- `ip-specific-electricity`: 26 kWh/t, `no_open_reference`.

## D-013 Coverage and registry (2026-12-10)

A new `coverage.yaml` entry `isophorone` (rank appended after the last, provisional), covered by
this process at Tier 2; a new registry substance `isophorone` (CAS 78-59-1, CHEBI:34800 by
PubChem's cross-reference, InChIKey and CID from SRC-9 and PubChem). Mesityl oxide and the higher
condensates appear only inside the flowsheet, not in the Atlas manifest, so they need no registry
entries.

## ASSUMED values (list)

1. Capacity 40 kt/a and 8000 h (D-002).
2. KOH counted as 100 % KOH, dissolved in the recycled flash water (D-003).
3. SRC-2's NaOH yields taken for KOH (D-003, D-004).
4. R-102: 75 % of the mesityl oxide converted per pass (D-004).
5. All the converted mesityl oxide to isophorone, none to higher condensates; sensitivity +0.9 % acetone per 10 % lost (D-004).
6. Reactor pressure 5.0 MPa(a) and feed pump discharge 5.2 MPa(a) (D-004).
7. C-101's split (acetone 0.999, mesityl oxide 0.99, water 0.70, isophorone 0.002), head 150 kPa(a), reflux 1 (D-005).
8. R-201's conversion 0.20 of the higher condensates, set to SRC-5's residue (D-006).
9. The hydrolysis products lumped as acetone (D-006).
10. V-201's split (water 0.97, KOH 1, acetone 0.6, mesityl oxide 0.1, isophorone 0.016) (D-006).
11. C-401: acetone and mesityl oxide all overhead (D-006); its pressure 3.7 MPa(a).
12. F-401 at 300 kPa(a); the reading of SRC-4's 25 % (D-006).
13. C-301's split and reflux 1, 110-130 kPa(a) (D-007).
14. C-302's split (isophorone 0.99, HC 0.004), 10-15 kPa(a), reflux 0.5 (D-007).
15. HC as one C12H18O compound with the properties of 2-(1-cyclohexenyl)cyclohexanone (D-008).
16. Isophorone's liquid formation enthalpy (an estimate) (D-004).
17. KOH's heat capacity as the molten salt's (materials.yaml).
18. Steam levels MP 1500 and HP 6000 kPa(a); cooling water 298/308 K (D-009).
19. Pump efficiency 0.65; vacuum system 25 kW (D-009).
20. Product and wastewater cooled to 313 K; hydrolysate to 323 K inside SRC-4's 40-60 degC.
21. No heat integration beyond C-401's vapour (D-009).
22. The neutralisation, the coloured-substances side stream and the defoamer not modelled (D-006, D-007, L-4).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2 and every flow and composition but the feeds' | propagate: two specs, R101, R102, R201, six separators, tears S3 and S11 | reactions.yaml, the conversions, the splits, the targets |
| C-101's water share | by hand, for about 20 wt% water in S3 (D-005) | anything upstream of S3 |
| R-201's conversion | by hand, for 0.12 kg residue per kg (D-006) | R101's yields, C-302's split |
| the temperatures of S3 to S5, S8 to S13, S17 to S19, S21 to S23, S25; Q1 to Q12, P1 to P3 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.14.0)

- `specs:` with two design specifications: a feed for an annual product and a feed for a mass
  fraction in a stream (ADR 0070)
- per-reaction `conversion:` on three conversion steps, one with three parallel reactions
- `recovery:` component separators on six steps
- `tears:` on two recycles (ADR 0060)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column model: C-101, C-301, C-302, C-401 and the flash are component
  splits, their duties from the script.
- **L-2** No property package covers acetone, its condensation products, water and dissolved
  KOH: the bubble points, latent and sensible heats stay outside core in the script, on modified
  UNIFAC with one liquid phase assumed.
- **L-3** reactor-hazards gives no MTT without heats of vaporization at the reactor's pressure
  and no TD24 without calorimetry.
- **L-4** Not modelled: the neutralisation acids and their salts, potassium salts of organic
  acids, the coloured-substances side stream, the organics in the wastewater, the beta-isomer.
- **L-5** A design specification cannot vary a separator's share, so C-101's water share and
  R-201's conversion were set by hand to their targets.

## Open inputs

- An open plant figure for steam, electricity and acetone per t of isophorone (D-012); heat
  integration (D-009).
- Per-pass data with KOH at the design point over the adiabatic bed's 442-493 K, the conversion
  of recycled mesityl oxide and its split between isophorone and higher condensates, and the
  residence time (D-004).
- The hydrolysis loop's water (SRC-4's 1:4 phase ratio against our 1:1.37) and the products of
  the hydrolysis (D-006).
- Composition and properties of the higher condensates (D-008).
- An LCI entry for incinerating an organic residue; a library producer of KOH (D-011).
- Calorimetry for R-101 (MTT, TD24) and the material for hot caustic (D-010).
- A commercial product specification (D-002).
