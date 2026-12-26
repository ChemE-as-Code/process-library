# Cellulosic ethanol (corn stover)

<p align="center">
  <a href="https://cheme-as-code.org"><img src="https://img.shields.io/badge/built_with-ChemE--as--Code-0b7285" alt="Built with ChemE-as-Code"></a>
  <a href="https://atlas.cheme-as-code.org"><img src="https://img.shields.io/badge/Process_Atlas-atlas.cheme--as--code.org-2b8a3e" alt="Process Atlas"></a>
  <a href="https://docs.cheme-as-code.org"><img src="https://img.shields.io/badge/docs-cheme--as--code-1c7ed6" alt="Documentation"></a>
  <img src="https://img.shields.io/badge/status-research_preview-orange" alt="Status: research preview">
  <a href="../../actions/workflows/validate.yml"><img src="../../actions/workflows/validate.yml/badge.svg" alt="validate"></a>
</p>

> **AI-generated research output, not engineering advice.** This design was produced by AI
> coding agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: P&IDs in DEXPI 2.0.1 (the open P&ID exchange
standard) in `pid/`, engineering lists as YAML, decisions and progress as Markdown. Edited by
people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core).

Fuel ethanol from **corn stover** - the library's lignocellulosic (second-generation) ethanol
entry, beside the corn dry mill `bioethanol-1` - on the basis of the open NREL design report
NREL/TP-5100-47764 (Humbird et al. 2011). 2205 dry US ton a day of baled stover (104 167 kg/h at
20 wt% moisture) is milled and pretreated with dilute sulfuric acid at 158 C and 5.5 atm, which
takes 90 % of the xylan to xylose; the slurry is flashed and the whole of it conditioned with
ammonia to pH 5. Cellulase **made on site** from purchased glucose syrup hydrolyses 91 % of the
glucan in 3.5 days at 48 C, and recombinant *Zymomonas mobilis* ferments the C6 **and** the C5
sugars together for 36 h at 32 C. A beer column takes the ethanol out as a 40 wt% vapour side
draw, a rectifier to 92.4 wt% and vapour-phase molecular sieves to 99.52 wt%: 21 999 kg/h,
185 kt/a in 8410 h. The stillage is pressure-filtered; the lignin cake and the biogas of the
wastewater digesters fire a boiler and an extracting condensing turbine that cover all of the
plant's steam and power and export a surplus.

Core propagates the whole flowsheet from the stover, the acid, the ammonia, the glucose syrup
and the air: conversion reactors (`reactor: conversion`) with the source's conversions written
element-balanced over 24 lumped components, component separators with specified recoveries
(`recovery:`), three recycles converged at tears (`tears:`) and one design specification
(`specs:`) on the process water. Needs cheme-as-code 1.17.

Headline numbers and their caveats:
- Yield: 21 893 kg/h of pure ethanol, **262.7 kg per dry tonne of stover**, 79.8 gal per dry US
  ton at 68 F against the source's 79.0 (+1.0 %, D-005 and D-016: the cell-mass reactions must
  co-produce ethanol to balance the elements).
- Per kg of ethanol, before allocation: 4.73 kg of stover as received, 0.090 kg of sulfuric
  acid, 0.057 kg of ammonia, 0.129 kg of glucose syrup, 4.45 kg of **biogenic** CO2 and 4.87 kWh
  to cooling water. No fossil fuel, no bought steam and no bought power: the plant makes
  **33.0 MW**, uses 28.5 MW and exports **4.4 MW** (0.20 kWh/kg).
- **The steam cycle is calculated, not quoted (D-012).** `scripts/boiler_balance.py` is a
  balance script (library ADR 0027): it takes the fuel this flowsheet sends to the combustor,
  closes a flue-gas balance over the boiler (161.9 MW into the steam, 78.4 % of the higher
  heating value), raises 228 t/h of steam, extracts the 28.0 t/h injected into pretreatment and
  the 80 t/h the reboilers take plus the deaerator's, and leaves the turbogenerator 33.0 MW. It
  supplies the flowsheet's Q21, Q20 and Q9 and **fails if the fuel stops covering the process
  steam or the plant's own power**.
- **Less power than the source (L-7, I-1).** SRC-1 generates 41.3 MW and exports 12.8 MW. The
  fuel here is smaller - this model's wastewater plant makes no sludge to burn - and the
  turbine's isentropic efficiency is ASSUMED at 0.80 per stage (0.85 would add about 2 MW). The
  export is the model's own result, and the LCA allocates the 3 % electricity share on it.
- The separations are specified recoveries chosen for the source's own stream values (40 wt%
  side draw, 92.5 wt% rectifier overhead, 35 wt% cake moisture, 50 wt% brine), not rigorous
  VLE or adsorption: core has no property package for a biomass slurry or for ethanol-water
  (D-007, D-013, L-1).
- The water loop closes on itself: the wastewater plant returns 359 t/h of treated water, the
  process needs 357 t/h, and the surplus of 1.3 t/h goes to the cooling tower. That is **not** a claim of
  zero water consumption - the cooling tower and its evaporation are outside the balance, so the
  source's 5.4 gal of water per gal of ethanol is not reproduced (D-014, L-6).
- Not modelled, and declared: flue-gas desulfurisation with its lime and gypsum and all SO2,
  NOx and CO (L-5, I-2); the corn steep liquor and diammonium phosphate of the fermentation
  (L-3, recorded as LCA gaps with the
  source's amounts); the sludge the source's digesters make and burn (L-4).
- The preliminary LCI allocates by energy between the ethanol (97 %) and the exported
  electricity (3 %); all the CO2 is biogenic; the stover, the fermentation
  nutrients, the brine and the cooling-water heat are recorded gaps (D-015, `lca/README.md`).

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
