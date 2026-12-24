# N-Methyldiethanolamine (MDEA)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous plant for N-methyldiethanolamine, the amine used to wash hydrogen sulfide and carbon
dioxide out of natural gas, from methylamine and ethylene oxide. Ethylene oxide adds to
methylamine to give N-methylethanolamine (MMEA), adds again to give MDEA, and slowly a third
time to give a heavy by-product. No water and no catalyst are used.

The reaction follows Example 8 of RU 2 380 354 C1. A cooled stirred reactor (358 K, 1013 kPa(a))
converts 83 % of the ethylene oxide with an excess of methylamine; the rest reacts in a desorber at
413 K, where most of the excess methylamine boils off. The methylamine and all the MMEA go back to
the reactor. Vacuum distillation gives the MDEA and a heavy residue.

Headline numbers and their caveats:
- 1261 kg/h of MDEA at 99.7 wt%, 10 kt/a, from 1000 kg/h of ethylene oxide (ASSUMED capacity).
- Per kg of product: 0.793 kg ethylene oxide (stoichiometric 0.739), 0.275 kg methylamine
  (0.261), 0.72 kWh steam, 0.026 kWh electricity, 1.28 kWh to cooling water, 0.06 kWh to chilled
  water, 0.067 kg residue to incineration.
- The yield on ethylene oxide is 93.0 %. An independent patent, RU 1 783 771 C, reports 86 to 95.6 %
  for comparable runs.
- The reaction model is fitted to one patent run. The mass balance depends on the ratios it
  gives; the reactor volume (0.588 m3) depends on its absolute rate, which a laboratory
  figure from another patent puts far lower (DESIGN.md L-4).
- Each column's reflux ratio is at least 1.5 times an independently calculated minimum (D-006).
- The recycles are cooled to 313 K so that the amine feed drum (500 kPa(a)) holds a liquid 1.4 times
  above its bubble pressure for the feed pump (D-005).
- No process simulator was run. Flashes, columns and duties use Raoult's law and constant heat
  capacities (L-1, L-2).
- Main hazard: ethylene oxide that has not reacted yet. If the reactor's cooling fails, what is in it
  heats the content by about 46 K and doubles the pressure (D-009).

| path | what |
|---|---|
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions with rate laws, blocks, steps and streams: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `scripts/balance.py` | the reaction model from the patent, the temperatures, the desorber's flash and all duties |
| `scripts/check_columns.py` | minimum reflux and stage counts of the three columns |
| `equipment/equipment-list.yaml` | equipment of the PFD |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with sources, change log, stage definitions |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## Working here

The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core) 1.17 or later.

```sh
cheme validate                       # after every change
cheme process propagate --fill       # the methylamine feed, the reactors and the recycles
cheme run scripts/balance.py         # temperatures, flash and duties
cheme run scripts/check_columns.py   # reflux ratios against their minimum
cheme process reactors               # R-101's extents and duty by core
cheme process build                  # BFD and PFD from process/*.yaml
cheme assess lca --write             # the preliminary LCI
```

The flowsheet keeps the script's values by hand: after a change, copy what `scripts/balance.py`
prints into `process/flowsheet.yaml` and propagate again. The library's
`scripts/check_balance_scripts.py` finds any difference.

## Licence

This folder is part of the ChemE-as-Code process library. Its data and designs are under CC BY 4.0
(`LICENSE-DATA`), its skills and scripts under AGPL-3.0-or-later (`LICENSE`).
