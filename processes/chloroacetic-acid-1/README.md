# Monochloroacetic acid from acetic acid and chlorine

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core). Issue: process-library#911.

A continuous plant for monochloroacetic acid (MCA), CH3COOH + Cl2 -> ClCH2COOH + HCl:

1. Acetic acid is chlorinated in its boiling liquid at 392 K with acid chlorides as catalyst, made
   from a little acetic anhydride. The cold fresh acid washes the catalyst out of the off-gas.
2. A vacuum column returns the catalyst; water destroys the rest of it.
3. The dichloroacetic acid by-product is converted back to MCA with hydrogen on palladium.
4. Two vacuum columns take off the acetic acid (recycled) and the heavy ends (incinerated).
5. The acid is sold as a 75 wt% solution, the HCl as 32 wt% hydrochloric acid.

`cheme process propagate` solves the material balance with seven design specifications and two
tears. `scripts/balance.py` gives the temperatures and duties core does not calculate (library ADR
0027).

Headline numbers and their caveats:
- 30 kt/a of 100 % MCA (ASSUMED), 5 t/h of solution with 0.12 wt% dichloroacetic and 0.04 wt%
  acetic acid: a technical grade.
- Per kg of 100 % MCA: 0.638 kg acetic acid, 0.0136 kg acetic anhydride, 0.811 kg chlorine,
  1.6 g hydrogen, 0.263 kWh LP steam, 0.014 kWh electricity, 0.783 kWh to cooling water; 1.386 kg of
  32 wt% hydrochloric acid leaves as co-product.
- The design is optimistic: published plant figures for the same route are 0.68 to 0.70 kg
  acetic acid and 0.90 kg chlorine, and one contractor states about 2 t of steam per tonne against
  0.45 t here (DESIGN.md D-012).
- The reactors follow single patent examples; the column splits, the over-hydrogenation, the heavies
  and the catalyst life are ASSUMED.
- All burdens are on the MCA; the hydrochloric acid takes none (DESIGN.md D-011).

The route is demonstrated industrially (25 kt/a and above); its section data here come from patent
examples. Not covered: melt crystallisation (demonstrated at 10 kt/a), the trichloroethylene route
(industrial use reported, scale unverified), and di- or trichloroacetic acid as products. DESIGN.md
D-001 gives the scale of every candidate route with its source.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks, steps, streams, specifications and tears: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml` | only the energy mode of the adiabatic steps; no simulation is run (DESIGN.md D-010) |
| `process/narrative.md` | the process narrative, section by section |
| `equipment/equipment-list.yaml` | the equipment with its conditions and duties |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `scripts/balance.py` | temperatures, duties and checks (D-010) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## Linking

The feeds link to `acetic-acid-1`, `acetic-anhydride-1`, `chlor-alkali-1` and `hydrogen-1`.
`glycine-1` buys the 75 wt% solution, kg for kg.

## Licences

This folder is part of the ChemE-as-Code process library. Its data and designs are under CC BY 4.0
(`LICENSE-DATA`), its skills and scripts under AGPL-3.0-or-later (`LICENSE`).

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feeds, the recycles, the splits, Q1 and P1
cheme run scripts/balance.py    # temperatures and duties, then propagate again
cheme assess lca --write        # the preliminary LCI
```
