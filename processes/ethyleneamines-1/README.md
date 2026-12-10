# Ethyleneamines (MEA reductive amination)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for ethylenediamine (EDA), piperazine (PIP), diethylenetriamine (DETA),
aminoethylethanolamine (AEEA) and a TETA-rich heavy-amine cut by reductive amination of
monoethanolamine (MEA), after Union Carbide's US 5 750 790 A (Example 41). MEA, ammonia (10 mol
per mol MEA) and hydrogen (4 mol%) pass an adiabatic fixed bed of a nickel-rhenium catalyst at
443 K and 12.6 MPa(a); 44 % of the MEA is converted per pass to amines of 70.9 wt% EDA, 10.5
DETA, 9.6 AEEA, 5.7 PIP and heavier amines. The metal borrows hydrogen from the alcohol and
returns it, so the hydrogen is not consumed. A high-pressure separator returns the hydrogen; an
ammonia column at 2000 kPa(a) returns 41 t/h of liquid ammonia, its hydrogen vent recompressed; a
flash stripper and a vapour compressor take the last ammonia. The reaction water is distilled off
at 850 kPa(a), above the pressure at which the EDA-water azeotrope vanishes (US 9 828 329 B2);
EDA, piperazine, the MEA recycle, DETA and AEEA are distilled off in turn, leaving the heavy cut.
The ethylene dichloride route was not taken as the base case: the open sources read do not give
its ammonia ratio, conversion and brine balance (DESIGN.md D-001).

`cheme process propagate` solves the whole material balance: two design specifications set the
fresh ammonia (10 mol/mol) and the make-up hydrogen (4 mol%), with five tear streams, the
conversion step R-101 by its selectivities and ten component separators. `scripts/balance.py`
gives the temperatures core does not derive and every duty on a Peng-Robinson basis (thermo
0.6.1) with the formation enthalpies; the energy balance closes within 54 kW of 30 MW of steam.
Needs cheme-as-code 1.14.

Headline numbers and their caveats:
- Capacity about 50 kt/a of amines (6.26 t/h from 6.76 t/h of fresh MEA), ASSUMED.
- Products: EDA 99.75 wt% (4.43 t/h), PIP 98.9 wt% molten (0.36), DETA 98.4 wt% (0.66), AEEA
  91.6 wt% with 6 wt% AEP (0.64, a technical grade), heavy amines (0.17) 87.5 wt% modelled as
  TETA, of which about 41 wt% is TETA proper and the rest the patent's unidentified heavier amines.
- Per kg of amines: 1.080 kg MEA, 0.221 kg ammonia, 0.5 g hydrogen; 3.79 kWh HP and 1.02 kWh MP
  steam, 5.04 kWh to cooling water, 0.170 kWh electricity; 0.30 kg reaction water to treatment.
  The ammonia column takes 70 % of the steam (the 10:1 ratio, D-009).
- R-101 rises 7.7 K; the reactor-hazard screen's worst case is 44 K (MTSR 487 K, below an ASSUMED
  MTT of 498 K), no TD24 (D-010).
- The five amines are co-products, allocated by mass (70.8/5.8/10.5/10.2/2.7 %); no open prices
  for the price-ratio test (D-011). MEA is linked to ethanolamines-1, ammonia to ammonia-1,
  hydrogen to hydrogen-1; the purge's flaring is a gap.
- The separators' splits, the purge, the column pressures and refluxes, the catalyst's life and
  the property basis are ASSUMED or open (DESIGN.md ASSUMED list and open inputs I-01 to I-07).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml`, `process/simulation.yaml` | components (with ideal-gas data), seven reactions, blocks, steps, streams, design specifications, tears, energy modes: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, sources and assumptions, change log, stage definitions |
| `scripts/balance.py` | the temperatures and duties core does not calculate, the flashes' checks and the split's arithmetic (D-004 to D-009) |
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
cheme process propagate --fill  # the feeds and the loops
cheme run scripts/balance.py    # temperatures, duties and powers (needs core's props extra)
cheme process reactor-hazards   # R-101's thermal screen
cheme assess lca --write        # the preliminary LCI
```
