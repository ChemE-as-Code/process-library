# Ethylene and acetic acid by oxidative dehydrogenation of ethane (ODH)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A plant that oxidises ethane to ethylene and acetic acid (oxidative dehydrogenation, ODH), 400 kt/a
of ethylene: ethane, oxygen from asu-1 and steam react over a MoVNbTe mixed oxide in tubes cooled by
molten salt at 314 C. The reactor is a conversion step with the conversion (52.3 %), the selectivities
(82.3 % ethylene, 12.2 % acetic acid, 3.6 % CO, 1.9 % CO2) and the measured residual oxygen of one
pilot run that two open patents describe (US 12 829 514 B2, US 12 454 500 B2). Water and acetic acid condense from the effluent; the acid is extracted
with ethyl acetate and distilled. The gas is compressed, freed of acetylene and residual oxygen over a
catalyst, washed free of CO2, dried and separated in a demethaniser and a C2 splitter; the ethane is
recycled with a 0.5 % purge. The tail gas fires a boiler, and the steam the plant does not use is
exported. Four recycles and six design specifications are solved together by `cheme process
propagate`; the duties come from `scripts/balance.py`, cross-checked with DWSIM where one DWSIM model
can represent the units.

Headline numbers and their caveats:
- 50.0 t/h of ethylene (99.97 mol%, 0.3 ppm acetylene, 1.0 ppm CO2) and 16.0 t/h of acetic acid
  (99.8 wt%) from 66.5 t/h of ethane and 53.7 t/h of oxygen: 1.329 kg of ethane, 1.074 kg of oxygen
  and 0.319 kg of acid per kg of ethylene, unallocated. The yields are one pilot run's; its
  oxygen feed is reconciled with the measured residual oxygen, 1.7 % below the printed ratio (D-004). Separations are ASSUMED recoveries.
- CO2, unallocated: 0.108 kg per kg of ethylene from the process (amine unit) and 0.173 kg fired
  (tail gas boiler), kept apart (D-011). With the exergy allocation ethylene carries 86.8 % of the
  burdens, the acid 8.8 % and the exported steam 4.5 % (D-013).
- 28.2 MW of electricity (564 kWh per t of ethylene) for the product gas and refrigeration
  compressors, a shortcut estimate; pumps and the salt circulation are not counted (D-010).
- **Flammability: the mixed reactor feed is about 5 to 6 points outside the flammable range at ambient
  conditions and probably inside it at the reactor inlet's temperature and pressure. Behind the reactor the oxygen is
  low in normal operation (0.36 to 0.69 mol%, 9 ppm in the demethaniser overhead), but no limits were
  read for these hot, compressed mixtures, and a failed oxygen removal would leave 12.5 % in the
  CO-rich overhead (D-014).
  This is an open engineering hold (H-1) for the whole oxygen path, not a solved problem.**
- The preliminary LCI links the oxygen to asu-1; the catalyst stays a gap (D-013). The boiler feed water of
  the exported steam, 131 t/h if no condensate returns, is excluded (D-011).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml` | the DWSIM cross-check (`cheme process simulate --check`), with the excluded units and the reasons (D-012) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists at concept: the PFD's items and lines with a first-pass DN, and the control, analysis and proposed trip functions (D-016) |
| `control/cause-effect.yaml` | interlocks and trips (cause and effect) |
| `safety/` | HAZOP studies (`safety/hazop/<id>/study.yaml`) and the risk matrix they rate against; `safety/README.md` says how |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates; `checks/status.json` their result at the last stage sign-off |
| `reviews/` | review records |
| `runs/` | one record per design session, written by `cheme runs record` (`runs/README.md`); never edited |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `balance.py`: every duty but the reactor's and the boiler's, the temperatures that follow from a balance, and the plant's checks (D-010); `extraction.py`: the acid extraction with UNIFAC-LLE (D-006); `line_sizes.py`: the line list's DN (D-016) |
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
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # feeds, recycles, reactors, separators and the conversion duties
cheme run scripts/balance.py    # temperatures, duties and checks (then propagate again)
cheme run scripts/extraction.py # the acid extraction
cheme run scripts/line_sizes.py # the line list's DN against the flowsheet
cheme process simulate --check  # the DWSIM cross-check (needs the cheme-dwsim image)
cheme process reactors          # the conversion steps: extents, heats of reaction, duties
cheme assess lca --write        # the preliminary LCI
```
