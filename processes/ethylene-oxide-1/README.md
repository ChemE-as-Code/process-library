# Ethylene oxide (high purity) by direct oxidation of ethylene

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for high-purity ethylene oxide. Ethylene is oxidised with pipeline oxygen over
a promoted silver catalyst in a multitubular reactor cooled by boiling water (C2H4 + 1/2 O2 ->
EO; the total combustion of ethylene competes). A few ppmv of ethyl chloride in the cycle gas
moderate the catalyst, and methane ballast keeps the gas outside its flammable range. The
reactor feed is that of Shell's US 7 193 094 B2 Example 1: 28 mol% ethylene, 7.4 mol% oxygen,
5.2 mol% CO2 at 1870 kPa(a). Per pass 9 % of the ethylene converts, 85 % of it to ethylene oxide,
inside the EU BREF LVOC 2017's ranges for the oxygen process. The ethylene oxide is absorbed in
water and stripped; 0.15 % of the cycle gas is purged to fuel; a slip of the compressed gas
loses its CO2 in hot potassium carbonate. The stripper overhead is condensed on cooling water and
a chilled-water trim at 288 K, its light ends are scrubbed of their ethylene oxide in a small
reabsorber and go back to the loop (DESIGN.md D-019), and the ethylene oxide is distilled to 99.998 wt% and chilled to storage. A
bleed carries the glycol formed in the absorbent and the combustion water out of the loop.

`cheme process propagate` solves the whole material balance: five design specifications
(`specs:`, core ADR 0070) set the fresh ethylene for 160 kt/a, the oxygen and the methane make-up
for the reactor feed's 7.4 mol% oxygen and 28 mol% ethylene, the CO2 slip for its 5.2 mol% CO2,
and the glycol bleed for the 650 t/h lean absorbent, together with four tear streams (ADR 0060),
two conversion steps and seven component separators (`recovery:`). It writes R-101's duty on the
elements basis from ideal-gas data (ADR 0059): 43.2 MW released, 26.7 MW raised as steam on the
shell. Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats:
- Capacity 160 kt/a of ethylene oxide (20 t/h), ASSUMED.
- Per kg of ethylene oxide: 0.770 kg ethylene, 0.761 kg oxygen (inside the BREF's 0.70-0.85 and
  0.60-1.10 kg/kg), 0.015 kg methane; 0.430 kWh (1.55 GJ/t) of imported MP steam, 0.234 kWh of electricity,
  3.08 kWh to cooling water; 0.352 kg of CO2 vented (inside the BREF's 0.22-0.86 kg/kg); 35 g of
  purge to fuel gas, 21 g of crude glycols to incineration, 0.14 kg of condensate to treatment.
- The reactor's steam (4.8 GJ/t) covers the CO2 regenerator, the EO column, the bleed concentrator
  and 12.3 MW of the EO stripper's 20.9 MW reboiler; the rest, 8.6 MW, is imported. The stripper
  has a rectifying section and a reflux at 1.2 times the minimum that an activity coefficient of
  ethylene oxide in water of 6.5 gives (ASSUMED central value; the open measured 5.9 gives 0.45
  instead of 0.43 kWh/kg imported; D-015, which replaced a reboiler below its minimum
  and an import of 0.136 kWh/kg). The chilled overhead condensation and the light-ends
  reabsorber of D-019 (which made the condenser's split consistent with the measured EO-water
  equilibrium) add 0.45 MW of refrigeration power and 0.7 MW to the steam import. The steam
  balance depends on the selectivity: steam-neutral at about 80 %, a surplus below it, 0.77
  kWh/kg imported at 90 % (D-016, the BREF's 75-90 % range).
- The separators' splits, the purge, the hydrolysis share, the reflux ratio and the regeneration
  heat are ASSUMED (D-005 to D-008); no property package of core covers the loop gas or the
  ethylene oxide-water-glycol liquids, so every duty but R-101's and the lean/rich exchanger's
  comes from `scripts/balance.py` (L-1, L-2).
- Ethylene is linked to ethylene-1 and oxygen to asu-1; ethanolamines-1 now takes its ethylene
  oxide from this dataset (D-011). ethylene-glycol-1 makes its own EO in place and is unchanged.
- Hazards (D-009): ethylene oxide (toxic, carcinogenic, flammable from 3 to 100 %: its vapour can
  decompose explosively without air; runaway polymerisation on contamination), oxygen in the
  hydrocarbon loop (the mixing station, the oxygen trip), reactor runaway on loss of cooling.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with their ideal-gas data), blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, and the mixers', compressor's and absorber's outlet temperatures (D-008) |
| `scripts/selectivity_sensitivity.py` | the D-016 selectivity sensitivity (re-solves the plant on a temporary copy for 75-90 % selectivity) |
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
cheme process propagate --fill  # the feeds, the loops, R-101's and the lean/rich exchanger's duties
cheme run scripts/balance.py    # the other duties and powers (then propagate again: Q1 follows Q2 to Q4)
cheme run scripts/selectivity_sensitivity.py  # D-016 selectivity sensitivity (temporary copy; changes no file)
cheme process reactors          # R-101's extents and duty
cheme assess lca --write        # the preliminary LCI
```
