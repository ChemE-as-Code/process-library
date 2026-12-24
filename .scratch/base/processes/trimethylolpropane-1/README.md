# Trimethylolpropane

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous trimethylolpropane (TMP) plant after Celanese's US 3 183 274 A. n-Butyraldehyde
reacts in water with an eightfold molar excess of formaldehyde and 1.1 mol of caustic soda in an
adiabatic reactor from 301 to 333 K: two formaldehyde add to the aldehyde (aldol), a third
reduces the dimethylolbutanal to TMP (crossed Cannizzaro), CH3CH2CH2CHO + 3 CH2O + NaOH ->
CH3CH2C(CH2OH)3 + HCOONa, 90 % of theory. The excess formaldehyde is stripped at 300 kPa(a) and
returned as 20 wt% formalin through a methanol column; the stripper's overhead heats the
evaporator, the raffinate stripper and the formate crystalliser. TMP is extracted with ethyl
acetate and distilled at 0.4 kPa(a); sodium formate is crystallised from the raffinate.

`cheme process propagate` solves the whole material balance: seven design specifications
(`specs:`, core ADR 0070) set the feeds from the patent's ratios, together with three tear
streams (ADR 0060), three conversion steps (four reactions) and nine component separators (`recovery:`). Needs
cheme-as-code 1.14.0. DESIGN.md lists the sources, every decision, the core features used and
the limits hit.

Headline numbers and their caveats:
- Per kg of TMP: 0.610 kg n-butyraldehyde, 1.609 kg formalin 50 wt%, 0.745 kg caustic soda
  50 wt%, 0.022 kg formic acid 85 wt%; 0.604 kg sodium formate co-produced, 0.117 kg heavy
  residue (di-TMP and formals), 0.046 kg methanol cut, 2.03 kg aqueous effluent; 5.87 kWh of
  steam (MP, LP, HP), 6.25 kWh to cooling water, 0.028 kWh of electricity.
- The reactor's feed ratios, temperatures and yield, the formalin's 20 wt%, the concentrate's
  44.5 wt% water and 20 wt% formate and the extraction's ratios are the patent's; the by-product
  split, the separators' splits and the reflux ratios are ASSUMED (DESIGN.md).
- The reactor's heat comes from the patent's adiabatic temperature rise; every duty comes from
  `scripts/balance.py` on constant heat capacities (no property package of core covers these
  solutions, L-2). The steam is dominated by the formaldehyde excess and the solvent ratio
  (D-008).
- The LCI allocates by mass between TMP and sodium formate (62.3 : 37.7) without sourced prices;
  the n-butyraldehyde is linked to n-butyraldehyde-1 at its n-butanal content (since
  2026-12-12); ethyl acetate has no library producer (a gap, D-011).
- The hydrogenation route (trialkylamine aldol, hydrogenation, no formate) is the recorded
  variant, not modelled (D-001).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components, blocks, steps, streams, design specifications, tears, reactions and the reactors' energy mode: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | sources, decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the adiabatic outlet temperatures (D-008) |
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
cheme run scripts/balance.py    # the duties, powers and adiabatic temperatures (copy them into the flowsheet)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process reactor-hazards   # the reactors' thermal screen
cheme assess lca --write        # the preliminary LCI
```
