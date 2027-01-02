---
stage: design-brief/v1
issue: 1075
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
    document: 1075-magnetic-materials.md
    issue: 1075
    author: claude
  sha256: 781eb03d333993d847af5e4018b170763927304e3f3fd255fa3007bbb03f2fb6
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Choices sets a reference size of 4,000 t/a over 300 days. Product and functional unit
          uses 1 t of finished, unmagnetised segments.
      feeds:
        state: present
        evidence: Mass balance gives 887.9 kg of iron oxide at 99% Fe₂O₃, 138.2 kg of strontium carbonate
          at 98% and 14.3 kg of silica, alumina, cobalt and calcium oxides per tonne.
      product_grade_state:
        state: present
        evidence: Product table defines dry SrFe₁₂O₁₉ arc segments with four additives, 0.400 T remanence,
          321 kA/m intrinsic coercivity and 30.2 kJ/m³. Dimensions are open.
      route:
        state: present
        evidence: Choices selects by-product iron oxide, calcining on site, wet pressing in a field and
          electric sintering. Purchased calcine, dry pressing and mill scale are variants.
      boundary:
        state: present
        evidence: Battery limits runs from wet mixing to inspected ground parts, including sludge recycle.
          Feed production, magnetising, packing and motor assembly are outside.
      assumptions:
        state: present
        evidence: 'Labelled: feed purities, full sludge return, additive basis, regenerated oxide giving
          the patent''s properties, and kiln feed at 35% water.'
      comparison:
        state: present
        evidence: Energy compares 2,160 kWh/t at Tianyuan with 4,125-4,490 at Sinomag, noting their wider
          scope. When the sludge is sold compares feed demand under two plants' loss ratios.
      target:
        state: present
        evidence: Recommendation names a block flow diagram with a stream table for steps 1 to 8 at 4,000
          t/a, closing Fe, Sr, CO₂ and water.
    consistency:
      confirmed: true
      evidence: Recomputed 0.91744 kmol ferrite, both feeds, CO₂ of 40.4 kg, the 329.7 kg recycle, sold-sludge
        cases, ball-wear correction, water balance, milling and sintering heat, 8.3 GJ/t calciner fuel
        and 458 kg fuel CO₂. All agree. Feed links match briefs 1599 (157.49 kg) and 802 (98%, 10,000
        t/a), alumina-1 and lime-1. Zhongke's non-closing record is disclosed and used only as a ratio.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] capacity, 2019 test rates, material and water balances, power, steel balls,
        kiln and grade data; [2] inputs, 1,900 t/a of sold sludge, slurry and part moisture, kiln conditions;
        [4] output, calcine, iron oxide, coal, gas and power for 2017–2019, grades, plant types; [5] 50,000
        t/a; [6] gas-fired rotary calciner and the 3.5 and 1.9 lb per ton limits; [10] strontium carbonate
        data; [13] milling figures. Not read: [3] and [7] (HTTP 429, host rate limit), [9] (HTTP 403),
        [11] and [12] (robots.txt). For [8] only the project page was read. The PASSENGER record page
        carries no claim. Our briefs 1599 and 802 and the two named processes agree with the links.'
    open:
    - A reviewer must accept the patent composition as the reference grade and confirm that calcining
      stays inside the boundary. The brief reserves both decisions.
    - 'A maintainer must decide whether #1075 or #1340 owns the calcine.'
    - 'The brief says that no process folder should follow before its block flow diagram with stream table
      for steps 1 to 8 has been reviewed. Needed: that diagram and its review, or a recorded decision
      to start without it.'
    - 'Unread sources: [3] (HTTP 429, host rate limit) carries the reference composition, additives, firing
      conditions, magnetic properties and the 5.0–6.2 ratio range; [7] (HTTP 429) carries the wet against
      dry pressing argument and the general calcining range; [9] (HTTP 403), [11] and [12] (excluded by
      robots.txt) carry a cross-check and two dust limits. Needed: a person reads them, first Example
      1 and Table 4 of [3], because the product grade rests on it.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Kiln feed solids, metered calciner fuel and electricity by step refine the energy balance.
    - Steel ball make-up, sludge moisture and part geometry can be tracked as streams with the stated
      illustrations.
    - Iron oxide chloride and impurity limits, and the hazard review, belong to specification and HAZOP
      work.
---
# Magnetic materials: sintered strontium ferrite magnet

