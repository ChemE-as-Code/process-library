# 2-Phenylphenol from cyclohexanone (hydrogen co-product)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: engineering lists as YAML, decisions and progress as
Markdown. Edited by people and by coding agents (Claude Code), checked by
[`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous 5 kt/a plant for 2-phenylphenol (ortho-phenylphenol) from cyclohexanone (issue
ChemE-as-Code/process-library#1502). Two reactions make the product:

- **condensation**, 2 C6H10O -> C12H18O + H2O, mildly exothermic (-9.1 kJ/mol), liquid-phase over
  a solid acid catalyst at 453 K and 250 kPa(a), with the water of reaction carried out of the
  boiling reactor by cyclohexanone vapour, condensed, decanted and the ketone recycled;
- **dehydrogenation**, C12H18O -> C12H10O + 4 H2, strongly endothermic (+236.5 kJ/mol), in the
  vapour phase over a supported platinum catalyst at 633 K and 140 kPa(a) in the radiant tubes of
  a fired heater, with recycle hydrogen as carrier gas.

The effluent is condensed and flashed at 353 K, above the freezing point of the crude; part of the
gas fires the heater's burners and the rest
leaves as a hydrogen-rich co-product. Two vacuum columns and a three-stage melt crystalliser take
the crude to 99.9 wt%, and a flaker turns the melt into flakes. The sodium salt and the route that
recovers the product from the high boilers of chlorobenzene hydrolysis are **not covered**
(DESIGN.md D-001).

Headline numbers and their caveats:
- 5 kt/a of 99.9 wt% 2-phenylphenol flakes (625 kg/h, 8000 h ASSUMED) with 19 kg/h of
  hydrogen-rich co-product gas. No open source gives a real plant's capacity: the size is this
  study's own (D-002).
- 63.9 % of the cyclohexanone converted per pass at 95.5 % selectivity to the dimer
  (US 10,787,409 B1), then the dimer fully converted at 91.89 % selectivity (US 9,669,395 B2).
- **1.423 kg of cyclohexanone per kg of product**, against the stoichiometric 1.153 kg/kg. The
  23 % excess is the lumped condensation heavy (4.5 % of the converted ketone), the three
  dehydrogenation by-products (8.11 %) and the product left in the crystalliser's mother liquor.
- **0.029 kg of net hydrogen per kg of product** exported (0.031 kg/kg of gas, 94.6 wt% H2),
  against the stoichiometric 0.0474
  kg/kg released: the rest fires the heater's burners, so the plant imports no fuel.
- Per kg of product: 0.987 kWh HP steam (4000 kPa(a)), 1.361 kWh to cooling water, 0.0034 kWh
  electricity, 0.226 kg of residue to off-site incineration and 0.141 kg of reaction water to
  treatment. Raising the dehydration vapour takes 67 kW of that steam and condensing it 99 kW of
  the cooling water, and both move with the ASSUMED take-off vapour (D-004, open item O-9).
- The dimer is pumped from C-202's 2.5 kPa(a) to 200 kPa(a) and leaves its vaporiser at **573 K**,
  14 K above its dew point; mixed with the carrier gas it enters the reactor at 562 K, 41 K above
  the mixture's. The coil takes 132 kW and the reactor tubes 334 kW of the heater (D-006).
- The crude leaves the flash drum V-301 at **353 K**, not at cooling-water temperature: it is
  89.7 mol% 2-phenylphenol and starts to crystallise at about 327 K, so the separator, its
  condenser and the line to the first column are kept 26 K above that (D-006, open item O-11).
- The melt crystalliser carries **two** duties, never netted: 66 kW of crystallisation cooling
  (including the product's heat of fusion) and 28 kW of HP steam to remelt the crystallizate, which
  the flaker then freezes again (29 kW). No heat recovery between them is claimed -- the cooling
  leaves below the melting point (D-007, open item O-10).
- Mass, carbon, hydrogen and oxygen each close to better than 0.001 % on the design case.
- The two reactor duties are core's conversion-step duties from formation enthalpies; everything
  else comes from `scripts/balance.py`, which also gives each vacuum column a Fenske minimum-stage
  and an Underwood minimum-reflux check, runs it at 1.3 times the minimum and takes its feed at
  the enthalpy the feed stream really brings (no feed heater is assumed). There is **no**
  rigorous column model and no DWSIM run (DESIGN.md D-009, L-1).
- The LCI allocates between the product and the gas by lower heating value, about 91 % / 9 %
  (D-011).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams, the design specifications and tears, and the reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/narrative.md` | what each block does |
| `equipment/equipment-list.yaml` | equipment list |
| `lca/` | the preliminary cradle-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions and sources, change log, stage definitions |
| `scripts/balance.py` | the duties, temperatures, flash split and column checks core does not calculate |

## How this repository works

- **This repository holds your plant**: drawings, lists, decisions. It does not hold the tools,
  which come from [`cheme-as-code`](https://github.com/ChemE-as-Code/core).
- **Licences.** This folder is part of the ChemE-as-Code process library. Its data and designs are
  under CC BY 4.0 (`LICENSE-DATA`); its skills and scripts are under AGPL-3.0-or-later (`LICENSE`).
  It is public (`publication` in `process.yaml`: public, CC-BY-4.0).

## Working here

```sh
cheme validate                  # after every change
cheme process build             # BFD and PFD from process/*.yaml
cheme process streams           # stream table with provenance, block balances
cheme run scripts/balance.py    # duties, temperatures, flash split, column checks
cheme process propagate --fill  # the feeds, the recycles, the splits and the air
cheme assess lca --write        # the preliminary LCI
```
