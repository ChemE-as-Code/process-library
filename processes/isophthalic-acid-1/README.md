# Purified isophthalic acid by air oxidation of m-xylene and hydropurification

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown, diagrams generated from the flowsheet. Edited by people and by coding agents (Claude
Code), checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for purified isophthalic acid (PIA), the comonomer of bottle-grade PET and of
unsaturated polyesters. m-Xylene is oxidised by air in acetic acid with cobalt and manganese
acetates and a bromide promoter at 473 K and 2000 kPa(a): C8H10 + 3 O2 -> C8H6O4 + 2 H2O. The
reaction heat boils the solvent and raises LP steam. The crude acid is crystallised to 363 K under
vacuum, filtered and dried; 80 % of the mother liquor returns to the reactor and 20 % goes to a
residue still (LP steam, then hot oil for the last of the solvent). A dehydration column removes the water; the off-gas is scrubbed, catalytically
oxidised, expanded on the air compressor's shaft, cooled and scrubbed with caustic. The crude acid is then
dissolved in water at 495 K and 3135 kPa(a), hydrogenated over palladium on carbon, crystallised in
three flash stages to 373 K, filtered and dried; a quarter of that mother liquor is recycled.

It is the sister of [`terephthalic-acid-1`](../terephthalic-acid-1/). The difference is solubility:
isophthalic acid dissolves about ten times better in acetic acid, so more of it stays in the
crystallisers' mother liquor, and far better in water, so its purification runs 63 K colder
(DESIGN.md D-001).

`cheme process propagate` solves the whole material balance: five design specifications (the
m-xylene for 50 kt/a, the acetic acid and hydrobromic acid make-ups, the air, the purification
water) with three tear streams. Needs cheme-as-code 1.17.

Headline numbers and their caveats:
- 50 kt/a of PIA (6.25 t/h, ASSUMED), 99.99 wt% with 22 ppm 3-carboxybenzaldehyde and 74 ppm
  m-toluic acid.
- Per kg of PIA: 0.690 kg m-xylene (92.6 mol% yield; stoichiometry needs 0.639 kg), 55.0 g acetic
  acid, 1.71 g hydrobromic acid 48 wt%, 0.047 g hydrogen, 0.55 g caustic soda 50 wt%, 3.90 kg air,
  1.91 kg demineralised water; 0.219 kWh electricity, 0.444 kWh hot-oil heat, 1.699 kWh to
  cooling water (0.252 of it the air compressor's two intercoolers, 0.059 the off-gas cooler ahead of
  the caustic scrubber); 1.70 kWh of LP steam exported.
- **The m-xylene and the acetic acid are inputs, not results.** The conversions are ASSUMED and tuned
  to a patent's figures for an existing 50 kt/a plant (CN 109251139 A: 690 kg and 55 kg per t).
- 215 g of fossil CO2 per kg to air, an upper value: the 6 % of the m-xylene that no source locates is
  counted as burnt (DESIGN.md D-004). 2.085 kg of wastewater per kg.
- The off-gas holds 4.0 mol% oxygen after the absorber, 2.4 times below the limiting oxygen
  concentration found for acetic acid (D-010).
- Every separation is a component split with ASSUMED shares; the off-gas's water and acetic acid are
  held at saturation by Raoult's law (D-005). No property package covers these
  liquids. Neither DWSIM nor Aspen Plus was run (L-1 to L-3).
- The LCI gives 8.1 % of the burdens to the exported steam, by exergy. It links acetic acid,
  hydrobromic acid, hydrogen and caustic. **m-Xylene, the largest input, is a reported gap:** the
  library has no producer. `pet-1` links this product.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml`, `process/simulation.yaml` | components, blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | how the plant works and is meant to be run |
| `equipment/equipment-list.yaml` | equipment list |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties, powers and temperatures core does not calculate (D-009) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## How this repository works

- **This folder holds the plant**: diagrams, lists, decisions. It does not hold the tools.
- **The tools come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core)**, installed once on
  your computer (`uv tool install git+https://github.com/ChemE-as-Code/core.git`).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later (`LICENSE`).

## Working here

```sh
cheme validate                  # after every change
cheme check                     # engineering-step gates (--write only at sign-off)
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme process propagate --fill  # the feeds, the recycles, the splits, the reactors' duties
cheme run scripts/balance.py    # the other duties and temperatures, then propagate again
cheme assess lca --write        # the preliminary LCI
```
