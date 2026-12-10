# 1,6-Hexanediol

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for 1,6-hexanediol (HDO) from adipic acid via dimethyl adipate (DMA), built
from open sources only (patents, Wikipedia, PubChem and open-source property packages). Adipic
acid is dissolved in recycled methanol (1.5 kg per kg of acid) and esterified at 383 K over a
sulfonic-acid ion exchanger, as BASF's US 8 124 815 B2 describes. The methanol and the water
are distilled off, the methanol is recovered, and the DMA is distilled at 1.8 kPa(a) with the
half ester recycled. The DMA is vaporised into a hydrogen cycle gas and hydrogenated over a
copper catalyst in an adiabatic fixed bed at 6000 kPa(a) and 473-481 K (the same patent's
Example 1: 60 bar, 195-210 C, 99.9 % conversion). The methanol released goes back to the
esterification. A light-ends column and a hexanediol column at 10 kPa(a) give 99.91 wt% HDO,
stored molten.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the adipic acid, the methanol make-up and the fresh hydrogen,
together with four tear streams (ADR 0060), two conversion reactors and seven component
separators (`recovery:`). Needs cheme-as-code 1.14.0. DESIGN.md lists the core features used
and the core limits hit. The issue also named the cyclohexane-oxidation acid mixture (BASF's
DCS route) as a feed; it was not chosen because no open source gives its composition and the
library has no producer of it (DESIGN.md D-001).

Headline numbers and their caveats:
- Per kg of HDO: 1.268 kg adipic acid, 0.031 kg methanol make-up, 0.080 kg hydrogen; 0.314 kg
  esterification water, 43 g light ends, 11 g residue, 11 g hydrogen purge; 1.30 kWh LP,
  0.53 kWh MP and 0.91 kWh HP steam, 3.30 kWh to cooling water, 0.315 kWh of electricity.
  Yield 97.4 % on adipic acid: an upper bound of the losses the model carries (by-products,
  light ends, residue, purge), not a plant figure; no open plant consumption was found (D-010).
- The hydrogenation's shares (98.7 % of the DMA to HDO, 0.6 % to methyl 6-hydroxyhexanoate,
  0.5 % to hexanol, 0.1 % to C12 esters) and the fresh hydrogen (4.5 mol per mol of DMA) come
  from US 8 124 815 B2 Example 1. The esterification's 3.1 % half ester comes from the acid
  number of US 6 008 418 A's example. The splits, the purge and the refluxes are ASSUMED
  (D-004 to D-007).
- The cycle gas holds 349 mol of hydrogen per mol of DMA at the reactor inlet, chosen so that
  the hexanediol's partial pressure at the outlet stays at 0.64 of its vapour pressure. The example's 80 mol per mol would, by
  the vapour pressures used here, not keep the feed in the gas phase (D-005).
- Hazards: hydrogen at 6 MPa; losing the cycle gas while DMA keeps coming would heat the bed by
  about 165 K, so a cycle-compressor trip stops the DMA feed (D-009).
- No property package of core covers these esters and diols: every duty but R-101's comes from
  `scripts/balance.py` on formation enthalpies, with estimated data for the esters (L-2); the
  columns are component splits (L-3).
- The LCI links adipic-acid-1, methanol-1 and hydrogen-1; the purge, the light ends and the
  residue are gaps, and the catalysts' replacement is an open input (D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml` | R-201 declared adiabatic |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the outlet temperatures of the mixers, pumps, compressors and R-201 (D-008) |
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
cheme process propagate --fill  # the feeds, the loops and the recycles, R-101's duty
cheme run scripts/balance.py    # the duties, powers and outlet temperatures (copy them into the flowsheet)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
