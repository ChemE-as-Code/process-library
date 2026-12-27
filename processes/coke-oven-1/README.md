# Metallurgical coke in by-product coke ovens

<p align="center">
  <a href="https://cheme-as-code.org"><img src="https://img.shields.io/badge/built_with-ChemE--as--Code-0b7285" alt="Built with ChemE-as-Code"></a>
  <a href="https://atlas.cheme-as-code.org"><img src="https://img.shields.io/badge/Process_Atlas-atlas.cheme--as--code.org-2b8a3e" alt="Process Atlas"></a>
  <a href="https://docs.cheme-as-code.org"><img src="https://img.shields.io/badge/docs-cheme--as--code-1c7ed6" alt="Documentation"></a>
  <img src="https://img.shields.io/badge/status-research_preview-orange" alt="Status: research preview">
  <a href="../../actions/workflows/validate.yml"><img src="../../actions/workflows/validate.yml/badge.svg" alt="validate"></a>
</p>

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (the EU Iron and Steel BREF, US
> EPA AP-42, an open-access paper) and is checked by automated tools; it has had no independent
> human review. It is not approved for construction, operation, procurement or safety decisions and
> comes with no warranty. Check the design maturity and review status in `process.yaml` before
> relying on any number.

Coking coal to 160 t/h (1.4 Mt/a) of dry metallurgical coke, concept stage. The plant has five
sections:

1. Slot ovens heat the coal without air to about 1050 °C.
2. The coke is pushed and quenched with water.
3. The raw gas is cooled; water and tar condense.
4. Scrubbers take out H2S and ammonia (to a Claus plant) and crude benzole.
5. Half of the clean gas is burnt under the ovens; the rest is exported.

Per tonne of dry coke, before allocation:

| | value | EU BREF range |
|---|---|---|
| dry coal | 1227 kg | 1220 to 1350 |
| clean coke oven gas | 410 Nm3 at 17.8 MJ/Nm3 | 360 to 518 at 17 to 18 |
| underfiring | 3679 MJ | 3200 to 3900 |
| tar | 36.7 kg | 26 to 48 |
| crude benzole | 11.2 kg | 9.1 to 14 |
| direct CO2 | 159.5 kg | 160 to 860 |

The yields are ASSUMED so that the gas and by-products lie inside these ranges; the coke yield and
the underfiring heat follow from the element and heat balances (`DESIGN.md` D-009).

Where to find what:
- decisions, sources and assumptions: `DESIGN.md`;
- the balance: `process/flowsheet.yaml` (BFD and PFD are generated from it), with heats, duties
  and the comparison with the BREF from `scripts/balance.py`;
- the preliminary LCI: `lca/`.

Library issue ChemE-as-Code/process-library#970.

Limits to read first:
- The carbonisation is a black-box yield step; it does not predict yields for another coal.
- No property package covers coal, coke and tar (L-1); neither Aspen nor DWSIM was run.
- HCN, phenols, organic sulfur and chlorine are not carried (L-2).
- Coke and gas are stated dry (L-4).
- Wash oil, alkali, Claus catalyst and refractories have no open figure and are gaps in the LCI (D-008).
- The coal supply in the LCI is a hard-coal proxy, about 16 % too low for coking coal (D-013).

A plant design kept as plain files in git, edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

## What is where

| Path | Contents |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process.yaml` | the library manifest: identity, chemistry, status, references |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, yield and combustion reactions, blocks and streams: the source of the block flow and process flow diagrams (BFD, PFD) in `process/*.xml` |
| `equipment/equipment-list.yaml`, `layout/` | main items and a notional plot plan, sizes ASSUMED (D-015) |
| `lca/` | the preliminary life cycle inventory |
| `piping/`, `control/`, `electrical/`, `estimate/`, `pid/`, `safety/` | not started: the files `cheme init` wrote |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | heats, duties, closure, comparison with the BREF, allocation shares |
| `NOTICE.md` | the CC BY 4.0 attribution of the coal data |

## Commands

```sh
uv tool install git+https://github.com/ChemE-as-Code/core.git   # once: the cheme command
cheme validate                  # after every change
cheme process propagate --fill  # solve the material balance
cheme run scripts/balance.py    # heats, duties and checks; iterate with propagate (D-007)
cheme process build             # BFD and PFD from process/*.yaml
cheme assess lca --write        # the preliminary LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/`, are licensed under AGPL-3.0-or-later (see
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). The design data of this folder is
under CC BY 4.0, as `process.yaml` states.
