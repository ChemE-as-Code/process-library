---
stage: design-brief/v1
issue: 1009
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
    document: 1009-food-packaging.md
    issue: 1009
    author: claude
  sha256: 51ba0354d94022a1d69d9276c7f7b7014ca3968be981f46d168dd1893ff5200b
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 preforms (23.5 kg) at the plant gate. No plant rate is chosen, only
          site checks (70,000 t/a on 14 lines).
      feeds:
        state: present
        evidence: Boundary names bottle-grade PET chips from pet-1. Material balance needs 23.5 kg of
          new dry PET with 0.25% moisture as delivered. Colour dose is OPEN.
      product_grade_state:
        state: present
        evidence: 'Product table: solid 23.5 g preform, 112 mm long, 29/25 water finish, 100% PET without
          recycled content.'
      route:
        state: present
        evidence: Route selects injection moulding of PET preforms from seven container and film options.
      boundary:
        state: present
        evidence: Boundary and process chain runs from chip receipt to packed preforms with the regrind
          loop inside. PET production, bottle blowing and filling are outside.
      assumptions:
        state: present
        evidence: Material balance marks as ASSUMED the reading of the 4% moulding loss, full return of
          rejects and dry regrind.
      comparison:
        state: present
        evidence: Electricity sets 20.9 kWh per 1,000 preforms at a US plant beside an upper limit of
          21.4 from the Barbastro declaration and 34.9 from the library moulding dataset.
      target:
        state: present
        evidence: The closing priority paragraph names a screening dataset that extends pet-1 to a preform
          as the first step.
    consistency:
      confirmed: true
      evidence: Recomputed the melt (24.479 kg), rejects (0.979 kg), chip water (0.0589 kg), all five
        sensitivity cases, 571 kg/h per line, 20.9 kWh and 6.6 MJ per 1,000. All agree. pet-1 confirms
        about 0.80 dl/g and the library moulding dataset 1.485 kWh and 3.56 MJ per kg. The 4% loss exceeds
        the declared 400 t of reuse about sevenfold, which the brief states and which leaves new PET unchanged.
    sources:
      confirmed: false
      evidence: 'Source 1''s page confirms only the product identity (23.5 g, 112 mm, W29/25 water preform,
        Novapet, Spain); its per-preform figures on pp. 15-18 sit in the declaration file, which was not
        read. Source 3 confirmed for every audit line used (MU0063, MS0409, NC0412, LE0465, AM0724, MA0752,
        CO0582) and its CC BY 4.0 terms; sources 2, 4, 5, 6, 7, 8, 10 and 11 confirmed for bottle weights,
        70,000 t/a on 14 lines, drying and regrind, film capacity and speed, 20 ppm and 0.55/0.26 kWh/kg,
        2,500 million units and the resin limits. Unreachable: source 12 (robots rule), which carries
        the 4% moulding loss, source 13 (no content) for the migration limits, and the two encyclopedia
        entries (403), declared pointers.'
    open:
    - The 4% moulding loss that sizes the regrind loop and the upper-case feed comes from a source that
      could not be read, and the reference plant's own reuse figure is about seven times smaller; a readable
      loss figure, or the reference plant's reject rate, is needed before the loop is built on.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Preform weight behind the US electricity audit, and the split by machine, are inventory data for
      a later phase.
    - Measured reject rate, mould cavities, cycle time and melt temperature belong to sizing.
    - Migration tests and the hazard review.
---
# Food packaging: PET bottle preform

