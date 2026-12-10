# Tris hydrochloride from tris base and hydrochloric acid

A concept-stage batch plant for 500 t/a of tris hydrochloride (tromethamine hydrochloride), part of the ChemE-as-Code
process library (issue [#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Not reviewed. It takes
its base from [tris-1](../tris-1/); no open source describes the salt step itself (DESIGN.md D-001, L-1, L-2).

## Route

- **Neutralisation R-101.** Tris base crystals dissolved in the recycled aqueous bottoms and 33 wt% hydrochloric acid
  (1.0003 mol per mol) dosed to the pH end point of the 1:1 salt (4.4 to 4.6, `cheme chemistry speciation`) at 313 K;
  the heat is the NBS solution-calorimetry value, -29.8 kJ/mol.
- **Concentration E-101.** The acid's water evaporated under vacuum to 1.2 kg of water per kg of salt (45 wt%);
  carbon treatment and polish filtration (consumables).
- **Crystallisation CR-101.** Drowning-out with ethanol (3.0 kg per kg of water) at 278 K, 80 % of the salt per pass
  (ASSUMED), centrifuged with an ethanol wash, vacuum-dried at 323 K to 0.3 wt% volatiles.
- **Recovery C-101.** The ethanol (95 wt%) recycled, the aqueous bottoms back to the dissolver with a 3.5 % purge.

| | |
|---|---|
| batch | 442 kg of dried salt every 7.0 h, 1131 batches a year on a dedicated train |
| product | 99.7 wt% salt, 0.3 wt% volatiles (model) |
| per kg product | 0.773 kg tris base, 0.705 kg hydrochloric acid 33 wt%, 3.8 g ethanol make-up |
| utilities per kg | 3.37 kWh LP steam, 3.26 kWh cooling water, 0.10 kWh brine, 0.52 kWh electricity (GMP finishing area, a separate sub-activity in the LCA: 0.24 kWh electricity, 0.15 kWh heat) |
| PMI | 1.48 kg/kg (water 0.47 from the acid), 0.0038 solvent |
| thermal screening | neutralisation adiabatic rise about 50 K by hand (no energetic compound, no Stoessel class) |

## How it is modelled

The flowsheet (`process/flowsheet.yaml`) is calculated by cheme-as-code (core 1.14.0 with the merges of 2026-12-10): a
conversion step for the neutralisation, an imposed-yield crystalliser, a centrifuge, core's dryer, component separators for
the evaporator and the column, two recycles and three design specifications. The recipe closes the annual rate. Every
decision, source and assumption is in [DESIGN.md](DESIGN.md).

## Run

```sh
cheme validate
cheme process propagate --check
cheme process recipe
cheme assess metrics --product PROD --component TRISHCL_S --by-step
cheme assess lca --check
cheme chemistry speciation --add Tris=0.1 --salt tris:TrisH+
```

## Limits

The yield, the solubility in water-ethanol, the batch times and the drying are assumed; the ethanol-water azeotrope is not
modelled; the speciation is refused above 0.5 mol/kg; no compendial specification. No P&IDs, layout, HAZOP or cost estimate yet.
