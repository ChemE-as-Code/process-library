# Sensitivity of the screening chain of tris-1 (scripts/lca_sensitivity.py)

Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py). Climate change, kg CO2-eq per kg of tris base, cradle-to-gate; base case 6.54 (partial: the gaps are listed in lca/screening/chain-results.md). The scalings are ASSUMED ranges. Chain factors used: methanol-1 0.838 per kg, nitric-acid-1 (60 wt%) 0.759 per kg, hydrogen-1 10.82 per kg; the placeholder nitromethane 2.09 per kg; 0.5767 kg of nitromethane per kg of tris.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain; the columns simulated at 1.25 x Rmin, the nitromethane placeholder) | 6.54 | +0 % |
| LP steam, heat-integrated (the pinch target at dTmin 10 K: 6.20 instead of 7.38 kWh/kg) | 6.26 | -4 % |
| LP steam with the columns at 1.05 x Rmin (6.96 kWh/kg, the least reflux a column of about 20 stages runs at) | 6.44 | -2 % |
| LP steam with the columns at 1.5 x Rmin (7.91 kWh/kg) | 6.66 | +2 % |
| solvent recovery as first built (98.5 % and 99.5 %, no 5 % loss): no make-up, no methanol incinerated; methanol-neutral, so no by-product to allocate | 5.73 | -12 % |
| FORMRED does not run: the excess formaldehyde survives (formals) to the purges and effluent: +0.097 kg methanol make-up, -0.006 kg hydrogen, its carbon to CO2 | 6.68 | +2 % |
| yield on nitromethane 78 % instead of 87 % (the first build's purge-limited loop): the three feeds x 1.115 | 6.87 | +5 % |
| yield on nitromethane 90 %: the three feeds x 0.967 | 6.44 | -1 % |
| hydrogen x 0.1 (green hydrogen) | 5.92 | -9 % |
| grid electricity x 0 (renewable power: power, cooling, chilled water, brine, GMP area) | 5.98 | -9 % |
| transport x 2 (1000 km) | 6.73 | +3 % |
| without the GMP finishing sub-activity | 6.51 | -0 % |
| nitromethane placeholder x 0.5 | 5.93 | -9 % |
| nitromethane placeholder x 2 | 7.74 | +18 % |
| nitromethane-1, foreground only, mass allocation (3.207 per kg NM): a LOWER BOUND | 7.18 | +10 % |
| nitromethane-1 chained, mass allocation (5.37 per kg NM: 3.207 + 1.5605 kg acid x 0.759 + 0.7934 kg propane x 0.4658 + 2.4646 kWh steam x 0.2361 + water, cooling water and wastewater 0.023 = 5.37) | 8.43 | +29 % |
| nitromethane-1 chained, energy allocation (x 12.2/20.8) | 7.15 | +9 % |
| nitromethane-1 chained, N-mole shares (x 27.3/20.8) | 9.39 | +44 % |
| nitromethane-1 chained, N2O x 3 (its ASSUMED N2O, 2.085 of the 3.207) | 10.83 | +66 % |
| nitromethane-1 chained, N2O abated by 90 % | 7.34 | +12 % |
| best case: steam heat-integrated, nitromethane-1 chained with N2O abated by 90 %, yield 90 %, recovery as first built | 6.17 | -6 % |
| worst case: steam with the columns at 1.5 x Rmin, nitromethane-1 chained with N2O x 3, yield 78 %, FORMRED does not run | 11.94 | +83 % |
