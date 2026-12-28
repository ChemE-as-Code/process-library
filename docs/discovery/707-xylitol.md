# Crystalline xylitol from purified xylose

Discovery brief for [#707](https://github.com/ChemE-as-Code/process-library/issues/707) under #174. Maturity unassessed. **ASSUMED** marks design choices and **OPEN** marks unresolved inputs.

## Reference case and product

**ASSUMED** buy purified aqueous D-xylose and hydrogen at the plant gate. Hydrogenate the xylose in a stirred batch slurry over Raney nickel and deliver dry, bulk xylitol crystals before packaging. Include feed conditioning, hydrogen compression, catalyst handling, product recovery and waste collection. Buy make-up catalyst, water, resin, regenerants and utilities. Normalize to 1 kg of accepted crystals.

Xia et al. (1, §1, discussion around Scheme 1) identify xylose reduction as the main production route and describe conventional slurry hydrogenation. Their Table 3, Raney Ni row, reports **55 bar hydrogen, 120 °C, 2 h, 96.9% xylose conversion and 96.7% xylitol selectivity**. These are literature comparison data. **OPEN** whether they apply at commercial feed concentration and over repeated catalyst cycles. Keep the supported nickel–rhenium experiments in that paper separate from the Raney nickel case.

**ASSUMED** target recrystallised material above 99.5% xylitol. Melaja et al. (2, Example 1, col. 7, lines 25–50 and col. 8, lines 1–12) report 99.9% by gas chromatography after drying and 0.07% water by Karl Fischer. The same example uses Raney nickel on purified birch hydrolysate (col. 7, lines 1–20). Its mixed-polyol liquor provides a recovery precedent, but the sugar composition differs from the proposed feed. **OPEN** agreed assay basis, moisture and residual nickel limits, crystal size distribution and qualification for food or pharmaceutical use.

## First flowsheet

**ASSUMED** sequence and stream destinations for the first balance:

1. Filter and preheat the xylose solution. Compress make-up hydrogen and contact it with the slurry. Track the ideal reaction C₅H₁₀O₅ + H₂ → C₅H₁₂O₅ separately from side reactions and gas losses. Compare upstream supply from `hydrogen-1` (steam reforming with PSA) and `hydrogen-pem-electrolysis-1` (PEM electrolysis). Match delivery pressure and purity before assigning compression duty.
2. Cool and disengage the gas. Recycle hydrogen with a purge for inerts. Filter the slurry, return active catalyst and send spent solids for metals recovery. Balance fresh nickel against spent cake, escaped fines and dissolved nickel. Leaching and deactivation are documented in (1, §1). Catalyst life and loss rates are **OPEN**.
3. Polish the filtrate by ion exchange for dissolved metals and salts. Collect nickel-bearing regenerant separately from equipment wash water. Evaporate under vacuum and segregate condensate for potential reuse.
4. Seed, cool, centrifuge and wash the crude crystals. Redissolve, concentrate and recrystallise, then centrifuge, dry and screen. Return second-stage mother liquor and washings to the first concentration step (2, col. 1, lines 60–68 through col. 2, lines 1–3). Bleed the impurity-rich first mother liquor to organic wastewater treatment. Quantify lost xylitol before considering chromatographic recovery. Account for dryer dust and exhaust moisture.

## Alternatives and upstream extension

**OPEN** extend the boundary through hemicellulose hydrolysis, solids separation, removal of acids and salts, xylose separation and concentration. The wood hydrolysate route in (2, col. 2, lines 4–18) illustrates why a hydrolysate cannot simply replace purified feed. Require independent scale evidence, sugar recovery, impurity limits and disposition of residual solids and other sugars before integrating biomass conversion.

Yeast fermentation of purified xylose or direct fermentation of hydrolysate would require a separate recovery train. Omeroglu (3, abstract and fermentation methods) tested *Pichia fermentans* T12 on corn cob hydrolysate in flasks and measured dissolved xylitol. That evidence leaves commercial aeration, cell removal, broth polishing and isolated crystal recovery unresolved. Retain fermentation as an alternative.

## Next deliverable

Prepare a stream table and preliminary material balance with separate closures for hydrogen, nickel, water, xylose, xylitol and other polyols. **OPEN** source the feed analysis, plant throughput, industrial conversion and selectivity, solubility curve, wash losses and purge split. Establish isolated yield and utility demand only after closing the recycle and water balances.

## Source register

1. H. Xia et al., [xylose hydrogenation over supported Ni–Re](https://doi.org/10.3390/nano10010073), *Nanomaterials* 10, 73. Read §1 and Table 3. CC BY 4.0 verified in the publisher’s licence notice.
2. A. J. Melaja et al., [US 4,066,711, Method for recovering xylitol](https://patentimages.storage.googleapis.com/0d/ba/c0/74d9460ad6a9af/US4066711.pdf). Read description and Example 1. US patent disclosure, public-domain facts only.
3. M. A. Omeroglu, [corn cob hydrolysate fermentation with Pichia fermentans T12](https://doi.org/10.1021/acsomega.6c00635), *ACS Omega*. Read abstract and experimental methods. CC BY 4.0 verified on the first page.
4. [Kirk-Othmer, sugar alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2). Proprietary, unread pointer only.
5. [Ullmann’s, sugar alcohols](https://doi.org/10.1002/14356007.a25_413.pub3). Proprietary, unread pointer only.
