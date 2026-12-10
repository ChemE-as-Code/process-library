# Tris base by Henry condensation and Raney-nickel hydrogenation in methanol

A concept-stage batch plant for 2000 t/a of tris(hydroxymethyl)aminomethane (tromethamine, Tris base), part of the
ChemE-as-Code process library (issue [#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Not
reviewed. The salt is [tris-hydrochloride-1](../tris-hydrochloride-1/).

## Route

- **Paraformaldehyde E-101.** Formalin 50 wt% concentrated under vacuum to 95 wt% formaldehyde.
- **Henry condensation R-101.** Nitromethane (3.3 mol of formaldehyde per mol) dosed over 1.2 h into the paraformaldehyde
  and methanol with KOH and triethylamine at 308 K (CN113200877A), 5 h of post-reaction: tris(hydroxymethyl)nitromethane,
  3 % stopping at the nitro diol (ASSUMED).
- **Hydrogenation R-201.** The condensate dosed over 2.5 h into Raney nickel in methanol at 308 K and 1.4 MPa(a), hydrogen
  on demand (kLa 0.05 1/s ASSUMED): tris, serinol, methanol from the excess formaldehyde; catalyst filtered under nitrogen.
- **Crude crystallisation.** First crop at 273 K from methanol; methanol stripped from the mother liquors (C-301),
  second crop from the aqueous concentrate at 283 K; a 6 % purge sets the impurity level.
- **Refining.** The crude crops dissolved in water at 308 K and drowned out with methanol at 288 K (R-401, CR-401),
  centrifuged, vacuum-dried at 323 K; the methanol recovered (C-401) and recycled.

| | |
|---|---|
| batch | 2399 kg of dried tris every 9.5 h, 834 batches a year on a dedicated train |
| product | 99.7 wt% tris (model) |
| yield | 78 % of the nitromethane becomes product |
| per kg product | 0.646 kg nitromethane, 2.11 kg formalin 50 wt%, 71 g hydrogen, no methanol make-up (0.089 kg surplus methanol), 0.077 kg nickel charged (net 2 % a batch) |
| utilities per kg | 10.3 kWh LP steam, 12.3 kWh cooling water, 0.41 kWh brine, 0.86 kWh electricity |
| PMI | 3.03 kg/kg (water 1.14, reagents 1.89), complete E-factor 2.03 |
| vessels | R-101 10 m3, R-201 50 m3 (external pump-around exchangers of 70 m2), D-401 6.3 m3 (sized by the recipe) |
| thermal screening | R-101 dT_ad 505 K (conservative heat bound), accumulation 0.16, MTSR 391 K against an MTT of 338 K; R-201 dT_ad 255 K, MTSR 323 K; no TD24 sourced, so no criticality class |

## How it is modelled

The flowsheet (`process/flowsheet.yaml`) is calculated by cheme-as-code (core 1.14.0 with the merges of 2026-12-10): two
semi-batch reactors from assumed rate laws, hydrogen fed on demand with a kLa-limited uptake, filters, imposed-yield and
solubility-based crystallisers (the solubility of tris in water-methanol is Table 2 of Schindler, Robinson and Bates 1968),
core's dryer, component separators for the evaporator and the columns, four recycles and five design specifications that
set the feeds and splits. The recipe (`process/recipe.yaml`) gives the cycle and sizes the vessels;
`cheme process reactor-hazards` screens the two reactors; `scripts/kla_check.py` gives the kLa sensitivity;
`scripts/duties.py` the hand duties; `scripts/solubility_check.py` the table cross-check of the refining. Every decision, source and assumption is in
[DESIGN.md](DESIGN.md).

## Run

```sh
cheme validate
cheme process propagate --check
cheme process recipe
cheme process reactor-hazards
cheme process reactors            # H2 on demand: drawn, peak, share limited by transfer
cheme assess metrics --product TRIS --component TRIS_S --by-step
cheme assess lca --check
cheme run scripts/kla_check.py
```

## Limits

Kinetics, the kLa, the crystallisers' yields, the separations and the batch times are assumed; no property package covers
these liquors; no TD24 for the nitro compounds (calorimetry is the first open item); the nitromethane of the LCA links to nitromethane-1 (a
stoichiometric placeholder in the screening chain until it merges); the residual nickel and the compendial specification are not
modelled. No P&IDs, layout, HAZOP or cost estimate yet.
