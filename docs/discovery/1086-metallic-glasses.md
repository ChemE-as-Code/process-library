---
stage: design-brief/v1
issue: 1086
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
    document: 1086-metallic-glasses.md
    issue: 1086
    author: claude
  sha256: b2daa6cb1304d739d793a3b8e91f47f0d37e41077eda3f31aa176648a7ea2169
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Material balance uses 1,000 kg of packed ribbon. One strand is calculated at 3.45 t/h;
          annual casting hours are open.
      feeds:
        state: present
        evidence: Material balance gives 813.2 kg iron (99.8% Fe), 156.8 kg ferroboron (17% B) and 57.5
          kg silicon metal per tonne, plus quicklime and glass.
      product_grade_state:
        state: present
        evidence: Decision sets as-cast Fe-Si-B ribbon at 92.1/5.4/2.5 wt%, 25 µm thick and 213 mm wide,
          slit, wound and packed.
      route:
        state: present
        evidence: Decision selects induction melting and planar flow casting onto a water-cooled copper
          wheel. Bulk die casting is set aside.
      boundary:
        state: present
        evidence: Boundary runs from weighing to packed coil with reject remelting. Alloy feed making,
          annealing, core cutting and transformer assembly are out.
      assumptions:
        state: present
        evidence: Material balance assumes 99% iron recovery, 95% good ribbon and 10 kg tundish residue.
          Silicon and boron recoveries are inferred by joining two patents.
      comparison:
        state: present
        evidence: Check against the producer sets 1,027 kg of purchased metal per tonne beside 1,022 kg
          from Yunlu's three-year records, and ideal melting of 415 kWh beside 1,409 kWh used.
      target:
        state: present
        evidence: Recommendation names a block flow diagram with this balance and one undivided electricity
          input of 1,409 kWh/t.
    consistency:
      confirmed: true
      evidence: Recomputed feeds, slag and oxygen, the strand rate, producer ratios, electricity, melt
        heat and wheel cooling; all agree. The lower silicon in the producer's feeds is disclosed and
        does not alter the chosen alloy. Library grades for steel, silicon and ferroboron match.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1a] (theoretical feeds 0.81 iron and scrap, 0.15 ferroboron, 0.04 ferrosilicon
        and silicon per tonne; the purchase and output tables giving 61,177/57,776, 53,981/52,001 and
        48,890/50,675 t; the electricity table giving 47,213 t against 6,287.48, and the core shop''s
        14,032 t against 584.90); [4] (45,000 t installed at the US producer, 150,000-250,000 t worldwide);
        [7] (industrial-scale production being established, with no composition, method or tonnage); [8]
        (20 million pieces a year of zirconium-based alloy); [10] (bought ingot melted at 1,400 °C, held
        near 1,300 °C, about 30 µm ribbon, rejects remelted). Atomic masses reproduced from that package
        version.'
    open:
    - 'Many sources could not be read. [1b], the producer''s prospectus, was excluded by robots rules,
      and it carries the casting description, the 25 µm thickness, the 25 m/s wheel speed, the 60,000
      t over four lines behind the strand check, the above-95% good-ribbon rate and the water and wear-part
      figures. The patents [2] (alloy 92.1/5.4/2.5 and the power schedules), [3] (feed assays and slag
      former), [11] (casting temperature and nozzle gas) and [14] returned a host rate limit; the two
      open articles [5] and [6] (quench rate, annealing, the bulk route) and the regulations [15] and
      the dust notice [12] were excluded by robots rules. [13], the NASA data file, returned only the
      repository page, so the melting heat and the wheel duty are unchecked. Needed: a person reads [1b],
      [2] and [3] at the cited places first, then [13], and confirms the alloy, the feed assays and the
      casting basis.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Electricity by step, and a campaign with weighed slag, residue and rejects.
    - The producer's actual alloy range, to explain its lower silicon feed.
    - Supply of low-impurity iron and ferroboron of 17 to 19% B, which no library process makes yet.
---
# Metallic glasses: iron-based amorphous ribbon

