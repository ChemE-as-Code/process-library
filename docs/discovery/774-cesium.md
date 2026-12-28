# Caesium formate brine from pollucite

[Issue #774](https://github.com/ChemE-as-Code/process-library/issues/774) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
Unreviewed discovery brief, sources read on 2026-12-28. No process ID, tier or maturity is claimed.

Labels: **ASSUMED** is a screening choice, *calculated* follows from the stated inputs, **OPEN** is
missing. Numbers in brackets refer to the [source register](#source-register).

## Decision

**Reference case: pollucite ore to caesium formate brine by sulfuric acid digestion, lime
neutralisation and conversion with barium formate.** This is the route of the Cesium Products Facility
at the Tanco mine, Bernic Lake, Manitoba. Its steps, ore throughput and output are on public record [1–3].

Four findings matter most:

- **The site is licensed, but it no longer runs steadily on fresh ore.** USGS reports intermittent
  production in 2025 [4, p. 2]. The best plant data are from 2005 to 2011.
- **1 t of brine needs about 6 t of plant-grade ore and leaves about 9.3 t of dry residue**
  (*calculated*, at 80% recovery).
- **Recovery is the main uncertainty.** Patent runs give 80–85% [5, col. 10, lines 7 and 65]. Plant throughput implies about 56%
  (*calculated*).
- **Drilling brine is leased, returned and reprocessed.** A model must not count returned brine as new product.

## Current plant evidence

| Date | Evidence for Tanco | Source |
|---|---|---|
| 2005–2011 | Yearly ore processed and barrels produced | [1, Table 3.3] |
| 2021 | Operator names the steps and a capacity of about 700 barrels per month | [3, slides 10–11] |
| Apr 2023 | Operator reports only a minimal surface stock of pollucite ore and proposes to reprocess old residue | [2, p. 8] |
| Sep 2023 | Province approves the changed circuit and the residue feed | [6] |
| Aug 2024 | Licence 973 R covers a 3,673.8 t/a caesium products facility | [7, p. 1 of the licence] |
| 2025 | Intermittent production from mined ore and stockpiles | [4, p. 2] |
| Jul 2026 | A competing developer says supply appears to be falling as the site turns to waste material | [8] |

**OPEN:** whether the circuit approved in 2023 has been built, the present feed mix, and output in 2025 and 2026.
USGS has no official caesium production data [4, p. 2]. One analyst says Tanco is not producing
[9, December 2025], which contradicts USGS. We follow USGS.

## Boundary and unit basis

| Item | Reference case | Status |
|---|---|---|
| Functional unit | **1 t of newly made caesium formate brine, 80 wt% CsHCOO, density 2.2 g/cm³, at the plant gate** | Strength and density from [3, slides 4 and 24] |
| Caesium in the unit | 597.6 kg Cs, or 633.6 kg as Cs₂O | *Calculated* |
| Feed | Pollucite ore with **13.27% Cs₂O**, the average mined from 1997 to 2010 | [1, p. 18]. The filing says "feedgrade" only; reading it as Cs₂O is **ASSUMED** |
| Inside | Dry grinding, digestion, neutralisation, filtration, formate conversion, finishing, evaporation, filling | [2, 3] |
| Outside | Mining, tantalum and spodumene circuits, making of reagents, leasing, use, return and reprocessing of brine | **ASSUMED** |
| Leaves | Brine, mixed residue to lined cells and dry stack, carbon dioxide, water vapour | [1, p. 37] |

**Intermediate gates:** (1) ground ore; (2) caesium alum, in the 2023 circuit only; (3) neutral caesium
sulfate solution, from which carbonate, hydroxide and sulfate can also be made; (4) dilute formate solution
before evaporation.

Limits for chloride, sulfate, calcium, rubidium and pH in the sold brine are **OPEN**. The patent example
used here had 6,000 ppm Rb and 4,500 ppm Na on dry product [5, col. 10, lines 54 and 56], so the salt is not pure.

## Routes

| Route | Outline | Industrial evidence | Role |
|---|---|---|---|
| **Sulfuric acid, direct neutralisation** | Digest, add lime to the whole slurry, filter off all solids together | Tanco circuit up to 2023 [2, p. 7] | **Reference** |
| Sulfuric acid, alum isolated | Digest, filter hot, cool to 30 °C, filter off the alum, then add lime | Approved for Tanco in 2023 [2, pp. 7–8; 6]. Operation **OPEN** | Variant 1 |
| Alum with carbon roast | Roast the alum with carbon, then leach out the sulfate | Described by USGS [10, PDF p. 7]. No current site found, **OPEN** | Not chosen |
| Hydrochloric or hydrobromic acid | Precipitate a caesium double chloride, or extract the bromides | USGS says hydrobromic acid was not used commercially in the US [10, PDF p. 7]. No current site found for either, **OPEN** | Not chosen |
| Roasting with carbonate and chloride | Roast with a calcium or sodium salt mixture, leach with water | Described in [10, PDF p. 7]. No current site found, **OPEN** | Not chosen |
| Lepidolite and brines | Acid or salt roasting, water leach; caesium follows lithium | Laboratory results in an open review [11, section 2.1]. Named plant **OPEN** | Separate model: lithium is the main product |
| Old plant residue or tailings | Same acid route on 1.6% Cs₂O residue | Approved at Tanco [2, 6]. USGS reports caesium from tailings at Bikita, Zimbabwe, for shipment to China [4, p. 2] | Variant 2 |

The reference is chosen because it is the only route for which we found a named site, a described circuit and
yearly production data. The age of those data is its weakness.

## Process steps

1. **Grinding** to about 200 mesh, dry, in a ball mill [3, slide 10].
2. **Digestion** in 45% sulfuric acid at 100 °C for 3 h, in batches of 50 t of feed heated by direct steam
   [2, pp. 2 and 7]. The patent prefers about 120 °C and 16 h [5, col. 4, lines 45–49].
3. **Neutralisation** with slaked lime, first to pH 4, then to pH 7 [2, p. 7]. Aluminium leaves as hydroxide and
   sulfate as calcium sulfate.
4. **Filtration and washing** on a belt filter. The filing compares 150 m³ of wash water with 10 m³ for the new
   presses [2, p. 7]; per 50 t batch is our reading.
5. **Conversion** of the sulfate with barium formate [3, slide 11].
6. **Finishing** to remove contaminants. The patent polishes with barium hydroxide, then carbonate
   [5, col. 6, lines 49–65].
7. **Evaporation** from 5% to 77%, then adjustment of density and pH and filling [3, slide 11].

Residue is slurried to double-lined cells. The clear liquor returns to the plant and the drained solids are stacked [1, p. 37].

## Reactions

Pollucite is written in its ideal form, CsAlSi₂O₆. Real ore also holds sodium, rubidium, potassium and lithium.

- Digestion: 2 CsAlSi₂O₆ + 4 H₂SO₄ → 2 CsAl(SO₄)₂ + 4 SiO₂ + 4 H₂O
- Other alkalis (M = Na, K, Rb, Li): M₂O + H₂SO₄ → M₂SO₄ + H₂O
- Aluminium removal: 2 CsAl(SO₄)₂ + 3 Ca(OH)₂ + 6 H₂O → Cs₂SO₄ + 2 Al(OH)₃ + 3 CaSO₄·2H₂O
- Excess acid: H₂SO₄ + Ca(OH)₂ → CaSO₄·2H₂O
- Barium formate: BaCO₃ + 2 HCOOH → Ba(HCOO)₂ + CO₂ + H₂O
- Conversion: Cs₂SO₄ + Ba(HCOO)₂ → 2 CsHCOO + BaSO₄

That barium formate is made on site from the carbonate is **ASSUMED**. The site's emission table supports it:
it lists 328.3 t of CO₂ from barium carbonate in 2008 [1, Table 3.12]. That equals 1,472 t of BaCO₃, enough for about 9,490
barrels (*calculated*), against 9,117 reported. The 2009 entry covers only about half of that year's output,
so the check is encouraging, not proof.

The older patent route replaces barium formate by lime and formic acid:
Cs₂SO₄ + 2 HCOOH + Ca(OH)₂ → 2 CsHCOO + CaSO₄·2H₂O. It still needs some barium to remove the last sulfate [5, Example 2, col. 10, lines 34–46].

## Screening balance for 1 t of brine

**Inputs**

- Overall caesium recovery **80%** [5, Example 2, col. 10, line 65], a beaker test.
- Ore: the only full assay we found is a Bernic Lake sample with 28.2% Cs₂O, 19.05% Al₂O₃, 1.41% Na₂O, 0.97% Rb₂O,
  0.67% K₂O and 0.34% Li₂O [12, col. 2, lines 43–51]. Plant ore is modelled as this material diluted with
  inert gangue to 13.27% (**ASSUMED**). Real gangue holds mica and feldspar that may use more acid.
- Acid demand: 1 mol H₂SO₄ per mol of alkali oxide and 3 mol per mol of Al₂O₃ [12, col. 1, lines 68–72].
- Acid charge: 110% of that demand, giving 95.9% extraction [12, Example 17, col. 4, line 14, table]. The same patent
  advises no more than about 10% excess [12, col. 2, lines 21–23]. That run was baked for 4 h at 110–180 °C, not digested
  at 100 °C for 3 h as at the plant, so using its extraction here is **ASSUMED**. The other oxides are taken to dissolve
  to the same extent (**ASSUMED**).
- Lime neutralises all acid not bound as alkali sulfate. The quantity is *calculated* from the acid charge and the
  reactions above, not taken from a patent; the patent's lime charge is used only as a check below. Lesser alkalis and lost caesium leave with the residue as
  sulfates (**ASSUMED**). Barium carbonate and formic acid are stoichiometric.

| In | kg | Out | kg |
|---|---:|---|---:|
| Ore, 13.27% Cs₂O | 5,967.9 | **Brine, 80% CsHCOO** | **1,000.0** |
| Sulfuric acid (100%) | 2,141.9 | Leach residue: silica, gangue, undissolved ore | 4,604.1 |
| Quicklime (100% CaO) | 1,003.5 | Gypsum | 3,080.9 |
| Barium carbonate | 443.6 | Aluminium hydroxide | 785.0 |
| Formic acid (100%) | 206.9 | Barium sulfate | 524.7 |
| Net water | 682.7 | Alkali sulfates, with 161.7 of Cs₂SO₄ | 353.1 |
| | | Carbon dioxide | 98.9 |
| **Total** | **10,446.7** | **Total** | **10,446.7** |

Totals are taken before rounding. Net water is what ends up in the brine and in hydrates, less what the reactions form.
It is found from the hydrogen balance, and the mass balance then closes to 0.0 kg. Water circulating through washing and evaporation is
left out, and so are the finishing chemicals.

**Caesium balance**

| | kg Cs | Share |
|---|---:|---:|
| In ore | 747.0 | 100% |
| To brine | 597.6 | 80.0% |
| Residue, not dissolved | 30.6 | 4.1% |
| Residue, dissolved but not recovered | 118.8 | 15.9% |
| **Difference** | **0.0** | **0.0%** |

The loss to residue is found by difference, so this closure checks arithmetic, not recovery.

### How sure is the recovery?

| Overall recovery | Ore, t | Acid, t | CaO, t | Dry residue, t | Cs₂O in residue |
|---|---:|---:|---:|---:|---:|
| 85% [5, Example 1, col. 10, line 7] | 5.62 | 2.02 | 0.94 | 8.78 | 1.3% |
| **80%, base** | **5.97** | **2.14** | **1.00** | **9.35** | **1.7%** |
| 56%, from plant throughput | 8.53 | 3.06 | 1.43 | 13.48 | 3.7% |

Two plant indicators disagree:

- **Throughput points to about 56%.** From 2005 to July 2011 the plant processed 163,738 t of ore and made 54,678 barrels
  [1, Table 3.3, summed]. At 13.27% Cs₂O and our brine strength this gives 56%, with single years between 47% and 73%
  (*calculated*). Yearly grades, stock changes and the strength of a reported barrel are **OPEN**.
- **The residue points to about 80%.** The operator gives a stockpile average of 1.60% Cs₂O [2, p. 8], close to the
  1.7% calculated for the base case. Whether that figure is on dry solids is **OPEN**.

The first model should therefore carry recovery as a range of 56–85%, not as a single number.

### Other checks

- **Acid.** For the assayed ore, the full stoichiometric demand is 0.693 kg H₂SO₄ per kg (*calculated*). The patent's Bernic Lake run used 433 g of 96% acid
  on 600 g of ore [12, Example 2, col. 3, lines 10–11]: 433 × 0.96 / 600 = 0.693 kg/kg. At 110% the balance uses 0.763 kg/kg.
- **Lime.** The balance uses 0.36 kg CaO per kg of undiluted ore. The beaker test on 444 g of ore [5, Example 2, col. 10,
  line 16] used 150 g of CaO to neutralise the slurry [5, col. 10, lines 27–29], or 0.34 kg/kg. Another 20 g and 2 g went
  into the formate and magnesium steps [5, col. 10, lines 35–39], which makes 172 g or 0.39 kg/kg in all. The match is only rough:
  the test began with 310 ml of 98% acid [5, col. 10, line 18], which the patent calls about 82% excess for the same
  charge [5, Example 1, col. 9, lines 22–26], and most of the unused acid was decanted before liming [5, col. 10, lines 23–24].
- **Acid recycle.** The plant digests in excess acid. In the 2023 circuit two thirds of the separated acid
  returns and one third is neutralised [2, p. 8]. Fresh acid per batch is **OPEN**, so 2.14 t is an estimate,
  not a plant figure.

### Water and energy

- **Evaporation:** 5% to 80% salt removes **15.0 t of water per tonne of brine** (*calculated*). In a single
  effect this is about 34 GJ of latent heat: 15.0 t × 2,256.5 kJ/kg = 33.9 GJ. The latent heat is that of pure saturated water at
  101.325 kPa and 99.97 °C, *calculated* with IAPWS-95 [15]. **ASSUMED:** evaporation at atmospheric pressure, with the
  boiling point rise of the brine, the heat to warm the feed, and heat losses all left out. The plant's evaporator
  pressure, number of effects and steam use are **OPEN**.
- **Fuel, upper limit:** all propane burned on site in 2008 released 7,288 t of CO₂ [1, Table 3.12], or 2.3 t per
  tonne of brine made (*calculated*). It also heated buildings and mine air and dried other products, so the caesium plant's share is
  lower. It is **OPEN**.
- **Electricity**, and fresh water per tonne of brine: **OPEN**.

## Variants

1. **Alum isolated.** The products and residues stay the same [2, p. 12]. Wash water falls to under a tenth, and less caesium is lost
   because the ore solids leave before lime is added [2, p. 7]. The new overall recovery is not stated (**OPEN**).
2. **Residue as feed.** The operator plans to recover 75% of the caesium from residue at 1.6% Cs₂O [2, p. v], with 35% acid
   [2, p. 7]. One tonne of brine then needs about **53 t of residue** (*calculated*). This may be the present feed, but it is a
   different process for an inventory: the burden of the first pass has to be settled first.
3. **Other salts.** Carbonate and nitrate crystals from caesium hydroxide were planned at 40 t/a each
   [13, EAP 2021]. They branch off after gate 3.

## Notes for an inventory

- **New brine against returned brine.** USGS estimates 11,000 t of formate in use, with 5% lost and replaced each year [4, p. 2],
  or 550 t/a. It also says nearly 85% of the brine is recovered for reprocessing [4, p. 1]. The two figures may have
  different bases; do not combine them.
- **Residue is the largest output.** The operator regards it as a future resource [1, section 3.21.2]. Waste or stock is a
  decision for the method, not a fact to assume.
- **Rubidium** goes partly to the brine and partly to the residue. It earns no credit here. See #1232.
- **Library links:** `sulfuric-acid-1`, `lime-1`, `hydrated-lime-1` and `formic-acid-1` can supply reagents. The library has
  no barium carbonate process.
- **Hazards to carry forward:** hot sulfuric acid with abrasive solids, formic acid, soluble barium salts, and carbon dioxide
  released when barium carbonate dissolves. This is a pointer, not a hazard review.

## Open points

1. Present status of the site: circuit in use, feed mix and output since 2024.
2. Plant caesium recovery, with ore grade and barrel strength for the same year.
3. Full assay of plant-grade ore, including the acid demand of its gangue.
4. Fresh acid, lime, barium carbonate and formic acid per batch.
5. Finishing steps and the product data sheet.
6. Steam, electricity and evaporator arrangement.
7. Residue: moisture, leachable barium and caesium, and long-term fate.
8. A named plant, or none, for the hydrochloric, roasting and lepidolite routes.

**Next deliverable:** a block flow diagram with a stream table for steps 2–7 of the reference case, closing Cs, S, Ca and Ba at
56% and 80% recovery. Points 2 and 4 should be put to the operator or searched in the annual reports that licence 973 R requires. No
process folder before that has been reviewed.

## Source register

Only facts and numbers are restated, in our own form. No text, table or figure was copied. All sources were accessed on 2026-12-28.
"Single facts" marks sources without an open licence.

| No. | Source | Read | Reuse terms |
|---:|---|---|---|
| 1 | Tanco (2011), [Notice of Alteration 19, chapter 3](https://www.gov.mb.ca/sd/eal/registries/1906.2tanco/noa_19_chapter_3.pdf), Manitoba public registry | Sections 3.3, 3.6, 3.9, 3.10, 3.21; Tables 3.3, 3.12, 3.13 | Public filing, no open licence found. Single facts |
| 2 | Tanco (2023), [Cesium Processing Facility Residue Reprocessing Project](https://www.gov.mb.ca/sd/eal/registries/1906.2tanco/cesium_reprocessing_noa.pdf) | pp. v, 1–14 | As 1 |
| 3 | Howard, Sinomine Specialty Fluids (2021), [Pollucite and cesium formate fluids](https://imformed.com/wp-content/uploads/2021/05/HOWARD-Oilfield-Minerals-Forum-2021-IMFORMED-web.pdf) | Slides 2–4, 10–11, 19–24 | All rights reserved assumed. Single facts |
| 4 | USGS (2026), [Mineral Commodity Summaries, Cesium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-cesium.pdf) | Both pages | US public domain. Estimates |
| 5 | [US 6,015,535](https://patents.google.com/patent/US6015535A/en), Cabot, 2000 | Cols. 3–10, Examples 1 and 2; lines counted on page images | US patent. Beaker tests, not plant data |
| 6 | Manitoba (20 Sep 2023), [approval of the reprocessing project](https://www.gov.mb.ca/sd/eal/registries/1906.2tanco/20230831tanco_cesium_reprocessing.pdf) | In full | No open licence found. Single facts |
| 7 | Manitoba (27 Aug 2024), [Environment Act Licence 973 R](https://www.gov.mb.ca/sd/eal/registries/1906.5/973r.pdf) | Cover letter, first page, reporting clauses | As 6 |
| 8 | Power Metals (22 Jul 2026), [press release](https://powermetalscorp.com/wp-content/uploads/2026/07/PWM-Press-Release-22072026.pdf) | p. 1 | All rights reserved. **Interested party**, status claim only |
| 9 | Hallgarten + Company (Dec 2025), [Cesium review](https://hallgartenco.com/wp-content/uploads/2025/12/Cesium_Review_December2025.pdf) | Passages on Tanco | All rights reserved. Opinion, status claim only |
| 10 | USGS (2004), [Mineral Commodity Profiles: Cesium, Open-File Report 2004-1432](https://pubs.usgs.gov/of/2004/1432/2004-1432.pdf) | PDF p. 7 | US public domain |
| 11 | Niu et al. (2025), [Extraction of Rubidium and Cesium from a Variety of Resources](https://doi.org/10.3390/ma18143378), Materials 18, 3378 | Section 2.1 | CC BY 4.0 |
| 12 | [US 3,112,169](https://patents.google.com/patent/US3112169A/en), San Antonio Chemicals, 1963 | In full, on page images | US patent, expired. Laboratory tests |
| 13 | Tanco (2021), [Environment Act Proposal](https://www.gov.mb.ca/sd/eal/registries/1906.4/eap.pdf) | Crystals project, summary and Table 3 | As 1 |
| 14 | Ullmann's, [Cesium and Cesium Compounds](https://doi.org/10.1002/14356007.a06_153.pub2) | Not read here, scope note in #774 only | Licensed. Discovery pointer, no data used |
| 15 | IAPWS, [R6-95(2018)](https://iapws.org/technical-guidance/release/IAPWS-95), the IAPWS-95 formulation for water; underlying work [Wagner and Pruß (2002)](https://doi.org/10.1063/1.1461829) | Neither text read here. One value computed with the open-source package `chemicals` 1.5.2 (MIT), module `iapws`, as the difference of saturated vapour and liquid enthalpy | Single fact |
