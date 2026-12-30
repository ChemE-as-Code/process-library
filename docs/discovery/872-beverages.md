# Carbonated orange soda in PET

[Issue #872](https://github.com/ChemE-as-Code/process-library/issues/872) · P3 · Discovery priority pending qualification.

The proposed saleable product is a full-sugar, nonalcoholic orange-flavoured soda in a sealed, labelled **500 mL single-use PET bottle** (ASSUMED specification). The reference plant has one carbonation and filling line. Industrial PET filling is documented, but deployment of this particular recipe, package size and syrup system together remains **OPEN**.

Exclude [beer brewing](739-beer-brewing.md), [wine](753-wine.md), [tea processing](754-tea-processing.md), [vinegar](811-vinegar.md) and fuel or industrial alcohol production in `processes/bioethanol-1`. No fermentation, tea extraction or ethanol recovery enters this case.

## Route screen

| Route and outlet | Evidence of scale | Decision |
| --- | --- | --- |
| Syrup room, premix carbonation, cold counterpressure filling into PET | Uniben in Binh Duong operates a carbonated PET line for energy drinks configured for 36,000 bottles/h with a central process room [A]. Water, syrup and CO₂ mixing is separately documented at nominal sizes of 15–90 m³/h [B]. | **Selected** for the sealed carbonated outlet. The mixer range is a vendor rating. The installed syrup-room capacity is OPEN. |
| Postmix dispenser combining syrup with water carbonated at the outlet | An estimated 33,000 systems in Australia in 2008, with reported equipment capacities of 200–950 L/h or more [C]. Sustained throughput at a named site is OPEN. | Serves a cup at point of sale. No filled PET leaves the syrup supplier. |
| Still fruit drink, thermal treatment and hot filling into PET | Uniben's adjacent juice and tea line is also configured for 36,000 bottles/h [A]. | Different beverage and heat duty. Exclude from the carbonation case. |

**Calculated** at the installed line rating and assumed format, 36,000 × 0.5 = 18,000 L/h or 180 hL/h. This is a design point. Format-specific speed, uptime and saleable yield need confirmation. No annualisation.

## Gate and functional unit

Use **1 L net drink in two finished bottles** at the labeller exit. The following boundary is ASSUMED.

- **Inside** — treat incoming water, dissolve dry sugar in part of the treated water, add dry orange concentrate, blend with deaerated dilution water, chill, dissolve purchased CO₂, blow purchased PET preforms, rinse, fill, cap and label. Include process refrigeration, compressed air, cleaning in place (CIP), rinse discharge and gas venting.
- **Outside** — manufacture and delivery of sugar, concentrate, food-grade CO₂, preforms, closures and labels, secondary packing, distribution, wastewater treatment and package disposal. Count purchased inputs at receipt and effluent at discharge.

## Screening mass balance

All quantities below are kg per functional unit. **ASSUMED** round test values serve to check closure pending a formulation and plant meters. Assume drink density 1.040 kg/L, no liquid fill rejects, no net change in circulating CIP chemicals, water-only cleaning losses and no packaging scrap. Count syrup water once within product water.

| Stream | Input | In saleable unit | Other outlet |
| --- | ---: | ---: | --- |
| Intake water | 1.930 | 0.930 | 0.100 treatment reject + 0.700 CIP drain + 0.200 rinse drain |
| Dry sugar | 0.100 | 0.100 | 0 |
| Dry concentrate | 0.004 | 0.004 | 0 |
| Purchased CO₂ | 0.008 | 0.006 dissolved | 0.002 vent |
| Two preforms, caps and labels | 0.046 | 0.046 | 0 |

**Calculated** drink mass = 0.930 + 0.100 + 0.004 + 0.006 = 1.040 kg. Packaging = 2 × (0.020 + 0.002 + 0.001) = 0.046 kg. Total input = 1.930 + 0.100 + 0.004 + 0.008 + 0.046 = 2.088 kg. Residual = 2.088 − 1.086 packaged − 1.000 wastewater − 0.002 vent = **0.000 kg**.

## Sector benchmarks and data needed for qualification

The EU food, drink and milk BAT conclusions [D] give indicative yearly averages for soft drinks per hL of product.

| Indicator | Sector range | Converted range |
| --- | ---: | ---: |
| Specific energy consumption (table 23) | 0.01–0.035 MWh/hL | 10–35 kWh/hL |
| Specific wastewater discharge (table 24) | 0.08–0.20 m³/hL | 80–200 L/hL |

The assumed drains total 0.100 + 0.700 + 0.200 = 1.000 kg per litre of drink. At an assumed wastewater density of 1 kg/L, this gives **100 L/hL**, within the sector range. The Decision's scope may differ from this boundary, particularly for on-site bottle blowing.

Plant-specific energy consumption, its split between electricity (kWh/hL) and heat (MJ/hL), freshwater intake (L/hL) and wastewater discharge (L/hL) remain **OPEN**. Seek openly licensed measurements with blowing and CIP included and shared utilities allocated between lines. Obtain the actual syrup solids and dose, net gas purchases versus retained carbonation, cleaning chemical makeup, product lost on changeovers and bottle weights before using this balance for an inventory.

## Source register

- **[A]** Angelika Krempl, Krones, [How Uniben is conquering the beverage market in Vietnam](https://www.krones.com/en/company/press/krones-magazine/reference/how-uniben-is-conquering-the-beverage-market-in-vietnam/), 30 January 2025. Unpaginated, “Ready for a new market” final two paragraphs, “Top speed for sleeve equipment” first paragraph and ABBEN/JOCO body text under “The first two lines were just the start”. Vendor copyright, no open licence assumed.
- **[B]** Krones, [Filling systems for CSD](https://www.krones.com/media/downloads/Fuellsysteme_CSD_en.pdf#page=19), p. 19, Contiflow mixer overview, component options and output sizes. Vendor copyright, no open licence assumed.
- **[C]** [In from the Cold, technical volume 2](https://www.energyrating.gov.au/sites/default/files/2022-12/200912b-in-from-the-cold-technical-vol2%5B1%5D.pdf#page=187), PDF p. 187, post-mix capacity paragraph. PDF p. 191 (printed p. 180), table 52 and its introductory paragraph for the estimated 33,000 systems. Government-hosted report, reuse licence unverified, treated as copyright.
- **[D]** European Commission, [Commission Implementing Decision (EU) 2019/2031](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019D2031), Annex, §11.1 table 23 and §11.2 table 24. The [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html) permits commercial and non-commercial reuse of legal documents unless otherwise specified. Unit conversions above are ours.
