# Cast iron and cast steel: grey iron castings from scrap and pig iron

**Unreviewed discovery brief for [#896](https://github.com/ChemE-as-Code/process-library/issues/896) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is committed. Calculation maturity and review: **not assessed**.

**Recommendation: start with grey iron castings, grade EN-GJL-250, melted in a coreless induction furnace and cast in green sand.** Cast steel stays a variant.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data. Everything is per tonne of good castings unless stated otherwise.

**Main results** (*calculated*, for the assumed 60% metal yield):

- **Fresh metal: 994 kg**, as 779 kg of steel scrap and 215 kg of pig iron. Another 657 kg of internal returns goes round the loop.
- **Melting: about 1,020 kWh of electricity.** The furnace melts almost 1.7 t of charge for each tonne sold.
- **The library's Tier 0 estimate looks low.** It allows 700 kWh for melting and everything else.
- **The silicon balance is weak.** Tested against a published furnace charge, it misses about a fifth of the silicon.

## Why grey iron first

| Family | Evidence | Decision |
| --- | --- | --- |
| **Grey (lamellar) iron** | Almost 50% of European iron and steel casting output [1, p. 57]. A foundry charge and its analysis are published under CC BY [2] | **Reference case** |
| Ductile (nodular) iron | About 43% of output [1, p. 57]. Needs a magnesium treatment and usually more feeding metal | First variant |
| Cast steel | About 7% of output [1, p. 57]. Hotter melt, a different furnace lining, and heat treatment of all castings [3, pp. 13, 41] | Later variant |

The foundry linked in the issue sells all three. It makes about 2,000 different items a year, from 5 kg to 5 t. Its series-moulded iron castings weigh 3–60 kg [4]. The page gives no tonnage and no melting route, so it supports the product, not the process.

## Routes and demonstrated scale

### Melting

| Route | Demonstrated scale, good castings | Energy for melting | Decision |
| --- | --- | --- | --- |
| **Coreless induction, iron** | 12,000 t/a, one US grey iron foundry [3, p. iv]. An Indian grey iron foundry reports 2,500 t per month [5] | 520–800 kWh/t charge [1, p. 160] | **Selected** |
| Cupola, iron | 79,000 t/a, one US grey iron foundry, and 187,000 t/a, one ductile pipe plant [3, p. iv] | 950–1,200 kWh/t charge with cold blast, 800–900 with hot blast, as coke [1, p. 160] | Variant for large, steady output |
| Electric arc, steel | 2,900 t/a, one US foundry [3, p. iv] | 500–700 kWh/t charge [1, p. 160] | Belongs to the steel variant |
| Induction, steel | 2,400 t/a, one US foundry [3, p. iv] | 520–800 kWh/t charge [1, p. 160] | Belongs to the steel variant |

US figures are converted from tons, read as short tons (0.907 t). They describe foundries audited before 2004.

**The cupola is a real competitor.** It makes about half of western Europe's iron casting tonnage, although the number of cupolas is falling [1, p. 73]. Induction comes first for three reasons:

- it has no coke, flux or combustion gas, so the balance is shorter;
- its charge and product analysis are published [2];
- its electricity can be compared directly with the Tier 0 estimate.

### Moulding

| Option | Use | Decision |
| --- | --- | --- |
| **Green sand with resin-bonded cores** | Most repetition iron castings [1, p. 73] | **Selected** |
| Chemically bonded sand | Large castings and small numbers [1, p. 73] | Variant for heavy parts |
| Centrifugal casting | Pipe. Yield is above 90% because there is almost no feeding metal [3, p. 40] | Separate product |

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Fettled, unmachined EN-GJL-250 castings at the foundry gate | Our choice |
| Analysis | 3.33% C, 1.52% Si, 0.664% Mn, 0.024% P, 0.021% S, rest counted as Fe | Melt 2, which meets the grade [2, Tables 1–2] |
| Fresh charge | Steel scrap and pig iron at 35.5 : 9.8 by mass | The same melt [2, Table 1] |
| Metal yield | 60% of the liquid metal becomes good castings | Median of 63 European series foundries. Their average is 54.5% [1, p. 283] |
| Capacity | 12,000 t/a over 6,000 h/a, so 3.3 t/h of liquid iron | **ASSUMED**, at the size of the US plant |
| Geography | Generic European site | **ASSUMED** |

| | Limit |
| --- | --- |
| Start | Sorted steel scrap, foundry pig iron, alloys, sand, clay, coal dust and binder delivered to the foundry |
| Inside | Melting, treatment, moulding, core making, pouring, cooling, shake-out, fettling, return of metal, sand reclamation, dust and fume collection |
| End | Good castings after shot blasting and grinding, **before machining, painting or heat treatment** |
| Leaving | Slag, spent sand, dust, used lining, stack gas |
| Outside | Scrap collection, ironmaking, pattern making, off-site treatment of residues |

## Block outline

```text
METAL LOOP                                     SAND LOOP

scrap, pig iron, alloys                        new sand, clay, coal dust, water
        |                                              |
        v                                              v
 1 Charge make-up <-------------+               5 Mould making <---------------+
        |                       |                      |                       |
        v                       |                      |   6 Core making        |
 2 Induction melting            |                      |     (sand, binder)    |
        |  -> slag, fume        |                      |        |              |
        v                       |                      v        v              |
 3 Ladle treatment              |               assembled sand mould           |
        |  <- inoculant         |                      |                       |
        |  1,667 kg liquid iron |                      |                       |
        +-------------> 4 Pouring and cooling <--------+                       |
                        |  -> gas from binder and coal dust                    |
                        v       |                                              |
                 7 Shake-out ---|--- used sand ---> 8 Sand reclamation --------+
                        |       |                      |  -> spent sand, dust
                        v       |
                 9 Fettling ----+ 657 kg returns
                        |  -> grinding dust
                        v
             1,000 kg good castings
```

## Metal balance

### Assumptions

| Quantity | Value | Status |
| --- | --- | --- |
| Melt loss, on all metal charged | 1.5% | Used for well-run induction melting [6, p. 24] |
| Castings lost as grinding dust | 1% of good castings | **ASSUMED** |
| Active element recovered from carburiser, FeSi (inoculant included) and FeMn | 90% | **ASSUMED** |
| Inoculant, amount | 0.20% of the liquid iron | Figure from [2, Table 1], which gives it as a share of the charge. Applying it to the liquid iron is **ASSUMED** |
| Inoculant, grade | FeSi75 | **ASSUMED**. The source says only FeSi [2, Section 2] |
| Steel scrap | 0.10% C, 0.10% Si, 0.30% Mn, 0.03% P+S, 0.50% dirt and oxide | **ASSUMED** |
| Foundry pig iron | 4.2% C, 1.5% Si, 0.5% Mn, 0.08% P+S | **ASSUMED** |
| FeSi75, furnace addition and inoculant | 75% Si, 24% Fe, 1% other | **ASSUMED**, silicon from the name |
| FeMn80 | 80% Mn, 18.5% Fe, 1.5% C | **ASSUMED**, manganese from the name |
| Carburiser | 99% C, 1% ash | **ASSUMED** |

Returns have the analysis of the product and are taken as free of sand. Oxygen taken up by the slag is left out.

**Basis of the inoculant percentage.** The source lists the inoculant in % by mass of the charge materials, although it is added to the iron stream and not to the furnace. The seven entries for melt 2, inoculant included, add up to 100.00% (*calculated*). We apply the 0.20% to the 1,666.7 kg of liquid iron, which gives 3.33 kg. On the source's basis, 0.20% of furnace charge plus inoculant, it would be 3.40 kg. The difference of 0.07 kg does not matter here.

### How the loop follows

- Liquid iron: 1,000 / 0.60 = **1,666.7 kg**.
- Returns: 1,666.7 − 1,000 good castings − 10 grinding dust = **656.7 kg**.
- Fresh iron: the liquid needs 1,574.0 kg Fe and the returns bring 610.9 kg after melt loss. Scrap, pig iron and alloys supply the remaining 963.2 kg after melt loss. The scrap to pig iron ratio then sets both flows.
- Total furnace charge: 779.3 + 215.1 + 656.7 + 27.2 + 13.8 + 4.7 = **1,696.8 kg**. The inoculant goes into the ladle.

### Fresh materials in, products and losses out

| Stream (kg/t castings) | Total | Fe | C | Si | Mn | P+S | Dirt, ash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Steel scrap | 779.26 | 771.23 | 0.78 | 0.78 | 2.34 | 0.23 | 3.90 |
| Pig iron | 215.12 | 201.61 | 9.03 | 3.23 | 1.08 | 0.17 | 0 |
| Carburiser | 27.19 | 0 | 26.92 | 0 | 0 | 0 | 0.27 |
| FeSi75 to the furnace | 13.79 | 3.31 | 0 | 10.34 | 0 | 0 | 0.14 |
| FeMn80 | 4.74 | 0.88 | 0.07 | 0 | 3.79 | 0 | 0 |
| Inoculant, **ASSUMED** FeSi75 | 3.33 | 0.80 | 0 | 2.50 | 0 | 0 | 0.03 |
| **In** | **1,043.42** | **977.82** | **36.81** | **16.85** | **7.20** | **0.41** | **4.34** |
| Good castings | 1,000.00 | 944.41 | 33.30 | 15.20 | 6.64 | 0.45 | 0 |
| Grinding dust | 10.00 | 9.44 | 0.33 | 0.15 | 0.07 | 0.00 | 0 |
| Melt and alloy losses, dirt | 33.48 | 23.97 | 3.17 | 1.49 | 0.50 | 0.01 | 4.34 |
| **Out** | **1,043.48** | **977.82** | **36.81** | **16.85** | **7.20** | **0.47** | **4.34** |
| **Residual, in − out** | **−0.06** | **0.00** | **0.00** | **0.00** | **0.00** | **−0.06** | **0.00** |

Rows are rounded from unrounded values, so a last digit can differ by 0.01.

- **Iron closes at 977.8 kg.** Iron yield is 944.4 / 977.8 = 96.6%.
- **Iron, carbon, silicon and manganese close by construction,** because scrap, carburiser, FeSi and FeMn were solved for. This proves the arithmetic, not the assumptions.
- **Phosphorus and sulfur were not solved.** The assumed feeds bring 0.06 kg less than the product needs.

### Test against the published charge

The same assumptions were applied to the actual charge of melt 2, which held 52.9% returns [2, Table 1]:

| Element | Predicted | Measured [2, Table 2] | Difference |
| --- | ---: | ---: | ---: |
| C | 3.11% | 3.33% | −0.22 points |
| Si | 1.21% | 1.52% | −0.31 points |
| Mn | 0.87% | 0.664% | +0.21 points |

**The real melt had more silicon and carbon, and less manganese, than our feeds would give.** Richer pig iron, silicon picked up from the furnace lining, or returns of another analysis could explain the silicon.

The silicon additions compare as follows, all in % of furnace charge plus inoculant:

| Addition | Melt 2 | Status for melt 2 | This balance (*calculated*) |
| --- | ---: | --- | ---: |
| FeSi75 to the furnace | 0.12% | Published [2, Table 1] | 0.81% (13.8 kg) |
| FeSi inoculant to the iron stream | 0.20% | Published [2, Table 1], grade not stated | 0.20% (3.3 kg) |
| Both together | 0.32% | *Calculated* sum, not a published figure | 1.01% (17.1 kg) |

**The 13.8 kg of FeSi75 to the furnace is therefore uncertain and probably high:** it is almost seven times the published share. The inoculant is the same in both by choice.

The predicted silicon counts the inoculant as FeSi75, which is **ASSUMED**. A grade with 65% silicon would lower the prediction by only about 0.02 points, so the grade does not explain the gap.

### Where the melt loss goes

Induction furnaces make 10–20 kg of slag per tonne of charge, with 10–30% FeO [1, p. 292]. That is 17–34 kg of slag and 1.3–7.9 kg of iron per tonne of castings (*calculated*). **Slag oxide therefore explains at most a third of the 24 kg of iron lost.** Metal beads in slag, spills and dust would have to carry the rest. The split is **OPEN**.

If all 3.17 kg of lost carbon burnt, it would give 11.6 kg of CO₂. This is an upper limit for the furnace.

## Sand balance

Sand is a second loop. It touches the metal only in the mould.

| Quantity | Value | Status |
| --- | --- | --- |
| New sand | 10% of the metal poured, or 2–3% of the sand mixed | [1, p. 472] |
| Mixed sand | 4.0 t per t poured | *Calculated* from that rule at 2.5% |
| Clay and coal dust | 0.4% of the mixed sand each | Middle of 0.3–0.5% [1, p. 472] |
| Water | 2.0% of the mixed sand | Middle of 1.5–2.5% [1, p. 472] |
| Share of the new sand that enters as cores | 50% | **ASSUMED** |
| Core binder | 1.5% of the core sand | Middle of 1.0–2.0% for amine cold-box [1, p. 126] |
| Coal dust and binder leaving as gas | 50% | **ASSUMED** |

| In (kg/t castings) | | Out (kg/t castings) | |
| --- | ---: | --- | ---: |
| New sand to the moulding mix | 83.3 | Spent sand and sand dust, dry | 207.3 |
| New sand to the cores | 83.3 | Gas from coal dust and binder | 14.0 |
| Clay | 26.7 | Water evaporated | 133.3 |
| Coal dust | 26.7 | | |
| Core binder | 1.25 | | |
| Water | 133.3 | | |
| **Sum** | **354.6** | **Sum** | **354.6** |

**About 6.7 t of sand circulates per tonne of castings.** The output is found by difference, so this balance closes by construction.

- **Reuse:** new sand is 2.5% of the mix, so reuse is 97.5%. The EU level for iron foundries is above 90% [1, p. 657], and a green sand system without troublesome cores can reach 98% [1, p. 412].
- **Sand to metal:** one compressor casing took 257 kg of moulding sand and 122 kg of core sand for 98 kg of iron [1, p. 407]. That is 3.9 t/t in total (*calculated*), close to our 4.0, but with far more core sand.
- **Core sand is the weak point.** It depends on the casting. A highly cored part would need more new sand and more binder.
- **Coal dust carbon is not a small item.** At an **ASSUMED** 75% C, burning all of it would give about 73 kg of CO₂, more than the furnace.

## Energy

| Quantity | On its own basis | Per t of good castings (*calculated*) |
| --- | --- | ---: |
| **Melting, reference value** | 600 kWh/t charge, **ASSUMED** within the achievable 550–650 [1, p. 302] | **1,018 kWh** |
| Melting, common range | 520–800 kWh/t charge [1, p. 302] | 882–1,357 kWh |
| Melting, Indian grey iron foundry | 660 kWh/t melt, monthly average [5] | 1,100 kWh |
| Melting and holding, EU performance level | 600–1,200 kWh/t liquid metal [1, p. 653] | 1,000–2,000 kWh |
| Theoretical minimum, melting only | 387 kWh/t melt [6, p. 4] | 645 kWh |
| Whole iron foundry, audit average | 2.5 MWh/t liquid metal, melting 55 ± 10% of it [1, p. 301] | 4.2 MWh |
| Whole US grey iron induction foundry | 3.8 MWh of electricity and 2.1 MWh of gas per t shipped [3, p. iv] | 5.9 MWh |
| Whole US grey iron cupola foundry | 0.7 MWh of electricity, 0.8 of gas and 1.6 of coke per t shipped [3, p. iv] | 3.1 MWh |

- **Conversions use our reference case:** 1.697 t of charge and 1.667 t of liquid metal per tonne of castings. The whole-foundry US figures are already per tonne shipped, taking 1 million Btu per short ton as 323 kWh/t.
- **Melting is not the whole foundry.** The audits add moulding, compressed air, ventilation, ladle heating and space heating. The audit average mixes furnace types.
- **The US induction plant is old and probably a high case.** Most of its furnaces keep molten metal over nights and weekends, and most of its gas heats the building [3, pp. 23–24].

**Total foundry energy for the reference case is OPEN.** The range of 4–6 MWh/t shows the scale, but it is not a design value.

### Compared with the Tier 0 estimate

[`cast-iron-foundry`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml) is a screening entry built on assumptions. This brief does not change it.

| Per t of castings | Tier 0 | This brief |
| --- | ---: | ---: |
| Steel scrap | 900 kg | 779 kg |
| Pig iron | 100 kg | 215 kg |
| Carbon source | 20 kg, counted as coke | 27 kg of carburiser |
| Ferroalloys | Included in the carbon source | 22 kg |
| Electricity | 700 kWh for melting, sand, fettling and heat treatment | 1,018 kWh for melting alone |
| CO₂ from the carburiser | 48 kg | At most 12 kg |
| Sand, clay, coal dust, binder | Not counted | 221 kg, dry |

- **Electricity looks low.** Tier 0 uses 550–650 kWh per tonne melted as if it were per tonne of castings. At 600 kWh/t charge, 700 kWh would cover melting alone only at a yield near 87%.
- **Its carbon does not add up.** It lets 80% of the recarburiser burn but aims at 3.4% C. Its 20 kg holds 16.5 kg of carbon. Even if all of it dissolved, scrap and pig iron at our or the library's analyses would bring the total only to about 2.2%.

Both points deserve a separate issue.

## Emissions and hazards

**Dust before any filter** (kg/t of iron produced, US factors, lowest quality rating E) [7, Tables 12.10-2 and 12.10-6]: 0.5 from induction melting, 2.1 from pouring and cooling, 1.6 from shake-out and 8.5 from cleaning. Sand handling gives 1.8 kg per tonne of sand, or 12 kg per tonne of castings at our sand rate (*calculated*). These figures rank the sources. They are not emissions of a modern, filtered plant.

- **Silica.** Sand handling and shake-out can release respirable crystalline silica. EU worker-protection law covers this dust and sets an exposure limit [1, p. 112].
- **Binder and coal-dust gas.** Hot metal breaks down binder and coal dust into carbon monoxide and organic vapours. Amounts are **OPEN**.
- **Water and molten iron.** Damp scrap or a failed cooling coil can cause a steam explosion (general practice, no source value).
- **Residues.** Slag, spent sand, filter dust and used lining each need their own outlet. Lining use is **OPEN**.

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `coverage.yaml` | No entry for castings. `iron-steel` is the nearest and covers crude steel |
| [`iron-steel-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1) | Ends at cast slab. Its hot metal (4.5% C, 0.5% Si) has less silicon than the foundry pig iron assumed here |
| [`quartz-sand-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/quartz-sand-1) | Possible sand supplier, but designed for silicon carbide. Grain size for moulding is not checked |
| [`steel-routes.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml) | Holds `cast-iron-foundry` (compared above), `pig-iron`, and `steel-casting`, the Tier 0 entry for the steel variant |
| `lci/open/`, other files | `ferrosilicon` and `bentonite-mined-dried-milled` are usable backgrounds. Foundry carburiser and core binder are not covered |
| [Iron and steel powder, #1672](1672-iron-and-steel-powder.md) | Also starts from liquid metal, but atomises low-carbon steel. No shared product |
| [Industrial clay, #780](780-industrial-clay.md) | Neighbouring mineral topic for the moulding clay |
| Foundry technology, [#1010](https://github.com/ChemE-as-Code/process-library/issues/1010) | Broader topic. This brief should be its iron case, not a second one |

## What is still missing

**For Tier 1, a sourced inventory:**

1. Metered electricity and gas for sand, compressed air, ventilation and fettling in one induction foundry.
2. A source for scrap and pig iron analysis, and measured recovery of carbon, silicon and manganese.
3. The split of melt loss between slag, spills and dust.
4. Core sand and binder per tonne for a defined casting.
5. Filtered dust, organic vapour and carbon monoxide per tonne of castings.

**For Tier 2, a balanced process model:**

1. A defined casting: weight, wall thickness, core volume and feeding system. These set yield and sand flow.
2. A furnace heat balance with batch schedule, tapping temperature and holding time.
3. A melt model for carbon, silicon and manganese, including reaction with the lining.
4. A sand model for clay burn-out, moisture, cooling and build-up of core residue.
5. Off-gas flows and filter sizes for melting, pouring, shake-out and sand handling.

**Weakest number: the 60% yield.** At 50% the furnace melts 2,035 kg of charge and needs 1,221 kWh. At 70% it melts 1,456 kg and needs 873 kWh. Fresh scrap changes by less than 1% either way, because returns stay inside. A melt loss of 3% instead of 1.5% raises scrap from 779 to 799 kg.

**Next deliverable:** a block flow diagram and stream table for one named casting, with the metal and sand loops above. Points 1 and 4 of the Tier 1 list should come first.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No text, table or figure is copied.

1. E. Aries, G. Chronopoulos, F. Schorcht, S. Roudier, *Best Available Techniques (BAT) Reference Document for the Smitheries and Foundries Industry*, European Commission JRC, EUR 40127, 2024, [doi:10.2760/4805267](https://doi.org/10.2760/4805267). © European Union; reuse under Decision 2011/833/EU, with acknowledgement. The JRC server was down, so the [copy of the Czech Ministry of Industry and Trade](https://mpo.gov.cz/assets/cz/prumysl/ippc-integrovana-prevence-a-omezovani-znecisteni/referencni-dokumenty-bref/2024/12/SF_BREF_2024-bref_compressed.pdf) was read. Printed page numbers (PDF page minus 36): p. 57 and 73 (market), 112 (silica), 126 (core binder), 160 (Table 2.25), 283 (Table 2.92), 292 (Table 2.95), 301–302 (energy), 407 (Table 3.16), 412 and 472 (sand), 653 (Table 4.1), 657 (Table 4.5).
2. P. Futas and co-authors, *Metallurgical Quality of Cast Iron Made from Steel Scrap and Possibilities of Its Improvement*, Metals 13 (2023) 27, [doi:10.3390/met13010027](https://doi.org/10.3390/met13010027). CC BY 4.0. Section 2, Tables 1 and 2: trial melts in a Slovak foundry with two 6 t induction furnaces. Melt 2 is one trial, not a yearly average.
3. R. E. Eppich (Eppich Technologies) for the US Department of Energy, [*Energy Use in Selected Metalcasting Facilities*](https://www.energy.gov/sites/default/files/2013/11/f4/energyuseinselectedmetalcasting_5_28_04.pdf), May 2004. Printed p. iv (Exhibit i), 13, 23–24 and 39–41. Prepared for the department; no licence statement checked, so single facts only.
4. KGHM ZANAM, [*Cast steel and cast iron castings*](https://www.kghmzanam.com/en/produkty/castings/cast-iron-castings/). Company web page, all rights reserved; facts only.
5. S. H. Arjunwadkar, M. R. Ransing, R. S. Ransing, *Seven Steps to Energy Efficiency for Foundries*, Foundry Management and Technology 143(3) (2015) 24–29, [author's version, Swansea University](https://cronfa.swansea.ac.uk/Record/cronfa24998/Download/0024998-08122015182331.pdf), case study section. Repository terms apply; facts only. The paper gives 2,500 t per month once as good castings and once as liquid metal, so the scale is uncertain.
6. J. F. Schifo, J. T. Radia (KERAMIDA Environmental), [*Theoretical/Best Practice Energy Use in Metalcasting Operations*](https://www.energy.gov/sites/default/files/2013/11/f4/doebestpractice_052804.pdf), prepared for the US Department of Energy, 2004. Printed p. 4 (Table 1) and 24 (Table 14). Its 351.5 kWh per ton is converted from short tons. No licence statement checked; single facts only.
7. US EPA, [*AP-42, Section 12.10, Gray Iron Foundries*](https://www.epa.gov/sites/default/files/2020-11/documents/c12s10.pdf), 1995. Tables 12.10-2 and 12.10-6, printed p. 12.10-6 and 12.10-10. US Government work.

**Not used for values:** the Ullmann chapter *Cast Iron and Cast Steel* named in the issue (licensed, not opened), and the USLCI and HiQLCD entries named there (names only, not opened). The standard EN 1561 was not read: the grade rests on what [2] says about it.
