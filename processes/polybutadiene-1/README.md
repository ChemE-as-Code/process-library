# High-cis polybutadiene rubber by neodymium solution polymerisation in hexane

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for high-cis polybutadiene rubber (BR), 60 kt/a of bales (issue #809).
The polymer plant ends at dried bales of high-cis-1,4 BR. Tyre manufacture is outside the
boundary. The capacity is ASSUMED. [D-016](DESIGN.md#d-016-commercial-evidence-and-product-boundary-2026-12-31)
compares the design with commercial grades and plant capacities.

1,3-Butadiene from `butadiene-1` is polymerised in n-hexane (15 wt% monomer) with a neodymium
Ziegler-Natta catalyst to 98 % conversion per pass; short-stop water and a phenolic antioxidant
are mixed into the polymer solution, which is coagulated and steam-stripped (3 kg live steam per
kg of butadiene). The overhead is condensed, the water decanted, the hexane dried over a molecular
sieve and the butadiene taken off in a column; the dry hexane and the butadiene return to the
reactor feed. The crumb is dewatered, dried in hot air and baled.

How it is solved:
- `cheme process propagate` closes the mass balance: two design specifications (60 kt/a of
  bales, 15 wt% butadiene in the reactor feed), one tear (the reactor feed S7), a conversion step
  and component separators (`recovery:`, ASSUMED shares, each with its source).
- `cheme process simulate` runs DWSIM 9.0.5 with Peng-Robinson on the polymer-free recovery
  section (feed pump, overhead condenser, decanter and sieve dryer as specified splits, column
  feed pump and preheater, shortcut monomer column, solvent cooler). Peng-Robinson is not
  qualified for this system and does not predict water-hexane LLE (DESIGN.md D-012). The polymer
  (carried per C4H6 unit) cannot enter DWSIM; the reactor, stabiliser mixer, stripper,
  dewatering, dryer, baler and the waste water header are propagated, their duties ASSUMED.

Headline numbers and their caveats:
- Per kg of bales: 0.996 kg butadiene (the stoichiometry with full recycle; real plants use about
  1.05, the LBNL report's figure), 4.0 g hexane, 3.0 g antioxidant, 20 g short-stop water, 2.99 kg
  live steam, 0.505 kWh LP steam heat, 0.132 kWh electricity, 1.56 kWh to cooling water, 2.88 kg
  waste water, 0.14 kg dryer vent (2.1 g hexane to air).
- Energy 10.3 GJ/t including the live steam's heat (LBNL's two estimates are 12.8 and 25.9 GJ/t,
  boundary unstated), no heat integration (L-3).
- Catalyst as consumables per year: 59 t neodymium versatate, 229 t DIBAH, 22 t EASC (ASSUMED
  doses); the neodymium and chloride components are LCI gaps.
- Not modelled: molar mass, cis content, Mooney viscosity, fugitive and off-spec losses (DESIGN.md
  limitations).
- The LCI links the butadiene (`butadiene-1`) and the short-stop water
  (`demineralised-water-1`); steam, electricity, cooling water, waste water, hexane and the
  antioxidant use the shared entries. No library plant consumes BR yet.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets (BFD, PFD) |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml`, `process/simulation.yaml` | components, the polymerisation, blocks, steps and streams, the DWSIM scope |
| `process/BFD.xml`, `process/PFD.xml` | generated diagrams (`cheme process build`) |
| `equipment/equipment-list.yaml` | 14 items with ASSUMED design data |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |

## How this repository works

- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once
  (`uv tool install git+https://github.com/ChemE-as-Code/core.git`); DWSIM runs in the Docker image
  `cheme-dwsim:9.0.5`.
- **Licences.** Data and designs are under CC BY 4.0 (`LICENSE-DATA`); scripts under
  AGPL-3.0-or-later. The entry is public (`publication` in `process.yaml`).

## Working here

```sh
cheme validate                  # after every change
cheme process propagate --fill  # the feeds, the recycle and the splits
cheme process simulate --fill   # DWSIM for the recovery section
cheme process build             # BFD and PFD from process/*.yaml
cheme assess lca --write        # the LCI files (never edit them by hand)
```
