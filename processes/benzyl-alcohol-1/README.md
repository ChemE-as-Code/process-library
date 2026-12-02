# Benzyl alcohol by continuous hydrolysis of benzyl chloride

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown, the flowsheet as YAML from which the BFD and PFD are generated. Edited by people and
by coding agents (Claude Code), checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for reagent-grade benzyl alcohol (at least 99.8 wt%), after EP 0 064 486 A1
(Eka AB, 1982). Benzyl chloride and recycled toluene (1 kg per kg) rise through a reactor column
against a 10.9 wt% sodium carbonate solution at 418 K and 1900 kPa(a):
C6H5CH2Cl + 0.5 Na2CO3 + 0.5 H2O -> C6H5CH2OH + NaCl + 0.5 CO2, with dibenzyl ether as the
by-product. The column's bottom zone extracts the spent brine with the incoming toluene and
heats the fresh soda solution against it; cold water washes the organic phase at the top. The
CO2 is vented at a degassing tank with a chilled vent condenser. A vacuum solvent column
returns the toluene (and the unreacted chloride) to the column; a vacuum product column gives
the alcohol overhead and the dibenzyl ether residue at the bottom.

## Route and operation

Benzyl alcohol is made mainly by hydrolysis of benzyl chloride with a base, batchwise in stirred
reactors and continuously (CS 216044 B1; US 5,750,801 names the continuous alkaline processes,
EP 0 064 486 among them, as the line of development). No open source says what share of
today's output is continuous. This entry models the continuous soda process of EP 0 064 486 A1,
the only open source found with a whole plant's worked example. Benzyl chloride is bought in:
its side-chain chlorination of toluene is a multi-output process (with benzal chloride,
benzotrichloride and HCl) that belongs in its own entry, which would also supply
benzoyl-chloride-1's benzotrichloride (DESIGN.md D-001).

## How it is built

`cheme process propagate` solves the whole material balance: a design specification (`specs:`,
core ADR 0070) sets the benzyl chloride feed for 10 000 t/a, the soda ash and the water following
at the source's ratios, and a second one the toluene make-up for 1 kg of toluene per kg of
chloride, together with the recycled toluene as tear stream (ADR 0060), the conversion reactor
(99.90 % conversion, 0.55 wt% ether on the alcohol, the source's Example 1) and six component
separators (`recovery:`). It writes the reactor column's steam from the heats of reaction and
the liquids' heat capacities (ADR 0059). `scripts/balance.py` gives the columns' duties at
ASSUMED reflux ratios, the vent condenser, the pumps and the temperatures core does not derive.
Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.

Headline numbers and their caveats, per kg of benzyl alcohol:
- 1.190 kg benzyl chloride (98.3 % of theory; the source's 98.2 %), 0.548 kg soda ash, 5.96 kg
  process water, 8.1 g toluene make-up; 0.207 kg CO2 and 5.0 g toluene vented, 6.48 kg of brine
  (8.5 wt% NaCl) to wastewater treatment, 12.1 g of dibenzyl ether residue.
- 0.841 kWh of MP steam (the reactor column 0.210 from core, the two reboilers 0.631 at reflux 1,
  ASSUMED), 0.643 kWh to cooling water, 0.013 kWh to chilled water, 0.024 kWh of electricity.
  The source's pilot needed 0.955 kWh/kg; at reflux 1.5 the columns would match it within 3 %.
- The vent's toluene (about 47 g/Nm3 after the condenser) needs an end-of-pipe treatment the
  concept does not size; the LCI lists it as an emission to air (Toluene, air), which has no
  GWP factor, so it adds nothing to the carbon footprint. The vacuum pumps' exhaust may carry
  about as much again; it is an exclusion with that order of magnitude (D-006).
- The separators' splits are ASSUMED, read from the source's flows and grades (D-005 to D-008).
  All numbers rest on one pilot example of 1982.

## What changed against the Tier 0 entry

The entry was a Tier 0 manifest with a hand-written LCI dataset from the same example (PR #402).
The route, the sources and their reading are kept; the hand-written dataset is replaced by the
one derived from the flowsheet. Benzyl chloride 1.1926 -> 1.190 kg/kg, soda ash 0.551 -> 0.548,
steam 0.955 -> 0.841 kWh/kg (split by user and calculated), electricity 0.333 (core's default)
-> 0.024 kWh/kg (the plant's drives); toluene make-up, cooling and chilled water and the vent's
toluene are now counted. The effluent's salt (0.549 kg NaCl, 0.050 kg Na2CO3 per kg) moved from
an emission to water to an emission exclusion: the brine goes to the site's wastewater
treatment, a treatment without recovery that stays in the system as a technosphere exchange
(docs/system-model.md, section 3), and the wastewater proxy counts it by mass, not by its
salt. DESIGN.md D-011 has the full table.

## Linking

The product has the registry slug `benzyl-alcohol`, key `product:BA` in `lca/dataset.yaml`. Soda
ash links to `soda-ash-1`, the toluene make-up to `btx-1` (`lca/mappings.yaml`). Benzyl chloride
is a reported gap: no library process makes it yet. `benzyl-chloroformate-1` consumes benzyl
alcohol and links this entry's product (its `lca/mappings.yaml`).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml` | equipment list (piping and instrument lists empty at concept) |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `scripts/balance.py` | the duties, powers and temperatures core does not calculate (D-009) |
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
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feeds, the toluene loop and the reactor column's steam
cheme run scripts/balance.py    # the other duties, powers and temperatures (then propagate again)
cheme assess lca --write        # the preliminary LCI
```
