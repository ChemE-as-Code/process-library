# Whiteware ceramics (sanitaryware as reference)

**First model proposed for [#1470](https://github.com/ChemE-as-Code/process-library/issues/1470):** glazed vitreous-china sanitaryware, slip cast in plaster moulds and fired once in a gas-fired tunnel kiln.

The candidate name is `whiteware-ceramics-1`; no process ID is reserved. This is an unreviewed brief, and its maturity is not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here. **OPEN** marks a value still to be found.

## Reference product

**Vitreous-china sanitaryware** (toilet bowls, wash basins, cisterns), for three reasons:

- The 2007 EU ceramics reference document (BREF) gives a body recipe, a mass flow example, dryer and kiln data, and kiln-gas concentrations for it (1, §2.3.7 and 3.3.7).
- The 2026 final draft of its revision adds energy and water benchmarks for this sector (2, tables 5-2 and 5-4). It sets none for tableware or technical ceramics.
- One body, one glaze and one main firing make it the simplest whiteware flowsheet.

| Variant | What changes |
| --- | --- |
| Porcelain tableware | Dry pressing, jiggering or casting. Usually biscuit firing at 900–1050 °C, then glost (glaze) firing at 1320–1430 °C in an oxidising or reducing atmosphere (1, §2.3.6.5). One producer used 70 GJ of heat and 4.5 GJ of electricity per tonne of product (1, table 3.40) |
| Electrical porcelain | Body with 0–40% alumina (1, table 3.53). High-voltage insulators are extruded at 19–23% water and turned on a lathe (1, §2.3.8). Two plants used 25 and 15.3 GJ of heat per tonne of product (1, table 3.52) |
| Earthenware, stoneware, bone china | Different bodies and firing cycles; not studied here |

## Route decisions

| Choice | Selected | Alternative, and why it is not the base case |
| --- | --- | --- |
| Firing scheme | **Single firing** of glazed, unfired ware. This is the sector's normal sequence (1, figure 2.24) | Biscuit plus glost firing heats the ware twice. Keep it for the tableware variant |
| Forming | **Slip casting in plaster moulds**. It is still the most common method (2, §2.3.7.3), and the only mass flow example uses it (1, figure 3.8) | Pressure casting in polymer moulds works at up to 3 MPa and shapes a bowl in 5–8 minutes (1, §2.3.7.3). It avoids plaster waste and mould drying, but does not suit every product (2, §4.1.3.5). First variant to model |
| Kiln | **Tunnel kiln with light-fibre insulation**: 1230–1260 °C, 10–18 h, 1–2 t/h (1, table 3.45) | A roller hearth kiln is faster (8–12 h) and uses less energy (1, table 3.45), but fast firing causes more rejects with complex shapes (1, §4.5.2.2). Shuttle kilns suit small volumes |
| Atmosphere | **Oxidising** (1, §2.3.7.5) | Reducing firing belongs to some porcelain bodies |

Drain casting (a hollow shell, with excess slip poured out) and solid casting are both needed: solid-cast parts are joined to the drain-cast main body (1, §2.3.7.3).

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of good fired, glazed and finished ware, without fittings or packaging | Choice made here |
| Capacity | 10,000 t/a over 8,000 h/a, or 1.25 t/h | **ASSUMED**; one BREF plant has the same annual capacity (1, table 3.46), and one modern tunnel kiln covers the rate |
| Geography | Europe, natural gas and grid electricity | **ASSUMED** |
| Body materials | Purchased refined kaolin and ball clay, ground quartz, ground feldspar and calcium carbonate | Nepheline syenite as a feldspar substitute: **OPEN** |
| Glaze | Purchased raw materials, wet milled on site, no frit | Published range below (5); the plant recipe is a choice still to be made |
| Product | Vitreous body, glazed; water absorption, dimensions and strength limits | **OPEN**; take them from the product standard |

**Glaze recipe range.** Neither BREF gives a sanitaryware glaze recipe. A study of glazes sprayed on dried sanitaryware bodies and fired at 1250 °C in a tunnel kiln used, by weight, 5–9% kaolin, 34–35% sodium feldspar, 24–26% quartz, 8–10% calcite, 7–8% dolomite, 1–3% zinc oxide and 9–16% zircon as opacifier (5, tables I and II). This is one laboratory's range, not an industry survey. A manufacturer's patent prefers 10–30% feldspar, 15–40% silica sand and 10–25% calcium carbonate, with less than 10% each of dolomite, zinc oxide, talc and corundum, and up to 15% opacifier and pigment (6). Use (5) as the starting point.

**Inside the boundary**

- slip and glaze preparation, casting, drying, spraying, firing, repair firing and grinding
- making and drying plaster moulds from purchased plaster
- return of trimmings and surplus slip to body preparation; the share of glazing losses that can return is **OPEN**
- dust filters, kiln-gas cleaning and process-water treatment

**Outside the boundary**

- mining and refining of the minerals, and production of glaze materials, plaster and kiln furniture. Kiln furniture and plaster enter as consumables and leave as waste
- disposal or reuse of fired rejects, used moulds, sludge and spent sorbent
- fittings, packaging and transport

## Process steps

1. **Slip.** Disperse the clays in water with a deflocculant, add the hard materials, screen, remove iron with magnets and store the slip in stirred tanks for a few days (1, §2.3.7.2).
2. **Casting.** The mould draws water from the slip. Return surplus slip, join the parts and trim the mould marks (1, §2.3.7.3).
3. **Drying.** Dry in two stages to below 1% water (1, §2.3.7.4). Chamber dryers run at 60–90 °C for 8–20 h and use 0.3–1.4 GJ/t (1, table 2.21).
4. **Glazing.** Inspect, then spray a glaze layer of 0.3–0.5 mm (1, §2.3.7.4).
5. **Firing.** Preheat, fire and cool on kiln cars. The kiln runs continuously, so dry ware needs a buffer if casting works in shifts.
6. **Finishing.** Sort, repair and refire suitable pieces, and wet grind the mounting surfaces. Repair firing in a shuttle kiln runs at 1180–1220 °C (1, table 3.45). The share of refired ware is **OPEN**.

### Reactions in the kiln

- Kaolinite loses its bound water: Al2Si2O5(OH)4 → Al2Si2O7 + 2 H2O
- Mullite forms on further heating: 3 Al2Si2O7 → Al6Si2O13 + 4 SiO2
- Carbonate decomposes: CaCO3 → CaO + CO2

Feldspar melts and dissolves part of the silica. The resulting glass closes the pores. The extent of mullite formation and quartz dissolution is **OPEN**, and there is no catalyst.

## Mass balance

The BREF recipe is 40–50% kaolin and clay, 20–30% quartz, 20–30% feldspar and 0–3% calcium carbonate (1, §2.3.7.1). The check below uses 45, 27, 27 and 1 wt% on a dry basis.

**ASSUMED** for this check: the recipe point above, the clay fraction is pure kaolinite, the other minerals and the glaze lose no mass, the glazed ware is dry, and its 1,135 kg contains all 80 kg of glaze. The figures 1,135 kg and 80 kg come from the BREF example (1, figure 3.8). Formula masses are 258.16 for kaolinite and 100.09 for calcium carbonate.

| Kiln balance, *calculated* | kg per t of good ware |
| --- | ---: |
| Dry body in | 1,055.0 |
| Dry glaze in | 80.0 |
| **Total in** | **1,135.0** |
| Water from kaolinite | 66.3 |
| CO2 from carbonate | 4.6 |
| Fired rejects | 64.1 |
| Good ware | 1,000.0 |
| **Total out** | **1,135.0** |

- **Loss on ignition** is **ASSUMED** at 6.7% of the dry body and zero for the glaze. The body value is *calculated* from the assumed recipe and pure kaolinite; it is not measured. It scales with the kaolinite content, so it needs a measured value for the purchased clays.
- **Glaze loss on ignition** is not really zero. With one recipe and the raw-material losses in (5), the glaze would lose about 9%, or 7 kg of the 80 kg (*calculated*). The fired rejects in the table would then fall from 64 to about 57 kg.
- **Fired rejects** are 6.0% of the fired mass. This is the remainder of the balance, not a measured reject rate.
- **Trimmings** in the example are 80 kg, returned to body preparation (1, figure 3.8). The base case does the same.
- **The glazing step has an unexplained difference of 110 kg** (*calculated*: 1,165 + 80 − 1,135). This is not a measured scrap rate. The figure shows both waste water and broken ware leaving this step but gives no mass for either, and it shows water entering without a mass. The difference may combine broken ware, glaze overspray, solids in waste water and a change in moisture. Only the broken ware is shown returning to body preparation. The split, and so the recyclable share, is **OPEN**; the base case takes no recycle credit for it.
- **Fired rejects leave the plant** in the base case, although the BREF figure shows broken fired ware returning to preparation, without a mass. Returning them as ground grog is an option that needs a mill and a body trial.
- **Shrinkage** is **ASSUMED** at 11% linear from mould to fired piece. It sets mould size and kiln loading, not the mass balance.

**The BREF example cannot be used as a design balance.** It feeds 631 kg of clays and 569 kg of hard materials (1, figure 3.8). With an **ASSUMED** 10% water in the clays and 1% in the hard materials, that is 1,131 kg dry, or 76 kg more than the 1,055 kg of dry body entering the kiln. Body lost at glazing, sludge and other losses could explain the gap, but the figure does not say so. It also adds only 195 kg of water, too little to describe the whole slip loop, and shows 2,200 kg of recycled slip without a water content. Three plants reported 1.7, 1.5 and 1.2 t of raw material per tonne of capacity (*calculated* from 1, table 3.46).

## Energy

All values are per tonne of ware. The sources rarely say whether rejects are counted.

| Level | GJ/t | Source |
| --- | ---: | --- |
| Modern tunnel kiln | 4.2–6.7 | 1, table 3.45 |
| Tunnel kiln, general operating data | 8.3 | 1, table 2.22 |
| Conventional tunnel kiln | 9.1–12.0 | 1, table 3.45 |
| Roller hearth kiln | 3.5–5.0 | 1, table 3.45 |
| Kilns of five plants, recent averages | about 8–36 | 2, figure 3-280, read from the chart |
| Whole plant, sector average 2003 | 21.87 | 1, table 1.2 |
| Whole plant, three plants, heat plus electricity | 25–31 | 1, table 3.46 |
| Whole plant, nine plants, recent averages | about 10–52 | 2, figure 3-273, read from the chart |
| Whole plant, draft benchmark for net energy | 18.0–43.2 | 2, table 5-2 (5,000–12,000 kWh/t) |

**Proposed base value: 8.3 GJ/t for the kiln.** The lower range for a modern kiln is a sensitivity case, because even the best of the five recent plants reported about 8 GJ/t.

**Most of the plant's energy is not explained by the kiln and dryer figures.** Together they come to at most 9.7 GJ/t (*calculated*: 8.3 + 1.4), against a sector average of 21.87. Mould drying, repair firing, workshop heating, older kilns and rejects are possible reasons, but no source splits the total. A model that adds up only the main units will therefore report too little fuel.

Electricity use was 3.32 and 3.16 GJ/t at two plants. The third value, 0.36 GJ/t, is about nine times lower and should not be used without checking (1, table 3.46).

Kiln cooling air can heat the dryers. Keep it separate from flue gas, which carries fluoride into the dryer exhaust (1, §3.3.7.1). Steam and process cooling: none identified.

## Water, emissions and waste

| Item | Value | Source |
| --- | --- | --- |
| Net water use, draft benchmark | 5–8 m³/t | 2, table 5-4 |
| Recycled share of total water use | 10–60% | 2, table 4-3 |
| Hydrogen fluoride (HF) in raw tunnel-kiln gas | 1–30 mg/m³ at 18% O2 | 1, table 3.42 |
| HF before and after a honeycomb lime adsorber, one kiln | 1.3–3.6 and 0.4–1.5 mg/m³ | 1, table 3.41 |
| Dust in raw tunnel-kiln gas | 1–20 mg/m³ at 18% O2 | 1, table 3.42 |
| Dust after filters on glaze spraying, 2007 BAT level | 1–10 mg/m³ | 1, §5.2.7.1 |

The draft limits for firing are 2–5 mg/Nm³ for HF, 3–4 for dust from new plants, 70–300 for NOx, 150–450 for SOx and 3–15 for HCl, all at 17% O2 (2, tables 5-9 and 5-11 to 5-13). Exceptions apply, and converting to 18% O2 multiplies the limits by 0.75 (2, §5, general considerations).

**Uncontrolled HF is about 0.01–0.24 kg/t** (*calculated* from 1.5 t/h and 12,000 m³/h in 1, table 2.22, with the raw-gas range above; the oxygen and temperature basis of that flow is not stated). The US EPA factor for gas-fired ceramic kilns is 0.23 kg/t (3, table 11.7-2). It rests on one test at a plant that may not make whiteware, and EPA advises a fluorine mass balance instead. The fluorine content of the clays is **OPEN**.

**Gas cleaning.** Use honeycomb modules of calcium hydroxide: Ca(OH)2 + 2 HF → CaF2 + 2 H2O. They suit flows below 18,000 m³/h with little dust (1, §4.3.4.2), and spent modules are waste. Add filters on dry material handling and glaze spraying.

**Waste streams** are used plaster moulds, fired rejects, white sludge, broken kiln furniture and spent sorbent. The BREF tableware section gives 100–150 pieces per plaster mould (1, §2.3.6.3). The life of a sanitaryware mould and the plaster use per tonne are **OPEN**.

**Hazards.** Quartz dust is the main health hazard. The EU limit for respirable crystalline silica dust is 0.1 mg/m³ over eight hours (4). Other hazards are HF in kiln gas, natural gas and carbon monoxide, hot kiln cars and manual handling. Metals in glaze pigments need a check for each recipe.

## Overlap with the library

| Item | Boundary |
| --- | --- |
| #780 Clay beneficiation | Ends at refined clay, which this plant buys |
| #781 Bricks and roof tiles | Shares drying and tunnel firing, but uses extruded or pressed common clay |
| #782 Technical ceramics | Takes steatite, cordierite and high-alumina parts; clay-based electrical porcelain stays here |
| #1154 Refractories | Would supply kiln lining and kiln furniture |
| #1299 Ceramics as electrical materials | Overlaps with electrical porcelain; settle the split before opening a child issue |
| #901 Ceramic colorants | Would supply glaze pigments |
| #757 Glass ceramics | No overlap; starts from a melted glass |
| `quartz-sand-1` | Possible quartz source. Its sand is a metallurgical grade, so it would need grinding and an iron check |
| `alumina-1` | Possible source for alumina porcelain. It makes smelter-grade alumina, so suitability is **OPEN** |
| `kraft-pulp-1` | No overlap: it makes bleached wood pulp, which this plant neither uses nor makes |
| `cement-1`, `lime-1` | No shared product. `lime-1` is a reference for a kiln heat balance |

`coverage.yaml` has no whiteware entry. `lci/open/building-products.yaml` holds the screening dataset `sanitaryware-ceramic`, based on the same 21.87 GJ/t and an **ASSUMED** 92% fuel share. `lci/open/` also covers kaolin (`kaolin-mined-processed`) and plaster (`plaster-gypsum`). No dataset for feldspar, nepheline syenite or glaze frit was found.

## Modelling notes

- **Components:** kaolinite, quartz, feldspar, calcium carbonate, water, glaze, fired body (mullite, quartz and glass), and combustion gases with HF.
- **Properties:** solids by composition and heat capacity, water and steam from steam tables, and kiln gas as an ideal gas. No vapour–liquid equilibrium is needed beyond drying.
- **Kiln:** start with a heat balance over preheating, firing and cooling zones, including kiln cars, furniture and wall losses. Sintering kinetics can wait.
- **Reusable units:** slip tanks and screens, dryer, tunnel kiln, lime adsorber and bag filter could also serve #781 and #782.

## Open questions

1. Water content and recycle ratio of the casting slip.
2. Measured rejects at casting, drying, glazing and firing, the split of the 110 kg glazing difference, and the share of ware that is refired.
3. Plaster mould life and plaster use per tonne.
4. Energy for mould drying and workshop heating, to close the gap to the plant total.
5. Measured loss on ignition of the body and glaze, and fluorine content of the purchased clays.
6. Peak temperature. The 2007 BREF gives about 1200–1210 °C (§1.5.7), 1230–1260 °C (table 3.45) and 1250–1290 °C (table 2.22). The base case uses 1240 °C, **ASSUMED**.
7. Choice of glaze recipe within the published range, product standard, and mass of kiln furniture per tonne of ware.
8. Whether the final EU decision keeps the draft limits and benchmarks.

## Next step

After review, draw a **block flow diagram with a stream list** for the 10,000 t/a case. Keep the slip, trimmings, glazing-loss and water streams separate. Questions 1, 2 and 4 must be answered, ideally from one plant, before a balanced process flow diagram. No equipment sizing or 3D follows from this brief.

## Source register

Read on 2026-12-28. Only single facts and ranges are used, restated in our own words.

1. European Commission, *Reference Document on Best Available Techniques in the Ceramic Manufacturing Industry*, August 2007. [Official file](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/cer_bref_0807.pdf), read as the [Internet Archive copy](https://web.archive.org/web/2022/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/cer_bref_0807.pdf). Reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj), except third-party parts. Much of its plant data dates from 1998–2005.
2. Cruz Gomez, M.J., Roudier, S., Speitmann, S. and Ruiz Anderer, J., *Final Draft of the Best Available Techniques (BAT) Reference Document for the Ceramic Manufacturing Industry*, European Commission, Seville, April 2026, JRC146821. [Official file](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2026-04/FD-CER_BW_opt4-bref.pdf), read as the [Internet Archive copy](https://web.archive.org/web/2026/https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2026-04/FD-CER_BW_opt4-bref.pdf). Licensed CC BY 4.0. Values converted from kWh to GJ here. **This is a draft**: no published EU decision on it was found.
3. US EPA, *AP-42*, section 11.7, Ceramic Products Manufacturing, July 1996. [Official file](https://www3.epa.gov/ttn/chief/ap42/ch11/final/c11s07.pdf), read as an Internet Archive copy. US government work. Converted from lb/ton.
4. [Directive (EU) 2017/2398](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017L2398), annex. EUR-Lex reuse terms. Later amendments were not checked.
5. Benkacem, S., Boudeghdegh, K., Zehani, F., Hamidouche, M. and Belhocine, Y., "Preparation, Microstructure Studies and Mechanical Properties of Glazes Ceramic Sanitary Ware Based on Kaolin", *Science of Sintering* 53 (2021) 209–221, [doi:10.2298/SOS2102209B](https://doi.org/10.2298/SOS2102209B). Licensed CC BY 4.0. The ranges here combine its test and reference glazes.
6. US patent 10,010,865 B2, *Sanitary ware having photocatalyst layer*, description. [Google Patents](https://patents.google.com/patent/US10010865B2/en). Facts only; the range is a stated preference, not plant data.

**Pointers only, no values used:** the issue author read [Ceramics, General Survey](https://doi.org/10.1002/14356007.a06_001), [Whitewares](https://doi.org/10.1002/14356007.a28_243) and [Insulation, Electric](https://doi.org/10.1002/14356007.a14_321) in Ullmann's Encyclopedia. They were not read for this brief and carry no open licence.

**To read next:** three CC BY 4.0 studies of sanitaryware plants, on [kiln heat recovery](https://doi.org/10.1007/s12053-021-10005-w), [a life cycle assessment of production](https://doi.org/10.1007/s13762-023-05074-6) and [a supply-chain case study](https://doi.org/10.1007/978-3-030-44248-4_17). The publisher's site refused automated access, so they were not read. They may answer questions 2 and 4.
