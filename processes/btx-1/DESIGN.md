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

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, chapter 4 | 4.2.2.2 (feeds; sections: extraction, clay treatment, distillation), 4.2.2.2.1 (liquid-liquid extraction or extractive distillation; dry and wet solvents; the sulfolane liquid-liquid process most common where benzene, toluene and mixed xylenes are recovered, extractive distillation sufficing where only benzene and toluene are; the extractor, stripper with its overhead returned to the extractor, vacuum recovery column, raffinate wash column, water stripper, closed solvent and water circuits, the regenerator on a small slipstream, more degradation when air leaks in; raffinate to gasoline, steam cracking or solvents; clay treatment of the extract in mild conditions), 4.2.2.2.2 (benzene column first, benzene 99.8 to 99.95 %, water boot; toluene column; a xylenes column giving mixed xylenes overhead and a small C9+ bottoms), 4.2.2.3.1 (a C6-C8 cut from the refinery's reformate splitter when all three are extracted; xylenes columns often fired and up to 11 bar), 4.3.1.2 (benzene a CMR substance; vents; SO2 from sulfolane degradation), 4.3.2.2 (ejector and clay steaming condensates; 'a few hundred grams' of water per tonne of extract from the benzene column's boot), 4.3.4 and Table 4.3 (BTX extraction, BB2: total 633 to 1564, steam 531 to 622, electrical 11 to 72, fuel 149 to 875 kWh per t of product, data collection 2012), Table 4.5 (spent clay BB2 0.104 to 0.65 kg/t), 4.3.6.3 (two clay treaters; spent clay to external disposal or incineration), 4.3.6.4 (regenerator residue: a few hundred kg unloaded every 2 to 10 weeks) | read (JRC PDF text, 2026-12-03); EU publication, facts only | D-001, D-004 to D-007, D-009, benchmarks |
| SRC-2 | US DOE, Office of Industrial Technologies (2000) Energy and Environmental Profile of the U.S. Chemical Industry, chapter 4, Table 4-1, p. 108 | reformate slate: 8.5 % benzene, 26.3 % toluene, 26.1 % xylenes, 74.3 % total aromatics ('% yield', basis not stated) | read by the Tier 1 entry (2026-11-05), not re-read; US government work | D-003 |
| SRC-3 | Forte, P. (1993) US Patent 5,176,821 (UOP): Process for the separation of aromatic hydrocarbons with energy redistribution, https://patents.google.com/patent/US5176821A/en | Table I: solvent/feed 3.0 wt/wt in every example; process heat duty 526 (prior-art scheme), 446 and 457 Btu per lb of aromatics (32.0, 27.1, 27.8 MMBtu/h); description: extraction at about 80 to 400 degF and atmospheric to 400 psig, solvent with 0.1 to 20 wt% water, stripper bottom typically 320 to 380 degF near atmospheric pressure, recovery column 200 mmHg to 10 psig, typically 450 mmHg, about 350 degF at the lean solvent draw-off; background: 600 to 900 Btu per lb of aromatics for commercial processes (as the Tier 1 entry read it) | read (Google Patents full text via a fetch summary, 2026-12-03); patent, facts only | D-004, D-007, benchmarks |
| SRC-4 | Asselin, G.F. (1977) US Patent 4,058,454 (UOP): Aromatic hydrocarbon separation via solvent extraction, https://patents.google.com/patent/US4058454A/en | example with aqueous sulfolane (feed 88.1 vol% aromatics; overall solvent/hydrocarbon 3.8 by volume): extractor top 210 degF and 75 psig, bottom 183 degF and 115 psig; stripper top 245 degF and 13 psig, bottom 335 degF and 18 psig; recovery column top 145 degF and 283 mmHg, bottom 337 degF and 450 mmHg; water stripper 230 to 250 degF, 6 to 7 psig; regenerator top 350 degF, 520 mmHg; water-wash column 100 degF, 60 psig; solvent water 0.3 to 25, generally 1 to 15 wt%. No recovery or purity figures | read (Google Patents full text via a fetch summary, 2026-12-03); patent, facts only | D-004, D-006 |
| SRC-5 | Barthe, P. et al. (2015) REF BREF, EUR 27140 EN, section 2.6 | CCR reformates above 70 % v/v aromatics | read by the Tier 1 entry, not re-read | D-003 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | critical constants and ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); normal boiling and melting points; liquid heat capacities (HeatCapacityLiquid: HEOS_FIT, DADGOSTAR_SHAW for 1,2,4-trimethylbenzene, ZABRANSKY_SPLINE_C for sulfolane); heats of vaporization (EnthalpyVaporization); vapour pressures; liquid volumes; lower flammability limits | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037) | materials, scripts/balance.py, D-007, D-009 |
| SRC-7 | processes/catalytic-reforming-1 (this library) | Tier 2 dataset lca/dataset.yaml, product:reformate (stabilised C5+ CCR reformate, stream S29: 75.8 wt% aromatics, 0.9 wt% benzene); until the batch integration of 2026-12-03 its Tier 1 dataset catalytic-reforming-ccr (pseudo-formula C9H15, as on main at 31ba5464) | library, internal | D-010 |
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
  the mixed xylenes would carry the C8 non-aromatics; the DOE slate (SRC-2) gives no non-aromatics
  by carbon number, so that variant could not be balanced honestly (D-003).
