---
stage: design-brief/v1
issue: 1003
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1003-fluorine-compounds.md
    issue: 1003
    author: claude
  sha256: 36a2195e835be8cd66aa79e1ac5fdf2d16050663e21d8d8a15bb5f41beb4bd7e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and functional unit: 1 t of Na2SiF6 contained in damp crystals at the packing
          station. Recommendation sets the first scale at hydrogen-fluoride-1, about 670 t/a in Library
          links.'
      feeds:
        state: present
        evidence: 'Material balance: per tonne, 4.12 t of by-product acid (20% H2SiF6, 1.5% HF), 2.83
          m3 of brine at 315 kg/m3 NaCl and 1 t of industrial water.'
      product_grade_state:
        state: present
        evidence: 'Product and functional unit: damp centrifuged crystals, 98.5% on dry basis with 12%
          water and 0.5% acid as HCl. The dried grade is an option with its own limits.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: route A, acid from an HF plant precipitated with brine,
          is the reference. B to E are listed, with D (soda ash) as the alternative to compare later.'
      boundary:
        state: present
        evidence: 'Boundary: metering to packing and liquor settling are inside. Acid production, salt
          mining and downstream fluorides are outside. Lime treatment is marked as to be added, and the
          Recommendation takes it into the first version.'
      assumptions:
        state: present
        evidence: 'Material balance and Library links: densities of 1,200 and 1,050 kg/m3 and 330 operating
          days are labelled as assumed. Silica-free feed is discussed under Process outline.'
      comparison:
        state: present
        evidence: 'Checks against the plant''s daily record: 93.0% yield from the consumption table against
          93.2% from the Quhua daily figures, and wash water of 1 against 0.43 t/t.'
      target:
        state: present
        evidence: 'Recommendation: a concept entry for route A at the hydrogen-fluoride-1 scale with lime
          treatment in its first version, routes B and D screened afterwards. Borderline, as no single
          deliverable such as a stream table is named.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 93.0% yield, NaCl excess of 1.05 on H2SiF6 plus HF,
        8,516 kg in against 7,453 kg out, 104 kg of fluorine in the liquor, 598 kg of lime, the daily-record
        checks and 345 MJ of drying heat. The 1,063 kg residual is real and disclosed. In the library,
        0.1196 kg/kg of acid and 2,304.8 kg/h HF give 669 t/a, the 14.4 kg/h of silica is in D-008, and
        phosphoric-acid-1 gives 18,900 t/a.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] the plant history, reaction, 5% salt excess, conditions, vessel sizes,
        product limits, about 6 m3 of liquor and the whole daily record; [3] the 2023 band of 4.0 to under
        5.5 million lb; [4] the by-product acid route and electric drying; [5] the limit near 9% acid;
        [6] 150 kg batches giving about 1.9-2.3 kg; [9] much lower solubility in salt solution; [11] 2.5
        mg/m3. Not seen: the consumption table of [1], absent from the text version read. Unread: [2]
        only a catalogue page; [8] abstract only; [10] and [13] excluded by robots.txt; [12], [14] and
        [15] empty responses; [7] no property values seen.'
    open:
    - 'Sources not read for the claims they carry: the consumption table in [1], absent from the text
      version read (4.12 t acid, 2.83 m3 brine, 1 t water, 12 kWh and 11.0 Nm3 air per tonne, the basis
      of the balance); [2] only a catalogue page (1984 US output and routes); [8] abstract only (solubility);
      [10] and [13] robots.txt (effluent limits, transport class); [12], [14] and [15] empty responses
      (classification, F-gas and POP searches); [7] property values not shown. Needed: a reader who checks
      the table in the page scans of [1] first, then the others.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - 'Sourced balance for effluent treatment: lime excess, sludge, residual fluoride and salt discharge.
      The brief keeps the entry at concept level until this exists.'
    - 'Silica in the acid of hydrogen-fluoride-1, about 170 kg per tonne of product: choose separation
      or added HF when the feed is connected.'
    - Cause of the 1,063 kg/t water residual and of the 7% fluorosilicate loss.
---
# Fluorine compounds: sodium fluorosilicate from by-product fluorosilicic acid

