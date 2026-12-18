# Propylene oxide by the HPPO route

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 100 kt/a of propylene oxide (PO) from propylene and
hydrogen peroxide over titanium silicalite (TS-1) in methanol: the HPPO route, after the
Degussa/Uhde patents US 6,878,836 B2 (reactor) and US 7,141,683 B2 (work-up). The flowsheet's
material balance is solved by cheme-as-code, the energy flows come from core and a balance
script, and the LCI is generated from the flowsheet. Needs cheme-as-code 1.13.0.

Until December 2026 this folder held a Tier 0 screening of the chlorohydrin route with lime.
The route changed with the upgrade (DESIGN.md D-001): HPPO is the newer route, makes no
co-product and has a library producer for every feed. The chlorohydrin dataset is in the git
history.

## The process

- **Reaction (R-101).** Propylene, 50 wt% hydrogen peroxide and methanol (1.85 mol propylene per
  mol H2O2, 57 wt% methanol) flow down a cooled multitubular bed of TS-1 at 2.5 MPa and 308 to
  323 K. 95.8 % of the H2O2 reacts, 90 % of it to PO (US 6,878,836 B2 Example 4); methanol and
  water open some PO to methoxypropanols and propylene glycol, and the rest of the converted H2O2
  is taken to decompose to oxygen (ASSUMED). The reactor rejects 13.7 MW through a tempered-water
  loop.
- **Pre-separation (C-101, K-101, D-102).** A pre-evaporator at 300 kPa(a) sends the propylene
  and oxygen to a compressor and an absorber on the cold methanol recycle, which return the
  propylene to the reactor; the oxygen is vented with nitrogen (8 mol% oxygen), chilled on brine
  to 268 K, to the flare. Its condensate is crude PO in methanol, its bottoms methanol, water,
  the by-products and the unreacted H2O2.
- **PO purification (C-102).** Extractive distillation with water gives 99.99 wt% PO.
- **Methanol recovery (R-301, C-301A/B).** The H2O2 left in the bottoms is decomposed; two
  methanol columns at 6 and 12 bar (US 8,134,018 B2) return 97 wt% methanol to the reactor and
  send water with the glycol ethers and glycol to biological treatment. Only the 12 bar column
  takes steam: its condenser reboils the 6 bar column, whose top vapour reboils C-101 and C-102.

## Key numbers, per kg of propylene oxide

| | |
|---|---|
| propylene | 0.750 kg (propylene-pdh-1) |
| hydrogen peroxide 50 wt% | 1.358 kg (0.679 kg H2O2; hydrogen-peroxide-1) |
| methanol make-up | 0.0196 kg (methanol-1) |
| nitrogen, extraction water | 0.357 kg (asu-1), 0.272 kg |
| MP steam | 1.762 kWh (6.34 GJ/t, heat-integrated; 5.13 kWh of LP steam before #1896) |
| electricity | 0.0804 kWh |
| cooling water | 2.98 kWh removed |
| brine -15 C | 0.0169 kWh removed (vent chillers) |
| effluent | 1.36 kg (2.4 wt% methoxypropanols, 0.9 wt% propylene glycol, 0.6 wt% methanol) |
| vent | 0.397 kg (90 wt% nitrogen, 9 wt% oxygen, 1.0 wt% propylene) |

## How it is built

| path | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet with six design specifications and two recycles; `cheme process propagate` solves it, `cheme process build` draws the BFD and PFD |
| `scripts/balance.py` | the column, condenser, compressor and pump duties and the temperatures core does not derive (modified UNIFAC), with cross-checks of the reactor duty and the plant's energy closure |
| `lca/lca.yaml`, `lca/mappings.yaml` | the preliminary gate-to-gate LCI and its links; `cheme assess lca --write` writes `lca/dataset.yaml` |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-011), the core limits (L-1 to L-5) and the open inputs |
| `equipment/equipment-list.yaml` | the items of the PFD with their duties |

## What is weak

- The reactor is one patent example's conversion and selectivity; the fate of 7 % of the H2O2
  (oxygen or hydroperoxides) is assumed, and with it the vent's nitrogen.
- Every column is a component split with assumed shares and refluxes inside the patents'
  ranges; the two-pressure methanol columns' refluxes are assumed and their heat match is a
  shortcut balance, not a rigorous column model.
- The H2O2 left after the reactor is decomposed instead of hydrogenated as in the patent.
- The vent to the flare is an LCI gap; the catalyst, the pH ammonia and fugitive losses are cut
  off or not estimated.

## Linking

Propylene links `propylene-pdh-1`, hydrogen peroxide `hydrogen-peroxide-1` (the same 50 wt%
grade), methanol `methanol-1` and nitrogen `asu-1` (`lca/mappings.yaml`). `propylene-glycol-1`
(propylene glycol by hydration of propylene oxide) links this dataset for its propylene oxide.
