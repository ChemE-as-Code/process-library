# Lead zirconate titanate (PZT) ready-to-press powder

**Unreviewed discovery brief for [#983](https://github.com/ChemE-as-Code/process-library/issues/983) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

**ASSUMED** marks our own choices, *calculated* marks values derived here, and **OPEN** marks what no source gave. Numbers in brackets point to the [source register](#source-register).

## Answer

- **Product:** calcined, spray-dried PZT powder with binder, sold to makers of piezoelectric parts. "Ferroelectrics" is a class of materials, not a product.
- **Reference route:** mill lead oxide, zirconia, titania and a little niobium oxide in water, calcine, mill again with binder, spray-dry.
- **Main result:** 1 tonne of powder needs about **683 kg of lead oxide** and **318 kg of other oxides** (*calculated*). The loss rates behind these figures are **ASSUMED**.
- **Deployment:** the route is in industrial use. One US maker raised its powder capacity to 20,000 lb a month, about 109 t/a (1). Measured plant output is **OPEN**.
- **Main gaps:** plant yield, measured lead loss and kiln energy. The one permit report found with a full feed list does not fit PZT chemistry, so it is not used for the balance.
- **Recommendation:** keep at **P3**. The balance is simple, but zirconia has no library source and the EU exemption for lead in PZT ends on 31 December 2027 (2).

**Why PZT powder.** The [barium titanate brief](1556-barium-titanate-mlcc.md) already covers the other large ferroelectric ceramic. Stopping at powder avoids machining, electrode and reject rates that differ for every part. Powder is also a real plant boundary: in 2010 a lead oxide producer and a piezoceramics maker announced a plant for PZT powder alone (3). Whether it runs today is **OPEN**. PZT powder is also offered for sale in hard and soft grades (4).

## Product and boundary

| Item | Choice |
| --- | --- |
| Composition | Pb0.99(Zr0.54Ti0.46)0.98Nb0.02O3, a niobium-doped PZT described in an open-access paper (5, section 2.1). Its use as the commercial grade is **ASSUMED** |
| Oxide make-up | 68.02% PbO, 20.07% ZrO2, 11.08% TiO2, 0.82% Nb2O5 by weight (*calculated*) |
| Extra lead | 0.5 kg PbO per 100 kg of formula oxide, left in the powder to cover loss in the customer's kiln. **ASSUMED**, from a laboratory practice of adding 0.5–1 wt% excess lead to the batch (6, p. 14) |
| Binder | 2.0% of the product, **ASSUMED**. A laboratory optimum for a related powder is also 2.0% (7, p. 3). Polyvinyl alcohol with polyethylene glycol is typical (8) |
| Form | Hollow spheres of 50–150 µm (8) |
| Functional unit | 1,000 kg of packed powder, dry basis: 980 kg oxides and 20 kg binder |
| Proposed capacity | 100 t/a, **ASSUMED**, close to the powder capacity in (1). **ASSUMED** 7,200 h/a, the planned calciner time of 300 days at 24 h (11, p. 16). That gives 13.9 kg/h (*calculated*) |
| In | Lead oxide (PbO), zirconia, titania, niobium oxide, binder, purified water, electricity |
| Out | Packed powder, lead-bearing dust and rejects, cleaned off-gas, wash water, used filters and packaging |
| Inside | Weighing, wet milling, drying, calcining, second milling with binder, spray drying, sieving, packing, dust capture, water reuse |
| Outside | Lead smelting, manufacture of the oxides, pressing, binder burnout, sintering, electrodes, poling, lead recovery from waste |
| Site | **OPEN** |

```text
 PbO, ZrO2,                       lead fume --> [filter] --> air
 TiO2, Nb2O5                          ^            |
     |                                |            v
     v                                |        lead dust
 [wet mill] --> [dryer] --> [calciner, about 850-1000 C]
     ^             |                  |
     |             |                  v
   water <-- condensate      [wet mill] <-- binder, water
                 ^                    |
                 |                    v
                 +------------- [spray dryer] --> [sieve, pack] --> PZT POWDER
                                                       |
                                                       v
                                                    rejects
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Mixed oxides, solid-state reaction** | Piezo-Kinetics, US: powder capacity raised from 2,000 to 20,000 lb a month, 2013 (1). Sparkler, India: 40–50 t/a of PZT formulations (9). Sinoceramics: 500 t/a at its PZT ceramics plant (10). All are company statements of capacity, not output | **Reference** |
| Same route, planned plant | Lianyungang, China: permit report for 380 t/a of PZT parts (11, p. 33). A plan, not output | Operating conditions only |
| Co-precipitation as oxalate | Sandia National Laboratories, US: 10 kg batches, scaled up from 1.6 kg (12, p. 7). A comparison built on 1988 and 1990 sources calls co-precipitation of oxide powders commercial, but gives no PZT tonnage (13, p. 31) | Variant. It needs lead acetate, metal butoxides, oxalic acid and propanol (14) |
| Hydrothermal | "Demonstration" stage in the same comparison (13, p. 31). Later work found is at laboratory scale (15). Tonnage **OPEN** | Variant without plant scale |
| Sol-gel | "R&D" stage in the same comparison (13, p. 31). Tonnage **OPEN** | Ruled out for bulk powder |

Mixed oxides win on evidence, simple feeds and the absence of solvents. The weakness is uneven composition: Sandia reports that oxide batches need testing and correction (14).

**World output is OPEN.** No source with a stated method was found, so no market figure is given.

## Reported operation

1. **Mill.** The permit report uses 0.6 kg of water per kg of solids and 3 h per batch, with zirconia balls (11, p. 18).
2. **Dry.** A closed spray dryer heats its gas to about 300 °C, condenses the water and catches fines in a cyclone and bag filter (11, p. 19).
3. **Calcine.** Published conditions differ, see the table below. The reference uses **850 °C** (**ASSUMED**). The cycle, load and kiln type are **OPEN**.
4. **Mill again, add binder and spray-dry** (3). The result is a free-flowing powder that fills a press die evenly.

| Calcining, source | Temperature and time | Type of evidence |
| --- | --- | --- |
| APC International (3) | About 1,000 °C in air, time not given | Plant description |
| Textbook value cited in a thesis (13, p. 33) | 650 °C for 1–2 h, then about 850 °C for 2 h | Described as industrial practice |
| Lianyungang (11, p. 20) | 690–780 °C, 24 h in an electric tunnel kiln with closed crucibles | Plan |
| Life cycle study (16, p. 8) | About 800–900 °C for about 4 h | Laboratory |

**Downstream, outside the boundary:** parts are burned out at up to 550 °C and sintered at up to 1,200 °C in the permit report (11, pp. 21–22). They are poled in oil at about 100 °C and 2 kV/mm for 10 min (11, p. 23). In laboratory work, sintering in closed crucibles with PZT powder around the parts kept weight loss below 0.5% (6, pp. 14–15).

## Balance per tonne of powder

### Reaction

0.99 PbO + 0.5292 ZrO2 + 0.4508 TiO2 + 0.01 Nb2O5 → Pb0.99(Zr0.54Ti0.46)0.98Nb0.02O3

Oxygen balances: 0.99 + 1.96 + 0.05 = 3.00. **No gas forms.** With red lead (Pb3O4) as the feed, oxygen would leave as gas.

Atomic weights are the abridged standard values (23): Pb 207.2, Zr 91.222, Ti 47.867, Nb 92.906, O 15.999. Formula mass: 324.836 (*calculated*).

### Loss assumptions

| Loss | Value | Basis |
| --- | --- | --- |
| Raw mix lost as dust and residue before the calciner | 0.5% of oxides weighed in | **ASSUMED** |
| Lead oxide evaporated in the calciner | 0.2% of PbO entering it | **ASSUMED**. In laboratory tests in closed crucibles, lead per formula unit fell from 0.9804 at 800 °C to 0.9788 at 950 °C, or 0.16% (6, p. 16) |
| Calcined powder lost as rejects and dust | 1.5% of calcined powder | **ASSUMED** |

Only material that leaves the plant is counted. Fines returned to the mill are not.

### Arithmetic

1. Formula oxide in product: 980 / 1.005 = 975.12 kg. Extra PbO: 4.88 kg.
2. Calcined powder made: 980 / 0.985 = 994.92 kg. Rejects: 14.92 kg.
3. PbO in calcined powder: (975.12 × 0.68024 + 4.88) / 0.985 = 678.37 kg.
4. PbO entering the calciner: 678.37 / 0.998 = 679.73 kg. Fume: 1.36 kg.
5. PbO weighed in: 679.73 / 0.995 = 683.15 kg. The other oxides are divided by 0.985 and 0.995 only.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Lead oxide, PbO | 683.15 | Oxides in packed powder | 980.00 |
| Zirconia, ZrO2 | 199.73 | Rejects and calcined dust | 14.92 |
| Titania, TiO2 | 110.27 | Raw-mix dust and residue | 5.01 |
| Niobium oxide, Nb2O5 | 8.14 | Lead oxide fume, before the filter | 1.36 |
| Binder | 20.00 | Binder in packed powder | 20.00 |
| **Total** | **1,021.29** | **Total** | **1,021.29** |

### Element check, oxides only

| Element | In, kg | Product | Rejects | Raw dust | Fume | Out, kg |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Lead | 634.18 | 620.30 | 9.45 | 3.17 | 1.26 | 634.18 |
| Zirconium | 147.86 | 144.92 | 2.21 | 0.74 | 0 | 147.86 |
| Titanium | 66.09 | 64.78 | 0.99 | 0.33 | 0 | 66.09 |
| Niobium | 5.69 | 5.58 | 0.09 | 0.03 | 0 | 5.69 |
| Oxygen | 147.47 | 144.43 | 2.20 | 0.74 | 0.10 | 147.47 |
| **Total** | **1,001.29** | **980.00** | **14.92** | **5.01** | **1.36** | **1,001.29** |

**Closure residual: 0.00 kg before rounding.** Rounded entries can differ by 0.01 kg. The closure follows from the assumptions and does not test plant data.

- **Lead lost:** 13.9 kg per tonne, 2.2% of the lead fed. Almost all is solid waste that could go to lead recovery.
- **If 1% of the lead oxide evaporated** instead of 0.2%, the lead oxide feed would rise by 5.5 kg.
- **Cross-check:** a published laboratory inventory uses 0.69 kg PbO per kg of PZT (16, p. 26). The figure here is 0.68 kg per kg of powder, binder included.
- **Feeds are taken as pure.** Real zirconia carries some hafnium, and real assays are **OPEN**. So are losses of milling balls into the powder.

### Why the permit report is not used for the balance

The report lists feeds for 380 t/a of parts (11, p. 14). Three points do not hold up (*calculated*):

- **Too little lead.** 207.9 t Pb3O4, 100.3 t ZrO2 and 70.0 t TiO2 at the stated purities (p. 15) give 0.53 lead atoms per zirconium plus titanium atom. PZT needs about 1.
- **Too much oxygen released.** The lead balance (p. 33) books 9.712 t of oxygen from the red lead. Turning 207.9 t of Pb3O4 into PbO releases 4.85 t, half as much.
- **Loss is an input, not a result.** Lead to air, 0.0036 t/a, is the emission limit multiplied by the fan flow and hours (pp. 32–33).

## Energy

| Item | Per tonne of powder | Status |
| --- | ---: | --- |
| Heat the oxides from 25 to 850 °C | 80 kWh | *calculated* lower limit, with 350 J/(kg K) for finished PZT ceramic (17) used for the raw mix (**ASSUMED**) |
| Evaporate milling water, two passes at 0.6 kg/kg | 814 kWh | *calculated* lower limit for 1,200 kg of water at 2.44 MJ/kg (**ASSUMED** property value). The same ratio for the second pass is from the plan (11, p. 21) |
| Kiln shell, crucible and exhaust losses | **OPEN** | Not in the lower limit above |
| Milling, fans, dryer losses | **OPEN** | |
| **Plant demand** | **OPEN** | |

**Drying needs about ten times the heat of the calciner charge.** A thicker slurry, or a filter ahead of the dryer, matters more than the kiln set point in this lower check. Reaction heat is left out.

Two published totals are context only:

- The Lianyungang plan has 1.2 GWh/a for 380 t (11, pp. 13 and 33), or 3,160 kWh/t (*calculated*). It covers sintering, grinding and silver printing too, and is a plan.
- A laboratory inventory has 79.2 kWh of electricity per kg (16, p. 26), 25 times the planned plant figure. **Do not scale it to a plant.**

## Lead: exposure, off-gas and waste

**Worker exposure.** The EU limit for lead in workplace air is 0.03 mg/m³ over 8 hours. The blood limit is 30 µg/100 ml until 31 December 2028 and 15 µg/100 ml after that (18). The US air limit is 0.05 mg/m³ (19). PZT itself is a REACH substance of very high concern because it is toxic for reproduction (20).

**Dust and fume.** Weighing, dry transfer, sieving and packing need enclosure and extraction. The calciner needs closed crucibles and its own extraction. The filter design is **OPEN**.

**Stack limit.** The permit report applies the Chinese ceramics standard: 0.1 mg/m³ for lead and its compounds in kiln exhaust (11, p. 29; 24, table 5, p. 7). The standard's test method measures lead, so the limit is read here as **mg of lead (Pb), not lead oxide**. All figures below are elemental lead. The fume of 1.36 kg PbO is 1.262 kg Pb per tonne of powder.

**Illustrative capture, not a design value.** The plan's 0.0036 t/a is the limit times 5,000 m³/h and 7,200 h/a (11, pp. 32–33). Read as lead, that is 9.5 g Pb per tonne of parts. The report's lead balance books the same number as PbO, which mixes the two. Setting 9.5 g against the 1,262 g here gives a capture of 99.2% (*calculated*). It compares two plants, a permit ceiling and an **ASSUMED** fume rate, so it shows scale only.

**Required efficiency depends on the exhaust volume.** The limit is a concentration, so the efficiency needed to meet it is:

required efficiency = 1 − (0.1 mg/m³ × exhaust in m³ per tonne) / 1,262,000 mg Pb per tonne

| Exhaust case | m³ per tonne | Lead allowed, g/t | Required efficiency |
| --- | ---: | ---: | ---: |
| Planned flow and output: 5,000 m³/h, 7,200 h/a, 380 t/a | 94,737 | 9.5 | 99.2% |
| Same flow and hours at 100 t/a | 360,000 | 36.0 | 97.1% |
| This plant | **OPEN** | **OPEN** | **OPEN** |

The first row matches the illustration because the planned emission was itself set from the limit. Both flows are **ASSUMED** to be dry gas at standard conditions and at the reference oxygen content of 18% (11, p. 29). More air lowers the required percentage only by dilution. It does not cut the lead released, and correction to the reference oxygen content removes the benefit of added air. The report assumes 90% capture (11, p. 32), but its inlet load is not measured. Other lead dust drawn into the same filter would raise the requirement. Measured plant emissions are **OPEN**.

**Waste.** The balance gives about 21 kg of lead-bearing solids per tonne. Used filters, crucibles, wipes, clothing and packaging come on top and are **OPEN**. The permit report sends its grinding sludge to a licensed hazardous-waste contractor (11, p. 46). Water from milling and washing carries lead and needs a closed loop or treatment.

## RoHS status

Read on 29 December 2026.

- Directive 2011/65/EU limits lead to 0.1% by weight in each homogeneous material of electrical equipment (21, Annex II). Sintered PZT is over 60% lead, so parts need an exemption. The limit applies to equipment, not to sale of the powder.
- Delegated Directive (EU) 2025/2363 of 8 September 2025, published on 21 November 2025, adds **entry 7(c)-VI for lead in PZT ceramics. It expires on 31 December 2027** (2).
- The older, wider entry 7(c)-I also names piezoelectric devices. It expires on 30 June 2027 (2).
- A renewal must be requested at least 18 months before expiry (21, Article 5(5)). For 7(c)-VI that date was 30 June 2026. Whether a request was made is **OPEN**. This decides the EU outlook.

## Lead-free alternative

**Potassium sodium niobate (KNN)** is the closest substitute. PI Ceramic offers development grades and reports good first results for ultrasonic transducers, nebulisers and sensors. Its 2026 brochure says they are **not yet approved for full-scale production** (22, pp. 2 and 4). No tonnage was found.

Its environmental case is disputed. One study found niobium oxide makes KNN worse than PZT (16). PI Ceramic cites newer work that puts KNN at less than half the impact of PZT (22, p. 5). That newer study was not read. A PZT entry should therefore be built so that a KNN case can use the same steps.

## Library links

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/` on 29 December 2026. **No entry makes PZT.**

| Feed or neighbour | Library status |
| --- | --- |
| Lead oxide | Screening activity `lead-oxide-lead-metal-oxidation` in `lci/open/`. Purity for electronic ceramics is not covered. The [secondary lead brief](../processes/1608-secondary-lead.md) is the possible metal source |
| Zirconia | **Missing.** Only zircon sand and zirconium metal have open data. Belongs to #1270. [Dental zirconia](945-dental-materials.md) has the same gap |
| Titania | `titanium-dioxide-1` makes raw pigment-route rutile. Purity and particle size for PZT are unchecked |
| Niobium oxide | **Missing.** Open data exist for niobium metal and ferroniobium only |
| Binder | `polyvinyl-alcohol-1` covers the polymer, not the ready-made binder |
| [Barium titanate, #1556](1556-barium-titanate-mlcc.md) | Same steps: mill, calcine, mill, dry. Its carbonate feed releases carbon dioxide; this route does not |
| [Technical ceramics, #782](782-technical-ceramics.md) | Forming and sintering of parts belong there |

## Open points and priority

- **OPEN:** plant yield, rejects and how much is recycled.
- **OPEN:** measured lead loss from a production calciner, exhaust volume and filter performance.
- **OPEN:** kiln type, load and energy; dryer energy and slurry solids.
- **OPEN:** feed purity, binder recipe and lead excess of a commercial grade.
- **OPEN:** actual output of any powder plant, and whether the plant announced in 2010 operates.
- **OPEN:** whether renewal of RoHS entry 7(c)-VI has been requested.

**Recommendation: keep P3.** Start a process folder only after a plant record gives yield, lead loss and kiln energy, and after a zirconia source exists. The next step is to find an acceptance or monitoring report for an operating PZT plant. The permit report names one in Shenyang, 50 t/a, whose stack lead was below detection (11, p. 33). That report was not found.

## Source register

Facts are restated in our own words. Unless noted, no open licence was established for a source, and nothing is reproduced from it. Chinese and German sources were read in the original.

1. [Piezo-Kinetics announces major powder manufacturing expansion](https://www.pharmaceuticalonline.com/doc/piezo-kinetics-announces-powder-manufacturing-expansion-0001), Pharmaceutical Online, 1 May 2013. Powder capacity. Company statement.
2. [Commission Delegated Directive (EU) 2025/2363](http://data.europa.eu/eli/dir_del/2025/2363/oj), Official Journal, 21 November 2025. Annex, points 1 and 2. EU legal text, reuse with acknowledgement.
3. [PZT Powder Manufacturing](https://www.ceramicindustry.com/articles/pzt-powder-manufacturing/), Julius, Meiman and Staut, Ceramic Industry, 1 May 2010. Process steps, calcining temperature, planned powder plant. Written by the companies.
4. [PZT Powder](https://heegermaterials.com/piezoelectric-ceramics/3148-pzt-powder.html), Heeger Materials, read 29 December 2026. Evidence of sale only.
5. [Microstructure and piezoelectric properties of PZT nanocomposites with in-situ ZrO2 nanoparticles](https://pmc.ncbi.nlm.nih.gov/articles/PMC8877781/), Materials 15(4), 1389, 2022. Section 2.1, composition with x = 0. Laboratory. CC BY 4.0.
6. [SAND2003-4645](https://www.osti.gov/servlets/purl/918277), Moore and others, Sandia National Laboratories, 2003. Pp. 14–16: lead excess, burial powder, lead after calcining. Laboratory, zirconium-rich PZT from oxalate. US government-funded report.
7. [SAND2022-10095](https://www.osti.gov/servlets/purl/1877852), Neuman and others, Sandia National Laboratories, 2022. P. 3, binder content. Laboratory. US government-funded report.
8. [Pressing PZT Powders](https://www.americanpiezo.com/blog/ceramic-manufacturing-series-pressing-pzt-powders/), APC International, read 29 December 2026. Granule size and binder type.
9. [Sparkler Piezoceramics](https://www.sparklerceramics.com/), read 29 December 2026. Capacity. Company statement.
10. [Piezoceramics](https://www.sinocera.com/products/piezoceramics/), Sinoceramics, read 29 December 2026. Capacity. Company statement.
11. [Environmental report for a piezoelectric ceramic chip project](http://hbj.lyg.gov.cn/lygshbj/upload/f5d12e16-72f8-4ad3-9e21-5ca25c57fa60.pdf), Bangci Electronic Technology (Lianyungang). Undated in the pages read; uses 2021 as its base year. Printed page numbers. A plan, not output.
12. [SAND2002-2065](https://www.osti.gov/servlets/purl/801386), Sipola and others, Sandia National Laboratories, 2002. P. 7, batch size. US government-funded report.
13. [Thesis chapter 3, synthesis and processing of PZT](https://www.birmingham.ac.uk/documents/college-eps/irc/hydrothermal-phd-thesis/chapter3.pdf), University of Birmingham. Table 3.1, p. 31, and p. 33. Its scale ratings come from 1988 and 1990 sources.
14. [SAND2019-4782C](https://www.osti.gov/servlets/purl/1639898), Hutchinson and others, Sandia National Laboratories, 2019. One-page poster: oxalate route and its comparison with mixed oxides. US government-funded work.
15. [Hydrothermal synthesis of PZT nanoparticles](https://depts.washington.edu/solgel/documents/pub_docs/journal_docs/2014/hydroPZT.pdf), Huang and others, University of Washington, 2014. Laboratory scale only.
16. [Hybrid life cycle assessment of PZT and KNN, accepted manuscript](https://kar.kent.ac.uk/58298/3/Manuscript%20PZT%20vs%20KNN.pdf), Ibn-Mohammed and others, 2016, [doi:10.1039/C6EE02429G](https://doi.org/10.1039/C6EE02429G). Pp. 8 and 26. Laboratory inventory; it uses a licensed background database, so no impact result is taken from it.
17. [Piezo ceramics material data](https://www.pi-usa.us/fileadmin/user_upload/pi_us/files/technotes_whitepapers/Piezo_Ceramics_Material_Data.pdf), PI Ceramic. Specific heat of its PZT grades.
18. [Directive (EU) 2024/869](http://data.europa.eu/eli/dir/2024/869/oj). Annex, limits for lead. EU legal text, reuse with acknowledgement.
19. [29 CFR 1910.1025](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1025), US OSHA, read 29 December 2026. US government work.
20. [Data sheet on lead titanium zirconium oxide](https://www.reach.baden-wuerttemberg.de/documents/11233/367355/Bleititanzirkonoxid_12626812.pdf/a6b8bb02-7330-4f5b-83d9-4a3d0e719712), LUBW, Baden-Württemberg, 24 May 2018. P. 2, REACH Article 57(c).
21. [Directive 2011/65/EU](http://data.europa.eu/eli/dir/2011/65/oj). Article 5(5) and Annex II. EU legal text, reuse with acknowledgement.
22. [Lead-free piezoceramic materials](https://www.pi-usa.us/fileadmin/user_upload/pi_ceramic/files/brochure_BRO/PI-Ceramic-BRO-Lead-Free-Piezoceramic-Materials.pdf), PI Ceramic, 2026. PDF pp. 2, 4 and 5. Company brochure.
23. [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), IUPAC Commission on Isotopic Abundances and Atomic Weights, read 29 December 2026. Entries O, Ti, Zr, Nb and Pb.
24. [GB 25464-2010](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/shjbh/swrwpfbz/201010/W020130128405783043250.pdf), Chinese emission standard for the ceramics industry, Ministry of Environmental Protection, 2010. Table 5, p. 7, for the lead limit, and the list of test methods (HJ 538-2009, lead in stack gas). Its 2014 amendment was not read; the 18% oxygen reference is taken from (11).
25. Ullmann's [Ferroelectrics](https://doi.org/10.1002/14356007.a10_309.pub2) and [Ceramics, Electronic](https://doi.org/10.1002/14356007.a06_079.pub2), and [Kirk-Othmer](https://doi.org/10.1002/0471238961): licensed discovery pointers only. Not consulted for this brief, and no value taken from them. The encyclopedia scan linked in the issue was not used.
