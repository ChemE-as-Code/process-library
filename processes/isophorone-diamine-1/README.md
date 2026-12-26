# Isophorone diamine

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous plant for isophorone diamine (IPDA), the diamine of epoxy hardeners and of isophorone
diisocyanate, at 20 kt/a (ASSUMED):

1. Hydrogen cyanide adds to excess isophorone over sodium methoxide at 150 C and gives isophorone
   nitrile (US 5 254 711 A). The base is neutralised, the excess isophorone distilled off and
   recycled, and the nitrile distilled.
2. The nitrile reacts with excess liquid ammonia to the imine, which is hydrogenated over cobalt
   at 23 MPa (US 8 884 063 B2). Hydrogen and ammonia are recovered and recycled; two vacuum
   columns take off the water and low boilers and distil the diamine (US 10 343 975 B2,
   US 12 829 525 B2).

**Hazards.** The plant handles liquid hydrogen cyanide, ammonia, and hydrogen at 23 MPa. Cyanide
forms again in the ammonia stage, so the waste water holds about 300 ppm(wt) of it and must be
treated. DESIGN.md D-011 says what is covered and what is not. No safety study exists.

## Headline numbers, per kg of diamine

| | amount | stoichiometric minimum |
|---|---|---|
| isophorone | 0.839 kg | 0.812 kg |
| hydrogen cyanide (100 %) | 0.169 kg | 0.159 kg |
| ammonia | 0.108 kg | 0.100 kg |
| hydrogen (99.9 mol%) | 0.0381 kg | 0.0355 kg |
| HP steam | 1.71 kWh | |
| heat from thermal oil | 0.114 kWh, from 0.131 kWh of natural gas (LHV) | |
| cooling water | 2.39 kWh | |
| electricity (shaft power) | 0.163 kWh | |
| waste water | 0.134 kg | |
| organic wastes to incineration | 49 g | |

Product: 99.85 wt% diamine, one component for the cis/trans mixture (72:28 in the source).

## What to be careful with

- The two yields (96.5 % on hydrogen cyanide, 98.0 % on the nitrile) come from laboratory examples
  in patents. The shares of the minor by-products and every separator split are ASSUMED.
- Heats of reaction and most properties are estimates (D-008, D-009).
- The nitrile column's residue boils at 529 K and needs thermal oil from a gas-fired heater. That is
  56 K above the sump temperature a patent recommends; its thermal stability is not known (D-004, I-09).
- The heat of the two diamine columns, 0.60 kWh/kg, is inside a patent's range, but it rests on
  19 wt% of water ASSUMED in the organic reflux; dry, it would be 0.48 kWh/kg (D-009, I-03).
- The ammonia left in the crude diamine rests on an estimated Henry's constant (D-006, I-07).
- C-203's overhead does not condense completely at 11 kPa(a): 43 kg/h, with 65 % of its ammonia and
  92 % of its hydrogen cyanide, go through a vacuum pump into the decanter (D-007, I-08).
- DWSIM simulates only the hydrogen loop and its compressors (D-010).
- The LCI is preliminary: both catalysts are gaps, fugitive emissions are not estimated.

## Files

| path | what |
|---|---|
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, steps, streams, specifications and recycles: the source of the BFD and PFD (`process/*.xml`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model of the hydrogen loop and its recorded run |
| `scripts/balance.py` | high-pressure flash, adiabatic temperatures, column duties, minimum reflux, plant energy balance |
| `equipment/equipment-list.yaml` | equipment of the PFD |
| `lca/` | the preliminary LCI (`lca.yaml`, `mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with the source register, change log, stage definitions |

The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core) (1.17.0 or later).
The skills in `.claude/skills/` are not in git: run `cheme skills update` once after cloning.
Data and designs are under CC BY 4.0, skills and scripts under AGPL-3.0-or-later.

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates
cheme process propagate --fill  # the material balance, recycles, R-101's duty, the machines
cheme run scripts/balance.py    # the other duties and temperatures; copy them, then propagate again
cheme process simulate --fill   # the DWSIM run
cheme process build             # BFD and PFD
cheme assess lca --write        # the preliminary LCI
```
