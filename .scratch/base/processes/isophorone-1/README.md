# Isophorone by liquid-phase self-condensation of acetone

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 40 kt/a of isophorone (3,5,5-trimethylcyclohex-2-en-1-one)
from acetone with dissolved potassium hydroxide, built only from open sources (patents and
open-source property packages). The flowsheet's material balance is solved by cheme-as-code, the
energy flows come from a balance script, and the LCI is generated from the flowsheet. Needs
cheme-as-code 1.14.0.

## The process

- **Condensation (R-101).** Acetone with about 20 wt% water and 0.06 wt% KOH is heated to
  442 K and reacts adiabatically to 493 K at 5.0 MPa(a). 28 % of the acetone reacts per pass, of
  it 78 % to isophorone, 9 % to mesityl oxide and 13 % to higher condensates (the 220 degC
  example of DE 1 095 818); recycled mesityl oxide takes up a third acetone in the same vessel.
- **Acetone recovery (C-101).** The unconverted acetone, the mesityl oxide and most of the water
  go back to the reactor.
- **Hydrolysis (R-201, V-201).** The bottoms meet the vapour of the wastewater column at about
  510 K and 3.6 MPa(a); a fifth of the higher condensates split back to acetone. The hydrolysate
  is cooled and decanted (the scheme of Evonik's US 8,889,914 B2 and US 8,884,066 B2).
- **Purification (C-301, C-302).** A light-ends column returns acetone and water to the reactor;
  a vacuum column gives isophorone of 99.96 wt% and a residue to incineration (0.12 kg/kg, as
  US 9,035,102 B2).
- **Wastewater (C-401, F-401).** The aqueous phase is distilled at 3.7 MPa(a): all the isophorone
  and 75 % of the water go as vapour to the hydrolysis; flashing the bottoms returns a further
  quarter of their water to the reactor; the rest, with the spent KOH, is the wastewater.

## Key numbers, per kg of isophorone

| | |
|---|---|
| acetone | 1.418 kg (88.9 % of the stoichiometric 1.261 kg; acetone-1) |
| KOH | 3.7 g |
| MP steam | 2.11 kWh (feed heater and the acetone column) |
| HP steam | 1.24 kWh (light-ends, isophorone and wastewater columns); 12.1 GJ/t of steam in all, without heat integration |
| electricity | 0.026 kWh |
| cooling water | 3.63 kWh removed |
| wastes | 0.121 kg residue to incineration, 0.301 kg alkaline wastewater to treatment |

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet with two design specifications and two recycles; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the reactor's adiabatic inlet, the bubble points (modified UNIFAC), the two-phase hydrolysis, the flash, the column, cooler and drive duties, and the plant's energy closure |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-013), the core limits and the open inputs |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- The per-pass conversion and yields come from one 1960 patent example (NaOH, taken for KOH);
  the adiabatic bed runs from 442 to 493 K, so the residence time is unknown; the conversion of
  recycled mesityl oxide, every split and every reflux are assumed.
- The higher condensates are one lumped C12H18O compound with an isomer's properties; the
  hydrolysis returns them as acetone only.
- The steam (12.1 GJ/t) has no open plant figure to compare with and counts no heat integration:
  an upper figure, not a design value (pairing the hydrolysate cooler with the wastewater column's
  reboiler is the first step).
- All the recycled mesityl oxide is assumed to become isophorone; each 10 % lost to higher
  condensates instead costs about 0.9 % more acetone.
- The neutralisation of the organic phase and of the wastewater, the organics in the real
  wastewater and the residue's incineration are not in the LCI (a gap or exclusions).
- The vapour-phase route over solid bases is not covered.

## Linking

Acetone links `acetone-1` (`lca/mappings.yaml`). No library plant consumes isophorone yet
(isophorone nitrile, isophorone diamine and diisocyanate would).
