# Yellow dextrin from maize starch

Discovery brief for [#727](https://github.com/ChemE-as-Code/process-library/issues/727), tracked under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). The issue recommends P3 for an established commercial product. This is a hand balance for scoping, **unreviewed**: no simulation, no process ID reserved, maturity not assessed.

## Reference grade

Select **thin yellow (canary) dextrin from maize starch**: hydrochloric acid catalyst, dry roasting, low paste viscosity.

| Property | Reference value | Basis |
| --- | --- | --- |
| Cold-water solubles | 98.1 wt% | Measured, test 4064 [1, Example 1]: 2 g shaken in 250 mL water at 25 °C for 1 h |
| Moisture at the roaster exit | 2.2 wt% | Measured, same test |
| Moisture at the gate | 5.0 wt% | **ASSUMED** after conditioning. Two commercial canary dextrins (potato, tapioca) held 9.2 and 4.3 wt% [2, Table IV] |
| Dextrose equivalent (DE) | 2.0 | Commercial canary dextrin from white milo [2, Table I]. Transfer to maize is **ASSUMED** |
| Colour, viscosity limits | **OPEN** | See open points |

Solubles separate the grades only in part. Yellow dextrins are conventionally 95–100% soluble, white dextrins and British gums up to 95% [3], yet one white dextrin in [1, Example 2] reached 98.3%. A specification therefore also needs colour and viscosity.

- **White dextrin:** acid, lower temperature, shorter time [3].
- **British gum:** little or no acid, high temperature, long time [3, 4]. It would remove the acid and neutralisation steps.
- **Pea starch:** Roquette sells a yellow pea dextrin [5]. It shows that the product is commercial. The page gives no moisture, solubility figure or process condition.

JECFA's 2018 tentative specification for roasted starch dextrin (INS 1400) limits loss on drying to 15% for cereal starch and asks for more data on dispersion and reducing sugars [6]. It is an outer limit for food use and does not define this grade.

## Dry route

1. **Pre-drying.** Bring powdered starch from 10 to 4 wt% moisture (**ASSUMED** split). Older plant practice pre-dried from about 12 to 5% [7]. Hydrogen chloride gas spreads evenly at 1–4%, while moister starch takes it up at the surface and crusts [8].
2. **Acidification.** Dose HCl gas in a closed mixer. The alternative is atomised dilute acid before drying, with a risk of uneven dosing and black specks [8].
3. **Conversion.** Hold in an agitated, steam-heated fluidised bed. Test 4064 ran at 310 °F (154 °C) with 13.3 min nominal residence time [1].
4. **Neutralisation.** Stop the reaction with ammonia in the fluidising gas [9].
5. **Cooling.** Cool at once, because conversion continues while the powder is hot. Fluidised cooling from 300 to 180 °F (149 to 82 °C) took about 9 min, against about 90 min in a conventional vessel [9].
6. **Conditioning.** Add moisture with humidified air to the gate value [7, 9].
7. **Milling and screening.** Remove lumps and charred particles, as older plants did by screening [7]. Whether a mill is needed is **OPEN**.

Test 4064 took starch at 10% moisture straight into the bed, so drying and conversion shared one vessel. The separate pre-dryer here is an **ASSUMED** design choice, and the measured solubles have to be confirmed for it.

**Equipment choice.** A conventional batch roaster needs far longer: [3, Example 3A] heats acidified tapioca starch to 185 °C over 2–4 h, then holds it for 6 h. Heating rate and moisture removal set that time, not the reaction [9]. Take the fluidised bed as reference and the batch roaster as variant. Do not mix their times and temperatures.

## Why this is not maltodextrin

[Maltodextrin (#728)](728-maltodextrin.md) is a separate entry because chemistry, equipment and product differ.

| | Yellow dextrin, this brief | Maltodextrin, [#728](728-maltodextrin.md) |
| --- | --- | --- |
| Medium | Powder, 10% moisture or less | Slurry, about 24 wt% starch |
| Agent | HCl and heat | α-Amylase, acid only to stop it |
| Conversion temperature | About 154 °C | About 93–107 °C |
| Chemistry | Cleavage, then recombination into branched molecules as moisture falls [1, 3] | Hydrolysis. Branches come from the starch |
| Endpoint | Solubles, viscosity, colour | DE 10.5 |
| Recovery | Cool, moisten, screen | Carbon treatment, filtration, evaporation, spray drying |
| Water evaporated per t dry product | 86 kg (calculated below) | 3,088 kg (evaporator plus dryer) |

DE does not describe roasted dextrin well: a product can be fully soluble at DE 2. The routes can also run in series, since [2] treats dextrins with α-amylase in water. Such a product belongs in neither reference case.

The water comparison favours the dry route partly through its boundary. Dextrin needs dry starch. Taking filter cake from 45% [7] to 10% moisture upstream removes 0.45/0.55 − 0.10/0.90 = 0.71 kg water per kg dry starch, about 705 kg per t dry dextrin. Maltodextrin can start from undried starch milk. Compare the routes from the same wet starch before drawing an energy conclusion.

## Overlap with the library

| Item | Interface |
| --- | --- |
| [Native starch #725](725-native-starch-extraction.md) and `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml` | Feed. Flash drying to powder stays upstream. The dataset is per kg dry starch, so match it to dry feed |
| [Modified starch #726](https://github.com/ChemE-as-Code/process-library/issues/726) | Separate products. A shared dry reactor and acid dosing design is possible |
| [Glucose syrup #729](729-glucose-syrup-dextrose.md) | Full aqueous hydrolysis, no exchange |

No starch dextrin entry exists in `coverage.yaml`. This brief does not add one.

## Basis and battery limits

Take 1 t product at the gate moisture. Receive native maize starch powder, HCl gas, ammonia, humidification water, steam, power and air. Include pre-drying through screening, dust collection and the acid-gas scrubber. Exclude starch production, packaging and distribution. No coproduct is claimed: dust returns to the process, and charred oversize is waste of **OPEN** quantity.

## Balance per tonne of dextrin

Inputs, all **ASSUMED** as design values:

- Starch at 10 wt% moisture, the feed of test 4064 [1], treated as pure carbohydrate. Protein, fat and ash are ignored.
- HCl at 0.10% of dry starch. Patents report about 0.1% [9], 0.1–0.2% [7] and 0.1–0.4% [8]. The titration in test 4064 (5.3 mL of 0.1 N alkali per 20 g) equals 0.097% if all acidity were HCl. It includes the starch's own acidity, so it is an upper bound.
- All HCl stays on the solids and is neutralised to ammonium chloride, which stays in the product. Rounded molar masses are 36.46 (HCl), 17.03 (NH₃) and 53.49 g/mol (NH₄Cl).
- Complete solids recovery. No water change during cooling.

**Conversion water.** Each net cleavage binds one water molecule, and each recombination releases one. With one reducing end per molecule, DE 2.0 means 0.020 × 18/180 = 0.2% of the dextrin mass is bound water. Conversion is thus a small net *consumer* of water, and the vapour leaving the roaster is residual starch moisture. Anhydro end groups or charring would release more water. That amount is **OPEN**.

Dry product is 950 kg: 948.61 kg dextrin and 1.39 kg ammonium chloride. The dextrin holds 1.90 kg bound water, so dry starch is 946.71 kg.

| Step | In, kg | Out, kg |
| --- | --- | --- |
| Pre-dryer | Starch 1,051.90, of which water 105.19 | Vapour 65.74, dried starch 986.16 |
| Acidification | Dried starch 986.16, HCl 0.95 | Acidified starch 987.11 |
| Roaster | Acidified starch 987.11 | Vapour 16.19, hot dextrin 970.92 at 2.2 wt% moisture |
| Neutralisation | Hot dextrin 970.92, NH₃ 0.44 | Neutral dextrin 971.36 |
| Conditioning | Neutral dextrin 971.36, water 28.64 | Dextrin 1,000.00 at 5.0 wt% moisture |

**Overall residual** = (1,051.90 + 0.95 + 0.44 + 28.64) − (65.74 + 16.19 + 1,000.00) = **0.00 kg**.
**Water residual** = (105.19 + 28.64) − (65.74 + 16.19 + 1.90 bound + 50.00 in product) = **0.00 kg**.

Both close by construction. They check the arithmetic, not a plant.

Sensitivity, one input changed at a time:

| Case (**ASSUMED**) | Starch feed, kg | Pre-dryer vapour, kg | Roaster vapour, kg | HCl, kg | NH₃, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Reference | 1,051.9 | 65.7 | 16.2 | 0.95 | 0.44 |
| Starch at 12% moisture | 1,075.8 | 89.7 | 16.2 | 0.95 | 0.44 |
| Starch at 14% moisture | 1,100.8 | 114.7 | 16.2 | 0.95 | 0.44 |
| Pre-drying to 5% only | 1,051.9 | 55.4 | 26.6 | 0.95 | 0.44 |
| HCl at 0.20% | 1,050.4 | 65.6 | 16.2 | 1.89 | 0.88 |

HCl lost to the vent lowers the ammonia demand and raises the scrubber load by the same number of moles.

## Heat estimate

**ASSUMED** latent heat of 2.3 MJ/kg, the value used in [#728](728-maltodextrin.md). For sensible heat, **ASSUMED** heat capacities are 1.5 kJ/(kg K) for dry solids and 4.2 kJ/(kg K) for water, with starch entering at 25 °C and leaving the pre-dryer at 90 °C. No open measurement for dry starch was found.

| Duty, MJ per t dextrin | Latent | Sensible | Sum |
| --- | ---: | ---: | ---: |
| Pre-dryer | 65.74 × 2.3 = 151 | 121 | 272 |
| Roaster, 90 to 154 °C | 16.19 × 2.3 = 37 | 102 | 139 |

**The roaster's latent duty is 37 MJ/t.** Heating the powder takes nearly three times as much, so latent heat alone would undersize the roaster. Neither figure covers heating of the fluidising air, wall losses, the heat of reaction or the extra heat needed to desorb the last moisture. These are lower bounds, not a steam demand. Cooling the dextrin to 40 °C (**ASSUMED**) removes about 173 MJ/t on the same basis.

## Emissions and hazards

- **Acid fume.** HCl leaves with the roaster vapour and corrodes ducts where that vapour condenses. Split, scrubber duty and materials are **OPEN**.
- **Dust.** Vents need separation with return of fines [7, 9]. Stack loss is **OPEN**.
- **Dust explosion, precaution only.** OSHA lists maize starch and dextrin among materials with combustible dust potential [10]. The roaster combines hot surfaces, dry powder and air. An inert recycled gas is one option [9]. Test the actual powder and hold a hazard review before choosing protection. No explosion data are given here.

## Open points

1. **Time and temperature profile.** One residence time and bed temperature are known, for a small seven-tube bed. Obtain solubles, viscosity and colour against time at several temperatures. Runs in [1] at 154–163 °C and 12.6–23.2 min all gave about 98–99% solubles, so solubles alone cannot locate the endpoint.
2. **Acid dose.** Separate added HCl from native acidity, and measure loss to the gas.
3. **Colour endpoint.** Method, instrument, sample preparation and limits. No source read gives a numerical colour limit. Agree whether powder or solution is measured.
4. **Neutralisation.** Final pH, whether ammonia is acceptable for the intended use, and residual salt.
5. **Specification.** Producer sheet with moisture, solubles, viscosity method, ash and sulfur dioxide.
6. **Water from side reactions, yield, char and dust loss.** Weigh dry solids in and out.
7. **Utilities.** Air flow, steam, fan and mill power, heat recovery. No plant energy figure was found.
8. **Capacity.** No sourced plant size.

**Next step:** obtain one producer specification and one conversion curve, then draw a block flow diagram. Model the dextrin as a pseudo-component with bound water set by its DE, and send HCl through its own balance.

## Source register

Patents were read as machine text on Google Patents. All were filed more than 20 years ago, so they are taken as expired. Legal status was not looked up. Only facts are used, in our own form.

1. [US 4,021,927](https://patents.google.com/patent/US4021927A/en), Process for fluidization. Examples 1 and 2, background on moisture and branching.
2. [US 3,974,032](https://patents.google.com/patent/US3974032A/en), Low D.E. starch hydrolysates from dextrins. Tables I and IV.
3. [US 6,191,116 B1](https://patents.google.com/patent/US6191116B1/en), National Starch, filed 1998. Background on the three dextrin groups, Example 3A.
4. USDA Agricultural Marketing Service, [Technical Evaluation Report: Dextrin](https://www.ams.usda.gov/sites/default/files/media/Dextrin%202010%20TR.pdf), 2011, p. 4. Prepared for a US federal programme. Reuse status not confirmed, facts only.
5. Roquette, [TACKIDEX C 760](https://www.roquette.com/food-nutrition/product-catalog/tackidex-c-760). Proprietary product page, cited for the product's existence only.
6. FAO/JECFA, [Monographs 22](http://www.fao.org/3/ca2330en/CA2330EN.pdf), 2018, Modified starches, pp. 53–62. No open licence confirmed, facts only.
7. [US 2,274,789](https://patents.google.com/patent/US2274789A/en), Production of dextrine, 1942. Earlier plant practice, filter-cake moisture, acid range.
8. [US 2,359,378](https://patents.google.com/patent/US2359378A/en), Manufacture of dextrin from starch, 1944. Hydrogen chloride gas on pre-dried starch.
9. [US 2,845,368](https://patents.google.com/patent/US2845368A/en), Dextrinization process, 1958, and its companion [US 3,003,894](https://patents.google.com/patent/US3003894A/en). Fluidised conversion, ammonia, cooling, conditioning, inert gas.
10. OSHA, [Combustible Dust poster](https://www.osha.gov/sites/default/files/publications/combustibledustposter.pdf). US federal work, public domain.
11. [Ullmann's, Starch, §9.1.1](https://doi.org/10.1002/14356007.a25_001.pub4). Proprietary. Pointer from the issue only: the article was not read and no value is taken from it.
