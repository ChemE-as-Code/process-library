# Bottle-grade polyethylene terephthalate by continuous PTA polycondensation and SSP

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for bottle-grade PET resin from purified terephthalic acid (PTA) and
monoethylene glycol (MEG), the route the POL BREF (2007, chapter 10), US 4 609 721 A and the
PBL/TNO MIDDEN report on the Dutch bottle-grade PET industry describe. PTA with 2.6 wt%
isophthalic acid is pasted with glycol (1.15 mol per mol of diacids) and esterified in two
esterifiers to 538 K at about 1 atm; a process column takes the reaction water overhead and
returns the glycol. Two prepolymerisers (548 K, 2.0 kPa(a)) and a disc-ring finisher (557 K,
0.20 kPa(a)) with an antimony catalyst raise the chains from about 8 to about 101 units (IV about
0.60 dl/g); spray condensers behind glycol vapour ejectors recover the glycol for the paste. The
melt is cut under water, the chips crystallised in hot nitrogen and solid-state polycondensed at
483 K to about 157 units (IV about 0.80 dl/g), the nitrogen loop cleaned by catalytic oxidation.

The polymer is carried per structural unit with one chain-end glycol per hydroxyl-ended chain and
the unesterified acid as acid-ended chains, so the degree of polymerisation counts every chain
end, Mn = 2 / ([OH] + [COOH]) (DESIGN.md D-005). `cheme process
propagate` solves the whole material balance: three design specifications (`specs:`, core ADR
0070) set the PTA for 400 kt/a, the fresh glycol for the paste ratio and the gas cleaning's air,
with one tear stream (ADR 0060), five conversion steps and nine component separators
(`recovery:`). Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core
limits hit.

Headline numbers and their caveats:
- 400 kt/a of chips (50 t/h, ASSUMED): IV about 0.80 dl/g (157 units, Mn about 30 400 g/mol from
  48 mmol/kg hydroxyl and 17 mmol/kg carboxyl ends), about 1.3 wt% diethylene glycol, about
  1 ppm acetaldehyde.
- Per kg of PET: 0.836 kg PTA, 22.4 g isophthalic acid (859 g of diacids, inside the POL BREF's
  825 to 870 g and next to NAPCOR's 860 g), 0.332 kg glycol (BREF 320 to 355 g), 50 g
  demineralised water, 2.0 g nitrogen; 0.357 kWh of HTM heat, 0.054 kWh of MP steam, 0.194 kWh
  electricity (0.072 kWh of process drives and 0.123 kWh of site services, D-013), 0.388 kWh to
  cooling water.
- The degrees of polymerisation (7.7, 30, 101 and 157 units after the esterifiers,
  prepolymerisers, finisher and SSP, every chain end counted) are ASSUMED from the sources'
  intrinsic viscosities; the conversions that reach them are calculated by hand, because core has
  no polymer component (L-1, core#410).
- The process heat (1.48 GJ/t of HTM heat and steam) is about 56 % of the MIDDEN report's
  estimate for one site (2.21 GJ fuel, 0.43 GJ steam, 0.72 GJ electricity per t): the flowsheet
  counts only the process duties, absorbed, without the HTM system's heat losses; the heater's
  efficiency is in the linked background heat. The heat is a lower bound; the LCI's pedigree
  uncertainty (gsd2 2.09) reaches the MIDDEN site's 1.66 to 1.88 times. The electricity is closed to the IEA's best-practice 0.7 GJ/t with an
  ASSUMED site-services allowance (P6). No steam is raised from the esterification vapours: at
  the column's 110 kPa(a) they condense at about 375 K, too cold for a steam header (D-008, D-013).
- 1.2 g of fossil CO2 per kg from the gas cleaning, 0.040 g acetaldehyde to air; 0.239 kg of
  wastewater per kg (process column water, vacuum condensate, cutter blowdown).
- Every separation is a component split with ASSUMED shares; core has no continuous column model,
  no property package for the melt, no solid phase, and counts a reactor's vapour as liquid
  (L-2 to L-5).
- Upgraded from a Tier 1 entry (a hand-written LCI from the POL BREF's losses and NAPCOR's US
  energy): the feeds agree within 2 %, the energy is now the flowsheet's (DESIGN.md D-011).
- The LCI links the PTA (`terephthalic-acid-1`), the glycol (`ethylene-glycol-1`), the cutter
  water (`demineralised-water-1`) and the nitrogen (`asu-1`). Isophthalic acid is a gap: no
  library process makes it. No library plant consumes this resin yet (`bhet-pet-glycolysis-1`
  takes post-consumer flake).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components (the polymer per structural unit with its chain-end glycol), blocks, steps, streams, design specifications, the tear and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties, powers and temperatures core does not calculate, and the degree of polymerisation check (D-005, D-008) |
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
cheme process propagate --fill  # the feeds, the recycle, the splits, the reactors' duties
cheme run scripts/balance.py    # the other duties and temperatures, the DP check; then propagate again
cheme process reactors          # the reactors' extents and duties
cheme assess lca --write        # the preliminary LCI
```
