# Aviation fuels — Jet A-1 from straight-run kerosene

[Issue #859](https://github.com/ChemE-as-Code/process-library/issues/859) · P3 · Parent trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174)

Discovery only. No process ID selected or reserved. Calculation maturity and review **not assessed**.

## Commercial evidence and choice

The saleable target is conventional **Jet A-1 under ASTM D1655** [2]. No synthetic component enters this case, so a SAF blending limit does not apply.

- **Hydrotreating.** KNPC lists a design capacity of 39,000 bbl/day for Mina Abdullah U-115, which takes straight-run and coker feeds and produces dual-purpose and aviation kerosene [1]. Commissioning is unverified. Neither sustained output on straight-run feed alone nor certification of that output as Jet A-1 is established.
- **Merox sweetening.** This review found no openly reusable capacity record for a kerosene Merox unit. Oxidising mercaptans to disulfides leaves sulfur in the oil and would miss the benzothiophene used to represent sulfur in the library feed [3].

Recommend **straight-run hydrotreating** to remove that sulfur as H₂S. Keep #859 as the grade and boundary record and coordinate the single refinery model with [#956](https://github.com/ChemE-as-Code/process-library/issues/956).

## Proposed gate and basis

Receive a stripped atmospheric kerosene side cut and make-up hydrogen. Include heating, catalytic treatment, gas separation and recycle, stripping, light-end recovery, drying and quality testing. Count only dry fuel passing the applicable Jet A-1 tests at the unit gate. Divert failing lots to rework. Track naphtha, LPG, sour off-gas and sour water separately at transfer to refinery recovery or treatment systems.

Exclude crude distillation, hydrogen manufacture, downstream sulfur and water treatment, additive packages, finished-product blending and distribution. If the cut needs blending or additives to pass release tests, label the outlet a blendstock and revisit the functional unit.

| Quantity | Proposed basis and evidence |
|---|---|
| Functional unit | 1 t on-spec jet fuel at gate (**ASSUMED** accounting basis) |
| Site and capacity | **ASSUMED** integrated refinery using Mina Abdullah's 39,000 bbl/day design feed capacity [1] as a scale analogue only |
| Operating time | **ASSUMED** 8,000 h/a for screening, actual availability unknown |
| Feed specification | Johan Sverdrup 180–240 °C cut [3]. **ASSUMED** 0.05 wt% sulfur from the neighbouring 175–230 °C assay interval. Exclude cracked stock. |
| Catalyst | **ASSUMED** fixed-bed sulfided CoMo on alumina, actual unit catalyst unknown |
| Net hydrogen | 0.09395 kg/t jet for the **ASSUMED** sulfur reaction below. Plant make-up remains unknown. |

## Screening mass balance

Use the benzothiophene lump in [3]. **ASSUMED** complete conversion by C₈H₆S + 3 H₂ → C₈H₁₀ + H₂S, with all ethylbenzene recovered as naphtha. Hold the remaining hydrocarbons unchanged. Use rounded molecular masses for transparent arithmetic.

One kmol of feed sulfur requires 32 / 0.0005 = 64,000 kg of cut containing 134 kg benzothiophene. Add 6 kg hydrogen. Recover 63,866 kg jet-range material, 106 kg naphtha and 34 kg H₂S. Multiply each mass by 1,000 / 63,866 for the functional unit.

- In (kg) = 1,002.09814 cut + 0.09395 hydrogen = 1,002.19209.
- Out (kg) = 1,000 jet cut + 1.65973 naphtha + 0.53236 sour gas + 0 LPG + 0 sour water = 1,002.19209.
- Residual = **0 kg** at shown precision. LPG and water are zero by the **ASSUMED** dry, noncracking case with no steam injection. Actual purge, wash water, stripping steam and aromatic saturation need separate data.

Closure tests conservation only. Neither the yield of qualifying fuel nor total hydrogen consumption follows from this reaction alone.

## Library overlap

In `coverage.yaml`, refinery separation, diesel treatment, conversion and synthetic kerosene have distinct scopes. No dedicated Jet A-1 release case was found.

| Entry under `processes/` | Interface or distinction |
|---|---|
| `refinery-distillation-1` | Supplies the straight-run kerosene [3]. Carry its upstream burden once. |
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
| [1] KNPC [Clean Fuels Project](https://www.knpc.com/getmedia/09a27b40-c0da-4c36-829b-f940ad777a15/cfp-booklet.pdf?ext=.pdf#page=14) | Booklet p. 14, U-115 design capacity, feeds and products. Public operator booklet, facts only. |
| [2] [ExxonMobil Jet A-1](https://www.exxonmobil.com/en/aviation/products-and-services/products/exxonmobil-jet-a-1) | Opening description, paragraph identifying ASTM D1655 for both Jet A and Jet A-1. Supplier product page, grade and standard identifier only. |
| [3] Library `processes/refinery-distillation-1/DESIGN.md` | D-003 kerosene row and SRC-2 assay provenance. Repository design, CC BY 4.0. |
| [ASTM D1655](https://store.astm.org/standards/d1655) | Licence screen only. Excluded the paid specification from data extraction. No acceptance tables used. |
| MarketsandMarkets [Aviation Fuel Market, forecast to 2031](https://www.marketsandmarkets.com/Market-Reports/aviation-fuel-market-231148230.html) | Checked the single-user purchase terms on the landing page. Licensed report excluded entirely. |
