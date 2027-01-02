---
stage: design-brief/v1
issue: 1122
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
    document: 1122-fluorinated-specialty-gases.md
    issue: 1122
    author: claude
  sha256: 0afde8feedad55d4df2bc63cff82a42f4a346a483588ef06c45bdc0d65920677
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and gate sets 1,000 kg of NF3 in filled cylinders; Recommendation and the fluorine
          note give an ASSUMED 500 t/a.
      feeds:
        state: present
        evidence: 'Balance per tonne of NF3: 1,912.7 kg F2 and 312.8 kg ammonia to the reactor, 1,098
          kg fresh HF for the whole site with 90% HF return ASSUMED, and about 30 MWh for the F2. Potassium
          hydroxide and liquid nitrogen are named.'
      product_grade_state:
        state: present
        evidence: 'Product table: NF3, CAS 7783-54-2, at least 99.99 vol% (ASSUMED), in cylinders. The
          CF4 limit and the cylinder fill are OPEN.'
      route:
        state: present
        evidence: Route decision selects direct fluorination of ammonia in molten ammonium fluoride-HF
          salt in a packed column; electrolysis of the salt is the main variant.
      boundary:
        state: present
        evidence: The table under Product and gate lists in, inside (F2 cells to cylinder filling and
          vent destruction), out, and excluded HF and ammonia making, transport and use.
      assumptions:
        state: present
        evidence: 'Marked ASSUMED: 97% NF3 recovery in purification, 90% HF return, purity, 500 t/a, condensation
          for HF recovery, 96% rectifier and 0.4 kg CO2/kWh.'
      comparison:
        state: present
        evidence: Route decision compares both routes on grid electricity, 29.6 against 29.9 MWh/t; the
          gas table compares NF3, SF6, CF4 and C2F6 by F2 demand and GWP.
      target:
        state: present
        evidence: Thin. Recommendation names a linked NF3 process model at 500 t/a with yield, HF recovery
          and loss as variables, to follow the fluorine process. No diagram or stream table is specified.
    consistency:
      confirmed: true
      evidence: 'Recomputed: F2 demand of 1.60, 0.78, 0.86 and 0.83 t/t for the four gases; yield 86.5%
        and selectivity 88.3%; 1,912.7 kg F2, 313 kg ammonia, 1,103 kg HF and 54 kg nitrogen per tonne;
        29.6, 29.9 and 57 MWh; site fluorine balance 1,042.5 kg with fresh HF of 988, 1,098 and 2,090
        kg; 422 kg KOH and 294 kg CaF2; 16 GJ reaction heat; every loss row, the 0.07% break-even and
        1.55 t reporting equivalent. Differences are below 0.5 kg. HF need, HF loss and 15.5 MWh/t match
        the fluorine brief. The eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 1 (all four GWP100 values), 2 (over 2,000 t/a, Hometown), 3 (SF6 production
        end in 2010, 31 t of NF3 in 2022), 10 in the library, 13 (0.8-2%, 1.5% and 3%), 15 (0.07 ± 0.01
        for 2020), 16 (over 99.9%, about 820 °C, nitric oxide), 17 (88% and 96%), 18, 19 and 20 (transport
        class, 10 ppm, thresholds). Unreachable: patents 4, 5, 7, 8, 9, 11 and 12 (HTTP 429), 14 (captcha
        page), 21 (empty response), 22 and 23 (robots rule). Values from 6 were not checked at the source.
        The route choice and reactor balance rest on unread patents 7 to 9.'
    open:
    - 'Unreachable sources: US 7,045,107 [7] carries the reactor balance, yield and salt conditions; US
      5,637,285 [8] the older yields and waste salt; US 5,085,752 [9] the cell data for the variant; US
      6,361,679 [4], US 5,832,746 [5], US 4,156,598 [11] and US 5,069,887 [12] purity, hazards and purification
      (all HTTP 429); Arnold et al. [14] the assumed 2% and 1% losses (captcha page); Regulation (EU)
      2024/573 [21] the EU rules (empty response); 40 CFR 98 subparts L [22] and A [23] the US reporting
      rules (robots rule). Boiling points and enthalpies from [6] are also unchecked. Needed: a reading
      at the cited places, first [7], Example 1.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - The fluorine process is to be built first; NF3 then links to it.
    - Measured NF3 losses by vent, leak and cylinder, without which results are to be shown only as a
      range.
    - HF recovery method, purification utilities, waste salt, vent destruction at a production plant and
      the safety review.
