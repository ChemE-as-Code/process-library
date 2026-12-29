# Compound feed for growing broiler chickens

Issue #980 · P3 · Unreviewed discovery brief · No process ID reserved.

The library has no compound feed mill in `processes/`, the discovery briefs or
`coverage.yaml`. The scope starts with purchased ingredients. Crop production,
oilseed crushing, additive manufacture (including `dl-methionine-1`), pet food,
farm transport and feeding are outside it.

## Product and route choice

The sales basis is **1,000 kg of bulk broiler grower pellets at mill loadout,
minimum 20% crude protein**. [Sure Crop Feeds, product sheet, p. 1](https://surecropfeeds.com/wordpress/wp-content/uploads/2022/10/20-BROILER-GROWER-PELLET.pdf)
documents this grade and identifies grain and soybean meal. The minimum implies
200 kg crude protein per tonne (*calculated*). Ingredient assays and confirmation
that the screening blend meets the guarantee remain OPEN.

[FAO, Feed Milling Processes, ch. 18, §§2–4](https://www.fao.org/4/x5738E/x5738e0j.htm)
describes grinding, mixing, pressing and expansion for aquatic feeds. Only
the equipment principles and moisture ranges are transferred here.
[TESLA, feed mills report, §4.1, table 5](https://teslaproject.chil.me/download-doc/63244#page=32)
gives equipment ratings for a French mill serving poultry and other livestock.

| Route or configuration | Scale evidence in t/h |
| --- | --- |
| Mash sold after mixing | OPEN for finished mash |
| Steam conditioner, ring-die pellet press and air cooler | TESLA reports separate presses rated 5 and 6. Conditioner and cooler ratings OPEN |
| Extrusion followed by drying and cooling | OPEN for broiler feed |
| Grain preparation common to the routes | TESLA vertical hammer mills each 14–16. Roller mill alternative OPEN |
| Weighed batches or continuous metering into a mixer | Batch and continuous capacities both OPEN |

Select hammer grinding, batch mixing and steam pelleting for the screen.
Pelleting delivers the specified form, while extrusion adds a drying step
without a specified need for expansion. Batch weighing allows the additive
charge to be checked per lot. Use the smaller press as a capacity reference.
Deployment of this exact line and ration remains **unverified**.

## Mill boundary

Dust outlets follow [EPA AP-42 §9.9.1, table 9.9.1-2, animal feed mills](https://www.epa.gov/sites/production/files/2020-10/documents/c9s0909-1.pdf#page=24).
Collection locations and recycle routing below are screening choices.

| Operation | Forward flow | Other streams |
| --- | --- | --- |
| Receive, clean and store | Grain and meal to bins, oil to tank, minor ingredients to stores | Rejects, bin vent filter catch and filtered exhaust |
| Grind maize | Hammer mill discharge to meal bin | Cyclone solids to meal, residual dust to filter and air vent |
| Batch and mix | Weighed meal, ground maize, oil and minor ingredients to mash | Mixer aspiration to filter |
| Condition | Direct steam condenses into mash | Uncondensed steam at vent OPEN |
| Pellet | Press delivers hot pellets | Die losses OPEN |
| Cool | Air removes heat and moisture | Humid exhaust through cyclone, collected solids and residual airborne dust |
| Screen | On-size pellets to dispatch bin | Compatible fines back to conditioner, off-spec rejects out |
| Load out | Bulk pellets to truck | Displaced air through filter, collected dust and vent emissions |

Segregate filter and cooler catches pending disposition. Actual catches,
rejects, atmospheric losses and circulating fines rates are OPEN.

## Screening balance

All fractions are **ASSUMED** as received for broiler growers. This is a
mass allocation for equipment screening. Nutritional validation is OPEN.

| Ingredient | Mass fraction | kg/t (*calculated*) |
| --- | ---: | ---: |
| Maize | 0.600 | 600 |
| Soybean meal | 0.330 | 330 |
| Vegetable oil | 0.030 | 30 |
| Mineral and vitamin blend including salt | 0.036 | 36 |
| DL-methionine | 0.002 | 2 |
| Lysine sulfate granulate | 0.002 | 2 |
| **Total** | **1.000** | **1,000** |

Potential purchased additive interfaces are `dl-methionine-1` and
`l-lysine-1` (see their process manifests). The latter supplies granulate
at 55% lysine, hence 2 kg contributes 1.1 kg lysine (*calculated*).
Confirm feed specifications before linking either concept. Other inputs
remain external.

ASSUMED wet-basis moisture is 12% in mash, 16% after conditioning and
12% at loadout, within the FAO ch. 18 §4 example ranges. Assume full steam
retention through pressing and zero net solids loss for screening. Internal
recycles cancel. Air is counted only by its net water uptake.

- Incoming mash contains 880 kg dry matter and 120 kg water (*calculated*).
- Conditioned mass is 880 / 0.84 = 1,047.62 kg, including 167.62 kg water.
  Direct steam added is 167.62 − 120 = **47.62 kg/t** (*calculated*).
- Cooling evaporates 47.62 kg/t, leaving 120 kg water and 880 kg solids
  in shipped pellets (*calculated*).

Total in = 1,000 + 47.62 = **1,047.62 kg/t**. Total out = 1,000 pellets
+ 47.62 water vapour = **1,047.62 kg/t**. Residual = **0.00 kg/t**
(*calculated*).

## Utility screen

ASSUMED operation at rated main motor power and nominal throughput.
These estimates exclude fans, conveyors, mixing, recycle duty and other
auxiliaries. Metered loads remain OPEN.

| Service | Scaling per tonne shipped (*calculated*) |
| --- | --- |
| Grinding electricity | TESLA table 5, using 15 t/h midpoint and maize only. 90 kW / 15 t/h × 0.600 = **3.6 kWh/t** |
| Press electricity | TESLA table 5, treating 5 t/h as finished output. 160 kW / 5 t/h = **32 kWh/t** |
| Conditioning steam from boiler heat | Above water balance gives **47.62 kg/t**, or 47.62 × 5 = **238.1 kg/h** at reference output |

Steam is measured at the conditioner. Useful boiler heat per tonne equals
47.62 kg times the steam enthalpy rise from boiler feedwater in kJ/kg.
Steam state, feedwater temperature, distribution losses and boiler efficiency
are OPEN, so fuel demand is unresolved.
