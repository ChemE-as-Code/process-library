# n-Butanol and isobutanol (oxo butanols)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for n-butanol (100 kt/a) with isobutanol as co-product from propylene, issue
#878 (DESIGN.md D-001): low-pressure oxo synthesis over Rh/triphenylphosphine at 1.8 MPa and
368 K with the aldehyde carried out of the reactor as vapour (n/iso 10:1, ASSUMED), vapour-phase
hydrogenation of the butyraldehydes over Cu/ZnO at 0.9 MPa and 473 K, and three distillation
columns (light ends, isobutanol/n-butanol, n-butanol/heavies).

`cheme process propagate` solves the material balance (three design specifications, two tear
streams); DWSIM solves the columns and coolers (`process/simulation.yaml`); `scripts/balance.py`
gives the duties of the other steps. Needs the pinned core of DESIGN.md.

Headline numbers and their caveats:
- Per kg of n-butanol (99.3 wt%): 0.660 kg propylene, 0.464 kg synthesis gas, 0.041 kg make-up
  hydrogen; 0.098 kg isobutanol (99.5 wt%) and 0.0485 kg off-gas co-produced; 1.01 kWh MP steam,
  1.82 kWh to cooling water, 0.037 kWh electricity (before allocation).
- 94.5 mol% of the propylene fed ends in the two butanols. Propylene per kg butanols (0.602) is
  3.6 % below the range derived from the one open low-pressure oxo balance (US 7 935 850 B2),
  with the reason in `benchmarks/oxygenates.yaml`.
- Per-pass conversion (40 %), n/iso, purges, heavies and the hydrogenation conversion are ASSUMED;
  the oxo loop is sensitive (the CO partial pressure in the reactor feed is above the patent's
  preferred value). Aldehyde lights are burnt, not recycled; no water is modelled; the
  C-203 specification is tuned to DWSIM's solver (DESIGN.md L-1 to L-9).
- The LCI allocates by energy (LHV) between n-butanol, isobutanol and the off-gas (85.1 : 8.3 :
  6.6). The synthesis gas links to the shared estimate proxy (a lower bound); the rhodium lost is
  an open upper bound (< 1 ppb, secondary); the ligand make-up is an unsourced cut-off.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model of the columns and coolers, and its last run |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers of the steps DWSIM does not run (D-007) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer. Every check, drawing and generated file is made by the `cheme` command.
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`, unless `process.yaml` states otherwise); its skills and scripts
  are under AGPL-3.0-or-later (`LICENSE`), like the ChemE-as-Code tools. It is public
  (`publication` in `process.yaml`: public, CC-BY-4.0).
- **The skills in `.claude/skills/` are not in git.** They come with cheme-as-code: run
  `cheme skills update` once in this folder after cloning.

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process propagate --fill  # the feeds, the loops and the recycles
cheme process simulate --fill   # the columns and coolers in DWSIM (Docker)
cheme run scripts/balance.py    # duties and powers of the other steps
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
