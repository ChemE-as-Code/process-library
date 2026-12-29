# Chlorosulfuric acid from sulfur trioxide and hydrogen chloride

**Unreviewed discovery brief for [#919](https://github.com/ChemE-as-Code/process-library/issues/919) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** technical chlorosulfuric acid (chlorosulfonic acid, HSO3Cl, CAS 7790-94-5), a bulk liquid with at least 98.0 wt% HSO3Cl.
- **Reference route:** sulfur trioxide is dissolved in circulating product acid and reacted with a small excess of dry hydrogen chloride gas at about 70 °C. The product is not distilled.
- **Main result:** 1 t of product needs **0.685 t of SO3 and 0.327 t of HCl** at the 5% HCl excess of the plant run in (1). The reaction releases about **160 kWh/t** with liquid SO3, or 267 kWh/t with gaseous SO3 (*calculated*).
- **Deployment:** one Chinese works has a unit with a **nameplate capacity of 150,000 t/a**, which its 2024 environmental report lists as in normal operation (2). That is evidence of operation in 2024, not of current production: actual throughput and operating status today are **OPEN**. The reference reactor itself is documented in plant-scale equipment at about 1.7 t/h (1).
- **Recommendation:** worth a small process entry. No library process makes this acid, `p-toluenesulfonyl-chloride-1` buys it through an estimate, and both feeds already exist in the library.

**Why this variant.** All plant evidence found uses the same reaction, SO3 + HCl → HSO3Cl. The variants differ in how gas and liquid meet and which reactant is in excess. The DuPont patent (1) is the only open source found that gives a plant-scale rate, HCl excess, temperature, circulation strength and product analyses together. The large Chinese plant has the better evidence of recent operation, but its public report withholds the process description, equipment and consumption figures as confidential.

## Boundary and product

| Decision | Reference case |
| --- | --- |
| Product | Liquid HSO3Cl in bulk, by tank car or drum. Indian Standard IS 7130:1994 (3) sets at least 98.0 wt% purity, at most 2.0 wt% H2SO4 plus free SO3, 0.5 wt% free HCl and 0.01 wt% iron. |
| Stricter use | Fatty-alcohol sulfation for clear shampoo base: H2SO4 below 1.0 wt%, SO3 below 0.47 wt%, iron below 5 ppm and little pyrosulfuryl chloride (1). |
| Feeds | Liquid SO3, dry HCl gas, a little sulfuric acid |
| Other inputs | Cooling water, electricity, scrubber water or caustic |
| Out | Product acid, scrubbed vent gas, scrubber liquor |
| Inside | SO3 dilution, reaction, acid circulation and cooling, vent scrubbing, dry product storage |
| Outside | Sulfur burning, SO2 oxidation, oleum manufacture and SO3 distillation, HCl manufacture and drying, all sulfonation and sulfation downstream |
| Basis | 1 t of product as sold, steady state |
| Capacity and site | **OPEN**. The patent rate is 13,400 t/a at an **ASSUMED** 8,000 h/a. |

```text
                                     vent: excess HCl, acid vapour
                                                 |
 dry HCl gas ------------------+                 v
                               |          [vent scrubber] <--- water or caustic
 sulfuric acid (small) ----+   |            |         |
                           v   v            v         v
 liquid SO3 --> [mix] --> [stirred       cleaned    scrubber
                  ^        reactor,        gas       liquor
                  |        about 70 C]
                  |            |
                  |            +<---> [acid cooler] ---> heat to cooling water
                  |            |
                  +--recycle---+
                               |
                               v
                     [dry product storage] --> CHLOROSULFURIC ACID, at least 98.0 wt%
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **SO3 dissolved in product acid, HCl gas in slight excess, stirred reactor** | Continuous three-day run in plant-scale equipment at about 3,700 lb/h, or 1.68 t/h (1, col. 7–8, examples 1–18). Site and annual output not stated. | **Reference** |
| **SO3 and HCl in a synthesis unit, then cooling and gas-liquid separation** | Nameplate 150,000 t/a, accepted in 2018 and reported in normal operation in 2024 (2, tables 3.1.1-1 and 4.1.3-1). Actual output and status since then **OPEN**. HCl comes from a neighbouring fluorochemical plant and SO3 from the site's sulfuric acid unit. Reactor type withheld. | Deployment evidence |
| **Gaseous SO3 boiled from oleum, HCl stripped from 31% hydrochloric acid and dried, synthesis tower** | Described as existing production in a 2017 company report (4, p. 15). No capacity for this product. | Variant; shows a feed route from aqueous acid |
| **Gas mixing with 3–15 mol% SO3 excess in cooled pipes, then polishing with HCl in a packed tower** | Patent without rates or an example (5, p. 1–2). It accepts dilute gases, 2–95% SO3 and 15–95% HCl. Excess SO3 is recovered in 95–98% sulfuric acid. | Variant for contact gas |
| **Two towers, hot then cold, with SO3 dissolved in product acid** | The patent says its flowsheet shows a commercial plant and uses converter gas with about 9% SO3 (6, p. 1). No rate. | Historical variant |
| **Venturi mixer and bubble column** | Laboratory apparatus, 2.9 kg/h (7, example) | Variant without plant scale |
| **HCl into oleum, then distillation** | Called the customary route in 1912 (8, p. 1). No rate. | Historical |
| **Sulfuryl chloride and sulfuric acid over mercury** | Batch example only (9, p. 1): 160 parts of acid from 100 parts of sulfuryl chloride | Rejected: no plant found, and mercury |

A second Chinese unit of 20,000 t/a was approved in 2007 and accepted in 2008, but was not producing when its owner reported in connection with a 2021 project (10, section 3). Nameplates alone therefore do not prove operation.

## Reported operation of the reference route

Values are from (1), columns 4–8.

1. **Dilute the SO3.** Mix it into circulating product acid to about 10 wt% SO3, as close to the reactor as possible. This limits pyrosulfuryl chloride (S2O5Cl2), which forms from SO3 and the product.
2. **React.** Sparge HCl gas below the liquid at 105% of the stoichiometric amount. The preferred range is 100–110%. A larger excess only loads the scrubber.
3. **Hold the temperature.** Circulate acid through a cooler. The useful range is 65–80 °C and the run used about 70 °C.
4. **Add a little sulfuric acid.** The patent injects 0.75–1.5 wt% of 93% acid at the reaction point. After three weeks of storage the pyrosulfuryl chloride index was about 0.05, against 0.43–0.52 in two samples made with little or no acid.
5. **Scrub the vent.** The patent shows a scrubber but gives no data for it.

Two limits follow from the chemistry. Above about 100 °C the acid starts to decompose to sulfuric acid and sulfuryl chloride (7, para. 8). Water destroys it violently, giving HCl and H2SO4 (11, table 2). Feeds and storage must be dry.

## Balance per tonne of product

**Sourced from (1):** 0.75 wt% H2SO4 and 0.34 wt% SO3 in the product (examples 14 and 15); HCl at 105% of the amount needed by the SO3 feed; 93% sulfuric acid as the additive.

**ASSUMED:**

- The rest of the product, 98.91 wt%, is HSO3Cl. It also contains the dissolved HCl and pyrosulfuryl chloride, so the true assay is lower.
- All H2SO4 in the product comes from the added 93% acid and from its water, which reacts with SO3.
- No SO3 or product leaves with the vent. The next section estimates what this neglects.
- Molar masses are the registry's: SO3 80.057, HCl 36.458 and HSO3Cl 116.515 g/mol.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| SO3 | 684.8 | HSO3Cl, by difference | 989.1 |
| HCl | 327.4 | H2SO4 in product | 7.5 |
| Sulfuric acid, 93% | 5.7 | SO3 in product | 3.4 |
| | | Unreacted HCl | 18.0 |
| **Total** | **1,018.0** | **Total** | **1,018.0** |

All flows are *calculated*. The totals agree because the flows are derived from the assay; they do not confirm the plant's balance.

- **SO3:** 679.6 kg becomes HSO3Cl, 3.4 kg stays dissolved and 1.8 kg binds the water of the added acid.
- **HCl:** 309.5 kg is bound. The other 18.0 kg goes to the scrubber, less an **OPEN** amount dissolved in the product. Across the 100–110% range the unreacted HCl is 2.4–33.5 kg.
- **Specification check:** H2SO4 plus SO3 is 1.09 wt%, within the 2.0 wt% limit of (3). Free HCl was not reported, so that limit is unchecked.
- **Acid circulation:** diluting the SO3 to 10 wt% takes about 6.2 t of circulating acid per tonne. The flow through the cooler is a separate, **OPEN** figure.

### Vent and scrubber

| Item, per tonne | Value | Status |
| --- | ---: | --- |
| HCl to the scrubber | 18.0 kg | *calculated*, upper bound for this HCl excess |
| If absorbed in water: 33 wt% hydrochloric acid | 54 kg | *calculated*, complete absorption ASSUMED |
| If neutralised: NaOH, as 100% | 19.7 kg | *calculated*, HCl only |
| Product vapour carried by that HCl | about 1–3 kg | estimate, see below |
| Acid mist, SO3, inert gas | OPEN | no source |

The vapour estimate is **ASSUMED** to be an ideal vent saturated at 70 °C and 1 atm. It uses the 45.8 kJ/mol heat of vaporisation in (12) as a constant. Starting from 1.1 mmHg at 25 °C gives 12 mmHg at 70 °C, and starting from the boiling point gives 35 mmHg; both anchors are from (11, table 2). A cooled vent condenser would lower the loss.

**Measured stack at the plant of 150,000 t/a nameplate (2, tables 3.3.1-1 and 3.3.1-3).** The gas passes a dechlorination tower and a caustic tower. On 29 August 2024 it was 1,195 m³/h (standard, dry) with 1.98 mg/m³ HCl and 2.94 mg/m³ sulfuric acid mist. SO2 was below the 3 mg/m³ detection limit. At an **ASSUMED** full load of 18.75 t/h this is 0.13 g HCl and 0.19 g mist per tonne. The load on that day is not reported, so a lower load would raise both figures. The wash liquor goes to wastewater treatment; its salt load is **OPEN**.

### Heat of reaction

Formation enthalpies at 25 °C are from the NBS tables (13): HSO3Cl liquid −601.2, HCl gas −92.307, SO3 gas −395.72 and SO3 liquid −441.04 kJ/mol.

| SO3 feed | Reaction enthalpy | Heat per tonne | At 1.68 t/h |
| --- | ---: | ---: | ---: |
| Liquid | −67.9 kJ/mol | 576 MJ (160 kWh) | 271 kW |
| Gas | −113.2 kJ/mol | 961 MJ (267 kWh) | 453 kW |

These are *calculated* for the main reaction only. Sensible heat, the added sulfuric acid, evaporation and heat losses are not included. At about 70 °C the heat is too cold for useful steam, so the reference sends it to cooling water. With an **ASSUMED** 10 K rise, liquid SO3 needs about 14 t of cooling water per tonne. Electricity for pumps, stirrer and vent fan is **OPEN**.

### What the data do and do not show

- **The sulfuric acid does not close.** The patent lists an acid feed of up to 1.05 wt% for examples 14 and 15. With its water that would leave up to 1.38 wt% H2SO4 in the product, but the analysis shows 0.75. Reaction with pyrosulfuryl chloride, which the acid is meant to remove, may explain part of it. The balance follows the product analysis.
- **The impurity index is not a mass fraction.** The patent reports pyrosulfuryl chloride as a relative infrared value and calls it approximate. It is not entered in the balance.
- **No yield is reported.** The production rate in (1) is itself the stoichiometric rate from the SO3 feed. The SO3 demand above is a floor until vent losses are known.
- **The SO3 state is not stated.** The patent says only "concentrated" SO3. Liquid feed is our choice, because `oleum-1` sells it.
- **The venturi example cannot check the balance.** Its 520 L/h of HCl yields at most 2.7 kg/h of acid if read at 0 °C and 1 atm, below the 2.9 kg/h stated. The gas conditions are not given (7).

## Library overlap

Checked against `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/mappings.yaml` on 29 December 2026.

**No library process makes chlorosulfuric acid, and `coverage.yaml` has no entry for it.** This brief describes a way to close that feed gap; it does not close it.

| Library item | Role | What it means here |
| --- | --- | --- |
| [`p-toluenesulfonyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/p-toluenesulfonyl-chloride-1/DESIGN.md) | Consumer | The only library process that buys the acid: 2.32 kg/kg, or about 2,300 t/a at its 1,000 t/a. |
| `chlorosulfonic-acid` proxy in `lci/mappings.yaml` | Stand-in | Stoichiometric estimate with 0.687 kg SO3 and 0.313 kg HCl per kg. The balance here takes 5% more HCl and practically the same SO3. A library producer would replace it. |
| [`oleum-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oleum-1/DESIGN.md) | SO3 supplier | Sells liquid SO3, 20,000 t/a. All of it would make 29,200 t/a of acid, but `hydrogen-fluoride-1` also draws on it. |
| [`sulfuric-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfuric-acid-1/DESIGN.md) | Additive, upstream | Sells 98.5 wt% acid, not the 93% of the patent. Its SO3 is available only through `oleum-1`. |
| [`mdi-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/mdi-1/DESIGN.md), [`tdi-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tdi-1/DESIGN.md) | HCl gas suppliers | Both export dry HCl gas. The gas of `mdi-1` carries about 740 ppmv chlorobenzene, which this acid can sulfonate, so the tolerable level must be checked. |
| [`hydrogen-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-chloride-1/DESIGN.md) | HCl supplier, wrong state | Sells 33 wt% aqueous acid. Stripping and drying are needed first, as in (4). |
| `chlorosulfonic-acid` in `chemicals/chemicals.yaml` | Registry | Exists with CAS and molar mass. No new chemical is needed for the product. |
| [Sweeteners (#1535)](1535-intense-sweeteners.md) | Possible consumer | The saccharin route starts with chlorosulfonation of toluene. |

The consumer side may shrink. The company in (4) reports making p-toluenesulfonyl chloride from liquid SO3 and toluene instead of excess chlorosulfuric acid.

## Open points

- **OPEN:** actual throughput and current operating status of the 150,000 t/a plant. The report in (2) gives its capacity, its status and stack monitoring in 2024, but no output or load for this unit. One sentence there words the 150,000 t/a as output; the report's introduction and capacity tables give the same figure as capacity, so it is read as nameplate here.
- **OPEN:** SO3 and HCl consumption, power and cooling water of an operating plant. The report in (2) removes them.
- **OPEN:** vent flow, mist, inert gas and scrubber liquor of the reference reactor.
- **OPEN:** free HCl in the product, and whether degassing is needed to meet 0.5 wt%.
- **OPEN:** reactor volume, gas absorption rate and acid flow through the cooler.
- **OPEN:** limits for water and organics in by-product HCl.
- **OPEN:** current world volume. The one public figure found is about 27,000 tons/year used in the United States and Canada in 2000 (11, section 1).
- **OPEN:** property model. Vapour-liquid equilibrium of SO3, HCl and HSO3Cl was not found in open sources.
- **Not assessed:** toxic release on contact with water or moist air, corrosion and materials, SO3 freezing and polymerisation, transport rules.

**Next deliverable:** the 2017 environmental report behind approval 衢环建[2017]9号 for the 150,000 t/a plant, or another permit with feed consumption and a vent balance. With it, a process entry could replace the DuPont HCl excess and the assumed zero losses.

## Source register

US patents were read as page scans, and (7) as the EPO's published text in German. Chinese reports were read in Chinese. Facts are restated in our own words; unless noted, no open licence was established.

1. [US 4,891,196](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4891196), DuPont, filed 1986. Columns 3–9, figure 1 and examples 1–18. Basis of the balance.
2. [Environmental impact report, Zhejiang Juhua sulfuric acid works, liquid SO2 project](https://www.zjshjkj.com/uploadfile/upfiles/20241012134949670a0dfd0dc04.pdf), Zhejiang Environmental Technology, 2024, in Chinese. Sections 3.1 to 3.3, printed pages 52–58, and table 4.1.3-1, printed pages 71–72.
3. [IS 7130:1994](https://law.resource.org/pub/in/bis/S02/is.7130.1994.pdf), Bureau of Indian Standards, table 1. Limits only. A third revision was in draft in 2025 and was not read.
4. [Jiahua Energy, 2017 board report](http://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESH_STOCK/2018/2018-3/2018-03-29/4165715.PDF), in Chinese, process descriptions on pages 15–16. The company's own account.
5. [US 2,377,642](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2377642), Imperial Chemical Industries, 1945. Description.
6. [US 2,311,619](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/2311619), American Cyanamid, 1943. Description.
7. [EP 0 000 173 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0000173NWB1/document.html), Hoechst, 1981. Paragraphs 2–8 for prior practice, 21–22 for the example.
8. [US 1,013,181](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1013181), Klages and Vollberg, 1912. Description of earlier practice.
9. [US 1,554,870](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/1554870), McKee and Salls, 1925. Typical embodiment.
10. [Environmental impact report, Zhejiang Jiesheng sulfuric acid products project](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web2328/site/attach/0/fd8c87d707cb46ef8978e529cb466f2f.pdf), project code of 2021, in Chinese. Section 3, status of existing projects.
11. [Acute Exposure Guideline Levels for chlorosulfonic acid](https://www.epa.gov/sites/default/files/2014-09/documents/chlorosulfonic_acid.pdf), US EPA. Section 1 and table 2, which cite secondary sources.
12. [NIST WebBook, 7790-94-5](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7790945&Mask=4). Heat of vaporisation at 339 K.
13. [NBS tables of chemical thermodynamic properties](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), Wagman et al., 1982. Pages 2-47 (HCl) and 2-60 (HSO3Cl); SO3 on page 2-57, as already used by `oleum-1`.
14. [Ullmann's Chlorosulfuric Acid](https://doi.org/10.1002/14356007.a07_017.pub2) and [Kirk-Othmer's Chlorosulfuric Acid](https://doi.org/10.1002/0471238961.0308121513030415.a01.pub2), licensed discovery pointers only. Not consulted, and no value taken from them.
