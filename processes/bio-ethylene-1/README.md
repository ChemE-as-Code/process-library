# Bio-ethylene by catalytic dehydration of bio-ethanol

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of a continuous plant that makes 200 kt/a of polymer-grade ethylene from
anhydrous bio-ethanol. The ethanol is vaporised, diluted with steam and dehydrated over a
gamma-alumina catalyst in four adiabatic fixed beds in series, each fed at 450 degC from a fired
heater. The gas is quenched, compressed, washed with caustic soda for its CO2, dried and
separated in a C2 splitter and stripper at -25 degC. The material balance is solved by
cheme-as-code; the LCI is generated from the flowsheet. Design decisions and every assumption:
[DESIGN.md](DESIGN.md).

## Route

Ethanol dehydration is the route of every bio-ethylene plant in operation (IEA-ETSAP and IRENA
2013), Braskem's 200 kt/a plant in Brazil the largest. The reaction, C2H5OH -> C2H4 + H2O, takes
45.3 kJ/mol. The plant follows the open process model of Arvidsson and Lundin (2011, a Chalmers
MSc thesis) of the Halcon SD design that Chematur offers:

- **Feed**: anhydrous bio-ethanol (99.55 wt%) from the library's `bioethanol-1`, 1.68 t per t of
  ethylene, pumped, preheated against the reactor effluent and vaporised on MP steam.
- **Reactors**: 1 kg of dilution steam per kg of ethanol, 450 degC and 11.4 bar into each of four
  adiabatic beds; about 99.5 % of the ethanol converted, 98.8 % of it to ethylene and the rest to
  diethyl ether, acetaldehyde, ethane, propylene, butenes, CO, CO2, methane and hydrogen (the
  source's reaction table, four of its eight stoichiometries balanced here). The effluent leaves
  the last bed at 428 degC and preheats the feed.
- **Fired heater**: the feed coil and three interheaters, 13.2 MW absorbed, fired with the plant's
  by-products (the C2-splitter bottoms, the stripper's lights, the stripped organics) and natural
  gas.
- **Quench and compression**: circulating water at the reactor's pressure (the source quenches at
  atmospheric pressure and recompresses from there); two compressor stages to 2.8 MPa(a).
- **Caustic wash and drying**: 50 wt% caustic soda for the CO2 (to under 10 vol-ppm), 3A molecular
  sieves for the water.
- **Cold section**: C2 splitter and stripper with a joint condenser at -25 degC on propylene
  refrigeration; product 99.96 mol% ethylene with 0.04 mol% ethane.
- **Process water**: recycled as dilution steam (an MP-steam generator); its purge, the reaction
  water, is stripped and goes to biological treatment.

Rejected: isothermal multitubular reactors (heating fluids stop at about 370 degC), buying fresh
dilution steam, and venting the stripper's lights.

## Key numbers (per t of ethylene)

| item | value |
|---|---|
| bio-ethanol, 99.55 wt% (as ethanol) | 1.689 t (1.682 t) |
| caustic soda, 50 wt% | 6.7 kg |
| natural gas | 19.7 kg (0.27 MWh LHV), beside 0.30 MWh of by-products fired |
| MP steam (dilution steam 1.17, vaporiser 0.37) | 1.55 MWh |
| electricity (refrigeration 196 kWh) | 252 kWh |
| cooling water | 1.97 MWh |
| effluent to treatment | 0.66 t |
| CO2 from the stack | 54 kg fossil, 72 kg biogenic |

## LCA

The LCI (`lca/`) is a preliminary gate-to-gate inventory per kg of ethylene. The ethanol links
`bioethanol-1`, the caustic soda `chlor-alkali-1`; natural gas, steam, electricity, cooling water
and the effluent link shared background entries. The ethylene's carbon is biogenic: the flowsheet
keeps the ethanol's carbon (CO2B) and the natural gas's (CO2) apart, so the stack's two CO2 flows
carry their own origin. Not counted: the furnace's NOx and CO, fugitive losses, the catalyst and
sieve replacement (cut off with their amounts) and the coke burn-off of the beds.

The product has the registry slug `ethylene`, the same as `ethylene-1`'s. The library's ethylene
consumers (polyethylene-1, vcm-1, acetaldehyde-1, ethanol-1, ethylene-glycol-1, vinyl-acetate-1)
pin the fossil `ethylene-1`, and ethylbenzene-1 leaves its supplier open; a bio-based polyethylene
or glycol entry would consume this product. A new ethylene consumer should pin its supplier.

## What is weak

- **One model, no plant data.** The reactions, conditions and recovery come from one simulation
  study; the ethanol use (1.682 t/t) is 1.4 % below another model's (Haro et al. 2013: 1.706 to
  1.715 t/t), because the source's selectivity is higher. It is also below the source's own
  simulated yield (0.57 kg of ethylene per kg of ethanol, 1.743 t/t, 3.6 % more), which its
  reaction table does not reach and which it does not explain; this entry follows the reaction
  table (DESIGN.md D-004). Ethanol is the dominant cradle-to-gate input.
- **The bought steam is conservative.** The dilution steam's heat is bought in full as MP steam,
  the effluent's latent heat goes to cooling water, and no LP-steam export is credited (the
  source finds about 1.1 MWh/t could be raised).
- **The steam dilution dominates the energy.** 1 kg of steam per kg of ethanol makes the dilution
  steam more than half of the plant's heat; it is raised at the reactor's pressure, above the
  effluent's dew point, so the effluent's heat cannot replace it. A process with less dilution
  (Haro et al.: 1 mol of water per mol of ethanol) uses far less heat.
- **The beds are one step.** Per-bed conversions and temperatures are not in the source; the
  interheaters' total duty is.
- **Assumed splits** in the quench, knock-out drum, caustic tower and columns; no column model.
- **Old data**: the source is from 2011, on literature from 1962 to 2010.
