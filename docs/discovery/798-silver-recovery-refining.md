# Silver recovery and refining

**Unreviewed discovery brief for [#798](https://github.com/ChemE-as-Code/process-library/issues/798) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P2. No process ID is reserved. Calculation maturity and review are **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic.

**Reference case: a dedicated silver mine, from delivered ore through cyanide leaching and zinc precipitation to doré, followed by refining to 99.99% silver.** La Encantada in Mexico is the evidence for the ore section (2, 3). The refining section is shared with the other silver routes.

Three findings matter most:

1. **The leach sets the yield.** At the reported 68.5% recovery, 462 kg of silver goes to tailings and slag per tonne refined (*calculated*).
2. **The ore section sets the power demand.** It needs roughly 255–504 MWh per tonne of silver, against about 1 MWh for electrolysis and final melting (*calculated*).
3. **The mine report disagrees with itself on consumption.** Its rates per tonne of ore are about twice what its 2023 annual totals give. Both are shown below.

## Boundary and functional unit

| Decision | Reference case |
| --- | --- |
| Functional unit | 1,000 kg of contained Ag in cast bars or granules at the refinery gate |
| Grade | At least 99.99% Ag, as KGHM specifies (4), so 1,000.1 kg gross (*calculated*). London Good Delivery bars need only 99.9% (5, p. 13). |
| Feed | Delivered ore with **113.55 g/t Ag**, the 2025 average (2) |
| Section A, ore to doré | Crushing, grinding, cyanide leaching, thickening and washing, zinc precipitation, precipitate smelting, tailings filtration |
| Intermediate gate | Doré, 60–85% Ag (3, §17.3.7). **ASSUMED** 75% here. Report results at this gate too, because the mine sells doré. |
| Section B, doré to fine silver | Oxidative upgrading, anode casting, nitrate electrolysis, crystal washing, melting, casting, electrolyte bleed treatment |
| Leaving | Fine silver, filtered tailings, slags, gold-bearing anode mud, treated effluent, furnace and nitrogen oxide off-gas |
| Outside | Mining, the idle tailings roaster (3, §17.3.8), tailings dam operation, transport between sites, gold refining, silver alloys and compounds |

USGS estimates 2025 mine production at 26,000 t of silver worldwide and 6,300 t in Mexico (1). This shows commercial relevance only. No plant found performs both sections: La Encantada stops at doré.

## Route selection

| Route | Feed silver content | Industrial evidence | Decision |
| --- | --- | --- | --- |
| Dedicated silver ore, cyanide leach and zinc precipitation | 113.55 g/t (2) | La Encantada, 1,106,025 t of ore and 2,764,123 oz (about 86 t) of silver in 2025 (2) | **Reference.** It has a public flowsheet, feed grade, recovery and reagent rates, and silver is almost the only paid metal. |
| Copper anode slimes, smelted to doré and parted | 32.7% Ag + Au in one patent example, decopperised (6). KGHM's assay is OPEN. | KGHM Głogów. The company produced 1,298 t of metallic silver in 2022 (7, p. 6). Aurubis Hamburg also refines slimes (8). | Variant. Smelting to doré belongs to [#796](796-selenium-recovery.md); section B takes over from there. |
| Lead bullion, zinc desilvering and cupellation | OPEN | Port Pirie, which sells silver doré (9). Its silver tonnage is OPEN. | Variant. It needs its own lead model. |
| Secondary refining | OPEN. Feeds include photographic film residues, sludges, ash, sweeps, flake and doré (10). | Rochester Silver Works, stated capacity about 30 million oz/a (about 933 t/a) at 99.99% in 2013 (10) | Variant. Calcine and smelt low-grade residues, then use section B. Present status was not checked. |

USGS notes that most silver is a by-product, from lead-zinc, copper and gold mines in that order (1). The reference case is therefore the clearest one to balance, **not** the average supply. A market mix would need all the variants.

## Unit steps and reactions

**Section A** (3, §§17.3.2–17.3.7):

1. Three-stage crushing, then ball milling to a P80 of about 90 µm. Design capacity is 3,400 t/d.
2. Leaching with cyanide and lime in agitated tanks, 50 h and then 22 h.
3. Four-stage counter-current washing. The wash overflow returns to grinding.
4. Clarification, deaeration and zinc dust addition. About 18,000 m³/d of solution at 17 g/t Ag is treated.
5. Drying and induction smelting of the precipitate to doré, and pressure filtration of the tailings.

**Section B:**

1. Oxidative melting to slag off lead, copper and zinc. This step is **ASSUMED** from the assay gap: doré here is 60–85% Ag, while the anodes in the studies compiled by (11, Table 1) hold about 86% to over 99%. KGHM casts anodes of 99% Ag (7, p. 5).
2. Electrolysis in silver nitrate and nitric acid. Rand Refinery reports 30–40 g/L Ag, 10 g/L free acid, 30 °C, 390 A/m² and 2.0 V per cell for vertical cells with 99% Ag anodes (12, p. 635).
3. Washing, induction melting and casting of the silver crystals.
4. Bleeding of the electrolyte. Rand discards it at about 5 g/L Pb and precipitates the silver as chloride for return (12, p. 636).

| Step | Balanced equation |
| --- | --- |
| Leach, native silver | 4 Ag + 8 NaCN + O₂ + 2 H₂O → 4 NaAg(CN)₂ + 4 NaOH |
| Leach, argentite or acanthite | Ag₂S + 4 NaCN ⇌ 2 NaAg(CN)₂ + Na₂S |
| Leach, silver chloride | AgCl + 2 NaCN → NaAg(CN)₂ + NaCl |
| Zinc precipitation | 2 NaAg(CN)₂ + Zn → 2 Ag + Na₂Zn(CN)₄ |
| Upgrading | 2 Pb + O₂ → 2 PbO |
| Anode and cathode | Ag → Ag⁺ + e⁻, then Ag⁺ + e⁻ → Ag |
| Copper contamination | Cu + 2 AgNO₃ → Cu(NO₃)₂ + 2 Ag |
| Acid make-up | 3 Ag + 4 HNO₃ → 3 AgNO₃ + NO + 2 H₂O |
| Bleed treatment | AgNO₃ + NaCl → AgCl + NaNO₃ |

The ore contains silver sulfide, a silver chloride-bromide mineral and electrum, beside much larger amounts of iron oxides, lead, zinc and copper minerals and calcite (3, §13.2.1).

## Screening balance per functional unit

### Splits

| Section | Outlet | Share of section feed Ag | Basis |
| --- | --- | ---: | --- |
| A | Doré | 68.5% | Reported for 2025 (2) |
| A | Undissolved in tailings solids | 30.8% | **ASSUMED** split of the reported 31.5% loss |
| A | Dissolved in tailings moisture | 0.5% | **ASSUMED** |
| A | Smelting slag | 0.2% | **ASSUMED**, net of recycle |
| B | Fine silver | 99.5% | **ASSUMED**. No measured refining yield was found. |
| B | Upgrading slag and dust | 0.3% | **ASSUMED**, net of recycle |
| B | Anode mud | 0.15% | **ASSUMED** |
| B | Treated effluent and bleed residues | 0.05% | **ASSUMED** |

**Check on the recovery.** 1,106,025 t × 113.55 g/t = 125,589 kg Ag fed. 2,764,123 oz × 31.1035 g = 85,974 kg produced. The ratio is 68.46%, which matches the reported 68.5% (*calculated* from 2). Recovery was 67.0% in 2024 and 72.5% in 2023 (2); the technical report gives 66.6% for 2024 (3, Table 13-2).

### Silver, *calculated*

- Doré silver = 1,000 / 0.995 = **1,005.03 kg**
- Ore silver = 1,005.03 / 0.685 = **1,467.19 kg**
- Ore = 1,467.19 kg / 113.55 g/t = **12,921 t**
- Gross doré at 75% Ag = 1,005.03 / 0.75 = **1,340 kg** (1,182–1,675 kg over the 85–60% range)

| Stream | Ag (kg) |
| --- | ---: |
| **In: ore** | **1,467.19** |
| Fine silver | 1,000.00 |
| Tailings, undissolved | 451.89 |
| Tailings, dissolved | 7.34 |
| Smelting slag, section A | 2.93 |
| Upgrading slag and dust, section B | 3.02 |
| Anode mud | 1.51 |
| Effluent and bleed residues | 0.50 |
| **Out** | **1,467.19** |

Overall recovery is 0.685 × 0.995 = 68.16%. One percentage point of leach recovery changes the ore demand by about 190 t.

### Base metals in the doré, *calculated*

The 335.0 kg of non-silver metal in the doré must also leave. With net anodes at 99% Ag, 324.9 kg goes to the upgrading slag and dust, 10.0 kg to electrolyte and anode mud, and 0.1 kg stays in the product. These are metal masses; slag also carries oxygen and flux. The split between lead, copper and zinc is OPEN, and lead in the doré tripled in 2024 (3, §13.11).

If those 10.0 kg were all lead, holding the bath at 5 g/L Pb would bleed 2.0 m³. At 30–40 g/L Ag that carries 60–80 kg Ag. Meeting the 0.50 kg effluent loss above then requires over 99% silver recovery from the bleed, so **bleed treatment is part of the process, not an option**.

## Reagents and utilities

### Section A

Table 17-1 of (3) lists a rate for each consumable and annual totals. Dividing the 2023 totals by the 966,392 t milled that year (2) gives about half the listed rates. All the totals fit the listed rates at one common tonnage, near 489,000 t for 2023. The cause is unknown, so the rate and the total are both kept.

| Item | Listed rate (3) | 2023 total / ore milled (*calculated*) | Per functional unit (*calculated*), low to high |
| --- | ---: | ---: | ---: |
| Electricity | 39 kWh/t | 19.7 kWh/t | 255–504 MWh |
| Fresh water | 0.22 m³/t | 0.111 m³/t | 1,440–2,840 m³ |
| Cyanide | 1.3 kg/t | 0.658 kg/t | 8.5–16.8 t |
| Lime | 1.85 kg/t | 0.936 kg/t | 12.1–23.9 t |
| Steel grinding balls | 0.17 kg/t | 0.086 kg/t | 1.1–2.2 t |
| Flocculant | 35 g/t | 17.7 g/t | 230–450 kg |
| Zinc dust | 1 kg/kg Ag | 0.63 kg/kg Ag | 630–1,005 kg |

- The high figures are the listed rates × 12,921 t. For zinc they use 1,005 kg Ag in doré. The 2023 zinc rate is 53.2 t over 84.6 t of silver (2, 3).
- **Cyanide is not consumed mainly by silver.** Dissolving 1,005 kg Ag takes 913 kg NaCN at 2 mol per mol. The rest goes to other minerals, decomposition and tailings; the split is OPEN. Whether the source counts NaCN or cyanide product is not stated.
- Zinc has a stoichiometric minimum of 305 kg (*calculated*).
- At 17 g/t Ag, the 1,005 kg of silver needs at least 59,000 m³ of pregnant solution (*calculated*), so pumping and clarification deserve their own energy entries.
- Lead nitrate is also dosed at the plant (3, §13.5). Its rate is OPEN.
- Seven natural gas generators on site supply the power (3, §18.6). Generator fuel use is OPEN.

### Section B

| Item | Per functional unit | Basis |
| --- | ---: | --- |
| Electrolysis | 440–760 kWh | Conventional range of 0.44–0.76 kWh/kg (11, abstract). Rand's 2.0 V gives 520–540 kWh at 92–95% current efficiency (*calculated*; efficiency from 11, §3.1). |
| Final induction melting | 365 kWh | *Calculated* from 100 kW for 1.25 h per 342 kg crucible (12, p. 637), at full load |
| Nitric acid, illustrative minimum | 26 kg HNO₃ | *Calculated* if 10.0 kg of copper dissolved from the anodes and the 34 kg of silver it displaces were made up by acid. Bleed and washing add to it. |
| Upgrading fuel, oxygen and flux | **OPEN** | No metered source found |
| Remelting of anode scrap | **OPEN** | Scrap is below 15% at Rand, where it is dissolved in basket cells (12, p. 635). A patent gives up to 30% for vertical cells (13). |
| Chloride, caustic, water and steam | **OPEN** | No metered source found |

## Emissions and safety

- **Cyanide.** Section 17 of (3) describes solution recycle and filtered tailings but no cyanide destruction step. Residual cyanide in the filter cake, hydrogen cyanide to air and the applicable limits are OPEN. Lime keeps the pulp alkaline; loss of pH control releases hydrogen cyanide.
- **Refining in the EU.** The best available techniques conclusions (14) give associated emission levels for precious metals plants: 2–5 mg/Nm³ dust (Table 39), 70–150 mg/Nm³ NOₓ from nitric acid dissolution (Table 40), 50–480 mg/Nm³ SO₂ from doré smelting (Table 41), and at most 0.6 mg/L Ag in direct discharges to water (Table 2). These are permit benchmarks, not measured emissions, and do not apply to the Mexican mine.
- **Silver recovery from residues** of the electrolyte, spent anodes, slags and dusts is listed as a technique there (14, BAT 149). Net losses must be counted after these returns.

## Co-products and allocation

- **Section A has one paid product.** La Encantada produced 137 oz of gold with its silver in 2025 (2), or 0.05 kg per 1,000 kg Ag (*calculated*). Treat doré as a single output under [system model §2](../system-model.md#2-multi-functionality).
- **Section B** yields fine silver. Treat the slags and mud as residues with their treatment burden unless a sale is documented.
- **The slimes variant is multi-output**, with gold, selenium and platinum-group concentrate. Subdivide first, then apply the price-ratio rule. Aurubis applies economic allocation with ten-year average prices (8, p. 4) and keeps its inventory confidential (8, p. 3).

As a boundary check on the slimes variant, Example 2 of (6) charges 323.4 kg Ag + Au, leaving out 13 kg of brick without an assay, and accounts for 321.8 kg, of which 301.8 kg is in doré (*calculated*). Fresh slimes are 859.7 kg, or about 2,850 kg per 1,000 kg of Ag + Au in doré. Silver and gold are not reported separately.

## Boundaries with other briefs

| Neighbour | Hand-over |
| --- | --- |
| [Gold, #791](791-gold-recovery-refining.md) | Gold doré refined by chlorination stays there, **including the silver finishing of its chloride slag**. This brief takes doré in which silver is the main metal and that is parted by nitrate electrolysis. Washed anode mud leaves here as feed for gold refining. That brief takes purchased doré, so the mud must first be melted and assayed. |
| [Selenium, #796](796-selenium-recovery.md) | It owns slimes smelting and selenium scrubbing and ends at doré. In the slimes variant that doré enters section B. Do not count the furnace twice. |
| [Tellurium, #797](797-tellurium-recovery.md) | It starts from copper telluride and takes no silver from here. Silver in that cake is OPEN there. |
| [Primary copper, #777](777-primary-copper-smelting.md) | It sends raw slimes off site. The decopperising leach still has no owner, as #796 also notes. |
| [#1238](https://github.com/ChemE-as-Code/process-library/issues/1238), [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063) | Silver alloys and compounds start from the fine silver made here. Lead smelting and desilvering belong with lead production. Section B overlaps the refining scope of #1238, so a person should assign it to one issue. |

**Library links.** `sodium-cyanide-1`, `hydrated-lime-1` or `lime-1` and `nitric-acid-1` can supply reagents once grade and form match. `cyanide-detoxification-1` treats chemical wastewater, not tailings slurry. `chemicals/chemicals.yaml` has no entry yet for silver, silver nitrate, zinc metal or doré.

## What a Tier 1 entry still needs

1. **A resolved consumption basis for section A.** Ask the operator, or find a second mine, to explain the factor of about two in Table 17-1.
2. **A closed plant silver balance:** tailings solids, tailings moisture, slag and inventory change. Only the total loss is sourced now.
3. **A measured refining yield** with silver in slag, mud, bleed and effluent.
4. **A full doré assay** and evidence for upgrading 60–85% doré, with flux, oxygen and fuel. A named refinery that accepts this doré would replace the assumed link between the sections.
5. **Cyanide speciation and fate:** free and metal-bound cyanide in the cake, evaporation, destruction and permit limits.
6. **Site energy:** generator fuel, and power split between grinding, leaching, pumping, filtration and smelting.
7. **Nitric acid, chloride, water and NOₓ data** from a metered silver electrolysis plant.
8. **For the variants:** slimes assays with silver and gold separated, a lead bullion silver content with zinc use, and a secondary refinery with feed assay and yield.
9. **A property basis** for silver, zinc and copper cyanide complexes in solution.

**Next bounded deliverable:** settle items 1 and 2 for one operating year, then model section A alone to the doré gate. Add section B only when items 3 and 4 have sources.

## Source register

All sources were accessed on 2026-12-28. Facts are restated in our own form. No text, tables or figures are reused.

| # | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | [USGS, Mineral Commodity Summaries 2026, Silver](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-silver.pdf) | Full, 2 pages | US government public domain |
| 2 | [First Majestic, La Encantada](https://www.firstmajestic.com/projects/producing-mines/la-encantada/), production results table | That table and the milling text | Company copyright, facts only |
| 3 | [First Majestic, La Encantada NI 43-101 Technical Report, effective 2025-08-31](https://firstmajestic.com/_resources/reports/FMS_La_Encantada_Technical_Report_2025-08-31.pdf), §§13.2–13.11 and 17, Table 17-1 (p. 164) | Selected passages of those sections, and §18 in part, incl. §18.6 | Company copyright, facts only |
| 4 | [KGHM, Refined silver specification](https://kghm.com/sites/default/files/kghm_refined_silver_en.pdf) | Full, 2 pages, undated | Company copyright, facts only |
| 5 | [LBMA, Good Delivery List Rules 2026](https://cdn.lbma.org.uk/downloads/Publications/2026/Good-Delivery/Good-Delivery-List-Rules-2026-FINAL.pdf) | Silver bar fineness and weight clauses. Page number taken from the issue's literature scan. | Copyright, facts only |
| 6 | [US 4,581,064, Noranda, Treatment of anode slimes in a top blown rotary converter](https://patents.google.com/patent/US4581064A/en), Example 2, Table II | Description and Examples 1–2 | Public patent disclosure, facts only |
| 7 | [KGHM, Management Board's report on activities in 2022](https://kghm.com/sites/default/files/mbs_report_on_activities_in_2022.pdf) | Silver passages, incl. pp. 5–6 | Company copyright, facts only |
| 8 | [Aurubis, Life Cycle Assessment of Silver and Gold](https://aurubis.com/dam/jcr:94d7abdf-f751-4ffc-8fdb-59b7a73a2401/Aurubis_LCA%20Report%20Silver%20and%20Gold%202023.pdf), reference year 2023 | pp. 1–5 | Company copyright, facts only. No impact results are used. |
| 9 | [Nyrstar, Port Pirie fact sheet, 2020](https://www.nyrstar.com/cdn/61d554bf-0805-47bf-bd27-c6f4fdb3e61e/2020-fact-sheet-portpirie.pdf) | p. 1 | Company copyright, facts only |
| 10 | [Surash, Recycle, Refine, Remanufacture, LBMA Alchemist 71, 2013](https://www.lbma.org.uk/alchemist/issue-71/recycle-refine-remanufacture) | Full | Copyright, facts only. The company's own statements. |
| 11 | [Aji, Aromaa and Lundström, Metals 10, 1596 (2020)](https://doi.org/10.3390/met10121596) | Abstract, §§1–3 and Table 1 | CC BY 4.0 |
| 12 | [Fisher, Refining of Gold at the Rand Refinery](https://www.saimm.co.za/Conferences/ExtractiveMetallurgyOfGold/0615-Chapter10.pdf), pp. 631–637 | Silver refining passages. Mid-1980s data. | Copyright, facts only |
| 13 | [US 5,620,586, Silver electrolysis method in Moebius cells](https://patents.google.com/patent/US5620586A/en), background | Description in part | Public patent disclosure, facts only |
| 14 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), best available techniques conclusions for non-ferrous metals, §1.6 and Table 2 | Those parts, in the [INERIS copy](https://aida.ineris.fr/sites/aida/files/documents-bref/NFM_BATC_CELEX_32016D1032_EN_TXT_Corr.pdf) | Official EU text, facts only |

**Leads not used.** The full EU [Non-Ferrous Metals BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041) could not be downloaded; its precious metals chapter should be checked for consumption data. Ullmann's [silver chapter](https://doi.org/10.1002/14356007.a24_107.pub2) is a discovery pointer only: it was not read for this brief and supplies no data.