[Issue #1003](https://github.com/ChemE-as-Code/process-library/issues/1003) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model sodium fluorosilicate (Na₂SiF₆), precipitated from by-product fluorosilicic acid with saturated
brine.** A plant next to a 10,000 t/a hydrogen fluoride unit in Zhejiang ran this route from 1995 until at least August
1999, when its patent was filed [1, cover page and p. 2]. One tonne of Na₂SiF₆ takes **4.12 t of 20 wt% acid and 2.83
m³ of brine**, with 12 kWh of electricity [1, p. 3, table].

The library already makes the acid: it leaves `hydrogen-fluoride-1` and `phosphoric-acid-1` as a by-product without a
user in the library.

**The main problem is the effluent, not the energy.** Each tonne of product leaves about 7 t of hydrochloric acid liquor
with roughly 100 kg of dissolved fluorine (*calculated* below). The plant sends it to a treatment station that the
source does not describe.

Numbers in brackets refer to the [source register](#source-register). US patents are cited by column and line, the
Chinese patent by description page. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN**
marks what we could not source. Tonnes are metric.

## Which fluorine compound

The issue covers four encyclopedia records and names no product. Most fluorine products already have their own issue, so
this brief takes one that has none.

| Product | State | Taken here? |
| --- | --- | --- |
| Hydrogen fluoride | `hydrogen-fluoride-1` exists | No |
| Tetrafluoroethylene | `tetrafluoroethylene-1` exists | No |
| Elemental fluorine | [#1002](https://github.com/ChemE-as-Code/process-library/issues/1002) | No |
| Fluoropolymers | [#1004](https://github.com/ChemE-as-Code/process-library/issues/1004) | No |
| Fluorosulfuric acid | [#1005](https://github.com/ChemE-as-Code/process-library/issues/1005) | No |
| Aluminium fluoride, synthetic cryolite | [#1105](https://github.com/ChemE-as-Code/process-library/issues/1105); screening activity `aluminium-fluoride-dry-process` | No |
| NF₃, SF₆, CF₄, C₂F₆ | [#1122](https://github.com/ChemE-as-Code/process-library/issues/1122) | No |
| Fluorinated refrigerants | [#1128](https://github.com/ChemE-as-Code/process-library/issues/1128), [#1343](https://github.com/ChemE-as-Code/process-library/issues/1343) | No |
| Calcium fluoride | [#1292](https://github.com/ChemE-as-Code/process-library/issues/1292) | No |
| Benzotrifluorides | [Brief for #1595](1595-benzotrifluorides.md) | No |
| Ring-fluorinated aromatics | [Brief for #1596](1596-ring-fluorinated-aromatics.md) | No |
| Sodium fluoride, potassium fluoride | No plant balance found in this search | No; possible later candidates |
| **Sodium fluorosilicate** | No issue or entry found; plant balance and national output available | **Yes** |

**Size of the market.** It is a small product, which supports P3.

- US output was 21,622 short tons (19,600 t) in 1984, counted as 100% Na₂SiF₆. Shipments were 19,594 short tons
  (17,800 t) [2, p. 420].
- US manufacture plus imports was 4.0 to under 5.5 million lb in 2023, or 1,800 to 2,500 t [3]. This band is not
  domestic output, and most named sites report only imports.
- World output and present plant capacities are **OPEN**.

## Product and functional unit

**Functional unit: 1 t of Na₂SiF₆ (CAS 16893-85-9) contained in damp centrifuged crystals at the packing station.**

| Property | Damp crystals, as the plant sells them | Dried grade |
| --- | --- | --- |
| Na₂SiF₆, dry basis | 98.5% in the example [1, p. 5]; at least 95% required [1, p. 4] | At least 98.5% first grade, 97.0% standard [1, p. 4] |
| Water | 12% in the example [1, p. 5]; at most 15% allowed [1, p. 4] | At most 0.40% first grade, 0.60% standard [1, p. 4] |
| Free acid as HCl | 0.5% in the example [1, p. 5]; at most 1.0% allowed [1, p. 4] | At most 0.15% first grade, 0.20% standard [1, p. 4] |

The damp grade goes to a nearby glass mosaic maker [1, p. 4]. The dried grade serves the wider market but needs a dryer,
which this plant leaves out [1, pp. 1 and 4]. The dried limits are those of the Chinese standard ZBG 12017-89 as the
patent reports them. The standard was not read.

In the USA, one use of the salt was water fluoridation [2, p. 421]. A
drinking-water grade has its own purity rules, which are **OPEN** here.

## Routes and demonstrated scale

| Route | Reaction | Demonstrated scale |
| --- | --- | --- |
| **A. Acid from an HF plant, with brine (reference)** | H₂SiF₆ + 2 NaCl → Na₂SiF₆ + 2 HCl | **Commercial, with a daily record.** Quhua Fluorochemical, Zhejiang. Built 1993, trial run 1994, normal operation from 1995 to at least the filing in August 1999. It treats 6.7 t/d of acid and packs 1.41 t/d [1, pp. 2, 4 and 5] |
| B. Acid from phosphate plants, with sodium chloride or sulfate | As A, or H₂SiF₆ + Na₂SO₄ → Na₂SiF₆ + H₂SO₄ | **Commercial.** The Chinese environment ministry describes it as the main route for this salt in the phosphate industry [4, pp. 101–102]. Capacity per plant is **OPEN** |
| C. Acid slurry from superphosphate gas, with brine | As A, with silica kept in suspension | Tennessee Corporation patent of 1948. It refers to "ordinary commercial" operation but names no plant or output [5, 3:69–75 and 9:34–38] |
| D. Acid with soda ash or caustic soda | H₂SiF₆ + Na₂CO₃ → Na₂SiF₆ + CO₂ + H₂O | **Commercial in the USA in 1984,** together with brine. The source gives no split between the three salts [2, p. 420] |
| E. Precipitation inside wet phosphoric acid with sodium phosphate | Fluorine and silica leave the acid as Na₂SiF₆ | **Batches of 150 kg of acid,** giving about 1.9 to 2.3 kg of salt [6, 3:9–37 and 4:9–12] |

**Route A is the reference because it is the only one with a plant balance we could read.** Route B is
probably larger: in 1985, 14 US phosphoric acid plants but only two HF plants sold or used by-product acid [2, p. 420].
We found no balance for it. Route D avoids the hydrochloric acid liquor and is the main alternative to compare.

## Process outline

1. Meter fluorosilicic acid into a stirred, rubber-lined steel reactor of 2.88 m³ [1, p. 4].
2. Add saturated brine over 15 minutes. Stirring and reaction take 30 minutes in all [1, p. 5], at atmospheric pressure
   and at 25 °C or above [1, p. 3].
3. Let the slurry settle for 16 hours in two 4.5 m³ thickeners [1, pp. 3 and 4].
4. Centrifuge, wash with water, centrifuge again and pack [1, pp. 3 and 5].
5. Settle the waste liquor and send it to effluent treatment [1, p. 3].

The plant works one day shift [1, p. 4]. The brine metering tank holds 0.839 m³ [1, p. 4], so 3.03 m³ of brine a day
means at least four batches (*calculated*: 3.03 / 0.839 = 3.6).

**Silica decides how clean the acid must be.** Silicon tetrafluoride absorbed in water also forms silica. The HF plant
adds hydrofluoric acid to dissolve it [1, p. 2], which is why the feed carries free HF. The older route keeps the silica
in suspension and lets the heavier crystals settle through it. That works only up to about 9% H₂SiF₆ [5, 8:19–30].

## Boundary

| Zone | Content |
| --- | --- |
| **In** | Fluorosilicic acid at the by-product tank, saturated brine, wash water, compressed air, electricity |
| **Process** | Metering, precipitation, thickening, centrifuging and washing, packing, settling of the waste liquor |
| **Out** | Damp Na₂SiF₆ crystals; acidic chloride and fluoride liquor to treatment |
| **To add before an entry is complete** | Neutralisation and fluoride removal with lime, and disposal of the sludge. No plant data were found |
| **Optional** | Dryer, cooler and dust filter for the dried grade |
| **Outside** | HF or phosphoric acid production, salt mining and brine purification, conversion to sodium fluoride, cryolite or aluminium fluoride, use of the product |

**Library links.**

| Library source | By-product acid | Na₂SiF₆ possible at 93.0% yield, *calculated* |
| --- | --- | ---: |
| `hydrogen-fluoride-1` | 0.1196 kg of 25 wt% solution per kg HF (`lca/results.md`), at 2,304.8 kg/h HF | About 670 t/a in 8,000 h |
| `phosphoric-acid-1` | 46.6 kg H₂SiF₆ per t P₂O₅ (DESIGN.md, D-013), at 1,000 t/d P₂O₅ | About 19,000 t/a in 8,000 h |

The first figure is close to the scale of the Zhejiang plant. That plant makes about 400 t/a if it runs 330 days
(ASSUMED). The library's HF plant leaves 14.4 kg/h of silica in its acid (DESIGN.md, D-008). That is about 170 kg per
tonne of Na₂SiF₆, so the silica needs a separation step or added HF.

## Material balance per tonne of Na₂SiF₆

The basis is the patent's consumption table [1, p. 3]: 4.12 t of acid with 20% H₂SiF₆ and 1.5% HF, 2.83 m³ of brine with
315 kg/m³ NaCl, and 1 t of industrial water. Product quality is taken from the plant example [1, p. 5]. Densities of
1,200 kg/m³ for brine and 1,050 kg/m³ for the liquor are ASSUMED. Molar masses are from [7].

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Acid: H₂SiF₆ | 824 | |
| Acid: HF | 62 | |
| Acid: water | 3,234 | |
| Brine: NaCl | 891 | |
| Brine: water | 2,505 | |
| Industrial water | 1,000 | |
| Product: Na₂SiF₆ | | 1,000 |
| Product: other solids and acid | | 15 |
| Product: water | | 138 |
| Waste liquor, as reported (about 6 m³ [1, p. 4]) | | 6,300 |
| **Total** | **8,516** | **7,453** |
| **Residual, in − out** | | **1,063 (12%)** |

**The residual is open.** By difference the liquor would be 7,362 kg, or 7.0 m³. The gap is close to the 1 t of
industrial water, so part of that water may not reach the liquor. The source also rounds the liquor volume ("about").

**Yield.** 824 / 144.092 = 5.719 kmol of H₂SiF₆ enters and 1,000 / 188.055 = 5.318 kmol of Na₂SiF₆ leaves, a yield of
**93.0%**.

**Salt.** The feed is 891 / 58.443 = 15.25 kmol of NaCl. The patent's stated excess of 5% [1, p. 3] holds only if the
free HF is counted as well: 15.25 / (2 × 5.719 + 3.089) = 1.05. Against H₂SiF₆ alone the excess is 33%.

### Where the elements go

The liquor column is the difference between feed and product, so these lines close by construction and check nothing.
Chlorine and fluorine in the 15 kg of other solids are neglected.

| kmol per t Na₂SiF₆ | In | Product | Liquor |
| --- | ---: | ---: | ---: |
| Si | 5.72 | 5.32 | 0.40 |
| F | 37.40 | 31.91 | 5.49 |
| Na | 15.25 | 10.64 | 4.62 |
| Cl | 15.25 | 0 | 15.25 |

The liquor therefore carries about **104 kg of fluorine per tonne**, 15% of the fluorine fed. That is 15 to 17 g/L in 7.0
to 6 m³.

### Checks against the plant's daily record

The daily record [1, pp. 4–5] is a second data set from the same source: 6.7 t of acid with 15% H₂SiF₆ and 0.5% HF,
3.03 m³ of brine with 317 kg/m³ NaCl, 1.41 t packed, and 9 m³ of liquor with 5.9% HCl.

| Check | Calculation | Result |
| --- | --- | --- |
| Yield | 1,410 × 0.88 × 0.985 = 1,222 kg, against 1,005 / 144.092 × 188.055 = 1,312 kg | 93.2%; agrees with the table |
| Packed mass is damp | Read as dry, 1,410 × 0.985 = 1,389 kg | 106% of theory, so it must be damp |
| Salt excess | 16.43 kmol / (2 × 6.975 + 1.674) kmol | 1.05; agrees |
| Acidity | In: 15.62 kmol, or 570 kg as HCl. Out: 9 × 1,050 × 0.059 + 1,410 × 0.005 = 565 kg | 99% closed at the ASSUMED density; 94 to 104% for 1,000 to 1,100 kg/m³ |
| Wash water | (1,410 + 9 × 1,050) − (6,700 + 3.03 × 1,200) = 524 kg/d | 0.43 t/t, below the 1 t/t in the table |

The acidity check counts all acid protons in the feed. Precipitation replaces H₂SiF₆ by HCl and does not change that
total.

**The lost 7% is of the size that solubility would explain.** It equals 0.057 to 0.067 mol/L in the liquor. A laboratory
study cites a solubility of 0.066 mol/L at 1 mol/L HCl and 0.05 mol/L at 3 mol/L HCl, both at 20 °C [8, p. 24]. Excess
sodium lowers solubility strongly in salt solution [9, 1:34–40], so solid lost with the liquor remains possible. The
split is **OPEN**.

## Energy and utilities per tonne

| Item | Amount | Source |
| --- | ---: | --- |
| Electricity | 12 kWh | [1, p. 3, table] |
| Compressed air, 0.3–0.4 MPa gauge | 11.0 Nm³ | [1, p. 3, table] |
| Industrial water | 1 t | [1, p. 3, table] |
| Steam | None listed for the damp grade | [1, p. 3, table] |
| Effluent treatment | **OPEN** | |
| Heat for the dried grade | About 345 MJ for the water alone, *calculated* below | |

It is not stated whether the 12 kWh covers the compressed air.

**Drying.** Reaching 0.40% water removes 138.4 − 4.1 = 134 kg of water per tonne. Heating that water from 25 °C and
evaporating it at 100 °C takes 2,571 kJ/kg [7], or **345 MJ (96 kWh)**. Heating the crystals and the air, and dryer
losses, come on top and are **OPEN**. Even the water alone needs eight times the plant's electricity use. The Chinese
ministry reports electric furnaces for this drying step [4, p. 131].

If steam is used, put this load on boiler heat before adding it to any other steam load.

## Effluent, emissions and hazards

**Lime demand (*calculated*, stoichiometric).** Full neutralisation, with all dissolved fluorine leaving as CaF₂, takes
8.07 kmol or **598 kg of Ca(OH)₂ per tonne of product**. It forms 215 kg of CaF₂ and 24 kg of SiO₂. About 590 kg of CaCl₂
and 270 kg of NaCl stay dissolved. Real lime excess, sludge moisture and residual fluoride are **OPEN**.

| Item | What is known |
| --- | --- |
| Effluent limit, USA | None specific: the sodium silicofluoride subcategory is reserved in 40 CFR 415 [10, subpart BF]. For comparison, sodium fluoride plants that discharge to public sewers must meet 25 mg/L fluoride as a 30-day average and 50 mg/L on any day [10, § 415.554]. The raw liquor is about 600 to 700 times the 25 mg/L figure |
| Air | The patent states no waste gas and no dust [1, p. 4]. That covers damp crystals only and gives no measurement. The Chinese guidance plans monitoring of fluoride and hydrogen chloride at the reactor vent and of particulates after cooling and packing [4, p. 148]. Quantities are **OPEN** |
| Workplace, USA | 2.5 mg/m³ for fluorides, as F, 8-hour average [11] |
| Classification, EU | Acute toxicity category 3 by mouth, skin and inhalation (H301, H311, H331), index number 009-012-00-0 [12] |
| Transport, USA | UN 2674, division 6.1, packing group III [13] |

**F-gas and POP rules.** A text search for the CAS number, "silic" and "SiF" found nothing in the EU F-gas regulation
[14] or in the consolidated EU POP regulation of 16 December 2026 [15]. Both target other fluorine chemistry. This is a
search result, not a legal assessment.

**Not assessed:** contact of the acid liquor with alkali or metals, release of fluoride gases on heating, exposure during
packing, and corrosion.

## Open points

1. **Effluent treatment.** Reagents, sludge, residual fluoride and salt discharge. This probably decides the footprint.
2. **Water residual** of 1,063 kg per tonne, and the true wash-water need.
3. **Loss of 7% of the feed:** dissolved salt or fine solids.
4. **Silica** in the library's HF by-product acid, and phosphate, sulfate and metals in acid from phosphate plants.
5. **Plant balance for route B,** with capacity. A sodium sulfate variant would give sulfuric acid liquor that a
   phosphoric acid plant might take back; no source for this was found.
6. **Comparison with route D,** which swaps chloride effluent for soda ash and CO₂.
7. **Dryer type, heat use and dust** for the dried grade.
8. **Burden of the acid.** Both library plants now release it burden-free. A paying user would raise the allocation
   question.
9. **Present producers and capacities.** The plant record dates from 1999 or earlier; the plant's status today is unknown.

## Recommendation

**Keep P3.** The product is small, but the entry would be cheap to build and gives the library's by-product acid a use.
Start with route A at the scale of `hydrogen-fluoride-1` and include lime treatment from the first version. Leave the
screening of routes B and D to a second step.

Do not promote the entry beyond concept until the effluent treatment has a sourced balance.

## Source register

All sources were read on 2026-12-29. Only facts and numbers are used, in our own words and tables.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [CN 1286217 A](https://patents.google.com/patent/CN1286217A/zh), production of sodium fluorosilicate from by-product fluorosilicic acid of anhydrous HF, Zhejiang Quhua Fluorochemical Co., filed 30 August 1999, published 7 March 2001. Chinese page scans read; page numbers are those printed on the description | Reference plant, balance, utilities, grades | No open licence found; facts only |
| 2 | US Bureau of Mines, [*Minerals Yearbook 1985*, vol. 1](https://archive.org/details/pub_usgov-minerals-yearbook_1985_1), chapter "Fluorspar", pp. 420–421. Page scans read | US output 1984, routes in use, uses | US federal work, public domain in the USA |
| 3 | US EPA, [2024 Chemical Data Reporting, public CSV files](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), nationally aggregated volumes and manufacture-import tables, CAS 16893-85-9 | US volume 2023 | US federal work, public domain in the USA |
| 4 | Ministry of Ecology and Environment of China, [explanatory note to the draft self-monitoring guideline for fertiliser plants](https://www.mee.gov.cn/xxgk2018/xxgk/xxgk06/201902/W020190213576781684818.pdf), January 2019. Printed page numbers | Route B, vents, electric drying | No open licence found; facts only |
| 5 | L. C. Oakley Jr, Tennessee Corporation, [US 2,447,359](https://patents.google.com/patent/US2447359A/en), 1948. Page scans read | Route C, silica limit | US patent text, typically free of copyright (USPTO terms) |
| 6 | F. Barilli and others, [US 3,607,016](https://patents.google.com/patent/US3607016A/en), 1971. Page scans read | Route E | As 5 |
| 7 | C. Bell and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals): `molecular_weight`; water enthalpy by `iapws95_properties` (IAPWS-95 formulation, not read here) | Molar masses, drying heat | MIT |
| 8 | M. M. Batiha and M. Al-Harahsheh, [*The effect of reaction conditions on the precipitation of sodium hexafluorosilicate produced from waste hexafluorosilicic acid*](https://doi.org/10.2478/v10026-011-0019-4), Polish Journal of Chemical Technology 13(2), 2011, pp. 23–28 | Solubility comparison only; it quotes another study. No balance value | No open licence confirmed; facts only |
| 9 | [US 4,161,511](https://patents.google.com/patent/US4161511A/en), refining of sodium hexafluorosilicate, 1979. Page scan read | Lower solubility in salt solution | As 5 |
| 10 | [40 CFR part 415](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-415), subparts BC and BF | Effluent limits | US federal regulation, public domain |
| 11 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Workplace limit | As 10 |
| 12 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/2025-02-01/eng), consolidated 1 February 2025, Annex VI, Table 3 | Classification | EUR-Lex reuse under Decision 2011/833/EU |
| 13 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), hazardous materials table | Transport class | As 10 |
| 14 | [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/oj/eng) on fluorinated greenhouse gases | Scope search | As 12 |
| 15 | [Regulation (EU) 2019/1021](https://eur-lex.europa.eu/eli/reg/2019/1021/2026-12-16/eng), consolidated 16 December 2026 | Scope search | As 12 |

**Discovery pointers, no value used.** The encyclopedia chapter linked in the issue, the Ullmann and Kirk-Othmer records
on inorganic and organic fluorine compounds, and the life-cycle inventory databases named in the issue comments. The
encyclopedia chapters and the databases were not opened.

**Library data:** `hydrogen-fluoride-1` and `phosphoric-acid-1`, CC BY 4.0, ChemE-as-Code process-library.
