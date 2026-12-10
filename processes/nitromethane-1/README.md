# nitromethane-1: nitromethane and co-products by vapour-phase propane nitration

Concept-stage process entry (maturity `concept`, review status `unreviewed`): propane and nitric acid react in
the vapour phase to a fixed mix of nitromethane, nitroethane, 2-nitropropane and 1-nitropropane, which are
quenched, separated and distilled. 5 kt/a nitromethane (625 kg/h) with 3.8 kg of the three other nitroalkanes
per kg. A multi-output process: the cradle-to-gate LCI per kg nitromethane is allocated **by mass** between
the four (DESIGN.md D-008).

| what | where |
|---|---|
| decisions, assumptions, open items | `DESIGN.md` |
| process description | `process/narrative.md` |
| balanced block and process flow diagrams (generated) | `process/BFD.xml`, `process/PFD.xml`, from `process/flowsheet.yaml` |
| components, reactions | `process/materials.yaml`, `process/reactions.yaml` |
| balance behind the flowsheet values | `scripts/nm_balance.py` (`cheme run scripts/nm_balance.py`); generators `scripts/gen_materials.py`, `scripts/gen_reactions.py`, `scripts/gen_flowsheet.py` |
| LCI, allocation, first LCA result, gaps | `lca/` (`lca.yaml`, `results.md`, `gaps.csv`, `dataset.yaml`, `mappings.yaml`) |

What it is not: a kinetic design. The split of the propane that reacts, the nitric acid consumption, the
recoveries, the column cuts and every duty are assumed values (marked ASSUMED); the mix of the four products and
the reactor conditions are published values (US 8,410,323 B2, other patents in `process.yaml`). The climate
result is a partial screening value (nitric acid, propane, steam and wastewater backgrounds are gaps in the
stand-alone study; the Atlas build links them) dominated by an assumed N2O emission (DESIGN.md D-009 gives the range).

Commands: `cheme fmt`, `cheme validate`, `cheme process build`, `cheme process streams`, `cheme process propagate
--check`, `cheme assess lca --check`, `cheme assess metrics`, `cheme process reactor-hazards`.
Licence: data and designs CC BY 4.0; scripts AGPL-3.0-or-later.
