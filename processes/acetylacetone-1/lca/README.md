# Life cycle inventory

`lca.yaml` states the goal, boundary and every exchange; `mappings.yaml` links them for the Atlas
LCI; `cheme assess lca --write` writes `inventory.csv`, `gaps.csv`, `dataset.yaml`, `results.*` and
`manifest.json` (never edit those by hand). Preliminary and unreviewed, gate-to-gate, per kg of
product, no allocation.

- Linked to library producers: acetone (`acetone-1`), acetic acid (`acetic-acid-1`), sulfuric acid
  (`sulfuric-acid-1`), ammonia (`ammonia-1`).
- The study itself links no background, so `gaps.csv` lists every bought input, utility and waste
  with the activity it should connect to; a gap is never zero.
- Not counted: nitrogen oxides, carbon monoxide and unburnt organics of the furnace, fugitive
  losses, and the carbon dioxide of the residue's incineration (DESIGN.md D-012).
- The amounts rest on patent yields put in series, not on a plant (DESIGN.md D-004, D-006, D-008).
