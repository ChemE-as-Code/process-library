# Ammonium hydroxide (aqueous ammonia, 25 wt% NH3) by absorbing liquid ammonia in water

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for aqueous ammonia at 25.0 wt% NH3, the solution sold as "ammonium
hydroxide" (a solution of NH3 in water, not a pure NH4OH fluid). Refrigerated liquid ammonia
from `ammonia-1` (240 K) is pumped into an in-line absorber: a nozzle and static mixer in a
circulating stream of cooled product under 400 kPa(a), where it flashes and dissolves
completely, as US 4 752 452 mixes liquid ammonia and water under pressure. A plate cooler on
cooling water removes the heat of solution; half of the cooled solution circulates, the other
half goes to a low-pressure storage tank. The tank breathes its vapour (71 mol% NH3) to a packed
scrubber that takes the whole make-up of demineralised water and returns the ammonia to the
absorber.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the ammonia for 20 kt/a, the water for 25.0 wt% NH3 and the air the
tank breathes in, together with two tear streams (ADR 0060). Needs cheme-as-code 1.13.0.
DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats:
- 20 kt/a of solution (2.5 t/h, ASSUMED), 25.0 wt% NH3 at 303 K. The grade boils at 37.2 degC at
  atmospheric pressure, so it keeps in a low-pressure tank; 28 and 30 wt% boil at 31.4 and
  27.7 degC.
- Per t of product: 0.2501 t ammonia, 0.7500 t demineralised water, 22.1 kWh to cooling water,
  0.46 kWh electricity, 22.1 g of methane (dissolved in ammonia-1's product) and about 0.04 mg
  of ammonia to air.
- Phase equilibrium: Tillner-Roth and Friend's equation of state (IAPWS G4-01) in teqp,
  within 3 % of the ICSC's vapour pressure and 1 K of its boiling points. Heat of solution: the
  NBS tables, -32.31 kJ/mol NH3 at the product's strength; the refrigerated feed takes up 79 %
  of it as it warms and evaporates, the cooler the rest (55.3 kW).
- Core has no heat of solution for a continuous step and no property package for liquid
  ammonia-water: the cooler's duty, the temperatures and the tank's and scrubber's splits come
  from `scripts/balance.py` (L-1 to L-3).
- Upgraded from a Tier 0 dilution dataset: the cooling falls from 26.0 to 22.1 kWh/t (fitted
  heat of solution +1.3, product at 30 instead of 25 degC -5.7), the electricity from 0.62 to
  0.46 kWh/t, and the vent's methane is new (DESIGN.md D-010). `power-generation-1`'s SCR reagent
  now links this product.
- Hazards: toxic release, the storage's bubble temperature (37.2 degC at the atmosphere's
  pressure), loss of cooling or of water, the 240 K feed (D-009).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml` | components, blocks, steps, streams, design specifications and tears: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the cooler's duty, the temperatures, the pumps and the separators' shares core does not calculate (D-005 to D-008) |
| `scripts/vle_basis.py` | the phase-equilibrium values and their checks (Tillner-Roth and Friend in teqp, run outside core's environment) |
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
cheme process propagate --fill  # the feeds, the recycles and the splits
cheme run scripts/balance.py    # the shares, temperatures and duties, then propagate again
cheme assess lca --write        # the preliminary LCI
# the phase-equilibrium basis (teqp is not in core's environment):
uv run --no-project --python 3.12 --with teqp==0.23.2 --with numpy --with scipy \
    --with coolprop==8.0.0 python scripts/vle_basis.py
```
