# Cyclohexane by liquid-phase hydrogenation of benzene

[Issue #940](https://github.com/ChemE-as-Code/process-library/issues/940) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use liquid-phase hydrogenation of benzene over suspended nickel, with a vapour-phase finishing reactor, as the reference case. Build it as a variant of `cyclohexane-1`, not as a new process.**

- **Scale is shown.** In 1991, 23 plants with 1.8 million t/a in total ran the liquid-phase process of Institut Français du Pétrole (IFP) (1).
- **Feed use is the same as in `cyclohexane-1`.** Benzene agrees within 0.1% and hydrogen within about 1%. The differences are in steam, compression and catalyst.
- **The patent example does not carry over directly.** At its 200 °C and 40 kg/cm², our estimate needs 43% excess hydrogen to carry the product out as vapour. The example uses 30% ([details](#hydrogen-excess-and-temperature)).

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne. Pressures in kg/cm² are read as absolute (**ASSUMED**); 40 kg/cm² is 39.2 bar.

## Overlap with the library

`cyclohexane-1` already covers gas-phase hydrogenation in a multitubular reactor. Its coverage note names two routes that are not covered:

| Open route | Decision | Reason |
| --- | --- | --- |
| **Liquid-phase hydrogenation with a finishing reactor** | **Selected** | Proven in many plants, meets the 99.9% grade, and has open patents with conditions |
| Recovery from petroleum fractions | Not selected | A minor source of lower purity. It needs a refinery or cracker around it, so cyclohexane is one of many products |

The [hydrogenation brief (#1452)](1452-hydrogenation-section.md) keeps this issue as an overlap lead. **The overlap is confirmed:** this case would use its slurry reactor and gas loop, plus a vapour-phase finishing bed.

## Product, feed and boundary

### Selected grade

| Property | Limit | Source |
| --- | ---: | --- |
| Cyclohexane | at least 99.90 wt% | (2) |
| Benzene | at most 50 mg/kg | (2) |
| Methylcyclopentane | at most 150 mg/kg | (2) |
| Methylcyclohexane | at most 200 mg/kg | (2) |
| Sulfur | at most 1 mg/kg | (2) |

A second producer sells to nearly the same limits (3). Its methylcyclopentane limit also counts 2,4-dimethylpentane.

### Basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of liquid cyclohexane of the grade above, at 40 °C at the plant gate | Selected |
| Capacity | 100,000 t/a in 8,000 h/a | **ASSUMED**, equal to `cyclohexane-1`. The 1991 IFP plants averaged 78,000 t/a (*calculated* from (1)) |
| Benzene | Grade sold for cyclohexane: at least 99.90 wt%; toluene plus methylcyclohexane at most 150, methylcyclopentane 100, n-hexane 80 and sulfur 1.0 mg/kg | (4) |
| Hydrogen | 99.9 mol%, rest nitrogen, 28.5 bar, 40 °C | Product of `hydrogen-1` |

**Inside:** hydrogen make-up and recycle compressors, slurry reactor with cooling loop, finishing reactor, effluent cooling, high-pressure separator, stabiliser, steam generation.

**Outside:** benzene and hydrogen production, sulfur removal, catalyst manufacture and metal recovery, storage, fuel-gas users, cyclohexane oxidation.

```text
 benzene -----------------+     +--> steam, up to 10 bar
                          v     |
 hydrogen --> [1 Slurry reactor, 210 C] <--> [2 Cooler, circulated slurry]
                ^         |
                |         | vapour: cyclohexane, hydrogen, 1.5% of the benzene
                |         v
                |   [3 Finishing reactor, fixed bed]
                |         |
                |         v
                |   [4 Effluent cooling] --> steam, 6 bar
                |         |
                |         v
                +-- [5 High-pressure separator] --> purge to fuel gas
                          |
                          v
                    [6 Stabiliser] --> light ends to fuel gas
                          |
                          v
                    1 t cyclohexane
```

This outline is our own arrangement of the steps in (5). Steam levels are set [below](#heat-of-reaction-and-steam).

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Liquid phase, suspended Raney nickel, then a fixed bed** | 23 IFP plants, 1.8 million t/a, in 1991. World capacity was 5.1 million t/a in 1995 (1, para. 0003) | 200 °C and 40 kg/cm² in both reactors, 0.01% benzene in the product (5, Example 1). 200–225 °C and 50 bar in plants (6, col. 1) | **Selected** |
| Liquid phase, soluble nickel, then a fixed bed | 38 units licensed by 2010 (7); a 2022 trade article claims more than 35 units and over half of world capacity (8). The older Raney nickel plants may be included | Catalyst is injected continuously; reaction heat makes steam (7). Conditions are **OPEN** | Current licensed form of the same route. Catalyst data are not public |
| Liquid feed over a fixed bed, then a second bed | **OPEN** as a plant. Run for 2,000 h (9, Example 1) | 160 °C in, 220 °C out, 28 kg/cm²; 99.6% conversion in the first bed, 12 ppm benzene in the product (9) | Alternative without slurry handling |
| Gas phase | Developed by Arco, DSM, Toray, Houdry and UOP (6, col. 1). Capacity by plant is **OPEN** | About 30 bar (6). Heat removed by steam raising or recycled cyclohexane (10) | Covered by `cyclohexane-1` |
| Recovery from petroleum fractions | Operated by Humble Oil, Shell and Atlantic Richfield (6, col. 1). Capacity is **OPEN** | Distillation alone gave 85% purity, and nearly 98% with isomerisation of methylcyclopentane (6, col. 1) | [Compared below](#petroleum-route) |

- **US plants in 1993** held 30–100 million gallons a year each (10, Table 5-3), or about 88,000–293,000 t/a (*calculated* at 0.774 kg/L). The report does not say which route each plant used.
- **European capacity** was 1.372 million t/a in 2013 (11, p. 189), not split by route.
- **Benzene hydrogenation dominates.** It supplied about 80–85% in the 1980s (6, col. 1). A producer now calls the petroleum share small and of lower purity (12).

## Mass balance per tonne

**Reaction:** C₆H₆ + 3 H₂ → C₆H₁₂. One tonne of pure cyclohexane needs 928.1 kg of benzene and 71.9 kg of hydrogen.

### Assumptions

| Item | Value | Basis |
| --- | --- | --- |
| Slurry reactor | 210 °C, 40 kg/cm² | **ASSUMED**, within 80–250 °C and 1–100 atm (5) |
| Hydrogen at the reactor inlet | 40% above stoichiometric | **ASSUMED**; (5) prefers 10–100% |
| Conversion in the slurry reactor | 98.5% | *Calculated* from the benzene to cyclohexane ratio of 0.015 in (5, Example 1) |
| Benzene in the product | 50 mg/kg | Grade limit. 12 ppm was reached in (9) |
| Methylcyclopentane formed | 50 mg/kg of product | **ASSUMED** |
| Feed impurities | At their limits in (4). Toluene becomes methylcyclohexane; the rest passes through | **ASSUMED** |
| Separator | 40 °C, 2 bar below the reactor | **ASSUMED** |
| Purge | 4% of the separator gas | **ASSUMED**, equal to `cyclohexane-1` |
| Stabiliser | One flash at 40 °C and 3.2 bar | **ASSUMED**; stands in for a column |

Phase equilibrium uses the Peng-Robinson equation (`thermo` 0.6.1) with all interaction parameters at zero. It has not been checked against data for hydrogen in cyclohexane, so the purge and light ends are rough.

### Screening case

| In | Calculation | kg |
| --- | --- | ---: |
| Benzene, contained | (999.47 + 2.72 + 0.05) / 84.159 × 78.112 + 0.05 | 930.28 |
| Impurities in the benzene | 330 mg/kg | 0.31 |
| Hydrogen | 72.02 for benzene + 0.01 for toluene + 1.74 lost | 73.77 |
| Nitrogen in the hydrogen | 0.1 mol% | 1.03 |
| **Total in** | | **1,005.39** |

| Out | Hydrogen | Nitrogen | Cyclohexane | Other | kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Product | 0.05 | 0.07 | 999.47 | 0.42 | 1,000.00 |
| Purge gas | 1.13 | 0.53 | 0.46 | 0.00 | 2.12 |
| Light ends | 0.57 | 0.44 | 2.26 | 0.00 | 3.26 |
| **Total out** | **1.74** | **1.03** | **1,002.19** | **0.42** | **1,005.38** |

**Residual: 0.01 kg, or 0.001%,** from rounded molar masses. Carbon closes at 858.5 kg on both sides. The closure shows that the arithmetic is consistent, not that a plant performs this way.

- **Other in the product:** 0.15 kg methylcyclohexane, 0.14 kg methylcyclopentane, 0.07 kg n-hexane and 0.05 kg benzene.
- **Purity is 99.95 wt%,** inside the grade.
- **2.4% of the hydrogen is lost** to purge, light ends and product.
- **Benzene use matches the licensor.** It states 1.075 kg of cyclohexane per kg of benzene (7), which is 930.2 kg per tonne.
- **Catalyst use is OPEN.** So are spent catalyst, nickel in the product and any water purge.

### Two purity limits to watch

- **Methylcyclopentane.** The benzene may already bring 93 mg per kg of product. That leaves only 57 mg/kg for formation in the reactors.
- **Toluene.** `hda-1` benzene has 0.1 mol% toluene. `cyclohexane-1` ends with 0.12 wt% methylcyclohexane from it, about six times the limit here. The selected benzene grade gives 149 mg/kg.

### Sensitivity to the purge

| Purge | Hydrogen, kg | Benzene, kg | Nitrogen in the loop |
| ---: | ---: | ---: | ---: |
| 1% | 72.9 | 930.4 | 5.2 mol% |
| **4%** | **73.8** | **930.7** | **3.3 mol%** |
| 10% | 75.5 | 931.3 | 1.9 mol% |

These rows are per tonne of contained cyclohexane, without impurities.

## Hydrogen excess and temperature

The product leaves the slurry reactor as vapour, so gas must carry it out. The excess needed at least (*calculated*, same model):

| Pressure | 200 °C | 210 °C | 220 °C |
| --- | ---: | ---: | ---: |
| 28 kg/cm² | 24% | 17% | 11% |
| **40 kg/cm²** | 43% | **32%** | 23% |
| 50 bar | 58% | 45% | 34% |

- **At 30% excess and 200 °C** (5, Example 1), our model leaves about 13% (by mole) of the stream liquid at 40 kg/cm². The liquid level would then rise, but the patent reports a constant volume. The property model or the reported conditions may be off. This is **OPEN**.
- **We use 210 °C and 40% excess** to stay above the limit with a small margin.

The finishing reactor heats up as it converts the remaining benzene (*calculated*, no cooling):

| Slurry reactor conversion | Finishing outlet |
| ---: | ---: |
| **98.5%** | **224 °C** |
| 95% | 255 °C |

**Conversion in the first reactor sets the outlet temperature.** One source gives about 230 °C as the upper limit to keep methylcyclopentane low (6, col. 1). Another gives 235 °C for less than 100 ppm benzene (13, col. 1). At 95%, a figure cited for several processes (6), the finishing bed would need more gas, a cooler inlet or its own cooling.

## Heat of reaction and steam

**Reaction heat: 205.3 kJ/mol at 25 °C as gas, or 2.44 GJ per tonne** (*calculated* with the formation enthalpies of `cyclohexane-1`).

| Heat, per tonne | GJ | Level | Use |
| --- | ---: | --- | --- |
| Slurry reactor | 1.70 | 210 °C | Steam up to 10 bar (180 °C), leaving 30 K for heat transfer |
| Effluent, from 224 to 169 °C | 0.30 | Condensing from 201 °C | Steam at 6 bar (159 °C), with a 10 K approach |
| Effluent, from 169 to 40 °C | 0.45 | Below 169 °C | Cooling water, or benzene preheating |
| **Total** | **2.45** | | |

- **Steam: 0.55 kWh per kg of product**, of which 0.47 at up to 10 bar.
- **Preheating the benzene to 150 °C** with the effluent moves 0.19 GJ/t into the slurry reactor and raises steam to 0.61 kWh/kg.
- **Losses, blowdown and stabiliser heat are not included** and are **OPEN**.
- **Power: 16.4 kWh/t** (*calculated*): 13.5 for hydrogen make-up from 28.5 to 40.2 bar, 1.1 for recycle, 1.8 for the benzene pump. Efficiencies are **ASSUMED** as in `cyclohexane-1`. The slurry pump is **OPEN**.

## Comparison with `cyclohexane-1`

Per kg of cyclohexane product, with hydrogen counted as pure H₂ and steam as heat raised, before any use inside the plant. Values for `cyclohexane-1` come from its `README.md` and `DESIGN.md` (D-008, D-013, D-015).

| Quantity | `cyclohexane-1`, gas phase | This case, liquid phase |
| --- | ---: | ---: |
| Benzene feed, kg | 0.931 | 0.931 |
| Hydrogen, kg | 0.0746 | 0.0738 |
| Steam raised, kWh | 0.660 at 6 bar | 0.554: 0.472 at up to 10 bar, 0.082 at 6 bar |
| Steam with feed preheating, kWh | included above | 0.606 |
| Power, kWh | 0.0038 | 0.0164 |
| Power with hydrogen supplied at loop pressure, kWh | 0.0038 | 0.0030 |
| Hydrogen at the reactor inlet, times stoichiometric | 1.75 | 1.40 |
| Product purity, wt% | 99.86 | 99.95, from purer benzene |

- **Feeds cannot justify a second entry.** Both are set by the same reaction. The small hydrogen gap comes from the smaller gas loop.
- **Steam is a trade of amount against level.** The gas-phase case preheats its feed with the effluent and raises all steam at 6 bar. The licensor claims more steam for the liquid phase than for gas-phase plants (7). Our screening does not show this against `cyclohexane-1`.
- **Power depends on the hydrogen supply.** `cyclohexane-1` runs at 28 bar and needs no make-up compressor. At 28 kg/cm² this case would not need one either.

**Verdict: a variant of `cyclohexane-1`.** Feeds, product, boundary and co-product are the same. A separate process would be justified only with plant data for the slurry reactor and its catalyst use. Whether to build the variant is a decision for a person.

## Petroleum route

A Phillips patent gives a worked balance for naphtha, linked to a cracker (14, table in cols. 3–4). In lb/h:

| Item | Value |
| --- | ---: |
| Naphtha feed, printed total | 2,582 |
| Naphtha feed, sum of its components | 3,582 |
| Hydrogen, from streams 18 and 20 | 24 |
| Cyclohexane in the product | 876 |
| Product stream, 99.1 wt% cyclohexane | 884 |
| Olefin and light product | 2,212 |
| Heavy product | 508 |

- **The printed feed total looks like a misprint.** With 3,582 lb/h, inputs of 3,606 and outputs of 3,604 agree within 0.1%. With 2,582 they do not.
- **Use per tonne of cyclohexane:** 4.09 t of naphtha and 27 kg of hydrogen, with 2.53 t of olefins and light gas and 0.58 t of heavy product (*calculated*).
- **The balance is idealised.** It turns all methylcyclopentane into cyclohexane, and about a quarter of the product comes from benzene made in the cracker.
- **The product misses the 99.9% grade.** Extractive distillation in another patent gives 95 to 99.5% (15, col. 3).
- **Energy, purge and solvent use are OPEN.** This route belongs with a refinery or cracker study.

## Library links

| Entry | Relation |
| --- | --- |
| `hda-1`, `btx-1` | Benzene. **Neither meets the grade selected here.** `hda-1` has 0.1 mol% toluene; `btx-1` has 0.03% toluene and 0.11% non-aromatics |
| `hydrogen-1` | Hydrogen at 28.5 bar. It needs compression for the 40 kg/cm² case |
| `catalytic-reforming-1` | Possible hydrogen source. Its light gases would raise the purge |
| `isopropanol-1` | Present user, as make-up for its entrainer |
| `cyclohexanone-1`, `adipic-acid-1`, `caprolactam-1` | `cyclohexanone-1` starts from phenol. Oxidation of cyclohexane ([#941](https://github.com/ChemE-as-Code/process-library/issues/941)) would link this product to the nylon chain |
| `hexamethylenediamine-1` | Existing example of Raney nickel in a slurry |

## Hazards to address in a design

**Not assessed.** This is a starting list from general knowledge, not from a hazard study.

- **Runaway.** Loss of slurry circulation or cooling stops heat removal while hydrogen and benzene still react.
- **Benzene breakthrough.** Poor conversion in the slurry reactor overheats the finishing bed.
- **Hydrogen at about 40 bar.** Leaks, fire, explosion and hydrogen attack on steel.
- **Raney nickel.** It can ignite in air when dry. Charging, filtering and disposal need inert, wet handling. Nickel is also toxic.
- **Nickel carbonyl.** Carbon monoxide in the hydrogen may form it on nickel at low temperature, for example during shutdown.
- **Benzene.** It causes cancer, so leaks, sampling and drains need closed systems.
- **Cyclohexane.** Its vapour is highly flammable, and hot liquid released from the loop would flash into a large cloud.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. Plant data for benzene, hydrogen, steam and power use.
2. Raney nickel use, life and disposal, and nickel in the product.
3. Purge and light-ends flows with a real make-up hydrogen.
4. Methylcyclopentane formed at 200–225 °C in the slurry reactor.
5. A benzene source in the library that meets the selected grade.
6. Named plants with capacity and route, for all three routes.

**For Tier 2** (flowsheet and simulation):

1. Measured solubility and vapour-liquid data for hydrogen and cyclohexane at 200–225 °C, to settle the hydrogen excess.
2. Reaction rates and gas-liquid mass transfer in the slurry.
3. Circulation rate, heat-transfer area and pump power of the cooling loop.
4. A stabiliser column with its heat demand.
5. The best pressure: 28 kg/cm² saves compression, but its effect on reaction rate is unknown.
6. A way to model the slurry reactor. `cyclohexane-1` rejected this route partly because DWSIM's conversion reactor has no two-phase model (D-001).

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Read on 29 December 2026. Patents were read as USPTO page images unless noted.

| No. | Source | Read |
| --- | --- | --- |
| 1 | [EP 2 179 980 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2179980NWA1/document.xml) | Paras. 0002–0003, background only. A secondary source for the plant count |
| 2 | Chevron Phillips Chemical, [cyclohexane specification](https://www.cpchem.com/sites/default/files/2023-04/spec_Cyclohexane.pdf), October 2019 | Whole sheet |
| 3 | Reliance Industries, [cyclohexane specification](https://www.ril.com/sites/default/files/2024-01/Cyclohexane-spec.pdf) | Whole sheet |
| 4 | Chevron Phillips Chemical, [benzene specification, cyclohexane grade](https://www.cpchem.com/sites/default/files/2020-04/Benzene%20Cyclo%20Grade_0.pdf), September 2019 | Whole sheet |
| 5 | Institut Français du Pétrole, [US 3,202,723](https://patents.google.com/patent/US3202723A/en), 1965 | Whole patent; Example 1 in col. 4 |
| 6 | Chinese Petroleum Corp., [US 4,731,496](https://patents.google.com/patent/US4731496A/en), 1988 | Cols. 1–4. Background, so secondary for plant practice |
| 7 | Petrochemical Processes 2010, Gulf Publishing, entry "Cyclohexane" (Axens) | PDF p. 103. Licensor's own description |
| 8 | [Decarbonisation Technology, August 2022](https://ptqmagazines.digitalrefining.com/view/200571133/72/), p. 70 | One paragraph. Trade literature |
| 9 | Institut Français du Pétrole, [US 3,597,489](https://patents.google.com/patent/US3597489A/en), 1971 | Whole patent; Example 1 in cols. 2–3 |
| 10 | US EPA, [Locating and Estimating Air Emissions from Sources of Benzene](https://www.epa.gov/sites/default/files/2020-11/documents/benzene_pt1.pdf), EPA-454/R-98-011, 1998 | Section 5.2, pp. 5-20 to 5-26. Capacities as of January 1993 |
| 11 | European Commission JRC, [LVOC BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf), JRC109279, 2017 | Pp. 189 and 209, in an archived copy |
| 12 | Chevron Phillips Chemical, [cyclohexane product page](https://www.cpchem.com/what-we-do/solutions/aromatics/products/cyclohexane) | Section on manufacture |
| 13 | Texaco Chemical, [US 5,189,233](https://patents.google.com/patent/US5189233A/en), 1993 | Whole patent |
| 14 | Phillips Petroleum, [US 3,406,217](https://patents.google.com/patent/US3406217A/en), 1968 | Whole patent |
| 15 | Esso Research and Engineering, [US 2,846,485](https://patents.google.com/patent/US2846485A/en), 1958 | Whole patent |

**Not used:** Ullmann and Kirk-Othmer were not opened. No value was taken from a licensed database.
