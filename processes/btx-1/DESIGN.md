# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Benzene, toluene and mixed xylenes from catalytic reformate, issue
ChemE-as-Code/process-library#633, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 31ba5464 with the core pin v1.13.0, and the
manifest-only entry of this folder (`process.yaml`, `README.md` and the hand-written Tier 1
dataset `lca/datasets/btx-reformate-extraction.yaml`: the LVOC BREF's utility midpoints for BTX
extraction units with the DOE reformate slate; process-library#381). This change keeps the
entry's id, coverage rank (18), family and registry slugs and the route (sulfolane extraction of
reformate), and replaces the Tier 1 dataset by one generated from the flowsheet (D-012). Seven
library plants that linked the Tier 1 dataset are relinked in the same change (D-011).
Templates: `propylene-oxide-1` and `vcm-1` (upgrades in place, balance-output script), `hda-1`
(fired heat as heat from natural gas), `styrene-1` and `acetone-1` (mass allocation among
co-products with a recorded deviation). Requires cheme-as-code 1.13 (plant.yaml).

Revision for issue ChemE-as-Code/process-library#648 (2026-12-03, from `main` at c0df0b04): the
feed is no longer the US DOE slate (8.5 wt% benzene) but the reformate of catalytic-reforming-1,
the Atlas producer `feed:RFF` links (its stream S29, 0.9 wt% benzene). The extraction and
fractionation are re-solved on it (D-013); D-002 to D-008, D-010 and D-012 carry the new numbers.
The product keys and grades are unchanged, so the seven consumers keep their links (D-011).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, chapter 4 | 4.2.2.2 (feeds; sections: extraction, clay treatment, distillation), 4.2.2.2.1 (liquid-liquid extraction or extractive distillation; dry and wet solvents; the sulfolane liquid-liquid process most common where benzene, toluene and mixed xylenes are recovered, extractive distillation sufficing where only benzene and toluene are; the extractor, stripper with its overhead returned to the extractor, vacuum recovery column, raffinate wash column, water stripper, closed solvent and water circuits, the regenerator on a small slipstream, more degradation when air leaks in; raffinate to gasoline, steam cracking or solvents; clay treatment of the extract in mild conditions), 4.2.2.2.2 (benzene column first, benzene 99.8 to 99.95 %, water boot; toluene column; a xylenes column giving mixed xylenes overhead and a small C9+ bottoms), 4.2.2.3.1 (a C6-C8 cut from the refinery's reformate splitter when all three are extracted; xylenes columns often fired and up to 11 bar), 4.3.1.2 (benzene a CMR substance; vents; SO2 from sulfolane degradation), 4.3.2.2 (ejector and clay steaming condensates; 'a few hundred grams' of water per tonne of extract from the benzene column's boot), 4.3.4 and Table 4.3 (BTX extraction, BB2: total 633 to 1564, steam 531 to 622, electrical 11 to 72, fuel 149 to 875 kWh per t of product, data collection 2012), Table 4.5 (spent clay BB2 0.104 to 0.65 kg/t), 4.3.6.3 (two clay treaters; spent clay to external disposal or incineration), 4.3.6.4 (regenerator residue: a few hundred kg unloaded every 2 to 10 weeks) | read (JRC PDF text, 2026-12-03); EU publication, facts only | D-001, D-004 to D-007, D-009, benchmarks |
| SRC-2 | US DOE, Office of Industrial Technologies (2000) Energy and Environmental Profile of the U.S. Chemical Industry, chapter 4, Table 4-1, p. 108 | reformate slate: 8.5 % benzene, 26.3 % toluene, 26.1 % xylenes, 74.3 % total aromatics ('% yield', basis not stated) | read by the Tier 1 entry (2026-11-05), not re-read; US government work | the feed until #648 (D-013) |
| SRC-3 | Forte, P. (1993) US Patent 5,176,821 (UOP): Process for the separation of aromatic hydrocarbons with energy redistribution, https://patents.google.com/patent/US5176821A/en | Table I: solvent/feed 3.0 wt/wt in every example; process heat duty 526 (prior-art scheme), 446 and 457 Btu per lb of aromatics (32.0, 27.1, 27.8 MMBtu/h); description: extraction at about 80 to 400 degF and atmospheric to 400 psig, solvent with 0.1 to 20 wt% water, stripper bottom typically 320 to 380 degF near atmospheric pressure, recovery column 200 mmHg to 10 psig, typically 450 mmHg, about 350 degF at the lean solvent draw-off; background: 600 to 900 Btu per lb of aromatics for commercial processes (as the Tier 1 entry read it) | read (Google Patents full text via a fetch summary, 2026-12-03); patent, facts only | D-004, D-007, benchmarks |
| SRC-4 | Asselin, G.F. (1977) US Patent 4,058,454 (UOP): Aromatic hydrocarbon separation via solvent extraction, https://patents.google.com/patent/US4058454A/en | example with aqueous sulfolane (feed 88.1 vol% aromatics; overall solvent/hydrocarbon 3.8 by volume): extractor top 210 degF and 75 psig, bottom 183 degF and 115 psig; stripper top 245 degF and 13 psig, bottom 335 degF and 18 psig; recovery column top 145 degF and 283 mmHg, bottom 337 degF and 450 mmHg; water stripper 230 to 250 degF, 6 to 7 psig; regenerator top 350 degF, 520 mmHg; water-wash column 100 degF, 60 psig; solvent water 0.3 to 25, generally 1 to 15 wt%. No recovery or purity figures | read (Google Patents full text via a fetch summary, 2026-12-03); patent, facts only | D-004, D-006 |
| SRC-5 | Barthe, P. et al. (2015) REF BREF, EUR 27140 EN, section 2.6 | CCR reformates above 70 % v/v aromatics | read by the Tier 1 entry, not re-read | D-003 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | critical constants and ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); normal boiling and melting points; liquid heat capacities (HeatCapacityLiquid: HEOS_FIT, DADGOSTAR_SHAW for 1,2,4-trimethylbenzene, ZABRANSKY_SPLINE_C for sulfolane); heats of vaporization (EnthalpyVaporization); vapour pressures; liquid volumes; lower flammability limits | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037) | materials, scripts/balance.py, D-007, D-009 |
| SRC-7 | processes/catalytic-reforming-1 (this library) | Tier 2 dataset lca/dataset.yaml, product:reformate (stabilised C5+ CCR reformate, stream S29: 75.8 wt% aromatics, 0.9 wt% benzene); process/flowsheet.yaml stream S29 (mole fractions of 14 lumps, propagated by core, fingerprint 57c76667a4fb2ac1) and stream S1 (its naphtha: 1.5 mol% C6 lumps); until the batch integration of 2026-12-03 its Tier 1 dataset catalytic-reforming-ccr (pseudo-formula C9H15, as on main at 31ba5464) | library, read 2026-12-03 at c0df0b04 | D-003, D-010, D-013 |
| SRC-8 | Honeywell UOP, aromatics recovery web page (cited by the Tier 1 entry for benzene and toluene recovery above 99.5 % by ED Sulfolane) | the URL now redirects to a general catalysts page; not re-readable on 2026-12-03 | not used for a value any more | D-004 |

