# High-purity isobutene by dehydration of tert-butanol

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core). Issue: process-library#1909 (tracker #1887).

A continuous plant for high-purity isobutene from dry tert-butanol, after Oxeno's patent
US 7,235,704 B2 (Example 2), cross-checked with Huels' US 4,423,271 A:
(CH3)3COH <=> C4H8 + H2O in the liquid phase on a strongly acidic ion-exchange resin at 120 degC
and 19.5 bar(a), a little isobutene dimerising to C8 olefins. An isobutene column at 6 bar takes
the isobutene overhead, a decanter and a small drying column take the water out of it, a C8
column purges the dimers, and a tert-butanol recovery column returns wet tert-butanol (near the
azeotrope) to the reactor and sends the water of reaction to treatment. The feed is the product
of the library's `tert-butanol-1`.

`cheme process propagate` solves the material balance: one design specification sets the fresh
tert-butanol for 100 kt/a, with two tear streams, a conversion step for the reactor and five
component separators (`recovery:`). `scripts/balance.py` gives the column duties, temperatures
and pump powers core does not calculate (library ADR 0027, `scripts/check_balance_scripts.py`).

Headline numbers and their caveats:
- 100 kt/a of isobutene (12.5 t/h, ASSUMED), 99.997 wt% with about 34 ppm(wt) water, liquid at
  8 bar(a); 26.8 % of the tert-butanol converted per pass and the C8 formation as in one
  example of the patent, which the patent labels prophetic (not reported as carried out). A
  cross-check puts the conversion above the estimated equilibrium (about 22 to 23 %), so it is
  probably optimistic; at 22 % the steam would be 8.66 instead of 7.3 GJ/t (DESIGN.md D-013).
- Per kg of isobutene: 1.324 kg tert-butanol (stoichiometric 1.321), 1.487 kWh LP steam and
  0.545 kWh MP steam (7.3 GJ/t), 1.85 kWh to cooling water, 0.0068 kWh electricity (pumps only,
  a lower bound), 0.321 kg wastewater and 2.3 g of C8 purge to incineration.
- About 92 % of the steam rests on ASSUMED column parameters (the isobutene column's reflux from
  the patent's prophetic example, the recovery column at 1.3 times its minimum boil-up); only the
  reactor's duty (2.06 MW) is core's calculation. No heat integration: the steam is more than
  twice the Rotterdam node M6's net steam per tonne of isobutene equivalent, which co-produces
  MTBE and exports low-pressure steam (DESIGN.md D-008, D-012, I-03).
- Cross-checked with the Rotterdam cluster dataset of Tan et al. (2024, CC BY 4.0, `NOTICE.md`),
  node M6; DESIGN.md D-012 lists where this design deviates from it.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with ideal-gas data and liquid heat capacities), blocks, steps, streams, the design specification, tears and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | the process narrative, section by section |
| `equipment/equipment-list.yaml` | the equipment with its conditions and duties |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `NOTICE.md` | the licence and attribution of the Rotterdam dataset values |
| `scripts/balance.py` | the column duties, temperatures and powers core does not calculate (D-008) |
| `scripts/conversion_check.py` | check script: the conversion per pass against equilibrium and experiments (D-013) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`). Every check,
  drawing and generated file is made by the `cheme` command, so you need it to work here.
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`, unless `process.yaml` states otherwise); its skills and scripts
  are under AGPL-3.0-or-later (`LICENSE`), like the ChemE-as-Code tools. It is public
  (`publication` in `process.yaml`: public, CC-BY-4.0). Third-party values: `NOTICE.md`.
- **The skills in `.claude/skills/` are not in git.** They come with cheme-as-code: run
  `cheme skills update` once in this folder after cloning, so that Claude Code finds them here.

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feed, the recycles, the splits and R101's duty
cheme run scripts/balance.py    # the column duties and temperatures, then propagate again
cheme assess lca --write        # the preliminary LCI
```
