# Neopentyl glycol

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: decisions and progress as Markdown, the flowsheet and
lists as YAML. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core). Built only from open sources
(patents, an open-access review, PubChem, the NIST WebBook, an OECD SIDS report).

A continuous neopentyl glycol (2,2-dimethyl-1,3-propanediol) plant after Eastman's
US 4 855 515 A. Isobutyraldehyde and formalin add over triethylamine at 363 K,
(CH3)2CHCHO + HCHO -> HOCH2C(CH3)2CHO; the unreacted aldehyde and the free amine are stripped
and recycled. The hydroxypivaldehyde is hydrogenated over manganese-promoted copper chromite in
two trickle beds at 433-443 K and 3.6 MPa, HOCH2C(CH3)2CHO + H2 -> HOCH2C(CH3)2CH2OH. Caustic
soda splits the amine formate (from the crossed Cannizzaro side reaction) and saponifies the
Tishchenko ester; the amine is recovered and recycled, water, methanol and isobutanol are taken
off, the glycol is evaporated off the sodium salts and distilled under vacuum.

`cheme process propagate` solves the whole material balance: five design specifications
(`specs:`, core ADR 0070) set the isobutyraldehyde, formalin, amine, hydrogen and caustic feeds,
together with three tear streams (ADR 0060), the conversion steps and six component separators
(`recovery:`). Needs cheme-as-code 1.14.0. DESIGN.md lists the sources, every assumption, the
core features used and the limits hit.

Headline numbers and their caveats:
- Per kg of neopentyl glycol: 0.783 kg isobutyraldehyde, 0.674 kg formalin 50 wt%, 0.0235 kg
  hydrogen, 0.032 kg caustic soda 50 wt%, 0.36 g triethylamine; 0.089 kg methanol-isobutanol cut
  to fuel, 0.061 kg salt residue and 0.012 kg heavies to incineration, 0.350 kg effluent;
  0.959 kWh MP steam, 0.055 kWh LP steam, 1.32 kWh to cooling water, 0.016 kWh electricity.
- The per-pass conversions are fitted so that the plant reproduces the patent's overall yields
  (NPG formed 90.5 % on isobutyraldehyde against 90.6 %, 87.6 % on formaldehyde against 87 %);
  they are not predicted. The separators' splits, the hydrogen rate and the purge are ASSUMED.
- No property package of core covers these liquids: every duty comes from `scripts/balance.py`
  on formation enthalpies (estimates for hydroxypivaldehyde, the glycol and the ester) and
  constant heat capacities; the columns are component splits.
- The aldol is screened by `cheme process reactor-hazards`: a cooling failure boils the
  isobutyraldehyde (D-008).
- The crossed Cannizzaro variant (stoichiometric base, formate co-product) is described in
  DESIGN.md D-001 but not modelled.
- The LCI is single-product; the triethylamine, the salt residue, the heavies, the light cut
  and the purge are gaps; the copper chromite's replacement is a bounding guess, also a gap (D-010).
- Hazards (D-008): the aldol's cooling, the caustic spent before the hot columns (NPG decomposes
  in strong base above 120 C), and the chromium(VI) of copper chromite catalysts.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components, blocks, steps, streams, design specifications, tears, reactions and R201's energy mode: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions and sources, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the mixers' and the machines' outlet temperatures (D-009) |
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
cheme process propagate --fill  # the feeds, the loops and the recycles
cheme run scripts/balance.py    # the duties, powers and mixer temperatures (copy them into the flowsheet)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process reactor-hazards   # thermal screening of the reactors
cheme assess lca --write        # the preliminary LCI
```
