# Bisphenol A polycarbonate by continuous interfacial phosgenation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for bisphenol A polycarbonate pellets by the interfacial process the
Bayer/Covestro continuous-process patents (US 6 613 868 B2, US 8 106 144 B2, US 9 828 464 B2) and
the PBL/TNO MIDDEN report on the Dutch polycarbonate industry describe. Bisphenol A flakes are
dissolved at 15 wt% in caustic soda (2.1 mol NaOH per mol) and phosgenated in dichloromethane in a
pump loop and tubular reactor at 309 K with 1.15 mol phosgene per mol and 4.5 mol% phenol as the
chain terminator; triethylamine couples the oligomers in residence reactors, where the excess
phosgene is hydrolysed. The polymer solution (15 wt%) is separated from the brine, washed with
dilute hydrochloric acid and water in centrifugal separators, concentrated on LP steam to about
65 wt%, freed of solvent in a strand evaporator and a devolatilising extruder (0.5 ppm
dichloromethane) and pelletised. The solvent is condensed, decanted and recycled; the brine and
wash waters are neutralised and steam-stripped of solvent before wastewater treatment.

The polymer is carried per repeat unit with one end pseudo-component per chain (two phenyl
carbonate ends, or one phenyl and one hydroxyl end), so the degree of polymerisation counts every
chain end (DESIGN.md D-005). `cheme process propagate` solves the whole material balance: three
design specifications (`specs:`, core ADR 0070) set the bisphenol A for 100 kt/a, the reactors'
caustic for the brine's free NaOH and the solvent make-up for the organic phase's polymer content,
with two tear streams (ADR 0060), four conversion steps and nine component separators
(`recovery:`). Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core
limits hit.

Headline numbers and their caveats:
- 100 kt/a of pellets (12.5 t/h, ASSUMED): about 43 bisphenol A units per chain, Mn about
  11 200 g/mol (every chain end counted), 80 ppm phenolic OH (US 6 613 868 B2: 70 to 85 ppm),
  0.5 ppm dichloromethane.
- Per kg of pellets: 0.881 kg bisphenol A, 0.439 kg phosgene, 0.793 kg caustic soda 50 wt%
  (2.57 mol NaOH per mol of bisphenol A), 16.3 g phenol, 12.1 g hydrochloric acid 33 wt%,
  6.05 kg demineralised water, 13 g of dichloromethane make-up (the modelled losses only); 0.745 kWh
  of LP steam, 0.158 kWh of HTM heat, 0.201 kWh electricity, 1.27 kWh to cooling water.
- 7.19 kg of wastewater per kg, with 0.53 kg NaCl (the brine at 9.4 wt% NaCl before the wash
  waters join, US 8 106 144 B2: 5 to 10 wt%, typically 6 to 10) and about 17 ppm bisphenol A and phenol; the brine is
  not recycled to a chlor-alkali electrolysis, as integrated plants do (D-006).
- The conversions, the end-group split, every separation and the drives are ASSUMED; the chain
  length is set by the chain terminator's ratio, which core cannot target (L-1, core#410).
- The heat (3.25 GJ/t) is about 60 % of the bottom of the MIDDEN report's steam for a plant that
  precipitates the polymer with steam, and is the process duties without heat integration or the
  systems' losses; the electricity (201 kWh/t) is about twice the report's, half of it the
  extruder its powder plant does not have. The LCI dataset states what is left out
  (`system_boundary.excluded`, D-008).
- The LCI links the bisphenol A (`bisphenol-a-1`), phosgene (`phosgene-1`, a captive supply),
  caustic soda (`chlor-alkali-1`), phenol (`acetone-1`), hydrochloric acid
  (`hydrogen-chloride-1`), demineralised water and nitrogen. Dichloromethane and triethylamine are
  gaps: no library process makes them. The phosgene-free melt route (bisphenol A with diphenyl
  carbonate) is not modelled: no library process makes diphenyl carbonate (D-001).
- Hazards (D-009): phosgene (contained, monitored enclosure; core's screening warns that a
  cooling failure with the feeds running takes the loop beyond phosgene's boiling point),
  dichloromethane (suspected carcinogen, flammable mixtures above about 100 degC), molten phenol,
  caustic and acid.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components (the polymer per repeat unit with its chain ends), blocks, steps, streams, design specifications, the tears and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties, powers and temperatures core does not calculate, and the checks of the degree of polymerisation, end groups and brine (D-005, D-008) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here.
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`, unless `process.yaml` states otherwise); its skills and scripts
  are under AGPL-3.0-or-later (`LICENSE`), like the ChemE-as-Code tools. It is public
  (`publication` in `process.yaml`: public, CC-BY-4.0).
- **The skills in `.claude/skills/` are not in git.** They come with cheme-as-code: run
  `cheme skills update` once in this folder after cloning, so that Claude Code finds them here.

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feeds, the recycles, the splits, the reactors' duties
cheme run scripts/balance.py    # the other duties and temperatures, the DP check; then propagate again
cheme process reactor-hazards   # the reactors' screening (D-009)
cheme assess lca --write        # the preliminary LCI
```
