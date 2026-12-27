# 1,3-Butadiene by extractive distillation of a crude C4 cut with aqueous NMP

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant that recovers 1,3-butadiene from the crude C4 cut of a naphtha steam cracker
by extractive distillation with N-methyl-2-pyrrolidone (NMP) holding 8.3 wt% water, in the
arrangement BASF's patents describe. The crude C4 is vaporised on the lean solvent's heat and
absorbed in a main washer, whose overhead is raffinate-1 (the butenes and butanes). A rectifier
and after-washer give crude butadiene overhead. A degasser at 170 kPa(a) and 423 K strips the
solvent; its gas returns to the rectifier through a recycle compressor, and a side draw takes the
C4 acetylenes out, diluted with raffinate-1 ahead of a water wash and sent to the fuel system,
with the vinylacetylene at 17 mol% and 27 kPa partial pressure, inside the safe-handling limits of
the patents it follows with a stated margin (D-006, D-009). A propyne
column (700 kPa(a)) and a butadiene column (420 kPa(a)) finish the product, which gets 100 mg/kg
of the inhibitor TBC.

`cheme process propagate` solves the whole material balance: five design specifications
(`specs:`, core ADR 0070) set the crude C4 for 100 kt/a, the NMP make-up for 13.3 kg of solvent
per kg of feed, the water make-up for 8.3 wt% water, the TBC and the acetylene dilution, together with
two tears (the lean solvent and the recycle gas, ADR 0060) and six component separators
(`recovery:`). Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core
limits hit.

Headline numbers and their caveats:
- 100 kt/a of butadiene (12.5 t/h, ASSUMED), 99.89 wt%, meeting the 99.6 wt% of BASF's example
  specification; the feed is US EPA (1996)'s typical cut (39.3 wt% butadiene).
- Per t of butadiene: 2.647 t of crude C4, 1.573 t of raffinate-1 (48.5 wt% isobutene, 0.30 wt%
  butadiene), 74.9 kg of C3/C4 residues to the fuel system; 5.35 GJ of steam (4.34 GJ MP, 1.01 GJ
  LP), 101.1 kWh of electricity (1.13 MW for the recycle compressor), 1.553 MWh to cooling water.
- 96.0 % of the feed's butadiene reaches the product, below BASF's "above 98 %": this cut holds
  0.65 wt% propyne, and the propyne column's overhead carries 65 kg of butadiene per 35 kg of
  propyne (3.1 % of the butadiene), the off-gas US 7 994 378 B2 describes, at about 41 mol%
  propyne under BASF's 50 vol% safety limit (D-007).
- The steam and electricity are lower bounds. The steam is 17 % below Neelis et al.'s 6.43 GJ/t
  (Western Europe, 2000) and 20 % below the IEA's best practice (6.7 GJ/t); the electricity is
  below both too. The degasser's steam is scaled per kg of solvent from one patent's conventional
  design at an ASSUMED solvent ratio, and the lean solvent heats the rectifier (18.1 MW), the
  butadiene column and the feed vaporiser; on steam, the rectifier reboiler alone would add
  5.2 GJ/t. Regeneration, tracing, losses and the site utilities' power are not counted. The LCI
  dataset's system boundary states these gaps (D-008, D-013).
- The extractive columns are component splits with ASSUMED shares; core has no column model and
  no property package for C4 in aqueous NMP (L-1, L-2). The plant's energy balance closes within
  0.7 % on the script's enthalpy basis.
- Checked by hand and by a partial DWSIM model, 2026-12-16 (DESIGN.md D-014): the butadiene column
  C-202's reflux of 1.9 sits below its minimum (2.06 to 2.15 for cis-2-butene, 3.1 to 3.9 for
  vinylacetylene on four vapour-pressure bases) and its 98 % vinylacetylene split needs a relative
  volatility of 1.43 against the 1.25 to 1.32 the bases give, so the product's 3 ppm of C4 acetylenes
  would be 20 to 41 ppm; the numbers are not changed here, both values are in `process/design-basis.yaml`.
  The propyne column's reflux (21.4 against a minimum of 16 to 18) and every energy balance checked
  (within 3 %) hold. **The DWSIM model `process/simulation.yaml` is partial: 6 of 17 steps and 35.0 of
  64.6 MW of energy streams (54 %), 9.7 of 39.3 MW of utility duty (25 %) and none of the 18.6 MW of
  steam; the extractive columns (C-101, C-102, C-103), the propyne column, the acetylene wash and
  E-105 are not in it (no convergence, or refused by cheme's translation; reasons in DESIGN.md D-014).
  It runs on Peng-Robinson, a recorded substitution, and fills no value.**
- Upgraded from a Tier 1 hand-written inventory (the same EPA cut, BASF's 98 % recovery bound,
  the IEA's 7.3 GJ/t steam and 0.7 GJ/t electricity): crude C4 per t is 1.9 % and raffinate 2.3 % higher,
  the residues 74.9 kg instead of 59 kg, the steam 27 % and the electricity 48 % lower (D-012).
- The LCI allocates by mass among the butadiene, the raffinate-1 and the three residues (D-011;
  energy allocation gives the same shares within 1 %). The crude C4 links the naphtha cracker
  `ethylene-naphtha-1`'s C4 cut kg for kg, which carries that cracker's exergy share (D-010; until
  #1905 the ethane cracker `ethylene-1`'s cut stood in, and the butadiene's open-build footprint fell
  from about 2.20 to 1.47 kg CO2-eq/kg with the relink); `mtbe-1` and
  `tert-butanol-1` link this raffinate-1 (D-010).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml` | components (with ideal-gas data), blocks, steps, streams, design specifications and tears: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties, temperatures and powers core does not calculate (D-008) |
| `process/simulation.yaml` | a PARTIAL DWSIM model (6 of 17 steps, 54 % of the energy streams, 25 % of the utility duty, no steam; Peng-Robinson as a recorded substitution); it fills no value, never run `--fill` on it (D-014) |
| `scripts/hand_checks.py` | independent checks of the published numbers: Underwood minimum reflux, volatility consistency of the splits, energy balances, the extractive section (D-014); prints, writes nothing |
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
cheme run scripts/balance.py    # the duties and temperatures, then propagate again
cheme assess lca --write        # the preliminary LCI
cheme run scripts/hand_checks.py  # independent checks of the published numbers (D-014); reads the propagated streams
cheme process simulate --check   # the PARTIAL DWSIM model (6 of 17 steps); never --fill: it must not write values (D-014)
```
