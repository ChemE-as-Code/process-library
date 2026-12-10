# Ethylamines (MEA, DEA, TEA)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for mono-, di- and triethylamine (MEA, DEA, TEA: the ethylamines, not the
ethanolamines) by the gas-phase amination of ethanol with ammonia and hydrogen over a supported
cobalt catalyst, after Air Products' US 4,314,084 A. The amines form in series (EtOH + NH3 ->
MEA, EtOH + MEA -> DEA, EtOH + DEA -> TEA, each with one water); hydrogen keeps the catalyst
active, and 2.7 % of the ethanol is lost to hydrocarbons. At ammonia/ethanol/hydrogen 4/1/1 mol,
489 K and 1825 kPa(a), 96 % of the ethanol is converted per pass to 39/49/12 wt% MEA/DEA/TEA. The
ammonia recycle sets that split: more ammonia gives more MEA. The gas from the cooled effluent
is recycled with a small purge that is washed with water; an ammonia column returns the liquid
ammonia; two columns give MEA and DEA (99.9 wt% each) after US 4,152,219 A; TEA is recovered by
phase separation and distillation of its water azeotrope (US 5,840,987 A); the unconverted
ethanol is distilled from the reaction water and recycled.

`cheme process propagate` solves the whole material balance: two design specifications set the
fresh ammonia and hydrogen for the 4/1/1 reactor feed, together with three tear streams (the
recycle ammonia, ethanol and gas), the conversion step R-101 given by its selectivities and seven
component separators. It writes R-101's heat on the ideal-gas basis (0.41 MW, sent to the feed
vaporiser). Needs cheme-as-code 1.14.0. Built only from open sources (patents and open-source
property packages); DESIGN.md lists them and the core features used and limits hit.

Headline numbers and their caveats:
- Capacity 32 kt/a of ethylamines (4.0 t/h; 4.85 t/h of ethanol), ASSUMED.
- Per kg of ethylamines: 1.211 kg ethanol, 0.283 kg ammonia, 5.4 g hydrogen, 0.125 kg scrubber
  water; 1.31 kWh of MP steam, 0.54 kWh of LP steam, 2.05 kWh to cooling water, 0.032 kWh of
  electricity; 0.60 kg of reaction water to treatment and 26 g of purge gas to the flare. The
  ammonia recycle takes most of the steam (D-008).
- The yields are one row of a laboratory table (SRC-1, Table I), read with an ASSUMED
  interpretation of its columns (D-004). An ideal-gas equilibrium model was rejected: it misses
  the equilibrium slate an open source reports by a factor of two (D-004).
- This is a fixed-slate case: the plant sells the reactor's own split (39/49/12 wt%) and does not
  recycle unwanted amines to the reactor, which equilibrium-controlled plants do to set their
  slate. No open source gives the reactor's response to a recycled amine, so a real plant's split
  would differ from this one (D-004, O-1).
- MEA, DEA and TEA are co-products, allocated by mass (39.3, 49.2, 11.5 %); no open prices were
  sourced for the price-ratio test (D-010). Ethanol, ammonia and hydrogen are linked to
  ethanol-1, ammonia-1 and hydrogen-1.
- The separators' splits, the purge, the reflux ratios and the TEA section's boil-up are
  ASSUMED (D-005 to D-008); no property package of core covers ammonia, hydrogen, the amines,
  ethanol and water, so every duty but R-101's comes from `scripts/balance.py` (L-1, L-2).
- Hazards (D-009): the reactor screen finds that a loss of cooling lets the hydrocarbon-forming
  side reaction run the bed away (MTSR 703 K against a 498 K limit); ammonia, hydrogen and the
  flammable amines.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/catalysts.yaml` | components (ideal-gas data and liquid heat capacities), blocks, steps, streams, design specifications, tears, reactions and the catalyst: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | how the plant runs, section by section |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the outlet temperatures of the mixers, E-102, K-101 and A-101, the selectivities' arithmetic and the bubble-point and flash checks (D-004, D-008) |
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
cheme run scripts/balance.py    # the other duties and powers (then propagate again)
cheme process reactor-hazards   # R-101's runaway screen
cheme assess lca --write        # the preliminary LCI
```
