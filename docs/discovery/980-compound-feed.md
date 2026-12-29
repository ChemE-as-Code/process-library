# Compound feed for growing broiler chickens

Issue #980 · P3 · Unreviewed discovery brief · No process ID reserved.

The library has no compound feed mill in `processes/`, the discovery briefs or
`coverage.yaml`. `lci/open/coverage/candidates.yaml` lists two uncovered rows,
`animal-feed-compound` (rank 37) and `soybean-meal` (rank 157).
The scope starts with purchased ingredients. Crop production,
oilseed crushing, additive manufacture (including `dl-methionine-1`), pet food,
farm transport and feeding are outside it.

## Product and route choice

The sales basis is **1,000 kg of bulk broiler grower pellets at mill loadout,
minimum 20% crude protein**. [Sure Crop Feeds, product sheet, p. 1](https://surecropfeeds.com/wordpress/wp-content/uploads/2022/10/20-BROILER-GROWER-PELLET.pdf)
documents this grade in a 20 kg bag and identifies grain and soybean meal.
Bulk loadout is **ASSUMED**. The minimum implies
200 kg crude protein per tonne (*calculated*). Ingredient assays and confirmation
that the screening blend meets the guarantee remain OPEN.

[FAO, Feed Milling Processes, ch. 18, §§2–4](https://www.fao.org/4/x5738E/x5738e0j.htm)
describes grinding, mixing, pressing and expansion for aquatic feeds. Only
the equipment principles and moisture ranges are transferred here.
[TESLA, feed mills report, §4.1.1, table 2 (PDF p. 30)](https://teslaproject.chil.me/download-doc/63244#page=30)
describes a French poultry-specialised mill averaging 13 t/h across both forms.
[Table 4 (PDF p. 31)](https://teslaproject.chil.me/download-doc/63244#page=31)
gives its equipment ratings.

| Route or configuration | Scale evidence |
| --- | --- |
| Mash sold after mixing | 16 kt/a of meal-form feed (table 2) |
| Steam conditioner, ring-die pellet press and air cooler | 59 kt/a of pellets (table 2). Separate presses rated 3–5, 5–7 and 6–8 t/h (table 4). Conditioner and cooler ratings OPEN |
| Extrusion followed by drying and cooling | OPEN for broiler feed |
| Grain preparation common to the routes | Vertical hammer mill 10–12 t/h and horizontal hammer mill 12–14 t/h (table 4). Roller mill alternative OPEN |
| Weighed batches or continuous metering into a mixer | Batch and continuous capacities both OPEN |

Select hammer grinding, batch mixing and steam pelleting for the screen.
Pelleting delivers the specified form, while extrusion adds a drying step
without a specified need for expansion. Batch weighing allows the additive
charge to be checked per lot. Use the smallest press as a capacity reference.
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

Segregate filter and cooler catches pending disposition. AP-42 table 9.9.1-2
gives a particulate emission factor of **0.36 lb/short ton** for the pellet
cooler with cyclone (about **0.18 kg/t**, rating E). This indicative loss is
excluded from the zero-loss balance below. Site emissions, catches, rejects
and circulating fines rates remain OPEN.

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
Potential suppliers for the 36 kg blend include `niacin-1`, `thiamine-1`
and `sodium-bicarbonate-1`. Further candidates appear in the
[choline chloride (#920)](920-choline-chloride.md),
[manganese sulfate (#1629)](1629-manganese-sulfate.md) and
[vitamin D3 (#1665)](1665-vitamin-d3.md) briefs.
Confirm feed grade and specifications for each additive before linking.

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

TESLA table 2 gives **37 kWh electricity per dosed tonne** and **41 kWh
LHV heat per pelletised tonne** for the whole poultry mill. These are
estimated typical values, not metered data. The electricity average includes
mash as well as pellets.

For sizing, use rated main motor power at the midpoints of the table 4
capacity ranges (**ASSUMED**). Treat press throughput as shipped output
and run the grinder intermittently for the maize fraction.

| Service | Scaling per tonne shipped (*calculated*) |
| --- | --- |
| Vertical hammer mill | 90 kW / 11 t/h × 0.600 = **4.91 kWh/t** |
| Smallest press | 132 kW / 4 t/h = **33 kWh/t** |
| Conditioning steam | **47.62 kg/t** × 4 t/h = **190.48 kg/h** |

The two motors alone total **37.91 kWh/t** before fans, mixing and conveying.
Even the [multispecies mill in table 5](https://teslaproject.chil.me/download-doc/63244#page=32)
gives (90 / 15 × 0.600) + (160 / 5) = **3.6 + 32 = 35.6 kWh/t** at rated
power, nearly the whole poultry mill's 37 kWh/t. Despite the different
product mix, both comparisons suggest rated power probably overstates
average motor load. Do not add these estimates to whole-mill electricity.

With an **ASSUMED** feedwater-to-steam enthalpy rise of 2,500 kJ/kg,
47.62 × 2,500 / 3,600 = **33.07 kWh/t** of useful heat (*calculated*).
Against 41 kWh LHV/t of fuel input, that implies about **81%** overall
efficiency if all heat serves conditioning. This leaves about 7.9 kWh/t
for boiler and distribution losses. Actual steam conditions, losses and
metered consumption remain OPEN.
