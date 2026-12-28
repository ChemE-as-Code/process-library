# Crystalline xylitol from purified xylose

Discovery brief for [#707](https://github.com/ChemE-as-Code/process-library/issues/707) under #174. Maturity unassessed. **ASSUMED** marks design choices and **OPEN** marks unresolved inputs.

## Reference case and product

**ASSUMED** buy purified aqueous D-xylose and hydrogen at the plant gate. Hydrogenate the xylose in a stirred batch slurry over Raney nickel and deliver dry, bulk xylitol crystals before packaging. Include feed conditioning, hydrogen compression, catalyst handling, product recovery and waste collection. Buy make-up catalyst, water, resin, regenerants and utilities. Normalize to 1 kg of accepted crystals.

Xia et al. (1, §1, discussion around Scheme 1) identify xylose reduction as the main production route and describe conventional slurry hydrogenation. The Raney Ni row in their Table 3 quotes their reference 14 and reports **55 bar hydrogen, 120 °C, 2 h, 96.9% xylose conversion and 96.7% xylitol selectivity**. These are literature comparison data. **OPEN** whether they apply at commercial feed concentration and over repeated catalyst cycles. Keep the supported nickel–rhenium experiments in that paper separate from the Raney nickel case.

**ASSUMED** target recrystallised material above 99.5% xylitol. Melaja et al. (2, Example 1, col. 7, lines 25–50 and col. 8, lines 1–12) report 99.9% by gas chromatography after drying and 0.07% water by Karl Fischer. **OPEN** agreed assay basis, moisture and residual nickel limits, crystal size distribution and qualification for food or pharmaceutical use.

### Operating precedent

Melaja et al. (2, Example 1) used purified birch hydrolysate with a different sugar composition from the proposed feed. Treat these results as precedent only. Design conditions and stage recoveries remain **OPEN**.

- Hydrogenation over Raney nickel ran at 130 °C. The patent prints “40 kg/m²” for hydrogen pressure, a probable misprint for kg/cm². The intended pressure remains **OPEN** (col. 7, lines 10–14).
- For crude crystallisation, the authors concentrated the liquor to 92% dry solids at 65 °C, seeded it and cooled it to 35 °C. Crude crystals captured 70% of the xylitol entering this stage (col. 7, lines 15–24).
- For recrystallisation, they redissolved the crude crystals, concentrated the solution to 88% dry solids and cooled it from 60 °C to 30 °C. Pure crystals captured 65% of the xylitol entering this second stage (col. 7, lines 31–43).

## First flowsheet

**ASSUMED** sequence and stream destinations for the first balance:

1. Filter and preheat the xylose solution. Compress make-up hydrogen and contact it with the slurry. Track the ideal reaction C₅H₁₀O₅ + H₂ → C₅H₁₂O₅ separately from side reactions and gas losses. Compare upstream supply from `hydrogen-1` (steam reforming with PSA) and `hydrogen-pem-electrolysis-1` (PEM electrolysis). Match delivery pressure and purity before assigning compression duty.
2. Cool and disengage the gas. Recycle hydrogen with a purge for inerts. Filter the slurry, return active catalyst and send spent solids for metals recovery. Balance fresh nickel against spent cake, escaped fines and dissolved nickel. Leaching and deactivation are documented in (1, §1). Catalyst life and loss rates are **OPEN**.
3. Polish the filtrate by ion exchange for dissolved metals and salts. Collect nickel-bearing regenerant separately from equipment wash water. Evaporate under vacuum and segregate condensate for potential reuse.
4. Seed, cool, centrifuge and wash the crude crystals. Redissolve, concentrate and recrystallise, then centrifuge, dry and screen. Return second-stage mother liquor and washings to the first concentration step (2, col. 1, lines 60–68 through col. 2, lines 1–3). At the 70% crude recovery reported in Example 1 (2, col. 7, lines 15–24), sending all first mother liquor to wastewater treatment could lose up to about 30% of the xylitol fed to the first crystalliser. The purge split and xylitol recovery from this liquor remain **OPEN**. Evaluate chromatographic recovery before fixing the bleed. Account for dryer dust and exhaust moisture.

## Alternatives and upstream extension

**OPEN** extend the boundary through hemicellulose hydrolysis, solids separation, removal of acids and salts, xylose separation and concentration. The wood hydrolysate route in (2, col. 2, lines 4–18) illustrates why a hydrolysate cannot simply replace purified feed. Require independent scale evidence, sugar recovery, impurity limits and disposition of residual solids and other sugars before integrating biomass conversion.

Galán et al. (CC BY, cited in [#707](https://github.com/ChemE-as-Code/process-library/issues/707)) provide a supported-ruthenium alternative to Raney nickel for xylose hydrogenation.

Omeroglu (3, fermentation methods and Analytical Methods) fermented corn cob hydrolysate with *Pichia fermentans* T12 in 250 mL flasks. Lab-scale recovery included centrifugation to remove cells, treatment with 4% activated charcoal, vacuum evaporation and crystallisation with ethanol at −20 °C. The author then filtered, washed and dried the crystals. Fermentation remains an alternative because the study reports neither isolated crystal yield nor purity and provides no evidence for scale-up or aeration requirements.

## Next deliverable

Prepare a stream table and preliminary material balance with separate closures for hydrogen, nickel, water, xylose, xylitol and other polyols. **OPEN** source the feed analysis, plant throughput, industrial conversion and selectivity, solubility curve, wash losses and purge split. Establish isolated yield and utility demand only after closing the recycle and water balances.

## Source register

1. H. Xia et al., [xylose hydrogenation over supported Ni–Re](https://doi.org/10.3390/nano10010073), *Nanomaterials* 10, 73. Read §1 and Table 3. CC BY 4.0 verified in the publisher’s licence notice.
2. A. J. Melaja et al., [US 4,066,711, Method for recovering xylitol](https://patentimages.storage.googleapis.com/0d/ba/c0/74d9460ad6a9af/US4066711.pdf). Read description and Example 1. US patent disclosure, public-domain facts only.
3. M. A. Omeroglu, [corn cob hydrolysate fermentation with Pichia fermentans T12](https://doi.org/10.1021/acsomega.6c00635), *ACS Omega*. Read abstract and experimental methods. CC BY 4.0 verified on the first page.
4. [Kirk-Othmer, sugar alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2). Proprietary, unread pointer only.
5. [Ullmann’s, sugar alcohols](https://doi.org/10.1002/14356007.a25_413.pub3). Proprietary, unread pointer only.
