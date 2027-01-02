# Sulfuric acid from copper smelter gas

Tier 2 concept, unreviewed. At 1000 t/d on a pure basis, the plant delivers
42.52 t/h of 98 wt% acid. Wet cleaning also produces 1 t/h of weak acid and
100 kg/h of sludge for treatment. The [BFD](process/BFD.xml) and
[PFD](process/PFD.xml) show net transfers through the acid circuit.

Per kg of solution the [inventory](lca/dataset.yaml) counts 0.132 kg of
process water and 0.124 kWh of electricity including trim heat. The smelter
retains upstream burdens. Unlike [sulfur burning](../sulfuric-acid-1/),
this case exports no steam.

**ASSUMED** gas assay, cleaning splits, conversion, mist capture, blower
efficiency and heater shortfalls. **OPEN** site variability, actual cooling
and heat integration, catalyst consumption, metal and halide removal, acid
quality, fugitive emissions and both waste treatments. Silica represents
dust mass only. No toxicity or compliance conclusion follows from this case.
The 2017 NFM BREF remains unavailable. See [decisions](DESIGN.md).

Run `cheme run scripts/balance.py` for stream totals, `cheme process build`
for diagrams and `cheme assess lca --write` for the inventory.
