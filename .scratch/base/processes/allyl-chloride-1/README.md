# Allyl chloride

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for allyl chloride (3-chloropropene), the intermediate of epichlorohydrin,
by high-temperature chlorination of propylene. Propylene, preheated to 613 K against the
reactor effluent, and chlorine react in the gas in an adiabatic jet-mixed loop reactor at 3.2
bar(a); above about 400 C the chlorine substitutes an allylic hydrogen,
C3H6 + Cl2 -> CH2=CH-CH2Cl + HCl, and the effluent leaves at 505 C. The reactor's conditions
and product distribution are those of a published patent example (US 6 011 186 A, Example 1):
89.4 % of the converted propylene becomes allyl chloride, the rest 2- and 1-chloropropene,
1,2-dichloropropane and the dichloropropenes; all the chlorine and 22.5 % of the propylene react
per pass. A prefractionator with a refrigerated condenser takes the propylene and HCl overhead,
water absorbs the HCl to 32 wt% hydrochloric acid, and the propylene is dried, compressed and
recycled with a small purge. A lights column and an allyl chloride column give the product and,
as bottoms, crude dichlorides (mostly 1,3-dichloropropene, the raw material of a soil fumigant).

Hazards (DESIGN.md D-011): allyl chloride (highly flammable, toxic, suspected carcinogen);
chlorine and propylene in the reactor, whose temperature runs away when the propylene to
chlorine ratio falls (about 948 K at half the ratio), so the chlorine is ratio-controlled and
tripped; carbon deposits; HCl.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the fresh propylene for the patent's propene : chlorine ratio of
4.2, the purge for 10 mol% propane in the recycle and the absorber water for 32 wt% acid,
together with the recycle propylene's tear (ADR 0060), the reactor's selectivities over six
reactions and six component separators (`recovery:`). The chlorine rate is the patent
example's, so one train makes about 18.3 kt/a. Needs cheme-as-code 1.14. DESIGN.md lists the
core features used and the core limits hit.

Headline numbers and their caveats:
- Per kg of allyl chloride (unallocated): 0.649 kg propylene, 1.110 kg chlorine, 1.215 kg water;
  out 1.755 kg of 32 wt% hydrochloric acid, 0.121 kg of crude dichlorides, 0.062 kg of light
  chlorides to a thermal oxidiser and 0.013 kg of purge gas; 0.506 kWh of LP steam, 1.528 kWh
  to cooling water, 0.206 kWh of electricity (0.134 of it the prefractionator's refrigeration).
- Yield 84.9 % on propylene, 83.3 % on chlorine (41.7 % of its atoms; the rest leaves as HCl);
  product 99.80 wt%.
- The hydrochloric acid and the crude dichlorides are co-products: the dichlorides share the
  burdens by mass (0.108), the acid takes none (D-009).
- No open kinetics: the reactor is the patent's product distribution; its unnamed "others"
  (2.7 %) are split by another patent's plant data (ASSUMED, D-004).
- Every duty comes from `scripts/balance.py` on ideal-gas formation enthalpies and heat
  capacities (no property package of core covers these components): the adiabatic reactor
  comes out at 793 K against the patent's 778 K (D-005).
- The separators' splits and the purge are ASSUMED (D-006, D-007).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components, blocks, steps, streams, design specifications, the tear, the reactions and the reactor's adiabatic mode: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | every duty and power, the reactor's energy check, the temperatures core does not derive and the check of the absorber's water split (D-008) |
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
cheme process propagate --fill  # the feeds, the purge and the recycle
cheme run scripts/balance.py    # every duty and power, the reactor's energy check
cheme assess lca --write        # the preliminary LCI
```
