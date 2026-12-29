# Aviation fuels — Jet A-1 from straight-run kerosene

[Issue #859](https://github.com/ChemE-as-Code/process-library/issues/859) · P3 · Parent trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174)

Discovery only. No process ID selected or reserved. Calculation maturity and review **not assessed**.

## Commercial evidence and choice

The saleable target is conventional **Jet A-1 under ASTM D1655** [3]. No synthetic component enters this case, so a SAF blending limit does not apply.

- **Hydrotreating.** KNPC reports commissioning Mina Abdullah U-115 at 39,000 bbl/day for dual-purpose and aviation kerosene [1]. Its design allows straight-run and coker feeds. The rating covers the unit as a whole. Neither sustained output on straight-run feed alone nor certification of that output as Jet A-1 is established.
- **Merox sweetening.** At Shuaiba, KNPC lists kerosene unit 17 with 15,000 bbl/day original design and 20,000 bbl/day maximum operating capacity [2]. This is historical commercial evidence. Oxidising mercaptans to disulfides leaves sulfur in the oil and would miss the benzothiophene used to represent sulfur in the library feed [4].

Recommend **straight-run hydrotreating** to remove that sulfur as H₂S. Keep #859 as the grade and boundary record and coordinate the single refinery model with [#956](https://github.com/ChemE-as-Code/process-library/issues/956).

## Proposed gate and basis

Receive a stripped atmospheric kerosene side cut and make-up hydrogen. Include heating, catalytic treatment, gas separation and recycle, stripping, light-end recovery, drying and quality testing. Count only dry fuel passing the applicable Jet A-1 tests at the unit gate. Divert failing lots to rework. Track naphtha, LPG, sour off-gas and sour water separately at transfer to refinery recovery or treatment systems.

Exclude crude distillation, hydrogen manufacture, downstream sulfur and water treatment, additive packages, finished-product blending and distribution. If the cut needs blending or additives to pass release tests, label the outlet a blendstock and revisit the functional unit.

| Quantity | Proposed basis and evidence |
|---|---|
| Functional unit | 1 t on-spec jet fuel at gate (**ASSUMED** accounting basis) |
| Site and capacity | **ASSUMED** integrated refinery using Mina Abdullah's 39,000 bbl/day feed rating [1] as a scale analogue only |
| Operating time | **ASSUMED** 8,000 h/a for screening, actual availability unknown |
| Feed specification | Johan Sverdrup 180–240 °C cut [4]. **ASSUMED** 0.05 wt% sulfur from the neighbouring 175–230 °C assay interval. Exclude cracked stock. |
| Catalyst | **ASSUMED** fixed-bed sulfided CoMo on alumina, actual unit catalyst unknown |
| Net hydrogen | 0.09395 kg/t jet for the **ASSUMED** sulfur reaction below. Plant make-up remains unknown. |

## Screening mass balance

Use the benzothiophene lump in [4]. **ASSUMED** complete conversion by C₈H₆S + 3 H₂ → C₈H₁₀ + H₂S, with all ethylbenzene recovered as naphtha. Hold the remaining hydrocarbons unchanged. Use rounded molecular masses for transparent arithmetic.

One kmol of feed sulfur requires 32 / 0.0005 = 64,000 kg of cut containing 134 kg benzothiophene. Add 6 kg hydrogen. Recover 63,866 kg jet-range material, 106 kg naphtha and 34 kg H₂S. Multiply each mass by 1,000 / 63,866 for the functional unit.

- In (kg) = 1,002.09814 cut + 0.09395 hydrogen = 1,002.19209.
- Out (kg) = 1,000 jet cut + 1.65973 naphtha + 0.53236 sour gas + 0 LPG + 0 sour water = 1,002.19209.
- Residual = **0 kg** at shown precision. LPG and water are zero by the **ASSUMED** dry, noncracking case with no steam injection. Actual purge, wash water, stripping steam and aromatic saturation need separate data.

Closure tests conservation only. Neither the yield of qualifying fuel nor total hydrogen consumption follows from this reaction alone.

## Library overlap

In `coverage.yaml`, refinery separation, diesel treatment, conversion and synthetic kerosene have distinct scopes. No dedicated Jet A-1 release case was found.

| Entry under `processes/` | Interface or distinction |
|---|---|
| `refinery-distillation-1` | Supplies the straight-run kerosene [4]. Carry its upstream burden once. |
| `hydrotreating-1` | Gas oil to low-sulfur diesel. Reuse the reactor and recycle approach after changing assay and quality constraints. |
| `hydrocracking-1` | Makes a separate kerosene cut from vacuum gas oil. Exclude this potential blending stream. |
| `biodiesel-1` | Soybean oil to methyl esters, outside the petroleum feed chain. |
| `e-fuels-1` | Fischer–Tropsch e-kerosene has a separate carbon and hydrogen supply chain. |
| `methanol-to-gasoline-1` | Research draft targeting gasoline, with no manifest or jet supply link. |

## Evidence still needed

**Tier 1.** Can a single cut pass flash point, freezing point, smoke point, sulfur and thermal stability tests together? Obtain paired assays and release records, measured product splits, make-up hydrogen, steam, fuel, power, cooling, wastewater and emissions per tonne. Document coproduct allocation and treatment interfaces.

**Tier 2.** Obtain catalyst performance versus temperature, pressure and space velocity, aromatic conversion, hydrogen purity and purge, separator conditions and stripper recoveries. Close elemental and energy balances with recycle and check predicted yields and properties against independent operating data.

## Sources and reuse

| Source | Locator and reuse |
|---|---|
| [1] KNPC [Clean Fuels Project](https://www.knpc.com/getmedia/09a27b40-c0da-4c36-829b-f940ad777a15/cfp-booklet.pdf?ext=.pdf#page=14) and [Annual Report 2020/21](https://www.knpc.com/KNPC/media/Reports/Annual%20Reports/English/2020-2021.pdf#page=21) | Booklet p. 14, U-115 feed and products. Report p. 21, Mina Abdullah commissioning list. Public operator documents, facts only. |
| [2] KNPC [Shuaiba sale notice](https://www.knpc.com/KNPC/media/pdf/SHU-Sale-Expression-of-Interest-Teaser-Document.pdf#page=9) | PDF p. 9, capacity schedule sheet 2 of 6, unit 17. Public operator disclosure, facts only. |
| [3] [UK Planning Inspectorate filing, aviation fuel review](https://nsip-documents.planninginspectorate.gov.uk/published-documents/TR020002-003749-Dr%20Philip%20Shotton%20-%20Response%20to%20Deadline%205.pdf#page=132) | PDF p. 132, §3.2, Jet A-1 paragraph. Public filing, grade and standard identifier only. |
| [4] Library `processes/refinery-distillation-1/DESIGN.md` | D-003 kerosene row and SRC-2 assay provenance. Repository design, CC BY 4.0. |
| [ASTM D1655](https://store.astm.org/standards/d1655) | Licence screen only. Excluded the paid specification from data extraction. No acceptance tables used. |
| MarketsandMarkets [Aviation Fuel Market, forecast to 2031](https://www.marketsandmarkets.com/Market-Reports/aviation-fuel-market-231148230.html) | Checked the single-user purchase terms on the landing page. Licensed report excluded entirely. |
