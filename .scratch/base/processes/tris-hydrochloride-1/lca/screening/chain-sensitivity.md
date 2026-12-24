# Sensitivity of the screening chain of tris-hydrochloride-1 (scripts/lca_sensitivity.py)

Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py) and tris-1's lca/screening/chain-sensitivity.csv (unrounded). Climate change, kg CO2-eq per kg of tris hydrochloride, cradle-to-gate; base case 6.98 (partial: the gaps are listed in lca/screening/chain-results.md; the ethanol, 0.226 kg per kg, is one). Tris-1's chain 6.54 per kg of base as linked here. The scalings are ASSUMED ranges.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain; tris-1 with its nitromethane placeholder) | 6.98 | +0 % |
| base: nitromethane-1 foreground only (LOWER BOUND) (7.18 per kg of base) | 7.48 | +7 % |
| base: nitromethane-1 chained, mass allocation (8.43 per kg of base) | 8.44 | +21 % |
| base: nitromethane-1 chained, N2O x 3 (10.83 per kg of base) | 10.29 | +47 % |
| base: tris-1 best case (6.17 per kg of base) | 6.70 | -4 % |
| base: tris-1 worst case (11.94 per kg of base) | 11.14 | +60 % |
| base: tris-1 steam heat-integrated (6.26 per kg of base) | 6.77 | -3 % |
| base nitromethane-1 chained, plus the ethanol at an ASSUMED 1.0 kg CO2-eq/kg (a gap in the chain) | 8.67 | +24 % |
| base nitromethane-1 chained, plus the ethanol at an ASSUMED 2.0 kg CO2-eq/kg | 8.89 | +27 % |
| ethanol recovery as first built (99 %, no 5 % loss): make-up 3.8 g/kg, no ethanol incinerated | 6.75 | -3 % |
| plus the sea leg of the base from the US Gulf Coast (9000 km at an ASSUMED 0.015 kg CO2-eq/tkm) | 7.09 | +1 % |
| LP steam, heat-integrated (the pinch target at dTmin 10 K: 4.23 instead of 4.75 kWh/kg) | 6.86 | -2 % |
| LP steam with C-101 at 1.05 x Rmin (4.30 kWh/kg, about 65 stages) | 6.87 | -2 % |
| LP steam with C-101 at 1.5 x Rmin (5.33 kWh/kg) | 7.12 | +2 % |
| without the GMP finishing area (sub-activity removed) | 6.88 | -1 % |
| GMP finishing area x 3 (a larger or a grade C room) | 7.19 | +3 % |
| hydrochloric acid x 2 (the chlorine chain is partial in the chain) | 7.19 | +3 % |
| grid electricity x 0 (renewable power, German site) | 6.74 | -4 % |
| crystallisation yield 60 % per pass instead of 80 % (more recycle: steam x 1.4) | 7.43 | +6 % |
