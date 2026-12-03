# Propylene glycol by non-catalytic hydration of propylene oxide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 80 kt/a of propylene glycol (1,2-propanediol, MPG) from
propylene oxide and water without catalyst, with dipropylene glycol (DPG) and tripropylene
glycol (TPG) as co-products. The flowsheet's material balance is solved by cheme-as-code, the
energy flows come from a balance script, and the LCI is generated from the flowsheet. Needs
cheme-as-code 1.13.0.

## The process

- **Hydration (R-101).** Propylene oxide (from the library's `propylene-oxide-1`) is mixed with
  15 mol of water per mol, heated to 423 K and reacts completely in an adiabatic tubular reactor
  at 3.0 to 3.3 MPa(a), leaving at 491 K. The glycols take up further oxide in series, so the
  excess water decides the split: 90.5 wt% MPG, 9.0 wt% DPG, 0.5 wt% TPG and heavier, from a
  consecutive-reaction model fitted to an open patent example (EP 2 108 639 A1).
- **Water removal (EV-201, C-201).** A four-effect evaporator (700 to 40 kPa(a)) takes the water
  down to 15 wt%, using the reactor's heat in its first effect; a vacuum drying column takes the
  rest. The water returns to the reactor with a 0.5 % bleed.
- **Glycol columns (C-301 to C-303).** Vacuum columns give MPG (10 kPa(a), 99.85 wt%), DPG and
  TPG and a small heavy-glycol residue to incineration.

## Key numbers, per kg of MPG (before allocation)

| | |
|---|---|
| propylene oxide | 0.854 kg (propylene-oxide-1) |
| make-up water | 0.270 kg |
| MP steam | 1.241 kWh (4.47 GJ/t; feed heater and water removal 0.795, MPG column 0.421) |
| electricity | 0.020 kWh |
| cooling water | 1.60 kWh removed |
| co-products | 0.100 kg DPG, 0.0054 kg TPG (mass allocation: MPG 90.5 %) |
| wastes | 0.019 kg bleed to treatment, 0.28 g residue to incineration |

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet with two design specifications and the water recycle; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the glycol split against the water ratio, the reactor's adiabatic outlet, the bubble points (modified UNIFAC), the evaporator on its steam economy, the column, cooler and drive duties |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI with mass allocation and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-012), the core limits (L-1 to L-5) and the open inputs |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- The glycol split rests on one relative rate fitted to one open patent example; the
  conversion is assumed complete and the residence time is not sized.
- The evaporator's steam rests on a general steam economy (four effects at 0.8 kg of water per
  kg of steam each, after the EU Food, Drink and Milk BREF), not a glycol plant's; every column
  is a component split with assumed refluxes. No open plant figure for the steam was found; the
  dataset states the range and what is left out.
- The light by-products of the hydration, the residue's incineration and fugitive losses are
  not counted (gaps or exclusions in the LCI).

## Linking

Propylene oxide links `propylene-oxide-1` (`lca/mappings.yaml`). No library plant consumes
propylene glycol yet; `propylene-oxide-1` makes a little of it as a by-product in its effluent,
which it does not recover.
