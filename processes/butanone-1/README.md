# Butanone (methyl ethyl ketone) from C4 raffinate-2 (hydrogen co-product)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous 90 kt/a plant (issue ChemE-as-Code/process-library#736) in two steps: the n-butenes of
a raffinate-2 are hydrated to 2-butanol on an acidic resin at 150 degC and 70 bar, and the crude
2-butanol is dehydrogenated to butanone and hydrogen over copper in fired tubes at 270 to 300 degC.
Cold 2-butanol washes the butanone out of the hydrogen; a pressure column with a decanter removes
the water, a second column takes the butanone overhead and a third returns the 2-butanol.

Headline numbers and their caveats:
- 11 250 kg/h of 99.8 wt% butanone, with 481 kg/h of a hydrogen-rich co-product gas (98.4 mol%).
- The hydration is the mass balance of a laboratory example (US 4,476,333 A), 52.8 % of the
  n-butenes converted; the rest returns to the C4 supplier as raffinate-3.
- 85 % of the 2-butanol converted per pass (equilibrium allows 91 %), 97 % of it to butanone: both
  ASSUMED (DESIGN.md D-006).
- Per kg of butanone: 0.816 kg n-butenes, 0.266 kg water, 0.387 kWh MP and 0.881 kWh LP steam,
  0.308 kWh natural gas (LHV), 0.123 kWh electricity, 1.405 kWh to cooling water.
- All column splits but C-101's reflux are ASSUMED; the reflux of every column is about 1.3 times
  its calculated minimum, and so is the boil-up of the water stripper C-204, whose condensed
  overhead is pumped back to the decanter (D-013). No process simulation was run (D-009, D-010).
- The LCI allocates by energy content: about 88.8 % to butanone, 11.2 % to hydrogen (D-012).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, the design specifications and tears, and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | what each block does |
| `equipment/equipment-list.yaml` | equipment list |
| `lca/` | the preliminary cradle-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions and sources, change log, stage definitions |
| `scripts/balance.py` | the duties, temperatures, fuel and powers core does not calculate; the equilibrium checks |
| `scripts/check_columns.py` | reflux and boil-up against the minimum, theoretical stages, azeotropes, the stripper's purity and recycle |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools,
  which come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later (`LICENSE`).
  It is public (`publication` in `process.yaml`: public, CC-BY-4.0).

## Working here

```sh
cheme validate                        # after every change
cheme process build                   # BFD and PFD from process/*.yaml
cheme process streams                 # stream table with provenance, block balances
cheme run scripts/balance.py          # duties, temperatures, fuel, powers (apply, then propagate; repeat until unchanged)
cheme process propagate --fill        # the feeds, the recycles, the splits and the air
cheme run scripts/check_columns.py    # reflux above the minimum
cheme assess lca --write              # the preliminary LCI
```