- **A depentaniser** ahead of the splitter (BREF 4.2.2.3.1, optional): the C5 non-aromatics stay
  in the lumped non-aromatics and leave with the raffinate.

## D-002 Capacity and operating hours (2026-12-03)

100 t/h of debutanised reformate (800 kt/a in 8000 h), ASSUMED: the output of one large CCR
reformer. The plant makes 60.04 t/h of benzene, toluene and mixed xylenes. Every LCI figure is
per kg; the capacity only scales the equipment notes. Product and intermediate storage is outside
the boundary.

## D-003 Feed and lumped components (2026-12-03)

The reformate is the registry's `reformate`, the DOE slate (SRC-2) read as wt% (ASSUMED, as the
Tier 1 entry did; the table says '% yield' without a basis): 8.5 % benzene, 26.3 % toluene,
26.1 % xylenes, C9+ aromatics 13.4 % and non-aromatics 25.7 % by difference. It is one typical
US slate of the 1990s; CCR reformates vary with feed and severity (above 70 % v/v aromatics,
SRC-5). Three lumps (process/materials.yaml):

- **XYL**, the C8 aromatics with ethylbenzene, takes m-xylene's properties (C8H10 for all four,
  so the element balance is exact; their boiling points lie within 136 to 144 degC);
- **C9A**, the C9+ aromatics, takes 1,2,4-trimethylbenzene's (ASSUMED; C10+ aromatics boil higher);
- **NA**, the non-aromatics, takes n-heptane's (C7H16, ASSUMED, as the Tier 1 dataset did). This
  lump hides that C5-C6 paraffins boil below benzene and C8 paraffins near the xylenes: the
  benzene and toluene columns see one non-aromatic between benzene and toluene, and the splitter
  sends all of it overhead. Non-aromatics that co-boil with the products are what the extraction
  must remove, so the lump does not change the extraction's split, only where its small slip
  ends up (D-005).

Water and sulfur in the feed are not modelled (CCR feed is hydrotreated).

## D-004 Extraction and solvent recovery (2026-12-03)

The extraction section is lumped into five steps: the extractor with its extractive stripper
(E-201; the stripper's overhead of light non-aromatics returns to the extractor inside the step,
SRC-1), the raffinate wash column (W-202), the solvent recovery column (C-203), the slipstream
splitter (SP204) with the regenerator (V-205, D-006) and the lean solvent mixer.

- **Solvent ratio:** 3.0 kg of lean solvent per kg of extractor feed, the solvent/feed ratio of
  SRC-3 Table I (US 4,058,454 used 3.8 by volume on an 88 vol% aromatic feed). A design
  specification varies the sulfolane make-up S21 for it: the make-up replaces what leaves (the
  washed raffinate and the regenerator residue), so it sets the inventory. Lean solvent 260 t/h.
