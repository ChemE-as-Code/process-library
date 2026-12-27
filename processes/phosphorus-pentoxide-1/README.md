# Phosphorus pentoxide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents, a US EPA emission
> factor document, the NIST Chemistry WebBook) and is checked by automated tools; it has had no
> independent human review. It is not approved for construction, operation, procurement or safety
> decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Phosphorus pentoxide powder (5 kt/a, ASSUMED) from purchased white phosphorus, concept stage. Liquid
phosphorus burns in dried air in a water-cooled chamber. The vapour is cooled and condenses as loose
powder on cooled walls. Circulating phosphoric acid scrubs the rest out of the tail gas and leaves as
85 wt% acid, a co-product.

| per kg of powder | value |
|---|---|
| white phosphorus | 0.480 kg (stoichiometric 0.436) |
| electricity | 0.255 kWh, nearly all for the air compressor |
| heat to cooling water | 3.44 kWh |
| phosphoric acid 85 wt%, co-product | 0.160 kg |
| phosphoric acid mist in the vent | 0.385 g |

Of the phosphorus, 91.00 % leaves in the powder, 8.97 % in the acid and 0.03 % in the vent. The yield
is that of one patent example. Every number of the flowsheet comes from `scripts/balance.py`; no
simulator was run. The reasons, sources and assumptions are in `DESIGN.md`, the preliminary LCI in
`lca/`.

**Not covered.** Thermal phosphoric acid and polyphosphoric acid as main products, steam raised from
the reaction heat, and the furnace that makes the phosphorus (`DESIGN.md` D-001, D-009).

**Hazards.** White phosphorus ignites by itself in air and is very toxic. The powder reacts violently
with water, and the plant cools hot oxide with water behind the walls. The fume and the acid mist are
corrosive. No HAZOP at the concept stage.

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
| `process/simulation.yaml` | the simulation file; no simulator run (DESIGN.md D-010) |
| `process/narrative.md` | the process description by section |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `balance.py`, the mass, element and energy balance every flowsheet value cites (DESIGN.md D-003 to D-010, checked in CI by ADR 0027) |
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
cheme run scripts/balance.py    # the balance: closures, phosphorus split, duties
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
