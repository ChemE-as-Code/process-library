# Coffee from purchased green beans

**Unreviewed sourcing brief** for [#1310](https://github.com/ChemE-as-Code/process-library/issues/1310), P3.
The saleable grade is caffeinated, medium-roast Brazilian Bourbon Arabica,
whole bean, in one-pound retail packs. [Aroma Ridge](https://aromaridge.com/products/coffees-brazil-bourbon-peaberry-coffee)
offers this format as a peaberry selection. The calculation uses **1 kg net
coffee at sealing**, excluding packaging. Deployment of the exact equipment
and operating conditions for this product remains **OPEN**.

## Roastery gate

The [Ullmann Coffee chapter](https://doi.org/10.1002/14356007.a07_315.pub2)
(pub2, chapter 5, especially sections 5.2–5.3) is a route locator from
the issue. The Kirk-Othmer chapter edition and sections remain **OPEN**.
All quantitative inputs below come from open references.

[US EPA AP-42, section 6.2](https://www.epa.gov/sites/default/files/2020-11/documents/ap42_2nded_orig_april1973.pdf#page=169)
documents batch roasting, cooling, stone removal, packing and emission sources.
For this case receive purchased dry green peaberries, screen and aspirate,
batch roast with natural gas, air cool, destone, hold for degassing,
weigh and seal in purchased labelled valve bags. **ASSUMED** dry cooling
without water quench, cyclone collection and vented holding. Cultivation,
cherry processing, drying and grading at origin, transport, decaffeination,
grinding, soluble coffee production and brewing are outside the gate.

- Buy natural gas for heat and electricity for drives, conveying, fans,
  dust collection and packing. Admit ambient combustion and cooling air.
  Cleaning water and detergent use and wastewater loads are **OPEN**.
- Collect chaff and dust as solid waste pending a documented buyer or fuel
  use. Take no co-product credit. Separate stones, defective beans, empty
  sacks and packaging rejects for off-site handling.
- Track water vapour, roast and degassing CO₂, volatile organics, oil mist
  and residual particles separately from burner combustion products.
  Stack treatment, capture efficiencies and individual flows are **OPEN**.

## Bean balance per kilogram sold

Use the Brazilian medium roast in [the Arabica roasting study, Table 2](https://www.ekosfop.or.kr/archive/view_article?pid=kjfp-22-5-690).
**ASSUMED** the experimental Bourbon yield transfers to commercial peaberries,
moistures are wet basis (water divided by total bean mass at each stage),
and screening, holding and packing losses are negligible for this estimate.

| Quantity | Calculation | kg per kg net |
| --- | --- | ---: |
| Green beans | 1 / (1 − 0.145) | 1.1696 |
| Incoming water | 1.1696 × 0.110 | 0.1287 |
| Water retained | 1 × 0.016 | 0.0160 |
| Net moisture decrease | 0.1287 − 0.0160 | 0.1127 |
| Dry matter decrease | 1.1696 × 0.890 − 1 × 0.984 | 0.0569 |

The two decreases account for 0.1696 kg of bean mass loss. Chaff and
volatile losses share that balance. Reaction water and gas exchange with
air prevent a direct conversion to stack flows. **OPEN** are the measured
split, commercial moisture and colour tolerances, pack tare and actual
saleable recovery after rejects and degassing.

## Scale and energy

[TecAIRE's industrial example](https://tecaire.com/en/industrial-coffee-roaster-total-cost-of-ownership/)
processes five 300 kg green charges per hour. **ASSUMED** applying the
0.855 roast yield gives 1,500 × 0.855 = 1,282.5 kg net/h during production.
At 6–7 normal cubic metres of gas per charge, the burner uses
(30–35 Nm³/h) / 1,282.5 = **0.0234–0.0273 Nm³/kg**.
Production electricity is 24 kWh/h / 1,282.5 kg/h = **0.0187 kWh/kg**.

These are equipment estimates. Gas heating value and reference conditions
for conversion to MJ/kg, auxiliary coverage, startup and idle consumption,
packing demand and annual operating hours remain **OPEN**. Obtain matched
feed, sealed output and utility meter records before sizing a plant.
