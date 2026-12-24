# Change report: cheme-as-code-atlas-0.2.0 -> cheme-as-code-atlas-0.3.0

Library commit two -> three. System model cutoff -> cutoff; methodology 1.1.0 -> 1.1.0.

## Datasets

| process | dataset | status | version | note |
|---|---|---|---|---|
| fixture-ammonia | fixture-ammonia-hb | unchanged | 0.1.0 -> 0.1.0 |  |
| fixture-electrolysis | fixture-electrolysis | changed | 0.1.0 -> 0.1.0 | allocation changed, version not raised; allocation shares changed |

## Reference impacts

Method: Climate change, GWP100 (IPCC 2021) (ipcc2021-gwp100, kg CO2-eq); factors from cheme-as-code 1.17.0, chemeascode/domains/assessment/lca/data/methods.yaml. Source: IPCC, 2021: Climate Change 2021: The Physical Science Basis. Contribution of Working Group I to the Sixth Assessment Report, Chapter 7 (Forster et al.), Table 7.15 and 7.SM.7: global warming potentials, including climate-carbon feedbacks; non-fossil methane excludes the CO2 of its oxidation. Biogenic CO2 is 0 by the carbon-neutrality convention of most LCA methods.

Background: No background database: Atlas foreground only (direct emissions of each activity and of the Atlas activities it links to, prefer_atlas). Per 1 unit of each activity's reference product (production amount 1, after allocation), as in the workbook.

Excluded (contributes 0):

- every input linked to a background activity (electricity, fuels, materials, construction, transport, waste treatment, ...): its supply chain contributes 0
- the background inputs of the proxies (proxy:*); an estimate proxy's library products (ADR 0039) are followed
- exchanges the build leaves out (cut-off exclusions, free inputs, pass-through emissions; datapackage.json system_model.excluded and the activity comments)
- elementary flows that are not characterised (listed per activity: not in core's crosswalk, or an origin the method does not characterise)

A screening reference for comparing releases, not an LCA result: without a background the values are the Atlas foreground's direct emissions only. Link the database to a licensed background for full impacts.

| process | dataset | activity | previous (kg CO2-eq) | current (kg CO2-eq) | delta | relative | background inputs left out | uncharacterised flows |
|---|---|---|---|---|---|---|---|---|
| fixture-ammonia | fixture-ammonia-hb | `fixture-ammonia:fixture-ammonia-hb:product:ammonia` | 0 | 0 | 0 | +0.00 % | 5 | 1 |
| fixture-electrolysis | fixture-electrolysis | `fixture-electrolysis:fixture-electrolysis:product:H2` | 0 | 0 | 0 | +0.00 % | 4 | 1 |
| fixture-electrolysis | fixture-electrolysis | `fixture-electrolysis:fixture-electrolysis:product:O2` | 0 | 0 | 0 | +0.00 % | 4 | 1 |

## Activities


### `fixture-electrolysis:fixture-electrolysis:product:H2`

- changed: biosphere emission:H2: amount 0.0028777 -> 0.00335731 (+16.67 %)
- changed: biosphere resource:WATER: amount 0.0054 -> 0.0063 (+16.67 %)
- changed: technosphere construction:steel: amount 0.00719424 -> 0.00839329 (+16.67 %)
- changed: technosphere feed:POWER: amount 33 -> 38.5 (+16.67 %)
- changed: technosphere feed:WATER: amount 5.4 -> 6.3 (+16.67 %)
- changed: technosphere waste:WASTEWATER: amount 0.00359712 -> 0.00419664 (+16.67 %)

### `fixture-electrolysis:fixture-electrolysis:product:O2`

- changed: biosphere emission:H2: amount 0.000239808 -> 0.000179856 (-25.00 %)
- changed: biosphere resource:WATER: amount 0.00045 -> 0.0003375 (-25.00 %)
- changed: technosphere construction:steel: amount 0.00059952 -> 0.00044964 (-25.00 %)
- changed: technosphere feed:POWER: amount 2.75 -> 2.0625 (-25.00 %)
- changed: technosphere feed:WATER: amount 0.45 -> 0.3375 (-25.00 %)
- changed: technosphere waste:WASTEWATER: amount 0.00029976 -> 0.00022482 (-25.00 %)