- **Recoveries (ASSUMED):** 99.5 % of the benzene and toluene, 98 % of the xylenes and 90 % of
  the C9+ aromatics go to the extract; 0.05 % of the non-aromatics. The Tier 1 entry's 99.5 %
  rested on a UOP web page for extractive distillation that no longer resolves (SRC-8), and its
  98 % for xylenes on nothing; no open source read here gives the recoveries of a sulfolane
  liquid-liquid unit (SRC-4 gives none). They stay ASSUMED, kept from the Tier 1 entry so the
  product split is comparable. The non-aromatics slip is set for the benzene purity (D-005).
- **Conditions** after SRC-4's example: extractor 85 to 99 degC, 620 to 900 kPa(a); stripper
  bottom 441 K; recovery column 38 kPa(a) top, 60 kPa(a) and 443 K bottom (vacuum keeps the
  solvent cool, SRC-1); wash column 311 K, 515 kPa(a).
- **Sulfolane losses (ASSUMED):** 20 ppm of the circulating sulfolane dissolves in the raffinate;
  the wash recovers 95 % of it, leaving about 10 ppm(wt) in the raffinate (0.26 kg/h). No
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
| C-101 splitter, 200/230 kPa(a) | C6-C8 cut | 99.8 % of the xylenes and 2 % of the C9+ overhead | C9+ bottoms 99.6 wt% C9+ |
| C-401 benzene, 130/160 kPa(a) | benzene | 99.95 % of the benzene, 0.01 % of the toluene, half of the non-aromatics slip | benzene 99.89 wt% (BREF 99.8 to 99.95 %) |
| C-402 toluene, 120/150 kPa(a) | toluene | 99.9 % of the toluene, 0.1 % of the xylenes | toluene 99.86 wt% |
| C-403 xylenes, 60/80 kPa(a) | mixed xylenes | 99.5 % of the xylenes, 2 % of the C9+ | mixed xylenes 99.88 wt% |

The raffinate carries 2.7 wt% aromatics, the joined C9+ product 1.3 wt% xylenes. Overall
recoveries from the reformate: benzene 99.6 %, toluene 99.5 %, xylenes 97.3 %. Thiophene,
bromine index, colour and the C8 isomer split are not modelled.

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
  that the residue, 0.027 kg per t of benzene, toluene and xylenes, sits near the midpoint
  (0.0265) of the BREF's 0.003 to 0.05 kg/t (SRC-1 4.3.6.4; the BREF does not name the basis of
  that range, read as per t of product as the Tier 1 entry did). The residue is counted as
  sulfolane (its gums, degradation products and scale are not modelled) and leaves as
  product:SLUDGE.
- **Clay:** 0.377 kg per t of benzene, toluene and xylenes, the midpoint of the BREF's Table 4.5
  range for BTX extraction units, fresh clay taken equal to the spent clay: 181 t/a, an LCI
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
| C-101 splitter | 0.454 | 0.590 | 18.63 MW fired | 15.13 MW (incl. cooling the cut to 358 K) |
| C-401 benzene | 3.155 | 4.101 | 3.07 MW MP steam | 4.65 MW |
| C-402 toluene | 1.636 | 2.127 | 8.02 MW MP steam | 8.11 MW |
| C-403 xylenes | 0.713 | 0.927 | 4.27 MW MP steam | 4.77 MW |

- **Extraction section (Q3):** 526 Btu per lb of extract, SRC-3's prior-art scheme (its improved
  schemes 446 and 457), converted at 2.326 kJ/kg per Btu/lb: 1224 kJ/kg x 60.4 t/h = 20.5 MW of
  MP steam for the stripper, the recovery column, the water stripper and the regenerator
  together. It is a patent figure for one feed, taken over for this one (L-1); what it covers is
  the patent's process heat duty. Its heat rejected (Q4, 22.2 MW: condensers, the lean solvent
  and raffinate trim coolers) closes the section's energy balance. The lean solvent's heat
  exchange with the rich solvent and the water stripper is inside these figures.
