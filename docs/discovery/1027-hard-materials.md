---
stage: design-brief/v1
issue: 1027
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
    document: 1027-hard-materials.md
    issue: 1027
    author: claude
  sha256: 823cf8abc1f57bcb6c2f06e4034145f035b42d1efa55155d9b9240202ea7d9e3
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product: 1,000 kg of ready-to-press powder, wax included, at the plant gate. Capacity
          is an assumed 800 t/a, 100 kg/h over 8,000 h.'
      feeds:
        state: present
        evidence: 'Material balance: per tonne 1,218 kg of ammonium paratungstate, 98.5 kg cobalt, 54.6
          kg carbon black, 27.4 kg of hydrogen consumed, 3.0 kg VC, 19.7 kg paraffin and 17.3 kg heptane
          make-up.'
      product_grade_state:
        state: present
        evidence: 'Product: spray-dried powder with 10 wt% Co, 0.3 wt% VC and the balance WC, plus 2 kg
          of paraffin per 100 kg. The WC has 6.11% carbon and 1.25 µm particles.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: paratungstate to blue oxide, hydrogen reduction to tungsten,
          then carburising with carbon black. Direct carbon reduction is the main alternative.'
      boundary:
        state: present
        evidence: 'Boundary: calcination to spray drying with the scrubber, hydrogen loop and solvent
          recovery. Feed production and everything from pressing onward are outside, with screened WC
          as an internal handover.'
      assumptions:
        state: present
        evidence: Material balance and Hydrogen label as assumed 0.5% screening and 0.5% dust losses,
          a fourfold hydrogen feed with 5% purge, 95% heptane recovery and electric furnaces.
      comparison:
        state: present
        evidence: 'Checks against plant data: 286 kg of reduction water per tonne of tungsten against
          267 L/t at EPA plant 9011, and ammonia of 16.9 against a 16.27 lb/h permit limit at Henderson.'
      target:
        state: present
        evidence: 'Open points, next step: a block flow diagram carrying the balance as its stream table,
          with the hydrogen loop drawn.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: the yield chain from 980.39 to 1,218.12 kg, sums of
        1,438.62 in and 1,439.28 out, 97.1% and 97.2% batch tungsten recovery, 297 and 342 Nm3 hydrogen,
        K of 0.356 at 900 °C and the λ limits, heat lines, heptane loss and sensitivities. The 1,323 kg
        handover follows from 959.79 kg of WC, which brief 1609 states together with its 6% Co ethanol
        grade.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] (815 lb paratungstate, 699.4 lb oxide, 558 lb tungsten, 36.5 lb carbon
        black, temperatures, 10% Co, 0.3% VC, 6.11% C, 1.25 µm); [2] (180 mL heptane, 7 g paraffin, 1,435
        °C); [4] (60%, seven companies); [6] (1,121 and 1,250 °C, 1.3-2.0 against 0.2-0.3 kg/h); [7] (APT
        formula, 50 and 267 L/t, 208-1,043 L/t, scrubber ranges); [8] (route from APT, 94% ammonia control,
        permit dates). The 70 h milling time in [1] is illegible in the scan. The 959.79 kg in brief 1609
        was checked. Unread: [3], [5], [10], [11], [12] (robots.txt excludes them) and [9] (only the repository
        page frame, no coefficients). The Ullmann chapter and two articles are set aside by the brief.'
    open:
    - 'Three scope choices are put to the reviewer: paratungstate or purchased blue oxide as feed, the
      10% Co heptane grade or the 6% Co ethanol grade of #1609, and one process for powder and parts or
      two meeting at screened WC. Needed: a person''s answer, or confirmation of the reference case.'
    - 'Six sources could not be read. Excluded by robots.txt: [3] Kennametal review (the named plant''s
      route, 311.5 lb/h furnace behind the capacity check, 16.27 lb/h ammonia, solvent losses); [5] 2001
      EU non-ferrous reference document (normal route, 3,500-12,000 kWh/t, dust); [10] cutting-tool article
      (2.00 kWh/kg milling); [11] draft permit (boiler ratings); [12] 40 CFR 421.104 (ammonia limit).
      [9] NASA thermodynamic file returned only the page frame, so the equilibrium and heat inputs are
      unchecked. Needed: a person opens these and confirms the values, [3] and [5] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Nitrogen, dissociated ammonia and carburising gas flows.
    - Metered electricity per step, furnace time and boat load.
    - Solvent recovery of a real spray-drying plant and fate of the unrecovered 2.8% tungsten.
---
# Hard materials: ready-to-press tungsten carbide-cobalt powder from ammonium paratungstate

