# PMMA moulding compound

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown, the BFD and PFD generated from the flowsheet. Edited by people and by coding agents
(Claude Code), checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A concept-stage plant for 60 kt/a of poly(methyl methacrylate) moulding compound (a copolymer of
95 wt% methyl methacrylate and 5 wt% methyl acrylate) by continuous bulk polymerisation: MMA from
`processes/methyl-methacrylate-1` and methyl acrylate are fed with the recycled monomer to two
stirred reactors in series (R-101 at 423 K to 45 wt% polymer, R-102 at 443 K to 65 wt%), the
solution is heated to 523 K and devolatilised in a twin-screw extruder with two vents (21 and 8
kPa(a)), the vapours are condensed (DWSIM) and recycled with a 2 wt% purge, and the melt is
strand-pelletised under water, dried and conveyed to the silos. Initiator and chain transfer agent
are consumables of the LCI only.

The feed is pure, stabilised MMA. The 95/5 polymer composition and 60 kt/a line size are
ASSUMED. Pellet finishing through silo delivery is included. Sheet manufacture is outside
the boundary. [Decision D-014](DESIGN.md) compares the design with three reported plants
and identifies the grade specifications still OPEN.

cheme-as-code solves the flowsheet: two design specifications (60 kt/a of pellets, a purge of 2 wt%
of the pellets) set the fresh monomer and the purge fraction together with the recycle's tear
stream, and the two conversion reactors write their own duties. The monomer recovery (vacuum
booster, mixer, condenser, receiver, purge splitter) is solved by DWSIM with Peng-Robinson
(`process/simulation.yaml`); the polymer-bearing steps are excluded (a lump outside the
simulation). `scripts/pmma_balance.py` re-solves the mass balance independently and gives the
heats. DESIGN.md lists the decisions and the core limits hit.

Headline numbers and their caveats:
- 1.020 kg of monomer per kg of pellets (fresh MMA 7268 kg/h and MA 382 kg/h for 7500 kg/h of
  pellets); losses are the purge (150 kg/h) and the residual monomer (about 0.3 wt%, D-007).
- Conversions and the extruder's recoveries are ASSUMED from patent examples (US 3,968,059 A,
  US 5,637,662 A); core has no rate law and no polymer-solution equilibrium (D-005, D-007, L-1, L-3).
- Electricity 0.126 kWh/kg, hot oil heat 0.067 kWh/kg (energy about 0.70 GJ/t), both ASSUMED (D-009).
- DWSIM: condenser 759 kW, vacuum booster 7.5 kW; methyl acrylate is not in DWSIM's database, so
  ethyl acetate stands in (D-012). It finds no vapour in the receiver, so the 0.02 % vent is ASSUMED.
- Runaway (hand screening, D-010): the adiabatic rise of the reactors' contents would be about
  171 K (R-101) and 109 K (R-102); the Trommsdorff effect and loss of cooling are design findings
  for basic engineering.
- The LCI is gate to gate and preliminary: MMA is linked to methyl-methacrylate-1, methyl acrylate
  to acrylate-esters-1 (its methyl case), the initiator and mercaptan to a generic organic additive (D-011).
  Dimers, oligomers and impurity build-up in the recycle are not modelled (L-4).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site, assumptions |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components (PMMA and PMA per repeat unit), the two polymerisations, blocks, steps, streams, the tear and the design specifications: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml`, `process/simulation-run.json` | the DWSIM model of the monomer recovery and its recorded run |
| `scripts/pmma_balance.py` | the independent mass balance, the reactor feed's temperature and the heats of E-101, the extruder and the pelletiser (D-006, D-008, D-009) |
| `equipment/equipment-list.yaml` | the items the PFD links to, with ASSUMED sizes |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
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
cheme validate                    # after every change
cheme check                       # engineering-step gates (--write only at sign-off)
cheme process build               # BFD and PFD from process/*.yaml
cheme process streams             # stream table with provenance, block balances
cheme process propagate --fill    # the specs, the recycle, the reactors and their duties
cheme process simulate --fill     # the monomer recovery in DWSIM (Docker)
cheme run scripts/pmma_balance.py # the independent balance and the heats core's separators do not give
cheme assess lca --write          # the preliminary LCI
```
