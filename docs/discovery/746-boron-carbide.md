# Boron carbide powder by carbothermic reduction

**First model proposed for [#746](https://github.com/ChemE-as-Code/process-library/issues/746)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): boric acid and calcined petroleum coke are reduced in a batch electric resistance furnace, and the crude carbide is crushed, cleaned, leached and classified to a graded B₄C powder. Shaping (hot pressing, sintered tiles and nozzles) is a downstream extension outside the boundary. This is an unreviewed brief: no process ID is reserved and maturity is not assessed. Numbers in parentheses such as (1) point to the source register, which also gives the reuse terms. *Calculated* marks our own arithmetic. A design value without a source is **ASSUMED** or **OPEN**.

## What the sources settle, and what they do not

- **Furnace electricity:** 36 kWh per kg of B₄C, measured on a bench furnace making 12 kg per batch (1, Table 5, p. 138). No open figure for an industrial furnace was found: **OPEN**.
- **Furnace charge:** 0.538 kg of carbon per kg of B₂O₃ equivalent in the fresh charge (*calculated* from the 3.3 kg of boric acid per kg of carbon selected in 1, p. 137). The equation needs 0.604; see [Reaction and charge](#reaction-and-charge).
- **Carbon monoxide:** 3.04 kg per kg of B₄C from the reaction alone, or 4.78 kg of CO₂ once burned (*calculated*). The carbon is fossil when the reductant is petroleum coke.
- **Yield to a stated size grade:** **OPEN**. The sources give furnace conversion, not the loss in crushing, leaching and classification.

## Product and boundary

**Functional unit:** 1 kg of dry, classified B₄C powder at the plant gate, with the size grade stated.

| Item | Basis | Evidence |
| --- | --- | --- |
| Reference grade | Abrasive micro grit, FEPA F360 | Size **ASSUMED** within the F220 to F1500 range one supplier lists; the same page names F360–F400 for sapphire wire sawing (5) |
| Purity | At least about 96% B₄C and 76.5% total boron | Typical abrasive grade of the same supplier (5) |
| Size limits of F360 | Micrometre limits and test method | **OPEN**: the FEPA standard was not read |
| Boron feed | Boric acid, 99.9% H₃BO₃, finer than 200 mesh | 1, Table 1, p. 135; a purchase specification for a plant is **OPEN** |
| Carbon feed | Calcined petroleum coke, over 99% fixed carbon, at most 0.2% ash, finer than 325 mesh | 1, Table 1, p. 135 |
| Capacity, site, grid, operating hours | Not set | **OPEN** |

**Inside:** feed receipt and mixing, dehydration and reduction in the furnace, off-gas collection and treatment, cooling, breaking and sorting, return of partly reacted charge, crushing, milling, iron removal, leaching, washing, drying, classification and packing.

**Outside:** borate mining and boric acid refining (#772), coke calcining (#1106), all shaping and densification, and powder enriched in boron-10.

Nuclear powder is a possible second grade. The bench study classified its product into three cuts, the finest between 200 and 325 mesh, at 78.45% boron and 20.37% carbon (1, p. 139 and Table 6). About 50 to 55% of the furnace powder was unsuitable for control rods and went to shielding instead (1, pp. 139–140). Yield therefore depends on the grade, and coproducts need a rule.

## Route choice

| Route | What the sources show | Decision |
| --- | --- | --- |
| Resistance furnace, charge packed around a graphite core | Used commercially (1, p. 134). Batch. 2000–2600 °C, preferably about 2400 °C (3, p. 1 l. 80–85); the bench core ran above 2000 °C (1, Table 5) | **Selected** |
| Electric arc furnace | Used commercially (1, p. 134) and named by a current supplier as the source of its material (5). Batch, with charge added during the run. Formation at about 2350 °C (2, col. 5 l. 29–31). The shell described holds about 15,000 lb (6.8 t) of charge and product (2, col. 3 l. 23–26) | Variant, and the likely choice for scale |
| Magnesium reduction with carbon | Charge heated to 930–2000 °C (4, claim 1), then acid leached. In the tube furnace the charge moves through continuously (4, col. 2 l. 17–23). Gives fine powder directly | Variant for fine powder |

**Reason for the selection.** Only the resistance furnace has charge ratio, conversion, boron loss, electricity and leaching conditions reported together in open sources. Its product also reached the boron content of the reference grade: 78.0 to 79.3% at 3.2 to 3.5 kg of boric acid per kg of carbon (1, Table 3). Charges with less acid fell close to or below 76.5%. This is a choice for data, not a claim that the route is dominant or cheaper.

**The arc furnace may well use less power.** Norton, the patent owner, reports about 59% of the power of its resistance furnace (2, col. 8 l. 21–24), without an absolute figure for either. Do not multiply 36 kWh/kg by 0.59: the two resistance furnaces are different. Its washed product had 74.44% boron and 24.06% carbon (2, col. 7, Table III), below the reference grade, although the current supplier sells that grade from arc furnace material.

**Magnesium route.** The ideal balance 2 B₂O₃ + 6 Mg + C → B₄C + 6 MgO needs 2.64 kg of magnesium and leaves 4.38 kg of MgO per kg (*calculated*). The patent example starts from anhydrous borax and uses 20 parts of magnesium for about 6 parts of powder (4, col. 2 l. 47–58): 3.3 kg/kg, with about 43% of the boron recovered (*calculated*). For the self-propagating version, a later paper quotes a yield of about 19% and long leaching (6, introduction). It avoids the furnace CO but moves the burden to magnesium supply and leach waste.

## Reaction and charge

Dehydration: 4 H₃BO₃ → 2 B₂O₃ + 6 H₂O

Reduction: **2 B₂O₃ + 7 C → B₄C + 6 CO** (3, p. 1 l. 90; 2, col. 3 l. 45)

*Calculated* per kg of pure B₄C at complete conversion, with B 10.81, C 12.011, O 15.999 and H 1.008:

| Stream | kg per kg B₄C |
| --- | ---: |
| H₃BO₃ in | 4.476 |
| Equivalent B₂O₃ | 2.520 |
| Carbon in | 1.522 |
| Water out | 1.956 |
| CO out | 3.042 |

In: 5.998 kg. Out: 5.998 kg with the product.

**Charge ratio.** Boron evaporates, so the charge holds more boron than the equation needs.

- The stoichiometric ratios are 2.94 kg H₃BO₃ or 1.66 kg B₂O₃ per kg of carbon (*calculated*). Source 1 calls 3.07 stoichiometric (Table 3, p. 136). The source does not explain the gap. The ash in its coke would lower the ratio, not raise it.
- For the resistance furnace, **3.3 kg H₃BO₃ per kg of carbon** was judged best for yield and quality (1, p. 137 and Table 3). That is 12% more acid than our stoichiometric ratio.
- The pilot study in 7 also had its best yield at 3.3 (p. 122). It used 11 to 18% excess acid (p. 118).
- The arc furnace patent allows up to 65% excess boron (2, col. 3 l. 49–58). Example I charges 41.5% returned mix, 41.5% B₂O₃ glass and 17% coke (2, col. 6 l. 13–15).

**Selected charge as carbon to B₂O₃ equivalent: 0.538 kg/kg** (*calculated*).

| Step | Calculation | Result |
| --- | --- | ---: |
| B₂O₃ equivalent of boric acid (2 H₃BO₃ → B₂O₃ + 3 H₂O) | 69.617 / (2 × 61.831) | 0.5630 kg/kg H₃BO₃ |
| B₂O₃ equivalent per kg of carbon | 3.3 × 0.5630 | 1.858 kg |
| **Carbon to B₂O₃ equivalent, selected charge** | 1 / 1.858 | **0.538 kg/kg** |
| Same ratio from the equation | 7 × 12.011 / (2 × 69.617) | 0.604 kg/kg |

- **Feed basis:** boric acid at 99.9% H₃BO₃ (the table marks this as a maximum) and calcined petroleum coke at over 99% fixed carbon (1, Table 1, p. 135). The B₂O₃ is an equivalent: the feed is acid, not oxide.
- **Carbon basis:** source 1 states the ratio to "carbon" and does not say whether it means coke or fixed carbon. The result takes both feeds as pure. If the 3.3 is per kg of coke, 99% fixed carbon and 99.9% acid give 0.533 kg of fixed carbon per kg (*calculated*), about 1% lower.
- **Carbon supply:** the charge holds 89% of the carbon that the equation needs for its boron (*calculated*). Source 1 lists 93% for the same run, counted from its own 3.07 (Table 3).
- **Fresh charge only:** the returned charge and the graphite core are left out, because the composition of the returned charge is not reported.

**Acid or oxide?** The sources disagree. The pilot study found 40.0% efficiency with B₂O₃ against 92.7% for its best acid run, and blames a glassy skin that traps CO (7, Table 2 and p. 120). The Norton patent warns that undried acid melts and carries oxide away as fume (3, p. 2 l. 26–31). The first model uses acid, because the yield data do. A separate dehydration step is the case to test.

## Yield and recycle

| Quantity | Value | Source |
| --- | --- | --- |
| Boron converted per batch | About 70% | 1, p. 137 and Table 5 |
| Partly reduced charge returned to the next batch | About 25% | 1, pp. 137–138 |
| Boron lost by evaporation | About 5% | 1, p. 138 |
| Efficiency across pilot runs | 39.5 to 92.7%, by product mass | 7, Tables 2 and 3 |

*Calculated* from the first three rows, read as shares of the boron charged:

- Gross charge: 6.39 kg H₃BO₃ and, at the ratio of 3.3, 1.94 kg of carbon, supplied as coke, per kg of B₄C.
- Net acid if all returned charge is usable: 4.80 kg/kg. This is a best case.
- Net coke: **OPEN**. The carbon content of the returned charge is not reported.

These rows are not a closed balance. Source 1 also lists 50 to 60 kg of charge and 12 kg of product per batch (Table 5). Even 60 kg of pure acid yields only 9.4 kg at 70% conversion (*calculated*). The basis of the batch size must be clarified before it is used.

The 92.7% run is not a design value. It used 1.5% salt, and returned charge was also added during the runs (7, pp. 118 and 121), so its efficiency may be overstated.

## Energy

| Quantity | kWh per kg B₄C | Basis |
| --- | ---: | --- |
| Minimum from B₂O₃ and carbon | 9.14 | *Calculated* at 25 °C from the formation enthalpies in 8 |
| Minimum from H₃BO₃ and carbon, water as vapour | 11.06 | *Calculated* the same way |
| **Resistance furnace, no salt: proposed value** | **36** | 1, Table 5, p. 138; bench scale, 12 h run |
| Resistance furnace, average of the pilot runs | About 30 | 7, p. 121; most runs with salt |
| Industrial furnace, either type | **OPEN** | No open absolute figure found |
| Crushing, milling, classification, drying, fans, gas cleaning | **OPEN** | No open figure found |

- The 36 kWh/kg is about 3.3 times the minimum from boric acid (*calculated*). The other 25 kWh/kg is **not broken down**: neither 1 nor 7 reports a heat balance. It may include heat left in the product, gas and unconverted charge, evaporation of boron oxides, heat lost through the walls and cooling water, and electrical losses. Burning coke or CO may also add heat that the meter does not show. The share of each is **OPEN**, so no single loss is named as the largest.
- Whether an industrial furnace uses less per kg is **OPEN**.
- The figure covers furnace electricity per kg of furnace product. Loss in finishing raises it: at a finishing yield *y*, it becomes 36 / *y* per kg of graded powder.
- Source 7 (p. 118) gives the reaction heat as 16,800 kJ/mol and as 9.1 kWh/kg. These do not agree. The second matches our check; the first is about nine times too high and should not be used.

## Carbon and CO₂ for a later LCI

| Source of carbon gas | kg CO per kg B₄C | kg CO₂ per kg if fully oxidised | Status |
| --- | ---: | ---: | --- |
| Reaction | 3.04 | 4.78 | *Calculated* |
| Graphite core, Norton resistance furnace | — | About 2.7 | *Calculated*: 0.04 lb of electrode per lb is 5.5% of the core use (2, col. 8 l. 17–21), so the core loses about 0.73 kg/kg; taken as pure carbon |
| Arc electrode | — | About 0.15 | *Calculated* from 0.04 kg/kg (2, col. 8 l. 17–19) |
| Coke burned by air, volatile matter, sulfur | — | — | **OPEN** |

**Burned or vented.** In both small furnaces the CO burned as a bluish flame above the open charge (1, p. 135; 7, p. 119). How complete the combustion was is not reported. For the first LCI:

1. **ASSUMED** base case: all CO is collected and burned, without an energy credit, and leaves as CO₂.
2. Sensitivity case: a stated share leaves as CO. Report it as CO, not as CO₂. The library's `silicon-carbide-1` shows why: its climate result does not characterise fossil CO.
3. Industrial practice (open burning, flare or fuel use) is **OPEN**.

**Fossil or biogenic.** Carbon from petroleum coke and from petroleum-based graphite is fossil. Charcoal was tested, but gave 20 to 35% yield against 69.5 to 73.5% for coke (1, Table 2, p. 136), so a biogenic case cannot reuse the coke yield. The 0.217 kg of carbon in each kg of B₄C stays in the product and must not be counted as emitted at the gate.

**Core consumption is uncertain.** The bench furnace used one graphite rod of 36 mm by 1 m per run (1, Table 5). At an **ASSUMED** density of 1.7 t/m³, consuming all of it gives only about 0.14 kg/kg, far below the 0.73 kg/kg derived for Norton. Treat this as a range, not an average.

## Crushing, leaching and classification

The bench flowsheet gives the order of steps (1, pp. 135–136):

1. Break the cooled furnace mass and separate product from partly reacted charge.
2. Crush to 6 mm in a jaw crusher, then grind in an impact pulveriser.
3. Remove iron from the equipment by magnetic separation.
4. Leach with hydrochloric acid at 80 °C, then with 2% caustic soda, to remove iron and unreacted oxide.
5. Wash, dry at 200 °C and classify.

**OPEN**, with no open source found: mass loss in each step, yield to F360, acid, caustic and water use, waste water with dissolved boron, wear of the mills, and the sale or return of off-size powder. The arc furnace patent removes most oxide with water alone (2, col. 6 l. 27–30), which would avoid the acid. Whether that meets the iron limit of the grade is **OPEN**.

## Fit with the library

Searches on 28 December 2026 covered `processes/`, `coverage.yaml`, `chemicals/`, `lci/` and `docs/discovery/` for boron carbide, B₄C, boric acid, boric oxide and borax.

| Item | Finding |
| --- | --- |
| Boron carbide | No process, chemical record or inventory. The titanium diboride brief buys it as a feed |
| Boric acid, boric oxide, borax | No process and no chemical record. `lci/open/feeds-w8c.yaml` has `boric-acid-by-its-boron`, a climate-only screening estimate, so the feed remains a **gap** for any full inventory |
| Petroleum coke | Chemical record `petroleum-coke` and open activity `petroleum-coke-supply`, which is **green** coke and climate only. Calcining (#1106) is missing |
| Magnesium, for the variant | Open activity `magnesium-pidgeon-process` |

- **`silicon-carbide-1`** shares the batch resistance furnace, the CO off-gas, the return of unreacted mix and the crushing steps. It differs in several ways. SiC uses 7.5 kWh/kg (**ASSUMED** there). Its feed is silica, which does not melt to a glass that evaporates as boric oxide does. It uses green coke, and it stops at crushed crude product without leaching or grading. Reuse the structure, not the numbers.
- **[Titanium diboride, #1467](1467-titanium-diboride.md)** consumes 393.59 kg of B₄C per tonne of powder in its ideal balance. This entry would supply that feed. The two share graphite furnace, CO and milling questions. The diboride brief needs its own particle size and free carbon limits for the B₄C, which F360 may not meet.
- **[Ferroboron, #1592](1592-ferroboron-boron-master-alloys.md)** has the same boric acid gap.

## Hazards

Plant hazards are **Not assessed**. The sources support only these points:

- The furnace evolves CO, 3.04 kg/kg from the reaction. Exposure, ignition and ventilation are **Not assessed**.
- Undried boric acid can release a dense white oxide fume (3, p. 2 l. 26–31). Health effects are **Not assessed**.
- Explosibility and inhalation hazard of B₄C and coke dust: **Not assessed**; no open source specific to this process was found.
- Hot carbide oxidises in air, so the arc furnace shell stays closed for about 40 h after shutdown (2, col. 5 l. 61–66).

## Next deliverable

A **block flow diagram with a boron and carbon balance** per kg of graded powder, for the resistance furnace, with the return stream and the off-gas drawn separately. Before that, in order of effect on the result:

1. Obtain a metered electricity figure from an industrial furnace, with the furnace type and the product basis.
2. Obtain finishing yields to a FEPA grade, and reagent use.
3. Settle CO treatment and graphite use in current practice.
4. Confirm the reference grade with a buyer or producer, and read the FEPA limits.
5. Decide whether #772 comes first, since boric acid is the largest feed and has no process.

## Source register

Facts are restated in our own words; no text, table or figure is copied.

1. Bose, Nair and Gupta, [Production of High Purity Boron Carbide](https://doi.org/10.1515/HTMP.1986.7.2-3.133), High Temperature Materials and Processes 7 (1986) 133–140; read in the [German National Library copy](https://d-nb.info/1354419669/34). Crossref lists CC BY-NC-ND 3.0: facts only, no adapted material. Bench scale.
2. [US 3,161,471](https://patents.google.com/patent/US3161471A/en), Scott, Norton Company, 1964. Arc furnace. US patent; the USPTO puts [patent text and drawings](https://www.uspto.gov/terms-use-uspto-websites) typically outside copyright, apart from marked portions. Facts only. Performance figures are the owner's claims.
3. [US 1,897,214](https://patents.google.com/patent/US1897214A/en), Ridgway, Norton Company, 1933. Resistance furnace. Terms as 2. Cited by page and line.
4. [US 2,834,651](https://patents.google.com/patent/US2834651A/en), Gray, 1958. Magnesium reduction. Terms as 2.
5. GNPGraystar, [Boron Carbide Powders](https://gnpgraystar.com/boron-carbide-2/boron-carbide-powders/) and [Boron Carbide](https://gnpgraystar.com/boron-carbide-2/), read December 2026. The UK Abrasives address given in #746 now leads to this site. All rights reserved: facts only. It describes milling and classification at its own Illinois site, not a furnace there.
6. [Novel Pathway for the Combustion Synthesis and Consolidation of Boron Carbide](https://pmc.ncbi.nlm.nih.gov/articles/PMC9323104/), Materials, 2022. CC BY 4.0. Its yield figure is quoted from earlier work.
7. Goller, Toy, Tekin and Gupta, [The Production of Boron Carbide by Carbothermic Reduction](https://doi.org/10.1515/HTMP.1996.15.1-2.117), High Temperature Materials and Processes 15 (1996) 117–122; read in the [German National Library copy](https://d-nb.info/1354423070/34). Terms as 1. Pilot scale; shares an author with 1.
8. NIST Chemistry WebBook, SRD 69, entries from Chase 1998: [B₄C](https://webbook.nist.gov/cgi/cbook.cgi?ID=C12069328&Mask=7) −62.68, [B₂O₃](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1303862&Mask=7) −1271.94, [H₃BO₃](https://webbook.nist.gov/cgi/cbook.cgi?ID=C10043353&Mask=7) −1093.99, [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Mask=7) −110.53 and [water vapour](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=1) −241.83 kJ/mol. Compilation copyright US Secretary of Commerce: single values cited, no table reproduced.

**Scope pointers, not used for values**

- [Boron Carbide, Boron Nitride, and Metal Borides, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_295.pub2), the discovery source named in #746. All rights reserved; not accessed for this brief.
- [3M Boron Carbide Grains and Powders](https://multimedia.3m.com/mws/media/1011851O/3m-boron-carbide-grains-and-powders.pdf), named in #746. The file could not be downloaded, so nothing here rests on it.