- **Clay treater heater E-301:** 3.84 MW of MP steam, the extract from 336 to 448 K.
- **Fired heat:** the splitter's bottoms boil at 478 K, too hot for MP steam (471 K), so its
  reboiler is a fired heater, counted as heat absorbed (as hda-1 counts its feed heater) and
  linked to heat from natural gas, whose background holds the combustion.
- **Pumps (P1):** V dP over 0.65 for the reformate, the heart cut, the lean solvent (840 kPa), the
  extract (1462 kPa), the refluxes (300 kPa) and the products: 218 kW, 162 kW of it in the
  extraction section. Air coolers, vacuum pumps, instrument air and the furnace's fans are an
  LCI cut-off with an ASSUMED amount (about 400 kW, D-009); the vacuum ejectors' motive steam is
  another (about 600 kW of steam, ASSUMED).
- **No heat integration** between the columns, the extraction section and the reformer: the
  utilities are an upper estimate for this layout.
- **Energy closure** of the script: 0.09 % (59.37 MW in, 59.31 MW out), the difference being the
  pump work of the columns and products, which liquid enthalpies without a pressure term do not
  carry.

Per t of benzene, toluene and xylenes: MP steam 662 kWh (extraction 342, E-301 64, C-401 51,
C-402 134, C-403 71), fired heat 310 kWh (splitter), pumps 3.6 kWh, cooling water 975 kWh.

## D-008 Allocation among the co-products (2026-12-03)

Benzene is the main product and the functional unit (1 kg, stream S26); toluene, mixed xylenes,
raffinate and C9+ aromatics are co-products. Library hierarchy (docs/system-model.md section 2):

1. **Subdivision** is not possible: one splitter, one extraction and one fractionation train make
   all five; the raffinate and the C9+ aromatics are what the separation leaves, sold as gasoline
   components or cracker feed (SRC-1), not wastes.
2. **Physical relationship:** exergy does not apply (all five leave as liquids at 313 K); energy
   content does not either, because benzene, toluene and xylenes are chemical feedstocks, not
   fuels.
3. **WBCSD price ratio:** no open, dated prices of the five were sourced (the registry has none),
   so the ratio cannot be computed. Mass is the preliminary choice, recorded as
   `allocation.deviation` in lca/lca.yaml, as the Tier 1 dataset, styrene-1 and acetone-1 do; it
   is to be re-tested once prices are sourced. Under mass allocation every kg of every product
   carries the same burden: 1.00 kg of reformate and 0.58 kWh of heat per kg.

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
water through the shared lci/mappings.yaml. The link of the reformate is by mass, and
catalytic-reforming-1's reformate (stream S29, 0.890 kg C/kg, 0.9 wt% benzene) is not this
plant's DOE slate (0.891 kg C/kg, 8.5 wt% benzene): the linked system supplies about 0.2 % less
carbon than it consumes (our arithmetic). This plant's extraction does not yet take
catalytic-reforming-1's composition (a follow-up issue). Relinked at the batch integration of
2026-12-03 from catalytic-reforming-1's superseded Tier 1 dataset `catalytic-reforming-ccr`
(C9H15, 0.877 kg C/kg, about 1.5 % short in carbon), which was then removed. Gaps: the sulfolane make-up (no
library producer, no shared entry), the clay and the spent clay, the regenerator residue.
Cut-offs with an ASSUMED amount: other electrical consumers (about 3.2 GWh/a, 6.7 kWh per t of
benzene, toluene and xylenes), the ejectors' motive steam (4.8 GWh/a); and the clay steaming.
Emission exclusions (not quantified in the sources): fugitive and vent VOC including benzene,
SO2 from sulfolane degradation, storage, organics in the effluents.

## D-011 Consumers relinked (2026-12-03)

