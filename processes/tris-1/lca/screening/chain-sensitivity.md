# Sensitivity of the screening chain of tris-1 (scripts/lca_sensitivity.py)

Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py). Climate change, kg CO2-eq per kg of tris base, cradle-to-gate; base case 7.01 (partial: the gaps are listed in lca/screening/chain-results.md). The scalings are ASSUMED ranges. Chain factors used: methanol-1 0.838 per kg, nitric-acid-1 (60 wt%) 0.759 per kg, hydrogen-1 10.82 per kg; the placeholder nitromethane 2.09 per kg; 0.5767 kg of nitromethane per kg of tris.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain; steam at the conservative reflux 1.5, the nitromethane placeholder) | 7.01 | +0 % |
| LP steam at the low end of D-010 (reflux 0.5, 70 % of the sensible heat recovered: 5.83 instead of 9.36 kWh/kg) | 6.18 | -12 % |
| LP steam x 1.2 (reflux 2.0) | 7.45 | +6 % |
| solvent recovery as first built (98.5 % and 99.5 %, no 5 % loss): no make-up, no methanol incinerated; methanol-neutral, so no by-product to allocate | 6.21 | -11 % |
| FORMRED does not run: the excess formaldehyde survives (formals) to the purges and effluent: +0.098 kg methanol make-up, -0.006 kg hydrogen, its carbon to CO2 | 7.16 | +2 % |
| yield on nitromethane 78 % instead of 87 % (the first build's purge-limited loop): the three feeds x 1.115 | 7.35 | +5 % |
| yield on nitromethane 90 %: the three feeds x 0.967 | 6.91 | -1 % |
| hydrogen x 0.1 (green hydrogen) | 6.39 | -9 % |
| grid electricity x 0 (renewable power: power, cooling, chilled water, brine, GMP area) | 6.44 | -8 % |
| transport x 2 (1000 km) | 7.20 | +3 % |
| without the GMP finishing sub-activity | 6.98 | -0 % |
| nitromethane placeholder x 0.5 | 6.41 | -9 % |
| nitromethane placeholder x 2 | 8.21 | +17 % |
| nitromethane-1, foreground only, mass allocation (3.207 per kg NM): a LOWER BOUND | 7.65 | +9 % |
| nitromethane-1 chained, mass allocation (5.37 per kg NM: 3.207 + 1.5605 kg acid x 0.759 + 0.7934 kg propane x 0.4658 + 2.4646 kWh steam x 0.2361 + water, cooling water and wastewater 0.026 = 5.37) | 8.90 | +27 % |
| nitromethane-1 chained, energy allocation (x 12.2/20.8) | 7.62 | +9 % |
| nitromethane-1 chained, N-mole shares (x 27.3/20.8) | 9.87 | +41 % |
| nitromethane-1 chained, N2O x 3 (its ASSUMED N2O, 2.085 of the 3.207) | 11.30 | +61 % |
| nitromethane-1 chained, N2O abated by 90 % | 7.82 | +12 % |
| best case: steam low end, nitromethane-1 chained with N2O abated by 90 %, yield 90 %, recovery as first built | 6.09 | -13 % |
| worst case: steam x 1.2, nitromethane-1 chained with N2O x 3, yield 78 %, FORMRED does not run | 12.73 | +82 % |
