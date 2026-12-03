# Ethanolamines (MEA, DEA, TEA)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for mono-, di- and triethanolamine from ethylene oxide and excess aqueous
ammonia, after BASF's US 5 545 757 A. Ethylene oxide reacts with the ammonia and, in series,
with the amines already formed (EO + NH3 -> MEA, EO + MEA -> DEA, EO + DEA -> TEA), without a
catalyst; the water of the 87 wt% aqueous ammonia promotes it. At 7.6 mol of ammonia per mol of
ethylene oxide, fed at one point, the amines are 52.6 wt% MEA, 33.9 wt% DEA and 13.5 wt% TEA.
The reactor R-101 is a liquid-full tube at 9000 kPa(a) with a cooling-water jacket (319 K in,
413 K out). The ammonia is distilled off at 1800 kPa(a), condensed and recycled; the rest is
stripped at 450 kPa(a) and the vapour recompressed into the column. The water is distilled off
under vacuum and recycled. Three vacuum columns give MEA (99.7 wt%), DEA (99.5 wt%) and TEA
(99.2 wt%), with a small residue standing for the heavy ends.

`cheme process propagate` solves the whole material balance: two design specifications
(`specs:`, core ADR 0070) set the fresh ammonia for the 7.6 mol/mol ratio and the make-up water
for the 87 wt% solution, together with three tear streams (ADR 0060), the conversion step R-101
given by its selectivities and six component separators (`recovery:`). It writes R-101's heat on
the liquid basis (ADR 0059): 7.93 MW released, 2.15 MW to the jacket. Needs cheme-as-code
1.13.0. DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats:
- Capacity 100 kt/a of ethanolamines (12.5 t/h formed, 9.79 t/h ethylene oxide), ASSUMED.
- Per kg of ethanolamines: 0.785 kg ethylene oxide, 0.218 kg ammonia; 0.80 kWh of MP steam,
  0.34 kWh of HP steam, 1.81 kWh to cooling water, 0.073 kWh of electricity; 2.7 g of residue to
  incineration, 1.0 g of vent to the ammonia scrubber. The ammonia recycle (26 t/h) takes two
  thirds of the MP steam (D-008).
- The split is the patent's at 7.6 mol/mol. A consecutive-reaction model fitted to it predicts
  58.3 wt% MEA at 9.6 mol/mol, where the patent states 58.7 wt% (D-004); DESIGN.md tabulates the
  split from 3 to 20 mol/mol.
- MEA, DEA and TEA are co-products, allocated by mass (52.8, 33.9, 13.3 %); no open prices were
  sourced for the price-ratio test (D-010).
- Ethylene oxide is linked to the library's ethylene-oxide-1 (high-purity EO by direct oxidation,
  since #670; ethylene-glycol-1 is a glycols-only EO/EG plant and exports none, D-003). Ammonia is
  linked to ammonia-1.
- The separators' splits, the vent, the reflux ratios and the ammonia column's bottoms
  temperature are ASSUMED (D-005 to D-008); no property package of core covers ammonia, water and
  the amines, so every duty but R-101's comes from `scripts/balance.py` on constant heat
  capacities and latent heats (L-1, L-2).
- Hazards (D-009): ethylene oxide (toxic, carcinogenic, flammable from 3 to 100 %, decomposes),
  the runaway of the ethylene oxide-ammonia reaction without cooling or ammonia flow, and the
  ammonia inventory.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with their liquid heat capacities), blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the mixers' and the compressor's outlet temperatures, the split's arithmetic and the consecutive-model check (D-004, D-008) |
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
cheme process propagate --fill  # the feeds, the loops and R-101's duty
cheme run scripts/balance.py    # the other duties and powers (then propagate again: Q1 follows S5)
cheme process reactors          # R-101's extents and duty
cheme assess lca --write        # the preliminary LCI
```
