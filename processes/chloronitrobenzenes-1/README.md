# Chloronitrobenzenes (nitration of chlorobenzene)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown, the BFD and PFD generated from the flowsheet. Edited by people and by coding agents
(Claude Code), checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for 2500 kg/h (20 kt/a, ASSUMED) of 4-chloronitrobenzene with 1523 kg/h of
2-chloronitrobenzene. Chlorobenzene is nitrated adiabatically with mixed acid; the spent sulfuric
acid is reconcentrated under vacuum and returned; the crude is washed and freed of chlorobenzene. The
para isomer is crystallised from the melt, the mother liquor distilled past the eutectic, the ortho
isomer crystallised, and the intermediate cuts returned. Nitric acid, sulfuric acid and caustic soda
come from `nitric-acid-1`, `sulfuric-acid-1` and `chlor-alkali-1`. Needs cheme-as-code 1.17.
DESIGN.md lists the sources, the decisions and the limits.

Headline numbers and their caveats:
- Isomer shares from one patent example (US 6,586,645 B2, Example 1: para/ortho 1.64, 0.96 % meta),
  not kinetics; another patent calls 1.95 usual, which would mean less ortho product (D-004).
- Per kg of both products 0.730 kg chlorobenzene and 0.411 kg nitric acid (as 100 %). Per kg of all
  chloronitrobenzenes, the meta-rich cut included, 0.7175 and 0.404 kg, against 0.7175 and
  0.4023 kg from one Chinese plant's stated rates, all as 100 % (D-011).
- The isomer separation is set for the stream compositions of US 3,368,365 A; recoveries per pass stay
  below what the eutectic allows (D-008).
- Steam 1.29 kWh/kg, about half of it for the isomer columns. **No measured volatility of the isomers
  was found**: with a para/ortho volatility of 1.10 instead of the ideal 1.21 the MP steam is 1.44
  times as large (D-009).
- The meta isomer (52 % in a cut of 71 kg/h) and the dinitro residue (14 kg/h) are incinerated. Wash
  splits and the nitrophenols formed are ASSUMED (D-004, D-006).
- Hazards: nitration runaway, explosive dinitrochlorobenzene in the column bottoms, nitrophenolate
  salts, toxic products (D-010). No HAZOP yet.
- Mass allocation between the two isomers; no price was sourced to test it. The chlorobenzene feed
  links to a Tier 0 estimate (D-011).
- Not covered: 3-chloronitrobenzene as a product (chlorination of nitrobenzene) and
  1-chloro-2,4-dinitrobenzene (D-012).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, specs and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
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
cheme process propagate --fill  # the specs, the reactions, the separators and the recycles
cheme run scripts/balance.py    # the duties and temperatures (then update them in flowsheet.yaml, and repeat)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
