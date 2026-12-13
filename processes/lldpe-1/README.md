# Linear low-density polyethylene by gas-phase fluidised-bed copolymerisation

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for linear low-density polyethylene (LLDPE) by the gas-phase route of the POL
BREF (2007, section 3.2.3.2). Polymer-grade ethylene from `ethylene-1` and 1-hexene from
`linear-alpha-olefins-1` (product C6) copolymerise in one fluidised bed at 358 K and 2000 kPa(a)
over a supported Ziegler-Natta catalyst with triethylaluminium; hydrogen sets the molar mass. The
cycle gas (37 mol% ethylene, 14 mol% isopentane as the induced condensing agent, 38 mol% nitrogen)
runs in condensed mode: it is cooled to 318 K below its dew point, about 17 wt% condenses, and the
evaporating liquid takes the polymerisation heat in the bed. The powder discharge is degassed at
150 kPa(a), purged with nitrogen, extruded and cut under water, and the pellets are degassed with
air in silos. The degassing gas is compressed and condensed back into the loop; the purge-bin gas
goes to a chilled vent recovery, its off-gas to an elevated flare.

The polymer is carried per structural unit (ethylene unit PEU, hexene unit PHU, chain-end hydrogen
HEND), so the molar mass follows from the balance (DESIGN.md D-005). **Simulation**: the recycle
gas loop (compression, cooling, condensing, recovery) is solved by DWSIM 9.0.5 with Peng-Robinson
(`cheme process simulate --fill`); the polymer, the reactor, the extruder and the flare are
balanced by `cheme process propagate` (conversions and splits, five design specifications, one tear
at the reactor feed) and `scripts/balance.py`.

Headline numbers and their caveats:
- 300 kt/a of pellets (37.5 t/h, ASSUMED), 6 wt% hexene units (ASSUMED), Mn about 32 000 g/mol.
- Per t of pellets: 949 kg ethylene and 61 kg 1-hexene, 1010 kg of monomer, against 1015 kg/t for
  the POL BREF's BAT and 1015 to 1026 kg/t for its LLDPE plants; 0.15 kg hydrogen, 1.3 kg
  isopentane, 20 kg nitrogen, 100 kg demineralised water.
- Cycle gas: about 1.17 million kg/h, 10 % of the ethylene polymerised per pass (a balance, not
  kinetics); the bed heat balance on Peng-Robinson enthalpies closes within 0.8 %.
- Electricity 248 kWh/t (cycle gas compressor 91, extruder line 139), below the eco-profile's
  362 kWh/t because site utilities are not counted; cooling water 1.2 MWh/t (the cycle gas cooler
  39.7 MW). No steam is counted (the POL BREF's direct energy includes it).
- The LCI links ethylene, hexene, nitrogen and pellet water to their library producers and the
  catalyst, cocatalyst and additives to shared screening entries; **isopentane is counted as
  isobutane** (a proxy: no producer). Fugitives, flare NOx and CO are not estimated.
- The flare's 2 % slip and the silo air carry 0.7 kg/t hydrocarbons; dust 11 g/t (POL BREF BAT).
- Limits: DESIGN.md lists them (no kinetics, default Peng-Robinson binaries, no polymer sorption).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components (the polymer per structural unit), blocks, steps, streams, the DWSIM basis |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the bed heat balance, the extruder, the chiller, silo drives, the flare temperatures and the molar mass check (D-004, D-005, D-008) |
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
cheme process propagate --fill  # the feeds, the recycle, the splits
cheme process simulate --fill   # the gas loop in DWSIM (Docker image cheme-dwsim:9.0.5)
cheme run scripts/balance.py    # the other duties and temperatures, the Mn check
cheme assess lca --write        # the preliminary LCI
```
