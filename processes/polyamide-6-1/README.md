# Polyamide 6 by hydrolytic polymerisation of caprolactam in a VK tube

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for polyamide 6 (nylon 6) by the route the EU POL BREF (2006, section 9.2.1)
describes for fibre grades. Molten caprolactam from `caprolactam-1`, acetic acid as the chain
regulator and the recovered extract concentrate (whose water starts the chains) are fed to the top
of a VK tube at atmospheric pressure. Its top zone heats the feed to 473 K on heat-transfer oil
and boils the surplus water off through a reflux column; the reaction zones take the melt to
533 K. The melt leaves at the ring-chain equilibrium with 10 wt% monomer and cyclic oligomers, is
cast to strands and cut under water, and the chips are extracted counter-currently with hot
demineralised water and dried in a hot nitrogen loop. The extract water is concentrated in a
three-effect evaporator to 90 wt% and returned to the tube; its condensate goes back to the
extraction.

The polymer is carried per caprolactam unit with one chain-end pseudo-component per chain, a
water-initiated chain (H- and -OH ends) or an acetic-acid-capped one (CH3CO- and -OH), so the
degree of polymerisation counts every chain end (DESIGN.md D-005, core#410). `cheme process
propagate` solves the whole material balance: two design specifications (`specs:`, core ADR 0070)
set the caprolactam for 50 kt/a and the extraction's make-up water, with one tear stream (ADR
0060), a conversion step for the tube's reaction zones and five component separators
(`recovery:`). Core has no polymer component and no ring-chain equilibrium, so the tube's
conversions are hand-calculated from the melt's target composition and `scripts/balance.py`
prints them back. Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core
limits hit.

Headline numbers and their caveats:
- 50 kt/a of dry chips (6.25 t/h, ASSUMED), Mn 18 000 g/mol (ASSUMED; DP 158.7 counting every
  chain, 45 % of the chains acid-capped), 0.45 wt% extractables left and 0.06 wt% water
  (ASSUMED), no additives.
- The melt holds 8.2 wt% caprolactam and 1.8 wt% cyclic oligomers at equilibrium (the BREF: 89 to
  90 % converted; US 5 218 080 A: 8.16 wt% lactam, 9.90 wt% extractables); the chips leave the
  extractor with 12.5 wt% water (the BREF: 12 to 13 %) after 1.2 kg of water per kg (US 5 218 080 A).
- Per t of chips: 997.4 kg caprolactam (0.3 % below the BREF's 1 to 1.15 t/t for continuous PA6:
  stoichiometry plus the acid and water bound as ends, direct recovery of the whole concentrate,
  no off-grade or oligomer purge), 1.5 kg acetic acid (ASSUMED), 10 kg nitrogen (ASSUMED), 134 kg
  demineralised water.
- Energy per t: 98 kWh of power (ASSUMED specific powers), 97 kWh of heat-transfer oil to the
  tube, 558 kWh of LP steam (the evaporator 333 at an ASSUMED economy of 2.5, the dryer 116, the
  extraction water 110), 732 kWh to cooling water: 2.71 GJ/t of heat and power, far below the
  BREF's 6.5 to 7.0 GJ/t of total energy (basis not stated). The flowsheet counts process duties
  only; heater and boiler losses, heat losses, tracing of the molten lines, buildings and
  utilities are left out (DESIGN.md D-008, the dataset's `system_boundary.excluded`).
- To air: 8 g/t of caprolactam from the strand casting and cutting after the scrubber (the BREF:
  6 to 10 g/t). To wastewater treatment: 0.133 t/t of evaporator condensate purge with 0.04 wt%
  caprolactam.
- Every separation is a component split with ASSUMED or hand-calculated shares; core has no
  property package for caprolactam-water-oligomer mixtures, no solid phase and no evaporator or
  dryer duty (L-2 to L-5). The recycled oligomers (17.4 kg/t) are taken to re-equilibrate in
  the tube; the hydrolysis of the concentrate that US 5 218 080 A uses to hold the dimer is not
  in the flowsheet (D-005).
- Hazards (D-009): caprolactam vapour from the hot strands and its dust where flakes are handled
  (an irritant; NIOSH REL 1 mg/m3), the melt at 533 K and the heat-transfer oil at 573 K, caprolactam
  above its 398 K flash point in the tube and the hot lines under nitrogen blankets, nitrogen
  asphyxiation in the dryer and silos, polymer dust in the conveying.
- The LCI links the caprolactam (`caprolactam-1`, its first consumer), the acetic acid
  (`acetic-acid-1`), the nitrogen (`asu-1`) and the demineralised water (`demineralised-water-1`).
  No library plant consumes polyamide 6 yet.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (the polymer per caprolactam unit with its chain ends), blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the top zone, condensers, casting water, extraction heater, dryer, evaporator, drives and mixing temperatures core does not calculate, and the melt's composition and Mn check (D-005, D-008) |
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
cheme process propagate --fill  # the feeds, the recycles, the splits, the reaction zones' duty
cheme run scripts/balance.py    # the other duties and temperatures, the melt and Mn check
cheme process reactor-hazards   # the tube's screening
cheme assess lca --write        # the preliminary LCI
```
