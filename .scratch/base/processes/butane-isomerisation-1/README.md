# Isobutane by n-butane isomerisation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant that turns field butane into isobutane for a propylene oxide / tert-butanol
plant, at the scale of node P11 of the TU Delft Port of Rotterdam dataset (Tan et al. 2024, CC BY
4.0, see NOTICE.md). The fresh butane enters a deisobutaniser that takes the isobutane overhead,
an isopentane drag at the bottom and n-butane as a side draw. The n-butane, with once-through
hydrogen and tetrachloroethylene for 50 ppm(wt) of chloride on the reactor feed as promoter, passes a lead and a lag
reactor of platinum on chlorided alumina at 150-160 C and about 31 bar(a), where 60 % of it is
isomerised (n-C4H10 -> i-C4H10) and about 1 % cracks to C1-C3. A stabiliser (60 equilibrium
stages, reflux 27, its overhead condensed on cooling water and trimmed on chilled water) strips
the light ends and HCl, which a caustic scrubber neutralises before the gas goes to the fuel-gas header; the
stabiliser bottoms return to the deisobutaniser, so the unconverted n-butane recycles to
extinction.

`cheme process propagate` solves the material balance: four reactions on the inlet n-butane and
promoter, three component separators (`recovery:`), a tear (the stabiliser bottoms, core ADR 0060)
and two design specifications (the chloride dose and the caustic make-up, ADR 0070).
`scripts/balance.py` gives the column duties on Peng-Robinson (the deisobutaniser by a shortcut
method, the stabiliser stage by stage, D-012), the exchangers,
pumps, the hydrogen compressor and ten temperatures; it checks the feed-effluent exchanger's
temperature profile inside, not only at its ends. Needs cheme-as-code 1.17. DESIGN.md lists
the core features used and the core limits hit.

Headline numbers and their caveats:
- 548.6 kt/a of 99.91 wt% isobutane (68.6 t/h in 8000 h), against node P11's 549.0; 0.952 kg per kg
  of fresh butane. Co-products: 1.49 t/h of C5 drag and 2.05 t/h of scrubbed fuel gas.
- Per kg of isobutane: 1.014 kWh of LLP steam heat (deisobutaniser reboiler), 0.300 kWh of MP
  steam heat, 0.0070 kWh of electricity, 1.32 kWh to cooling water, 0.022 kWh to chilled water;
  hydrogen 1.6 g, chloride promoter 0.10 g, 10 wt% caustic 1.9 g.
- The deisobutaniser is 77 % of the energy flows; its reboiler, from one ASSUMED ratio (reflux
  1.15 times the minimum), lands within 0.5 % of node P11's LLP steam. The MP steam is 2.4 times
  node P11's: the stabiliser's reboiler takes 15.2 MW, because the propane / isobutane split at
  2000 kPa(a), close to propane's critical point, needs a reflux of about 21 at the least (a
  stage-by-stage model; the reflux of 2 used before could not do the split, D-012). The
  feed-effluent exchanger is limited to 8.1 MW by a 10 K approach inside it, so MP steam also
  vaporises the rest of the reactor feed. The electricity is 1.85 times node P11's (hydrogen
  compression and the reactor feed pump; D-011).
- The 60 % conversion per pass is ASSUMED inside the open patents' range and reaches 84 % of the
  way to equilibrium; the cracking is fitted to node P11's light ends (D-004).
- The LCI links the field butane to the shared n-butane background: no library entry exports
  n-butane yet (D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with their ideal-gas data), blocks, steps, streams, the design specifications, the tear and the five reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `NOTICE.md` | attribution of the CC BY 4.0 Port of Rotterdam dataset |
| `scripts/balance.py` | the duties, pumps and temperatures core does not calculate (D-008) |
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
cheme process propagate --fill  # the recycle, the chloride dose and the splits
cheme run scripts/balance.py    # the duties, pumps and temperatures
cheme assess lca --write        # the preliminary LCI
```
