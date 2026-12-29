# Trichloroethylene by chlorination of ethylene dichloride

[Issue #912](https://github.com/ChemE-as-Code/process-library/issues/912) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief.** Maturity and review are **not assessed** and no process ID is reserved.

**Recommendation.** For the family "chloroethanes and chloroethylenes", take trichloroethylene as the next product and make it
by two-stage chlorination of ethylene dichloride. The route is aimed at trichloroethylene, has open pilot data with
flow rates, and belongs to a route family once run at 54 kt/a. Its weak points are 0.94 t of hydrogen chloride per tonne of product
and a market that is being regulated away. **A person should decide whether the entry is worth building** before any
flowsheet work.

Abbreviations: TCE trichloroethylene, PCE tetrachloroethylene (perchloroethylene), EDC ethylene dichloride
(1,2-dichloroethane), VCM vinyl chloride, VDC vinylidene chloride. Numbers in brackets refer to the
[sources](#sources); patents are cited as column:line or by table. **ASSUMED** marks a choice without a source, **OPEN** a gap,
*calculated* our own arithmetic on cited values.

## Which member of the family

| Product | Status in the library | Decision |
|---|---|---|
| EDC | `ethylene-dichloride-1` | Made |
| VCM | `vcm-1` | Made |
| Ethyl chloride | `ethyl-chloride-1`, design brief | Taken |
| VDC, with 1,1,2-trichloroethane as intermediate | `vinylidene-chloride-1`, design brief | Taken |
| PCE | `tetrachloroethylene-1`, design brief | Taken |
| 1,1,1-Trichloroethane, with 1,1-dichloroethane as intermediate | [Brief 1545](1545-methyl-chloroform.md) | Taken |
| **TCE** | Small co-product of `tetrachloroethylene-1`, 0.0475 kg per kg PCE | **Selected** |
| 1,2-Dichloroethylenes, tetrachloroethanes, pentachloroethane, hexachloroethane | None as a product | Named variants. The first three occur inside the TCE process below. Merchant demand OPEN |

TCE is the largest remaining gap for which this brief found a sourced volume: about 172 million lb (78 kt, *calculated*) was made in or
imported into the US in 2015 [1, executive summary]. `tetrachloroethylene-1` is designed to minimise it.

The planner's note on #912 says that issues #905 and #907 cover the same family at umbrella level. They were not
opened here, and this brief does not restate them.

## Product, use and limits on use

- **Grade.** TCE of **at least 99.9 wt%**, liquid, at the storage outlet. The pilot plant reached 99.9 wt%, with 0.06 wt% carbon
  tetrachloride and 0.04 wt% EDC [2, 13:28-32]. The Chinese standard HG/T 2542-2014 is reported to set 99.5 to
  99.9 % for type I and 99.0 to 99.3 % for type II [3, §3.2]; the standard itself was not read.
- **Stabiliser.** Commercial grades contain amines, epoxides or neutral inhibitors [4, p. 7]. An unstabilised grade for a
  neighbouring fluorination plant is ASSUMED. The limits a fluorination plant sets for water, acid and stabiliser are OPEN.
- **Use.** About 83.6 % of the US volume went to the refrigerant HFC-134a and 14.7 % to degreasing [5, Unit II.A].
- **US.** The 2024 rule bans TCE. Use as HFC-134a feedstock falls in steps and ends on 18 June 2033 [5, § 751.307(b)]. A
  final rule scheduled for publication on 23 December 2026 moves the first cut, to 75 % of the baseline, from 7 June to 31 December
  2027 [6, Unit I.C]. Check the rule in force before use.
- **EU.** TCE needs an authorisation (see `tetrachloroethylene-1`, `DESIGN.md` section 7).

## Route screen

| Route | Demonstrated scale | Open data | Verdict |
|---|---|---|---|
| **A. EDC + chlorine** | **Industrial.** One US plant made TCE as main product, with PCE as by-product; 54 kt/a TCE capacity in 1983 [4, p. 24 and Table 3]. It was Dow at Freeport, Texas [4, Table 5]. Olin announced in January 2021 that it would close its Freeport TCE unit within the year [7]; that this is the same unit is ASSUMED | Pilot plant with flow rates, about 43 to 52 kg/h TCE (*calculated* from [2, Examples 1 and 2]) | **Reference case** |
| **B. EDC + HCl or chlorine + oxygen** (oxychlorination) | **Industrial.** One US plant made both products, 180 kt/a TCE and PCE together in 1983 [4, Table 4]; PPG at Lake Charles, Louisiana [4, Table 5]. Present status OPEN | Laboratory beds, 3.4 to 15 cm [8, 9] | Alternative. Already the route of `tetrachloroethylene-1` |
| **C. Acetylene + chlorine**, then dehydrochlorination of tetrachloroethane | **Industrial**, once the main US route, with no US plant left in the late 1980s [4, p. 17]. **Not only historical:** a Chinese plant in Inner Mongolia sampled for a 2023 paper uses it to make PCE, with commercial TCE among its products [3, §§2.2, 2.5 and 3.2]. Capacity OPEN | Liquid-phase dehydrochlorination over activated carbon at 225 °C, laboratory [10, Example 1] | Regional variant. Needs acetylene, which the paper's plant type makes from calcium carbide [3, §1] |
| **D. PCE + hydrogen** (hydrodechlorination) | **Laboratory to bench.** Single tube with 1.5 L of catalyst and 0.96 kg/h PCE, about 0.3 kg/h TCE (*calculated*, see below) [11, Example 1]; tube of 1.27 cm outer diameter with 20 cm³ of catalyst, up to 1.6 g/h TCE (*calculated*) [12, Examples 1 and 2]. Industrial deployment **OPEN** | Copper with rhodium on carbon, 195 °C, 6 bar(a): 40 % conversion held for 900 h [11, Examples 1 to 10]. Copper with platinum and tin on carbon, 200 °C: 73.7 % conversion, 95.5 % selectivity to TCE [12, Table 1] | Not pursued: starts from PCE, so it needs a PCE plant first. Also route E of `tetrachloroethylene-1` |

**Scale of route D.** The 0.3 kg/h is 5.8 mol/h PCE × 0.40 × 131.38 g/mol. It is **ASSUMED** that the 40 %, which the source
gives "by weight", is the share of PCE turned into TCE. The 1.6 g/h is the highest productivity in Tables 1 and 2 of [12], 78.4 kg/(m³ h), times 20 cm³.
No source read names a pilot or industrial plant for this route.

**Status of current plants.** No source read names a plant that runs route A or B today. The issue's note "deployment unverified"
therefore stands for present operation, while past industrial operation is sourced.

### Why A and not B

- **Selectivity.** The table shows how much PCE comes with a tonne of TCE.

| Case | TCE | PCE | Carbon oxides | PCE, kg per t TCE, *calculated* |
|---|---:|---:|---:|---:|
| A, pilot, seven reactors in series [2, Example 2] | 62.3 mol% of crude | 4.1 mol% | None reported | **83** |
| B, EDC feed, HCl/EDC 1.38 mol/mol [9, Table IV] | 22.0 % of EDC | 56.8 % | 17.3 % | 3259 |
| B, ethylene feed, HCl/ethylene 2.89 mol/mol [8, Table II, run 1] | 47.5 % of ethylene | 12.6 % | 15.7 % | 334 |

- **Carbon loss.** Conditions that favour TCE raise burning in route B [8, 11:2-6].
- **Data.** For an EDC feed at a TCE-friendly HCl/EDC of 1.20, the source reports only the sum of TCE and PCE (70.4 %) [8, Table VII].
  A split for that run is OPEN.
- **Overlap.** A TCE-rich route B is another operating point of `tetrachloroethylene-1`, not a new process.

**What speaks for B:** it uses hydrogen chloride instead of making it. Ideally, B takes in 277.5 kg/t and A makes 832.5 kg/t.
A site that runs both can pass the HCl from A to B (see [links](#library-links)).

## Process of the reference case

The conditions are those of the pilot plant [2, Examples 1 and 2]. The drying, vent and residue steps are ours.

```text
 EDC ---------> [1 Liquid-phase    ] --> mixed chloroethanes --+
 chlorine ----> [  chlorination    ]                           |
 ethylene ----> [                  ] --> HCl gas (a)           v
                                                      [2 Vaporise, add chlorine]
                                                               |
      +----- tetrachloroethanes ---------------------> [3 Chlorination and   ]
      |                                                [  cracking, 425 C    ]
      |                                                        |
      |                                                        v
      |                                                [4 Quench and strip   ] --> HCl gas (b)
      |                                                        |
      |                                                        v
 [6 Chlorinate ] <-------- dichloroethylenes --------- [5 Light column       ]
 [  the lights ]                                               |
      ^                                                        v
      |                                                [7 TCE column         ] --> TCE product
   chlorine                                                    |
                                                               v
                                                       [8 PCE column         ] --> PCE co-product
                                                               |
                                                               v
                                                          heavy ends to incineration

 HCl gas (a) and (b) --> [9 Wash, remove VCM and organics] --> HCl product
 vents ----------------> [10 Thermal oxidation, scrubber ] --> stack, wastewater
```

1. **Liquid-phase chlorination.** 110 to 130 °C, 3 atm, seven bubble columns in series, without catalyst. A little ethylene starts the reaction.
   Iron must be kept out, because it suppresses the substitution [2, 8:8-17].
2. **Vaporiser** at 150 to 170 °C.
3. **Chlorination and cracking.** About 425 °C, 3 atm, 29 s, empty Inconel tubes in a molten salt bath, 0.49 mol chlorine per mol
   organics. Heat release and uptake nearly cancel [2, 9:6-14].
4. **Quench and stripping** of hydrogen chloride.
5. **Light column.** VDC and the 1,2-dichloroethylenes go overhead.
6. **Chlorination of the lights** at 100 °C and 3 atm to tetrachloroethanes, which return to step 3. This recycle carries 160 of the
   530 mol/h of organics that enter step 3.
7. **TCE column.** The source reaches 99.9 wt% by rectification, but gives no column data.
8. **PCE column.** ASSUMED: the source does not purify the PCE. PCE (121 °C) and 1,1,1,2-tetrachloroethane (120 to 130 °C) boil close together [2, 3:36-41].
9. **Hydrogen chloride clean-up.** ASSUMED. VCM is hard to recover from this gas [2, 5:34-40].
10. **Vent and residue treatment.** ASSUMED.

The older industrial plant ran a single gas-phase step at 400 to 450 °C, slightly above atmospheric pressure, without a catalyst, followed by a caustic wash, drying
and a similar column train [4, pp. 18-20]. Which layout fits a new plant better is OPEN.

## Boundary

| | Streams |
|---|---|
| **In** | EDC (99.9 wt% in the pilot plant; at least 98 wt% is enough [2, 6:12-17]), chlorine and ethylene with less than 20 ppm oxygen [2, 6:17-19], caustic soda, utilities, stabiliser if used |
| **Products** | TCE; PCE as co-product; hydrogen chloride gas |
| **Waste and emissions** | Heavy ends (tetra-, penta- and hexachloroethane and higher), VCM and ethylene in the HCl gas, treated vents, spent caustic, wastewater, equipment leaks |
| **Inside** | Steps 1 to 10, storage and loading |
| **Outside, counted later** | Making EDC, chlorine, ethylene and utilities; incineration of heavy ends; final wastewater treatment |
| **Excluded** | Making HFC-134a, solvent use, distribution |

## Screening balance per tonne of TCE

**Molar masses** (g/mol, *calculated* from C 12.011, H 1.008, O 15.999, Cl 35.45, the registry's convention): EDC 98.954, ethylene 28.054, chlorine 70.900,
HCl 36.458, TCE 131.380, PCE 165.822.

**Ideal limit** (*calculated*), with n = 1000 / 131.380 = 7.6115 kmol per t:

```text
C2H4Cl2 + 2 Cl2 -> C2HCl3 + 3 HCl
EDC 753.2 + chlorine 1079.3 = TCE 1000.0 + HCl 832.5 kg
```

**With by-products.** Basis: Example 2 of [2], 13:37 to 14:57. All results are *calculated*.

- Step 3 delivers 530 mol/h of organics. VDC and 1,2-dichloroethylene (30.2 mol%) return through step 6, so they do not leave.
- TCE is 0.623 × 530 = 330.2 mol/h, or 43.4 kg/h. Per mole of EDC fed (351 mol/h) that is 94 %, and per mole of EDC plus converted ethylene
  (351 + 0.702 × 28 = 370.7 mol/h) it is 89 %. Both match the yields stated in the patent.
- The "high boiling substances" (0.8 mol%, molar mass about 250) are counted as hexachloroethane, 236.7 g/mol (**ASSUMED**).
- The C2 feed is scaled by 0.9974 to close carbon. HCl follows from the hydrogen balance and chlorine from the chlorine balance.

| In | kg/t TCE | Out | kg/t TCE |
|---|---:|---|---:|
| EDC | 798.5 | **TCE** | **1000.0** |
| Ethylene | 18.1 | **PCE, co-product** | **83.1** |
| Chlorine | 1277.2 | **HCl, co-product** | **940.8** |
| | | Heavy ends: tetra- 10.3, pentachloroethane 19.8, high boilers 23.1, 1,1,2-trichloroethane 1.6 | 54.8 |
| | | VCM, in the HCl gas | 8.4 |
| | | Ethylene, unconverted, in the HCl gas | 5.4 |
| | | Carbon tetrachloride 1.1, EDC 0.2 | 1.3 |
| **Total** | **2093.8** | **Total** | **2093.8** |

**How far to trust it**

- **Chlorine does not close in the source.** The pilot plant metered 394 + 260 mol/h, and step 6 takes about 160 mol/h more (equimolar to the lights). That is
  814 mol/h, or 1330 kg/t, against 781 mol/h here: **4.2 % more** than the products explain. The cause is OPEN. Use 1277 to
  1330 kg/t as the range.
- **One or seven reactors.** Example 1, with one reactor in step 1, gives 818.5 kg EDC, 27.0 kg ethylene, 1341.8 kg chlorine, 980.5 kg HCl and
  121.6 kg PCE per t on the same method. Removing unreacted EDC before step 3 lifts the TCE yield on EDC from 94 to 97 % [2, Example 3].
- **It is a pilot plant.** Losses in distillation, washing, vents and tars are not in the source, so they are **OPEN, not zero**.
- **Chlorine use.** 44 % of the chlorine atoms fed (EDC and chlorine) end in TCE. Most of the rest leaves as HCl.

**Co-product split.** By mass, the products are 49.4 % TCE, 4.1 % PCE and 46.5 % HCl. The HCl share decides
the footprint of TCE. No allocation is chosen here: OPEN.

**Energy.** No open figure for steam, power or cooling was found: OPEN.

## Emissions and hazards

- **Plant losses.** The 1983 factors for the industrial plant are 0.23 kg TCE per t of capacity for storage, 0.19 for handling and a fixed 24.1 t/a for leaks
  [4, Table 3]. At 54 kt/a, the leaks alone are 0.45 kg/t (*calculated*). They give an order of magnitude, not a modern value.
- **Residues.** In the acetylene plant, hexachlorobutadiene reached 4.5 % in the liquid of the TCE desorption column, though it was not detected in the TCE product
  [3, §3.2]. Whether route A forms it is OPEN. Plan for high-temperature incineration of the heavy ends.
- **Toxicity.** TCE, VCM and EDC need closed handling (see `tetrachloroethylene-1`, `DESIGN.md` section 7, for TCE and EDC).
- **Corrosion.** Nickel-chromium alloy for step 3; iron alloys raise PCE and heavy by-products [2, 9:25-34]. Steps 1 and 6 need iron-free surfaces.
- **Not assessed:** chlorine release, ethylene and chlorine in one gas space, TCE decomposition, relief design.

## Library links

| Entry | Link |
|---|---|
| [ethylene-dichloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-dichloride-1) | **Feed.** 0.80 t EDC per t TCE |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | **Feed.** 1.28 t chlorine per t TCE. Its oxygen content must be compared with the 20 ppm limit |
| [ethylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-1) | **Feed.** 0.02 t per t TCE |
| [tetrachloroethylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tetrachloroethylene-1) | **Closest neighbour and possible HCl outlet.** Its basis feeds 2376 kg/h HCl, the output of about 2.5 t/h TCE (*calculated*). It lists route A as its rejected option C, for PCE. It can also purify the crude PCE. Count its own TCE co-product separately |
| [chlorine-from-hcl-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | **Other HCl outlet**, back to chlorine. It is sized for `tdi-1`; VCM and other organics in the gas must be removed first |
| [chlorinated-residue-incineration-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorinated-residue-incineration-1) | **Outlet for heavy ends**, 55 kg/t. A new feed mix for that plant |
| [vinylidene-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vinylidene-chloride-1) | Shares the liquid-phase chlorination to 1,1,2-trichloroethane. Its reactor basis can be compared with step 1 |
| [chloroacetic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloroacetic-acid-1) | **Possible consumer only.** Hydrolysis of TCE is a route it names and rejects. Its base case uses acetic acid and chlorine, so it buys no TCE |

**Inventory data**

| Entry | Finding |
|---|---|
| `lci/mappings.yaml` | No `trichloroethylene` entry. A first process that buys TCE must add one |
| `lci/mappings.yaml`, `1-1-1-2-tetrafluoroethane` | Its open estimate makes HFC-134a from ethylene, chlorine and HF through TCE. It is **the only present use of TCE in the inventory**, and TCE is hidden inside it |
| `lci/mappings.yaml`, `tetrachloroethylene`, `hydrogen-chloride`, `ethylene` | Exist and can link the co-products and the small ethylene feed. The `hydrogen-chloride` entry links to hydrochloric acid, not dry gas |
| `trichloroethylene-ethylene-chlorination` in `lci/open/chemicals-organics-b3.yaml` | Stoichiometric estimate from ethylene and chlorine, 0.83 kg/kg HCl without credit, energy ASSUMED, no PCE split. A dataset of this process would replace it |
| `coverage.yaml`, `tetrachloroethylene` | Already has the variant `edc-chlorination`, "with trichloroethylene". A TCE entry must not count the same plant twice |

This brief changes none of these files.

## Open points and next step

**For a person to decide**

1. Is TCE worth an entry, given the phase-out in the US and the authorisation in the EU? The case for it is that TCE underlies the HFC-134a estimate.
2. A folder of its own for route A, or a second case in `tetrachloroethylene-1`? This brief suggests its own folder, since the chemistry, reactors and HCl
   direction differ.
3. Where does the HCl go, and how are TCE, PCE and HCl allocated?

**Data to find**

4. Plants that make TCE today, with route and capacity, above all in China, and whether route D was ever run industrially.
5. The cause of the 4.2 % chlorine gap, and plant yields including losses.
6. Steam, power, cooling and refrigeration.
7. Vapour-liquid equilibria for TCE with the dichloroethylenes, EDC, carbon tetrachloride, 1,1,2-trichloroethane and PCE, and for PCE with 1,1,1,2-tetrachloroethane.
8. Kinetics of steps 1 and 3, soot formation, and hexachlorobutadiene and hexachlorobenzene in the heavy ends.
9. Feedstock specification of an HFC-134a plant.

**Next deliverable, if point 1 is answered yes:** a block flow diagram of route A with a closed C, H and Cl balance and one named outlet for the HCl. Capacity, site
and operating hours are not set here.

## Sources

Opened 2026-12-29. The patents were read as page images. Facts are restated in our own form; no text, table or figure is
reproduced, and the diagram is our own. Citing a patent implies no right to practise it.

| No. | Source | Read | Access |
|---|---|---|---|
| 1 | US EPA (2018), [Problem formulation of the risk evaluation for trichloroethylene](https://www.epa.gov/sites/default/files/2018-06/documents/tce_problem_formulation_05-31-31.pdf) | Executive summary in part; Appendix B.1.1.2 to B.1.2.1 (pp. 96-97) | Free to read. Its figures are not used |
| 2 | [US 3,949,009](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3949009), Process for preparing trichloroethylene, Chemische Werke Hüls, 1976 | Whole patent | Free to read |
| 3 | [Hexachlorobutadiene from two tetrachloroethylene factories in China](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10048807/) (2023), PMC10048807 | §§1, 2.2, 2.5, 3.1, 3.2 and 3.4 in part | CC BY 4.0 |
| 4 | US EPA (1989), [Locating and estimating air emissions from sources of perchloroethylene and trichloroethylene](https://www.epa.gov/sites/default/files/2020-11/documents/perchloroethylene-trichloroethylene.pdf), EPA-450/2-89-013 | Pp. 7-10 and 17-36, text only | Free to read |
| 5 | US EPA (2024), [TCE rule under TSCA](https://www.govinfo.gov/content/pkg/FR-2024-12-17/pdf/2024-29274.pdf), 89 FR 102568 | Unit II.A, HFC-134a passages of Unit IV, and § 751.307 | Free to read |
| 6 | US EPA (2026), [TCE compliance date extensions](https://public-inspection.federalregister.gov/2026-26112.pdf), final rule, document 2026-26112, public inspection copy | Units I and IV in part | Free to read |
| 7 | Olin (19 January 2021), [Olin announces facility closures](https://stocktitan.net/news/OLN/olin-announces-facility-677rfq2nh197.html), press release on a news site | Machine-extracted summary only | Free to read. An announcement; the closure itself was not checked |
| 8 | [US 5,004,849](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5004849), catalytic oxychlorination, Vulcan Chemicals, 1991 | Columns 1-2 and 9-18 | Free to read |
| 9 | [US 4,463,200](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4463200), perchloroethylene by oxychlorination, 1984 | Columns 11-14, Tables IB to IV | Free to read |
| 10 | [US 3,631,207](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3631207), tri- and tetrachloroethylene, Detrex, 1971 | Columns 3-4 | Free to read |
| 11 | [US RE34,761 E](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/RE34761), Process for the preparation of trichloroethylene, Wacker-Chemie, reissued 1994 | Columns 1-4, with Examples 1 to 10, and Fig. 1 | Free to read |
| 12 | [US 5,476,979 A](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5476979), Processes for converting chlorinated alkenes to useful, less chlorinated alkenes, Dow, 1995 | Columns 5-8, with Examples 1 and 2 | Free to read |

**Not read:** Ullmann, [Chloroethanes and Chloroethylenes](https://doi.org/10.1002/14356007.o06_o01.pub2), licensed; no value here comes from it.
Library facts come from the `process.yaml`, `README.md` and `DESIGN.md` files of the entries named, and from the data files listed above.