---
# Fluorinated specialty gases: nitrogen trifluoride by direct fluorination

**Unreviewed discovery brief** for [#1122](https://github.com/ChemE-as-Code/process-library/issues/1122), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved.
Calculation maturity and review: not assessed.

**Proposal: model electronic-grade nitrogen trifluoride (NF₃), made by passing fluorine (F₂) through a molten ammonium
fluoride–hydrogen fluoride salt fed with ammonia.** The F₂ comes from hydrogen fluoride (HF) electrolysis on the same
site.

- **Feeds per tonne of NF₃:** 1.91 t of F₂ and 0.31 t of ammonia. Only 42% of the fluorine fed ends up in the product.
  Most of the rest leaves as HF, which can go back to the F₂ cells.
- **Electricity for the F₂:** about 30 MWh per tonne of NF₃.
- **Losses of NF₃ decide the footprint.** One kilogram lost warms as much as 17.4 t of CO₂. Losing 0.07% of the product
  equals all the electricity above, at an ASSUMED 0.4 kg CO₂/kWh. US regulators assumed 1.5% for plants of this type.

These figures are *calculated* below. Numbers in brackets refer to the [source register](#source-register). **ASSUMED**
marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Which gas

| Gas | Route compared | F₂ needed, t/t (*calculated*) | GWP100 [1] | Evidence of scale | Decision |
| --- | --- | ---: | ---: | --- | --- |
| **NF₃** | Ammonia and F₂ in molten salt | 1.60 at 100% yield, 1.91 here | 17,400 | Over 2,000 t/a at one US site in 2005 [2] | **Selected** |
| SF₆ | S + 3 F₂ → SF₆ | 0.78 | 24,300 | A major US producer stopped in 2010 [3, p. 4-78]. Current capacity **OPEN** | Comparator |
| CF₄ | C + 2 F₂ → CF₄ | 0.86 | 7,380 | **OPEN** | Comparator |
| C₂F₆ | 2 C + 3 F₂ → C₂F₆ | 0.83 | 12,400 | **OPEN** | Comparator |

**Why NF₃:**

- It has the best open process data: a reactor balance, yields and a purification scheme.
- It uses the most F₂ per tonne, so it tests the link to the [fluorine brief](1002-fluorine.md) hardest.
- The library already has a screening activity for SF₆ (`sulfur-hexafluoride-from-sulfur-and-fluorine` in `lci/open/`),
  but nothing for NF₃.
- New SF₆ switchgear is being phased out in the EU (see [legal notes](#safety-and-legal-notes)).

CF₄ and C₂F₆ also arise as by-products of aluminium smelting, which `aluminium-1` counts as emissions.

## Product and gate

**Functional unit: 1,000 kg of NF₃ (CAS 7783-54-2) in filled cylinders at the plant gate.**

| Item | Value | Basis |
| --- | --- | --- |
| Purity | At least 99.99 vol% | **ASSUMED**. One patent reaches 99.991–99.9997% [4, Table 1], another 99.999% [5] |
| Key impurity | CF₄. It boils within about 1 K of NF₃ [6] | Limit **OPEN** |
| Cylinder size and fill | **OPEN** | |

| | Content |
| --- | --- |
| **In** | Anhydrous HF, ammonia, potassium hydroxide, water, nitrogen, liquid nitrogen, electricity |
| **Inside** | F₂ cells, NF₃ reactor and salt loop, HF recovery, scrubbing, adsorption, distillation, cylinder filling, vent destruction |
| **Out** | NF₃ in cylinders, spent scrubber liquor, waste salt, spent adsorbents, vent gas, hydrogen from the F₂ cells |
| **Excluded** | HF and ammonia manufacture (linked), cylinder manufacture, transport, use in chip factories and the destruction devices there |

**Where the F₂ comes from.** The library has no fluorine process, only the brief [1002-fluorine](1002-fluorine.md).
`hydrogen-fluoride-1` supplies the HF and `ammonia-1` the ammonia. That brief's 100 t/a module is too small: an NF₃ plant
of 500 t/a (**ASSUMED**) needs about 960 t/a of F₂.

## Route decision

| Route | Evidence | Decision |
| --- | --- | --- |
| **A. Direct fluorination: NH₃ + 3 F₂ → NF₃ + 3 HF** | A balance for a packed column [7, Example 1]. Older commercial-scale tests gave 40–50% yield on F₂ [8, Example 4] | **Selected** |
| B. Electrolysis of molten ammonium fluoride–HF: NH₃ + 3 HF → NF₃ + 3 H₂ | Cells ran for three months at 250 A, below 8 V, with 65% current efficiency [9, Example 5] | Main variant |

**Electricity does not separate the two routes:**

| *Calculated*, per tonne of NF₃ delivered | Route A | Route B |
| --- | ---: | ---: |
| Basis | 1.913 t of F₂ at 15.5 MWh/t [10] | 2.265 MWh/t per volt, × 8 V / 65% |
| Rectifier 96%, recovery in purification 97% (both **ASSUMED**) | Included | Included |
| Grid electricity | **29.6 MWh** | **29.9 MWh** |

Route B counts 8 V as an upper limit, so it may need less. It also skips the separate F₂ plant. Its drawbacks are:

- **Explosion hazard.** The cell makes hydrogen beside NF₃, and the two can explode if they mix [4]. In route A the
  hydrogen stays in the F₂ plant.
- **Anode wear.** The nickel anode dissolves and forms sludge, so the salt must be replaced often [4].

We select A because its reactor balance is published and closes. **Which route has the larger share of world output is
OPEN.**

## Process outline

1. **Make F₂** by HF electrolysis, as in the [fluorine brief](1002-fluorine.md).
2. **React.** F₂ and recycled molten salt flow down a packed column. The salt enters at 130 °C and leaves at 144 °C, with
   an HF-to-ammonia molar ratio of 3.6 [7, Example 1].
3. **Separate** gas from salt. Cool the salt, add ammonia and return it. A small purge removes dissolved metal [7].
4. **Recover HF** from the crude gas and return it to the F₂ cells. Patents say the HF can be recycled [7; 8]. The method
   (condensation, **ASSUMED**) and its efficiency are **OPEN**.
5. **Destroy N₂F₂** over nickel at about 200–370 °C. This by-product shortens adsorber life and can start NF₃
   decomposition in the adsorber. The step destroys less than 2% of the NF₃ [11].
6. **Scrub** remaining HF and F₂ with potassium hydroxide solution [11].
7. **Adsorb** water and N₂O on zeolite, in pairs of beds [11].
8. **Distil** at low temperature in two linked columns, at about 6 and 2 kg/cm². Liquid nitrogen cools the top
   condenser to about −150 °C [5].
9. **Fill cylinders** and send vents to a destruction unit.

**Distillation cannot easily remove CF₄**, because the boiling points almost coincide. A zeolite step brought it from
200 ppm to below 10 ppm in a laboratory, but recovered only 90.3% of the NF₃ [12, Example 1]. The better choice is to
keep CF₄ out of the F₂, which makes anode condition in the F₂ cells a quality matter.

### Yield

Yield here means the share of the F₂ fed that forms NF₃: 3 × mol NF₃ / mol F₂. The competing reaction is
2 NH₃ + 3 F₂ → N₂ + 6 HF.

**Selectivity** uses the same formula, but counts only the F₂ that reacted: yield / conversion. For the packed column,
100 lb of F₂ gives 53.9 lb of NF₃ and 2.0 lb stays unreacted [7, Example 1]. That is a yield of 86.5% and, with 98%
conversion, a **fluorine-based selectivity of 88.3%** (*calculated*; the patent states no value). The other 11.7% of the
reacted F₂ goes to the competing reaction. Even at 100% selectivity, half the fluorine atoms leave as HF.

| Source | HF/NH₃ ratio | F₂ conversion | Yield | F₂, t per t NF₃* |
| --- | ---: | ---: | ---: | ---: |
| Older commercial-scale tests [8, Example 4] | About 2.2–2.5 | – | 40–50% | 4.1–3.3 |
| Stirred 2 L reactor [8, Example 1] | 2.46 | 99% | 42% | 3.9 |
| Same reactor [8, Example 1] | 2.80 | 95% | 90% | 1.8 |
| **Packed column [7, Example 1], reference** | **3.6** | **98%** | **86.5%** (*calculated*) | **1.91** |

*\*Calculated with 97% recovery in purification (ASSUMED).*

**A high yield has a price.** In the stirred reactor it took strong mixing, 35 kW per m³ [8, Example 1]. That figure is
for a 2 L vessel and must not be scaled up directly.

## Balance

### Check of the patent data

Example 1 of [7] gives flows per 100 lb of F₂. We tested whether its elements balance.

| *Calculated*, lb | In | Out | Residual |
| --- | ---: | ---: | ---: |
| **Fluorine** | 100.00 | 99.97 | **−0.03 (0.03%)** |
| Nitrogen | 13.49 | 13.43 | −0.06 (0.4%) |
| Hydrogen | 2.91 | 2.90 | −0.01 (0.3%) |
| Total mass | 116.4 | 116.3 | −0.1 (0.1%) |

**It closes within rounding.** That makes it consistent, not proven: the example gives no run time or scale, and may be
a design calculation. It lists no N₂F₂ or N₂O, although real crude gas contains both [11].

### Per tonne of NF₃ in cylinders

Choices: the yield and conversion of [7]; 97% of the NF₃ recovered in purification (**ASSUMED**); 90% of the HF returned
to the F₂ cells (**ASSUMED**); no waste salt, as [7] claims.

| Reactor, kg | In | Out |
| --- | ---: | ---: |
| F₂ | 1,912.7 | 38.3 |
| Ammonia | 312.8 | |
| NF₃ | | 1,030.9 |
| HF | | 1,102.4 |
| Nitrogen | | 53.9 |
| **Total** | **2,225.5** | **2,225.4** |

**Residual 0.03 kg**, from rounded molar masses. The nitrogen is set from the fluorine balance.

### Fluorine balance of the whole site

This is the closing check. It includes the F₂ plant of the fluorine brief, which takes 1,092.7 kg of HF per tonne of F₂
and loses 39.6 kg of it to its hydrogen scrubber [10].

| kg of fluorine per tonne of NF₃, *calculated* | In | Out |
| --- | ---: | ---: |
| Fresh HF, 1,098 kg | 1,042.5 | |
| NF₃ in cylinders | | 802.7 |
| NF₃ lost in purification, before destruction | | 24.8 |
| HF not recovered, to scrubber | | 104.7 |
| Unreacted F₂, to scrubber | | 38.3 |
| HF lost in the F₂ plant | | 71.9 |
| **Total** | **1,042.5** | **1,042.4** |

**Residual: 0.1 kg, or 0.01%.** Flows are derived from each other, so this checks our arithmetic, not a plant.

- **Fresh HF depends on the recycle.** It is 988 kg if all HF returns and 2,090 kg if none does. The stoichiometric
  minimum is 845 kg.
- **Scrubber chemicals.** Neutralising the NF₃ plant's 143 kg of fluorine takes about 422 kg of potassium
  hydroxide. If lime then fixes it, 294 kg of calcium fluoride results.
- **Waste salt may not be zero.** The stirred-reactor patent gives 1.35 kg per kg of NF₃ for its own process
  and 3.5 kg for the older one [8, Table 6]. Metal build-up will force some purge.

## Energy

| Item, per tonne of NF₃ | Value | Status |
| --- | ---: | --- |
| Electricity for F₂ | 29.6 MWh | *Calculated*, 1.913 t × 15.5 MWh/t [10] |
| The same at 45% yield | 57 MWh | *Calculated* |
| Heat released in the reactor | 16 GJ | *Calculated* from formation enthalpies [6], all species as gases at 25 °C |
| Salt pumping, HF recovery, drying, compression | **OPEN** | |
| Liquid nitrogen and power for distillation | **OPEN** | |

The reactor heat leaves at 80–140 °C with the cooled salt [7], so it could raise some low-pressure steam. It leaves out
the heat of dissolving ammonia and HF in the salt.

## Losses of NF₃: the burden case

**No source gives a measured loss for a named NF₃ plant with its output.** These are the figures we found:

| Evidence | Value | What it covers |
| --- | --- | --- |
| US Environmental Protection Agency (EPA), 2010 [13, PDF p. 7] | 0.8–2% of production, 1.5% assumed | After controls. Estimate for all fluorinated greenhouse gas plants, not NF₃ alone |
| Same [13, PDF p. 8] | 3% assumed | Before controls |
| Arnold et al., 2013 [14] | 2% in 2009, 1% in 2012 | Assumed for NF₃ production, based on reports by two large producers |
| Liu et al., 2024 [15] | 7 ± 1% in 2020 | From air measurements, as a share of production. Includes losses in use |
| US national inventory [3, Table 4-64] | 31 t of NF₃ in 2022 | US fluorochemical plants, mostly from making NF₃. Output is confidential, so no rate follows |

| Loss to air, *calculated* | kg NF₃ per t | t CO₂e per t NF₃ |
| --- | ---: | ---: |
| 0.1% | 1 | 17 |
| 0.5% | 5 | 87 |
| 1% | 10 | 174 |
| **1.5% (EPA assumption)** | **15** | **261** |
| 3%, the EPA assumption without controls | 30 | 522 |
| *For comparison: electricity for F₂, at 0.4 kg CO₂/kWh (ASSUMED)* | – | *12* |

**At any loss above about 0.07%, NF₃ outweighs the electricity.** At 1.5% it outweighs it about 22 times. An
inventory without a loss figure would therefore miss most of the footprint.

### Vent destruction

| Evidence | NF₃ destroyed |
| --- | --- |
| Gas-fired unit at a chip factory, about 820 °C, EPA study [16, pp. 21–22] | Over 99.9%; none was detected in the outlet. It formed nitric oxide |
| US default for chip factories: chamber cleaning / etching [17, Table I-16] | 88% / 96% |

Both concern chip factories. Data for a production plant vent are **OPEN**. If the 30.9 kg lost in purification all
reached a destruction unit (*calculated*):

| Destruction | NF₃ emitted, kg/t | t CO₂e per t NF₃ |
| --- | ---: | ---: |
| None | 30.9 | 538 |
| 90% | 3.1 | 54 |
| 99% | 0.31 | 5.4 |
| 99.9% | 0.03 | 0.5 |

**A good destruction unit leaves leaks, cylinder residues and downtime as the main sources.** They bypass it, so a model
needs them as separate flows.

## Safety and legal notes

**Not a safety review.** These are facts from the texts named, and the list is not complete.

| Topic | What the source says |
| --- | --- |
| NF₃ in transport | UN2451, division 2.2 with subsidiary hazard 5.1 (oxidiser) [18] |
| NF₃ exposure | US 8-hour limit of 10 ppm [19] |
| NF₃ process safety | Listed as a highly hazardous chemical, threshold 5,000 lb (2,268 kg) [20] |
| F₂ and HF | See the [fluorine brief](1002-fluorine.md). Both have a threshold of 1,000 lb [20] |
| NF₃ decomposition | N₂F₂ can heat an adsorber until NF₃ decomposes, which releases more heat [11] |

**EU: Regulation (EU) 2024/573 on fluorinated greenhouse gases [21].** We read the text as published in February 2024;
later corrections were not checked.

- **Listed gases.** NF₃ is in Annex II, section 3. SF₆ is in Annex I, section 3. CF₄ and C₂F₆ are in Annex I, section 2.
- **Production.** Article 4(4) requires all necessary precautions to limit releases during production, storage,
  transport and transfer. It sets no numerical limit, and also covers by-products.
- **SF₆ uses.** Article 13(1) and (2) prohibit it in magnesium die-casting and for filling vehicle tyres.
- **Switchgear.** Article 13(9) prohibits putting switchgear with fluorinated greenhouse gases into operation, in steps:
  up to 24 kV from 2026, 24–52 kV from 2030, 52–145 kV (up to 50 kA) from 2028, and above that from 2032. The two
  high-voltage steps apply to gases with a GWP of 1 or more. Article 13 also contains exceptions.
- **Servicing.** From 2035, Article 13(7) allows only reclaimed or recycled SF₆ for switchgear, with exceptions.

**USA: 40 CFR part 98, subpart L [22].** This is a reporting rule, not an emission limit.

- **Who reports.** The test applies to the whole facility, not to NF₃ alone. A facility reports if it makes fluorinated
  gases and emits 25,000 t CO₂e or more per year (§§ 98.2(a)(2), 98.121). The sum covers stationary fuel combustion,
  carbonate use and all source categories in Tables A-3 and A-4 that apply to the site [23].
  A facility with any Table A-3 source, such as ammonia manufacture, reports whatever its emissions (§ 98.2(a)(1)).
- **How production emissions count.** For this test only, process emissions of fluorinated gases are taken before any
  destruction (§ 98.121).
- **In terms of NF₃.** The rule uses its own GWP for NF₃, 16,100 (Table A-1, since 1 January 2025) [23], not the 17,400
  of our footprint. So 25,000 / 16,100 = **1.55 t of NF₃ per year** reaches the threshold by itself (*calculated*). With
  other emissions on the site, less NF₃ is enough.
- **Method.** § 98.123 adds up process vents, equipment leaks and gas vented from returned cylinders. A destruction
  efficiency counts only if demonstrated. These three sources are a good structure for the model.

## Open points

A Tier 1 or 2 entry still needs:

1. **Measured NF₃ losses** of a plant, split into vents, leaks and returned cylinders.
2. **Plant capacity and yield** of a present producer, with its route.
3. **HF recovery**: method, efficiency, and purity needed by the F₂ cells.
4. **Reactor data at plant scale**: column size, salt flow, pumping power, and amounts of N₂F₂ and N₂O.
5. **Purification**: NF₃ recovery, liquid nitrogen, electricity, and the CF₄ limit of buyers.
6. **F₂ cells** at about 1,000 t/a, with metered electricity.
7. **Waste salt**: amount and treatment.
8. **Vent destruction** at a production plant, with nitrogen oxides formed.
9. **Cell data for route B**: average voltage, anode wear and hydrogen handling.
10. **IPCC default loss factors** for NF₃ and SF₆ production, and the electronics defaults (2006
    Guidelines, Volume 3, chapter 6). The IPCC site refused our download, so we quote no value from either.

## Recommendation

**Keep P3, and build the fluorine process first.** NF₃ then becomes a linked process with 500 t/a (ASSUMED). Treat yield,
HF recovery and NF₃ loss as variables, and publish results only as a range over the loss rate. Reconsider the priority
if a producer's loss data become available.

## Source register

All sources were read on 2026-12-30. Only facts and numbers are used, in our own words and tables. Patents are cited by
example or table. An expired patent is not a copyright licence. Patent status and freedom to operate were not checked.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | IPCC, [AR6 Working Group I, chapter 7 supplementary material](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter07_SM.pdf), 2021, Table 7.SM.7. Same values as `lci/methods/ipcc-ar6-gwp.yaml` | GWP100 | IPCC copyright. Single values |
| 2 | chemeurope.com, [Air Products increases NF₃ capacity](https://www.chemeurope.com/en/news/49797/air-products-increaes-nf3-capacity-almost-50-percent-to-over-2-000-mt-year.html), 27 October 2005 | Capacity at Hometown, Pennsylvania. Route not stated | No open licence. Single fact, producer's statement |
| 3 | US EPA, [Inventory of US Greenhouse Gas Emissions and Sinks 1990–2022, chapter 4](https://www.epa.gov/system/files/documents/2024-04/us-ghg-inventory-2024-chapter-4-industrial-processes-and-product-use_04-18-2024.pdf), 2024, pp. 4-78 to 4-80 | US emissions | US government work |
| 4 | [US 6,361,679 B1](https://patents.google.com/patent/US6361679B1/en), Process for producing high-purity nitrogen trifluoride gas, Mitsui Chemicals, 2002 | Purity, cell hazards, anode wear | Patent text. Facts only |
| 5 | [US 5,832,746](https://patents.google.com/patent/US5832746A/en), Ultra-high purity nitrogen trifluoride production method, Teisan, 1998, description of FIG. 1 | Distillation | As 4 |
| 6 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) | Boiling points, formation enthalpies | MIT |
| 7 | [US 7,045,107 B2](https://patents.google.com/patent/US7045107B2/en), Process for the production of nitrogen trifluoride, Air Products, 2006 | Reactor balance and conditions | As 4 |
| 8 | [US 5,637,285](https://patents.google.com/patent/US5637285A/en), Process for nitrogen trifluoride synthesis, Air Products, 1997 | Yields, mixing, waste salt | As 4 |
| 9 | [US 5,085,752](https://patents.google.com/patent/US5085752A/en), Electrolytic cell, Mitsui Toatsu, 1992 | Route B voltage and efficiency | As 4 |
| 10 | This library, [fluorine brief](1002-fluorine.md) | F₂ electricity, HF need and loss. Rests on an ASSUMED 10 V and 95% | CC BY 4.0 |
| 11 | [US 4,156,598](https://patents.google.com/patent/US4156598A/en), Purification of nitrogen trifluoride atmospheres, Air Products, 1979 | N₂F₂ removal, scrubbing, adsorption | As 4 |
| 12 | [US 5,069,887](https://patents.google.com/patent/US5069887A/en), Method of refining nitrogen trifluoride gas, Central Glass, 1991 | CF₄ removal | As 4 |
| 13 | US EPA, [Technical support document, production of fluorinated gases](https://19january2021snapshot.epa.gov/sites/static/files/2015-02/documents/subpart-l_techsuppdoc.pdf), PDF pages | Assumed loss rates | US government work |
| 14 | T. Arnold et al., [Nitrogen trifluoride global emissions estimated from updated atmospheric measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC3568375/), PNAS 110 (2013) | Assumed production losses | No open licence found. Single facts |
| 15 | Y. Liu et al., [Increases in Global and East Asian Nitrogen Trifluoride (NF₃) Emissions Inferred from Atmospheric Observations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11295121/), Environ. Sci. Technol., 2024 | Global emission ratio | CC BY-NC-ND 4.0. Single fact |
| 16 | US EPA, [destruction efficiency measurements at a chip factory](https://19january2021snapshot.epa.gov/sites/static/files/2016-02/documents/nec_report.pdf), EPA 430-R-10-005, December 2008, PDF pages | Measured destruction | Prepared by a contractor for EPA. Single facts |
| 17 | [40 CFR part 98, subpart I](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol23/xml/CFR-2023-title40-vol23-part98-subpartI.xml), 2023 edition | Default destruction | US government work |
| 18 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), 2023 edition | Transport class | US government work |
| 19 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Exposure limit | US government work |
| 20 | [29 CFR 1910.119](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-119.xml), Appendix A, 2023 edition | Threshold quantities | US government work |
| 21 | [Regulation (EU) 2024/573](https://eur-lex.europa.eu/eli/reg/2024/573/oj), Articles 4 and 13, Annexes I and II | EU rules | © European Union. Reuse with acknowledgement under Decision 2011/833/EU |
| 22 | [40 CFR part 98, subpart L](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-L), version of 1 December 2026 | US reporting method | US government work |
| 23 | [40 CFR part 98, subpart A](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-A), § 98.2 and Tables A-1, A-3 and A-4, version of 1 December 2026 | Who must report, GWP used by the rule | US government work |

**Discovery pointers, no value used.** The issue names two encyclopedia chapters,
[Fluorine Compounds, Inorganic](https://doi.org/10.1002/14356007.a11_307) and
[Fluorine Compounds, Organic](https://doi.org/10.1002/14356007.a11_349.pub3), and a listing in the ProBas database. None
was opened.
