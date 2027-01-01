# Propylene oxide and tert-butanol (PO/TBA)

<p align="center">
  <a href="https://cheme-as-code.org"><img src="https://img.shields.io/badge/built_with-ChemE--as--Code-0b7285" alt="Built with ChemE-as-Code"></a>
  <a href="https://atlas.cheme-as-code.org"><img src="https://img.shields.io/badge/Process_Atlas-atlas.cheme--as--code.org-2b8a3e" alt="Process Atlas"></a>
  <a href="https://docs.cheme-as-code.org"><img src="https://img.shields.io/badge/docs-cheme--as--code-1c7ed6" alt="Documentation"></a>
  <img src="https://img.shields.io/badge/status-research_preview-orange" alt="Status: research preview">
  <a href="../../actions/workflows/validate.yml"><img src="../../actions/workflows/validate.yml/badge.svg" alt="validate"></a>
</p>

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) from open sources only (patents, the MIDDEN report on a plant of this type,
> an open CC BY 4.0 dataset, the open chemicals and thermo packages) and is checked by automated
> tools; it has had no independent human review. It is not approved for construction, operation,
> procurement or safety decisions and comes with no warranty. Check the design maturity and review
> status in `process.yaml` before relying on any number.

250 kt/a of propylene oxide with 585 kt/a of tert-butanol from isobutane, oxygen and propylene,
concept stage. The plant has five sections:

1. Isobutane is oxidised with oxygen to tert-butyl hydroperoxide and tert-butanol; the heat raises
   steam for the plant.
2. The unreacted isobutane is distilled off at two pressures and returned.
3. The hydroperoxide epoxidises propylene with soluble molybdenum; the excess propylene is recycled.
4. Propylene oxide is distilled and purified.
5. tert-Butanol is freed from acetone and methanol and evaporated off the catalyst.

Per kg of propylene oxide, before allocation: 2.341 kg tert-butanol made; 1.994 kg isobutane,
0.876 kg oxygen, 0.765 kg propylene, 0.825 kWh bought steam and 0.167 kWh power used.

Where to find what:
- decisions, sources, hazards and assumptions: `DESIGN.md`;
- the balance: `process/flowsheet.yaml` (BFD and PFD are generated from it), with temperatures
  and duties from `scripts/balance.py`;
- the preliminary LCI, mass allocation between the two products: `lca/`.

Library issues ChemE-as-Code/process-library#1887 and #1520. The PO/SM route is in
`propylene-oxide-sm-1`, the hydrogen peroxide route in `propylene-oxide-1`.

Limits to read first:
- Treat bought steam as a **lower bound** given the simplified purification and ideal
  thermodynamics (D-012). The independent Aspen model for this route,
  [UNRAVEL node P1](../../benchmarks/comparisons/unravel/comparison.md), needs about three times
  our total steam per tonne of propylene oxide, including steam raised on site.
- Conversions are two patent examples; every separation is a specified recovery, and one step stands
  for the propylene oxide purification train (L-1, L-2).
- Thermodynamics are ideal (L-3). Neither Aspen Plus nor DWSIM was run.
- Hydroperoxide decomposition and the flammability of two vents are listed, not assessed (D-013).
- The tert-butanol holds 0.7 wt% hydroperoxide (D-008).
- The light oxygenates are burnt on site, and their CO2 is outside the dataset (L-5).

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
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML) |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml` | components, blocks and streams: the source of the block flow and process flow diagrams (BFD, PFD) in `process/*.xml` |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists, consistent with the P&IDs |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `piping/special-items.yaml` (optional) | tagged piping components: safety valves, silencers, rupture discs (skill `lists-sync`) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `layout/`, `electrical/`, `estimate/`, `lca/` | 3D layout, electrical, cost estimate and life cycle assessment; each folder's `README.md` says what goes there |
| `checks/checks.yaml` | engineering-step gates (checks that must pass before a stage is signed off); `checks/status.json` their result at the last sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `balance.py`: the temperatures, duties and powers the flowsheet cites (DESIGN.md D-011) |
| `NOTICE.md` | the CC BY 4.0 attribution of the Rotterdam dataset |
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
cheme fmt                       # canonical XML, stable ids
cheme render [--png] [--crop]   # build/<sheet>[_crop-X0-Y0-X1-Y1].svg (or .png)
cheme render --png --tiles auto # build/<sheet>_tile-A1.png ... to read the whole sheet
cheme show <id or tag>          # where an object and its drawing are in the file
cheme diff main [--list]        # build/diff.html, or one line per changed plant item
cheme check                     # engineering-step gates (--write only at sign-off)
cheme runs list                 # the record of each design session in runs/
cheme process build             # BFD and PFD from process/*.yaml
cheme run scripts/balance.py    # temperatures, duties and powers (D-011)
cheme assess lca --write        # the preliminary LCI in lca/
cheme process streams           # stream table with provenance, block balances
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
