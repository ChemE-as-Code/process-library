# Benzene, toluene and mixed xylenes from catalytic reformate

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous aromatics plant that recovers benzene, toluene and mixed xylenes from
100 t/h of debutanised catalytic reformate by sulfolane liquid-liquid extraction, the process the
EU LVOC BREF (2017, 4.2.2.2.1) names as the most common where all three are recovered. The
flowsheet's material balance is solved by cheme-as-code, the energy flows come from a balance
script, and the LCI is generated from the flowsheet. Needs cheme-as-code 1.13.0.

Until December 2026 this folder held a manifest and a hand-written Tier 1 dataset of the same
route (the BREF's utility midpoints with a typical reformate slate). It is replaced by the
flowsheet's dataset, and the seven library plants that linked it now link the new one
(DESIGN.md D-011, D-012). Since issue #648 the feed is the reformate of the library's own
reformer, `catalytic-reforming-1`, which the LCI links, instead of the US DOE (2000) slate with
8.5 wt% benzene (DESIGN.md D-013).

## The process

- **Reformate splitter (C-101).** The reformate (catalytic-reforming-1's stream S29: 0.9 wt%
  benzene, 23.1 % toluene, 23.9 % C8 aromatics, 27.9 % C9+ aromatics, 24.2 % non-aromatics) is
  cut between the xylenes and the C9+ aromatics. The C9+ aromatics leave at the bottom (fired
  reboiler). The reformate is poor in benzene because the reformer's naphtha holds few C6
  hydrocarbons, the benzene precursors.
- **Extraction (E-201, W-202, C-203, V-205).** The C6-C8 cut meets 3.0 kg of lean sulfolane per kg
  in a countercurrent extractor with an extractive stripper. The raffinate is washed with water
  to recover the dissolved solvent; the rich solvent gives up the aromatics in a vacuum recovery
  column; a regenerator on a 1 % slipstream removes degradation products as a residue. Conditions
  after UOP's US 4,058,454, solvent ratio and heat after UOP's US 5,176,821.
- **Clay treatment (E-301, R-301).** The extract is heated to 448 K and passes one of two clay
  treaters, which take out olefin traces.
- **Fractionation (C-401, C-402, C-403).** Benzene (99.86 wt%) overhead of the benzene column,
  whose distillate receiver drains the water; toluene (99.88 wt%) overhead of the toluene
  column; mixed xylenes (99.86 wt%) overhead of the xylenes column, whose small heavy bottoms
  join the C9+ aromatics.

No para-xylene recovery, isomerisation or toluene conversion: mixed xylenes are the product.

## Key numbers, per t of benzene, toluene and xylenes together

| | |
|---|---|
| reformate | 2122 kg (catalytic-reforming-1) |
| products | 19 kg benzene, 487 kg toluene, 494 kg mixed xylenes |
| co-products | 528 kg raffinate (2.6 wt% aromatics), 594 kg C9+ aromatics |
| MP steam | 681 kWh (extraction 344, clay heater 64, the three columns 273) |
| fired heat | 394 kWh (the reformate splitter's reboiler) |
| electricity | 11.2 kWh (pumps 4.0, the splitter furnace's fan 0.6, air-cooler fans 6.7) |
| heat to air, cooling water | 691 kWh (column condensers, rundown air coolers), 388 kWh removed |
| sulfolane, clay | 0.033 kg, 0.38 kg |
| water drained, regenerator residue | 0.30 kg, 0.029 kg |

Per hour, 100 t of reformate give 0.89 t of benzene, 22.97 t of toluene, 23.27 t of mixed
xylenes, 24.87 t of raffinate and 28.01 t of C9+ aromatics (on the DOE slate before #648: 8.46,
26.18, 25.40, 26.41 and 13.55 t).

The steam and electricity of the extraction and fractionation, 692 kWh/t, sit at the low end
of the LVOC BREF's 633 to 1564 kWh/t for BTX extraction units (Table 4.3); the BREF's figures
do not include the reformate splitter, which is usually a refinery column. Row by row, the
electricity (11.2 kWh/t) is at the low end of the BREF's 11 to 72, and the MP steam (681 kWh/t)
is 9 % above its steam maximum of 622 kWh/t, while the design has none of the BREF's fuel row
(149 to 875 kWh/t): its reboilers are all on steam, the xylenes column included (often fired in
the BREF's plants; fired, the steam would be 597 kWh/t), with the extraction's prior-art heat
and no heat integration (DESIGN.md D-014).

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml` | the flowsheet with two design specifications (sulfolane and water make-up) and the lean solvent recycle; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the column temperatures and duties (Raoult's law, reflux 1.3 x Underwood's minimum), the extraction section's heat from US 5,176,821, the air and water coolers, pumps and fans, with the plant's energy closure |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-014), the core limits (L-1 to L-4) and the open inputs |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- **The feed is one modelled reformate,** catalytic-reforming-1's, whose conversions are
  themselves assumed, carried in three lumps (C8 aromatics as m-xylene, C9+ as trimethylbenzene,
  all non-aromatics as n-heptane). It sets the product split and the reformate per t of product;
  with 0.9 wt% benzene the plant makes mostly toluene and xylenes. A benzene-rich reformate would
  need a reformer on a C6-rich naphtha, which the library does not have.
- **The recoveries are assumed** (99.5 % benzene and toluene, 98 % xylenes in the extraction): no
  open source read gives them for a sulfolane liquid-liquid unit.
- **The extraction section's heat is a patent figure** (526 Btu per lb of extract) for another
  feed, not a model; the column duties rest on ideal-liquid volatilities and an assumed reflux
  factor. No heat is integrated, so the steam is an upper estimate for this layout.
- **Electricity is pumps and fans** (11.2 kWh/t, from assumed efficiencies, fan pressures and
  air temperature rise); the furnace's induced-draft fan, instrument air, lighting and heat
  tracing are a cut-off without an amount in `lca/lca.yaml`, and the vacuum ejectors' steam one with an assumed amount.
- **Not counted:** fugitive and vent VOC including benzene, SO2 from sulfolane degradation,
  organics in the effluents, storage (LCI exclusions); sulfolane, clay and the regenerator
  residue are LCI gaps.
- **Mass allocation** among the five products is a recorded deviation: no open prices were
  sourced for the WBCSD test.

## Linking

The main product has the registry slug `benzene` (`product:BENZENE`); `toluene`
(`product:TOLUENE`), `xylenes`, `aromatics-raffinate` and `heavy-aromatics` are co-products,
allocated by mass (benzene 0.9 %, toluene 23.0 %, mixed xylenes 23.3 %, raffinate 24.9 %, C9+
aromatics 28.0 %). The reformate links the Atlas producer `catalytic-reforming-1` (its Tier 2
dataset `lca/dataset.yaml`), by mass, and is that reformate's composition (0.889 against 0.890
kg C/kg as lumped, so the link closes in carbon within 0.03 %). Fired heat links heat from
natural gas, MP steam heat from steam.

Library plants that link this dataset: toluene for `acrylic-acid-1`, `benzyl-alcohol-1`,
`benzyl-bromide-1`, `benzyl-chloride-1`, `methyltriphenylphosphonium-bromide-1` and
`p-toluenesulfonyl-chloride-1`; benzene for `nitrobenzene-1`. `cumene-1`, `ethylbenzene-1`,
`caprolactam-1` and `hda-1` choose their supplier themselves. The products have no grade of their
own, and the build takes the first producer by process id, so an unpinned consumer of benzene or
toluene added later would get `btx-1`; a new consumer should pin its supplier.
