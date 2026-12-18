# Propylene glycol methyl ether from methanol and propylene oxide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 90 kt/a of propylene glycol methyl ether (PGME,
1-methoxy-2-propanol) from propylene oxide and methanol with dissolved sodium methoxide as the
catalyst, with dipropylene glycol methyl ether (DPGME) as co-product. Capacity and product
split follow node P3 of the TU Delft Port of Rotterdam dataset (Tan et al. 2024, CC BY 4.0,
see `NOTICE.md`); the methanol ratio, catalyst dose and column refluxes follow an open TU Delft
pre-design (FVO 3206). The flowsheet's material balance is solved by cheme-as-code, the energy
flows come from a balance script, and the LCI is generated from the flowsheet. Needs
cheme-as-code 1.17.0.

## The process

- **Reaction (R-101).** Propylene oxide (from the library's `propylene-oxide-1`), fresh and
  recycled methanol (6.1 mol per mol oxide) and a 30 wt% sodium methoxide solution react
  completely in a liquid-full multitubular reactor at 3.2 MPa(a). The cold feed takes up the
  reaction heat in the shell, so the reactor is adiabatic overall (326 to 450 K). Base
  catalysis opens the epoxide mostly at its less substituted carbon: 81.7 % of the oxide gives
  PGME, 0.8 % the 2-isomer, 12.5 % DPGME and 5.0 % TPGME (the Rotterdam node's split).
- **Methanol recovery (C-201).** A column at atmospheric pressure takes the methanol overhead
  for the recycle, with a 0.16 % purge to incineration.
- **Purification (C-301 to C-303).** Vacuum columns take PGME (99.66 wt%), an isomer cut rich in
  2-methoxy-1-propanol (to incineration) and DPGME (99.0 wt%) overhead; TPGME and the catalyst
  leave as a residue to incineration.

## Key numbers, per kg of PGME (before allocation)

| | |
|---|---|
| propylene oxide | 0.794 kg (propylene-oxide-1) |
| methanol | 0.391 kg (methanol-1) |
| sodium methoxide solution, 30 wt% | 0.0136 kg |
| steam | 1.391 kWh (5.01 GJ/t; LP 0.566, MP 0.825) |
| electricity | 0.0093 kWh |
| cooling water | 1.74 kWh removed |
| co-product | 0.126 kg DPGME (mass allocation: PGME 88.8 %) |
| wastes to incineration | 0.073 kg (isomer cut, methanol purge, residue) |

The steam is 5 % above FVO 3206's reboiler figure and 18 % below the Rotterdam node's
(DESIGN.md D-010).

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet with three design specifications and the methanol recycle; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the reactor's adiabatic outlet, the bubble points (modified UNIFAC), the column, cooler and drive duties, the comparison with the node, and the check of the split against a series model |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI with mass allocation and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | the source register, every decision and assumption (D-001 to D-010), the tool limits (L-1, L-2) and the open items |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- The product split is the Rotterdam node's, not a kinetic result: at this methanol ratio a
  series model gives far less TPGME, and FVO 3206 and US 6,846,961 B2 report more 2-isomer.
- The adiabatic outlet (450 K) is 7 K above FVO 3206's 170 degC reactor limit. The split is not
  the cause (FVO 3206's own split would give 449 K): complete conversion at 6.1 mol/mol on
  thermo's liquid heat capacities gives a 125 K rise, where FVO 3206 reports 97 K (55 to 152
  degC) at the same ratio and heat of reaction; the gap is not reconciled (DESIGN.md I-02).
- Every column is a component split with the node's shares; the refluxes are FVO 3206's (one
  assumed by analogy); the vacuum pressures, the vacuum power and the utility levels are
  assumed. No DWSIM cross-check has been run.
- Water in the feeds, light impurities, fugitive and vent losses are not modelled (exclusions
  in the LCI).

## Linking

Propylene oxide links `propylene-oxide-1` (HPPO; the Rotterdam node takes PO/TBA oxide),
methanol links `methanol-1` and the catalyst the shared 30 % sodium methoxide entry
(`lca/mappings.yaml`). No library plant consumes PGME or DPGME yet.
