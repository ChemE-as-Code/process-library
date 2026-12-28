# Silk reeling (dried cocoons to raw silk)

[Issue #819](https://github.com/ChemE-as-Code/process-library/issues/819) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register.

## Selected product and boundary

**Product.** Reeled raw silk from mulberry cocoons, in skeins, with its natural
gum (sericin) still on the fibre. The trade name in China is white mill silk.
The thread size and quality grade are **OPEN**.

**Functional unit.** 1,000 kg of raw silk at the mill gate, at the weight the
mill reports. Its moisture content is **OPEN**.

| Step | Boundary |
| --- | --- |
| Mulberry growing, silkworm rearing | Out |
| Stifling and drying of fresh cocoons | Out. The feed arrives dried. |
| Mixing, floss stripping and sorting | In. Rejected cocoons leave here. |
| Cooking and reeling | In |
| Re-reeling, skeining, inspection and packing | In. Packaging material is not counted. |
| By-product workshop (pupae and silk waste recovery) | Separate module, reported next to the main balance |
| Boiler and wastewater treatment | Demand and load are reported, the units are linked later |
| Throwing, weaving, degumming, bleaching, dyeing | **Out** |

Weaving starts from raw silk and makes a fabric, so it is a different process.
Degumming removes the sericin that this product keeps. It belongs with textile
wet processing ([#1256](https://github.com/ChemE-as-Code/process-library/issues/1256)).

## Routes

| Route | Role here | Industrial evidence |
| --- | --- | --- |
| Automatic reeling machine | **Reference case** | 76% of China's licensed reeling ends in 2006, or 1,622,800 of 2,131,286 [2, p. 5]. Haibo Silk, Liuzhou, Guangxi: planned mill with six automatic sets and 180 t/a raw silk [1, p. 22]. |
| Multi-end machine | Variant | 20 small reels per basin, fed by hand, with 800–1,000 g per basin in 8 h [3, §10.5]. |
| Charkha and cottage basin | Variant | Small Indian units. A survey paper counted about 35,155 charkha and 25,937 cottage basin ovens, in a text that quotes 1993–94 output [4, §1]. |

A further mill was approved in Shenyang, Liaoning, in September 2025. It is
designed for 90 t/a of raw silk, 9 t/a of floss silk and 135 t/a of pupae [5, p. 1].
The decision does not name the machine type. India made 41,121 t of raw silk in
2024–25, and its government reports support for locally built automatic machines
[6, items 8 and 8.2]. This is the page linked in the issue. It gives no plant data.

**Why automatic reeling.** It is the only route here with a cocoon balance,
water balance and wastewater load from one named mill. That mill's figures are
**design values from a consultation draft of April 2020**, not measurements. Whether
the mill was built and what it achieves are **OPEN**.

| Comparison | Automatic | Multi-end | Charkha or cottage basin |
| --- | --- | --- | --- |
| Reeling bath | 30–45 °C [3, Ch. 6, reeling machine table] | 30–45 °C [3, same table] | Charkha cooks and reels in one basin. Cottage basin cooks separately at 87–96 °C [4, §2]. |
| Cocoons per kg raw silk | 3.0–3.5 kg, dried [1, p. 47] | 11.24 ± 1.52 kg in one laboratory trial [7, Table 2] | **OPEN** |
| Water per tonne raw silk | 800 t [3, §10.4] | 1,000 t [3, §10.4] | **OPEN** |
| Fuel | 7.6 kg pellets per kg raw silk [1, p. 24] | 22–25 kg firewood per kg raw silk [8, §1.9.3] | 1.87 kg paddy husk (charkha) or 1.65 kg tamarind wood (cottage) per kg **cocoon**, cooking oven only [4, Tables 3 and 4] |

These columns do not share a basis. The laboratory trial used multivoltine
cocoons and does not say whether they were weighed fresh or dried. The fuels differ in heating
value. The table shows where data exist and does not rank the routes.

## How the reference mill works

1. **Mix, strip and sort.** Blend cocoon lots, strip the loose outer floss and
   remove cocoons that cannot be reeled [1, p. 27].
2. **Cook.** Soften the sericin so that the thread unwinds. The FAO manual gives
   soaking at 55 °C, steam at about 90–95 °C, cooler permeation near 65 °C, steam cooking,
   adjustment from 98 down to 65 °C, and finishing at 50–60 °C [3, §5.2].
3. **Reel.** Find the thread ends, combine several cocoon threads, and wind them
   on small reels at 70–115 m/min while drying [1, p. 28].
4. **Re-reel and finish.** Wet the small reels, wind the silk onto large
   reels, then inspect, twist into skeins and pack [1, pp. 28–29].

Cooking water is changed after three batches [1, p. 39]. The mill plans 300 days a year with two 8-hour shifts [1, p. 22].

## Cocoon demand (renditta)

Renditta is the mass of cocoons needed per mass of raw silk. It means little
without the cocoon moisture.

- **Reference mill, dried cocoons:** 630 / 180 = **3.50 kg/kg** [1, pp. 24 and 33].
- **Counting only cocoons sent to cooking:** 550.5 / 180 = 3.06 kg/kg.
- **Two other Guangxi mills in the same report:** 3.0 and 3.1 kg/kg [1, p. 47].
- **FAO planning example, fresh bivoltine cocoons:** 353 / 60 = 5.88 kg/kg.
  For multivoltine cocoons it is 540 / 60 = 9.0 kg/kg [3, §10.1].

**Putting the FAO figure on a dried basis.** The manual prints 61–54% moisture
for whole fresh cocoons and 8–12% for dried ones [3, Table 13]. If no solids are lost:

- Lowest: 5.88 × (1 − 0.61) / (1 − 0.08) = 2.49 kg dried cocoons per kg.
- Highest: 5.88 × (1 − 0.54) / (1 − 0.12) = 3.08 kg dried cocoons per kg.

The two comparison mills fall in or near this range. The reference mill needs
14% more than the top of it. Cocoon quality, rejects or a cautious design figure could each explain
this. The report gives neither the moisture nor the shell ratio of its cocoons, so both are **OPEN**.

**Indicative shell share.** Adding all silk and sericin streams in the balance below gives
342.9 t of the 630 t feed, or 54%. The other 46% is pupae and pupal residue.
This is a sum of reported streams, not a measured shell ratio.

## Screening balance

All values are the mill's annual design figures [1, Figure 2.4.2-1, p. 33]
divided by 180 t of raw silk.

**Main process, per 1,000 kg of raw silk**

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Dried cocoons | 3,500.0 | **Raw silk** | **1,000.0** |
| | | Floss from stripping | 102.2 |
| | | Rejected cocoons | 339.4 |
| | | Sericin dissolved in cooking | 61.1 |
| | | Brushing waste from reeling | 209.9 |
| | | Spent cocoons (inner shell with pupa) | 1,777.2 |
| | | Broken thread from re-reeling | 10.0 |
| **Total** | **3,500.0** | **Total** | **3,499.8** |

**Open residual: 0.2 kg**, from rounding in the source figure and in this table.

**By-product workshop, per 1,000 kg of raw silk**

| Product | From spent cocoons, kg | From rejected cocoons, kg | Total, kg |
| --- | ---: | ---: | ---: |
| Pupae | 990.0 | 165.6 | 1,155.6 |
| Floss silk | 325.6 | 100.0 | 425.6 |
| Pupal residue | 373.3 | 66.1 | 439.4 |
| Silk waste from the residue | 88.3 | – | 88.3 |
| Sericin dissolved | – | 7.8 | 7.8 |
| **Total** | **1,777.2** | **339.4** | **2,116.7** |

The rejected-cocoon column adds up to 339.5 kg because each entry is rounded.

**What closure does not show.** The balance has no water term, although cocoons
get wet and are dried again. Several splits are round numbers: rejects are 10.0% of stripped cocoons,
and cooking dissolves 2.0% of the cocoons charged. They look like
design factors, so a small residual is no proof of the yields.

**Conflicts between sources**

- The report's project description promises 90 t/a of pupae [1, p. 22], but its balance gives 208 t/a.
  Per kg of raw silk that is 0.50 against 1.16. The Shenyang mill is designed for 135 / 90 = 1.50 [5, p. 1].
- The report lists 12.4 t/a of dissolved sericin as a by-product for sale [1, p. 45].
  It also says sericin is a main pollutant in the wastewater [1, p. 39]. This brief sends it to **wastewater**.

### Rejected cocoons and silk waste

- **Which cocoons are rejected.** Double, thin-shelled, pierced, stained,
  oily, soft and rotten cocoons are sorted out [1, p. 27].
- **How many.** 339.4 kg per tonne of raw silk, or 9.7% of the cocoons bought.
  The trial in [7, Table 1] found 8.08% defective cocoons, counted as a share of the total number.
- **Split by defect: OPEN.** No source found gives separate masses for
  double and pierced cocoons. This matters because double cocoons can be reeled into a coarse silk
  called doupion [3, §8.1], while pierced ones cannot be reeled [3, Ch. 3].
- **Where they go.** The mill boils them for floss silk and pupae. If a
  buyer takes them unprocessed, the by-product module gets smaller and the main balance does not change.
- **Silk waste.** Stripped floss, brushing waste and broken thread total 322.1 kg.
  The workshop adds 425.6 kg of floss silk and 88.3 kg of recovered waste. Most goes to spun-silk mills.

## Water and wastewater

**Water supplied to each use** [1, Figure 2.4.2-2, p. 34; p. 39]

| Use | m³/a | m³ per tonne raw silk |
| --- | ---: | ---: |
| Cooking | 6,900 | 38.3 |
| Reeling | 63,000 | 350.0 |
| Re-reeling | 1,500 | 8.3 |
| Washing of brushing waste | 300 | 1.7 |
| **Main process** | **71,700** | **398.3** |
| By-product workshop | 2,719 | 15.1 |
| Boiler water softening | 2,820 | 15.7 |
| Staff | 3,240 | 18.0 |
| **Total** | **80,479** | **447.1** |

**Fresh water is not settled.** The report labels all 80,479 m³ as fresh water. It also
returns 69,495 m³ of treated water to the process. If the return replaces fresh water,
the need is 80,479 − 69,495 = 10,984 m³, or 61 m³ per tonne. Use 447 m³ per tonne as
water **supplied**. Net fresh water stays **OPEN**.

**The water figure has a gap.** In: 80,479 m³. Out: 73,194 m³ to treatment and 5,125 m³ lost,
taking staff losses as 3,240 − 2,754 = 486 m³ instead of the 800 m³ drawn.
The difference of **2,160 m³** equals the condensate return,
which the figure draws but does not subtract from the boiler supply.

**How this compares.** All values are per tonne of raw silk.

- Chinese mills in the 2008 survey used about 1,200 m³ on average. Dry regions or
  well-run mills used about 800 m³ [2, p. 25].
- Single mulberry mills in that survey range from 158 to 2,540 m³ [2, pp. 28–30].
  The reference mill's 447 m³ falls inside this range. The wild (tussah) silk mills on p. 31 are left out,
  because they use a different cocoon.
- National guidance from 2021 gives 400–700 m³ of wastewater [9, §4.1.2.1].
- The current discharge standard sets a reference of 800 m³ [10, Table 2].

**Main wastewater: cooking and reeling.** It carries sericin and pupal protein.
The by-product workshop makes far less water with a much higher load.

| Before treatment | Cooking, reeling and re-reeling | By-product workshop |
| --- | ---: | ---: |
| Flow, m³ per tonne raw silk | 376.9 | 12.1 |
| Chemical oxygen demand (COD), mg/L | 177.27 | 10,000 |
| **COD, kg per tonne raw silk** | **66.8** | **120.8** |
| Biochemical oxygen demand (BOD₅), kg per tonne | 19.3 | 48.3 |
| Suspended solids, kg per tonne | 26.6 | 36.3 |
| Ammonia nitrogen, kg per tonne | 5.3 | 0.8 |

Flows and concentrations are from [1, pp. 39–41]. Loads are flow × concentration, for
example 376.9 m³ × 177.27 g/m³ = 66.8 kg. The concentrations are design values that the
report takes from technical guidance and sector data. They agree with the survey, which gives
150–250 mg/L COD for reeling water and 7,000–10,000 mg/L for by-product water [2, pp. 15–16].

- **By-product work carries 64% of the COD in 3% of the water.** The boundary choice
  therefore drives the wastewater result.
- The report's own summary table lists 54.35 t/a of COD [1, p. 46]. Its detailed tables give
  12.03 + 21.75 = 33.78 t/a for these two streams. This brief uses the detailed tables.
- Direct discharge from reeling is limited to 60 mg/L COD in the current standard [10, Table 1].
  New sites have had to comply since 1 September 2026, and existing sites must from 1 January 2028.
- Total nitrogen is **OPEN** for this mill. National guidance gives 40–60 mg/L [9, §4.1.2.1].

## Steam, fuel and electricity

**Steam.** The report contains four figures that do not agree.

| Basis | t/a | t per tonne raw silk |
| --- | ---: | ---: |
| Materials table [1, p. 24]. Equals the 2 t/h boiler at full load for 4,800 h. | 9,600 | 53.3 |
| Daily need of 28.8 t [1, p. 35] × 300 days | 8,640 | 48.0 |
| 1,368 t pellets at 190 kg per tonne of steam [1, p. 35] | 7,200 | 40.0 |
| Water figure [1, p. 34] | 2,400 | 13.3 |

The fuel figure is short because 1,368 t is 250 days at 5.472 t/d, not the stated 300 days.
At 300 days it would be 1,642 t. For screening, use **48 t of steam per tonne of raw silk, with a
range of 40–53 t**. One comparison mill reports 89 t [1, p. 47]. The steam includes
the by-product workshop, and the split is **OPEN**.

**Heat.** At the report's 2.69 GJ per tonne of steam [1, p. 34], 48 t is 129 GJ per tonne of raw silk.
A rough check covers water heating only. It takes supply water at 20 °C, reeling at 40 °C, cooking
at 98 °C and 4.19 MJ per m³ and K (**all ASSUMED**).

- Reeling: 350.0 × 4.19 × 20 = 29.3 GJ.
- Cooking: 38.3 × 4.19 × 78 = 12.5 GJ.
- Together: about 42 GJ, or a third of the steam heat.

Silk drying, re-reeling, by-product drying, evaporation from open basins and losses
must cover the rest. Their shares are **OPEN**.

**Electricity: OPEN.** The report gives two totals that differ by a factor of 30, both in the wrong unit
("KW/a"). Read as kWh, they are:

- 100,000 kWh/a [1, pp. 23–24], or 0.56 kWh per kg of raw silk.
- 3,000,000 kWh/a [1, p. 25], or 16.7 kWh per kg.

A life cycle study that audited one reeling mill in Sichuan reports up to 240 kWh per 100 kg of silk, or
**2.4 kWh/kg**, mainly for cocoon drying and reeling [11, reeling inventory text]. It is
the only openly licensed value found. It includes drying, which is outside this boundary, and is an upper
value. Use it as a placeholder only.

## Chemicals, emissions and safety

- **Main process.** The report adds no chemicals to cooking or reeling water [1, p. 39].
- **By-product workshop.** 6.15 t/a of caustic soda [1, p. 24], or 34.2 kg per tonne of
  raw silk. Another passage names soda ash, hydrogen peroxide and acetic acid without amounts [1, p. 40]. The recipe is **OPEN**.
- **Odour.** Wet pupae rot quickly. The report estimates ammonia and hydrogen sulfide from the workshop
  and the wastewater plant [1, pp. 37–38].
- **Not assessed.** Hot water and steam burns, caustic handling, dust from stripping, allergens and
  hydrogen sulfide in closed tanks.

## Library links

| Need | Library entry | Check before linking |
| --- | --- | --- |
| Steam | `utility-steam-ng-boiler` | It burns natural gas. The reference mill burns biomass pellets. |
| Wastewater | `utility-wwtp`, `wwtp-a2o` | The strong by-product stream has an anaerobic step first in the reference mill. |
| Caustic soda (by-product workshop) | `chlor-alkali-1` | Strength and form are not stated in the report. |
| Nearest fibre process | `viscose-staple-1` | A spun cellulose fibre. Useful for structure, not for data. |
| Nearest brief | [Leather tanning](755-leather-tanning.md) | Another animal raw material with many solid by-products. |

`coverage.yaml` has no entry for silk. Wool ([#820](https://github.com/ChemE-as-Code/process-library/issues/820))
is the other protein fibre on the tracker.

## What this balance does not close

1. **Water in the solids.** Moisture of cocoons, raw silk and every by-product.
2. **Fresh water.** Whether treated water replaces well water, and the 2,160 m³ gap.
3. **Steam.** Four totals, and no split between reeling and by-products.
4. **Electricity.** No reliable value for the reference mill.
5. **Sericin.** 68.9 kg dissolves per tonne of raw silk. No analysis links it to the
   66.8 kg of COD in the reeling water.

A Tier 1 entry also needs:

- A mill in operation, with measured cocoon use, moisture, shell ratio and silk grade.
- Masses of double, pierced and other rejected cocoons.
- A decision on co-products. Pupae outweigh the raw silk, so mass and
  value allocation will give very different results.
- A dataset for dried cocoons. Farming is outside this boundary, so its burden has to come from another dataset.

## Source register

All sources were accessed on 28 December 2026. Facts are restated here, and no table, figure
or text is copied.

| No. | Source | Read | Access and reuse |
| --- | --- | --- | --- |
| 1 | [Environmental impact report, consultation draft, for six new automatic reeling lines at Guangxi Liuzhou Haibo Cocoon and Silk Co.](http://www.liunan.gov.cn/xwzx/tzgg/202101/P020210122388076780419.pdf), Guizhou Xinsen Hongjing Ecological Environment Consulting, April 2020, in Chinese. Published by Liunan District Government, [notice](http://www.liunan.gov.cn/xwzx/tzgg/202101/t20210122_2430113.shtml). Printed page numbers. | Pp. 22–48, and both balance figures as page images | Public consultation document, no open licence found. Facts only. A few later passages name a different county (Luzhai), so parts may come from another report. |
| 2 | [Explanatory notes to the draft discharge standard for the silk reeling industry](https://www.mee.gov.cn/gkml/hbb/bgth/200910/W020080326497385401442.pdf), China Textile Economic Research Center and others, 2008, in Chinese | Pp. 4–31 | Published by the Chinese environment ministry, no open licence found. Facts only. |
| 3 | [Lee Y.-W., Silk Reeling and Testing Manual](https://www.fao.org/4/x2099e/x2099e00.htm), FAO Agricultural Services Bulletin 136, 1999 | Chapters 3–6 and 8–10 in part | FAO copyright. Copying needs permission. Facts only. |
| 4 | [Mande S., Pai B.R., Kishore V.V.N., Study of Stoves Used in Silk Reeling Industry](https://www.fao.org/4/ad378e/AD378E02.htm), in Asia Industrial and Institutional Stove Compendium, FAO, no date read | Sections 1–3 | As source 3 |
| 5 | [Approval decision Shen Huan Shen Zi (2025) No. 73, silk reeling mill, Shenyang](https://sthjj.shenyang.gov.cn/zwgk/fdzdgknr/hjyxpjgs/jsxmhjyxpjwjspjdgg/202509/P020250928399110257831.pdf), Shenyang Ecology and Environment Bureau, 28 September 2025, in Chinese | In full | Administrative decision, no licence statement. Facts only. |
| 6 | [Year End Review 2025 of the Ministry of Textiles](https://www.pib.gov.in/newsite/erelcontent.aspx?lang=2&reg=48&relid=281393), Press Information Bureau, Government of India, 24 December 2025 | Section 8, Silk | Government press release, terms not checked. Facts only. |
| 7 | [Alim A., Hossain M.S., Fabrication of Modern Reeling Machine and It's Impact on Quality and Quantity Raw Silk Production in the Field Level](https://doi.org/10.62275/josep.25.1000019), Journal of Science and Engineering Papers, 2025 | Tables 1 and 2 | States CC BY-SA 4.0, but the page footer says all rights reserved. Facts only. |
| 8 | [CSTRI Technology Descriptor](https://cstri.res.in/wp-content/uploads/2023/08/TechnologyDescriptor.pdf), Central Silk Technological Research Institute, India, uploaded 2023 | §1.9.3 | No open licence found. Facts only. |
| 9 | [HJ 1177-2021, Guideline on available techniques of pollution prevention and control for the textile industry](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/kxxjszn/202106/W020210809521494726861.pdf), Chinese environment ministry, 2021, in Chinese | §4.1 | Government standard, no licence statement. Facts only. |
| 10 | [GB 4287-2026, Discharge standard of water pollutants for the textile industry](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/shjbh/swrwpfbz/202606/W020260630329276425685.pdf), Chinese environment ministry, 2026, in Chinese. Replaces the reeling standard GB 28936-2012. | Foreword, Tables 1 and 2 | As source 9 |
| 11 | [Towards Sustainability in Silk Manufacturing: Environmental Impact Assessment of the Eurasian Value Chain](https://doi.org/10.3390/textiles6020067), Textiles 6 (2026) 67, MDPI, 29 May 2026 | Inventory text for drying and reeling | CC BY 4.0. Its background data come from a licensed database, and none of those values are used. |

[Silk, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a24_095.pub2) is a
discovery pointer only. No encyclopedia or licensed inventory values are used.