[Issue #1009](https://github.com/ChemE-as-Code/process-library/issues/1009) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model the injection moulding of a 23.5 g PET preform for water bottles.** A preform is the thick,
test-tube-shaped part that a bottler later heats and blows into a bottle. The plant buys PET chips, dries
them, melts them, moulds them and ships packed preforms. The functional unit is **1,000 preforms (23.5 kg) at the plant
gate**.

**Making 1,000 preforms takes about 23.5 kg of new PET and about 21 kWh of electricity.** The moulds take about 24.5 kg
of melt. The extra 0.98 kg is rejects, which the plant grinds and feeds back. The reference plant has such a
reprocessing unit [1, p. 18]. If no rejects were fed back, the plant would need up to 24.5 kg of new PET. The size of
the loop rests on a 4% moulding loss from a European Commission report, not on data from the reference plant.

The electricity figure is the 2025 audit of a US plant that makes 2.5 billion preforms a year. That audit does not give
the preform weight, which is the main gap.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Weight | **23.5 g**, of which 2.39 g is the threaded mouth | [1, p. 8] |
| Length | 112 mm | [1, p. 8] |
| Mouth | 29/25 water finish | [1, p. 8] |
| Material | 100% PET, no recycled content. The recipe, including the blue colour, is confidential | [1, pp. 14–15] |
| Use | Blown into bottles for water | [1, p. 8] |
| Packing | Returnable plastic boxes and metal cages | [1, p. 10] |
| **Functional unit** | **1,000 preforms = 23.5 kg**. One tonne is 42,553 preforms | *Calculated* |

This is a real grade from a named plant: Novapet in Barbastro, Spain [1, p. 6].

**Weights vary a lot between bottles.** Average US weights are 11.2 g for a 500 ml water bottle, 22.1 g for a 16.9 oz
soft drink bottle and 43.9 g for a 2 litre bottle [2, Table 13, p. 30]. Any figure per 1,000 preforms therefore needs a
stated weight.

## Route

"Food packaging" covers many products. The table compares seven ways to make a container or film at industrial scale.

| Option | Demonstrated scale | Site energy, *calculated* | Decision |
| --- | --- | --- | --- |
| **PET preform, injection moulded** | US site: 2.5 billion a year, or 285,000 an hour [3, MU0063]. Barbastro: 70,000 t/a on 14 lines, or 571 kg/h per line [4] | 20.9 kWh per 1,000 | **Selected** |
| PET bottle, finished | US site: 950 million a year, or 119,000 an hour [3, NC0412] | 61.0 kWh per 1,000 | Next step after the preform. The audit does not say whether this site moulds its own preforms |
| Thermoformed plastic tray | US site: 265 million a year, or 44,000 an hour [3, LE0465] | 32.4 kWh per 1,000 | About half the sheet becomes trim [5, 1:54–58] |
| Blow-moulded HDPE container | US site: 7,440 t/a, or 1,225 kg/h [3, AM0724] | 0.68 kWh/kg | Second choice. `polyethylene-1` could supply it |
| Biaxially oriented polypropylene film | One line: 81,200 t/a [6]. Tenter lines run at 100–400 m/min or more [7, 7:27–30] | **OPEN** | Film belongs to [#996](https://github.com/ChemE-as-Code/process-library/issues/996) |
| Aluminium drinks can | US site: 3.36 billion a year, or 384,000 an hour [3, MA0752] | 10.5 kWh and 59 MJ of gas per 1,000 | Metal forming, not a chemical route |
| Glass bottle | US site: 1.24 billion a year, or 142,000 an hour [3, CO0582] | 83.9 kWh and 879 MJ of gas per 1,000 | Belongs with glass melting |

Hourly rates are yearly output divided by the operating hours in the audit, or by 8,760 h where the source gives none.
They are averages for a whole site, not line ratings. The audits do not describe the process steps, and the products
differ in size, so **the energy column does not rank the options**.

**Why the preform:**

- The weight, boundary and process steps come from one public declaration for one product.
- Plant output, electricity, gas and water come from an openly licensed audit.
- The library already makes the feed in `pet-1`.
- A preform is sold and shipped as a product, so the boundary ends at a real market.

**Two variants of the same route:**

- **No separate dryer.** A patent describes a twin-screw extruder with vacuum vents that takes undried PET
  [8, 2:48–67]. Its plant scale is **OPEN**.
- **Molten PET piped straight from the polymer plant to the moulds.** A patent describes this too [9, Example 1]. It
  removes the chip step and ties both plants together. Its plant scale is **OPEN**.

## Boundary and process chain

**In:** bottle-grade PET chips, colour, electricity, gas, make-up water and packaging.
**Out:** packed preforms, water vapour, exhaust air, cooling-water blowdown and a trace of PET for outside recycling.
**Loop inside the boundary:** rejected preforms and purgings are ground and fed back.
**Outside:** PET production, bottle blowing, caps, labels, filling, distribution and end of life.

| Step | What happens | Reference value |
| --- | --- | --- |
| Receiving | Chips go to silos and are moved by air | [1, pp. 10–11] |
| Drying | Hot, dry air removes moisture, because water breaks PET chains in the melt | 149–204 °C for four hours [5, 4:10–12], down to about 20 ppm water [8, 2:12–14] |
| Colour dosing | Dye or additive is added | [1, p. 11]. Amount **OPEN** |
| Melting | A screw melts the chips | Melt temperature for this grade **OPEN** |
| Moulding | Melt is injected into a cooled mould with many cavities | [1, p. 10]. Cavities and cycle time **OPEN** |
| Cooling | Preforms finish cooling in chilled holders outside the mould | [1, p. 10] |
| Packing | Preforms drop on a belt and fill boxes or cages | [1, pp. 10–11] |
| Regrinding | Waste material is shredded and returned to the process | [1, p. 18]. We return it ahead of the dryer (**ASSUMED**) |

**Line size check.** 70,000 t/a over 14 lines and 8,760 h is 571 kg/h per line, or 24,300 preforms an hour at 23.5 g.
The plant works around the clock all year [4]. Stops and mould changes lower the average, so a running line makes more.

**Plant size check.** At 23.5 g, 70,000 t/a is 2.98 billion preforms. The company expected to pass 2.5 billion units in
2021 [10]. The two numbers are of the same size, but they come from different years and the plant makes many weights.

## Does the library polymer fit?

**Yes in type.** `pet-1` makes bottle-grade chips with an intrinsic viscosity of about 0.80 dl/g and about 1 ppm of
acetaldehyde. A commercial bottle resin is sold at 0.82 ± 0.02 dl/g, with at most 1.0 ppm of acetaldehyde and 0.25%
moisture [11, p. 1]. The viscosities overlap. Colour, crystallinity and dust of the library product are **OPEN**.

## Material balance

All values are *calculated* per 1,000 good preforms.

**Inputs to the calculation**

- **Product:** 23.5 kg [1, p. 8], taken as dry PET.
- **Moulding loss:** 4% [12, p. 11]. We read this as 4% of the PET entering the moulding step (**ASSUMED**). The source
  is a dataset description, not a plant measurement.
- **Fate of rejects:** all are ground and fed back ahead of the dryer. This follows the reference plant, but the full
  return is **ASSUMED**. The regrind is taken as dry (**ASSUMED**).
- **Chip moisture:** 0.25% as delivered, which is a sales limit and so a high value [11, p. 1]. After drying, 20 ppm of
  the dry PET [8, 2:12–14].
- **Colour:** left out, amount **OPEN**.

**Steps**

1. PET melted: 23.5 / (1 − 0.04) = **24.479 kg**.
2. Rejects, ground and fed back: 24.479 − 23.500 = **0.979 kg**.
3. New PET: 24.479 − 0.979 = **23.500 kg**.
4. Water with the new chips: 23.500 × 0.0025 / 0.9975 = **0.0589 kg**.
5. Water left after drying: 24.479 × 20 / 1,000,000 = **0.0005 kg**. The other **0.0584 kg** goes to the dryer air.

| kg | In | Preforms | Dryer air | Left in the melt | Internal loop, not in the totals |
| --- | ---: | ---: | ---: | ---: | ---: |
| PET, dry | 23.500 | 23.500 | 0 | 0 | 0.979 |
| Water | 0.0589 | 0 | 0.0584 | 0.0005 | 0 |
| **Total** | **23.559** | **23.500** | **0.058** | **0.0005** | **0.979** |

**The balance closes by construction**, because the feed is found from the outputs. It does not test the data. Per tonne
of preforms the plant needs 1,000 kg of new dry PET and melts 1,042 kg. Dust and volatile losses are not included and
are **OPEN**.

**What the reference plant declares about rejects**

- **They are reused.** Novapet has installed a reprocessing centre that shreds waste material and returns it to the
  process. It saves up to 400 t of raw material [1, p. 18]. The declaration gives no period for the 400 t. It does not
  say how much of it comes from moulding.
- **Almost nothing leaves for recycling.** The core stage, which includes the moulding plant, sends out 5.66 × 10⁻⁸ kg
  of material for recycling per preform [1, p. 17]. That is about 0.00006 kg per 1,000 preforms, against 0.979 kg of
  rejects in our balance. We leave this trace out of the table.
- **What 400 t means.** If it is per year, it is 400 / 70,000 = **0.6%** of the output in [4] (**ASSUMED**, the years
  may differ). That is 0.134 kg per 1,000 preforms.
- **This does not match our 4% loss.** At 70,000 t/a, a 4% loss is about 2,920 t/a of rejects, or seven times the 400 t.
  The loss at this plant may be well below 4%, or some rejects may be reused by another path. The declaration does not
  settle this. The new PET per preform is the same either way, as long as the rejects are fed back.
- **The product is still declared free of recycled material** [1, p. 15]. We read this as not counting the plant's own
  regrind (**ASSUMED**).

**Other flows**

- **There is no edge trim.** Preforms are moulded one by one, so losses are rejects, start-up parts and purgings. Their
  split is **OPEN**.
- **Packaging:** 0.21 kg per 1,000 preforms, mostly the metal cages [1, p. 15]. This is the share per trip.
- **Dryer air:** a rule of thumb is 1 cubic foot per minute for each pound of PET [5, 4:10–12]. A resin maker states
  it per pound per hour of throughput [11, p. 2]. That is 3.75 m³/kg, or 92 m³ per 1,000 preforms. The air is reused after
  drying. The volume conditions are not stated.

### Sensitivity

| Case | New dry PET, kg | Melt, kg | Reground, kg | Rejects leaving, kg | New PET per tonne of preforms, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference: 4% loss, all reground** | **23.500** | **24.479** | **0.979** | **0** | **1,000** |
| 400 t/a reground, no other loss (**ASSUMED**) | 23.500 | 23.634 | 0.134 | 0 | 1,000 |
| Upper case: 4% loss, no regrind | 24.479 | 24.479 | 0 | 0.979 | 1,042 |
| 2% loss, no regrind (**ASSUMED**) | 23.980 | 23.980 | 0 | 0.480 | 1,020 |
| 1% loss, no regrind (**ASSUMED**) | 23.737 | 23.737 | 0 | 0.237 | 1,010 |

**The cases without regrind differ from the reference plant.** That plant returns waste to the process [1, p. 18] and
declares only about 0.00006 kg per 1,000 preforms as material for recycling [1, p. 17]. The upper case is a cautious
figure for a plant that sells all its rejects.

**The reground share is about 0.6% of output if the 400 t is per year** (**ASSUMED**, see above). The exact rate and the
causes of rejects are **OPEN**. Regrind has lost some viscosity, which can make it unfit for drinks bottles
[5, 3:59–63]. The declaration does not say how the plant deals with this.

## Energy and water

### Electricity

| Source | Covers | kWh per 1,000 preforms | kWh/kg at 23.5 g |
| --- | --- | ---: | ---: |
| US plant, 2025 [3, MU0063] | Whole site, preforms | **20.9** | **0.89** |
| US plant, 2023 [3, MS0409] | Whole site, preforms and bottles together | 12.2 | 0.52 |
| Barbastro declaration, 2020 data [1, p. 17] | Upper limit, see below | 21.4 | 0.91 |
| Patent, conventional line [8, 1:47–52 and 2:67–3:3] | Drying and melting only | 13.5 | 0.55 per kg melted |
| Patent, no separate dryer [8, 3:1–3] | Melting only, the inventor's claim | 6.4 | 0.26 per kg melted |

- **Reference: 20.9 kWh per 1,000**, from 52,245,830 kWh / 2.5 billion preforms. Using it for a 23.5 g preform is
  **ASSUMED**.
- **The weight at the US plant decides the value per kilogram.** It would be 1.87 kWh/kg at 11.2 g, 0.95 at 22.1 g and
  0.47 at 44.1 g. The weights are US averages [2, Table 13, p. 30].
- **Upper limit from the declaration.** The core stage uses 0.0251 MJ of renewable and 0.0518 MJ of non-renewable primary
  energy per preform as energy carrier. If each kWh used counts as at least 3.6 MJ, the plant uses at most
  0.0769 / 3.6 = 0.0214 kWh per preform. If the primary energy listed as raw material was also energy, the limit rises to
  0.0355 kWh.
- **Load:** the US plant averages 5.96 MW, against a mean monthly peak of 6.79 MW. That is a steady, all-year load.
- **Split** between dryers, screws, clamps, chillers and compressed air: **OPEN**.

**The library's general moulding dataset does not fit.** `plastic-injection-moulded-part` in
`lci/open/plastics-conversion.yaml` uses 1.48 kWh of electricity and 3.56 MJ of gas heat per kg. It is a US average for
polypropylene and HDPE parts. At 23.5 g this would be 34.9 kWh per 1,000, or 67% above the reference.

### Gas and water

| Item | US preform plant [3, MU0063] | Per 1,000 preforms |
| --- | --- | ---: |
| Natural gas | 15,526 million Btu a year | 6.6 MJ |
| Water bought | 23,368 thousand US gallons a year | 35 litres |
| Water discharged | **OPEN**. The audit lists more water out than in, and the database gives the unit as gallons | **OPEN** |

What the gas and water are used for is not recorded. Space heating or dryer heat, and cooling-tower make-up, are possible
uses. The Spanish declaration gives 44 litres of fresh water per 1,000 preforms for its core stage [1, p. 17]. That
life-cycle figure may include water used by suppliers of energy.

## Food contact

In the EU, plastic for food contact falls under Regulation (EU) No 10/2011 [13]. These limits apply to the finished
article in contact with food:

| Limit | Value | Place in the regulation |
| --- | ---: | --- |
| All substances together | 10 mg per dm² of contact surface | Article 12 |
| Acetaldehyde, as a group with one other substance | 6 mg/kg food | Annex I, Table 2, group 1 |
| Terephthalic acid, as a group | 7.5 mg/kg food | Annex I, Table 2, group 28 |
| Antimony | 0.04 mg/kg food | Annex II |

Antimony matters because `pet-1` uses an antimony catalyst. **We have not assessed whether any product meets these
limits.** Migration depends on the bottle, the food, time and temperature. Migration tests are **OPEN**.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `pet-1` and `pet-bottle-grade-atlas` | Main feed, 23.5 kg per 1,000 preforms. Up to 24.5 kg if no rejects are reground |
| [Beverages brief](872-beverages.md) | A customer. It buys two PET preforms per litre of drink |
| `bhet-pet-glycolysis-1` | No flow in the reference case, because rejects are reground. Possible outlet for up to 0.98 kg per 1,000 preforms at a plant without regrind. It takes post-consumer flake, so fit is **OPEN** |
| `polypropylene-1`, `polyethylene-1` | Feeds for the film and HDPE container options, not used here |
| `plastic-injection-moulded-part` | A different product, see [Electricity](#electricity) |

## Hazards and emissions

**Not assessed.** The points below are a starting list, not a hazard review.

- **Acetaldehyde.** It forms when PET is held molten and affects the taste of drinks [8, 1:60–2:2]. The amount in the
  preform and in the workplace air is **OPEN**.
- **Hot melt and hot surfaces.** Screws, melt channels and dryers can burn skin.
- **Moving machinery.** The clamp, the take-out robot and the conveyors can trap people.
- **Chips and dust.** Spilled chips can reach drains. Dust from conveying and grinding may burn. Losses are **OPEN**.
- **Noise, hydraulic oil and refrigerants.** Data are **OPEN**.
- **Cooling water.** Blowdown volume and treatment chemicals are **OPEN**.

## Open points

1. Preform weight at the audited US plant, or electricity metered at a plant with known weights.
2. Exact reject and regrind rates at the reference plant, and the causes of rejects. The declared 400 t needs its period
   and origin, because it is far below the 4% loss used here.
3. Electricity by machine: dryer, screw, clamp, chiller and compressed air.
4. Mould cavities, cycle time and melt temperature for the 23.5 g preform.
5. Colour dose and any acetaldehyde scavenger.
6. Chip moisture as it arrives, instead of the sales limit.
7. Water discharged and the use of gas.
8. Acetaldehyde in the preform, and migration tests on the bottle.

**Priority: keep P3.** The product and its scale are well proven, and the balance is simple. The process has no intended
reaction and one drying step, so it adds little new chemistry. A screening dataset that extends `pet-1` to a preform is a
sensible first step.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Novapet S.A., [Environmental Product Declaration S-P-07872, PET preform W29/25, 112 mm, 23.5 g, Blue Aix](https://www.environdec.com/library/epd7872), 26 April 2023. Data for 2020 | Product, steps, packaging, primary energy, water, reuse of rejects (p. 18), material sent for recycling (p. 17) | Owned by the company, no open licence. Single facts only |
| 2 | Franklin Associates for NAPCOR, [Life cycle assessment of predominant U.S. beverage container systems](https://multisteps.com.au/media/2024/10/Franklin-Associates_Life-Cycle-Assessment-For-PET-Container_2023.pdf), 4 February 2023 | Bottle weights | No open licence. Single facts only |
| 3 | US Department of Energy, Industrial Assessment Centers database, records [MU0063](https://itac.university/assessment/MU0063), [MS0409](https://itac.university/assessment/MS0409), [NC0412](https://itac.university/assessment/NC0412), [LE0465](https://itac.university/assessment/LE0465), [AM0724](https://itac.university/assessment/AM0724), [MA0752](https://itac.university/assessment/MA0752) and [CO0582](https://itac.university/assessment/CO0582) | Plant output, electricity, gas, water | [CC BY 4.0](https://catalog.data.gov/dataset/industrial-assessment-centers-database) |
| 4 | Novapet, [Industrial plants](https://novapet.com/en/facilities/industrial-plants/) | Barbastro output, lines and working time | Company copyright, facts only |
| 5 | [US 5,503,790](https://patents.google.com/patent/US5503790A/en), Method of producing disposable articles utilizing regrind polyethylene terephthalate (PET), 1996 | Thermoforming trim, drying, regrind | US patent text, generally free of copyright under USPTO terms. Facts only |
| 6 | Construction World, [Cosmo First boosts BOPP capacity with new high-tech line](https://www.constructionworld.in/amp/policy-updates-and-economic-news/cosmo-first-boosts-bopp-capacity-with-new-high-tech-line/74382) | Film line capacity | Publisher copyright, facts only |
| 7 | [US 11,613,111](https://patents.google.com/patent/US11613111B2/en), Functional tie-layer formulations in biaxially oriented films containing HDPE, 2023 | Film line speed | As source 5 |
| 8 | [US 7,815,833](https://patents.google.com/patent/US7815833B2/en), Method for producing injection-molded parts, 2010 | Drying, energy, acetaldehyde, dryer-free variant | As source 5 |
| 9 | [US 5,945,460](https://patents.google.com/patent/US5945460A/en), Process for continuously producing polyester articles with scrap recycle in a continuous melt-to-preform process, 1999 | Direct melt variant | As source 5 |
| 10 | Novapet, [Novapet restructures its business divisions](https://novapet.com/en/news/novapet-restructures-its-business-divisions/) | Expected units in 2021 | Company copyright, facts only |
| 11 | Alpek Polyester, [Laser+ CSD (D90A) product information](https://www.alpekpolyester.com/wp-content/uploads/2022/06/Laser-CSD-D90A-PI-3.pdf), PDS-D90A 220228PB | Resin limits, dryer air | Company copyright, facts only |
| 12 | European Commission, Joint Research Centre, [Comparative LCA of alternative feedstock for plastic production, Report II, Annexes](https://eplca.jrc.ec.europa.eu/permalink/PLASTIC_LCI/Plastics%20LCA_Report%20II_Annexes_2020.06.03.pdf), draft of 3 June 2020 | Moulding loss | Commission document. Its datasets may have separate terms, so one fact only |
| 13 | [Commission Regulation (EU) No 10/2011](https://eur-lex.europa.eu/eli/reg/2011/10/2025-03-16), consolidated text of 16 March 2025 | Migration limits | EU law, reuse allowed with acknowledgement under Decision 2011/833/EU |

**Not used for any value:** [Foods, 4. Food Packaging](https://doi.org/10.1002/14356007.a11_583.pub2) (Ullmann) and
[Food Packaging](https://doi.org/10.1002/0471238961) (Kirk-Othmer) are discovery pointers only.
