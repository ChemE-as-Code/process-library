# Technical ceramics — alumina porcelain insulators

For [#782](https://github.com/ChemE-as-Code/process-library/issues/782), start with **one tonne of accepted, unglazed cylindrical insulating sleeves** after end grinding and inspection. The circular bore can be extruded continuously. Electrical insulators have both an industrial shuttle-kiln example and a specific firing duty in the European ceramics BREF (1). Neither example identifies this particular sleeve.

**Collect references.** This is an unreviewed discovery brief. **ASSUMED** identifies modelling choices, **OPEN** identifies missing evidence. The calculations test consistency before design.

## Powder purchase and article specification

Start with purchased calcined alumina powder, kaolin, plastic clay and potassium feldspar powder. The [Bayer alumina process](https://github.com/ChemE-as-Code/process-library/tree/main/processes/alumina-1) covers upstream oxide production. Ceramic-grade purification, particle sizing before delivery and mineral extraction are outside. Verify the supplier's soda content and particle distribution before connecting these processes.

- **ASSUMED dry blend** by mass is 35% alumina, 35% kaolin, 10% clay and 20% feldspar, with no added quartz. These choices fall within the electroporcelain ranges in (1), §3.3.8.2, p. 134, table 3.53.
- **ASSUMED purity basis** treats the oxide powder as pure Al₂O₃, both clays as kaolinite and feldspar as KAlSi₃O₈. The fired body therefore contains about **60.2 wt% total Al₂O₃ equivalent**, including aluminium in silicates. Per 1100 kg dry charge, (385 + 495 × 0.395 + 220 × 0.183) / 1031 gives the oxide fraction from formula masses. Free corundum content and measured assay remain OPEN.
- **ASSUMED acceptance targets** are bulk density 2.6 g/cm³, outside diameter 50 ± 1 mm, bore 30 ± 1 mm and ground length 100 ± 0.5 mm. Check dimensions, cracks and dielectric performance. Voltage rating and proof-test limits are OPEN. Glazing, metallising, fittings, assembly and packaging are excluded.

## Forming and firing

Wet ball mill fresh solids at 40% water by wet mass, filter press to 20% water, blend in clean wet trim, vacuum extrude through an annular die, cut and turn. Both moisture choices are **ASSUMED** within (1), pp. 134 and 80, respectively. Section 2.3.8.3, p. 80 describes insulator extrusion and turning. Dry to constant mass, then fire once in air and cool in the kiln. Inspect fired sleeves, grind accepted ends and check final dimensions.

**ASSUMED dimensional model.** At constant bulk density, removing 11 kg from 1011 kg of sound cylinders by end grinding requires a pre-grind length of 101.1 mm. For an assumed dry green density of 1.8 g/cm³, the isotropic fired-to-dry length ratio is
`[(1031 / 1100) × (1.8 / 2.6)]^(1/3) = 0.866`.
Thus **13.4% linear firing shrinkage** calls for dry dimensions of roughly 57.7 mm outside, 34.6 mm inside and 116.7 mm long. Wet-to-dry contraction and axial versus radial shrinkage are OPEN. Measure both before specifying a die.

## Material balance

Kilograms per 1000 kg finished sleeves. All stream splits are **ASSUMED** for a closure test. The boundary follows ceramic material and process water only. Fuel, combustion air, their exhaust and ancillary cleaning circuits are outside this balance.

| Operation | Input (kg) | Destination (kg) |
| --- | ---: | --- |
| Mill and filter | 386.4 alumina + 386.4 kaolin + 110.4 clay + 220.8 feldspar + 736 water | 1380 paste + 460 filtrate |
| Extrude and turn | 1380 paste + 120 returned trim | 1375 wet sleeves + 120 clean trim returned + 5 dirty scrap |
| Dry | 1375 wet sleeves | 1100 dry green sleeves + 275 water vapour |
| Fire | 1100 dry green sleeves | 1031 fired sleeves + 69 chemically bound water |
| Inspect and grind | 1031 fired sleeves | 20 fired rejects + 11 grinding fines + 1000 accepted sleeves |

Clay supplies green strength and water supplies plasticity. Added organic binder, plasticiser, dispersant and organic solvent are each **ASSUMED 0 kg**, hence zero added-binder burnout. Ignition loss follows kaolinite dehydroxylation, two H₂O per Al₂Si₂O₅(OH)₄, or 495 × 36.03 / 258.16 ≈ 69 kg. Dry green mass falls **6.27%** in firing and **9.09%** through final acceptance. The 5 kg purge contains 4 kg solids and 1 kg water.

**External residual** = 1840 − (460 + 5 + 275 + 69 + 20 + 11 + 1000) = **0 kg (0.00% of input)** at the stated precision. Trim cancels internally. Actual scrap, filter solids, dust and ignition loss need measurement.

## Energy and industrial scale

The 2007 BREF (1), §3.3.8.2, p. 133, gives **10–25 t of electrical insulators per cycle** in a 70 m³ shuttle kiln consuming 12–20 MJ/kg. A separate 100 m³ natural-gas shuttle kiln reaches up to 1300 °C over a programme lasting 80–105 h including cooling (§2.3.8.7, p. 83). Adopt that cycle as an **ASSUMED** proxy. Hold time and actual loading are OPEN.

**Firing alone.** Interpret the 70 m³ figure as per gross fired kg (**ASSUMED**, weighing point unspecified). On dry green charge this is 12–20 × 1031/1100 = 11.25–18.75 MJ/kg green. Multiplying the unrounded range by 1100 kg green per accepted tonne gives **12,372–20,620 MJ/t finished fired sleeves**. If the reported denominator was green charge instead, the result would be 13,200–22,000 MJ/t. Confirm before sizing. Dryer heat is additional.

**Electricity per accepted tonne.** UNIDO (2) uses mass entering each operation. These are **ASSUMED cross-sector proxies** pending insulator line metering.

| Operation and source | Calculation | MJ/t finished |
| --- | --- | ---: |
| Milling and preparation including filtration, wall tiles (2, table V) | 55 kWh/t × 1.840 t slurry × 3.6 | 364.3 |
| Extrusion and cutting, plastic fireclay bricks (2, table III) | 3–4 kWh/t × 1.500 t paste including trim × 3.6 | 16.2–21.6 |

The wall-tile equipment group includes drying and dry preparation. Its mill-only share is OPEN. Vacuum, turning, grinding and auxiliary loads need separate checks. For comparison, one electroporcelain plant used 940 MJ electricity/t product (1, table 3.52, p. 133). This plant total cannot be added to the operation estimates.

## Emissions and alternatives

Track powder and grinding dust, kiln particulate, HF and NOₓ (1, table 3.47, p. 131 for raw insulator kiln gas). VOC, CO and CO₂ from fuel and natural organics remain **OPEN** even without added binder (3). Obtain stack flow, gas analysis and raw clay carbon alongside batch weights.

Glazed high-voltage posts would add shed turning and glaze pickup. Pressed high-purity alumina wear rings, tape-cast substrates and reaction-bonded silicon nitride components require different forming aids or firing chemistry. Keep them separate from this balance.

[Whiteware](1470-whiteware-ceramics.md) covers slip-cast sanitaryware and [construction ceramics](781-fired-construction-ceramics.md) covers building products. [Silicon nitride](1471-silicon-nitride-powder.md), [titanium diboride](1467-titanium-diboride.md), [aluminium nitride](1625-aluminium-nitride.md) and [silicon carbide](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-carbide-1) concern other ceramic feedstocks. Their synthesis yields and furnace duties do not describe shaping and densifying a purchased oxide blend.

## Sources

1. European Commission, [Ceramic Manufacturing Industry BREF](https://bureau-industrial-transformation.jrc.ec.europa.eu/reference/ceramic-manufacturing-industry), August 2007, [edition consulted](https://mepr.gov.ua/wp-content/uploads/2023/05/cer_bref_eng.pdf), printed pages cited above. [Commission reuse decision](https://eur-lex.europa.eu/eli/dec/2011/833/oj) excludes third-party rights. Only individual facts used, with unit conversions and independent calculations.
2. UNIDO, [Energy and material flows in the manufacture of selected ceramic products](https://www.unido.org/publications/ot/9652037/pdf), §4 introductory basis before §4.1 and tables III and V. Individual electricity intensities only.
3. US EPA, [AP-42, §11.7, Ceramic Products Manufacturing](https://www3.epa.gov/ttn/chief/ap42/ch11/final/c11s07.pdf), July 1996, p. 11.7-7. Qualitative emissions sources only.
