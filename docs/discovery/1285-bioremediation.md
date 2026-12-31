# Bioremediation: ex-situ aerated biopile treatment of petroleum-contaminated soil

[Issue #1285](https://github.com/ChemE-as-Code/process-library/issues/1285) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief. No process ID is reserved and calculation maturity is not assessed.**

**Recommendation: model the treatment of 1 t (dry) of diesel-range contaminated soil in a lined, covered pile with
forced air**, from 6,000 to 500 mg of total petroleum hydrocarbons (TPH) per kg.

- **What the service does:** 5.5 kg of hydrocarbon leaves each tonne of soil. If 10% of that evaporates (**ASSUMED**),
  biodegradation of the rest takes up 16.8 kg of oxygen and gives 15.6 kg of fossil CO₂ (*calculated*).
- **The split between evaporation and biodegradation is OPEN.** It decides both the CO₂ and the organic vapour emission.
- **The service is deployed at field scale.** One documented site treated 5,000 t of soil, but the
  same project's respiration test does not confirm that biodegradation caused the whole loss.
- **Energy is a design estimate:** 3 to 9 kWh/t for the blower. We found no metered value.

Numbers in brackets refer to the [source register](#source-register). *Calculated* marks our arithmetic, **ASSUMED** our
own choices and **OPEN** what we could not source. Tonnes are metric.

## Service and why this one

"Bioremediation" names a group of treatments. A pile has a gate, a weighed feed and a testable output, so it can be
balanced per tonne. Treatment in the ground has no such gate, and land farming needs more area ([1], p. IV-3).

| Neighbouring entry | Difference |
| --- | --- |
| [Brief 1242](1242-soil-remediation.md), soil washing | Moves metals out of sand; destroys nothing. Metals are not treated here |
| [Brief 1266](1266-organic-waste-treatment.md), biowaste composting | Feed is food and garden waste, its carbon is biogenic and compost is the output |
| `wwtp-mle`, `wwtp-a2o`, `wwtp-adm1`, `utility-wwtp` | Treat water or sludge. `utility-wwtp` can take this service's leachate |

| Item | Definition | Basis |
| --- | --- | --- |
| Functional unit | Treatment of **1,000 kg of accepted soil, counted dry**, including removal of 5.5 kg TPH | **ASSUMED** |
| Accepted soil | Excavated, diesel-range or heavier petroleum, up to 10,000 mg TPH/kg, metals below 2,500 mg/kg, pH 6 to 8 | Limits from [1], pp. IV-9, IV-15; product range **ASSUMED** |
| Not accepted | Petrol, chlorinated solvents, soil needing dilution to meet the limit | **ASSUMED** |
| Reference feed | 6,000 mg TPH/kg | **ASSUMED**, rounded from the 6,145 mg diesel/kg of a real 8,000 m³ biopile project [2] |
| Treated soil | At most 500 mg TPH/kg, by composite sampling before release | **ASSUMED** criterion |

The 500 mg/kg criterion is the Swedish generic upper limit for less sensitive land, as cited in [3], p. 829. The US Navy
manual gives 500 to 1,000 mg/kg as the usual target of a 3-month cycle and 100 to 500 mg/kg as possible in 4 to 6
months [4], p. 14. The legal limit is always local. The removal of 92% stays below the 95% that US EPA calls very
difficult to exceed [1], p. IV-15.

EPA advises blending soil above 10,000 mg/kg with clean soil [1], p. IV-15. Dilution lowers the concentration without
removing anything, so **clean soil added must never count as treated soil**.

## Deployment evidence

All rows are field scale. No laboratory result is used in this brief.

| Site | Treated | Start → end | Duration | Source |
| --- | --- | --- | --- | --- |
| Czechowice refinery, Poland (US Department of Energy and Polish institute) | 5,000 t soil | 148 → 28.1 t TPH, or *calculated* 29,600 → 5,600 mg/kg | 20 months stated | [5], pp. 425 and 429 |
| Diesel site, biopiles | 8,000 m³ | 6,145 mg/kg → **OPEN** | 2 years | [2], abstract |
| Jet-fuel site, five real-scale treatments | **OPEN** | above 5,000 → below 500 mg/kg in two of the five | 5 months | [6], abstract |
| Marine Corps center, Bridgeport, California, heap pile | 7,000 yd³ (*calculated* 5,350 m³) | **OPEN** → 120 ppm | 20 months | [7] |

The jet-fuel site supports the selected start, end and duration. The Polish site gives the best quantities, but it is
not a template for this service:

- The soil was acidic refinery sludge, well above our acceptance limit, and part of the pile had only passive aeration.
- The paper says respiration agreed with the measured losses ([5], p. 431). The project report says the best point of
  one respiration test gave 2.9 mg/kg/day, about **a hundred times less** than the rate from the TPH inventory
  ([8], p. 6-13). The report also describes waterlogged soil and uneven air flow.
- The case therefore shows **removal**. It does not prove that all 120 t was biodegraded.

## Gate and boundary

The gate is contaminated soil unloaded at the treatment pad.

| Stage | Inside? | Note |
| --- | --- | --- |
| Excavation and transport to the pad | **No** | Depends on the site. Report beside the result; the distance is **OPEN** |
| Screening, mixing in nutrients and water, building the pile | Yes | Machine diesel |
| Liner, cover, aeration pipes | Yes | Consumables, or spread over batches on a reused pad |
| Aeration, moisture control, monitoring | Yes | Blower electricity |
| Off-gas release or carbon filter | Yes | Emission to air, or spent carbon to treatment |
| Leachate | Yes, to the drain | Reused in the pile; any surplus goes to wastewater treatment |
| Dismantling and loading of treated soil | Yes | Machine diesel |
| Transport and use of treated soil | **No** | No credit for replaced fill |
| Soil that fails the criterion | Yes | Treated again, or sent to landfill; the share is **OPEN** |

What leaves: treated soil with 0.5 kg of TPH, exhaust air with CO₂ and hydrocarbon vapour, surplus leachate,
oversize, used plastic and any spent carbon. The oversize mass is **OPEN**.

## Screening balance per tonne of dry soil

### Stoichiometry

Diesel-range TPH is represented by C₁₂H₂₃ (**ASSUMED**), 86.1 wt% carbon. EPA uses about 90% ([1], p. IV-12) and the Navy
worksheet 80% ([4], p. 40).

C₁₂H₂₃ + 17.75 O₂ → 12 CO₂ + 11.5 H₂O

Per kg degraded: 3.395 kg O₂ in, 3.156 kg CO₂ and 1.238 kg H₂O out (*calculated*). The Navy manual uses hexane and
gets 3.5 kg O₂ ([4], p. 115). The base case assumes complete oxidation (**ASSUMED**). Every 10% of the degraded carbon that stays
in the soil as biomass lowers the oxygen and CO₂ by about 10%.

### Hydrocarbon and carbon

- In: 1,000 kg × 6,000 mg/kg = 6.000 kg TPH, × 0.8614 = 5.169 kg C.
- Left in the soil: 0.500 kg TPH. This applies 500 mg/kg to the feed mass, ignoring the 0.55% mass loss.
- Removed: 6.000 − 0.500 = **5.500 kg**.
- Evaporated: 10% of the removed mass (**ASSUMED**) = 0.550 kg. Biodegraded: 5.500 − 0.550 = 4.950 kg.

| Where the TPH goes | TPH, kg | Carbon, kg | Share of carbon |
| --- | ---: | ---: | ---: |
| Residual in treated soil | 0.500 | 0.431 | 8.3% |
| Evaporated, not degraded | 0.550 | 0.474 | 9.2% |
| Biodegraded to CO₂ | 4.950 | 4.264 | 82.5% |
| **Sum = feed** | **6.000** | **5.169** | **100%** |

This closes because evaporation is assumed and degradation is found by difference. It is not a measured closure.
Leached hydrocarbon is set to zero (**ASSUMED**).

- Oxygen: 4.950 × 3.395 = **16.8 kg**, which is the oxygen in 56 Nm³ of air (20.95 vol% O₂, 0 °C, 101.325 kPa).
- CO₂: 4.950 × 3.156 = **15.6 kg, all fossil**, because the carbon comes from petroleum. That a microbe releases it does
  not make it biogenic.
- Water formed: 4.950 × 1.238 = 6.1 kg.

CO₂ from the soil's own organic matter or from wood chips is biogenic. It is **OPEN**, must be booked separately, and
would raise the oxygen demand.

### Evaporation sensitivity

EPA states that petrol mostly evaporates, that biodegradation matters more than evaporation for diesel and
kerosene, and that heavier oils do not evaporate ([1], p. IV-1). At the jet-fuel site, compounds below 12 carbon
atoms were lost mainly by volatilisation ([6], abstract). Neither source gives a mass split, so it is **OPEN**.

| Evaporated share of removed TPH | Vapour, kg | Degraded, kg | O₂, kg | Air, Nm³ | Fossil CO₂, kg |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0% | 0 | 5.50 | 18.7 | 62 | 17.4 |
| **10% (base)** | **0.55** | **4.95** | **16.8** | **56** | **15.6** |
| 30% | 1.65 | 3.85 | 13.1 | 44 | 12.2 |
| 50% | 2.75 | 2.75 | 9.3 | 31 | 8.7 |

All rows are *calculated*. A lower CO₂ figure here means more vapour, not a better treatment.

### Nutrients

EPA gives C:N:P from 100:10:1 to 100:1:0.5 by mass ([1], pp. IV-11 to IV-12). Base case: 100:10:1 on the 5.169 kg of
feed carbon, with no credit for nutrients already in the soil (**ASSUMED**).

| Ratio | N, kg | P, kg |
| --- | ---: | ---: |
| **100:10:1 (base)** | **0.517** | **0.052** |
| 100:1:0.5 (low end) | 0.052 | 0.026 |
| 100:15:1 (Navy default, [4], p. 40) | 0.775 | 0.052 |

As fertiliser, the base case needs *calculated*:

- **Diammonium phosphate: 0.235 kg.** The grade of `diammonium-phosphate-1` has 20.3% N and 50.3% P₂O₅, which is 21.95% P:
  0.0517 / 0.2195 = 0.235 kg. It also brings 0.048 kg N.
- **Urea: 1.02 kg** at 46% N ([4], p. 55): (0.517 − 0.048) / 0.46.

Two emissions follow from the fertiliser and must not be cut off:

- **Urea carbon:** hydrolysis releases 1.02 × 44.01 / 60.06 = 0.75 kg CO₂. It is outside the petroleum carbon table.
- **N₂O:** the fraction of nitrogen lost as N₂O in a biopile is **OPEN**. An illustrative 1% (**ASSUMED**) gives 0.008 kg.
  The [system model](../system-model.md) never allows N₂O to be cut. Ammonia and nitrate losses are also **OPEN**.

### Water

EPA's working range is about 12 to 30 wt% moisture ([1], p. IV-10). Raising soil from 12% to 15% moisture on a wet basis
(**ASSUMED**) takes 1,000/0.85 − 1,000/0.88 = **40 kg** of water. The Navy manual expects a covered pile to lose only 1 to 2%
moisture in 3 to 4 months and normally needs no further water ([4], p. 7). Net evaporation is **OPEN**.

## Energy, materials and off-gas

The reference design is the Navy's standard pile: 382 m³ of soil with one 1,120 W blower that moves about 120 scfm, or
3,400 standard L/min ([4], pp. 34 and 38). At the manual's default density of 1,400 kg/m³ ([4], p. 40), taken as dry, it holds
535 t. The cycle is 6 months, the long end of the manual's 4 to 6 months.

| Input per tonne of dry soil | Value | Basis and status |
| --- | ---: | --- |
| Blower, running all the time | 9.2 kWh | *Calculated*: 1.12 kW × 4,380 h / 535 t. **ASSUMED** full nameplate load; motor loss ignored |
| Blower, 8 h per day | 3.1 kWh | *Calculated*. Eight hours a day was the practice at the Polish site ([8], p. 6-12) |
| Diesel for handling | 0.63 L | **ASSUMED**: three passes at 0.21 L/t |
| CO₂ from that diesel | 1.6 kg | *Calculated* with the library's 2.628 kg CO₂/L [9] |
| HDPE liner and cover, used once | 1.2 kg | *Calculated* below |
| Aeration pipes, berm, clean soil base | **OPEN** | Listed in [4], p. 33; not converted to mass |
| Pumps and monitoring | **OPEN** | |

- **Air:** the two blower cases supply about 1,670 and 560 m³/t, roughly 30 and 10 times the oxygen demand.
  Excess air strips more vapour, so blower hours and the evaporated share should be varied together.
- **Rate check:** 5,500 mg/kg in 182.5 days is 30 mg/kg/day, inside the 20 to 60 mg/kg/day reported for biopiles in [5],
  p. 431.
- **Diesel per pass:** a Swedish study estimated 2 L to excavate 9.6 t ([3], p. 831), which is 0.21 L/t. The same rate is
  applied to building, mixing and dismantling. Excavation itself, outside the gate, would add another 0.21 L/t.
- **Plastic:** a 60-mil liner under the 50 × 60 ft base is 404 kg, and a 20-mil cover of 75 × 75 ft is 252 kg, at an
  **ASSUMED** 950 kg/m³. The sizes and thicknesses are the manual's ([4], pp. 35 and 48). Together 656 kg / 535 t = 1.2 kg/t.
  A permanent pad divides the liner by its number of batches, which is **OPEN**.
- **Off-gas:** the base case releases the 0.55 kg of vapour untreated (**ASSUMED**). The manual says treatment may be unnecessary for diesel
  and heavier fuels, and cites exhaust falling from 733 to below 2 ppmv within 3 weeks ([4], p. 7). If a permit requires
  carbon, an **ASSUMED** loading of 0.1 kg vapour per kg would need 5.5 kg of activated carbon per tonne of soil. That
  would be the largest purchased material here, so the real loading matters.
- **Leachate:** the quantity is **OPEN**. The manual expects very little from a covered pile ([4], p. 6). The Polish pile,
  which took in rain, gave leachate with 229 to 349 mg/L of chemical oxygen demand ([8], Table 6.5).

## How it would enter the library

Under section 3 of the [system model](../system-model.md), waste treatment without recovery stays with the producer of the
waste. Nothing in that page needs to change.

- **Reference flow:** soil treated, per kg of dry feed. `utility-wwtp` already works this way: its product is the
  treatment service, and its reference flow is a feed.
- **Link:** a consumer's contaminated soil would point to an entry in `lci/mappings.yaml` marked `treatment: true`. An
  output never links to a supply.
- **Treated soil:** no product and no credit. If it is used as fill, it leaves without burden or credit under the cut-off.
- **One removal per dataset:** nutrients, oxygen and CO₂ scale with the TPH removed, while the plastic, diesel and most
  blower power scale with tonnes of soil. A dataset for 6,000 mg/kg does not fit 1,000 mg/kg.

| Flow | Existing entry |
| --- | --- |
| Urea | `urea-1` |
| Diammonium phosphate | `diammonium-phosphate-1`; background key `diammonium-hydrogen-phosphate` |
| Electricity | Key `electricity`. The blower's 110/220 V supply suggests `electricity-low-voltage` |
| Diesel | Key `diesel` for the fuel supply, now used by the lorry activity only. Exhaust is added in the dataset. `hydrotreating-1` makes a diesel blendstock |
| HDPE | `polyethylene-1`; sheet extrusion is **OPEN** |
| Activated carbon, if used | Key `activated-carbon` |
| Surplus leachate | Key `wastewater`, or `utility-wwtp` |
| Rejected soil and used plastic | Keys `hazardous-waste-landfill`, `inert-waste-landfill` or `incineration-cNN`, by the waste's classification |

## Open points

1. **Fate of the hydrocarbon:** measured exhaust flow with hydrocarbon and CO₂ content over a whole batch.
2. **Metered electricity** per tonne. The Polish site fitted a meter ([8], p. 6-13), but we found no reading in the report.
3. **Carbon left as biomass** or as partly oxidised products that a TPH test does not see.
4. **N₂O, ammonia and nitrate** from the added fertiliser.
5. **Wet or dry basis** of the 6,145 mg/kg in [2]; the abstract does not say. We treat it as dry.
6. **Machine diesel** for a full cycle, and the number of batches per liner.
7. **Leachate quantity**, share of soil that fails, and the legal limit for a chosen country.
8. **Site records:** full text of [2] and [6]. We read only the public abstracts.
9. **A second open balance:** an Irish project with seven piles (PMC10160625) answered with a captcha and was not read.

Hazards such as vapour, dust and contact with contaminated soil are not assessed.

**Recommended next deliverable:** a one-batch data sheet for one named biopile site, with weighbridge tonnes, moisture,
TPH before and after, exhaust gas, electricity and diesel. Start a process entry only if that data narrows the
evaporation split. Otherwise a screening treatment activity, with the sensitivity above, is the honest limit.

## Source register

All web sources were opened on 2026-12-31. Only individual facts are used, in our own words; no table or figure is copied.

| No. | Source and place | Used for | Reuse basis |
| --- | --- | --- | --- |
| 1 | US EPA, [*How to Evaluate Alternative Cleanup Technologies for UST Sites*, chapter IV Biopiles](https://www.epa.gov/sites/default/files/2014-03/documents/tum_ch4.pdf), October 1994, pp. IV-1, IV-3, IV-9 to IV-15 | Limits, moisture, C:N:P, evaporation by fuel | US government publication, facts only |
| 2 | Toffoletto, Deschênes and Samson (2005), [LCA of ex-situ bioremediation of diesel-contaminated soil](https://link.springer.com/article/10.1065/lca2004.09.180.12), abstract | Volume, start concentration, duration | Copyright retained, facts only |
| 3 | Tajam, Jonsson and Fröling (2010), [Small scale in-situ bioremediation of diesel contaminated soil](https://www.diva-portal.org/smash/get/diva2:371482/FULLTEXT01), pp. 829 and 831 | Swedish limit, excavator diesel | Open to read, facts only |
| 4 | US Navy NFESC, [*Biopile Design and Construction Manual*, TM-2189-ENV](https://clu-in.org/download/techfocus/bio/Biopile-design-and-construction-1996-tm-2189.pdf), 1996, printed pp. 6, 7, 14, 33 to 40, 48, 55, 115 | Pile, blower, liner, targets, nutrients | US government publication prepared by Battelle, facts only |
| 5 | Hazen et al., [Biopiles for remediation of petroleum-contaminated soils: a Polish case study](https://www.osti.gov/etdeweb/servlets/purl/20364832), pp. 425 (Table 3), 429 and 431 | Treated quantity, inventory, rates | Copyright status not stated, facts only |
| 6 | Gallego et al. (2011), [Full-scale remediation of a jet fuel-contaminated soil](https://link.springer.com/article/10.1007/s11270-010-0579-6), abstract | Start, end, duration, evaporation below C12 | Copyright retained, facts only |
| 7 | Federal Remediation Technologies Roundtable, [Table 3-7, completed ex-situ biological projects](https://frtr.gov/matrix2/section3/table3_7_fr.html), Bridgeport row | Volume and end concentration | US government publication, facts only |
| 8 | US Department of Energy and IETU, [*Bioremediation of petroleum hydrocarbon-contaminated soils, comprehensive report*](https://www.osti.gov/servlets/purl/803751), December 1999, pp. 6-12 and 6-13, Table 6.5 | Blower practice, respiration test, leachate | US government-sponsored report, facts only |
| 9 | Library file [`lci/open/lorry.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/lorry.yaml), from the UK Government conversion factors 2026 | CO₂ per litre of diesel | Open Government Licence v3.0 |

Sources 5 and 8 describe the same project and are not independent of each other. Sources 1, 2, 4 and 6 are separate from
it. The Kirk-Othmer chapter *Bioremediation* ([work DOI](https://doi.org/10.1002/0471238961)) was used only as a title;
its edition and chapter DOI are **OPEN**.