## D-001 Route and boundary (2026-12-03)

Decision: **liquid-liquid extraction with sulfolane** of the C6-C8 heart cut of debutanised
reformate, with a reformate splitter ahead (C9+ aromatics off), the raffinate wash, the vacuum
solvent recovery column, a regenerator on a slipstream, clay treatment of the extract and three
product columns (benzene, toluene, xylenes). Mixed xylenes are a product; there is no
para-xylene recovery, xylene isomerisation, transalkylation or toluene disproportionation.

Why: the LVOC BREF (SRC-1, 4.2.2.2.1) names the sulfolane liquid-liquid process the most common
where benzene, toluene and mixed xylenes are recovered together, and says extractive distillation
suffices where only benzene and toluene are recovered. The Tier 1 entry's boundary (reformate in,
benzene, toluene, mixed xylenes, raffinate and C9+ aromatics out) is kept, so its consumers keep
their meaning (D-011). The BREF's sequence for joint recovery is followed: a C6-C8 cut from the
reformate splitter (4.2.2.3.1), extraction, clay treatment, benzene column with water boot,
toluene column, an additional xylenes column for on-specification mixed xylenes with a small C9+
bottoms (4.2.2.2.2).

Rejected:
- **Extractive distillation (ED Sulfolane, Morphylane and others)**: suited to benzene, or
  benzene and toluene, from aromatic-rich narrow cuts; for a C6-C8 cut with mixed xylenes the
  BREF points to liquid-liquid extraction. Recorded as a variant for a later entry.
- **Other solvents** (NMP, DMF, DMSO, glycols): the BREF and both UOP patents name sulfolane for
  this duty; dry solvents belong to extractive distillation.
- **Pyrolysis gasoline feed** and **toluene hydrodealkylation**: other variants of the coverage
  entry `btx` (hda-1 is the HDA one); pygas needs a hydrotreater first (BREF 4.2.2.1).
- **Splitting the reformate at C7/C8** (C8+ straight to a xylenes column without extraction):
  the mixed xylenes would carry the C8 non-aromatics. The DOE slate (SRC-2) gave no non-aromatics
  by carbon number; catalytic-reforming-1's reformate does (D-003), but this plant carries them
  as one lump, so the variant stays for a later entry (O-1).
- **A depentaniser** ahead of the splitter (BREF 4.2.2.3.1, optional): the C5 non-aromatics stay
  in the lumped non-aromatics and leave with the raffinate.

## D-002 Capacity and operating hours (2026-12-03)

100 t/h of debutanised reformate (800 kt/a in 8000 h), ASSUMED: the output of one large CCR
reformer. On catalytic-reforming-1's reformate (D-003) the plant makes 47.12 t/h of benzene,
toluene and mixed xylenes (0.89, 22.97 and 23.27 t/h). Every LCI figure is per kg; the capacity
only scales the equipment notes. Product and intermediate storage is outside
the boundary.

## D-003 Feed and lumped components (2026-12-03)

The reformate is the registry's `reformate` as the library's CCR makes it: catalytic-reforming-1's
stream S29 (SRC-7), the reformate that `feed:RFF` links in the Atlas (D-010, D-013). Its 14 lumps
(mole fractions) are converted to mass fractions with their molar masses and summed into this
plant's five (our arithmetic): benzene 0.89 wt%, toluene 23.08 %, C8 aromatics 23.90 %, C9+
aromatics 27.91 % and non-aromatics 24.22 % (C4 and C5 paraffins 4.01 %, C6 0.20 %, C7 6.93 %,
C8 5.43 %, C9+ 7.64 %, paraffins and naphthenes together), in the flowsheet to four decimals with
the non-aromatics by difference. Lumped, the feed holds 0.889 kg C/kg, S29 0.890 (0.03 % apart).
75.8 wt% aromatics is within what CCR reformates hold (above 70 % v/v, SRC-5). Until #648 the
feed was the US DOE slate (SRC-2, 8.5 wt% benzene, D-013). Three lumps (process/materials.yaml):

- **XYL**, the C8 aromatics with ethylbenzene, takes m-xylene's properties (C8H10 for all four,
  so the element balance is exact; their boiling points lie within 136 to 144 degC);