`grep btx-1 processes/*/lca/mappings.yaml` finds seven plants that linked the Tier 1 dataset:
toluene for acrylic-acid-1 (entrainer make-up), benzyl-alcohol-1, benzyl-bromide-1,
benzyl-chloride-1, methyltriphenylphosphonium-bromide-1 and p-toluenesulfonyl-chloride-1, and
benzene for nitrobenzene-1. Each now links `processes/btx-1/lca/dataset.yaml`,
`product:TOLUENE` or `product:BENZENE`, kg for kg, the same unit and grade (toluene 99.86 wt%,
benzene 99.89 wt%, which each consumer takes as pure, as before). Each consumer's `cheme assess
lca --write` and `--check` were run (their studies do not read the Atlas link, so their files
are unchanged apart from regeneration). The library tests that pin the link
(tests/test_benzyl_alcohol_1.py, tests/test_benzyl_chloride_1.py) follow the new path.
caprolactam-1, cumene-1, ethylbenzene-1 and hda-1 name btx-1 as one possible supplier without
linking it; their texts stay true.

## D-012 The Tier 1 dataset, superseded (2026-12-03)

`lca/datasets/btx-reformate-extraction.yaml` (same products, same route) is removed once every
consumer is relinked (D-011), as adipic-acid-1 (#601) and vcm-1 (#607) did. Its sources (SRC-1,
SRC-2, SRC-5) stay here and in process.yaml. Per t of benzene, toluene and xylenes:

| | Tier 1 (removed) | Tier 2 (this flowsheet) |
|---|---|---|
| reformate | 1661 kg | 1666 kg |
| raffinate / C9+ aromatics | 438 / 223 kg | 440 / 226 kg |
| benzene / toluene / xylenes | 140 / 435 / 425 kg | 141 / 436 / 423 kg |
| electricity | 41.5 kWh (BREF midpoint) | 3.6 kWh pumps (+ 6.7 kWh cut off) |
| steam | 576.5 kWh (BREF midpoint) | 662 kWh (calculated; 6 % above the BREF's BB2 steam maximum of 622) |
| fired heat | 512 kWh (BREF fuel midpoint, extraction unit) | 310 kWh (reformate splitter, outside the BREF's BB2) |
| total, BREF's BB2 boundary | 1130 kWh | 665 kWh (without the splitter) |
| clay / sludge | 0.377 / 0.0265 kg | 0.377 / 0.027 kg |

The Tier 1 dataset's energy was the BREF's midpoints and so "inside" its range by construction;
the Tier 2 energy is calculated and lands at the low end of the BREF's total (633 to 1564 kWh/t),
with no fired heat inside the BB2 boundary, because every reboiler there is on steam. Taken row by
row it does not sit inside: its MP steam, 662 kWh/t, is 6 % above the BREF's BB2 steam maximum of
622 kWh/t (Table 4.3), while it has none of the BB2 fuel row's 149 to 875 kWh/t, which the BREF's
plants burn in fired reboilers where this design uses steam (and no heat integration, D-007).

## Method and dependency table

| result | method | depends on |
|---|---|---|
| material balance | core propagate, specified splits, 2 specs, 1 tear | D-003 to D-006 |
| column temperatures and duties | scripts/balance.py, Raoult, Underwood x 1.3 | D-005, D-007, SRC-6 |
| extraction heat | SRC-3's 526 Btu/lb | D-007, L-1 |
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
| O-1 | an open, current EU reformate composition by carbon number | the product split, the splitter's duty, the variant with a C7/C8 cut (D-001, D-003) |
| O-2 | sourced recoveries of a sulfolane liquid-liquid unit; downside case: GTC Technology's US 6,565,742 (Aromatics separation process and method of retrofitting existing equipment for same, https://patents.google.com/patent/US6565742B1/en) says a prior-art sulfolane design on a BTX-range feed may lose upwards of 15 % or more of the xylenes in the feed to the raffinate, the solvent holding xylenes less than benzene (read via a fetch summary, 2026-12-03), against the 2 % assumed here | the product split and the raffinate's aromatics (D-004) |
| O-3 | open, dated prices of benzene, toluene, mixed xylenes, raffinate and C9+ aromatics | the WBCSD test and possibly the allocation (D-008) |
| O-4 | a sulfolane LCI (butadiene and SO2 via sulfolene) | the make-up gap (0.031 kg/t) |
| O-5 | heat integration (the xylenes column's overhead reboiling other columns, BREF 4.2.2.3.1) | the steam (D-007) |
