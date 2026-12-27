# Soda ash from trona

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous plant for 100 t/h (0.8 Mt/a) of dense soda ash from mined trona ore by the monohydrate
process. The crushed ore is calcined in a gas-fired rotary kiln, which drives off CO2 and
water. The crude soda ash is dissolved, the insolubles are settled and washed, and the liquor is cleaned with
activated carbon. Triple-effect evaporators crystallise sodium carbonate monohydrate, which is
centrifuged and dried to dense soda ash.

The plant starts at the crushed ore. Mining is upstream and a reported gap. The sesquicarbonate
process, solution mining and lake brines are not covered.

Per t of dense soda ash, in the design case:

| | |
|---|---|
| trona ore (92.5 wt% trona) | 1.596 t |
| natural gas to the calciner | 1.79 GJ (LHV) |
| steam to the evaporators and the dryer | 1.74 and 0.79 GJ |
| electricity (sum of the refinery's loads, D-013) | 33 kWh |
| make-up water | 0.456 t |
| CO2 from the trona, from the fuel | 144 kg, 98 kg |
| tailings slurry (dry insolubles), purge liquor | 295 kg (118 kg), 111 kg |

What to know before using them:

- Every stream comes from `scripts/monohydrate_balance.py`, a heat and material balance on sourced
  and ASSUMED parameters. No electrolyte model or property package covers the liquor (D-009).
- The total, 4.9 GJ/t with boiler losses, is inside a producer's published range and below the older
  range of the LVIC-S BREF (D-011).
- Electricity is calculated load by load, mostly on ASSUMED heads, pressure drops and efficiencies. The
  US sector's average, 111 kWh/t with mines and other products, is only a comparison (D-013).
- The LCI is preliminary: the ore, the tailings, the purge, the dust and the filter materials are gaps (D-010).
- The Solvay counterpart is `soda-ash-1`. It makes light soda ash, this plant dense (D-011).

| path | what |
|---|---|
| `process/design-basis.yaml` | capacity, ore, utilities, assumptions |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks, steps and streams: the source of the BFD and PFD |
| `scripts/monohydrate_balance.py` | the balance that supplies every stream value |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml` | the items and lines of the PFD |
| `lca/` | the preliminary LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | sources and decisions, change log, stage definitions |
| `checks/checks.yaml` | engineering-step gates |
| `pid/`, `control/`, `safety/`, `layout/`, `electrical/`, `estimate/` | not started: templates only |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## Working here

The `cheme` command comes from [`cheme-as-code`](https://github.com/ChemE-as-Code/core) (1.17 or
later).

```sh
cheme run scripts/monohydrate_balance.py          # the balance and the figures per t
cheme run scripts/monohydrate_balance.py --write  # also rewrites the streams of the flowsheet
cheme process build                               # BFD and PFD from process/*.yaml
cheme validate                                    # after every change
cheme assess lca --write                          # the preliminary LCI
cheme check --no-write                            # engineering-step gates
```

This folder is part of the ChemE-as-Code process library: its data and designs are under CC BY 4.0
(`LICENSE-DATA`), its skills and scripts under AGPL-3.0-or-later (`LICENSE`).
