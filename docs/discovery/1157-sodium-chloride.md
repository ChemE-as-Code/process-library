---
stage: design-brief/v1
issue: 1157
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
    document: 1157-sodium-chloride.md
    issue: 1157
    author: claude
  sha256: 6dfd50daf650003e0475722f7f01fd560464b12c13842ce44d16d90e35ec02d9
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is 1,000 kg of salt counted dry, or 1,025.6 kg as delivered. The reference
          size is one train of 1.25 Mt/a, 156 t/h over 8,000 h/a, with split and hours ASSUMED.
      feeds:
        state: present
        evidence: Mass balance takes 4,035.6 kg raw brine with 5.45 kg lime, 2.31 kg soda ash and 2.85
          kg carbon dioxide per tonne. Energy adds 0.84 t steam and 71 kWh.
      product_grade_state:
        state: present
        evidence: The property table gives undried industrial salt for membrane cells at 99.9 wt% NaCl
          dry basis and 2.5 wt% moisture after the centrifuge, loaded in bulk.
      route:
        state: present
        evidence: Route choice selects solution-mined vacuum salt in four effects. Vapour recompression
          is the main variant; rock and solar salt are comparators.
      boundary:
        state: present
        evidence: Boundary holds solution mining, purification, evaporation, centrifuging and mother liquor
          return inside. Steam raising, well drilling, drying, reagents, purge treatment and cavern closure
          are outside.
      assumptions:
        state: present
        evidence: 'Marked: equal split of 2.5 Mt/a, 8,000 h/a, densities at 20 °C, equal effects, absolute
          steam pressure and 90% boiler efficiency.'
      comparison:
        state: present
        evidence: Checks sets 2.86 t evaporation beside 3.1 t in the Dutch study and 2.75-2.77 t in a
          second patent, and the brine analysis beside the study's. Carbon dioxide is 114 against 116
          kg/t for Hengelo.
      target:
        state: present
        evidence: Next step and priority names a block balance of the vacuum-salt loop with explicit mother-liquor
          recycle, in four-effect and recompression cases.
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Running the printed script reproduces the brine, purge, reagent,
        sludge and 2,859 kg evaporation figures, the ion residuals, the purified brine and standalone
        columns, 3.49 t well water, 1.83 GJ steam heat, 114 kg CO2, 207-227 kWh/t for recompression, the
        rock salt and seawater figures and the train flows. Users match their entries: chlor-alkali-1
        1.71, soda-ash-1 5.78, sodium-chlorate-1 0.550, copper-i-chloride-1 2.55 and potassium-chloride-1
        3.155 kg/kg. The brief states where its steam and heat sources disagree.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] plant table, two units of four evaporators at Hengelo, 120/95/70/50 °C,
        steam at 3.3 bar and 150 °C, 71 kWh/t, 79 TJ/Mt, 2.5% moisture, 291 kt CO2, Tables 6 and 9; [4]
        9% steam saving and 1.66 Mt/a; [6] market shares and prices; [8] room and pillar mining; [9] and
        [10] seawater figures; [12] by recalculation. The table of [1] prints 3,000 kt for Hengelo; the
        brief''s 2,500 kt fits the licences and the 37% share. Not in the text: Figure 1 of [1]. Unreachable:
        patents [2] and [5], HTTP 429; [3] and [7], landing pages only; [11] and [13], excluded by robots.txt.'
    open:
    - 'Sources not read: patent [2] (HTTP 429), which alone carries the ion balance; patent [5] (HTTP
      429), the recompression case; [3] (landing page only), the salt grades and energy ranges; [7] (landing
      page only), the rock salt energy; Figure 1 of [1] (not in the retrieved text), the 0.84 t steam,
      3.1 t evaporation and 3.3 t well water; [11] and [13] (excluded by robots.txt), the Polish power
      figure and the gas emission factor. Needed: a check of these passages, [2] and Figure 1 of [1] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Purified brine for soda-ash-1 waits for a sourced standalone purification and a check of the 26
      wt% NaCl.
    - Measured brine, purge and sludge data, and the purification scheme and output of Hengelo today.
    - Crystal growth, boiling-point rise, wash water, purge outlet and the hazard study.
---
# Sodium chloride: undried vacuum salt for chlor-alkali