[Issue #1086](https://github.com/ChemE-as-Code/process-library/issues/1086) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
**Unreviewed** discovery brief, sources read on 2026-12-29. No process ID is reserved.
Calculation maturity is **not assessed**.

Labels: **ASSUMED** is a screening choice, *calculated* follows from the stated inputs, **OPEN** is missing.
Numbers in brackets refer to the [source register](#source-register). PDF pages are counted in the file.

## Decision

Model **as-cast Fe-Si-B amorphous ribbon for transformer cores**, from iron, ferroboron and silicon metal to
slit, wound and packed coil. The alloy is **92.1 wt% Fe, 5.4 wt% Si, 2.5 wt% B**. The ribbon is
**25 µm thick and 213 mm wide**. The quench stage is **planar flow casting onto a water-cooled copper wheel**.

- **Ribbon has a sourced scale and a producer record.** Qingdao Yunlu reports yearly output, metal purchases and
  electricity for ribbon alone [1]. For cast bulk parts we found piece counts only.
- **1 t of ribbon needs about 1,027 kg of purchased metal** (*calculated*). The producer's purchases over three
  years give 1,022 kg per tonne of output.
- **The plant used 1,409 kWh per tonne of ribbon** over 2018–2020 (*calculated* from [1]). Heating and melting
  the metal accounts for about 415 kWh/t of this. The use of the rest is OPEN.
- **The silicon does not match.** The producer's stated silicon feed is too small for 5.4 wt% Si, so its average
  alloy may differ from the one chosen here.

## Ribbon or bulk parts

| | Melt-spun ribbon | Cast bulk metallic glass parts |
|---|---|---|
| Example alloy | Fe₈₀Si₉B₁₁ (at%) [5, §2.2] | Zr₅₅Cu₃₀Ni₅Al₁₀ (at%) [6, §2.2]; Pd- and Pt-based alloys at PX Group [7] |
| Forming | Slot nozzle onto a rotating wheel | Vacuum high-pressure die casting into a steel mould [6, §2.1] |
| Section shown | About 25 µm [1b, core technology table] | 3 mm × 10 mm plate [6, §2.2] |
| Scale | US producer: 45,000 t/year installed; world: about 150,000–250,000 t/year [4, pp. 29898, 30009] | 20 million pieces/year stated capacity at Sanxiang [8]; "industrial-scale production" being set up at PX Group [7]. **Tonnes OPEN** |
| Yield and energy | Producer data, below | OPEN |

Ribbon is selected because its scale is known in tonnes and its balance can be checked against a plant.
The bulk route needs a different plant: zirconium or precious metal feeds, vacuum melting, and separate
handling of runners and rejects. It should become its own candidate if a producer record appears.
PX Group gives no composition, casting method, thickness or tonnage on the page the issue links [7].

## Alloy

Patent [2] sets the target at 92.1/5.4/2.5 wt% (paragraph 0025). Its four heats assay 5.39–5.41% Si and
2.50–2.52% B with the first silicon grade (Table 5, PDF p. 7).

Conversion (*calculated*, atomic masses Fe 55.845, Si 28.0855, B 10.811 [9]):

| Element | wt% | wt% ÷ atomic mass | at% |
|---|---:|---:|---:|
| Fe | 92.1 | 1.6492 | 79.6 |
| Si | 5.4 | 0.1923 | 9.3 |
| B | 2.5 | 0.2312 | 11.2 |
| Sum | 100.0 | 2.0727 | 100.1 (rounded) |

This is close to the Fe₈₀Si₉B₁₁ of [5], which converts to 92.3/5.2/2.5 wt%. In the heats of [2], carbon is
0.027–0.028%, phosphorus 0.011–0.012% and aluminium 0.0022–0.0027% (Table 5). The balance treats the product as
Fe, Si and B only. Purchase limits for these trace elements are OPEN.

## Boundary

**Inside:** weighing, induction melting, slag removal, holding, ribbon casting, on-line winding, inspection,
slitting, packing, remelting of ribbon scrap, dust collection and the closed cooling-water loop.

**Outside:** making iron, ferroboron, silicon, lime, glass and argon; making and re-machining the copper sleeve;
**annealing, core cutting and winding**; transformer assembly; slag and dust treatment.

- Annealing is left out because it is done on the core. Yunlu cuts and shapes the core first, then anneals it
  [1b, production process]. The coil is sold as cast.
- For scale, Yunlu's core shop used 417 kWh per tonne of core in 2020 (*calculated*: 584.90 × 10,000 / 14,032
  [1a, PDF p. 65]). Whether this covers only annealing and cutting is OPEN. It is not in the totals below.
- Typical annealing in tests is 365 °C for 60 min in a magnetic field [5, §2.2].

| Step | Conditions found | Status |
|---|---|---|
| Melt | Iron and ferroboron first, silicon after they are liquid; 1,350–1,400 °C, argon through the furnace bottom | [2, paragraphs 0020, 0024, 0026–0028] |
| Slag | Quicklime and glass 2:1, added in two steps and skimmed | [3, paragraphs 0028–0034] |
| Hold | About 1,300 °C in an electric furnace, then temperature trim | [10, PDF p. 54], design description |
| Cast and quench | Wheel surface at about 25 m/s; ribbon about 25 µm; cooling about 10⁶ °C/s, to below 200 °C | [1b, production process and core technology table] |
| Wind | Ribbon blown off the wheel and caught by suction on a rotating drum | [1b, production process] |
| Inspect | Rejects are collected and remelted | [10, PDF p. 54] |

Melt temperature is a conflict between sources. Yunlu describes melt at about 1,600 °C before the wheel [1b].
Patent examples cast at 1,350 °C [11, col. 8, lines 1–2] and a simulation uses 1,420 °C [5, §2.1].
This brief uses 1,350 °C and shows 1,600 °C as a sensitivity.

## The quench sets the section

The wheel must remove heat faster than the alloy can crystallise. That limits thickness.

- One simulation gives 1.2–1.4 × 10⁶ K/s for 25 µm ribbon. It rises with the conductivity of the wheel
  sleeve [5, §3.1].
- If heat transfer to the wheel controls, the cooling rate falls as 1/thickness. If conduction in the ribbon
  controls, it falls as 1/thickness². Doubling the thickness therefore cuts the rate by a factor of two to four
  (*calculated*, general scaling).
- The critical cooling rate of this alloy is OPEN. Without it, a model should take 25 µm as an input and must not
  predict a maximum thickness.

**One casting strand** (*calculated*): 0.213 m × 25 × 10⁻⁶ m × 25 m/s × 7,200 kg/m³ = 0.96 kg/s, or 3.45 t/h.
The density is ASSUMED. Yunlu's 60,000 t/year over four lines [1b, capacity and core technology tables] is
15,000 t per line, or about 4,350 h/year at this rate. Actual casting hours are OPEN.

## Material balance

Basis: 1,000 kg of packed ribbon. All flows are *calculated* from these inputs:

| Input | Value | Status |
|---|---|---|
| Iron | 99.8% Fe | [3, paragraph 0039] |
| Ferroboron | 82% Fe, 17% B | [3, paragraph 0039] |
| Silicon metal | 99.6% Si | [3, paragraph 0039] |
| Slag former | 3% of the total furnace charge (range 1–3%) | [3, paragraph 0028], upper end chosen as in the reference sample |
| Good ribbon per tonne cast | 95% | Yunlu states above 95% per casting run [1b]; ASSUMED to cover all ribbon rejects |
| Ribbon rejects | All remelted | ASSUMED; practice in [10, PDF p. 54] |
| Tundish and nozzle residue | 10 kg, leaves as scrap | ASSUMED |
| Recovery to melt | Fe 99.0%, Si 95.4%, B 95.0% | Fe ASSUMED; Si and B inferred below |

**Recovery inference.** The scrap-free reference sample in [3, Table 1, PDF p. 6] charges 89.06 parts Fe, 5.42 Si
and 2.52 B. If 99% of the iron is recovered and the melt meets the 92.1/5.4/2.5 target of [2], the melt weighs
0.99 × 89.06 / 0.921 = 95.73 parts. Then Si recovery is 95.73 × 0.054 / 5.42 = 95.4% and B recovery is
95.73 × 0.025 / 2.52 = 95.0%. This joins two patents and is an **illustration, not a measurement**.

**Furnace.** Cast metal is 1,000 / 0.95 = 1,052.6 kg. With 10 kg of residue, 1,062.6 kg is tapped. The 52.6 kg of
rejects circulates inside the plant and is not a purchased feed.

| In | kg | Out | kg |
|---|---:|---|---:|
| Iron | 813.2 | Ribbon | 1,000.0 |
| Ferroboron | 156.8 | Tundish and nozzle residue | 10.0 |
| Silicon metal | 57.5 | Slag | 60.0 |
| *Purchased metal* | *1,027.5* | | |
| Quicklime | 22.3 | | |
| Glass | 11.1 | | |
| Oxygen from air | 9.1 | | |
| **Total** | **1,070.0** | **Total** | **1,070.0** |
| *Internal: ribbon rejects* | *52.6* | *Internal: ribbon rejects* | *52.6* |

Slag is lost Fe, Si and B (14.1 kg), the oxygen that turns them into FeO, SiO₂ and B₂O₃ (9.1 kg), slag former
(33.4 kg) and feed impurities (3.4 kg). Assigning all impurities to slag is ASSUMED. Dust is counted in the slag:
a design for 40,000 t/year expects only 1.03 t/year of melting dust [12], or 0.03 kg/t.

| Element, kg | In purchased feeds | Ribbon | Residue | Slag | Residual |
|---|---:|---:|---:|---:|---:|
| Fe | 940.1 | 921.0 | 9.2 | 9.9 | 0.0 |
| Si | 57.3 | 54.0 | 0.5 | 2.8 | 0.0 |
| B | 26.6 | 25.0 | 0.2 | 1.4 | 0.0 |

These balances **close by construction**, because slag is the unrecovered part of each element.
The plant comparison below is the only outside check. Boron in ribbon is 93.8% of the boron bought.

| Case | Iron | Ferroboron | Silicon | Purchased metal | Slag | Rejects remelted |
|---|---:|---:|---:|---:|---:|---:|
| Reference | 813 | 157 | 58 | 1,027 | 60 | 53 |
| Good ribbon 90% | 813 | 157 | 58 | 1,028 | 63 | 111 |
| Residue 30 kg | 829 | 160 | 59 | 1,048 | 61 | 53 |
| Slag former 1% | 813 | 157 | 58 | 1,027 | 37 | 53 |
| Fe recovery 98% (Si 94.4%, B 94.0%) | 822 | 158 | 58 | 1,038 | 76 | 53 |

Rejects barely change the purchases because they are remelted. They do add melting energy.

### Check against the producer

Yunlu states theoretical feeds per tonne of ribbon of 0.81 t iron plus steel scrap, 0.15 t ferroboron and 0.04 t
ferrosilicon plus silicon [1a, PDF p. 60]. These leave out losses.

- **Iron and ferroboron agree** with the 0.813 t and 0.157 t above. At 17% B, 0.15 t brings 25.5 kg B.
- **Silicon does not.** Even 0.045 t, the largest value that rounds to 0.04, brings at most 45 kg Si as pure
  silicon. This alloy needs 54 kg. Yunlu may sell leaner alloys, or silicon may arrive with the steel scrap. OPEN.

| Year | Metals bought, t | Metal products made, t | Ratio |
|---|---:|---:|---:|
| 2018 | 61,177 | 57,776 | 1.059 |
| 2019 | 53,981 | 52,001 | 1.038 |
| 2020 | 48,890 | 50,675 | 0.965 |
| Sum | 164,048 | 160,452 | **1.022** |

*Calculated* from [1a, PDF pp. 61–63]. Purchases are iron, scrap, ferroboron, ferroniobium, ferrosilicon and
silicon. Products are ribbon, nanocrystalline master alloy and atomised powder. The 2020 ratio is below 1, so
stock changes matter and no single year is a yield. The three-year ratio also carries stock changes and three
products. It supports the size of the calculated loss (1.027) but does not prove it.

## Energy

**Measured electricity** [1a, PDF p. 65], in units of 10,000 kWh:

| Year | Ribbon, t | Electricity | kWh/t (*calculated*) |
|---|---:|---:|---:|
| 2018 | 56,478 | 8,030.48 | 1,422 |
| 2019 | 49,568 | 7,269.07 | 1,466 |
| 2020 | 47,213 | 6,287.48 | 1,332 |
| Three years | 153,259 | 21,587.03 | **1,409** |

This is company-reported electricity for the ribbon product. The source does not split it by step.

**Ideal heat to melt** (*calculated*). Heat content is taken from 25 °C to 1,350 °C, element by element, with the
NASA polynomials [13]. Liquid values are extended below each melting point. The heats of fusion they contain are
13.8 kJ/mol for Fe and 50.2 kJ/mol for both Si and B.

| Element | kJ/kg of element | × mass fraction | kJ/kg of alloy |
|---|---:|---:|---:|
| Fe | 1,148.5 | 0.921 | 1,057.8 |
| Si | 3,017.5 | 0.054 | 162.9 |
| B | 7,351.5 | 0.025 | 183.8 |
| Sum | | | **1,404.5** = 390 kWh/t melt |

- Per tonne of ribbon: 1.0626 t × 390 = **415 kWh**, or 29% of the measured use. At 1,600 °C it is 480 kWh.
- This assumes ideal mixing and pure elements. Mixing iron with silicon and boron releases heat, and ferroboron
  has released part of it already. **The true thermodynamic minimum is therefore lower.** The gap is OPEN.
- Slag heating, coil and wall losses are not included.

**Patent power schedules** [2, Tables 1–4, PDF pp. 6–7]. Power × time, divided by furnace capacity (*calculated*):

| Furnace, kg | 300 | 500 | 1,000 | 3,000 |
|---|---:|---:|---:|---:|
| kWh per tonne of capacity | 656 | 579 | 615 | 410 |

The 3 t value is only 5% above the ideal heat. A real furnace is unlikely to be that efficient.
The charge weight is not stated, and these are power settings, not meter readings. Do not use 410 kWh/t for design.

## Cooling water, gas and wear parts

- **Heat to the wheel:** cooling from 1,350 °C to 200 °C releases 1,404.5 − 91.6 = 1,313 kJ/kg cast (*calculated*,
  same method; solid elements at 200 °C). That is **1.38 GJ per tonne of ribbon** and 1.26 MW per strand. It
  neglects the mixing heat and the heat the glass keeps because it does not crystallise. Air takes part of it.
- **Circulating water:** 1,382 MJ/t ÷ (4.18 kJ/kg·K × 10 K) = **33 m³/t** for the wheel. The 10 K rise and the heat
  capacity are ASSUMED. Furnace and power-supply cooling is OPEN.
- **Make-up water:** the whole company drew 131,100 m³ in 2018 and 235,000 m³ in 2020 [1b, energy supply]. Divided by
  ribbon alone, this is 2.3 and 5.0 m³/t. Ribbon's share is OPEN; the figures include every other product and use.
- **Argon:** used in melting [2, 3]. Consumption OPEN.
- **Gas at the nozzle:** one patent example blows CO₂ with oxygen at the melt, at 3 vol% oxygen near the ribbon
  [11, col. 8, lines 5–8]. Whether plants do this, and the flow, are OPEN. Any CO₂ used is a direct emission.
- **Wear parts:** Yunlu bought 74 copper sleeves in 2018, 109 in 2019 and 42 in 2020, and 1,434–1,887 nozzle blanks
  a year [1b, other materials]. They serve both ribbon types. Sleeve mass, scrap copper and refractory mass are OPEN.
- **Direct CO₂:** electric melting burns no fuel. Slag former is added as quicklime, so it brings no carbonate CO₂
  here. Carbon in the feeds and electricity emissions are OPEN.

## Library fit

| Feed | In the library | Gap |
|---|---|---|
| Iron | `iron-steel-1` makes crude steel with 0.05 wt% C | Not the low-impurity iron of 99.8% Fe used here; refining step missing |
| Ferroboron | [Brief #1592](1592-ferroboron-boron-master-alloys.md), 19.6 wt% B | No process or dataset. This route needs 17–19% B and low aluminium [2, paragraph 0026] |
| Silicon metal | `silicon-metal-1`, 99.27 wt% Si | Slightly below the 99.6% used here; iron is harmless, aluminium needs a check |
| Quicklime | `lime-1` | Fits |
| Glass | [Brief #1019](1019-glass-manufacture.md) | Glass type OPEN |
| Argon | Estimate in `lci/open/steel-feeds.yaml` | `asu-1` has no argon column |

**Overlap.**

- [Electrical steel (#1637)](1637-electrical-steel.md) starts from cast slab and rolls it. Both products serve
  transformer cores, but only the core use is shared. Compare them per core at equal loss, not per tonne.
- [Ferroboron (#1592)](1592-ferroboron-boron-master-alloys.md) already excludes amorphous metal. Its burden belongs
  there and must not be counted again here.
- [Magnetic materials (#1075)](1075-magnetic-materials.md) covers ferrite magnets. Powder made from crushed ribbon
  belongs with powder metallurgy ([#1220](https://github.com/ChemE-as-Code/process-library/issues/1220)).

## Hazards

**Not assessed.** Points for a later review:

- **Molten metal and water** are close together at the furnace coil and the wheel. A leak can cause a steam
  explosion. Leak detection, dry charge and safe tapping need design. Yunlu lists melting accidents as a risk [1b].
- **Beryllium.** Some wheels use copper with about 2% beryllium [5, §2.2], and wheels are ground during casting in one
  patent [14]. Dust from such a sleeve falls under the US beryllium rule: 0.2 µg/m³ over 8 h and 2.0 µg/m³
  short-term [15, §1910.1024(c)]. The sleeve alloy at Yunlu is OPEN.
- **Argon and CO₂** can displace air in pits. Below 19.5% oxygen counts as oxygen-deficient [15, §1910.134(b)].
- **Thin ribbon** has sharp edges and moves at about 25 m/s. Guarding and break detection are needed.
- **Slag and dust** contain boron oxide. Leaching and disposal class are OPEN.

## Open points

1. Metered electricity by step: melting, holding, casting, winding and utilities.
2. One campaign with weighed feeds, slag, residue, rejects and assays for Fe, Si and B.
3. The composition of the alloys Yunlu sells, to settle the silicon gap.
4. Argon and nozzle-gas use, water make-up for ribbon alone, sleeve and refractory mass.
5. Enthalpy of the liquid alloy and critical cooling rate.
6. For bulk parts: any producer record in tonnes, with runner scrap and energy.

## Recommendation

**Keep P3.** The route is proven at industrial scale, and the feeds and total electricity come from a producer. The
ferroboron and pure-iron feeds should come first, because they make up nearly all the purchased mass. The next step
is a block flow diagram with the balance above and one electricity input of 1,409 kWh/t, not split by step.

## Source register

No text, tables or figures are copied. "Facts only" means that no open licence was found; single facts are restated
in our own form with their location.

| No. | Source | Used for | Reuse terms |
|---|---|---|---|
| 1a | Grant Thornton China, [reply on financial questions in the listing review of Qingdao Yunlu Advanced Materials](http://static.sse.com.cn/stock/disclosure/announcement/c/202106/000868_20210624_POP0.pdf), Shanghai Stock Exchange, 24 June 2021, in Chinese; PDF pp. 60–65 | Feeds, purchases, output, electricity | Copyright, facts only |
| 1b | Qingdao Yunlu Advanced Materials, [prospectus](http://stock.stockstar.com/notice/SN2021110700000573.shtml), November 2021, in Chinese; web text without page numbers, cited by section | Process, capacity, water, wear parts | Copyright, facts only |
| 2 | [CN103937928B](https://patents.google.com/patent/CN103937928B/zh), melting process for wide amorphous strip, 25 November 2015; scan read | Alloy, melting, power schedule | No open licence established, facts only |
| 3 | Qingdao Yunlu New Energy Technology, [CN103667855B](https://patents.google.com/patent/CN103667855B/zh), master alloy from scrap ribbon, 21 October 2015; scan read | Feed assays, slag former, charge | No open licence established, facts only |
| 4 | US Department of Energy, [Energy conservation standards for distribution transformers, final rule](https://www.govinfo.gov/content/pkg/FR-2024-04-22/html/2024-07480.htm), 89 FR 29834, 22 April 2024. The 45,000 t is the producer's own comment, which DOE adopts | Ribbon capacity | US government work, public domain |
| 5 | Li et al., [Reducing the Core Losses of Fe-Si-B Amorphous Alloy Ribbons by High Cooling Rate Planar Flow Casting](https://doi.org/10.3390/ma15030894), *Materials* 15 (2022) 894 | Alloy, quench, annealing | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 6 | Liu et al., [Near-Net Forming Complex Shaped Zr-Based Bulk Metallic Glasses by High Pressure Die Casting](https://doi.org/10.3390/ma11112338), *Materials* 11 (2018) 2338 | Bulk route | CC BY 4.0 |
| 7 | PX Group, [New Advances in Bulk Metallic Glasses](https://pxgroup.com/en/advances-bulk-metallic-glass-solutions/), 6 May 2026 | Bulk products | Copyright, facts only |
| 8 | National Business Daily, [Sanxiang liquid-metal capacity](https://m.nbd.com.cn/articles/2021-11-12/1993158.html), 12 November 2021, in Chinese; company statement, not verified | Bulk scale | Copyright, facts only |
| 9 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | Atomic masses | MIT |
| 10 | [Environmental report for the relocated transformer and amorphous ribbon plant in Yixing](https://www.cnjecc.com/jsgczx/20251119/ea8cb176aeab4c41ae451e293d9212b2.pdf), 2025, in Chinese; PDF p. 54. It melts bought alloy ingot | Holding, reject remelting | Copyright, facts only |
| 11 | [US 8,968,489 B2](https://patents.google.com/patent/US8968489B2/en), 3 March 2015, amorphous ribbon with reduced surface defects | Casting temperature, nozzle gas | US patent text, generally free of copyright |
| 12 | Zhengzhou city government, [notice on the Zhongyue amorphous strip project](https://public.zhengzhou.gov.cn/D250406X/199363.jhtml), August 2016, in Chinese; design value | Melting dust | Official notice, facts only |
| 13 | NASA, [Chemical Equilibrium with Applications, `thermo.inp`](https://github.com/nasa/cea/blob/main/data/thermo.inp), entries Fe(a), Fe(c), Fe(d), Fe(L), Si(cr), Si(L), B(b), B(L); it cites Chase 1998 and Gurvich 1991, not read here | Heat content | Apache 2.0 |
| 14 | [WO 2020/125094 A1](https://patents.google.com/patent/WO2020125094A1/zh), Fe-based amorphous ribbon, Example 2, in Chinese | Wheel grinding | No open licence established, facts only |
| 15 | US OSHA, [29 CFR 1910.1024 and 1910.134](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910) | Exposure limits | US government work, public domain |

**Not used for values:** [Ullmann's *Metallic Glasses*](https://doi.org/10.1002/14356007.a16_335.pub2) is a scope
pointer from the issue and was not read for this brief. A comparative life cycle study of transformer cores with
metallic glass was found in search results, but its licence and mass basis could not be confirmed.