- **C9A**, the C9+ aromatics, takes 1,2,4-trimethylbenzene's (ASSUMED; C10+ aromatics boil higher);
- **NA**, the non-aromatics, takes n-heptane's (C7H16, ASSUMED, as the Tier 1 dataset did; the
  non-aromatics of S29 average 103 kg/kmol and 0.840 kg C/kg, n-heptane 100.2 and 0.839). This
  lump hides that C5-C6 paraffins boil below benzene and C8 and C9 paraffins near the xylenes and
  the C9 aromatics: the benzene and toluene columns see one non-aromatic between benzene and
  toluene, and the splitter sends all of it overhead. Non-aromatics that co-boil with the
  products are what the extraction must remove, so the lump does not change the extraction's
  split, only where its small slip ends up (D-005). S29 gives the non-aromatics by carbon number,
  so a later entry could split this lump (O-1).

Water and sulfur in the feed are not modelled (CCR feed is hydrotreated).

## D-004 Extraction and solvent recovery (2026-12-03)

The extraction section is lumped into five steps: the extractor with its extractive stripper
(E-201; the stripper's overhead of light non-aromatics returns to the extractor inside the step,
SRC-1), the raffinate wash column (W-202), the solvent recovery column (C-203), the slipstream
splitter (SP204) with the regenerator (V-205, D-006) and the lean solvent mixer.

- **Solvent ratio:** 3.0 kg of lean solvent per kg of extractor feed, the solvent/feed ratio of
  SRC-3 Table I (US 4,058,454 used 3.8 by volume on an 88 vol% aromatic feed). A design
  specification varies the sulfolane make-up S21 for it: the make-up replaces what leaves (the
  washed raffinate and the regenerator residue), so it sets the inventory. Lean solvent 218 t/h
  on 72.6 t/h of heart cut (260 t/h on the DOE slate's 86.8 t/h).
- **Recoveries (ASSUMED):** 99.5 % of the benzene and toluene, 98 % of the xylenes and 90 % of
  the C9+ aromatics go to the extract; 0.02 % of the non-aromatics. The Tier 1 entry's 99.5 %
  rested on a UOP web page for extractive distillation that no longer resolves (SRC-8), and its
  98 % for xylenes on nothing; no open source read here gives the recoveries of a sulfolane
  liquid-liquid unit (SRC-4 gives none). They stay ASSUMED, kept from the Tier 1 entry so the
  product split is comparable. The non-aromatics slip is set for the benzene purity (D-005): with
  a reformate of 0.9 wt% benzene it is 0.02 % (0.05 % on the DOE slate, whose extract held ten
  times more benzene), about 100 ppm(wt) of non-aromatics in the extract.
- **Conditions** after SRC-4's example: extractor 85 to 99 degC, 620 to 900 kPa(a); stripper
  bottom 441 K; recovery column 38 kPa(a) top, 60 kPa(a) and 443 K bottom (vacuum keeps the
  solvent cool, SRC-1); wash column 311 K, 515 kPa(a).
- **Sulfolane losses (ASSUMED):** 20 ppm of the circulating sulfolane dissolves in the raffinate;
  the wash recovers 95 % of it, leaving about 9 ppm(wt) in the raffinate (0.22 kg/h). No
  sulfolane in the extract.
- **Water:** sulfolane is used wet (SRC-1, SRC-3, SRC-4), and the wash water, water stripper and
  stripping steam form a closed circuit (SRC-1) that is not modelled (L-3): only the water that
  leaves is. A design specification sets the water make-up S20 for 300 ppm(wt) of water in the
  extract, our reading of the BREF's 'a few hundred grams' per tonne of extract drained at the
  benzene column's boot (as the Tier 1 entry read it, 0.3 kg/t).

## D-005 Splitter, clay treatment and fractionation (2026-12-03)

Specified splits (ASSUMED) for the purities, every one a `recovery:` in the flowsheet:

| column | overhead | split | product |
|---|---|---|---|
| C-101 splitter, 200/230 kPa(a) | C6-C8 cut | 99.8 % of the xylenes and 2 % of the C9+ overhead | C9+ bottoms 99.8 wt% C9+ |
| C-401 benzene, 130/160 kPa(a) | benzene | 99.95 % of the benzene, 0.001 % of the toluene, 20 % of the non-aromatics slip | benzene 99.86 wt% (BREF 99.8 to 99.95 %) |
| C-402 toluene, 120/150 kPa(a) | toluene | 99.9 % of the toluene, 0.1 % of the xylenes | toluene 99.88 wt% |
| C-403 xylenes, 60/80 kPa(a) | mixed xylenes | 99.5 % of the xylenes, 2 % of the C9+ | mixed xylenes 99.86 wt% |

The benzene column's split was retuned for #648: benzene is only 1.9 wt% of its feed (it was
14 % on the DOE slate), so toluene and non-aromatics that were 0.03 and 0.08 wt% of the benzene
would now be ten times more. 0.001 % of the toluene overhead asks for more stages (the minimum
reflux, D-007, hardly moves with it); 20 % of the non-aromatics slip overhead (half on the DOE
slate) is about the share of C6 and lighter non-aromatics in S29 (17 %, D-003), the ones that
boil with benzene, rounded up (ASSUMED). The raffinate
carries 2.6 wt% aromatics, the joined C9+ product 0.6 wt% xylenes. Overall recoveries from the
reformate: benzene 99.45 %, toluene 99.40 %, xylenes 97.2 %. Thiophene, bromine index, colour
and the C8 isomer split are not modelled.

