# Climate result of cocarboxylase-1: lower bound, best estimate, range (scripts/lca_range.py)

Not a library LCA output: arithmetic on core's results (lca/results.csv, the screening chain's lca/screening/chain-contributions.csv) and the E-502 options (lca/screening/evaporator-options.md). Climate change, kg CO2-eq per kg of cocarboxylase tetrahydrate, cradle-to-gate, design case. The gaps left (the ferric phosphate sludge's disposal, the upstream entries' own gaps; lca/screening/chain-results.md) are in none of these numbers and can only add.

| quantity | kg CO2-eq per kg | how |
|---|---|---|
| lower bound | 58.2 | the library's result (lca/results.md): thiamine, hydrochloric acid and methanol left as gaps; the first version gave 49.7 before the ferric chloride, resins and extractant had factors |
| best screening estimate | 92.5 | the screening chain (core): thiamine at thiamine-1's chain (25.6 per kg x 1.28988 kg), HCl and methanol at hydrogen-chloride-1 and methanol-1 |
| range | 80.0 to 137.4 | each group at its low or high factor below, together |

| group | best | low x | high x | basis |
|---|---|---|---|---|
| thiamine | 33.04 | 0.68 | 1.66 | thiamine-1's screening range (processes/thiamine-1/lca/screening/chain-range.md) |
| hcl-methanol | 1.26 | 0.80 | 1.30 | hydrogen-chloride-1 and methanol-1 chained on open factors, concept-stage entries with gaps: x0.8 to x1.3 (ASSUMED) |
| phosphorus | 8.46 | 1.00 | 2.00 | wet-process P2O5 (Alimatun et al. 2024) is a lower bound for furnace P2O5 and purified acid: x1 to x2 (ASSUMED) |
| ferric-chloride | 7.15 | 0.86 | 2.15 | 0.34 to 0.85 kg CO2-eq per kg FeCl3 against the 0.395 used: a producer's 0.34 per kg of 40 % solution read per kg of FeCl3 (low) or per kg of solution (high; Ferr-Tech press release, 4 Sep 2025, basis not stated) |
| resins | 1.16 | 0.50 | 3.00 | an acrylic resin's PCF for polystyrene resins: x0.5 to x3 (ASSUMED) |
| extractant | 0.20 | 0.50 | 2.00 | stoichiometric proxy: x0.5 to x2 (ASSUMED) |
| grid | 6.28 | 1.00 | 1.58 | UK grid factor (0.184) for the German site: x1.58 is the German generation intensity of eea-ener038-2024 (0.291 kg CO2e/kWh) over it |
| other | 34.92 | 1.00 | 1.00 | steam (site gas boiler), caustic soda (Euro Chlor 2022), water, wastewater: unchanged |

## E-502 options (lca/screening/evaporator-options.md) applied to the results

| E-502 | E-502 kg CO2-eq/kg | lower bound | best estimate |
|---|---|---|---|
| single effect (base) | 26.5 | 58.2 | 92.5 |
| 2 effects | 14.0 | 45.6 | 79.9 |
| 3 effects | 10.0 | 41.7 | 76.0 |
| MVR | 5.7 | 37.4 | 71.7 |

## The azeotrope's consequence (sensitivity, not in the base)

If the batch evaporation drives the syrup to the azeotrope (23.4 wt% HCl), E-502 removes 88.2 % of the HCl, not 95.0 %: 0.91 kg HCl per kg of product more go to FL101's vent and the absorber (2.75 kg more 33 % HCl make-up at 0.095, 4.97 kg more 20 % NaOH at 0.132): +0.92 kg CO2-eq per kg (best 93.4).
