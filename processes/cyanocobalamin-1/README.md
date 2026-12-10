# Cyanocobalamin (vitamin B12) by aerobic fed-batch fermentation (concept)

A concept design of a plant that makes 9.8 t/a of dried crystalline cyanocobalamin: sixteen
120 m3 aerobic fed-batch fermenters on beet molasses, heat extraction of the corrinoids, cyanidation,
decanter and ceramic ultrafiltration, macroporous-resin adsorption and acetone elution, an alumina
polish, antisolvent crystallisation with acetone, vacuum drying, acetone recovery, cyanide destruction
and anaerobic treatment of the effluent with a biogas boiler. Issue
[#1406](https://github.com/ChemE-as-Code/process-library/issues/1406).

**Not a validated process.** It is built from the open sources named in `DESIGN.md` and a long list
of engineering assumptions. No fermentation kinetics set of the production strain is published, so the
culture is three yield stages (growth, product formation, maintenance) checked by core's fermenter
model for oxygen uptake, kLa, air, power and heat; the downstream yields (except the resin's), the
column capacities, the crystallisation yield and every LCA background factor are ASSUMED. It has not
been reviewed.

## The process

| | |
|---|---|
| Medium | beet molasses (sucrose 15.6 t a batch), corn steep liquor, betaine, DMBI, cobalt chloride, phosphate; continuous sterilisation |
| Fermentation | seed 1 m3 and 10 m3, then 105 m3 fed batch at 303 K, 190 h, 29 kg/m3 of cells, 0.2135 kg/m3 of cyanocobalamin (0.4 vvm, 0.5 kW/m3 gassed, kLa 276 per h against 125 required, peak OUR 36 mmol/(L h)) |
| Extraction and clarification | 383 K for 10 min, decanter, ceramic UF: 94 % of the corrinoid kept |
| Cyanidation | sodium cyanide 1.25 mol per mol, pH 10.5, closed tank; residual cyanide destroyed with alkaline peroxide |
| Purification | resin (86 %), alumina (92 %), crystallisation (92 %), filter and dryer (99 %): 67 % overall from the broth |
| Solvent | 70 wt% aqueous acetone eluent, 3.5 kg of acetone per kg of water as antisolvent, 95 % recovered: 81 kg fresh per kg of product |
| Effluent | digester (biogas, a fifth burned for the sterilisation and extraction heat), aerobic polishing |
| Plant | 16 fermenters staggered, a batch every 13.375 h, 628 batches in 8400 h |

## Per kg of dried product (96.2 wt% cyanocobalamin)

| | |
|---|---|
| Molasses / process water / fresh acetone | 2.0 t / 7.5 t / 81 kg |
| Electricity | 2.12 MWh (fermenters 1.98 MWh); purchased steam heat 0.66 MWh |
| Cobalt chloride hexahydrate / sodium cyanide | 0.56 kg (0.139 kg Co) / 0.061 kg |
| PMI (cyanocobalamin basis) | 10 750 kg/kg (water 8 845, reagents 1 820, solvent 84) |
| Climate change, cradle-to-gate, ASSUMED proxy factors | 2.76 t CO2-eq (China grid and coal steam; see `lca/sensitivity.md`) |
| Cobalt to the effluent | 0.097 kg (70 % of the cobalt fed), carbon and cobalt balances closed (`checks/balances.md`) |

## Files

`process.yaml` the Atlas manifest; `DESIGN.md` decisions D-001 to D-014, sources, limits, open items;
`process/` design basis, components, reactions, recipe, flowsheet and the generated BFD and PFD;
`scripts/` the batch arithmetic (`b12_calc.py`), the generator of the process files (`b12_build.py`),
the LCA files (`b12_lca.py`), the element balances and the sensitivity; `lca/` the screening LCA;
`checks/` PMI and balances. The files `process/materials.yaml`, `reactions.yaml`, `flowsheet.yaml` and
`lca/lca.yaml`, `lca/factors.yaml` are generated: change the scripts.

```sh
cheme process propagate --fill && cheme process streams     # balances
cheme process fermenter && cheme process columns && cheme process recipe
cheme assess lca --check && cheme assess metrics --component B12S
```

Needs cheme-as-code core 2513faf or later (the fermenter, column, lump, recipe and metrics features).