**Unreviewed discovery brief** for
[#1157](https://github.com/ChemE-as-Code/process-library/issues/1157) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity: **not assessed**.

**Recommendation: model vacuum salt made from solution-mined brine in a four-effect evaporator, with the works at Hengelo (Netherlands) as
the reference.** Vapour recompression is the main variant. Rock salt and solar salt stay comparators.

What the evidence supports:

- **Route: commercial and verified.** Hengelo made about 2.5 Mt in 2016 [1, Table 1, p. 8], as we read its table ([why](#evidence-of-commercial-scale)).
- **Mass balance: closes on every ion the patent states.** An Akzo patent gives them for 1,000 kg of product [2, 4:52–5:15]. It leaves sodium as the
  remainder, so our sodium line follows from charge balance and is no independent test. The water line is also our
  calculation: **2.86 t evaporated per tonne**, against 3.1 t in a Dutch study and 2.75–2.77 t in a second patent.
- **Energy: about 0.84 t of steam and 71 kWh per tonne** [1, Figure 1, p. 15]. The study's own heat figure is 18% lower than this steam implies.
- **The library's large salt users do not buy this product today.** `chlor-alkali-1` takes rock salt and `soda-ash-1` takes brine. Supplying
  brine to `soda-ash-1` needs a purification that runs without the evaporator. We have **no balance for that**: the patent's purification uses
  returned mother liquor. See [below](#purified-brine-as-a-product-not-shown).
- **Quick win:** two assumed electricity figures in the library can be replaced with sourced ones. See [below](#a-quick-win-in-the-background-data).

Numbers in brackets point to the [source register](#source-register); "4:52" means column 4, line 52 of a patent. *Calculated* values come from
the [script](#calculation), **ASSUMED** marks our own choices, and **OPEN** marks a gap. t is a metric tonne.

## Product

**Functional unit: 1,000 kg of salt, counted dry, loaded in bulk at the works.** At 2.5% moisture this is 1,025.6 kg as delivered.

| Property | Reference | Basis |
|---|---|---|
| Grade | Industrial salt for membrane chlor-alkali cells | About 90% of Hengelo's output goes to chlor-alkali [1, p. 16] |
| NaCl, dry basis | 99.9 wt% | 998.8 kg in the balance below, *calculated* from [2, 5:6–7]. Typical vacuum salt has 99.95% [3, Table 2.3, p. 32] |
| Sulfate, calcium, magnesium | 0.04%, 0.0012%, 0.0001% | Typical values, not limits [3, Table 2.3, p. 32] |
| Moisture | 2.5 wt% after the centrifuge | [1, p. 12] |
| Anticaking agent | **Left out of the balance** | Sodium ferrocyanide decahydrate at 2–20 ppm is usual [3, pp. 180–181]. AkzoNobel used iron(III) meso-tartrate for its own cells [3, p. 182] |
| Particle size, bromide, iodide, organics | **OPEN** | |

**Reference size: one evaporator train of 1.25 Mt/a, 156 t/h over 8,000 h/a.** Hengelo has two evaporation units with four evaporators each
[1, p. 34]. An equal split of 2.5 Mt/a and the hours are **ASSUMED**. An older record for the Akzo salt plant gives 1.66 Mt/a at 5,454 t/d [4], which is
7,305 h/a (*calculated*).

**Variant: dried salt** at about 0.15% moisture for food and water softening, roughly 30% of Dutch output [1, Figure 1, p. 15].

## Route choice

| | **Vacuum salt, four effects** | Vacuum salt, vapour recompression | Rock salt | Solar salt |
|---|---|---|---|---|
| NaCl, dry basis [3, Table 2.3, p. 32] | 99.95% | 99.95% | 93–99% | 99%, washed |
| Feed per tonne | 4.04 t raw brine | 3.8 t purified brine [5, Tables I and II] | Rock in place; recovery **OPEN** | About 40 t seawater |
| Water evaporated per tonne | 2.86 t | 2.75–2.77 t | None | Most of the seawater, by sun and wind |
| Steam per tonne | 0.84 t [1, Figure 1, p. 15]; range 0.7–1.4 t [3, p. 65] | About 0.04 GJ | None reported | None |
| Electricity, kWh/t | 71, mining included | 207–227, mining included | 14 (US, 1982) | **OPEN** |
| Decision | **Reference** | **Main variant** | Comparator; keep as background data | Comparator |

- **Why vacuum salt.** European membrane plants mostly used it in 2011 [3, p. 32]. It is a chemical process with a flowsheet, while rock and solar
  salt are mining and pond operations. It is also the only route for which we found an open balance.
- **What speaks against it.** It is a small part of the US market: 9% of salt sold, against 44% brine, 38% rock salt and 9% solar [6, p. 1].
  It costs about five times as much as rock salt there, 260 against 54 USD/t [6, p. 1].
- **Purity has a value downstream.** Brine filter sludge falls from 15–45 kg per tonne of chlorine with rock salt to
  0.02–1.1 kg with vacuum salt [3, Table 3.2, p. 58].

**How the comparator numbers were made**

- **Rock salt electricity, 13.7 kWh/t:** 164.8 million kWh bought by the US rock salt industry in 1982 [7, Table 3b, p. 14D-8], divided by
  13,285.5 thousand short tons shipped, or 12.05 Mt [7, Table 6, p. 14D-11]. It is an old industry average. Shipments include some salt sold as brine and some from other
  industries. Mining is by room and pillar with drilling and blasting [8, p. 27].
- **Rock salt fuel:** in 1977 at least 0.6 L of light fuel oil and 3.0 m³ of gas per tonne, from [7, Table 7b, p. 14D-14; Table 6, p. 14D-11].
  Heavy oil and all 1982 quantities were withheld, so the total is **OPEN**.
- **Seawater:** 1 / (0.035 × 0.85 × 0.83) = 40 t/t. Seawater has 35 g/kg of dissolved salts, and 85% of them are sodium and chloride ions [9]. We count these as NaCl (**ASSUMED**; there is
  more chloride than sodium, so this is slightly high). About 83% of the NaCl crystallises before the bittern is drawn off [10, section on secondary salts].

## Evidence of commercial scale

- **Output:** the Dutch study lists plants of 2,500 and 3,000 kt for 2016 [1, Table 1, p. 8]. **Its table appears to swap the two names.** It puts the 2,500 kt
  against Delfzijl, but on the three Twenthe-Rijn licences, which together gave 2,450 kt. The same study places the Hengelo wells under Twenthe-Rijn
  [1, p. 30], and its Table 2 gives Hengelo 37% of production, which also fits 2,500 of 6,650 kt. We therefore read Hengelo as 2,500 kt.
- **Output after 2016 and the permitted capacity** are **OPEN**: the sources we found have no open licence and are [set aside](#source-register).
- **Vapour recompression** runs on one Dutch production line [1, p. 12]. The study calls the units at Hengelo and Delfzijl small pilots [1, p. 25].
  A plant in Czerwionka-Leszczyny, Poland, uses it on coal-mine brine [11, Introduction].

**Deployment: verified, commercial and running at the time of the sources.**

## Boundary

**Inside**

1. **Solution mining.** Water goes down a well at 17 bar [1, p. 11] and dissolves salt. A blanket fluid such as diesel is used in the well [1, p. 18].
2. **Brine purification.** Lime removes magnesium. Soda ash and carbon dioxide remove calcium. Returned mother liquor brings sulfate, which takes out more
   calcium as gypsum [2, 4:57–68].
3. **Evaporation** in four effects at about 120, 95, 70 and 50 °C [1, p. 34].
4. **Centrifuging** to 2.5% moisture [1, p. 12].
5. **Mother liquor:** 94% by volume returns to purification, and a small purge leaves [2, 4:56–62 and 5:9–15].

**Entering:** rock salt in the ground, water, lime, soda ash, carbon dioxide, steam, electricity, cooling water.

**Leaving:** salt; purification sludge; purge liquor; process condensate, which goes back to the wells; condenser cooling water.

**Outside:** raising steam, drilling wells, drying and packing, making the reagents, treating the purge, closing caverns.

**Build solid salt first, as one linked system.** Steps 2 to 5 form a loop, because the mother liquor of step 5 goes back to step 2. Purified brine for
`soda-ash-1` is a possible second product, but steps 1 and 2 of this balance cannot simply be cut off to make it.

### Purified brine as a product: not shown

**The patent's purification depends on the evaporator.** For 1,000 kg of salt, 1.814 m³ of mother liquor returns to it [2, 4:56–62]. That liquor brings
880 mol of sulfate, 85% of all sulfate entering the vessel, and 35% of the chloride in the purified brine. The sulfate helps to remove calcium as gypsum.

| | Purified brine in the patent, with recycle | Raw brine alone, softened with lime and soda ash |
|---|---:|---:|
| Status | Ions from the patent [2, 4:68–5:5]; mass *calculated* | **ASSUMED** scheme, ideal; *calculated* |
| NaCl | 24.7 wt% | 25.5 wt% |
| Sodium sulfate | 2.1 wt% | 0.55 wt% |
| Potassium chloride | 0.8 wt% | Not removed; about 0.07 wt% |
| Soda ash per tonne of salt | 2.3 kg | 13.2 kg |

- **Neither column reaches the 26 wt% NaCl that `soda-ash-1` assumes.** That value is an assumption there too (its D-003), not a measured supply.
- **What 26 wt% would take:** from the right-hand column, removing about 76 kg of water or dissolving about 27 kg more salt, per 1,000 kg of vacuum salt in the
  main balance. A stronger raw brine would also do it. None of these is in our balance.
- **The right-hand column is a scoping estimate, not a design.** It assumes that lime removes all magnesium and soda ash all calcium, without excess reagent, gypsum or
  brine lost with the sludge.
- **OPEN:** a sourced standalone purification, its outlet strength, and the sulfate and calcium limits of the soda ash plant.
- **Drawing brine from the loop** instead would carry its sulfate and potassium out, and would change the reagents, purge and evaporation given below.

## Mass balance

**Basis: the comparative example of US 5,221,528** [2, 4:47–5:15]. It describes the conventional process for 1,000 kg of salt. The patentee, Akzo, then owned
Hengelo, but **the patent names no plant**.

| In | kg | Out | kg |
|---|---:|---|---:|
| Raw brine, 3.365 m³ | 4,035.55 | **Salt, dry** | **1,000.00** |
| Calcium hydroxide, 73.5 mol | 5.45 | Moisture in the salt | 25.64 |
| Sodium carbonate, 21.8 mol | 2.31 | Gypsum, 104.1 mol | 17.92 |
| Carbon dioxide, 64.7 mol | 2.85 | Calcium carbonate, 85.5 mol | 8.56 |
| | | Magnesium hydroxide, 8.4 mol | 0.49 |
| | | Purge liquor, 0.108 m³ | 134.42 |
| | | **Water evaporated, by difference** | **2,859.12** |
| **Total** | **4,046.16** | **Total** | **4,046.15** |

**The table is for the whole loop.** The returned mother liquor, 1.814 m³ or about 2,258 kg, stays inside and is not shown. The reagents and sludge hold only with this recycle.

The decimals are for checking the sums, not a claim of accuracy. The last digit differs by rounding.

- **From the patent:** volumes of brine and purge, and the moles of every ion.
- **Calculated:** masses, from the moles and a density. The Laliberté model gives 1,199 kg/m³ for the raw brine and 1,245 kg/m³ for the purge [12], both at 20 °C (**ASSUMED**;
  the patent gives no temperature).
- **Raw brine:** 25.2 wt% NaCl and 2,981 kg of water. **Purge:** 30.9 kg NaCl, 7.4 kg Na₂SO₄, 2.8 kg KCl, 0.2 kg other salts and 93.2 kg water.
- **The salt loss is 3.2%** of the chloride fed.
- **The total closes by construction,** because water is found by difference. The ions the patent states are the real test.

| Ion, mol | In | Out in salt | Out in sludge | Out in purge | In − out |
|---|---:|---:|---:|---:|---:|
| Chloride | 17,659 | 17,094 | 0 | 565 | 0 |
| Sulfate | 156.5 | 0 | 104.1 | 52.4 | 0 |
| Calcium | 116.1 + 73.5 | 0 | 104.1 + 85.5 | 0 | 0 |
| Magnesium | 8.4 | 0 | 8.4 | 0 | 0 |
| Potassium | 40.4 | 3.4 | 0 | 37.0 | 0 |
| Bromide | 1.2 | 0.6 | 0 | 0.6 | 0 |
| Carbon | 21.8 + 64.7 | 0 | 85.5 | 1.0 | 0 |
| Hydroxide | 147.0 | 0 | 16.8, and 129.4 used up by CO₂ | 0.7 | +0.1 |
| *Sodium, from charge balance* | 17,727.4 | 17,091.2 | 0 | 636.1 | +0.1 |

- **Sodium is not an independent check.** The patent gives it only as "the balance" of the brine and purge, so we set it by electroneutrality in every stream. If the
  other ions close, sodium must close too. Its 0.1 mol is the hydroxide residual, which is rounding in the patent's figures.
- **Sodium in the salt needs one reading of the patent.** It lists 17,094 mol of NaCl, 3.4 mol of potassium and 0.6 mol of bromide. Chloride closes only if 17,094 mol is
  *all* the chloride, including the part paired with potassium. Sodium is then 17,094 + 0.6 − 3.4 = 17,091.2 mol. Taking 17,094 mol as sodium as well would leave the
  salt with a surplus charge of 2.8 mol and put 2.7 mol more sodium out than in, or 0.02%.
- Such exact closure suggests that **the patent figures were calculated, not measured**.
- About 0.9 kg of the 1,000 kg of salt is not identified in the patent.

### Checks

| Check | This balance | Other source |
|---|---:|---|
| Raw brine, NaCl | 25.2 wt% | 25.0 wt% [1, Table 8, p. 32] |
| Raw brine, calcium | 0.115 wt% | 0.118 wt% [1, Table 8, p. 32] |
| Raw brine, sulfate | 0.373 wt% | 0.284 wt% [1, Table 8, p. 32] |
| Raw brine, magnesium | 0.005 wt% | 0.011 wt% [1, Table 8, p. 32] |
| Water evaporated, t/t | 2.86 | 3.1 [1, Figure 1, p. 15]; 2.75 and 2.77 by difference [5, Tables I and II] |
| Purge, kg/t | 134 | 72 [5, Tables I and II], but from brine with sulfate below 500 ppm [5, 6:8–10] |

- **The Dutch brine analysis is generic,** for solution-mined salt; it is not tied to Hengelo.
- **The purge depends on the brine's sulfate.** Take it from the brine analysis, not from another plant.
- **The density matters most:** ±10 kg/m³ on the raw brine moves the evaporation by ±34 kg/t.
- **The second patent's own water does not quite close.** Its brine less salt, purge and returned condensate leaves 2.5% of the brine (Table I) and 1.3% (Table II) unexplained.

### Water for the wells

A cavern stays full of brine as it grows, so it needs more water than leaves with the brine.

- With solid salt at 2,160 kg/m³ (**ASSUMED**) and pure NaCl brine, 1,233 kg of salt dissolves per tonne of product and 685 kg of brine stays below ground.
- The wells take **3.49 t of water** per tonne (*calculated*); the Dutch study gives 3.3 t [1, Figure 1, p. 15].
- If all evaporated water came back as condensate, it would cover 82%. The second patent states 83% for its own plant [5, 11:60–64]. A plant that condenses the last
  effect directly in cooling water [4] returns less.

### Purification chemistry

- Mg²⁺ + Ca(OH)₂ → Mg(OH)₂ + Ca²⁺
- Ca²⁺ + SO₄²⁻ + 2 H₂O → CaSO₄·2H₂O
- Ca(OH)₂ + CO₂ → CaCO₃ + H₂O, and Ca²⁺ + CO₃²⁻ → CaCO₃

**The Dutch study describes another scheme,** with soda ash, caustic soda and barium chloride. It says the companies keep theirs confidential [1, p. 33]. We do not use
its amounts: 9.5 kg of barium chloride can form only about 11 kg of barium sulfate, but its figure shows 20 kg [1, Figure 1, p. 15]. It does say
that the soda comes from lime and carbon dioxide of the power plant [1, p. 32], which resembles the patent's scheme. Which scheme Hengelo runs is **OPEN**.

## Energy

**Reference: multiple-effect evaporation with four effects.**

| Per tonne of salt | Value | Basis |
|---|---:|---|
| Steam, 3.3 bar(a) and 150 °C | 0.84 t | [1, Figure 1, p. 15]; reading the pressure as absolute is **ASSUMED** |
| Heat given up by this steam | **1.83 GJ** | 840 kg × (2,758.7 − 575.5) kJ/kg, to condensate at 136.8 °C [12] |
| Electricity | **71 kWh** | Stated total [1, Figure 1, p. 15] |
| of which solution mining | 22 kWh | 79 GJ per kt [1, Figure 1, p. 15] |
| of which the salt works | 49 kWh | By difference. The EU document gives about 30 kWh for auxiliaries [3, p. 65] |

| Heat in | GJ/t | Heat out | GJ/t |
|---|---:|---|---:|
| Steam | 1.83 | Vapour of the last effect, to cooling water | 1.70 |
| | | Rest: warm streams, crystals, losses | 0.13 |
| **Total** | **1.83** | **Total** | **1.83** |

The last effect is taken as a quarter of the evaporation, 715 kg at 2,382 kJ/kg (**ASSUMED** equal split). The rest is a difference, not a measured loss.

**Is 0.84 t plausible? Yes.** Evaporating 2.86 t at the four temperatures takes 6.57 GJ, or 3.6 times the steam heat. Four effects can reach at most
about 4. This leaves out boiling-point rise and flash steam.

**What does not agree:**

- **Heat.** The same figure states 1.5 GJ/t for evaporation, 18% below the 1.83 GJ. It would need 4.4 times reuse from four effects, which points to more effects or extra heat recovery. It
  equals 0.69 t of steam, the bottom of the EU range. The study averages several plants with three to five effects [1, p. 12].
- **Electricity.** The boxes in the figure add up to 94 kWh/t, not 71. Mining may be counted twice. Use 52–94 kWh/t as the range (52 is 22 + 30).
- **A brine concentrator** after the last effect saved about 9% of the steam at the Akzo plant [4]. Whether the 0.84 t includes it is **OPEN**.

**Fuel and CO₂.** 1.83 GJ / 0.90 = 2.04 GJ of natural gas (boiler efficiency **ASSUMED**), times 56.1 kg/GJ [13] = **114 kg CO₂ per tonne**. Hengelo emitted 291 kt for 2.5 Mt, or 116 kg/t
[1, Tables 1 and 2, p. 8]. That figure includes on-site power and excludes bought steam, so **the match is partly chance**.

**Drying**, for the variant: 24 kg of water at 100 °C is 0.05 GJ/t before dryer losses.

### Vapour recompression

| Source | Electricity, kWh/t | Note |
|---|---:|---|
| EU document [3, p. 65] | 155–175 | Compression only |
| Dutch study [1, Table 6, p. 23] | 216 | 0.7 GJ per tonne of slurry with 90% salt. Also 13.3 MW for 540 kt/a |
| Polish plant [11, section 2.3] | 189 | 66 kWh per m³ of distillate, its crystalliser value, × 2.86 |
| Gas-turbine design [5, 11:39–50] | None bought | 1.25 or 1.04 GJ of gas per tonne, from 536 or 449 Btu/lb. Heating value basis not stated |

**The variant for the model:** 155–175 for compression, 30 for auxiliaries and 22 for mining, so **207–227 kWh/t**, plus 0.04 GJ of steam [1, Table 6, p. 23].

**When is it better?** It adds 136–156 kWh and saves about 112 kg of direct CO₂. It therefore emits less when the grid is below about **0.7–0.8 kg CO₂/kWh** (*calculated*). Combined heat and
power would lower this limit, because the steam then comes with its own electricity.

## Flows for one train

| Stream | Per tonne | At 156 t/h |
|---|---:|---:|
| Raw brine | 4.04 t | 631 t/h |
| Water evaporated | 2.86 t | 447 t/h |
| Steam | 0.84 t | 131 t/h |
| Electricity | 71 kWh | 11.1 MW |
| Purification sludge, dry | 27.0 kg | 4.2 t/h |
| Purge liquor | 134 kg | 21 t/h |

For the whole works this is 67 kt/a of dry sludge. Dutch producers commonly put such residues into empty caverns [1, pp. 11–12].

## Library links

| Entry | What it buys now | Per kg of its product | At its capacity | Relation |
|---|---|---:|---:|---|
| [`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/DESIGN.md) | **Rock salt**, 98.8% NaCl | 1.71 kg per kg Cl₂ | 171 kt/a | Could switch. Its D-003 names vacuum salt as an open alternative that makes primary brine treatment optional |
| [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/soda-ash-1/DESIGN.md) | **Purified brine**, 26 wt% | 5.78 kg brine, 1.50 kg NaCl | 1.93 Mt/a of brine | **Possible brine customer, not shown.** It needs a [standalone purification](#purified-brine-as-a-product-not-shown) and a check of the 26 wt%. Making solid salt for it would waste the steam |
| [`sodium-chlorate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-chlorate-1/DESIGN.md) | Vacuum or rock salt, modelled as pure NaCl | 0.550 kg | 28 kt/a | Direct customer |
| [`copper-i-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/copper-i-chloride-1/DESIGN.md) | **Vacuum salt**; its manifest says no library process makes it | 2.55 kg | 0.8 kt/a | Direct customer |
| [`water-softening-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/water-softening-1/DESIGN.md) | Dry salt | 0.72 g per kg of water | Small | Dried variant |
| [`potassium-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/potassium-chloride-1/DESIGN.md) | Nothing: it **rejects** salt | 3.155 kg of tailings with 71% halite | 2.7 Mt/a of halite | A possible salt source. In Spain 70% of the NaCl for chlor-alkali came from potash wastes [3, p. 32] |

- **The two chemical users of solid salt need 199 kt/a, 16% of one train.** The reference is sized on the real works, not on library demand.
- **Purge:** its sodium sulfate, 7.4 kg/t, could feed the recovery in [brief #1364](1364-sodium-sulfate-sodium-sulfide.md). Not included here.
- **Bittern** from solar salt is a feed in [brief #1074](1074-magnesium-compounds.md). [#1301](https://github.com/ChemE-as-Code/process-library/issues/1301) covers other chemicals from brine.

### A quick win in the background data

`lci/open/chemicals-tier0.yaml` holds two screening entries whose electricity is **ASSUMED**:

| Entry | Now | Evidence here | Effect |
|---|---:|---:|---|
| `sodium-chloride-rock-salt` | 50 kWh/t | 13.7 kWh/t bought, US industry 1982 | The present figure looks high by a factor of 3 to 4 |
| `sodium-chloride-brine-solution-mining` | 10 kWh/t | 22 kWh/t, Dutch works | The present figure looks low by a factor of 2 |

The first figure is old and has no fuel in it. The second depends on depth and pipeline length. This brief changes no data; a separate issue should.

## Emissions and hazards

**Not assessed.** Points for a hazard study:

- **Subsidence and cavern collapse.** Harlingen subsides by 4–5 cm a year, and a cavern at Hengelo collapsed in 1991 [1, p. 17].
- **Brine leaks.** The two large Dutch brine fields had 19 pipeline leaks from 2015 to 2017 [1, p. 18].
- **Blanket fluid.** Diesel was spilled at Hengelo in 2016 [1, p. 18].
- **Hot chloride brine** is corrosive. Materials are **OPEN**.
- **Ferrocyanide** in the salt can end up as explosive nitrogen trichloride in a chlor-alkali plant, and its iron harms electrodes and membranes [3, p. 181].
- **Purge and salty cooling water** need an outlet that accepts chloride. The outlet at Hengelo is **OPEN**.

## Open points

1. **Measured plant data** for brine, purge and sludge. The balance rests on one patent example that names no plant.
2. **Steam per tonne** at Hengelo: 0.84 t, or the 0.69 t that the heat figure implies, and whether the concentrator is included.
3. **Electricity split** between mining, circulation pumps, centrifuges and cooling.
4. **Wash water** in the centrifuge and water with the lime slurry. Both would raise the evaporation.
5. **Crystal size and growth,** needed to size the evaporators.
6. **Hengelo today:** its purification scheme, current output and permitted capacity, from a source with an open licence.
7. **Outlet of the purge,** and the case for sulfate recovery.
8. **Phase equilibrium** of NaCl, Na₂SO₄ and KCl up to 120 °C, with boiling-point rise. Check first what `cheme` supports.
9. **Rock salt:** mine recovery, fuel and recent electricity. **Solar salt:** pond area, pumping, harvest and washing energy.

10. **Standalone brine purification** without returned mother liquor: scheme, reagents, sludge and remaining calcium, magnesium and sulfate, from a source.
11. **The 26 wt% NaCl outlet** that `soda-ash-1` assumes: check it against a measured purified brine. The patent's brine has 24.7 wt% (*calculated*), so
    a concentration or resaturation step may be needed.

## Next step and priority

**Next bounded deliverable: a block balance of the vacuum-salt loop,** with the mother-liquor recycle explicit and with four-effect and recompression cases. It must reproduce the
ion table above, close the water loop to the wells and give steam within 0.7–1.4 t/t. A separate brine module for `soda-ash-1` waits for open points 10 and 11.

**Priority: keep P3.** Salt is a basic feedstock, and this entry would replace a background estimate. But the main users already run on rock salt or brine. Raise it if `chlor-alkali-1` is to be
compared on salt type. The background data fix does not have to wait for it.

## Calculation

```python
# uv run --no-project --with chemicals==1.5.2 --with thermo==0.6.1 python salt.py
from chemicals import iapws95_properties, iapws95_saturation, iapws95_Tsat
from chemicals.elements import molecular_weight as mw
from thermo.electrochem import Laliberte_density
ATOMS = dict(NaCl=dict(Na=1, Cl=1), Na2SO4=dict(Na=2, S=1, O=4), KCl=dict(K=1, Cl=1), CaCl2=dict(Ca=1, Cl=2), MgCl2=dict(Mg=1, Cl=2),
             NaBr=dict(Na=1, Br=1), NaOH=dict(Na=1, O=1, H=1), Na2CO3=dict(Na=2, C=1, O=3), CO2=dict(C=1, O=2), lime=dict(Ca=1, O=2, H=2),
             gypsum=dict(Ca=1, S=1, O=6, H=4), calcite=dict(Ca=1, C=1, O=3), brucite=dict(Mg=1, O=2, H=2))
M = {k: mw(v) / 1e3 for k, v in ATOMS.items()}                                                    # kg/mol
CAS = dict(NaCl="7647-14-5", Na2SO4="7757-82-6", KCl="7447-40-7", CaCl2="10043-52-4", MgCl2="7786-30-3")
def liquor(volume, moles):                       # m3 and mol -> kg, density, kg of water, kg of each salt; 20 C
    m, rho = {k: n * M[k] for k, n in moles.items()}, 1200.0
    for _ in range(60):
        rho = Laliberte_density(293.15, [m[k] / (rho * volume) for k in m if k in CAS], [CAS[k] for k in m if k in CAS])
    return rho * volume, rho, rho * volume - sum(m.values()), m
# US 5,221,528, comparative example, mol per 1,000 kg of salt
Cl, SO4, Ca, Mg, K, Br = 17659, 156.5, 116.1, 8.4, 40.4, 1.2
brine, rho, water, salts = liquor(3.365, dict(NaCl=Cl - 2 * Ca - 2 * Mg - K, Na2SO4=SO4, CaCl2=Ca, MgCl2=Mg, KCl=K, NaBr=Br))
purge = liquor(.108, dict(NaCl=565 - 37.0, Na2SO4=52.4, KCl=37.0, Na2CO3=1.0, NaOH=.7, NaBr=.6))
reagents = [73.5 * M["lime"], 21.8 * M["Na2CO3"], 64.7 * M["CO2"]]
sludge = [104.1 * M["gypsum"], 85.5 * M["calcite"], 8.4 * M["brucite"]]
moisture = 1000 * .025 / .975
evap = brine + sum(reagents) - 1000 - moisture - sum(sludge) - purge[0]
print("brine", brine, rho, water, 100 * salts["NaCl"] / brine, "wt% Ca, SO4, Mg",
      [n * a / 10 / brine for n, a in ((Ca, mw(dict(Ca=1))), (SO4, mw(dict(S=1, O=4))), (Mg, mw(dict(Mg=1))))])
print("reagents", reagents, "sludge", sludge, sum(sludge), "purge", purge, "evaporated", evap, "loss", 565 / Cl)
Na = 17094 + .6 - 3.4                             # sodium in the salt by charge balance; 17,094 mol is all its chloride
back = liquor(1.814, dict(NaCl=9490 - 621.5, Na2SO4=879.8, KCl=621.5, Na2CO3=17.1, NaOH=12.2, NaBr=9.8))    # returned mother liquor
pure = brine + back[0] + sum(reagents) - sum(sludge)
print("recycle kg", back[0], "volume, SO4, Cl shares", 1.814 / (1.814 + .108), 879.8 / (879.8 + SO4), 9490 / 27149, "purified brine kg", pure,
      "wt% NaCl, Na2SO4, KCl", [100 * n * M[k] / pure for n, k in ((27149 - 661.9, "NaCl"), (932.2, "Na2SO4"), (661.9, "KCl"))])
soda = (Ca + Mg) * M["Na2CO3"]                    # raw brine alone: lime for Mg, soda ash for all Ca, ideal
alone, salt = brine + Mg * M["lime"] + soda - (Ca + Mg) * M["calcite"] - Mg * M["brucite"], (Cl - K) * M["NaCl"]
print("alone: soda ash", soda, "brine kg", alone, "wt% NaCl, Na2SO4, KCl", [100 * x / alone for x in (salt, SO4 * M["Na2SO4"], K * M["KCl"])],
      "to 26 wt%: water off, salt added", alone - salt / .26, (.26 * alone - salt) / .74)
print("salt: NaCl, unidentified kg", (Na - .6) * M["NaCl"], 1000 - (Na - .6) * M["NaCl"] - 3.4 * M["KCl"] - .6 * M["NaBr"])
print("OH in - out", 2 * 73.5 - 2 * 8.4 - 2 * 64.7 - .7)
print("Na in, out", Cl + 2 * SO4 + Br - 2 * Ca - 2 * Mg - K + 2 * 21.8, Na + 565 + 2 * 52.4 + 2 * 1.0 + .7 + .6 - 37.0)
w = 1 - water / brine                                                                             # all salts counted as NaCl
dissolved = brine * w / (1 - rho * w / 2160); stays = dissolved / 2160 * rho; wells = (brine + stays) * (1 - w)
print("cavern: dissolved, brine left, water", dissolved, stays, wells, "condensate share", evap / wells)
for b, s, p, c in ((800, 209.25, 15, 556), (960, 250, 18, 680)):                                  # US 5,366,514, 1,000 lb/h
    print("recompression: brine, purge, water, unexplained, GJ/t", b / s, p / s, (b - s - p) / s, (b - s - p - c) / b, 112.28 * 1.055056 / (s * .45359237))
P = 3.3e5; hot = iapws95_properties(423.15, P)[3]; cond = iapws95_properties(iapws95_Tsat(P) - 1e-3, P)[3]        # J/kg
def latent(t):
    T = t + 273.15; p = iapws95_saturation(T)[0]
    return (iapws95_properties(T + 1e-4, p * (1 - 1e-6))[3] - iapws95_properties(T - 1e-3, p * (1 + 1e-6))[3]) / 1e6
L = [latent(t) for t in (120, 95, 70, 50)]
heat, need, last = .84 * (hot - cond) / 1e6, evap / 4e3 * sum(L), evap / 4e3 * L[3]
print("steam", hot, cond, iapws95_Tsat(P) - 273.15, "GJ/t", heat, "evaporation", need, need / heat, need / 1.5, "last effect", last, heat - last)
print("1.5 GJ as t steam", 1.5e9 / (hot - cond) / 1e3, "fuel", heat / .9, "CO2", heat / .9 * 56.1, "dryer", (moisture - 1.5) * latent(100) / 1e3)
mining = 79 / 3.6
for e in (155, 175):
    x = e + 30 + mining; print("recompression kWh/t", x, "limit kg/kWh", (heat - .04 / .9) / .9 * 56.1 / (x - 71))
print("Dutch study", .7 / .9 / .0036, 13.3 * 8760 / 540, "Polish plant", 66 * evap / 1e3, "figure sum", (79 + 260) / 3.6)
ton = .90718474
print("rock salt kWh/t", 164.8e3 / (13285.5 * ton), "1977 L/t", 59.6 * 158.987 / (17793.5 * ton), "m3/t", 1.7e6 * .0283168 / (17793.5 * ton))
print("seawater", 1 / (.035 * .85 * .83), "older record h/a", 1660000 / 5454 * 24, "BaSO4", 9.5 * mw(dict(Ba=1, S=1, O=4)) / mw(dict(Ba=1, Cl=2)))
print("t/h", [156.25 * x / 1e3 for x in (brine, evap, 840, sum(sludge), purge[0])], "MW", 156.25 * .071, "sludge kt/a", 2.5 * sum(sludge))
print("demand kt/a", 171, 3492.46 * .008, 5.78 * 1000 / 3, "halite Mt/a", 3.155 * .71 * 152.08 * .008)
```

## Source register

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright unless it carries a
notice; none was seen. Patent expiry and freedom to operate were not checked.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | Scherpbier and Eerens, [*Decarbonisation options for the Dutch salt industry*](https://www.pbl.nl/downloads/pbl-2021-decarbonisation-options-for-the-dutch-salt-industry-3477pdf), PBL and TNO, 2021, publication 3477. Printed pages. A non-final version was reviewed by the producer; the data describe 2016. Its recompression data cite, among others, an encyclopedia we did not use | Plants, process, steam, electricity | Reproduction allowed with source (p. 3). [PBL's copyright page](https://www.pbl.nl/en/about-pbl/copyright) links to CC BY 4.0 |
| 2 | Akzo N.V., [US 5,221,528 A](https://patents.google.com/patent/US5221528A/en), *Process for the preparation of sodium chloride*, 1993. Comparative example, checked on the page images | Mass balance | US patent text |
| 3 | European Commission, JRC, [*Best Available Techniques Reference Document for the Production of Chlor-alkali*](https://publications.jrc.ec.europa.eu/repository/handle/JRC91156), 2014. Printed pp. 32, 58, 65, 180–182. The energy values cite Euro Chlor and an encyclopedia | Salt grades, energy ranges, anticaking agents | Reuse with source, Commission Decision 2011/833/EU |
| 4 | European Commission, CORDIS, project [EE./00082/82](https://cordis.europa.eu/project/id/EE.-00082-82), *Use of waste heat for brine evaporation*. Coordinator Akzo Zout Chemie, Hengelo | Brine concentrator, older output | CC BY 4.0 ([legal notice](https://cordis.europa.eu/about/legal)) |
| 5 | [US 5,366,514 A](https://patents.google.com/patent/US5366514A/en), *Salt plant evaporation*, 1994. Tables I and II (cols. 9–12), checked on the page images | Recompression variant, checks | US patent text |
| 6 | US Geological Survey, [*Mineral Commodity Summaries 2026: Salt*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-salt.pdf). Data for 2025, estimated | Market shares, prices | US Government work, public domain |
| 7 | US Bureau of the Census, [*1982 Census of Mineral Industries: Chemical and Fertilizer Mineral Mining*](https://archive.org/details/1982censusofmi8214214un), MIC82-I-14D, 1984. Tables 3b, 6, 7b, read on the page images | Rock salt energy | US Government work, public domain |
| 8 | US EPA, [*Development Document, Mineral Mining and Processing*, vol. II](https://19january2021snapshot.epa.gov/sites/static/files/2020-02/documents/mineral-mining_dd_vol-2_1975.pdf), EPA 440/1-75/059b, 1975. Printed p. 27 | Rock salt mining method | US Government publication |
| 9 | NOAA, [*Why is the ocean salty?*](https://oceanservice.noaa.gov/facts/whysalty.html) | Seawater salts | US Government work, public domain |
| 10 | De Medeiros Rocha et al., [*Brazilian solar saltworks – ancient uses and future possibilities*](https://doi.org/10.1186/2046-9063-8-8), Aquatic Biosystems 8:8, 2012 | Share of salt recovered from seawater | CC BY 2.0 |
| 11 | Turek, Mitko and Skóra, [*Applying Nanofiltration to Decrease Energy Consumption and Sensitivity toward Feed Composition Fluctuations in Salt Production*](https://doi.org/10.3390/membranes14050103), Membranes 14(5):103, 2024 | Recompression electricity | CC BY 4.0 |
| 12 | Python packages [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals) (atomic masses; water and steam by IAPWS-95) and [`thermo` 0.6.1](https://github.com/CalebBell/thermo) (`Laliberte_density`). Underlying works, not read here: Wagner and Pruß 2002; Laliberté and Cooper 2004 | Masses, densities, enthalpies | MIT |
| 13 | [Implementing Regulation (EU) 2018/2066, Annex VI](https://www.legislation.gov.uk/eur/2018/2066/annex/VI), natural gas, 56.1 t CO₂/TJ | CO₂ factor | EU law, Decision 2011/833/EU |

**Set aside, no values or findings used:**

- Nobian, [*Winningsplan zoutwinning Haaksbergen*](https://zoek.officielebekendmakingen.nl/blg-1100423.pdf), mining plan, blg-1100423. A company document without an open licence.
- [Staatscourant 2023, 20559](https://zoek.officielebekendmakingen.nl/stcrt-2023-20559.pdf), permit notice for the Hengelo works. It states no licence.
- Staatstoezicht op de Mijnen, [advice ADV-7573](https://zoek.officielebekendmakingen.nl/blg-1100418.pdf), blg-1100418. It states no licence.
- [Ullmann's Encyclopedia, *Sodium Chloride*](https://doi.org/10.1002/14356007.a24_317.pub5). Not opened; named in the issue as a cross-reference. Sources 1 and 3 cite an earlier edition.
- Sedivy, [*Environmental balance of salt production speaks in favour of solar saltworks*](https://journal.gnest.org/sites/default/files/Journal%20Papers/41-48_567_Sedivy.pdf), Global NEST Journal 11(1), 2009. All rights reserved.
- Akzo Nobel and other patents on ultrapure salt and sulfate removal, such as [US 7,037,481](https://patents.google.com/patent/US7037481B2/en): read in part.

**Discovery leads from the issue, not opened:** the salt datasets of USLCI (Federal LCA Commons), BAFU, and LC-Inventories.ch (KBOB/UVEK). No values from them are used.
