# Dental zirconia milling blanks from yttria-stabilised zirconia powder

**Unreviewed discovery brief for [#945](https://github.com/ChemE-as-Code/process-library/issues/945) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**ASSUMED** marks our own choices, *calculated* marks values derived here, and **OPEN** marks what no source gave. Numbers in brackets point to the [source register](#source-register).

## Answer

- **Product:** pre-sintered zirconia milling blanks. They are porous, chalk-like discs or blocks that a dental laboratory mills into crowns and bridges and then sinters to full density.
- **Reference route:** press purchased zirconia powder in a die, press it again isostatically, burn out the binder and pre-sinter at about 1,000 °C, then machine to size.
- **Main result:** one manufacturer used **1,056 kg of powder per tonne of finished blanks** in 2021, a mass yield of 94.7% (*calculated* from 1, p. 78). Between 2019 and mid-2022 the yield was 90–95%.
- **Deployment:** the same manufacturer made **2.18 million blanks in 2024** (3, p. 22). Its capacity in 2023 was 2.00 million blanks a year (2, p. 192).
- **Main gap:** furnace energy. Only the company's total electricity is public, 13.3 kWh per kg of blanks in 2021 (*calculated*), and that includes other products and offices.
- **Recommendation:** worth a small process entry once a furnace load or a zirconia powder source is available. Almost all the material burden sits in the powder, which the library cannot supply yet.

**Why this product.** "Dental materials" is a family of products. This one has a real thermal process, a public multi-year powder and product record, and known output. Most other members are mixtures of purchased materials.

## Which dental material

| Member of the title | Factory step | Evidence of scale | Decision |
| --- | --- | --- | --- |
| **Zirconia milling blank** | Pressing, binder burnout, pre-sintering, machining | 1,806,367 blanks made in 2023 (2, p. 193) and 2,181,904 in 2024 (3, p. 22) | **Selected** |
| Glass-ceramic block | Melting, casting, machining, crystallisation (2, p. 134) | 1.14 million blocks sold in 2023 by the same company (2, p. 468) | Second choice. No feed or yield record found |
| Resin denture teeth | Mixing PMMA powder with methyl methacrylate, slicing, hot pressing | One project planned for 350,000 sets a year from about 7.7 t of resin, monomer and pigment (4, tables of products and raw materials) | Ruled out: small, and mostly forming of purchased polymer |
| Light-cured composite paste | Mixing monomers with treated glass or silica filler | **OPEN**, no plant capacity found | Ruled out: mixing only |
| Alginate impression powder | Dry blending | **OPEN**, no plant capacity found | Ruled out: mixing only. The [sodium alginate brief](709-alginates.md) covers its main ingredient |
| Dental gypsum and investments | Calcining gypsum, blending | **OPEN**, not searched further | Belongs to calcium sulfate, #1125 and #1293 |
| Cements | Glass or oxide powder plus a liquid | **OPEN**, not searched further | Several small products without one common process |
| Amalgam alloy powder | Melting, atomising or filing, heat treatment | **OPEN**, no plant capacity found | Ruled out: the EU banned amalgam exports from January 2025 and manufacture and import from July 2026, with a narrow medical exception (5) |

Treatment of patients, dental practice and the laboratory's milling, final sintering and glazing are **out of scope**.

## Boundary and product

| Item | Choice |
| --- | --- |
| Product | Pre-sintered blank of zirconia with about 3 mol% yttria, white, single layer. **ASSUMED** grade; the company also sells coloured and layered blanks |
| Composition | One producer's powder has at least 99% ZrO2 + HfO2 + Y2O3, with 4.5–6.0% Y2O3, up to 5% HfO2 and up to 0.5% Al2O3 (6, p. 17). 3 mol% yttria is 5.4 wt% (*calculated*), inside that range |
| Fired properties | ISO 6872 is the standard for dental ceramics. It was not read, so strength and solubility limits are **OPEN** |
| Functional unit | 1,000 kg of finished blanks. At the 2021 average of 353 g each, that is about 2,830 blanks (*calculated* from 1, p. 78) |
| Feed | Spray-dried, ready-to-press zirconia powder with binder, delivered to the gate |
| Other inputs | Electricity, isostatic press water (recirculated), bags, packaging |
| Out | Blanks, machining scrap and rejects, burnout gas, collected dust |
| Inside | Sieving, die pressing, isostatic pressing, burnout and pre-sintering, machining, inspection, packing |
| Outside | Zircon mining, zirconia and yttria manufacture, powder milling and spray drying, everything in the dental laboratory |
| Site and capacity | **OPEN**. The reference record comes from Qinhuangdao, China |

```text
 zirconia powder --> [sieve] --> [die press] --> [isostatic press] --+
 with binder                                      ^          |       |
                                                  +--water---+       |
                                                                     v
 burnout gas <-- [electric furnace: burnout to about 450 C, <--------+
                  then pre-sinter at about 1,000 C]
                                |
                                v
                          [machining] --> [inspection] --> ZIRCONIA BLANKS
                                |               |
                                v               v
                         scrap and dust      rejects
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Die pressing, isostatic pressing, pre-sintering, machining** | Aidite, Qinhuangdao: capacity 1,020,000 blanks in 2021, 1,362,400 in 2022 and 2,002,000 in 2023; **output** 968,466, 1,247,300 and 1,806,367 (2, pp. 192–193). Output 2,181,904 in 2024 (3, p. 22) | **Reference** |
| Same route, second maker | Dental Direkt, Spenge, Germany: presses every blank isostatically at up to 3,000 bar (7, p. 3). It calls itself Europe's largest producer of dental zirconia (8). Tonnage **OPEN** | Confirms the route |
| Same route, small site | Tianjin project planned for 30,000 blanks a year, 2022 permit report (6, p. 9). A plan, not output | Firing schedule only |
| Die pressing without the isostatic step | Comparison blanks in a 3M patent (9, col. 35, ll. 16–24) | Laboratory variant |
| Zirconia sol, gel, supercritical drying, calcining | Described in a 3M patent (10, paras. 71–76). No rate | Variant without plant scale |
| Slurry cast in plaster moulds, then isostatic pressing | Examples in a Kuraray Noritake application (11, para. 180) | Laboratory variant |

At the average weight of early 2022, 358 g, the 2023 output is about 650 t and the 2024 output about 780 t (*calculated*). The use of that weight for later years is **ASSUMED**.

The company also planned another 1.96 million blanks a year of zirconia capacity (2, p. 469). Whether that plant runs today is **OPEN**.

## Reported operation

1. **Die press.** A patent example presses at 300 kg/cm², about 29 MPa, for 90 s (12, para. 55).
2. **Isostatic press.** The same example uses 1,700 kg/cm², about 167 MPa, for 5 min (12, para. 55). Another uses 170 MPa for 1 min (13, example 1). The green density aimed for is 2.8–3.2 g/cm³ (10, para. 70).
3. **Burn out the binder.** A maximum of 450 °C was used for a commercial ready-to-press powder (9, col. 35, ll. 19–20).
4. **Pre-sinter.** Examples hold 1,000 °C for 2 h (12, para. 55) and 1,025 °C for 2 h (13, example 1). A heating rate of 100 K/h is reported (9, col. 35, ll. 20–21). The blank reaches 40–60% of its final density (10, para. 73).
5. **Furnace cycle.** The Tianjin report plans about 8 h of heating to at most 1,040 °C and 12 h of cooling, in electric furnaces (6, pp. 15 and 17).
6. **Machine and inspect.** Fired blanks are cut to size, repaired, bonded, printed and packed (2, pp. 133–134).

A higher pre-sintering temperature makes the blank harder and wears the milling tools. A lower one leaves it weak and prone to chipping (10, para. 74).

## Balance per tonne of blanks

### What the plant record shows

The Shenzhen exchange asked the company to explain its powder use. The masses below are from its reply (1, p. 78); the last three columns are *calculated*.

| Period | Powder used, t | Finished blanks, t | Mass yield | Powder per tonne | Average blank |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2019 | 252.57 | 230.19 | 91.1% | 1,097 kg | 333 g |
| 2020 | 315.57 | 283.62 | 89.9% | 1,113 kg | 344 g |
| **2021** | **361.10** | **341.82** | **94.7%** | **1,056 kg** | **353 g** |
| January to June 2022 | 216.55 | 201.48 | 93.0% | 1,075 kg | 358 g |

The company explains the better yield since 2021 by an improved firing curve, which allowed less machining allowance (1, pp. 78–79). The reference uses 2021, the last full year in the record.

### Reference balance

The record gives only the total loss of 56.4 kg. Splitting it needs the organic content of the powder, which the company does not state. **ASSUMED:** 3 parts of organics per 100 parts of oxide, the 2 parts of binder plus 1 part of glycerin in a laboratory example (14, para. 192).

| In | kg | Out | kg | Status of the output |
| --- | ---: | --- | ---: | --- |
| Zirconia powder with binder | 1,056.4 | Finished blanks | 1,000.0 | Functional unit |
| | | Organics burned out | 30.8 | *calculated*, content **ASSUMED** |
| | | Oxide in scrap, rejects and dust | 25.6 | *calculated* by difference |
| **Total** | **1,056.4** | **Total** | **1,056.4** | |

**Closure residual: 0.0 kg, by construction.** The oxide loss is a difference, so the zero is not a check of the plant data. Combustion air and its products are left out of the table.

- **Sensitivity to binder:** 1 part of organics gives 10.5 kg burned and 45.9 kg of oxide loss. With 5 parts it is 50.3 kg and 6.1 kg. The total loss stays the same.
- **Carbon dioxide:** about 61 kg from burnout if the organics are **ASSUMED** to have the formula of polyvinyl alcohol, C2H4O, and burn completely. The real binder is **OPEN**.
- **Moisture** in the powder is **OPEN**. It is counted in the oxide loss here.
- **Attached parts:** the finished weight may include glue or a holder ring. The source does not say, so the true oxide yield could be lower.
- **Water:** the company reports no industrial wastewater (2, p. 250). The Tianjin report recirculates the press water and tops it up (6, p. 16). The make-up is **OPEN**.
- **Emissions:** weighing, sieving, die filling and blank repair release dust, which pulse filters collect. A small organic vapour stream passes a UV unit and activated carbon (2, p. 250). Flows are **OPEN**.

### Electricity

| Year | Company electricity (2, p. 196) | Blanks made (2, p. 193) | Per blank, *calculated* |
| --- | ---: | ---: | ---: |
| 2021 | 4.55 GWh | 968,466 | 4.7 kWh |
| 2022 | 4.70 GWh | 1,247,300 | 3.8 kWh |
| 2023 | 6.55 GWh | 1,806,367 | 3.6 kWh |

For 2021 this is 13.3 kWh per kg of blanks. **Do not use it as process energy.** It covers production, research and office equipment, and the company also melts glass ceramics. It is a ceiling for the blanks only if none of their production is contracted out or run on energy not counted here.

Heating the powder charge from 25 to 1,040 °C takes only about 0.18 kWh per kg of blanks, with an **ASSUMED** mean heat capacity of 0.6 kJ/(kg K). The furnace, its supports and its losses will use more. The furnace demand is therefore **OPEN** between these two figures.

### Record that was not used for the balance

The Tianjin report does not close (6). It plans 2,088 kg of powder (p. 11) for 30,000 blanks of 100 g (p. 10), or 3,000 kg of product, plus 170 kg of scrap and rejects (p. 37). Outputs exceed the feed by **1,082 kg**. A 100 g blank of the stated 40 × 20 × 15 mm would also have a density of 8.3 g/cm³, above the report's own 5.85 g/cm³ for zirconia powder (p. 11). The report prints the isostatic pressure as 200–260 Pa (p. 16), which we read as MPa. Only its firing schedule and composition are used here.

## Library overlap

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/mappings.yaml` on 29 December 2026.

**No library process makes dental materials, zirconia or yttria.** None of the four has an entry for zirconia powder.

| Library item | What it means here |
| --- | --- |
| Zirconium compounds, #1270 | The needed upstream entry. It should end at a 3 mol% yttria powder, or the blank entry must buy an estimate |
| [Hafnium, #792](792-hafnium.md) | Covers nuclear-grade zirconium with hafnium removed. Dental powder keeps its hafnium, so that split does not apply |
| [Technical ceramics, #782](782-technical-ceramics.md) | Alumina porcelain. Shares forming and firing steps, not the balance |
| [Whiteware, #1470](1470-whiteware-ceramics.md) | Slip-cast and glazed in a gas kiln. No shared balance |
| [Silicon nitride powder, #1471](1471-silicon-nitride-powder.md) | Ends at a powder. No overlap |
| [Glass ceramics, #757](757-glass-ceramics.md) | Excludes dental grades, so the second choice above is still uncovered |
| `methyl-methacrylate-1`, `pmma-1` | Feeds for resin teeth and denture base, not for this product |
| Silica in `chemicals/chemicals.yaml` | Filler for composites, not for this product |

## Safety

**Not assessed.** Points to start from:

- Zirconia dust arises at powder handling and dry machining. The US workplace limits are 5 mg/m³ for zirconium compounds, as Zr, and 1 mg/m³ for yttrium, both 8-hour averages (15).
- Isostatic presses hold water at 170–300 MPa. The stored energy is **OPEN**.
- Binder vapour needs enough air during burnout. Its composition and flammable limits are **OPEN**.

## Open points

- **OPEN:** furnace type, load per batch and electricity per batch. This decides the energy result.
- **OPEN:** binder type and content of the commercial powder, and its moisture.
- **OPEN:** split of the loss between pressing rejects, machining scrap and dust, and how much is recycled. The company says scrap and rejects can be recovered (2, p. 250), but gives no amount.
- **OPEN:** mass balance for the 2023 and 2024 output. The powder record ends in June 2022.
- **OPEN:** inventory for yttria-stabilised zirconia powder.
- **OPEN:** press, vacuum bag and packaging consumption per blank at the large plant.

**Next deliverable:** the environmental report behind permit 秦开审批环表[2024]第31号 for the company's new plant (2, p. 470). It should list furnaces, power, powder and waste for a known capacity.

## Source register

Facts are restated in our own words. Unless noted, no open licence was established for a source, and nothing is reproduced from it. Chinese sources were read in Chinese. Page numbers are the printed ones; for (2) they are the last part of the printed number, so p. 192 is 1-1-192.

1. [Aidite, reply to the second-round inquiry of the Shenzhen Stock Exchange](http://reportdocs.static.szse.cn/UpFiles/rasinfodisc1/202211/RAS_202211_0001842EB057353FD74CA80BA1DC143F.pdf), November 2022. Question 7, pp. 77–79. Basis of the balance; the company's own figures.
2. [Aidite (Qinhuangdao) Technology, prospectus](https://pdf.dfcfw.com/pdf/H2_AN202406201636731608_1.pdf), June 2024. Process pp. 133–135, capacity and output pp. 192–193, electricity p. 196, environment p. 250, expansion pp. 468–470.
3. [Aidite, annual report 2024](http://notice.10jqka.com.cn/api/pdf/25ce333fb00596b9.pdf), 2025. P. 22, output and sales.
4. [Environmental report for a resin denture tooth project](https://www.hnhx.gov.cn/ueditor/php/upload/file/20210122/1611278224763900.pdf), Anyang Yingpai Dental Materials, November 2020. A plan, not output.
5. [Summary of Regulation (EU) 2024/1849](https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1786205), European Parliament Legislative Observatory, 2024.
6. [Environmental report for a zirconia and glass-ceramic project](https://18501417.s21i.faiusr.com/61/ABUIABA9GAAgvvb-lAYotN2KwAQ.pdf), Yiling (Tianjin) Biotechnology, May 2022. Section 2 and the waste section. A plan, not output.
7. [The transparent zirconia production](https://www.dentaldirekt.de:443/system/files/media/documents/2018-07/1802_faltblatt_produktion_en_a4_web.pdf), Dental Direkt, 2018. P. 3. Company leaflet.
8. [About us](https://www.dentaldirekt.de/en/about-us), Dental Direkt, read 29 December 2026. Company statement.
9. [US 9,592,105 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9592105), 3M, 2017. Comparison blanks, column 35, read from the page image.
10. [EP 3 076 894 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3076894NWB1/document.html), 3M, 2017. Paras. 70–76.
11. [EP 3 936 081 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3936081NWA1/document.html), Kuraray Noritake Dental. Para. 180.
12. [EP 3 903 761 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3903761NWA1/document.html), Kuraray Noritake Dental, 2021. Para. 55.
13. [US 11,413,123 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11413123), Kuraray Noritake Dental. Column 12, example 1, read from the page image.
14. [EP 4 324 807 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP4324807NWA1/document.html), Kuraray Noritake Dental, 2024. Para. 192. Its powder is dried with supercritical CO2, not spray dried.
15. [29 CFR 1910.1000, table Z-1](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), US OSHA, 2023 edition. US government work.
16. [Ullmann's Dental Materials](https://doi.org/10.1002/14356007.a08_251.pub2) and [Kirk-Othmer](https://doi.org/10.1002/0471238961), licensed discovery pointers only. Not consulted for this brief, and no value taken from them.
