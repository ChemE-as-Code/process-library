# Potassium sulfate (sulfate of potash)

Discovery brief for [#1670](https://github.com/ChemE-as-Code/process-library/issues/1670).
No process ID reserved. Calculation maturity and review are not assessed.
Acceptance remains with the reviewer.

## Route choice and boundary

Use **Mannheim** as the reference for granular fertiliser. It connects two existing
feed suppliers and allows a first balance without assuming a brine composition or
a crystallisation yield. The choice depends on finding a local outlet for acid.
Capacity, operating hours, geography and feed origins remain open.

Start at delivery of solid KCl and liquid sulfuric acid. Include metering,
indirectly fired furnace conversion, solids cooling, crushing, drying as needed,
dry compaction, granule sizing and fines return. Cool and clean the process gas,
absorb HCl in water with cooling and scrub the tail gas. End at dried, granulated
K2SO4 and aqueous hydrochloric acid at the plant gate. Account separately for
fuel, air, power, water, flue gas, vents, collected dust and liquid purges.
Exclude mining, acid manufacture, distribution and field use.

The wet variants replace the furnace and absorption train with dissolution,
staged crystallisation, filtration, washing and mother-liquor recycle with purge.
Retain drying and finishing. Export chloride liquor at the same gate.

| Route | Feed and chloride outlet | Energy evidence and site constraints |
| --- | --- | --- |
| Mannheim | KCl and H2SO4 yield HCl gas for absorption | The patent background below confirms high-temperature conversion. Specific furnace fuel remains open. Check fuel supply and acid demand together. |
| Schoenite | KCl and kieserite or epsomite yield MgCl2 brine | Heating and cooling depend on hydrate and liquor recycle. Evaporation duty is open. Check mineral access and a permitted brine destination. |
| Glaserite | KCl and sodium sulfate yield NaCl liquor | Evaporative crystallisation is documented below. Duty is open and depends on feed dilution and whether local climate and land permit solar concentration. Check salt recovery or purge disposal. |

Calculated stoichiometric limits, with water of solution omitted where unchanged:

- Mannheim via potassium bisulfate. KCl + H2SO4 → KHSO4 + HCl, then KHSO4 + KCl → K2SO4 + HCl. Net 2 KCl + H2SO4 → K2SO4 + 2 HCl.
- Schoenite formation on an anhydrous salt basis. 2 KCl + 2 MgSO4 + 6 H2O → K2Mg(SO4)2·6H2O + MgCl2.
  Conversion with more KCl gives K2Mg(SO4)2·6H2O + 2 KCl → 2 K2SO4 + MgCl2 + 6 H2O.
  Net 2 KCl + MgSO4·nH2O → K2SO4 + MgCl2 + n H2O (ASSUMED hydrate cases n = 1 for kieserite and 7 for epsomite).
- Glaserite formation. 3 KCl + 2 Na2SO4 → K3Na(SO4)2 + 3 NaCl.
  Then K3Na(SO4)2 + KCl → 2 K2SO4 + NaCl. Net 2 KCl + Na2SO4 → K2SO4 + 2 NaCl.

## Mannheim material check

ASSUMED screening targets per tonne of dry granules are at least 50 wt% K2O
equivalent and 17 wt% S, with at most 1 wt% residual Cl. Count potassium in
residual KCl too. Moisture tolerance, free acidity, granule size and strength
await a buyer specification.

ASSUMED rounded atomic masses in kg/kmol are K 39.10, Cl 35.45, S 32.06,
O 16 and H 1.008. All results below are calculated. The ideal case uses pure
feeds and complete conversion. The sensitivity case assumes 98 wt% KCl
(balance dry inert free of K, S and Cl), 98 wt% H2SO4 (balance water) and
99% KCl conversion. In both cases assume acid limits reaction and reacts
completely, no side reactions or losses, no reactant recycle and complete
retention of inert and excess KCl in the granules. Assume all water ends up
in acid solution at two kg water per kg HCl. This check excludes combustion
and circulating utilities.

For KCl mass fraction p, acid fraction a and KCl conversion x, calculate
N kmol K2SO4 from the dry solids sum. Each kmol leaves 174.26 kg sulfate
plus the delivered potash less 149.10 kg reacted KCl.

- N = 1000 / [174.26 + 149.10 (1/(px) − 1)].
- Potash F = 149.10 N/(px), acid feed A = 98.076 N/a, HCl gas G = 72.916 N.
- Fresh water W = 2G − A(1 − a). Acid solution exported = 3G.

| Calculated quantity (kg per t granules unless indicated) | Ideal | Sensitivity |
| --- | ---: | ---: |
| N (kmol) | 5.7386 | 5.5916 |
| F | 855.618 | 859.315 |
| A | 562.814 | 559.594 |
| W | 836.865 | 804.242 |
| K2SO4 | 1000.000 | 974.392 |
| Residual KCl, Fp(1 − x) | 0 | 8.421 |
| Inert, F(1 − p) | 0 | 17.186 |
| G within acid output | 418.432 | 407.717 |
| Total in F + A + W / out 1000 + 3G | 2255.297 / 2255.297 | 2223.152 / 2223.152 |
| K in / out | 448.755 / 448.755 | 441.680 / 441.680 |
| S in / out | 183.978 / 183.978 | 179.267 / 179.267 |
| Cl in / out (acid + solid) | 406.863 / 406.863 | 400.449 / (396.445 + 4.004) |
| K2O equivalent / S / Cl (wt%) | 54.06 / 18.40 / 0 | 53.20 / 17.93 / 0.40 |

Element check in kg, with R = Fp(1 − x)/74.55 kmol residual KCl.
K enters as 39.10 Fp/74.55 and leaves as 39.10(2N + R).
S enters as 32.06 Aa/98.076 and leaves as 32.06 N.
Cl enters as 35.45 Fp/74.55 and leaves as 35.45(G/36.458 + R).
Each absolute difference divided by input is below 0.1% including total mass
before display rounding. K2O equivalent in kg is total K × 94.20/78.20.
Both cases pass the assumed assay screen. Total K alone could mask incomplete conversion.

## Overlap and co-products

The repository coverage register has no dedicated SOP plant. Its
`potassium-chloride-1` supplies crystallised potash and offers crystalliser
and dryer precedents. Check actual impurities before connecting it.
`sulfuric-acid-1` supplies contact acid. Compare concentration at delivery.
Reuse the absorption concept of `hydrogen-chloride-1` after checking gas
contaminants. Its synthesis burner is outside this route.
The issue description identifies the Mannheim gap in #174 under the wider
#306 scope and shared furnace technology with sodium sulfate in #1364.
This comparison uses the supplied issue context only.

The Tier 0 activity `potassium-sulfate-mannheim-process` in
`lci/open/inorganics-gases-fertilisers.yaml` benchmarks stoichiometric inputs
on a pure sulfate basis. It omits HCl as a co-product and labels heat and
electricity ASSUMED. It cannot validate energy or burdens per tonne of granules.

Establish whether the acid or variant brine meets a buyer's specification.
For waste, include treatment and residual disposal without a sales credit.
For saleable outputs follow the [system model](../system-model.md) hierarchy
of subdivision, applicable physical relationships and then the price-ratio
test for economic or mass allocation. Obtain comparable prices and solution
strengths before deciding. No allocation or displacement credit is assumed here.

## Hazards, emissions and simulation gaps

Review HCl inhalation and acid burns, hot solids, corrosion and loss of
absorber cooling. Check refractory and wet acid materials separately.
Quantify HCl slip, acid mist, finishing dust, combustion CO2 and NOx,
scrubber blowdown and dissolved salts. Verify containment and treatment
capacity before selecting a site.

The weakest numbers are conversion, impurity retention and complete HCl
capture. Obtain paired feed and product assays, bisulfate carryover, dust
losses, gas analyses and absorber recovery. For a later simulation collect:

- Furnace solid and melt temperatures, pressure, residence time, kinetic data,
  per-pass and overall conversion and selectivity. No catalyst assumed.
- HCl–H2O vapour–liquid equilibrium and absorption enthalpies for checking
  an electrolyte NRTL model. Wet variants also need measured mixed-salt
  solubilities and hydrate equilibria to test a Pitzer model.
- Wash and purge splits, screen recycle, drying moisture load and measured
  fuel, steam, electricity and cooling per tonne of on-spec granules.

## Evidence and read status

Open HTML passages read on Google Patents. For each publication use only
independently summarised facts. No permission to reproduce patent material
or inference of plant performance or freedom to operate is assumed.

- [WO2018052767A1](https://patents.google.com/patent/WO2018052767A1/en), Background of the Invention, opening paragraph on conventional Mannheim conversion. The proposed alternative is outside this basis.
- [US4533536A](https://patents.google.com/patent/US4533536A/en), description of prior schoenite production from magnesium sulfate and KCl. The patent's mixed brine feed differs from the hydrate cases.
- [US7604792B2](https://patents.google.com/patent/US7604792B2/en), background discussion of glaserite formation, especially the evaporative method with dissolved KCl and sodium sulfate.
- [NIOSH Pocket Guide, Hydrogen chloride](https://www.cdc.gov/niosh/npg/npgd0332.html), open symptoms entry consulted for hazard identification only. Facts only.

[Ullmann, Potassium Compounds](https://doi.org/10.1002/14356007.a22_039),
original edition, §6 pp. 685–692 and §§7–8, is a route pointer from #1670.
The issue reports a production-section read. No independent chapter access
here and no chapter data or content reused.

## Next deliverable

One Mannheim block flow diagram showing the solids loop, separate flue and
process gases, absorber water, exported acid and waste outlets. Reviewer
acceptance of this brief remains open. No automatic progression to 3D.
