---
stage: design-brief/v1
issue: 1043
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
  target: absent
acceptance:
  brief:
    document: 1043-indium-compounds.md
    issue: 1043
    author: claude
  sha256: 95a279801834b562279973a487459e535a308d02bc9a36d6aac6e57a1405f061
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and functional unit sets 1 kg of ITO in bonded, packed rotary segments, holding
          0.744 kg of indium and 0.079 kg of tin. No plant rate is proposed.
      feeds:
        state: present
        evidence: Reference case gives 0.781 kg of fresh indium at 99.99% and 0.103 kg of SnO₂ powder
          per kg of ITO. Reagents and salt adds nitric acid and ammonia.
      product_grade_state:
        state: present
        evidence: Selected grade specifies a rotary target of 90:10 In₂O₃ to SnO₂ by mass, 99.99% purity,
          at least 7.13 g/cm³ and up to 4,000 mm long on a backing tube.
      route:
        state: present
        evidence: Routes marks nitric acid dissolution with ammonia precipitation as reference, then spray
          drying, cold isostatic pressing and oxygen sintering, with scrap dissolved for recovery. Two
          of these choices are reopened later in the brief.
      boundary:
        state: present
        evidence: Boundary runs from indium dissolution to bonded targets, including own scrap recovery
          and effluent treatment. Metal refining, sputtering and spent-target reclaim are outside.
      assumptions:
        state: present
        evidence: 'Labelled: 5% sintered rejects, 98% swarf collection, 0.5% powder dust, 1% indium loss
          in the oxide step and a pure indium solder.'
      comparison:
        state: present
        evidence: Fresh indium with and without scrap return compares 0.781 with 1.231 kg per kg for rotary,
          and planar cases on the same basis.
      target:
        state: absent
        evidence: Checked the whole brief. Before building the process lists nine data needs and choices,
          but names no next output. The word target here means the sputtering product.
    consistency:
      confirmed: true
      evidence: 'Recomputed the oxide fractions, grinding yields (64.6 and 84.6%), recovery yields, all
        eight feed cases, solder masses, acid, ammonia and 2.59 kg of nitrate, and the electrolysis check.
        All agree. The 99.99% feed matches the #793 brief. The process table attributes nitric acid dissolution
        of scrap to a patent that the reagent section says uses electrolysis, which the brief covers with
        an assumption.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 1,500 t ITO consumption and the four plant capacities; [2] 90:10, 99.99%,
        7.13 g/cm3, 4,000 mm; [3] 4N5 and 7-13 m2/g; [4] 2 to 4 inch wafers; [5] 4N to 5N; [6] the trimethylindium
        expansion; [9] the US plant steps, return of scrap as metal, dustiest tasks and lung disease;
        [18] 0.1 mg/m3 and 7.31. Unreachable: patents [7], [10]-[15], [20] and [21] (HTTP 429, rate limit)
        and [16] (connection timeout); [8] and [19] (robots.txt). For [17] only the project page was read,
        without the atomic masses.'
    open:
    - The oxide route must be settled. The nitrate route is the reference, but Before building the process
      still requires a choice between it and the electrolytic route, pending cell voltage and nitrate
      purge.
    - The scrap return route must be settled. Dissolution to oxides is used for the balance, but the same
      section leaves the choice against return as indium metal open.
    - 'Sources not read: [14] and [15] (pressing, sintering, grinding dimensions, solder gap), [16] (scrap
      recovery yields), [11] (precipitation and calcination), which define the reference balance; [7],
      [10], [12], [13], [20] and [21] (densities, oxide routes, wash water, feed purity, acid-free reuse);
      all patents, HTTP 429 except [16], a connection timeout; [8] and [19] (robots.txt: Korean plant,
      exposure limits, planar target use); [17] atomic masses not shown on the page read. Needed: a reader
      who checks [14], [15], [16] and [11] at the cited passages first, then the rest.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered electricity for calcination and sintering is needed before an inventory.
    - Plant yields by step, single-impurity limits, and solder and tube reuse can refine the assumed case.
    - Nitrate liquor outlet and the exposure and emission review belong to later design.
