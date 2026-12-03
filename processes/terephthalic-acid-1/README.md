# Purified terephthalic acid by air oxidation of p-xylene and hydropurification

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for purified terephthalic acid (PTA), the Amoco (Mid-Century) process as US
EPA AP-42 section 6.11 and three patents describe it. p-Xylene is oxidised by air in acetic acid
with cobalt and manganese acetates and a bromide promoter at 473 K and 2000 kPa(a):
C8H10 + 3 O2 -> C8H6O4 + 2 H2O. The reaction heat boils the solvent, and the overhead condensers
raise LP steam. The crude acid crystallises, is filtered and dried; 95 % of the mother liquor
returns to the reactor and 5 % goes to a residue still. A dehydration column with n-propyl
acetate as entrainer removes the water. The off-gas is scrubbed with water, preheated, oxidised
over a Pt/Pd catalyst and expanded on the air compressor's shaft, then scrubbed with caustic
(US 5 961 942 A). The crude acid is dissolved in water at 558 K and 8000 kPa(a) and hydrogenated
over palladium on carbon, which turns its 4-carboxybenzaldehyde into p-toluic acid
(US 3 584 039 A); five flash crystallisers preheat the feed, and the PTA is filtered and dried.

`cheme process propagate` solves the whole material balance: four design specifications
(`specs:`, core ADR 0070) set the p-xylene for 1000 kt/a, the acetic acid and hydrobromic acid
make-ups and the air, together with two tear streams (ADR 0060), four conversion steps and ten
component separators (`recovery:`). Needs cheme-as-code 1.13.0. DESIGN.md lists the core
features used and the core limits hit.

Headline numbers and their caveats:
- 1000 kt/a of PTA (125 t/h, ASSUMED), 99.99 wt% with about 5 ppm 4-carboxybenzaldehyde and
  70 ppm p-toluic acid.
- Per kg of PTA: 0.655 kg p-xylene, 39.0 g acetic acid, 0.91 g hydrobromic acid 48 wt%,
  0.265 g hydrogen, 0.39 g caustic soda 50 wt%, 2.70 kg demineralised water; 0.136 kWh
  electricity, 0.272 kWh hot-oil heat, 0.980 kWh to cooling water; 1.51 kWh of LP steam
  exported. The p-xylene and acetic acid are tuned to a patent's figures for conventional
  plants (CN 105001073 A: 655 to 657 kg and 38 to 40 kg per t): the reactor's conversions are
  ASSUMED to reproduce them.
- The oxidation releases 278 MW (8.0 GJ/t, core's conversion-step duty). The plant uses 2.6 GJ/t
  of that as LP steam (mainly the dehydration column's 1.9 GJ/t) and exports 5.4 GJ/t, which
  carries no burden. The expander gives the air compressor 0.82 of its 1.20 GJ/t of shaft power.
- 87.6 g of fossil CO2 per kg from the p-xylene and acetic acid burnt; 2.79 kg of wastewater per
  kg (0.34 from the oxidation side, 2.45 the purification mother liquor).
- Every separation is a component split with ASSUMED shares; core has no continuous column model,
  no property package for these liquids, no solid phase and no heats of solution (L-1 to L-3).
- Upgraded from a Tier 0 entry (a hand-written LCI from the same patent's feeds, the MIDDEN
  report's electricity and the IEA's best-practice steam): the feeds agree, the plant now buys
  hot oil instead of steam and exports LP steam, and the promoter, hydrogen and catalysts are
  counted (DESIGN.md D-011).
- The LCI links the acetic acid (`acetic-acid-1`), the hydrobromic acid (`hydrogen-bromide-1`),
  the hydrogen (`hydrogen-1`) and the caustic (`chlor-alkali-1`). p-Xylene is a gap: no library
  process makes it (`btx-1` exports mixed xylenes). `pet-1` links this product.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components (with ideal-gas data and condensed heat capacities), blocks, steps, streams, design specifications, tears and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties, powers and temperatures core does not calculate (D-008) |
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
cheme process propagate --fill  # the feeds, the recycles, the splits, R101's and R401's duties
cheme run scripts/balance.py    # the other duties and temperatures, then propagate again
cheme process reactors          # the reactors' extents and duties
cheme assess lca --write        # the preliminary LCI
```
