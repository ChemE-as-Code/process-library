# Soy lecithin recovery by water degumming

[Issue #1382](https://github.com/ChemE-as-Code/process-library/issues/1382) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Discovery priority pending. Deployment of the complete route at a named plant is **OPEN**.

## Saleable product

Select bulk, unbleached soybean lecithin with its native entrained oil and
no adjustment after separation. [Perdue AgriBusiness, LEC-UU, p. 1](https://www.perdueagribusiness.com/wp-content/uploads/2023/10/Perdue-LEC-UU-2023.pdf)
describes a plastic consistency at 25 °C. For **1 t as shipped** (ASSUMED
reporting basis), the specification translates to 670–720 kg of acetone
insolubles and at most 10 kg of water. Acetone is an assay reagent here.
The assay alone cannot determine neutral oil recovery or the yield of any
individual phospholipid.

## Proposed gate and stream destinations (ASSUMED)

1. Purchase filtered crude, non-degummed soybean oil and hydration water.
   Crushing, extraction and solvent removal belong upstream. Heat and mix
   oil with water to hydrate the gums. As [AOCS explains](https://www.aocs.org/resource/introduction-to-degumming/),
   other water-soluble material such as sugars can follow the gums.
2. Centrifuge the mixture. Send the light phase, **water-degummed soybean
   oil**, to further refining as the main oil output. Allow for residual
   non-hydratable phosphatides. Keep wet gums internal to the recovery line.
3. Feed the gums to a short-residence vacuum thin-film evaporator and
   promptly cool the lecithin for bulk dispatch. Include purchased heat,
   electricity for separation, pumping and vacuum, and cooling water makeup.
   Route dryer condensate and washings to wastewater treatment outside the
   gate. Record vacuum exhaust and unrecovered oily residues separately.
   Their quantities and actual disposal routes are **OPEN**.

The [#977 refinery](977-edible-oil-refining.md) combines gums with soapstock
in its chemical refining case. To integrate recovery, insert this split
before acid conditioning, charge crude oil once and recalculate soapstock
and refined oil yield from the light phase. Adding a lecithin credit to the
existing balance would count the gums twice. Allocation remains **OPEN**.
Exclude acid or enzymatic degumming, peroxide bleaching, dilution with
added oil, solvent fractionation and chemical modification.

## What controls recovery

Record wet gum flow **G**, water mass fraction **w** and neutral oil mass
fraction **o**, both on the wet basis. With only water evaporating (ASSUMED),
product mass at measured final moisture fraction **m** is
**G(1 − w)/(1 − m)**. The difference from G gives the evaporated water.
The oil diverted from refining is **G × o** and stays in the product.
More entrainment increases saleable mass only while the grade still passes.

[HUM](https://www.hum.com.tr/technologies/oil-fat-technologies/lecithin-drying)
reports 30–50% water in wet gums and describes cooling after evaporation.
Use that range for sensitivity only. [SMS](https://www.sms-vt.com/industries/oils-fats/lecithin)
reports below 1% moisture with vacuum thin-film equipment and identifies
temperature and exposure time as constraints. Its upstream example includes
acid. Dryer capability alone cannot establish colour retention or compliance
with the full Perdue specification. **OPEN** for sizing are paired feed and
separator assays, water dose, gum yield, oil carryover, vacuum pressure,
product temperature and residence time linked to colour, and utility duties.

## Encyclopedia scope

The [issue's chapter notes](https://github.com/ChemE-as-Code/process-library/issues/1382)
link [Ullmann, Fats and Fatty Oils, pub2, §6.1](https://doi.org/10.1002/14356007.a10_173.pub2)
to the hydration and centrifuge split and [Ullmann, Lecithin, original, §2](https://doi.org/10.1002/14356007.a15_293)
to vacuum drying and cooling. Sections 3 and 5 concern further upgrading.
These are scope pointers only.

The [Kirk-Othmer Lecithin abstract, pub3](https://doi.org/10.1002/0471238961.1205030923051404.a01.pub3)
covers commercial lecithins and phosphatidylcholine enrichment and supersedes
the 2014 pub2 article. Direct review of the full chapters, including the
Kirk-Othmer manufacturing sections, remains **OPEN**. No design values
come from the encyclopedias.
