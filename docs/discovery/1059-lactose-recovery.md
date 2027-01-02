---
stage: design-brief/v1
issue: 1059
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1059-lactose-recovery.md
    issue: 1059
    author: claude
  sha256: 1b62e36d3eb9a3c4fbf2cef064b7098542d2173a7034ec6987caccdb29d5ae17
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The head sets the functional unit at 1,000 kg of powder with 5.2% total moisture, and
          Routes adds an ASSUMED reference capacity of 25,000 t/a needing about 1.06 Mt/a of permeate,
          132 t/h over 8,000 h.
      feeds:
        state: present
        evidence: Boundary and the balance fix 42,228 kg of sweet-whey UF permeate at 4.3% solids with
          lactose 80% of solids, plus 994 kg of wash water, per tonne of product; electricity, steam,
          cooling, cleaning chemicals and packaging are listed as well.
      product_grade_state:
        state: present
        evidence: 'Product sets refined edible grade at 100 mesh: at least 99.5% lactose on dry matter,
          protein at most 0.15%, ash at most 0.20%, with 99.6% lactose and 5.2% total moisture (4.97%
          of it crystal water) ASSUMED inside the limits.'
      route:
        state: present
        evidence: Routes and demonstrated scale selects UF permeate, reverse osmosis, evaporation, cooling
          crystallisation, washing and fluid-bed drying, and rejects the membrane-plus-spray-drying route
          of the paper named in the issue as not reaching edible purity.
      boundary:
        state: present
        evidence: 'Boundary and process chain starts at liquid UF permeate, explicitly leaving ultrafiltration,
          cheese making, mother liquor drying and effluent treatment outside, and records that reverse
          osmosis is counted here and only here, not in #750.'
      assumptions:
        state: present
        evidence: 'Marked: 5.2% moisture and 99.6% lactose, 1 kg of wash water per kg of crystals as the
          total, no solids through the reverse-osmosis membrane, spent wash saturated and not recycled,
          impurities leaving with the mother liquor, and the dryer feed read as 10% free water.'
      comparison:
        state: present
        evidence: Checks against the sources put the modelled 85% crystallisation against the thesis's
          83%, the 18% lactose mother liquor against a reported 20% (and 49% of dry matter against 54
          and 58%), and the 10% fines loss against a patent's 17%.
      target:
        state: present
        evidence: '''Open points and next deliverable'' names a block flow diagram with a balance on lactose,
          salts, protein and water including the wash recycle and its purge, with points 1-4 to be settled
          first and the crystalliser to track both anomers.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the whole balance: dry matter 948.0 and lactose 944.2 kg; crystal water 49.7
        kg (4.97%) from the monohydrate; permeate lactose 1,452.6, solids 1,815.8 and permeate 42,228
        kg; reverse osmosis to 20% removing 33,149 and evaporation to 60% removing 6,053 kg; the crystallisation
        solving to 1,235.0 kg crystallised and 217.7 kg dissolved at 0.19 kg/kg water, i.e. 85% of the
        feed lactose; the wash step, where 169.5 kg dissolves and the spent liquor (892.0 kg water) is
        exactly saturated, leaving 944.2 kg of anhydrous lactose and 49.7 kg of crystal water in the cake;
        the 121.3 kg of fines as the difference to 65%; the dryer removing about 108 kg from a 90%-solids
        cake; both balance totals at 43,221.5 kg with each column closing; the mother liquor at 18.3%
        lactose and 37.7% solids; all six sensitivity rows; the energy table (13.7 GJ, 190 kWh with MVR,
        4.6 GJ and 2.0 t of steam in three effects, 1.9 GJ preheat, 67 kWh for reverse osmosis at 40 bar,
        0.6 GJ cooling, 0.3 GJ drying); 190 kg of COD; and the 3.2 t of product per tonne of WPC80 from
        #750. All agree within rounding. The washing ceiling of 73% recomputes to about 71-73% depending
        on how cake moisture is credited, which does not change its use as a ceiling.'
    sources:
      confirmed: false
      evidence: 'Confirmed: the thesis supports the 60-65% industrial recovery, 2,256 kJ/kg, the 55 kJ/kg
        crystallisation heat, the 16 kg/h pilot and the 83% ceiling at 20 C; the membrane paper supports
        94.1% lactose on dry matter, the 5 L/h dryer feed and its own call for a full mass balance; the
        two announcements support 80,000 and 25,000 t/a of dry-blend lactose; the decanter supplier supports
        90% dry solids and three counter-current washes; the trade listing supports an edible 100-mesh
        alpha-monohydrate made by single crystallisation. Unchecked: the grade standard and the crystallisation
        patents, none reachable.'
    open:
    - 'Several sources carrying defining numbers could not be read. The grade standard (1), which sets
      the refined edible limits, the 6.0% moisture and the 100-mesh sieve, was not found at its address.
      The crystallisation patent (5), which carries the 18-20% and 58-62% solids, the cooling range, the
      solubility at 12 C, the 80% lactose in permeate solids and the 60-65% range, and the patents (2),
      (13) and (16) behind the moisture, the wash ratio, the plant run and the fines loss, returned rate-limit
      responses. The food-industry reference document (14) was served an outage page and the mother-liquor
      analysis (15) did not load. Needed: (1) and (5) first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A plant recovery for the refined grade, with matched permeate analysis and product moisture, is
      the most important missing number; the 65% used is for lactose in general.
    - Wash water per stage, the spent-wash recycle and its purge, and salt and protein carried by the
      crystals, need measurement before the diagram's recycle can be closed.
    - Whether the mother liquor is a co-product or a waste needs a price and an allocation decision under
      docs/system-model.md, which is LCI work, not brief work.
---
# Lactose recovery: refined edible lactose from sweet-whey permeate

**Unreviewed discovery brief for [#1059](https://github.com/ChemE-as-Code/process-library/issues/1059) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity: **not assessed**.

**Recommendation: model refined edible lactose, 100 mesh, crystallised once from sweet-whey ultrafiltration (UF) permeate and then washed.** The product is α-lactose monohydrate. The plant starts at the liquid permeate that the [whey fractionation brief](750-whey-fractionation.md) (#750) delivers. The functional unit is **1,000 kg of lactose powder with 5.2% total moisture**, crystal water included.

**Main results** (*calculated* for the reference case, per 1,000 kg of product):

- **Permeate: about 42 t** at 4.3% solids, holding 1.45 t of lactose.
- **Lactose recovery: 65%.** This is a reported industrial figure, not a result of our model. It has the largest effect on the feed.
- **Water removed: about 33 t by reverse osmosis and 6.1 t by evaporation.** The dryer removes only 0.1 t.
- **Mother liquor: about 1.9 t** with 18% lactose, plus 1.1 t of spent wash water. Together they carry about 0.5 t of lactose.
- **Evaporator energy: about 190 kWh** of electricity with vapour recompression, or 4.6 GJ of steam heat in three effects.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data. US patents were read as scans and are cited by example or section. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Refined edible | Limits on dry matter: lactose at least 99.5%, protein at most 0.15%, ash at most 0.20% [1] |
| Lactose content | 99.6% of dry matter | **ASSUMED**, just inside the limit |
| Total moisture | 5.2% | **ASSUMED**. The limit is 6.0% [1]. Washed samples in a patent held 5.15% [2, Table 1] |
| of which crystal water | 4.97% | *Calculated*: one mole of water per mole of lactose |
| Size | 100 mesh, at least 80% passing | [1] |

**Neighbouring grades:**

- **Edible** allows 99.0% lactose, 0.30% protein and 0.30% ash [1]. Hilmar sells a 100-mesh edible α-monohydrate made with a single crystallisation [3].
- **Infant formula "dry blend"** has its own standard [1], not read here. The large plants named below make this grade.
- **Pharmaceutical** lactose is conventionally made by redissolving edible lactose, treating it with carbon, filtering and crystallising again [2]. It is a later variant.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **UF permeate, reverse osmosis, evaporation, cooling crystallisation, washing, drying** | Industrial [4, 5]. Arla's plant in Jutland (DK) was announced at 80,000 t/a [6] and starts from whey permeate [7]. ArNoCo in Nordhackstedt (DE) was announced at 25,000 t/a [8]. Both make the dry-blend grade, and their detailed flowsheets are **OPEN** | **Selected** |
| Same, plus redissolving, carbon and a second crystallisation | Called conventional for pharmaceutical lactose [2]. Named plant and tonnage **OPEN** | Variant for the pharmaceutical grade |
| Crystallising evaporator ahead of the cooling crystalliser | Fonterra patent; claims about 70 to 80% yield against 60 to 65% before [5]. Installed scale **OPEN** | Variant to raise the yield |
| Nanofiltration, reverse osmosis and spray drying, without crystallisation | Membranes in an industrial dairy in Brazil; the powder came from a dryer fed at up to 5 L/h [9] | Not selected, see below |
| Concentrated lactose solution, sold as a liquid | A dairy flowsheet with 90 t of solution per day [10]. Solids content **OPEN** | Other product |
| Eutectic freeze crystallisation | Pilot, 16 kg/h of lactose at over 80% recovery [4] | Watch |
| Crystallisation from whole whey | Possible from concentrated whey [14, p. 346]. Scale **OPEN** | Not selected: the protein stays in the liquor |

**The paper linked in the issue does not describe this product.** It reports 87.7% yield and 94.1% lactose on dry matter, with 1.3% protein and 2.6% minerals [9, Table 4]. That misses even the 99.0% edible limit [1]. The powder was not shown to be crystalline, and the authors say a full mass balance is still needed. It supports the membrane steps, not the deployment of a crystalline lactose plant.

**Deployment evidence.** The selected route is industrial for lactose as such. No source read here ties a named plant and tonnage to the *refined 100-mesh* grade, so that point stays **OPEN**.

**Reference capacity: 25,000 t/a (ASSUMED)**, the size announced for ArNoCo. It needs about 1.06 million t of permeate a year, or 132 t/h over 8,000 h (**ASSUMED**).

## Boundary and process chain

**In:** UF permeate from sweet whey, wash water, electricity, steam, cooling, cleaning chemicals and packaging.
**Out:** lactose, mother liquor (delactosed permeate), spent wash water, reverse-osmosis water, condensate and dryer exhaust.
**Outside:** cheese making, whey clarification and pasteurisation, **ultrafiltration**, whey protein drying, drying of the mother liquor and waste-water treatment.

**No double counting with #750.** That brief ends at liquid UF permeate with 4.3% solids. Its remark on concentrating the permeate is outside its balance. Reverse osmosis is therefore counted here, and only here.

| Step | What happens | Reference value |
| --- | --- | --- |
| 1 Reverse osmosis | Permeate is concentrated | To 18–20% solids [5]; 20% used |
| 2 Preheating | Can also precipitate calcium phosphate, which is then separated | 60 to 90 °C with that step [11]. Optional; not in the balance |
| 3 Evaporation | Falling-film evaporator | 74 to 80 °C, to 58–62% solids [5]; 60% used |
| 4 Crystallisation | Slow cooling, so that crystals grow and few new ones form | From about 70 °C to 20 °C in about 20 h [4]. A patent ends at 8 to 25 °C after 15 to 30 h [5]; 12 °C used |
| 5 Separation | Decanter centrifuge takes off the mother liquor | [5] |
| 6 Washing | Crystals are washed with cold water and centrifuged again. A decanter maker describes three washes [12] | 1 kg of water per kg of crystals (**ASSUMED** as the total). A patent uses this ratio for each wash [13] |
| 7 Drying | Fluidised bed [4, 5] | Feed at 90% dry solids [12] |
| 8 Milling and sieving | To 100 mesh | Power and yield **OPEN** |

**Sources differ on the dryer.** The EU reference document describes spray drying after the centrifuge [14, p. 346], but also lists a fluidised-bed dryer for lactose [14, Table 5.12]. A fluidised bed suits a crystalline product and is used here.

## Material balance

All values are *calculated* per 1,000 kg of product.

**Inputs to the calculation**

- **Permeate:** 4.3% solids, as in #750. **Lactose is 80% of solids** [5]. #750 calculates 87%, but notes that its pilot source measured 80%. Both are tested below.
- **Recovery:** 65% of the lactose in the permeate reaches the product. A thesis citing Paterson (2009) gives 60 to 65% for industry [4], and a patent gives the same range [5].
- **Solubility:** 0.19 kg of lactose per kg of water at 12 °C [5, Example 1].
- **Reverse osmosis** passes no solids (**ASSUMED**).
- **Spent wash water** leaves saturated with lactose at 12 °C and is not recycled (**ASSUMED**).
- **Impurities** all leave with the mother liquor, except the 3.8 kg in the product (**ASSUMED**). In reality some stick to the crystals and leave with the wash.
- **Dryer feed:** the 90% is read as 10% free water, with crystal water counted as solid (**ASSUMED**).

**Steps**

1. Dry matter in the product: 948.0 kg, of which 944.2 kg is lactose.
2. Lactose in the permeate: 944.2 / 0.65 = 1,452.6 kg. Solids: 1,452.6 / 0.80 = 1,815.8 kg. Permeate: 1,815.8 / 0.043 = **42,228 kg**.
3. Reverse osmosis to 20% leaves 9,079 kg and removes **33,149 kg** of water.
4. Evaporation to 60% leaves 3,026 kg and removes **6,053 kg**.
5. At 12 °C, 217.7 kg of lactose stays dissolved, so 1,235.0 kg crystallises. That is **85%** of the feed lactose.
6. Washing with 994 kg of water dissolves 169.5 kg of lactose.
7. The remaining 121.3 kg, 10% of the crystals, is lost as fines to the mother liquor. This is the **difference** needed to meet 65%.
8. The dryer removes 108.5 kg.

| kg | Lactose, anhydrous | Other solids | Water, with crystal water | Total |
| --- | ---: | ---: | ---: | ---: |
| **In:** permeate | 1,452.6 | 363.2 | 40,411.8 | 42,227.5 |
| **In:** wash water | 0.0 | 0.0 | 993.9 | 993.9 |
| **Total in** | **1,452.6** | **363.2** | **41,405.7** | **43,221.5** |
| **Out:** lactose product | 944.2 | 3.8 | 52.0 | 1,000.0 |
| **Out:** mother liquor | 338.9 | 359.4 | 1,151.9 | 1,850.2 |
| **Out:** spent wash water | 169.5 | 0.0 | 892.0 | 1,061.4 |
| **Out:** reverse-osmosis water | 0.0 | 0.0 | 33,148.6 | 33,148.6 |
| **Out:** evaporator condensate | 0.0 | 0.0 | 6,052.6 | 6,052.6 |
| **Out:** dryer vapour | 0.0 | 0.0 | 108.5 | 108.5 |
| **Total out** | **1,452.6** | **363.2** | **41,405.7** | **43,221.5** |

**Residual: 0.0 kg overall and for each column before rounding.** Rounded entries can add up to 0.1 kg more or less. The balance closes by construction, because the mother liquor is found by difference. Closure does not test the data.

**Not in the table:** cleaning water, calcium phosphate removal, milling and dryer fines, and start-up losses. All are **OPEN**.

### Checks against the sources

- **Crystallisation ceiling.** The model gives 85%. The thesis calculates 83% for a purer feed cooled to 20 °C [4].
- **Mother liquor.** The model gives 18% lactose and 38% solids. Reported mother liquor holds about 20% lactose [15]. Lactose is 49% of our dry matter, against 54 and 58% in two reported analyses [15, Table 1].
- **Fines.** A DMK patent puts the loss of crystals below 80 µm at about 17% of the lactose [16]. Our 10% is lower, and rests on the wash assumption.

### Sensitivity

One input changes at a time, unless stated.

| Case | Permeate, t | Reverse-osmosis water, t | Evaporated, t | Mother liquor and spent wash, t |
| --- | ---: | ---: | ---: | ---: |
| **Reference: 65% recovery** | **42.2** | **33.1** | **6.1** | **2.9** |
| 60% recovery | 45.7 | 35.9 | 6.6 | 3.2 |
| 40% recovery | 68.6 | 53.9 | 9.8 | 5.8 |
| Crystallising evaporator: 75% recovery, 72% solids | 36.6 | 28.7 | 5.7 | 2.1 |
| Lactose 87% of solids, as in #750 | 38.8 | 30.5 | 5.6 | 2.7 |
| Reverse osmosis to 18% solids | 42.2 | 32.1 | 7.1 | 2.9 |

- **Refining may cost more yield than we show.** The 65% is for lactose in general. In one patent's plant run with several washes, 14,843 kg of solids gave 4,786 kg of white lactose [13, Example 10]. At the patent's 80% lactose in solids, that is a recovery of about **40%** (*calculated*). A yield for the refined grade is the most important missing number.
- **Washing sets a ceiling.** With 1 kg of fresh water per kg of crystals and no recycle, recovery cannot exceed 73% even without fines (*calculated*). At 2 kg the ceiling is 60%. Counter-current washing, or recycling the spent wash to the evaporator [5], is needed to go higher.
- **Recycling has a cost.** It returns salts and water to the evaporator. The purge that this needs is **OPEN**.

## Energy

| Duty | Value | Basis |
| --- | ---: | --- |
| Evaporate 6,053 kg | 13.7 GJ | 2,256 kJ/kg [4] |
| – with mechanical vapour recompression | 190 kWh of electricity | 20 J evaporated per J of electricity [4] |
| – or in three effects | 4.6 GJ, about 2.0 t of steam | One third of the duty [4] |
| Preheat 9,079 kg from 20 to 75 °C | 1.9 GJ | 3.9 kJ/kg K and 20 °C start (**ASSUMED**). Hot condensate can supply part |
| Reverse osmosis | 67 kWh | 40 bar, 70% pump efficiency, no pressure recovery (**ASSUMED**) |
| Cool 3,026 kg from 70 to 12 °C | 0.6 GJ | 3.0 kJ/kg K (**ASSUMED**); 55 kJ per kg of crystals [4] |
| Dry off 108.5 kg | 0.3 GJ | 2.4 MJ/kg (**ASSUMED**), ideal |

- **These are ideal duties, not plant consumption.** Losses, dryer air heating, centrifuges, milling, air handling and cleaning are **OPEN**.
- **Reverse osmosis does most of the concentration.** It removes 85% of the water taken out before crystallisation. Without it, the evaporator load would be about 6.5 times larger.
- **The last cooling step needs chilled water**, because the end temperature is 12 °C.

## Co-product, wastes and hazards

| Outlet | Amount per 1,000 kg | Route |
| --- | --- | --- |
| Mother liquor | 1,850 kg, with 339 kg of lactose and 359 kg of salts, protein and other solids | Animal feed, as such or dried [14, p. 346]. It is often treated as waste, and its salts make it sticky [15] |
| Spent wash water | 1,061 kg, with 169 kg of lactose | Recycle. If sewered, the lactose alone brings about 190 kg of COD (*calculated*, 1.12 kg/kg) |
| Reverse-osmosis water and condensate | 39.2 t | Reuse for cleaning or boiler feed after polishing, as one dairy does [14, p. 378] |
| Dryer exhaust | Air flow **OPEN** | Two lactose dryers report 15 and 19.6 mg/Nm³ of dust [14, Tables 5.11 and 5.12]. The EU upper limit for drying lactose is 20 mg/Nm³ [14, Table 17.10] |
| Cleaning solutions | **OPEN** | A dairy that also makes concentrated lactose uses 2% NaOH and 1.5% HNO₃ [10]. Calcium phosphate scale drives the need [4] |

**This is a multi-output process.** The mother liquor is a co-product if sold and a waste if not. The choice needs a price and an allocation decision under [`docs/system-model.md`](../system-model.md). None is made here, and the permeate also carries a share of the burden from #750.

**Hazards for a later design:** lactose dust explosions in drying, milling and conveying; hot evaporator and cleaning liquids; concentrated caustic and nitric acid, which must be kept apart; and microbial growth in dilute warm permeate. None is assessed here.

## Links to the library

| Neighbour | Interface |
| --- | --- |
| [Whey fractionation](750-whey-fractionation.md) (#750) | Supplies the UF permeate. One tonne of its WPC80 comes with permeate holding 4.7 t of lactose, enough for about **3.2 t** of our product (*calculated* at 65% recovery) |
| [Lactulose](1602-lactulose.md) (#1602) and [lactitol](706-lactitol.md) (#706) | Buy crystalline lactose. They should use this product definition, or name a stricter one |
| [Powdered infant formula](763-powdered-infant-formula.md) (#763) | Uses **anhydrous** lactose. This monohydrate is not a direct match |
| [Dairy powders](762-dairy-powders.md) (#762) | Shares evaporator data |

| Demand | Library process |
| --- | --- |
| Steam | `utility-steam-ng-boiler` |
| Cooling | `utility-cooling-tower`, then `utility-chiller` or `utility-ice-water` |
| Waste water | `utility-wwtp`; `anaerobic-wastewater-pretreatment-1` for the lactose-rich streams, fit **OPEN** |
| Cleaning chemicals | `chlor-alkali-1` (NaOH), `nitric-acid-1` |
| Carbon, for the pharmaceutical variant | `activated-carbon-1` |

## Open points and next deliverable

1. Plant recovery for the **refined** grade, with permeate analysis and product moisture on the same basis.
2. Wash water per stage, lactose dissolved, and how much spent wash is recycled.
3. Permeate purity: 80 or 87% lactose in solids, on one measured stream.
4. Salt and protein carried by the crystals before and after each wash.
5. Fines lost in the decanter, dryer and mill.
6. Dryer air flow, and metered electricity and steam for a whole plant.
7. Calcium phosphate removal: whether it is needed, and its solids outlet.
8. Destination and price of the mother liquor.
9. A named plant and tonnage for refined 100-mesh lactose.

**Next deliverable: a block flow diagram with a balance on lactose, salts, protein and water**, including the wash recycle and its purge. Settle points 1 to 4 first. The crystalliser should track both α- and β-lactose, since only the α form crystallises here. No 3D work follows from this brief.

## Priority recommendation

**Keep P3.** The route is industrial and closes the gap between #750 and two lactose users, #1602 and #706. It also tests the library on cooling crystallisation with washing. Raise it once #750 becomes a process, or once a refined-grade yield is found.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | American Dairy Products Institute, [Lactose Standard v4.0](https://www.adpi.org/wp-content/uploads/2023/06/Lactose-Standard-v4._2023.pdf), 7 June 2023 | Grade limits and mesh size | © ADPI. Facts only |
| 2 | [US 4,316,749](https://patents.google.com/patent/US4316749A/en), Production of USP quality lactose | Moisture, conventional pharmaceutical route | US patent text, generally free of copyright under USPTO terms. Facts only |
| 3 | Hilmar, [5010 Medium Grind Lactose (100 mesh)](https://www.ingredientsnetwork.com/5010-medium-grind-lactose-100-mesh-prod656518.html), trade listing | Commercial 100-mesh grade | All rights reserved. One fact |
| 4 | R. Halfwerk, [Eutectic Freeze Crystallization of Lactose](https://edepot.wur.nl/587958), PhD thesis, Wageningen University, 2023. Sections 1.2, 2.1, 2.5, 5 and 6.3, Appendix 6.A. It cites Paterson (2009, 2017) and Wong and Hartel (2014), not read here | Process steps, industrial yield, energy model, pilot scale | No open licence found in the file. Facts only. The pilot chapter is also [Food Res. Int. 168 (2023) 112764](https://doi.org/10.1016/j.foodres.2023.112764), CC BY 4.0 |
| 5 | [US 9,315,533](https://patents.google.com/patent/US9315533B2/en), Lactose crystallisation, 2016, Fonterra and Auercon | Solids contents, temperatures, solubility, yields | As source 2 |
| 6 | New Food, [Arla Foods Ingredients opens new lactose factory](https://www.newfoodmagazine.com/news/15244/arla-foods-ingredients-opens-new-lactose-factory-infant-nutrition-sector-sights) | Announced capacity | All rights reserved. One fact |
| 7 | GEA, [Working with Arla Foods](https://gea.com/en/customer-cases/working-with-arla-foods) | Permeate as the feed of the Arla plant | All rights reserved. One fact |
| 8 | Arla Foods Ingredients, [press release on ArNoCo](https://www.mynewsdesk.com/arla-foods-ingredients/pressreleases/whey-and-lactose-production-gets-underway-at-new-arnoco-joint-venture-factory-1038969), 12 August 2014 | Announced capacity | All rights reserved. One fact |
| 9 | Bucior, D. et al., [Proposal for the Use of an Industrial Membrane System for Lactose Recovery From Whey](https://doi.org/10.1111/1750-3841.71155), *J. Food Sci.* 91(6), 2026, e71155 ([PMC13284522](https://pmc.ncbi.nlm.nih.gov/articles/PMC13284522/)). The paper linked in the issue | Membrane and spray-drying route | CC BY 4.0 |
| 10 | Guyomarc'h, F. et al., [Life cycle inventory datasets of an industrial-scale milk fractionation process](https://doi.org/10.1016/j.dib.2024.110676), *Data in Brief* 55, 2024, 110676. Article only | Liquid lactose route, cleaning solutions | CC BY 4.0 |
| 11 | [EP 3 262 200 B1](https://patents.google.com/patent/EP3262200B1/en), calcium phosphate removal from whey permeate | Calcium phosphate step | Patent text. Facts only |
| 12 | Flottweg, [Lactose manufacture](https://flottweg.com/applications/chemicals-pharmaceuticals-food/lactose) | Dry solids after the decanter, number of washes | All rights reserved. Supplier claim, facts only |
| 13 | [US 4,099,983](https://patents.google.com/patent/US4099983A/en), Process for preparing high purity lactose | Wash ratio, plant run | As source 2 |
| 14 | [Best Available Techniques Reference Document for the Food, Drink and Milk Industries](https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf), JRC118627, 2019. [Archive copy read](https://web.archive.org/web/2023/https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf). Printed page numbers | Whole-whey route, mother liquor use, water reuse, dust | Commission document, reuse allowed with acknowledgement under Decision 2011/833/EU |
| 15 | Halfwerk, R. et al., [Recovery of lactose from simulated delactosed whey permeate](https://doi.org/10.3168/jds.2023-23249), *J. Dairy Sci.* 106(9), 2023 ([copy read](https://edepot.wur.nl/636868)) | Mother liquor analysis and handling | CC BY 4.0 |
| 16 | [US 9,079,932](https://patents.google.com/patent/US9079932B2/en), Method for increasing the yield in lactose production (III), 2015, DMK | Fines loss | As source 2 |

**Not used for any value:** [Lactose and Derivatives](https://doi.org/10.1002/14356007.a15_107.pub2) (Ullmann). We read the scope notes in the issue, not the article.

**Library records.** The files named above. Data under CC BY 4.0.
