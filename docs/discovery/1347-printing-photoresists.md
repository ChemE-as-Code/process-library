# Printing photoresists: positive novolac/DNQ liquid resist

[Issue #1347](https://github.com/ChemE-as-Code/process-library/issues/1347) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

**This brief formulates a resist. It does not coat a substrate.** Purchased cresol novolac resin and
diazonaphthoquinone (DNQ) sensitiser are dissolved in a casting solvent, filtered and packed. The
product leaves as a liquid in a closed container.

Numbers in brackets point to the [sources](#sources). *Calculated* values are derived here,
**ASSUMED** marks our own choices and **OPEN** marks a gap. t is a metric tonne.

## Route screen

| Route | Product leaving the gate | Evidence of commercial scale | Decision |
| --- | --- | --- | --- |
| **Positive novolac/DNQ resist** | Filtered liquid | Sold as a named product [2]. A 4,500 t/a resist project in Xuzhou, China (4,000 t/a panel, 500 t/a semiconductor) entered trial production in November 2024. Its owner lists i-line and g/h-line resists among its products, but not their chemistry or share of capacity [4]. Tonnage for this chemistry alone **OPEN**. | **Selected**: an open recipe exists and the plant steps are physical only. |
| Chemically amplified 248/193 nm resist | Filtered liquid | 300 t/a of KrF and ArF resists at Qianjiang, China, reported in mass production [5] | Not selected. That plant also makes its own monomers and core materials [5], and no open recipe was matched to it. |
| Dry-film photopolymer for circuit boards | Coated film on a roll | 120 million m²/a planned at Changshu, China, for a 2013 start [6]. Current output **OPEN**. | Separate case: film coating and solvent drying, counted in m². |
| Flexographic plates | Photopolymer plate | MacDermid announced a second production line at Wigan, UK, alongside its line at Morristown, USA [7]. Capacity in m²/a and start-up **OPEN**. | Separate case: a solid plate, counted in m². |

Capacities are company statements, partly read in the trade press. None is an audited output.

## Product and functional unit

**Functional unit: 1,000 kg net of accepted liquid resist, packed, at the plant gate.** Container mass
is not included. At about 1 g/cm³, the density given for a comparable resist [3], this is about 1 m³.

| Property | Reference grade | Basis |
| --- | --- | --- |
| Cresol novolac resin | 20.1 wt% | Patent recipe [1, Example 1] |
| DNQ sulfonate ester | 4.3 wt% | Same recipe |
| Coating aid (acrylic copolymer) | 0.4 wt% | Same recipe |
| Propylene glycol methyl ether acetate (PGMEA) | 75.2 wt% | Same recipe |
| Total solids | 24.8 wt% | *Calculated*: 20.1 + 4.3 + 0.4 |
| Sensitiser in the solids | 17.3 wt% | *Calculated*: 4.3 / 24.8 |
| Final filter rating | 0.1 µm absolute | **ASSUMED** for this grade. Merck states it for AZ 5214 E, also a novolac/DNQ resist in PGMEA, with 28.3% solids [8, p. 2] |
| Viscosity, metals and particle count | **OPEN** | No sales specification for this recipe |

The patent calls the recipe a standard formulation. It is a laboratory preparation, not a plant record.
Its three main components fall inside the ranges in the safety data sheet of the commercial resist
S1813: 10–25% resin, 1–10% photoactive compound and 70–80% PGMEA [2, section 3]. That supports the
type of product and does not show that S1813 has this recipe.

## Boundary

**Inside**

1. Receive and test the resin, sensitiser, coating aid and solvent.
2. Charge PGMEA to a closed, stirred tank under nitrogen, add the solids and dissolve them near room
   temperature. Tank type, blanketing and temperature are **ASSUMED**.
3. Test the batch and trim it to the target solids content with PGMEA.
4. Pass it through a coarse filter and then the final sub-micron filter.
5. Fill cleaned containers in a clean area, under light that does not expose the DNQ (**ASSUMED**).
6. Collect tank vents, off-specification liquid, spent filters and flush solvent.

No reaction is intended, so there is no co-product. Merck advises storing its AZ resists at 0–25 °C,
away from light and heat [8, p. 3]. Cooling of the finished stock therefore belongs inside.

**Outside**

| Step | Reason |
| --- | --- |
| Cresol novolac synthesis | A condensation with its own water and monomer removal. The resin is an article of trade. |
| DNQ ester synthesis | A batch fine-chemical route with its own salt and solvent wastes. |
| PGMEA synthesis and purification | A bulk solvent process. |
| Coating, exposure, development and stripping | Done by the customer. The solvent evaporates there, not at this plant. |
| Container manufacture, waste incineration, solvent recovery | Separate services. Their inputs leave this gate as counted waste streams. |

## Screening balance

Masses in kg per functional unit. The recipe is sourced [1]. Both losses are not:

- **Liquid loss: 2% of the blended resist (ASSUMED)**, covering filter and line hold-up, samples and
  first fills. It has the composition of the product and is not reworked.
- **Solvent emission: 1% of the PGMEA charged (ASSUMED)**. This borrows the lower end of the 1–2% that
  EPA gives for solvent lost in well-controlled paint making [9, section 6.4.1]. Paint is an analogue only.

Blended resist = 1,000 / 0.98 = 1,020.4 kg. PGMEA charged = 0.752 × 1,020.4 / 0.99 = 775.1 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| PGMEA | 775.10 | **Packed resist** | **1,000.00** |
| Cresol novolac resin | 205.10 | Liquid resist waste | 20.41 |
| DNQ ester | 43.88 | PGMEA vapour to vent treatment | 7.75 |
| Coating aid | 4.08 | | |
| **Total** | **1,028.16** | **Total** | **1,028.16** |

**Residual: zero by construction.** The liquid waste holds 15.35 kg PGMEA, 4.10 kg resin, 0.88 kg DNQ
ester and 0.08 kg coating aid. Closure tests the arithmetic, not the losses.

### How uncertain are the losses?

| Case (*calculated*) | PGMEA in | Resin in | DNQ ester in | Liquid waste | Vapour |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1% liquid loss, 1% emission | 767.3 | 203.0 | 43.4 | 10.1 | 7.7 |
| **Base: 2% and 1%** | **775.1** | **205.1** | **43.9** | **20.4** | **7.8** |
| 2% liquid loss, 2% emission | 783.0 | 205.1 | 43.9 | 20.4 | 15.7 |
| 5% liquid loss, 1% emission | 799.6 | 211.6 | 45.3 | 52.6 | 8.0 |

**The base emission is probably high for closed tanks.** A resist with 70–80% PGMEA has a calculated
vapour pressure of 3.2 Torr at 20 °C [3]. Treated as pure PGMEA (132.16 g/mol) in an ideal gas, saturated
vapour holds 0.023 kg/m³. Displacing 1 m³ of it twice, once from the tank and once from the containers,
releases only 0.05 kg (*calculated*). Nitrogen purging, open charging and cleaning add to this by an
**OPEN** amount. The 7.75 kg is what enters vent treatment, whose type and removal are also **OPEN**.

**Not in the balance**

- Flush solvent for tanks, lines and filters: **OPEN**. It adds the same mass to purchases and to waste or
  recovery, and could exceed the liquid loss when grades change often.
- Filter cartridges, nitrogen and containers: **OPEN**.
- Electricity for stirring, pumping and clean-area air, and chilled water for storage: **OPEN**. No metered
  value was found. Clean-area air is likely to matter more than mixing, which is a judgement to be tested.

## Library suppliers and gaps

| Feed | Library position | Handover |
| --- | --- | --- |
| PGMEA | **Gap.** `propylene-glycol-methyl-ether-1` stops at the ether and does not cover the acetate. | Esterifying its ether with acetic acid needs at least 529 kg ether and 352 kg acid for 775 kg PGMEA (*calculated*, 1:1 mol, full yield). |
| Cresol novolac | **Gap.** [Phenolic resins #1143](1143-phenolic-resins.md) selects a phenol novolac, which cannot stand in for it. | A low-metal cresol grade is needed. Limits **OPEN**. |
| Formaldehyde for that resin | `formaldehyde-1`, 50 wt% formalin | At the patent's 0.75 mol per mol cresol [1], 205 kg resin needs at least 39 kg formaldehyde (79 kg formalin) and 189 kg cresols and forms 24 kg water (*calculated*, full conversion, end groups ignored). |
| m- and p-Cresol | **Gap.** [Cresols and xylenols #933](933-cresols-xylenols.md) selects 2,6-xylenol instead. | The recipe's resin uses 70:30 p-cresol to m-cresol [1]. |
| DNQ ester | **Gap.** No brief found that covers it. | Made from 2,3,4-trihydroxybenzophenone and a DNQ sulfonyl chloride in the recipe [1]. |
| Coating aid | **Gap.** Proprietary in the recipe [1]. | 4 kg/t. Identity to be replaced by an open equivalent. |

**Solvent isomer.** The 2-methoxy-1-propanol acetate content needs its own limit. The safety data sheet of
AZ 1505 gives below 0.3% in the resist [3, section 3].

**Neighbouring briefs, not repeated here**

- [Semiconductor fabrication #1235](1235-semiconductor-fabrication.md) describes the wafer. Lithography lies
  downstream of its balance, and that is where this resist would be used.
- [Electronic chemicals #963](963-electronic-chemicals.md) covers purified hydrogen peroxide, a different
  wet chemical with a similar filter-and-fill finish.
- [Printing inks #1221](1221-printing-inks.md) covers inks. A resist forms the image pattern and is not the ink.

## Recommendation

**Keep P3 and do not open a process folder yet.** The recipe is good enough for a feed list, but the plant
is a blending and filling operation that depends on purchased feeds, and none of its four direct feeds
has a library process. **PGMEA should come first**: it is three quarters of the product by mass, and
its ether already exists in the library.

Data needed before a folder is opened:

- One producer's batch record: size, cycle time, charged and packed mass, rework and rejects.
- Flush solvent bought, recovered and sent to waste, per batch and per grade change.
- A permit or emission inventory for a resist blending plant. None was found in this search.
- Metered electricity and cooling, with the clean-area air handling shown separately.
- A sales specification with solids, viscosity, metals, particles and filter rating for one grade.
- Commercial tonnage of novolac/DNQ resist, separate from other resist types.

## Sources

Consulted 2026-12-31. Facts and numbers only. No open reuse licence is assumed for any source.

1. [US 5,853,947](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5853947), Example 1,
   column 6: recipe in weight percent, with notes on the resin, sensitiser and coating aid.
2. Rohm and Haas Electronic Materials,
   [safety data sheet, Microposit S1813](https://www.uni-muenster.de/imperia/md/content/mnf/s1813_photoresist_sds.pdf),
   issued 2015-07-22, composition section.
3. EMD Performance Materials,
   [safety data sheet, AZ 1505](https://mfg.unm.edu/become-a-user/files/resists/az_1505_pr_sds.pdf),
   version 3.0, 2014-12-26, section 3 (composition) and physical properties (density, vapour pressure).
4. Tianjin Jiuri New Materials,
   [notice on the Dajing New Materials project](http://en.jiuri.com.cn/news/423.html), 2024-11-19.
5. Yicai Global,
   [report on Dinglong's Qianjiang plant](https://www.yicaiglobal.com/news/chinas-first-full-process-ic-photoresist-plant-by-dinglong-begins-mass-production).
6. Just Auto,
   [report on Asahi Kasei's Changshu dry-film plant](https://www.just-auto.com/news/japan-asahi-kasei-starts-dry-film-plant-build).
7. Packaging Impressions,
   [MacDermid press release on the Wigan line](https://www.packagingimpressions.com/article/macdermid-graphics-solutions-2nd-photopolymer-plate-production-line/).
8. Merck Performance Materials,
   [technical data sheet, AZ 5214 E](https://www.microchemicals.com/dokumente/datenblaetter/tds/merck/en/tds_az_5214e_photoresist.pdf),
   physical properties (p. 2) and handling advice (p. 3).
9. US EPA, [AP-42 section 6.4, Paint and Varnish](https://www.epa.gov/sites/default/files/2020-10/documents/c06s04.pdf),
   section 6.4.1.

**Not reached (OPEN).** Google Patents, Justia and FreePatentsOnline refused our requests, so further resist
recipes and patents on production equipment were not read.

**Title-only lead from the issue:** Kirk-Othmer, *Lithographic Resists*. The chapter was not consulted and
no content from it is used.
