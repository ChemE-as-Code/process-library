---
stage: design-brief/v1
issue: 1121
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
    document: 1121-wheat-flour-milling.md
    issue: 1121
    author: claude
  sha256: a093bdbc1db003f34090e3a0acda985c94b901d7bcf286c39c2308d955e9a93c
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit in Product, functional unit and capacity is 1,000 kg of bread flour
          at 14.3% moisture in bulk. Capacity is 530 t of wheat per day, giving 405 t of flour, scaled
          from a Kansas mill.
      feeds:
        state: present
        evidence: Balance table takes 1,307.7 kg of hard bread wheat at 12.0% moisture and 61.7 kg of
          tempering water per tonne. Energy adds 87.7 kWh of electricity and an optional fuel sensitivity.
      product_grade_state:
        state: present
        evidence: Product table sets unfortified white bread flour, 14.3% moisture, 0.55% ash on dry matter,
          in bulk. Protein is OPEN and tied to the wheat blend.
      route:
        state: present
        evidence: 'Six steps in Boundary and process outline: cleaning, tempering to 16.0% moisture with
          8 to 24 h rest, corrugated break rolls, purification, smooth reduction rolls, blending and loadout.'
      boundary:
        state: present
        evidence: Boundary table runs from delivered wheat to bulk loadout. Farming, baking, fortification
          premix, treatment agents and bags are outside.
      assumptions:
        state: present
        evidence: Basis table marks as ASSUMED the 1.0% screenings, germ moisture and zero dust loss.
          Flour as the reported mill output, the wheat class and the price proxy for low-grade flour are
          also ASSUMED.
      comparison:
        state: present
        evidence: Yield table sets this balance at 78.5% extraction beside 77.39% for the USA and 78.5%
          for the UK. Electricity is compared across UK, Kansas, Texas and Cuban mills (52 to 111 kWh/t
          flour).
      target:
        state: present
        evidence: 'Recommendation names a block model with five blocks (cleaning, tempering, milling with
          sifting, purification with aspiration, blending with loadout), shared with #902.'
    consistency:
      confirmed: true
      evidence: Recomputed the balance (wheat 1,307.7 kg, water 61.7 kg, vapour 26.2 kg, extraction 78.5%),
        all six sensitivity rows, 417 and 998 t of flour per 24 h, 85.4 and 80.8 kWh/t, 87.7 kWh per functional
        unit, the 1.5 MW mean load, the heat conversions and both allocation shares. All agree. Product,
        moistures and capacity match across the sections.
    sources:
      confirmed: false
      evidence: 'Read and supporting: [1] yields, ash and moistures, [4], [5] and [16] output and energy,
        [6] steps and dust factors, [7] rest time, [8] roll numbers, [9] tempering range, [10], [11] and
        [14] UK figures, [15] energy split, [19] prices, and the CC BY 4.0 licence of the assessment database.
        [20] carries no value. Only the abstract page of [3] was read, and it shows CC BY 4.0 where the
        brief lists a non-commercial licence. Not read: [2], [17] and [18] (robots rule), [12] (rate limit),
        [13] (robots rule). The library now holds wheat-grain activities for nine countries, so wheat
        is no longer uncovered as the overlap table says.'
    open:
    - 'Sources not reachable or not read in full: [3] (only the abstract page) carries the 12.0% wheat
      moisture, the Cuban capacity and electricity; [12] (rate limit) the 0.45% germ yield; [13] (robots
      rule) the screenings range and the sector allocation; [2] (robots rule) the 15% moisture limit;
      [17] and [18] (robots rule) the dust rules and exposure limit. Needed: a reading of each cited passage,
      with [3] and [12] first because they enter the balance.'
    - 'The overlap table calls wheat supply an uncovered background gap, and the recommendation holds
      work at concept level partly for that reason. The library now has open wheat-grain activities for
      nine countries. Needed: an updated statement of which one supplies this mill.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A matched mill record of wheat, water, products, moistures and metered energy, which the brief wants
      before going beyond concept level.
    - Flour and wheat protein, and the ash balance across products.
    - Passage splits, recycles, motor loads and aspiration air for the roll and sifter stages.
