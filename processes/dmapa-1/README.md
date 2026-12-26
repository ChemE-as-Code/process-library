# 3-Dimethylaminopropylamine (DMAPA)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for 3-dimethylaminopropylamine (DMAPA), a building block of surfactants
and curing agents, after the examples of US 9,079,823 B2:

1. **Addition.** Dimethylamine and acrylonitrile (1.2 mol/mol) react without a catalyst in a
   water-cooled tubular reactor at 338 K to 3-dimethylaminopropionitrile. The dimethylamine excess is
   stripped at 50 kPa(a), absorbed in half of the cooled aminonitrile and recycled.
2. **Hydrogenation.** The other half reacts with hydrogen over Raney nickel at 353 K and
   2500 kPa(a), with 4 wt% of water and a trace of caustic soda. A filter keeps the catalyst back.
   A condenser recovers the amines from the hydrogen vent.
3. **Purification.** An evaporator and a decanter remove the caustic soda. One column takes water
   and light amines overhead, DMAPA as a side draw and the secondary amine at the bottom.

| per kg of DMAPA (design case, 1.30 t/h) | |
|---|---|
| acrylonitrile | 0.522 kg (stoichiometric 0.519) |
| dimethylamine | 0.445 kg (0.441) |
| hydrogen | 0.0409 kg (0.0395) |
| MP and LP steam | 0.27 and 0.16 kWh |
| cooling water, chilled water, electricity | 0.92, 0.018 and 0.021 kWh |

**What rests on what.** Flow rates, temperatures and pressures of the main steps come from the
patent. The conversions, separator splits, hydrogen excess and reflux ratios are ASSUMED, set so
that the streams repeat its examples; they are not predictions. Duties outside the reactors come from
`scripts/balance.py` with estimated heat capacities. DWSIM confirms the addition section's flows but
gives duties 16 to 27 % higher, and it could not solve the DMAPA column (DESIGN.md D-011). The
addition reactor's difference (167 against 212 kW) is unresolved (O-8).

**Not covered.** The Raney nickel consumption was not found in an open source and is a gap in the
inventory. 1,3-Diaminopropane, 3-(diethylamino)propylamine and other analogues are out of scope.

## Hazards

- **Acrylonitrile** is flammable, toxic and a potential occupational carcinogen, and can
  polymerise with strong alkali. It must not meet amine or caustic soda anywhere but in the mixer
  before the cooled reactor.
- **Dimethylamine** is a flammable, toxic gas held as a liquid under pressure; it attacks copper,
  zinc and aluminium.
- **Hydrogen** at 2.5 MPa is flammable and easily ignited; dry Raney nickel catches fire in air.
- **DMAPA** is flammable and corrosive and can sensitise the skin.
- **Loss of cooling** in the addition reactor would take it to about 450 K, above its assumed 383 K
  limit. Emergency stop and relief are not designed yet.

Details and sources: DESIGN.md D-009. No HAZOP and no calorimetry exist.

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
cheme process propagate --fill  # the feeds, the loop and both reactor duties
cheme run scripts/balance.py    # the other duties and powers (then propagate again)
cheme process simulate --check  # the DWSIM cross-check of the addition section
cheme assess lca --write        # the preliminary LCI
```
