# Acrylate esters

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for the acrylate esters, one plant with one case per ester: n-butyl acrylate
(the base case, 9.9 t/h, 79 kt/a), methyl acrylate, ethyl acrylate and 2-ethylhexyl acrylate.
Glacial acrylic acid (`acrylic-acid-1`) and the case's alcohol (`methanol-1`, `ethanol-1`,
`2-ethylhexanol-1`; n-butanol of `oxo-butanols-1`) are esterified in a
fixed bed of strongly acidic resin at 353 K with the acid in excess (US 4 464 229 A). A dehydration
column takes the ester, water and alcohol overhead and returns the acid and the heavies to the bed;
a decanter, an alcohol recovery column, a light-ends column and a rectifier give the ester at
99.95 wt% or more with 15 ppm MEHQ, and a thin-film evaporator purges the heavy ends.

The bed is a conversion step of core, the columns, decanter and evaporator are component
splits (`recovery:`), the two loops are tears that propagate converges, and each alcohol feed
is set by a design specification. An independent script (`scripts/ester_balance.py`) gives the
inhibitor feeds and the duties no core model gives. DESIGN.md lists the sources, every decision
and the core limits hit.

Headline numbers and their caveats:
- Industrial evidence (DESIGN.md D-015, `deployments/acrylate-esters.yaml`): the resin bed is likely
  but not stated for the methyl and ethyl acrylate plants found; the n-butyl and 2-ethylhexyl
  acrylate plants whose catalyst is clearly documented use a dissolved acid instead. Units shared by
  two esters are documented (methyl/ethyl, n-butyl/2-ethylhexyl); one plant for all four is ASSUMED.
- 0.575 kg of acrylic acid and 0.579 kg of n-butanol per kg of n-butyl acrylate; the yield of
  acid to ester is 97.7 % (butyl), 97.4 % (methyl), 97.6 % (ethyl) and 97.5 % (2-ethylhexyl),
  against 96.6 to 97.8 % in the patents' examples. The by-products are lumped as the acrylic acid
  dimer, its fraction calibrated to those yields (D-005): not an independent result.
- Steam heat 0.84 kWh and cooling duty 0.87 kWh per kg of n-butyl acrylate (butyl case), from
  pure-component data without heats of mixing and with ASSUMED reflux ratios (D-010).
- The per-pass conversions and every separator recovery are ASSUMED (D-004, D-006 to D-008); no
  VLE or kinetic model was used, and the steps run as splits, not as simulated columns (DWSIM
  covers the bed's feed preheater only, L-5).
- Hazards: acrylates polymerise exothermically without inhibitor and oxygen; the esters are
  flammable and irritant, methyl acrylate the most volatile (not studied at this stage).
- Cradle-to-gate LCI per kg of ester for each case (`lca/lca.yaml`, `lca/datasets/`); inputs are
  linked to the library's producers. Each case dataset names its own ester (process.yaml `case:`, library
  ADR 0061, DESIGN.md L-6).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with their ideal-gas data), blocks, steps, streams per case and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml` | the DWSIM scope (the feed preheater); everything else excluded |
| `equipment/equipment-list.yaml` | the equipment of the PFD with its duties |
| `lca/` | the cradle-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`, and per case with `--case`) |
| `pac/`, `plant.pac.yaml` | the shared plant-format documents derived by `cheme migrate --to plant-formats` |
| `checks/checks.yaml` | engineering-step gates; `checks/status.json` their result at the last stage sign-off |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/` | `ester_balance.py`: the inhibitor feeds and the duties core's models do not give |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |
