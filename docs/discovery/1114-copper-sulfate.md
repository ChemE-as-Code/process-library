---
stage: design-brief/v1
issue: 1114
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
    document: 1114-copper-sulfate.md
    issue: 1114
    author: claude
  sha256: f9f04ffd6d9e4d0e51c25d6ec43137679d773d888d3110165f68ec7b36aa66d4
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and gate sets 1,000 kg of contained CuSO4·5H2O at the dryer outlet; Recommendation
          takes an ASSUMED 4,400 t/a, the output of one patent tower at 8,000 h/a.
      feeds:
        state: present
        evidence: 'Overall balance per tonne: 264.7 kg of 99% copper scrap, 407.3 kg of 98.5% acid, 71.9
          kg of oxygen in air, 100 kg wash water and 428.6 kg other water. The feed table gives specifications.'
      product_grade_state:
        state: present
        evidence: Dried pentahydrate crystals, CAS 7758-99-8, with a commercial assay of 99.0% (25.2%
          Cu). Trace metal limits are OPEN.
      route:
        state: present
        evidence: Route decision selects air oxidation of copper in hot dilute sulfuric acid in a packed
          tower, then cooling crystallisation; the refinery liquor is a variant, and copper oxide and
          ammonia leaching are rejected.
      boundary:
        state: present
        evidence: Boundary table lists what goes in, the process from dissolution to exhaust scrubbing,
          what goes out and the linked acid plant; bagging, solution sales, the monohydrate and the anhydrous
          salt are out of scope.
      assumptions:
        state: present
        evidence: Basis table marks as ASSUMED the 1% liquor purge, saturated exhaust at 85 °C, 20 kg
          free water, 100 kg wash water and 1.38 kg/L liquor density; the 8 h batch time is also ASSUMED.
      comparison:
        state: present
        evidence: Energy compares EPA plant 299 (1,350 L of condensate, about 2.8 GJ/t) with the library's
          screening activity at 1.15 GJ/t; the crystalliser method is tested against a patent liquor,
          77 against 80 g/L Cu.
      target:
        state: present
        evidence: Thin. Recommendation asks for route A to be built as its own process model at 4,400
          t/a with oxygen use, exhaust water and crystalliser temperature as variables, then a spent electrolyte
          case.
    consistency:
      confirmed: true
      evidence: 'Recomputed: 4.0050 kmol product, 264.7 kg scrap, 97.1% copper yield, 401.2 kg acid (407.3
        at 98.5%), 64.7 and 71.9 kg oxygen, 186 kg tower vapour and 1.4 t at seven times theoretical air.
        The hot liquor table, 71% cut, 13.3 t/d tower output, 7.9 m³ bed, 21 and 10 m³ liquor, 1.29 GJ/t
        reaction heat, 322 kg CuO and the spent electrolyte case also reproduce. The library activity
        (0.5 kWh heat, 0.1 kWh power per kg CuSO4) and the copper-sx-ew-1 electrolyte match. The brief
        itself says its crystalliser cut needs a tower feed the patent did not test; this does not alter
        the overall balance. The eight items agree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: 2 (99.0%, 25.2% copper), 7 (17,500 t estimated for 2022), 8 (6,000 t/a in
        Gujarat), 10 (Table 2 interpolated at 8.6 wt% acid and 20 °C gives the 12.5 wt% CuSO4 used; solubility
        lower than in fresh water), 11 (-2,279.7 kJ/mol). Unreachable: 1 and 4 (only a viewer title page
        was returned), patents 3, 5, 6 and 9 (HTTP 429), 13 (robots rule). The formation enthalpies taken
        from 12 were not checked at the source. Plant evidence for the route, the tower conditions and
        output, the slimes loss and the steam comparison all sit in the unread documents.'
    open:
    - 'Unreachable sources: the 1975 EPA development document [1] carries the two plants, slimes loss,
      waste and steam figures, and the 1984 EPA document [4] the plant count and sizes (only a viewer
      title page was returned); US 2,533,245 [3] carries the tower conditions and the output behind the
      4,400 t/a basis; US 5,310,533 [5], US 4,251,489 [6] and US 2,153,908 [9] the older practice, batch
      time and oxide route (HTTP 429); 40 CFR 415 subpart AJ [13] the effluent limits (robots rule). The
      enthalpies from the chemicals package [12] are also unchecked. Needed: a reading at the cited pages
      and columns, first [1] and [3].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured steam and electricity for a clean-scrap plant, and a sourced purge; the brief holds the
      entry at concept stage until both exist.
    - Solubility in plain acidified water up to 85 °C, hot liquor density and a measured residence time.
    - Hazard review, scrap analysis, trace metal limits and the amount of sulfide sludge.
---
# Copper sulfate pentahydrate from copper scrap, sulfuric acid and air

**Unreviewed discovery brief** for [#1114](https://github.com/ChemE-as-Code/process-library/issues/1114), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is reserved.
Calculation maturity and review: not assessed.

**Proposal: model copper(II) sulfate pentahydrate (CuSO₄·5H₂O), made by air oxidation of copper in hot dilute sulfuric
acid in a packed tower, then cooling crystallisation.** The route is proven: the US Environmental Protection Agency
(EPA) described two plants with oxidisers of this kind in 1975, together about 70% of US output [1, p. 105].

One tonne of crystals takes **265 kg of scrap, 407 kg of 98.5% acid and 72 kg of oxygen** from the air
(*calculated* below).

**The main finding is about air.** The reaction releases heat, yet plants use steam. Exhaust air carries water out of
the hot tower. That loss is about 0.19 t per tonne of product when the air is used well, and 1.4 t when it is used
badly.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product and gate

**Functional unit: 1,000 kg of CuSO₄·5H₂O contained in dried crystals (CAS 7758-99-8), at the dryer outlet.**

| Item | Value | Source |
| --- | --- | --- |
| Assay of a commercial product | 99.0% CuSO₄·5H₂O, stated as 25.2% copper | US registered label [2, PDF p. 3] |
| Copper in the pure salt | 25.45% | *Calculated*; 99.0% of it gives the label's 25.2% |
| Crystal water in the pure salt | 36.1% | *Calculated* |

**For one tonne of commercial product at 99.0%, multiply the figures below by 0.99.** It contains 990 kg of the
pentahydrate. Equally, the functional unit is 1,010 kg of commercial product (1,000 / 0.99). Limits for nickel,
iron, lead and arsenic are **OPEN**.

| Feed | Specification |
| --- | --- |
| Copper scrap or shot | 99.0% Cu, the rest insoluble in acid (**ASSUMED**). Pieces up to 2 in (5 cm) [3, claim 1] |
| Sulfuric acid | 98.5%, as made by `sulfuric-acid-1`. One EPA plant used 93% [1, p. 105] |
| Oxidant | Air |

**Out of scope:** bagging, feed-grade blending, copper sulfate sold as solution, the monohydrate and anhydrous salts, and
other copper compounds.

## Route decision

| Route | Evidence of scale | Decision |
| --- | --- | --- |
| **A. Copper metal, dilute acid and air in a packed tower** | **Commercial.** EPA plant 302 feeds copper shot, 93% acid, water and compressed air to a steam-heated tower [1, pp. 105–106]. One patent tower is rated at 13.3 t/d (*calculated* from [3, col. 5]) | **Selected** |
| B. Copper metal topped up into a refinery waste liquor | **Commercial.** EPA plant 299, beside a copper refinery [1, pp. 105–108] | Variant, see [spent electrolyte](#spent-electrolyte-as-a-feed) |
| C. Copper oxide dissolved in acid | Named by EPA as an industrial feed [4, p. 250]. Output by this route is **OPEN** | **Rejected** as reference |
| D. Leaching with ammonia and ammonium salt | Patent [5]; plant evidence **OPEN** | Rejected |

**Why not copper oxide.** It needs no air, so the dissolver is simpler. But a patent from Norddeutsche Affinerie objects
that the oxide must first be made from the metal in a separate step [6, background]. That moves the oxidation upstream
instead of avoiding it. The route suits a site that already has oxide or oxide ore. It would need 322 kg of CuO per
tonne of crystals (*calculated*, with the losses in solution assumed below).

### Scale, then and now

| Evidence | Value |
| --- | --- |
| US output, early 1980s | 27,300 t/a from 16 plants. Ten plants with data ranged from 45 to 9,100 t/a, median 790 [4, p. 252] |
| US output, 2022 | 17,500 t, estimated gross weight [7, Table 1] |
| A present producer | Ascent, Gujarat, India: 6,000 t/a by its own statement, route not given [8] |

A named plant that runs the selected route today is **OPEN**.

## Process outline and conditions

1. **Dissolve.** Acid liquor and air pass through a bed of copper. Liquor circulates through a heated tank.
2. **Settle or filter.** Slimes leave here. They may hold precious metals [1, p. 105].
3. **Cool and crystallise.** Both EPA plants use crystallisers; plant 302 adds a vacuum unit for the weak liquor
   [1, pp. 105–106].
4. **Centrifuge and wash.** Mother liquor and wash water return to the dissolver [1, pp. 105–108; 3, col. 7].
5. **Dry and screen.**

| Condition | Value | Source |
| --- | --- | --- |
| Tower temperature | 150–210 °F (66–99 °C), preferably 185 °F (**85 °C**) | [3, col. 7] |
| Liquor at the start of a batch | 100 g/L Cu, 160 g/L H₂SO₄ | [3, col. 5, case A] |
| Liquor sent to crystallise | 160 g/L Cu, 80 g/L H₂SO₄ | [3, col. 5, case A] |
| Oxygen used | 90% of the oxygen in the air | [3, col. 5, case A] |
| Bed | About 9 ft (2.7 m) of copper, 31.17 ft² (2.9 m²) | [3, cols. 4–5] |
| **Residence time of the liquor in the tower loop** | **8 h per batch** | **ASSUMED**, see [below](#residence-time) |
| Residence time in the bed, per pass | About 2–3 min | *Calculated* with an ASSUMED liquid share, see [below](#residence-time) |
| Dissolution time, other equipment | 8 h from 65 to 180 g/L Cu at 90 °C, pilot column with a separate aerated tank | [6, example] |
| | 16–26 h for older aerated tanks | [9, p. 1] |
| Crystalliser end temperature | 20 °C | [6, example] |

### Checks on the tower data

| Check | Result |
| --- | --- |
| Oxygen against output | 0.0419 lb/ft²·min of oxygen makes 942 lb/ft²·d of pentahydrate. The patent prints 941 |
| Copper against acid | Both changes in the liquor agree if its volume shrinks by 3.9%. Some water is lost to the air, so this is plausible |
| Output of one tower | 29,350 lb/d = 13.3 t/d, or 4,400 t/a at 8,000 h/a (ASSUMED) |

All three are *calculated*. The table gives design conditions, not a plant record.

### Residence time

The tower patent gives no tank volume, so no source states the time. **We assume 8 h for a batch to circulate until it
is ready to crystallise.** The figure is borrowed from the pilot run in [6], which has similar temperature and liquor
but a separate aerated tank. It is shorter than the 16–26 h of older tanks [9].

The bed is 7.9 m³ and the tower dissolves 141 kg of copper per hour (*calculated* from [3, cols. 4–5]). From this:

| *Calculated* | Value |
| --- | --- |
| Liquor held in the loop, for the liquor strengths in [3] | 21 m³: 141 kg/h at 53.8 g of copper per litre of starting liquor, times 8 h |
| Liquor held in the loop, for the deeper crystalliser cut used below | 10 m³ of hot liquor: 2.24 m³/t × 0.555 t/h × 8 h |
| Time in the bed per pass | 2.1–2.8 min at 150–200 US gal/min (34–45 m³/h), if liquid fills 20% of the bed (**ASSUMED**) |

**Oxygen supply sets the output, not this time.** A different batch time changes the tank volume and leaves the balance
unchanged. As a check on the bed size, the tower makes 0.07 t of crystals per hour and m³ of bed. Another patent
gives 0.05–0.1 t/h·m³ of reactor for the traditional process [5, background].

## Reaction

**Cu + ½ O₂ + H₂SO₄ + 4 H₂O → CuSO₄·5H₂O**

EPA gives the same equation for plant 302 [1, p. 105]. In the tower the reaction runs in two steps: copper reduces
Cu²⁺ to Cu⁺, and oxygen turns it back to Cu²⁺ [3, col. 2]. Without enough air, copper sulfide sludge forms
[3, cols. 2–3].

A later EPA report writes the reaction with hydrogen as product [4, p. 250]. That is not this route. Copper does not
displace hydrogen from dilute acid, which is why the tower needs oxygen.

## Screening balance for 1,000 kg of CuSO₄·5H₂O

### Basis

| Choice | Value | Status |
| --- | --- | --- |
| Product | 4.0052 kmol: 254.5 kg Cu, 639.2 kg CuSO₄, 360.8 kg crystal water | *Calculated* |
| Copper lost in slimes | 5.0 kg per tonne | EPA plant 299 [1, p. 107] |
| Mother liquor purge | 1.0% of the dissolved copper | **ASSUMED** |
| Tower exhaust | Saturated at 85 °C and 101.3 kPa; water at 54.9 kPa, 95% of pure water | **ASSUMED** |
| Free water on the centrifuged crystals | 20 kg, all removed in the dryer | **ASSUMED** |
| Wash water | 100 kg | **ASSUMED** |
| Density of the hot liquor | 1.38 kg/L | **ASSUMED** |

Dryer air is not counted. Acid mist and dust are taken as zero.

### Overall

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Copper scrap, 99.0% Cu | 264.7 | Crystals, dry | 1,000.0 |
| Sulfuric acid, 98.5% | 407.3 | Copper in slimes | 5.0 |
| Oxygen in the air | 71.9 | Insoluble matter from the scrap | 2.6 |
| Nitrogen and argon in the air | 238.3 | Mother liquor purge, 42 L | 51.7 |
| Wash water | 100.0 | Nitrogen and argon in the exhaust | 238.3 |
| Other make-up water | 428.6 | Unused oxygen | 7.2 |
| | | Water vapour from the tower | 186.1 |
| | | Dryer vapour | 20.0 |
| **Total** | **1,510.9** | **Total** | **1,510.9** |

Rows are rounded, so sums can differ by 0.1 kg here and below. All values are *calculated*.

### Elements and water

| kg | In | Product | Slimes | Purge |
| --- | ---: | ---: | ---: | ---: |
| Copper | 262.1 | 254.5 | 5.0 | 2.6 |
| Sulfur | 131.1 | 128.4 | – | 2.7 |

- **Copper:** 4.0052 / 0.99 = 4.0456 kmol dissolves, or 257.1 kg. Adding 5.0 kg gives 262.1 kg, and / 0.99 gives
  264.7 kg of scrap. **The yield to crystals is 97.1%**, which follows from the two loss figures.
- **Acid:** 4.0456 × 98.072 = 396.8 kg reacts and 4.4 kg leaves free in the purge. The sum, 401.2 kg, is 407.3 kg at
  98.5%.
- **Oxygen:** 4.0456 / 2 = 2.0228 kmol, or 64.7 kg. At 90% use the air brings 71.9 kg.

| Water, kg | In | Out |
| --- | ---: | ---: |
| Fresh water, wash and other | 528.6 | |
| Water in the acid | 6.1 | |
| Formed by the reaction, 4.0456 × 18.015 | 72.9 | |
| Crystal water | | 360.8 |
| Tower vapour | | 186.1 |
| Dryer vapour | | 20.0 |
| Purge | | 40.8 |
| **Total** | **607.6** | **607.7** |

**The plant consumes water.** With clean scrap and strong acid, no evaporator is needed to close the balance.

### Crystalliser cut and recycle

The solubility at 20 °C comes from measurements in acidified seawater [10, Table 2], because we found no open table for
plain water with acid. The authors report slightly lower solubility in seawater than in fresh water.

| Stream, kg | CuSO₄ | H₂SO₄ | Water | Total |
| --- | ---: | ---: | ---: | ---: |
| Hot liquor, 160 g/L Cu, 2,242 L | 900.9 | 179.4 | 2,013.6 | 3,093.9 |
| Crystals | 639.2 | – | 360.8 | 1,000.0 |
| Mother liquor at 20 °C | 261.7 | 179.4 | 1,652.8 | 2,093.9 |
| of which purge | 6.5 | 4.4 | 40.8 | 51.7 |
| of which recycle | 255.2 | 175.0 | 1,612.0 | 2,042.2 |

**71% of the copper crystallises per pass**, and the mother liquor holds about 61 g/L Cu. A liquor density of 1.33 or
1.43 kg/L changes this to 74% or 68%.

- **Test of the method.** Applied to the liquor in [6] (180 g/L Cu, 18.5 g/L acid, cooled to 20 °C; density 1.40 kg/L
  ASSUMED), it gives a mother liquor with 77 g/L Cu. The patent reports 80 g/L.
- **Mismatch with the tower table.** The tower case starts at 100 g/L Cu, so its designers crystallised less per pass.
  It dissolves 54 g of copper per litre of starting liquor, which means about 4.8 m³ circulated per tonne of crystals.
  A deeper cut needs a tower feed with less copper and more acid than the patent tested. The overall balance does not
  change, but pumping, heating and cooling do.

## Energy

**Steam and electricity for the selected route are OPEN.** We found no measured set. These figures bound the steam:

| Evidence, per tonne of crystals | Value |
| --- | --- |
| Plant 299, condensate from indirect steam [1, p. 109] | 1,350 L, about 2.8 GJ at 2.1 GJ/t (latent heat ASSUMED). Live steam to the oxidiser is extra |
| Plant 299, water evaporated [1, p. 107] | 1,900 L. Its feed is a dilute liquor |
| Plant 302, boiler feed water [1, p. 109] | 3,590 L, an upper limit for its steam |
| Library screening activity | 1.15 GJ of heat and 64 kWh (*calculated*; both ASSUMED there) |

The screening activity `copper-sulfate-copper-sulfuric-acid-oxidation` in `lci/open/` assumes 0.5 kWh of heat per kg of
CuSO₄. **Plant 299 used about 2.5 times as much, before counting its live steam**, though partly to concentrate its
feed. This brief does not change the activity.

**The reaction itself gives heat.** From liquid acid, liquid water and copper to solid pentahydrate it releases
322 kJ/mol, or **1.29 GJ/t** (*calculated* at 25 °C from [11, p. 28] and [12]). One patent calls the reaction
endothermic [5, background]; the formation enthalpies say otherwise. Part of this heat appears in the crystalliser, not
in the tower.

**Air decides whether that is enough:**

| Air supplied | Water leaving the tower | Heat to evaporate it, at 2.3 GJ/t (ASSUMED) |
| --- | ---: | ---: |
| 1.1 times theory: 90% oxygen use [3, col. 5] | 0.19 t | 0.4 GJ |
| 7 times theory, the low end of older practice [5, background] | 1.4 t | 3.2 GJ |

The second row alone needs more heat than the reaction gives. A model should therefore make oxygen use an explicit
variable. Heating the recycled liquor and heat losses are not
included.

## Spent electrolyte as a feed

`copper-sx-ew-1` proposes a spent electrolyte with 35 g/L Cu and 180 g/L H₂SO₄ (its DESIGN.md). It could supply all the
sulfate for this plant. *Calculated* per tonne of crystals, with a density of 1.15 kg/L (ASSUMED):

| Item | Value |
| --- | ---: |
| Electrolyte | 1,710 L |
| Copper it brings | 60 kg, 23% of the need |
| Water it brings | 1,510 kg |
| Water the plant can use | 535 kg |
| **Water to evaporate** | **about 980 kg** |

This swaps purchased acid for evaporation. It also explains the evaporators at plant 299. The acid is not free either:
`copper-sx-ew-1` returns it to stripping and would have to buy a replacement. The electrolyte also brings impurities
such as iron and cobalt, so the purge would grow.

**We keep it as a variant.** Scrap with fresh acid gives the simpler first model.

## Boundary, waste and emissions

| Zone | Content |
| --- | --- |
| **In** | Copper scrap, sulfuric acid, air, water, steam, electricity, cooling water |
| **Process** | Dissolution, settling, crystallisation, centrifuging, drying, exhaust scrubbing |
| **Out** | Crystals, slimes, mother liquor purge, tower exhaust, dryer exhaust |
| **Upstream, linked** | `sulfuric-acid-1`; scrap collection and shotting need a source |

- **Purge.** Clean copper allowed plant 302 to discharge no mother liquor. Plant 299 had to remove nickel and sent
  53.5 kg of copper per tonne to another product [1, p. 107]. Our 1% lies between the two and needs a scrap analysis.
- **Sulfide sludge.** Plant 302 made 35–45 kg of copper sulfide per tonne [1, p. 107]. As CuS that holds 23–30 kg of
  copper, about a tenth of the feed (*calculated*). Whether it was recycled is unclear in the text. Our balance leaves
  it out: **OPEN**.
- **Water.** US limits as a 30-day average are 0.0010 kg of copper, 0.0020 kg of nickel and 0.00050 kg of selenium per
  tonne [13, § 415.362].
- **Exhaust.** Acid droplets, copper sulfate mist and some SO₂ are possible [5, background]. Amounts are **OPEN**.

## Hazards to carry forward

**Not assessed.** An entry must cover at least:

- hot, aerated sulfuric acid, which is highly corrosive, and dilution of strong acid;
- loss of air, which lets sulfide sludge form and block the bed;
- cooling of liquor in idle pipes, which lets crystals block them [3, col. 8];
- release of copper to water, since the product is itself an algicide and fungicide.

## Open points

1. **Steam and electricity** for a clean-scrap plant.
2. **A present plant** with its route, capacity and yield.
3. **Scrap analysis**, and from it the purge.
4. **Solubility in plain water with acid** from 20 to 85 °C, and the density of the hot liquor.
5. **A measured residence time** for the packed tower, to replace the assumed 8 h.
6. **Sulfide sludge**: amount in good operation, and its return.
7. **Product limits** for trace metals.
8. **Supply of copper shot or prepared scrap** in the library.

## Recommendation

**Keep P3, and build route A as its own process linked to `sulfuric-acid-1`.** Take 4,400 t/a (ASSUMED), the output of
one patent tower and well inside the US plant range. Model oxygen use, exhaust water and crystalliser temperature as
variables. Add spent electrolyte as the second case.

Do not promote the entry beyond concept until the energy use and the purge have sources.

## Source register

All sources were read on 2026-12-30. Only facts and numbers are used, in our own words and tables.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | US EPA, [*Development Document for Interim Final and Proposed Effluent Limitations Guidelines … Significant Inorganic Products Segment*](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000LVYW.TXT), 1975, printed pp. 105–109 | Two plants: process, water, waste | US federal work, public domain in the USA |
| 2 | US EPA, [accepted label, Reg. No. 46923-4](https://www3.epa.gov/pesticides/chem_search/ppls/046923-00004-20170830.pdf), 30 August 2017 | Assay | No licence stated; facts only |
| 3 | G. E. Harike (Tennessee Copper Company), [US 2,533,245](https://patents.google.com/patent/US2533245A/en), 1950. Table read from the page image | Tower conditions and output | Expired patent; facts only |
| 4 | US EPA, [*Development Document … Inorganic Chemicals Point Source Category*, Phase II, July 1984](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=000015DT.TXT), printed pp. 250–252 | Number and size of plants, feeds | As 1 |
| 5 | [US 5,310,533](https://patents.google.com/patent/US5310533A/en), *Production of copper compounds*, 1994 | Older practice, output per volume, ammonia route | Expired patent; facts only |
| 6 | Norddeutsche Affinerie, [US 4,251,489](https://patents.google.com/patent/US4251489A/en), 1981 | Basis for the assumed residence time, crystalliser example, oxide route | Expired patent; facts only |
| 7 | US Geological Survey, [*2022 Minerals Yearbook, Copper*, advance release](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-copper.pdf), Table 1 | US output | As 1 |
| 8 | [Ascent Copper website](https://ascentcopperindustries.com/) | A present producer | No open licence found; facts only |
| 9 | M. C. Bagby, [US 2,153,908](https://patents.google.com/patent/US2153908A/en), 1939 | Older dissolution times | Expired patent; facts only |
| 10 | F. J. Justel, M. Claros and M. E. Taboada, [*Solubilities and physical properties of saturated solutions in the copper sulfate + sulfuric acid + seawater system*](https://www.scielo.br/j/bjce/a/9fcwND5q5ZXDnPkD9Bq3yKR/?lang=en), Braz. J. Chem. Eng. 32 (2015) 629–635 | Solubility and density at 20 °C | Creative Commons; the page links both BY-NC 4.0 and BY 4.0, so facts only |
| 11 | R. A. Robie and B. S. Hemingway, [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995, p. 28 | Formation enthalpy of the pentahydrate, −2,279.7 kJ/mol | As 1 |
| 12 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals): `Hfl` for H₂SO₄ −814.0 and H₂O −285.8 kJ/mol. Underlying works not read here | Heat of reaction | MIT |
| 13 | [40 CFR part 415, subpart AJ](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-415/subpart-AJ), copper salts, version of 1 December 2026 | Effluent limits | US federal regulation, public domain |

**Discovery pointers, no value used.** The issue names two encyclopedia chapters,
[Copper Compounds](https://doi.org/10.1002/14356007.a07_567.pub2) and
[Fungicides, Agricultural, 2](https://doi.org/10.1002/14356007.o12_o06), and a listing in the USLCI database. None was
opened.

**Library data:** `sulfuric-acid-1`, `copper-sx-ew-1` and `lci/open/`, CC BY 4.0, ChemE-as-Code process-library.