**Clay treatment:** the extract is heated to 448 K (ASSUMED: the BREF says only 'mild
conditions') and passes one of two clay treaters (SRC-1: one in service, one being reloaded).
The olefins the clay converts to heavy boilers are not in the balance; R-301 is given the
`Filtering` class, a pass-through in core, because a separator class with one outlet is not
solved (L-4). The clay is an LCI consumable (D-006). The hot treated extract is let down into
C-401 and brings part of its heat.

**C-403 under slight vacuum** (ASSUMED) so that MP steam reboils it; the BREF's xylenes columns
are often fired and under pressure for heat integration (4.2.2.3.1), which is a heat-integration
option of the next stage.

## D-006 Solvent regenerator, clay and other consumables (2026-12-03)

- **Regenerator:** a 1 % slipstream of the lean solvent (ASSUMED; SRC-1: 'a small slipstream')
  to a vacuum vaporiser (SRC-4: 350 degF, 520 mmHg); 0.062 % of it stays as residue, chosen so
  that the residue sat near the midpoint (0.0265) of the BREF's 0.003 to 0.05 kg/t on the DOE
  slate (0.027 kg per t of benzene, toluene and xylenes); kept for #648, it gives 0.029 kg/t
  (SRC-1 4.3.6.4; the BREF does not name the basis of that range, read as per t of product as
  the Tier 1 entry did). The residue is counted as
  sulfolane (its gums, degradation products and scale are not modelled) and leaves as
  product:SLUDGE.
- **Clay:** 0.377 kg per t of benzene, toluene and xylenes, the midpoint of the BREF's Table 4.5
  range for BTX extraction units, fresh clay taken equal to the spent clay: 142 t/a, an LCI
  consumable with its disposal (external disposal or incineration after steaming out, SRC-1
  4.3.6.3).

## D-007 Heat and power: every energy flow (2026-12-03)

scripts/balance.py gives every duty (core writes none: nothing reacts). Basis: Raoult's law with
thermo's vapour pressures for the bubble points; liquid enthalpies from thermo's liquid heat
capacities, heats of vaporization at the column top temperature (SRC-6); water left out of the
bubble points (immiscible). Each column's reflux is **1.3 x Underwood's minimum** (ASSUMED, a
common design factor), with the relative volatilities at the column's mean temperature and a
saturated-liquid feed; the condenser condenses (R + 1) x D, the reboiler closes the column's
energy balance with the actual feed enthalpy.

| column | Rmin | R | reboiler | condenser |
|---|---|---|---|---|
| C-101 splitter | 0.599 | 0.779 | 18.55 MW fired | 13.94 MW (incl. cooling the cut to 358 K) |
| C-401 benzene | 21.79 | 28.33 | 1.73 MW MP steam | 2.80 MW |
| C-402 toluene | 1.672 | 2.173 | 7.15 MW MP steam | 7.22 MW |
| C-403 xylenes | 0.732 | 0.952 | 3.96 MW MP steam | 4.43 MW |

On catalytic-reforming-1's reformate (#648) the benzene column takes 0.89 t/h of benzene out of
47.7 t/h of extract: its reflux ratio is high (28, against 4.1 on the DOE slate), but its vapour,
(R + 1) x D, is about 26 t/h and its duties are below those of the DOE case; the splitter's
reboiler stays (more C9+ aromatics at the bottom, less heart cut overhead).

- **Extraction section (Q3):** 526 Btu per lb of extract, SRC-3's prior-art scheme (its improved
  schemes 446 and 457), converted at 2.326 kJ/kg per Btu/lb: 1224 kJ/kg x 47.7 t/h = 16.2 MW of
  MP steam for the stripper, the recovery column, the water stripper and the regenerator
  together. It is a patent figure for one feed, taken over for this one (L-1); what it covers is
  the patent's process heat duty. Its heat rejected (Q4, 17.7 MW: condensers, the lean solvent
  and raffinate trim coolers) closes the section's energy balance. The lean solvent's heat
  exchange with the rich solvent and the water stripper is inside these figures.
- **Clay treater heater E-301:** 3.04 MW of MP steam, the extract from 336 to 448 K.
- **Fired heat:** the splitter's bottoms boil at 478 K, too hot for MP steam (471 K), so its
  reboiler is a fired heater, counted as heat absorbed (as hda-1 counts its feed heater) and
  linked to heat from natural gas, whose background holds the combustion.
- **Pumps (P1):** V dP over 0.65 for the reformate, the heart cut, the lean solvent (840 kPa), the
  extract (1462 kPa), the refluxes (300 kPa) and the products: 188 kW, 134 kW of it in the
  extraction section. Since #1892 the fans are calculated too (D-014): the column condensers and
  the rundown coolers above 328 K reject their heat to air, and the furnace's forced-draft
  (combustion-air) fan and the air-cooler fans take 342 kW (P2, P3). The furnace's induced-draft
  fan, instrument air, lighting and heat tracing are an LCI cut-off without an amount (D-014); the vacuum ejectors' motive steam is another (about
  600 kW of steam, ASSUMED).
- **No heat integration** between the columns, the extraction section and the reformer: the
  utilities are an upper estimate for this layout.
- **Energy closure** of the script: 0.10 % (51.63 MW in, 51.58 MW out), the difference being the
  pump work of the columns and products, which liquid enthalpies without a pressure term do not
  carry.

Per t of benzene, toluene and xylenes: MP steam 681 kWh (extraction 344, E-301 64, C-401 37,
C-402 152, C-403 84), fired heat 394 kWh (splitter), pumps 4.0 kWh, cooling water 1078 kWh. On
the DOE slate they were 662, 310, 3.6 and 975 kWh: per t of product the splitter's fired heat
rises most, because this reformate gives fewer t of benzene, toluene and xylenes per t
(0.471 against 0.600). Since #1892 (D-014): electricity 11.2 kWh (pumps 4.0, furnace fan 0.6,
air-cooler fans 6.7), heat to air 691 kWh and cooling water 388 kWh; steam and fired heat
unchanged.

## D-008 Allocation among the co-products (2026-12-03)

