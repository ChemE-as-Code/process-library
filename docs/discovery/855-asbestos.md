# Asbestos from historical chrysotile milling

**Unreviewed discovery brief** for [#855](https://github.com/ChemE-as-Code/process-library/issues/855), P3, under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).

The reference product is **bagged chrysotile fibre in grades 4, 5 and 6** from the historical Woodsreef dry mill in Australia. These grades appear in both the resource inventory and the production appraisal. The latter also lists grade 7, so the exact sales mix is **OPEN** [1, tables 4–5]. Saleability here refers to historical trade.

## Route screen

| Route | Demonstrated scale and evidence | Decision |
| --- | --- | --- |
| Dry crushing, screening and air classification | Commercial production at Woodsreef. The Bureau of Mines modelled 53.6 kt/yr of recoverable fibre [1, tables 4–5, pp. 7, 11, 13–14]. | **Selected** for its reported commercial dry yield. |
| Wet separation | Woodsreef operated a pilot from January 1982. The reported yield was about 6% of ore. Commercial conversion was still prospective in the appraisal [1, pp. 7, 14]. | Pilot throughput **OPEN**. |
| Partly wet milling | Santa Rita, California, used a wet stage in a commercial grade 7 operation. The appraisal modelled 23.2 kt/yr of fibre for the entire property [1, tables 4–5, pp. 11, 14]. | Wet-stage share and throughput **OPEN**. |

The annual figures are averages over remaining deposit life in the appraisal. Measured plant throughput and nameplate capacity for the reference mill are **OPEN** [1, p. 11].

## Mill boundary

**Functional unit** — 1 kg of graded dry fibre at the bagging outlet, excluding packaging mass. **ASSUMED** the aggregate dry yield represents the selected grades together. Individual grade yields are **OPEN**.

- **Inside** — receipt of chrysotile-bearing ore, crushing, drying, staged fibre liberation in crushers or fibreisers, screening, aspiration, grading, dust collection and bagging. This is a physical separation. The equipment sequence represents the documented dry route [1, p. 13][2, pp. 2-4–2-5][3, pp. 3-5–3-6].
- **Outside** — mining, haulage to the mill, bag manufacture, transport to customers, manufacture and use of asbestos-containing goods, and disposal after residues leave the mill.

## Dry solids per functional unit

Woodsreef reported a dry yield of 2.7% by mass of ore [1, pp. 7, 14]. Only this yield is needed to calculate dry ore and combined residue per kg of product.

- **Calculated** dry ore = 1 / 0.027 ≈ 37.04 kg.
- **Calculated** tailings plus collected dust = 37.04 − 1.00 = 36.04 kg.
- **Calculated** dry closure = 37.04 kg in = 1.00 kg product + 36.04 kg combined residue out.

The reported yields and recoveries conflict if both routes treated the same feed and the product was entirely fibre. At about 60% dry recovery [1, p. 14], the dry yield implies a feed grade of 2.7% / 0.60 = 4.5%. The wet pilot's roughly 6% yield [1, pp. 7, 14] would then require about 133% recovery, which is impossible. Conversely, nearly 100% wet recovery [1, p. 14] implies roughly 6% feed grade and 2.7% / 6% ≈ 45% dry recovery.

Table 4 places Woodsreef in recoverable-grade class D (6.0–7.9%) [1, p. 7]. The 2.7% dry yield falls below that range. The class does not establish the feed assay. Feed grade, actual dry recovery, unrecovered fibre per kg of product and product purity remain **OPEN**.

**ASSUMED** all non-product solids enter the combined residue for this screening balance. The tailings/dust split, evaporated water and airborne loss are **OPEN**. The residual cannot establish zero release. Dryer heat (GJ/t fibre) and mill electricity (kWh/t fibre) are both **OPEN**.

The Eden Mills, Vermont, baghouse test reported fibres downstream by both optical and electron microscopy [3, table 3-3]. That observation describes the sampled gas at another mill. A Woodsreef emission factor per kg of product is **OPEN**.

## Regulatory context

For a comparable US surface mineral mill, MSHA covers mineral milling under 30 CFR Part 56, including the asbestos provision in §56.5001(b). The MSHA–OSHA agreement distinguishes milling from downstream manufacturing [4, 5]. This comparison does not assign US jurisdiction to Woodsreef.

Under the US 2024 chrysotile rule, manufacture including import for chlor-alkali diaphragms was prohibited after May 28, 2024. Processing, distribution and commercial use for that application have separate phase-out dates and conditional extensions [6]. This dated example gives no assurance of lawful use or safe operation.

Worker exposure, community risk, control adequacy and waste hazards — **Not assessed.**

## Source register

1. [Anstett and Porter, US Bureau of Mines, IC 9036, *Asbestos Availability—Market Economy Countries*](https://stacks.cdc.gov/view/cdc/206067/cdc_206067_DS1.pdf#page=15). US federal work, public domain in the US. Printed p. 7, table 4 (status, mineral and grades), p. 7 (Woodsreef yields and wet pilot), p. 11 (capacity basis), p. 12, table 5 (annual estimates), pp. 13–14 (milling and recovery).
2. [Research Triangle Institute, *Asbestos Industry Profile*, for EPA](https://www.epa.gov/sites/default/files/2020-07/documents/asbestos_ip.pdf#page=14). Printed pp. 2-4–2-5, §§2.1.1–2.1.3, handling and product boundary. Contractor report, open licence unverified. Qualitative use only.
3. [Research Triangle Institute, *Review of National Emission Standard for Asbestos*, draft for EPA](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100IVG5.TXT). Printed pp. 3-5–3-6 (milling process) and p. 3-8, table 3-3 (mill baghouse tests). Contractor report, open licence unverified. Qualitative use only. An EPA contractor report is not automatically public domain.
4. [Department of Labor, MSHA–OSHA agreement](https://www.osha.gov/laws-regs/mou/1979-03-29), Appendix A, mineral milling and manufacturing. US federal work, public domain in the US.
5. MSHA, [30 CFR §56.1](https://www.ecfr.gov/current/title-30/section-56.1) and [§56.5001(b)](https://www.ecfr.gov/current/title-30/section-56.5001). US federal regulatory text, public domain in the US.
6. EPA, [40 CFR §751.505(a)–(d)](https://www.ecfr.gov/current/title-40/section-751.505), chlor-alkali diaphragms. US federal regulatory text, public domain in the US.
