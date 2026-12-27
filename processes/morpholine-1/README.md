# Morpholine

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for morpholine by the gas-phase amination of diethylene glycol with ammonia over
copper-nickel on alumina under hydrogen, after BASF's US 4,739,051 A (Example 1). The glycol is
aminated and closes to the ring with the loss of two waters; the hydrogen is not consumed by this
reaction but keeps the catalyst active. The product is separated by an ammonia column, an
atmospheric water column (after US 8,293,075 B2) and a vacuum morpholine column. Ammonia, hydrogen,
unconverted glycol and the open-chain and morpholinyl intermediates are recycled;
2-(2-aminoethoxy)ethanol (aminodiglycol) is one of these intermediates here, not a co-product
(D-005).

`cheme process propagate` solves the material balance: two design specifications set the fresh
ammonia and hydrogen, together with two tear streams (the glycol recycle and the loop gas).
`scripts/balance.py` gives the duties and temperatures, `scripts/columns.py` checks the columns'
splits and refluxes stage by stage, and DWSIM checks the gas side of the loop. Built only from open
sources; DESIGN.md lists them.

Headline numbers and their caveats:
- Capacity 10 kt/a (1261 kg/h of product; 1600 kg/h of glycol), ASSUMED.
- Product 99.6 wt% morpholine, 0.37 wt% 2-methoxyethanol, 0.01 wt% water (calculated).
- Per kg of product: 1.268 kg diethylene glycol (stoichiometric 1.218 per kg of morpholine), 0.196 kg
  ammonia, 6.8 g hydrogen, 0.119 kg scrubber water; 0.49 kWh of HP, 0.49 kWh of MP and 1.63 kWh of
  LP steam, 3.04 kWh to cooling water, 0.26 kWh of electricity; 0.568 kg of waste water, 12.4 g of
  purge gas (6.6 g of it methane) and 9.8 g of residue.
- The reactor's 42.35 mol each of ammonia and hydrogen per mol of glycol are ASSUMED: the source
  gives no time unit for the gas it circulates (D-004). They set the loop gas, and with it the
  compressor and the loop's heaters.
- 95.7 mol% of the glycol becomes product; 3.4 % is lost as 2-methoxyethanol and 0.9 % in the
  residue purge. The product split is one laboratory example, the conversion that source's limit
  (D-004).
- Three quarters of the hydrogen make-up leave with the 0.5 % purge (ASSUMED); the rest is the side
  reaction to 2-methoxyethanol (D-006).
- The water column's reflux of 4.0 is set by the 2-methoxyethanol (calculated minimum 3.0), not by the
  water. Its NRTL model is checked against three open figures, but no measured VLE data set was read
  (D-007, D-008, O-1).
- The columns could not be run in DWSIM: its databases lack morpholine, 2-methoxyethanol and the
  heavy intermediate (D-012).
- The loop's pressure drop (180 kPa, ASSUMED) sets nearly all the electricity.
- The reaction water carries 4.8 wt% 2-methoxyethanol; its treatment burden is understated (D-011).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/catalysts.yaml` | components, blocks, steps, streams, design specifications, tears, reactions and the catalyst: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model of the loop's gas side and its recorded run (D-012) |
| `process/narrative.md` | how the plant runs, section by section |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | duties, powers and temperatures core does not calculate; the flash of V-101; the energy closure (D-004 to D-009) |
| `scripts/columns.py` | the property model and the three columns' splits and minimum refluxes (D-006 to D-008) |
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
cheme process propagate --fill  # the feeds and the loops
cheme run scripts/balance.py    # the duties and powers (then propagate again)
cheme run scripts/columns.py    # the columns' splits and minimum refluxes
cheme process simulate --fill   # the loop's gas side in DWSIM
cheme process reactor-hazards   # R-101's screen
cheme assess lca --write        # the preliminary LCI
```
