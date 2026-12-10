# Sensitivity of the screening chain of tris-1 (scripts/lca_sensitivity.py)

Climate change, kg CO2-eq per kg of tris base, cradle-to-gate; base case 6.11 (partial: gaps listed in lca/chain-results.md). The scalings are ASSUMED ranges.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain) | 6.11 | +0 % |
| LP steam x 0.5 (heat integration or MVR on the columns, reflux 1.0) | 4.90 | -20 % |
| LP steam x 1.5 (no recovery of the feed exchangers, reflux 2.0) | 7.33 | +20 % |
| nitromethane placeholder x 0.5 (a better route than the 50 % placeholder) | 5.44 | -11 % |
| nitromethane placeholder x 2 (a poorer route) | 7.46 | +22 % |
| nitromethane placeholder x 4 | 10.15 | +66 % |
| yield on nitromethane 90 % instead of 78 % (mother-liquor purge 2 % instead of 6 %): the three feeds x 0.867 | 5.67 | -7 % |
| formalin x 1.5 (the methanol's reforming CO2 is missing in the chain) | 6.71 | +10 % |
| hydrogen x 0.1 (green hydrogen) | 5.42 | -11 % |
| grid electricity x 0 (renewable power: power, cooling water and brine) | 5.73 | -6 % |
| nitromethane-1 instead of the placeholder, mass allocation (3.21 kg CO2-eq per kg of nitromethane) | 6.84 | +12 % |
| nitromethane-1 instead of the placeholder, energy allocation (1.88 kg CO2-eq per kg of nitromethane) | 5.98 | -2 % |
| nitromethane-1 instead of the placeholder, N-mole allocation (4.22 kg CO2-eq per kg of nitromethane) | 7.49 | +23 % |
| nitromethane-1 instead of the placeholder, N2O 0.15 % (1.4 kg CO2-eq per kg of nitromethane) | 5.67 | -7 % |
| nitromethane-1 instead of the placeholder, N2O 3 % (7.3 kg CO2-eq per kg of nitromethane) | 9.48 | +55 % |
| steam x 0.5, nitromethane x 0.5, yield 90 % | 3.87 | -37 % |
| steam x 1.5, nitromethane x 4, yield 78 % | 11.37 | +86 % |
