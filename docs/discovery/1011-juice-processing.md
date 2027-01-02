---
stage: design-brief/v1
issue: 1011
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1011-juice-processing.md
    issue: 1011
    author: claude
  sha256: ca13d9b739c50c54e1e238aad29d89433cfa3983388de427a4812e6e885a8818
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Introduction: 1 t of concentrate at the plant gate. Route evidence adds a calculated
          22.6 t/h for one 100,000 kg/h evaporator.'
      feeds:
        state: present
        evidence: 'Mass balance: 9,848.5 kg of oranges and 8.9 kg of lime per tonne of concentrate, with
          55% juice yield at 12 °Brix.'
      product_grade_state:
        state: present
        evidence: 'Introduction: unsweetened bulk frozen concentrated orange juice at 65 °Brix, held at
          about -10 °C, under the US name for concentrate for manufacturing.'
      route:
        state: present
        evidence: Route evidence selects multi-effect evaporation followed by chilling. Not-from-concentrate
          juice is a later variant, and freeze concentration or membranes miss the 65 °Brix grade.
      boundary:
        state: present
        evidence: 'Boundary: washing, extraction, finishing, evaporation, cold storage, peel-oil recovery
          and the feed mill are inside. Growing, haulage, drums, retail packing and dilution are outside.'
      assumptions:
        state: present
        evidence: Mass balance and Evaporator steam label lime at 0.2% of residue, zero juice-solids loss,
          85% boiler efficiency and short tons as assumed.
      comparison:
        state: present
        evidence: Mass balance compares 9.85 t of fruit per tonne with 10.57 t from the USDA forecast
          at 65 °Brix. Evaporator steam compares seven effects (1.66 GJ/t) with five (2.28 GJ/t).
      target:
        state: absent
        evidence: Not found. The brief closes with a list of six data gaps and names no next output to
          be produced from this scope.
    consistency:
      confirmed: true
      evidence: 'The items that are stated agree. Recomputed: 101.54 kg of concentrate and 448.46 kg of
        evaporation per tonne of fruit, the residue split, 9,857.3 kg on both sides, 79% residue moisture,
        the USDA cross-check, steam of 736 and 1,008 kg/t with their heat, and the 41% allocation share.
        The feed-mill water is a closing term, as the brief says.'
    sources:
      confirmed: true
      evidence: All nine sources were read and support the brief. [1] box mass, Matão intake, evaporator
        size, seven effects at 6 kg water per kg steam, 65-66 °Brix, -10 °C, lime, peel oil and the 40
        and 42 °Brix limits; [2] the product name rule; [3] about 35 plants, 100,000 boxes a day, 50%
        juice, 12 to 65 °Brix; [4] and [5] 300 and 30 million litres, by the end of 2023; [6] 10.737 and
        1.0001 Mt at 66 °Brix including converted NFC; [7] three dryers, two pellet coolers, 30 million
        boxes and the dryer ratings; [8] 55% juice yield, 4.0 kg pellets and 0.3 kg oil per box; [9] steam
        economy 4.38, 180 kW at 36 tons/h and the March 1979 site energy. No mismatch found.
    open:
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered season balance with juice-solids losses at a named concentrate plant.
    - Peel-dryer fuel, chilling and cold-storage electricity, and wastewater load.
    - Dated plant-gate prices for an economic allocation between concentrate, pellets and oil.
---
# Frozen concentrated orange juice, 65 °Brix

