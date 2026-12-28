# Maltodextrin from maize starch

Discovery brief for [#728](https://github.com/ChemE-as-Code/process-library/issues/728), tracked under #174. This is a hand balance for scoping. No simulator calculation or engineering review took place.

## Grades

Select **DE 10.5 powder at 3.35 wt% moisture** (calculated 96.65 wt% dry solids) at the plant gate. Both measurements come from the same maize run [P, example 1, table 1]. They define a reference point. Commercial acceptance tolerances remain OPEN.

Dextrose equivalent (DE) expresses reducing power as grams of D-glucose equivalent per 100 g dry matter. Under the US definitions [L], maltodextrin has DE below 20. Dried glucose syrup inherits the glucose syrup minimum of DE 20, alongside other requirements. DE alone neither measures free glucose nor specifies the chain distribution.

## Route choice and variants

Use bacterial α-amylase on regular maize starch. The patent [P] demonstrates hot filtration and powder recovery at the selected endpoint. Stop partial hydrolysis before the extensive saccharification used for glucose. Acid here stops enzyme action.

- Acid alone cleaves chains randomly. At low conversion, long chains can aggregate while short sugars increase sweetness and moisture uptake [P, background].
- Acid thinning followed by enzyme finishing offers separate control of the endpoint but adds a pH transition and a neutralisation salt load to quantify [P, prior art]. Keep this as a variant.
- Dry heat conversion to starch dextrins (#727) lies outside this aqueous route.

## Overlap with the library

The checkout has no maltodextrin entry in `coverage.yaml` or `lci/open/coverage/candidates.yaml`. The latter points to two adjacent activities [R].

| Item | Interface |
| --- | --- |
| Native starch #725 and `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml` | Potential dry starch feed. Leave milling and its coproducts upstream. Check avoided drying before using this inventory for slurry. |
| Modified starch #726 and dextrins #727 | Separate products, no exchange. |
| Glucose syrup #729 and `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` | Compare liquefaction and evaporation. The grain-based glucose estimate assumes 0.25 kWh electricity and 2.0 kWh steam heat per kg dry glucose (ASSUMED, including about 1.5 kg evaporation per kg). The cook and water loads below can inform a later breakdown. Milling and saccharification differ. |
| `processes/bioethanol-1/process.yaml` | Dry-ground corn, liquefaction, glucoamylase and fermentation. Compare the cook only, no material exchange. |
| Spray drying #337 | Share drying methodology. Supply concentrate composition and powder endpoint here. |

## Proposed basis and battery limits

Take 1 t dry product (ASSUMED accounting basis). Receive dry starch plus slurry water or equivalent starch milk. Include cooking, hydrolysis, inactivation, pH adjustment, carbon clarification, filtration, evaporation, atomisation into hot air and powder collection. Exclude starch production, packaging and distribution. Ion exchange is optional if ash specifications require it.

## Operating conditions reported

All conditions below follow [P, example 1] in sequence.

1. Adjust about 24 wt% starch slurry to pH 7.0 with caustic soda. Add Termamyl 60 at about 0.4% on starch mass. Cook at 104–107 °C for about 11 min. After cooling to 93–96 °C the reported DE is about 4.2–4.6.
2. Continue above 93 °C at pH 5.0–5.5 to DE 10.5. Hold time to endpoint is OPEN. Use measured DE to trigger shutdown.
3. Acidify with HCl to pH 3.3–3.5 for 45 min with direct steam maintaining at least about 93 °C. Restore pH to 5.5 with sodium carbonate.
4. Add activated carbon and filter hot, keeping liquor above 76 °C during refining. Evaporate to about 46 wt% solids and spray dry to the specified powder. Dryer air conditions and powder recovery are OPEN.

## Calculated balance per tonne

ASSUMED ideal dry carbohydrate with one glucose-equivalent reducing end per molecule, negligible starting chain ends, no cyclic species and complete recovery. Use rounded formula masses (ASSUMED, g/mol) of 162 per anhydroglucose unit, 18 for water and 180 for glucose. Each cleavage takes up one water and creates one additional reducing end. For numerical DE D, number-average molar mass is 180 × 100/D = 162 × DPn + 18. Thus average chain length DPn counts residues per molecule, including branches. Real assay response and the distribution among glucose, maltose, oligosaccharides and longer dextrins need independent checks.

At D = 10.5, calculated masses in kg are as follows.

- Incorporated water = 1,000 × (10.5/100) × 18/180 = 10.50. Dry starch = 989.50. Dry residual = 989.50 + 10.50 − 1,000 = 0.
- Slurry = 989.50/0.24 = 4,122.92 including 3,133.42 water. Hydrolysis draws from that water. ASSUMED no net steam condensate, reagent mass, flash, wash or cake losses in this partial balance.
- Concentrate = 1,000/0.46 = 2,173.91. Powder = 1,000/0.9665 = 1,034.66 including 34.66 water.
- Overall residual at displayed precision = 4,122.92 − 1,949.00 evaporated − 1,139.25 dryer vapour − 1,034.66 powder = 0.01 kg (zero before rounding).

Calculated sensitivity at fixed feed, concentrate and powder solids fractions. Starch is 1,000 − D kg. Evaporation is (1,000 − D)/0.24 − 1,000/0.46 kg. Dryer removal stays fixed because dry throughput and both dryer concentrations are fixed. End rows are mathematical limits, with no assertion of processability.

| DE (ASSUMED cases except reference) | DPn | Starch kg | Water bound kg | Evaporated kg | Dryer removal kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| → 0 | → ∞ | 1,000 | 0 | 1,992.75 | 1,139.25 |
| 5 | 22.11 | 995 | 5 | 1,971.92 | 1,139.25 |
| 10.5 | 10.47 | 989.5 | 10.5 | 1,949.00 | 1,139.25 |
| 15 | 7.30 | 985 | 15 | 1,930.25 | 1,139.25 |
| → 20 from below | 5.44 | 980 | 20 | 1,909.42 | 1,139.25 |

**Partial evaporation duty** at reference DE, calculated for single-effect boiling with feed at boiling point, no losses or heat recovery and ASSUMED latent heat 2.3 MJ/kg, is 1,949 × 2.3 ≈ 4.48 GJ/t dry product. Actual steam including cooking and injection, dryer fuel and electricity are OPEN.

## Residues and emissions

[P] identifies carbon and particulate removal. Track spent carbon with the filter cake, including possible residual maize protein and fat [F] and entrained carbohydrate. Composition, quantities and disposal are OPEN. No saleable coproduct or credit is assumed. Track evaporator condensate separately for possible reuse, wash water and soluble losses to wastewater, and saline regenerant only for the ion-exchange variant. Check carbonate neutralisation for CO₂ release. Dryer exhaust carries water and potentially maltodextrin fines. Dust capture, recycle and stack losses are OPEN. Treat starch and maltodextrin dust clouds as potential flash-fire and explosion hazards [H]. Obtain powder-specific testing and a hazard review before selecting protection.

## Open points

- Confirm capacity, feed moisture and impurities, DE assay and tolerances, sugar profile, ash and moisture limits.
- Establish conversion time, enzyme activity basis, acid and base demand, carbon use, cake losses and need for polishing.
- Measure steam dilution, evaporation economy, concentrate viscosity, dryer air and fuel requirements, electricity, dust properties, powder yield and wastewater loads.

## Next deliverable

Recommend a Tier 2 concept process for enzymatic maize conversion. First confirm slurry supply and endpoint assay, then obtain a conversion curve and filtration recovery. Build a block flow diagram and close carbohydrate, salt and water balances before sizing the evaporator and dryer.

## Source register

- **P** — [US 4,447,532, Process for the manufacture of low D.E. maltodextrins](https://patents.google.com/patent/US4447532A/en). Description on prior hydrolysis methods, example 1 and its table 1 for the run and powder analysis. Expired US patent, factual use only. Expiry grants no licence to copy illustrations or prose.
- **F** — [US 5,612,202](https://patents.google.com/patent/US5612202A/en), example 2, filtration before ultrafiltration. Evidence for fat and protein removal in a related low-DE process. Expired US patent, factual use only.
- **L** — US FDA, 21 CFR [184.1444(a)](https://www.law.cornell.edu/cfr/text/21/184.1444), [168.120(b)(1)](https://www.law.cornell.edu/cfr/text/21/168.120) and [168.121(a)](https://www.law.cornell.edu/cfr/text/21/168.121), identity and reducing sugar basis. Public-domain federal rules, excluding publisher annotations and incorporated standards.
- **H** — OSHA [Protecting Workers from Combustible Dust Explosion Hazards](https://obis.osha.gov/Publications/OSHA3878.pdf), opening hazard discussion and examples including starch. US federal work, public domain. Application to maltodextrin is a screening precaution.
- **R** — Repository files and activity inputs named under overlap, including the glucose energy assumptions, and [coverage tiers](../coverage.md). Library data under CC BY 4.0. Issue numbers identify related work only.
- **Discovery only** — [Ullmann’s Starch, §9.1.1](https://doi.org/10.1002/14356007.a25_001.pub4), identified by the issue. Proprietary, no article content or data used.
