# Isopropanol by direct hydration of the propylene of a C3 cut

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for isopropanol (2-propanol, IPA) from the propylene of a C3 cut and water,
after the conditions of US 4,760,203: C3H6 + H2O <=> (CH3)2CHOH on a strongly acidic
ion-exchange resin in four counterflow reactors at 150 degC and 100 bar with about 10 kg of water
per kg of cut. A high-pressure separator sends the residual gas to the fuel system; the aqueous
crude heats the reactor water and goes to a crude column that returns the water and takes an
isopropanol/water mixture just below the azeotrope overhead. An azeotropic column with
cyclohexane and a decanter dries it to 99.9 wt% isopropanol. The indirect sulfuric-acid
hydration and the acetone hydrogenation are recorded as alternatives (DESIGN.md D-001).

Plants of this product are recorded in `deployments/isopropanol.yaml`. Direct hydration is in
industrial use, and one operator states a resin catalyst of the cation-exchange route (30 kt/a,
contested by a paper of its licensor); a second plant (50 kt/a) reports a resin catalyst with
propylene recycle and about ten times this design's ether. No plant with the patent's counterflow train was
found (D-014). The boundary ends at solvent-grade isopropanol after distillation.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the feeds for 100 kt/a and the entrainer's make-up, together with
three tear streams (ADR 0060), the conversion step of the reactor train and the component
separators (`recovery:`). Needs cheme-as-code 1.17.0.

Headline numbers and their caveats:
- 100 kt/a of isopropanol (12.5 t/h, ASSUMED), 99.96 wt% with 0.04 wt% water; 97.2 % of the
  propylene converted, 99.4 % of it to isopropanol and 0.6 % to diisopropyl ether (US 4,760,203
  Example 6, ASSUMED to carry over).
- Per kg of product: 0.707 kg propylene converted (out of 0.793 kg of C3 cut, whose passing
  propylene and propane go to the fuel system), 0.307 kg demineralised water, 6.34 g cyclohexane
  make-up; 1.311 kWh LP steam, 0.0451 kWh MP steam, 1.563 kWh to cooling water, 0.0423 kWh
  electricity.
- The two columns take almost all the steam: C-101 7.32 MW, C-301 9.07 MW (the crude column's
  reflux is 1.3 times its pinch-based minimum, modified UNIFAC); no heat integration of the
  columns. The feed/effluent exchanger returns 2.14 MW to the reactor water. The LP steam
  (4.72 GJ/t) is a lower bound: both columns sit at or near their minimum energy, and a plant test
  of a pressurised azeotropic column alone (US 4,161,429) takes about 4.2 GJ/t (DESIGN.md D-012).
- A purge of 0.155 % of the circulating organic phase keeps the reactors' C6 by-products from
  building up in the entrainer loop; it sets the cyclohexane make-up (6.34 g/kg, on an ASSUMED
  C6 rate of half the patent's bound, all of it ASSUMED to reach the loop, a worst case, and an
  ASSUMED 5 wt% limit of C6 in the loop; about 12.7 g/kg at the full bound) and goes to the fuel system with the light ends (D-012). The
  ether selectivity (0.6 %) is bounded by the same patent at 0.5 to 1.0 % for the counterflow
  mode (0.709 kg/kg propylene at 1.0 %) and 7 to 8 % for co-current operation (0.763 kg/kg).
- The columns and the decanter are component splits with ASSUMED shares; there is no column
  model and no liquid-liquid model (DESIGN.md L-1 to L-4). DWSIM simulates only the cold feed of the reactors (D-011), so the
  energy balance is a script on thermo packages, not a rigorous simulation.
- The LCI subdivides the C3 cut: only the converted propylene carries a burden (linked to
  `propylene-pdh-1`); the passing propylene and the propane are outside the system (D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, tears and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary cradle-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the column duties, temperatures and powers core does not calculate (D-008) |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools,
  which come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later (`LICENSE`).
  It is public (`publication` in `process.yaml`: public, CC-BY-4.0).

## Working here

```sh
cheme validate                  # after every change
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feeds, the recycles, the splits and R101's duty
cheme run scripts/balance.py    # the column duties and temperatures, then propagate again
cheme assess lca --write        # the preliminary LCI
```