[Issue #1011](https://github.com/ChemE-as-Code/process-library/issues/1011) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Proposed, unreviewed

**Keep P3.** The route is commercial at large scale, and a screening mass balance closes on open sources. No source
found gives a metered balance for one named plant, so losses, utilities and wastewater are still missing.

The product is **unsweetened frozen concentrated orange juice (FCOJ) at 65 °Brix, in bulk**. The functional unit is
**1 t of concentrate at the plant gate**. Concentrate at 65–66 °Brix is the most common traded form [1]. US rules
call the bulk grade "concentrated orange juice for manufacturing" and require its °Brix in the name [2]. "Frozen" is
a trade term: at −10 °C and 65 °Brix the concentrate does not set solid [1].

**Difference from [Beverages #872](872-beverages.md).** That brief buys orange concentrate and makes a carbonated
soda in PET bottles, and it excludes still juice. This one starts from fruit and stops at the concentrate, so it
could supply #872. [Pectin #710](710-pectin.md) starts from dried, washed citrus peel and competes for the same
residue.

## Route evidence

| Route after juice extraction and finishing | Demonstrated scale | Decision |
| --- | --- | --- |
| Multi-effect evaporation to 65–66 °Brix, then chilling to about −10 °C | Citrosuco, Matão, Brazil: fruit intake up to 60 million boxes (2.4 Mt) a season for the whole site; its split between products is OPEN [1]. Florida, 1994: about 35 plants made FCOJ, some taking over 100,000 boxes a day [3]. Single evaporators can exceed 100,000 kg/h of water [1]. | **Selected** |
| Not from concentrate (NFC): pasteurise at single strength, then store aseptically or frozen | Louis Dreyfus, Matão: expansion announced in 2022 to 300 million L/y of juice and 30 million L of storage, due by the end of 2023 [4, 5]. Completion, and the share of the 300 million L that is NFC, are OPEN. | Later variant. No evaporator, but about six times the mass to store and ship. |
| Freeze concentration or membranes | Limited commercial use. Freeze concentration reaches up to 40 °Brix and membranes a reported 42 °Brix [1]. Plant scale OPEN. | Rejected: misses the 65 °Brix grade. |

Evaporation is selected because most orange juice worldwide is made as concentrate [1], and because its main duty
follows from the two °Brix values. USDA's Brazil office forecast 1.0001 Mt of juice from 10.737 Mt of
processed oranges for 2024/25 [6]. That total is expressed as 66 °Brix concentrate and includes converted NFC
exports, so it is not FCOJ output alone.

**Calculated** scale: one 100,000 kg/h evaporator would make 100,000 / 4416.7 = 22.6 t/h of product from 223 t/h
of fruit, using the balance below.

## Boundary

- **In:** oranges delivered to the plant, lime for the peel, fuel, electricity, water and cleaning chemicals.
- **Inside:** washing and grading, juice extraction, finishing and centrifuging, evaporation with aroma recovery,
  chilling and bulk cold storage, peel-oil recovery, and the feed mill that turns peel into pellets.
- **Out:** 65 °Brix concentrate, citrus pellets, peel oil and d-limonene, evaporated water, dryer exhaust, wastewater.
- **Outside:** growing, picking and haulage of fruit, drums and retail packing, dilution back to drinking strength,
  and distribution.

The feed mill is inside because larger plants usually have one [1]. As an example, the proposed air permit for
Florida's Natural Growers, Lake Wales, lists three peel dryers with waste-heat evaporators and two pellet coolers,
with a site limit of 30 million boxes of citrus in any 12 months [7]. The permit does not give the FCOJ share.

## Mass balance

A box of oranges is 40.8 kg [1, 8].

| Basis | Value | Status |
| --- | ---: | --- |
| Juice yield | 55% of fruit mass | University of Florida, typical [8]. Two other sources say about 50% [1, 3]. |
| Fresh juice | 12 °Brix | Approximate [3]; °Brix is read as % soluble solids by mass |
| Dry pellets, 10% water | 4.0 kg/box | Typical potential amount [8] |
| Peel oil plus d-limonene | 0.3 kg/box | Typical potential amount [8] |
| Lime | 0.2% of wet residue | ASSUMED, within 0.15–0.25% [1] |
| Loss of juice solids; aroma draw-off | 0 | ASSUMED; measured values OPEN |

**From °Brix to water, per tonne of fruit**

1. Juice: 1000 × 0.55 = 550 kg. Wet residue (peel, pulp, rag, seeds): 1000 − 550 = 450 kg.
2. Soluble solids in the juice: 550 × 0.12 = 66.0 kg.
3. Concentrate holding those solids at 65%: 66.0 / 0.65 = 101.54 kg.
4. Water evaporated from juice: 550 − 101.54 = 448.46 kg.
5. Fruit per tonne of product: 1000 / 101.54 = 9.848 t.

**Residue, per tonne of fruit**

1. Pellets: 4.0 / 40.8 × 1000 = 98.04 kg, of which 9.80 kg is water.
2. Oil and d-limonene: 0.3 / 40.8 × 1000 = 7.35 kg.
3. Lime: 450 × 0.002 = 0.90 kg, taken to end up in the pellets.
4. Water leaving the feed mill, by difference: 450 + 0.90 − 98.04 − 7.35 = 345.51 kg.

| Stream | kg/t fruit | kg/t concentrate |
| --- | ---: | ---: |
| Oranges, in | 1000.00 | 9848.5 |
| Lime, in | 0.90 | 8.9 |
| **Total in** | **1000.90** | **9857.3** |
| Concentrate, 65 °Brix | 101.54 | 1000.0 |
| Water evaporated from juice | 448.46 | 4416.7 |
| Citrus pellets, 10% water | 98.04 | 965.5 |
| Peel oil and d-limonene | 7.35 | 72.4 |
| Water from the feed mill | 345.51 | 3402.7 |
| **Total out** | **1000.90** | **9857.3** |

The feed-mill water is a closing term, so the zero residual proves the arithmetic and not the data. Two independent
checks support the size of the numbers:

- The balance implies (345.51 + 9.80) / 450 = 79% water in the wet residue. Tetra Pak gives about 80% [1].
- The USDA forecast gives 10.737 / 1.0001 = 10.74 t of fruit per tonne at 66 °Brix, or 10.57 t at 65 °Brix. That
  lies between this case (9.85 t) and the 50% yield case (10.83 t).

**What moves the result.** Water evaporated per tonne of product is 1000 × (65 / B − 1) for juice at B °Brix. It
does not depend on juice yield: 4909 kg at 11 °Brix, 4417 at 12 and 4000 at 13. Yield changes the fruit demand.

**Left out.** Wash water, oil-emulsion water and cleaning water enter and leave outside this balance, and their
amounts are OPEN. Water used to wash juice solids out of the pulp would raise both product and evaporation. The oil
figure is a potential covering peel oil and d-limonene; Tetra Pak puts recovered peel oil alone at about 0.3% of
fruit, or 3 kg/t [1]. The same University of Florida table lists molasses, pectin and frozen pulp. They draw on the
same residue, so they are not added here: this case returns the molasses to the peel.

## Evaporator steam, on a boiler-heat basis

Boiler heat here means steam enthalpy less feedwater enthalpy. Water evaporated is 4416.7 kg/t concentrate.

| Case | Steam economy, kg water/kg steam | Steam, kg/t | Boiler heat, GJ/t | Fuel, GJ/t |
| --- | ---: | ---: | ---: | ---: |
| Seven effects, vendor figure [1] | 6 | 736 | **1.66** | 1.95 |
| Five effects, 1980 design calculation [9] | 4.38 | 1008 | 2.28 | 2.68 |

Assumptions:

- Steam reaches the first effect saturated at 100 °C (212 °F), as in the design calculation [9]. All condensate
  returns to the boiler at 100 °C. The heat is then (1150.4 − 180.07) Btu/lb × 2.326 = 2257 kJ/kg.
- Worked case: 4416.7 / 6 = 736.1 kg, and 736.1 × 2257 / 10⁶ = 1.66 GJ.
- Fuel uses an ASSUMED boiler efficiency of 85% on lower heating value.
- Blowdown, line losses, start-up and cleaning steam are left out. If no condensate returned and feedwater entered
  at 15 °C (63 kJ/kg), the first case would need 1.92 GJ of boiler heat.

The five-effect design concentrates 48,872 lb/h of juice to 8,825 lb/h [9]. Juice at 12 °Brix would leave at
66.5 °Brix, so its duty matches this case. Both economies are design or vendor values. A metered one is OPEN.

## Other energy

- **Fruit unloading and extraction:** 180 kW at 36 tons/h of fruit, from motor currents measured at Sunkist's
  Ontario, California plant [9]. With short tons ASSUMED this is 5.5 kWh/t fruit, or 54 kWh/t concentrate.
- **Whole-site context:** the same site used 83.6 kWh and 2.2 million Btu of gas per ton of fruit in March 1979 [9],
  or 92 kWh and 2.56 GJ per tonne. It also made pectin and other specialities, so these are not FCOJ figures.
- **Peel drying:** OPEN. The Lake Wales ratings [7] give 50 million Btu/h for 27 short tons/h of water, or
  2.15 MJ/kg. That is less than the heat needed to vaporise water at 100 °C, so the maximum ratings cannot describe
  one steady operating point.
- **Chilling, cold storage and evaporator pumps:** OPEN.

## Peel co-products and allocation

Pellets and oil are included as co-products, which means the shared burdens must be split.

1. **Subdivide first.** Give juice evaporation, chilling and cold storage to the concentrate. Give pressing, drying
   and pelletising to the pellets, and oil centrifuging to the oil.
2. **Allocate the rest.** Fruit, washing and extraction serve all three products. On dry mass plus oil the
   concentrate carries 650 / (650 + 869.0 + 72.4) = **41%**. This is a screening value only.
3. **Test the choice.** A mass basis loads low-value feed heavily. An economic split needs dated plant-gate prices,
   which are OPEN. Crediting pellets against another cattle feed is a further option.

The waste-heat evaporator runs on dryer exhaust, so count its heat once, under the dryer fuel.

## Open points

1. Metered fruit, juice, °Brix and concentrate for one season at a named FCOJ plant, with solids losses.
2. Measured steam economy, steam pressure, condensate return and evaporator cleaning time.
3. Peel-dryer fuel, press-liquor flow and strength, and recovered oil and d-limonene separately.
4. Electricity for chilling and cold storage, and storage time.
5. Water intake, wastewater flow and load, and volatile organic emissions from the dryers.
6. Prices for an economic allocation.

## Source register

Numbers are restated in our own form. No text, tables or figures are copied.

1. Tetra Pak, [The Orange Book, "Fruit processing"](https://orangebook.tetrapak.com/chapter/fruit-processing).
   Web chapter without page numbers. Section 5.1 (boxes, plant sizes, juice share, peel oil), section 5.7 opening
   (evaporator size, seven effects, steam use) and its closing paragraphs (−10 °C, 65–66 °Brix), section 5.7.6
   (alternatives), feed mill process steps (moisture, lime, pellets). Vendor copyright, no open licence.
2. [21 CFR 146.153](https://www.law.cornell.edu/cfr/text/21/146.153), paragraphs (a) and (b). Federal regulation,
   public domain, read on the Cornell LII copy.
3. R. F. Matthews, University of Florida, [Frozen Concentrated Orange Juice From Florida Oranges, FS 8](https://ufdcimages.uflib.ufl.edu/IR/00/00/46/48/00001/CH09500.PDF),
   April 1994. P. 1 (plants, boxes a day), p. 2 steps 4 and 7 (juice share, 12 and 65 °Brix), p. 3 (°Brix as a
   percentage). Reuse licence unverified, treated as copyright.
4. ESM Magazine, [Louis Dreyfus Company expands orange juice capacity in Brazil](https://esmmagazine.com/supply-chain/louis-dreyfus-company-expands-orange-juice-capacity-in-brazil-167577),
   22 March 2022, second paragraph (capacities). Copyright. Reports a company announcement, not output.
5. Food Ingredients First, [LDC builds storage tanks in Brazil](https://www.foodingredientsfirst.com/news/ldc-builds-storage-tanks-in-brazil-to-boost-not-from-concentrate-orange-juice.html),
   22 March 2022, opening paragraph (planned completion date). Copyright.
6. USDA Foreign Agricultural Service, [Brazil Citrus Annual, BR2024-0043](https://citrusindustry.net/wp-content/uploads/2025/01/Citrus-Annual_Brasilia_Brazil_BR2024-0043.pdf),
   20 December 2024, PDF p. 17, table 2, "New Post" column for 2024/25, and the note above it on NFC conversion.
   US government work, read on a trade-press copy.
7. Florida Department of Environmental Protection, [proposed Title V permit 1050002-013-AV](https://www.epa.gov/system/files/documents/2025-03/2.-1050002.013.av_.p-permit.pdf),
   PDF p. 5 (equipment), p. 9 condition FW10 (fruit limit), p. 11 (dryer ratings). Public record, reuse licence
   unverified. The ratings are permitted maxima. Issue of the final permit was not checked.
8. R. M. Goodrich and R. J. Braddock, University of Florida, [Major By-Products of the Florida Citrus Processing Industry, FSHN05-22](https://journals.flvc.org/edis/article/download/115267/113570),
   revised February 2006, p. 1, table 1 and its footnote. Reuse licence unverified, treated as copyright.
9. Sunkist Growers and Jet Propulsion Laboratory, [Energy Conservation in Citrus Processing, DOE/CS/40263-T1](https://digital.library.unt.edu/ark:/67531/metadc1058221/m2/1/high_res_d/5137967.pdf),
   15 June 1980. PDF p. 47 (site products), p. 50 (site energy, 180 kW), p. 55 (36 tons/h, five-effect result),
   pp. 60–62 (enthalpies and balance). Report for the US Department of Energy, contractor copyright unverified.

The Ullmann entry and the Agribalyse listing named in the issue were not consulted and supply no values here.
