# Tris base by Henry condensation and Raney-nickel hydrogenation in methanol

A concept-stage batch plant for 2000 t/a of tris(hydroxymethyl)aminomethane (tromethamine, Tris base), part of the
ChemE-as-Code process library (issue [#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Revised
after an independent review (2026-12-10); not reviewed as a whole. The salt is
[tris-hydrochloride-1](../tris-hydrochloride-1/).

## Route

- **Paraformaldehyde E-101.** Formalin 50 wt% concentrated under vacuum to 95 wt% formaldehyde.
- **Henry condensation R-101.** Nitromethane (3.3 mol of formaldehyde per mol) dosed over 3 h into the paraformaldehyde
  and methanol with KOH and triethylamine at 308 K (CN113200877A doses over 1.2 h), 5 h of post-reaction:
  tris(hydroxymethyl)nitromethane, 3 % stopping at the nitro diol (ASSUMED). Heat to chilled water at 283 K through a
  pump-around exchanger.
- **Hydrogenation R-201.** The condensate dosed over 5 h into Raney nickel in methanol at 308 K and 1.4 MPa(a), hydrogen
  on demand (kLa 0.05 1/s ASSUMED): tris, serinol, methanol from the excess formaldehyde (ASSUMED, no source);
  catalyst filtered under nitrogen. Heat to chilled water.
- **Crude crystallisation.** First crop at 273 K from methanol; methanol stripped from the mother liquors (C-301), the
  reaction water evaporated off the aqueous concentrate (E-301), second crop at 283 K; a 30 % purge of its liquor bleeds
  the impurities.
- **Refining.** The crude crops dissolved in purified water at 308 K and drowned out with methanol at 288 K (R-401,
  CR-401), centrifuged, vacuum-dried at 323 K; the methanol recovered (C-401).
- **Methanol.** Recovered at 95 % (the brief; 5 % lost, half to air and half to incineration), with fresh make-up.

| | |
|---|---|
| batch | 2399 kg of dried tris every 9.5 h, 834 batches a year on a dedicated train |
| product | 99.6 wt% tris (model; serinol 0.18, methanol 0.12, water 0.08, N-methyl tris 0.03 wt%) |
| yield | 87 % of the nitromethane becomes product |
| per kg product | 0.577 kg nitromethane, 1.88 kg formalin 50 wt%, 63 g hydrogen, 0.51 kg methanol make-up, 0.068 kg nickel charged (net 2 % a batch), 0.060 kg purified water |
| utilities per kg | 7.4 kWh LP steam (range 7.0 to 7.9; heat-integrated target 6.2), 7.0 kWh cooling water, 2.3 kWh chilled water, 0.40 kWh brine, 0.88 kWh electricity |
| PMI | 3.27 kg/kg (reagents 1.69, solvents 0.52, water 1.03), complete E-factor 2.27, simple E-factor 0.72 |
| vessels | R-101 8 m3, R-201 40 m3 (external pump-around exchangers of 70 m2 on chilled water), D-401 6.3 m3 (sized by the recipe) |
| thermal screening | R-101 dT_ad 524 K (conservative heat bound), accumulation 0.09, MTSR 357 K against an MTT of 338 K; R-201 dT_ad 270 K, MTSR 316 K; no TD24 sourced, so no class is assigned (at least Stoessel 3) |
| carbon footprint | screening chain 6.5 kg CO2-eq/kg with the nitromethane placeholder, 8.4 with nitromethane-1 chained (lca/screening/); the committed lca/results.md is partial |

## How it is modelled

The flowsheet (`process/flowsheet.yaml`) is calculated by cheme-as-code 1.15.0 (core commit 62510ece): two semi-batch
reactors from assumed rate laws, hydrogen fed on demand with a kLa-limited uptake, filters, imposed-yield and
solubility-based crystallisers (the solubility of tris in water-methanol is Table 2 of Schindler, Robinson and Bates 1968),
core's dryer, component separators for the evaporators and the columns, four recycles and five design specifications that
set the feeds and splits. The columns' duties come from `scripts/columns.py`: an energy-balanced stage-to-stage simulation
on an NRTL vapour-liquid equilibrium (core's phase route), with the minimum reflux and the operating reflux at 1.25 times
it; `scripts/heat_integration.py` gives the pinch target with core's problem table (DESIGN.md D-015). The recipe (`process/recipe.yaml`) gives the cycle and sizes the vessels;
`cheme process reactor-hazards` screens the two reactors; `scripts/kla_check.py` gives the kLa sensitivity;
`scripts/duties.py` the evaporators' hand duties and the steam per kg; `scripts/solubility_check.py` the table cross-check of the
refining; `scripts/gmp_overhead.py` the GMP finishing area. `scripts/lca_chain.py` and `scripts/lca_sensitivity.py`
write a screening chain to `lca/screening/` (not a library LCA output). Every decision, source and assumption is in
[DESIGN.md](DESIGN.md).

## Run

```sh
cheme validate
cheme process propagate --check
cheme process recipe
cheme process reactor-hazards
cheme process reactors            # H2 on demand: drawn, peak, share limited by transfer
cheme assess metrics --component TRIS_S
cheme assess lca --check
cheme run scripts/kla_check.py
cheme process reactor-uncertainty R101   # and R201: the spread from the rate laws' ASSUMED uncertainty
# the columns and the pinch target need core's props extra:
uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/columns.py
uvx --from "cheme-as-code[props] @ git+https://github.com/ChemE-as-Code/core.git@62510eceaaff5962f8890e5f7daca8c0dc36a9ed" cheme run scripts/heat_integration.py
cheme run scripts/lca_chain.py && cheme run scripts/lca_sensitivity.py
```

## Limits

Kinetics, the kLa, the crystallisers' yields, the separations, the fate of the excess formaldehyde and the batch times
are assumed (the rate laws with an ASSUMED factor-of-3 uncertainty); the columns are simulated on the methanol-water part
only (DWSIM's rigorous column does not converge with the solutes, DESIGN.md D-015); no TD24 for the nitro compounds (calorimetry is the first open
item); the nitromethane of the LCA links to nitromethane-1 (on main; the screening chain's base case still uses a stoichiometric
placeholder, nitromethane-1 enters as a sensitivity); the residual nickel, oxalate, endotoxin and the compendial specification are not modelled. No P&IDs, layout,
HAZOP or cost estimate yet.
