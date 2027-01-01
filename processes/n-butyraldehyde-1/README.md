# n-Butyraldehyde

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous oxo plant for n-butanal (n-butyraldehyde) with isobutanal as co-product, after
Ruhrchemie's US 4 684 750 A and US 4 523 036 A: the oxo section of `processes/2-ethylhexanol-1`
with its design basis unchanged, taken as a plant of its own so the library has an n-butanal
dataset (issue #1735, DESIGN.md D-001). Propylene, carbon monoxide and hydrogen react at 5 MPa
and 393 K over rhodium with the water-soluble ligand TPPTS in an aqueous catalyst phase,
CH2=CHCH3 + CO + H2 -> CH3CH2CH2CHO (94 : 5 n- to isobutanal by mass). The crude is decanted
from the catalyst phase, its dissolved propylene stripped back by the fresh synthesis gas, and a
column of 94 theoretical stages (the patent has 100), heated by the reactor's heat and a top-up of
MP steam, takes off the isobutanal at 99.9 wt%; its bottoms are the product, n-butanal at 98.7 wt%.

`cheme process propagate` solves the material balance (three design specifications set the
propylene, synthesis gas and water feeds, with two tear streams); DWSIM solves the let-down of
the column's feed, the n/iso column and the product coolers (`process/simulation.yaml`); the column's
duties are its Aspen RADFRAC design's (D-014); `scripts/balance.py` gives the oxo section's duties and
the reboiler's steam. Needs cheme-as-code 1.17.0.

Headline numbers and their caveats:
- Per kg of n-butanal product (98.7 wt%): 0.622 kg propylene, 0.462 kg synthesis gas (H2/CO
  about 1:1), 0.011 kg make-up water; 0.051 kg isobutanal co-produced, 0.032 kg off-gas to the
  fuel gas, 0.011 kg decanted water; 0.148 kWh of MP steam, 0.695 kWh to cooling water, 0.0050 kWh of
  electricity (before allocation).
- 99.3 % of the propylene fed goes to aldehydes, n/iso 18.8 : 1 by mole. The per-pass
  conversion (90 %), the gas composition and the purges are ASSUMED, as in 2-ethylhexanol-1
  (D-004); the crude's n/iso/heavies split and the column's purities are the patent's. The
  propylene and vent per kg lie below the one open LP oxo plant balance found (US 7 935 850 B2):
  an open review item of the per-pass conversion and the propylene recovery, shared with
  2-ethylhexanol-1 (D-009, #1764).
- The n/iso column is a rigorous Aspen RADFRAC design: 94 stages, reflux 110, its feed let down
  from the stripper as a two-phase stream, a 9.9 MW reboiler (7.7 MW from the reactor, 2.2 MW on
  MP steam) and a 10.0 MW condenser (D-012, D-014). DWSIM's shortcut column at that reflux is
  within 2.4 % of both duties; the plant's Aspen cross-check has not been run again on the new
  feed state (OPEN, D-014). The patent's column pressure is inconsistent with its temperatures; the
  temperatures are kept (D-005). The product grade is the integrated feed grade; a merchant
  grade of 99.5 wt% with a rerun column is a named variant, not modelled (D-005).
- DWSIM runs NRTL, recorded as an accepted substitution for the recommended UNIFAC, which the
  DWSIM route does not run (D-008).
- The LCI allocates by energy (LHV) between n-butanal, isobutanal and the off-gas exported to
  the site's fuel gas (93.22 : 4.75 : 2.03). The synthesis gas has no library producer and links
  to a stoichiometric estimate from natural gas and CO2 with the reforming heat as fired natural
  gas (a lower bound, ADR 0039); the rhodium lost is counted at an open upper bound (< 1 ppb, a secondary source),
  the TPPTS make-up is an unsourced cut-off (D-009).
- trimethylolpropane-1 links its n-butyraldehyde feed to this dataset's `product:NBAL`, counting
  the n-butanal content (D-009).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model of C-102 and the coolers, and its last run |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the oxo section's duties and powers, which core does not calculate (D-007) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here.
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`, unless `process.yaml` states otherwise); its skills and scripts
  are under AGPL-3.0-or-later (`LICENSE`), like the ChemE-as-Code tools. It is public
  (`publication` in `process.yaml`: public, CC-BY-4.0).
- **The skills in `.claude/skills/` are not in git.** They come with cheme-as-code: run
  `cheme skills update` once in this folder after cloning, so that Claude Code finds them here.

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process propagate --fill  # the feeds, the loops and the recycles
cheme process simulate --fill   # the let-down, the n/iso column and the coolers in DWSIM (Docker)
cheme run scripts/balance.py    # the oxo section's duties and powers (copy them into the flowsheet)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
