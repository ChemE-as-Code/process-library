# Sensitivity of the screening chain of tris-hydrochloride-1 (scripts/lca_sensitivity.py)

Climate change, kg CO2-eq per kg of tris hydrochloride, cradle-to-gate; base case 6.00 (partial: gaps listed in lca/chain-results.md). The scalings are ASSUMED ranges.

| scenario | kg CO2-eq per kg | change |
|---|---|---|
| base case (chain) | 6.00 | +0 % |
| tris base x 0.63 (tris-1 at its best case: steam x 0.5, nitromethane x 0.5, yield 90 %) | 4.25 | -29 % |
| tris base x 1.86 (tris-1 at its worst case: steam x 1.5, nitromethane x 4) | 10.05 | +68 % |
| tris base x 0.8 (tris-1 with its steam x 0.5 only, -20 %) | 5.05 | -16 % |
| base with nitromethane-1, mass allocation (3.21 kg CO2-eq per kg of nitromethane) | 6.56 | +9 % |
| base with nitromethane-1, energy allocation (1.88 kg CO2-eq per kg of nitromethane) | 5.89 | -2 % |
| base with nitromethane-1, N-mole allocation (4.22 kg CO2-eq per kg of nitromethane) | 7.06 | +18 % |
| base with nitromethane-1, N2O 0.15 % (1.4 kg CO2-eq per kg of nitromethane) | 5.65 | -6 % |
| base with nitromethane-1, N2O 3 % (7.3 kg CO2-eq per kg of nitromethane) | 8.60 | +43 % |
| LP steam x 0.5 (heat recovery, MVR on E-101, reflux 1.0) | 5.60 | -7 % |
| LP steam x 1.5 | 6.39 | +7 % |
| without the GMP finishing area (sub-activity removed) | 5.89 | -2 % |
| GMP finishing area x 3 (a larger or a grade C room) | 6.20 | +3 % |
| hydrochloric acid x 2 (the chlorine chain is partial in the chain) | 6.21 | +4 % |
| grid electricity x 0 (renewable power, German site) | 5.75 | -4 % |
| crystallisation yield 60 % per pass instead of 80 % (more recycle: steam x 1.4) | 6.31 | +5 % |