Benzene is the main product and the functional unit (1 kg, stream S26); toluene, mixed xylenes,
raffinate and C9+ aromatics are co-products. On catalytic-reforming-1's reformate (#648) benzene
is the smallest of the five (0.9 % of the output mass); it stays the reference product because
the entry, its registry slug and its consumers (nitrobenzene-1) name it, and under mass
allocation the choice of reference flow changes no product's burden per kg. Library hierarchy
(docs/system-model.md section 2):

1. **Subdivision** is not done: one splitter, one extraction and one fractionation train make
   all five; the raffinate and the C9+ aromatics are what the separation leaves, sold as gasoline
   components or cracker feed (SRC-1), not wastes. In principle the reformate splitter C-101
   could be split off as its own activity (reformate to C6-C8 cut and C9+ aromatics, with its
   fired reboiler), which would keep its 394 kWh/t of fired heat off the extraction's products;
   since #648 the C9+ aromatics are the largest co-product, so that subdivision would move the
   splitter's burden noticeably. It is not done at this stage: the splitter is usually a refinery
   column (SRC-1 4.2.2.3.1) and the extraction train would still need allocation among four products.
2. **Physical relationship:** exergy does not apply (all five leave as liquids at 313 K); energy
   content does not either, because benzene, toluene and xylenes are chemical feedstocks, not
   fuels.
3. **WBCSD price ratio:** no open, dated prices of the five were sourced (the registry has none),
   so the ratio cannot be computed. Mass is the preliminary choice, recorded as
   `allocation.deviation` in lca/lca.yaml, as the Tier 1 dataset, styrene-1 and acetone-1 do; it
   is to be re-tested once prices are sourced. Under mass allocation every kg of every product
   carries the same burden: 1.00 kg of reformate and 0.51 kWh of heat per kg (0.58 on the DOE
   slate). The mass shares (lca/results.md) are benzene 0.9 %, toluene 23.0 %, mixed xylenes
   23.3 %, raffinate 24.9 % and C9+ aromatics 28.0 % (on the DOE slate 8.5, 26.2, 25.4, 26.4 and
   13.6 %). The C9+ aromatics are now the largest co-product; a price allocation (O-3) would
   change these shares, by how much is not known without sourced prices.

ADR 0042: no output of this plant links to a supply. The co-products are allocated, the drained
water goes to the shared wastewater treatment, and the regenerator residue and the spent clay are
reported gaps (D-010).

## D-009 Hazards and operability (2026-12-03)

