# Anthraquinone from phthalic anhydride and benzene

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

9,10-Anthraquinone at the concept stage, 2500 t/a in batches: benzene is acylated with phthalic
anhydride over aluminium chloride, the complex is hydrolysed, and the o-benzoylbenzoic acid is closed
to anthraquinone in concentrated sulfuric acid, washed and dried. The charge ratios and the overall
yield of 93 % come from patents; the capacity, the separations and most energy inputs are ASSUMED
(`DESIGN.md`).

| per kg of anthraquinone | |
|---|---|
| phthalic anhydride / benzene | 0.764 / 0.445 kg |
| aluminium chloride | 1.478 kg |
| sulfuric acid, 98.5 wt% | 0.775 kg |
| steam heat / electricity | 1.48 / 0.114 kWh |
| hydrochloric acid, 30 wt% (by-product) | 0.604 kg |
| acidic aluminium liquor | 9.34 kg |
| dilute spent sulfuric acid | 5.35 kg |
| benzene to thermal oxidation (in nitrogen) / incineration | 0.018 / 0.028 kg |

**What is weak**

- **The two acidic wastes are unlinked gaps** in the LCI: neutralising them, with the lime and the
  sludge, is not designed. The footprint is understated (D-010).
- **Benzene is optimistic.** The one industrial figure read is about 0.62 kg/kg (D-006).
- **Rate and heat of the acylation are ASSUMED.** With them, a cooling failure during the dosing takes
  the reactor above the boiling point of benzene (D-009). Calorimetry is needed.
- **Energy has no open comparison** (D-008). The formation enthalpy of o-benzoylbenzoic acid is an
  estimate, the nitrogen use is ASSUMED, and the product purity is not predicted.
- **Not covered:** the anthracene and naphthalene routes, fugitive benzene, packaging.

## What is where

| Path | Contents |
|---|---|
| `process/design-basis.yaml`, `process/materials.yaml`, `process/reactions.yaml` | capacity, feeds, utilities; components; reactions |
| `process/flowsheet.yaml`, `process/recipe.yaml` | streams and duties; the batch and its step times |
| `process/BFD.xml`, `process/PFD.xml` | diagrams generated from the flowsheet |
| `scripts/balance.py` | feeds, duties and element balance (re-run by CI) |
| `equipment/equipment-list.yaml` | items of the PFD, no design data |
| `lca/` | preliminary LCI and its links |
| `DESIGN.md`, `PROGRESS.md` | decisions with sources; change log |

The other folders are the empty scaffold of `cheme init` (no P&ID, layout, control or safety study
at this stage).

```sh
cheme validate                    # balances and lists
cheme process propagate --check   # the solved flowsheet, with the benzene recycle
cheme process recipe              # the batch schedule
cheme process reactor-hazards     # thermal screening of R-101
cheme run scripts/balance.py      # feeds, duties, element balance
cheme assess lca --write          # the LCI in lca/
```

## Licence

The ChemE-as-Code tools, including the skill copies in `.claude/skills/` and the scripts in
`scripts/` that `cheme init` wrote, are licensed under AGPL-3.0-or-later (see
[`.claude/skills/NOTICE.md`](.claude/skills/NOTICE.md) and
[cheme-as-code.org/licence](https://cheme-as-code.org/licence/)). Your plant data and models (P&IDs,
YAML, reports, generated drawings and results) are yours, and you can license them however you
choose. Running the tools does not put AGPL on what they produce.
