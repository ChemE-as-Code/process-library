---
stage: design-brief/v1
issue: 1112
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
    document: 1112-cathode-active-materials.md
    issue: 1112
    author: claude
  sha256: 648aad8238d6e0d8ad3f43b5c01b918e8cb1eb4ab5727a53e3d2618d38d7d444
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference product sets 1,000 kg of dry, uncoated NMC811 powder. Design capacity proposes
          10,000 t/a at 8,000 h/a, both ASSUMED.
      feeds:
        state: present
        evidence: Plant inlet and outlet lists 1,619 kg metal sulfates as solution, 856 kg NaOH, 453 kg
          LiOH·H2O, 6.3 kg ammonia make-up, 3,841 kg wash water and 83 kg oxygen taken up.
      product_grade_state:
        state: present
        evidence: Reference product fixes LiNi0.8Mn0.1Co0.1O2 with 48.27 wt% Ni and 7.13 wt% Li, packed
          dry at the plant gate. Limits for residual lithium, sulfate, sodium and magnetic particles are
          OPEN.
      route:
        state: present
        evidence: Route and evidence of operation selects hydroxide co-precipitation at 55 °C and pH 12,
          then firing with lithium hydroxide at 815 °C for 8 h in oxygen, over carbonate, solid-state,
          sol-gel and plasma routes.
      boundary:
        state: present
        evidence: Boundary and operations runs from sulfate solution to packed powder with nine steps
          inside, including ammonia stripping and sodium sulfate crystallisation. Making the sulfates
          and lithium hydroxide, electrode coating and cells are outside.
      assumptions:
        state: present
        evidence: Choices behind the table marks 1% precursor and 1% product losses, 2% NaOH excess and
          the wash water use as ASSUMED; the continuous tank is named as a combination of published runs.
      comparison:
        state: present
        evidence: Checks against sources and Energy compare 1.49 kg/kg sodium sulfate with 1.64 in the
          Argonne model, a 27.6% firing loss on both sides, and Argonne totals of 4.04 and 17.0 kWh/kg.
      target:
        state: present
        evidence: Recommendation and open points names a water and sodium sulfate sheet for the 10,000
          t/a case, with evaporator choice and power, heat and fresh water per tonne.
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: molar masses and composition, 10.279, 10.383 and 10.488
        kmol metal, every inlet and outlet line to 14,182.3 kg, the 0.71 and 1.80 mol/mol feed ratios,
        1.46 and 1.49 kg/kg sodium sulfate, the energy split to 17.0 kWh/kg, kiln heat of 1.34 and 1.37
        kWh/kg, 6,930 kWh/t evaporation, 86 m³ tank volume and the yearly flows. Library fit says no entry
        makes nickel sulfate, but the nickel compounds brief (#1195) now covers it and names this chain
        as consumer; the balance is unaffected.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [2] Tables 1, 4, 6 and 10 (1,020 GWh, 98.3 kt, 90.4 kt), the 27.6% loss and
        the unbalanced firing reaction; [3] about 4 kWh/kg, 12,500 gal/d and 10 wt% cake water; [6] project
        purpose; [7] 2,500 t/a; [8] kiln change and grades; [9] two lines with ammonia return, electric
        dryers and sodium sulfate dryers; [10] reliance on Chinese plants. The cells of [3] Table 8 (4.04)
        are missing from the text. Unreachable: patents [1], [5] and [11], HTTP 429; [12], excluded by
        robots.txt. The publisher page of [2] gave only a redirect; the manuscript was read.'
    open:
    - 'The brief asks that a process folder wait for metered energy by step, the sodium sulfate evaporator,
      purity and outlet, and the kiln oxygen flow, purity and recycle. Needed: these three inputs, or
      a decision to start with the model values marked as such.'
    - 'Sources not read: patent [1] (HTTP 429), which carries the matched feeds, precipitation, firing
      and product analysis; patents [5] and [11] (HTTP 429), which carry the industrial precursor evidence,
      the NMC622 firing and the continuous seed run; [12] (excluded by robots.txt), which carries the
      workplace limits; and the cells of [3] Table 8, which carry 4.04 kWh/kg. Needed: a check of these
      passages on the originals.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Buyer specification, residual lithium limits and the coated, single-crystal and NCA variants.
    - Wash ratio, dissolved metals, lithium loss and saggar life need plant or pilot data.
    - 'Allocation waits for the status of the sodium sulfate; the nickel sulfate link should point to
      the #1195 brief.'
---
# Lithium-ion cathode active material: NMC811 from metal sulfates and lithium hydroxide

**Unreviewed discovery brief for [#1112](https://github.com/ChemE-as-Code/process-library/issues/1112) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3.** No process ID is reserved. Calculation maturity and review are **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

**Proposed entry: NMC811, LiNi0.8Mn0.1Co0.1O2.** Nickel, cobalt and manganese sulfates are precipitated together as a mixed hydroxide, called the precursor. The precursor is mixed with lithium hydroxide and fired in oxygen.

What the evidence supports:

- **Route and conditions: usable.** One patent gives matched feeds, precipitation, firing and product analysis for NMC811 [1].
- **Sodium sulfate outweighs the product.** Each tonne of NMC811 leaves about 1.5 t of it, dissolved in about 11 t of water (*calculated*).
- **Energy: not usable yet.** Two models from the same laboratory give 4 and 17 kWh/kg [2, 3]. They cover different steps. We found no metered plant value.

## Reference product

**Functional unit: 1,000 kg of dry, uncoated NMC811 powder, packed at the plant gate.** The balance treats it as the pure compound.

Atomic masses are those of the `chemicals` package 1.5.2 [4], in g/mol: Li 6.941, Ni 58.6934, Mn 54.938, Co 58.9332, O 15.9994, H 1.00794, Na 22.98977, S 32.065, N 14.0067.

```text
Me     = 0.8 × 58.6934 + 0.1 × 54.938 + 0.1 × 58.9332 = 58.342
NMC811 = 6.941 + 58.342 + 2 × 15.9994                 = 97.282 g/mol
```

"Me" below means this 0.8/0.1/0.1 mixture of nickel, manganese and cobalt.

| Element | Pure compound, wt% (*calculated*) | Patent product CAM-2.1 [1, Table 1] |
| --- | ---: | ---: |
| Ni | 48.27 | 48.99 |
| Co | 6.06 | 6.30 |
| Mn | 5.65 | 5.34 |
| Li | 7.13 | 7.21 |
| O | 32.89 | not reported |

The patent prints no unit for these analyses. We read them as wt%, because they then fit the formula. They give a Ni:Co:Mn ratio of 80.4:10.3:9.4 and a Li:Me ratio of 1.00 (*calculated*).

**Quality.** The patent product has a median size of 11.1 µm, a tap density of 2.54 g/cm³ and 540 ppm moisture. It also carries 0.626 LiOH and 0.393 Li2CO3 as residual lithium [1, Table 1], again without a printed unit. As wt%, they hold 3.5% of a mole of lithium per mole of metal (*calculated*). A buyer's limits for residual lithium, sulfate, sodium and magnetic particles are **OPEN**.

**Variants**

- **NMC622**, LiNi0.6Mn0.2Co0.2O2. Same plant, but fired hotter (see below).
- **NCA**, for example LiNi0.8Co0.15Al0.05O2, 96.08 g/mol (*calculated*). Aluminium replaces manganese. Where the aluminium is added, and in what form, is **OPEN**. No NCA conditions are given here.
- **Coated or single-crystal grades.** These add a wash, a coating and a second firing, or a longer and hotter first firing [2, pp. 9, 19].

## Route and evidence of operation

| Route | Evidence | Decision |
| --- | --- | --- |
| **Hydroxide co-precipitation, then firing with lithium hydroxide** | Umicore describes the precursors used in [5] as its own mass-produced hydroxides or oxyhydroxides [5, Examples 18 and 19]. BASF fires NMC811 in a roller hearth kiln [1] | **Selected.** It is the route in the issue |
| Carbonate co-precipitation, then firing with lithium carbonate | Named as a usual precursor route in [5, col. 2, ll. 11–18] and modelled in [3]. No plant record found here | Variant. Releases CO₂ in the precursor and lithium steps |
| Solid-state mixing of separate metal compounds | Umicore explains that the metals must be mixed at atomic level, or the firing must be longer and hotter [5, col. 2, ll. 1–18] | Rejected. No plant record found here |
| Sol-gel | No plant record found here. Scale is **OPEN** | Rejected for lack of scale evidence |
| Plasma synthesis from solution | The US Department of Energy (DOE) assessed a project to demonstrate NMC811 by this route [6] | Later variant. Operation is **OPEN** |

**Named plants**

| Operator and site | What is documented | Limits |
| --- | --- | --- |
| BASF, Elyria, Ohio, USA | 2,500 t/a of nickel-cobalt cathode material at full capacity [7]. The plant made NMC111 and NMC523 at multi-tonne scale by January 2013 [8, PDF p. 3] | NMC811 still needed development there [8, PDF p. 4]. The precipitation route is not named. Present operation is **OPEN** |
| Ascend Elements, Hopkinsville, Kentucky, USA | Air permit for two precursor lines. Each has metal sulfate adjustment, precipitation with ammonia stripped and returned, electric precursor dryers and sodium sulfate dryers [9, PDF pp. 141–143] | A permit and a plan, not proof of operation. Metals come from battery scrap. Status is **OPEN** |

The BASF record also explains the kiln choice. Rotary tube furnaces contaminated the powder and were too short for lithium to react fully, so BASF changed to a tunnel-type kiln [8, PDF p. 4].

The International Energy Agency names NMC precursors among the most exposed parts of the battery supply chain, because they largely rely on Chinese plants [10]. An open record of one of those plants would be the best addition to this brief.

## Boundary and operations

**In:** metal sulfate solution, sodium hydroxide, ammonia, lithium hydroxide monohydrate, oxygen, nitrogen, water, power, heat. **Out:** NMC811, sodium sulfate, treated water, kiln and dryer off-gas, metal-bearing solids, spent saggars. **Outside:** making the sulfates and lithium hydroxide, electrode coating and cell assembly.

1. Adjust the mixed sulfate solution to Ni:Mn:Co 8:1:1.
2. Feed sulfate, sodium hydroxide and ammonia to a stirred tank under nitrogen. The hydroxide grows as round particles.
3. Filter and wash the precursor.
4. Dry and sieve it.
5. Strip ammonia from the filtrate and return it.
6. Remove trace metals, then evaporate the filtrate and crystallise sodium sulfate.
7. Mix the precursor with lithium hydroxide monohydrate and fill the ceramic trays, called saggars.
8. Fire in a roller hearth kiln under oxygen and cool in dry gas.
9. Crush, classify, remove magnetic particles and pack in dry air.

Steps 1–8 and the crushing follow [1] and [2, pp. 8–9]. Magnetic separation and dry-air packing are **ASSUMED**.

### Precipitation conditions

| Condition | NMC622 run [1, col. 10, ll. 49–67] | NMC811 run [1, col. 11, ll. 1–23] | NMC811 seed run, Umicore [11, Example 1, part 1-1] | Design value |
| --- | --- | --- | --- | --- |
| Temperature | 55 °C | 55 °C | 60 °C | 55 °C |
| pH | 11.9 | 12 | about 11.7 | 12 |
| Mean residence time | 8 h | 8 h | 6 h | 8 h |
| Metal in sulfate feed | 1.65 mol/kg | 1.65 mol/kg | 110 g/L | 1.65 mol/kg, or 9.6 wt% Me (*calculated*) |
| Sodium hydroxide feed | 25 wt% | 25 wt% | 400 g/L | 25 wt% |
| NH3 to metal, mol/mol | none stated | 0.71 (*calculated*) | 1 | 0.71 |
| Operation | Continuous, slurry withdrawn | Mother liquor withdrawn, stopped after 33 h | Continuous overflow, steady after 24 h | Continuous (**ASSUMED**) |

**The matched NMC811 run is not fully continuous.** Only mother liquor left the tank, so solids built up. The two other runs show continuous operation: one for NMC622, one for NMC811 at 10 L. A continuous plant at the design values is therefore our combination, not a published run.

**Ammonia ratio.** The patent feeds metal solution and alkali solution at a flow ratio of 1.8. The alkali is 6 parts of 25 wt% NaOH and 1 part of 25 wt% NH3. We read both ratios as mass ratios (**ASSUMED**). Per kg of alkali:

```text
Me   = 1.8 × 1.65             = 2.970 mol
NaOH = 6/7 × 250 / 39.997     = 5.358 mol → 1.80 mol/mol Me
NH3  = 1/7 × 250 / 17.031     = 2.097 mol → 0.71 mol/mol Me
```

The reaction needs 2.00 mol NaOH. A separate NaOH feed that holds the pH must supply the rest. The patent does not give its amount.

### Firing conditions

| Condition | NMC811 [1, col. 11, ll. 50–67] | NMC622 [5, col. 10, ll. 41–45 and Table 4] | Design value |
| --- | --- | --- | --- |
| Lithium source | LiOH·H2O | LiOH | LiOH·H2O |
| Li:Me charged, mol/mol | 1.04 | 1.02–1.04 | 1.04 |
| Temperature | 815 °C | 880 °C | 815 °C |
| Time | 8 h in the heating zone | 10 h | 8 h |
| Atmosphere | Pure oxygen, forced flow | Air [5, general preparation method] | Oxygen |
| Load | 4 kg per saggar | not given | 4 kg per saggar |

**Oxygen flow is the least certain input.** The reaction takes up only 0.083 kg per kg of product (*calculated*). The Argonne model supplies 3 kg/kg [2, Table 1], or 36 times as much. The patent allows 0.5–15 m³/h per kg of material at 298 K and 1 atm [1, col. 5, ll. 4–13]. Over 8 h that is 5–157 kg/kg (*calculated*). The flow carries water vapour away, so a plant would recycle it. The recycle rate is **OPEN**.

## Balance per 1,000 kg of NMC811

```text
MeSO4 + 2 NaOH → Me(OH)2 + Na2SO4
Me(OH)2 + LiOH·H2O + 0.25 O2 → LiMeO2 + 2.5 H2O
```

The second reaction raises the metal from an average charge of +2 to +3. That is why it needs oxygen. The patent calls its air-dried precursor an oxyhydroxide [1, col. 11, ll. 18–22]. If so, part of this oxygen is taken up in the dryer and not in the kiln. The plant total does not change.

Molar masses in g/mol: MeSO4 154.404, Me(OH)2 92.357, NaOH 39.997, Na2SO4 142.042, NH3 17.031, LiOH 23.948, LiOH·H2O 41.964, H2O 18.015, O2 31.999.

**Choices behind the table**

| Choice | Value | Basis |
| --- | --- | --- |
| Metal lost as fine precursor in filtration and washing | 1% of feed | **ASSUMED**. The Argonne model also passes 99.0% in this step [2, Table 4] |
| Metal lost as NMC811 dust and scrap | 1% of kiln output | **ASSUMED** |
| NaOH charged | 2.04 mol/mol Me, 2% excess | **ASSUMED** |
| Ammonia stripped and returned | 95%, as 25 wt% solution | 95% from [2, Table 1], strength **ASSUMED** |
| Wash water | Half the water fed to precipitation | Share from [2, Table 1]. Its application here is **ASSUMED** |
| Water in the washed cake | 10 wt% | Model input in [3, Table 2] |
| Lithium above Li:Me = 1.00 | Leaves the product as LiOH | **ASSUMED**, see below |

```text
Product         1,000 / 97.282          = 10.279 kmol Me
Through kiln    10.279 / 0.99           = 10.383 kmol Me
Fed as sulfate  10.383 / 0.99           = 10.488 kmol Me
Metal solution  10.488 / 1.65 × 1,000   = 6,356.5 kg
NaOH            2.04 × 10.488 × 39.997  = 855.8 kg
NH3 circulating 0.706 × 10.488 × 17.031 = 126.1 kg, of which 6.3 kg is make-up
LiOH·H2O        1.04 × 10.383 × 41.964  = 453.1 kg
O2 taken up     0.25 × 10.383 × 31.999  = 83.1 kg
```

### Plant inlet and outlet

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Metal sulfates, as MeSO4 | 1,619.4 | **NMC811** | **1,000.0** |
| Water in the sulfate solution | 4,737.0 | NMC811 dust and scrap | 10.1 |
| NaOH | 855.8 | Precursor fines, dry | 9.7 |
| Water in the NaOH solution | 2,567.3 | Na2SO4 in filtrate | 1,489.8 |
| NH3 make-up | 6.3 | Free NaOH in filtrate | 16.8 |
| Water with the NH3 make-up | 18.9 | NH3 not recovered | 6.3 |
| Wash water | 3,841.4 | Water in filtrate, after stripping | 11,058.1 |
| LiOH·H2O | 453.1 | Water from the precursor dryer | 106.6 |
| O2 taken up | 83.1 | Water from the kiln | 475.1 |
| | | Excess lithium, as LiOH | 9.9 |
| **Total** | **14,182.3** | **Total** | **14,182.3** |

Totals come from unrounded values, so the rounded outlet lines add to 14,182.4. The sulfates are 1,298.5 kg NiSO4, 162.6 kg CoSO4 and 158.4 kg MnSO4.

The returned ammonia solution (119.8 kg NH3 in 359.4 kg water) circulates inside the plant and is not in the table. Oxygen beyond the uptake, nitrogen and air also pass through unchanged and are left out.

### Element check

| Element, kg | In | NMC811 | Dust and scrap | Precursor fines | Filtrate | Excess lithium |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ni | 492.47 | 482.67 | 4.88 | 4.92 | 0 | 0 |
| Mn | 57.62 | 56.47 | 0.57 | 0.58 | 0 | 0 |
| Co | 61.81 | 60.58 | 0.61 | 0.62 | 0 | 0 |
| Li | 74.95 | 71.35 | 0.72 | 0 | 0 | 2.88 |
| Na | 491.88 | 0 | 0 | 0 | 491.88 | 0 |
| S | 336.30 | 0 | 0 | 0 | 336.30 | 0 |

Hydrogen (1,304.6 kg) and oxygen (11,357.5 kg) also agree between inlet and outlet. **The balance closes by construction**, because it uses pure compounds. Closure shows that the arithmetic is right, not that a plant runs this way. Metals dissolved as ammonia complexes in the filtrate are set to zero; the real loss is **OPEN**.

### Checks against sources

- **Firing loss.** With Li:Me at 1.00, the reaction gives a mass loss of 27.6% (*calculated*: 1 − 97.282 / (92.357 + 41.964)). The Argonne model uses 27.6% [2, Table 6]. This is a net loss: water leaves and oxygen is taken up. The water alone is larger, 0.463 kg per kg of NMC811 against a net loss of 0.381 kg.
- **Sodium sulfate.** Sulfur enters only with the metal sulfates, so the limit is 1 mol Na2SO4 per mol of metal fed. That is 1.46 kg/kg without metal losses and 1.49 kg/kg with ours (*calculated*). The Argonne model reports 98.3 kt for 60 kt of product, or 1.64 kg/kg [2, Table 10]. Its material efficiencies (steps 3–6, 10 and 14–20) and 2% scrap raise the metal feed by 6% [2, p. 10 and Table 4], which gives at most 1.55 kg/kg (*calculated*). **The other 0.09 kg/kg has no sulfur source in the model's listed inputs and is OPEN.**
- **NaOH for trace metals.** The model adds NaOH at 20 mol% of the sulfate and states that this forms more sodium sulfate [2, p. 8 and Table 1]. NaOH brings sodium but no sulfur. It can only convert sulfate that came in with the dissolved metals, which the limit above already counts. The rest stays as NaOH, unless an acid neutralises it. Sulfuric acid would be a new sulfur source and would add sodium sulfate. Our balance includes neither this NaOH nor an acid.
- **Lithium.** The patent charges 1.04 mol Li per mol Me, yet its product analysis gives 1.00. About 4% of the lithium is missing from the solid. The Argonne model also assumes a 3% excess, lost by sublimation [2, p. 9]. How much goes to vapour, saggars or analytical error is **OPEN**.
- **Printed reaction.** The firing reaction in [2, eq. 2] shows no oxygen and 2 H2O, so its hydrogen does not balance. Use the reaction above.

### Water, sodium sulfate and off-gas

- **Mother liquor and wash water are different streams.** Precipitation water is 7,683 kg, including the returned ammonia solution. Washing adds 3,841 kg. The mother liquor alone holds 16 wt% Na2SO4, and the mixed filtrate 11 wt% (*calculated*). Keeping them apart saves evaporation.
- **Wash water may be higher.** The other Argonne model uses 12,500 US gallons a day for 6,500 kg of product, in the carbonate route [3, PDF p. 7]. That is 7.3 kg/kg (*calculated*), against 3.8 here.
- **Fresh water.** If the evaporator condensate is clean enough to reuse, the net need falls sharply. The Argonne model consumes 90.4 kt of water for 60 kt of product [2, Table 10], or 1.5 kg/kg. Condensate quality is **OPEN**.
- **Sodium sulfate has no assured buyer.** The Argonne authors know of no agreed outlet in the United States [2, pp. 8–9]. Its metal content decides whether it is a product or a waste.
- **Kiln off-gas** is oxygen with 475 kg of water and lithium vapour. It holds no CO₂ from the reaction.
- **Lithium carbonate instead of hydroxide** needs 399 kg Li2CO3 and releases up to 238 kg CO₂ per tonne at the same Li:Me ratio (*calculated*).

## Energy

**Metered plant energy is OPEN.** Both totals below are models.

| Source | Product and scale | kWh per kg | Covers |
| --- | --- | ---: | --- |
| Argonne 2017 [3, Table 8] | NMC333, hydroxide route, 6.5 t/d | 4.04 | Reactor, dryer, kiln. No sodium sulfate recovery and no building energy listed |
| Argonne 2026 [2, Table 10] | NMC811, polycrystalline, 60 kt/a | 17.0 (*calculated*: 1,020 GWh / 60 kt) | Precursor and cathode plant, sodium sulfate crystals, coating, second firing, buildings |

**Where the 17 kWh/kg goes.** Reference [2, Tables 3 and 4] lists power for a 10 kt/a line. One MW running all year is 0.876 kWh/kg (*calculated*).

| Part | MW | kWh per kg |
| --- | ---: | ---: |
| Sodium sulfate crystallisation | 3.7 | 3.24 |
| Precipitation | 1.9 | 1.66 |
| All other listed steps, without the kilns | 1.86 | 1.63 |
| Both firings, by difference | 3.27 | 2.86 |
| Secondary equipment, 25% of the parts above | 2.68 | 2.35 |
| Heating, ventilation and other utilities | 6.0 | 5.26 |
| **Total** | **19.4** | **17.0** |

The kiln row is what remains after the others, so it carries their errors. It comes from the model's reported total, so we have not corrected it for the kiln water discussed below. **More than 40% of the total is secondary equipment and building services**, which are set by general factors.

**Kiln heat for our case** (*calculated* with the method and constants of [2, eqs. 13–17 and Table 6], except for the water). Per kg of NMC811 leaving the kiln, at Li:Me 1.00, from 20 to 815 °C:

```text
Product         1 kJ/(kg·K) × 795 K                            =   795 kJ
Saggar          5 kg / (4 kg × 0.724) × 1 kJ/(kg·K) × 795 K    = 1,373 kJ
Water formed    2.5 × 18.015 / 97.282                          = 0.463 kg
Water           2,600 kJ/kg × 0.463 kg                         = 1,204 kJ
Sum             3,371 kJ / 0.70 efficiency / 3,600             =  1.34 kWh/kg
```

**The water comes from the reaction, not from the mass loss.** The model takes the net loss of 27.6% as water [2, eq. 17]. That misses the 0.082 kg of oxygen taken up, which hides the same mass of water: 0.381 + 0.082 = 0.463 kg. The correction adds 0.08 kWh/kg.

Per kg of packed product, the balance above has 0.475 kg of kiln water and a charge of 1.412 kg. They include the 4% extra lithium hydroxide and the 1% scrap. The sum is then 1.37 kWh/kg.

With 10 kg per saggar and 775 °C, the values in the model, the 1.34 kWh/kg falls to 0.98 kWh/kg. The load alone gives 1.01 and the temperature alone 1.29. **Saggar load therefore matters more than temperature.** The figures leave out shell and conveyor losses, the heat of reaction, heating the water vapour to kiln temperature and the oxygen flow. They are partial sums, not kiln ratings. A saggar mass of 5 kg at a 4 kg load is **ASSUMED**.

**Evaporation.** The filtrate holds 11.06 t of water per tonne of product. The latent heat at 101.325 kPa is 2,256.5 kJ/kg [4, IAPWS-95 functions], so a single evaporation needs 6,930 kWh/t (*calculated*, without feed heating, boiling-point rise or losses). The model charges 3,240 kWh/t for its own stream. A plant would need multiple effects, vapour recompression or less water. Choose this step before any other utility.

**Oxygen and nitrogen.** Oxygen at 3 kg/kg is 3 t per tonne of product. Its supply energy is not in the table. The model uses 0.65 mol of nitrogen per mol of precursor [2, Table 1]; plant use is **OPEN**.

## Design capacity

**Proposed: 10,000 t/a** (**ASSUMED**), the size of the reference line in [2, Table 2] and four times the Elyria plant [7]. At 8,000 h/a (**ASSUMED**), *calculated* flows are:

| Stream or item | Value |
| --- | ---: |
| Ni in sulfate feed | 4,925 t/a |
| LiOH·H2O | 4,530 t/a |
| NaOH, 100% | 8,560 t/a |
| Na2SO4 | 14,900 t/a |
| Precipitation volume at 8 h residence | about 86 m³ |

The volume uses 10.28 t of slurry per tonne of product and a slurry density of 1,200 kg/m³ (**ASSUMED**). It is working volume and needs several tanks.

## Hazards

This section names topics for a hazard study. It is **not a safety assessment** and gives no assurance.

- **Metal dust.** US workplace limits, as 8-hour averages, are 1 mg/m³ for nickel compounds and 0.1 mg/m³ for cobalt metal, dust and fume. Manganese compounds have a ceiling of 5 mg/m³ [12]. Dry precursor, NMC811 powder and saggar handling all release dust. Other countries may set lower limits.
- **Ammonia.** The US limit is 50 ppm [12]. The alkaline filtrate gives off ammonia at the filters, tanks and stripper.
- **Caustic materials.** Sodium hydroxide solution, lithium hydroxide dust and residual lithium on the product are alkaline.
- **Hot oxygen.** The kiln, ducts and dust filters need materials suited to oxygen service.
- **Effluent.** Ammonia keeps nickel and cobalt dissolved. Upsets in stripping can therefore pass metals to the water treatment.

## Library fit

| Item | Relation |
| --- | --- |
| [LFP battery cells](864-lfp-battery-cells.md) | Cell assembly. Its NMC variant is the **consumer**; the LFP reference cell does not use this product |
| [Battery electrolyte](1107-lithium-ion-battery-electrolyte.md) | Sister material for the same cells |
| [Lithium hydroxide](1069-lithium-compounds.md) | Supplies LiOH·H2O |
| [Cobalt refining](776-cobalt-refining.md) | Supplies cobalt sulfate. We need 618 t/a of cobalt, about 12% of its proposed 5,000 t/a (*calculated*) |
| [Manganese sulfate](1629-manganese-sulfate.md) | Feed grade only. Battery grade is outside that brief |
| [Primary nickel](786-primary-nickel.md) | Stops at matte. **No library entry makes nickel sulfate**, the largest feed |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Sodium hydroxide |
| [ammonium-hydroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-hydroxide-1) | Ammonia solution |
| [asu-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1), [oxygen by VPSA](1640-oxygen-vpsa.md) | Oxygen. The purity the kiln needs is **OPEN** |
| [Sodium sulfate](1364-sodium-sulfate-sodium-sulfide.md) | Pattern for crystallisation and a possible outlet |
| [#1108 battery recycling](https://github.com/ChemE-as-Code/process-library/issues/1108) | Possible source of mixed sulfate solution, and receiver of scrap |

Buying the metals as solution avoids crystallising and dissolving them again, but only works next to a refinery. Agree on this hand-over with the cobalt and manganese entries.

**Allocation is OPEN.** Follow the [system model](../system-model.md#2-multi-functionality) once the status of the sodium sulfate is known.

## Recommendation and open points

**Keep P3.** Route, conditions and material balance are ready for a screening model. A process folder should wait for points 1 to 3.

1. **Metered energy** by step, with kiln, crystalliser and buildings listed separately.
2. **Sodium sulfate**: evaporator type, purity, metal content and outlet.
3. **Kiln oxygen**: flow, purity and recycle.
4. **NaOH excess and dissolved metals** at the design pH and ammonia ratio, with the NaOH for trace metals and any acid used to neutralise it.
5. **Wash water** needed for the sulfate and sodium limits, and reuse of condensate.
6. **Lithium loss** and its effect on saggars and off-gas treatment. Saggar life in the model is 500 h [2, Table 6].
7. **Yield by step** from a plant in steady operation.
8. **Named NMC811 plant** with an open record of capacity and output.
9. **Buyer's specification**, including residual lithium.
10. **NCA**: aluminium source, feed point and firing conditions.

**Next bounded deliverable:** a water and sodium sulfate sheet for the 10,000 t/a case. It should compare separate and mixed treatment of mother liquor and wash water, choose an evaporator, and give power, heat and fresh water per tonne.

## Source register

Sources were accessed on 2026-12-30. Facts are restated in our own form. No text, table or figure is reproduced.

| # | Source and place used | Licence and reuse |
| --- | --- | --- |
| 1 | BASF, [US 12,176,514 B2](https://patents.google.com/patent/US12176514B2/en), *Process for making an electrode active material*. Columns and lines checked on the page scan | Patent text, no reuse licence assumed. Facts only |
| 2 | K. W. Knehr et al., *A Technoeconomic Analysis of Poly- and Single-Crystalline NMCxyz from Material Synthesis to Battery Pack Design*, J. Power Sources 677 (2026), [doi:10.1016/j.jpowsour.2026.240032](https://doi.org/10.1016/j.jpowsour.2026.240032), [accepted manuscript at OSTI](https://www.osti.gov/servlets/purl/3367717). Manuscript page numbers | Manuscript by a US national laboratory, no open licence assumed. Facts only. Model, not plant data. Its text on p. 23 gives 1 GWh/year where Table 10 gives 1,020; we use the table |
| 3 | Argonne National Laboratory, *Cost and Energy Demand of Producing* NMC cathode material (2017), [manuscript at OSTI](https://www.osti.gov/servlets/purl/1368567), Tables 2, 3 and 8 and PDF p. 7 | As [2] |
| 4 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` and `iapws`. The water functions implement IAPWS R6-95, which was not read | MIT |
| 5 | Umicore, [US 9,954,226 B2](https://patents.google.com/patent/US9954226B2/en), col. 2, Examples 18 and 19, Table 4 | As [1] |
| 6 | US DOE, [page on the final assessment DOE/EA-2223](https://www.energy.gov/node/4837176), PlusCAM project. The assessment itself was not read, and the project's savings claims are not used | US government work |
| 7 | US DOE, [BASF Catalysts opens cathode production facility](https://www.energy.gov/cmei/success-stories/articles/eere-success-story-basf-catalysts-opens-cathode-production-facility) | US government work |
| 8 | BASF, [final report for DE-EE0000563](https://www.osti.gov/servlets/purl/1087718), 30 January 2013, *Process for Low Cost Domestic Production of LIB Cathode Materials* | Contractor report, no open licence assumed. Facts only |
| 9 | US DOE, [final assessment DOE/EA-2205](https://netl.doe.gov/sites/default/files/2024-05/ProjectApex_Final_EA_for_DOE_Concurrence_and_NETLSignature5-17-24.pdf), May 2024, with Kentucky air permit V-22-034 | US government work with a state permit attached. Facts only |
| 10 | International Energy Agency, [Global EV Outlook 2026, electric vehicle batteries](https://www.iea.org/reports/global-ev-outlook-2026/electric-vehicle-batteries) | CC BY 4.0 |
| 11 | Umicore, [US 12,401,030 B2](https://patents.google.com/patent/US12401030B2/en), Example 1. Read as Google Patents text; the scan did not load, so no columns are given | As [1] |
| 12 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | US government work |

**Set aside, no values used**

- The ecoinvent listing in #1112 is a lead only. It was not opened and nothing here comes from it.
- [Slug-flow NMC811 paper](https://doi.org/10.1021/acsomega.2c05521), laboratory scale, CC BY-NC-ND.
- Two simulation papers on NMC kilns, [2025](https://doi.org/10.1016/j.csite.2025.106881) (CC BY-NC-ND) and [2026](https://doi.org/10.1016/j.tsep.2026.104879) (CC BY-NC). They may help with point 1.
- Electricity demand in [9]. The 905,000 kWh/a printed there looks too small for a plant with electric dryers that is meant to supply 250,000 cars a year.
