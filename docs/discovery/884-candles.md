# Candles: unscented paraffin tealight

[Issue #884](https://github.com/ChemE-as-Code/process-library/issues/884) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.
The proposal is a white, unscented tealight of fully refined paraffin wax in an aluminium cup, made by
filling molten wax into pre-wicked cups. This is melting, forming and assembly, with no reaction. Most of
the material burden will come from purchased wax and aluminium.

Letters in brackets refer to the source register at the end. OPEN means no usable source was found.
ASSUMED values are ours and need replacing.

## Product

| Item | Reference candle | Basis |
| --- | --- | --- |
| Type | White, unscented tealight, up to 4 h burning time | Supplier specification [A] |
| Size | 37 mm diameter, 13 mm high | [A] |
| Wax | 11.3 g, 100 % fully refined paraffin, no dye or fragrance | [A]; its "net weight" is read as the wax fill |
| Wax grade | Melting point 55 to 65 °C, oil at most about 0.5 wt% | Range of a candle patent [B], ¶0011, taken over here (ASSUMED) |
| Cup | Aluminium, 0.56 g | Calculated below |
| Wick | Cotton [A], 0.05 g with its wick wax | Mass ASSUMED |
| Wick sustainer | Tinplate, 0.15 g | Material and mass ASSUMED |
| **Candle** | **12.06 g** | Sum |
| Gate | Packed in bags of 50, in cartons, on a pallet at the factory | Pack of 50 from [A] |

- **Why this one:** the tealight is a standard grade with public specifications, and it is a large product. In
  the EU's 2008 candle case it was about 50 % of the output of the producers in the Community industry
  ([C], recital 112).
- **Cup mass, calculated:** base and wall area 25.9 cm² (37 × 13 mm) × 0.080 mm × 2.70 g/cm³ = 0.56 g. The
  density is ASSUMED, a round value for aluminium; the foil alloy is OPEN. The
  thickness is ASSUMED within a foil supplier's 0.068 to 0.090 mm [D], which gives 0.47 to 0.63 g. The rim is ignored.
- **Fill check:** the charge fits the cup as solid wax but **not as one hot pour**, so the reference case fills in
  two stages. See [Filling in two stages](#filling-in-two-stages).
- **Sizes vary.** The same supplier sells 7.5 and 8.3 g tealights [A], and a machine builder gives 38 mm by
  17 mm as usual [F1]. Results per candle hold only for the stated mass.

Variants, not covered: scented container candles, pillars, tapers, stearin or plant wax candles, plastic cups.

## Routes and demonstrated scale

The rates are **supplier claims** for machines on sale. They are not measured plant output.

| Route | How it works | Largest rate found | Use |
| --- | --- | --- | --- |
| **Melt filling** (selected) | Molten wax is dosed into wicked cups on a cooling conveyor, here in two stages | 150,000 tealights/h, fills of 8 to 60 g [F2] | Tealights, glass and grave lights |
| Powder pressing | Wax is sprayed to powder, pressed, wicked and pushed into the cup | 225,000 tealights/h with linked presses, 75,000 per press [F3, F4] | Tealights, votives |
| Moulding (casting) | Wax solidifies in a cooled mould and is ejected | 8,500 candles/h, rotary machine [F5] | Household candles, pillars, votives |
| Drawing | An endless wick passes repeatedly through molten wax and a die | 12,000 candles/h [F6] | Household and taper candles |
| Dipping | Wicks are dipped repeatedly | 4,000 candles/h [F5] | Specialities |
| Extrusion | Wax powder is pushed through a die around the wick | 1,200 kg/h [F7] | Pillar, household and taper candles |

**Is it commercial?** The issue calls deployment unverified. The evidence separates into three points:

1. **Tealights are an industrial product: verified.** The producers in [C] made 229,110 t of candles in the
   investigation period (Table 3), about half of it tealights, so roughly 115,000 t (calculated). EU output of all
   candles was 484,048 t in the investigation period of the 2025 case ([G], Table 6).
2. **A named producer: verified for the product.** Bolsius reports 1,443,428,479 items of all kinds in 2021, from
   factories in Zalesie, Roermond and Moerdijk, and claims the pressed tealight as its own invention
   ([H], PDF pp. 12 and 15). It does not say how many tealights it makes, or by which route today.
3. **Melt filling at a named plant: OPEN.** The machine builder states that tealights were first pressed and are
   now almost all filled [F1]. The Commission also describes candle making as heating wax and shaping it in moulds
   or containers while it cools ([G], recital 23). Neither names a plant with its rate.

**Choice:** melt filling. It is the current main route according to the one source that compares them, it needs no
powder plant, and it avoids the dust hazard below. Pressing is the first variant. It is older, claims higher
rates, and has the better public operating data: a patent gives 7 to 28 MPa, 1 to 20 s and wax at 15 to
25 °C ([B], ¶0015), after spraying onto a cooled drum at 68 to 70 °C (¶0053). That patent covers scented votives.

**Sources named in the issue**

- **Wickbond** [I] pours container candles and also lists tealights. It states up to 10,000 units a month in-house,
  which is small-batch scale and not a reference plant.
- **Candles Scandinavia** [J] makes scented candles from rapeseed-based wax. It reports 25,000 candles a day for
  2021/22 (PDF p. 6) and a fully automated line commissioned in 2024 with start-up problems (PDF p. 4). This is a
  commercial plant for a different product. The page the issue links (p. 16) holds only a signature line.

## Boundary

- **Functional unit:** 1,000 packed tealights at the factory gate. Results per tonne of wax are given as well.
- **Inside:** wax receipt and heated storage, melting, filtering, cup sorting, fitting of wick and sustainer,
  two-stage filling, cooling, inspection, remelting of rejected wax, packing.
- **Cup:** the finished aluminium cup is an **input inside the product system**. Its aluminium must be counted. Cup
  stamping and its punching scrap happen at the cup supplier (ASSUMED) and are OPEN.
- **Wick:** bought ready-made and pre-waxed.
- **Outside:** wax refining, aluminium, cotton and steel production (upstream datasets), distribution, burning and
  disposal. Burning releases the fossil carbon of the wax, so a gate result must not be read as the life-cycle
  footprint.
- **Wax delivery:** solid slabs in the reference case (ASSUMED). Molten delivery by heated tanker is the variant.

Steps: wax → melting tank (80 °C, ASSUMED) → filter → first pour into wicked cups → cooling
conveyor → second pour → cooling conveyor → inspection → packing. Rejected candles go to a melt-out step that returns the wax to the melting tank.

### Filling in two stages

The densities are 0.782 g/cm³ for liquid wax at 80 °C and 0.893 g/cm³ for solid wax at 7.5 °C ([E], Table 3, sample
58–62). The cup holds 14.0 cm³ by its outer size (37 × 13 mm) and 13.8 cm³ inside the 0.080 mm wall. Everything in
the table is calculated, and the 85/15 split is **ASSUMED**.

| State | Arithmetic | Volume, cm³ | Fits 13.8 cm³? |
| --- | --- | ---: | --- |
| Whole charge as liquid | 11.3 / 0.782 | 14.45 | **No**, 0.7 too much (0.5 above the 14.0 outer volume) |
| Stage 1, 85 %, liquid | 9.605 / 0.782 | 12.28 | Yes, 89 % full |
| Stage 1 after solidifying | 9.605 / 0.893 | 10.76 | Yes |
| Stage 2, 15 %, liquid on solid stage 1 | 10.76 + 1.695 / 0.782 | 12.92 | Yes, 94 % full |
| Whole charge as solid | 11.3 / 0.893 | 12.65 | Yes, 92 % full |

- **Condition:** stage 1 must be partly solid before stage 2 is poured. Counting solid and liquid wax at the two
  densities above, at least 44 % of the stage 1 mass must have solidified just to stay below the brim. The reference
  case assumes full solidification, which leaves 0.85 cm³ free.
- **Largest single pour:** 13.8 cm³ × 0.782 g/cm³ = 10.8 g, brim-full. A single-pour line would need a smaller charge
  or a taller cup.
- **Limits of the check:** wax just below its melting point is less dense than at 7.5 °C, so the real margin after
  stage 1 is smaller. Wick and sustainer volume and the shape of the rim are ignored.
- **Equipment:** the filling line in [F2] passes the cups through several filling stations, which suits staged filling.
  Its stated 8 to 60 g range is not said to be per pour or per candle. If it is per pour, the 1.7 g top-up needs
  another dosing unit (OPEN).

Staging moves no wax across the boundary and does not change the total charge, so the balance and the duties below
stay the same. It does lengthen the cooling conveyor, by an amount that is OPEN.

## Mass balance (calculated)

ASSUMED: 2 % of filled candles are rejected and all their wax is remelted; 0.5 % of the fresh wax is lost as
spills, filter residue and cleaning waste; cup, wick and sustainer of rejected candles are scrapped. The remelt has
support: a Swedish candle maker reports that all uncoloured stearin can be returned ([K], PDF p. 24). The two
rates have no source.

| Stream | kg per 1,000 candles | kg per t fresh wax |
| --- | ---: | ---: |
| **In:** fresh wax | 11.357 | 1,000.0 |
| **In:** cups | 0.571 | 50.3 |
| **In:** wicks | 0.051 | 4.5 |
| **In:** sustainers | 0.153 | 13.5 |
| **Total in** | **12.132** | **1,068.3** |
| **Out:** candles | 12.060 | 1,061.9 |
| *of which wax* | *11.300* | *995.0* |
| **Out:** wax lost to waste | 0.057 | 5.0 |
| **Out:** scrapped cups, wicks and sustainers | 0.016 | 1.4 |
| **Total out** | **12.132** | **1,068.3** |
| *Internal: wax filled* | *11.531* | *1,015.3* |
| *Internal: wax remelted* | *0.231* | *20.3* |

One tonne of fresh wax gives 88,053 good candles. The totals agree before rounding, and the remelt loop crosses
no boundary. There is no reaction, so conservation is all this balance tests.

Packaging passes through and is left out of the totals: 0.08 kg of polyethylene film and 0.40 kg of corrugated
board per 1,000 candles, both ASSUMED. For comparison, a retail pack of 100 tealights is listed at 1.30 kg [L], or
13.0 g per candle with packaging. Its wax is a paraffin and plant wax blend, so this is only an order-of-magnitude check.

## Energy

**Property values.** Heat capacities are 2.10 kJ/(kg K) solid and 2.49 kJ/(kg K) liquid, measured at 7.5 and 80 °C on a
58–62 °C wax ([E], Table 3). The heat of fusion is 189 kJ/kg for a 58–60 °C paraffin ([E], Table 1, a literature
value cited there). The 206 kJ/kg in Table 2 of [E] also contains sensible heat, so it is not used. Wax arrives
at 20 °C, melts at 60 °C, is filled at 80 °C and leaves the line at 25 °C (all ASSUMED).

| Duty (calculated, no losses) | Arithmetic | kJ/kg |
| --- | --- | ---: |
| Heat and melt | 2.10 × 40 + 189 + 2.49 × 20 | 322.8 |
| Cool and solidify | 2.49 × 20 + 189 + 2.10 × 35 | 312.3 |

| Per unit (calculated) | Wax handled | Heat to melt | Cooling |
| --- | ---: | ---: | ---: |
| 1,000 candles | 11.587 kg melted, 11.531 kg cooled | 3.74 MJ (1.04 kWh) | 3.60 MJ (1.00 kWh) |
| 1 t fresh wax | 1,020.3 kg melted, 1,015.3 kg cooled | 329 MJ (91 kWh) | 317 MJ (88 kWh) |

- The melt duty treats the remelted wax as starting from 20 °C. The heat of the small metal parts is ignored.
- Other fusion heats in Table 1 of [E], 147 to 163 kJ/kg, would lower the melt duty to between 281 and 297 kJ/kg.
- With molten delivery at 80 °C only the remelt needs melting, 0.07 MJ per 1,000 candles, plus tank losses (OPEN).
- At the claimed 150,000 candles/h the line would use 1,695 kg/h of wax in good product, about 156 kW of
  melting heat and 150 kW of cooling.

**Electricity for a tealight plant: OPEN.** The one factory figure found is for stearin crown candles at a modern
Swedish plant: electricity 790, fuel oil 62 and burnt stearin 150 per kg of candle ([K], PDF p. 24). The table
labels these kWh, but they must be **Wh**:

- With the report's own emission factors, 0.790 × 7.67 + 0.062 × 288 = 24 g CO₂e/kg. The report's result
  for candle manufacturing is 0.02 to 0.03 kg/kg (PDF p. 28).
- Read as kWh, the same sum would be 24 kg/kg, about a thousand times the reported result.

So that plant used about 0.79 kWh of electricity and 1.00 kWh of energy in total per kg. This is roughly ten times the
melting heat above. It covers another product, another wax and probably another forming route. As a sensitivity value it
would give about 8.9 kWh of electricity per 1,000 tealights, and it must not be presented as tealight data.

## Links to the library

| Feed | Library record | Status |
| --- | --- | --- |
| Paraffin wax | [`paraffin-wax-slack-wax-hydrofinishing`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) | Usable for screening only. Named fully refined, but built on vacuum gas oil as a proxy for slack wax and on ASSUMED energy. No melting point or oil content |
| Paraffin wax, process | [lube-base-oils-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) | **Not a wax source.** It makes Group II base oils and converts the wax by isodewaxing (D-007). Solvent dewaxing, which would yield slack wax, was rejected there (D-001) |
| Paraffin wax, process | [linear-paraffins-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/linear-paraffins-1) | Not suitable. C10 to C13 paraffins for detergents |
| Aluminium for the cup | [aluminium-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1), [`aluminium-semis-rolled`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/metals-alloys.yaml) | Rolled sheet is a proxy for foil. **Gap:** foil rolling and cup stamping |
| Sustainer | [`tinplate`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml) | Proxy. Stamping missing |
| Cotton wick | none | **Gap:** cotton yarn, braiding and wick treatment |
| Packaging | `polyethylene-film`, `corrugated-board-box` | Linked, masses ASSUMED |
| Hard-wax additive | [`polyethylene-wax`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml), [brief 1713](1713-polyolefin-waxes.md) | Not needed for the reference candle. That brief leaves the grade OPEN |
| Stearin (variant) | none | **Gap**, see [#978](https://github.com/ChemE-as-Code/process-library/issues/978) |

A paraffin wax process belongs to [#1267](https://github.com/ChemE-as-Code/process-library/issues/1267). It should come
first, because a candle entry adds little until its main feed is more than a proxy. The candle is best kept as a
downstream consumer of that entry.

## Safety and environment

- **Molten wax burns.** The flash point is 199 °C (closed cup) and the melting point 50 to 57 °C [M]. The assumed
  tank at 80 °C is well below that, so the hazard is overheating. Heat with hot water or low-pressure steam where possible, and
  add an independent high-temperature cut-out and level protection (our recommendation).
- **Fume and burns.** Fume irritates eyes, nose and throat, and the card lists a limit of 2 mg/m³ as a
  time-weighted average. It advises local exhaust and heat-insulating gloves for molten wax [M].
- **Wax dust can explode (pressing route).** A paraffin powder with a median of 460 µm, tested on its fraction below
  250 µm, had a lower explosion limit of 30 g/m³ and dust class St 1 ([N], pp. 318–319, material 5587). A synthetic
  hydrocarbon hard wax below 63 µm reached 8.5 bar, 141 bar m/s and an ignition energy between 1 and 3 mJ
  (pp. 242–243, material 5511). The second is not candle paraffin, and results depend on particle size. A pressing
  line needs tests on its own powder, plus earthing, dust removal and explosion protection. Melt filling makes no powder.
- **Aluminium cups.** The Nordic Swan criteria exclude disposable metal containers, partly because the steel wick
  holder hinders recycling ([O], p. 12). The reference candle could not carry that label.
- **Emissions and wastewater** from tank vents, cleaning and cooling water are OPEN.

## Open questions

**Blocking a Tier 1 entry**

1. Measured electricity and heat per 1,000 tealights or per kg for a tealight plant.
2. A paraffin wax dataset with a stated grade, not based on vacuum gas oil as a proxy (#1267).
3. Weighed masses of cup, wick, sustainer and packaging, and the alloy and recycled share of the cup.
4. Reject rate, share of wax remelted and net wax loss from a plant.
5. Datasets for foil rolling, cup stamping and cotton wick.

**Blocking a Tier 2 entry**

1. A named melt filling plant with annual output, line rate and operating hours.
2. Filling temperature, real split between the pours, solid share before the second pour, cooling time and cooling
   medium. Sample 58–62 in [E] loses 12.4 % of its liquid volume between 80 and 7.5 °C (Table 3).
3. Whether wax arrives molten or solid, and the tank heat losses.
4. A wax specification with viscosity and penetration, and the product standards (EN 15426, EN 15493 and EN 15494
   were not consulted).
5. For the pressing variant, powder size, press energy and dust test data.

## Source register

Opened on 2026-12-29. Facts are cited and calculations are our own. No text, table or figure is reproduced. No
open licence was checked or claimed for the company pages and reports; single facts only are used.

| Source | Locator used | Type |
| --- | --- | --- |
| **A** Welburn Candles, [50 Pack 12g Tealight Candle](https://welburncandles.com/50-pack-12g-tealight-candle/) | Product specifications and range table | Supplier claim |
| **B** S.C. Johnson, [EP 1 034 238 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1034238NWB1/document.pdf), 2003 | ¶0011, ¶0015, ¶0053 (Example I) | Patent |
| **C** European Commission, [Regulation (EC) No 1130/2008](https://www.legislation.gov.uk/eur/2008/1130/pdfs/eur_20081130_adopted_en.pdf) | Recital 112, Table 3 | Legal text, verified questionnaire data |
| **D** Mingtai, [Aluminum foil for tea lights](https://m.mingtai-al.com/Aluminum-Foil-for-tea-lights.html) | Thickness | Supplier claim |
| **E** Ukrainczyk, Kurajica and Šipušić, [Thermophysical Comparison of Five Commercial Paraffin Waxes](https://hrcak.srce.hr/file/83716), Chem. Biochem. Eng. Q. 24 (2), 2010 | Table 1, p. 130; Tables 2 and 3, p. 134 | Journal article, free to read |
| **F1** Herrhammer, [Tealights and grave lights](https://www.herrhammer.de/en/types-of-candles/tealights-cemetery-candles/) | Size, history of the routes | Supplier claim |
| **F2** Herrhammer, [Tealight casting line TGA](https://www.herrhammer.de/en/machines/filling/tealight-casting-line-tga/) | Rate, filling weight, filling stations, cooling belt | Supplier claim |
| **F3** Herrhammer, [Rotary press RPM](https://www.herrhammer.de/en/products/rotary-pressing/production-line-for-50000-or-75000-tealights-per-hour/) | Rate | Supplier claim |
| **F4** Herrhammer, [Press center RPM](https://www.herrhammer.de/en/products/rotary-pressing/press-plant-for-150000-or-225000-tealights-per-hour/) | Rate | Supplier claim |
| **F5** Herrhammer, [All machines](https://www.herrhammer.de/en/products/) | Casting and dipping rates | Supplier claim |
| **F6** Herrhammer, [Candle drawing line KHZA](https://www.herrhammer.de/en/machines/drawing/candle-drawing-line-khza/) | Principle, rate | Supplier claim |
| **F7** Herrhammer, [Powder spray drum PST](https://www.herrhammer.de/en/machines/wax-preparation/powder-spray-drum-pst/) | Matching machines, extruder press | Supplier claim |
| **G** European Commission, [Implementing Regulation (EU) 2025/1732](https://eur-lex.europa.eu/eli/reg_impl/2025/1732/oj/eng) | Recital 23, Table 6 | Legal text (provisional duty) |
| **H** Bolsius, [Impact Report 2023](https://www.bolsius.com/wp-content/uploads/2023/09/Bolsius-Impact-Report-2023-English.pdf) | PDF pp. 12 and 15 | Company report |
| **I** Wickbond, [Capabilities](https://wickbond.com/capabilities) | Candle formats, production capacity | Company claim |
| **J** Candles Scandinavia, [Interim report May to October 2024](https://storage.mfn.se/5d6400a4-c9fc-432b-9897-3553231bcc0d/delarsrapport-candles-scandinavia-ab-maj-okt-2024.pdf) (Swedish) | PDF pp. 4, 6 and 16 | Company report |
| **K** RISE, [Climate impact from Nordic Swan Ecolabelled Candles](https://web.archive.org/web/2024/https://www.svanen.se/4adec3/siteassets/rapporter--undersokningar/final-report-climate-case-candles.pdf), 2023 | PDF pp. 24 and 28 | Research institute report, archived copy; the original link returned an error |
| **L** IKEA, [GLIMMA unscented tealight](https://www.ikea.com/gb/en/p/glimma-unscented-tealight-50097995/) | Materials, package weight | Retailer page |
| **M** ILO and WHO, [ICSC 1457, Paraffin wax](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=1457&p_version=2) | Physical data, prevention, exposure limit | Safety card |
| **N** BIA (now IFA), [Report 13/97, Combustion and explosion characteristics of dusts](https://www.dguv.de/medien/ifa/en/pub/rep/pdf/rep02/biar1397/report-13-97.pdf) | pp. 242–243 and 318–319 | Institute report |
| **O** Nordic Ecolabelling, [Background document for candles, 088/3](https://joutsenmerkki.fi/wp-content/uploads/2026/05/088eo_3_0_BD.pdf) | p. 12 | Ecolabel document |

**Not read:** the Ullmann chapter [Candles](https://doi.org/10.1002/14356007.a05_029). Only the notes in the issue were
seen, and no content or values from it are used. The energy data behind [K] is cited there as a personal
communication and is not public. The EN candle standards are paid and were not opened. No licensed database was used.
