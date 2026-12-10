# E-502 options (scripts/evaporator_options.py)

Not a core model output: hand models on core's data (stream table, HCl-water electrolyte at 298 K, IAPWS-95 water), see the script's docstring and DESIGN.md D-018. Year averages of the TMP strip-eluate evaporator; per kg of product at 0.2532 kg/h. kg CO2-eq of E-502's utilities with the factors of lca/factors.yaml (steam 0.2361, electricity 0.18436, chilled water 0.04609, cooling water 0.00184 per kWh).

## The acid at E-502

- feed S_STRIP 34.33 kg/h, 10.00 wt% HCl on HCl plus water (3.05 mol/kg); vapour S_C2 29.47 kg/h water and 3.21 kg/h HCl (9.8 wt%), syrup S_TMPR 1.652 kg/h
- core electrolyte route (HCl-H2O, 298.15 K): water activity 0.8618, mean activity coefficient 1.336; boiling-point rise of the feed about 2.6 K (Clausius-Clapeyron, ASSUMED to hold at the boiling temperature)
- HCl and water form a maximum-boiling azeotrope: 20.22 wt% HCl at 101.3 kPa (108.58 C) and 23.42 wt% at 6.7 kPa (48.74 C), Bonner and Titus (1930) via US 9,663,427 B2; at E-502's pressure (about 2.3 kPa, below the table's lowest row, so its 6.7 kPa values are used) 23.4 wt%, boiling 10.6 K above water. Below it the vapour is leaner in HCl than the liquid: over 9.86 wt% acid at 40 to 50 C the vapour holds 0.04 to 0.06 mol% HCl against 5.14 mol% in the liquid (US EPA, TRI guidance for hydrochloric acid, EPA 745-B-19-017, 2019, Appendix A, Tables A-1 and A-2)
- the feed (10.0 wt%) and the condensate (9.8 wt%) are below the azeotrope, so the condensate can be the next strip acid (D-017); its strength drifts over a batch (the first vapour is almost water, the last near the azeotrope), as D-017 says
- the syrup: with the esters as bishydrochlorides (0.119 kg/h HCl bound, ASSUMED), its free acid is 5.1 wt% on HCl plus water, below the azeotrope. But a batch that boils off 97 % of the water drives the residue towards the azeotrope, not below the feed: if it ends at 23.4 wt%, the evaporator removes 88.2 % of the HCl, not the flowsheet's 95.0 % (ASSUMED split, D-011). The 0.229 kg/h of HCl (0.91 kg per kg of product) more in the syrup leaves in FL101's vent to the absorber AB-801 (more 20 % NaOH) and is missing from the condensate (more 33 % HCl make-up): see lca/screening/chain-range.md

## Options

| option | LP steam kW | chilled water kW | cooling water kW | electricity kW | steam kWh/kg | electricity kWh/kg | E-502 kg CO2-eq/kg | change | note |
|---|---|---|---|---|---|---|---|---|---|
| single effect (base) | 23.60 | 23.60 | 0.00 | 0.30 | 93.2 | 1.2 | 26.5 | +0.0 | flowsheet Q9, Q10 and PE502 (D-013): 303 K under vacuum, condenser on chilled water |
| 2 effects | 14.56 | 0.00 | 11.42 | 0.40 | 57.5 | 1.6 | 14.0 | -12.6 | forward feed, effect 1 at 80 C (LP steam), last effect's vapour condensing at 40 C on cooling water; boiling-point rises 2.6, 10.6 K; driving difference 26.8 K per effect; feed preheat from 25 C counted |
| 3 effects | 10.31 | 0.00 | 7.15 | 0.50 | 40.7 | 2.0 | 10.0 | -16.5 | forward feed, effect 1 at 80 C (LP steam), last effect's vapour condensing at 40 C on cooling water; boiling-point rises 2.6, 2.6, 10.6 K; driving difference 12.1 K per effect; feed preheat from 25 C counted |
| MVR | 4.31 | 0.00 | 1.22 | 2.33 | 17.0 | 9.2 | 5.7 | -20.8 | single stage at 60 C on the syrup (boiling-point rise 10.2 K, the azeotrope's), 8 K driving difference: pressure ratio 2.34, isentropic efficiency 0.7, drive 0.95: 69 kWh per t of water, COP 10.5; trim steam for the feed preheat, the HCl desorption and 5 % losses; the surplus vented to a small trim condenser |

Checks against open sources: steam per kg of water evaporated (economy) single effect 1.18, two effects 0.73, three effects 0.52 kg/kg, against 1.1 to 1.2, 0.6 to 0.7 and 0.4 t/t in the EU Food, Drink and Milk BREF (JRC 2019, EUR 29978 EN, Annex, p. 745); MVR 69 kWh per t of water and COP 10.5 against about 10 to 15 kWh/t for dairy MVR at a small temperature lift (the same BREF, section 2.3.2.2.4.1, p. 95, and Table 2.41, p. 94) and COP 10 to 30 (EU Energy Efficiency BREF 2009, section 3, pp. 170 to 172): the HCl's boiling-point rise raises the lift and the work.

Not modelled: the batch-wise rise of the boiling point (a buffer tank makes the options continuous, ASSUMED), fouling, the materials (graphite or fluoropolymer for hot HCl vapour; no open case of MVR on hydrochloric acid was found), equipment cost, and the size: 33 kg/h of vapour is a very small MVR or multiple-effect unit.
