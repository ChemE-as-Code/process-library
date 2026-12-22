# Fumaric acid (hydrolysis of maleic anhydride and catalytic isomerisation)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents, the NIST Chemistry
> WebBook, PubChem, the JECFA specification, an open-access review, the open chemicals and thermo
> packages) and is checked by automated tools; it has had no independent human review. It is not
> approved for construction, operation, procurement or safety decisions and comes with no
> warranty. Check the design maturity and review status in `process.yaml` before relying on any
> number.

Fumaric acid, technical (resin) grade, 10 kt/a, concept stage: molten maleic anhydride from the
library's maleic-anhydride-1 plant (outside the boundary) is hydrolysed in water to a 40 wt%
maleic acid solution, isomerised to fumaric acid with thiourea as catalyst, crystallised by
cooling, centrifuged with a water wash and dried. The mother liquor, with the catalyst, goes once
through to biological wastewater treatment. Core's `cheme process propagate` solves the balance
(conversion reactors, crystallizer on the solubility curve, centrifuge, dryer). The decisions,
sources and assumptions are in `DESIGN.md` (fermentation as a variant only); the balance in
`process/flowsheet.yaml` (BFD and PFD generated from it); the preliminary LCI in `lca/`.

**Hazards.** Molten maleic anhydride is corrosive and a respiratory and skin sensitiser.
Thiourea is suspected of causing cancer and of damaging the unborn child (H361d, EU harmonised
classification) and is toxic to aquatic life;
it leaves with the mother liquor to the wastewater treatment. Dry fumaric acid is an eye
irritant and its dust can explode in the dryer and the bag filter (DESIGN.md D-009). No HAZOP at
the concept stage.

A plant design kept as plain files in git: P&IDs in DEXPI 2.0.1 (the open P&ID exchange
standard) in `pid/`, engineering lists as YAML, decisions and progress as Markdown. Edited by
people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core).

New to ChemE-as-Code? [cheme-as-code.org](https://cheme-as-code.org) explains the idea in plain
language, the [documentation](https://docs.cheme-as-code.org) describes the commands and files,
and the [Process Atlas](https://atlas.cheme-as-code.org) is a library of chemical processes built
with the same tools. ChemE-as-Code is research software in active development: research output,
not engineering advice.

## What is where

| Path | Contents |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none at the concept stage |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks and streams: the source of the block flow and process flow diagrams (BFD, PFD) in `process/*.xml` |
| `process/narrative.md` | how the plant runs, section by section |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | scripts that draft sheets (none needed yet; no balance script, core solves the balance) |
| `.claude/skills/` | skills: the instructions an AI agent follows when it works here |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here.
- **The skills in `.claude/skills/` are copies** of the ones in cheme-as-code, so that Claude Code
  finds them here. After upgrading (`uv tool upgrade cheme-as-code`), run `cheme skills update` to
  refresh them; `cheme skills status` shows which are out of date. A skill you changed here is
  kept.

## Quick start

```sh
uv tool install git+https://github.com/ChemE-as-Code/core.git   # once: the cheme command
cheme git-setup                 # once per clone: readable P&ID diffs + pre-commit hook
cheme validate                  # after every change
```

## More commands

```sh
cheme status                    # where the plant stands: sheets, findings, gates, sign-offs
cheme process propagate --check # the balance: reactors, crystallizer, centrifuge, dryer
cheme process crystallizers     # the crystallizer, centrifuge and dryer balances and duties
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). The plant data and models of
this entry (YAML, Markdown, generated drawings and results) are published under CC BY 4.0 as
part of the ChemE-as-Code process library.
