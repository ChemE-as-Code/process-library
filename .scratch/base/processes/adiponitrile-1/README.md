# Adiponitrile

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for adiponitrile (ADN), the precursor of hexamethylenediamine and so of
polyamide 66, by the electrohydrodimerisation (EHD) of acrylonitrile that US 4 789 442 A (Asahi
Kasei) and US 3 898 140 A (Monsanto) describe: an emulsion of acrylonitrile in an aqueous
potassium phosphate electrolyte with a quaternary ammonium salt circulates through undivided
cells with lead-alloy cathodes and steel anodes at 328 K and 2 kA/m2, 2 CH2=CHCN + H2O ->
NC(CH2)4CN + 1/2 O2. The anode gas (oxygen with hydrogen and nitrile vapour) is diluted with
nitrogen to the thermal oxidiser; the organic phase is decanted and distilled: acrylonitrile,
propionitrile and water off under vacuum, the acrylonitrile recovered and returned to the cells,
adiponitrile distilled at 3 kPa(a) from the trimer.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the acrylonitrile for 100 kt/a, the water make-up for the organic
phase's 12 wt% water and the nitrogen for 8 mol% oxygen in the off-gas, together with the
acrylonitrile recycle's tear (ADR 0060), the cell section as a conversion step with
selectivities and five component separators. `cheme process cell` gives the cells' Faraday
balance from `process/cells.yaml`: 379 cells at 20.0 kA and 4.0 V, 30.35 MW DC, 26.9 MW of heat.
Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.

Acrylonitrile comes from `acrylonitrile-1`, nitrogen from `asu-1`; the product feeds
`hexamethylenediamine-1` (and through it `polyamide-66-1`).

Headline numbers and their caveats:
- Per kg of adiponitrile: 1.146 kg acrylonitrile (85.8 % of it ends as product; the
  stoichiometric floor is 0.981 kg), 0.326 kg demineralised water, 1.82 kg nitrogen; 2.63 kWh
  of electricity (2.50 kWh for the cells), 0.64 kWh of HP and 0.57 kWh of LP steam, 3.55 kWh to
  cooling water; 0.109 kg electrolyte purge, 0.105 kg propionitrile cut and 0.067 kg residue to
  treatment, 2.0 kg of diluted off-gas.
- The cells' 89 % yield to adiponitrile, their conditions and the organic phase are
  US 4 789 442 A's; the voltage (4.0 V) is ASSUMED inside US 3 898 140 A's 3.8-4.6 V; the split
  of the other 11 % between propionitrile and the trimer is ASSUMED (D-004).
- The undiluted anode gas is flammable (94.5 mol% oxygen with 2.7 % acrylonitrile and 1.9 %
  hydrogen). The modelled dilution to 8 mol% oxygen (1.82 kg of nitrogen per kg of product) makes
  the off-gas fuel-lean, not inert: inerting the separator's gas space needs an oxygen setpoint
  below the mixture's limiting oxygen concentration with the NFPA 69 margin, likely 3 mol% or
  less with hydrogen present, and more nitrogen. The setpoint, with oxygen and hydrogen analyser
  trips, is the main open input (D-006, D-009).
- Butadiene hydrocyanation (Ni phosphite, HCN) is the rejected alternative: no open process data
  read, and the library's HCN (an acrylonitrile-1 co-product) is a tenth of what it would need
  (D-001).
- The separators' splits, the purge, the reflux ratios and the circulation's pressure drop are
  ASSUMED (D-005 to D-008); no property package of core covers these liquids, so every duty but
  the cells' comes from `scripts/balance.py` (L-1, L-2).
- The LCI leaves the off-gas's oxidation, the incineration of the cuts, the electrolyte salts and
  the cathodes' lead (about 17 t/a from US 4 789 442 A's cathode corrosion) as gaps (D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/cells.yaml` | the cells: reactions, half-reactions, current, area, voltage, current efficiencies (`cheme process cell`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the cells' current, the rectifiers, the emulsion circulation and the column duties (D-008) |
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
cheme process propagate --fill  # the feeds and the acrylonitrile loop
cheme process cell              # the cells' power and heat (P2, Q2)
cheme run scripts/balance.py    # the other duties and powers
cheme assess lca --write        # the preliminary LCI
```
