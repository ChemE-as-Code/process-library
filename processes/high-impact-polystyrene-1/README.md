# High-impact polystyrene

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage plant for 60 kt/a of high-impact polystyrene (HIPS) by continuous bulk
polymerisation of styrene with dissolved polybutadiene rubber, the process the EU Polymers BREF
(2007) describes for HIPS. Bales of rubber (from `processes/polybutadiene-1`) are ground and
dissolved in styrene (from `processes/styrene-1`) and recovered monomer with mineral oil and
antioxidant. The solution is polymerised by heat in a high-shear stirred prepolymeriser R-101 at
400 K, where the rubber particles form, and in three plug-flow towers R-102 up to 433 K, to 76 %
conversion. It is heated to 503 K and devolatilised at 4 and 1 kPa(a); the vapours are condensed
and recycled, 1.25 % purged to the thermal oxidiser; the melt is pelletised under water.

It is the plant type of `processes/polystyrene-1` with a rubber section and a different
prepolymeriser. Bulk-suspension HIPS and styrene-butadiene block copolymers are not covered.

Headline numbers and their caveats:
- 0.915 kg of styrene, 0.070 kg of rubber, 0.020 kg of mineral oil and 3 g of antioxidant per kg
  of pellets. The product's composition is set from the BREF, so the styrene agrees with the
  BREF's 0.915 t/t almost by construction; purge, off-spec polymer, residual monomer and vent are
  the losses (D-012).
- **Grafting, gel content, particle size and phase inversion are not modelled**, and no product
  property such as impact strength is claimed (L-1). These are what makes the product HIPS.
- The conversions (0.34 and 0.64 per pass), the devolatilisers' recoveries and all electric
  powers are ASSUMED; the reactors are sized on residence times from US 4 451 612 A (D-005).
- Heat to cooling water: 0.86 MW from the reactors, 0.57 MW from the vapour condenser, 0.66 MW from
  the pelletiser's water; 0.59 MW of hot oil to the devolatilisers; 526 kW of electricity. Energy
  0.54 GJ/t, below the BREF's 1.48 to 1.80 GJ/t, which counts more than the line (D-012).
- Runaway (hand screening, D-010): if the cooling failed and the remaining styrene polymerised,
  the prepolymeriser's content would rise about 230 K and the towers' outlet about 83 K.
- The LCI is gate to gate and preliminary; its links, proxies and exclusions are in D-011.

| path | what |
|---|---|
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site, assumptions |
| `process/materials.yaml`, `reactions.yaml`, `flowsheet.yaml` | components, the polymerisation, blocks, steps, streams, the tear and the five design specifications: the source of the generated BFD and PFD (`process/*.xml`) |
| `scripts/hips_balance.py` | the independent balance, the rubber solution's temperature, the duties of E-101, E-103 and the pelletiser, and the checks DESIGN.md quotes |
| `equipment/equipment-list.yaml` | the items the PFD links to, with ASSUMED sizes |
| `piping/line-list.yaml`, `control/instrument-list.yaml` | lists at concept: the PFD's lines with a first-pass DN, and the control, analysis and proposed trip functions (D-013) |
| `scripts/line_sizes.py` | the line list's DN, calculated from the flowsheet and compared with the list (D-013) |
| `lca/` | the preliminary gate-to-gate LCI (`lca.yaml`, `mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |

The other control files (loops, sequences, trips, philosophy), the layout and safety folders are
the empty scaffold of `cheme init`: nothing is designed there yet.

## Working here

The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core) (1.17 or later). The
skills in `.claude/skills/` are not in git: run `cheme skills update` once after cloning.

```sh
cheme validate                    # after every change
cheme process propagate --fill    # the specs, the recycle, the reactors and their duties
cheme run scripts/hips_balance.py # the independent balance and the heats core does not give
cheme run scripts/line_sizes.py   # the line list's DN against the flowsheet
cheme process build               # BFD and PFD from process/*.yaml
cheme assess lca --write          # the preliminary LCI
```

Data and designs are under CC BY 4.0 (`LICENSE-DATA`), scripts under AGPL-3.0-or-later
(`LICENSE`).
