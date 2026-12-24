# Range of thiamine-1's screening chain (scripts/lca_range.py)

Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py). Climate change, kg CO2-eq per kg of thiamine chloride hydrochloride, cradle-to-gate, economic allocation shares of D-014 (thiamine 95.7 %) unless stated. The chain's remaining gaps (lca/screening/chain-results.md) are in none of these numbers and can only add.

| quantity | kg CO2-eq per kg | how |
|---|---|---|
| best screening estimate | 25.6 | the chain total (core) |
| floor (lower bound of the screening) | 14.0 | the chain without the ten proxies of chemicals no library process makes (11.64) |
| low end of the range | 17.5 | every group at its low factor |
| high end of the range | 42.4 | every group at its high factor, all burdens to the thiamine (share 1 instead of 0.957) |

| group | kg CO2-eq per kg (best) | low | high | basis of the range |
|---|---|---|---|---|
| proxy | 11.64 | x0.5 | x2 | stoichiometric Tier 0 proxies and the European butanol eco-profile: x0.5 to x2 (ASSUMED; a Tier 0 estimate leaves out solvents, purification and most of the energy of a multi-step fine-chemical synthesis, so its error is mostly upwards) |
| library | 4.01 | x0.8 | x1.3 | the library's concept-stage upstream entries, themselves with gaps: x0.8 to x1.3 (ASSUMED) |
| steam | 3.13 | x1 | x1.69 | steam from natural gas (base) to coal: x1.69 is the ratio of the IPCC 2006 default CO2 factors of other bituminous coal (94 600 kg/TJ) and natural gas (56 100 kg/TJ), 2006 IPCC Guidelines Vol. 2 ch. 2 Table 2.2, at the same boiler efficiency |
| ww-carbon | 3.07 | x0.5 | x1 | the effluent's organic carbon: half to the sludge or not oxidised (low) to all oxidised to CO2 (base and high) |
| other | 3.76 | x1 | x1 | electricity (Ember 2025, China), cooling water, process water, the incinerated residues' carbon and the plant's own CO2: unchanged |
