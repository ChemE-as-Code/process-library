# Primary copper smelting and refining

**Unreviewed discovery brief for [#777](https://github.com/ChemE-as-Code/process-library/issues/777) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

USGS reports two US primary smelters and two primary electrolytic refineries for 2025 (1). This establishes industrial scale. The screening case below represents no particular plant.

## Boundary

| Decision | Reference case |
| --- | --- |
| Feed | Purchased sulfide flotation concentrate at receipt. Dry assay **ASSUMED** at 25.5 wt% Cu, 28 wt% Fe, 32 wt% S and 14.5 wt% gangue by difference. Moisture is OPEN. |
| Inside | Drying, oxygen-enriched Outokumpu flash smelting, slag cleaning, Peirce–Smith converting, fire refining, anode casting and electrorefining through cathode stripping. Include gas heat recovery, dust removal, wet cleaning and the sulfuric acid plant. |
| Products | Refined copper cathode at the refinery gate and sulfuric acid from captured furnace and converter sulfur. Collect gold- and silver-bearing anode slimes for external precious-metal recovery (4). |
| Other outlets | Cleaned slag, dust purge, gas-cleaning residues, stack and fugitive releases, and tankhouse electrolyte bleed to treatment. Return recovered copper and anode scrap internally. |
| Outside | Mining, beneficiation, production of purchased oxygen and power, secondary scrap processing, slime refining, cathode remelting, alloying, rod casting and all fabrication. |

## Route selection

The EU BREF (2) documents the flash furnace and batch converter together. This pairing makes it possible to track copper through a distinct matte intermediate and to size sulfur recovery around two gas sources. Flash smelting uses sulfide oxidation for heat and allows heat recovery before acid production (3). Converter gas delivery varies over the blow cycle, so an average sulfur flow alone cannot size the gas train.

Oxidise part of the iron sulfide in the furnace and separate iron-rich silicate slag from copper matte. Blow the matte to remove remaining iron into slag and sulfur into gas, leaving blister copper. Fire-refine the blister, cast soluble anodes and deposit copper from acidic sulfate electrolyte onto cathodes (2–4).

Bath smelting, flash converting and direct-to-blister smelting are separate variants (2). None inherits the assay, splits or utilities below.

## Screening mass balance

Basis is **1,000 kg of contained Cu in cathodes** at steady state. All feed quantities and outlet splits are **ASSUMED** for a closure test. A round 4,000 kg dry lot at the selected assay leaves 20 kg Cu for net losses and by-products. The resulting overall recovery is 1,000 / 1,020 = **98.04%**. No stage recovery or matte grade is required for this gate balance.

| Feed component | Input (kg) | Net destinations (kg of feed component) |
| --- | ---: | --- |
| Cu | 4,000 × 0.255 = 1,020 | 1,000 cathode + 15 slag + 3 dust purge + 1 slimes + 1 bleed = 1,020 |
| Fe | 4,000 × 0.28 = 1,120 | 1,110 slag + 10 dust purge = 1,120 |
| S | 4,000 × 0.32 = 1,280 | 1,248 acid + 20 slag and cleaning residues + 12 uncaptured gas = 1,280 |
| Gangue | 4,000 × 0.145 = 580 | 570 slag + 10 dust purge = 580 |
| Total | 1,020 + 1,120 + 1,280 + 580 = 4,000 | 1,020 + 1,120 + 1,280 + 580 = 4,000 |

Gangue is an inert tracer here. Trace metals are unresolved within the residual assay. The 1 kg Cu in slimes gives neither slime mass nor precious-metal yield. For context, BREF Table 3.28 (2) reports 5–12 kg of total slimes per tonne of cathode. This balance tracks only concentrate contributions. Gross stream masses also require flux, oxygen, water, fuel and electrolyte additions.

## Sulfur and utilities per tonne of cathode Cu

The **ASSUMED** net sulfur recovery to acid is 1,248 / 1,280 = 97.5%. On rounded formula masses (S 32, SO₂ 64, H₂SO₄ 98), the recovered sulfur passes through 1,248 × 64 / 32 = **2,496 kg SO₂** equivalent and yields 1,248 × 98 / 32 = **3,822 kg H₂SO₄** on a pure basis. The SO₂ is internal. Actual acid strength and the split between collection and conversion losses remain OPEN.

BREF §3.2.1 (2) reports **14–20 GJ/t cathode** of net energy for production from concentrate. This benchmark covers the full route and includes refining.

- **Smelting fuel** — **OPEN**. AP-42 background §2.2 (3) describes direct-fired blast preheating in the Outokumpu furnace. Oxygen enrichment reduces burner fuel demand. The start-up-only fuel case applies to the Inco furnace, which typically lacks a waste heat boiler and avoids slag cleaning. BREF §3.1.1.1.1 (2) describes autogenous or nearly autogenous operation with occasional supplementary fuel in the settler. Quantify blast preheating and settler fuel in the heat balance. Dryer, start-up, holding and anode furnace fuels also remain OPEN.
- **Electrorefining electricity** — **ASSUMED** 0.30 V per cell and 95% current efficiency. For two electrons per Cu atom, rounded constants of 96,485 C/mol and 63.55 g Cu/mol give (1,000,000 / 63.55) × 2 × 96,485 × 0.30 / (0.95 × 3,600,000) ≈ **266 kWh DC**. BREF §3.2.1 (2) reports 300–400 kWh/t cathode for electrorefining at 92–97% current efficiency. Table 3.28 gives total electricity use of 360–380 kWh/t cathode for one electrorefining unit. The assumed efficiency falls within the reported range. The 266 kWh estimate falls below both electricity ranges because it covers only DC cell energy at the assumed voltage and excludes rectifier losses and auxiliaries such as electrolyte pumping. These additional loads, gas handling and acid plant electricity remain OPEN.

## Co-products and allocation

Apply [system model §2](../system-model.md#2-multi-functionality). Assign dedicated acid plant and tankhouse operations separately where measurable. Treat merchant acid and payable slimes as co-products alongside cathode. Confirm the slime contract before assigning value. If disposal is required, retain the treatment burden and give no metal credit.

For shared burdens without a physical split, propose economic allocation by sales value if the highest to lowest price per kg ratio exceeds five, otherwise mass allocation. Exclude products below 1% of output mass from the ratio test. Obtain comparable gate prices and as-sold masses before calculating shares. Count no separate gold or silver sales.

## Library interfaces

- `copper-sx-ew-1` starts with oxide ore and uses heap leaching, solvent extraction and electrowinning. Only the cathode specification is potentially shared.
- `sulfuric-acid-1` provides a contact and absorption reference. Replace its sulfur burner with cleaned metallurgical gas and check gas strength and contaminants. Avoid counting purchased acid for the recovered output.
- Use site grid power by default. Pin `power-generation-1` only for an explicit gas combined-cycle scenario.
- Reuse chemical slugs `copper`, `oxygen`, `water`, `sulfur-dioxide`, `sulfur-trioxide` and `sulfuric-acid`. Proposed mixture identifiers pending registry review include `copper-concentrate`, `copper-matte`, `copper-smelter-slag` and `copper-anode-slimes`.

## Open points

Obtain a matched plant campaign covering feed mineralogy and moisture, matte grade, slag returns, dust recycle and purge, cathode purity, acid production and metered utilities. Close the heat and oxygen balances. Trace arsenic through dust, wet cleaning and electrolyte bleed to a documented treatment outlet. Verify slime assays, settlement terms and sulfur emissions independently before using the screen for inventory work.

## Source register

1. [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/publication/mcs2026), Copper, Domestic Production and Use. US government public domain. Industry counts only.
2. [European Commission JRC, Non-Ferrous Metals Industries BREF (2017)](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041), copper chapter, primary smelting and converting (§3.1.1.1.1 for flash smelting), §3.2.1 (energy and current efficiency), Table 3.28 (unit electricity and slime yield) and §13.1.3.1. Open EU reference. Process facts paraphrased with attribution. No figures or tables reused.
3. [US EPA, AP-42 background document for primary copper smelting](https://www.epa.gov/sites/default/files/2020-11/documents/b12s03.pdf), §2.2, flash smelting discussion. Public federal report. Factual use only, no rights assumed for contractor material.
4. [US EPA, Profile of the Nonferrous Metals Industry, part 2](https://archive.epa.gov/compliance/resources/publications/assistance/sectors/web/pdf/nfmetlsnpt2.pdf), copper refining discussion. Public federal report. Process facts only, no third-party material reproduced.
