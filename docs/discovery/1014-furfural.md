---
stage: design-brief/v1
issue: 1014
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
    document: 1014-furfural.md
    issue: 1014
    author: claude
  sha256: dd52912e1106e50f12fa56dee0ee049d441ea7494a72aac1a1d75b23dd1811a3
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and basis takes 1,000 kg of product and an assumed 20,000 t/a over 5,426 h/a,
          or 3.7 t/h, near the Sezela output of 19,500 t/a.
      feeds:
        state: present
        evidence: Mass balance gives 19.3 t of wet bagasse at 50% water with 23.75% pentosan (dry), 32.8
          t of reactor steam and 4.5 t of stripping steam per tonne.
      product_grade_state:
        state: present
        evidence: Product and basis sets at least 99.0% furfural, at most 0.2 wt% water and 20 meq/L acidity,
          held in the storage tank.
      route:
        state: present
        evidence: Routes table takes the continuous Rosenlew type column with live steam and no added
          acid as reference, with batch routes as variants.
      boundary:
        state: present
        evidence: Boundary runs from bagasse screening to product tanks and effluent clarification, with
          a table of crossing streams. Mill boilers, diacetyl and furfuryl alcohol are out.
      assumptions:
        state: present
        evidence: Yield basis assumes 59.5% of the theoretical limit by reinterpreting a printed figure.
          Residue moisture, full acetyl release and humin formation are also labelled assumed.
      comparison:
        state: present
        evidence: Checks compares the case with Sezela and an older bagasse case, for example 37.2 against
          35 t of steam per tonne and 1.1 against 1.5% acetic acid in effluent.
      target:
        state: present
        evidence: Open points ends with a block flow diagram and balanced stream table for reactor, waste
          heat boilers, drier and azeotrope column, closing heat and mass.
    consistency:
      confirmed: true
      evidence: Recomputed pentosan, bagasse, acid, residue, the 56,513 kg totals, operating hours, the
        fuel account (net -129.5 GJ), the drying cases and six sensitivity rows; all agree. Stripping
        steam is listed as an input although the waste heat boilers lie inside; this reads as their make-up
        water, so the scope is unaffected.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] and [4] grades; [5] Sappi capacity, steam and hazard data; [6] Rosenlew
        reactor, 10 bar and 265 °C steam, and the printed 0.595 kg per kg xylan and 30 kg steam per kg
        solids that the brief reinterprets; [7], [8] and [10] scales; [12] yields below 60 % and 30 to
        50 t of steam; [14] older bagasse case; [15] 34 t/t and 95 %; [16] steam ratio 1.7, Sezela residue
        and the acid remark. [9] supports furfural sales without tonnage. Not read: [2] and [3] (host
        not reachable), [11] (HTTP 403), [18] (robots.txt; the heating value agrees with our ethanol process).
        [13] was read without its composition table. For [17] only the project page was read.'
    open:
    - 'The selected yield (59.5% of the limit) is a reinterpretation of a source that literally gives
      82%, which moves bagasse from 19.3 to 14.0 t/t. The brief makes its next deliverable conditional
      on points 1 to 4 (returned steam, yield and residue data, yield basis, acid use) being settled or
      accepted as ASSUMED by a reviewer. Needed: that decision.'
    - 'Unread sources: [2] and [3] (host not reachable) carry the whole Sezela plant structure, the 19,500
      t/a output, season, mill steam and effluent; the composition table of [13] was missing from the
      text obtained and carries the 23.75 % pentosan feed; [11] (HTTP 403) carries the typical 50 % industrial
      yield; [18] (excluded by robots.txt) carries the bagasse heating value. Needed: a person reads these,
      first the two mill documents and Table 3 of [13].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Drier duty, low-pressure steam credit and power from an operating plant.
    - 'One furfural grade shared with #1603 (at most 0.1 wt% water) and #1013.'
    - Effluent treatment, vent emissions and exposure limits.
---
# Furfural from sugarcane bagasse at a sugar mill

