# Fired construction ceramics (clay block as reference)

**First model proposed for [#781](https://github.com/ChemE-as-Code/process-library/issues/781):** a vertically perforated clay block, extruded, dried with kiln cooling air and fired in a gas-fired tunnel kiln. The parent tracker is [#174](https://github.com/ChemE-as-Code/process-library/issues/174).

No process ID is reserved. This is an unreviewed brief, and its maturity is not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here. **OPEN** marks a value still to be found.

## Reference product

**Vertically perforated clay block** for masonry walls. It comes first because the 2007 EU ceramics reference document (BREF) gives a complete mass flow for masonry bricks, including rejects (1, figure 3.4). No such mass flow was found for facing bricks or roof tiles.

| Property | Reference case | Status |
| --- | --- | --- |
| Void ratio | 50%, in the 25–55% class for load-bearing inner walls and externally insulated walls (2, table 1-2) | **ASSUMED** within the class |
| Format | 375 × 250 × 238 mm, or 0.0223 m³ | **ASSUMED** |
| Gross bulk density | 800 kg/m³ | **ASSUMED** |
| Fired mass | 17.9 kg per block, or 56 blocks per tonne | *Calculated*: 0.0223125 × 800 = 17.85; 1,000 / 17.85 = 56.0 |
| Strength, thermal conductivity, frost resistance | **OPEN** | Take them from the product standard and a real product |

### Kiln fuel and rejects by product

The other products stay named variants. Their energy and firing data must not be mixed with those of the block.

| | Clay block (reference) | Facing brick | Roof tile |
| --- | --- | --- | --- |
| Shaping | Extrusion and wire cutting | Extrusion or soft-mud moulding | Extruded blank, then pressed |
| Firing temperature, tunnel kiln (1, table 2.2) | 900–1050 °C | 1000–1300 °C | 1000–1150 °C |
| Drying plus firing (1, table 2.2) | 1.0–2.5 GJ/t, including pore-former heat | 1.6–3.0 GJ/t | 1.6–3.5 GJ/t |
| Natural gas, Austrian plants (1, table 3.10) | 1.02–1.87 GJ/t | 2.87 GJ/t | 1.97–2.93 GJ/t |
| Electricity, Austrian plants (1, table 3.10) | 0.08–0.22 GJ/t | 0.27 GJ/t | 0.23–0.41 GJ/t |
| Fired rejects | 20 kg/t (1, figure 3.4) | **OPEN** | **OPEN** |
| Dried rejects | 30 kg/t, recycled (1, figure 3.4) | **OPEN** | **OPEN** |
| Extra waste | – | – | Used plaster moulds (1, §3.3.1.1) |

Table 2.2 of (1) groups facing bricks with clay pavers. Table 3.10 calls the first column "masonry bricks"; this brief reads that as clay blocks.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of good fired blocks, unpacked | Choice made here |
| Capacity | 10 t/h over 8,000 h/a, or 80,000 t/a, in one tunnel kiln | **ASSUMED**; clay-block kilns run at 3–15 t/h (1, table 2.2) |
| Geography | Europe, natural gas and grid electricity | **ASSUMED** |
| Dryer heat | **Kiln cooling air only.** No separate dryer burner in the reference case | **ASSUMED**; see [Energy](#energy) |
| Pore former | None in the reference case; sawdust in a variant | The BREF mass flow lists only clay, loam and water |

**Inside:** clay storage and feed conditioning, shaping, drying, firing, sorting, internal return of unfired rejects, and kiln-gas cleaning.

**Outside:** clay quarrying, transport, packaging, electricity production, natural gas supply, and use or disposal of fired rejects and spent sorbent.

## Process stages

Model these as four separate units, with sorting after the kiln.

1. **Feed conditioning.** Feed clay and loam in proportion, crush to below 1.8 mm, add water and any pore former, and mix (1, §2.3.1.2). Return dried broken ware here.
2. **Forming.** Remove air under vacuum, extrude at 0.6–1.5 MPa and cut with a wire (1, §2.3.1.3). Cut-offs go straight back to the extruder.
3. **Drying.** Dry in a tunnel dryer at about 75–90 °C. The time ranges from under 8 h to 72 h, and fast dryers take blocks in under 8 h (1, §2.3.1.4).
4. **Firing.** Preheat, fire and cool on kiln cars in an oxidising atmosphere (1, §2.3.1.5).
5. **Sorting.** Remove fired rejects.

| Operating point | Value | Status |
| --- | --- | --- |
| Moisture of the shaped block (dryer inlet) | 14.8%, wet basis | *Calculated* below |
| Moisture after drying (dryer outlet) | 2.0%, wet basis | **ASSUMED**; the BREF states below 3% (1, §2.3.1.4) |
| Peak firing temperature | 1000 °C | **ASSUMED** within 900–1050 °C (1, table 2.2) |
| Time at peak temperature | 3 h | **ASSUMED** within 2–5 h (1, §2.3.1.5) |
| Total firing time | 20 h | **ASSUMED** within 17–25 h for clay blocks (1, §2.3.1.5) |
| Temperature leaving the kiln | 50 °C | (1, §2.3.1.5) |

**The dryer inlet moisture depends on the clay and the extruder.** The BREF gives 20–22% as the usual shaping water content (1, §2.3.1.2). Its own mass flow example cannot be that wet: only 170 kg of water leaves 1,300 kg of shaped ware. The *calculated* 14.8% agrees with the 14–18% that US EPA reports for stiff extrusion (3, §11.3.2). Wetter shaping would raise the dryer duty in proportion.

**Firing curve.** The steps, with temperatures from (2, §2.2.7):

- 100–200 °C: residual moisture leaves.
- 300–500 °C: organic matter and pyrite oxidise.
- 500–650 °C: clay minerals release bound water, for example Al2Si2O5(OH)4 → Al2Si2O7 + 2 H2O.
- 750–950 °C: carbonates decompose, for example CaCO3 → CaO + CO2.
- From about 900 °C: glass forms and bonds the body.
- Around 573 °C on cooling: quartz changes volume, so cooling must be slow to avoid cracks.

## Mass balance

The wet flows come from the BREF example, scaled from 100 parts to 1,000 kg of good product (1, figure 3.4). It has 350 kg of clay, 850 kg of loam and 70 kg of added water. The example gives no moistures and does not split the firing loss, so those parts are calculated or assumed.

**Inputs ASSUMED for the split:** dryer outlet moisture 2.0%, also for the dried rejects; 3.0% CaCO3 and 0.2% organic carbon in the dry kiln feed. European brick clays range from almost no calcite to 41% (2, table 2-2).

| Step | Calculation | kg/t |
| --- | --- | ---: |
| Water left in the kiln feed | 1,100 × 0.02 | 22.0 |
| Dry kiln feed | 1,100 − 22.0 | 1,078.0 |
| Water in shaped ware | 170 + (1,100 + 30) × 0.02 | 192.6 |
| Dryer inlet moisture | 192.6 / 1,300 | 14.8% |
| Water in the raw clay as mined | 1,200 − 1,078 | 122.0 |
| As-mined moisture | 122 / 1,200 | 10.2% |
| Loss on ignition | 1,078 − 1,020 | 58.0 |
| Loss on ignition, share of dry feed | 58.0 / 1,078 | 5.4% |
| CO2 from carbonate | 1,078 × 0.03 × 44.01 / 100.09 | 14.2 |
| Organic carbon burnt | 1,078 × 0.002 | 2.2 |
| Bound water, **by difference** | 58.0 − 14.2 − 2.2 | 41.6 |

The as-mined moisture lies within the 3–15% that US EPA gives for brick raw materials (3, §11.3.2). The bound water is 3.9% of the dry feed, equal to about 28% kaolinite. That is a plausibility check, not a measurement.

**Plant balance per tonne of good product.** Kiln fuel is 30.1 kg of natural gas, from 1,445 MJ and 48.0 MJ/kg (4, annex VI, table 1). It is treated as pure methane, **ASSUMED**, with only the oxygen that burning consumes: 120.1 kg for the gas and 5.7 kg for the organic carbon. Excess air and nitrogen pass through and are left out.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Raw clay and loam, 10.2% moisture | 1,200.0 | Good product | 1,000.0 |
| Added water | 70.0 | **Fired rejects** | 20.0 |
| Pore former | 0.0 | Water evaporated in the dryer | 170.0 |
| Kiln fuel (natural gas) | 30.1 | Residual moisture, leaving in the kiln | 22.0 |
| Oxygen consumed | 125.8 | Chemically bound water | 41.6 |
| | | CO2 from carbonate | 14.2 |
| | | CO2 from organic carbon | 7.9 |
| | | CO2 from fuel | 82.6 |
| | | Water from fuel | 67.6 |
| **Total** | **1,425.9** | **Total** | **1,425.9** |

The totals close within rounding. The closure tests the arithmetic only, because the bound water is a difference.

### Rejects

- **Fired rejects: 20 kg/t**, or 2.0% of the 1,020 kg fired. They leave the plant in the reference case.
- **Dried rejects: 30 kg/t**, or 2.7% of the 1,130 kg leaving the dryer. They return to feed conditioning.
- **Shaping losses: 10 kg/t**, returned at the extruder.

The internal returns do not appear in the plant balance, but they do raise the load on the extruder and dryer. The 2026 draft sets a benchmark of 0–30 kg/t for broken fired ware sent to disposal from brick and roof tile plants (2, table 5-3). Broken fired ware across all ceramic sectors ranged from near 0 to about 315 kg/t (2, figure 3-282, read from the chart). Returning ground fired rejects to the body is an option: 25 brick and roof tile plants reported 0–5% internally recycled content (2, §4.1.3).

### Variant with sawdust

**ASSUMED:** 3% dry sawdust in the dry mix, no ash, and the same shaping moisture, clay, reject shares and fired mass. All results are *calculated*.

| | Reference | With sawdust |
| --- | ---: | ---: |
| Dry sawdust, kg/t | 0 | 33.3 |
| Kiln feed at 2.0% moisture, kg/t | 1,100 | 1,134 |
| Water evaporated in the dryer, kg/t | 170 | 175 |
| Heat in the pore former, GJ/t | 0 | 0.52 |

The heat uses 15.6 MJ/kg for wood (4, annex VI, table 1). It must count as kiln energy, because table 2.2 of (1) also includes it. How much of it replaces gas is **OPEN**: some burns below the firing zone or leaves as organic vapour. Its CO2 is biogenic and is reported separately. Sawdust also lowers the density, so the variant is a different product.

## Energy

**Reference case: 1.45 GJ of natural gas and 0.15 GJ (42 kWh) of electricity per tonne.** Both are midpoints of the ranges for Austrian masonry brick plants (1, table 3.10). They come from the 2007 document and are not one plant's data.

**Kiln waste heat feeds the dryer.** All gas is burnt in the kiln, and hot air from its cooling zone heats the dryer. Many dryers already use such air, though usually with extra gas burners (1, §4.1.2), so running without them is the optimistic case. The dryer heat below is therefore an internal flow and **must not be added to the kiln fuel**.

| Heat, *calculated* | Basis | GJ/t |
| --- | --- | ---: |
| **Kiln fuel** | Midpoint of 1.02–1.87 | **1.45** |
| **Dryer heat, from kiln cooling air** | 170 kg × 4.0 MJ/kg, **ASSUMED** | **0.68** |
| of which evaporation at 25 °C, the minimum | 170 kg × 2.442 MJ/kg (5) | 0.42 |
| Residual moisture evaporated in the kiln | 22.0 kg × 2.442 MJ/kg | 0.05 |
| Carbonate decomposition | 32.3 kg CaCO3 at 177.9 kJ/mol (6) | 0.06 |
| Left for bound-water release, flue gas, walls and kiln cars | 1.445 − 0.680 − 0.054 − 0.057 | 0.65 |

- **Is there enough cooling air heat?** The fired ware gives up about 0.97 GJ/t between 1000 and 50 °C (1,020 kg × 950 K × 1.0 kJ/(kg K), heat capacity **ASSUMED**). The dryer would need 70% of it. Kiln cars add heat, but the real recovery is **OPEN**.
- **Without heat recovery**, the dryer would need its own 0.68 GJ/t, and the total would rise to about 2.1 GJ/t.
- **Best published case:** 0.84–1.05 GJ/t for drying and firing, with heat recovery from both the kiln and an afterburner. The BREF says it cannot be generalised (1, §4.1.2).

| Check on the total | GJ/t | Source |
| --- | ---: | --- |
| Drying plus firing, "lining bricks" (read here as clay blocks) | 1.5–2.0 | 2, table 2-3 |
| Lightweight blocks in Austria, Germany and Italy | 1.1–1.9 | 1, §3.3.1.2 |
| Kiln only, six brick and roof tile plants, averages | about 1.5–3.0 | 2, figure 3-277, read from the chart |
| Kiln plus dryer, nine brick and roof tile plants, averages | about 0.9–4.2 | 2, figure 3-278, read from the chart |
| Draft benchmark for drying plus firing, all bricks and roof tiles | 1.8–5.4 | 2, table 5-1 (500–1,500 kWh/t) |
| Sector average 2003, bricks and roof tiles together | 2.31 | 1, table 1.2 |

The proposed fuel value lies below the draft benchmark and just below the 1.5–2.0 range. Run 1.0 and 1.9 GJ/t as sensitivity cases. The recent plant data do not separate blocks from other products.

## CO2

| Source, *calculated* | Arithmetic | kg CO2/t |
| --- | --- | ---: |
| Fuel combustion | 1.445 GJ × 56.1 kg/GJ (4, annex VI, table 1) | 81.1 |
| Carbonate in the clay | 32.3 kg CaCO3 × 0.440 | 14.2 |
| Organic carbon in the clay | 2.16 kg C × 44.01 / 12.01 | 7.9 |
| **Direct total** | | **103** |

The mass balance shows 82.6 kg from fuel because it treats the gas as methane. Use 81.1 kg for reporting.

**Raw-material CO2 is the least certain value**, because it follows the clay:

- One industrial clay for masonry ceramics held about 12.2% CaCO3, estimated from its CaO (6, §2.2). That gives 58 kg CO2/t and 0.18 GJ/t more decomposition heat than the reference case. It would also need a higher loss on ignition than the BREF example allows.
- The EU monitoring rules set a deliberately conservative default of 0.08794 t CO2 per tonne of dry clay for operators without analyses (4, annex IV, section 12). That gives 95 kg/t (1,078 × 0.08794).

For scale, the EU benchmark for *facing* bricks above 1,000 kg/m³ is 106 kg CO2/t for 2021–2025 (7). It does not apply to the block, which is lighter.

Electricity adds indirect CO2, outside the boundary. At the 0.343 kg/kWh of `power-generation-1`, 42 kWh would be 14 kg/t.

## Emissions, water and waste

| Item | Value | Source |
| --- | --- | --- |
| Hydrogen fluoride (HF), uncontrolled | 0.19 kg/t | 3, table 11.3-4 |
| HF if all fluorine is released, at an **ASSUMED** 0.05% F in dry clay | 0.57 kg/t | *Calculated*: 1,078 × 0.0005 × 20.01 / 19.00 |
| HF before and after limestone bed adsorbers, three Belgian block kilns | 35–56 and 2–6 mg/Nm³ | 1, table 3.8 |
| Sulfur dioxide, gas-fired kiln, uncontrolled | 0.34 kg/t; 2.6 kg/t with high-sulfur material | 3, table 11.3-3 |
| Net water use, draft benchmark | 0.1–1 m³/t | 2, table 5-4 |

The clays in the EU data hold 0–0.16% fluorine and 0–2.05% sulfur (2, table 2-2), so both emissions need a site analysis. The US factors cover brick and structural clay products together and serve only as an order of magnitude.

The draft limits for firing are 2–5 mg/Nm³ for HF, 3–15 for HCl, 150–450 for SOx, 70–300 for NOx, and 3–4 (new plants) or 4–10 (existing plants) for dust (2, tables 5-9 and 5-11 to 5-13). Exceptions apply.

**Gas cleaning.** Start with a packed limestone bed: CaCO3 + 2 HF → CaF2 + H2O + CO2. It removes HF well, but in the same three kilns it cut SOx by only 8–24% (1, table 3.8). Sorbent use and spent sorbent are **OPEN**. A sawdust variant also needs a check for organic compounds and carbon monoxide.

**Waste** is fired rejects, spent sorbent, filter dust and small amounts of cleaning sludge.

**Hazards. Not assessed.** Topics to cover are respirable quartz dust from dry clay handling and cutting, HF in kiln gas, natural gas and carbon monoxide, hot kiln cars, and moving machinery. Exposure limits are **OPEN**.

## Library interfaces

| Item | Relation |
| --- | --- |
| [Whiteware ceramics brief](1470-whiteware-ceramics.md) (#1470) | Buys refined kaolin, quartz and feldspar, slip casts, glazes and fires at 1230–1260 °C. This plant uses common clay as dug, extrudes it, and fires unglazed at about 1000 °C. The dryer, tunnel kiln and adsorber models could be shared, but not their data |
| `lime-1` | No product link. It shares the carbonate reaction and is a pattern for a kiln heat balance that reports process and fuel CO2 apart |
| `cement-clinker-1` | Also burns clay and carbonate, but to clinker in a rotary kiln. Ground fired rejects as a raw-meal component: **OPEN** |
| `cement-1` | A clinker grinding brief, with no shared stream in the reference case. Ground fired rejects as a cement constituent: **OPEN** |
| `power-generation-1` | Possible electricity supplier; not a default for a European site |
| `natural-gas-processing-1` | Possible source of the kiln fuel |
| #780 Clay beneficiation | Not upstream: this plant takes clay as dug |
| #782 Technical ceramics, #1154 Refractories | Different bodies and firing. Refractories would supply the kiln lining and car decks |

`coverage.yaml` has no brick or roof tile entry. `lci/open/building-products.yaml` holds the screening datasets `brick-clay-fired` and `roof-tile-clay`. They use the same 2.31 GJ/t for both products and an **ASSUMED** 0.0125 kg CaCO3 per kg of product, against 0.032 here. A block model would separate the products. `lci/open/steel-feeds.yaml` has a `clay` dataset for the feed.

## Modelling notes

- **Components:** kaolinite as a stand-in for the clay minerals, quartz, calcium carbonate, carbon, water, sawdust, fired body, methane, air and combustion gases with HF and SO2.
- **Properties:** heat capacities of solids, steam tables and ideal gas. Humid air is needed for the dryer, but no other phase equilibrium.
- **Kiln and dryer must be solved together**, because the cooling air links them. Keep cooling air and flue gas as separate streams: flue gas would carry HF into the dryer.
- **Parameters to expose:** shaping moisture, carbonate, organic carbon, pore former, reject shares and heat recovery.

## Open points

1. Density, format and fuel use from one real block plant, on one basis (per tonne fired or per tonne sold).
2. Measured clay analysis: loss on ignition, carbonate, organic carbon, fluorine and sulfur.
3. Measured dryer heat per kilogram of water, and the share supplied by the kiln.
4. Heat of bound-water release for a real clay mixture.
5. Kiln air flow, flue-gas flow and temperature, and kiln-car mass.
6. Share of pore-former heat used, and the organic emissions.
7. Rejects by step for facing bricks and roof tiles.
8. Sorbent use, and how fired rejects are used.
9. Whether the final EU decision keeps the draft limits and benchmarks.

## Next step

After review, draw a **block flow diagram with a stream list** for the 80,000 t/a block plant, with separate streams for the three reject flows, kiln cooling air and flue gas. Points 1 to 3 should be answered, ideally from one plant, before a detailed process flow diagram.

## Source register

Read on 2026-12-28. Only single facts and ranges are used, restated in our own words.

1. European Commission, *Reference Document on Best Available Techniques in the Ceramic Manufacturing Industry*, August 2007. Printed pages: table 1.2, p. 4; §2.3.1, pp. 34–43 (table 2.2, p. 42); §3.3.1, pp. 95–106 (table 3.8, pp. 101–102; table 3.10, p. 104; figure 3.4, p. 106); §4.1.2, pp. 140–141. [Official file](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/cer_bref_0807.pdf), read as the [Internet Archive copy](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/cer_bref_0807.pdf). Reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), except third-party parts. Much of its plant data dates from before 2005.
2. Cruz Gomez, M.J., Roudier, S., Speitmann, S. and Ruiz Anderer, J., *Final Draft of the Best Available Techniques (BAT) Reference Document for the Ceramic Manufacturing Industry*, European Commission, Seville, April 2026, JRC146821. Printed pages: table 1-2, p. 2; §2.2.7, pp. 33–35; §2.3.1, pp. 47–60 (table 2-2, p. 50; table 2-3, p. 58); figures 3-277 and 3-278, pp. 447–448; figure 3-282, p. 451; §4.1.3, pp. 514–516; tables 5-1 to 5-4, pp. 644–647; tables 5-9 to 5-13, pp. 655–659. [Official file](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2026-04/FD-CER_BW_opt4-bref.pdf), read as the [Internet Archive copy](https://web.archive.org/web/2026/https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2026-04/FD-CER_BW_opt4-bref.pdf). Licensed CC BY 4.0. Values converted from kWh to GJ here. **This is a draft**: no published EU decision on it was found.
3. US EPA, *AP-42*, section 11.3, Brick and Structural Clay Product Manufacturing, August 1997. [Official file](https://www3.epa.gov/ttn/chief/ap42/ch11/final/c11s03.pdf), read as an Internet Archive copy. US government work. Converted from lb/ton with the factor 0.5 it states.
4. [Implementing Regulation (EU) 2018/2066](https://eur-lex.europa.eu/eli/reg_impl/2018/2066/oj) on monitoring greenhouse gas emissions, annex IV, section 12, and annex VI, table 1, as first published. Later amendments were not checked. Reuse under Decision 2011/833/EU.
5. Water properties at 25 °C: Python package `thermo` 0.6.1 with `chemicals` 1.5.2 (MIT), method IAPWS-95, underlying work Wagner and Pruß (2002), not read here. Atomic masses are from the same `chemicals` package.
6. Wons, W., Rzepa, K. and Wojteczko, A., "Reduction of CO2 Emissions in Ceramic Production from Clay Raw Materials Containing Carbonates", *Materials* 19 (2026) 2851, [doi:10.3390/ma19132851](https://doi.org/10.3390/ma19132851), §1 (decomposition heat, which it cites from another work) and §2.2. Licensed CC BY 4.0.
7. [Implementing Regulation (EU) 2021/447](https://eur-lex.europa.eu/eli/reg_impl/2021/447/oj), annex, for the value, and [Delegated Regulation (EU) 2019/331](https://eur-lex.europa.eu/eli/reg_del/2019/331/oj), annex I, for the product definition. Reuse under Decision 2011/833/EU.

**Pointers only, no values used:** the issue author read [Construction Ceramics](https://doi.org/10.1002/14356007.a07_425.pub2) in Ullmann's Encyclopedia. It was not read for this brief and carries no open licence. The life-cycle databases named in the issue were not opened.
