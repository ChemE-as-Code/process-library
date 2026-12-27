# Phthalonitrile (o-xylene ammoxidation)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown, the BFD and PFD generated from the flowsheet. Edited by people and by coding agents
(Claude Code), checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for 1250 kg/h (10 kt/a, ASSUMED) of dried phthalonitrile. o-Xylene, ammonia
and air react over vanadium-antimony oxide in a fluidised bed at 743 K; bed coils, the effluent
cooler and the tail-gas oxidiser raise steam. The gas is quenched with ammonia water, the
crystals filtered and dried. The large ammonia excess is absorbed in an ammonium phosphate
solution, stripped and returned; o-tolunitrile is condensed by chilling and returned to the
reactor; the rest of the gas is burnt. o-Xylene and ammonia come from `p-xylene-1` and
`ammonia-1`. Needs cheme-as-code 1.17. DESIGN.md lists the sources, the decisions and the limits.

Headline numbers and their caveats:
- The reactor follows one patent example (EP 0 222 249 B1, Example 1: 79.6 mol% phthalonitrile,
  6.6 mol% o-tolunitrile), not kinetics; air instead of its oxygen is ASSUMED to leave the slate
  unchanged (D-004). 0.962 kg o-xylene and 0.366 kg ammonia per kg product. Other open yields
  run from 65 to 93 %.
- The reactor gives 2556 kW to steam (cheme, ideal gas; recalculated by `scripts/balance.py`).
- Stripping the ammonia is the largest energy use, 10.4 MW. It takes all steam the plant raises
  and 5.25 kWh per kg of bought steam in total with the other users. **None is exported.** The
  figure rests on ASSUMED boil-up and solution data (D-006); a loop on oxygen without nitrogen
  would avoid most of it and is the first alternative to compare (D-001).
- Fossil CO2 0.54 kg/kg; NO 3.75 g/kg and HCN 0.05 g/kg are estimates (D-008).
- Hazards: phthalonitrile is toxic and a combustible dust; the reactor feed is fuel-rich, above the
  upper limit that Le Chatelier's rule gives at ambient temperature. This screening does not
  establish whether the feed is outside the flammable range at reactor conditions (743 K, 160 to
  175 kPa(a)). The air grid zone, start-up, shutdown and air leaks pass through the flammable
  range; the gas carries HCN and ammonia (D-004). No HAZOP yet.
- One product, no allocation (D-011). The phthalic anhydride route is not covered (D-001).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/catalysts.yaml` | components, blocks, steps, streams, specs and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml` | the equipment of the PFD with concept design data |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `scripts/balance.py` | the temperatures and duties core does not calculate, and cross-checks (D-009) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds the plant**: drawings, lists, decisions. It does not hold the tools,
  which come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later
  (`LICENSE`). It is public (`publication` in `process.yaml`: public, CC-BY-4.0).

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process propagate --fill  # the specs, the separators, the recycles and the conversion duties
cheme run scripts/balance.py    # the other duties and temperatures (then update them in flowsheet.yaml, and repeat)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
