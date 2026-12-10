# Tris hydrochloride from tris base and hydrochloric acid

A concept-stage batch plant for 500 t/a of tris hydrochloride (tromethamine hydrochloride), part of the ChemE-as-Code
process library (issue [#1404](https://github.com/ChemE-as-Code/process-library/issues/1404)). Revised after an independent
review (2026-12-10); not reviewed as a whole. It takes
its base from [tris-1](../tris-1/); no open source describes the salt step itself (DESIGN.md D-001, L-1, L-2).

## Route

- **Neutralisation R-101.** Tris base crystals dissolved in the recycled aqueous bottoms and 33 wt% hydrochloric acid
  (1.0003 mol per mol) dosed to the pH end point of the 1:1 salt (4.4 to 4.6, `cheme chemistry speciation`) at 313 K;
  the heat is the NBS solution-calorimetry value, -29.8 kJ/mol.
- **Concentration E-101.** The acid's water evaporated under vacuum to 1.2 kg of water per kg of salt (45 wt%);
  carbon treatment and polish filtration (consumables).
- **Crystallisation CR-101.** Drowning-out with ethanol (3.0 kg per kg of water) at 278 K, 80 % of the salt per pass
  (ASSUMED), centrifuged with an ethanol wash, vacuum-dried at 323 K to 0.3 wt% volatiles.
- **Recovery C-101.** The ethanol (93 wt%, below the azeotrope; the column simulated on an NRTL VLE at 1.25 times its
  minimum reflux) recovered at 95 % (the brief; 5 % lost, half to air and half to incineration,
  with fresh make-up), the aqueous bottoms back to the dissolver with a 2.3 % purge; 99.4 % of the base becomes product.

| | |
|---|---|
| batch | 442 kg of dried salt every 7.0 h, 1131 batches a year on a dedicated train |
| product | 99.7 wt% salt, 0.3 wt% volatiles (model) |
| per kg product | 0.771 kg tris base, 0.703 kg hydrochloric acid 33 wt%, 0.226 kg ethanol make-up |
| utilities per kg | 4.75 kWh LP steam (range 4.3 to 5.3; heat-integrated target 4.2), 4.78 kWh cooling water, 0.10 kWh brine, 0.52 kWh electricity (GMP finishing area, a separate sub-activity in the LCA: 0.24 kWh electricity, 0.15 kWh heat) |
| PMI | 1.72 kg/kg (reagents 1.01, water 0.48 from the acid, solvent 0.23); about 3.4 with tris-1's PMI chained |
| thermal screening | neutralisation 3.33 kW year average, adiabatic rise 19.1 K by hand (no energetic compound, no Stoessel class) |
| carbon footprint | screening chain 7.0 kg CO2-eq/kg with tris-1's nitromethane placeholder, 8.4 with nitromethane-1 chained (lca/screening/); the committed lca/results.md is partial |

## How it is modelled

The flowsheet (`process/flowsheet.yaml`) is calculated by cheme-as-code 1.14.0 (core commit 067587fa): a
conversion step for the neutralisation, an imposed-yield crystalliser, a centrifuge, core's dryer, component separators for
the evaporator and the column, two recycles and three design specifications. The column's duties come from
`scripts/columns.py` (an NRTL stage-to-stage simulation, the minimum reflux and 1.25 times it) and
`scripts/heat_integration.py` gives the pinch target (DESIGN.md D-011). The recipe closes the annual rate. Every
decision, source and assumption is in [DESIGN.md](DESIGN.md).

## Run

```sh
cheme validate
cheme process propagate --check
cheme process recipe
cheme assess metrics --product PROD --component TRISHCL_S --by-step
cheme assess lca --check
cheme run scripts/lca_chain.py && cheme run scripts/lca_sensitivity.py   # after tris-1's chain; writes lca/screening/
cheme chemistry speciation --add Tris=0.1 --salt tris:TrisH+
```

## Limits

The yield, the solubility in water-ethanol, the batch times and the drying are assumed; the ethanol-water azeotrope is not
modelled; the speciation is refused above 0.5 mol/kg; no compendial specification. No P&IDs, layout, HAZOP or cost estimate yet.