[Issue #1027](https://github.com/ChemE-as-Code/process-library/issues/1027) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model the powder plant of the hard-metal industry.** It buys ammonium paratungstate (APT), makes
tungsten carbide (WC) and sells it milled with cobalt and wax as ready-to-press powder. One tonne of powder needs about
**1,218 kg of APT** and **99 kg of cobalt**, and releases about **66 kg of ammonia** (*calculated* below).

**Why this part.** The library already has a [cemented carbide brief, #1609](1609-cemented-carbides.md), which starts from
purchased WC. The step from APT to WC is missing: that brief leaves it to #887 and #1263. This brief fills the gap and
stops where pressing starts. **The two briefs meet at the screened WC, before milling**, not at our finished powder: the
grades differ (see [Handover to #1609](#handover-to-1609)).

**Three gaps matter most.** Gas use (hydrogen and nitrogen), plant electricity per step and solvent recovery have no measured,
plant-level source. The mass balance rests on one 370 kg patent batch.

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line. **ASSUMED** marks
our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Ready-to-press powder: WC, cobalt and grain-growth inhibitor, dried with pressing wax | Sold form |
| Carbide and metal part | 10 wt% Co, 0.3 wt% vanadium carbide (VC), balance WC (89.7%) | [1, 2:62–65], read as shares of the finished mix (**ASSUMED**) |
| WC before milling | 6.11 wt% total carbon, trace of free carbon, 1.25 µm particle size | [1, 2:58–61] |
| Pressing wax | 2 kg paraffin per 100 kg of carbide and metal | 7 g on 350 g [2, 4:38–41] |
| Limits for oxygen, free carbon, flow and granule size | **OPEN** | |
| **Functional unit** | **1,000 kg of ready-to-press powder, wax included, at the plant gate** | Holds 980.4 kg of carbide and metal (*calculated*) |
| Capacity | 800 t/a, or 100 kg/h over 8,000 h/a | **ASSUMED**. Needs 122 kg/h of APT, within the 141 kg/h of a documented furnace, see below |

**It is a traded intermediate.** Kennametal's plant in Henderson, North Carolina makes blends of WC powder and ships them
to other facilities, mainly its own, for metal-cutting tools and other hard products [3, section 2]. In the US, about 60% of
the tungsten used goes into cemented carbide parts [4, p. 1].

## Which hard material

The issue covers a whole field. We compared its members by what the library already has.

| Material | Status in the library | Decision here |
| --- | --- | --- |
| **WC-Co, powder stage** | No brief covers APT to WC | **Selected** |
| WC-Co, milling to sintered parts | [Brief #1609](1609-cemented-carbides.md) | Takes screened WC, before our mill. See [the handover](#handover-to-1609) |
| Ti(C,N) cermets | [Brief #962](962-cermets.md) | Separate product |
| Diamond grit | [Brief #778](778-industrial-diamond.md) | Separate, high-pressure batch process |
| Boron nitride, boron carbide | [#747](747-boron-nitride.md), [#746](746-boron-carbide.md) | Separate |
| Silicon nitride, titanium diboride | [#1471](1471-silicon-nitride-powder.md), [#1467](1467-titanium-diboride.md) | Separate |
| Silicon carbide, alumina | Processes `silicon-carbide-1`, `alumina-1` | Already modelled |

### How this differs from the neighbouring briefs

| Brief | Its scope | Difference |
| --- | --- | --- |
| [#1609](1609-cemented-carbides.md) | Purchased WC to sintered parts, 6% Co, ethanol and polyethylene glycol | We make the WC. Milling and drying appear in both, because they define a saleable powder. We use a 10% Co grade with VC, heptane and paraffin. #1609 lists hydrocarbon and paraffin as its main variant, but for the milling liquid and wax only, not for this grade |
| [#962](962-cermets.md) | Ti(C,N) inserts, sintered under nitrogen and CO | WC is only a purchased additive there. No carburising |
| [#1494](1494-molybdenum-metal-powder.md) | Molybdenum trioxide to molybdenum powder | Same furnace type and hydrogen loop, other metal. It stops at the metal, we go on to the carbide |
| [#800](800-tungsten-concentrate.md) | Scheelite ore to concentrate | Upstream. Concentrate to APT is still **OPEN** ([#1263](https://github.com/ChemE-as-Code/process-library/issues/1263)) |

If #1609 becomes a process, its reference case should take screened WC from this one and do its own milling. The two can share
one milling unit model, each with its own recipe. Only a case with a compatible formulation can buy the finished powder, and
it must then leave out milling and drying, so that they are not counted twice.

## Routes and demonstrated scale

| Route | Conditions | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **APT → blue oxide → tungsten → WC**, with hydrogen and then carbon black | Calcine, reduce, carburise. See the process steps | **Two named US plants**, below. The European reference document describes it as the normal route [5, pp. 461–462] | **Reference** |
| Oxide or APT with carbon, direct | Fired in nitrogen at 1,121 °C, carbon corrected, then carburised at 1,250 °C in hydrogen [6, 5:35–51] | 1.3–2.0 kg/h per furnace tube, against 0.2–0.3 kg/h for fine tungsten by hydrogen [6, 4:54–58]. Plant use **OPEN** | Main alternative. Needs no hydrogen reduction, but carbon control is harder [6, 2:61–3:5] and it gives up to 457 kg CO per tonne of tungsten (*calculated* from WO₃ + 4 C → WC + 3 CO) |
| Ore reduced and carburised in one reaction, then acid leaching | Hydrochloric, sulfuric or hydrofluoric acid [7, p. 2965] | One US plant reported the acid leach [7, p. 2966]. Tonnage **OPEN** | Not selected: other feed, acid waste |
| Recycled carbide (zinc process) | Covered in [#1609](1609-cemented-carbides.md) | Industrial | Separate process |

**What is known about the two plants:**

- **Kennametal, Henderson.** Oxide goes through an electric furnace to tungsten powder, then with carbon black through one of
  three electric carbonising furnaces. The carbide is milled with cobalt and other binders and spray dried [3, section 2]. The
  plant also had an APT furnace with a requested rate of 311.5 lb/h [3, section 11], or 141 kg/h. It has since been taken out,
  and the plant now receives oxide [3, sections 1 and 2].
- **Buffalo Tungsten, Depew, New York.** The 2013 permit covers calcination, reduction, carburisation, screening and
  milling, starting from APT and blue oxide [8, Condition 13, process 001]. It gives no tonnage.
- **Sector.** Seven US companies can convert concentrate, APT, oxide or scrap to tungsten powder, carbide or chemicals
  [4, p. 1]. The number that make carbide is not stated.

**Purchased oxide is a real option.** Henderson changed to it. The feed is then 1,045 kg of blue oxide per tonne of
powder (*calculated*), and the ammonia moves to the supplier.

## Boundary

- **Inside:** APT calcination with ammonia scrubber, reduction with hydrogen loop, blending with carbon black, carburising,
  screening, wet milling, spray drying with solvent recovery, dust filters.
- **Outside, upstream:** APT, cobalt, VC, carbon black, paraffin, heptane, hydrogen and nitrogen production.
- **Handover point inside the boundary:** screened WC before wet milling, for users with their own recipe such as
  [#1609](#handover-to-1609).
- **Outside, downstream:** pressing, wax removal, sintering, grinding, coating and scrap recycling.

**What the next step does with the powder**, for orientation only. The patent parts were pre-sintered at 1,200 °F (649 °C)
and sintered in vacuum for half an hour at 2,600 °F (1,427 °C) [1, 3:3–6]. A second patent pressed its 10% Co powder at
10 tons per square inch (138 MPa, short tons **ASSUMED**) and sintered at 1,435 °C [2, 4:43–44]. Press scrap, argon use and
a sintering cycle under gas pressure are treated in [#1609](1609-cemented-carbides.md). Its scrap rates are ASSUMED too.

## Process steps

| Step | Conditions from the source | For the model |
| --- | --- | --- |
| 1. Calcination | 1,000–1,150 °F (538–621 °C) in dissociated ammonia, to blue oxide [1, 2:34–42] | Rotary kiln [1, 1:56–59], sealed. Feed below 100 ppm of Na, K and Ca together [1, 1:49–52] |
| 2. Reduction | 1,300 °F rising to 1,650 °F (704–899 °C) in molybdenum boats, dry hydrogen at a dew point of −60 °F (−51 °C), gas flowing with the boats [1, 2:43–50] | Electric pusher furnace (**ASSUMED**; the patent furnace was gas-fired). Residence time **OPEN** |
| 3. Screening and blending | 200 mesh [1, 2:50–52], then carbon black | Nitrogen blanket (**ASSUMED**, flow **OPEN**), as very fine tungsten can ignite in air [1, 1:37–40] |
| 4. Carburising | 2,750 °F (1,510 °C) for half an hour in graphite [1, 2:55–58] | Hydrogen as protective gas, burned at the outlet [5, p. 462]. Flow **OPEN** |
| 5. Wet milling | 70 h in a ball mill with a hydrocarbon solvent [1, 2:62–66] | 180 mL heptane per 350 g of powder [2, 4:38–41]. That recipe ran 45 minutes in an attritor, so its use for a ball mill is **ASSUMED** |
| 6. Drying | Spray drying at Henderson [3, section 2] | Closed nitrogen loop with condenser (**ASSUMED**). Temperatures and nitrogen make-up **OPEN** |

**Gas direction is a choice.** The patent sends hydrogen along with the boats to get a friable carbide [1, 1:41–55]. The
European reference document describes counter-current flow with partial recirculation [5, p. 461]. The hydrogen section
shows what each means for the gas rate.

## Material balance

### The patent batch, checked

One example gives matching weights from APT to the carburising charge [1, 2:34–58]:

| Item | lb | Tungsten in it, lb (*calculated*) |
| --- | ---: | ---: |
| APT charged | 815 | 574.0 |
| Blue oxide obtained | 699.4 | 557.6 |
| Tungsten powder obtained | 558 | 558 |
| Carbon black added | 36.5 | – |

- **APT** is 5(NH₄)₂O·12WO₃·5H₂O [7, p. 2964], 3,132.5 kg/kmol, with 70.43% tungsten and 5.44% ammonia (*calculated*).
- **Blue oxide.** We read the "oxygen deficiency of 0.53 percent" as mass lost from WO₃ (**ASSUMED**). That gives WO₂.₉₂ with
  79.72% tungsten.
- **Yield.** 97.1% of the tungsten in the APT reaches the oxide, and 97.2% reaches the powder. The patent does not say where
  the rest went: dust, extra moisture in the APT and weighing are possible. We carry it as a separate line.
- **Reduction closes to 0.1%.** The powder weighs slightly more than the tungsten in the oxide, which fits rounding or a little
  oxygen left in the powder.
- **Carbon.** The charge has 65.4 kg of carbon per tonne of tungsten, against 65.3 for pure WC (*calculated*). The mix holds
  6.14% carbon and the product 6.11%, so almost no carbon is lost. Pure WC has 6.13%.

### Per tonne of ready-to-press powder

Losses after the patent batch are **ASSUMED**: 0.5% of the carbide is screened out as oversize, and 0.5% of the mill discharge
leaves as filter dust. Both go to recycling without credit.

| Step | Arithmetic | kg |
| --- | --- | ---: |
| Carbide and metal in the product | 1,000 / 1.02 | 980.39 |
| Carbide and metal in the mill | 980.39 / 0.995 | 985.32 |
| WC to the mill | 0.897 × 985.32 | 883.83 |
| WC from carburising | 883.83 / 0.995 | 888.27 |
| Tungsten powder | 888.27 × 0.9389 | 834.00 |
| Carbon black | 834.00 × 36.5 / 558 | 54.55 |
| Blue oxide | 834.00 × 699.4 / 558 | 1,045.34 |
| **APT** | 834.00 × 815 / 558 | **1,218.12** |

**Overall balance, kg per 1,000 kg of powder** (*calculated*)

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| APT | 1,218.12 | Ready-to-press powder | 1,000.00 |
| Hydrogen consumed | 27.42 | Water from reduction | 238.71 |
| Carbon black | 54.55 | Water from calcination | 76.33 |
| Cobalt powder | 98.53 | Ammonia from calcination | 66.23 |
| VC | 2.96 | Tungsten not recovered in calcination, as WO₃ | 30.93 |
| Paraffin | 19.71 | Carbide oversize | 4.44 |
| Heptane make-up | 17.33 | Filter dust with its wax | 5.03 |
| | | Carbon lost in carburising | 0.28 |
| | | Heptane lost | 17.33 |
| **Sum** | **1,438.62** | **Sum** | **1,439.28** |

**Residual: 0.66 kg more out than in**, left open. It is the 0.1% mismatch in the patent's reduction step. Tungsten leaving in
the product is 96.2% of the tungsten in the APT. Hydrogen covers 0.70 kg for the blue oxide and 26.71 kg for reduction.
Purged and burned hydrogen, wear of the milling balls and moisture are left out. So is **nitrogen, whose consumption is OPEN**
(see [below](#nitrogen-and-dissociated-ammonia)).

### Handover to #1609

**The reference grade of [#1609](1609-cemented-carbides.md) cannot use our finished powder directly.** Cobalt, inhibitor and
pressing aid are fixed in our mill, and they do not match:

| Property | Our ready-to-press powder | Reference grade of #1609 |
| --- | --- | --- |
| Cobalt | 10 wt% | 6 wt% |
| Grain-growth inhibitor | 0.3 wt% VC | 0.3 wt% Cr, added as Cr₃C₂ |
| Pressing aid | Paraffin, 2 kg per 100 kg | PEG, 2 wt% on powder |
| Milling liquid | Heptane | Ethanol |
| WC size | 1.25 µm particles before milling | Grain about 0.8 µm |

**Interface: screened WC, after carburising and before wet milling.** #1609 then adds its own cobalt, Cr₃C₂, PEG and ethanol,
and carries its own milling and drying. Our cobalt, VC, paraffin, heptane, milling and drying do not belong to that supply.
The WC must also suit the grade: whether our 1.25 µm carbide mills down to the grain size of #1609, and which oxygen and
carbon limits apply, is **OPEN**.

**APT behind that WC: 1,323 kg per tonne of accepted sintered parts** (*calculated*). This is an upstream WC calculation, not
a demand for our powder:

- #1609 needs 959.79 kg of WC at its mill. That figure already holds its own losses in milling, pressing and inspection.
- 959.79 / 0.995 × 0.9389 × 815 / 558 = 1,323 kg. This adds only our screening loss (**ASSUMED**) and the yield of the patent
  batch. Our filter dust after milling is not in it.
- It assumes that a finer carbide would have the same yield as the patent batch (**ASSUMED**).

**Direct supply of ready-to-press powder** is only for a compatible formulation: parts specified with 10% Co, 0.3% VC and
paraffin, and a furnace that removes paraffin. The hydrocarbon and paraffin variant of #1609 is not enough on its own, because
its grade stays at 6% Co with Cr₃C₂. For a compatible grade the handover is at our gate, and the user starts at pressing.

### Checks against plant data

| Quantity | This balance | Plant record |
| --- | --- | --- |
| Ammonia from calcination | 5.44% of the APT, so 16.9 lb/h at 311.5 lb/h | Henderson limit at that rate: **16.27 lb/h** [3, section 11], 96% of ours. At the earlier rate of 216.5 lb/h the figure was 8.5 lb/h, only 72% |
| Water from reduction | 238.71 / 0.83400 = **286 kg** per tonne of tungsten | Plant 9011 generated **267 L/t** [7, Table V-10, p. 2995]. Three others discharged 208, 440 and 1,043 L/t |
| Water from calcination | 76.33 / 1.05091 = **73 kg** per tonne of oxide produced, counted as WO₃ | Plant 9011: **50 L/t** on the same basis [7, Table V-8, p. 2993], 69% of ours |

**How the calcination water adds up**, per tonne of powder (*calculated*):

| Item | Arithmetic | kg |
| --- | --- | ---: |
| Water from the APT, 10 H₂O per 12 WO₃ | 1,218.12 × 10 × 18.015 / 3,132.504 | 70.054 |
| Oxide produced, counted as WO₃ | 1,045.34 / (1 − 0.0053) | 1,050.91 |
| Oxygen removed to make blue oxide | 1,050.91 − 1,045.34 | 5.57 |
| Water from that oxygen | 5.570 × 18.015 / 15.999 | 6.272 |
| **Water from calcination** | 70.054 + 6.272 | **76.33** |

The EPA counts water per tonne of WO₃ *produced*, so we divide by the oxide that leaves the kiln, not by the WO₃ in the
APT. **The gap of 23 kg/t to plant 9011 is not explained by the source.** Water that leaves with the scrubber gas would not
be in a condensate figure, and the EPA notes that in some plants this water may be condensed in
the scrubber system [7, p. 2986]. The plant's
feed and oxide type are not given.

The plant water data support the size of the reaction water, but not our loss rates. They were collected in the 1980s. Other
streams may be mixed in where a value is above the reaction water.

### Hydrogen

All gas volumes are at 0 °C and 101.325 kPa, 22.414 Nm³/kmol. All values in this section are *calculated*.

**Consumed.** Blue oxide is WO₂.₉₂₃, because its oxygen-to-tungsten ratio is (0.20280 / 15.999) / (0.79720 / 183.84) = 2.923.
Each oxygen atom takes one H₂:

- Per tonne of tungsten: 1,000 / 183.84 × 2.923 × 22.414 = **356 Nm³**.
- Per tonne of powder: 0.83400 × 356 = **297 Nm³**. The balance gives the same: 26.71 / 2.016 × 22.414 = 297.
- For the blue oxide in calcination: 0.70 / 2.016 × 22.414 = **8 Nm³** per tonne of powder.

**Circulated: much more, because water stops the reaction.** The last step sets the limit: WO₂ + 2 H₂ → W + 2 H₂O.

**Method.** Solids are pure and separate, and gases are ideal. Enthalpy H and entropy S of each species come from the NASA
polynomials [9], with the elements at 25 °C as zero:

- ΔH = H(W) + 2 H(H₂O) − H(WO₂) − 2 H(H₂), and ΔS in the same way
- ΔG = ΔH − T ΔS and K = exp(−ΔG / RT), with R = 8.3145 J/(mol K)
- K = (p(H₂O) / p(H₂))², so the highest water-to-hydrogen ratio is **r = √K**. Total pressure cancels out.

| Input at 900 °C (1,173.15 K) | W | H₂O | WO₂ | H₂ |
| --- | ---: | ---: | ---: | ---: |
| H, kJ/mol | 23.089 | −208.480 | −524.716 | 25.964 |
| S, J/(mol K) | 68.214 | 239.502 | 146.365 | 171.088 |

At 900 °C: ΔH = 23.089 − 416.960 + 524.716 − 51.928 = 78.92 kJ/mol. ΔS = 68.214 + 479.004 − 146.365 − 342.176 =
58.68 J/(mol K). ΔG = 78.92 − 1,173.15 × 0.05868 = 10.08 kJ/mol. K = exp(−10,080 / (8.3145 × 1,173.15)) = 0.356, and
r = 0.596.

**From r to the smallest feed.** Let λ be the hydrogen fed, as a multiple of consumption.

- **Gas flowing with the boats:** at the outlet all water is in the gas, so H₂O/H₂ = 1 / (λ − 1) ≤ r. This gives
  **λ ≥ 1 + 1/r**.
- **Counter-current:** fresh gas meets the last step first. That step uses 2 of the 2.923 mol H₂ per mol W. With 2.923 λ fed,
  H₂O/H₂ = 2 / (2.923 λ − 2) ≤ r. This gives **λ ≥ 2 (1 + 1/r) / 2.923**.

| Temperature | ΔH, kJ/mol | ΔS, J/(mol K) | ΔG, kJ/mol | K | r | Least λ, with the boats | Least λ, counter-current |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 800 °C | 81.69 | 61.14 | 16.07 | 0.165 | 0.406 | 3.46 | 2.37 |
| 900 °C | 78.92 | 58.68 | 10.08 | 0.356 | 0.596 | 2.68 | 1.83 |
| 1,000 °C | 76.21 | 56.46 | 4.33 | 0.664 | 0.815 | 2.23 | 1.52 |

These are equilibrium limits of the last step at one temperature, with dry feed gas. They are not design rates. Fine powder
needs more hydrogen and shallow beds [6, 1:53–57].

**Design case: λ = 4, with 5% of the unused gas purged** (both **ASSUMED**). The outlet ratio is then 1 / (4 − 1) = 0.33,
below r at 800 °C and above.

| Flow, Nm³ per tonne of powder | Arithmetic | λ = 4 | λ = 6 |
| --- | --- | ---: | ---: |
| Furnace feed | 297 × λ | 1,188 | 1,782 |
| Unused gas | feed − 297 | 891 | 1,485 |
| Purge | 0.05 × unused gas | 45 | 74 |
| Recycle | 0.95 × unused gas | 846 | 1,411 |
| **Fresh hydrogen** | 297 + purge | **342** | **371** |

Fresh hydrogen rises little, because the gas is recycled. The 8 Nm³/t for the blue oxide is not in this table. Hydrogen for
carburising comes on top and is **OPEN**. The patent reports a flow of 78 L/min [1, 2:45–46] but no furnace time, so it gives
no use per tonne.

### Nitrogen and dissociated ammonia

**Nitrogen consumption inside the boundary is OPEN.** We found no figure per tonne for any use, and we do not estimate one.
It is therefore missing from the balance above.

| Use | Basis for the use | Consumption |
| --- | --- | --- |
| Purging of the reduction furnaces | [5, p. 495] | **OPEN** |
| Purging of the carburising furnace | Same guidance covers carbide furnaces [5, p. 495] | **OPEN** |
| Blanket at screening and blending | **ASSUMED** | **OPEN** |
| Make-up for the closed dryer loop | **ASSUMED** | **OPEN** |
| Sealing and purging of the calciner | **ASSUMED** | **OPEN** |

**Dissociated ammonia** (hydrogen and nitrogen) is the calcination atmosphere in the patent [1, 2:37–38]. Its flow is also
**OPEN**. The balance counts only the 0.70 kg of hydrogen that the blue oxide needs.

### Solvent

The heptane charge is 0.51 L/kg, or 347 kg per tonne of powder at 0.684 kg/L (**ASSUMED** density). With 95% recovery
(**ASSUMED**), 17 kg/t is lost.

**Real losses may be far higher.** Henderson reported 155 short tons (141 t) of volatile organic compounds for 2019 and up to
322 short tons for 2017 [3, p. 1]. Its powder output and its solvent are not published. *As an illustration only:* at 928 t/a,
which is what the old APT furnace could supply in 8,000 h, 141 t would be 152 kg/t, or a recovery of about 56%. Purchased
oxide or carbide would lower that figure.

### Sensitivity

| Change | APT, kg/t |
| --- | ---: |
| **Reference** | **1,218** |
| No tungsten lost in calcination and reduction | 1,184 |
| Filter dust 2% instead of 0.5% (**ASSUMED**) | 1,237 |
| 6% Co instead of 10% (**ASSUMED**) | 1,272 |

The grade matters more than the losses.

## Energy

**No metered energy per step was found.** The only range is for the whole carbide production.

| Item | Value | kWh per tonne of powder (*calculated*) |
| --- | --- | ---: |
| Carbide production, EU reference document | 3,500–12,000 kWh/t, scope and energy type not defined [5, Table 8.1, p. 475] | **3,100–10,600** |
| Wet milling | 2.00 kWh/kg, for German carbide tools [10, Table 1] | 1,970 |
| Heat for reduction: oxide and hydrogen from 25 °C to products at 900 °C | 356 kWh/t of tungsten, from [9], shown below | 297 |
| Heating the unused hydrogen to 900 °C, at 4 × feed | 0.32 kWh/Nm³, from [9], shown below | 287 |
| Heating tungsten and carbon to 1,510 °C | 101 kWh/t of WC, from [9], shown below | 90 |
| Evaporating the heptane | 0.36 MJ/kg (**ASSUMED**), shown below | 35 |

**Arithmetic of the heat lines.** Enthalpies are in kJ/mol from [9], on the same zero as in the hydrogen section. Values at
900 °C are in the table there.

| Species | 25 °C | 1,510 °C |
| --- | ---: | ---: |
| WO₃ | −841.295 | – |
| WO₂ | −588.097 | – |
| W | 0 | 41.245 |
| C (graphite) | 0 | 30.128 |
| H₂ | 0 | – |

- **Reduction.** Blue oxide at 25 °C, interpolated: 0.923 × (−841.295) + 0.077 × (−588.097) = −821.80.
  Heat = H(W) + 2.923 H(H₂O) − H(oxide) = 23.089 − 609.387 + 821.80 = 235.50 kJ per mol W. Then 235.50 / 183.84 / 3.6 × 1,000
  = 356 kWh/t of tungsten, and × 0.83400 = **297**. The leaving steam is counted at 900 °C, without heat recovery.
- **Unused hydrogen.** 25.964 / 22.414 / 3.6 = 0.3218 kWh/Nm³, and × 891 Nm³ = **287**.
- **Carburising.** (41.245 + 30.128) / 195.851 / 3.6 × 1,000 = 101.2 kWh/t of WC, and × 0.88827 = **90**. The heat released
  when WC forms is left out, so this is on the high side.
- **Heptane.** 985.32 × 0.180 / 0.350 = 507 L, × 0.684 = 347 kg. Then 347 × 0.36 / 3.6 = **35**.

- **The four heat lines are theoretical**, without boats, furnace losses, cooling, heat recovery or gas heating in the dryer.
  They add up to 297 + 287 + 90 + 35 = 709 kWh/t, a fraction of the reported range. Calcination heat is **OPEN**.
- **Do not add milling to the range** without care: whether the range includes milling is not stated.
- **Electricity or primary energy?** Source [10] calculates with a primary energy factor of 1.8 and does not say whether its
  Table 1 includes it. The same table has 18.27 kWh/kg for "powder production". Its scope is not given, and the text counts
  mining and enrichment in the chain, so we do not use it.
- **No steam is used in this case** (**ASSUMED**: electric furnaces and an electrically heated dryer). Henderson has two gas
  boilers of 3.3 and 2.51 million Btu/h [11, p. 3 of the letter], but their use is not stated.

## Wastes, emissions and hazards

**Not assessed** beyond this list.

- **Ammonia.** At the 94% control required at Depew [8, Condition 6], 66 kg/t leaves 4.0 kg/t in the air and 62 kg/t in the
  scrubber (*calculated*). Sulfuric acid is the usual neutraliser, and the ammonia can also go back to APT production
  [5, p. 496]. As sulfate, it needs 179 kg of acid per tonne of powder (*calculated*).
- **Scrubber water.** Reported use ranges from 7.4 to 36.8 m³ per tonne of WO₃ for calcination [7, Table V-7, p. 2992] and
  from 9.1 to 939 m³ per tonne of tungsten for reduction [7, Table V-9, p. 2994]. Several plants recycled all of it.
- **Water from reduction** needs treatment. US rules for new plants limit ammonia in it to 28.66 mg N per kg of tungsten as a
  monthly average [12, paragraph (l)].
- **Dust.** The 2001 EU document sees 1–5 mg/Nm³ as achievable with bag filters at the calciner, the furnaces and in
  handling [5, p. 496]. Collected dust goes back to the process [5, p. 490].
- **Hydrogen and air.** Hydrogen furnaces need a nitrogen purge [5, p. 495]. The outlet gas is burned: afterburners at Depew
  [8, Condition 13], a flare for carburising [5, p. 462].
- **Cobalt and carbide dust.** Exposure limits and cancer classification are in [#1609](1609-cemented-carbides.md). Milling,
  drying and packing need enclosure here too.
- **Heptane.** Flammable. The dryer must stay inert, with oxygen monitoring.

## Links to the library

- **`hydrogen-1`** can supply hydrogen. Its purity and dew point must meet the −51 °C used here.
- **`asu-1`** can supply nitrogen (amount **OPEN**), and **`carbon-black-1`** carbon black. Purity for carburising is **OPEN**.
- **[Cobalt refining, #776](776-cobalt-refining.md)** does not yet make fine cobalt powder.
- **APT is the first gap for a life cycle result.** The open background has
  [tungsten](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/feeds-w8c.yaml) as a production mix, climate
  change only. Using it for APT could count the reduction twice.
- **Issues:** [#887](https://github.com/ChemE-as-Code/process-library/issues/887) and
  [#1263](https://github.com/ChemE-as-Code/process-library/issues/1263) hold the carburising and APT topics. We propose that
  this brief covers carburising, and #1263 covers concentrate to APT.

## Open points

| Gap | Needed for |
| --- | --- |
| Hydrogen feed, purge and dew point of a running furnace, and carburising gas | Gas loop, energy |
| Nitrogen for purging, blanketing and the dryer loop, and the flow of dissociated ammonia | Gas balance, energy, life cycle result |
| Metered electricity for calcination, reduction, carburising, milling and drying | Energy |
| Solvent identity, recovery and loss of a spray-drying plant | Emissions, solvent make-up |
| Where 2.8% of the tungsten goes, and the recycle of dust and oversize | Yield |
| Furnace time and boat load | Furnace count |
| Oxygen, free carbon and granule limits of a commercial grade | Specification |
| Size, oxygen and carbon limits of the WC for the #1609 grade | Handover to #1609 |
| Concentrate to APT | Life cycle result |
| Plant output of WC powder at any named site | Capacity |

**Next step:** a block flow diagram with the balance above as its stream table and the hydrogen loop drawn explicitly.

**Questions for the reviewer:** APT or purchased blue oxide as the feed; 10% Co with heptane, or the 6% Co ethanol grade of
#1609; one process for powder and parts, or two that meet at the screened WC and share a milling unit model.

## Source register

All sources were read online on 2026-12-29 in the parts named. Only facts are used, in our own words. No text passage, table or
figure is copied. Patents are used as technical literature; freedom to operate was not assessed.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | W. H. Bleecker, Carmet Company, [US 3,850,614](https://patents.google.com/patent/US3850614A/en), Production of tungsten and carbide powder, 26 November 1974 | **Matched batch**, temperatures, grade | US patent text, typically free of copyright (USPTO) |
| 2 | C. A. Kronenwetter, G. L. Harris, E. R. Kimmel, GTE Products, [US 4,402,737](https://patents.google.com/patent/US4402737A/en), Method of producing tungsten and tungsten carbide powder, 6 September 1983. Laboratory scale | Heptane and paraffin charge, pressing, sintering | As 1 |
| 3 | North Carolina Division of Air Quality, [Application Review 9100082.20A, Kennametal Inc., Henderson](https://files.nc.gov/ncdeq/Air%20Quality/permits/2021_public_notice_documents/draft_reviews/20210219_Kennametal_rev.pdf), 2021. Draft review | Plant route, APT furnace rate, ammonia, solvent emissions | State public record. No licence stated, facts only |
| 4 | US Geological Survey, [Mineral Commodity Summaries 2026, Tungsten](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tungsten.pdf), February 2026 | Sector | US government work |
| 5 | European Commission, Reference Document on Best Available Techniques in the Non Ferrous Metals Industries, December 2001, [copy at the Czech Ministry of Industry](https://mpo.gov.cz/assets/cz/prumysl/prumysl-a-zivotni-prostredi/ippc-integrovana-prevence-a-omezovani-znecisteni/referencni-dokumenty-bref/2017/1/nfm_bref_1201.pdf), chapter 8. **Superseded** by the 2017 edition, which we could not download | Route, energy range, dust | Commission document, reuse under Decision 2011/833/EU |
| 6 | E. R. Kimmel and others, GTE Products, [US 4,664,899](https://patents.google.com/patent/US4664899A/en), Method of producing monotungsten carbide powder, 12 May 1987 | Direct route, furnace output | As 1 |
| 7 | US EPA, [Development Document for Nonferrous Metals Manufacturing, Volume VI](https://19january2021snapshot.epa.gov/sites/static/files/2015-10/documents/nfmm_dd_1989_vol_6.pdf), EPA 440/1-89/019.6, May 1989, Primary Tungsten Subcategory | APT formula, reaction water, scrubber water | US government document |
| 8 | New York State Department of Environmental Conservation, [Air State Facility Permit 9-1452-00040/00005, Buffalo Tungsten Inc.](https://extapps.dec.ny.gov/data/dar/afs/permits/914520004000005.pdf), effective 27 February 2013, expired 26 February 2023. Current status not checked | Plant route, ammonia control | State public record. No licence stated, facts only |
| 9 | B. J. McBride, M. J. Zehe, S. Gordon, NASA Glenn Coefficients for Calculating Thermodynamic Properties of Individual Species, NASA/TP-2002-211556, 2002. Coefficients read from [`thermo.inp` in NASA's CEA repository](https://github.com/nasa/cea/blob/main/data/thermo.inp), species W(cr), WO2(cr), WO3(III), H2, H2O, C(gr). Heat of WO₂.₉₂ interpolated between WO₂ and WO₃ (**ASSUMED**) | Equilibrium, heat | NASA report, US government work; repository under Apache 2.0 |
| 10 | B. Denkena, B. Bergmann, T. Geschwind, L. Luthe, [Advancing Sustainable Manufacturing for Cutting Tools](https://doi.org/10.3390/jmmp10040140), *J. Manuf. Mater. Process.* 10 (2026) 140 | Milling energy | CC BY |
| 11 | North Carolina Division of Air Quality, [Draft Permit 04328T13, Kennametal, Henderson](https://files.nc.gov/ncdeq/Air%20Quality/permits/2021_public_notice_documents/draft_permits/20210219_Kennametal_dftper.pdf), 2021, list of insignificant activities | Boiler ratings | As 3 |
| 12 | [40 CFR 421.104](https://www.ecfr.gov/current/title-40/section-421.104), primary tungsten, new sources | Effluent limit | US regulation |

Atomic masses: W 183.84, O 15.999, C 12.011, H 1.008, N 14.007.

**Set aside, no values used:**

- [Hard Materials](https://doi.org/10.1002/14356007.a12_603.pub2), Ullmann's Encyclopedia. Known only through the notes in the
  issue.
- [Toward Greener Synthesis of WC Powders](https://doi.org/10.1021/acssuschemeng.1c01286) and
  [reduction of tungsten oxide in an industrial push furnace](https://doi.org/10.1515/htmp-2021-0017). Both are CC BY by
  their metadata, but the sites refused our access. The second may help to close the hydrogen gap.
- OECD SIDS report on tungsten carbide: no open licence found.
