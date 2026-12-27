# Propylene by propane dehydrogenation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 480 kt/a of polymer-grade propylene from propane by
catalytic dehydrogenation in moving-bed reactors with continuous catalyst regeneration: the
Oleflex type, described generically from open sources (the licensor's published white paper and
datasheet, two UOP patents, an open review and one published design inventory). No licensor
design data are used. The flowsheet's material balance, including the equilibrium-limited
conversion, is solved by cheme-as-code; the energy flows come from core and a balance script; the
LCI is generated from the flowsheet. Needs cheme-as-code 1.13.0.

Until December 2026 this folder held a Tier 1 dataset from one published design (the Ceyhan
PDH-PP project's LCA report), with the hydrogen burnt on site. The upgrade keeps the product key
`product:propylene` (kg, polymer grade) that the library's propylene consumers link, and exports
the hydrogen as a co-product (DESIGN.md D-001, D-011).

## The process

- **Reaction section.** Fresh and recycled propane and the hydrogen-rich recycle gas (0.40 mol
  hydrogen per mol hydrocarbon, US 10,843,984 B2) are vaporised and heated in the combined feed
  exchanger and pass a charge heater and four radial-flow moving beds of platinum-tin on alumina
  with three interheaters. C3H8 <=> C3H6 + H2 is limited by its equilibrium: core solves it at
  the last bed's outlet, 873 K and 150 kPa(a), with an approach of -10 K, and 31 % of the propane
  is converted per pass, 90 % of it to propylene. Cracking, hydrogenolysis and coke make the rest
  (ASSUMED split).
- **Regeneration.** The catalyst flows down through the reactors and on to a regenerator, where
  the coke burns off with air; the vent is cooled and scrubbed.
- **Product recovery.** The effluent is cooled, compressed in three stages to 1.3 MPa(a), dried
  and chilled in a cold box. Part of the hydrogen-rich gas returns to the reactors; a PSA
  recovers 88 % of the hydrogen in the rest for export.
- **Fractionation.** A deethaniser (100 equilibrium stages, reflux 19 per mol of its vapour
  distillate, checked stage by stage) sends the C2s to the fuel gas; a heat-pumped propane-propylene
  splitter (175 equilibrium stages, reflux 20.5, checked stage by stage) makes 99.6 mol%
  propylene and returns the propane to the reactors.
- **Heaters.** The PSA tail gas and the deethaniser off-gas fire the heaters. The reactors need 68
  % of that heat; the convection sections raise steam for the deethaniser and HP steam for export
  with the rest.

## Key numbers, per t of propylene

| | |
|---|---|
| propane | 1188 kg (yield 0.842 kg/kg; the Ceyhan design's two figures give 0.822 to 0.863, the licensor 0.85) |
| hydrogen exported | 39.8 kg (PSA) |
| electricity | 862 kWh (effluent compressor 357, cold box refrigeration 228, splitter heat pump 209, deethaniser condenser refrigeration 55); the Ceyhan design's PDH unit 847 kWh |
| fired heat | 7.46 GJ (LHV) of the plant's own fuel gas, no natural gas |
| HP steam exported | 209 kWh |
| cooling water | 1731 kWh removed |
| fossil CO2 | 419 kg (heaters 414, regenerator 6), before allocation |
| allocation by energy | propylene 89.2 %, hydrogen 9.3 %, steam 1.5 % |

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet with four design specifications, two recycles, an equilibrium step and conversion steps; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the dehydrogenation heat, the exchanger, compressor, refrigeration and heat-pump duties and the temperatures core does not derive (ideal-gas enthalpies, Raoult's law), with cross-checks of core's duties and the equilibrium |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI, its allocation and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-015), the core limits (L-1 to L-7) and the open inputs |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- The by-product split and the coke make are assumed, set for the 90 % selectivity of an open
  review; the per-pass conversion follows from an assumed outlet temperature, pressure and
  approach to equilibrium. No kinetics and no bed-by-bed profile.
- The cold box, PSA, deethaniser and splitter are component splits. The two columns are checked
  stage by stage with Peng-Robinson in our own scripts, and the deethaniser's duties come from
  that check. The other duties rest on Raoult's law and ideal-gas enthalpies, and the
  refrigeration and heat-pump powers on assumed efficiencies.
- The feed is pure propane: no depropaniser, no selective hydrogenation, no C4+.
- Heater emissions other than CO2, the sulfur of the DMDS injection and the regenerator's
  chloride are not quantified; propane, the catalyst, alumina, DMDS and phosphate are LCI gaps.

## Linking

acrylic-acid-1, acrylonitrile-1, 2-ethylhexanol-1 and propylene-oxide-1 link their propylene to
this entry's `lca/dataset.yaml`, `product:propylene` (their `lca/mappings.yaml`). polypropylene-1
and cumene-1 name it a candidate supplier. Caustic soda and chlorine link `chlor-alkali-1`
(`lca/mappings.yaml`); propane has no library producer yet.
