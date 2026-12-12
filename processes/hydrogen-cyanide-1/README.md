# Hydrogen cyanide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous Andrussow plant for liquid hydrogen cyanide, 3.45 t/h of HCN (27.6 kt/a). It is the
HCN section of `processes/sodium-cyanide-1` with that entry's sourced basis unchanged (Degussa's
US 6,596,251 B2 and Du Pont's US 4,847,062 A), taken as a plant of its own so that the library
has an HCN dataset for dl-methionine-1 and methyl-methacrylate-1 (issue #1445, DESIGN.md D-001).

The process, step by step:
1. Methane, ammonia and air react over a platinum-rhodium gauze, adiabatically at about
   1430 K: CH4 + NH3 + 1.5 O2 -> HCN + 3 H2O, with a 62.9 % HCN yield on the ammonia fed.
2. A waste heat boiler cools the converter gas and raises steam.
3. Unconverted ammonia is absorbed in ammonium phosphate solution, stripped and recycled.
4. The HCN is absorbed in chilled water and rectified to 99.5 wt%.
5. The product is cooled to 283 K and stabilised with phosphoric acid.
6. The hydrogen-rich tail gas is burned in the plant's own boiler.

`cheme process propagate` solves the material balance and the adiabatic converter.
`scripts/hcn_balance.py` gives the separations' splits and all duties: it is sodium-cyanide-1's
balance script cut after the HCN rectifier. DWSIM is not used, because the aqueous HCN/NH3
system with its phosphate loop is an electrolyte system (D-011). Needs cheme-as-code 1.17.0.

Headline numbers and their caveats:
- Per kg of HCN product (99.5 wt%): 0.922 kg natural gas (as methane), 0.805 kg ammonia and
  0.219 kWh of electricity. The process water to cyanide destruction is 1.94 kg, and the stack
  gas 13.9 kg with 0.907 kg fossil CO2.
- Steam: 6.64 kWh of MP steam exported (an upper bound: adiabatic converter, no boiler losses,
  D-010).
- Cooling: 3.71 kWh to cooling water and 1.44 kWh to chilled water (the chillers' power is not
  included).
- With the ammonia recycle, 77.9 % of the fresh ammonia ends up in the HCN. The separation splits
  and duties are ASSUMED concept estimates, as in sodium-cyanide-1 (D-006, D-007).
- The tail gas (16 mol% H2, LHV 17.7 MW) is burned in B-301 inside the boundary: its CO2 is the
  plant's stack emission and its heat is in the steam export (D-009).
- Liquid HCN is acutely toxic and extremely flammable, and it polymerises explosively when warm
  or alkaline. The product is kept ammonia-free, cooled to 283 K and stabilised with about
  0.1 wt% phosphoric acid (D-013).
- The LCI puts all burdens on the HCN (shares 1/0 against the steam, recorded deviation, D-012).
  It links ammonia to ammonia-1, both acid uses to phosphoric-acid-1 and the Pt/Rh metal lost
  from the gauze (3 % of the ASSUMED charge per campaign) to the shared platinum-rhodium gauze
  proxy, and the 2 C chilled water to the 1 C ice water of utility-ice-water (library ADR 0049).
  The boiler NOx/CO are gaps. Atlas GWP100: 2.99 kg CO2-eq per kg (preliminary).
- dl-methionine-1 and methyl-methacrylate-1 link their HCN feed to this dataset's `product:HCNP`,
  counting the HCN content (D-012).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/catalysts.yaml` | components, blocks, steps, streams and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `scripts/hcn_balance.py` | the separations' splits, the duties and powers, which core does not calculate (D-011) |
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
cheme run scripts/hcn_balance.py  # splits, duties and powers (copy them into the flowsheet)
cheme process propagate --fill  # mixers, splitter, converter and boiler outlets
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --write        # the preliminary LCI
```
