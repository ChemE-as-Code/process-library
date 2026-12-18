# Dimethyl ether

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for dimethyl ether (DME) from methanol (issue #951): grade AA methanol from
the library's methanol-1 and the recycled methanol are pumped to about 10 bar(a), vaporised with
MP steam, superheated to 220 C against the reactor effluent and dehydrated over gamma-alumina in
an adiabatic fixed bed (2 CH3OH = CH3OCH3 + H2O, 80 % per pass, the licensor's 75 to 80 %). The
effluent is partly condensed and fed to a DME column at about 9 bar(a), which takes aerosol-grade
DME overhead against cooling water; a methanol column near atmospheric pressure recycles the
methanol and sends the reaction water to treatment. 50 kt/a, the permitted capacity of the
Rotterdam-Europoort plant. The whole flowsheet is solved by DWSIM 9.0.5 (NRTL) through
`cheme process simulate`.

Headline numbers and their caveats:
- 6250 kg/h of DME, 10 ppm(wt) methanol; per kg: 1.392 kg methanol (stoichiometric floor 1.391),
  0.392 kg process water with about 450 ppm(wt) methanol.
- Per kg: 0.870 kWh MP steam, 0.251 kWh LP steam (4.0 GJ/t together), 1.153 kWh to cooling
  water, 0.0009 kWh electricity (the feed pump only). The methanol column's reflux of 1.5 is
  ASSUMED; the patent's 2.0 would add about 0.06 kWh/kg of LP steam (D-006).
- Heat recovery is one feed / effluent exchanger. The Rotterdam plant's permit implies about
  1.4 to 2 GJ/t of steam, the TU Delft Rotterdam model (Tan et al. 2024, node M4) 12 GJ/t; the
  integration a real plant has is the main open item (DESIGN.md D-010).
- The reactor is a conversion step at an ASSUMED 80 %, checked below the gas-phase equilibrium
  (84 to 85 % at the outlet, `scripts/equilibrium.py`); no side reactions, so no light-ends vent.
- Both columns are shortcut models (DWSIM's rigorous column did not converge for the DME column);
  the methanol column's compositions were closed by hand to sum 1, and the DME column's bottoms
  come out about 27 K below their bubble point, which understates the MP and overstates the LP
  steam by about 110 to 190 kW (total unchanged; D-006). The plant-level energy balance closes
  only to about 3 % of the utility duties (NRTL enthalpy reference, D-008).
- The LCI is gate-to-gate; the methanol links methanol-1's dataset in the Atlas build; the
  catalyst, fugitive and flare emissions are gaps (D-011).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams and the reaction: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model (NRTL, shortcut columns, two tears) and its run record |
| `process/narrative.md` | what each section does |
| `equipment/equipment-list.yaml` | equipment list |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `scripts/equilibrium.py` | the reactor's equilibrium and adiabatic-outlet check (writes nothing) |
| `NOTICE.md` | attribution of the TU Delft Port of Rotterdam dataset (CC BY 4.0) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with the source register, change log, stage definitions |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here.
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`, unless `process.yaml` states otherwise); its skills and scripts
  are under AGPL-3.0-or-later (`LICENSE`), like the ChemE-as-Code tools. It is public
  (`publication` in `process.yaml`: public, CC-BY-4.0). The Rotterdam dataset values are used
  under CC BY 4.0 with attribution (`NOTICE.md`).
- **The skills in `.claude/skills/` are not in git.** They come with cheme-as-code: run
  `cheme skills update` once in this folder after cloning, so that Claude Code finds them here.

## Working here

```sh
cheme validate                    # after every change
cheme check                       # engineering-step gates (--write only at sign-off)
cheme process simulate --fill     # the DWSIM balance (needs the DWSIM container)
cheme process build               # BFD and PFD from process/*.yaml
cheme process streams             # stream table with provenance, block balances
cheme run scripts/equilibrium.py  # the reactor's equilibrium check
cheme assess lca --write          # the preliminary LCI
```
