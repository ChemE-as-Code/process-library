# Acetone by dehydrogenation of isopropanol (hydrogen co-product)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous 50 kt/a plant for acetone from isopropanol (issue
ChemE-as-Code/process-library#1908): (CH3)2CHOH -> (CH3)2CO + H2, endothermic (+56.7 kJ/mol
from ATcT formation enthalpies), in the vapour phase over a copper- or zinc-based catalyst in
tubes heated by a natural-gas fired heater (the library's choice), 598 to 623 K and 260 to
235 kPa(a). The effluent is
chilled and flashed; a water absorber washes the acetone out of the hydrogen, which leaves as a
co-product (98.5 mol%). Two columns take acetone overhead and then the isopropanol/water azeotrope
back to the reactor; their bottoms water returns to the absorber with a 5 % purge. The cumene
route is the library's `acetone-1`; this one is its second supplier in `markets/acetone.yaml`.

Headline numbers and their caveats:
- 50 kt/a of 99.6 wt% acetone (6250 kg/h, 8000 h ASSUMED), the size and grade of node P8 of the
  open Port of Rotterdam dataset (Tan et al. 2024, CC BY 4.0, `NOTICE.md`), with 262 kg/h of
  hydrogen co-product gas.
- 90 % of the isopropanol converted per pass (equilibrium allows 96 %), 99.4 % of it to acetone
  (US 4,472,593 measured it at 70 wt% conversion; ASSUMED to hold at 90 %, D-004), the rest
  lumped as propylene and water.
- Per kg of acetone: 1.0375 kg isopropanol (from `isopropanol-1`), 1.261 kWh LP steam,
  0.0277 kg natural gas (stack at 603 K, D-007), 0.0007 kWh electricity, 1.172 kWh to cooling water and 0.076 kWh to
  chilled water.
- The reactor duty (1.89 MW) is calculated from formation enthalpies and checked by core; the
  column reboilers (6.1 MW, about 60 % of the heat input) rest on ASSUMED splits and a reflux of
  1.3 times the minimum: there is no rigorous column model (DESIGN.md D-008, L-1).
- The LCI allocates between acetone and hydrogen by energy content (about 86.7 % / 13.3 %;
  D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, the design specification and tears, and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | what each block does |
| `equipment/equipment-list.yaml` | equipment list |
| `lca/` | the preliminary cradle-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions and sources, change log, stage definitions |
| `NOTICE.md` | licence and attribution of the Rotterdam dataset values |
| `scripts/balance.py` | the duties, temperatures, fuel and pump powers core does not calculate |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools,
  which come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later (`LICENSE`).
  It is public (`publication` in `process.yaml`: public, CC-BY-4.0).

## Working here

```sh
cheme validate                  # after every change
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme run scripts/balance.py    # duties, temperatures, fuel and pump powers (apply, then propagate)
cheme process propagate --fill  # the feeds, the recycles, the splits and the air
cheme assess lca --write        # the preliminary LCI
```
