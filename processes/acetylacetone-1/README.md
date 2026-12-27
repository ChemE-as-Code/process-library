# Acetylacetone (2,4-pentanedione)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept plant (issue #1492) that makes acetylacetone from acetic acid and acetone: acetic acid is
cracked to ketene, ketene adds to acetone to give isopropenyl acetate, and the ester rearranges in a
heated tube at 803 K. The effluent is quenched with cooled column bottoms and distilled. Metal
acetylacetonates and the other two routes are not modelled (DESIGN.md D-001).

Calculated for the design case (process/flowsheet.yaml):

| | per kg of product | |
|---|---|---|
| Product | 625.0 kg/h, 5 kt/a (ASSUMED) | 99.86 wt% acetylacetone |
| Acetic acid | 1.184 kg | stoichiometric floor 0.600 |
| Acetone | 0.755 kg | floor 0.580; one patent's plant examples 0.91 to 0.99 |
| Steam | 2.54 kWh | no heat integration |
| Electricity | 0.439 kWh | 0.353 for the rearrangement tubes |
| Organic residue | 0.461 kg | to incineration, with the sulfuric acid |
| Wastewater | 0.346 kg | reaction water of the cracking |

Read these before using a number:

- The yields are worked examples of patents from different decades, put in series. The largest lever is
  the ester yield on ketene fed: 0.71 is used, the optimistic end; at the 0.43 of another patent the acid
  use rises to 1.95 kg per kg (D-006).
- The purity follows from ASSUMED column splits. No measured vapour-liquid data was found and no
  simulator was run (D-009, D-011).
- Moist acetylacetone corrodes metals: product storage, rundown, vacuum columns and the residue system
  are specified lined or non-metallic; only the dry reaction and quench section is stainless (D-010).
- The LCI is preliminary (`lca/README.md`).

`cheme process propagate` solves the balance with four recycles and two specifications;
`cheme run scripts/balance.py` solves it again on its own and gives duties, furnace and column checks.
See [DESIGN.md](DESIGN.md), the [BFD](process/BFD.xml) and the [PFD](process/PFD.xml).
