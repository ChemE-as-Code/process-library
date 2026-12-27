# Polyvinyl alcohol from vinyl acetate

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents, open papers, the
> open chemicals and thermo packages) and is checked by automated tools; it has had no
> independent human review. It is not approved for construction, operation, procurement or safety
> decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Polyvinyl alcohol powder, 98.5 mol% hydrolysed, 50 kt/a, concept stage. Vinyl acetate is
polymerised in methanol to 50 % conversion; the unreacted monomer is stripped with methanol vapour
and recycled; the polyvinyl acetate is methanolysed with sodium methoxide on a belt; the polymer is
milled, neutralised, washed with methanol, centrifuged and dried. The methanol is recovered in
three columns, one of them an extractive distillation with water, and methyl acetate is the
co-product.

Per kg of powder, before allocation:

| | |
|---|---|
| vinyl acetate | 1.900 kg |
| methanol | 0.678 kg |
| sodium methoxide, 30 wt% solution | 0.059 kg |
| acetic acid | 0.020 kg |
| make-up water | 0.327 kg |
| methyl acetate, 94.4 wt%, water-wet | 1.697 kg out |
| waste water (8.6 wt% sodium acetate) | 0.275 kg out |
| LP steam | 3.25 kWh |
| electricity (ASSUMED) | 0.19 kWh |
| cooling | 3.80 kWh |

What to know before using a number:
- `scripts/balance.py` closes the whole plant with its four recycles; the conversions, splits and
  reflux ratios are inputs. `scripts/columns_check.py` shows stage by stage that the columns can make
  the splits, against minimum reflux. No process simulator was run (DESIGN.md D-011).
- The mass allocation gives the polymer 37 % of the burden and the methyl acetate 63 %. That share is a
  stated deviation, since no open prices were found, and it decides the LCA result (D-010).
- The grade is fully hydrolysed. The suspending agents that `pvc-1` buys are partially
  hydrolysed; this entry stands in for them as a proxy (D-003).
- No open plant figure for monomer, steam or power was found, so nothing here is validated.

**Hazards.** Vinyl acetate polymerises with about 1 MJ/kg: loss of cooling in the reactors, or
storage of the recycled monomer, which has no inhibitor, can run away. Vinyl acetate, methanol and
methyl acetate are flammable, methanol is toxic, and the dryer handles a solvent-wet combustible
powder (DESIGN.md D-012). No HAZOP at the concept stage.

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
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `balance.py`, the plant's balance (checked in CI by ADR 0027), and `columns_check.py`, the stage-by-stage check of the columns (DESIGN.md D-005, D-008) |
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
cheme process build             # BFD and PFD from process/*.yaml
cheme process propagate --check # the two polymerisation duties by core
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI in lca/
cheme run scripts/balance.py    # the plant's heat and material balance
cheme run scripts/columns_check.py  # column splits, stages and minimum reflux
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
