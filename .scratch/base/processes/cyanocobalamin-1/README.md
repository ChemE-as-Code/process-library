# Cyanocobalamin (vitamin B12) by aerobic fed-batch fermentation (concept)

A concept design of a plant that makes 9.8 t/a of dried crystalline cyanocobalamin: sixteen
120 m3 aerobic fed-batch fermenters on beet molasses, acid and heat release of the corrinoids, neutralisation and cyanidation,
decanter and ceramic ultrafiltration, macroporous-resin adsorption and acetone elution, an alumina
polish, antisolvent crystallisation with acetone, vacuum drying, acetone recovery, cyanide destruction
and anaerobic treatment of the effluent with a biogas boiler, then activated sludge with nitrogen and
phosphorus removal (screening). Issue
[#1406](https://github.com/ChemE-as-Code/process-library/issues/1406).

**Not a validated process.** It is built from the open sources named in `DESIGN.md` and a long list
of engineering assumptions. No fermentation kinetics set of the production strain is published, so the
culture is three yield stages (growth, product formation, maintenance) checked by core's fermenter
model for oxygen uptake, kLa, air, power and heat; the downstream yields (the resin's included), the
column capacities, the crystallisation yield and every LCA background factor are ASSUMED. It has not
been reviewed.

## The process

| | |
|---|---|
| Medium | beet molasses (sucrose 15.6 t a batch), corn steep liquor, betaine, DMBI, cobalt chloride, phosphate; continuous sterilisation |
| Fermentation | seed 1 m3 and 10 m3, then 105 m3 fed batch at 303 K, 190 h, 29 kg/m3 of cells, 0.2135 kg/m3 of cyanocobalamin (0.4 vvm, 0.5 kW/m3 gassed, kLa 276 per h against 125 required, peak OUR 36 mmol/(L h)) |
| Release and clarification | pH 4 (sulfuric acid), 383 K for 10 min, decanter, ceramic UF: 94 % of the corrinoid kept |
| Neutralisation and cyanidation | sodium hydroxide back to pH 10.5, sodium cyanide 1.25 mol per mol, closed tank; residual cyanide destroyed with alkaline peroxide |
| Purification | resin (86 %), alumina (92 %), crystallisation (92 %), filter and dryer (99 %): 67 % overall from the broth |
| Solvent | 70 wt% aqueous acetone eluent, 3.5 kg of acetone per kg of water as antisolvent, 95 % recovered: 81 kg fresh per kg of product |
| Effluent | digester (its biogas fired in the boiler for all the site heat, the surplus fifth of the methane flared; 1.5 % fugitive; no credit), then activated sludge with nitrification, denitrification and ferric chloride for phosphorus (screening: 264 kWh, 9.4 kg FeCl3, 1.85 kg N2O per kg); the cobalt (11 mg/L, ASSUMED to the iron sludge) and the sulfate are NOT treated as designed |
| Plant | 16 fermenters staggered, a batch every 13.375 h, 628 batches in 8400 h |

## Per kg of dried product (96.2 wt% cyanocobalamin)

| | |
|---|---|
| Molasses / process water / fresh acetone | 2.0 t / 7.5 t / 81 kg |
| Electricity / heat | 2.14 MWh (fermenters 2.10 MWh with the seed train) and 0.28 MWh for the effluent treatment / 1.25 MWh from the plant's own biogas boiler (0.98 MWh process heat, 0.28 MWh finishing-suite air and steam-in-place), no purchased steam |
| Cobalt chloride hexahydrate / sodium cyanide | 0.56 kg (0.139 kg Co) / 0.061 kg |
| PMI (cyanocobalamin basis) | 10 836 kg/kg (water 8 892, reagents 1 847, solvent 84, consumables 13); 10 424 per kg of dried product |
| Climate change, cradle-to-gate | 3.29 t CO2-eq (3288.5 kg): a screening, UNVALIDATED number dominated by assumed values (the flowsheet's grid electricity 34 %, the effluent treatment 21 %, most of it N2O, molasses 18 %, fossil CO2 of the acetone, DMBI and cyanide carbon 6 %), no surplus-biogas credit; one-at-a-time sensitivity 2.49-4.17 t (`lca/sensitivity.md`); no published B12 LCA exists |
| Cobalt to the effluent | 0.097 kg (70 % of the cobalt fed), carbon and cobalt balances closed (`checks/balances.md`) |

## Files

`process.yaml` the Atlas manifest; `DESIGN.md` decisions D-001 to D-014, sources, limits, open items;
`process/` design basis, components, reactions, recipe, flowsheet and the generated BFD and PFD;
`scripts/` the batch arithmetic (`b12_calc.py`), the generator of the process files (`b12_build.py`),
the LCA files (`b12_lca.py`), the element balances and the sensitivity; `lca/` the screening LCA;
`checks/` PMI and balances. The files `process/materials.yaml`, `reactions.yaml`, `flowsheet.yaml` and
`lca/lca.yaml`, `lca/factors.yaml` are generated: change the scripts.

```sh
python scripts/b12_build.py && python scripts/b12_lca.py     # generated files
cheme process propagate --fill && cheme process streams     # balances
cheme process fermenter && cheme process columns && cheme process recipe
cheme assess lca --check && cheme assess metrics --component B12S
```

Reproduces with the library's pinned core, cheme 1.14.0 (commit 067587fa); the scripts need numpy and PyYAML (the cheme environment has them).