[Issue #1014](https://github.com/ChemE-as-Code/process-library/issues/1014) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a furfural plant attached to a sugar mill, with a continuous steam-stripped bagasse reactor.**
The Sezela mill in South Africa is the model. One tonne of furfural takes about **19.3 t of wet bagasse** and **33 t of
reactor steam**. About **15.7 t of wet residue** leaves the reactors, of which 7.9 t is dry matter. Sezela dries the
residue before it returns to the mill boilers, so **the mass that reaches the boilers is lower and still OPEN**.

**Bagasse is not a free feed.** As it leaves the reactors, the residue holds about 82% of the fuel value of the bagasse, but raising the reactor
steam uses most of that. The plant also gives low-pressure steam back. An older generic case lists 7.5 t per tonne of
furfural [14, Table 3], which would offset only about a sixth of the mill's net fuel loss. The value for Sezela or a
modern plant is the main open point.

Numbers in brackets refer to the [source register](#source-register). Page numbers are those of the PDF file unless
"printed" is stated. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we
could not source. Tonnes are metric. "Wet" bagasse holds 50% water.

## Product and basis

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Furfural, CAS 98-01-1: at least 99.0% furfural, at most 0.2 wt% water, 0.50 wt% residue, 20 meq/L acidity | A supplier's delivery specification [1, p. 2] |
| Composition used here | 99.0% furfural, 0.2% water, 0.8% other organics | **ASSUMED**, at the limits of the grade |
| **Functional unit** | **1,000 kg of product (990 kg furfural) in the storage tank at the plant gate** | Packaging not included |
| Capacity | 20,000 t/a | **ASSUMED**, close to the 19,500 t/a stated for Sezela [2, p. 7] |
| Operating time | 5,426 h/a, so 3.7 t/h | *Calculated*: 38 weeks at 85% time efficiency, the mill's season [3, p. 1] |
| Location | KwaZulu-Natal, South Africa | The reference mill |

Other suppliers sell a 98.5% grade [4]. The planned Sappi plant aims at 99.6% [5, p. 56].

## What the Sezela documents show

Two documents from the mill were read. They fix the plant structure, but not its flows.

1. Part of the mill's bagasse goes to the furfural plant. Rotary screens split it. **The coarse part goes to the
   reactors and the fines go back to the mill** as fuel [2, p. 15].
2. Steam from the mill pressurises several reactors. Furfural leaves with the vapour, and the spent bagasse leaves at the
   base [2, p. 15].
3. Scrubbers remove fine particles and waxes from the vapour. **Waste heat boilers then partly condense it and raise
   low-pressure steam** for the distillation, the residue drier and the sugar mill [2, p. 16].
4. The residue passes a drier and is **returned to the mill boilers** [2, pp. 13 and 15]. Excess residue is stored.
5. The azeotrope column takes the condensate to 16.5–17.5% furfural. A light solvent cut goes to a diacetyl plant
   [2, p. 16].
6. The column effluent is mainly water with 1.5% acetic acid, at a COD of about 18,000 ppm. It is cooled and clarified,
   then goes to the sea under a licence or to a pilot membrane bioreactor [3, p. 5].

The mill crushes 1.95 to 2.05 Mt of cane a year [3, p. 1; 2, p. 7] and raises about 330 t/h of steam in four boilers
[3, p. 2]. It also burns 35,000 to 40,000 t of coal per season [3, p. 2; 2, p. 14]. **OPEN:** bagasse to the reactors,
fines, residue, steam in and out, and whether any acid is added.

## Routes and demonstrated scale

| Route and feed | Demonstrated scale | Decision |
| --- | --- | --- |
| **A. Continuous column, live steam, no added acid (Rosenlew); bagasse** | Sezela: 19,500 t/a [2, p. 7]. The reactor type is given by [6, printed p. 624] | **Reference** |
| B. Batch digesters (Quaker Oats type); bagasse | Central Romana, Dominican Republic: 90 million lb/a after the 1973 expansion [7], about 40,800 t/a. It made 25,845 t in 2024–25 [8] | Comparison case. Larger, but no operating data found |
| C. Batch digesters (Chinese type); corncobs | Many small plants, up to two thirds of the market in 2013 [6, printed p. 624]. Size per plant **OPEN** | Second variant. Largest by volume, but not integrated with a mill |
| D. Pulp mill liquor | Lenzing sells furfural from its pulp and fibre biorefinery [9]; tonnage **OPEN**. Sappi Saiccor: pilot run, 40,000 t/a proposed in 2023 [5, p. 56], reported as 25,000 t/a in 2025 [10] | Not selected. Belongs with [dissolving pulp](898-dissolving-wood-pulp.md) |
| E. Quebracho extraction residue, acid hydrolysis | Silvateam, Argentina [4]; capacity **OPEN** | Not selected |
| F. Two liquid phases, solid catalyst; wood hydrolysate | Laboratory flow reactor only [11] | Not selected |

**Why A.** It is an operating plant with public documents, it matches the evidence in the issue, and it needs no acid.
An open paper models the same process at 21,000 t/a [6, printed pp. 627–628]. Route C would be the better choice for a
dataset that stands for world production.

**Route D uses far less steam.** *Calculated* from the Sappi report [5, pp. 64–65]: 96,200 t CO₂/a ÷ 0.37 t CO₂ per t
steam = 260,000 t steam/a, or 6.5 t per t of furfural at 40,000 t/a,
if all of that steam serves the furfural plant. The coal rate (5.2 t/h × 6.8 t steam per t) gives
35.4 t/h, so the plant runs about 7,350 h/a. Its 2 MW of power is then about 370 kWh/t. These are design values, and
the feed there is already a sugar liquor.

## Boundary

**Inside:** bagasse screening, reactors, vapour scrubbing, waste heat boilers, residue drier, azeotrope column, light ends
column, decanter, drying column, product tanks, effluent cooling and clarification.

**Outside, but linked:** cane milling, the mill's boilers and turbines, final effluent treatment, the diacetyl plant,
furfuryl alcohol.

| Stream crossing the boundary | Direction | Partner |
| --- | --- | --- |
| Bagasse, all sizes | In | Sugar mill |
| Fines | Out | Mill boilers |
| Reactor steam, power, make-up water | In | Mill |
| Low-pressure steam | Out | Mill |
| Residue, after the drier | Out | Mill boilers. Dry mass 7.9 t per t; moisture **OPEN** |
| Furfural | Out | Market or furfuryl alcohol plant |
| Light ends | Out | Diacetyl plant or fuel |
| Acidic effluent | Out | Treatment |

## Yield basis

```text
Pentosan  C5H8O4 → C5H4O2 (furfural) + 2 H2O      132.115 → 96.084 + 36.030 kg/kmol
Limit     96.084 / 132.115 = 0.7273 kg furfural per kg pentosan
```

**Selected yield: 59.5% of this limit, or 0.433 kg per kg pentosan. ASSUMED**, because it rests on our reading of a
number that we think is printed on the wrong basis.

Reference [6, Table 1, printed p. 627] gives 0.595 kg furfural per kg *xylan*, from a book by Zeitsch that we did not
read. Taken literally, this is 82% of the limit. We read it as a share of the limit instead, for three reasons:

- A patent on a later furfural process says that industrial reactors, Rosenlew's included, do not exceed 60% [12, col. 1, ll. 17–23].
- The same table gives 0.489 kg acetic acid per kg furfural, or 484 kg per tonne of product. At 82%, the bagasse of [13]
  holds acetyl groups for only 314 kg. Other reactions could add some acid, but we found no figure for them.
- The older bagasse case lists 550 kg acetic acid from 12.5 t of dry bagasse [14, Table 3], close to the 560 kg that full
  acetyl release would give (*calculated*). At that rate, 484 kg needs about 11 t of dry bagasse, while a yield of 82% would
  use only 7.0 t.

| Evidence for yield | Share of the limit |
| --- | ---: |
| Rosenlew process [6], as printed | 82% |
| **Rosenlew process [6], as we read it** | **59.5%** |
| Present industrial processes in general [11, Introduction] | about 50% |
| Older bagasse case: 12.5 t dry bagasse per t [14, Table 3] | 46%, *calculated* |
| South African project note: 34 t bagasse per t [15, p. 6] | 34%, *calculated*, if at 50% water |
| Laboratory, bagasse, no acid, 170–200 °C [16, p. 100] | 14–31% |

The calculated rows use the pentosan content below. **The selected yield is at the high end.** A plant value is **OPEN**.

## Mass balance per tonne

**Feed composition**, dry basis: 21.85% xylan and 1.90% arabinan, so 23.75% pentosan, with 3.21% acetyl. These are mean
values for a reference bagasse measured over seven years [13, Table 3]. We apply them to the coarse fraction (**ASSUMED**).

```text
Pentosan fed        990 / (0.7273 × 0.595)              = 2,288 kg
Dry bagasse         2,288 / 0.2375                      = 9,633 kg   (19,266 kg wet)
Pentosan converted  to furfural 990 / 0.7273            = 1,361 kg
                    lost to solids (humins)             =   927 kg
Acetic acid         9,633 × 0.0321 × 60.052 / 43.044    =   431 kg   (all acetyl released)
Reactor steam       1.7 × 19,266                        = 32,752 kg
Stripping steam     4.54 × 990                          =  4,495 kg
Reaction water      371 formed − 129 used for acetic acid = 242 kg
Dry residue         9,633 − 1,361 − (431 − 129) − 50 − 43 − 8 = 7,870 kg
                    (from unrounded values)
```

| In, kg per t product | | Out, kg per t product | |
| --- | ---: | --- | ---: |
| Pentosan | 2,288 | Product | 1,000 |
| Other dry bagasse | 7,345 | Residue at the reactor outlet, dry matter | 7,870 |
| Water in bagasse | 9,633 | Water in that residue, before the drier | 7,870 |
| Reactor steam | 32,752 | Water in effluent | 39,249 |
| Stripping steam | 4,495 | Acetic acid in effluent | 431 |
| | | Formic acid in effluent | 50 |
| | | Light ends | 43 |
| **Total** | **56,513** | **Total** | **56,513** |

**The table stops at the reactor flash, before the residue drier.** The stream returned to the mill has the same dry matter
and less water. See the [fuel account](#steam-power-and-the-mills-fuel).

**The table closes by construction and proves nothing on its own.** Residue is obtained by difference from the dry
matter, and effluent water by difference from the water. The checks below are independent.

Inputs to the table:

- **Steam.** 1.7 kg per kg of feed at about 50% moisture, for a Rosenlew reactor [16, p. 136]. Stripping steam is from
  [6, Table 1]. That table also prints 30 kg reactor steam per kg *solids*, which would be 289 t per tonne here. We think it
  means per kg *furfural*. The patent gives 30 to 50 t per t for commercial plants [12, col. 2, l. 25].
- **Formic acid and light ends.** 0.050 and 0.043 kg per kg furfural [6, Table 1], taken from the dry bagasse (**ASSUMED**).
- **Unconverted pentosan stays in the residue as humins** (**ASSUMED**). Analysis of real Sezela residue supports the
  first half: it found no hemicellulose, so no pentosan is left as such [16, p. 107, Table 4].
- **Residue moisture is 50% at the reactor outlet** (**ASSUMED**), before the drier. A simulation has 40–50% [16, p. 133], an older case 63%
  [14, Table 3].
- **Not included:** furfural lost in distillation, with the residue or in the vents (**OPEN**); scrubber make-up water;
  water removed in the residue drier; fines.

### Checks

| Check | This brief, *calculated* | Compared with |
| --- | --- | --- |
| Furfural in the reactor vapour | 2.7 wt% | Less than 5 wt% [6, printed p. 626] |
| Acetic acid in the effluent | 1.1 wt% | 1.5% at Sezela [3, p. 5]. Same size, but ours is lower. Without the stripping steam it would be 1.2% |
| Total live steam | 37.2 t/t | 35 t/t in the older bagasse case [14, Table 3] |
| Residue moisture at the reactor outlet, from a heat balance | 50% | 50% assumed, see below |
| Cellulose share of cellulose plus lignin and humins in the residue | 53% | 57% in Sezela residue [16, p. 107, Table 4] |
| Bagasse needed at 19,500 t/a | 376,000 t/a wet, 69% of the mill's bagasse | Feasible. 34 t/t [15] would need 663,000 t/a, more than the mill makes |
| Reactor steam at 19,500 t/a | 118 t/h, 36% of the mill's steam | 330 t/h in total [3, p. 2] |

How the longer checks work:

- **Moisture.** Feed enters at 60 °C and leaves at 180 °C, with a solids heat capacity of 1.5 kJ/(kg K) and no heat loss
  (all **ASSUMED**). Steam at 10 bar and 265 °C [6, printed p. 626] then leaves the residue with 55% water. Flashing to
  1.4 bar [6, printed p. 627] brings this to 50%. Water properties are from IAPWS-95 [17].
- **Residue.** Cellulose 38.64% and lignin 24.80% (acid-soluble plus insoluble) of the dry feed [13, Table 3], all kept, plus
  the 927 kg of humins.
- **Mill bagasse.** 2.05 Mt cane × 265 kg/t, a Brazilian figure [6, printed p. 625], gives 543,000 t/a.
- The mill reports 640,000 t of bagasse *burned* per season [3, p. 2]. That is more than this estimate of what it makes, even
  before diversion. The basis of the figure, which may include returned residue, is **OPEN**.
- The older case [14] does not close either: about 4.2 t of its 12.5 t of dry bagasse is not in the listed products.

## Steam, power and the mill's fuel

| Per tonne of product | Value | Basis |
| --- | ---: | --- |
| Reactor steam, 10 bar, 265 °C | 32.8 t | Table above |
| Boiler heat for it | 83.0 GJ | *Calculated*: 2,976 − 441 kJ/kg, feed water at 105 °C (**ASSUMED**) [17] |
| Fuel for it | 103.8 GJ | *Calculated* at a boiler efficiency of 0.80 on LHV, as in [`bioethanol-sugarcane-1`][be-design] |
| Stripping steam, 2.5 bar | 4.5 t | From the plant's own waste heat boilers, as at Sezela [2, p. 16] |
| Electricity | 875 kWh | Older bagasse case [14, Table 3], **ASSUMED** to apply. Sezela value **OPEN** |

**Fuel account with the mill** (LHV, *calculated*):

| Item | GJ per t product |
| --- | ---: |
| Coarse bagasse diverted: 19.27 t at 7.565 GJ/t [18] | −145.7 |
| Residue at the reactor outlet, before the drier: 15.74 t at 7.62 GJ/t | +120.0 |
| Fuel for reactor steam | −103.8 |
| **Net without drying, before credit for low-pressure steam** | **−129.5** |
| Heat in the reactor vapour, upper limit | about +76 |
| Of which used by the azeotrope column | −10 |
| **Comparison: 7.5 t of low-pressure steam returned, older generic case [14, Table 3]** | **+20.5** of fuel saved |
| Net with that credit | −109.0 |

- The vapour limit is 34.8 t of water at about 2.2 GJ/t. It is heat, not fuel, so it cannot be added to the net directly.
- **One figure for the returned steam exists.** Source [14] lists 7.5 t of saturated steam at 125 °C per tonne of furfural
  among the products, and its text calls low-pressure steam a surplus. That steam holds 7.5 × 2.188 = 16.4 GJ of latent heat
  [17], about a fifth of the vapour limit. Raising it in a boiler at 0.80 would take 16.4 ÷ 0.80 = 20.5 GJ of fuel, 16% of
  the 129.5 GJ net loss (*calculated*, condensate heat left out).
- We use this only as a comparison. The case is generic, dates from 1986 and uses 35 t of steam per tonne. It does not say
  whether the plant's own distillation and residue drying are already supplied.
- The share returned at Sezela or a modern plant is **OPEN**. So is what it replaces: the mill uses exhaust steam for sugar
  heating, and the credit counts only when boiler fuel is saved.
- **Sezela also burns coal.** If diverted bagasse is replaced by coal, the product carries fossil CO₂. A dataset must state
  this choice.

### Residue fuel value

The products are taken from the dry matter, so the moisture of each stream has to be corrected separately. The latent heat of
water at 25 °C is 2.442 GJ/t [17].

```text
Bagasse, wet          19.27 t × 7.565                     = 145.7 GJ
+ its water           9.633 t × 2.442                     =  23.5
= bagasse dry matter                                      = 169.3
− furfural, acids, light ends                             =  30.1
= residue dry matter  7.870 t at 17.69 GJ/t               = 139.2
− residue water       7.870 t × 2.442                     =  19.2
= residue at 50%      15.74 t at 7.62 GJ/t                = 120.0 GJ
```

The bagasse value less 30.1 GJ would give only 115.7 GJ. The other 4.3 GJ is the smaller amount of water in the residue:
(9.633 − 7.870) × 2.442. The product term leaves out reaction heat and takes the light ends as methanol (**ASSUMED**).
Formation enthalpies are from [17].

**What reaches the boilers.** Sezela dries the residue with low-pressure steam [2, p. 16], but gives no moisture. The two dried
cases are **ASSUMED** illustrations, not limits. The dry matter stays at 7.87 t and 139.2 GJ:

| Residue to the boilers | Mass, t | Water removed, t | Fuel value, GJ | Share of the bagasse value | Net with the mill, drying heat not deducted, GJ | Illustrative evaporation heat at 25 °C, GJ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **50% water: no drying, used in the account above** | **15.7** | **0** | **120.0** | **82%** | **−129.5** | **0** |
| 40% water | 13.1 | 2.6 | 126.4 | 87% | −123.1 | 6.4 |
| 30% water | 11.2 | 4.5 | 130.9 | 90% | −118.6 | 11.0 |

- **The last column is not a drier duty.** It is the water removed times 2.442 GJ/t, the latent heat of water at 25 °C [17].
  It takes liquid water at 25 °C to vapour at 25 °C (evaporation temperature **ASSUMED**), for example 2.62 t × 2.442 = 6.4 GJ.
- **It matches the gain in fuel value only by convention.** The lower heating value also counts water as vapour at 25 °C, so
  both use the same number. This does not fix what a real drier needs, and the column is neither a minimum nor a maximum.
- **The drying duty is OPEN.** It depends on how hot the residue arrives from the reactor flash, the evaporation temperature
  and pressure, the heating of solids and any drying air, heat losses, and heat recovered from the vapour. Residue that
  arrives hot brings part of the heat with it, so the steam demand can be below or above the figures shown.
- **Drying is not free fuel.** Sezela's drier takes low-pressure steam [2, p. 16], which must be charged to the gain once the
  duty is known. The net effect depends on that duty and on what the steam would otherwise replace, so it is **OPEN** too.
- **All residue is counted as burned** (**ASSUMED**). Sezela stores the excess [2, p. 13], and how much of it is burned is
  **OPEN**.
- The project note claims that the residue keeps 95% of the bagasse value [15, p. 6], without a basis. On ours, that needs
  almost fully dry residue. The older case gives 52% (*calculated*: 18.2 t of residue at 63% water and 5.442 GJ/t against 25 t
  of bagasse at 7.565 GJ/t).

## Sensitivity

The full balance was rerun for each row. Every value in the first column is **ASSUMED**.

| Case | Wet bagasse, t | Reactor steam, t | Residue at reactor outlet, t | Acetic acid in effluent | Residue fuel value before drying, share of bagasse |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **19.3** | **32.8** | **15.7** | **1.1%** | **82%** |
| Yield 50% of the limit | 22.9 | 39.0 | 19.3 | 1.1% | 85% |
| Yield 44% | 26.1 | 44.3 | 22.3 | 1.1% | 86% |
| Yield 82%, as printed in [6] | 14.0 | 23.8 | 10.6 | 1.0% | 77% |
| Pentosan 21% of dry bagasse | 21.8 | 37.0 | 18.2 | 1.1% | 84% |
| Pentosan 27.1% | 16.9 | 28.7 | 13.4 | 1.1% | 80% |
| Steam 1.4 kg per kg feed | 19.3 | 27.0 | 15.7 | 1.3% | 82% |
| Residue moisture 63% at the reactor outlet | 19.3 | 32.8 | 21.3 | 1.3% | 73% |

Yield matters most: it moves bagasse and steam together.

## Process blocks

1. **Screening.** Rotary screens. Fines return to the mill.
2. **Reactors.** Vertical columns, 12 m high and 2.5 m wide, with steam rising against the falling bagasse for about
   120 min [6, printed p. 625]. A second source gives 180 °C and 90 min [16, p. 130]. Acetic and formic acid from the
   bagasse act as the catalyst [6, printed p. 626].
3. **Residue flash and drier.**
4. **Vapour scrubbing and waste heat boilers.**
5. **Azeotrope column.** Furfural leaves as a side stream near the azeotrope, 35 wt% furfural [6, printed p. 626]. Sezela
   reports only 16.5–17.5% after its column, so its arrangement differs.
6. **Light ends column, decanter and drying column.** The decanter's water layer returns to the azeotrope column
   [6, printed p. 626]. The model needs NRTL with vapour-phase association of the acids, as used in [6, printed p. 627].
7. **Effluent cooling and clarification.**

## Interfaces and overlap

Checked on 29 December 2026.

| Item | Finding | Consequence |
| --- | --- | --- |
| `coverage.yaml`, chemicals registry | No entry for furfural | New product. Entries wait for an accepted brief |
| `lci/open/` | No furfural or bagasse activity; bagasse is only listed as a candidate in `coverage/candidates.yaml`. [`chemicals-feeds-c1.yaml`][feeds] uses THF as a proxy for 2-methyltetrahydrofuran because the furfural route is not modelled | A furfural process could later replace that proxy |
| [Furfuryl alcohol, #1603](../processes/1603-furfuryl-alcohol.md) | Takes 1.02 t of furfural per t. **Its feed asks for at most 0.1 wt% water and 0.01 mol/L acid. Our grade allows 0.2 wt% and 0.02 mol/L** | Agree on one grade, or add drying and acid removal on one side. Its 40,000 t/a plant needs about twice our capacity |
| [Furan, #1013](1013-furan.md) | Takes 1.46 t of furfural per t. Buys 98.5% furfural and distils it on site | Our 99.0% grade meets that purity. All three briefs should use one specification |
| [Levulinic acid, #1639](1639-levulinic-acid.md) | Makes 49 kg of crude furfural per t, so about 490 t/a at its 10,000 t/a. Lists furfuryl alcohol as another feed for levulinic acid | A small by-product, outside this boundary. No shared unit |
| [`bioethanol-sugarcane-1`][be-design] | Burns all its bagasse, at the same heating value as here | Reuse its boiler data. The same bagasse cannot feed both |
| [Dissolving pulp, #898](898-dissolving-wood-pulp.md) | Treats furfural as a separate variant | Route D would connect there |
| Sugar #1160, cane ethanol #1478, xylitol #707 | Separate issues | Feed supply and competing use of xylan |

**Allocation.** Bagasse, residue and both steam levels cross the boundary. We propose to count bagasse in and residue out by
fuel value, and to report the steam credit separately (**ASSUMED**).

## Safety and emissions

**Not assessed.** The Sappi report classes furfural as a flammable liquid with a flash point of 60 °C, fatal if inhaled,
toxic if swallowed and suspected of causing cancer [5, pp. 65–66]. **OPEN:** exposure limits, vent emissions of
furfural and methanol, bagasse dust, hot pressurised solids discharge, and acid corrosion. Acetic acid alone at 1.5%
accounts for about 16,000 of the 18,000 ppm COD (*calculated*), so the effluent is a main design item.

## Open points

1. **Low-pressure steam returned to the mill at Sezela or a modern plant**, its pressure, and what it replaces there. The only
   figure found is the 7.5 t/t of the older generic case [14].
2. Measured yield, coarse fraction, fines and residue flow at Sezela or another operating plant, with the
   residue moisture and temperature before and after the drier, the drier's steam use, and the share burned.
3. The original yield and steam basis in Zeitsch's book, to confirm or reject our reading of [6].
4. Acid use. The Sezela documents mention only steam. A thesis sentence on industrial residues mentions 3 wt% sulfuric acid, but
   it is unclear whether that covers Sezela or only the second plant named there [16, p. 97].
5. Electricity of an operating plant.
6. Furfural losses, and effluent flow and treatment.
7. Composition and pentosan content of the coarse fraction.
8. One furfural grade shared with #1603 and #1013.

**Next deliverable:** a block flow diagram with a balanced stream table for the reactor, waste heat boilers, residue drier
and azeotrope column. It should close heat as well as mass and give the low-pressure steam as a result, to compare with
7.5 t/t. It needs points 1 to 4 settled or accepted as ASSUMED by a reviewer.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | International Furan Chemicals, [Product data sheet Furfural](https://www.furan.com/assets/uploads/2022/08/Product-data-sheet-Furfural-1-1.pdf), version 004, 2022 | Grade | Company copyright, facts only |
| 2 | [Motivation to exclude clean water dam sludge from the definition of waste, Illovo Sezela Sugar Mill](https://sawic.environment.gov.za/documents/17785.pdf), Anne Bindoff Consultancy, revision 2, August 2023, South African Waste Information Centre. Read from the Internet Archive copy | Plant structure, output | No open licence stated, facts only |
| 3 | [Sezela Mill Process Description](https://sawic.environment.gov.za/documents/17801.pdf), undated, same site; the document linked in the issue. Read from the Internet Archive copy | Season, steam, effluent | No open licence stated, facts only |
| 4 | Silvateam, [Furfural](https://www.silvateam.com/en/products-and-services/industrial-processing/furfural.html) | 98.5% grade, route E | Company copyright, facts only |
| 5 | WSP for Sappi Southern Africa, [Proposed Furfural Plant, Sappi Saiccor Mill, draft basic assessment report](https://www.wsp.com/-/media/service/south-africa/2023-documents/sappi-saiccor-furfural-plant/41102061_30102023_sappi-saiccor-furfural-plant_dbar_final.pdf), October 2023. PDF page = printed page + 3 | Route D, hazards | No open licence stated, facts only |
| 6 | Silva et al., [Integrated furfural and first generation bioethanol production: process simulation and techno-economic analysis](https://doi.org/10.1590/0104-6632.20170343s20150643), *Brazilian Journal of Chemical Engineering* 34(3), 623–634, 2017 | Reactor, yields, distillation, routes. A simulation based on Zeitsch (2000), not plant data | CC BY 4.0 |
| 7 | Central Romana, [Manufacturing](https://centralromana.com.do/en/core-operations/manufacturing/) | Route B capacity | Company copyright, facts only |
| 8 | Revista Mercado, [article on Dominican furfural](https://revistamercado.do/money-invest/daily-news/como-republica-dominicana-se-convirtio-en-un-gigante-mundial-en-la-produccion-de-furfural/), citing the Instituto Azucarero Dominicano | Route B output | Publisher copyright, facts only |
| 9 | Lenzing, [Products, Annual and Sustainability Report 2025](https://reports.lenzing.com/annual-and-sustainability-report/2025/company/business-model/products.html) | Route D | Company copyright, facts only |
| 10 | TechFinancials, [Sappi sets sights on becoming a global furfural leader](https://techfinancials.co.za/2025/02/05/sappi-sets-sights-on-becoming-a-global-furfural-leader-with-saiccor-mill-expansion/), 5 February 2025 | Route D size | Publisher copyright, facts only |
| 11 | Patil et al., [Structured Catalysts for Continuous Biphasic Furfural Synthesis from Biorefinery Feedstock](https://doi.org/10.1021/acssuschemeng.5c05251), *ACS Sustainable Chemistry & Engineering*, 2025. Abstract and Introduction read | Route F, industrial yield | CC BY 4.0 |
| 12 | [US 6,743,928 B1](https://patents.google.com/patent/US6743928B1/en), Process for the manufacture of furfural | Limits on industrial yield and steam. The patent argues for a rival process | US patent text, facts only |
| 13 | Templeton et al., [Long-term variability in sugarcane bagasse feedstock compositional methods](https://doi.org/10.1186/s13068-016-0621-z), *Biotechnology for Biofuels*, 2016 | Feed composition | CC BY 4.0 |
| 14 | J. M. Paturau, [Alternative uses of sugarcane and its byproducts in agroindustries](https://www.fao.org/4/s8850e/s8850E03.htm), in *Sugarcane as feed*, FAO Animal Production and Health Paper 72, consultation of July 1986 | Power, returned low-pressure steam, comparison case | All rights reserved, facts only |
| 15 | S. Lowitt, [Furfural and furfuryl alcohol plant (biochemicals)](https://www.tips.org.za/images/Furfural_and_furfuryl_alcohol_plant_biochemicals_-_post_covid_industrial_development_projects.pdf), Trade & Industrial Policy Strategies, 2020. Read from the Internet Archive copy | Comparison values | No open licence stated, facts only |
| 16 | R. N. Ntimbani, [Technical and economic aspects of furfural and ethanol co-production from sugarcane bagasse and harvest residues](https://scholar.sun.ac.za/server/api/core/bitstreams/aa02c28e-f80a-4c7a-9713-d6837c985fa0/content), PhD dissertation, 2021. Chapters 4 and 5 read in part, from the Internet Archive copy | Steam ratio, Sezela residue, laboratory yields | © Stellenbosch University, facts only |
| 17 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), module `iapws` (IAPWS-95) and liquid formation enthalpies from its CRC data. The underlying works were not read | Steam enthalpies, heating values, molar masses | MIT licence for the package |
| 18 | Guerra et al., [Thermodynamic and Environmental Analysis of Scaling up Cogeneration Units Driven by Sugarcane Biomass](https://doi.org/10.3390/en11010073), *Energies* 11, 73, 2018, Table 1. Not read again here; used through [`bioethanol-sugarcane-1`][be-design] | Bagasse heating value | CC BY 4.0 |

**Not used:** the Ullmann chapter on furfural and Zeitsch's furfural monograph were not read. No value comes from an
encyclopedia or a licensed database.

[be-design]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/bioethanol-sugarcane-1/DESIGN.md
[feeds]: https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-feeds-c1.yaml
