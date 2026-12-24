# Bioethanol (sugarcane juice)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

Anhydrous fuel ethanol from sugarcane juice in an autonomous distillery of the Brazilian type, on open
plant data. 500 t/h of clean cane are shredded and milled with imbibition water; the juice is limed,
clarified, evaporated to a must of 19 wt% sugars and sterilised. Yeast ferments it in fed-batch tanks
and is centrifuged off, treated with acid and used again. Two columns give hydrous ethanol of 93 wt%,
molecular sieves anhydrous ethanol of 99.56 wt%: 33.1 t/h, 132 400 t/a in 4000 h. The bagasse raises
all the steam and power of the plant, and the surplus electricity goes to the grid. Vinasse, filter
cake and ash go to the cane fields.

Not covered: molasses, distilleries annexed to a sugar mill, cane straw, second-generation ethanol.
**Cane farming, its field emissions and land-use change are outside the gate, and the cane is a
recorded gap of the LCI: no number here is a carbon footprint of sugarcane ethanol.**

Headline numbers and their caveats:
- Yield: 83.5 L of ethanol per t of cane, 84.9 % of the theoretical yield of its sugars. Open values:
  80.4 and 91.6 L/t for two modelled or described plants, 68.6 to 89.0 L/t over most Brazilian mills.
  The cane composition is ASSUMED inside a sourced range (D-004, D-012).
- Fermentation: 0.90 of the theoretical 0.511 g/g, the water of the sucrose inversion counted (D-008).
- Per kg of product: 15.1 kg of cane, 3.66 kg of water, 0.031 kg of lime (as CaO), 0.0082 kg of
  sulfuric acid, 11.7 kg of vinasse, 0.56 kg of filter cake, 5.29 kWh to cooling water.
- Energy: 278 kg of bagasse per t of cane give 97.5 kWh/t of power; the plant uses 28.0 and exports
  69.5 kWh/t. This is a modern 65 bar plant with a condensing turbine that burns all its bagasse;
  the Brazilian mills export 29.3 kWh/t on average (D-011).
- The separations are specified recoveries, not vapour-liquid equilibrium. A shortcut check shows the
  columns' steam, taken from a source, to be above the least heat (D-010, L-1). **No process
  simulation was made** (DWSIM was not available, D-012).
- The preliminary LCI allocates by energy: 87.6 % to the ethanol, 12.4 % to the electricity, without
  a credit for grid power. All CO2 is biogenic; the boiler's NOx, dust, CH4 and N2O are counted from
  published factors (D-011, D-013).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks, steps and streams: the source of the generated BFD and PFD (`process/*.xml`) |
| `scripts/balance.py` | steam cycle, duties, column checks and a second solution of the material balance |
| `equipment/equipment-list.yaml` | main equipment with the numbers known at this stage |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `pid/`, `piping/`, `control/`, `safety/`, `layout/`, `electrical/`, `estimate/` | nothing designed yet |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with their sources, change log, stage definitions |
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
python scripts/balance.py       # steam cycle, duties and the second material balance
cheme process propagate --fill  # the whole flowsheet from the cane
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
