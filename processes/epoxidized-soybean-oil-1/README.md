# Epoxidized soybean oil (performic acid formed in situ)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (a repository paper, patents,
> regulations, the open chemicals and thermo packages) and is checked by automated tools; it has
> had no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Epoxidized soybean oil, a plasticizer and stabilizer for PVC, 5000 t/a, a batch plant at the
concept stage: hydrogen peroxide (50 wt%) is dosed over 6 h into refined soybean oil and formic
acid at 333 K; the batch is settled, washed with dilute caustic soda and vacuum dried. The reactor
is cheme's semi-batch model with rate constants fitted to published tests
(`scripts/kinetics.py`); the separations are assumed splits. The decisions, sources and
assumptions are in `DESIGN.md`, the balance in `process/flowsheet.yaml` (BFD and PFD generated from
it), the batch cycle in `process/recipe.yaml`, the preliminary LCI in `lca/`.

**Hazards.** Epoxidation of vegetable oils is known for thermal runaways. Here the adiabatic
temperature rise is 397 K, and a cooling failure during the dosing would take the batch past the
boiling point of water and release far more gas than the vent takes: the two warnings
`cheme process reactor-hazards` prints are findings, not noise. The design needs
reaction calorimetry, a dosing interlock and an emergency relief before any use. Hydrogen peroxide
and performic acid are strong oxidizers that iron, copper, alkali and dirt decompose; the oxygen
they give makes head spaces oxygen-rich above combustible oil. Formic acid and caustic soda are
corrosive (DESIGN.md D-011). No HAZOP at the concept stage.

**Effluent.** The treated effluent still holds about 920 mg/kg of hydrogen peroxide. Peroxide
polishing is required downstream of the battery limit before any biological treatment; it is not
modelled here (DESIGN.md D-008).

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
| `process/recipe.yaml` | the batch recipe: batch size, unit procedures and their operations (`cheme process recipe`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `kinetics.py`, the fit of the lumped rate constants to the published tests (DESIGN.md D-005, run in CI by ADR 0069) |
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
cheme process propagate --fill  # every stream from the feeds, and the duties of R-101 and T-401
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process recipe            # batch cycle, vessel, jacket, vent (--svg)
cheme process reactor-hazards   # thermal screening: accumulation, MTSR, gas release
cheme run scripts/kinetics.py   # the rate constants fitted to the published tests
cheme assess lca --write        # the preliminary LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