[Issue #1075](https://github.com/ChemE-as-Code/process-library/issues/1075) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
**Proposed and unreviewed** discovery brief, sources read on 2026-12-29. No process ID is reserved.
Calculation maturity is **not assessed**.

Labels: **ASSUMED** is a screening choice, *calculated* follows from the stated inputs, **OPEN** is
missing. Numbers in brackets refer to the [source register](#source-register). For PDF sources, pages are
counted in the file.

## Decision

Model a **wet-pressed, sintered strontium hexaferrite arc segment for electric motors**, from iron oxide
and strontium carbonate to the ground, washed and inspected part.

- **Why a ferrite.** Rare-earth magnets ([#1636](1636-rare-earth-magnets.md)) and electrical steel
  ([#1637](1637-electrical-steel.md)) already have briefs.
- **Why strontium ferrite and not a soft MnZn core.** Two of its feeds have briefs in the library, and three
  producers publish plant records. Soft ferrites stay with
  [#1340](https://github.com/ChemE-as-Code/process-library/issues/1340).

Five findings matter most:

- **1 t of magnet needs 888 kg of iron oxide and 138 kg of strontium carbonate** and releases 40 kg of
  carbonate CO₂ (*calculated*), if all grinding sludge is recycled.
- **About a quarter of the milled solids goes round again.** One plant returns 330 kg per tonne of magnet
  [1, p. 7]. Another sells its sludge instead [2, pp. 37–38]. This choice moves the feed demand by over 10%.
- **Steel balls may be a hidden iron feed.** One plant buys 30 kg of balls per tonne of magnet [1, p. 6] but
  leaves them out of its balance [1, p. 7]. If they wear into the slurry, the strontium has to be corrected.
- **Fuel CO₂ from calcining is about eleven times the carbonate CO₂** (*calculated*: 458 against 40 kg/t).
- **From purchased calcine onward, one plant uses 2,160 kWh per tonne** (*calculated* from [1, p. 6]). Fine milling takes about 280 kWh
  of it, estimated from the heat in the mill cooling water. The rest is not split.

## Product and functional unit

**Functional unit: 1 t of finished, unmagnetised arc segments**, dry, with the composition and properties below.

| Item | Reference case | Evidence |
|---|---|---|
| Main phase | SrO·6.0 Fe₂O₃, that is SrFe₁₂O₁₉ | [3, col. 3 ll. 20–24] |
| Additives on the calcine | 0.5% SiO₂, 0.15% Al₂O₃, 0.3% CoO, 0.5% CaO | [3, col. 3 ll. 25–29]; "on the calcine" is **ASSUMED** |
| Remanence Br | 0.400 T | 4.00 kG [3, Table 4, Example 1] |
| Coercivity HcB | 297 kA/m | 3.73 kOe, same row |
| Intrinsic coercivity HcJ | 321 kA/m | 4.03 kOe, same row |
| Energy product (BH)max | 30.2 kJ/m³ | 3.80 MGOe, same row |
| Shape | Arc segment for a small motor; dimensions, density and tolerances **OPEN** | Shape as in [1, 2, 4] |

Units: 1 kOe = 79.577 kA/m and 1 MGOe = 7.9577 kJ/m³.

This grade was chosen because one patent example gives composition, firing conditions and properties **as a
matched set**. That example used oxidised magnetite; its mill-scale twin gave 0.414 T and 32.6 kJ/m³
[3, Table 4, Example 2]. That regenerated iron oxide gives the same properties is **ASSUMED**.

Commercial grades reach higher. Sinomag lists wet-pressed grades from 0.390 to 0.470 T [4, p. 100], and the
Tianyuan plant states 0.430–0.450 T, HcJ 380–405 kA/m and 34.0–41.0 kJ/m³ [1, p. 5]. Their
compositions are not disclosed. Sinomag buys cobalt oxide in quantity [4, p. 113], so its feed list is not that of
plain strontium ferrite. Plant data are therefore used here for yields and utilities, not for the recipe.

## Battery limits

| | Included |
|---|---|
| **Inside** | Wet mixing, calcining, crushing, wet milling, dewatering, pressing in a field, sintering, wet grinding, washing, drying, inspection; sludge recycle; dust and water treatment |
| **Upstream, outside** | Iron oxide, strontium carbonate, additives, steel balls, natural gas, electricity |
| **Downstream, outside** | Magnetising, packing, transport, motor assembly, end of life |

- **Machining is inside**, because grinding sets the recycle.
- **Magnetising is outside.** Neither published flow description lists it as a step [1, pp. 15–16; 4, pp. 86–87].
  The field used in pressing aligns the particles and is inside. Magnetising energy is **OPEN**.
- **Inlet:** iron oxide at 99% Fe₂O₃ and strontium carbonate at 98% SrCO₃, both dry (**ASSUMED**; see
  [Feeds](#feeds-and-library-links)).
- **Outlet:** clean, dry segments at the inspection table.

## Demonstrated scale and variants

### Named plants

| Plant | Scale | What it shows |
|---|---|---|
| Sinosteel Anhui Tianyuan, Ma'anshan, China | 4,000 t/year built of 10,000 planned; 12.67 and 13.0 t/d on two test days in 2019 [1, pp. 5 and 33] | Purchased calcine to ground magnets, with material and water balance |
| Zhejiang Zhongke Magnetic, Dongyang, China | 20,000 t/year of motor segments, accepted December 2024 [2, p. 29] | Purchased calcine; sludge sold |
| Anhui Sinomag, Lujiang and other sites | 22,684 t of wet-pressed segments in 2019 [4, p. 106]; 50,000 t/year capacity reported for 2025 [5, p. 10] | Own rotary kilns, some calcine still bought |
| Hoosier Magnetics, Ogdensburg, New York | Tonnage **OPEN** | Ferrite powder only, gas-fired rotary calciner [6, description] |

World capacity for wet-pressed segments was about 430,000 t/year in 2017, as quoted by Sinomag from its trade
association [4, p. 98].

### Choices

| Step | Option | Demonstrated scale | Decision |
|---|---|---|---|
| Pressing | **Wet**, slurry in a field | All three Chinese plants above | **Select.** Gives better alignment than dry pressing [7, col. 10 ll. 43–46] |
| | Dry, from dried and crushed powder, with or without a field | Jiangfen (China) sells dry-pressed segments; its 38,957 t in 2017 mixes several products [4, p. 98]. Dry share **OPEN** | Variant: no slurry to drain, but an added powder drying step [7, col. 10 ll. 51–62] |
| Iron oxide | **By-product oxide of steelworks**, including regenerated pickling acid | Sinomag buys from the oxide companies of Ansteel and Baosteel [4, p. 227]. That these are pickling-acid oxides is **ASSUMED** | **Select** |
| | Mill scale, milled and oxidised at 600–900 °C | Patent examples only [3, col. 2 ll. 32–40]; plant tonnage **OPEN** | Variant: extra kiln and mill step, different impurities |
| | Magnetite ore, milled and oxidised | Patent example only [3, col. 3 ll. 12–19]; plant tonnage **OPEN** | Variant |
| Calcine | **Made on site** | Sinomag; about 19,700 t in 2019 (*calculated* below) | **Select**, so that the balance starts at the carbonate |
| | Purchased | Tianyuan and Zhongke | Second case: start at step 3 |
| Sintering heat | **Electric** | Tianyuan, two 45 m roller kilns [1, p. 17]; Zhongke [2, p. 34] | **Select.** Sinomag says wet-pressed segments need steady temperatures and are mostly fired electrically [4, p. 230] |
| | Coal or gas | Hengdian DMEGC, for loudspeaker and microwave-oven magnets [4, p. 230]; tonnage **OPEN** | Variant |

**Reference size:** 4,000 t/year over 300 days, like the Tianyuan line. The 300 days follow from
4,000 t / 13.33 t/d [1, p. 33].

## Reaction

**SrCO₃ + 6 Fe₂O₃ → SrFe₁₂O₁₉ + CO₂**

| Per tonne of pure SrFe₁₂O₁₉ (*calculated*) | kg |
|---|---:|
| SrCO₃ | 139.0 |
| Fe₂O₃ | 902.4 |
| CO₂ | 41.5 |

In minus out: 1,041.4 − 1,041.5 = 0 within rounding. Molar masses, in kg/kmol, from the atomic masses in [8]:
SrCO₃ 147.629, Fe₂O₃ 159.688, SrFe₁₂O₁₉ 1,061.749, CO₂ 44.010. The patent literature gives molar ratios
Fe₂O₃/SrO of 5.0 to 6.2 [3, col. 1 ll. 14–16].

## Process steps

| No. | Step | Conditions found | Source |
|---:|---|---|---|
| 1 | **Mix and mill** iron oxide and carbonate in water, then thicken in a decanter | Slurry solids **OPEN** | [4, p. 86] |
| 2 | **Calcine** in a rotary kiln fed with slurry, then cool | 1,300 °C for 1 h in the example, on pellets; 1,100–1,350 °C and preferably 0.1–3 h in general | [4, pp. 86–87]; [3, col. 3 ll. 24–25]; [7, col. 9 ll. 2–5] |
| 3 | **Crush and wet mill** with additives and recycle, steel balls | To 0.85 µm in the example; up to 14 h per batch at Zhongke | [3, col. 3 ll. 25–30]; [2, p. 33] |
| 4 | **Dewater** the slurry | To about 35% water at Tianyuan, 36–40% at Zhongke | [1, p. 16]; [2, p. 33] |
| 5 | **Press in a field** | 0.5 t/cm² (49 MPa) and 8 kOe (637 kA/m) in the example; pressed parts hold 19–23% water at Zhongke | [3, col. 3 ll. 30–32]; [2, p. 33] |
| 6 | **Dry and sinter** in air, electric kiln | 1,250 °C for 1 h in the example; about 1,300 °C for 1–3 h at Zhongke | [3, col. 3 ll. 32–34]; [2, p. 34] |
| 7 | **Grind** wet with diamond wheels | Stock removal below | [1, p. 16] |
| 8 | **Wash, dry, inspect** | Ultrasonic washing and electric infrared drying | [1, pp. 8 and 16] |

The example does not say whether its powder was pressed wet or dry. Using its conditions for wet pressing is
**ASSUMED**. The plant text for "35%" does not name the quantity; reading it as water content fits its own water
balance, which gives 31% (*calculated* below). The same patent also states 0.3–0.6 **kg**/cm² as its general pressing
range [3, col. 2 ll. 62–64], a thousandfold below its examples. The examples are used.

A life cycle study describes the same order of steps, with calcining at 1,250 °C for 3 h, pressing at 10 MPa and
sintering at 1,230 °C for 8 h [9, section "Ferrite Thermal Sintering (Conventional)"]. It builds on two Chinese patents, not on a
plant. No value from it enters the balance.

## Mass balance

**Basis: 1,000 kg of finished magnet, dry.** Inputs to the calculation:

- Additives are 1.45% of the calcine (table above). Calcine = 1,000.02 / 1.0145 = 985.73 kg.
- Batching dust to air is 0.087 t per 4,000 t [1, p. 7], or 0.02 kg.
- Impurities in both feeds stay in the solids and do not react (**ASSUMED**). With x kmol of ferrite,
  x × (103.619 + 6 × 159.688 / 0.99 + 0.02 × 147.629 / 0.98) = 985.73, so x = 0.91744 kmol.
- All sludge, broken parts and collected dust return to the mill, as at Tianyuan.
- Kiln dust, wear of balls and wheels, and solids in the waste water are left out. They are **OPEN**.

### Overall

| kg per t of magnet (*calculated*) | In | Out |
|---|---:|---:|
| Iron oxide, 99% Fe₂O₃ | 887.90 | |
| Strontium carbonate, 98% SrCO₃ | 138.20 | |
| SiO₂ 4.93, Al₂O₃ 1.48, CoO 2.96, CaO 4.93 | 14.29 | |
| Finished magnet | | 1,000.00 |
| CO₂ from the carbonate | | 40.38 |
| Batching dust to air | | 0.02 |
| **Total** | **1,040.39** | **1,040.40** |

The difference of 0.01 kg is rounding. The table closes **by construction**, because the feeds are calculated back from the
product. It checks the arithmetic, not the yield. The open residual is the list of streams left out above.

### Iron and strontium

| kg per t of magnet (*calculated*) | Fe | Sr |
|---|---:|---:|
| **In:** iron oxide, 887.90 × 0.99 × 0.69943 | 614.81 | |
| **In:** strontium carbonate, 138.20 × 0.98 × 0.59352 | | 80.38 |
| **Out:** finished magnet | 614.80 | 80.38 |
| **Out:** dust to air | 0.01 | 0.00 |

The dust is taken to have the composition of the magnet (**ASSUMED**). The two factors are the mass fractions of the metal in
Fe₂O₃ and in SrCO₃.

### The recycle

Tianyuan reports for 4,000 t/year [1, p. 7]:

| Returned stream | t/year | kg per t of magnet (*calculated*) |
|---|---:|---:|
| Magnetic sludge from the settling tanks | 1,300 | 325.0 |
| Rejected magnets | 10 | 2.5 |
| Broken pressed parts | 7 | 1.8 |
| Collected dust | 1.649 | 0.4 |
| **Total** | **1,318.649** | **329.7** |

- The mill therefore handles 5,318.7 / 4,000 = **1.33 t of solids per tonne of magnet**.
- The sludge is 1,300 / (4,000 + 10 + 1,300) = **24.5%** of the solids that leave as magnet, reject or sludge. The settling tanks also
  receive water from slurry dewatering [1, p. 17]. So 24.5% is the most that grinding can take, if the
  record is on a dry basis. Its moisture basis is not stated.
- The plant table closes, but its magnet output equals its new solids less dust. It is an accounting
  balance and not a measured yield.

### When the sludge is sold

Zhongke sells its sludge [2, p. 38]. It lists 1,900 t/year of actual sludge [2, p. 37] and 16,000 t/year of actual new solids
(15,716.8 calcine, 155.2 strontium carbonate and 128 other additives) [2, pp. 29–30], a loss of 11.9%.

| Case (*calculated*) | Iron oxide, kg | Strontium carbonate, kg | Carbonate CO₂, kg | Sludge sold, kg |
|---|---:|---:|---:|---:|
| **Base: all sludge recycled** | 888 | 138 | 40.4 | 0 |
| Zhongke loss, 11.9% of new solids | 1,008 | 157 | 45.8 | 135 |
| Tianyuan sludge, but sold | 1,176 | 183 | 53.5 | 325 |
| Fe₂O₃/SrO = 5.0 | 871 | 163 | 47.5 | 0 |
| Fe₂O₃/SrO = 6.2 | 891 | 134 | 39.2 | 0 |
| Strontium carbonate at 95% (**ASSUMED**) | 884 | 142 | 40.2 | 0 |

**The Zhongke record does not close.** It gives an actual output of 20,000 t/year [2, p. 29], but 16,000 t of new
solids less 1,900 t of sludge leaves about 14,100 t. Its actual inputs are exactly 80% of the approved ones, so the
output line may be capacity. The loss above is a ratio of its own inputs. It also assumes a dry sludge figure.

### Steel balls

Tianyuan lists 120 t/year of steel balls [1, p. 6], or 30 kg per tonne. Scrap balls and packaging together are only 1 t/year
[1, p. 22], and the material balance has no line for balls [1, p. 7]. Part of the 120 t may be a first fill. The fate is **OPEN**.

**Illustration, if all 30 kg wore into the slurry as iron and oxidised in the kiln** (**ASSUMED**):

- It forms 30 × 159.688 / 111.690 = 42.9 kg of Fe₂O₃ and takes up 12.9 kg of oxygen.
- With full recycle it all ends in the product. The ratio Fe₂O₃/SrO rises from 6.0 to 6.0 + 0.2686 / 0.91744 =
  **6.3**, just above the range of 5.0–6.2 in [3].
- Holding the ratio at 6.0 takes 0.2686 / 6 × 147.629 / 0.98 = **6.7 kg more strontium carbonate**.

Zhongke adds 9.9 kg of strontium carbonate per tonne of calcine at this stage (*calculated* from [2, p. 29]). That is the same
order, but the source gives no reason for it. A model should track ball wear as a feed.

Tianyuan describes its calcine as 85% Fe₂O₃ and 15% SrO [1, p. 6]. That is a molar ratio of 3.7 (*calculated*), far from a
hexaferrite with 9.8% SrO. It is read as a rounded label and not used.

## Water

Tianyuan gives a daily water balance [1, p. 8]. At 13.33 t/d of magnet:

| Stream | m³/d [1, p. 8] | m³ per t of magnet (*calculated*) |
|---|---:|---:|
| **In:** fresh process water | 21 | 1.58 |
| **Out:** evaporated from mill cooling | 4 | 0.30 |
| **Out:** evaporated in the kiln | 3 | 0.23 |
| **Out:** evaporated in grinding | 2 | 0.15 |
| **Out:** evaporated in part drying | 3 | 0.23 |
| **Out:** treated process waste water to sewer | 9 | 0.68 |
| Internal recycle | 73 | 5.48 |

In and out both total 21 m³/d. Staff use of 4 m³/d is extra. The feed slurry of step 1 is **not** covered, because this plant buys calcine.

**Slurry check** (*calculated*). The mill handles 5,318.7 / 300 = 17.7 t/d of solids. The press feed carries 8 m³/d of water,
so it is 8 / 25.7 = 31% water. The pressed parts carry 3 m³/d, or 3 / 20.7 = 14.5%. Zhongke reports 36–40% and 19–23%
[2, p. 33], so the kiln may have to evaporate more than the base case assumes.

## Energy

### Electricity

| Plant and scope | Arithmetic | kWh per t of magnet (*calculated*) |
|---|---|---:|
| **Tianyuan**, purchased calcine to ground magnet | 8.64 GWh / 4,000 t [1, p. 6] | **2,160** |
| Tianyuan, approved design | 26.6 GWh / 10,000 t [1, p. 6] | 2,660 |
| Sinomag, whole company, 2017 | 95.418 GWh / 21,253 t [4, pp. 106 and 113] | 4,490 |
| Sinomag, whole company, 2018 | 101.349 GWh / 24,572 t | 4,125 |
| Sinomag, whole company, 2019 | 100.263 GWh / 22,684 t | 4,420 |

- **Use 2,160 kWh/t for the plant from fine milling to the finished part** (steps 3 to 8, without crushing kiln clinker). Tianyuan buys its
  calcine already ground to 5 µm [1, p. 6]. Whether the figure is metered or estimated for full load is not stated.
- The Sinomag figures also cover its own calcine, commutators and other sites. They are a comparison and
  not a bound.
- Electricity for steps 1 and 2 (mixing, kiln drive, fans) is **OPEN**.
- No record meters the mill or the kiln separately. Milling is estimated below; the split of the rest over pressing, sintering and
  grinding is **OPEN**.

### Milling electricity

**Use 280 kWh per tonne of magnet for fine wet milling, or 210 kWh per tonne of milled solids** (*calculated* from **ASSUMED** and plant inputs).
It covers 5 µm calcine and recycle to press slurry. It is part of the 2,160 kWh and must not be added to it.

No open source gives metered electricity for milling ferrite. The Tianyuan equipment list names six mills but no motor power
[1, p. 9]. Its water balance offers another way: nearly all shaft power of a mill turns into heat, and that heat leaves with the cooling water and the slurry.

| Step (*calculated*, per t of magnet) | Arithmetic | kWh |
|---|---|---:|
| Heat removed by evaporating mill cooling water | 4 m³/d / 13.33 t/d = 300 kg [1, p. 8]; × 2,430 kJ/kg at 30 °C [8] = 729 MJ | 202 |
| Heat carried off by the slurry | (1,330 kg × 0.652 + 1,125 kg × 4.18) kJ/K × 30 K = 167 MJ | 46 |
| Shaft power | Sum | 249 |
| **Electricity** | 249 / 0.90 | **277** |
| Per tonne of milled solids | 277 / 1.33 | 208 |

- **ASSUMED:** all 4 m³/d evaporates in the cooling tower of the mills, at 30 °C; the slurry warms by 30 K; motor and drive efficiency is 90%.
- The slurry holds 15 m³/d of water [1, p. 8], or 1,125 kg per tonne. The solids take the heat capacity of hematite at 25 °C,
  104.05 / 159.69 = 0.652 kJ/(kg K) [10, p. 198].
- The water figure is a whole number. Values of 3.5 and 4.5 m³/d would give 248 and 305 kWh.
- **Neither end is a bound.** Heat lost from the shell or taken up by the tower air would raise the result. Leaks, or other equipment on the same cooling loop, would lower it.

**Cross-check with other minerals.** A study of stirred mills cites 300 kWh/t for grinding calcium carbonate from 6.8 to 1.8 µm (attributed there to Yang et al., 2017, not read
here). Its own laboratory tests on copper ore needed 1,025–1,500 kWh/t to reach about 1 µm [13, "Introduction" and
"Effect of initial feed size and ore characteristics"]. On 1.33 t of solids that is 400 and 1,360–2,000 kWh per tonne of magnet (*calculated*). The minerals, feed sizes and mills differ, and the
ferrite size of about 0.85 µm is an average and not an 80% passing size. **Use 400 kWh/t as the sensitivity case.** The laboratory values are not
used: they show that this estimate may be too low, and that only a metered mill can settle it.

**Still OPEN:** crushing and coarse milling of kiln clinker to 5 µm, and wet milling of the raw mix in step 1. Both are inside the
boundary, outside the 2,160 kWh and not covered by the 280 kWh.

**What sintering needs at least in useful heat** (*calculated*), without heat recovery:

- Solids: 1,327.5 kg (magnet, sludge and rejects) from 25 to 1,250 °C. Hematite data stand in for ferrite (**ASSUMED**):
  114.68 J/(mol K) × 1,523.15 K / 159.69 g/mol = 1,094 kJ/kg, interpolated in [10, p. 198]. This gives 1,452 MJ.
- Water: 225 kg × (4.18 × 75 + 2,256.5) kJ/kg = 578 MJ, with evaporation at 100 °C and 1 atm [8].
- **Total 2,030 MJ or 564 kWh, 26% of the 2,160 kWh.** Milling takes about 280 kWh, or 13%. Kiln losses, kiln furniture, pressing, grinding,
  part drying and services share the other 1,320 kWh or so.
- With the 21% water of the Zhongke parts, the water is 353 kg and the total rises to 655 kWh.

### Calciner fuel

No open source gives kiln fuel per tonne of calcine. It can be estimated from the Sinomag purchases [4, pp. 106, 113 and 226–227]:

| | 2017 | 2018 | 2019 | Sum |
|---|---:|---:|---:|---:|
| Segments made, t | 21,253 | 24,572 | 22,684 | 68,509 |
| Calcine bought, t | 8,293 | 6,380 | 2,847 | 17,520 |
| Calcine made, t (*calculated*) | 12,855 | 18,070 | 19,723 | 50,648 |
| Coal, t | 5,870 | 4,442 | 0 | 10,312 |
| Natural gas, 1,000 m³ | 0 | 957 | 4,681 | 5,638 |
| Fuel, GJ per t of calcine (*calculated*) | 9.6 | 7.1 | 8.5 | **8.3** |

- Calcine made = segments × 3,980.087 / 4,000 (the Tianyuan ratio, **ASSUMED** to hold here) − calcine bought. Changes in stock are ignored.
- Net heating values of 21 GJ/t for coal and 36 MJ/m³ for gas are **ASSUMED**, and so is that all this fuel went to
  the rotary kilns. The flow description supports it: the rotary kiln has a combustion system, and the segments are fired in
  electric kilns [4, pp. 86–87].
- **Check on iron.** Making 50,648 t of calcine takes 46,200 t of iron oxide at 99% (pure ferrite, *calculated*). Sinomag bought 43,216 t in the three
  years [4, pp. 226–227], 94% of that. The estimate of own calcine is therefore plausible.

**Base case: 8.3 GJ/t of calcine, or 8.16 GJ/t of magnet.** The yearly values of 7.1 to 9.6 are a spread, not a confidence range.

**Useful heat** (*calculated*, per tonne of magnet):

| Item | Arithmetic | MJ |
|---|---|---:|
| Splitting the carbonate | 0.91744 kmol × 233.9 MJ/kmol | 215 |
| Heating 985.7 kg of solids to 1,300 °C | 115.71 × 1,573.15 / 159.69 = 1,140 kJ/kg | 1,124 |
| Heating and evaporating 553 kg of slurry water | 552.5 × 2,570 kJ/kg | 1,420 |
| **Total** | | **2,758** |

- Heats of formation at 25 °C, in kJ/mol: SrCO₃ −1,218.7 [10, p. 280], SrO −591.3 [10, p. 226], CO₂ −393.5 [10, p. 187]. The
  heat of forming the ferrite from SrO and Fe₂O₃ is **OPEN** and set to zero.
- Feed water at 35% of the slurry is **ASSUMED**: (887.9 + 138.2) × 0.35 / 0.65 = 552.5 kg.
- The total is 34% of the fuel. At this **ASSUMED** water content, half of the useful heat goes into water, so the solids content of the kiln feed is the first
  figure to ask a plant for.

## Direct CO₂

| Source | kg per t of magnet (*calculated*) | Evidence |
|---|---:|---|
| Strontium carbonate | **40** | Mass balance above |
| Calciner fuel, as natural gas | **458** | 8.16 GJ × 56.1 kg/GJ; factor **ASSUMED** |
| **Direct total** | **498** | |

At 7.1 and 9.6 GJ per tonne of calcine the fuel CO₂ is 393 and 531 kg. Electricity adds an indirect share that depends on the grid.
A dataset must carry the carbonate CO₂ and the fuel CO₂ as separate flows.

## Wastes, emissions and hazards

**Hazards are not assessed.** Points for the review:

- **Sludge.** Recycled in the base case. Zhongke sends it to other companies for reuse [2, p. 38]. Contamination by grinding wheels is **OPEN**.
- **Oily waste water** from mould release. Tianyuan treats it by flotation and sends 5 t/year of oily scum to hazardous waste
  disposal [1, pp. 18 and 22], or 1.25 kg per tonne of magnet.
- **Kiln gas.** The New York permit limits the Hoosier calciner to 3.5 lb of CO and 1.9 lb of NOx per short ton of
  clinker [6, conditions 1-22 and 1-23]. That is 1.75 and 0.95 kg/t, or 1.7 and 0.9 kg per tonne of magnet here. These are limits and not
  measured emissions. Its controls are a cyclone, packed scrubber, mist eliminator and fabric filter [6, item 24.1].
- **Chloride.** Oxide from pickling acid can hold chloride. Brief [#1599](1599-pickling-acid-regeneration.md) cites at most 0.5% Cl for
  one old plant. If all of it left as HCl (**ASSUMED**), that would be 887.9 × 0.005 × 36.46 / 35.45 = 4.6 kg of HCl per tonne of magnet. The chloride limit
  of a ferrite maker is **OPEN**.
- **Sulfur** in the strontium carbonate would raise a similar question. Its content is **OPEN**.
- **Dust.** The US workplace limits are 50 µg/m³ for respirable crystalline silica [11] and 0.1 mg/m³ for cobalt [12, Table Z-1]. Both matter where the
  additives are weighed. Whether the SiO₂ is crystalline is **OPEN**.
- **Other topics:** hot kilns, hydraulic presses, noise from ball mills, calcium oxide with water, and electrical safety. Sinomag
  reports a fatal electric shock at one site in 2019 [4, p. 133].

## Feeds and library links

| Feed or interface | Library entry | What to agree |
|---|---|---|
| Iron oxide, 888 kg | [Pickling acid regeneration, #1599](1599-pickling-acid-regeneration.md): 157.49 kg of Fe₂O₃ per t of its reference liquor | 1 t of magnet takes the oxide of 5.6 t of liquor (*calculated*: 879 / 157.49). Agree Cl, SiO₂, Mn, particle size and moisture |
| | [Iron compounds, #1053](1053-iron-compounds.md) | Copperas route; not a feed here |
| | `iron-oxide-pigment-red-from-copperas` in `lci/open` | Pigment by another route. Do not use it as a stand-in without a note |
| Strontium carbonate, 138 kg | [Celestite and strontium carbonate, #802](802-strontium.md): same 98% grade | 4,000 t/year of magnet takes 553 t/year, 5.5% of the 10,000 t/year plant there. Ba, S and particle size are **OPEN** in both briefs |
| | `strontium-carbonate` in `lci/open`, 3.2 kg CO₂e/kg | A screening value of 442 kg CO₂e per tonne of magnet (*calculated*), about the size of the calciner fuel |
| Alumina, 1.48 kg Al₂O₃ | [`alumina-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alumina-1/DESIGN.md) | **Conditional link.** Smelter grade: 99.0% Al₂O₃, 0.40% Na₂O, 0.60% loss on ignition (its D-002). Take 1.49 kg; it brings 6 g of Na₂O. Needs milling to a fine powder, which that process does not do. The sodium limit of the ferrite is **OPEN** |
| Calcium oxide, 4.93 kg CaO | [`lime-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lime-1/DESIGN.md) | **Conditional link.** Commercial quicklime at 93.6% CaO, with 1.6% MgO, 1.5% CO₂ and other stone oxides. Link by CaO content: 4.93 / 0.936 = 5.27 kg. It is crushed and screened, not a fine powder. It heats up and turns to hydroxide in the wet mill. The MgO limit is **OPEN** |
| | Calcium carbonate instead | Used by [7, col. 10 ll. 20–27]. 8.8 kg gives the same CaO and adds 3.9 kg of carbonate CO₂ (*calculated*). A different feed from `lime-1` |
| Silica, 4.93 kg SiO₂ | **No process folder.** `silica-quartz-quarrying-crushing` and `silica-precipitated-water-glass-sulfuric-acid` in `lci/open` | Screening data only. Crushed sand is far too coarse. Precipitated silica is nearer in fineness, but its purity is not stated. The grade used by the plants is **OPEN** |
| Cobalt oxide, 2.96 kg CoO | **No process folder.** `cobalt-oxide` in `lci/open`; brief [#776](776-cobalt-refining.md) ends at cobalt sulfate | The entry is for CoO and leaves out the oxidation step. At its 6.528 kg CO₂e/kg the feed adds 19 kg CO₂e per tonne of magnet (*calculated*). Purity is **OPEN** |
| Steel balls, up to 30 kg | **No producer.** `iron-steel-1` ends at crude steel slabs; `steel-casting` in `lci/open` is a generic stand-in | Alloy, hardness and chromium content **OPEN**. Chromium and manganese would enter the magnet with the wear |
| Diamond grinding wheels | **No producer.** [#778](778-industrial-diamond.md) covers the grit only; [#1413](1413-bonded-coated-abrasives.md) starts with a vitrified alumina wheel | Consumption **OPEN** |
| Mould release emulsion, 0.25 kg | **No producer found** | 1 t per 4,000 t [1, p. 6]; composition **OPEN** |
| Filter cloth for pressing, about 5 kg | **No producer.** `nonwoven-polypropylene` in `lci/open` is a possible stand-in | 80 t per 16,000 t of new solids at Zhongke [2, pp. 29–30]; the fibre is **OPEN**. It leaves as waste and is outside the balance above |
| Natural gas, 8.16 GJ | [`natural-gas-processing-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1), or `natural-gas-supply` in `lci/open` | About 227 m³ at the **ASSUMED** 36 MJ/m³. Use the supply entry, which fits a pipeline customer |
| Electricity and fresh water | `electricity-mv` and `water-tap` in `lci/open` | 2,160 kWh plus the open steps; 1.58 m³ plus the kiln feed slurry. Choose the grid by site |
| Press and sinter steps | [Rare-earth magnets, #1636](1636-rare-earth-magnets.md) | Shared: alignment, part geometry, grinding loss. Different: ferrite is milled in water and sintered in air, so it needs no inert gas |
| Ferrite powder | [Ferrites, #1340](https://github.com/ChemE-as-Code/process-library/issues/1340) and the powder gap in [#1045](1045-information-storage-materials.md) | Steps 1 to 3 could be shared. Agree which issue owns the calcine |

**Feeds without a process folder in the library:** iron oxide of ferrite grade, strontium carbonate, silica, cobalt oxide, steel balls, diamond wheels, mould
release and filter cloth. The first two have briefs. Silica and cobalt oxide have screening entries in `lci/open`. Balls and cloth have only a
possible stand-in, and wheels and mould release have nothing usable. No entry above is confirmed as ferrite grade.

`coverage.yaml` has no entry for ferrites or magnets, and no library process consumes ferrite magnets today.

**Allocation.** With sludge recycled there is one product. If sludge is sold, treat it as a separate outlet and follow
[system model section 2](../system-model.md#2-multi-functionality). Its price is **OPEN**. Calcine sold as powder is an intermediate
product, so give steps 1 and 2 their own dataset.

## Open points

1. **Kiln feed:** solids content and metered fuel per tonne of calcine. The 8.3 GJ/t comes from company purchases.
2. **Metered electricity per step.** For fine milling, a meter reading with feed and product size, to replace the 280 kWh/t estimate. For
   sintering, pressing and grinding, the split of the rest. For clinker milling and steps 1 and 2, any figure.
3. **Steel balls:** yearly make-up without the first fill, and the share that ends in the product.
4. **Sludge:** dry mass, share from grinding, and the part geometry that sets it.
5. **Recipe of a current commercial grade**, with lanthanum and cobalt if used, matched to its properties.
6. **Iron oxide specification** of a ferrite maker for Cl, SiO₂, Mn and particle size.
7. **Dry pressing and mill scale:** a named plant with tonnage for each.
8. **Kiln dust and strontium in waste water.**
9. **Magnetising:** where it happens and its energy.

## Recommendation

**Keep P3, and call it ready for a block flow diagram.** The route runs at large scale, the feeds link to two briefs, and one plant
gives matched material, water and electricity data. Two things hold it back: no library process uses the product yet, and calciner fuel and power
per step are estimates or open. Raise the priority if an electric motor or appliance process is added.

**Next bounded deliverable:** a block flow diagram with a stream table for steps 1 to 8 at 4,000 t/year. It closes Fe, Sr, CO₂ and water and shows the
sludge loop and ball wear as streams. No process folder before that is reviewed.

**Decisions for the reviewer:** accept the patent composition as the reference grade, keep calcining inside the boundary, and decide whether this
issue or #1340 owns the calcine.

## Source register

Only facts and numbers are restated, in our own form. No text, table or figure was copied. Citing a patent implies no freedom to operate. The
Chinese texts were read in the original.

| No. | Source | Read | Reuse terms |
|---:|---|---|---|
| 1 | Sinosteel Anhui Tianyuan Technology (2019), [environmental acceptance report for the 10,000 t/year ferrite magnet project, stage 1](https://www.ty-magnet.com/uploadfiles/211.149.255.8/webid687/uploadfile/201912/21115765431513.pdf), in Chinese | pp. 5–9, 15–18, 22, 33; pp. 6–8 on page images | No open licence found. Facts only |
| 2 | Zhejiang Zhongke Magnetic Industry (October 2025), [environmental impact report for a later project, section on the existing plant](https://zjjcmspublic.oss-cn-hangzhou-zwynet-d01-a.internet.cloud.zj.gov.cn/jcms_files/jcms1/web3557/site/attach/0/65a2833494ce441e958cee0be3ee58e5.pdf), in Chinese | pp. 29–30, 33–34, 37–38 | No open licence found. Facts only |
| 3 | Okumori and Terada (1991), [US 5,061,412](https://patents.google.com/patent/US5061412A/en), Process for producing a magnet of strontium ferrite having high performance | In full, on page images | US patent |
| 4 | Anhui Sinomag Technology (May 2020), [listing prospectus](http://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESZ_STOCK/2020/2020-5/2020-05-12/6270299.PDF), in Chinese | pp. 86–87, 95, 98, 100, 104, 106, 112–113, 132–133, 226–227, 230 | No open licence found. Facts only |
| 5 | Anhui Sinomag Technology (April 2026), [annual report 2025](http://notice.10jqka.com.cn/api/pdf/d31418b31dbae8b7.pdf), in Chinese | p. 10 | No open licence found. Capacity only |
| 6 | New York State Department of Environmental Conservation (2025), [air permit 6-4012-00013/02002, Hoosier Magnetics, Renewal 1, Mod 1](https://extapps.dec.ny.gov/data/dar/afs/permits/640120001302002_r1_1.pdf) | Description; items 17.2 and 24.1; conditions 1-22 and 1-23 | State government record, terms not checked. Facts only |
| 7 | [US 8,512,590 B2](https://patents.google.com/patent/US8512590B2/en), Rotating machine, bonded magnet, magnet roll, and method for producing sintered ferrite magnet, 2013 | Cols. 8–10; cols. 9–10 on the page image | US patent. General ranges only; its own magnets contain lanthanum and cobalt |
| 8 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals) by C. Bell and contributors: `elements.periodic_table` for atomic masses; `iapws` (IAPWS-95) for the latent heat of water, 2,256.5 kJ/kg at 1 atm and 2,430 kJ/kg at 30 °C | Package data; the underlying IAPWS release was not read | MIT |
| 9 | Amato et al. (2023), [Life Cycle Assessment of Rare Earth Elements-Free Permanent Magnet Alternatives](https://doi.org/10.1021/acssuschemeng.3c02984), ACS Sustainable Chemistry & Engineering | Article, not its supporting information | CC BY 4.0. **Check only**; its background data come from a commercial database and are not used |
| 10 | Robie and Hemingway (1995), [Thermodynamic Properties of Minerals and Related Substances, USGS Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf) | pp. 187, 198, 226, 280 | US Government work |
| 11 | [29 CFR 1910.1053](https://www.ecfr.gov/current/title-29/section-1910.1053), respirable crystalline silica | Paragraph (c) | US Government work |
| 12 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Table Z-1, cobalt entry | US Government work |
| 13 | Elbendari and Ibrahim (2025), [Optimizing key parameters for grinding energy efficiency and modeling of particle size distribution in a stirred ball mill](https://doi.org/10.1038/s41598-025-87229-8), Scientific Reports 15, 3374 | Introduction, results and conclusion | CC BY 4.0. **Check only**, other minerals |
| 14 | Ullmann's, [Magnetic Materials](https://doi.org/10.1002/14356007.a16_001) | Not read here, scope note in #1075 only | Licensed. Discovery pointer, no data used |

The supplier page named in #1075 was not read and is not used. A European project report on ferrite magnets
([PASSENGER D4.3](https://zenodo.org/records/12188980)) could not be downloaded; it may hold process data and is worth reading first.
