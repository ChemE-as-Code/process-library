# TDI

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

BASF’s former Ludwigshafen complex documents the one-site DNT to TDA to TDI chain.
Its phosgenation phase remains OPEN. Both recorded Covestro [plants](../../deployments/toluene-diisocyanate.yaml)
use gas-phase phosgenation. The liquid-phase design follows the BREF (DESIGN.md D-015).

A continuous plant for toluene diisocyanate (TDI, the 80:20 mixture of the 2,4- and 2,6-isomers)
by the route the EU LVOC BREF (2017, Chapter 10) describes, for issue
[#1161](https://github.com/ChemE-as-Code/process-library/issues/1161). Toluene (btx-1) is
nitrated in two stages with mixed acid (nitric acid from nitric-acid-1) to dinitrotoluene (DNT);
the spent sulfuric acid is flashed at 10 kPa(a) back to 91.7 wt% and recycled with a make-up from
sulfuric-acid-1; the crude DNT is washed (acid, alkaline with caustic soda from chlor-alkali-1,
neutral). The DNT is hydrogenated over nickel with hydrogen from hydrogen-1 in a loop reactor, and
the reaction water, the lights with the vicinal toluenediamine and the high boilers are distilled
off, leaving toluenediamine (TDA). The TDA, as a 15 wt% solution in o-dichlorobenzene, is
phosgenated with a 30 wt% phosgene solution (liquid phosgene from phosgene-1) in a cold and a hot
stage; HCl and phosgene are stripped, the phosgene is absorbed in chilled solvent and recycled,
the solvent is distilled off and recycled, and the TDI is distilled off under vacuum. The HCl is
polished to an anhydrous co-product. The phosgene-free route and the other isomer grades are not
covered.

Every flow and composition is calculated by `cheme process propagate` (DWSIM runs only the wash water heater: the other sections are electrolyte or lumped amine and
isocyanate mixtures no qualified package covers, D-013): conversion reactors, component
separators with ASSUMED recovery fractions, three recycles converged at tear streams and ten design
specifications that set the fresh feeds and two splits from the sourced ratios. DESIGN.md lists
the core features used and the core limits hit.

Headline numbers (design case, 8000 h/a) and their caveats:

- 12.5 t/h of TDI (100 kt/a) and 11.0 t/h of HCl gas; the overall yield on toluene is 86 mol%
  (the nitration's side reaction, the vicinal DNT isomers lost to the residue, the hydrogenation
  by-products and the phosgenation residue take the rest).
- Per kg of TDI: 0.615 kg toluene (theoretical 0.529), 1.430 kg of 60 wt% nitric acid, 0.049 kg of
  98.5 wt% sulfuric acid make-up (the acid is reconcentrated and recycled; 0.040 kg per kg of
  DNT against the BREF's about 0.034), 0.082 kg hydrogen, 1.196 kg phosgene, 6.0 g of 50 wt%
  caustic soda, 0.9 g of o-dichlorobenzene make-up; 0.882 kg HCl gas (stoichiometric 0.837) and
  0.054 kg of TDI residue (BREF 0.05) go out, with 1.9 kg of wash and reaction water (0.65 kg
  hydrogenation water per kg of TDA against the BREF's 0.7).
- DNT, TDA and TDI are lumped isomer mixtures (D-006); the 80:20 ratio, the NCO content, the acidity
  and the hydrolysable chlorine of the product are not modelled.
- Every duty is an ASSUMED estimate with its arithmetic in the flowsheet (D-009): 3.5 kWh of steam
  heat per kg of TDI (MP steam 2.6, HP steam 0.8, LP steam 0.07), 5.0 kWh to cooling water (39 % of
  it the 24.5 MW hydrogenation heat, which is not recovered, L-3) and 0.37 kWh of refrigeration;
  no heat integration is assumed and the phosgenation's heat is not credited (L-1), so the steam
  use is an upper estimate.
- Phosgene is the dominant hazard: 14.96 t/h fresh and 37.4 t/h in the 30 % solution to the
  phosgenation (22.4 t/h of it the absorber's recycle); the fresh phosgene is 86 % of what
  phosgene-1 produces. The hazards and what a basic design must add
  are in D-010.

The LCI is preliminary (lca/lca.yaml): toluene, nitric acid, sulfuric acid make-up, caustic soda,
hydrogen and phosgene link their library producers; the Atlas build also links power, cooling
water, demineralised water, refrigeration, the wastewaters and the residues through the library's
shared mappings, and the o-dichlorobenzene make-up through a recorded chlorobenzene proxy (in
`cheme assess lca` the shared links do not apply, and those exchanges are gaps). TDI and HCl share
the burdens by mass (D-011); with that key 53.1 % of the burdens go to the TDI.

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/reactions.yaml`, `process/flowsheet.yaml` | components, reactions, blocks, steps and streams: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `process/simulation.yaml` | the DWSIM scope (the wash water heater) and why the rest is excluded |
| `equipment/equipment-list.yaml` | the equipment of the PFD |
| `lca/` | the preliminary LCI (`lca/lca.yaml`, `lca/mappings.yaml`, outputs of `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions with the source register and core limits, change log, stage definitions |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |

## Working here

```sh
uv tool install 'cheme-as-code[serve] @ git+https://github.com/ChemE-as-Code/core.git'   # once
cheme skills update             # once per clone: installs the agent skills in .claude/skills/
cheme validate                  # after every change
cheme process propagate --check # the balance, recycles and specifications
cheme process streams           # stream table with provenance, block balances
cheme process build             # BFD and PFD from process/*.yaml
cheme assess lca --check        # the LCI outputs are current
```
