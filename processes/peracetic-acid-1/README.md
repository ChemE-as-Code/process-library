# Peracetic acid (15 % equilibrium grade from acetic acid and hydrogen peroxide)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Concept design (#1448) of a continuous 5 kt/a plant for the 15 % equilibrium grade of peracetic acid
(14.4 wt% as dispatched): acetic acid, 50 wt% hydrogen peroxide, stabilised water and about 1 wt% sulfuric acid
are mixed in line and aged at 20 C in four chilled tanks to 97 % of the equilibrium, then filtered and
held for a day in a chilled product tank, which they leave at 99.1 % (recipe of US 9,573,893 B2, Example 8). Route choice in `DESIGN.md` D-001, every assumption listed near
its end; the balance is `process/flowsheet.yaml` with `scripts/balance.py`; the LCA is in `lca/`.
No P&IDs at this stage.

**Hazards.** The product is an organic peroxide, oxidising and corrosive; suppliers class their 15 % grades
as type F, UN 3109.

- *Self-accelerating decomposition:* **the thermal stability of this formulation is not established.**
  Published decomposition temperatures (50 C in US 9,573,893 B2, Example 6; 55 C or more from National
  Peroxide) belong to other formulations or packages. No safe temperature, margin or vessel size is
  derived from them; this formulation needs its own test (`DESIGN.md` I-03).
- *Storage temperature:* ageing and storage are held at 20 C, an operating choice, not a limit shown to
  be safe. One supplier asks for a shaded, ventilated store away from heat (Lab Alley specification sheet).
- *Contamination:* metals, metal salts, alkali, reducing agents and organic matter start the
  decomposition, which releases heat and oxygen (National Peroxide safety data sheet).
- *Venting:* every vessel is vented, and product is never shut in between closed valves.
  The emergency vents are **not sized** here.
- *Distillation* of peracetic acid can explode (NOAA CAMEO Chemicals) and is not part of this design.

Details, figures and sources: `DESIGN.md` D-009.

**Grade.** 14.36 wt% is dispatched against an ASSUMED design target of at least 14.3 wt%, set for this
concept and slightly stricter than the US certified limit (40 CFR 158.350) for a declared 15.0 wt%. No supplier's guaranteed limit was found; the ranges they
publish are typical or unlabelled values. The ageing tanks alone (14.07 wt%) miss the target; the day in
the product tank brings the solution above it (`DESIGN.md` D-002, D-005).

**Check on the grade.** The equilibrium content, 14.5 wt%, is an analysed value. A published equilibrium constant
gives 12.8 wt% for the same recipe, 12 % less; the gap is open (`DESIGN.md` D-004).

<p align="center">
  <a href="https://cheme-as-code.org"><img src="https://img.shields.io/badge/built_with-ChemE--as--Code-0b7285" alt="Built with ChemE-as-Code"></a>
  <a href="https://atlas.cheme-as-code.org"><img src="https://img.shields.io/badge/Process_Atlas-atlas.cheme--as--code.org-2b8a3e" alt="Process Atlas"></a>
  <a href="https://docs.cheme-as-code.org"><img src="https://img.shields.io/badge/docs-cheme--as--code-1c7ed6" alt="Documentation"></a>
  <img src="https://img.shields.io/badge/status-research_preview-orange" alt="Status: research preview">
  <a href="../../actions/workflows/validate.yml"><img src="../../actions/workflows/validate.yml/badge.svg" alt="validate"></a>
</p>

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
| `scripts/` | scripts that generate sheets (see `generator:` in `plant.yaml`) |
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
cheme process streams           # stream table with provenance, block balances
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
