# MTBE from the isobutene of tert-butanol dehydration

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git, checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core). Issue: process-library#1887, the MTBE half
of #1909.

150 kt/a of MTBE from isobutene and methanol, C4H8 + CH3OH <=> (CH3)3COCH3, over acidic
ion-exchange resin. It is the last step of the chain propylene oxide/tert-butanol → isobutene →
MTBE found in the Port of Rotterdam. The isobutene comes from the library's `isobutene-tba-1` and
holds no inert C4, which makes the plant simple: two cooled beds in series, and one column at 7 bar.
Unreacted isobutene and methanol leave the column overhead with some MTBE and go back to the
reactor; MTBE leaves at the bottom. There is no water wash and no methanol column, unlike in
`mtbe-1`, which works on a C4 raffinate.

What the numbers say, and how far to trust them:

- Per t of MTBE: 638 kg of isobutene, 363 kg of methanol, 0.465 GJ of LP steam, 256 kWh to cooling
  water, 0.9 kWh of electricity (process pumps only). Steam and electricity are lower estimates.
- The product is 99.66 wt% MTBE; no commercial specification was read.
- The conversions (88 % and 54 %, 94.5 % together) are ASSUMED, a little below the calculated
  equilibrium. The column split is ASSUMED and agrees with a 30-stage calculation at reflux ratio 2.
  Both checks are in `scripts/limits_check.py`.
- Together with the dehydration the chain takes 5.1 GJ of steam per t of MTBE, about 2.7 times
  the Rotterdam model's net steam. Nearly all of it is the dehydration, which has no heat
  integration.
- **Do not quote the linked footprint for the PO/TBA chain yet.** `isobutene-tba-1` still takes its
  tert-butanol from isobutene hydration, not from a PO/TBA plant (DESIGN.md D-008).

| path | what |
|---|---|
| `process/design-basis.yaml` | capacity, feeds, products, utilities |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, steps and streams: the source of the generated BFD and PFD (`process/*.xml`) |
| `process/narrative.md` | the process narrative |
| `equipment/equipment-list.yaml` | the equipment with its conditions and duties |
| `lca/` | the preliminary gate-to-gate LCI |
| `scripts/balance.py` | duties, temperatures and pump powers core does not calculate (D-007) |
| `scripts/limits_check.py` | check script: reaction equilibrium, resin, azeotrope, column stages (D-004, D-005) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `NOTICE.md` | licence and attribution of the Rotterdam dataset values |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

```sh
cheme validate                     # after every change
cheme process propagate --fill     # the feeds, the recycle, the splits, the reactor duties
cheme run scripts/balance.py       # the other duties and temperatures; copy them in, propagate again
cheme run scripts/limits_check.py  # equilibrium and column check
cheme process build                # BFD and PFD
cheme assess lca --write           # the preliminary LCI
```

Data and designs are under CC BY 4.0, scripts under AGPL-3.0-or-later, like the rest of the library.
Third-party values: `NOTICE.md`.
