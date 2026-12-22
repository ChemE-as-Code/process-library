# Oxalic acid dihydrate (ethylene glycol, nitric acid and oxygen)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents, a government
> inventory report, PubChem, the open chemicals and thermo packages) and is checked by automated
> tools; it has had no independent human review. It is not approved for construction, operation,
> procurement or safety decisions and comes with no warranty. Check the design maturity and
> review status in `process.yaml` before relying on any number.

Oxalic acid dihydrate, 10 kt/a, concept stage, issue ChemE-as-Code/process-library#1618: ethylene
glycol is oxidised by nitric acid in a circulating sulfuric / nitric acid liquor under oxygen
(the Mitsubishi Edogawa process of US 3,678,107 A and US 3,691,232 A), the NO is turned back into
nitric acid in the reactor and an off-gas absorber, the dihydrate is crystallised by cooling,
centrifuged, washed and dried, and the mother liquor returns through a vacuum concentrator. The
material balance is solved by `cheme process propagate` with four design specifications and one
tear stream; the duties core cannot model are in `scripts/balance.py`. The decisions, sources and
assumptions are in `DESIGN.md`; the balance in `process/flowsheet.yaml` (BFD and PFD generated
from it); the preliminary LCI in `lca/`. The unabated N2O, 6.7 kg per t of anhydrous acid, is
bounded by the patent's nitric acid balance (all the nitric acid recovered; DESIGN.md D-005) and
gives 1.37 kg CO2-eq per kg of dihydrate gate to gate; at the analogue of the Japanese
inventory's glyoxylic acid factor (81 to 99 kg/t) it would be 15.9 to 19.3.

**Hazards.** Hot nitric / sulfuric acid liquor under oxygen at about 5 bar(a) with an organic
feed: an oxidiser-fuel and runaway hazard, so glycol is dosed into an excess of acid. NOx and
N2O in the off-gas; corrosive acids; oxalic acid is harmful if swallowed and damages the eyes
(DESIGN.md D-011). No HAZOP at the concept stage.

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
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks, steps, design specifications and streams: the source of the block flow and process flow diagrams (BFD, PFD) in `process/*.xml` |
| `process/narrative.md` | what each section does (proposed) |
| `equipment/equipment-list.yaml` | the main equipment of the PFD |
| `control/`, `piping/`, `safety/`, `layout/`, `electrical/`, `estimate/` | empty templates at the concept stage; each folder's `README.md` says what goes there |
| `lca/` | the preliminary life cycle inventory (`lca.yaml`, `mappings.yaml` and the files `cheme assess lca --write` generates) |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off) |
| `reviews/`, `runs/` | review records; one record per design session (`runs/README.md`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with the source register, change log, stage definitions |
| `scripts/` | `balance.py`, the duties and powers core cannot model (DESIGN.md D-009, checked in CI by ADR 0027) |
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
cheme process propagate --check # the material balance with the design specifications and the recycle
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme run scripts/balance.py    # the crystalliser, concentrator, dryer and power (D-009)
cheme assess lca --write        # the preliminary LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
