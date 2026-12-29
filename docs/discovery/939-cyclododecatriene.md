# Cyclododecatriene from butadiene over a titanium catalyst

**Unreviewed discovery brief · P3** for [#939](https://github.com/ChemE-as-Code/process-library/issues/939)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review status: **not assessed**.

**Recommendation.** Model **1,5,9-cyclododecatriene (CDT), cis,trans,trans isomer, at least 99 wt%**, made by
liquid-phase cyclotrimerisation of 1,3-butadiene with titanium tetrachloride, ethylaluminium sesquichloride
(EASC) and a trace of water in benzene.

- **Commercial scale is documented.** The operating Marl plant received a 2020 permit to expand to **93,000 t/a of CDT** [1, pp. 3, 5]. The permit
  names titanium tetrachloride on site, and butadiene and benzene drying among the plant sections [1, pp. 4, 26].
- **Butadiene need: 1,129 kg per tonne of CDT** with unreacted butadiene recycled (*calculated* from
  [2, Comparative Example 2] and the losses below). 1,140 kg enters the reactor.
- **By-products: about 44 kg of C8 dimers and 75 kg of heavy residue** per tonne (*calculated*).
- **Heat removal governs the reactor.** The reaction releases about 1.5 GJ per tonne of CDT formed from liquid
  butadiene (*calculated*). Two people died in an explosion and fire at the Marl plant in 2012 [9, 10].
- **Energy, benzene make-up and quench waste are OPEN.** No open plant figure was found for any of them.

*Calculated* marks our arithmetic from cited values, **ASSUMED** a choice without a source, **OPEN** a gap.

## Product and boundary

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | CDT, at least 99 wt%, liquid | Purity after distillation [2, Examples, cols. 5–7] |
| Isomer | cis,trans,trans, about 99 % of the CDT isomers | *Calculated*: 93.4 of 94.2 selectivity points [3, Table V, col. 6] |
| Bound chlorine | 230 ppm in the reference case; below 10 to 250 ppm by recipe | [2, Examples, cols. 5–7]. The buyer's limit is **OPEN** |
| Functional unit | 1 t of contained CDT (at most 1.01 t of product) | **ASSUMED** |
| Butadiene feed | At least 99.5 wt%; at most 20 ppm acetylenes, 500 ppm water, 500 ppm dimer and 5 ppm peroxides; 50–150 ppm TBC inhibitor (tert-butylcatechol) | A trade association's example specification [7, Table 1.5, p. 13], not a CDT producer's limit |
| Capacity | 50 kt/a over 8,000 h/a | **ASSUMED**, about half of Marl |
| Plant gate | CDT in the storage tank | **ASSUMED** |

**Inside:** butadiene and benzene drying, catalyst make-up, reactors, catalyst quench and removal, benzene
recovery, C8 cut, CDT distillation, off-gas collection. These match the sections listed in the Marl
permit, except that the permit does not name a C8 cut [1, p. 4].

**Outside:** butadiene and catalyst manufacture, residue combustion, wastewater treatment and every
conversion of CDT. **Hydrogenation and oxidation belong to
[#938](https://github.com/ChemE-as-Code/process-library/issues/938).** The Marl permit also covers a
selective hydrogenation to cyclododecene (39,000 t/a) [1, pp. 3–4]; it is excluded here.

**Cyclooctadiene (COD) and 4-vinylcyclohexene (VCH)** leave as one unrefined C8 cut, treated as a
**co-product** (**ASSUMED**). Mass allocation gives it 4.2 % of the burden (*calculated*).

- Sensitivity 1: burn it as fuel, with CDT carrying the whole burden.
- Sensitivity 2: return it to the reactor. Doing so raised the CDT yield by 2–3 points in one patent
  [5, col. 4], and a 50:50 COD/VCH mixture replaced benzene as the solvent in another [2, Example 3, col. 7].
- Separate COD and VCH products are out: the split is uncertain. COD:VCH is 57:43 in [3, Table V] and 68:32
  in [4, Example 1] (*calculated*).

## Route comparison

| | Titanium/aluminium (**reference**) | Nickel/aluminium |
| --- | --- | --- |
| Catalyst | TiCl4 with EASC and water [2, 4] | Nickel acetylacetonate with ethoxydiethylaluminium [3, Examples 1–4] |
| Main isomer | cis,trans,trans [3, Table V] | all-trans, 59.5–69.5 % of all products [3, Tables I–IV] |
| Temperature | 60 °C [2]; 70 °C [3, Example 5]; 75 °C [4] | 85–98 °C [3, Examples 1–4] |
| Selectivity to CDT | 87.2–94.2 % [2]; 94.2 % [3, Example 5, *calculated* sum] | 84–90.5 % [3, Examples 1–4] |
| C8 products | 2.8–5.4 % [2] | 5.5–8 % (*calculated* sums) [3] |
| Conversion | Above 95 to above 99 % [2] | 94–99.1 % [3] |
| Catalyst fate | Destroyed after one pass in the usual process [2, col. 2] | About 95 % recycled in the examples [3, col. 4] |
| **Demonstrated scale** | **93,000 t/a permitted at Marl [1]** | **20 m³ reactor with two 1.5 m³ after-reactors, fed 500–650 kg/h [3, cols. 4–5]**. Commercial CDT production: **OPEN** |

**Why titanium.** It has the only commercial capacity evidence we found, and a patent from a CDT producer calls
titanium catalysts widely used in industry [3, col. 1]. It gives one isomer and fewer C8 products, and its waste
carries no nickel; the same patent names nickel in the wastewater as a drawback [3, col. 2].

**When nickel would win.** It suits a buyer who wants the all-trans isomer, or a site that values catalyst
recycle. One patent reports all-trans yields of up to 98 %, but from autoclave batches of at most 1 kg [6, Examples 1–9].
Dedicated COD plants also use nickel, with a phosphine or phosphite ligand [3, col. 2]; that is another process.

The 20 m³ unit also ran on titanium: 1,200 kg/h of butadiene at 70 °C and 99 % conversion
[3, Example 5, col. 6]. Held for 8,000 h/a, that would be about 9 kt/a of CDT (*calculated*). The patent does not
state how long the run lasted.

## Process outline

```text
 butadiene ─►[1 Drying]──┐                 off-gas ─► site fuel-gas system
 benzene ──►[2 Drying]──►├─►[3 Reactor 1 ─► 2 ─► 3]─►[4 Quench and  ]─►[5 Benzene   ]─►[6 C8 cut]─►[7 CDT     ]─► CDT ≥99 wt%
 TiCl4, EASC, water ─────┘   60 °C, 2–3 bar, cooled   [  separation  ]  [  and C4      ]     │        [ distillation]
      ▲                                                    │             [  recovery     ]     ▼              │
      └────── recycled benzene and butadiene ──────────────┼──────────────────┘            COD/VCH cut        ▼
                                                           ▼                                          heavy residue
                                                 aqueous salts, Al and Ti
```

This is our own arrangement. Step order after the quench is **ASSUMED**; the heavy residue may instead be
removed first by a short-residence evaporator [8].

- **Reaction.** Three 10 L stirred vessels in series, 60 °C, 2–3 bar in the last [2, Comparative Example 1, cols. 5–6].
- **Quench.** Aqueous ammonia, then water or caustic soda; the caustic variant gives a clear aqueous layer
  [11, Examples 1-A and 2, col. 3]. BASF names aqueous caustic soda as an option [8, col. 1].
- **Finishing.** CDT is heat-sensitive, so residue removal needs short residence and low pressure [8, col. 1].

**Reactor size is unresolved.** The 60 °C cascade makes about 45 kg of CDT per hour and m³ (*calculated* from
[2]); the 75 °C reactor of [4, Example 1] makes about 1,050 kg of crude per hour and m³ (*calculated* from its
8.77 lb/gal/h). That is a factor of 20 or more, so residence time stays **OPEN**.

## Mass balance per tonne of CDT

**Yield basis.** Selectivities are on **converted** butadiene. All products are multiples of C4H6, so mass and
carbon selectivity are the same.

**Source case:** [2, Comparative Example 2, col. 6], the plain titanium/water recipe without the patented
ammonia addition. Selectivities: CDT 90.2 %, C8 3.9 %, higher oligomers 2.8 %, polybutadiene 3.1 %. Conversion is
"more than 99 %", taken as 99 %.

**Work-up losses:** 0.8 % of the CDT in the evaporator residue [8, Example 2, cols. 4–5], measured on a
laboratory unit, and 1 % in the later distillation (**ASSUMED**).

1. CDT formed: 1,000 / (0.992 × 0.99) = **1,018.2 kg**
2. Butadiene converted: 1,018.2 / 0.902 = **1,128.9 kg**
3. Butadiene fed to the reactor: 1,128.9 / 0.99 = **1,140.3 kg**, of which 11.4 kg is unreacted

| Butadiene-derived stream | Arithmetic | kg/t CDT |
| --- | --- | ---: |
| **In:** fresh butadiene, unreacted part recycled | step 2 | **1,128.9** |
| Out: CDT product | basis | 1,000.0 |
| Out: C8 cut (COD and VCH) | 1,128.9 × 0.039 | 44.0 |
| Out: higher oligomers | 1,128.9 × 0.028 | 31.6 |
| Out: polybutadiene | 1,128.9 × 0.031 | 35.0 |
| Out: CDT lost in the evaporator residue | 1,018.2 × 0.008 | 8.1 |
| Out: CDT lost in distillation | 1,018.2 × 0.992 × 0.01 | 10.1 |
| **Residual** | in minus out | **0.1 (rounding)** |

**The closure proves nothing.** The source's selectivities add up to exactly 100 %, so the balance must close.
A better indicator is [4, Example 1], whose reported products add up to 99.4 %; that gap would be about 6 kg/t here
(*calculated*). If the unreacted butadiene goes to fuel gas instead of recycle, the need rises to 1,140 kg/t.

**Range** (*calculated* with the same losses and 99 % conversion):

| Case in [2] | Selectivity to CDT | Butadiene converted | C8 | Oligomers and polymer |
| --- | ---: | ---: | ---: | ---: |
| Comparative Example 1, dried feed (about 15 ppm water) | 87.2 % | 1,168 kg | 63 kg | 86 kg |
| **Comparative Example 2, 110 ppm water** | **90.2 %** | **1,129 kg** | **44 kg** | **67 kg** |
| Example 1, water and ammonia | 93.7 % | 1,087 kg | 32 kg | 37 kg |
| Example 4, the same with cooler reactors | 94.2 % | 1,081 kg | 30 kg | 32 kg |

### Catalyst, solvent and quench

The feeds of [2, Comparative Example 1, col. 6] apply: per 1.5 kg/h of butadiene, 0.34 g/h of TiCl4, 7.9 g/h of
EASC and 0.5 kg/h of benzene. All values below are *calculated*.

| Item | Arithmetic | kg/t CDT |
| --- | --- | ---: |
| TiCl4 | 1,140.3 × 0.34 / 1,500 | 0.26 |
| EASC (as Et3Al2Cl3) | 1,140.3 × 7.9 / 1,500 | 6.0 |
| Water promoter | 110 ppm × 1,520 kg of reactor feed | 0.17 |
| Benzene in circulation | 1,140.3 × 0.5 / 1.5 | 380 |
| Benzene make-up | **OPEN**; each 1 % lost is 3.8 kg | **OPEN** |
| Chlorine fed with the catalyst | 1.363 mol TiCl4 × 4 + 24.26 mol EASC × 3 = 78.24 mol | 2.77 |
| Chlorine leaving in the product, bound as chloro-CDT | 1,010.1 kg of 99 wt% product × 230 ppm = 6.55 mol | 0.23 |
| Chlorine left for the quench, **at most** | 78.24 − 6.55 = 71.69 mol | 2.54 |
| NaOH to neutralise the chlorine left, **at most** | 71.7 mol | 2.9 |
| Further NaOH to hold the aluminium as aluminate | 48.5 mol | 1.9 |
| Ethane, if every ethyl group is hydrolysed | 72.8 mol | 2.2 |

**Chlorine balance.** The product of Comparative Example 2 holds 230 ppm of chloride bound as monochloro-CDT
[2, col. 6], read here as parts by mass of chlorine. That is 8.4 % of the chlorine fed (*calculated*), and caustic
soda does not neutralise it. The 71.7 mol left is an **upper bound**: it assumes that all other chlorine becomes
inorganic chloride. The patent gives no chlorine figure for the C8 cut or the heavy residue, so any chlorine bound
there is **OPEN** and would lower the caustic need further.

The caustic figures cover the reaction stoichiometry only, with no excess. The patent quench is far larger: 10 ml of 25 % ammonia and 50 ml of 20 %
caustic soda per 500 g of butadiene [11, Examples 1-A and 2], or about 23 L and 114 L per tonne of CDT
(*calculated*). It treated about 2.4 times our EASC charge. **Real quench use and wastewater volume are OPEN.**

## Heat release

| Quantity | Value | Basis |
| --- | ---: | --- |
| Heat of formation, liquid butadiene | 90.5 kJ/mol | [12] |
| Heat of formation, gaseous butadiene | 108.8 kJ/mol | [12] |
| Heat of formation, liquid cis,trans,trans-CDT | 30 kJ/mol | [12], NIST's simple estimate from a 1973 combustion value |
| Reaction, liquid butadiene | −241.5 kJ/mol CDT = **−1.49 GJ/t** | *Calculated*: 30 − 3 × 90.5 |
| Reaction, gaseous butadiene | −296.4 kJ/mol CDT = −1.83 GJ/t | *Calculated*: 30 − 3 × 108.8 |
| Reactor duty | **about 1.7 GJ per tonne of CDT product** | *Calculated*: 1,128.9 kg × 1.49 GJ/t, using the CDT value for every product |
| Duty at 50 kt/a | about 2.9 MW | *Calculated*, 6.25 t/h |

Without cooling, the 75 wt% butadiene feed would heat by roughly 600 K (*calculated*, constant heat capacity
287.8 J/(mol K) of CDT [12]). The reactor cannot absorb the heat, so cooling and controlled dosing are the
safeguards. The laboratory cascade needed external cooling loops on its first two reactors [2, cols. 5–6].

At 60 °C the heat is only good for low-temperature use. **Steam, power and cooling for the distillation are
OPEN.**

## Hazards and waste

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| **Runaway trimerisation** | 31 March 2012: explosion and fire at Marl, two deaths [9]. A secondary source reports a catalyst overdose, citing an investigation commissioned by the operator [10]; the report itself was not read | Limit and interlock catalyst dosing; loss-of-cooling case. Kinetics and calorimetry: **OPEN** |
| **Butadiene supply to a fire** | The permit requires a safety shut-off of the butadiene lines [1, p. 10] | Remote isolation at the battery limit |
| **Butadiene peroxides** | Explosive, sensitive to heat and shock, denser than butadiene; they collect in low spots [7, p. 30] | Exclude air. Typical limits: 0.1 vol% oxygen in the vapour space, 5 ppm peroxides in the liquid [7, p. 31] |
| **Popcorn polymer** | Grows on its own seeds, can burst equipment and may self-ignite in air [7, pp. 32–33] | Inspect dead legs and vapour spaces. TBC does not protect the vapour space [7, p. 33] |
| **Drying removes protection** | TBC works only in the liquid [7, p. 31]; whether the dryers remove it is **OPEN** | Keep dried butadiene inventory small |
| **EASC and TiCl4** | EASC ignites in air and gives hydrogen chloride and ethane with water; TiCl4 gives hydrogen chloride with water [13] | Inert, dry storage. At Marl, TiCl4 sets the 450 m safety distance [1, p. 26] |
| **Benzene and VCH** | VCH is possibly carcinogenic to humans, IARC Group 2B [14]. Benzene hazard data were not reviewed here | Closed system. Toluene is an alternative: it appears as the solvent in [8, col. 2] |
| **CDT** | Flash point 160 °F (71 °C); can polymerise exothermically with acids or initiators [15] | Keep acids out; short hot residence |

**Heavy residue.** About **75 kg/t** (*calculated*: 31.6 + 35.0 + 8.1), plus any catalyst salts that stay in the
organic phase. BASF mentions thermal use of this stream [8, col. 1]. Burning it would release about 3.2 GJ and
243 kg of fossil CO2 per tonne of CDT (*calculated*: 42.7 MJ/kg and 3.25 kg/kg, from CDT's heat of combustion [12]
and C12H18). Its chlorine, titanium and aluminium content is **OPEN**.

**Spent catalyst.** Per tonne of CDT, the metals are equivalent to about 3.8 kg of Al(OH)3 and 0.1 kg of TiO2, and
the chlorine left for the quench to at most 4.2 kg of NaCl (*calculated*, after the 0.23 kg of chlorine bound in the
product). Whether they leave as sludge, brine or residue depends on the
quench. The benzene content of the brine is **OPEN**.

**Air.** At Marl the process off-gas goes to the site's fuel-gas network. The regular emissions from tanks, loading
and catalyst change total 0.07 kg/h of organic carbon [1, p. 23]. The permit gives no waste quantity, only that
waste grows roughly in line with capacity [1, p. 25].

## Library overlap

Checked on 2026-12-29. `coverage.yaml` has no entry for CDT and `chemicals/chemicals.yaml` has none for CDT, COD
or VCH. CDT appears in `coverage.yaml` only in the variants and note of `dodecanedioic-acid`.

| Entry | Link | Finding |
| --- | --- | --- |
| [`butadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butadiene-1) | Feed, 100 kt/a at 99.89 wt% with 9 ppm propyne, 3 ppm C4 acetylenes and 100 mg/kg TBC (its `DESIGN.md`) | Purity, acetylenes and TBC fit the feed basis above. Its 21 ppm of 1,2-butadiene is just over the 20 ppm of the same example specification [7]; product water was not found there. 50 kt/a of CDT takes **56 kt/a**, over half its output; a plant of Marl's size takes 105 kt/a, more than all of it (*calculated*) |
| [`polybutadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polybutadiene-1) | Competing user, 60 kt/a | With a 50 kt/a CDT plant, `butadiene-1` would be oversubscribed (*calculated*) |
| [`dodecanedioic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dodecanedioic-acid-1) | Downstream, through #938 | See the comparison below |
| [`polyamide-12-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-12-1) | Downstream, through #938 and laurolactam | No direct link |
| [#938](https://github.com/ChemE-as-Code/process-library/issues/938) | Cyclododecanol, cyclododecanone, laurolactam | Takes CDT at this gate |

**Butadiene need against `dodecanedioic-acid-1`.** Its `DESIGN.md` gives 8.5–9.8 kt/a of butadiene for 10 kt/a of
acid (section 1), from 851–982 kg of CDT per tonne (section 7).

- It counts 1 kg of butadiene per kg of CDT, a 100 % yield.
- This brief needs 1.129 kg per kg: 1 / 0.902 = 1.109 for selectivity, times 1 / (0.992 × 0.99) = 1.018 for work-up.
- The same CDT demand therefore takes **9.6–11.1 kt/a** of butadiene, **13 % more** (*calculated*).

The CDT demand itself is not in dispute. That file is not edited here; its figure is a lower bound.

**The inhibitor uses some catalyst.** 100 mg/kg of TBC brings 1.4 mol of OH groups per tonne of CDT, against
48.5 mol of aluminium, or about 3 % (*calculated*). It matters only if the dryers let it through.

## Open questions

**These block a Tier 1 entry**

1. **Energy:** steam, power and cooling. Nothing was found.
2. Benzene make-up and the choice between benzene and toluene.
3. Quench chemical, its quantity, the wastewater volume and the form of the aluminium and titanium waste.
4. The C8 cut: co-product, fuel or recycle. A decision for a person.
5. Residue disposal, with its chlorine and metal content.
6. A plant balance. Ours rests on one laboratory cascade.
7. Capacity: 50 kt/a competes with `polybutadiene-1` for butadiene; 10 kt/a would serve `dodecanedioic-acid-1` alone.

**These block a Tier 2 entry**

1. Kinetics and residence time, given the factor of 20 above.
2. Calorimetry, a loss-of-cooling case and the safe catalyst limit.
3. The COD heat of formation: NIST lists 18 to 57.7 kJ/mol for the liquid [12].
4. Vapour–liquid data for benzene, COD, VCH and CDT under vacuum, and column specifications.
5. CDT loss in the final distillation, **ASSUMED** at 1 %.
6. Limits for water, acetylenes and TBC at the reactor, and dryer regeneration.
7. A buyer's specification: isomers, bound chlorine, stabiliser.
8. Whether any plant makes CDT with nickel today.

## Source register

Read on 2026-12-29. Facts are restated in our own form; no text, table or figure was copied. Patents were read as
machine-read text of the published PDF; the columns are cited, the page images were not checked by eye. No patent
clearance is implied.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Bezirksregierung Münster, [permit 500-53.0024/19/4.1.1 for the CDT plant of Evonik Operations GmbH, Marl](https://www.bezreg-muenster.de/system/files/media/document/file/53_gb_re_marl_evonik_operations_gmbh_cyclododecatrien-anlage.pdf), 30 September 2020 (German) | pp. 1–34 of 37 | Public notice, facts only. It shows permitted capacity, not output or that the expansion was built |
| 2 | J. Herwig and others, Evonik Degussa, [US 8,168,841 B2](https://patentimages.storage.googleapis.com/pdfs/US8168841.pdf), 2012 | All columns | Patent, facts only |
| 3 | [US 6,403,851 B1](https://patentimages.storage.googleapis.com/pdfs/US6403851.pdf), Degussa, 2002, catalyst recycle | All columns | As 2 |
| 4 | M. Rapoport and D. L. Sullivan, Du Pont, [US 3,878,258](https://patentimages.storage.googleapis.com/pdfs/US3878258.pdf), 1975 | All columns; Example 1 is the control without iodide, in the table of cols. 7–8 | As 2 |
| 5 | [US 3,655,795](https://patentimages.storage.googleapis.com/pdfs/US3655795.pdf), 1972, Du Pont | Cols. 3–6 | As 2 |
| 6 | [US 4,270,016](https://patentimages.storage.googleapis.com/pdfs/US4270016.pdf), 1981 | All columns | As 2. Example 18 reports more product than butadiene charged, so single yields need care |
| 7 | American Chemistry Council, [Butadiene Product Stewardship Guidance Manual](https://www.americanchemistry.com/Butadiene-Product-Stewardship-Guidance-Manual.pdf), 2019 | Table 1.5, p. 13; pp. 30–36 (printed page numbers) | © ACC, facts only |
| 8 | [US 7,959,766 B2](https://patentimages.storage.googleapis.com/59/31/da/1b5d350db77ad9/US7959766.pdf), BASF, 2011 | All columns | As 2 |
| 9 | Evonik, [press release on the Marl fire](https://publications.evonik.com/en/media/press-releases/corporate/fire-at-the-cdt-plant-on-the-grounds-of-the-marl-chemicals-park-106518.html), 4 April 2012 | Through a fetch summary | © Evonik, facts only |
| 10 | ChemSec, [Evonik controversies](https://chemscore.chemsec.org/app/uploads/2022/11/Evonik-Industries-2022-Controversies-.pdf), 2022 | The one page | Secondary source for the cause; facts only |
| 11 | [US 3,655,794](https://patentimages.storage.googleapis.com/pdfs/US3655794.pdf), Chemische Werke Hüls, 1972 | Cols. 3–4 | As 2 |
| 12 | NIST Chemistry WebBook: [butadiene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106990&Mask=7&Units=SI), [CDT](https://webbook.nist.gov/cgi/cbook.cgi?ID=C706310&Mask=7&Units=SI), [COD](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1552121&Mask=7&Units=SI) | Thermochemical data; the CDT heat capacity through a search summary | Single values with citation. Butadiene: Prosen and co-workers, 1945 and 1951. CDT: Rauh and co-workers, 1973 |
| 13 | NOAA CAMEO Chemicals: [ethylaluminium sesquichloride](https://cameochemicals.noaa.gov/chemical/3374), [titanium tetrachloride](https://cameochemicals.noaa.gov/chemical/1610) | Through a search summary | US Government work |
| 14 | IARC Monographs vol. 60, [4-vinylcyclohexene](https://www.inchem.org/documents/iarc/vol60/m60-08.html), 1994 | Evaluation, through a fetch summary | Facts only |
| 15 | NOAA CAMEO Chemicals, [cyclododecatriene](https://cameochemicals.noaa.gov/chemical/3039) | Through a fetch summary | US Government work |
| 16 | Library files: `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/butadiene-1`, `processes/dodecanedioic-acid-1`, `processes/polybutadiene-1`, `processes/polyamide-12-1` | Relevant parts | CC BY 4.0 |
| 17 | T. Prohaska and others, Standard atomic weights of the elements 2021 (IUPAC Technical Report), *Pure Appl. Chem.* 94 (2022) 573, as tabulated in `scripts/registry.py` (`ATOMIC_WEIGHTS`) | The library's table; the report itself was not opened | Facts only |

Molar masses (g/mol) are *calculated* from the formulas with the IUPAC 2021 abridged standard atomic weights [17]:
CDT 162.276, TiCl4 189.667, EASC as Et3Al2Cl3 247.500, NaCl 58.440, NaOH 39.997, Al(OH)3 78.003, TiO2 79.865,
ethane 30.070, TBC 166.220, CO2 44.009, and chlorine as Cl 35.45.

**Not read or not used**

- Ullmann's, [Cyclododecatriene, Cyclooctadiene, and 4-Vinylcyclohexene](https://doi.org/10.1002/14356007.a08_205.pub3):
  licensed, not opened. No value here comes from it.
- A 2019 journal article on by-products of the technical synthesis
  ([doi:10.1021/acs.joc.9b01633](https://doi.org/10.1021/acs.joc.9b01633)) refused access. It is the best next source on
  the residue. The world capacity seen in its search summary is not used.
- [WO 2009/092682](https://patents.google.com/patent/WO2009092682A2/en), BASF, on CDT distillation, could not be opened. It is
  the best next source for the column section.
- Trade press reports a 2016 closure of INVISTA's C12 unit in Victoria, Texas
  ([Lubes'N'Greases](https://www.lubesngreases.com/lubereport/16_8/plant-closing-threatens-corfree-supplies/)). Its CDT capacity
  was not found.