---
# Wheat flour milling: bulk white bread flour

**Unreviewed discovery brief** for [#1121](https://github.com/ChemE-as-Code/process-library/issues/1121), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved.
Calculation maturity: not assessed.

**Proposal: model a roller mill that takes 530 t of wheat per day and makes bulk white bread flour**, with a little
low-grade flour, bran-rich feed and germ as by-products.

One tonne of bread flour takes **1,308 kg of wheat, 62 kg of tempering water and about 88 kWh of electricity**
(*calculated* below). Of every 100 kg of wheat received, 78.5 kg becomes flour.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## What this brief adds

The brief [Cereals](902-cereals.md) ([#902](https://github.com/ChemE-as-Code/process-library/issues/902)) already screens
white flour, with an assumed balance. **Both briefs lead to one library entry, not two.** Use the balance below in
place of the one there.

| Point in the cereals brief | Now |
| --- | --- |
| Extraction 71.43%, from assumed masses | **Closed at industry level:** 77.4% in the USA, 78.5% in the UK |
| Tempering: assumed water, time not sourced | **Closed for screening:** 16% moisture at the rolls, 8–24 h rest |
| Flour, feed and wheat all at 12% moisture | **Closed for screening:** 14.3%, 14.5% and 12.0% |
| Germ sold separately, 30 kg per tonne of flour | **Corrected:** a conventional mill recovers about 6 kg |
| Screenings 25 kg, assumed | **Narrowed:** typically below 2% of wheat; 1% assumed here |
| Electricity from one industry average | **Narrowed:** two US mills and one Cuban mill added |
| External heat | **Partly closed:** two figures, use of the heat unknown |
| Product limits | **Ash and moisture closed**, protein still OPEN |
| Allocation | **Provisional:** one market gives prices, and they favour mass |
| Germ sales, screenings outlet, passage splits, aspiration air | Still **OPEN** |

## Product, functional unit and capacity

**Functional unit: 1,000 kg of white bread flour at 14.3% moisture, unfortified, in bulk at mill loadout.**

| Item | Value | Source |
| --- | --- | --- |
| Moisture | 14.3% | Example for a running mill [1, slide 2]. The US limit is 15% [2, para. (a)] |
| Ash | 0.55% of dry matter, a common bread flour in the USA and much of Europe | [1, slide 6] |
| Ash as sold | 0.47% | *Calculated*: 0.55 × 0.857 |
| Protein | **OPEN** | Set it with the wheat blend |
| Wheat | Hard bread wheat at 12.0% moisture | Moisture from a Cuban mill [3, Table 4]; the class is **ASSUMED** |

**Capacity: 530 t of wheat per day**, giving 405 t of bread flour (*calculated*). It is scaled to a Kansas mill that made
270 million lb in 7,050 h [4]. That is 417 t per 24 h, or 531 t of wheat at our yield. We take the reported output to be
flour (**ASSUMED**); the record only names wheat flour as the principal product.

Other real mills are of similar or larger size:

- A Cuban mill has two systems of 18 and 14.5 t/h and makes about 420 t of flour per day [3, p. 325].
- A Texas mill made 781 million lb in 8,520 h [5], or 998 t per 24 h (*calculated*).

## Boundary and process outline

| Zone | Content |
| --- | --- |
| **In** | Delivered wheat, water, electricity, some fuel |
| **Process** | Intake, cleaning, tempering, break rolls, sifting, purification, reduction rolls, blending, bulk loadout |
| **Out** | Bread flour, low-grade flour, bran-rich feed, germ, screenings, water vapour, filtered dust |
| **Outside** | Wheat farming and delivery, baking, premix for fortification, flour treatment agents, bags |

1. **Clean.** Screens, air, magnets, disc separators and stoners remove foreign matter. A scourer rubs off surface dust
   [6, p. 9.9.1-1 ff.].
2. **Temper.** Water toughens the bran and softens the endosperm. The wheat rests for 8–24 h, depending on hardness
   [7, PDF p. 27].
3. **Break.** Corrugated rolls open the kernel in several passes, with sifting after each.
4. **Purify.** Air and sieves lift bran away from the coarse endosperm.
5. **Reduce.** Smooth rolls grind the endosperm to flour. Oversize returns to the rolls. A typical UK mill has up to
   four break and twelve reduction rolls [8].
6. **Blend and load.** Flour streams are combined to meet the ash limit. The rest is sold as low-grade flour or feed.

**Tempering conditions.** We use 16.0% moisture at the first break rolls [1, slide 2]. The Canadian Grain Commission's
laboratory uses 15.5–16.4% for hard bread wheats, and finds no effect of resting time between 12 and 48 h [9].

## Yield and by-products

"Extraction" has several definitions, so each figure needs its basis.

| Evidence | Flour yield | Basis |
| --- | ---: | --- |
| USA, 2024 [1, slide 2] | 77.39% | Flour per uncleaned wheat, before water is added |
| USA, 2024 [1, slide 2] | 76.61% | Flour per total of flour, feed and screenings |
| UK, 2023/24 [10, data page, PDF p. 10] | 78.5% | *Calculated*: 3,850.8 kt flour from 4,907 kt wheat. Includes wholemeal |
| UK, undated [11] | 80% | Share of raw material entering the mill. Also 18% to feed, 1% to bran and germ, 0.3% waste |
| **This brief** | **78.5%** | *Calculated*: both flours per uncleaned wheat at 12% moisture |

The US figures are industry averages from the trade press, as quoted in [1]. We did not read the original.

- **Low-grade flour.** Meeting 0.55% ash means diverting 1.5–3% as a lower grade. The example in [1, slide 6] has a
  total yield of 76.46% and a bread flour yield of 74.45%, both per total products. We use this pair.
- **Germ.** Conventional mills recover about 0.4–0.5% of the wheat as germ [12, description]. The kernel holds about
  2.5% [12], so most germ leaves with the feed.
- **Screenings.** Below 2% of the wheat cleaned is typical for US No. 2 wheat [1, slide 7]. An Italian study uses
  0.5–1.0% [13, p. 8].

## Balance for 1,000 kg of bread flour

### Basis

| Choice | Value | Status |
| --- | --- | --- |
| Bread flour and total flour, per total products | 74.45% and 76.46% | [1, slide 6] |
| Moisture of wheat, tempered wheat, flours, feed | 12.0, 16.0, 14.3, 14.5% | [3, Table 4] for wheat, [1, slide 2] for the others |
| Screenings | 1.0% of wheat received, at wheat moisture | **ASSUMED**, within the range above |
| Germ | 0.45% of cleaned wheat, at feed moisture | Midpoint of [12]; moisture **ASSUMED** |
| Dust loss and stock change | Zero | **ASSUMED**; see [emissions](#emissions-and-hazards) for the size |

Moistures from two mills are combined here. They are examples, not one matched data set.

### Total, water and dry matter

| Stream | Total, kg | Water, kg | Dry matter, kg |
| --- | ---: | ---: | ---: |
| In: wheat received | 1,307.7 | 156.9 | 1,150.8 |
| In: tempering water | 61.7 | 61.7 | 0.0 |
| **Total in** | **1,369.4** | **218.6** | **1,150.8** |
| Out: bread flour | 1,000.0 | 143.0 | 857.0 |
| Out: low-grade flour | 27.0 | 3.9 | 23.1 |
| Out: bran-rich feed | 297.3 | 43.1 | 254.2 |
| Out: germ | 5.8 | 0.8 | 5.0 |
| Out: screenings | 13.1 | 1.6 | 11.5 |
| Out: water vapour | 26.2 | 26.2 | 0.0 |
| **Total out** | **1,369.4** | **218.6** | **1,150.8** |
| **Residual** | **0.0** | **0.0** | **0.0** |

All values are *calculated*. **The zero residuals are not evidence**: wheat closes the dry matter and vapour closes the
water. How to repeat the calculation:

- Total products are 1,000 / 0.7445 = 1,343.2 kg. Low-grade flour is 1,343.2 × (0.7646 − 0.7445) = 27.0 kg. Feed, germ
  and screenings are the remaining 316.2 kg.
- With *W* for wheat received, the dry matter must match:
  0.88 × 0.99 *W* = 1,027.0 × 0.857 + (316.2 − 0.01 *W*) × 0.855. This gives *W* = 1,307.7 kg.
- Cleaned wheat is 1,294.7 kg. At 16.0% moisture it weighs 1,294.7 × 0.88 / 0.84 = 1,356.3 kg, so 61.7 kg of water is
  added.
- Vapour is 1,356.3 − 1,000.0 − 27.0 − 303.1 = 26.2 kg.

### What the balance depends on

| Change | Wheat, kg | Water added, kg | Vapour, kg | Extraction |
| --- | ---: | ---: | ---: | ---: |
| Base case | 1,308 | 62 | 26 | 78.5% |
| Wheat at 11% moisture | 1,293 | 76 | 26 | 79.4% |
| Wheat at 13% moisture | 1,323 | 47 | 26 | 77.6% |
| Tempered to 15.5% | 1,308 | 54 | 18 | 78.5% |
| Tempered to 16.5% | 1,308 | 70 | 34 | 78.5% |
| Screenings 2% | 1,308 | 61 | 26 | 78.5% |

- **Screenings barely change the wheat demand**, because the yield data fix the sum of feed and screenings.
- **Check against US data.** The base case gives 78.5%, against 77.4% for the USA. Wheat at 13.3% moisture would close
  the gap. Real dry-matter losses or drier products would also narrow it.
- **Check against a mill.** In Cuba wheat held 15.0% and 17.6% moisture before resting, and 13.5–13.6% after
  [3, Table 4]. That is much more water loss before milling than we assume. The cause is **OPEN**.

## Energy

### Electricity

| Source | As reported | Per t flour | Per t wheat |
| --- | --- | ---: | ---: |
| UK industry, 2023 [14, p. 8]; also used in the cereals brief | 87.5 kWh per t of grain milled | 111 | 87.5 |
| Kansas mill, 1999 [4] | 10,463,951 kWh for 270 million lb | 85.4 | 66 |
| Texas mill, 2005 [5] | 28,631,474 kWh for 781 million lb | 80.8 | 63 |
| Cuban mill, two lines, one shift in 2016 [3, Table 4] | 3,984 kWh for 76.3 t and 4,384 kWh for 80.7 t | 52–54 | 40–42 |

Conversions (*calculated*):

- **UK:** 87.5 / 0.785 = 111 kWh/t flour, using the UK yield above.
- **US mills:** 270 million lb is 122,470 t and 781 million lb is 354,256 t. As above, output is taken as flour.
- **Per t wheat**, for the US and Cuban mills: multiplied by the US extraction of 0.774. For Cuba this is **ASSUMED**.

**Use 85.4 kWh per tonne of flour, with a range of 52 to 111.** The Kansas mill sets the capacity, so it also sets the
energy. For our functional unit this is 85.4 × 1.027 = **87.7 kWh**, before allocation. At 530 t/d the mean load is
1.5 MW.

- **Three independent sources now exist.** The US and Cuban mills all use less than the UK's 87.5 kWh/t of grain.
- **Scopes differ.** The Cuban meters cover the production lines in a busy shift. The US and UK figures appear to cover
  whole sites. Meter boundaries are **OPEN**.
- **Trade press** gives 60–80 kWh/t as acceptable, without saying per tonne of what. Grinding takes about 50% and
  pneumatic conveying 30% [15].
- **Set aside.** A 1984 Missouri record [16] works out at 1,163 kWh/t, so its site probably did more than mill flour.
  An Italian study assumes 147 kWh/t of grain [13, p. 9], a model input and not a meter reading.

### Heat

| Source | As reported | Per t flour |
| --- | --- | ---: |
| UK industry, 2023 [14, p. 8] | 22.8 kWh of fuel per t of grain | 29 kWh (105 MJ) |
| Kansas mill, 1999 [4] | 4,948 MMBtu of natural gas | 12 kWh (43 MJ) |
| Texas mill, 2005 [5] | No fuel listed | – |

**What the fuel does is OPEN**; space heating and warm tempering water are possible. It is not needed to evaporate water:
the 26 kg takes about 64 MJ at 2.45 MJ/kg (ASSUMED), and the electricity turns into about 316 MJ of heat (*calculated*).
Include the UK value as a sensitivity.

## Emissions and hazards

**Particulate matter.** The only factors we found are old, and the US Environmental Protection Agency gives them its
lowest rating, E.

| Step | Factor [6, Tables 9.9.1-1 and 9.9.1-2] | Per 1,000 kg of bread flour |
| --- | --- | ---: |
| Wheat receiving, hopper truck, no control | 0.035 lb per short ton | 0.023 kg |
| Cleaning house, after a cyclone | 0.012 lb per short ton | 0.008 kg |
| Roller milling, before any control | 70 lb per short ton | 45 kg |
| Roller milling, after a fabric filter | 99.9% capture (**ASSUMED**) | 0.045 kg |

The last column is *calculated*; one lb per short ton is 0.5 kg/t. **The 45 kg is not an emission.** It is product carried
by the conveying air, which the mill must recover. Fabric filters are used extensively in flour mills
[6, p. 9.9.1-18]. PM10 can be estimated as half of the milling and cleaning-house figures [6, Table 9.9.1-2, note g].
A measured stack value is **OPEN**.

**Dust explosion is the main hazard.** Flour and grain dust burn explosively when suspended in air. The US rule for grain
handling facilities, 29 CFR 1910.272, covers flour mills only in part [17, para. (b)]:

| Paragraphs | Apply to a flour mill? | Content relevant here |
| --- | --- | --- |
| (a) to (n) | **Yes**, para. (b)(1) | Hot work permits (f), bin entry (g), written housekeeping programme for dust (j), filter collectors (l), preventive maintenance (m), removal of iron ahead of grinders (n) |
| (o) to (q) | **No**, para. (b)(2): grain elevators only | Emergency escape (o), raw grain dryers (p), inside bucket elevators (q) |

- **Bucket elevators in the mill.** The specific rules in (q), such as conductive belts, motion detection and belt
  alignment, are not requirements of this section for a flour mill. The general maintenance duties in (m) are: they
  include inspecting bucket elevators, and correcting hot bearings and slipping or misaligned belts on inside ones.
- **Housekeeping.** The priority areas and the 1/8 inch dust limit in (j)(2) are also written for grain elevators only.
- **Wheat storage on the site.** The rule defines a grain elevator as a facility that receives, handles, stores and ships
  bulk raw grain [17, para. (c)]. Whether a mill's wheat silos fall under this is **OPEN**.
- **Design choice.** The controls in (q) can still be used in a mill as good practice (**ASSUMED**), but not cited as
  a duty under this section.

Design must also consider breathing exposure: the US limit for wheat, oat and barley grain dust is
10 mg/m³ over eight hours [18, Table Z-1]. Fumigation and allergens also need review.

## Allocation

The [system model](../system-model.md), section 2, sets the order of rules.

1. **Subdivision:** flour blending and loadout can go to flour alone. The other steps are shared.
2. **Physical relationship:** none is clear. These are foods and feeds, not fuels or separated gases.
3. **Price test:** use mass unless the highest price per kg is more than five times the lowest. Products below 1% of the
   output do not count, which **excludes germ** at 0.4%.

Prices are averages for 2023 from the Milan grain exchange [19, p. 1], in EUR per tonne:

| Product | Price | Mass share | Share of revenue |
| --- | ---: | ---: | ---: |
| Bread flour, type 00, at least 11.5% protein | 619.8 | 75.2% | 90.8% |
| Low-grade flour, priced as *farinaccio* (**ASSUMED**) | 225.7 | 2.0% | 0.9% |
| Bran-rich feed, priced as bran | 177.6 | 22.4% | 7.7% |
| Germ for food, 2 January 2024 [19, p. 3] | 720 | 0.4% | 0.6% |

**Provisional choice: mass.** The price ratio is 619.8 / 177.6 = **3.5**. The shares are *calculated* from the balance,
without screenings.

This stays **OPEN** for three reasons:

- **The ratio moves.** It passed 5 in September and October 2023, at 5.7. Stronger flours reached 4.1 and 5.0 on the
  year's average.
- **The grade differs.** Type 00 is finer than our flour. The list's notes also refer to paper sacks delivered to the
  bakery, so a bulk price should be lower.
- **A sector rule may apply.** The EU footprint rules for dry pasta are reported to give flour 84% by value [13, p. 9].
  They cover pasta, and we did not read them. Step 5 of the system model lets a sector rule override the price test.

The choice matters: bread flour carries 75% of the shared burden by mass and 91% by value. We found US feed prices
[20] but no matching open US flour price.

**Screenings** carry no burden in this proposal. Whether they are sold as feed or discarded is **OPEN**. UK mills report
only 2.4 kg of waste per tonne of grain [14, p. 8], which suggests that most are used.

## Overlap with the library

| Neighbour | Relation |
| --- | --- |
| [Bread production](758-bread-production.md) | Main consumer. Its flour has 13.4% moisture, so its 635.3 kg equals 642.0 kg of ours (*calculated*) |
| [Native starch extraction](725-native-starch-extraction.md) | Uses maize. Its wheat route would start from flour |
| [Compound feed](980-compound-feed.md) | Possible outlet for bran-rich feed; the recipe there does not include it |
| `flour-wheat` in `lci/open/coverage/candidates.yaml` | Uncovered. This entry would supply it |
| `wheat` in the same file | Uncovered. **Wheat supply is a background gap**, and probably the largest burden of flour |

## Open points

1. **One matched mill record:** wheat, water, all products, moistures and metered energy over the same period.
2. **Protein** of flour and wheat, and an ash balance across the products.
3. **Water loss** between tempering and the first break rolls.
4. **Electricity by section**, with the meter boundary, and the use of fuel.
5. **Dust emission** after a modern filter, and aspiration air flow.
6. **Screenings**: amount and outlet.
7. **Germ**: whether the reference mill sells it.
8. **Prices** of bulk flour and feed from one market over several years.
9. **Roll and sifter passages**: splits, recycles and motor loads.
10. **Wheat supply** as a background activity.

## Recommendation

**Keep P3, and build one entry together with #902.** The next tier can be a block model with five blocks: cleaning,
tempering, combined milling and sifting, purification with aspiration, and blending with loadout. Fix the yields from
this brief, and treat wheat moisture, first-break moisture and electricity as variables.

Do not model single roll passages yet, because we have no open data for them. Do not go beyond concept level until items
1, 4 and 10 are closed. Without wheat supply, a footprint of flour would miss what is probably its largest part.

## Source register

All sources were read on 2026-12-30. Only facts and numbers are used, in our own words and tables.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | International Association of Operative Millers, conference slides, [*Key Performance Metrics for the Operative Miller*](https://www.iaom.org/wp-content/uploads/27ardentmills25sea.pdf), 2025 | Yields, moistures, ash, screenings | No open licence found; facts only |
| 2 | [21 CFR 137.105](https://www.ecfr.gov/current/title-21/section-137.105), Flour, version of 1 December 2026 | Moisture limit | US federal regulation, public domain |
| 3 | J. R. Gómez Sarduy et al., [*A New Energy Performance Indicator for Energy Management System of a Wheat Mill Plant*](https://www.econjournals.com/index.php/ijeep/article/view/6753), Int. J. Energy Econ. Policy 8(4), 2018, 324–330 | Capacity, moistures, electricity | Listed as CC BY-NC-SA 4.0; facts only |
| 4 | US Department of Energy, Industrial Assessment Centers database, [KU0516](https://iac.university/assessment/KU0516), Kansas, 1999 | Capacity, energy | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see the attribution below |
| 5 | As 4, [TA0094](https://iac.university/assessment/TA0094), Texas, 2005 | Capacity, electricity | CC BY 4.0, as 4 |
| 6 | US EPA, [AP-42 section 9.9.1, *Grain Elevators and Processes*](https://www.epa.gov/sites/default/files/2020-10/documents/c9s0909-1.pdf), April 2003 | Process steps, dust | US federal work, public domain in the USA |
| 7 | Nebraska Wheat Board, [*Wheat: From Field to Flour*](https://nebraskawheat.gov/wp-content/uploads/2014/01/WheatFromFieldToFlour.pdf) | Tempering time | No open licence found; facts only |
| 8 | UK Flour Millers, [*The milling process*](https://www.ukflourmillers.org/flour-milling/the-milling-process) | Number of rolls | As 7 |
| 9 | Canadian Grain Commission, [*Milling for quality evaluation of new wheat lines*](https://www.canada.ca/en/grain-commission/services/science/research-papers-reports/milling-evaluation-new-wheat-lines.html), section on handling and tempering | Tempering check | Crown copyright; facts only |
| 10 | UK Flour Millers, [*Annual Review 2025*](https://www.ukflourmillers.org/uploads/ukfm/documents/UK-Flour-Millers-2025-Annual-Review.pdf) | UK wheat use and flour output | As 7 |
| 11 | UK Flour Millers, [*Statistics*](https://www.ukflourmillers.org/statistics), section on near zero waste | Product split | As 7 |
| 12 | [US 4,986,997](https://patents.google.com/patent/US4986997A/en), *Method of separating wheat germ from whole wheat* | Germ yield | Patent; facts only |
| 13 | M. Moresi, [Foods 15 (2026) 4568](https://doi.org/10.3390/foods15244568), section 2.2.2 | Screenings, allocation practice | CC BY |
| 14 | UK Flour Millers, [*Sustainability Strategy 2025*](https://www.ukflourmillers.org/uploads/ukfm/documents/UK-Flour-Millers-Sustainability-Strategy-Jun2025.pdf) | Electricity, fuel, waste | As 7 |
| 15 | Miller Magazine, [*Tips in energy saving for flour millers*](https://millermagazine.com/en/blog/tips-in-energy-saving-for-flour-millers-5376) | Energy by use | As 7 |
| 16 | As 4, [KU0147](https://iac.university/assessment/KU0147), Missouri, 1984 | Electricity check, set aside | CC BY 4.0, as 4 |
| 17 | [29 CFR 1910.272](https://www.ecfr.gov/current/title-29/section-1910.272), Grain handling facilities, version of 1 December 2026 | Dust explosion | As 2 |
| 18 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), same version | Exposure limit | As 2 |
| 19 | Associazione Granaria di Milano, [*Il mercato dei cereali*, 2 January 2024](https://www.granariamilano.it/wp-content/uploads/2024/01/Giall_-02012024-n%C2%B01-TABELLA.pdf) | Prices | No open licence found; single facts only |
| 20 | USDA Agricultural Marketing Service, [*National Mill-Feeds and Miscellaneous Feedstuff Report*](https://www.ams.usda.gov/mnreports/AMS_3512.pdf), 18 December 2026 | Checked, no value used | As 6 |

**Attribution for [4], [5] and [16].** J. Smegal and M. Muller, *Industrial Assessment Centers Database*, US Department
of Energy, Office of Energy Efficiency and Renewable Energy; records KU0516, TA0094 and KU0147. Licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- **Where the licence is stated:** in the dataset's [OpenEI record](https://data.openei.org/submissions/281) and its
  [data.gov metadata](https://catalog.data.gov/harvest_record/79016560-87ea-48ca-8812-864ab8d62b3a/raw). The metadata
  lists the live assessment database as part of the dataset.
- **Changes made:** pounds converted to tonnes, energy divided by output, natural gas converted from MMBtu to kWh and MJ,
  output scaled to 24 h, and electricity also expressed per tonne of wheat.

**Searched but not used.**

- The US *Flour Milling Products* statistics refused automated access. They should give a direct check of the US yield.
- The milling chapter of the Italian ILCIDAF inventory project is behind a paywall.
- The issue names two encyclopedia chapters, on
  [bread](https://doi.org/10.1002/14356007.a04_331.pub3) and
  [cereals](https://doi.org/10.1002/14356007.a06_093.pub2), and a listing in the Agribalyse database. None was opened.
