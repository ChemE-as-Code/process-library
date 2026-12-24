# Hydraulic oil ISO VG 46 (lubricant blending)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A finished mineral lubricant at the concept stage: 25 kt/a of ISO VG 46 anti-wear hydraulic oil,
blended in 20 t batches from two API Group II base oils and 1.06 wt% of additives at 60 C, filtered
at 2 um and cooled to bulk storage. The formulation is the reference blend of an open study; the
capacity and most operating values are ASSUMED (`DESIGN.md`).

| per tonne of finished oil | |
|---|---|
| medium / heavy neutral base oil | 713.8 / 277.6 kg |
| additives | 10.6 kg |
| steam heat / electricity | 21.8 / 2.3 kWh |
| heat to cooling water | 11.1 kWh |
| waste oil | 2.0 kg |

**What is weak**

- **0.46 % of the product mass is an unlinked gap** in the LCI: the zinc dithiophosphate (0.45 %) and
  the defoamer. The filter elements and their disposal are gaps too. The other additives, 0.61 %,
  link a generic organic chemical, a screening estimate.
- **The energy is a lower bound.** It covers the blended oil only, not tank and pipe heating. The one
  trade figure read is about 95 kWh/t, against 24 kWh/t here (D-007).
- **Viscosity is screened with a mixing rule, not predicted**, and that rule does not reproduce the
  source's own measurement (D-003).
- **Not covered:** packaging, flushing between grades, synthetic oils, greases, solid lubricants.

## What is where

| Path | Contents |
|---|---|
| `process/design-basis.yaml`, `process/materials.yaml` | capacity, feeds, products, utilities; components |
| `process/flowsheet.yaml`, `process/recipe.yaml` | streams and duties; the batch and its step times |
| `process/BFD.xml`, `process/PFD.xml` | diagrams generated from the flowsheet |
| `scripts/balance.py` | feeds, heat, power and the viscosity screen (re-run by CI) |
| `lca/` | preliminary LCI and its links |
| `DESIGN.md`, `PROGRESS.md` | decisions with sources; change log |

The other folders are the empty scaffold of `cheme init` (no P&ID, layout, control or safety study
at this stage).

```sh
cheme validate                  # balances and lists
cheme process build             # BFD and PFD from process/*.yaml
cheme process recipe            # the batch schedule
cheme run scripts/balance.py    # heat, power, viscosity
cheme assess lca --write        # the LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
