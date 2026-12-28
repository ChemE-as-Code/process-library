# Powdered infant formula

**Defined brief for [#763](https://github.com/ChemE-as-Code/process-library/issues/763), tracker #174.** Use a combined line for standard cow’s milk protein formula. It captures both the energy cost of making a base powder and the separate handling of heat-sensitive ingredients. This unreviewed engineering example establishes neither a commercial recipe nor nutritional adequacy.

## Industrial evidence and boundary

[Nutricia’s Cuijk backgrounder](https://www.nutricia.com/content/dam/sn/global/nutricia/nutricia-content/nutricia-pdf-files/nutricia-cuijk-opening-media-backgrounder-factory-final-250319.pdf) describes both standard and specialised formula. Its “Powder production” and “Blending and packing” sections connect oil addition and homogenisation to spray drying, then vitamin and mineral blending and packing. [GEA’s Danone case study](https://www.gea.com/en/customer-cases/baby-formula-danone/) (equipment installation discussion) also documents industrial evaporation and spray drying. The calculation below excludes speciality protein hydrolysis and filtration.

Start at receipt of standardised ingredients and empty cans. End at sealed cans held for release. Upstream milk standardisation and ingredient drying belong to [market milk and cream](760-market-milk-cream.md) and [dairy powders](762-dairy-powders.md). Exclude ingredient and can manufacture, distribution and consumer preparation.

Following [Health Canada’s manufacturing overview](https://www.canada.ca/en/health-canada/services/food-nutrition/legislation-guidelines/guidance-documents/infant-formula-human-milk-fortifier/good-manufacturing-practices-infant-formula.html) (introductory discussion of powdered formula), the point of micronutrient addition distinguishes the two routes with a dryer.

- **Combined, reference.** Reconstitute dairy solids, dissolve lactose, blend in oil, heat treat, homogenise, evaporate, spray dry and cool. Dry-dose the mineral and vitamin premix including heat-sensitive vitamins, blend, fill and seal.
- **Wet-mix variant.** Include the same wet operations and packing, with sensitive additions before drying. Omit final dry dosing. Adding those nutrients dry after the dryer moves this case into the combined category.
- **Dry-blend variant.** Receive pre-dried ingredients including a fat-bearing powder. Weigh, blend and pack. Heat treatment, evaporation and drying move upstream, so comparing only site heat would omit the supplier’s drying load.

**ASSUMED** hygiene scope includes a segregated low-moisture zone for exposed powder through filling, with dry cleaning and no routine wet cleaning there. Wet equipment cleaning remains separate. Dry additions bypass heat treatment. **OPEN** supplier controls, environmental monitoring, sanitation validation including exceptional wet cleaning and restart, blend uniformity and release testing.

## Composition screen

Use [EU Delegated Regulation 2016/127, Annex I](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32016R0127), points 2.1, 5 and 8.2. Per 100 kcal the cow’s milk case allows 1.8–2.5 g protein and 4.4–6.0 g fat and requires at least 4.5 g lactose. Points 10.1 and 11 constrain individual minerals and vitamins in the finished formula. **OPEN** ingredient assays, premix potency and processing losses needed to check those limits. The premix mass below is a placeholder including carrier.

**ASSUMED** targets by net powder mass are 11% protein, 27% fat, 55.8% lactose and 3% water. At **ASSUMED** 510 kcal per 100 g, dividing each nutrient percentage by 5.1 gives 2.16, 5.29 and 10.94 g per 100 kcal respectively, within the selected bounds.

## Balance per tonne packed

**ASSUMED** fill of 800 g net per metal can gives 1,250 cans. Tare cancels across filling. All charges and as-received assays below are **ASSUMED**. Component masses are calculated in kg. Other solids include dairy minerals and premix carrier.

| Ingredient | Charge (kg) | Protein | Fat | Lactose | Water | Other solids |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Skim powder (35% protein, 1% fat, 52% lactose, 4% water) | 200 | 70 | 2 | 104 | 8 | 16 |
| Whey protein concentrate (80% protein, 6% fat, 8% lactose, 4% water) | 50 | 40 | 3 | 4 | 2 | 1 |
| Vegetable-oil blend (all fat) | 265 | 0 | 265 | 0 | 0 | 0 |
| Anhydrous lactose | 450 | 0 | 0 | 450 | 0 | 0 |
| Dry mineral and vitamin premix | 15 | 0 | 0 | 0 | 0 | 15 |
| Total before process water | 980 | 110 | 270 | 558 | 10 | 32 |

**ASSUMED** complete solids recovery, 40% solids before evaporation and 50% at the atomiser. All results below are calculated on the same tonne basis.

1. Withhold the premix. Wet-line solids are 980 − 10 − 15 = 955 kg. Prepare 955 / 0.40 = 2,387.5 kg of liquid by adding 1,422.5 kg water to 965 kg of ingredients.
2. Concentrate to 955 / 0.50 = 1,910 kg. Evaporator condensate is 477.5 kg.
3. Retain 30 kg water in the 985 kg base because the final 15 kg addition is dry. The dryer removes 1,910 − 955 − 30 = **925 kg water**.
4. At **ASSUMED** 2.35 MJ/kg latent heat and 50% of supplied heat reaching evaporation, dryer heat is 925 × 2.35 / 0.50 = **4,347.5 MJ per tonne packed**. This excludes evaporator duty, pasteurisation and electricity.

**Closure deviations** are 980 + 1,422.5 − 477.5 − 925 − 1,000 = **0 kg (0%)** overall, 2 + 3 + 265 − 270 = **0 kg fat**, and 70 + 40 − 110 = **0 kg protein**. Lactose also closes at 558 kg. **OPEN** measured feed solids, final moisture, fines and filling losses, and dryer air and fuel measurements to replace the assumed efficiency and establish industrial yield.
