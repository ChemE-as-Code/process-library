# Linear alpha-olefins (nickel-catalysed ethylene oligomerisation)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction from open sources only (patents and an open review,
> used as facts) and is checked by automated tools; it has had no independent human review. It is
> not approved for construction, operation, procurement or safety decisions and comes with no
> warranty. Check the design maturity and review status in `process.yaml` before relying on any
> number.

Linear alpha-olefins at 200 kt/a, concept stage: polymer-grade ethylene compressed to 8.5 MPa and
oligomerised at 363 K over a nickel catalyst with a P-O chelate ligand in 1,4-butanediol (the
Shell Higher Olefin Process type, Schulz-Flory chain growth with K = 0.75 ASSUMED), the product
phase flashed at 1.1 MPa and 350 kPa with the ethylene compressed back to the reactor, and six
distillation columns that split the olefins into 1-butene, 1-hexene, 1-octene, 1-decene and the
C12-C14, C16-C18 and C20+ cuts. 1-Hexene and 1-octene are the comonomers of LLDPE. Ethylene
comes from `processes/ethylene-1`. The decisions, sources and assumptions are in `DESIGN.md`;
the balance in `process/flowsheet.yaml` (BFD and PFD generated from it) with its DWSIM model in
`process/simulation.yaml`; the preliminary cradle-to-gate LCI, allocated by mass, in `lca/`.

Shell operates the SHOP route at Geismar. This 200 kt/a concept (ASSUMED) ends at
fractionation, before isomerisation and metathesis. See DESIGN.md D-019 for the
[plant evidence](../../deployments/linear-alpha-olefins.yaml) and capacity comparison.

Known limits (DESIGN.md, open items): the C4 cut carries about 10 mol% ethylene; the
distribution is a model, not fitted to a plant; the property method (Peng-Robinson) is not
qualified; no heat integration; catalyst and solvent make-up ASSUMED.

## What is where

| Path | Contents |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml`, `process/simulation.yaml` | components, reactions, blocks and streams, simulation settings; the source of the BFD and PFD in `process/*.xml` |
| `scripts/lao_balance.py` | independent Schulz-Flory balance and the fresh ethylene flow |
| `equipment/equipment-list.yaml` | the 17 equipment items |
| `lca/` | life cycle inventory (`lca.yaml`, `mappings.yaml`; the rest is generated) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |

## Quick start

```sh
cheme validate                  # after every change
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme assess lca --check
```

Needs `cheme-as-code` 1.17 and, for `cheme process simulate`, the DWSIM image of the library.

## Licence

Data and designs CC BY 4.0; code and scripts AGPL-3.0-or-later (see the library's LICENSE files).
