# Bioactive glasses: melt-derived 45S5 powder

[Issue #1386](https://github.com/ChemE-as-Code/process-library/issues/1386) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**.
**Unreviewed** discovery brief, sources read on 2026-12-31. No process ID is reserved.
Calculation maturity is **not assessed**.

**ASSUMED** marks a choice made here, *calculated* a value derived here, and **OPEN** missing data.
Numbers in brackets refer to the [source register](#source-register).

## Decision

- **Product:** 45S5 glass, sold as a dry white powder with a median particle size of 4 µm.
- **Route:** melt sand, soda ash, calcium carbonate and phosphorus pentoxide, cool the glass quickly, then mill it.
- **Industrial evidence:** SCHOTT sells this composition as Vitryxx and states that it uses dedicated melting
  tanks and grinding facilities [1]. Its tonnage, furnace type and yields are **OPEN**.
- **Balance:** 1,438 kg of raw materials per tonne of powder, of which 386 kg leaves as carbonate CO₂
  (*calculated*). This rests on an **ASSUMED** 95% finishing yield.
- **Main gap:** energy. Only wide ranges for other glasses and other milled materials were found.

## Route comparison

| Route | Evidence | Decision |
| --- | --- | --- |
| **Melting and milling** | Commercial powder from dedicated melting tanks [1], melted above 1,200 °C and ground wet or dry [2]. Laboratory recipes give the feeds and conditions [4, 5] | **Selected** |
| Sol-gel from alkoxides | Works at lower temperature, but a research paper describes costly, hazardous precursors, slow gelation and drying, and yields of often a few grams [6, p. 2] | Not selected. Industrial output **OPEN** |
| Sol-gel from water glass, with spray drying | University work at 0.5 kg/day. Overall yield 37.8 ± 5% of the theoretical glass, after washing out sodium nitrate and removing particles above 20 µm [6, pp. 1 and 6] | Not selected. Experimental |

The routes do not give the same product. The water-glass route yields a glass with about 69 wt% silica and
1.4 wt% Na₂O [6, p. 1], against 45 and 24.5 wt% for 45S5. Its yield must not be used for the melt route.
No energy or life-cycle comparison of the two routes was found.

## Product and functional unit

| Item | Choice |
| --- | --- |
| Functional unit | **1,000 kg of accepted, dry, packed 45S5 powder** at the plant gate |
| Size | Median 4.0 ± 1.0 µm, 95% of the powder at or below 20 µm: the standard grade SM4.0 [2, 3] |
| Heavy metals | Sum of nine listed metals below 50 ppm [2, 3] |
| Microbiology | At most 100 cfu/g total count, and the same for yeasts and moulds [3, p. 2] |
| Use | Cosmetic ingredient. Medical grades need their own specification and quality system |

The composition target is the centre of SCHOTT's range [2]. Mole fractions are *calculated*.

| Oxide | Target, wt% | Sold range, wt% | Molar mass, g/mol | kmol per 100 kg | mol% |
| --- | ---: | ---: | ---: | ---: | ---: |
| SiO₂ | 45.0 | ± 5 | 60.084 | 0.7490 | 46.1 |
| CaO | 24.5 | ± 3 | 56.077 | 0.4369 | 26.9 |
| Na₂O | 24.5 | ± 3 | 61.979 | 0.3953 | 24.3 |
| P₂O₅ | 6.0 | ± 2 | 141.943 | 0.0423 | 2.6 |
| **Sum** | **100.0** | | | **1.6234** | **99.9** (rounded) |

Bone-graft granules are another commercial form of this glass: an FDA record lists particles of 90–710 µm [7].
They need less milling but more classification, so they are a variant, not the reference.

## Boundary

| Stage | Inside | Outside |
| --- | --- | --- |
| Supply | Receiving, storing and weighing the four feeds | Making and purifying them |
| Melting | Mixing, charging, decomposition of carbonates, melting, refining, off-gas cleaning | Making fuel, electricity and furnace linings |
| Cooling | Quenching, and drying if water is used | |
| Finishing | Crushing, milling, classifying, inspection, packing | Sterilisation, granulation, sintering, blending into creams or toothpaste, coatings, implants and all other device manufacture |
| Waste | Dust capture, internal return of clean glass, collection of rejects | Off-site treatment |

```text
 sand, soda ash,                         fuel or electricity
 CaCO3, P2O5                                     |
      |                                          v
      +--> [weigh and mix] --> [melt and refine] --> off-gas: CO2, dust, Na and P vapour
                                    |
                                    v
                             [quench, dry] --> water vapour, quench-water purge
                                    |
                                    v
                     [crush, mill, classify] --> fines, oversize, worn mill material
                                    |
                                    v
                       [inspect and pack] --> rejects
                                    |
                                    v
                             45S5 POWDER
```

There is no saleable co-product.

## Stage evidence

| Stage | Reported | Status and gap |
| --- | --- | --- |
| Feeds | SiO₂, Na₂CO₃, CaCO₃ and P₂O₅ powders [4, p. 3] | Laboratory. SCHOTT names sand and soda only [8, p. 1]. Its calcium and phosphorus sources are **OPEN** |
| Decompose and melt | 950 °C for 5 h, then 1,400 °C for 4 h in platinum [4, p. 3]. Another recipe: 1,350 °C for 2 h in covered platinum [5, col. 7, Example I] | Laboratory batches |
| Industrial melt | Above 1,200 °C [2, 3]; an older sheet says above 1,400 °C [8, p. 1] | Industrial, but only lower limits. Temperature, time and tank lining are **OPEN** |
| Quench | Into water [4, p. 3; 5, col. 7] | Laboratory. The industrial method is **OPEN** |
| Mill | Ethanol, to about 1 µm [4, p. 3]; or ball or impact mill for 2 h, then size separation [5, col. 7] | Laboratory |
| Industrial mill | Dry or wet, depending on the grade. Wear and foreign particles must be avoided [2] | Industrial. The method for SM4.0 is **OPEN** |

**Use dry milling in the first model (ASSUMED).** The 4 µm powder has a stated solubility of 10% [3, p. 2; test
method not given], so long contact with water could change its composition. A water quench acts on coarse
glass for a short time, but its loss is also **OPEN**.

## Mass balance

Basis: 1,000 kg of accepted powder. The feeds are taken as pure and dry.

**ASSUMED:** 95% of the glass melted becomes accepted powder, the other 5% is discarded, and nothing but CO₂ is
lost from the melt. Glass melted is therefore 1,000 / 0.95 = 1,052.6 kg.

Carbonate feeds are converted through the oxide they leave behind:

- Na₂CO₃ → Na₂O + CO₂: 105.988 / 61.979 = 1.7101 kg soda ash per kg Na₂O.
- CaCO₃ → CaO + CO₂: 100.086 / 56.077 = 1.7848 kg carbonate per kg CaO.

| Feed | Oxide in the glass melted, kg | Feed purchased, kg | CO₂ released, kg |
| --- | ---: | ---: | ---: |
| Silica sand | 473.7 SiO₂ | 473.7 | 0 |
| Soda ash | 257.9 Na₂O | 441.0 | 183.1 |
| Calcium carbonate | 257.9 CaO | 460.3 | 202.4 |
| Phosphorus pentoxide | 63.2 P₂O₅ | 63.2 | 0 |
| **Sum** | **1,052.6** (rounded) | **1,438.1** (rounded) | **385.5** |

Out: 1,000.0 powder + 52.6 discarded glass + 385.5 CO₂ = **1,438.1 kg**. The balance closes by construction,
so this checks the arithmetic, not the yield. Water, combustion air and fuel products are not included.

### What changes the balance

Each row changes one assumption. All changed inputs are **ASSUMED** and all results are *calculated*.

| Case | Feeds, kg | Glass melted, kg | Carbonate CO₂, kg | Other loss, kg |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **1,438** | **1,053** | **386** | **53** glass |
| No finishing loss (lower limit) | 1,366 | 1,000 | 366 | 0 |
| 80% finishing yield | 1,708 | 1,250 | 458 | 250 glass |
| 80% yield, all lost glass remelted | 1,366 | 1,250 | 366 | 0 |
| Batch oxides 2% above the glass melted, to cover carry-over | 1,467 | 1,053 | 393 | 53 glass, 21 to off-gas |
| CaHPO₄ instead of P₂O₅ | 1,407 | 1,053 | 346 | 53 glass, 8 water |

The last case buys 121.1 kg CaHPO₄ and 371.2 kg CaCO₃ (2 CaHPO₄ → 2 CaO + P₂O₅ + H₂O). It avoids handling
P₂O₅, which reacts violently with water. The EU glass reference document lists phosphates among the raw
materials of special glass [9, Table 3.33], but no source shows which one a 45S5 plant buys.

**Recovery.** Special-glass plants usually return most of their own glass waste to the furnace [9, §3.7.4]. For
this product, clean oversize and off-size powder are candidates. Glass carrying mill wear may fail the metal limits.
The usable share is **OPEN**, so the reference takes no credit.

## Energy

No measured value for 45S5 was found. The ranges below only bound a first model.

| Use | Range | Per tonne of powder | Basis |
| --- | ---: | ---: | --- |
| Melting | 5–17 GJ/t melted | 5.3–17.9 GJ | Other special glasses, by product, furnace size and technique [9, §3.7.5] |
| Fine milling and classifying | 100–3,000 kWh/t | 0.4–10.8 GJ electricity | Jet mills in general, not glass [10, col. 1] |
| Quench pumping, drying, dust filters, packing | **OPEN** | **OPEN** | |

Milling could need as much energy as melting. A rate for 4 µm glass is thus as important as the furnace duty.

If gas supplied all the melting energy, it would add about 300–1,010 kg CO₂, at the 56.6 kg/GJ used in the
[glass manufacture brief](1019-glass-manufacture.md). This is *calculated* and separate from the carbonate CO₂.
Small special-glass furnaces may also be electric melters or day tanks [9, §3.7.2.2], so the fuel is **OPEN**.

## Emissions and waste

| Stream | What is known | OPEN |
| --- | --- | --- |
| Furnace off-gas | 386 kg carbonate CO₂ (*calculated*), plus fuel products if gas-fired | Dust, NOₓ, sodium and phosphorus vapour, filter dust return |
| Finishing loss | 53 kg glass (**ASSUMED** yield) | Split between fines, oversize and rejects |
| Quench and cleaning water | Not needed with a dry quench | Volume, pH, dissolved sodium, calcium, silica and phosphate |
| Milling dust | Must be captured to protect workers and product | Capture rate and exposure |
| Used linings and mill parts | Occur in any such plant | Mass and life; platinum loss if platinum is used |

## Deployment

SCHOTT's pages show that melt-derived 45S5 powder is an industrial product [1, 2]. They give no output, and no
permit or plant balance was found. The recipes [4, 5] come from laboratories. The balance here joins
the sold composition to a laboratory feed list, so it does **not** describe SCHOTT's plant.

## Library links

- **Feeds:** `quartz-sand-1`, `soda-ash-1` or `soda-ash-trona-1`, and `phosphorus-pentoxide-1`. Whether their
  products meet the metal limits is **OPEN**. The `limestone` record in `lci/open/metals-minerals.yaml` is a rough stand-in
  for purified calcium carbonate.
- **Related briefs:** [bioceramics](1183-bioceramics.md) covers alumina-zirconia hip heads and left bioactive
  glass out. [Glass manufacture](1019-glass-manufacture.md) covers large container-glass furnaces, so its melting
  energy does not carry over. [Glass ceramics](757-glass-ceramics.md) covers cooktop panels.

## Open points and priority

Keep **P3**. Before opening a process folder, find:

1. Annual output and furnace size of a 45S5 producer.
2. Furnace type, energy use and melting temperature.
3. Milling method, energy and yield for the 4 µm grade.
4. The industrial calcium and phosphorus feeds and their purity limits.
5. Sodium and phosphorus losses from the melt, from feed and glass analyses.
6. The share of finishing loss that can be remelted.

**Next step:** ask a producer, or look for a permit file, to settle points 1 to 3.

## Source register

Facts are restated in our own words. Page numbers without a note are PDF pages.

1. SCHOTT, [Vitryxx product page](https://www.schott.com/en-us/products/bioactive-glass-powder-p1000271). Company statement.
2. SCHOTT, [Vitryxx technical details](https://www.schott.com/en-us/products/bioactive-glass-powder-p1000271/technical-details). Company statement.
3. SCHOTT, [Vitryxx material data](https://media.schott.com/api/public/content/0eae25955ca34fb5a42162006f7e1efb?v=342e2293&download=true). Company statement.
4. Lefebvre et al., [Structural transformations of bioactive glass 45S5 with thermal treatments](https://hal-emse.ccsd.cnrs.fr/emse-00508691/document), *Acta Materialia* 55 (2007) 3305. Author copy. Section II.1. Laboratory.
5. [US 6,244,871 B1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6244871). Column 7, Example I. Laboratory.
6. Marchal et al., [Hybrid sol-gel and spray-drying production of bioactive glass](https://orbi.uliege.be/bitstream/2268/348817/1/Towards%20Bone%20Regeneration.pdf), University of Liège. Author manuscript. Laboratory.
7. [FDA 510(k) K040278](https://fda.innolitics.com/device/K040278), NovaBone Products, 2004. Third-party copy of the record; only its search summary was read.
8. SCHOTT, [Vitryxx for skin care](https://media.schott.com/api/public/content/ff35a894d8d740b18f04195513ddeaa7?v=53a654c9&download=true). Company statement.
9. European Commission, [Best Available Techniques reference document for the manufacture of glass](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf), March 2012 adopted text, section 3.7, printed pp. 138–142. Copy at the Ukrainian environment ministry, because the Commission's own site was down for maintenance.
10. [US 6,230,995 B1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6230995), column 1. General statement on jet mills.

**Not reached:** Google Patents, the RSC site and two PubMed Central papers refused automated reading. They were not
retried. The issue's encyclopedia chapter, [Kirk-Othmer, *Bioactive Glasses*](https://doi.org/10.1002/0471238961), is a licensed
lead. It was not read, and no value here comes from it.
