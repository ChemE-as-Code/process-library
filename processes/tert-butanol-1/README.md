# tert-Butanol by direct hydration of the isobutene of a C4 raffinate

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for dry tert-butanol (TBA) from the isobutene of a C4 raffinate and water, after
Oxeno's patent US 7 179 948 B2: C4H8 + H2O <=> (CH3)3COH on a strongly acidic ion-exchange
resin in four fixed-bed reactors in series (67-70, 53-56, 42-46 and 38-42 degC, 14 bar), water
fed between the beds, recycled tert-butanol keeping the C4, the water and the alcohol in one
liquid phase. A C4 column at 6 bar returns the inert C4 and the unconverted isobutene to the C4
supplier as raffinate-2; part of its bottoms goes back to the first reactor (the patent's crude
recycle). A tert-butanol column near atmospheric pressure leaves the dry product at its bottom
and sends its near-azeotrope with water back to the reactors.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the raffinate for 100 kt/a, the crude recycle and the water,
together with two tear streams (ADR 0060), the conversion step of the reactor train and two
component separators (`recovery:`). Needs cheme-as-code 1.13.0. DESIGN.md lists the core
features used and the core limits hit.

Headline numbers and their caveats:
- 100 kt/a of tert-butanol (12.5 t/h, ASSUMED), 99.96 wt% with 0.04 wt% water; 80 % of the
  isobutene converted (ASSUMED, the middle of the patent's preferred 70 to 90 %), no by-product.
- Per kg of product: 0.757 kg isobutene converted (out of 2.10 kg of raffinate-1, whose inert
  C4 and passing isobutene, 1.35 kg, return as raffinate-2), 0.244 kg process water; 0.945 kWh
  LP steam, 0.997 kWh to cooling water and 0.047 kWh to tempered water, 0.0040 kWh electricity
  (the pumps and R-101's circulation pump, D-011; a lower bound of a plant's power).
- The reactors release 1.59 MW (core's conversion-step duty, liquid heat of reaction
  -35.8 kJ/mol). The two columns take all the steam: C-101 5.50 MW, C-201 6.32 MW at a reflux
  of 7.3 (1.3 times its minimum, modified UNIFAC); no heat integration.
- Both columns are component splits with ASSUMED shares; core has no continuous column model and
  no property package for C4, water and tert-butanol (L-1, L-2).
- Upgraded from a Tier 0 screening (stoichiometry and core's dated energy defaults): the steam
  is 1.7 times the old default heat, the electricity a hundredth of the old default, the Nippon
  Oil dimer (6.9 g/kg) is dropped, and the feed is now the raffinate-1 of `butadiene-1`, not
  `isobutene-1`'s high-purity isobutene (DESIGN.md D-010).
- The LCI subdivides the raffinate: only the isobutene converted carries a burden (linked to
  `butadiene-1`'s raffinate-1), the passing isobutene, the inert C4 and the raffinate-2 are
  outside the system (D-010). `potassium-tert-butoxide-1` and `isobutene-tba-1` link this product.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with ideal-gas data and liquid heat capacities), blocks, steps, streams, design specifications, tears and the reaction: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the column duties, temperatures and powers core does not calculate (D-008) |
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
cheme process propagate --fill  # the feeds, the recycles, the splits and R101's duty
cheme run scripts/balance.py    # the column duties and temperatures, then propagate again
cheme process reactors          # the reactor train's extent and duty
cheme assess lca --write        # the preliminary LCI
```
