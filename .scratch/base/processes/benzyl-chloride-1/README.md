# Benzyl chloride

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for benzyl chloride by the light-driven side-chain chlorination of toluene.
Toluene and dry chlorine react at 363 K in a cascade of glass-lined photochlorinators with
mercury immersion lamps, C6H5CH3 + Cl2 -> C6H5CH2Cl + HCl, and part of the benzyl chloride goes
on to benzal chloride and benzotrichloride. The chlorination stops at a low depth (45 wt% benzyl
chloride, 4.5 wt% benzal chloride, 0.45 wt% benzotrichloride in the crude, CN 107473931 A), so
that 41.5 % of the toluene reacts per pass. The HCl passes reflux condensers and a brine vent
condenser and is absorbed to 32 wt% hydrochloric acid. The crude is stripped of toluene at 15
kPa(a), which is recycled, and benzyl chloride is distilled overhead at 5 kPa(a) from the crude
benzal chloride. Iron is kept out of every wetted part.

Hazards (DESIGN.md D-011): chlorine and HCl (toxic, corrosive); benzyl chloride, a lachrymator
and carcinogen (category 1B); iron- and metal-catalysed ring chlorination and Friedel-Crafts
self-condensation of benzyl chloride (no iron in any wetted part); a runaway if the chlorine is
fed without cooling or into the dark liquid (chlorine trips on temperature, lamps and off-gas).

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the toluene for 30 kt/a, the chlorine for the source's
chlorination depth and the absorber water for 32 wt% acid, together with the recycle toluene's
tear (ADR 0060), the photochlorinator's selectivities over the three series reactions and four
component separators (`recovery:`). It writes R-101's heat (ADR 0059): 1.19 MW to cooling water.
Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats:
- Per kg of benzyl chloride (unallocated): 0.800 kg toluene, 0.670 kg chlorine, 0.726 kg water;
  out 1.068 kg of 32 wt% hydrochloric acid, 0.121 kg of crude benzal chloride and 8.3 g of tail
  gas to the site's vent scrubber; 0.335 kWh of LP steam, 0.839 kWh to cooling water, 0.011 kWh
  to brine, 0.025 kWh of electricity (0.016 of it the lamps).
- Yield 90.8 % on toluene (the open sources: above 90 %), 84.1 % on chlorine; product 99.86 wt%.
- The hydrochloric acid and the crude benzal chloride are co-products: the benzal chloride
  shares the burdens by mass (0.108), the acid takes none (D-009).
- No open kinetics: the reactor is the source's product distribution with all the chlorine
  converted; the lamp power is scaled from a 1974 Bayer patent (D-004, D-005, L-3).
- The separators' splits are ASSUMED; no property package of core covers these liquids, so every
  duty but R-101's comes from `scripts/balance.py` (Underwood's minimum reflux for the columns,
  the NBS tables' heat of solution for the absorber; L-1, L-2).
- The runaway and the metal-catalysed decomposition are reasoned in D-011, not screened.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the mixer's temperature and the check of the vent condenser's split (D-008) |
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
cheme process propagate --fill  # the feeds, the recycle and R-101's duty
cheme run scripts/balance.py    # the other duties and powers (then propagate again: Q1 follows)
cheme process reactors          # R-101's extents and duty
cheme assess lca --write        # the preliminary LCI
```