- **Benzene** is a CMR substance (SRC-1 4.3.1.2); every hydrocarbon stream here is flammable
  (lower flammability limits about 1 vol%: benzene 1.2, toluene 1.0, n-heptane 0.85 vol%, SRC-6).
  Fugitive and vent emissions of benzene are the main air concern (SRC-1); they are not quantified
  here (LCI exclusions) and need closed sampling, vapour recovery or the flare for the column and
  vacuum vents, and sealless or double-sealed pumps in benzene service, at basic engineering.
  The EU occupational exposure limit for benzene is 0.2 ppm (8 h) under Directive (EU) 2022/431
  (from the review of #639, the directive's figure not read here), which sets the bar for that
  containment and for sampling and maintenance practice.
- **Vacuum columns** (C-203, V-205, C-403): air drawn in through leaks forms a flammable mixture
  in the vacuum system and speeds up sulfolane degradation (SRC-1); the vacuum system's off-gas
  must not be vented to atmosphere untreated. No inerting is claimed here.
- **Sulfolane degradation** gives SO2 and acidic products (SRC-1 4.3.1.2) that corrode the solvent
  loop; the regenerator removes them. Sulfolane melts at 27 degC (SRC-6): drums, lines and
  drain-down need heating (the aromatics skill's checklist).
- **Fired reboiler** of C-101 (478 K bottoms): tube rupture into the firebox is a fire case for
  the basic-engineering HAZOP.
- **Clay treaters:** the spent clay is steamed out to a closed condensation system before
  unloading (SRC-1 4.3.2.2, 4.3.6.3); the clay holds heavy hydrocarbons and traces of aromatics.
- **Water boot drain:** the drained water may hold dissolved benzene and solvent degradation
  products (SRC-1); it goes to the site's wastewater treatment, not to a storm drain.

Nothing in this plant reacts exothermically in the balance (the clay treaters' olefin reactions
are traces): no runaway screening applies.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the design case, per kg of benzene with the co-products of D-008.
Atlas links (lca/mappings.yaml): the reformate to **catalytic-reforming-1** (SRC-7: its Tier 2
dataset `lca/dataset.yaml`, `product:reformate`), the fired heat to heat from natural gas, the MP
steam as heat, the make-up water as deionised water; electricity, cooling water and the drained
water through the shared lci/mappings.yaml. The link of the reformate is by mass, and since
#648 this plant's feed is catalytic-reforming-1's reformate itself (stream S29, D-003, D-013): the
lumped feed holds 0.889 kg C/kg against S29's 0.890, so the linked system is closed in carbon
within 0.03 % (our arithmetic; on the DOE slate the link supplied 0.2 % less carbon than the
plant consumed, and its benzene was ten times the supplier's). Relinked at the batch integration of
2026-12-03 from catalytic-reforming-1's superseded Tier 1 dataset `catalytic-reforming-ccr`
(C9H15, 0.877 kg C/kg, about 1.5 % short in carbon), which was then removed. Gaps: the sulfolane make-up (no
library producer, no shared entry), the clay and the spent clay, the regenerator residue.
Cut-offs: the ejectors' motive steam with an ASSUMED amount (4.8 GWh/a), the clay steaming, and
the electrical consumers besides the pumps and fans without an amount (until #1892 an ASSUMED
3.2 GWh/a, 8.5 kWh per t of benzene, toluene and xylenes, most of which were the fans now
calculated, D-014). The heat rejected to air is a free output (`product:AIR`), as in
refinery-distillation-1.
Emission exclusions (not quantified in the sources): fugitive and vent VOC including benzene,
SO2 from sulfolane degradation, storage, organics in the effluents.

## D-011 Consumers relinked (2026-12-03)

`grep btx-1 processes/*/lca/mappings.yaml` finds seven plants that linked the Tier 1 dataset:
toluene for acrylic-acid-1 (entrainer make-up), benzyl-alcohol-1, benzyl-bromide-1,
benzyl-chloride-1, methyltriphenylphosphonium-bromide-1 and p-toluenesulfonyl-chloride-1, and
benzene for nitrobenzene-1. Each now links `processes/btx-1/lca/dataset.yaml`,
`product:TOLUENE` or `product:BENZENE`, kg for kg, the same unit and grade (toluene 99.86 wt%,
benzene 99.89 wt% at #633; 99.88 and 99.86 wt% since #648, which each consumer takes as pure, as
before). Each consumer's `cheme assess lca --write` and `--check` were run (their studies do
not read the Atlas link, so their files are unchanged apart from regeneration). The library
tests that pin the link
(tests/test_benzyl_alcohol_1.py, tests/test_benzyl_chloride_1.py) follow the new path.
caprolactam-1, cumene-1, ethylbenzene-1 and hda-1 name btx-1 as one possible supplier without
linking it; their texts stay true.

**#648:** the product keys (`product:BENZENE`, `product:TOLUENE`), units and grades are unchanged,
so the seven links stand. Each consumer's study links no background for these feeds, so its own
`cheme assess lca --check` stays current (run for all seven); only the Atlas build's linked values
move, by mass allocation: per kg of benzene or toluene 1.00 kg of reformate (as before) and
0.51 kWh of heat instead of 0.58 (D-008). The benzene for nitrobenzene-1 now comes from a plant
whose benzene is 0.9 % of its output; at 100 t/h of reformate btx-1 makes 0.89 t/h (7.1 kt/a)
of benzene, which the Atlas does not compare with nitrobenzene-1's demand (the LCI is per kg).

## D-012 The Tier 1 dataset, superseded (2026-12-03)

`lca/datasets/btx-reformate-extraction.yaml` (same products, same route) is removed once every
consumer is relinked (D-011), as adipic-acid-1 (#601) and vcm-1 (#607) did. Its sources (SRC-1,
SRC-2, SRC-5) stay here and in process.yaml. Per t of benzene, toluene and xylenes:

| | Tier 1 (removed) | Tier 2, DOE slate (#633) | Tier 2, catalytic-reforming-1's reformate (#648, this flowsheet) |
|---|---|---|---|
| reformate | 1661 kg | 1666 kg | 2122 kg |
| raffinate / C9+ aromatics | 438 / 223 kg | 440 / 226 kg | 528 / 594 kg |
| benzene / toluene / xylenes | 140 / 435 / 425 kg | 141 / 436 / 423 kg | 19 / 487 / 494 kg |
| electricity | 41.5 kWh (BREF midpoint) | 3.6 kWh pumps (+ 6.7 kWh cut off) | 4.0 kWh pumps (+ 8.5 kWh cut off); since #1892 11.2 kWh, pumps and fans (D-014) |
| steam | 576.5 kWh (BREF midpoint) | 662 kWh (calculated; 6 % above the BREF's BB2 steam maximum of 622) | 681 kWh (calculated; 9 % above 622, explained in D-014) |
| fired heat | 512 kWh (BREF fuel midpoint, extraction unit) | 310 kWh (reformate splitter, outside the BREF's BB2) | 394 kWh (reformate splitter) |
| total, BREF's BB2 boundary | 1130 kWh | 665 kWh (without the splitter) | 685 kWh (without the splitter); 692 kWh since #1892 |
| clay / sludge | 0.377 / 0.0265 kg | 0.377 / 0.027 kg | 0.377 / 0.029 kg |

The Tier 1 dataset's energy was the BREF's midpoints and so "inside" its range by construction;
the Tier 2 energy is calculated and lands at the low end of the BREF's total (633 to 1564 kWh/t),
with no fired heat inside the BB2 boundary, because every reboiler there is on steam. Taken row by
row it does not sit inside: its MP steam, 681 kWh/t (662 on the DOE slate), is 9 % above the
BREF's BB2 steam maximum of 622 kWh/t (Table 4.3), while it has none of the BB2 fuel row's 149
to 875 kWh/t, which the BREF's plants burn in fired reboilers where this design uses steam (and no heat integration, D-007).
Its electricity, 4.0 kWh/t of pumps, was below the BB2 row's 11 to 72 kWh/t; D-014 (#1892) adds
the fans and explains the steam.

## D-013 Feed: catalytic-reforming-1's reformate, not the DOE slate (2026-12-03, #648)

Decision: the feed is the reformate the library's CCR makes (catalytic-reforming-1, stream S29,
SRC-7), in this plant's five lumps (D-003), and the extraction and fractionation are re-solved
on it with core (`cheme process propagate --fill`) and scripts/balance.py. Route, capacity
(100 t/h of reformate), lumps, extraction recoveries of the aromatics, solvent ratio, reflux
factor and the extraction heat per kg of extract are kept (D-001, D-002, D-004, D-007). Two
splits are retuned for the benzene purity: the non-aromatics slip to the extract (0.05 to 0.02 %,
D-004) and the benzene column's toluene and non-aromatics overhead (D-005).

Why: `feed:RFF` links catalytic-reforming-1's `product:reformate` in the Atlas (D-010). The plant's
balance has to consume what that link supplies: on the DOE slate its product slate, allocation
shares and extraction duties rested on a reformate with ten times the benzene of the linked one.
The low benzene of S29 follows from the reformer's feed, not from an error: catalytic-reforming-1's
naphtha (its stream S1, an industrial CCR feed) holds 1.5 mol% C6 lumps (C6 paraffins 0.38, C6
naphthenes 0.83, benzene 0.31 mol%), and its reactions are lumped per carbon number, so benzene
comes only from those (catalytic-reforming-1 D-003, D-004; our reading).

Rejected:
- **Keeping the DOE slate (8.5 wt% benzene) beside the link**: link and model disagree (#648).
- **A benzene-rich reformate from a lower-severity run or a C6-C8 cut** of the same reformer: a
  C6-C8 cut of S29 holds 1.2 wt% benzene (this flowsheet's heart cut S2), and a lower severity
  makes fewer aromatics from the same few C6 precursors. A benzene-rich reformate needs a naphtha
  rich in C6 (a full-range or C6-C7 feed, as a reformer run for aromatics takes), which is
  catalytic-reforming-1's feed and reaction model (out of scope of #648) or another reformer
  entry; the library has neither (O-6).
- **Unlinking the reformate** (a gap or a background proxy) to keep the DOE slate: the library's
  own producer exists and is the better link; a gap would hide it.

Consequences (t/h, DOE slate to catalytic-reforming-1's reformate): benzene 8.46 to 0.89, toluene
26.18 to 22.97, mixed xylenes 25.40 to 23.27, raffinate 26.41 to 24.87, C9+ aromatics 13.55 to
28.01; benzene, toluene and xylenes 60.04 to 47.12. Purities: benzene 99.86 wt% (was 99.89),
toluene 99.88 (99.86), mixed xylenes 99.86 (99.88). Per t of benzene, toluene and xylenes: 2122
kg of reformate (1666), 681 kWh of MP steam (662), 394 kWh of fired heat (310), 4.0 kWh of pumps
(3.6). Benzene stays the reference product (D-008). Consumers: D-011.

## D-014 Air coolers, fans and the BREF's electricity and steam rows (2026-12-17, #1892)

Issue #1892: the electricity (4.0 kWh/t, pumps only) was below the LVOC BREF's BB2 range of 11 to
72 kWh/t (SRC-1, Table 4.3) and the MP steam (681 kWh/t) above its maximum of 622.

Decision, electricity: calculate the consumers the flowsheet left out instead of carrying an
ASSUMED lump.
- **Cooling to air above 328 K** (ASSUMED, the split refinery-distillation-1 D-010 uses): the
  column condensers (C-101 at 411 K and its heart-cut cooler down to 358 K, C-401 362 K, C-402
  390 K, C-403 394 K) reject their heat to air coolers (Q2, Q7, Q10, Q13), and each rundown cooler
  is an air cooler down to 328.15 K (Q16 to Q19) with a cooling-water trim to 313 K (Q8, Q11, Q14,
  Q15). The extraction section's heat (Q4) stays on cooling water: its exchangers sit inside a
  lumped section whose temperatures are not resolved (ASSUMED). Heat to air 32.6 MW (691 kWh/t),
  cooling water 18.3 MW (388 kWh/t, was 50.8 MW).
- **Air-cooler fans**, from the air each needs: air at 298 K heated 20 K (ASSUMED, 10 K below the
  coldest process outlet), fan static pressure 150 Pa over bundle and plenum, fan, drive and motor
  efficiency 0.65 (both ASSUMED): 9.7 kW per MW rejected, close to the library's 1 % of duty
  (refinery-distillation-1, hydrotreating-1, fcc-1). C-101's condenser 135 kW, the fractionation's
  air coolers 180 kW (P3).
- **C-101 furnace combustion-air fan**: 18.5 MW absorbed at 0.90 furnace efficiency with an air
  preheater (ASSUMED), fuel taken as methane (LHV 50.0 MJ/kg, 1484 kg/h), stoichiometric air with
  15 % excess (ASSUMED), 2.5 kPa across burners, preheater and ducts (ASSUMED), efficiency 0.65:
  26.5 kW. With C-101's condenser fans it is P2 (162 kW). Only the forced-draft fan is counted.
  A furnace with an air preheater normally runs balanced draft, an induced-draft fan pulling the
  flue gas through the preheater; it is left in the cut-off: about 25 kW, 0.5 kWh/t (our
  estimate: 8.6 kg/s of flue gas at about 430 K, 1.5 kPa, efficiency 0.65, all ASSUMED; 0.4 to
  0.7 kWh/t for 1 to 2 kPa).
- Electricity 530 kW: 11.2 kWh per t of benzene, toluene and xylenes (pumps 4.0, furnace fan 0.6,
  air-cooler fans 6.7), at the low end of BB2's 11 to 72 kWh/t. Still left out (a cut-off without
  an amount, lca/lca.yaml `other-power`): the furnace's induced-draft fan, instrument and plant
  air, lighting, buildings, electric heat tracing of the sulfolane lines; not sized at the
  concept stage. The cooling-tower fans and
  cooling-water pumps for Q4 and the trims are in the cooling-water link (the Atlas's cooling
  water entry), not here.

Decision, steam: keep the calculated 681 kWh/t and explain the gap to 622 (no redesign within this
issue). The BREF's rows come from "only a few operators" (data collection 2012, its 4.3.4), so
its row maximum is not a design limit, and three choices of this design put steam where the
BREF's plants put fuel or save it:
- **C-403 on MP steam**: the BREF says xylenes columns are often fired (its 4.2.2.3.1). Fired,
  its 84 kWh/t would move to the fuel row: steam 597 kWh/t, inside 531 to 622.
- **The extraction heat is US 5,176,821's prior-art figure** (526 Btu/lb, SRC-3, D-007); the
  patent's improved schemes need 446 and 457 Btu/lb, which would give 292 or 299 kWh/t instead of
  344 (our arithmetic, pro rata).
- **No heat integration** (D-007, O-5): the BREF's 4.2.2.3.1 names the xylenes column run at up
  to 11 bar so its overhead reboils other columns.
The BREF's BB2 total (633 to 1564 kWh/t) holds this design inside its boundary: 681 kWh of steam
and 11 kWh of electricity, 692 kWh/t, at its low end (the splitter's fired heat is outside BB2).

Rejected:
- **Leaving the ASSUMED 400 kW cut-off** (the earlier D-007, D-010): the fans can be calculated
  from the duties, and a cut-off is not in the inventory.
- **A sourced lump to the BREF's midpoint** (41.5 kWh/t): the BREF gives a range from few plants
  without the consumers behind it; the calculated fans already reach the range.
- **Firing C-403 or taking the improved extraction scheme now**: both are design changes
  outside the issue's scope (O-5, O-7).

Consequences: `feed:POWER` 188 to 530 kWh/h (P1 to P3), `product:CW` 50.8 to 18.3 MW, a new free
`product:AIR` of 32.6 MW. Per kg of benzene in the LCI (D-010) 0.0019 to 0.0053 kWh of
electricity. On site the electricity rises by 342 kW, but 32.6 MW leaves the cooling-water link,
and with it about 632 kW of cooling-tower pumps and fans (processes/utility-cooling-tower,
19.4 kWh per MWh, which the cooling-water link takes by default): the electricity the Atlas LCI
carries for btx-1 falls from about 24.9 to 18.8 kWh per t of benzene, toluene and xylenes (with
the screening proxy for cooling water, 10 kWh per MWh, it rises slightly, from 14.8 to 15.1;
our arithmetic). The comparison with the BREF's BB2 row counts the on-site electricity only. The consumers that link btx-1's benzene and toluene (D-011) take these through the
Atlas; their own studies do not read the link, so their files do not change.

## Method and dependency table

| result | method | depends on |
|---|---|---|
| material balance | core propagate, specified splits, 2 specs, 1 tear | D-003 to D-006 |
| column temperatures and duties | scripts/balance.py, Raoult, Underwood x 1.3 | D-005, D-007, SRC-6 |
| extraction heat | SRC-3's 526 Btu/lb | D-007, L-1 |
| air coolers, fans | scripts/balance.py, air flow x fan pressure / efficiency | D-014 |
| LCI | core assess lca, mass allocation with deviation | D-008, D-010 |

## Core features used (core 1.13.0)

Design specifications on a make-up for a ratio and a mass fraction (ADR 0070) with a tear (ADR
0060); component separators with `recovery:`; a splitter with `split:`; the balance-output
contract of scripts/balance.py (library ADR 0027); `cheme assess lca` with co-products and a
consumable with its disposal.

## Core limits hit (each a candidate core issue)

- **L-1: no extraction model for sulfolane.** Core's `process extract` needs NRTL pairs for every
  binary; sulfolane with aromatics and paraffins has none in core, so the extraction is a
  specified split and its heat a patent figure. Not a general core limit (data, not a feature);
  no core issue opened.
- **L-2: no property package for aromatics with sulfolane and water.** The column duties use
  Raoult's law and thermo's correlations in scripts/balance.py; the props packages of core
  (air, syngas, water-methanol) do not cover hydrocarbons. Known gap, as in propylene-oxide-1 and
  vcm-1; no new issue.
- **L-3: the closed water circuit** (wash column, water stripper, stripping steam, overhead
  receiver) is not modelled: it would add a second tear with no effect on the outputs.
- **L-4: a pass-through adsorber.** A treating vessel that changes the composition only in
  traces (clay treater) has no class that core solves with one inlet and one outlet: `Adsorbing`
  with one outlet is "only checked, never solved". The clay treaters are given `Filtering`, a
  pass-through, which draws them as a filter on the PFD. Minor and drawing-only; recorded, no
  core issue opened.

## Open inputs

| id | input | would change |
|---|---|---|
| O-1 | splitting the non-aromatics lump by carbon number, as catalytic-reforming-1's S29 gives them (C4 to C9+); an open, current EU reformate composition to check S29 against | where the non-aromatics slip ends up, the splitter's duty, the variant with a C7/C8 cut (D-001, D-003) |
| O-2 | sourced recoveries of a sulfolane liquid-liquid unit; downside case: GTC Technology's US 6,565,742 (Aromatics separation process and method of retrofitting existing equipment for same, https://patents.google.com/patent/US6565742B1/en) says a prior-art sulfolane design on a BTX-range feed may lose upwards of 15 % or more of the xylenes in the feed to the raffinate, the solvent holding xylenes less than benzene (read via a fetch summary, 2026-12-03), against the 2 % assumed here | the product split and the raffinate's aromatics (D-004) |
| O-3 | open, dated prices of benzene, toluene, mixed xylenes, raffinate and C9+ aromatics | the WBCSD test and possibly the allocation (D-008) |
| O-4 | a sulfolane LCI (butadiene and SO2 via sulfolene) | the make-up gap (0.033 kg/t) |
| O-5 | heat integration (the xylenes column's overhead reboiling other columns, BREF 4.2.2.3.1) | the steam (D-007) |
| O-6 | a reformate rich in benzene: a reformer entry on a C6-rich (full-range or C6-C7) naphtha, or catalytic-reforming-1 on such a feed | the benzene share (0.9 wt% here), the product split and the allocation shares (D-003, D-008, D-013) |
| O-7 | a fired xylenes column C-403 and the improved extraction scheme of SRC-3 (446 to 457 Btu/lb); the extraction section's exchanger temperatures, to split Q4 between air and cooling water | the MP steam (681 to about 550 kWh/t), the cooling water and the fans (D-014) |
