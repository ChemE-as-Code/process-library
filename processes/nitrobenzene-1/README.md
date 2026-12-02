# Nitrobenzene

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for nitrobenzene by adiabatic mixed-acid nitration of benzene, the route of
the open patents of US 4 091 042 A, US 5 313 009 A and the Bayer/Covestro family (US 7 763 759 B2
and its successors): 60 wt% nitric acid is metered into circulating sulfuric acid, and benzene in
6 % excess is dispersed into the mixed acid (3.2 wt% HNO3, 67.1 wt% H2SO4) in a pipe nitrator,
C6H6 + HNO3 -> C6H5NO2 + H2O, which runs adiabatically from about 374 to 397 K. A separator
divides the crude from the spent acid; the acid is heated and flashed at 10 kPa(a) back to its
strength and pumped round. The crude is washed with the flash condensate, with dilute caustic
(which takes the nitrophenols to thermal pressure decomposition) and with demineralised water,
and stripped of benzene and water under vacuum; the benzene is recycled. The plant makes the
nitrobenzene of the library's `aniline-1` and `4-aminophenol-1`.

`cheme process propagate` solves the whole material balance: four design specifications
(`specs:`, core ADR 0070) set the nitric acid for 270 kt/a, the benzene for 6 % excess, the
sulfuric acid make-up for the mixed acid's 3.2 wt% nitric acid and the caustic for the alkaline
wash, together with two tear streams (ADR 0060), the conversion reactor and seven component
separators (`recovery:`). `scripts/balance.py` gives the energy balance, which core cannot
calculate for the acid. Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and
the core limits hit.

Headline numbers and their caveats:
- Per kg of nitrobenzene: 0.637 kg benzene, 0.859 kg nitric acid 60 wt% (0.516 kg HNO3),
  3.2 g sulfuric acid, 3.9 g caustic soda 50 wt%, 0.237 kg demineralised water; 0.585 kg acidic
  and neutral effluent, 0.154 kg alkaline wash water with 1.36 wt% nitrophenolates, 0.23 g of
  off-gas; 0.152 kWh LP and 0.027 kWh MP steam, 0.398 kWh to cooling water, 0.009 kWh of
  electricity.
- The product holds 99.96 wt% nitrobenzene with 200 ppm dinitrobenzene, 100 ppm benzene and
  63 ppm water; 99.6 % of the benzene and 99.2 % of the nitric acid end in it.
- The steam: the nitration's heat (-117 kJ/mol) does not quite evaporate the water the 60 wt%
  nitric acid brings, so 5.1 MW of LP steam heats the spent acid ahead of the flash (D-009).
  The heat of desorption of water from the acid and the flash's pressure come from Zeleznik's
  tables (J. Phys. Chem. Ref. Data 1991); the acid's heat capacity is ideal mixing, and no
  property package of core covers the acid (L-2).
- The washes' splits, the entrained acid and the wash water amounts are ASSUMED inside what the
  patents state (D-005 to D-007).
- The runaway of the nitration, the nitrophenols in the alkaline wash water and its treatment
  are reasoned in D-010, not screened: core's screening needs kinetics the open sources do not
  give (L-3).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components, blocks, steps, streams, design specifications, tears and reactions, the nitrator declared adiabatic: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | every duty and power and the temperatures core does not derive (D-009) |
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
cheme process propagate --fill  # the feeds, the loops and the separators
cheme run scripts/balance.py    # every duty and power, the temperatures core does not derive
cheme assess lca --write        # the preliminary LCI
```
