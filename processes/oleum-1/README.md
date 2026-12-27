# Oleum and liquid sulfur trioxide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (the EU LVIC-AAF BREF,
> patents, a supplier's public bulletin, the NBS tables, PubChem, the open chemicals package) and
> is checked by automated tools; it has had no independent human review. It is not approved for
> construction, operation, procurement or safety decisions and comes with no warranty. Check the
> design maturity and review status in `process.yaml` before relying on any number.

Oleum with 32 wt% free SO3 (100 kt/a) and liquid SO3 (20 kt/a), concept stage. An oleum tower
sits in the SO3-rich contact gas of the library's sulfuric acid plant (sulfuric-acid-1, its gas
to the intermediate absorber), irrigated with circulating 32 % oleum whose strength is held with
98.5 % acid. Part of the oleum is the product; another part is boiled with MP steam down to 20 %,
and the SO3 vapour is condensed into liquid SO3 while the lean oleum returns to the loop. Every
number of the flowsheet comes from `scripts/balance.py`, which closes the mass, element and energy
balances from open thermochemistry. The decisions, sources and assumptions are in `DESIGN.md`; the
balance in `process/flowsheet.yaml` (BFD and PFD generated from it); the preliminary LCI in
`lca/`, linked by caprolactam-1 (oleum) and hydrogen-fluoride-1 (liquid SO3).

**Hazards.** Oleum and liquid SO3 react violently with water, release dense SO3 and sulfuric acid
mist on any leak, and burn tissue on contact. Liquid SO3 freezes at about 17 C and polymerises,
so its lines and storage are kept warm; about 17 t/h of oleum pass the evaporator near 145 C. No
HAZOP at the concept stage.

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
| `process/simulation.yaml` | the step specification of the adiabatic pump tank (no simulator run) |
| `process/narrative.md` | the process description by section |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `balance.py`, the mass, element and energy balance every flowsheet value cites (DESIGN.md D-004 to D-010, checked in CI by ADR 0027) |
| `.claude/skills/` | skills: the instructions an AI agent follows when it works here |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here. The
  continuous integration (CI) in `.github/workflows/` installs it too.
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

To look at the plant in a browser (P&IDs, streams, 3D layout), install the Viewer extra with
`uv tool install 'cheme-as-code[serve] @ git+https://github.com/ChemE-as-Code/core.git'`, run
`cheme serve` here, and see the [Viewer documentation](https://docs.cheme-as-code.org/viewer/).

## More commands

```sh
cheme status                    # where the plant stands: sheets, findings, gates, sign-offs
cheme run scripts/balance.py    # the balance: closures, tower driving forces, energy breakdown
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI in lca/
cheme check                     # engineering-step gates (--write only at sign-off)
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
