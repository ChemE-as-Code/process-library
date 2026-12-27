# Niacin (3-picoline ammoxidation and nitrile hydrolysis)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had no
> independent human review. It is not approved for construction, operation, procurement or safety
> decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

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

## The plant

A continuous plant for 500 kg/h of nicotinamide and 492 kg/h of nicotinic acid, the two vitamin B3
grades: 7.94 kt/a of the two together at 8000 h/a (ASSUMED). Purchased 3-picoline, ammonia make-up
and air react over an MoO3-promoted vanadium-titanium-zirconium oxide catalyst at 613 K to
3-cyanopyridine; the nitrile is washed out of the reactor gas with water as a 29.6 wt% solution and
86 % of the gas returns to the reactor, the rest going to a thermal oxidiser. The solution is split
half and half by mass: one half is diluted to 15 wt% and hydrated over immobilised *Rhodococcus
rhodochrous* J1 cells at 297 K, then treated, ultrafiltered, evaporated and spray dried to
nicotinamide; the other is hydrolysed with equimolar caustic soda at 453 K and 2.0 MPa, stripped of
its ammonia (which returns to the reactor feed), acidified with sulfuric acid at 383 K and
crystallised to nicotinic acid. Ammonia comes from `ammonia-1`, caustic soda from `chlor-alkali-1`
and sulfuric acid from `sulfuric-acid-1`. Needs cheme-as-code 1.17. `DESIGN.md` lists the sources,
the decisions and the limits.

Headline numbers and their caveats, all from `process/flowsheet.yaml` (checked against it by
`tests/test_niacin_1.py`):

- The reactor follows one patent example (US 5,719,045 Example 2b: 90.4 mol% 3-cyanopyridine at
  613 K with ammonia 1.48 mol per mol of 3-picoline), not kinetics; the oxygen of 3.08 mol per mol,
  the 98 % per-pass conversion and the by-product load come from the stream table of
  US 8,357,334 B2 (D-004). **That oxygen is not Example 2b's own**: its feed gas carries
  1.9 mol O2 per mol of 3-picoline, and running Example 2b's slate at the other patent's oxygen is
  an ASSUMED combined operating basis (D-004). The split of the remaining 9.6 mol% between cyanide
  and combustion is ASSUMED too.
- Per kg of the two products together: **0.863 kg 3-picoline**, 0.095 kg ammonia make-up, 2.67 kg
  process air, 0.170 kg NaOH and 0.209 kg H2SO4 (bought as 0.341 kg of 50 wt% caustic and 0.212 kg
  of 98.5 wt% acid and diluted on site, D-010), 3.90 kg water in all and 0.020 kg natural gas.
  The overall molar yield of the two vitamins on fresh 3-picoline is **88.0 %**.
- Out per kg of the two products: 4.70 kg wastewater in two streams (one of them carrying 0.30 kg
  of sodium sulfate), and **0.255 kg fossil CO2**.
- NO 4.3 g/kg, HCN 0.21 g/kg and ammonia 0.11 g/kg leave the stack. **Every one of those three is
  an estimate** from ASSUMED destruction efficiencies, not a measurement, and no abatement is
  designed (D-008).
- **No duty, no property package and no equipment size is calculated** (D-009): the inventory
  carries materials only and has no steam, power or cooling in it. The evaporator of the amide
  train and the stripping steam of the recovery column are expected to dominate the plant's energy
  and are in no number here.
- Two products, mass allocation (D-011): 0.255 kg CO2-eq per kg of nicotinamide is a **partial
  screening** figure covering the plant's own CO2 and methane only. Seventeen exchanges carry no
  burden at all: eleven real ones, the 3-picoline among them, and six dissolved components that are
  zero in the flue gas. The 3-picoline has no library producer and is left as a declared gap, never
  a guessed mapping.
- Hazards: hydrogen cyanide forms in the reactor and is in the recycle and purge gas; 3-picoline
  and the nitrile are toxic, and 3-cyanopyridine is toxic to aquatic life. No HAZOP yet.
- The nitric-acid oxidation of 2-methyl-5-ethylpyridine is not covered (D-001); nor is the
  pyridine-base plant that makes the 3-picoline (issue #1225).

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
| `lca/lca.yaml`, `lca/mappings.yaml` | the goal and scope of the preliminary gate-to-gate material inventory and the exchange links to the library's producers; the rest of `lca/` is written by `cheme assess lca --write` and is not edited by hand |
| `layout/`, `electrical/`, `estimate/` | 3D layout, electrical and cost estimate: empty at the concept stage; each folder's `README.md` says what goes there |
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