---
# Indium compounds: indium tin oxide sputtering targets

[Issue #1043](https://github.com/ChemE-as-Code/process-library/issues/1043) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and no maturity is claimed.

**Recommendation: model a rotary indium tin oxide (ITO) sputtering target, 90% indium oxide and 10% tin oxide by mass,
made from purchased indium metal and tin oxide powder.** Recovery and refining of the metal stay in the
[indium brief (#793)](793-indium-recovery.md).

**Main findings**

- **Grinding sets the size of the scrap loop.** In a patent example, only 65% of each sintered cylinder is left after
  grinding.
- **Internal scrap return matters most.** Fresh indium is 0.78 kg per kg of ITO with return and 1.23 kg without
  (*calculated*, with **ASSUMED** losses).
- **Bonding needs more indium.** The solder layer adds about 0.06–0.12 kg of indium per kg of ITO (*calculated*).
- **The oxide step makes more salt than product:** about 2.6 kg of ammonium nitrate per kg of ITO (*calculated*).
- **Electricity is OPEN.** No measured value was found, and it is needed before an LCA.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Patent
locations are column:line. Numbers in square brackets refer to the [source register](#source-register).

## Product choice

| Compound | Market evidence | Published grade | Open process data | Decision |
| --- | --- | --- | --- | --- |
| **ITO target** | Leading use of indium; world ITO consumption reported as about 1,500 t [1, p. 35.1]. Plants named with capacity [1, p. 35.3] | Yes [2] | Patents with dimensions, conditions and scrap recovery; two plant descriptions | **Selected** |
| Indium oxide powder | Sold for making ITO and other oxide targets [3] | Yes: 4N5, 7–13 m²/g [3] | Same patents | Covered as the intermediate of the selected case |
| Indium phosphide wafer | Used in optical communication; producers named, tonnage not given [1, p. 35.1] | Yes, 2 to 4 inch [4] | No plant balance found | Not selected. Close in method to the [gallium arsenide brief](1016-gallium-compounds.md) |
| Indium trichloride | Tonnage **OPEN** | Yes, 4N to 5N [5] | No plant balance found | Not selected |
| Trimethylindium | A producer announced an expansion [6]. Tonnage **OPEN** | Purity limit **OPEN** | No plant balance found | Not selected |

**Selected grade.** Vital's ITO rotary target [2]:

| Property | Value |
| --- | --- |
| Composition | In₂O₃ to SnO₂ 90:10 by mass; other ratios are offered |
| Purity | 99.99% |
| Density | At least 7.13 g/cm³ |
| Form | Tubular segments, total length up to 4,000 mm, on a backing tube |

One patent takes 7.15 g/cm³ as the theoretical density [7, columns 13–14], so 7.13 g/cm³ is 99.7% (*calculated*).

## Boundary and functional unit

**Functional unit:** 1 kg of ITO in finished rotary segments, bonded to a backing tube and packed. It holds 0.744 kg of
indium and 0.079 kg of tin (*calculated*). The solder and the tube are reported separately, because they are not ITO.

- **Inside:** indium dissolution, precipitation, washing, drying, calcination, mixing with tin oxide, spray drying,
  pressing, sintering, grinding, bonding, **recovery of the plant's own scrap**, and treatment of liquor, nitrogen
  oxides and dust.
- **Purchased:** indium metal, tin oxide powder, nitric acid, ammonia, oxygen, water, solder, backing tubes, binder,
  milling balls, grinding wheels, power.
- **Outside:** indium recovery and refining (#793), tin smelting, sputtering at the customer, and **reclaim of spent
  targets**. The US plant treats them together with its own scrap [9, Methods]. They are kept separate here, so that the
  customer's returned metal is not hidden in the yield. The [handoff](#spent-targets) below shows the size.

Tin oxide is bought as powder because neither plant description [8, 9] reports making it on site.

## Routes and demonstrated scale

### Plants

| Plant | ITO capacity | Source |
| --- | ---: | --- |
| JX Nippon, Isohara, Japan | 648 t/a | [1, p. 35.3] |
| Corning Precision Materials, Republic of Korea | 540 t/a | [1, p. 35.3] |
| Mitsui, Omuta, Japan | 420 t/a | [1, p. 35.3] |
| Heesung Metal, Republic of Korea | 180 t/a | [1, p. 35.3] |

These are capacities quoted by USGS from a 2018 trade letter, not output. The powder and forming route of each plant is
**OPEN**. Two further plants are described without names or tonnage:

- **Korea** [8, section 2.1]: makes indium oxide from ingots and ITO targets in one building. It mixes the oxides 9:1 in
  water, spray dries, presses, sinters, machines and bonds. Defective pressed lumps are wet milled and fed back.
- **United States** [9, Methods]: makes oxide from indium metal in a "refinery", then casts, or spray dries and presses.
  It sinters, grinds and bonds. Its reclaim area turns spent tiles and waste from all areas **into indium metal**, which
  goes back to the refinery as shot.

### Indium oxide powder

| Route | Evidence and scale | Decision |
| --- | --- | --- |
| **Nitric acid dissolution, ammonia precipitation, calcination** | Described as the earlier standard route [10, 1:34-36]. Full conditions at laboratory scale [11, 8:8-17]. Plant tonnage **OPEN** | **Reference.** Reagents follow from the chemistry |
| Electrolysis of an indium anode in ammonium nitrate | Pilot-size run: 10.4 kg of oxide from a 200 L bath in 6 h [12, Example 1]. Plant tonnage **OPEN** | **Main alternative.** The bath is reused, so far less nitrate leaves [10, 5:26-30] |
| Hydrochloric acid, coprecipitation of indium and tin | About 1.6 kg of oxide per batch (*calculated* from [13, 8:34-40]) | Not selected. Chloride must be washed out |

### Forming and sintering

| Route | Evidence and scale | Decision |
| --- | --- | --- |
| **Spray drying, cold isostatic pressing, sintering in oxygen at normal pressure** | Spray drying and pressing are used at both described plants [8, 9]. Single pieces of about 9.6 kg [14, 8:54 to 9:8] | **Reference** |
| Casting into a filter mould, then sintering at 1,600 °C | 99.8–99.9% of theoretical density [7, columns 13–14]. The US plant also casts tiles [9] | Alternative. Same balance, other water duty |
| Hot pressing | Scale **OPEN** | Not selected |

### Scrap return

| Route | Evidence and scale | Decision |
| --- | --- | --- |
| **Dissolve scrap, recover indium oxide and tin oxide** | 2 kg patent test with both yields [16, 4:64 to 5:8]. Plant use **OPEN** | **Reference for the balance**, because it is the only route found with yields for both metals |
| Convert scrap to indium metal and dissolve it again | Practised at the US plant [9, Methods]. Yield, reagents and fate of the tin **OPEN** | Alternative with better plant evidence. Switch to it if plant data are found |
| Mill clean scrap and reuse it without acid | 1.25 kg of powder from 1.5 kg of tiles [21, 4:25-29] | Option for rejects. Impurities build up |

## Process chain

Conditions are patent examples, not plant records.

| Step | What happens | Known conditions |
| --- | --- | --- |
| 1. Dissolution | Indium metal in nitric acid | Temperature, acid excess and time **OPEN** |
| 2. Precipitation | Ammonia water into indium nitrate | 0.5 mol/L indium, 85 °C, 10% ammonia, 4 mol OH per mol In [11, 8:8-12] |
| 3. Washing, drying | Nitrate removed from indium hydroxide | Dried at 110 °C [11, 8:13] |
| 4. Calcination | Hydroxide to oxide | 750 °C, 4 h [11, 8:15-17] |
| 5. Mixing, spray drying | Oxides wet milled at 90:10 with zirconia balls | 4N powders [14, 8:32-48] |
| 6. Pressing | Cold isostatic pressing to a tube | 150 MPa, giving 4.00 g/cm³ [14, 8:51-57] |
| 7. Sintering | Electric furnace, oxygen, normal pressure | 300 °C/h up, 1,560 °C for 20 h, giving 7.131 g/cm³ [14, 8:62 to 9:8] |
| 8. Grinding | Ends, outside and inside ground | 155 × 131 × 165 mm to 151 × 135 × 160 mm [15, 14:21-48] |
| 9. Bonding | Indium solder cast between tile and tube | Above 160 °C, slow cooling [15, 15:1-17] |
| 10. Scrap recovery | Scrap dissolved in nitric acid. Tin drops out as metastannic acid, indium is precipitated at pH 8, both are roasted | 1 N acid, 30 °C, 2 kg test [16, 4:64 to 5:8] |

**Furnace time.** Heating takes 5.1 h, holding 20 h, and cooling at most 600 °C/h [14, 6:64-65] at least 2.6 h. One
cycle therefore takes 28 h or more (*calculated*).

## Material balance

### Basis

- **Oxide composition** (*calculated*): In₂O₃ is 82.71% indium and SnO₂ is 78.77% tin. Atomic masses are from [17].
- **Grinding yield 64.6%** (*calculated* from step 8): (151² − 135²) × 160 / ((155² − 131²) × 165).
- **Scrap recovery 96.9% for indium and 97.9% for tin** (*calculated*). The patent gives about 1.75 kg of In₂O₃ and
  0.19 kg of SnO₂ from 2 kg of scrap with 9.7% SnO₂ [16, 4:64 to 5:8]. Both weights are rounded and purity is not given.
- **ASSUMED**, since no plant data were found:
    - 5% of sintered pieces are rejected and go to scrap recovery
    - 98% of the grinding swarf is collected
    - 0.5% of the mixed powder is lost as dust
    - 1% of the fresh indium is lost between dissolution and calcination.
- Defective pressed pieces are milled and reused inside step 5, so they do not appear.

### Reference case, per kg of finished ITO

**ITO through the plant.** 1.637 kg of powder gives 1.628 kg of sintered pieces, 1.547 kg after rejects and 1.000 kg
after grinding. Scrap is 0.081 kg of rejects and 0.547 kg of swarf.

| Stream | In, kg | Sn, kg |
| --- | ---: | ---: |
| Fresh feed: indium metal; tin in 0.103 kg of SnO₂ | 0.7807 | 0.0813 |
| **Total in** | **0.7807** | **0.0813** |
| Finished ITO | 0.7444 | 0.0788 |
| Lost in dissolution and calcination | 0.0078 | – |
| Dust from powder handling | 0.0061 | 0.0006 |
| Swarf not collected | 0.0081 | 0.0009 |
| Residue of scrap recovery | 0.0142 | 0.0010 |
| **Total out** | **0.7807** | **0.0813** |
| *Internal return, not in the totals* | *0.4453* | *0.0476* |

**Residual: 0.0000 kg for both metals.** (Rounded lines can differ by 0.0001 kg.) It is zero by construction, because
the feed is found from the product and the loss rates. It does not show that a real plant closes.

- **Yield on fresh indium:** 0.7444 / 0.7807 = 95.4% with return, 60.5% without.
- **Returned share:** 37% of the indium in the powder mix.

### Fresh indium with and without scrap return

Each case is balanced again from the product back to the feed. Every residual is zero, by construction.

| Case | Powder, kg | Scrap made, kg | Fresh In, kg | Fresh SnO₂, kg |
| --- | ---: | ---: | ---: | ---: |
| **Reference, rotary with return** | **1.637** | **0.628** | **0.781** | **0.103** |
| Rotary, no return | 1.637 | 0.628 | 1.231 | 0.164 |
| Planar, with return | 1.251 | 0.244 | 0.765 | 0.101 |
| Planar, no return | 1.251 | 0.244 | 0.940 | 0.125 |
| No sintered rejects (ASSUMED) | 1.555 | 0.547 | 0.779 | 0.103 |
| 10% sintered rejects (ASSUMED) | 1.727 | 0.719 | 0.783 | 0.103 |
| Scrap recovery 90% for both metals (ASSUMED) | 1.637 | 0.628 | 0.813 | 0.108 |
| Swarf collection 90% (ASSUMED) | 1.637 | 0.628 | 0.813 | 0.108 |

The planar cases use a grinding yield of 84.6%, from 310 × 260 × 11 mm to 300 × 250 × 10 mm [15, 17:11-28].

With return, the grinding yield changes the fresh metal little, but it sets the size of the scrap loop and with it the
acid, ammonia and nitrate.

### Solder and backing tube

- **Solder.** Six segments weigh 24.6 kg at 7.13 g/cm³. Over 962 mm of length [15, 15:41], a 1.0 mm gap holds 2.96 kg of
  indium and a 0.5 mm gap 1.49 kg. That is **0.120 or 0.060 kg per kg of ITO** (*calculated*). The patent prefers gaps of
  0.5–1.0 mm [15, 12:54-55]. The density of indium, 7.31 g/cm³, is from [18].
- **ASSUMED:** the solder is pure indium and fills the gap; spillage is left out.
- **Total fresh indium** is then 0.84–0.90 kg per kg of ITO in the reference case (*calculated*).
- **Tube.** Titanium in one example [14, 9:27-28]; steel and copper are also possible [15, column 12]. Mass, reuse
  count and debonding are **OPEN**.

### Reagents and salt

*Calculated* per kg of finished ITO from these reactions, for complete conversion and no excess nitric acid:

- In + 4 HNO₃ → In(NO₃)₃ + NO + 2 H₂O, or In + 6 HNO₃ → In(NO₃)₃ + 3 NO₂ + 3 H₂O
- In₂O₃ + 6 HNO₃ → 2 In(NO₃)₃ + 3 H₂O, for the returned scrap (**ASSUMED**; the patent dissolves it by electrolysis)
- In(NO₃)₃ + 3 NH₃ + 3 H₂O → In(OH)₃ + 3 NH₄NO₃

| Item | If only NO forms | If only NO₂ forms |
| --- | ---: | ---: |
| Nitric acid for fresh metal, as HNO₃ | 1.71 kg | 2.57 kg |
| Nitric acid for scrap, as HNO₃ | 0.76 kg | 0.76 kg |
| Nitrogen oxides before absorption | 0.20 kg NO | 0.94 kg NO₂ |
| Ammonia that reacts, as NH₃ | 0.55 kg | 0.55 kg |
| **Ammonium nitrate formed** | **2.59 kg** | **2.59 kg** |

- **Nitrogen check, NO case:** 1.003 kg in (0.549 as acid, 0.454 as ammonia) and 1.003 kg out (0.095 as NO, 0.908 as
  ammonium nitrate).
- **Ammonia charged** at the patent's ratio of 4 [11, 8:12] is 0.74 kg. The extra 0.18 kg stays in the liquor or
  escapes; the split is **OPEN**.
- **Liquor.** At 0.5 mol/L, the indium nitrate solution is about 22 L before ammonia and wash water.
- **Wash water** is **OPEN** for this route. Two examples used 5 L per kg of oxide for the electrolytic route
  [12, Example 1] and 18 kg per kg for the chloride route [13, 8:62-65] (*calculated*).
- **If scrap returns as metal,** its acid demand rises from 3 to at least 4 mol per mol of indium. The reagents for
  making that metal come on top and are **OPEN**.
- **Oxygen, binder and milling media** are **OPEN**.

### Independent checks

- **Pressing to sintering.** The dimensions and densities in [14, 8:54 to 9:8] give 9.52 kg before and 9.65 kg after.
  The 1.4% gain is not physical. Rounded dimensions can explain it, so this example cannot show a sintering loss.
- **Electrolytic oxide.** Four plates of 330 × 260 mm, both sides active, at 15 A/dm² for 6 h carry 6,178 Ah. That
  dissolves 8.82 kg of indium, or 10.67 kg of oxide. The patent reports 10.4 kg, 97.5% of this [12, Example 1].

### Spent targets

Returned targets are outside the boundary, but they may supply much of the feed. The table applies the 96.9% recovery
above to the unused ITO (*calculated*, per kg of ITO sold).

| Target type | Share sputtered | Indium that could be recovered |
| --- | ---: | ---: |
| Rotary | 65%, the wear reached in a test [14, 9:47] | 0.25 kg |
| Planar | 30%, a general figure [19, section 2.2.2] | 0.50 kg |

USGS confirms that spent targets feed new targets, but has no quantity [1, p. 35.1]. If a model uses this indium, count
it once: either as a purchased secondary feed or as a customer's returned metal.

## Indium purity and the #793 product

- **#793 product:** at least 99.99% indium, so up to 100 ppm of impurities.
- **Simple sum** (*calculated*): if all impurities pass through, 100 ppm in the metal and 100 ppm in the tin oxide give
  about 84 ppm in the ITO. That is inside a 99.99% target limit, with 16 ppm left for wear of the milling balls and
  other pick-up.
- **It does not reach the 4N5 oxide powder sold for targets** [3] unless precipitation removes part of the impurities.
- **Patent examples** use 99.99% [20, 5:11] and 99.999% metal [13, 8:37].
- **Decision:** 99.99% metal is a possible screening feed. Whether it is enough is **OPEN**, because no limit for single
  elements in the metal was found.

## Energy

| Item | Value |
| --- | --- |
| Drying, calcination, spray drying | **OPEN** |
| Sintering, a cycle of 28 h or more in an electric furnace | **OPEN** |
| Milling, pressing, grinding, bonding, ventilation | **OPEN** |
| Electrolytic alternative | 0.70 kWh per kg of indium for each volt, at full current efficiency (*calculated*). Cell voltage **OPEN** |

Furnace load, power per cycle and batch rejects are the first data to get.

## Effluent and emissions

| Stream | Per kg of ITO | Treatment |
| --- | --- | --- |
| Ammonium nitrate liquor | 2.59 kg NH₄NO₃, plus surplus ammonia | Must be treated or sold [10, 2:3-5]. Outlet **OPEN** |
| Nitrogen oxides from dissolution | 0.20 kg NO to 0.94 kg NO₂ before absorption | Absorber. Emission **OPEN** |
| Indium in liquor, dust, swarf and residues | 0.036 kg In, from **ASSUMED** loss rates | Filters and settling. Split between air, water and waste **OPEN** |
| Used wheels, milling balls, solder dross, tubes | **OPEN** | **OPEN** |

The electrolytic route avoids most of the nitrate from fresh metal, which is 1.63 kg of the 2.59 kg (*calculated*).

## Hazards

A full hazard assessment has **not** been made.

- **Indium lung disease** is the main concern. It can progress to lung scarring, disability and death, and symptoms have
  been seen as early as one year after first exposure [9, Introduction].
- **Air limits differ widely.** The NIOSH limit is 0.1 mg/m³ as indium, also for its compounds [18]. The
  ACGIH value is 0.0001 mg/m³ for respirable indium, and the Korean limit is 0.01 mg/m³ respirable [8, Introduction].
  Design to the respirable value.
- **Measured exposure.** Workers at the Korean powder plant breathed 0.00093–0.00166 mg/m³ of respirable indium after
  improvements, above the ACGIH value [8, section 3.1 and Discussion].
- **Dustiest tasks.** Sanding, powder transfer in refinery and reclaim, and liquid transfer in the ITO area raised
  respirable exposure at the US plant [9, Results]. Enclose these steps first.
- **Other hazards:** toxic nitrogen oxides from dissolution, ammonia release, pure oxygen in a hot furnace, high-pressure
  pressing. **Ammonium nitrate** is an oxidiser; do not evaporate the liquor without a hazard study.
- **OPEN:** cancer classification and EU hazard classes, which were not checked.

## Library links and overlap

| Need | Library source | Status |
| --- | --- | --- |
| Indium metal | [#793 brief](793-indium-recovery.md); `indium` in `lci/open/metals-alloys.yaml` | The LCI entry is screening level: one climate figure |
| Tin oxide powder | None. [Tin brief (#801)](801-primary-tin.md) and `tin` in `lci/open/consumables-w7.yaml` cover metal | **Missing.** The tin entry is also one climate figure |
| Nitric acid | `nitric-acid-1`, 60% acid | Concept maturity |
| Ammonia | `ammonia-1` | Concept maturity |
| Oxygen | `asu-1` | Screening maturity |
| Ammonium nitrate outlet | `ammonium-nitrate-1` | Concept maturity. Taking this dilute, indium-bearing liquor is not shown |
| Backing tube | `titanium` in `lci/open/consumables-w7.yaml` | Metal only, not a finished tube |
| Pure water | [#815 brief](815-ultrapure-water-semiconductor.md) | Brief only. Water grade needed is **OPEN** |

Registry slugs exist for `nitric-acid`, `ammonia`, `ammonium-nitrate` and `oxygen`. Indium, indium oxide, tin oxide and
ITO have none.

**Overlap.** [Thin-film modules (#1660)](1660-thin-film-pv-modules.md) are a possible user of indium.
[#1346](https://github.com/ChemE-as-Code/process-library/issues/1346) and
[#1235](https://github.com/ChemE-as-Code/process-library/issues/1235) are related topics. This brief ends at the packed
target.

## Before building the process

1. Get measured electricity and load for calcination and sintering.
2. Get plant yields by step: sintered rejects, grinding yield and swarf collection.
3. Choose between the nitrate and electrolytic oxide routes. This needs cell voltage and nitrate purge for the second.
4. Find the outlet for the ammonium nitrate liquor and its indium content.
5. Choose the scrap return route, and get its indium and tin yields above the 2 kg test scale.
6. Set limits for single impurities in indium and tin oxide.
7. Find a source for tin oxide powder.
8. Get solder composition, tube mass and number of reuses.
9. Complete the hazard and emission review.

## Source register

Read on 2026-12-29, in the parts named. Facts are restated in our own words; no text, table or figure is copied.
"No open licence" means that only facts are used and nothing may be redistributed. Patents are used for facts only;
freedom to operate was not assessed.

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | USGS, [Minerals Yearbook 2020, Indium](https://pubs.usgs.gov/myb/vol1/2020/myb1-2020-indium.pdf), advance release | Market, plant capacities, recycling | US government work. Capacities are quoted from a trade letter |
| 2 | Vital Thin Film Materials, [ITO target sheet](https://en.vitalchem.com/wp-content/uploads/2025/12/TF-Sputtering-Targets-Indium-Tin-Oxide-ITO.pdf), one page | Grade | No open licence stated |
| 3 | Indium Corporation, [indium oxide, target grade, form 98737 R4](https://www.indium.com/wp-content/uploads/2025/01/IndiOx®-Indium-Oxide-Type-T-Target-Grade-PDS-98737-R4.pdf), 2020 | Powder grade | No open licence stated. Typical values, not limits |
| 4 | Vital Materials, [indium phosphide sheet](https://en.vitalchem.com/wp-content/uploads/2025/11/Indium-Phosphide-.pdf), one page | Wafer sizes | No open licence stated |
| 5 | Indium Corporation, [indium trichloride](https://web.archive.org/web/2024/https://www.indium.com/products/compounds/indium-compounds/indium-trichloride/), archived page | Purity grades | No open licence stated |
| 6 | Compound Semiconductor, [AkzoNobel expansion](https://compoundsemiconductor.net/article/88198/AkzoNobel_To_Expand_In_Texas_With_Two_Plants_For_LED_Precursors) | Trimethylindium producer | No open licence stated |
| 7 | [US 7,601,661 B2](https://patents.google.com/patent/US7601661B2/en), Mitsui Mining & Smelting, *Indium oxide-tin oxide powder and sputtering target using the same* | Casting, theoretical density | US patent |
| 8 | Kim et al., *Assessment of Occupational Exposure to Indium Dust for Indium-Tin-Oxide Manufacturing Workers*, Biomolecules 11 (2021) 419, [doi:10.3390/biom11030419](https://doi.org/10.3390/biom11030419) | Korean plant, exposure, limits | CC BY |
| 9 | Hawley Blackley et al., *Work Tasks as Determinants of Respirable and Inhalable Indium Exposure among Workers at an Indium–Tin Oxide Production and Reclamation Facility*, [PMC9969414](https://pmc.ncbi.nlm.nih.gov/articles/PMC9969414), [doi:10.1093/annweh/wxz091](https://doi.org/10.1093/annweh/wxz091) | US plant, tasks, lung disease | NIOSH author manuscript, facts only |
| 10 | [US 5,417,816](https://patents.google.com/patent/US5417816A/en), *Process for preparation of indium oxide-tin oxide powder* | Oxide routes, nitrate waste | US patent |
| 11 | [US 5,401,701](https://patents.google.com/patent/US5401701A/en), ITO sintered body, Example 1 | Precipitation and calcination | US patent |
| 12 | [JP 6201915 B2](https://patents.google.com/patent/JP6201915B2/en), Sumitomo Metal Mining, Example 1, machine translation | Electrolytic oxide | No open licence established. No reference value depends on it |
| 13 | [US 7,115,219 B2](https://patents.google.com/patent/US7115219B2/en), ITO powder, Example 1 | Chloride route, wash water, feed purity | US patent |
| 14 | [US 10,865,471 B2](https://patents.google.com/patent/US10865471B2/en), *Cylindrical compact, manufacturing method of cylindrical sputtering target…*, Example 1 | Pressing, sintering, target wear | US patent |
| 15 | [US 10,612,127 B2](https://patents.google.com/patent/US10612127B2/en), *Target material for sputtering and method for manufacturing same* | Grinding dimensions, bonding | US patent |
| 16 | [US 8,003,065 B2](https://patents.google.com/patent/US8003065B2/en), *Method for collection of valuable metal from ITO scrap*, Example 3 | Scrap recovery | US patent |
| 17 | C. Bell and contributors, `chemicals` 1.5.2, [`elements.periodic_table`](https://github.com/CalebBell/chemicals) | Atomic masses | MIT |
| 18 | NIOSH, [Pocket Guide, Indium](https://web.archive.org/web/2023/https://www.cdc.gov/niosh/npg/npgd0341.html), archived page | Exposure limit, density | US government work |
| 19 | Lin et al., *How Can China's Indium Resources Have a Sustainable Future?*, Sustainability 13 (2021) 12042, [doi:10.3390/su132112042](https://doi.org/10.3390/su132112042) | Planar target use | CC BY |
| 20 | [US 6,793,908](https://patents.google.com/patent/US6793908B2/en), *Method for preparing ITO nanometer powders* | Feed purity in an example | US patent |
| 21 | [US 5,660,599](https://patents.google.com/patent/US5660599A/en), *Process for the recycling of spent indium oxide-tin oxide sputtering targets*, Example 5 | Acid-free reuse | US patent |

The Ullmann chapter on [indium](https://doi.org/10.1002/14356007.a14_157) and the
[Kirk-Othmer](https://doi.org/10.1002/0471238961) article are pointers only. No value from them is used.
