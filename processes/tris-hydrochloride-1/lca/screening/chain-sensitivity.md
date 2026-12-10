# Sensitivity of the screening chain of tris-hydrochloride-1 (scripts/lca_sensitivity.py)

Not a library LCA output: arithmetic on lca/screening/chain-contributions.csv (scripts/lca_chain.py) and tris-1's lca/screening/chain-sensitivity.csv (unrounded). Climate change, kg CO2-eq per kg of tris hydrochloride, cradle-to-gate; base case 7.03 (partial: the gaps are listed in lca/screening/chain-results.md; the ethanol, 0.227 kg per kg, is one). Tris-1's chain 7.01 per kg of base as linked here. The scalings are ASSUMED ranges.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain; tris-1 with its nitromethane placeholder) | 7.03 | +0 % |
| base: nitromethane-1 foreground only (LOWER BOUND) (7.65 per kg of base) | 7.53 | +7 % |
| base: nitromethane-1 chained, mass allocation (8.90 per kg of base) | 8.49 | +21 % |
| base: nitromethane-1 chained, N2O x 3 (11.30 per kg of base) | 10.35 | +47 % |
| base: tris-1 best case (6.09 per kg of base) | 6.32 | -10 % |
| base: tris-1 worst case (12.73 per kg of base) | 11.44 | +63 % |
| base: tris-1 steam at the low end (6.17 per kg of base) | 6.38 | -9 % |
| base nitromethane-1 chained, plus the ethanol at an ASSUMED 1.0 kg CO2-eq/kg (a gap in the chain) | 8.71 | +24 % |
| base nitromethane-1 chained, plus the ethanol at an ASSUMED 2.0 kg CO2-eq/kg | 8.94 | +27 % |
| ethanol recovery as first built (99 %, no 5 % loss): make-up 3.8 g/kg, no ethanol incinerated | 6.80 | -3 % |
| plus the sea leg of the base from the US Gulf Coast (9000 km at an ASSUMED 0.015 kg CO2-eq/tkm) | 7.13 | +1 % |
| LP steam x 0.6 (reflux 0.5, heat recovery) | 6.71 | -5 % |
| LP steam x 1.2 | 7.19 | +2 % |
| without the GMP finishing area (sub-activity removed) | 6.92 | -1 % |
| GMP finishing area x 3 (a larger or a grade C room) | 7.23 | +3 % |
| hydrochloric acid x 2 (the chlorine chain is partial in the chain) | 7.24 | +3 % |
| grid electricity x 0 (renewable power, German site) | 6.79 | -3 % |
| crystallisation yield 60 % per pass instead of 80 % (more recycle: steam x 1.4) | 7.35 | +5 % |
