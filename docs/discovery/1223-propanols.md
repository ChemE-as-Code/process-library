---
stage: design-brief/v1
issue: 1223
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# n-Propanol by hydrogenation of propionaldehyde

[Issue #1223](https://github.com/ChemE-as-Code/process-library/issues/1223) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: make n-propanol from purchased propionaldehyde and hydrogen, in the vapour phase over a copper–zinc oxide catalyst, as the reference case.** Isopropanol already has an entry, `isopropanol-1`, and needs no second folder.

Per tonne of contained n-propanol (*calculated*, [mass balance](#mass-balance)):

- **Feeds: 972 kg of propionaldehyde and 34.5 kg of hydrogen.** The stoichiometric need is 966 kg and 33.5 kg.
- **Conversion per pass 90.5%, selectivity 99.7%**, from a measured laboratory analysis on the selected catalyst. Unconverted aldehyde, 102 kg, returns to the reactor.
- **Conversion and selectivity of the plant-size run are OPEN.** Its analysis does not report unconverted aldehyde.
- **Reaction by-products are small: about 3 kg**, mainly propyl propionate. No ether was found.
- **Water matters more than by-products.** It leaves as an azeotrope that carries about 2.5 kg of n-propanol per kg of water. With the water content of the plant-size run, that is 21 kg of product to recover.
- **Heat released: 1.15 GJ**, all species as gases at 25 °C.
- **Steam, power, catalyst life and purge composition are OPEN.**

This is a proposed, unreviewed discovery brief, not a design. No process ID is reserved. Calculation maturity is *not assessed*, and deployment of the selected configuration is **unverified**.

Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* our own arithmetic. t is a metric tonne.

## Two products, two plants

| | n-Propanol | Isopropanol |
| --- | --- | --- |
| Other names | 1-Propanol, propan-1-ol | 2-Propanol, propan-2-ol |
| CAS number | 71-23-8 | 67-63-0 |
| Feed | Propionaldehyde, 99.9 wt% on a water-free basis in the plant-size run (1, p. 13, ll. 15–16), and hydrogen | C3 cut with 92 mol% propylene, and water (7) |
| Route | Hydrogenation of the aldehyde; the aldehyde comes from ethylene | Direct hydration of propylene over an acidic resin (7) |
| Product purity | **At least 99.9 wt%** after distillation (2, p. 4, ll. 7–9) | 99.96 wt% (7) |
| Minimum purity for EU biocide use | 995 g/kg (3) | 99% by weight (4) |
| Library status | **No producer. This brief** | `isopropanol-1`, tracked in [#1129](https://github.com/ChemE-as-Code/process-library/issues/1129) |

The two alcohols share a formula but no feed, reactor or intermediate. Making one does not supply the other.

**The reference product is n-propanol at 99.9 wt%**, with the last 0.1 wt% counted as water (**ASSUMED**). The EU figure is a legal minimum for one use, not a general sales specification. A buyer's limits for water, ester, ether and aldehyde are **OPEN**.

## Routes and demonstrated scale

| Route to n-propanol | Demonstrated scale | Evidence for a balance | Decision |
| --- | --- | --- | --- |
| **Propionaldehyde, vapour phase, Cu–ZnO** | A "large scale test" at 7,200 lb/h, or 3.27 t/h of aldehyde (1, p. 13, ll. 18–19). A commercial plant running this catalyst: **OPEN** | Feed, make-up hydrogen, gas recycle and product analysis from one run (1, pp. 13–14) | **Selected** |
| Propionaldehyde, liquid phase, porous cobalt slurry | Laboratory: about 20 g/min (2, p. 4, l. 42) | Full impurity analysis for three runs (2, p. 5, Table 1). No hydrogen consumption | Best alternative. Fewer light and ester by-products, higher pressure |
| Propionaldehyde, nickel catalysts | **OPEN**. (1, p. 3) calls nickel the most common commercial aldehyde hydrogenation catalyst of its time | Reactor tests only (1, p. 19, table) | Rejected: more ether and ethane |
| Recovery from Fischer–Tropsch products | **Commercial.** Sasol says it makes its 99.90% product this way (5). Its US company imported 23.3 million lb, or 10.6 kt, of n-propanol in 2023 (6). Plant capacity **OPEN** | None found | Rejected here: n-propanol is one cut of a fuels complex, so it cannot be a stand-alone plant |

The import record does not state where or how that product was made. Linking it to the Fischer–Tropsch route is an inference from (5).

**Why the vapour-phase copper route:**

1. It is the only route found with feed rates, hydrogen use and product analysis from a single run, and that run was at plant size.
2. It made no detectable ether (1, p. 14). Ether forms azeotropes with the alcohol and water and is hard to remove (1, p. 3).
3. It follows the pattern of `oxo-butanols-1`, which hydrogenates butanals in the vapour phase over a copper–zinc catalyst (7).

### Evidence that the substance is made at scale

- **US volume in 2023: 550–700 million lb, or 249–318 kt** (6). This is manufacture plus import, not production alone.
- **Union Carbide in Texas City reports manufacturing both propionaldehyde and n-propanol** (6). That fits the selected route, but the data do not state a route, a catalyst or a volume.

So the *substance* is made commercially. The *selected configuration* is shown only by the test in (1). The deployment field in the issue should stay unverified.

## Boundary decision

**Start at purchased propionaldehyde, not at ethylene and synthesis gas.** The hydroformylation step has its own brief, [propionaldehyde (#835)](835-propionaldehyde.md), and its own product issue, [#1222](https://github.com/ChemE-as-Code/process-library/issues/1222). Including it here would duplicate that work.

| Inside | Outside |
| --- | --- |
| Aldehyde evaporation and mixing with recycle gas | Propionaldehyde, ethylene and synthesis gas production |
| Hydrogenation reactor, with heat removed on the shell side | Hydrogen production |
| Condenser, separator, recycle compressor, purge | Burning of purge gas, light ends and heavy ends as fuel |
| Light-ends removal, water removal, final distillation | Wastewater treatment |
| Recovery of n-propanol from the azeotrope | Catalyst manufacture and metal recovery |
| Cooling to storage temperature; product at the plant gate | Isopropanol, propyl acetate and other derivatives |

### Process steps

1. **Evaporate and mix.** The preferred ratio is 20–30 mol of hydrogen per mol of aldehyde (1, p. 9). The plant-size run had **23.5** (*calculated* below).
2. **Hydrogenate.** C2H5CHO + H2 → C3H7OH. Plant-size run: 113 °C inlet, 124 °C shell, 150 °C peak, 50 psig, or about 4.5 bar(a) (1, p. 13, ll. 20–24).
3. **Condense and recycle.** Crude alcohol condenses; the excess hydrogen is compressed and returned (1, p. 12).
4. **Purge.** The cycle gas held 87% hydrogen (1, p. 13, l. 23) and 0.62 vol% ethane, formed from ethylene dissolved in the aldehyde (1, p. 14). The other inerts are **OPEN**.
5. **Distil.** (2, p. 4, ll. 9–16) describes one column with four outlets. Aldehyde leaves near the top. Ether and the water azeotropes leave below it. n-Propanol is drawn lower down, at about 97.3 °C. Propyl propionate leaves with the heavy ends.
6. **Dry the azeotrope cut.** It goes to a separate two-column unit with n-propyl acetate, described in [the brief for #2036](2036-propanol-water-heteroazeotropic.md).

### Where every stream goes

| Stream | Destination | Status |
| --- | --- | --- |
| n-Propanol | Storage | Product |
| Excess hydrogen | Recycle to the reactor | (1, p. 12) |
| Purge gas: hydrogen, ethane, inerts | Fuel | **ASSUMED** |
| Unconverted aldehyde | Return to the reactor. The patent allows this (1, p. 12, ll. 13–17) | Complete return is **ASSUMED** |
| Other light ends: any ether, dissolved gases | Fuel; amount **OPEN** | **ASSUMED** |
| Azeotrope cut | Drying unit; dry alcohol returns to the product | **ASSUMED** |
| Water from the drying unit | Wastewater treatment | **ASSUMED** |
| Heavy ends: propyl propionate, 2-methylpentanol, some alcohol | Fuel | **ASSUMED** |
| Spent catalyst | Copper and zinc recovery; amount **OPEN** | **ASSUMED** |

## Mass balance

Molar masses in kg/kmol, from the atomic masses in (8), C 12.0107, H 1.00794 and O 15.9994: propionaldehyde 58.079, hydrogen 2.016, n-propanol 60.095, water 18.015, propyl propionate 116.158, 2-methylpentanol 102.175.

### Stoichiometry

For 1,000 kg of n-propanol, or 16.640 kmol:

- Propionaldehyde: 16.640 × 58.079 = **966.5 kg**
- Hydrogen: 16.640 × 2.016 = **33.5 kg**

The reaction makes no water and no other product.

### Which performance data exist

(1) gives three kinds of data for the copper–zinc oxide catalyst:

| Data | Conversion of aldehyde | Selectivity to n-propanol | Status |
| --- | ---: | ---: | --- |
| **Laboratory test, Experiment 1** (1, p. 18, ll. 1–17; p. 19, table, column 1) | **90.5%** | **99.7%** | *Calculated* below from the measured product. **Base case** |
| Patent's statement for the process (1, p. 7, ll. 13–19) | Up to 99.99% | Not stated. The alcohol yield is "over 99%" | General claim, not tied to a run |
| Plant-size run, Example 1 (1, p. 13, ll. 18–29) | **OPEN** | **OPEN** | Unconverted aldehyde is not reported, and 0.08 wt% of the product is unnamed. Used only for an [illustrative case](#illustrative-case-the-plant-size-run) |

Selectivity here is the aldehyde that became n-propanol divided by all aldehyde converted.

### Base case: conversion and selectivity from the measured test

Experiment 1 ran at 160 °C and 60 psig in a stirred laboratory reactor with 64 cm³ of catalyst. The feeds were 99.8 wt% propionaldehyde and 99.9 vol% hydrogen (1, p. 18, ll. 2–14). The liquid product was analysed by gas chromatography:

| Component (1, p. 19, table, column 1) | wt% | Aldehyde equivalent, mol per 100 g |
| --- | ---: | ---: |
| Propionaldehyde | 9.22 | 9.22 / 58.079 = 0.1587 |
| n-Propanol | 90.33 | 90.33 / 60.095 = 1.5031 |
| Heavies, "primarily propyl propionate" (table, note a) | 0.26 | 2 × 0.26 / 116.158 = 0.0045 |
| Propyl ether | 0 | 0 |
| Water | 0.16 | – |
| **Sum** | **99.97** | **1.6663** |

- **Conversion** = 1 − 0.1587 / 1.6663 = **90.5%**
- **Selectivity** = 1.5031 / (1.5031 + 0.0045) = **99.7%**
- **Yield in one pass** = 1.5031 / 1.6663 = **90.2%**

The aldehyde and the alcohol were both measured, so neither figure depends on naming a missing component. Three limits remain:

- Heavies are counted as propyl propionate only (**ASSUMED**). Counting them all as 2-methylpentanol gives the same 99.7%. So does adding the missing 0.03 wt% to the ester.
- The table lists 0 mol% ethane in the vent gas but does not report aldehyde vapour there. Any such loss is **OPEN**.
- It is a small back-mixed reactor. Plant conversion per pass is **OPEN**.

**Cross-check on another catalyst.** The three cobalt runs also report unconverted aldehyde, at 175–347 ppm (2, p. 5, Table 1). With the listed ether, ester, C6 alcohol and dipropyl propylal as by-products, they give 99.96–99.98% conversion and 99.91–99.95% selectivity (*calculated*). They support a high selectivity but do not describe the selected catalyst.

### Hydrogen use

Experiment 1 gives a hydrogen feed but no recycle, so the hydrogen demand comes from the plant-size run (1, p. 13, ll. 18–23).

| Quantity | Value | How obtained |
| --- | ---: | --- |
| Aldehyde fed | 123.8 lbmol/h | 7,200 lb/h × 0.999 / 58.079 |
| Make-up hydrogen | 126.5 lbmol/h | 48,000 ft³/h / 379.48 ft³/lbmol |
| **Hydrogen per aldehyde** | **1.021 mol/mol** | 126.5 / 123.8 |
| Cycle hydrogen per aldehyde | 23.5 mol/mol | 1,270,000 × 0.87 / 379.48 / 123.8 |
| n-Propanol capacity, upper limit | 3.38 t/h, 27 kt/a | 123.8 lbmol/h if all aldehyde became n-propanol; 8,000 h/a **ASSUMED** |

- **The gas volume basis is not stated.** 379.48 ft³/lbmol is for 60 °F and 1 atm (**ASSUMED**). At 0 °C (359.05 ft³/lbmol) the hydrogen ratio would be 1.079. Both agree with the hydrogen efficiency of over 90% that the patent claims (1, p. 7, ll. 7–9).
- The aldehyde rate is taken as water-free, and the make-up gas as pure hydrogen (**ASSUMED**). The patent states neither.

### Assumptions for both cases

1. By-products form from aldehyde as follows. Neither equation is given in the patent.
    - 2 C3H6O → C6H12O2 (propyl propionate)
    - 2 C3H6O + 2 H2 → C6H14O + H2O (2-methylpentanol)
2. Make-up hydrogen is 1.021 mol per mol of fresh aldehyde. What is not consumed leaves in the purge. **ASSUMED**.
3. The heavy ends carry their own mass of n-propanol. **ASSUMED**.
4. The water drawn off contains 0.1 mol% n-propanol, the bottoms purity target in the brief for #2036. Its entrainer loss is left out. **ASSUMED**.
5. Water content is a share of the whole crude, water included. **ASSUMED**.
6. Unnamed feed impurities, dissolved ethylene and ethane are left out. Their amounts are **OPEN**.

### Base case result per 1,000 kg of contained n-propanol

**All unconverted aldehyde returns to the reactor (ASSUMED).** The reactor then receives 1,074.5 kg of aldehyde: 972.1 kg fresh and 102.4 kg returned. The returned stream stays inside the boundary, so it is not in the table.

| Stream | Total, kg | C, kg | H, kg | O, kg | Contents |
| --- | ---: | ---: | ---: | ---: | --- |
| Propionaldehyde, fresh | 972.13 | 603.11 | 101.23 | 267.80 | Contained aldehyde |
| Water in the feed | 1.78 | 0.00 | 0.20 | 1.58 | From the 0.16 wt% in the product |
| Hydrogen | 34.46 | 0.00 | 34.46 | 0.00 | 1.021 mol per mol |
| **In** | **1,008.37** | **603.11** | **135.89** | **269.38** | |
| Product | 1,001.00 | 599.59 | 134.29 | 267.12 | 1,000 kg n-propanol, 1.00 kg water |
| Water draw | 0.78 | 0.00 | 0.09 | 0.69 | 0.77 kg water, under 0.01 kg n-propanol |
| Heavy ends | 5.77 | 3.52 | 0.69 | 1.56 | 2.89 kg propyl propionate, 2.89 kg n-propanol |
| Purge hydrogen | 0.82 | 0.00 | 0.82 | 0.00 | |
| **Out** | **1,008.37** | **603.11** | **135.89** | **269.38** | |

**Closure: 0.00 kg in total and for C, H and O.** Printed rows can differ from the totals by 0.01 kg. The feeds are calculated from the outlets, so this checks the arithmetic, not the plant.

**The overall yield is 99.4%** of the fresh aldehyde: (1,000 / 60.095) / (972.13 / 58.079).

**Effect of the return.** Without it, 114 kg of aldehyde per tonne would leave with the light ends. If that cut also carried its own mass of n-propanol (**ASSUMED**), the plant would need 1,197 kg of aldehyde and the yield would fall to 80.7%. At this conversion the return is essential.

### Illustrative case: the plant-size run

**Conversion and selectivity of this run are OPEN.** This case shows what they would be under one assumption, and what a higher water content does.

The product analysis, without water, was 99.81 wt% n-propanol, 0.08 wt% propyl propionate, and 0.03 wt% 2-methylpentanol and unknowns (1, p. 13, ll. 26–29). These add up to 99.92 wt%. Water was 0.93 wt% and came mainly from the feed (1, p. 13, l. 29 to p. 14, l. 1).

Further assumptions, all **ASSUMED**:

- The missing 0.08 wt% is unconverted propionaldehyde. The patent does not name it. This alone gives the 99.92% conversion and 99.88% selectivity behind the table.
- The 0.03 wt% is all 2-methylpentanol.
- The aldehyde is not returned. It leaves with its own mass of n-propanol.

| Stream, per 1,000 kg of contained n-propanol | Total, kg | C, kg | H, kg | O, kg | Contents |
| --- | ---: | ---: | ---: | ---: | --- |
| Propionaldehyde | 970.27 | 601.95 | 101.03 | 267.29 | Contained aldehyde |
| Water in the feed | 9.37 | 0.00 | 1.05 | 8.32 | |
| Hydrogen | 34.40 | 0.00 | 34.40 | 0.00 | 1.021 mol per mol |
| **In** | **1,014.04** | **601.95** | **136.48** | **275.61** | |
| Product | 1,001.00 | 599.59 | 134.29 | 267.12 | 1,000 kg n-propanol, 1.00 kg water |
| Light ends | 1.61 | 0.98 | 0.19 | 0.44 | 0.80 kg aldehyde, 0.80 kg n-propanol |
| Water draw | 8.45 | 0.02 | 0.95 | 7.49 | 8.42 kg water, 0.03 kg n-propanol |
| Heavy ends | 2.21 | 1.37 | 0.27 | 0.56 | 0.80 kg propyl propionate, 0.30 kg 2-methylpentanol, 1.10 kg n-propanol |
| Purge hydrogen | 0.77 | 0.00 | 0.77 | 0.00 | |
| **Out** | **1,014.04** | **601.95** | **136.48** | **275.61** | |

It closes to 0.00 kg in the same way, with a yield of 99.6%. **Do not use it as plant performance.**

**The two cases need almost the same fresh aldehyde**, 972 and 970 kg. The difference is inside the plant: the base case returns about 102 kg of aldehyde per tonne.

**Dipropyl ether is zero in both cases**: 0 wt% in Experiment 1 (1, p. 19, table) and not detected in the plant-size run (1, p. 14, l. 1). The detection limits are **OPEN**.

### Water decides the recovery

n-Propanol and water boil together at 360.90 K when the n-propanol mole fraction is 0.432 (9, Table 5). That is 71.7 wt% alcohol, or:

0.432 × 60.095 / (0.568 × 18.015) = **2.54 kg of n-propanol per kg of water**

In the base case only 0.77 kg of water leaves this way, with 2.0 kg of n-propanol. With the water content of the plant-size run it is 8.42 kg of water with 21.4 kg of n-propanol, a cut of 29.8 kg per tonne of product.

The next table shows what happens if that cut is **not** recovered. Every row uses the water-free analysis and assumptions of the illustrative case, so only the water changes (*calculated*).

| Water in the crude | Basis | n-Propanol in the cut, kg/t | Aldehyde fed, kg/t | Yield |
| ---: | --- | ---: | ---: | ---: |
| 0.16 wt% | Experiment 1 (1, p. 19, table); cobalt runs 1 and 3 (2, Table 1) | 1.5 | 972 | 99.5% |
| 0.93 wt% | Plant-size run (1, p. 13, l. 29) | 21.9 | 991 | 97.5% |
| 4 wt% | Low end of water added with nickel (2, p. 2, ll. 23–25) | 116 | 1,083 | 89.3% |
| 10 wt% | High end, same source | 391 | 1,350 | 71.6% |

**These rows are illustrations, not limits.** They assume that all water beyond the 0.1 wt% in the product leaves as the binary azeotrope. A decanter on a side draw can take out part of the water with less alcohol (2, p. 3, l. 57 to p. 4, l. 4).

**Two design consequences:**

- A limit on water in the purchased aldehyde is worth more than a better catalyst selectivity.
- Drying the azeotrope cut looks necessary at 0.93 wt% water. It is optional at 0.16 wt%.

### By-products with other catalysts

| Case | Dipropyl ether | Propyl propionate | Source |
| --- | --- | --- | --- |
| Cu–ZnO, Experiment 1 at 90.5% conversion | 0 wt% | 0.26 wt% heavies, mainly this ester | (1, p. 19, table, column 1) |
| Cu–ZnO, plant-size run | Not detected | 0.08 wt%, water-free | (1, pp. 13–14) |
| Cobalt slurry, 3 runs | 27–131 ppm | 47–55 ppm | (2, p. 5, Table 1) |
| Nickel, 8 laboratory tests at 62–94% conversion | 0–23.18 wt% | 0.08–0.64 wt% heavies, mainly this ester | (1, p. 19, table, tests 2–6, 8, 9 and 11) |

The conversion range in the last row is 100% minus the unconverted aldehyde in the product (*calculated*, approximate).

### Reaction heat

Formation enthalpies are for ideal gases at 298.15 K (10, p. 16): n-propanol −255.200 kJ/mol, propionaldehyde −186.000 kJ/mol; hydrogen is zero.

−255.200 − (−186.000) = **−69.2 kJ/mol**, so 69.2 / 60.095 = **1.15 GJ per tonne**, or 0.32 MWh.

The reaction runs in the vapour phase, so the gas-phase value fits. It is not corrected to 113–150 °C. The liquid-phase value for the cobalt route is **OPEN**. With a shell at 124 °C, the heat could raise only low-pressure steam. Whether that covers the evaporator is **OPEN**.

## Library interfaces

Checked on 30 December 2026 on this branch, based on `main` at `b693dda9b`.

| Need | Library source | Match |
| --- | --- | --- |
| Propionaldehyde | None. Brief for [#835](835-propionaldehyde.md) | **Mismatch, see below** |
| Hydrogen | `hydrogen-1`, 99.9 mol% at 2,850 kPa(a), 100,000 Nm³/h | Pressure is well above the 4.5 bar(a) needed. The 0.1% of inerts adds to the purge |
| Ethylene | `ethylene-1`, polymer grade, 1,000 kt/a | Not a direct feed; used upstream |
| Synthesis gas | `syngas-residue-pox-1`, 50.0 mol% CO, 46.4% H2, about 4 ppm H2S | Not a direct feed. The mismatch is described in the brief for #835 |
| Hydrogenation and distillation pattern | `oxo-butanols-1` | Reactor loop and light/heavy-ends columns can be adapted. It has **no water-removal step**, so that part is new |
| Drying | [Brief for #2036](2036-propanol-water-heteroazeotropic.md) | Uses n-propyl acetate. Its feed is 50 mol% alcohol, close to the 43 mol% of the cut here |
| Separation from benzene | [Brief for #2034](2034-propanol-benzene-psd.md) | Not needed on this route. It applies to dry alcohol–benzene mixtures |
| Isopropanol | `isopropanol-1` | Separate product, no shared stream |

**The aldehyde grade does not match.** The brief for #835 assumes 99.0 wt% aldehyde with 0.84 wt% 2-methyl-2-pentenal and 0.16 wt% water. The plant-size run used 99.9 wt% on a water-free basis.

- If all of that 2-methyl-2-pentenal became 2-methylpentanol, it would add about **8.5 kg of heavy ends per tonne**, against 2.9 kg of by-products in the base case. *Calculated:* 966.5 / 0.990 × 0.0084 × 102.175 / 98.143.
- The water would be about 1.6 kg, close to the 1.8 kg of the base case and well below the 9.4 kg of the plant-size run.

The owner of #1222 and the owner of this process should agree on one specification.

**Drying duty, for scale only.** The brief for #2036 gives 3.04 GJ per tonne of dry alcohol. For the 21.4 kg in the cut at the plant-size run's water content, that is about 0.07 GJ per tonne of product. The feed composition differs, so this is an illustration.

**Chemicals registry:** `propionaldehyde` and `isopropanol` have entries. n-Propanol has none and will need one with the process folder.

## Hazards to address in a design

- **Fire.** n-Propanol: flash point 77 °F (25 °C), flammable range 2.1–13.5 vol%, boiling point 207 °F (97 °C) (11, credited there to USCG, 1999). It is transported as a class 3 flammable liquid, UN1274 (12).
- **Exposure.** The US workplace limit is 200 ppm, or 500 mg/m³, as an 8-hour average (13).
- **Propionaldehyde** has a lower flash point and can form peroxides; see the [hazards in the brief for #835](835-propionaldehyde.md#hazards-to-address-in-a-design).
- **Hydrogen** is flammable and circulates at about 24 mol per mol of aldehyde. A leak or a loss of cooling in this loop is the first scenario to study.
- **Exothermic reaction.** Peak temperature was 26 °C above the shell in the plant-size run (1, p. 13, ll. 21–24). Behaviour after loss of cooling: **OPEN**.
- **Reduced copper catalyst.** Its behaviour in air on unloading was not looked up: **OPEN**.

This list is a starting point, not a hazard review.

## Data needed before a process folder can start

1. A sales specification for n-propanol: water, ester, ether, aldehyde and acidity.
2. The aldehyde specification, agreed with #1222, above all its water content.
3. Conversion per pass and selectivity at plant size, including the identity of the unassigned 0.08 wt% in the plant-size run.
4. The gas volume basis and purity of the make-up hydrogen in (1), which set the purge.
5. Dissolved ethylene in the aldehyde, and the inerts that make up the rest of the cycle gas.
6. Catalyst life, replacement rate and tolerance to sulphur.
7. Equilibrium data for n-propanol, water, propyl propionate and dipropyl ether, for one fitted model.
8. Column stages, reflux, steam and compressor power.
9. A plant confirmed to run this catalyst, with its capacity.
10. Patent status, which was not analysed.

**Next step:** confirm the boundary and the aldehyde grade, then draw a block flow diagram with the gas loop, three distillation cuts and the drying unit.

## Source register

All sources were opened on 30 December 2026. Only facts are used, restated in our own form; no text, table or figure is reproduced. Unless a licence is named, **no open licence was verified**.

| No. | Source | Used for |
| --- | --- | --- |
| 1 | Union Carbide, [EP 0 008 767 A1, A heterogeneous vapor phase process for the catalytic hydrogenation of aldehydes to alcohols](https://data.epo.org/publication-server/rest/v1.2/patents/EP0008767NWA1/document.pdf), 1980. Page numbers are those printed on the description; the PDF page is one higher | Conversion and selectivity test (pp. 18–19), plant-size run (pp. 13–14), conditions, by-products |
| 2 | Celanese, [EP 1 053 217 B1, Process for the production of n-propanol](https://data.epo.org/publication-server/rest/v1.2/patents/EP1053217NWB1/document.pdf), 2003. Cited by page and printed line number | Cobalt route, distillation, water effects, product purity |
| 3 | [Commission Implementing Regulation (EU) 2017/2001](https://www.legislation.gov.uk/eur/2017/2001/data.xml), propan-1-ol, 2017. Annex, read in the copy on legislation.gov.uk | Minimum purity for biocide use |
| 4 | [Commission Implementing Regulation (EU) 2015/407](https://www.legislation.gov.uk/eur/2015/407/data.xml), propan-2-ol, 2015. Annex, same site | Minimum purity for biocide use |
| 5 | Sasol, [C3 alcohols](https://chemicals.sasol.com/products/c3-alcohols), product page, 2026 | Fischer–Tropsch origin and stated purity of its n-propanol |
| 6 | US EPA, [2024 Chemical Data Reporting, public CSV files](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), April 2026. "Nationally Aggregated Production Volumes" and "Manufacture-Import Information", CAS 71-23-8 and 123-38-6. 1 lb = 0.45359237 kg | US volumes, reporting sites, Sasol import |
| 7 | This library: `process.yaml` of `isopropanol-1`, `oxo-butanols-1`, `hydrogen-1`, `ethylene-1` and `syngas-residue-pox-1`; briefs for #835, #2034 and #2036; `chemicals/chemicals.yaml`. CC BY 4.0 | Isopropanol column, interfaces |
| 8 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table`. MIT licence | Atomic masses |
| 9 | Wyczesany, [Simulation of n-propanol dehydration process via heterogeneous azeotropic distillation using the NRTL equation](https://journals.pan.pl/Content/105871/PDF/12-paper-Wyczesany.pdf), Chemical and Process Engineering, 2017, [doi:10.1515/cpe-2017-0013](https://doi.org/10.1515/cpe-2017-0013). Table 5, experimental columns | n-Propanol–water azeotrope |
| 10 | McBride, Zehe and Gordon, [NASA Glenn Coefficients for Calculating Thermodynamic Properties of Individual Species](https://ntrs.nasa.gov/citations/20020085330), NASA/TP-2002-211556, 2002. Property table at 298.15 K, printed p. 16 | Formation enthalpies |
| 11 | NOAA, [CAMEO Chemicals, n-Propanol](https://cameochemicals.noaa.gov/report?key=CH1391). Only values credited there to USCG, 1999 | Fire data |
| 12 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, entry "n-Propanol" | Transport class |
| 13 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1, entry "n-Propyl alcohol" | Exposure limit |

**Could not be reached:** Google Patents and the USPTO patent server both refused automated requests on that day. US patents that may hold more runs, such as US 4,762,817 and US 4,876,402, were therefore not read. The full text of a 2026 paper on n-propanol from biogas (doi:10.1021/acssuschemeng.5c13160) was not opened either. No value is taken from any of these.
