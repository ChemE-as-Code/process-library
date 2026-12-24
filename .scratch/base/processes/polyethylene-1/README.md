# High-density polyethylene by slurry polymerisation in a loop reactor

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for high-density polyethylene (HDPE) by the slurry loop route the POL BREF
(2007, section 3.2.3) describes. Polymer-grade ethylene from `ethylene-1` is compressed into a
vertical loop reactor in liquid isobutane at 373 K and 4100 kPa(a), with a Ziegler-Natta catalyst,
1-butene as the comonomer and hydrogen to set the molar mass; 97 % of the ethylene polymerises per
pass. The discharge (about 60 wt% polymer) is flashed at 150 kPa(a), the powder purged with
nitrogen, extruded and cut under water, the pellets degassed with air in the silos. The flash gas
is compressed and condensed and returns to the loop; a lights column takes the hydrogen, ethylene
and ethane out of the gas that does not condense, and part of its overhead is purged to a flare.
A vent recovery unit returns the hydrocarbons of the purge nitrogen.

The polymer is carried as ethylene and 1-butene units with one chain-end hydrogen per chain (every
chain ended by hydrogen), so the molar mass follows from the units over the chain ends (DESIGN.md
D-005). `cheme process propagate` solves the whole material balance: four design specifications
(`specs:`, core ADR 0070) set the ethylene for 300 kt/a, the 1-butene for 1.6 wt% butene units in
the polymer, the isobutane make-up for the discharge's solids and the flare's air, with one tear
stream (ADR 0060), two conversion steps and seven component separators (`recovery:`). Needs
cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats:
- 300 kt/a of pellets (37.5 t/h, ASSUMED): unimodal HDPE, 1.6 wt% butene units (4 ethyl branches
  per 1000 backbone carbons, the midpoint of the Plastics Europe eco-profile's 3 to 5),
  Mn about 20 000 g/mol (ASSUMED target; an upper bound, since only hydrogen-ended chains are
  counted).
- Per t of pellets: 992 kg ethylene and 16.1 kg 1-butene, 1008.1 kg of monomer, at the POL BREF's
  average of the better half of European HDPE plants and its BAT-AEL (both 1008 kg/t; the 4th
  quartile's average is 1066). It lands there through two ASSUMED values: without the 2 kg/t of
  polymer waste it would be 1006, and the 35 % lights purge sets the 5.2 kg/t of ethylene flared;
  0.24 kg hydrogen (eco-profile), 0.82 kg isobutane, 10 kg nitrogen, 100 kg demineralised water.
- Energy per t: 293 kWh electricity (the extruder line 179 kWh, calculated from the polymer's
  enthalpy rise to the melt; the loop pump 40, the ethylene and recycle compressors 29 each),
  13.7 kWh of LP steam, 1306 kWh to cooling water (1049 the loop's polymerisation heat, 3.84 MJ
  per kg). The electricity lies between the IEA's 250 kWh/t and the eco-profile's 432 kWh/t; the
  steam is far below their 278 to 806 and 374 kWh/t. The flash runs mostly on the slurry's own
  heat, but the low figure is also a choice: the condensed diluent returns to the loop without
  distillation (ASSUMED), while the POL BREF's loop process distils the whole compressed flash
  gas; that distillation (roughly 20 to 50 kWh/t), a heated powder dryer, tracing, treater
  regeneration, buildings and the utilities' own power are left out. The averages also cover
  hexane slurry plants with a solvent distillation (D-006, D-008, the dataset's
  `system_boundary.excluded`).
- To air: 21 kg fossil CO2 per t from the flare (the lights purge with 5.2 kg/t of ethylene, and
  the vent recovery's off-gas), 0.23 kg/t hydrocarbons (2 % flare slip and the silo air). The
  hydrocarbons are below the POL BREF's 0.65 to 5.75 kg/t, which includes fugitives that are not
  estimated here.
- 2 kg/t polymer waste to incineration and 0.10 t/t pellet water blowdown.
- Every separation is a component split with ASSUMED shares; core has no property package for
  the slurry, no solid phase, no compressor power and no continuous column model (L-2 to L-5).
- Upgraded from a Tier 1 entry (the eco-profile's European averages of slurry and gas-phase
  plants together): the monomer use falls from 1016 to 1008 kg/t and the energy is now one loop's
  (DESIGN.md D-011).
- The LCI links the ethylene (`ethylene-1`), the purge nitrogen (`asu-1`), the pellet water
  (`demineralised-water-1`) and the isobutane diluent (`butane-isomerisation-1`); the hydrogen the
  shared background. 1-Butene is a gap: no library process makes it. No library plant consumes polyethylene yet.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components (the polymer per structural unit with its chain-end hydrogen), blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the compressors, flash, condenser, column, vent recovery, extruder, drives and temperatures core does not calculate, and the molar mass check (D-005, D-008) |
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
cheme process propagate --fill  # the feeds, the recycle, the splits, the loop's duty
cheme run scripts/balance.py    # the other duties and temperatures, the Mn check; then propagate again
cheme process reactor-hazards   # the reactors' screening
cheme assess lca --write        # the preliminary LCI
```
