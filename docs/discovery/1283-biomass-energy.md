# Biomass energy from wood-chip steam CHP

[Issue #1283](https://github.com/ChemE-as-Code/process-library/issues/1283) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed.** Discovery priority pending qualification. No process ID reserved.
Calculation maturity not assessed. Deployment of the selected configuration remains unverified.

## Service and evidence

Sell net electricity together with district heat wherever a network can absorb the turbine
exhaust heat. The Danish catalogue [D] gives a medium plant with 80 MW LHV fuel input,
23.8 MWe and 29.7% net nameplate electrical efficiency (LHV) in its 2020 case.
A grate boiler raises steam for a backpressure turbine. The reference includes flue-gas
condensation and air humidification. For a first balance omit both to keep all fuel and
combustion water in the stack gas. This sacrifices heat recovery and avoids assuming a
condensate yield for a different fuel.

The electricity functional unit is **1 MWh net AC** at the plant export meter after
auxiliaries. The heat functional unit is **1 MWh thermal** measured by water enthalpy
rise across the plant exchanger, from 40 °C return to 80 °C supply [D].
Both are simultaneous products. Divide the joint run below by 2.4 for a heat-based run
before allocation.

| Gate | Included | Outside or outgoing |
|---|---|---|
| Receiving | Purchase delivered untreated chips, store and meter to grate | Forestry, chipping and inbound haulage upstream |
| Boiler and stack | Ambient air, combustion, particulate capture and ash handling | Wet gas to air, bottom and collected fly ash to off-site waste management without credit |
| Steam circuit | Superheater, turbine-generator, district exchanger, condensate return, pumps and fans | Net power and hot-water duty sold at fence, grid and network losses downstream |
| Support | Purchased makeup water, treatment chemicals, emissions reagents and startup fuel where required | Blowdown to treatment, spent reagents to waste. Support flows OPEN and excluded from steady screen |

## Screening run

Forest Research [F] gives 12.5 MJ/kg LHV at 30% moisture (taken wet basis).
All remaining independent inputs below are **ASSUMED** screening choices, without
plant measurements. Results follow from the displayed arithmetic using SI conversions.

- Reserve a margin below [D] for net power and leave room for unrecovered stack heat.
  Take 25% net electric and 60% useful heat efficiency, both LHV, at full heat demand.
  At 80 MW fuel this gives 20 MWe and 48 MW thermal. Fuel per net MWh is
  1/0.25 = 4 MWh LHV = 14.4 GJ, or 14,400/12.5 = 1,152 kg chips.
- Heat delivered is 4 × 0.60 = 2.4 MWh. Combined stack, casing, auxiliary and
  cycle losses by difference are 0.6 MWh LHV. Energy residual is
  4 − 1 − 2.4 − 0.6 = 0 MWh by construction.
- Dry matter is 1,152 × 0.70 = 806.4 kg. ASSUMED dry mass fractions for clean wood
  are 50% C, 6% H, 43% O and 1% inert ash. Ignore trace elements.
  With rounded atomic masses C/H/O = 12/1/16, complete combustion needs
  806.4 × (0.50 × 32/12 + 0.06 × 8 − 0.43) = 1,115.52 kg oxygen.
  ASSUMED 50% excess dry air at 23.2% oxygen by mass gives
  1,115.52 × 1.5/0.232 = 7,212.414 kg air.
- Ash is 806.4 × 0.01 = 8.064 kg, all captured. Wet flue gas by difference is
  1,152 + 7,212.414 − 8.064 = 8,356.350 kg including water vapour.
  Biogenic stack CO₂ is 806.4 × 0.50 × 44/12 = **1,478.4 kg**.
  Carbon residual is 403.2 − 1,478.4 × 12/44 = 0 kg C assuming no char or trace carbon.
  Direct fossil CO₂ is **0 kg** for wood-only steady firing. Keep upstream fossil
  emissions separate. Report the physical biogenic flow even though the open method
  weights biogenic CO₂ at zero ([system model](../system-model.md)).

For comparison only, [D] gives 2020 factors in g/GJ fuel. Multiplying by 14.4 GJ gives
NOx 60 × 14.4 = 864 g, CH₄ 2 × 14.4 = 28.8 g, N₂O 1 × 14.4 = 14.4 g and
dust (particles) 0.3 × 14.4 = 4.32 g. CO is **OPEN**. These factors reflect the
catalogue controls. Keep them outside the ideal balance until controls are matched.
Including wood-derived methane alone would divert 28.8 × 12/16 = 21.6 g C from CO₂.

## Sharing common burdens

These are sensitivities only. Neither changes the system model.

- Energy gives electricity 1/(1 + 2.4) = 29.41% and heat 70.59%.
- Exergy treats work as fully available. ASSUMED ambient 15 °C and constant water
  heat capacity give a heat exergy fraction of 1 − 288.15 ln(353.15/313.15)/40
  = 0.1340 by integrating the Carnot factor over the water temperature rise in kelvin.
  Electricity takes 1/(1 + 2.4 × 0.1340) = 75.66% and heat 24.34%.
  Divide the heat share of run burdens by 2.4 for burdens per MWh thermal.

## Library fit and next evidence

Here steam comes from direct solid fuel combustion. `power-generation-1` uses natural
gas combined cycle, `biogas-1` produces gas by digestion and `waste-incineration-1`
provides waste treatment. [Bio-SNG](1109-bio-sng.md) gasifies biomass for fuel gas
and [charcoal](903-charcoal.md) retains carbon in a solid product.

Within `lci/open/`, `wood-chips-supply` is a possible upstream link after moisture
reconciliation. `wood-pellets-supply` covers a different purchased fuel.
`steam-boilers.yaml` supplies steam heat alone via `steam-boiler-biomass`.
In `electricity.yaml`, `electricity-biomass` represents dedicated generation with a
life-cycle climate proxy carried as fossil CO₂. `electricity-renewable.yaml` covers
onshore wind only. A sourced CHP entry would connect chip mass, net turbine output,
useful heat, physical stack species and ash in one run. Adding either existing output
proxy to that run would count fuel burdens twice.

**Next deliverable** — a paired operating balance for one named plant. Resolve these
open points before proposing an entry.

- Obtain a wet fuel assay, measured excess air, ash carbon and disposal routes.
- Match net export, steam conditions, auxiliary loads, seasonal heat sales and
  bypass hours to fuel receipts over the same period. Check for condensation.
- Verify controls, CO and other stack tests, startup fuel, water and reagent use,
  blowdown and the treatment of joint products.

## Source register

- **[D]** [Danish Energy Agency technology catalogue](https://ens.dk/media/3281/download#page=131),
  chapter 09, medium wood chips CHP data sheet, pp. 131–133, 2020 column,
  capacity, net nameplate, Cb temperatures, environment and technology rows,
  notes A, C, F and H. Public technical facts paraphrased and recalculated only.
- **[F]** [Forest Research, Typical calorific values of fuels](https://www.forestresearch.gov.uk/tools-and-resources/fthr/biomass-energy-resources/reference-biomass/facts-figures/typical-calorific-values-of-fuels/),
  fuel table, wood chips row and net CV definition. UK Open Government Licence v3.0,
  isolated fuel facts converted to a mass basis.
- [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Biomass Energy*, title pointer
  from the issue only. Edition, chapter DOI and sections OPEN. No design data used.
