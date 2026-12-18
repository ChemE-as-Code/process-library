# p-Xylene and o-xylene from mixed xylenes (xylene loop)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents, the EU LVOC BREF,
> the chemicals and thermo packages) and is checked by automated tools; it has had no independent
> human review. It is not approved for construction, operation, procurement or safety decisions
> and comes with no warranty. Check the design maturity and review status in `process.yaml`
> before relying on any number.

p-Xylene (main product) and o-xylene from the mixed xylenes of the library's btx-1, concept
stage: atmospheric and pressurised xylene splitters and o-xylene column, p-xylene recovery by
simulated-moving-bed adsorption with p-diethylbenzene as the desorbent, extract and raffinate
columns (the raffinate column reboiled by the pressurised splitter's overhead), vapour-phase
isomerisation of the raffinate with ethylbenzene dealkylation to benzene and ethane and a
hydrogen recycle (make-up from hydrogen-1), stabiliser, deheptaniser and benzene column. 23.3 t/h
of mixed xylenes give 11.6 t/h p-xylene, 5.0 t/h o-xylene, 4.3 t/h benzene, a small toluene-rich
cut, C9+ aromatics and fuel gas. The decisions, sources and assumptions are in `DESIGN.md`; the balance, solved by DWSIM,
in `process/flowsheet.yaml` (BFD and PFD generated from it); the preliminary LCI in `lca/`.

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
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet at the concept stage |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks and streams: the source of the block flow and process flow diagrams (BFD, PFD) in `process/*.xml` |
| `process/simulation.yaml` | the DWSIM model: property package, unit specs, tear streams (`cheme process simulate`) |
| `scripts/auxiliary_power.py` | the electricity the simulation does not give (bed circulation, reflux and transfer pumps, the heater's forced-draft fan), carried in `lca/lca.yaml` (DESIGN.md D-016) |
| `equipment/equipment-list.yaml` | the equipment of the PFD with its duties |
| `lca/` | life cycle inventory: `lca.yaml` (goal and scope), `mappings.yaml` (Atlas links), generated results and `dataset.yaml` |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `.claude/skills/` | skills: the instructions an AI agent follows when it works here (not in git: `cheme skills update`) |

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
cheme validate                  # after every change
cheme process simulate --check  # the DWSIM balance (needs the cheme-dwsim container)
cheme process streams           # stream table with provenance, block balances
cheme assess lca --check        # the LCI outputs are current
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). The plant data and models of
this library entry (YAML, reports, generated drawings and results) are published under CC BY 4.0
as part of the ChemE-as-Code process library.
