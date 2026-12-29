# Monochlorobenzene from benzene and chlorine

**Unreviewed discovery brief · P3** for [#906](https://github.com/ChemE-as-Code/process-library/issues/906)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Calculation maturity: not assessed.

**Recommendation.** Model monochlorobenzene (MCB), made by continuous liquid-phase chlorination of benzene over
iron(III) chloride. Para- and ortho-dichlorobenzene (p-DCB, o-DCB) and hydrochloric acid are co-products.

- **It runs at scale.** A 40,000 t/a plant in Zhejiang, China, ran at 91–95 % load on four monitored days
  [1, Table 3.4, p. 41].
- **It has an open balance.** The plant's stream diagram gives **909 kg benzene and 1,008 kg chlorine per tonne of MCB**,
  with 388 kg DCB and 1,660 kg of 31 % hydrochloric acid (*calculated* from [1, Fig. 2.7, p. 24]).
- **DCB make is a choice, not a constant.** It ranges from about 25 to 580 kg per tonne of MCB in the sources read.
  The product slate must be fixed before any inventory is built.
- **Energy is the main gap.** No plant steam or power figure was found.

Numbers in square brackets point to the [source register](#source-register). *Calculated* marks our arithmetic,
**ASSUMED** our own choices and **OPEN** missing data. Page numbers are the printed ones.

## Product choice

The issue names a class. MCB is selected because:

- it is the product that chlorination plants list first: 168 kt/a of US capacity in 1989, against 36.7 kt/a o-DCB and
  60 kt/a p-DCB [2, p. 4-1]
- three library processes buy it, and none makes it (see [Library links](#library-links))
- DCB comes from the same reactor, so a DCB entry would need the same plant.

The other class members stay out. Trichlorobenzenes and higher are further chlorination products. Ring-chlorinated
toluenes and naphthalenes need other feeds.

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | Liquid MCB, 99 wt% | Grade the sister nitration plant buys [1, Table 2.6, p. 29]. Limits for benzene, DCB, water and acidity are **OPEN** |
| Functional unit | 1 t of MCB product, counted as pure in the balance | **ASSUMED** |
| Uses | Chloronitrobenzenes, solvents, diphenyl ether and phenylphenols, sulfone polymers | [2, Table 3-3, p. 3-15] |
| US market | 10–50 million lb in 2023, or 4.5–22.7 kt (*calculated*), made or imported | [5], national table. One named site, in Deer Park, Texas, reports manufacture. Several other sites keep their activity confidential |

## Routes and demonstrated scale

| Route | Demonstrated scale found | Decision |
| --- | --- | --- |
| **Continuous liquid-phase chlorination, iron(III) chloride** | 40 kt/a MCB: 121.5–126.4 t/d on four days in November 2016 and February 2017 [1, Table 3.4, p. 41]. Called the most used process in the US [2, p. 4-6] | **Reference case** |
| Batch liquid-phase chlorination | Used commercially in the 1970s, but the split between batch and continuous was not known [4, §2.5, p. 2-20]. No batch plant size found: **OPEN** | Variant. More DCB |
| Reactor above a distillation section, 20 mol recycled benzene per mol chlorine | Patent example with 9.25 lb-mol/h MCB, about 470 kg/h (*calculated*) [8, col. 5, ll. 47–60; col. 6, ll. 20–31]. Whether it was built is **OPEN** | Low-DCB variant |
| Oxychlorination with HCl and air over copper (Raschig), first step to phenol | Hooker patented a distillation scheme for the continuous process, filed 1968 [10, front page]. Plant size **OPEN**. Laboratory example: 71 g MCB and 4 g DCB at 180 °C [9, p. 2, left col., ll. 35–49] | Historical. Would use HCl instead of making it. Only about 10 % of the benzene reacts per pass [2, p. 4-8] |
| Vapour-phase chlorination in molten chlorides | Laboratory, 18 g/min benzene, 230–240 °C [7, p. 1, right col., ll. 18–39] | Not selected |

The three US producers of 1989 had 80, 68 and 20.4 kt/a of MCB capacity [2, Table 4-3, p. 4-9]. Their processes were not
disclosed [2, p. 4-8], so these figures show the size of the industry, not of one route.

The patent [8] states 25,000 *barrels* per day. Its own flows give 25,000 *pounds* per day
(9.25 lb-mol/h × 112.556 × 24 h). We use the flows.

## Boundary and process outline

**Inside:** benzene drying, chlorination, HCl absorption and acid clean-up, flash, benzene recycle, MCB column,
DCB split, vent treatment, wastewater pretreatment, tank farm.
**Outside:** benzene and chlorine supply, use of the acid, off-site waste treatment, steam, power and cooling supply.

```text
benzene -> dry -> chlorinators (3 stages) -> flash -> benzene column -> MCB column -> MCB
             ^            |                                 |                 |
             |            v                                 |                 +-> DCB column -> o-DCB
             |      MCB spray cooler -> water absorbers     |                         |
             |                              |     |         |                         +-> crystalliser -> p-DCB
             +--------- recycled benzene ---|-----|---------+
                                            |     +-> alkali wash -> vent
                                            +-> resin and ion exchange -> 31 % hydrochloric acid
```

The outline restates [1, §2.2.4.1, pp. 22–24] in our words.

| Boundary stream | Proposed basis | Evidence |
| --- | --- | --- |
| Benzene | At least 99 wt%, dried in the plant. Low in toluene, olefins and sulfur | 99 % in [1, Table 2.5, p. 25]. "Nitration grade" holds at most about 1 % of these impurities [6, col. 2, ll. 25–30] |
| Chlorine | 99 %, dry gas by pipeline from an adjacent chlor-alkali plant | [1, Table 2.5, p. 25]. Water and oxygen limits **OPEN** |
| Catalyst | Iron, 0.82 t/a, renewed once a year | [1, Table 2.5, p. 25]. Patent practice was iron(III) chloride below 1 % of the benzene [11, p. 1, left col., ll. 16–19] |
| Nitrogen | 405.6 Nm³/h, about 73 Nm³ per tonne of MCB | [1, Table 2.5, p. 25], *calculated* |
| MCB | Overhead of the second column, 99 wt% | [1, pp. 22–24]. Delivery conditions **OPEN** |
| HCl outlet | 31 % acid, cleaned of organics and iron, sold | [1, Fig. 2.7 and 2.8, p. 24]. A dry gas outlet is a variant |
| DCB cut | o-DCB by distillation, p-DCB by crystallisation. A mixed-DCB cut also arose, 622 t/a from a three-month count | [1, p. 24; Table 3.12, p. 55]. The stream diagram does not show the mixed cut |
| Heavies | Not in the plant's diagram: **OPEN** | An older batch scheme has 44 kg/t of chlorinated resins and losses [4, Table 2.7, note 2c, p. 2-23] |
| Vents | Alkali scrubbing and resin adsorption | [1, pp. 23–24], measured values below |
| Spent catalyst | Iron(III) chloride, hazardous waste, reused as a wastewater flocculant | [1, Table 2.8, p. 38] |
| Wastewater | Water from benzene drying, resin regeneration and washing | [1, Fig. 2.7 and 2.8, p. 24]. The reported total, 61,548 t/a, covers three projects together [1, p. 46] |

**Conditions.** The plant report gives no reactor temperature or pressure. EPA describes 20–40 °C for continuous operation,
to limit DCB [2, p. 4-6]. Conversion per pass is about 95 % (*calculated*: 261.6 kg/h of benzene recovered from 5,257.3 kg/h fed
[1, Fig. 2.7, p. 24]).

## Mass balance per tonne of MCB

**Reactions**

- C6H6 + Cl2 → C6H5Cl + HCl
- C6H5Cl + Cl2 → C6H4Cl2 + HCl

The plant flows in kg/h come from [1, Fig. 2.7, p. 24] and [1, Table 2.5, p. 25]. Dividing by 5,555.3 kg/h of MCB gives the
last column (*calculated*). They are a design balance from a permit file, not metered data.

| Stream | Plant, kg/h | kg per t MCB |
| --- | ---: | ---: |
| **In:** benzene, 99 %, fresh | 5,048.9 | 908.8 |
| Chlorine | 5,602.2 | 1,008.4 |
| Absorption water | 6,363.0 | 1,145.4 |
| **Total in** | **17,014.1** | **3,062.7** |
| **Out:** MCB | 5,555.3 | 1,000.0 |
| p-DCB | 1,657.0 | 298.3 |
| o-DCB | 497.6 | 89.6 |
| Hydrochloric acid, 31 % | 9,222.7 | 1,660.2 |
| Wastewater from benzene drying | 53.2 | 9.6 |
| Vents before treatment: HCl | 14.4 | 2.6 |
| Vents before treatment: chlorine | 12.8 | 2.3 |
| Vents before treatment: benzene, MCB, DCB | 1.1 | 0.2 |
| **Total out** | **17,014.1** | **3,062.7** |

The recycle of 47 kg benzene per tonne stays inside. Nitrogen and catalyst are left out.

**Element check** in kmol per tonne of MCB. All values are *calculated*, with every product taken as pure:

| Element | In | Out | Out − in |
| --- | ---: | ---: | ---: |
| Carbon | 69.07 | MCB 53.31 + p-DCB 12.17 + o-DCB 3.66 + vents 0.01 = 69.15 | +0.08 (+0.1 %) |
| Chlorine, feed taken as 100 % Cl2 | 28.45 | MCB 8.88 + DCB 5.28 + acid 14.12 + vents 0.14 = 28.41 | −0.03 (−0.1 %) |
| Chlorine, feed taken as 99 % Cl2 | 28.16 | 28.41 | +0.25 (+0.9 %) |

- Carbon uses the benzene after drying, 4,995.7 kg/h. The drying water is counted as pure water. It equals 1 % of the
  wet benzene stream.
- The total closes by the way the diagram was drawn. The element check is ours and is the better test.
- The diagram seems to treat the chlorine as pure. The 99 % in the feed table would leave the products 0.9 % richer in
  chlorine than the feed.

**Derived figures** (*calculated*)

- Selectivity: 77.1 mol% of the chlorinated benzene is MCB.
- Pure reactants needed: 900 kg benzene and 1,004 kg chlorine. HCl formed: 516 kg.
- Heat released: about 1.8 GJ, or 0.51 MWh. This takes −130.3 and −120.9 kJ/mol for the two steps, from
  the formation enthalpies in [12]. The o-DCB value is used for both isomers (**ASSUMED**). Absorbing the HCl releases more.

### DCB make sets the feed demand

Each row is stoichiometry for the stated DCB, with no losses (*calculated*):

| Source of the product ratio | DCB, kg/t | MCB, mol% | Benzene, kg/t | Chlorine, kg/t | HCl, kg/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| No DCB, as in the Tier 0 estimate | 0 | 100 | 694 | 630 | 324 |
| Reactor with distillation: 0.18 mol heavies (taken as DCB) per 9.25 mol MCB [8, col. 6, ll. 26–31] | 25 | 98 | 708 | 654 | 337 |
| Chlorination stopped with half the benzene left: 45 % MCB, 4–5 % DCB and higher [11, p. 1, left col., ll. 44–48] | 89–111 | 92–94 | 741–753 | 716–737 | 368–379 |
| Highest MCB content in one step: 73 % MCB, 22–23 % DCB [6, col. 2, ll. 31–35], taken as 22.5 % | 308 | 81 | 858 | 927 | 477 |
| **Reference plant** [1, Fig. 2.7, p. 24] | **388** | **77** | **900** | **1,004** | **516** |
| EPA model plant: 68 kt MCB, 12.4 kt o-DCB, 15.6 kt p-DCB [3, Table 5-12, note b, p. 5-69] | 412 | 76 | 913 | 1,027 | 528 |
| US capacity in 1989 [2, p. 4-1], which is not output | 576 | 69 | 1,000 | 1,185 | 609 |

EPA also says that continuous plants yield "up to 95 percent" MCB [2, p. 4-6], without giving the basis. Less DCB costs
more benzene recycle, and so more steam. The reference plant recycles only 47 kg/t, against about 14 t/t in [8]
(*calculated*: 187 lb-mol/h, col. 5, ll. 54–56).

**The isomer split needs a check.** The plant has a p/o ratio of 3.3 (*calculated*). Conventional iron
catalysts give about 1.5 [6, col. 1, ll. 37–43; Example 1, col. 3, ll. 59–74]. A ratio of 3.3 is reported with a sulfur
co-catalyst [6, col. 4, Example 3]. The report does not mention one. At 1.5, the same DCB would be 233 kg p-DCB and
155 kg o-DCB (*calculated*).

## Comparison with the Tier 0 estimate

`chlorobenzene-benzene-chlorination` in `lci/open/chemicals-feeds-c1.yaml`, per kg MCB:

| Item | Tier 0 | Reference plant, all burden on MCB | Reference plant, by mass over MCB and DCB |
| --- | ---: | ---: | ---: |
| Benzene, pure | 0.694 | 0.900 | 0.649 |
| Chlorine, pure | 0.630 | 1.004 | 0.723 |
| HCl formed, no burden | 0.324 | 0.516 | 0.372 |
| Electricity, kWh | 0.1 **ASSUMED** | **OPEN** | **OPEN** |
| Steam heat, kWh | 0.5 **ASSUMED** | **OPEN** | **OPEN** |

- The whole difference in feeds comes from DCB, which Tier 0 ignores. Its 388 kg needs 206 kg benzene and 374 kg chlorine.
- If each product carries its own stoichiometric feeds, MCB gets exactly the Tier 0 amounts. The estimate is therefore
  sound for feeds under that rule, apart from losses.
- Mass allocation moves chlorine from DCB to MCB and lowers the benzene share.
- Tier 0 also leaves out nitrogen, alkali, acid clean-up and waste treatment.

No change to that file is proposed.

**Open choice:** how to allocate between MCB, p-DCB, o-DCB and acid. Report the unallocated inventory first.

## Energy

**OPEN.** Two leads, neither used in the balance:

- An open simulation of a 70,000 t/a benzene chlorination plant reports 1,652 kW heating and 6,936 kW cooling before heat
  integration [13, Table 5, p. 11]. That plant targets DCB, with 2 mol chlorine per mol benzene and full MCB
  separation [13, pp. 2–3]. The abstract calls the 70,000 t/a dichlorobenzene, page 2 calls it chlorobenzenes. At 8,000 h/a
  (**ASSUMED**) the heating is 0.19 kWh per kg of that product (*calculated*).
- The reaction heat above leaves at a low temperature if the reactor stays at 20–40 °C, so little of it can raise steam.

The Tier 0 steam figure can be neither confirmed nor rejected with this.

## Library links

Checked against the named files. No library process makes MCB or DCB.

| Process | Link | Finding |
| --- | --- | --- |
| [`btx-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/btx-1) | Benzene supplier, 99.86 wt% | Grade fits. **Too small:** it makes 0.89 t/h, the reference plant needs 5.05 t/h |
| [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Chlorine supplier, 99.19 wt%, dry, 400 kPa(a) | Fits: 12.5 t/h against 5.6 t/h. Its 1.8 vol% oxygen ends up in the vent (see [Safety](#safety-and-environment)) |
| [`chloronitrobenzenes-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chloronitrobenzenes-1) | Main MCB user, 2,938 kg/h | About 23.5 kt/a at its 8,000 h/a (*calculated*). Assumes pure MCB |
| [`mdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1) | MCB solvent make-up, 34.6 kg/h | About 277 t/a |
| [`hexamethylene-diisocyanate-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hexamethylene-diisocyanate-1) | MCB make-up, 2.71 kg/h | Very small |
| [`tdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tdi-1) | o-DCB make-up, 11.4 kg/h | The reference plant makes 498 kg/h. Today `tdi-1` uses the MCB estimate as a recorded proxy |
| [`chlorine-from-hcl-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | Possible HCl outlet | Built for 11.0 t/h dry HCl from `tdi-1`. The plant here makes about 2.9 t/h (*calculated*). Needs a dry gas outlet and an organics limit |

The [TBBPA](875-tetrabromobisphenol-a.md), [hydrogenated nitrile rubber](1552-hnbr.md) and
[triphenylphosphine](1656-triphenylphosphine.md) briefs also need MCB.

## Safety and environment

US workplace limits:

| Substance | Limit | Source |
| --- | --- | --- |
| Benzene | 1 ppm over 8 h, 5 ppm over 15 min | [14], paragraph (c) |
| Chlorine | 1 ppm ceiling | [15], Table Z-1 |
| Hydrogen chloride | 5 ppm ceiling | [15], Table Z-1 |
| MCB | 75 ppm over 8 h | [15], Table Z-1 |
| o-DCB, p-DCB | 50 ppm ceiling, 75 ppm over 8 h | [15], Table Z-1 |

- **Oxygen in the vent.** The chlorine of `chlor-alkali-1` would bring about 1.4 kmol/h oxygen into a vent
  with 18 kmol/h nitrogen, so about 7 mol% oxygen on that basis (*calculated*). Benzene vapour is present. The flammability margin is
  **not assessed**.
- **Runaway and overchlorination.** Chlorination releases heat, and lost cooling or unreacted chlorine build-up needs study.
  **Not assessed.**
- **Water.** Benzene must be dry to avoid corrosion [11, p. 1, right col., ll. 1–4].
- **Hazardous wastes in the US:** column bottoms from chlorobenzene production (K085) and the separated aqueous stream from product
  washing (K105) [16].
- **Higher chlorinated benzenes.** Further chlorination runs up to hexachlorobenzene. Trichlorobenzenes are the only higher ones found
  in significant amounts [3, p. 5-62]. Traces of hexachlorobenzene, PCBs and dioxins in products and residues are **OPEN**.

**Vent measurements** at the reference plant, two periods in November 2016 [1, Table 3.6, p. 47]:

| Substance | Before treatment, kg/h | After treatment, g/h |
| --- | ---: | ---: |
| Benzene | 10.7 and 12.6 | 8.4 and 6.4 |
| Chlorobenzenes | 2.19 and 1.57 | 0.41 and 0.46 |
| Chlorine | below 0.001 | 0.34 and 1.18 |

- The stream diagram has only 0.6 kg/h of benzene in all vents. The measured load is about 2 kg per tonne of MCB in the first period
  (*calculated*: 10.7 kg/h at 121.5 t/d). The balance above may therefore understate benzene to the vent system.
- Chlorine and HCl were almost absent at this inlet, while the diagram sends 12.8 and 14.4 kg/h to the vents. The inlet may lie
  behind the alkali wash. The report does not say.
- The second benzene value looks wrong in the source. Its concentration (1,040 mg/m³) and gas flow (1,210 m³/h) give 1.26 kg/h,
  not 12.6.
- The same report found hydrogen chloride above the fence-line limit in the first campaign, and below it after repairs
  [1, pp. 41 and 49–50].

EPA factors for a plant without vent controls are 0.52 kg benzene per tonne from the tail-gas scrubber and 0.32 kg/t from
distillation vents [3, Table 5-12, p. 5-68], both unrated. For MCB they are 3.2 kg/t in total [2, Table 4-4, p. 4-10],
with the lowest quality rating.

## Open questions

**These block a Tier 1 entry**

1. Steam, power, cooling and refrigeration per tonne, from a plant or a checked simulation.
2. The product slate: MCB with 388 kg/t DCB, or a low-DCB case. This is a decision for a person.
3. The allocation rule for MCB, DCB and acid.
4. Amount and fate of heavies and of the mixed-DCB cut.
5. A second plant balance. Everything above rests on one permit file.

**These block a Tier 2 entry**

1. Rate data for both chlorination steps over iron(III) chloride, with temperature and mixing effects.
2. The p/o ratio, and whether the reference plant uses a co-catalyst.
3. Reactor temperature, pressure and heat removal.
4. Property data for HCl, benzene, MCB and DCB mixtures, and p-DCB/o-DCB solid–liquid equilibrium.
5. Buyer specifications for MCB (benzene, DCB, water, acidity) and for the acid (organics, iron).
6. Chlorine quality limits and a vent flammability study.
7. Wastewater and alkali use of the MCB unit alone.
8. A larger benzene source than `btx-1`, or a smaller plant.

## Source register

All sources were read on 2026-12-29. Facts are restated in our own form. No text, table or figure was copied.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Zhejiang Provincial Environmental Monitoring Centre, [acceptance monitoring report, chlorobenzene, nitrochlorobenzene and chloroethane projects of Zhejiang Runtu](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web1756/site/attach/-1/1707200831273347924.pdf), in Chinese, monitoring 2016–2017 | pp. 1, 16–25, 29, 38, 41 and 46–55. Fig. 2.7 checked on the page image. Own translation | No open licence found. Facts only. Printed page = PDF page − 6 |
| 2 | US EPA, [Locating and Estimating Air Emissions from Sources of Chlorobenzenes (Revised)](https://19january2021snapshot.epa.gov/sites/static/files/2020-09/documents/chlorbnz.pdf), EPA-454/R-93-044, March 1994 | pp. 3-15 and 4-1 to 4-13. Its capacities come from trade directories | US EPA report. Facts only |
| 3 | US EPA, [Locating and Estimating Air Emissions from Sources of Benzene](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/benzene_pt1.pdf), EPA-454/R-98-011, June 1998 | §5.7, pp. 5-62 to 5-69 | As 2 |
| 4 | JRB Associates for US EPA, [Materials Balance for Chlorobenzenes, Level I, review copy](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100BGVU.TXT), EPA-560/13-80-001, January 1980 | §§2.4.1 and 2.5 and Table 2.7, as OCR text without page images | Contractor report, preliminary. Facts only, not used in the balance |
| 5 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | Rows for CAS 108-90-7, 95-50-1 and 106-46-7 | US federal data |
| 6 | G. H. Bing and R. A. Krieger, Union Carbide Australia, [US 3,226,447](https://patentimages.storage.googleapis.com/pdfs/US3226447.pdf), 1965 | Cols. 1–4 on the page image | US patent text, [USPTO terms](https://www.uspto.gov/terms-use-uspto-websites): typically no copyright restriction |
| 7 | J. H. Reilly, Dow Chemical, [US 2,140,550](https://patentimages.storage.googleapis.com/pdfs/US2140550.pdf), 1938 | All. Page 1 on the page image | As 6 |
| 8 | W. K. Hunter, Universal Oil Products, [US 3,366,457](https://patentimages.storage.googleapis.com/pdfs/US3366457.pdf), combination reactor-fractionator, 1968 | All. Cols. 5–6 on the page image | As 6 |
| 9 | W. Prahl, F. Raschig GmbH, [US 1,963,761](https://patentimages.storage.googleapis.com/pdfs/US1963761.pdf), 1934 | pp. 1–2. Page 2 on the page image | As 6 |
| 10 | E. H. Scremin and J. P. Eggert, Hooker Chemicals, [US 3,984,484](https://patentimages.storage.googleapis.com/pdfs/US3984484.pdf), 1976 | Front page only | As 6 |
| 11 | J. R. Mares, Monsanto, [US 2,111,866](https://patentimages.storage.googleapis.com/pdfs/US2111866.pdf), 1938 | All. Page 1 on the page image | As 6 |
| 12 | C. Bell and others, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, functions `Hfl` and `Hfg`, method `CRC` (table `CRC_standard_data`). Underlying work: *CRC Handbook of Chemistry and Physics*, not read here | Package queried: liquid benzene 49.1, MCB 11.1 and o-DCB −17.5, HCl gas −92.3 kJ/mol | MIT covers the `chemicals` package, not the underlying CRC data. Single values, facts only ([ADR 0037](../adr/0037-package-property-values-are-single-facts.md)) |
| 13 | N. S. Alqahtani and others, [Energy Optimization through Heat and Power Integration on a Chlorobenzenes Production Plant](https://doi.org/10.3390/pr12030569), *Processes* 12, 569, 2024 | pp. 1–12 | CC BY 4.0 |
| 14 | US OSHA, [29 CFR 1910.1028](https://www.ecfr.gov/current/title-29/section-1910.1028) | Paragraphs (b)–(d) | US federal regulation, public domain |
| 15 | US OSHA, [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Table Z-1 | As 14 |
| 16 | US EPA, [40 CFR 261.32](https://www.ecfr.gov/current/title-40/section-261.32) | Entries K085 and K105 | As 14 |

Molar masses use the library's atomic weights: benzene 78.114, MCB 112.556, DCB 146.998, HCl 36.458 and Cl2 70.90. Library facts come from the
named folders, CC BY 4.0.

**Not read or not used**

- The Ullmann chapter named in the issue was not opened. The Carbon Minds listing gave no data.
- An Indian environmental-clearance file for a chlorobenzene plant could not be downloaded.
- A 1940 *Chemical & Engineering News* note on a US Raschig phenol plant was seen only as a search extract, so the plant size stays **OPEN**.
- Company and market-report capacities found by search were not traced to a primary source and are left out.
