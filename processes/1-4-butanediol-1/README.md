# 1,4-Butanediol

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for 1,4-butanediol (BDO) by the Reppe route. Acetylene and 50 wt% formalin
react at 368 K and 140 kPa(a) over a complex cuprous acetylide with bismuth on magnesium
silicate, slurried in three stirred stages, as GAF's low-pressure process of US 4 117 248 A:
HC#CH + 2 HCHO -> HOCH2C#CCH2OH (2-butyne-1,4-diol), with propargyl alcohol as the
intermediate. The excess acetylene is recycled by a water-sealed liquid-ring compressor, and
a stripper returns the unreacted formaldehyde and the propargyl alcohol. The 58 wt% butynediol
solution is hydrogenated completely at 3000 kPa(a) and 418-424 K over suspended Raney
nickel/molybdenum, after BASF's US 6 262 317 B1. A vacuum evaporator heated by the
hydrogenation's steam, a dewatering column and a butanediol column give 99.95 wt% BDO.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the formalin, acetylene and hydrogen feeds, together with three
tear streams (ADR 0060), the conversion reactors and six component separators (`recovery:`).
Needs cheme-as-code 1.13.0. DESIGN.md lists the core features used and the core limits hit.
The library's tetrahydrofuran plant, thf-1, links its butanediol to this entry.

Headline numbers and their caveats:
- Per kg of BDO: 0.307 kg acetylene, 1.398 kg formalin 50 wt%, 0.0490 kg hydrogen; 0.732 kg
  aqueous effluent, 14 g of residue, 6.7 g acetylene purge, 1.6 g hydrogen purge; 0.585 kWh MP
  steam, 1.94 kWh to cooling water, 0.091 kWh of electricity. Yields 94.5 % on acetylene, 95.3 %
  on formaldehyde, 92.6 % on hydrogen: upper bounds of the losses the model carries (purges,
  by-products, residue), not plant figures; no open plant consumption was found (D-010).
- The ethynylation's per-pass shares (92.0 % of the formaldehyde to butynediol, 1.6 % to
  propargyl alcohol) come from US 4 117 248 A Example 1's effluent; the acetylene excess, the
  propargyl alcohol's recycle conversion, the splits and the purges are ASSUMED (D-004).
- The hydrogenation's n-butanol is US 6 262 317 B1 Example 5's 1.5 wt%, taken as 1.9 % of the
  butynediol (molar); the 0.5 % heavies are ASSUMED (D-005).
- Acetylene: R-101's pressure (140 kPa(a)) and temperature (368 K) are chosen so that the
  acetylene's partial pressure is Example 1's and, at the design point, the compressor's
  discharge holds about 139 kPa of acetylene, at the 1.4 bar acetylene partial pressure
  (absolute) limit and below 200 kPa absolute. R-101's liquid head at a submerged gas inlet and
  start-up on fresh acetylene both take it over the limit; the gas inlet (headspace feed, or
  decomposition-rated lines and compressor) is an open next-stage decision. The copper acetylide catalyst must stay wet (D-009).
- No property package of core covers these aqueous liquids: every duty comes from
  `scripts/balance.py` on formation enthalpies, with estimated data for butynediol and
  propargyl alcohol (L-2); the columns are component splits (L-3).
- The LCI links acetylene-1, formaldehyde-1 and hydrogen-1; the purges and the residue are
  gaps, and the catalysts' make-up is an open input (D-010).
- Checks and a partial simulation (D-011). `scripts/check_reactions.py` and `scripts/check_columns.py` test
  the heats of reaction, the reactor duties, the columns' minimum reflux and energy balances against
  open data: the heats of reaction are on a consistent liquid basis, but C-101's split is not
  reachable (reflux 0.5 below its minimum), R-201's balance leaves out 0.41 MW of water latent heat,
  and the butynediol hydrogenation enthalpy rests on an estimated heat of vaporization. They need
  `thermo` and `chemicals`: **no CI job runs them** (issue #1878); run `uv run --project <core>
  --extra props cheme run scripts/check_columns.py` (and `check_reactions.py`). `process/simulation.yaml`
  is a PARTIAL DWSIM model (Peng-Robinson, a substitution): **6 of 17 steps and 4.08 of 39.08 MW of duty
  and power (10.4 %)**, namely the mixers M101, M102, M201, M301, the compressor K-201 and the
  dewatering column C-301 (shortcut). The reactors, EV-301, C-101, C-302 (more than one reboiler energy
  stream), E-302 and the separators are not simulated. It fills no value, has no run record, must
  never be run with `--fill`, and is the primary simulation slot, not ADR 0110's cross-check.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the mixers' and K-201's outlet temperatures (D-008) |
| `scripts/check_reactions.py`, `scripts/check_columns.py` | open-data checks of the heats of reaction, reactor duties, minimum reflux and column energy balances (D-011); need thermo and chemicals, no CI job runs them (issue #1878); supply no value |
| `process/simulation.yaml` | PARTIAL DWSIM model: 6 of 17 steps, 4.08 of 39.08 MW (10.4 %), Peng-Robinson substitution, fills nothing, no run record (D-011); not ADR 0110's cross-check |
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
cheme assess lca --write        # the preliminary LCI
cheme run scripts/check_reactions.py   # open-data checks (thermo, chemicals; no CI job, issue #1878):
cheme run scripts/check_columns.py     #   uv run --project <core> --extra props cheme run scripts/check_columns.py
cheme process simulate --check  # PARTIAL DWSIM model (6 of 17 steps, 10.4 % of the duty); never --fill
```
