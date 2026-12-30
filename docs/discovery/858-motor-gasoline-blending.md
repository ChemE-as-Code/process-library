# Motor gasoline: summer E10 by blending

[Issue #858](https://github.com/ChemE-as-Code/process-library/issues/858) ·
[refinery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Maturity is not assessed and no process ID is reserved.
The reference product is unleaded RON 95 petrol with up to 10 vol% ethanol (E10),
EU market, summer period. A refinery blends a hydrocarbon base in line into a product
tank, and a terminal adds the ethanol. Diesel is left to
[#1397](https://github.com/ChemE-as-Code/process-library/issues/1397), aviation fuel to
[brief 859](859-aviation-fuels.md).

Letters in brackets refer to the source register at the end. OPEN means no usable
source was found.

## Grade and limits

The limits are those of EU Directive 98/70/EC, Annex I, consolidated text of 20 November 2023 [A].
They are the legal environmental limits. EN 228 adds further requirements; it is a paid
standard, was not consulted and must be checked before a product is called EN 228 petrol.

| Property | Limit [A] |
| --- | --- |
| Research octane number (RON) | at least 95 |
| Motor octane number (MON) | at least 85 |
| Vapour pressure, summer | at most 60.0 kPa |
| Sulfur | at most 10.0 mg/kg |
| Benzene | at most 1.0 vol% |
| Aromatics | at most 35.0 vol% |
| Olefins | at most 18.0 vol% |
| Oxygen | at most 3.7 wt% |
| Ethanol | at most 10.0 vol% |
| Evaporated at 100 °C / 150 °C | at least 46.0 / 75.0 vol% |

The summer period runs at least from 1 May to 30 September, or from 1 June to 31 August in
member states with low summer temperatures (Annex I, note 4). A member state may obtain
a derogation that adds a vapour pressure waiver for ethanol petrol, 7.8 kPa at 9 to 10 vol%
(Article 3(4) and (5), Annex III). This brief does **not** use the waiver: the finished blend has to
meet 60 kPa. Winter petrol is a variant with a different vapour pressure limit, not covered here.

## In-line or batch tank blending

| | In-line blending | Batch tank blending |
| --- | --- | --- |
| Principle | Components are metered together into one header, to a tank, ship or pipeline | Components enter the tank one after another, then are mixed, sampled and corrected |
| Quality control | Online analysers adjust the recipe during the run | Laboratory result, then correction blends |
| Off-spec risk | No later correction if the blend goes straight to a pipeline or ship [D] | Correctable in the tank, at the cost of time and quality giveaway [C] |
| Scale evidence | 4,000 t of petrol in the blending problem of a Romanian refinery with an industrial in-line system, blending into a product tank [B]. A Valero and Honeywell paper discusses blends down to 20,000 bbl at 2,500 bbl/h [C] | OPEN per batch. A 90,000 bbl first fill in [C] is an illustration, not a plant record. An Amsterdam terminal with 1.1 million m³ of tanks calls itself a petrol blending hub [E], without stating batch sizes or how it blends |
| Largest demonstrated rate | OPEN | OPEN |

Calculated: 4,000 t at the 0.7673 g/cm³ reported in [B] is 5,210 m³. 2,500 bbl/h is 397 m³/h and
20,000 bbl is 3,180 m³ (0.158987 m³/bbl). [B] and [C] describe practice; neither is an audited
capacity record of a named unit.

**Choice:** in-line blending into a product tank. It has the better scale evidence, and the tank keeps
the option to correct a batch before release. Sequential tank blending is the variant.

## Boundary and functional unit

- **Functional unit:** 1 t of summer E10 petrol that meets the limits above, loaded at the terminal.
- **Start:** finished components in their tanks. Their production is upstream and enters through the
  producing entry.
- **Inside:** component pumps, metering and header, online analysers, product tank, laboratory
  release, ethanol tank, ethanol addition, additive dosing, loading and vapour recovery.
- **Outside:** the conversion units, transport from refinery to terminal, distribution to service
  stations and combustion.
- **Ethanol:** added at the terminal while road tankers are loaded. US practice is sourced: ethanol and
  blendstock are delivered to terminals separately and blended into the truck [F], and [C] (p. 11) gives
  pipeline corrosion as the reason. The same arrangement for the EU site is **ASSUMED**. The
  refinery therefore releases an ethanol-free base, and the finished grade exists only after
  loading. How the base is certified for the later ethanol addition is OPEN.
- **Vapour emissions:** Directive 94/63/EC sets a target reference value for losses from loading and
  storage at a terminal, 0.01 wt% of throughput (Article 3), which is a design guide and not a limit.
  Exhaust from the vapour recovery unit may not exceed 35 g/Nm³ as an hourly mean (Annex II) [G].
  Refinery tank losses, vapour composition and recovery unit power are OPEN.
- **Off-spec batches:** hold in the product tank, correct with a high-octane or low-volatility
  component, retest. If that fails, return the batch slowly to later blends as a component
  (**ASSUMED**). Rework is an internal loop and no product is counted until release. Its frequency is OPEN.
- **Additives:** a small dose, left out of the balance. Type and dose are OPEN.

## Component data used

| Component | Density, kg/L | RON / MON | Vapour pressure, kPa | Aromatics / olefins / benzene, vol% |
| --- | ---: | ---: | ---: | --- |
| Reformate | 0.8193 | 100.0 / 88.2 | 22.1 | 71.4 / 0 / 0.84 |
| Desulfurised FCC gasoline | 0.7595 | 91.0 / 80.7 | 90.3 | 26.3 / 33.4 / 1.06 |
| Alkylate | 0.71 | 94.5 / 92.3 | 14.5 | below 0.1 / below 0.1 / 0 |
| Isomerate | 0.6678 | 83.0 / 81.1 | 93.1 | 0 / 0 / 0 (ASSUMED) |
| Ethanol | 0.789 | 109 / 90 | see blending rule | 0 / 0 / 0 |

- **Reformate, FCC gasoline, isomerate:** octane numbers, vapour pressure and API gravity from [H],
  slide 7, rows 25, 21 and 7. Converted with density = 141.5 / (131.5 + °API), taking water as
  1 kg/L, and 6.895 kPa per psi.
- **Reformate composition:** 75.8 wt% aromatics and 0.9 wt% benzene from
  `catalytic-reforming-1`, a different stream from the one in [H]. No olefins (ASSUMED).
- **FCC gasoline composition:** 30.1 wt% aromatics and 29.9 wt% olefins from `fcc-1` D-004. That is the
  untreated stream with an ASSUMED olefin share. Desulfurisation removes olefins, so this overstates them.
  Benzene is an illustrative value from a teaching example [I].
- **Mass to volume:** ASSUMED densities of 0.87 kg/L for aromatics, 0.68 for olefins and 0.88 for benzene.
- **Alkylate:** first product column of Table 3 in [J], with 2.1 psi vapour pressure. Benzene taken as zero.
- **Ethanol:** Table 2, report p. 10 of [K]. These are pure-component octane numbers.

The data come from unrelated sources. They describe a plausible pool, not one refinery.

## Screening recipe

The volume shares are **ASSUMED**, chosen here so that the checks below pass. The blend density is
the volume average, with no volume change on mixing (ASSUMED). Mass per tonne = share × density / 0.7624 × 10.

| Component | vol% | Share × density, kg/L | kg per t product |
| --- | ---: | ---: | ---: |
| Reformate | 30.0 | 0.2458 | 322.4 |
| Desulfurised FCC gasoline | 30.0 | 0.2279 | 298.9 |
| Alkylate | 24.0 | 0.1704 | 223.5 |
| Isomerate | 6.5 | 0.0434 | 56.9 |
| Ethanol | 9.5 | 0.0750 | 98.3 |
| **Total** | **100.0** | **0.7624** | **1,000.0** |

The refinery base is 901.7 kg and the ethanol 98.3 kg. With the loss set to the 0.01 wt% target of [G]
(ASSUMED), the terminal takes in 1,000.1 kg and delivers 1,000 kg of petrol and 0.1 kg of vapour to air.
There is no reaction, so conservation is all this balance tests.

### Checks against the limits

**Blending rules.** Octane, aromatics, olefins and benzene: linear by volume, **ASSUMED**. Oxygen: by mass.
Vapour pressure of the ethanol-free base: the index rule P<sup>1.25</sup>, averaged by volume ([H], slide 5).
Ethanol then raises the vapour pressure by 7.8 kPa, **ASSUMED** equal to the legal waiver at this
content in [A]; the waiver is an allowance and not a measurement.

| Property | Arithmetic | Result | Limit | Outcome |
| --- | --- | ---: | ---: | --- |
| RON | 30.00 + 27.30 + 22.68 + 5.40 + 10.36 | 95.7 | ≥ 95 | passes, 0.7 margin |
| MON | 26.46 + 24.21 + 22.15 + 5.27 + 8.55 | 86.6 | ≥ 85 | passes |
| Vapour pressure, kPa | base: (15.9 + 92.3 + 7.5 + 20.8)<sup>0.8</sup> = 51.0; plus 7.8 | 58.8 | ≤ 60 | passes, 1.2 margin |
| Aromatics, vol% | 21.42 + 7.88 + 0.02 | 29.3 | ≤ 35 | passes |
| Olefins, vol% | 10.02 + 0.02 | 10.0 | ≤ 18 | passes |
| Benzene, vol% | 0.25 + 0.32 | 0.57 | ≤ 1.0 | passes, FCC value illustrative |
| Oxygen, wt% | 9.83 × 15.999 / 46.069 | 3.41 | ≤ 3.7 | passes |
| Ethanol, vol% | recipe | 9.5 | ≤ 10 | passes |
| Sulfur, mg/kg | component data incomplete, see below | – | ≤ 10 | **OPEN** |
| Evaporated at 100 and 150 °C | no component distillation data | – | ≥ 46 / 75 | **OPEN** |

The vapour pressure terms are volume shares in the base (30, 30, 24 and 6.5, each divided by 90.5) times
P<sup>1.25</sup>, in table order.

What the checks show:

- **Octane is not settled.** The margin is smaller than the likely error of the linear rule. [C] (p. 11)
  reports that ethanol raises octane by 1.6 or 3.3 numbers in two base blends of equal octane, depending on
  their aromatics and olefins.
- **Vapour pressure limits butane.** Replacing 1 vol% of isomerate with n-butane (52.0 psi, [H] row 2)
  takes the base from 51.0 to 55.2 kPa and the product to about 63 kPa, so this summer recipe has none.
- **Sulfur depends on a missing unit.** The gasoline of `fcc-1` holds 0.4 wt% thiophene, about 1,520 mg/kg
  sulfur (0.004 × 32.06 / 84.14). At 298.9 kg/t it alone would put about 456 mg/kg into the blend.
  Simulated cases in [L] treat FCC naphtha from 530 to 10 mg/kg with a RON loss of 2.5 to 3.2.
  If every component is at or below 10 mg/kg the blend passes, but only the FCC target is sourced.

## Links to the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no petrol blending
entry. The inventory data hold a
[`gasoline-supply` activity](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/fuels-supply.yaml):
a well-to-tank factor for 100 % mineral petrol in the UK, climate change only. A blending entry would
replace it with a component build-up. The two must not be added together.

| Component | Producer | Status |
| --- | --- | --- |
| Reformate | [catalytic-reforming-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/catalytic-reforming-1) | Linked, 176.2 t/h. RON about 100 is inferred there from its aromatics |
| FCC gasoline | [fcc-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) | Linked, but only the untreated stream |
| FCC gasoline desulfurisation | none | **Missing.** [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) treats gas oil to diesel and is no substitute |
| Alkylate | none | **Missing**, [#1275](https://github.com/ChemE-as-Code/process-library/issues/1275). [butane-isomerisation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butane-isomerisation-1) could supply its isobutane |
| Isomerate | none | **Missing**, [brief 1633](1633-light-naphtha-isomerisation.md) only, whose reference case has 89.8 RON against 83.0 here |
| Ethanol | [bioethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-1) | Linked. Alternatives: [bioethanol-sugarcane-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-sugarcane-1), [cellulosic-ethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cellulosic-ethanol-1). The fossil [ethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethanol-1) is not proposed |

Streams left out of the recipe:

- [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1)
  sells untreated full-range naphtha. It feeds reforming and isomerisation and is not blended directly.
- [mtbe-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mtbe-1) and ETBE
  ([brief 1647](1647-etbe-and-tert-amyl-ethers.md)) compete with ethanol for the oxygen limit. An ether
  grade is a variant.
- [methanol-to-gasoline-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methanol-to-gasoline-1)
  is a draft for a synthetic blendstock, not a finished grade.

Scale match, calculated: `fcc-1` makes 250 × 0.4715 = 117.9 t/h of gasoline, enough for 394 t/h of this
blend if desulfurisation lost none. That blend needs 38.8 t/h of ethanol, against 9.0 t/h from `bioethanol-1`,
so several ethanol plants would supply one refinery.

## Open questions

**Blocking a Tier 1 entry**

1. Producers, or accepted proxies, for alkylate, isomerate and FCC gasoline desulfurisation.
2. A petrol recipe from one refinery or a published regional pool, to replace the ASSUMED one.
3. Sulfur of every component, and benzene of the treated FCC gasoline.
4. Electricity for pumping, mixing and vapour recovery per tonne, and refinery tank losses.
5. Transport from refinery to terminal, and where ethanol is added at the chosen European site.
6. How the refinery entries allocate burdens to reformate and FCC gasoline, so that the components add up consistently.

**Blocking a Tier 2 entry**

1. Octane and vapour pressure rules that include ethanol, tested on measured blends.
2. Distillation curves of all components and a method for the evaporated fractions with ethanol.
3. Component property ranges, tank sizes, blend rate, analyser uncertainty and the resulting safety margins.
4. Release procedure for a base that receives ethanol later, and the rework frequency.
5. A demonstrated batch size for tank blending and a largest in-line rate, each for a named site.
6. The remaining EN 228 requirements, checked by someone with licensed access.

## Source register

All sources below were opened on 2026-12-29. Facts are cited and calculations are our own. No text, table or
figure is reproduced.

| Source | Locator used | Access and licence |
| --- | --- | --- |
| **A** European Union, [Directive 98/70/EC, consolidated 2023-11-20](http://publications.europa.eu/resource/celex/01998L0070-20231120) | Article 3(4) and (5), Annex I with notes 4 and 5, Annex III | Open legal text, facts only |
| **B** Patrascioiu and Nicoleta, [The Optimal Gasoline Blending into Romanian Refinery](https://pdfs.semanticscholar.org/24ee/cccc7cb9304288ecba8fdf24152342781d66.pdf), ICINCO 2012, doi 10.5220/0004146405270532 | Section 2, p. 527 (blending into a product tank); section 4.1, p. 530 (4,000 t); Table 4, p. 531 (density) | Free to read, copyright SCITEPRESS, facts only |
| **C** Seiver (Valero) and Stefurak (Honeywell), [Strategies for Achieving Optimal Gasoline Blending](https://process.honeywell.com/content/dam/process/en/documents/document-lists/doc-list-refining-case-studies/WhitePaper_Valero_OptimizedGasolineBlending.pdf) | p. 3 (blend size and rate), p. 6 (tank corrections), p. 11 and Table 1 (ethanol) | Free vendor paper, no open licence found, facts only |
| **D** Oil & Gas Journal, [Method outlines selection, design of advanced gasoline blending system](https://www.ogj.com/refining-processing/refining/article/17235924/method-outlines-selection-design-of-advanced-gasoline-blending-system) | Paragraph "Product destination" | Free to read, copyrighted, facts only |
| **E** VTTI, [Amsterdam terminal (ETA)](https://www.vtti.com/location/amsterdam-the-netherlands-eta/) | Description and "Capacity" | Operator web page, facts only |
| **F** US Department of Energy, AFDC, [Ethanol production and distribution](https://afdc.energy.gov/fuels/ethanol-production) | Distribution text and schematic caption | Public US government page, facts only |
| **G** European Union, [Directive 94/63/EC, consolidated 2019-07-26](http://publications.europa.eu/resource/celex/01994L0063-20190726) | Article 2(l), Article 3, Annex II point 2 | Open legal text, facts only |
| **H** Jechura, Colorado School of Mines, [Product Blending & Optimization](https://people.mines.edu/jjechura/wp-content/uploads/sites/120/2019/02/CBEN409_11_Blending_Optimization-1.pdf), 2019 | Slide 5 (rules); slide 7, rows 2, 7, 21 and 25, which cite Gary, Handwerk and Kaiser, 5th ed., Table 12.1 | Free to read, copyrighted, single values only. The book was not opened |
| **I** Kantor, [ND Pyomo Cookbook, Gasoline Blending](https://jckantor.github.io/ND-Pyomo-Cookbook/notebooks/02.05-Gasoline-Blending.html) | Section 2.5.3, FCC naphtha benzene | Open teaching notebook, licence not checked, one value, illustrative |
| **J** Chevron, [US 10,059,639 B2](https://patents.google.com/patent/US10059639B2/en) | Table 3, first product column; description for aromatics and olefins | Public patent, facts only |
| **K** Gaspar, [PNNL-28713](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-28713.pdf), 2019 | Table 2 (continued), p. 10 | Public US national laboratory report, facts only |
| **L** Catalytic Distillation Technologies, [US 9,631,149 B2](https://patents.google.com/patent/US9631149B2/en), selective hydrodesulfurisation of FCC gasoline | Tables 1 and 2, simulated | Public patent, facts only |

Not consulted: EN 228 (paid), the copy of the Automotive Fuels Reference Book linked in the issue, and the
Ullmann chapters [Automotive Fuels](https://doi.org/10.1002/14356007.a16_719.pub3) and
[Octane Enhancers](https://doi.org/10.1002/14356007.a18_037.pub3), which the issue comments describe. They are
discovery pointers and no content or values from them are used.
