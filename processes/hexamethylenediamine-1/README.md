# Hexamethylenediamine

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for hexamethylenediamine (HMDA), the diamine of polyamide 66, by the
low-pressure hydrogenation of adiponitrile that US 3 821 305 A and US 9 446 373 B2 describe:
adiponitrile is fed into a gas-lift slurry reactor R-101 holding Raney nickel in a medium of
HMDA, about 4 wt% water and a little caustic soda, at 353 K and 25 bar, NC(CH2)4CN + 4 H2 ->
H2N(CH2)6NH2. Hydrogen stirs the slurry and is recycled; a purge keeps it at 95 mol%. The crude is
let down (dissolved hydrogen and most of the by-product ammonia to the off-gas), the withdrawn
catalyst is washed and returned and the alkali decanted as an aqueous phase. Three vacuum
columns take off the water, then hexamethyleneimine and 1,2-diaminocyclohexane (DCH), and
distil 99.985 wt% HMDA from the triamine and aminocapronitrile.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the adiponitrile for 100 kt/a (with the caustic and the water at
the patent's ratios), the fresh hydrogen for the circulation and the purge for the recycle gas's
hydrogen content, together with the recycle-gas tear (ADR 0060), the conversion step with five
reactions by their selectivities and six component separators. It writes R-101's duty from the
heats of reaction on the liquid basis: 7.74 MW to cooling water. Needs cheme-as-code 1.13.0.
DESIGN.md lists the core features used and the core limits hit.

Adiponitrile is a boundary feed: it is bought in (no library entry makes it; butadiene
hydrocyanation needs hydrogen cyanide, which the library has not as a product). Hydrogen comes
from `hydrogen-1`, caustic soda from `chlor-alkali-1`; the product feeds `polyamide-66-1`.

Headline numbers and their caveats:
- Per kg of HMDA: 0.946 kg adiponitrile (98.4 % of it ends as product), 0.0727 kg hydrogen,
  0.83 g of 50 wt% caustic soda, 0.042 kg demineralised water, 0.65 g Raney nickel; 0.046 kg
  aqueous effluent, 6.6 g lights and 6.3 g residue to incineration, 2.6 g off-gas; 0.75 kWh of
  MP steam, 1.39 kWh to cooling water, 0.012 kWh of electricity.
- The reactor's 99.2 % yield and the caustic and water ratios are US 3 821 305 A Example 1's;
  the DCH level US 12 415 775's; the split of the other by-products is ASSUMED (D-004).
- The DCH/HMDA separation (relative volatility 1.43 from the two boiling points, ASSUMED) takes
  more than half of the steam; at 1.3 the plant would need 0.94 and at 1.2 1.24 kWh/kg of steam
  (D-007, open input).
- The high-pressure iron or cobalt route with liquid ammonia (US 3 758 584 A) is the rejected
  alternative: ammonia is here a by-product (6 kg/h), handled in the purge, the flash and the
  dewatering column, not a feed (D-001, D-006).
- The separators' splits, the hydrogen circulation and the reflux ratios are ASSUMED (D-005 to
  D-008); no property package of core covers these liquids, so every duty but R-101's comes from
  `scripts/balance.py` on estimated heat capacities and heats of vaporization (L-1, L-2).
- The LCI leaves the adiponitrile (most of the footprint), the off-gas's oxidation, the
  incineration of the cuts and the Raney nickel make-up as gaps (D-010).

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
| `scripts/balance.py` | the column duties, the powers, and the circulator's and mixers' outlet temperatures (D-008) |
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
cheme process propagate --fill  # the feeds, the loop and R-101's duty
cheme run scripts/balance.py    # the other duties and powers (then propagate again: Q1 follows)
cheme assess lca --write        # the preliminary LCI
```
