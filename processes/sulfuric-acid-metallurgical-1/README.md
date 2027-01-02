# Sulfuric acid from copper smelter gas

Tier 2 concept, unreviewed. At 1000 t/d on a pure basis, the plant delivers
42.52 t/h of 98 wt% acid. Wet cleaning also produces 1 t/h of weak acid and
100 kg/h of sludge for treatment. The [BFD](process/BFD.xml) and
[PFD](process/PFD.xml) show net transfers through the acid circuit.

Per kg of solution the [inventory](lca/dataset.yaml) counts 0.132 kg of
process water and 0.124 kWh of electricity including trim heat. The smelter
retains upstream burdens. Unlike [sulfur burning](../sulfuric-acid-1/),
this case exports no steam.

Electricity is about **127 kWh/t of pure H2SO4**, above the LVIC-AAF
§4.4.15 range of 35–50. The blower and auxiliaries alone use about 85,
with another 42 for electric trim (D-005).

At 4% SO2 the feed falls below the LVIC-AAF §4.4.2 double-contact
applicability range of 5–12% (or above 4.5%). Below 4.5% the process
is not autothermal and needs external heat. This lean case
probably overstates electricity for typical smelter acid in the five
[markets](../../markets/sulfuric-acid.yaml) it supplies. **OPEN** Run
a typical-strength case at 8.5% SO2 (Table 4.20).

**ASSUMED** gas assay, cleaning splits, conversion, mist capture, blower
efficiency and heater shortfalls. **OPEN** site variability, actual cooling
and heat integration, catalyst consumption, metal and halide removal, acid
quality, fugitive emissions and site-specific waste treatments. Silica represents
dust mass only. No toxicity or compliance conclusion follows from this case.
The 2017 NFM BREF remains unavailable. See [decisions](DESIGN.md).

Run `cheme run scripts/balance.py` for stream totals, `cheme process build`
for diagrams and `cheme assess lca --write` for the inventory.
